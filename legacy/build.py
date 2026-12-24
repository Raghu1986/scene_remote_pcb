"""Rebuild the baseline in an empty folder using EasyEDA Pro's bundled schema."""
import sqlite3, zipfile, json, uuid, itertools
from pathlib import Path
out=Path('AARNA-v8.eprj')
if out.exists(): raise SystemExit('Protecting existing project. Build in a clean directory.')
z=zipfile.ZipFile(r'C:\Program Files\easyeda-pro\resources\app\assets\db\example-projects.zip')
d=sqlite3.connect(':memory:')
d.deserialize(z.read('Example_Quick Start.eprj'))
q=d.execute
uid=lambda:uuid.uuid4().hex
project,sch,page,owner=uid()+uid(),uid(),uid(),uid()
for table in 'attributes components devices coppers resources texts'.split():
    q('delete from '+table)
pcb=uid()
base=q('select dataStr from documents where docType=3').fetchone()[0]
q("update users set uuid=?,username='local',nickname='Local',password=null,preference=null,avatar=null",(owner,))
q('update project_members set project_uuid=?,user_uuid=?',(project,owner))
q("update projects set uuid=?,name='AARNA-v8',owner_uuid=?,creator_uuid=?,boards=?,pcb_count=1",(project,owner,owner,json.dumps([dict(sch=sch,name='Scene Remote',pcb=pcb)])))
q("update schematics set uuid=?,project_uuid=?,sort=?",(sch,project,page))
ids=itertools.count(1)
def eid(): return 'e'+str(next(ids))
def encode(rows): return ''.join(json.dumps(r,separators=(',',':'))+'\n' for r in rows)
styles=[['LINESTYLE','st1',None,None,None,None],['FONTSTYLE','st2',*([None]*8),0,0],['FONTSTYLE','st3',*([None]*8),1,1]]
def attr(parent,k,v,x=None,y=None):
    return ['ATTR',eid(),parent,k,v,0,int(x!=None),x,y,0,'st2',0]
sheet=[['DOCTYPE','SCH','1.1'],['HEAD',dict(originX=0,originY=0,version='1.6.24.733bf2')],*styles]
def label(rows,x,y,s): rows.append(['TEXT',eid(),x,y,0,s,'st3',0])
def poly(rows,*pts): rows.append(['POLY',eid(),pts,0,'st1',0])
def symbol(name,ref,pins,box):
    sym,dev=uid(),uid()
    rows=[['DOCTYPE','SYMBOL','1.0'],['HEAD',dict(symbolType=2,originX=0,originY=0,version='0.13.0')],*styles,['PART',name+'.1',dict(BBOX=box)],attr('','Symbol',name),attr('','Designator',ref+'?')]
    for n,title,x,y in pins:
        p=eid()
        rows.extend([['PIN',p,1,0,x,y,20,180 if x>0 else 0,None,0,0,1],attr(p,'NAME',title),attr(p,'NUMBER',str(n)),attr(p,'Pin Type','IN')])
        if ref=='U': label(rows,35 if x>0 else -35,y,title)
    yield rows
    q("insert into components(uuid,title,display_title,description,ticket,docType,dataStr,project_uuid,owner_uuid,creator_uuid) values(?,?,?,'',1,2,?,?,?,?)",(sym,name.lower(),name,encode(rows),project,owner,owner))
    q("insert into devices(uuid,title,display_title,description,ticket,footprint_type,symbol_type,project_uuid,owner_uuid,creator_uuid) values(?,?,?,'',1,4,2,?,?,?)",(dev,name.lower(),name,project,owner,owner))
    for k,v in [('Symbol',sym),('Add into BOM','yes'),('Convert to PCB','yes')]:
        q('insert into attributes values(?,?,?)',(k,v,dev))
    def place(tag,x,y,h):
        p=eid()
        sheet.extend([['COMPONENT',p,name+'.1',x,y,0,0,{},0],attr(p,'Device',dev),attr(p,'Designator',tag,x-12,y+h),attr(p,'Unique ID','gge'+p),attr(p,'Name',name)])
    yield place
def wire(net,*segments):
    w=eid()
    sheet.extend([['WIRE',w,segments,'st1',0],attr(w,'NET',net)])
gp=[10,11,12,13,14,0]
pins=[(n,t,-80,120-i*30) for i,(n,t) in enumerate(zip([1,2,3,5,6,7,8,9,15],['5V','GND','3V3','IO1','IO2','IO3','IO4','IO5','IO22']))]
pins.extend((n,t,80,120-i*30) for i,(n,t) in enumerate(zip([10,11,12,13,14,4,16,17,18],['IO'+str(g) for g in gp]+['IO25','RX','TX'])))
u=symbol('H2-Zero','U',pins,[-80,-140,80,140])
r=next(u)
poly(r,-60,140,60,140,60,-140,-60,-140,-60,140)
next(u)('U1',200,300,164)
sw=symbol('Momentary-NO','SW',[(1,'A',-40,0),(2,'B',40,0)],[-40,-5,40,20])
r=next(sw)
poly(r,-20,0,15,12)
poly(r,20,0,16,0)
poly(r,0,8,0,17)
poly(r,-9,17,9,17)
place=next(sw)
ground=[[120,390,80,390],[80,390,80,120],[80,120,560,120]]
for i,g in enumerate(gp):
    y=420-i*30
    place('SW'+str(i+1),460,y,24)
    wire('GPIO'+str(g),[280,y,420,y])
    label(sheet,350,y+9,'GPIO'+str(g))
    ground.extend([[500,y,560,y],[560,y,560,y-30 if i<5 else 120]])
wire('GND',*ground)
label(sheet,560,108,'GND')
for x,y,t in [(320,530,'AARNA    /    SCENE REMOTE    +    BREEZE V8                                      REV A'),(200,485,'Waveshare ESP32-H2-Zero'),(440,485,'Normally open   /   active low'),(416,213,'FRONT     1   2'),(416,193,'                3   4'),(416,173,'                5   6'),(320,78,'USB-C on U1 powers this prototype. Internal pull-ups enabled.'),(320,53,'CR2032 supply pending validation. Leave battery disconnected.')]:
    label(sheet,x,y,t)
q("update documents set uuid=?,project_uuid=?,schematic_uuid=?,dataStr=?,display_title='Scene Remote' where docType=1",(page,project,sch,encode(sheet)))
exec(Path(__file__).with_name('layout.py').read_text())
d.commit()
q('vacuum')
assert q('pragma integrity_check').fetchone()==('ok',)
out.write_bytes(d.serialize())
Path('SceneRemote.esch').write_text(encode(sheet),encoding='utf8')

