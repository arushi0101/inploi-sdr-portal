import json, collections as C
r = json.load(open('live/funnel_rows.json'))['data']
PRI = ['Customer','SAO','SQL','Closed Lost','Disqualified','MQL','Lead']
SRC = {'ICP Add':'Cold data (ICP Add)'}
src = lambda a: SRC.get(a, a) if a else None
def mn(v): v=[x for x in v if x]; return min(v) if v else None
def mx(v): v=[x for x in v if x]; return max(v) if v else None
co = C.defaultdict(list); ct = {}
H = json.load(open('hid_company.json'))
NAME = {'Mphasis':'451235327220','VFC':'7715068402','The Francis Crick Institute':'323435136239',"Bill's Restaurants":'425746880742','Paramount':'183315659977','Compass Group Holdings':'388187789540'}
resolved = 0
RED = json.load(open('company_redirect.json'))
for x in r:
    if not x['cid']:
        c = H.get(str(x['hid'])) or NAME.get(x['co'])
        if c: x['cid'] = c; resolved += 1
    if x['cid']: x['cid'] = RED.get(str(x['cid']), str(x['cid'])); co[x['cid']].append(x)
print('resolved company for', resolved, 'rows')
comp = {}
for cid, rows in co.items():
    st = min((x['st'] for x in rows), key=PRI.index)
    base = [x['base'] for x in rows if x['base']]
    first = min(rows, key=lambda x: x['lead'] or '9999')
    p = {'funnel_stage': st,
         'funnel_lead_date': mn(x['lead'] for x in rows),
         'funnel_mql_date': mn(x['mql'] for x in rows) if st != 'Lead' else None,
         'funnel_sql_date': mn(x['sql'] for x in rows) if st in ('SQL','SAO','Customer','Closed Lost','Disqualified') else None,
         'funnel_sao_date': mn(x['sao'] for x in rows),
         'funnel_customer_date': mn(x['cust'] for x in rows) if st == 'Customer' else None,
         'funnel_closed_lost_date': mx((x['cl'] or x['exit']) for x in rows) if st == 'Closed Lost' else None,
         'funnel_disqualified_date': mx((x['exit'] or x['cl']) for x in rows) if st == 'Disqualified' else None,
         'funnel_source': src(first['act']),
         'funnel_stage_20oct': min(base, key=PRI.index) if base else None,
         'funnel_first_year_value': (sum(x['arr'] for x in rows if x['arr']) or None) if st == 'Customer' else None}
    comp[cid] = {k: v for k, v in p.items() if v not in (None, '')}
for x in r:
    h = x['hid']
    if not h or not str(h).isdigit(): continue
    p = {'funnel_contact_stage': 'MQL' if x['mql'] else 'Lead',
         'funnel_lead_date': x['lead'], 'funnel_mql_date': x['mql'],
         'funnel_source': src(x['act']), 'funnel_source_detail': x['ev']}
    if x['evk'] == 'Event' and x['ev']: p['funnel_event'] = x['ev']
    p = {k: v for k, v in p.items() if v}
    if h in ct:  # same contact on two rows: keep earliest dates
        for k, v in p.items():
            if k.endswith('_date'): ct[h][k] = min(ct[h].get(k, v), v)
            else: ct[h].setdefault(k, v)
        if p.get('funnel_contact_stage') == 'MQL': ct[h]['funnel_contact_stage'] = 'MQL'
    else: ct[h] = p
json.dump({'companies': comp, 'contacts': ct}, open('backfill_plan.json', 'w'))
print('companies', len(comp), C.Counter(v['funnel_stage'] for v in comp.values()))
print('contacts', len(ct), C.Counter(v['funnel_contact_stage'] for v in ct.values()))
print('no-HubSpot rows', sum(1 for x in r if not x['cid'] and not (x['hid'] and str(x['hid']).isdigit())))
print('fields filled (companies):', C.Counter(k for v in comp.values() for k in v))
print('cl/exit sample', [(x['st'], x['cl'], x['exit']) for x in r if x['st'] in ('Closed Lost','Disqualified')][:4])
