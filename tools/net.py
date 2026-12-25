# The Story of a Fierce Bad Rabbit: repaint the man's gun as a net (Matt asked for no guns).
# usage: net.py <folder with the original pictures> <output folder>
import sys,math
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
SRC,OUT=sys.argv[1:]; Z=6
# cut..end: stretch of barrel to paint out; c,a,b: hoop centre and half sizes; tip: end of the bag; coat: gun stock to turn into coat, and where to sample the coat
P={'029':dict(cut=(285,254),end=(347,294),c=(309,268),a=28,b=13,tip=(293,328),coat=([(124,170),(128,158),(152,138),(172,136),(171,186),(130,176)],(178,196,198,212))),
   '032':dict(cut=(64,163),end=(22,146),c=(41,153),a=24,b=11,tip=(24,206),coat=([(173,221),(184,209),(196,212),(198,246),(188,238)],(165,180,180,205))),
   '036':dict(cut=(274,181),end=(262,185),c=(264,184),a=10,b=5,tip=(262,205),faint=1),
   '039':dict(cut=(318,142),end=(356,154),c=(344,150),a=27,b=13,tip=(356,92),coat=([(166,103),(211,103),(213,109),(208,114),(166,110)],(145,115,175,145))),
   '045':dict(cut=(395,78),end=(403,62),c=(406,57),a=23,b=12,tip=(452,86),coat=([(326,183),(350,183),(349,217),(316,216)],(305,160,320,185)))}
for n,p in P.items():
    im=cv2.imread(f'{SRC}/i{n}.jpg'); h,w=im.shape[:2]
    m=np.zeros((h,w),np.uint8); cv2.line(m,p['cut'],p['end'],255,5 if p.get('faint') else 13); im=cv2.inpaint(im,m,4,cv2.INPAINT_TELEA)
    if n!='036': # give the smooth patch back some paper grain
        g=np.random.default_rng(1).normal(0,5,(h,w,1)); im=np.where(m[...,None]>0,np.clip(im+g,0,255),im).astype(np.uint8)
    if 'coat' in p:
        poly,(x0,y0,x1,y1)=p['coat']; k=np.zeros((h,w),np.uint8); cv2.fillPoly(k,[np.array(poly)],255); k=cv2.GaussianBlur(k,(5,5),0)[...,None]/255
        lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); coat=lab[y0:y1,x0:x1].reshape(-1,3); L=lab[...,0]
        tex=lab[y0:y1,x0:x1]; tex=np.block([[[tex],[tex[:,::-1]]],[[tex[::-1]],[tex[::-1,::-1]]]]); th,tw=tex.shape[:2] # coat cloth, mirrored so it tiles
        new=np.tile(tex,(h//th+1,w//tw+1,1))[:h,:w]; new[...,0]=np.clip(new[...,0]+(L-np.median(L[k[...,0]>.5]))*.3,20,coat[:,0].mean()+18)
        im=cv2.cvtColor((lab*(1-k)+new*k).round().clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    base=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).convert('RGBA')
    o=Image.new('RGBA',(w*Z,h*Z),(236,228,196,0)); d=ImageDraw.Draw(o)
    faint=p.get('faint'); ink=(120,105,75) if faint else (84,52,38)
    c,t,a,b=np.array(p['c'],float),np.array(p['tip'],float),p['a'],p['b']
    u=np.array(p['end'],float)-p['cut']; u/=np.hypot(*u); v=np.array([-u[1],u[0]])
    def pt(s,q): return (c+(t-c)*s+(1-s**2.2)*(a*math.cos(q)*u+b*math.sin(q)*v))*Z
    line=lambda pts,wd,al,col=ink: d.line([tuple(x) for x in pts],fill=col+(al,),width=max(1,round(wd*Z)),joint='curve')
    pts=np.array([pt(s,q) for s in np.linspace(0,1,14) for q in np.linspace(0,6.283,40)],np.float32)
    d.polygon([tuple(x[0]) for x in cv2.convexHull(pts)],fill=(238,230,200,60 if faint else 120))
    N=7 if faint else 12
    for i in range(N):
        for tw in(1.5,-1.5): line([pt(s,6.283*i/N+tw*s) for s in np.linspace(0,.97,30)],.35 if faint else .55,110 if faint else 150)
    edge=lambda sg:[max((pt(s,q) for q in np.linspace(0,6.283,60)),key=lambda x:sg*((t-c)[0]*(x-c*Z)[1]-(t-c)[1]*(x-c*Z)[0])) for s in np.linspace(.05,1,30)]
    for sg in(1,-1): line(edge(sg),.5 if faint else .9,150 if faint else 210)
    hoop=[pt(0,q) for q in np.linspace(0,6.4,70)]
    if faint: line(hoop,.9,200)
    else: line(hoop,2.8,255); line(hoop,1.3,255,(176,142,92))
    if not faint: # join the pole to the hoop
        e=c-u*a; line([np.array(p['cut'])*Z,e*Z],3.6,255); line([np.array(p['cut'])*Z,e*Z],2,255,(186,160,108))
    o=o.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.35))
    Image.alpha_composite(base,o).convert('RGB').save(f'{OUT}/i{n}.jpg',quality=93)
