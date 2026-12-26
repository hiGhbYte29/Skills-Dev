#!/usr/bin/env python3
"""Publish a grouped, self-contained SVG and inspect color/gray proofs at physical width.
Uses Cairo/librsvg for rasterization. Default outlining covers the simple labels of diagram.py.
"""
from pathlib import Path
from functools import lru_cache
import argparse, base64, copy, ctypes as C, io, json, math, re, subprocess, sys
from xml.etree import ElementTree as ET
from PIL import Image, ImageChops, ImageOps
S='http://www.w3.org/2000/svg'
XL='http://www.w3.org/1999/xlink'
INK='http://www.inkscape.org/namespaces/inkscape'
for prefix,ns in [('',S),('xlink',XL),('inkscape',INK)]: ET.register_namespace(prefix,ns)
tag=lambda a:'{'+S+'}'+a
local=lambda a:a.rsplit('}',1)[-1]
def fmt(x): return f'{x:.5f}'.rstrip('0').rstrip('.') or '0'

@lru_cache(maxsize=20)
def font(family='Noto Sans CJK SC',bold=False):
    from fontTools.ttLib import TTFont
    spec=family+(':weight=bold' if bold else ':weight=regular')
    info=subprocess.check_output(['fc-match','-f','%{file}|%{index}',spec],text=True)
    path,idx=info.split('|')
    face=TTFont(path,fontNumber=int(idx or '0'),lazy=True)
    return face, face.getBestCmap(),face['head'].unitsPerEm

@lru_cache(maxsize=32768)
def character(char,family,bold):
    for f in (family,'Noto Sans CJK SC','DejaVu Sans','Noto Sans Math','Noto Sans Symbols 2'):
        file,cmap,unit=font(f,bold)
        if ord(char) in cmap:
            name=cmap[ord(char)]
            return f,name,file['hmtx'][name][0]/unit
    raise ValueError(f'Missing glyph {char!r} U+{ord(char):04X}')
def width(s,size,bold=False,family='Noto Sans CJK SC'):
    return size*sum(character(c,family,bold)[2] for c in str(s))

def outline(root):
    """Leave each label as an accessible vector group. Reuse glyphs within this file."""
    from fontTools.pens.svgPathPen import SVGPathPen
    chars={}
    used_ids={a.get('id') for a in root.iter()}
    defs=ET.Element(tag('defs'))
    def expand(node,props):
        props=dict(props)
        for key in ('font-family','font-size','font-weight','font-style','text-anchor'):
            if key in node.attrib:props[key]=node.get(key)
        if local(node.tag)!='text':
            for child in list(node):expand(child,props)
            return
        if (len(node) or any(k in node.attrib for k in ('style','dx','dy','textLength','rotate','dominant-baseline','letter-spacing'))):
            raise ValueError('Simple horizontal labels required. For styled or complex text use a shaping-aware editor or --keep-text.')
        family=props.get('font-family','Noto Sans CJK SC').split(',')[0].strip("\"' ")
        style=props.get('font-style','normal')
        if style not in ('normal','italic'):
            raise ValueError('Use a normal or italic face for simple labels.')
        if style=='italic':family+=':slant=italic'
        size=float(props.get('font-size','16').removesuffix('px'))
        bold=props.get('font-weight','normal') in ('600','700','800','900','bold')
        text=node.text or ''
        x,y=float(node.get('x','0')),float(node.get('y','0'))
        x-=width(text,size,bold,family)*{'start':0,'middle':.5,'end':1}[props.get('text-anchor','start')]
        for key in ('x','y','text-anchor','font-family','font-size','font-weight','font-style','{http://www.w3.org/XML/1998/namespace}space'):
            node.attrib.pop(key,None)
        node.tag=tag('g');node.set('aria-label',text);node.text=None
        for ch in text:
            f,g,adv=character(ch,family,bold)
            face,_,unit=font(f,bold); k=f,g,bold
            if not ch.isspace():
                if k not in chars:
                    pen=SVGPathPen(face.getGlyphSet());face.getGlyphSet()[g].draw(pen)
                    d=pen.getCommands()
                    if not d:raise ValueError('Empty glyph '+ch)
                    gid='shape'+str(len(chars)+1)
                    while gid in used_ids:gid='_op_'+gid
                    ET.SubElement(defs,tag('path'),id=gid,d=d)
                    chars[k]=gid
                use=ET.SubElement(node,tag('use'),transform=f'translate({fmt(x)} {fmt(y)}) scale({size/unit:.9f} {-size/unit:.9f})')
                use.set('{'+XL+'}href','#'+chars[k])
            x+=size*adv
    expand(root,{})
    root.insert(0,defs)
    return len(chars)

def inspect(root,editable=True):
    if root.tag!=tag('svg'):raise ValueError('Expected a native SVG root with its XML namespace.')
    vb=list(map(float,re.split(r'[\s,]+',root.get('viewBox','').strip())))
    if len(vb)!=4 or not all(map(math.isfinite,vb)) or min(vb[2:])<=0:raise ValueError('Invalid viewBox')
    ids=set();refs=set();counts={'labels':0,'nodes':0,'edges':0,'photos':0,'shapes':0}
    def visit(obj,hidden=False):
        name=local(obj.tag)
        if name in ('script','foreignObject','style','iframe','animate','set','animateTransform'):raise ValueError('Use static, native SVG with direct attributes: '+name)
        hidden=hidden or name in ('defs','clipPath','marker','symbol','mask') or obj.get('display')=='none' or obj.get('visibility')=='hidden'
        if 'id' in obj.attrib:
            key=obj.get('id')
            if key in ids:raise ValueError('Duplicate SVG id '+key)
            ids.add(key)
        for k,v in obj.attrib.items():
            a=local(k)
            if a.startswith('on') or '@import' in v:raise ValueError('Non-static SVG attribute')
            if a=='href':
                if v.startswith('#'):refs.add(v[1:])
                elif name=='image' and re.match(r'^data:image/(?:png|jpeg);base64,',v):
                    b=base64.b64decode(v.split(',',1)[1],validate=True)
                    with Image.open(io.BytesIO(b)) as im:
                        if im.format not in ('PNG','JPEG'): raise ValueError('Expected embedded JPEG or PNG')
                        im.verify()
                    counts['photos']+=1
                else:raise ValueError('External asset or link. Embed media, put source URLs in desc or caption.')
            if 'url(' in v:
                for val in re.findall(r'url\((.*?)\)',v):
                    val=val.strip("\"' ")
                    if not val.startswith('#'):raise ValueError('Unembedded SVG payload')
                    refs.add(val[1:])
        if not hidden:
            if name=='text' and ''.join(obj.itertext()).strip():counts['labels']+=1
            if name=='g' and obj.get('data-role')=='node' and obj.get('id') and obj.get('{'+INK+'}label'):counts['nodes']+=1
            if name in ('path','line','polyline') and obj.get('data-role')=='edge' and obj.get('id'):counts['edges']+=1
            if name in ('path','line','polyline','polygon','circle','ellipse','rect'):counts['shapes']+=1
        for child in obj:visit(child,hidden)
    visit(root)
    if refs-ids:raise ValueError('Dangling SVG reference(s): '+str(refs-ids))
    if editable and any(counts[k]==0 for k in ('labels','nodes','edges','shapes')):
        raise ValueError('Editable SVG needs text, named node groups, distinct edge paths and vector graphics. See scripts/diagram.py. '+repr(counts))
    return vb,counts

class Rect(C.Structure):
    _fields_=[(s,C.c_double) for s in ('x','y','w','h')]
def render(data,w,h):
    """Linux reference renderer. Render direct from bytes so resources cannot depend on the source path."""
    svg=C.CDLL('librsvg-2.so.2');cc=C.CDLL('libcairo.so.2');go=C.CDLL('libgobject-2.0.so.0')
    p,i,st=C.c_void_p,C.c_int,C.c_char_p
    def fn(lib,name,r,*args):
        f=getattr(lib,name);f.argtypes=list(args);f.restype=r;return f
    doc=fn(svg,'rsvg_handle_new_from_data',p,st,C.c_size_t,p)(data,len(data),None)
    if not doc:raise ValueError('librsvg failed to open SVG')
    surface=fn(cc,'cairo_image_surface_create',p,i,i,i)(0,w,h)
    cr=fn(cc,'cairo_create',p,p)(surface)
    try:
        ok=fn(svg,'rsvg_handle_render_document',i,p,p,C.POINTER(Rect),p)(doc,cr,C.byref(Rect(0,0,w,h)),None)
        if not ok or fn(cc,'cairo_status',i,p)(cr):raise ValueError('Vector render failed')
        fn(cc,'cairo_surface_flush',None,p)(surface)
        addr=fn(cc,'cairo_image_surface_get_data',p,p)(surface)
        buff=C.string_at(addr,w*h*4)
        im=Image.frombytes('RGBa',(w,h),buff,'raw','BGRa' if sys.byteorder=='little' else 'aRGB').convert('RGBA')
        bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im)
        return bg.convert('RGB')
    finally:
        fn(cc,'cairo_destroy',None,p)(cr);fn(cc,'cairo_surface_destroy',None,p)(surface)
        fn(go,'g_object_unref',None,p)(doc)

def read_svg(p):
    data=Path(p).read_bytes()
    if re.search(br'<!DOCTYPE|<!ENTITY|<\?xml-stylesheet',data,re.I):
        raise ValueError('Remove DTDs and external resources.')
    return ET.fromstring(data)

def publish(editable,long_edge=3200,width_mm=180,proof=None,keep_text=False,dpi=None):
    p=Path(editable)
    if not p.name.endswith('.editable.svg'):raise ValueError('Use a name ending in .editable.svg')
    root=read_svg(p)
    vb,counts=inspect(root)
    w,h=vb[2:]
    if width_mm<=0 or (dpi is not None and dpi<=0):raise ValueError('Expected positive physical dimensions.')
    if dpi is not None:long_edge=round(width_mm*dpi/25.4*max(w,h)/w)
    if long_edge<=0:raise ValueError('Invalid long edge')
    iw,ih=(max(1,round(s*long_edge/max(w,h))) for s in (w,h))
    dest=p.with_name(p.name.removesuffix('.editable.svg')+'.svg')
    out=copy.deepcopy(root)
    out.set('width',fmt(width_mm)+'mm');out.set('height',fmt(width_mm*h/w)+'mm')
    stats={'source':p.name,'viewBox':vb,'width_mm':width_mm,'px':[iw,ih],'nominal_dpi':round(iw*25.4/width_mm,2),**counts}
    if not keep_text:
        if any(el.get('style') for el in out.iter() if local(el.tag) in ('text','g','svg')):
            raise ValueError('Use direct font attributes with this outliner')
        stats['unique_glyphs']=outline(out)
    inspect(out,False)
    data=ET.tostring(out,encoding='utf-8',xml_declaration=True)
    image=render(data,iw,ih)
    gray=ImageOps.grayscale(image)
    bb=gray.point([255 if i<242 else 0 for i in range(256)]).getbbox()
    if not bb:raise ValueError('Blank render')
    stats['ink_margins_px']=[bb[0],bb[1],iw-bb[2],ih-bb[3]]
    stats['warnings']=[]
    if min(stats['ink_margins_px'])<2:stats['warnings'].append('Ink touches an edge. Confirm intended bleed or expand viewBox.')
    fs=[float(el.get('font-size').removesuffix('px')) for el in root.iter(tag('text')) if el.get('font-size')]
    if fs:
        stats['min_nominal_pt']=round(min(fs)*width_mm/w*72/25.4,2)
        if stats['min_nominal_pt']<6.8:stats['warnings'].append('Small nominal labels, inspect at print width. Check transformed text separately.')
    dest.write_bytes(data)
    image.save(dest.with_suffix('.png'),dpi=(iw*25.4/width_mm,)*2)
    if proof:
        proof=Path(proof);proof.mkdir(parents=True,exist_ok=True)
        pw=round(width_mm*150/25.4);ph=round(pw*h/w)
        small=image.resize((pw,ph),Image.Resampling.LANCZOS)
        small.save(proof/'print.png',dpi=(150,150))
        ImageOps.grayscale(small).save(proof/'gray.png',dpi=(150,150))
        edit=render(ET.tostring(root,encoding='utf-8'),pw,ph)
        edit.save(proof/'editable.png',dpi=(150,150))
        (proof/'export.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return stats
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('svg',type=Path)
    ap.add_argument('--width-mm',type=float,default=180)
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--long-edge',type=int,default=3200)
    group.add_argument('--dpi',type=float)
    ap.add_argument('--proof-dir',type=Path)
    ap.add_argument('--keep-text',action='store_true',help='For typography proofing only. Verify target fonts before sharing.')
    a=ap.parse_args()
    print(json.dumps(publish(a.svg,a.long_edge,a.width_mm,a.proof_dir,a.keep_text,a.dpi),ensure_ascii=False))
