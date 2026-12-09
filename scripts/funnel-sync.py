#!/usr/bin/env python3
"""Nightly funnel sync: copies the live demand funnel (one count per company, rules agreed 9 Dec 2026)
into the HubSpot "inploi funnel" properties. Safe by design:
  - a date is only written when the HubSpot field is empty (stamped once, never overwritten);
  - a company stage only moves forward (Lead -> MQL -> SQL -> SAO -> Customer; SQL/SAO -> Closed Lost/Disqualified;
    Closed Lost/Disqualified -> SQL/SAO when a new deal starts). Customer never changes. Nothing moves back to Lead/MQL.
  - source, stage on 20 Oct and first-year value are only filled when empty.
Usage: python3 scripts/funnel-sync.py            (dry run, prints what would change)
       python3 scripts/funnel-sync.py --write    (writes)
The HubSpot token is injected by the environment's network secret for api.hubapi.com."""
import json, os, subprocess, sys, time, urllib.request, collections as C
HERE = os.path.dirname(os.path.abspath(__file__))
WRITE = '--write' in sys.argv
API = 'https://api.hubapi.com'

def call(method, path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': 'Bearer placeholder', 'Content-Type': 'application/json'}, method=method)
    for a in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as f: return f.status, json.load(f)
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503): time.sleep(2 + 2 * a); continue
            return e.code, json.loads(e.read() or b'{}')
    return 429, {}

def batch_read(obj, ids, props):
    out = {}
    for i in range(0, len(ids), 100):
        s, d = call('POST', f'/crm/v3/objects/{obj}/batch/read', {'inputs': [{'id': x} for x in ids[i:i+100]], 'properties': props})
        for x in d.get('results', []): out[x['id']] = x['properties']
    return out

# 1. live funnel rows from the dashboard
rows_file = '/tmp/funnel_rows.json'
subprocess.run(['node', os.path.join(HERE, 'funnel-backfill-grab-rows.js'), rows_file], check=True)
g = json.load(open(rows_file))
if g.get('status') != 'ok': sys.exit('funnel page did not return rows: ' + str(g.get('status')))
r = g['data']

# 2. resolve companies: contact's company, then company-name search for stage rows; follow merges
need = [str(x['hid']) for x in r if not x['cid'] and x['hid'] and str(x['hid']).isdigit()]
hc = batch_read('contacts', need, ['associatedcompanyid'])
for x in r:
    if not x['cid']:
        c = (hc.get(str(x['hid'])) or {}).get('associatedcompanyid')
        if not c and x['co'] and x['st'] not in ('Lead', 'MQL'):
            s, d = call('POST', '/crm/v3/objects/companies/search', {'filterGroups': [{'filters': [{'propertyName': 'name', 'operator': 'EQ', 'value': x['co']}]}], 'limit': 2})
            res = d.get('results', [])
            if len(res) == 1: c = res[0]['id']
        if c: x['cid'] = c
cids = sorted({str(x['cid']) for x in r if x['cid']})
exist = batch_read('companies', cids, ['funnel_stage'])
for c in [c for c in cids if c not in exist]:
    s, d = call('GET', f'/crm/v3/objects/companies/{c}')
    new = d.get('id') if s == 200 else None
    for x in r:
        if str(x['cid']) == c: x['cid'] = new
for x in r:
    if x['cid']: x['cid'] = str(x['cid'])

# 3. target values per company / contact (same rules as the 9 Dec backfill)
PRI = ['Customer', 'SAO', 'SQL', 'Closed Lost', 'Disqualified', 'MQL', 'Lead']
src = lambda a: {'ICP Add': 'Cold data (ICP Add)'}.get(a, a) if a else None
mn = lambda v: min([x for x in v if x], default=None)
mx = lambda v: max([x for x in v if x], default=None)
by = C.defaultdict(list)
for x in r:
    if x['cid']: by[x['cid']].append(x)
want = {}
for cid, rs in by.items():
    st = min((x['st'] for x in rs), key=PRI.index)
    base = [x['base'] for x in rs if x['base']]
    first = min(rs, key=lambda x: x['lead'] or '9999')
    p = {'funnel_stage': st, 'funnel_lead_date': mn(x['lead'] for x in rs),
         'funnel_mql_date': mn(x['mql'] for x in rs) if st != 'Lead' else None,
         'funnel_sql_date': mn(x['sql'] for x in rs) if st not in ('Lead', 'MQL') else None,
         'funnel_sao_date': mn(x['sao'] for x in rs),
         'funnel_customer_date': mn(x['cust'] for x in rs) if st == 'Customer' else None,
         'funnel_closed_lost_date': mx((x['cl'] or x['exit']) for x in rs) if st == 'Closed Lost' else None,
         'funnel_disqualified_date': mx((x['exit'] or x['cl']) for x in rs) if st == 'Disqualified' else None,
         'funnel_source': src(first['act']), 'funnel_stage_20oct': min(base, key=PRI.index) if base else None,
         'funnel_first_year_value': (sum(x['arr'] for x in rs if x['arr']) or None) if st == 'Customer' else None}
    want[cid] = {k: v for k, v in p.items() if v not in (None, '')}
cwant = {}
for x in r:
    h = str(x['hid'] or '')
    if not h.isdigit(): continue
    p = {k: v for k, v in {'funnel_contact_stage': 'MQL' if x['mql'] else 'Lead', 'funnel_lead_date': x['lead'], 'funnel_mql_date': x['mql'],
         'funnel_source': src(x['act']), 'funnel_source_detail': x['ev'], 'funnel_event': x['ev'] if x['evk'] == 'Event' else None}.items() if v}
    q = cwant.setdefault(h, {})
    for k, v in p.items():
        q[k] = min(q[k], v) if (k.endswith('_date') and k in q) else q.get(k, v)
    if p.get('funnel_contact_stage') == 'MQL': q['funnel_contact_stage'] = 'MQL'

# 4. compare with HubSpot and keep only allowed changes
def stage_ok(cur, new):
    if not cur: return True
    if cur == new or cur == 'Customer': return False
    if new in ('Lead', 'MQL'): return cur == 'Lead' and new == 'MQL'
    if cur == 'SAO' and new == 'SQL': return False
    return True
CP = list({k for v in want.values() for k in v})
cur = batch_read('companies', list(want), CP)
upd, moves = {}, C.Counter()
for cid, p in want.items():
    if cid not in cur: continue
    h = cur[cid]; ch = {}
    for k, v in p.items():
        if k == 'funnel_stage':
            if stage_ok(h.get(k), v): ch[k] = v; moves[f"{h.get(k) or 'empty'} -> {v}"] += 1
        elif not h.get(k): ch[k] = v
    if ch: upd[cid] = ch
KP = list({k for v in cwant.values() for k in v})
ccur = batch_read('contacts', list(cwant), KP)
cupd = {}
for h, p in cwant.items():
    if h not in ccur: continue
    hc_ = ccur[h]; ch = {}
    for k, v in p.items():
        if k == 'funnel_contact_stage':
            if not hc_.get(k) or (hc_.get(k) == 'Lead' and v == 'MQL'): ch[k] = v
        elif not hc_.get(k): ch[k] = v
    if ch: cupd[h] = ch

print(f"companies to update: {len(upd)}; stage moves: {dict(moves)}")
print(f"contacts to update: {len(cupd)}")
print('fields:', dict(C.Counter(k for v in upd.values() for k in v)))
if WRITE:
    errs = []
    for obj, u in (('companies', upd), ('contacts', cupd)):
        ids = list(u)
        for i in range(0, len(ids), 100):
            s, d = call('POST', f'/crm/v3/objects/{obj}/batch/update', {'inputs': [{'id': x, 'properties': u[x]} for x in ids[i:i+100]]})
            if s not in (200, 207): errs.append(f'{obj} {s} {str(d)[:200]}')
            errs += [f"{obj} {e.get('message', '')[:200]}" for e in d.get('errors', [])]
    print('written. errors:', len(errs), errs[:5])
