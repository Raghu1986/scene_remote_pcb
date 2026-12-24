import sqlite3,json
from pathlib import Path
db=sqlite3.connect(Path(__file__).with_name('AARNA-v8.eprj').as_uri()+'?mode=ro',uri=True)
q=db.execute
assert q('pragma integrity_check').fetchone()==('ok',)
def read(data):return [json.loads(line) for line in data.splitlines() if line.strip()]
sheet=read(q('select dataStr from documents where docType=1').fetchone()[0])
def attrs(rows):return {(r[2],r[3]):r[4] for r in rows if r[0]=='ATTR'}
a=attrs(sheet)
nets={tuple(pt):a[r[1],'NET'] for r in sheet if r[0]=='WIRE' for s in r[2] for pt in (s[:2],s[2:])}
parts={}
for r in sheet:
    if r[0]!='COMPONENT':continue
    name=a[r[1],'Designator']
    rows=read(q("select dataStr from components join attributes on components.uuid=attributes.value where key='Symbol' and device_uuid=?",(a[r[1],'Device'],)).fetchone()[0])
    pins=attrs(rows)
    parts[name]={pins[p[1],'NAME']:nets.get((p[4]+r[3],p[5]+r[4])) for p in rows if p[0]=='PIN'}
assert parts['U1']['GND']=='GND'
for i,g in enumerate([10,11,12,13,14,0],1):
    assert parts['SW'+str(i)]==dict(A='GPIO'+str(g),B='GND')
    assert parts['U1']['IO'+str(g)]=='GPIO'+str(g)
print(parts)
pcb=read(q('select dataStr from documents where docType=3').fetchone()[0])
devices={r[3]:r[8] for r in pcb if r[0]=='ATTR' and r[7]=='Device'}
pn={(r[1],r[2]):r[3] for r in pcb if r[0]=='PAD_NET'}
def point(x,y):return complex(round(x*.0254,3),round(-y*.0254,3))
pads=[]
for r in pcb:
    if r[0]!='COMPONENT':continue
    fp=read(q("select dataStr from components join attributes on components.uuid=attributes.value where key='Footprint' and device_uuid=?",(devices[r[1]],)).fetchone()[0])
    for p in fp:
        if p[0]!='PAD':continue
        pos=point(r[4]+(-1 if r[3]==2 else 1)*p[6],r[5]+p[7])
        pads.append((pn[r[1],p[5]],pos))
lines=[(r[3],r[4],point(*r[5:7]),point(*r[7:9])) for r in pcb if r[0]=='LINE']
def distance(p,a,b):
    return abs(p-a-(b-a)*min(1,max(0,((p-a)/(b-a)).real)))
for net,layer,a,b in lines:
    for name,p in pads:
        if name!=net:assert distance(p,a,b)>1.25,(net,a,b,p)
    for n,l,c,d in lines:
        if l!=layer or n==net:continue
        assert min(distance(a,c,d),distance(b,c,d))>.48
        assert ((c-a)/(b-a)).imag*((d-a)/(b-a)).imag>=0 or ((a-c)/(d-c)).imag*((b-c)/(d-c)).imag>=0
for net in nets.values():
    pins={p for name,p in pads if name==net}
    assert len(pins)==(7 if net=='GND' else 2)
    seen={next(iter(pins))}
    for _ in lines:
        for name,layer,a,b in lines:
            if name==net and seen.intersection((a,b)):seen.update((a,b))
    assert pins<=seen,(net,pins-seen)
print('All seven routed nets pass the baseline XY checks.')
