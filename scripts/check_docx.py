from pathlib import Path
import sys,re,zipfile,xml.etree.ElementTree as ET
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
for arg in sys.argv[1:]:
 f=Path(arg)
 with zipfile.ZipFile(f) as ar:
  assert ar.testzip() is None
  x=ET.fromstring(ar.read('word/document.xml'))
 def items(tag):return x.findall('.//'+tag,ns)
 lines=[''.join(t.text or '' for t in p.findall('.//w:t',ns)) for p in items('w:p')];bad=[]
 for cn,en in [('图','Figure'),('表','Table')]:
  ids=lambda tag:[m[1] for t in lines if (m:=re.match('^'+tag+r'\s*(\d+-\d+)\s',t)) and len(t)<110]
  # narrative paragraphs may also start with a reference; keep only paired caption paragraphs
  pairs=[(a,b) for a,b in zip(lines,lines[1:]) if a.startswith(cn+' ') and b.startswith(en+' ')]
  if len(pairs)!=len(ids(en)):bad.append('题注缺配对 '+cn)
  if len(set(ids(en)))!=len(ids(en)):bad.append('题注重号 '+en)
  for a,b in pairs:
   if a.split()[1]!=b.split()[1]:bad.append(a+' / '+b)
 if any('$' in a or '\\frac' in a or chr(0xFFFD) in a for a in lines):bad.append('检查公式残留或乱码')
 if len(items('w:drawing'))!=len([s for s in lines if s.startswith('Figure ')]):bad.append('插图与英文图题数量不同')
 for tab in items('w:tbl'):
  if tab.find('w:tblPr/w:tblBorders',ns) is None:bad.append('检查表格边线')
 print(f.name,'图',len(items('w:drawing')),'表',len(items('w:tbl')),'公式',len(items('m:oMath')),bad or '结构检查通过；仍需逐页目检')
