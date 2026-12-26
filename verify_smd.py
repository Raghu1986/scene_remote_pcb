from pathlib import Path
import json
base=Path(__file__).parent/'AARNA-v8-SMD'
def read(file):
 for line in (base/file).read_text(encoding='utf8').splitlines():
  if not line or line.endswith('|||'): continue
  a,b=map(json.loads,line.rstrip('|').split('||',1))
  yield a['type'],a.get('id'),b
rows=list(read('pcb/pcb.epcb2'))
parts={b['value']:b['parentId'] for t,i,b in rows if t=='ATTR' and b.get('key')=='Designator' and 'partitionId' in b}
nets={}
for t,i,b in rows:
 if t=='PAD_NET':
  _,ref,num,pad=json.loads(i)
  nets[ref,int(num)]=b['padNet']
 if t=='PAD' and b['num']:assert b['layerId']==1 and not b['hole']
 if t=='LINE':assert b.get('netName') not in ['SYS5','VIN','BOOST','STORE']
expected={'BT1':['CELL','GND'],'SW7':['CELL','VCC3',''],'C1':['VCC3','GND'],'C2':['VCC3','GND'],'U1':['','GND','VCC3','GPIO0','','','','','']+['GPIO'+str(n) for n in range(10,15)]+['','','','']}
for i,g in enumerate([10,11,12,13,14,0],1):expected['SW'+str(i)]=['GPIO'+str(g),'GND']
assert set(parts)==set(expected),parts
for ref,values in expected.items():
 for n,v in enumerate(values,1):assert nets[parts[ref],n]==v,(ref,n,v)
assert len(nets)==39
pads=[(json.loads(i),b['padNet']) for t,i,b in rows if t=='PAD_NET']
assert len(pads)==51
for n in range(1,7):
 ref=parts['SW'+str(n)]
 for num in (1,2):
  contact=[net for (_,r,p,_),net in pads if r==ref and int(p)==num]
  assert contact==[nets[ref,num]]*2
assert any(t=='COMPONENT' and i==parts['C1'] and b['layerId']==2 and b['angle']==0 for t,i,b in rows)
assert any(t=='COMPONENT' and i==parts['U1'] and b['layerId']==1 and b['angle']==0 for t,i,b in rows)
pours={i:b for t,i,b in rows if t=='POUR'}
assert {b['layerId'] for b in pours.values()}=={1,2}
assert all(b['netName']=='GND' for b in pours.values())
assert {json.loads(i)[1] for t,i,b in rows if t=='POURED' and b['pourFill']}==set(pours)
print('SMD pad checks passed',len(parts),'components',len(pads),'pads')

pegs=[b for t,i,b in rows if t=='PAD' and not b['num']]
assert len(pegs)==2
assert all(not b['plated'] and abs(b['hole']['width']*.0254-.9)<.001 for b in pegs)
