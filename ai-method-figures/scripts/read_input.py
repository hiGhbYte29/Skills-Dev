#!/usr/bin/env python3
"""Extract evidence adjacent to a figure. Figures and sketches still require visual inspection."""
import argparse, json, re, subprocess, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

def read(path, pages=None, out=None):
    p=Path(path).resolve(strict=True)
    if not p.is_file(): raise ValueError(f"Input is not a file: {p}")
    ext=p.suffix.lower()
    result={'file':str(p),'kind':ext[1:],'items':[],'warnings':[]}
    add=result['items'].append
    if out: out=Path(out).absolute(); out.mkdir(exist_ok=True,parents=True)
    if ext in ('.txt','.md','.markdown'):
        for i,s in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
            if s.strip():add({'line':i,'text':s})
        if ext!='.txt':
            result['relative_to']=str(p.parent)
            result['warnings'].append('Check references, equations and embedded images separately.')
    elif ext=='.docx':
        with zipfile.ZipFile(p) as z:
            w='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
            def docxml(name):
                if z.getinfo(name).file_size>64*1024*1024:raise ValueError('Review large Word part separately.')
                return ET.fromstring(z.read(name))
            body=docxml('word/document.xml')
            for i,p0 in enumerate(body.iter(w+'p'),1):
                parts=[]
                for node in p0.iter():
                    if node.tag in (w+'tab',w+'br'):parts.append(' ')
                    elif node.tag.rsplit('}',1)[-1]=='t' and node.text: parts.append(node.text)
                if parts:add({'paragraph':i,'text':''.join(parts)})
            result['media']=[s for s in z.namelist() if s.startswith('word/media/')]
            result['warnings'].append('Paragraph numbers are XML order. Render Word to verify tables, equations, revisions, text boxes and media.')
    elif ext=='.pdf':
        if not pages: raise ValueError('Select PDF pages with --pages 2,4-6 (PDF numbering, starting from 1).')
        seen=set()
        for sel in pages.split(','):
            m=re.fullmatch(r'([1-9]\d*)(?:-([1-9]\d*))?',sel.strip())
            if not m:raise ValueError('Invalid page range.')
            i=int(m[1]);j=int(m[2] or m[1])
            if j<i:raise ValueError('Page range is reversed.')
            for n in range(i,j+1):
                if n in seen:continue
                seen.add(n)
                cmd=['-f',str(n),'-l',str(n)]
                t=subprocess.check_output(['pdftotext','-enc','UTF-8','-layout',*cmd,str(p),'-']).decode('utf-8').strip()
                o={'page':n,'text':t}
                if not t: result['warnings'].append(f'Page {n} has no text layer. Inspect the page or run OCR.')
                if out:
                    dest=out/(p.stem+f'-{n:03d}')
                    subprocess.run(['pdftoppm',*cmd,'-png','-singlefile','-scale-to','1600',str(p),str(dest)],check=True)
                    o['preview']=str(dest)+'.png'
                add(o)
        result['warnings'].append('Compare equations, caption and arrow direction with rendered page. PDF text alone is insufficient.')
    elif ext in ('.png','.jpg','.jpeg','.webp'):
        from PIL import Image
        with Image.open(p) as pic:
            result['size']=list(pic.size);result['format']=pic.format;pic.verify()
        add({'inspect_image':str(p)})
        result['warnings'].append('Open the image. Record arrowheads, crossings, uncertain words and feedback endpoints. No graph was inferred from metadata.')
    else:
        raise ValueError('Provide text, Markdown, DOCX, PDF or an image. Convert legacy DOC files in an isolated office profile first.')
    return result
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('input',type=Path)
    a.add_argument('--pages',help='Physical PDF pages, e.g. 3,5-6')
    a.add_argument('--out',type=Path,help='Optional directory for JSON and PDF previews')
    opts=a.parse_args()
    result=read(opts.input,opts.pages,opts.out)
    data=json.dumps(result,ensure_ascii=False,indent=2)
    if opts.out:
        dst=opts.out/(opts.input.name+'.json')
        dst.write_text(data+'\n',encoding='utf-8')
        print(f"{dst}  {len(result['items'])} items")
    else:print(data)
