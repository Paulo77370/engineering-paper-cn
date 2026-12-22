from pathlib import Path
import re,subprocess,shutil,copy,os,io
from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE as ST
from docx.enum.text import WD_TAB_ALIGNMENT as TA
from docx.enum.table import WD_TABLE_ALIGNMENT as TB
from lxml import etree as ET
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parent.parent
raw=(ROOT/'example/source.txt').read_text(encoding='utf8');lines=raw.splitlines();eqs=[ln[1:] for ln in lines if ln.startswith('=')]+[q for ln in lines if ln.startswith('/') for q in re.findall(r'\$(.*?)\$',ln)];bundled=ROOT/'tools/pypandoc/files/pandoc.exe';cmd=str(bundled) if bundled.exists() else 'pandoc';s=subprocess.run([cmd,'-f','markdown','-t','docx','-o','-'],input='\n\n'.join('$'+q+'$' for q in eqs).encode(),stdout=subprocess.PIPE,check=True);xml=ET.fromstring(ZipFile(io.BytesIO(s.stdout)).read('word/document.xml'));objs=list(xml.iter(qn('m:oMath')));assert len(objs)==len(eqs),(len(objs),len(eqs));math=dict(zip(eqs,objs))
def em(e,tag,**kw):
 c=E('w:'+tag);e.append(c)
 for k,v in kw.items():c.set(qn('w:'+k),str(v))
 return c
def font(r,sz,cn='宋体',bold=False):
 r.font.name='Times New Roman';r.font.size=Pt(sz);r.font.bold=bold;r.font.color.rgb=RGBColor(0,0,0);f=r._element.get_or_add_rPr().rFonts;f.set(qn('w:eastAsia'),cn)
def sty(name,sz,lead,align=3,ind=0,cn='宋体',keep=False):
 st=d.styles[name] if name in d.styles else d.styles.add_style(name,ST.PARAGRAPH);font(st,sz,cn);f=st.paragraph_format;f.space_before=f.space_after=Pt(0);f.alignment=align;f.first_line_indent=Pt(ind);f.line_spacing=Pt(lead) if lead else 1.0;f.keep_with_next=keep;f.widow_control=True;em(st._element.get_or_add_pPr(),'snapToGrid',val='0');return st
def init():
 global d,sec
 d=Document();sec=d.sections[0];sec.page_width=Mm(210);sec.page_height=Mm(297);sec.left_margin=sec.right_margin=Mm(31.7);sec.top_margin=Mm(25);sec.bottom_margin=Mm(24);sec.header_distance=Mm(14.6);sec.footer_distance=Mm(16)
 sty('Normal',12,20,3,24);sty('Heading 1',17,30,1,0,'黑体',True);sty('Heading 2',15,26,0,0,'黑体',True);sty('Heading 3',14,25,0,0,'黑体',True)
 for i in [1,2,3]:
  st=d.styles[f'Heading {i}'];f=st._element.rPr.rFonts
  for a in list(f.attrib):
   if 'theme' in a.lower():del f.attrib[a]
  st.paragraph_format.space_after=Pt(4);st.paragraph_format.space_before=Pt(3)
 sty('题注中文',10.5,16,1,keep=True);sty('题注英文',10.5,16,1);sty('表格文字',10.5,19,1);sty('引文',10.5,15,0);sty('图面',10.5,0,1,keep=True);sty('页标',9,13,1);sty('资料标题',12,20,0,0,'黑体',True);s=sty('公式行',12,0,0);ff=s.paragraph_format;ff.tab_stops.add_tab_stop(Mm(73.3),TA.CENTER);ff.tab_stops.add_tab_stop(Mm(146.5),TA.RIGHT);ff.space_before=ff.space_after=Pt(4)
 p=sec.header.paragraphs[0];p.style='页标';p.add_run('电气工程论文排版示例');em(em(p._p.get_or_add_pPr(),'pBdr'),'bottom',val='single',sz=4,space=2,color='000000');p=sec.footer.paragraphs[0];p.style='页标';em(p._p,'fldSimple',instr='PAGE');return d
def para(txt,style='Normal'):
 global br
 p=d.add_paragraph(txt,style)
 if br:p.paragraph_format.page_break_before=True;br=False
 return p
def save():
 d.save('example.docx')
def table(data):
 tab=d.add_table(rows=len(data),cols=len(widths));tab.autofit=False;tab.alignment=TB.CENTER;bord=em(tab._tbl.tblPr,'tblBorders')
 for x in ['top','bottom','insideV','insideH','left','right']:em(bord,x,val='single' if x in ('top','bottom') else 'nil',sz=12,color='000000')
 for col,w in zip(tab.columns,widths):col.width=Mm(w)
 for k,row in enumerate(tab.rows):
  pr=row._tr.get_or_add_trPr();em(pr,'cantSplit');
  if not k:em(pr,'tblHeader')
  for c,w,q in zip(row.cells,widths,data[k]):
   c.width=Mm(w);p=c.paragraphs[0];p.style='表格文字';p.paragraph_format.keep_with_next=k<len(data)-1
   if not k:em(em(c._tc.get_or_add_tcPr(),'tcBorders'),'bottom',val='single',sz=6,color='000000')
   if q.startswith('$'):p._p.append(copy.deepcopy(math[q[1:-1]]))
   else:p.add_run(q)
ch=0
for n,line in enumerate(lines):
 if not line:continue
 a,q=line[0],line[1:]
 if a=='@':
  if ch:save()
  ch=int(q[0]);br=False;idx=0;init();para(q,'Heading 1')
 elif a=='%':br=True
 elif a=='#':para(q.lstrip('#'),'Heading 3' if q.startswith('#') else 'Heading 2')
 elif a=='!':
  num,cn,en,w=q.split('|');p=para('','图面');p.paragraph_format.space_before=Pt(4);p.add_run().add_picture(str(Path('图件')/(num+'.png')),width=Mm(float(w)));para('图 '+num+' '+cn,'题注中文');para('Figure '+num+' '+en,'题注英文').paragraph_format.space_after=Pt(3)
 elif a==':':
  num,cn,en,x=q.split('|');widths=list(map(float,x.split(',')));para('表 '+num+' '+cn,'题注中文');para('Table '+num+' '+en,'题注英文').paragraph_format.keep_with_next=True;data=[]
  for s in lines[n+1:]:
   if s.startswith('/'):data.append(s[1:].split('|'))
   else:break
  table(data)
 elif a=='/':continue
 elif a=='=':
  idx+=1;p=para('','公式行');p.add_run('\t');p._p.append(copy.deepcopy(math[q]));p.add_run(f'\t（{ch}.{idx}）')
 elif a=='~':para(q,'资料标题')
 elif a==';':para(q,'引文')
 else:para(line)
save()
