import json,re,subprocess,os
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
d=json.load(open('cand_all.json'))
sel=[];seen=set()
for k,v in d.items():
    for c in v:
        if c['rating']>4.2 and c['count']>=1000 and c['url'] not in seen:
            seen.add(c['url']); sel.append((k,c))
def get(item):
    i,(k,c)=item
    h=subprocess.run(["curl","-sL","--max-time","20","-A",UA,c['url']],capture_output=True,text=True).stdout
    imgs=re.findall(r'https://rukminim2\.flixcart\.com/image/[0-9]+/[0-9]+/[^"\\ ]+?\.(?:jpeg|jpg|png|webp)',h)
    img=imgs[0] if imgs else ''
    img=re.sub(r'/image/\d+/\d+/','/image/1400/1400/',img).split('?')[0]
    p=f"img/{i:02d}.jpg"
    if img:
        subprocess.run(["curl","-sL","--max-time","20","-A",UA,img,"-o",p])
    c2=dict(c); c2['branch']=k; c2['img']=img; c2['file']=p
    return c2
with ThreadPoolExecutor(8) as ex:
    out=list(ex.map(get,list(enumerate(sel))))
json.dump(out,open('sel.json','w'),indent=1)
for i,c in enumerate(out):
    print(i,c['branch'],c['rating'],c['count'],c['price'],os.path.getsize(c['file']) if os.path.exists(c['file']) else 0)
