import json,re,subprocess,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def curl(u):
    try:
        return subprocess.run(["curl","-sL","--max-time","20","-A",UA,u],capture_output=True,text=True).stdout
    except Exception: return ""
def search(q,n=4):
    h=curl("https://www.flipkart.com/search?q="+q.replace(' ','+')+"&sort=popularity")
    urls=[]
    for m in re.finditer(r'href="(/[a-z0-9][^"]*?/p/(itm[a-z0-9]+))\?',h):
        u="https://www.flipkart.com"+m.group(1)
        if u not in urls: urls.append(u)
        if len(urls)>=n: break
    return urls
def pdp(u):
    h=curl(u)
    r=re.search(r'"aggregateRating":\{"ratingValue":([\d.]+),"reviewCount":(\d+),"ratingCount":(\d+)',h)
    p=re.search(r'"offers":\{"price":([\d.]+)',h)
    t=re.search(r'<title>([^<]{5,200})</title>',h)
    imgs=re.findall(r'https://rukminim2\.flixcart\.com/image/832/832/[^"\\ ]+',h)
    img=imgs[0].replace('/832/832/','/1400/1400/').split('?')[0] if imgs else ""
    return dict(url=u,title=(t.group(1) if t else ''),rating=float(r.group(1)) if r else None,
                count=int(r.group(3)) if r else None,price=int(float(p.group(1))) if p else None,img=img)
queries=json.load(open(sys.argv[1]))
out={}
for key,q in queries.items():
    cands=[]
    for u in search(q,4):
        d=pdp(u)
        if d['rating'] is None: continue
        cands.append(d)
    out[key]=cands
    print(key,[(c['rating'],c['count'],c['price']) for c in cands],flush=True)
    json.dump(out,open(sys.argv[2],'w'),indent=1)
