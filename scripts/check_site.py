"""Validate editorial tour dates and URLs without pretending to verify ticket inventory."""
import json, datetime, pathlib, urllib.parse, sys
root=pathlib.Path(__file__).resolve().parents[1]
data=json.loads((root/'termine.json').read_text(encoding='utf-8'))
rows=data['termine']
errors=[]
for i,t in enumerate(rows,1):
    try: datetime.date.fromisoformat(t['datum'])
    except (ValueError,KeyError): errors.append(f'#{i}: ungültiges Datum')
    url=t.get('ticket_url','')
    if t.get('status')!='ausverkauft' and url and urllib.parse.urlparse(url).scheme!='https': errors.append(f'#{i}: unsicherer Ticketlink')
    if not t.get('ort') or not t.get('spielstaette'): errors.append(f'#{i}: Ort/Spielstätte fehlt')
print(f'{len(rows)} Termine geprüft; {len(errors)} Datenfehler')
for e in errors: print(e,file=sys.stderr)
sys.exit(bool(errors))
