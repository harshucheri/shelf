import sys
from PIL import Image, ImageDraw, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
w,h = im.size
px = im.load()
# sample border colours
from collections import Counter
c = Counter()
for x in range(0,w,5):
    for y in (0,1,h-2,h-1): c[px[x,y][:3]] += 1
for y in range(0,h,5):
    for x in (0,1,w-2,w-1): c[px[x,y][:3]] += 1
bg = c.most_common(1)[0][0]
tol = 60
# flood fill from borders
from collections import deque
seen = [[False]*h for _ in range(w)]
dq = deque()
for x in range(w):
    for y in (0,h-1):
        dq.append((x,y))
for y in range(h):
    for x in (0,w-1):
        dq.append((x,y))
def close(p):
    return abs(p[0]-bg[0])<tol and abs(p[1]-bg[1])<tol and abs(p[2]-bg[2])<tol
while dq:
    x,y = dq.popleft()
    if x<0 or y<0 or x>=w or y>=h or seen[x][y]: continue
    p = px[x,y]
    if not close(p): continue
    seen[x][y] = True
    px[x,y] = (255,255,255,0)
    dq.extend(((x+1,y),(x-1,y),(x,y+1),(x,y-1)))
# composite on white
white = Image.new('RGBA',(w,h),(255,255,255,255))
out = Image.alpha_composite(white, im).convert('RGB')
# crop to product with margin
bbox = Image.eval(im.split()[3], lambda a: 255 if a>10 else 0).getbbox()
if bbox:
    m = int(min(w,h)*0.04)
    box = (max(0,bbox[0]-m), max(0,bbox[1]-m), min(w,bbox[2]+m), min(h,bbox[3]+m))
    out = out.crop(box)
# place on a 4:5 white canvas (matches the card crop)
CW, CH = 1200, 1500
canvas = Image.new('RGB', (CW, CH), (255,255,255))
ow, oh = out.size
scale = min((CW*0.9)/ow, (CH*0.9)/oh)
out2 = out.resize((max(1,int(ow*scale)), max(1,int(oh*scale))), Image.LANCZOS)
canvas.paste(out2, ((CW-out2.size[0])//2, (CH-out2.size[1])//2))
canvas.save(dst, quality=92)
print('bg',bg,'bbox',bbox,'out',canvas.size)
