#!/usr/bin/env bash
# Creates the "inploi funnel" property group and the draft funnel properties (scripts/hubspot-funnel-properties.json)
# on contacts, companies and deals. Safe to re-run: existing groups/properties are reported, not overwritten.
# The HubSpot token is injected by the environment's network secret for api.hubapi.com; the Bearer value below is a placeholder.
set -u
cd "$(dirname "$0")"
API=https://api.hubapi.com/crm/v3/properties
H=(-H "Authorization: Bearer placeholder" -H "Content-Type: application/json")
for obj in companies contacts deals; do
  code=$(curl -s -o /tmp/grp.json -w "%{http_code}" -X POST "$API/$obj/groups" "${H[@]}" \
    -d '{"name":"inploi_funnel","label":"inploi funnel","displayOrder":-1}')
  echo "$obj group: $code $(head -c 200 /tmp/grp.json)"
  body=$(python3 -c "import json,sys;print(json.dumps({'inputs':json.load(open('hubspot-funnel-properties.json'))['$obj']}))")
  code=$(curl -s -o /tmp/props.json -w "%{http_code}" -X POST "$API/$obj/batch/create" "${H[@]}" -d "$body")
  echo "$obj properties: $code"
  python3 -c "
import json;d=json.load(open('/tmp/props.json'))
print('  created:', [r['name'] for r in d.get('results',[])])
for e in d.get('errors',[]): print('  error:', e.get('message','')[:200])
if 'message' in d and not d.get('results'): print('  ', d['message'][:300])"
done
