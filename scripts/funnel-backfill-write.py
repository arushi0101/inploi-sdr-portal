import json, urllib.request, sys, time
P = json.load(open('backfill_plan.json'))
def call(method, path, body=None):
    req = urllib.request.Request('https://api.hubapi.com' + path, data=json.dumps(body).encode() if body else None,
        headers={'Authorization': 'Bearer placeholder', 'Content-Type': 'application/json'}, method=method)
    for a in range(4):
        try:
            with urllib.request.urlopen(req) as f: return f.status, json.load(f)
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(2 + a * 2); continue
            return e.code, json.loads(e.read() or b'{}')
    return 429, {}
log = {}
for obj, key in (('companies', 'companies'), ('contacts', 'contacts')):
    plan = P[key]; ids = list(plan)
    exist = {}
    for i in range(0, len(ids), 100):
        s, d = call('POST', f'/crm/v3/objects/{obj}/batch/read', {'inputs': [{'id': x} for x in ids[i:i+100]], 'properties': ['funnel_stage' if obj == 'companies' else 'funnel_contact_stage']})
        for x in d.get('results', []): exist[x['id']] = x
    # merged records come back under their new id; only write ids that came back as themselves
    ok = [x for x in ids if x in exist]
    missing = [x for x in ids if x not in exist]
    done, errs = 0, []
    if '--write' in sys.argv:
        for i in range(0, len(ok), 100):
            batch = [{'id': x, 'properties': plan[x]} for x in ok[i:i+100]]
            s, d = call('POST', f'/crm/v3/objects/{obj}/batch/update', {'inputs': batch})
            if s in (200, 207): done += len(d.get('results', [])); errs += [e.get('message', '')[:200] for e in d.get('errors', [])]
            else: errs.append(f'{s} {str(d)[:300]}')
    log[obj] = {'planned': len(ids), 'exist': len(ok), 'missing': missing, 'written': done, 'errors': errs}
    print(obj, 'planned', len(ids), 'exist', len(ok), 'missing', len(missing), 'written', done, 'errors', len(errs), errs[:3])
json.dump(log, open('backfill_log.json', 'w'))
