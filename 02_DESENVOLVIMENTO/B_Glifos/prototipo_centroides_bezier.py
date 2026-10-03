import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from io import BytesIO

def bezier(P0,P1,P2,P3,t):
    t=np.asarray(t)[:,None]
    return ((1-t)**3*np.array(P0)
            +3*(1-t)**2*t*np.array(P1)
            +3*(1-t)*t**2*np.array(P2)
            +t**3*np.array(P3))

def make_glyph(perturb=0.0, size=200, ss=8, width=10):
    cx=cy=size/2
    r=55
    k=0.5522847498
    segs=[
        ((cx+r,cy),(cx+r,cy+k*r),(cx+k*r,cy+r),(cx,cy+r)),
        ((cx,cy+r),(cx-k*r,cy+r),(cx-r,cy+k*r),(cx-r,cy)),
        ((cx-r,cy),(cx-r,cy-k*r),(cx-k*r,cy-r),(cx,cy-r)),
        ((cx,cy-r),(cx+k*r+perturb,cy-r+perturb/2),(cx+r,cy-k*r),(cx+r,cy)),
    ]
    t=np.linspace(0,1,200)
    curve=np.vstack([bezier(*s,t) for s in segs])
    xy=np.round(curve*ss).astype(int)
    img=Image.new("L",(size*ss,size*ss),255)
    ImageDraw.Draw(img).line([tuple(p) for p in xy],
                             fill=0,width=width*ss,joint="curve")
    return img.resize((size,size),Image.Resampling.LANCZOS)

def centroid(img):
    a=np.asarray(img,dtype=float)
    w=255-a
    yy,xx=np.indices(w.shape)
    m=w.sum()
    return ((xx*w).sum()/m,(yy*w).sum()/m)

if __name__ == "__main__":
    for p in [0,0.5,1,2,4,8]:
        c=centroid(make_glyph(p))
        print(f"perturb={p:4.1f}px  centroid=({c[0]:.6f},{c[1]:.6f})")
