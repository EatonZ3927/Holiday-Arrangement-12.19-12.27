"""Run from project root on macOS with Python 3 and sips."""
import json,base64,random,zipfile,tempfile,subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
data=[]
maps={}
paths={}
for a in 'ABC':
 with zipfile.ZipFile(next(Path('.').glob(f'行程方案{a}*.docx'))) as z:
  r=ET.fromstring(z.read('word/document.xml'))
 lines=[''.join(t.text or '' for t in p.findall('.//{*}t')) for p in r.findall('.//{*}p')]
 data.append([lines[1:10],lines[10][3:],lines[13:17]])
with tempfile.TemporaryDirectory() as tmp:
 for i in sorted(Path('.').glob('城市路线*.png')):
  key=i.stem[4:8]
  paths[key]=''+i.name
  out=Path(tmp)/'map.jpg'
  subprocess.run(['sips','-s','format','jpeg','-s','formatOptions','86',str(i),'--out',str(out)],check=True,stdout=subprocess.DEVNULL)
  maps[key]=base64.b64encode(out.read_bytes()).decode()
assert len(maps)==12
random.seed(3)
art=''
for x in range(595,1090,17):
 h=random.randrange(20,73)
 art+=f'<rect x="{x}" y="{177-h}" width="15" height="{h}" fill="{random.choice(["#77aaa4","#619995","#90bab1"])}"/>'
for i in range(6):
 w=24+i*4;y=57+i*16
 art+=f'<path fill="#164947" d="M{1015-w} {y} q{w/2} 1 {w} -12 q{w/2} 13 {w} 12 l-10 6 h-{2*w-20}Z"/><rect x="{1015-w+12}" y="{y+6}" width="{w*2-24}" height="10" fill="#b75232"/><path stroke="#ffd997" stroke-width="4" d="M1009 {y+7}v8m12 0v-8"/>'
for x in range(450,1230,95):
 art+=f'<path stroke="#12403f" stroke-width="12" d="M{x} 220v40"/>'
for x in range(560,1200,22):
 art+=f'<rect x="{x}" y="191" width="15" height="7" rx="2" fill="#154646"/>'
s=Path('template.html').read_text().replace('ARTWORK',art).replace('TRIPS',json.dumps(data,ensure_ascii=False)).replace('IMAGES',json.dumps(maps))
Path('冬日南行.html').write_text(s)
fallback='<p class="hint">当前为文字预览。请在支持 JavaScript 的浏览器中打开文件，使用地图、备注和清单。</p>'+''.join('<section class="box list"><h3>方案 '+a+' · '+name+'</h3>'+''.join('<p style="margin-top:12px">'+l+'</p>' for l in data[i][0])+'</section>' for i,(a,name) in enumerate(zip('ABC',['滨水与社区','艺术与街坊','街区与食味'])))
s=s.replace('<div id="app"></div>','<div id="app">'+fallback+'</div>')
Path('冬日南行.html').write_text(s)
web=s.replace(json.dumps(maps),json.dumps(paths,ensure_ascii=False)).replace("'data:image/jpeg;base64,'+imgs[map]","imgs[map]")
assert 'data:image/jpeg' not in web
Path('index.html').write_text(web)
