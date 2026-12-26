"""Rev J native EasyEDA preview solids. Close EasyEDA before regenerating."""
from pathlib import Path
import json
p=Path(__file__).parent/'AARNA-v8-SMD/pcb/pcb.epcb2'
lines=[s for s in p.read_text(encoding='utf8').splitlines() if not (s.startswith('{"type":"SHELL"') and ('4dc89feeee676ffa' in s or 'aabbdd00' in s))]
def mm(x):return round(x/.0254,5)
def j(x):return json.dumps(x,separators=(',',':'))
layer=54
n=0
def solid(path,z,h,c):
 global n
 n+=1
 i='aabbdd00%08x'%n
 a=dict(layer=layer,overrideHeight=round((h+z)/.254,5),standoffHeight=round(z/.254,5),entityColor='#'+c)
 lines.append(j(dict(type='SHELL',ticket=26000+n,id=i))+'||'+j(dict(index=i,locked=True,attrs=a,path=[path],shellType='3D Body'))+'|')
def box(x,y,w,d,z,h,c,r=0):solid(['R',mm(x-w/2),mm(-y+d/2),mm(w),mm(d),0,mm(r)],z,h,c)
def disc(x,y,r,z,h,c):solid(['CIRCLE',mm(x),mm(-y),mm(r)],z,h,c)
metal='c2c6c9'; dark='242830'; gold='e8b954'; ivory='fff4de'
# SW1 to SW6
for y in (34,56,78):
 for x in (12,32):
  for dx in (-2.25,2.25):box(x+dx,y,.7,9,0,.25,metal)
  box(x,y,6,6,.24,2.86,dark,.3)
  box(x,y,5.9,5.9,3.1,.3,metal,.35)
  for dx in (-2.27,2.27):
   for dy in (-2.27,2.27):disc(x+dx,y+dy,.23,3.4,.12,dark)
  disc(x,y,1.85,3.4,.17,'53545a')
  disc(x,y,1.65,3.57,.93,'b82a22')
# U1
box(22,12.7,18,23.5,.08,1.12,'124a83',.3)
for x in (13.45,30.55):
 for k in range(1,10):
  y=2.54*k
  box(x,y,1.58,1.27,1.2,.06,gold,.2)
  disc(x,y,.4,1.26,.03,'713f13')
  disc(x,y,.29,1.29,.03,dark)
box(22,2.55,9,7.45,1.2,3.1,metal,.32)
box(22,-1.13,9,.32,1.2,3.18,'ebebee')
for x in (18.1,25.9):
 box(x,9.15,3.5,3,1.2,1.25,metal,.22)
 disc(x,9.15,1,2.45,.68,dark)
box(22,9.15,2,2,1.2,.95,ivory)
disc(22,9.15,.75,2.15,.05,'eac974')
for t in range(7):
 for x in [19,25]:box(x,13.2+t*.75,.45,.31,1.2,.25,metal)
 for y in [12.45,18.45]:box(19.75+t*.75,y,.31,.45,1.2,.25,metal)
box(22,15.45,5.7,5.7,1.2,.92,dark,.15)
disc(19.86,13.24,.25,2.12,.04,'676971')
box(16.7,16.8,2.5,3.1,1.2,.86,metal,.34)
for x in (16.7,27.3):
 for y in (12.2,13.5,14.8,19.5):
  box(x,y,1.65,.78,1.2,.54,metal)
  box(x,y,.96,.8,1.74,.05,'a7845a')
box(22,23.35,6.4,1.9,1.2,1.03,ivory)
box(22,23.35,3.6,1.92,2.23,.04,'99372a')
# C1 Follon EFVH6R3ADA222M12E0, negative stripe
layer=55
box(22.5,44,13,13,0,.6,dark,.6)
disc(22.5,44,6.25,.6,12.9,metal)
box(17.7,44,1.3,5,13.5,.02,dark)
box(17.7,44,.85,.24,13.52,.02,ivory)
layer=54
box(8.7,7.62,1.6,.8,0,.76,metal)
box(8.7,7.62,1,.81,.02,.78,'ba905b')
# SW7 Shou Han MINI MSK12CO2, shown OFF
box(22,93.85,5.4,3.3,.1,1.25,dark,.12)
box(22,93.85,5.4,3.3,1.35,.15,metal)
box(22.5,96.25,1.65,1.5,.25,.9,ivory)
for x in (21,22,23):box(x,92.2,.35,1.15,0,.18,metal)
for x in (19.25,24.75):
 for y in (92.9,95.1):box(x,y,.8,.55,0,.18,metal)
# BT1 BS-8 and installed cell
layer=55
box(22.9,65,23.8,15.7,0,1.2,dark,3)
box(13.65,65,4.5,2.4,0,.22,gold)
box(34.825,65,3.05,3.4,0,.22,gold)
box(33.7,65,2.2,12,1.2,3.8,dark,.65)
box(32.2,65,2.6,3.1,4.48,.26,gold)
for a in (-1,1):box(14.1,65+a*6,3,3.6,1.2,3.8,dark,.5)
disc(22,65,10,1.2,3.2,metal)
disc(22,65,9.4,4.4,.04,'d3d6da')
for w,d in [(3,.38),(.38,3)]:box(22,65,w,d,4.44,.04,'616369')
p.write_text('\n'.join(lines)+'\n',encoding='utf8')
print(n)
