from pathlib import Path
import numpy as np,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Polygon,Circle,FancyBboxPatch,Arc
from matplotlib.font_manager import FontProperties
from PIL import Image
mpl.rcParams.update({'font.family':['Times New Roman','SimSun'],'font.size':10,'mathtext.fontset':'stix','svg.fonttype':'path','pdf.fonttype':42,'axes.unicode_minus':False})
D=Path('图件');D.mkdir(exist_ok=True);K='#111111';R='#c5141e';G='#888888';B='#234f83'
def init(w,h):
 global ax,fig
 fig=plt.figure(figsize=(w/25.4,h/25.4));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,w),ylim=(h,0));ax.axis('off')
def t(x,y,s,size=10,c=K):ax.text(x,y,s,fontsize=size,color=c,ha='center',va='center',zorder=8)
def l(*ps,c=K,w=.78,ls='-',z=2):ax.plot(*zip(*ps),color=c,lw=w,ls=ls,solid_capstyle='round',zorder=z)
def arrow(*ps,c=K,w=.8,k=2.4):
 l(*ps,c=c,w=w,z=4);b=np.array(ps[-1]);u=b-ps[-2];u=u/np.linalg.norm(u);v=np.array([-u[1],u[0]])*.35;ax.add_patch(Polygon([b,b-k*(u+v),b-k*(u-v)],fc=c,ec=c,lw=.35,zorder=6))
def dot(x,y,c=K):ax.add_patch(Circle((x,y),.64,fc=c,ec=c,lw=.3,zorder=7))
def box(x,y,w,h,s='',fs=10,dash=False,end=False):
 a=(x-w/2,y-h/2);kw=dict(fc='none',ec=K,lw=.78,ls=(0,(5,3)) if dash else '-')
 ax.add_patch(FancyBboxPatch(a,w,h,boxstyle=f'round,pad=0,rounding_size={h/2}',**kw) if end else Rectangle(a,w,h,**kw));t(x,y,s,fs)
def save(name):
 for ext in ['png','svg','pdf']:fig.savefig(D/(name+'.'+ext),dpi=500,facecolor='white')
 plt.close(fig)
def cap(x,y,h=3.0):
 for i in [-1,1]:l((x-h,y+i*.78),(x+h,y+i*.78))
def coil(x,y):
 a=np.linspace(np.pi,2*np.pi,40)
 for i in range(4):l(*zip(x+1.6+3.2*i+1.6*np.cos(a),y+1.65*np.sin(a)))
def ig(x,y,num,ori=0,active='',scale=1,lab=True):
 # local collector (0,-5), emitter (0,+5); antiparallel diode on right
 def p(u,v):
  a,b=[(u,v),(v,-u),(-v,u)][ori];return x+a*scale,y+b*scale
 cq=R if active=='q' else G if active=='d' else K;cd=R if active=='d' else G if active=='q' else K;common=R if active else K
 def f(*pairs,c=cq,w=.78):l(*(p(*a) for a in pairs),c=c,w=1.25 if c==R else w)
 for j in (-1,1):
  f((0,5*j),(0,3.7*j),c=common);f((0,3.7*j),(3.1,3.7*j),(3.1,1.15*j),c=cd)
 f((0,-3.7),(0,-2.3),(-2,-1));f((-2,-2.6),(-2,2.6),w=1.15);f((-2,1),(0,2.3),(0,3.7));f((-2.85,-2.2),(-2.85,2.2),c=K);f((-4.6,0),(-2.85,0),c=K)
 ax.add_patch(Polygon([p(-1.55,1.06),p(-2,1.75),p(0,2.32)],fc=cq,ec=cq,lw=.45,zorder=3));ax.add_patch(Polygon([p(1.98,1.15),p(4.22,1.15),p(3.1,-1.15)],fc='white',ec=cd,lw=.85,zorder=3));f((1.88,-1.15),(4.32,-1.15),c=cd)
 if lab:
  if not ori: q=(x-6.2*scale,y-2.9*scale);d=(x+7*scale,y)
  else:q=(x,y+6.55*scale);d=(x,y-6.55*scale)
  t(*q,'$Q_{'+num+'}$',9.5,cq);t(*d,'$D_{'+num+'}$',9.5,cd)
def pair(x,y,mode='',s=1):
 # common emitter Q2 points right and Q3 points left; mirrored labels shifted for Q3
 ig(x,y,'2',1,'q' if mode=='+' else 'd' if mode=='-' else '',s,False);ig(x+13*s,y,'3',2,'d' if mode=='+' else 'q' if mode=='-' else '',s,False)
 for j in [0,1]:
  for k,q in enumerate(['Q','D']):t(x+j*13*s,y+(1 if j==k else -1)*6.6*s,'$'+q+'_'+str(j+2)+'$',9,R if mode and ((mode=='+')==(j==k)) else K)
 l((x+5*s,y),(x+8*s,y),c=R if mode else K,w=1.25 if mode else .78)
def phase(x,y,mode='',s=1):
 def p(a,b):return x+s*a,y+s*b
 co=R if mode in ['P+','P-'] else K;cm=R if mode in ['O+','O-'] else K
 for j in [-1,1]:
  c=co if j<0 else K;w=1.25 if c==R else .78
  l(p(0,0),p(0,10*j));l(p(0,20*j),p(0,24*j));l(p(0,24*j),p(37,24*j),p(37,17*j),c=c,w=w);l(p(37,7*j),p(37,0),c=c,w=w);cap(*p(0,9.99*j),2.4*s)
  # cover terminal lines to leave a real gap between capacitor plates
  ax.add_patch(Rectangle(p(-2.55,10*j-.68),5.1*s,1.36*s,fc='white',ec='none',zorder=4));l(p(0,10*j),p(0,20*j),c=K)
  t(*p(-2.6,23*j),'P' if j<0 else 'N',9);ig(*p(37,12*j),'1' if j<0 else '4',0,('q' if mode=='P+' else 'd' if mode=='P-' else '') if j<0 else '',s)
 t(*p(-2.6,0),'O',9);l(p(0,0),p(6,0),c=cm,w=1.3 if cm==R else .78);pair(*p(11,0),mode[1] if cm==R else '',s);l(p(29,0),p(37,0),c=cm,w=1.3 if cm==R else .78);dot(*p(0,0));dot(*p(37,0));
 if mode:arrow(*( [p(37,0),p(46,0)] if mode[1]=='+' else [p(46,0),p(38,0)]),c=R,w=1.3,k=2);t(*p(44,-3.7),'$i_a$',9,R)
 else:l(p(37,0),p(46,0));t(*p(45,-3),'$a$')
# three independent legs
init(145,74)
for y in (4,70):l((13,y),(123,y))
for j,y in enumerate([25,37,49]):
 x=80+21.5*j;l((13,y),(27,y));dot(13,y);ig(31,y,'',1,scale=.8,lab=False);ig(47,y,'',2,scale=.8,lab=False);l((35,y),(43,y));l((51,y),(141,y));dot(x,y);t(142,y-2.8,'$'+('abc'[j])+'$');l((x,4),(x,10));ig(x,15,'1'+('abc'[j]));l((x,20),(x,54));ig(x,59,'4'+('abc'[j]));l((x,64),(x,70));dot(x,4);dot(x,70);t(23,y-3.6,'$Q_{2'+('abc'[j])+'}$',8.5);t(55,y-3.6,'$Q_{3'+('abc'[j])+'}$',8.5)
for y in [14,60]:cap(13,y);t(6,y,'$C_1$' if y==14 else '$C_2$');
for a,b in [(4,13.22),(14.78,59.22),(60.78,70)]:l((13,a),(13,b))
for y,q in [(4,'P'),(37,'O'),(70,'N')]:t(8,y,q)
box(39,37,44,37,dash=True);t(39,60,'双向支路',9);save('2-1')
init(142,68);phase(8,34,'',1.25);t(16,21.5,'$C_1$');t(16,46.5,'$C_2$');t(30,29,'$M$');dot(30,34)
for j,v in enumerate([[1,0,0],[1,1,1],[0,0,1],[0,0,0]]):
 y=14+13*j;t(73,y-3,'$g_'+str(j+1)+'$');l((78,y),(139,y),w=.45);l((78,y),(78,y-7));l((78,y-6*v[0]),(96,y-6*v[0]),(96,y-6*v[1]),(117,y-6*v[1]),(117,y-6*v[2]),(137,y-6*v[2]),w=1.15)
for x in [96,117]:l((x,6),(x,56),ls='--',w=.5)
for x,s in zip([86,106,127],['P','死区','O']):t(x,61,s)
save('2-2')
init(146,114)
for j,h in enumerate([['P+','O+','O+'],['P-','P-','O-']]):
 for k,m in enumerate(h):phase(5+48*k,29+56*j,m,.91)
 t(73,55+56*j,('(a)  $i_a>0$' if j==0 else '(b)  $i_a<0$'),9)
for x,q in zip([24,72,120],['I    P','II    死区','III    O']):t(x,3,q,9)
save('2-3')
# electrical + control combined
init(145,83);box(14,17,23,24,'电池簇\n与保护');box(43,17,20,24,'T 型桥\nDC/AC');l((25.5,11),(33,11));l((25.5,23),(33,23));box(134,17,17,24,'三相\n负载');
for i in range(3):
 y=9+8*i;x=87+8*i;l((53,y),(70,y));coil(70,y);l((82.8,y),(125.5,y));dot(x,y);l((x,y),(x,31.22));cap(x,32,2.25);l((x,32.78),(x,37))
l((87,37),(103,37));dot(95,37);t(76,3,'$L$');t(109,32,'$C$');t(108,37,'$n$');box(62,17,4,22,dash=True);box(116,17,4,22,dash=True)
for x,var in [(62,'i_L'),(116,'v_o')]:
 arrow((x,28),(x,43));t(x+5,36,'$'+var+'$');box(x,48,15,10);l((x-7.5,53),(x+7.5,43));t(x-3.5,46,'abc',8);t(x+3.4,50,'dq',8)
box(89,67,31,12,'电压、电流环');box(43,67,26,12,'调制与驱动');arrow((62,53),(62,59),(78,59),(78,61));arrow((116,53),(116,59),(100,59),(100,61));arrow((73.5,67),(56,67));arrow((43,61),(43,29));t(65,71,'$u^*_{dq}$');t(32,45,'驱动脉冲',9);box(130,67,24,12,'电压给定');arrow((118,67),(104.5,67));t(111,71,'$v^*$',9);t(75,79,'$\\theta=\\int 2\\pi f^*\\,dt$',9);t(102,79,'（两组变换共用）',9);save('1-1')
# closed loop
init(145,59)
for x in (15,56):
 ax.add_patch(Circle((x,22),3.2,fill=False,lw=.8));t(x,22,'$\\Sigma$',9);t(x-4,17.5,'+',11);t(x+4,27,'−',11)
for x,w,s in [(34,18,'$G_v(s)$'),(75,18,'$K_i$'),(100,20,'$1/(Ls)$'),(131,20,'$1/(Cs)$')]:box(x,22,w,11,s,11)
for x,X in [(1,11.8),(18.2,25),(43,52.8),(59.2,66),(84,90),(110,121)]:arrow((x,22),(X,22),k=2)
t(6,17,'$v^*$');t(48,17,'$i^*$');t(115,17,'$i_L$');dot(115,22);arrow((115,22),(115,40),(56,40),(56,25.2));l((141,22),(144,22));arrow((144,22),(144,52),(15,52),(15,25.2));t(140,15,'$v$');t(85,36,'电流反馈');t(84,48,'电压反馈');box(84,23,67,39,dash=True);t(86,8,'电流内环',9);save('1-2')
# flowchart
init(142,84)
for x,y,w,h,q in [(33,6,22,8,'开始'),(33,21,52,9,'给定负载范围与母线电压'),(33,37,52,9,'选择滤波参数和环路带宽'),(33,53,52,9,'计算增益，仿真第 k 个工况'),(107,9,51,10,'计算偏差和恢复时间'),(107,49,51,9,'保存参数与测试条件'),(107,65,22,8,'结束')]:box(x,y,w,h,q,9.3,end=w==22)
for x,y,q in [(33,71,'还有工况？'),(107,29,'满足指标？')]:l((x-19,y),(x,y-8),(x+19,y),(x,y+8),(x-19,y));t(x,y,q,9)
for x,y,Y in [(33,10,16.5),(33,25.5,32.5),(33,41.5,48.5),(33,57.5,63),(107,14,21),(107,37,44.5),(107,53.5,61)]:arrow((x,y),(x,Y),k=1.9)
arrow((14,71),(2,71),(2,53),(7,53));t(9,67,'是',9);t(14,61,'$k\\leftarrow k+1$',9);arrow((52,71),(66,71),(66,9),(81.5,9));t(58,67,'否');arrow((126,29),(138,29),(138,81),(73,81),(73,37),(59,37));t(132,25,'否');t(112,41,'是');t(106,77,'重选参数，重置 k = 1',9);save('3-3')
# single phase filter
init(140,50);ax.add_patch(Circle((12,25),7,fill=False,lw=.8));a=np.linspace(-np.pi,np.pi,40);l(*zip(12+1.35*a,25+2*np.sin(a)));l((12,18),(12,9),(33,9));arrow((21,9),(28,9));t(25,4,'$i_L$');coil(33,9);l((45.8,9),(53,9));box(60,9,14,4);t(39,4,'$L$');t(60,4,'$r$');l((67,9),(125,9),(125,18));box(125,25,4,14);l((125,32),(125,42),(12,42),(12,32));t(133,25,'$R_o$');dot(81,9);dot(81,42);l((81,9),(81,24.22));cap(81,25);l((81,25.78),(81,42));t(74,25,'$C$');arrow((91,9),(103,9));t(97,4,'$i_o$');arrow((104,15),(104,36));t(110,25,'$v$');t(3,25,'$u$');t(81,46,'$n$');save('3-1')
