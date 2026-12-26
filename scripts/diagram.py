"""Optional SVG authoring primitives. Coordinates use the viewBox, font sizes are user units.
Import with PYTHONPATH pointing at this directory. Coordinates of text refer to visual centers.
"""
from pathlib import Path
from contextlib import contextmanager
from xml.sax.saxutils import escape,quoteattr
from functools import lru_cache
from math import hypot
import base64, io, re, json, sys
from PIL import Image
from publish import width, fmt, S, INK, XL, publish

# Semantic ink, observation, computation and decision defaults. Can be overridden per picture.
K='#182737'; M='#455969'; G='#A6B5C0'; L='#D3DDE4'; W='#FFFFFF'; N='#F1F4F6'
B='#003F86'; BL='#DCEAFF'; BB='#3E608E'
T='#00564C'; TL='#D7F2ED'; TT='#237469'
O='#754900'; OL='#FFECD6'; OO='#986416'
R='#933324'; RL='#FBE7E2'
def tint(c,t=0.25,base=W):
    return '#'+''.join(f'{round(int(c[i:i+2],16)*t+int(base[i:i+2],16)*(1-t)):02X}' for i in (1,3,5))
def pts(pp):return ' '.join(fmt(x)+','+fmt(y) for x,y in pp)
def dashstr(d):return f' stroke-dasharray="{d}"' if d else ''
@lru_cache(512)
def math_paths(tex):
    """Compile a MathText expression locally. No shell escape or external formula service."""
    from matplotlib import rc_context
    from matplotlib.mathtext import math_to_image
    from matplotlib.font_manager import FontProperties
    buf=io.BytesIO()
    with rc_context({'mathtext.fontset':'stix','svg.fonttype':'path','svg.hashsalt':'method','text.usetex':False}):
        math_to_image('$'+tex+'$',buf,prop=FontProperties(size=48),format='svg',dpi=72)
    raw=buf.getvalue().decode()
    w,h=map(float,re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',raw).groups())
    body=raw[raw.index('<g id="text_1">'):raw.rindex('</g>')]
    body=re.sub(r'<!--.*?-->','',body,flags=re.S)
    return w,h,body

class Figure:
    def __init__(self,title,h=1100,w=1800,desc='',mm=180):
        self.title=title;self.desc=desc;self.w=w;self.h=h;self.mm=mm
        self.body=[];self.defs={};self.tags=[];self.edges=[];self.boxes=[];self.names=[];self.issues=[]
        self.count=0;self.transforms=[]
    def raw(self,a):self.body.append(a)
    def key(self,kind):
        self.count+=1;return f'{kind}-{self.count:03d}'
    @contextmanager
    def group(self,name,role='node',key=None,transform=''):
        name=str(name)
        id0=key or self.key(role)
        add=(' transform='+quoteattr(transform)) if transform else ''
        self.raw(f'<g id={quoteattr(id0)} data-role={quoteattr(role)} inkscape:label={quoteattr(name)}{add}><title>{escape(name)}</title>')
        self.names.append(name)
        self.transforms.append(transform)
        try:yield id0
        finally:self.names.pop();self.transforms.pop();self.raw('</g>')
    def world(self,x,y):
        from math import cos,sin,radians
        for t in reversed(self.transforms):
            for mode,args in reversed(re.findall(r'([a-zA-Z]+)\(([^)]+)\)',t)):
                vals=list(map(float,re.split(r'[,\s]+',args.strip())))
                if mode=='translate':
                    x+=vals[0];y+=vals[1] if len(vals)>1 else 0
                elif mode=='scale':x*=vals[0];y*=vals[-1]
                elif mode=='matrix':
                    a,b,c,d,e,g=vals;x,y=a*x+c*y+e,b*x+d*y+g
                elif mode=='rotate':
                    a=radians(vals[0]);u,v=vals[1:] if len(vals)==3 else (0,0)
                    x,y=u+cos(a)*(x-u)-sin(a)*(y-v),v+sin(a)*(x-u)+cos(a)*(y-v)
                else:raise ValueError('Unsupported check transform: '+mode)
        return x,y
    def box(self,x,y,w,h,c=W,stroke='none',sw=2,r=0,dash=''):
        if min(w,h)<0:raise ValueError('Negative rectangle')
        self.raw(f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{fmt(h)}" rx="{fmt(r)}" fill="{c}" stroke="{stroke}" stroke-width="{fmt(sw)}"{dashstr(dash)}/>')
    def dot(self,x,y,r,c=K,stroke='none',sw=2):
        self.raw(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" fill="{c}" stroke="{stroke}" stroke-width="{fmt(sw)}"/>')
    def ell(self,x,y,rx,ry,c=K,stroke='none',sw=2):
        self.raw(f'<ellipse cx="{fmt(x)}" cy="{fmt(y)}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="{c}" stroke="{stroke}" stroke-width="{fmt(sw)}"/>')
    def poly(self,pp,c=K,stroke='none',sw=2):
        self.raw(f'<polygon points="{pts(pp)}" fill="{c}" stroke="{stroke}" stroke-width="{fmt(sw)}" stroke-linejoin="round"/>')
    def path(self,d,c='none',stroke=K,sw=2,dash=''):
        self.raw(f'<path d={quoteattr(d)} stroke="{stroke}" stroke-width="{sw}" fill="{c}" stroke-linejoin="round" stroke-linecap="round"{dashstr(dash)}/>')
    def line(self,pp,c=K,sw=3,dash=''):
        self.raw(f'<polyline points="{pts(pp)}" fill="none" stroke="{c}" stroke-width="{fmt(sw)}" stroke-linejoin="round" stroke-linecap="round"{dashstr(dash)}/>')
    def arr(self,pp,c=K,sw=3.5,dash='',name='',ah=15,key=None):
        pp=list(pp)
        if len(pp)<2 or pp[-1]==pp[-2]:raise ValueError(f'Bad arrow {pp}')
        id0=key or self.key('link')
        marker='head-'+c.replace('#','')+'-'+str(int(ah))
        if marker not in self.defs:
            self.defs[marker]=f'<marker id="{marker}" viewBox="0 0 16 16" markerWidth="{ah}" markerHeight="{ah}" refX="15" refY="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L16 8 L0 16 L3 8 Z" fill="{c}"/></marker>'
        label=name or (self.names[-1]+' · ' if self.names else '')+id0
        self.raw(f'<polyline id="{id0}" data-role="edge" inkscape:label={quoteattr(label)} points="{pts(pp)}" fill="none" stroke="{c}" stroke-width="{fmt(sw)}" stroke-linejoin="round" stroke-linecap="butt" marker-end="url(#{marker})"{dashstr(dash)}><title>{escape(label)}</title></polyline>')
        self.edges.append(([self.world(a,b) for a,b in pp],label))
    def a(self,x,y,x1,y1,*args,**kw):self.arr([(x,y),(x1,y1)],*args,**kw)
    def loc(self,x,y,w,h,s):
        pt=[self.world(a,b) for a,b in [(x,y),(x+w,y),(x,y+h),(x+w,y+h)]]
        xx,yy=zip(*pt)
        self.tags.append([min(xx),min(yy),max(xx),max(yy),s])
    def t(self,x,y,s,sz=27,c=K,bold=False,anchor='middle',mw=None,key=None):
        if not str(s):return
        s=str(s);ww=width(s,sz,bold)
        if mw and ww>mw:
            sz=sz*mw/ww;ww=mw
            if sz<24:self.issues.append(f'Small label ({sz:.1f}) {s}')
        self.loc(x-ww*{'start':0,'middle':.5,'end':1}[anchor],y-sz*.49,ww,sz*.98,s)
        key=key or self.key('label')
        self.raw(f'<text id="{key}" data-role="label" x="{fmt(x)}" y="{fmt(y+sz*.36)}" font-family="Noto Sans CJK SC" font-size="{fmt(sz)}" font-weight="{700 if bold else 400}" fill="{c}" text-anchor="{anchor}" xml:space="preserve">{escape(s)}</text>')
    def head(self,x,y,s,sz=29,c=K,a='middle',mw=None):self.t(x,y,s,sz,c,True,a,mw)
    def lines(self,x,y,ls,sz=26,c=M,gap=36,a='middle',mw=None,bold=False):
        if isinstance(ls,str):ls=ls.splitlines()
        for i,s in enumerate(ls):self.t(x,y+gap*i,s,sz,c,bold,a,mw)
    def section(self,y,letter,title,note='',x=42,x2=None):
        x2=x2 or self.w-42
        with self.group(title,'panel'):
            if y>100:self.line([(x,y-45),(x2,y-45)],L,2)
            self.t(x,y,'('+letter+')',32,B,True,'start')
            self.t(x+65,y,title,32,K,True,'start')
            if note:self.t(x2,y,note,25,M,False,'end')
    def mod(self,x,y,w,h,title,sub='',c=B,fill=None,sz=28,ss=25,key=None):
        with self.group(title,'node',key):
            self.box(x,y,w,h,fill or tint(c,.074),c,2,6)
            self.boxes.append((x,y,x+w,y+h,title))
            ls=sub.splitlines() if sub else []
            hh=sz+(ss*1.31)*len(ls)+(4 if ls else 0)
            yy=y+h/2-hh/2+sz/2
            self.head(x+w/2,yy,title,sz,c,'middle',w-18)
            self.lines(x+w/2,yy+sz/2+ss*.81+4,ls,ss,K,ss*1.31,'middle',w-18)
    def eq(self,x,y,tex,sz=32,c=K,mw=None):
        w,h,body=math_paths(tex)
        scale=min(sz/48,mw/w if mw else 1e6)
        a=x-w*scale/2;b=y-h*scale/2
        self.loc(a,b,w*scale,h*scale,tex)
        pre=self.key('equation')+'-'
        # Namespace every internal ID and fragment reference, including repeated glyphs.
        body=re.sub(r'((?:id|xlink:href)="#?)([^"]+)(")',lambda m:m[1]+pre+m[2]+m[3],body)
        body=body.replace('#000000',c)
        self.raw(f'<g data-role="math" id="{pre}group" inkscape:label="Equation" transform="translate({fmt(a)} {fmt(b)}) scale({fmt(scale)})" fill="{c}"><title>{escape(tex)}</title>{body}</g>')
    def tile(self,x,y,w,h,c,cols=5,rows=5,vals=None,seed=3,gap=1.5):
        import random
        rnd=random.Random(seed)
        for j in range(rows):
            for i in range(cols):
                val=vals[j][i] if vals is not None else rnd.uniform(.12,.91)
                self.box(x+i*w/cols,y+j*h/rows,w/cols-gap,h/rows-gap,tint(c,val))
    def slab(self,x,y,w,h,d,c=B,cols=5,rows=6,seed=5):
        dy=d*.48
        self.poly([(x,y),(x+d,y-dy),(x+d+w,y-dy),(x+w,y)],tint(c,.22),c,1.3)
        self.poly([(x+w,y),(x+w+d,y-dy),(x+w+d,y+h-dy),(x+w,y+h)],tint(c,.70),c,1.3)
        self.tile(x,y,w,h,c,cols,rows,seed=seed)
        self.box(x,y,w,h,'none',c,1.5)
        for j in range(1,int(d//6)):
            self.line([(x+w+6*j,y-2.88*j),(x+w+6*j,y+h-2.88*j)],W,1.3)
    def photo(self,path,x,y,w,h,name='Scene'):
        p=Path(path)
        with Image.open(p) as im:
            mime={'PNG':'png','JPEG':'jpeg'}[im.format]
        enc=base64.b64encode(p.read_bytes()).decode('ascii')
        self.raw(f'<image id="{self.key("image")}" inkscape:label={quoteattr(name)} x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/{mime};base64,{enc}"/>')
    def check(self):
        issues=list(self.issues)
        for i,(x,y,X,Y,label) in enumerate(self.tags):
            if min(x,y,self.w-X,self.h-Y)<2:issues.append('edge '+label)
            for a,b,A,D,lab in self.tags[i+1:]:
                if min(A,X)-max(x,a)>2 and min(D,Y)-max(b,y)>2:issues.append('text '+label+' / '+lab)
            for pp,lab in self.edges:
                for (u,v),(r,s) in zip(pp,pp[1:]):
                    if (u==r and x-1<u<X+1 and min(max(v,s),Y)-max(min(v,s),y)>1) or (v==s and y-1<v<Y+1 and min(max(u,r),X)-max(min(u,r),x)>1):
                        issues.append('arrow '+label+' / '+lab)
        return issues
    def save(self,path):
        p=Path(path);p.parent.mkdir(exist_ok=True,parents=True)
        root=f'<svg xmlns="{S}" xmlns:xlink="{XL}" xmlns:inkscape="{INK}" version="1.1" width="{self.mm}mm" height="{fmt(self.mm*self.h/self.w)}mm" viewBox="0 0 {self.w} {self.h}">'
        data=[root,'<title>'+escape(self.title)+'</title>','<desc>'+escape(self.desc)+'</desc>','<defs>',*self.defs.values(),'</defs>',f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>',*self.body,'</svg>']
        p.write_text('\n'.join(data),encoding='utf-8')
        return self.check()
