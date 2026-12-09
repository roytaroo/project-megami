import json,math
import numpy as np
from PIL import Image,ImageFilter
d=json.load(open('modern.json'))
stars={f['id']:(f['geometry']['coordinates'],f['properties']['mag']) for f in json.load(open('stars.8.json'))['features']}
order=[('Sgr','sagittarius'),('Gem','gemini'),('Ari','aries'),('Tau','taurus'),('Vir','virgo'),('Leo','leo'),('Sco','scorpius')]
cons={c['id'].split()[-1]:c for c in d['constellations']}
out=[]
for key,img in order:
  c=cons[key];hips=set()
  segs=[]
  for line in c['lines']:
    ids=[h for h in line if isinstance(h,int)]
    for a,b in zip(ids,ids[1:]):segs.append((a,b));hips|={a,b}
  anc=c['image']['anchors'];W,H=c['image']['size']
  allh=list(hips|{a['hip'] for a in anc})
  miss=[h for h in allh if h not in stars]
  if miss:print(key,'missing',miss)
  ra0=np.mean([stars[h][0][0] for h in allh if h in stars]);de0=np.mean([stars[h][0][1] for h in allh if h in stars])
  def proj(h):
    (ra,de),_=stars[h];r=math.radians;dra=r(((ra-ra0+180)%360)-180);d0=r(de0);de=r(de)
    cosc=math.sin(d0)*math.sin(de)+math.cos(d0)*math.cos(de)*math.cos(dra)
    x=math.cos(de)*math.sin(dra)/cosc;y=(math.cos(d0)*math.sin(de)-math.sin(d0)*math.cos(de)*math.cos(dra))/cosc
    return -x,y
  P=np.array([[*proj(a['hip']),1] for a in anc]);Q=np.array([a['pos'] for a in anc],float)
  A=np.linalg.solve(P,Q)
  def px(h):return (np.array([*proj(h),1])@A)/np.array([W,H])
  pts={h:px(h) for h in hips if h in stars}
  # figure dots
  im=np.asarray(Image.open(img+'.png').convert('L').resize((512,512),Image.LANCZOS),float)
  g=np.asarray(Image.fromarray(im.astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)),float)
  gx=np.zeros_like(g);gy=np.zeros_like(g);gx[:,1:-1]=g[:,2:]-g[:,:-2];gy[1:-1]=g[2:]-g[:-2]
  mag=np.hypot(gx,gy)
  mask=im>14
  edge=(mag>18)&(np.pad(mask,1)[1:-1,:-2]|mask)
  rng=np.random.default_rng(3)
  ys,xs=np.nonzero(edge);idx=rng.permutation(len(xs))
  grid={};sel=[]
  S=5.2
  for i in idx:
    x,y=xs[i],ys[i];k=(int(x//S),int(y//S))
    if k in grid:continue
    grid[k]=1;sel.append((x,y,min(1,mag[y,x]/60)))
  sp=np.array([p*512 for p in pts.values()])
  def dist(p):return np.min(np.hypot(sp[:,0]-p[0],sp[:,1]-p[1]))
  sel.sort(key=lambda p:dist(p)+rng.random()*25)
  fig=[[round(x/511*255),round(y/511*255),round(w*9)] for x,y,w in sel]
  hl=list(pts.keys())
  out.append({'k':key,'s':[[round(float(pts[h][0]),3),round(float(pts[h][1]),3),stars[h][1]] for h in hl],
    'e':[[hl.index(a),hl.index(b)] for a,b in segs if a in pts and b in pts],'n':len(fig),
    'f':''.join(chr(48+v) for p in fig for v in ((p[0]>>2),((p[0]&3)<<4)|(p[1]>>4),((p[1]&15)<<2)|(min(3,p[2]//3))))})
  print(key,len(hl),len(segs),len(fig),min(p[0] for p in pts.values()),max(p[0] for p in pts.values()))
json.dump(out,open('zodiac.json','w'),separators=(',',':'))
import os;print(os.path.getsize('zodiac.json'))
