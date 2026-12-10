import unittest,datetime
from sync import parse,merge
class Tests(unittest.TestCase):
 def test_import(self):
  html='<div>So, 13.12.2026</div><div>Beginn: 19:45</div><a href="/venue">Casanova</a><div>Dorotheergasse 6-8</div><div>1010 Wien</div><a href="/artist">Gerald Fleischhacker</a><div>Alter nicer Mann</div><a href="https://example.org/ticket">TICKETS</a>'
  rows=parse(html,datetime.date(2026,11,24)); self.assertEqual(len(rows),1); self.assertEqual(rows[0]['ort'],'Wien'); self.assertEqual(len(merge(rows,rows)),1); self.assertEqual(parse(html.replace('Alter nicer Mann','Anderes Programm'),datetime.date(2026,11,24)),[]); self.assertEqual(parse(html,datetime.date(2027,1,1)),[])
if __name__=='__main__': unittest.main()
