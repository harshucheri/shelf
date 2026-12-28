import json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def curl(u): return subprocess.run(["curl","-sL","--max-time","20","-A",UA,u],capture_output=True,text=True).stdout
qs=["dyson air purifier","dyson purifier cool","xiaomi mijia smart air purifier 6","dyson hushjet"]
def find(q):
    h=curl("https://www.flipkart.com/search?q="+q.replace(' ','+'))
    urls=[]
    for m in re.finditer(r'href="(/[a-z0-9][^"]*?/p/(itm[a-z0-9]+))\?',h):
        u="https://www.flipkart.com"+m.group(1)
        if u not in urls: urls.append(u)
        if len(urls)>=5: break
    return q,urls
def pdp(u):
    h=curl(u)
    r=re.search(r'"aggregateRating":\{"ratingValue":([\d.]+),"reviewCount":(\d+),"ratingCount":(\d+)',h)
    p=re.search(r'"offers":\{"price":([\d.]+)',h)
    t=re.search(r'<title>([^<]{5,200})</title>',h)
    return dict(url=u,title=(t.group(1) if t else ''),rating=float(r.group(1)) if r else None,
                count=int(r.group(3)) if r else None,price=int(float(p.group(1))) if p else None)
with ThreadPoolExecutor(6) as ex:
    found=list(ex.map(find,qs))
    urls=[u for _,us in found for u in us]
    res=list(ex.map(pdp,dict.fromkeys(urls)))
for q,_ in found: print('Q',q)
for r in res:
    if r['rating']: print(f"{r['rating']} {r['count']:>6} Rs{r['price']:>7} {r['url'].split('/p/')[0].split('/')[-1][:70]}")
    else: print('no-jsonld', r['url'][:90])
