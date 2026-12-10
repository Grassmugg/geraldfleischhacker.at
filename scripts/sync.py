"""Import explicitly attributed events from the programme listing; preserve manual entries."""
import re,json,datetime,pathlib,urllib.parse,unicodedata
from html.parser import HTMLParser
from research import fetch,source
root=pathlib.Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self): super().__init__(); self.parts=[]; self.href=None; self.label=[]
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.href=dict(attrs).get('href'); self.label=[]
 def handle_data(self,data):
  if data.strip(): self.parts.append(data.strip())
  if self.href: self.label.append(data)
 def handle_endtag(self,tag):
  if tag=='a' and self.href:
   if re.fullmatch(r'\s*tickets\s*', ''.join(self.label),re.I): self.parts.append('\nTICKETURL:'+urllib.parse.urljoin(source,self.href)+'\n')
   self.href=None

def parse(html,today):
 p=Parser(); p.feed(html); text='\n'.join(p.parts); rows=[]
 blocks=re.split(r'(?m)(?=\b\d{2}\.\d{2}\.\d{4}\b)',text)
 for b in blocks:
  m=re.match(r'(\d{2}\.\d{2}\.\d{4})\s+Beginn:\s*(\d{1,2}:\d{2})\s+([^\n]+)\s+[^\n]+\s+\d{4}\s+([^\n]+)\s+Gerald Fleischhacker\s+Alter nicer Mann\s+TICKETS\s+TICKETURL:([^\s]+)',b,re.I)
  if not m: continue
  d,time,venue,city,url=m.groups(); date=datetime.datetime.strptime(d,'%d.%m.%Y').date(); u=urllib.parse.urlsplit(url)
  if date<today or u.scheme!='https' or not u.hostname or u.username or u.password: continue
  rows.append(dict(datum=date.isoformat(),uhrzeit=time.zfill(5),ort=city.strip(),spielstaette=venue.strip(),ticket_url=url,status='',quelle=source,link_geprueft='Ticketlink aus dem Programmkalender; Buchbarkeit nicht garantiert'))
 return rows

def norm(s): return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if c.isalnum() and not unicodedata.combining(c))
def key(t): return (t['datum'],t['uhrzeit'],norm(t['ort']))
def merge(old,new):
 result=list(old); keys={key(t) for t in old}
 for t in new:
  if key(t) not in keys: result.append(t); keys.add(key(t))
 return sorted(result,key=lambda t:(t['datum'],t['uhrzeit'],t['ort']))
def main():
 _,_,html=fetch(source); rows=parse(html,datetime.date.today())
 if not rows: raise RuntimeError('Keine eindeutig lesbaren Termine: Bestand bleibt unverändert')
 path=root/'termine.json'; data=json.loads(path.read_text()); old=data['termine']; new=merge(old,rows)
 if new!=old:
  data['termine']=new; path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print(f'{len(rows)} Quelltermine, {len(new)-len(old)} neu')
if __name__=='__main__': main()
