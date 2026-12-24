# Coordinates in mm from the front upper left. USB faces the short edge.
def m(v): return round(v/0.0254,5)
def xy(x,y): return [m(x),m(-y)]
board=[a for a in map(json.loads,base.splitlines()) if a[0] in 'DOCTYPE CANVAS LAYER LAYER_PHYS ACTIVE_LAYER RULE_TEMPLATE RULE PRIMITIVE SILK_OPTS PREFERENCE'.split()]
board.extend(['NET',net,None,None,1,None,0,None] for net in ['GND']+['GPIO'+str(g) for g in gp])
board.append(['POLY',eid(),0,'',11,4,['R',0,0,m(44),m(96),0,0],1])
for x in [4,40]:
    for y in [4,92]:
        board.append(['FILL',eid(),0,'',12,1,0,[['CIRCLE',*xy(x,y),m(1.6)]],1])
def text(x,y,s,h=1.2):
    board.append(['STRING',eid(),0,3,*xy(x,y),s,'Arial',m(h),m(.16),0,0,3,0,0,0,0,0])
def route(net,layer,*pts):
    for a,b in zip(pts,pts[1:]):
        board.append(['LINE',eid(),0,net,layer,*xy(*a),*xy(*b),m(.3),0])
attrs={(a[2],a[3]):a[4] for a in sheet if a[0]=='ATTR'}
def footprint(name,tag,pads,w,h):
    dev=next(attrs[a[1],'Device'] for a in sheet if a[0]=='COMPONENT' and attrs[a[1],'Designator']==tag)
    fp=uid()
    rows=[['DOCTYPE','FOOTPRINT','1.3']]+[a for a in board if a[0]=='LAYER']
    rows.append(['POLY',eid(),0,'',3,6,['R',*xy(-w/2,-h/2),m(w),m(h),0,0],0])
    padids={}
    for n,x,y in pads:
        p=padids[n]=eid()
        rows.append(['PAD',p,0,'',12,str(n),*xy(x,y),0,['ROUND',m(1.05),m(1.05)],['ELLIPSE',m(1.85),m(1.85)],[],0,0,0,1,0,None,None,None,None,0,None,None,None,None,[]])
    q("insert into components(uuid,title,display_title,description,ticket,docType,dataStr,project_uuid,owner_uuid,creator_uuid) values(?,?,?,'',1,4,?,?,?,?)",(fp,name.lower(),name,encode(rows),project,owner,owner))
    q("insert into attributes values('Footprint',?,?)",(fp,dev))
    def place(tag,x,y,nets,side=1):
        ref=next(a[1] for a in sheet if a[0]=='COMPONENT' and attrs[a[1],'Designator']==tag)
        c=eid()
        board.append(['COMPONENT',c,0,side,*xy(x,y),0,{'Name':'','Unique ID':attrs[ref,'Unique ID']},0])
        for key,value in [('Device',dev),('Designator',tag)]:
            board.append(['ATTR',eid(),0,c,3 if side==1 else 4,*xy(x-2,y+h/2+2),key,value,0,int(key=='Designator'),'default',45,6,0,0,3,int(side==2),0,0,0,0])
        for n,p in padids.items():board.append(['PAD_NET',c,str(n),nets.get(n,''),p])
    return place
module=footprint('H2-Zero-2x9-DRAFT','U1',[(i+1,-7.62,(i-4)*2.54) for i in range(9)]+[(18-i,7.62,(i-4)*2.54) for i in range(9)],18,23.5)
module('U1',22,12.7,{2:'GND',4:'GPIO0',**{n:'GPIO'+str(n) for n in range(10,15)}},2)
button=footprint('SW-2P-5.08-DRAFT','SW1',[(1,-2.54,0),(2,2.54,0)],7.6,6)
for i,g in enumerate(gp):
    x,y=12+20*(i%2),32+22*(i//2)
    button('SW'+str(i+1),x,y,{1:'GPIO'+str(g),2:'GND'})
for i,x in enumerate([9.46,6,3]):
    g=10+2*i
    y=22.86-i*5.08
    end=32+22*i
    pts=[(14.38,y),(x,y),(x,end)]
    if i:pts.append((9.46,end))
    route('GPIO'+str(g),1,*pts)
route('GPIO11',2,(14.38,20.32),(17,20.32),(17,15),(27,15),(27,29.54),(29.46,32))
route('GPIO13',2,(14.38,15.24),(14.38+1.62,13.62),(28.25,13.62),(28.25,16.51),(32,16.51),(32,51.46),(29.46,54))
route('GPIO0',2,(29.62,10.16),(38,10.16),(38,68),(30,76),(29.46,76))
route('GND',1,(29.62,5.08),(34.54,5.08),(34.54,28),(34.54,32),(34.54,54),(34.54,76))
route('GND',1,(34.54,28),(14.54,28),(14.54,32),(14.54,54),(14.54,76))
text(16,86,'AARNA',2)
text(13,90,'SCENE REMOTE   v8')
text(18,5,'USB-C')
q("update documents set uuid=?,project_uuid=?,dataStr=?,image=null where docType=3",(pcb,project,encode(board)))
Path('SceneRemote.epcb').write_text(encode(board),encoding='utf8')

