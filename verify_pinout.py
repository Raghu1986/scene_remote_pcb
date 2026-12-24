"""Compare both native EasyEDA documents to the Waveshare USB-up view."""
import json
from pathlib import Path
base=Path(__file__).resolve().parent/'AARNA-v8-Battery'
left='5V GND 3V3 GPIO0 GPIO1 GPIO2 GPIO3 GPIO4 GPIO5'.split()
right='GPIO24/TX GPIO23/RX GPIO25 GPIO22 GPIO14 GPIO13 GPIO12 GPIO11 GPIO10'.split()
labels=dict(enumerate(left+right[::-1],1))
used={1:'SYS5',2:'GND',4:'GPIO0',**{n:'GPIO'+str(n) for n in range(10,15)}}
def records(file):
    for line in file.read_text(encoding='utf8').splitlines():
        if line.strip() and not line.endswith('|||'):
            a,b=map(json.loads,line.rstrip('|').split('||',1))
            yield a['type'],a.get('id'),b
for f in [base/'sch/Schematic/p1.esch2',base/'pcb/pcb.epcb2']:
    rows=list(records(f))
    pins={}
    for kind,id,b in rows:
        if kind=='ATTR' and b.get('partId')=='H2-Zero.1' and b.get('key') in ['Pin Name','Pin Number']:
            pins.setdefault(b['parentId'],{})[b['key']]=b['value']
    assert {int(v['Pin Number']):v['Pin Name'] for v in pins.values()}==labels
    print(f.name,'18 symbol pins OK')
parts={b['value']:b['parentId'] for k,i,b in rows if k=='ATTR' and b.get('key')=='Designator'}
pads={i:b for k,i,b in rows if k=='PAD' and i.startswith('e') and 178<=int(i[1:])<=195}
module=next(b for k,i,b in rows if k=='COMPONENT' and i==parts['U1'])
assert module['angle']==180 and module['layerId']==2
silk={b['text']:b for k,i,b in rows if k=='STRING' and b['layerId']==4 and b['mirror']}
nets={}
for k,i,b in rows:
    if k!='PAD_NET':continue
    _,ref,num,pid=json.loads(i)
    n=int(num)
    nets[ref,n]=b['padNet']
    if ref!=parts['U1']:continue
    pad=pads[pid]
    assert int(pad['num'])==n
    assert pad['centerX']==(-300 if n<=9 else 300)
    assert pad['centerY']==500-100*min(n,19-n)
    s=silk[labels[n]]
    assert abs(s['y']-module['y']-pad['centerY'])<.01
    assert (s['x']-module['x']+pad['centerX'])*pad['centerX']<0
for n in labels:assert nets[parts['U1'],n]==used.get(n,'')
for idx,n in enumerate([10,11,12,13,14,4],1):
    sw=parts['SW'+str(idx)]
    assert nets[sw,1]==used[n] and nets[sw,2]=='GND'
print('18 rear labels, pad positions and six switch net assignments OK')

for ref,expected in {'BT1':['CELL','GND'],'R1':['CELL','STORE'],'C1':['STORE','GND'],'JP1':['STORE','VIN'],'U2':['VIN','GND','BOOST'],'D1':['BOOST','SYS5']}.items():
    assert [nets[parts[ref],n+1] for n in range(len(expected))]==expected
print('Battery pad nets OK')

for ref, expected in {'D2':['SYS5','','GND','GPIO8'], 'C2':['SYS5','GND'], 'SW7':['GND','GPIO9'], 'J1':['GPIO9','GPIO8']}.items():
    assert [nets[parts[ref],n+1] for n in range(len(expected))]==expected, ref
    c=next(b for k,i,b in rows if k=='COMPONENT' and i==parts[ref])
    assert c['layerId']==(1 if ref in ('D2','C2') else 2)
print('Front RGB and rear reset pad nets and placement sides OK')
