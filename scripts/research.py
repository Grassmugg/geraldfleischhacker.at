"""Daily source/link audit. Never publishes unverified event matches."""
import json, pathlib, urllib.request, urllib.parse, re, concurrent.futures
from html.parser import HTMLParser
root=pathlib.Path(__file__).resolve().parents[1]
source='https://www.kabarett.at/programme/2331/gerald_fleischhacker-alter_nicer_mann/termine.html'
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.href=None; self.label=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.href=dict(attrs).get('href'); self.label=[]
 def handle_data(self,data):
  if self.href: self.label.append(data)
 def handle_endtag(self,tag):
  if tag=='a' and self.href: self.links.append((self.href,' '.join(self.label).strip())); self.href=None

def fetch(url):
 if urllib.parse.urlsplit(url).scheme!='https': raise ValueError('HTTPS erforderlich')
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Website editorial link audit/1.0'}),timeout=20) as r:
  return r.status,r.geturl(),r.read(2000000).decode('utf-8','replace')
def check(t):
 url=t.get('ticket_url','')
 try:
  status,final,body=fetch(url)
  return dict(datum=t['datum'],ort=t['ort'],url=url,http=status,ziel=final,hinweis='Erreichbar; Termin und Buchbarkeit nicht bestätigt')
 except Exception as e: return dict(datum=t['datum'],ort=t['ort'],url=url,hinweis='Manuell prüfen: '+str(e))
def main():
 rows=json.loads((root/'termine.json').read_text())['termine']; report={'quelle':source,'kandidaten':[],'quellstatus':'','linkpruefung':[]}
 try:
  _,final,body=fetch(source); p=Links(); p.feed(body); report['quellstatus']='Quelle erreichbar; Kandidaten redaktionell prüfen'
  known={t.get('ticket_url','').rstrip('/') for t in rows}
  for href,label in p.links:
   url=urllib.parse.urljoin(final,href)
   if url.startswith('https://') and url.rstrip('/') not in known and re.search(r'ticket|karten|fleischhacker|termin',href+' '+label,re.I):
    item={'url':url,'text':label}
    if item not in report['kandidaten']: report['kandidaten'].append(item)
  report['quelltext']=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',body))[:30000]
 except Exception as e: report['quellstatus']='Abruf fehlgeschlagen: '+str(e)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: report['linkpruefung']=list(pool.map(check,rows))
 (root/'recherche.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(report['quellstatus'],len(report['kandidaten']),'Kandidaten')
if __name__=='__main__': main()
