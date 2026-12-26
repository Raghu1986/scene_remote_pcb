"""AARNA Rev J. PCB front coordinates, mm. +z goes into remote."""
from pathlib import Path
import json, math, struct, itertools
from collections import Counter
import numpy as np
from manifold3d import Manifold as M, CrossSection as CS, OpType
here=Path(__file__).resolve().parent
out=here/'stl'
out.mkdir(exist_ok=True)
def disk(x,y,r):return CS.circle(r,64).translate((x,y))
def rect(x,y,w,h,r=0):
    c=CS.square((w-2*r,h-2*r),True)
    if r:c=c.offset(r,quality=64)
    return c.translate((x,y))
def ex(c,a,b):return M.extrude(c,b-a).translate((0,0,a))
def box(x,y,w,h,a,b,r=0):return ex(rect(x,y,w,h,r),a,b)
def cyl(x,y,r,a,b):return ex(disk(x,y,r),a,b)
def unite(items):return M.batch_boolean(list(items),OpType.Add)
def mm(v):return round(v*.0254,3)
def records():
    for s in (here.parent/'AARNA-v8-SMD/pcb/pcb.epcb2').read_text(encoding='utf8').splitlines():
        if not s or s.endswith('|||'):continue
        h,b=map(json.loads,s.rstrip('|').split('||',1))
        yield h['type'],h.get('id'),b
rows=list(records())
ref={b['parentId']:b['value'] for t,i,b in rows if t=='ATTR' and b.get('key')=='Designator' and 'partitionId' in b}
parts={ref[i]:(mm(b['x']),-mm(b['y'])) for t,i,b in rows if t=='COMPONENT'}
buttons=[parts['SW'+str(i)] for i in range(1,7)]
outline,=[b['path'] for t,i,b in rows if t=='POLY' and b.get('layerId')==11]
assert list(map(mm,outline[1:5]))==[0,0,44,96]
mounts=[(mm(x),-mm(y)) for t,i,b in rows if t=='FILL' and b.get('layerId')==12 for shape,x,y,r in b['path'] if shape=='CIRCLE' and mm(r)==1.6]
assert sorted(mounts)==[(4,4),(4,92),(40,4),(40,92)]
assert buttons==[(x,y) for y in (34,56,78) for x in (12,32)]
assert parts['C1']==(22.5,44) and parts['BT1']==(22,65) and parts['SW7']==(22,94) and parts['U1']==(22,12.7)
# Simple round-ended vector engraving. Coordinates read from the front.
def stroke(points,r):
    return unite((cyl(*p,r,-.25,.4) + cyl(*q,r,-.25,.4)).hull()
                 for p,q in zip(points,points[1:]))
def arc(cx,cy,r,a,b):
    return [(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.linspace(math.radians(a),math.radians(b),17)]
digits=[ [(-1.2,-1.6),(.25,-2.75),(.25,2.75)],
 arc(0,-1.25,1.5,190,395)+[(-1.55,2.75),(1.6,2.75)],
 [(-1.45,-2.7),(1.35,-2.7),(-.45,-.55)]+arc(-.1,1.05,1.65,-100,150),
 [(.85,2.75),(.85,-2.7),(-1.8,1.1),(1.7,1.1)],
 [(1.45,-2.65),(-1.25,-2.65),(-1.45,-.1)]+arc(0,1.05,1.65,-142,150),
 [(1,-2.75),(-1.35,.1)]+arc(0,1.1,1.64,215,-145)]
A=[[(0,3.2),(1.25,0),(2.5,3.2)],[(.5,2),(2,2)]]
R=[[(0,3.2),(0,0),(1.55,0),(2.25,.4),(2.25,1.2),(1.55,1.6),(0,1.6)],[(1.1,1.6),(2.45,3.2)]]
N=[[(0,3.2),(0,0),(2.4,3.2),(2.4,0)]]
outer=rect(22,48,50,102,4.5)
cavity=rect(22,48,45.2,97.2,1.45)
front=ex(outer,0,10.6)-ex(cavity,1.8,12)
# Blind internal USB-C relief and open-ended bottom slider notch
front-=box(22,0,12,3.8,3.4,11,.55)
front-=box(22,98,10,6,5.5,12)
for x,y in mounts:
    front+=cyl(x,y,2.95,1.6,9)
    front-=cyl(x,y,1.05,2.5,10)
    front-=cyl(x,y,1.32,8.45,10)
for x in (18.1,25.9,22):
    front-=cyl(x,9.15,1.05 if x==22 else .88,-1,3)
for n,letter in enumerate([A,A,R,N,A]):
    for path in letter:front-=stroke(path,.27).translate((12.35+4.2*n,91.2,0))
keys=[]
for i,(x,y) in enumerate(buttons):
    front-=box(x,y,18.5,20.5,-1,2.2,1.65)
    cap=box(x,y,17.9,19.9,0,1.92,1.4)+box(x,y,19.35,21.35,1.8,2.85,1.45)
    cap+=cyl(x,y,2.45,2.75,4.32)
    keys.append(cap-stroke(digits[i],.37).translate((x,y,0)))
# Rear shell and separate recessed battery door
rear=ex(outer,10.6,27)-ex(cavity,10,25)
# Rear edge stops reduce PCB deflection under button loads.
for x in (.35,43.65):
    for y in (34,56,78):rear+=box(x,y,2.9,6,10.7,25.5,.55)
door2=rect(22,67.5,34.6,30.0,8)
for x in (3.3,40.7):door2+=rect(x,67.5,8.8,7.2,2.8)
rear+=ex(door2.offset(1.05,quality=64),22,26)
rear-=box(22,67.5,31,26.5,20,28,6.6)
rear-=ex(door2.offset(.3,quality=64),24.6,28)
door=ex(door2,24.6,26.9)
for x in (3.3,40.7):
    rear+=cyl(x,67.5,2.95,18.5,24.6)
    rear-=cyl(x,67.5,.83,18.8,25)
    door-=cyl(x,67.5,1.15,24,28)
    door-=cyl(x,67.5,2.2,25.55,28)
for x,y in mounts:
    rear+=cyl(x,y,3.55,10.6,26)
    rear-=cyl(x,y,1.45,10,28)
    rear-=cyl(x,y,2.7,24.15,28)
# Alignment with matched, recessed magnet pairs. Finger relief at lower edge.
cover=ex(outer,27,30.2)
magnets=[(x,y) for x in (6,38) for y in (14,85)]
for x,y in magnets:
    rear+=cyl(x,y,4.15,23.3,25)
    rear-=cyl(x,y,3.17,24.8,28)
    cover-=cyl(x,y,3.17,26,29.2)
rear-=box(22,99,14,5,25.45,28,1.95)
# Validate parts before STL serialization
def overlap(a,b):return max(0,(a^b).volume())
solids=[front,rear,door,cover]+keys
for a,b in itertools.combinations(solids,2):assert overlap(a,b)<1e-5,(solids.index(a),solids.index(b),overlap(a,b))
pcb=box(22,48,44,96,9,10.6)
for x,y in mounts:pcb-=cyl(x,y,1.6,8,11)
envelopes=[pcb,box(22,12.7,18.8,24,5.7,9),box(22,2.55,9.6,8.2,4.5,8),
           box(22.5,44,13.2,13.2,10.6,24.14),box(22.9,65,27,20.3,10.6,15.8),
           box(22,94,6.6,4.8,7.4,9),box(22,96.4,3.2,2,7.6,9),box(8.7,7.62,2,1,8,9)]
for x,y in buttons:envelopes.append(box(x,y,6.4,6.4,4.5,9))
# Check 0.50 mm inward travel against the fixed plastic.
for key in keys:
    assert overlap(key.translate((0,0,.5)),front)<1e-5
for x,y in magnets:
    seat=cyl(x,y,3,24.9,29.1)
    for plastic in (rear,door,cover):assert overlap(seat,plastic)<1e-5
for i,a in enumerate(solids):
    for k,b in enumerate(envelopes):assert overlap(a,b)<1e-5,(i,k,overlap(a,b))
def save(name,body,flip=False):
    if flip:body=body.rotate((180,0,0))
    x,y,z,*_=body.bounding_box()
    body=body.translate((-x,-y,-z))
    assert len(body.decompose())==1 and body.volume()>0,name
    mesh=body.to_mesh()
    tri=mesh.vert_properties[mesh.tri_verts,:3].astype('<f4')
    normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    lens=np.linalg.norm(normals,axis=1)
    assert min(lens)>0,(name,min(lens))
    data=bytearray(name.encode().ljust(80,b' ')+struct.pack('<I',len(tri)))
    for n,p in zip(normals/lens[:,None],tri):data.extend(struct.pack('<12fH',*n,*p.flatten(),0))
    file=out/(name+'.stl')
    file.write_bytes(data)
    # Re-read serialized float32 vertices and verify oriented edge incidence.
    edges=Counter()
    for row in struct.iter_unpack('<12fH',file.read_bytes()[84:]):
        a,b,c=row[3:6],row[6:9],row[9:12]
        edges.update([(a,b),(b,c),(c,a)])
    assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items()),name
    print(name,len(tri),tuple(round(u,2) for u in body.bounding_box()[3:]))
if __name__=='__main__':
    save('01_front',front)
    save('02_rear',rear,True)
    save('03_cell_door',door,True)
    save('04_magnetic_back',cover,True)
    for i,k in enumerate(keys,1):save('key_'+str(i),k)
