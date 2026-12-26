#!/usr/bin/env python3
"""Check a working copy or an exported public tree, without using the network."""
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT
ASSETS = SKILL / 'assets'
REF = SKILL / 'references'
sys.path.insert(0, str(SKILL / 'scripts'))
from figure_styles import STYLES, style_for, style_query
from publish import inspect, read_svg, render, tag


def require(test, message):
    if not test:
        raise ValueError(message)


def load(file):
    return json.loads(file.read_text(encoding='utf-8'))


def check_tracked_papers(records):
    """Catch accidental git add -f of local-only material, including renamed copies."""
    if not (ROOT / '.git').exists():
        return
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
    files = set(tracked.decode('utf-8').strip('\0').split('\0'))
    folders = tuple((ASSETS / part).relative_to(ROOT).as_posix() + '/'
                    for part in ('paper-figures', 'open-figures'))
    expected = {(ASSETS / r['file']).relative_to(ROOT).as_posix() for r in records if r.get('reuse')}
    copies = {f for f in files if f.startswith(folders) and f.endswith('.png')}
    require(expected == copies, f'Review tracked papers: {sorted(copies ^ expected)}')
    restricted = {r['png_sha256'] for r in records if not r.get('reuse')}
    for file in files:
        if Path(file).suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp', '.pdf'):
            blob = subprocess.check_output(['git', 'show', ':' + file], cwd=ROOT)
            require(hashlib.sha256(blob).hexdigest() not in restricted, 'Local-only image staged: '+file)
    print(f'Git index · {len(copies)} attributed paper images · no local-only copies')


def check_library():
    records = load(REF/'paper-figures.json')
    for attr in ('key', 'file', 'png_sha256'):
        require(len({row[attr] for row in records}) == len(records), 'Duplicate '+attr)
    require(len({(r['title'].casefold(), r['figure']) for r in records}) == len(records),
            'Duplicate paper and figure')
    public, local = 0, 0
    credits = (REF/'open-figures.md').read_text(encoding='utf-8')
    grid = (ASSETS/'open-figures'/'README.md').read_text(encoding='utf-8')
    picks = [r for r in records if r['file'].startswith('open-figures/')]
    require(len(picks) == len({r['source_sha256'] for r in picks}) == grid.count('<img '),
            'Selection should include one preview per paper')
    for r in picks:
        require(r.get('reuse') and Path(r['file']).name in grid
                and 'open-figures.md#'+r['key'].lower() in grid, 'Selection entry '+r['key'])
    indexed = set()
    for r in records:
        p = ASSETS / r['file']
        require(p.resolve().is_relative_to(ASSETS.resolve()), str(p))
        indexed.add(p)
        require(r['source'].endswith('#page='+str(r['page'])), 'Source page '+r['key'])
        if r.get('reuse'):
            info = r['reuse']
            require(info['license_url'] == 'https://creativecommons.org/licenses/by/4.0/' and
                    info['license'] == 'CC BY 4.0', 'Review licensing for '+r['key'])
            for field in ('authors', 'record', 'license_evidence', 'changes', 'notice'):
                require(info.get(field), 'Missing '+field+' for '+r['key'])
            require(p.is_file() and r['file'] in credits and r['source'] in credits and
                    ', '.join(info['authors']) in credits, 'Missing credit or file '+str(p))
            public += 1
        else:
            require((ASSETS/r['sketch']).is_file(), 'Missing public schematic '+r['key'])
        if p.is_file():
            require(hashlib.sha256(p.read_bytes()).hexdigest() == r['png_sha256'], 'Image changed '+str(p))
            with Image.open(p) as im:
                require(list(im.size) == r['resolution'], 'Resolution '+str(p))
                im.verify()
            local += 1
    for folder in ('paper-figures', 'open-figures'):
        for p in (ASSETS/folder).glob('*.png'):
            require(p in indexed, 'Unindexed file '+str(p))
    html = (ASSETS/'papers.html').read_text(encoding='utf-8')
    js = json.loads(re.search(r'^const data=(.*);$', html, flags=re.M)[1])
    by_key = {r['key']: r for r in records}
    require(len(js) == len(records) and {r['key'] for r in js} == set(by_key), 'Gallery index')
    for r in js:
        ref = by_key[r['key']]
        require(all(ref.get(k) == v for k, v in r.items()) and ref.get('reuse') == r.get('reuse'),
                'Regenerate gallery data for '+r['key'])
    with (ASSETS/'palette.csv').open(encoding='utf-8-sig') as handle:
        swatches = list(csv.DictReader(handle))
    require(len(swatches) == len({s['id'] for s in swatches}) == 100, 'Colour palette IDs')
    require(len(list(ASSETS.glob('gallery-*.svg'))) == len(load(REF/'gallery.json')) == 20,
            'Expected 20 original schematics')
    print(f'{len(records)} records, {public} shareable, {local} images present, 20 schematics, 100 palettes')
    check_tracked_papers(records)


def check_figures(edition):
    ET.parse(edition / 'title.svg')
    print('Checking artwork in', edition.relative_to(ROOT))
    options = style_query()['questions'][0]['options']
    require([style_for(x) for x in options] == list(STYLES), 'Selection mismatch')
    for style in STYLES:
        name = style.number + '-' + style.key
        folder = edition/'architecture'/name
        src = read_svg(folder/'figure.editable.svg')
        view, counts = inspect(src)
        require(src.find(tag('metadata')).get('data-figure-style') == style.key, name)
        pub = folder/'figure.svg'
        pubroot = read_svg(pub)
        other, result = inspect(pubroot, False)
        require(view == other and not result['labels'] and counts['edges'] == result['edges'],
                'Outlines, viewport or edges '+name)
        require(not counts['photos'] and counts['nodes'] > 2, 'Vector source '+name)
        with Image.open(folder/'figure.png') as image:
            require(max(image.size) == 3200, 'Unexpected size '+name)
            rgb = image.convert('RGB')
            if style.key == 'mono':
                channels = rgb.split()
                require(len({band.tobytes() for band in channels}) == 1, 'Found colour in mono')
            proof = render(pub.read_bytes(), *image.size)
            # Different Cairo/librsvg versions can antialias outlines differently.
            if rgb.tobytes() != proof.tobytes():
                from PIL import ImageChops, ImageStat
                delta = ImageStat.Stat(ImageChops.difference(rgb, proof)).mean
                require(max(delta) < 1, 'Review PNG against vector source '+name)
        print(f"{name} · {counts['labels']} labels · {counts['nodes']} groups · {counts['edges']} arrows")


def check_links():
    pages = [ROOT/'README.md', ROOT/'README.zh-CN.md', SKILL/'SKILL.md', ASSETS/'open-figures'/'README.md', *REF.glob('*.md')]
    for path in pages:
        body = re.sub(r'```.*?```', '', path.read_text(encoding='utf-8'), flags=re.S)
        targets = re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', body)
        for link in targets:
            address = next(s for s in link if s)
            if address.startswith(('https://', 'http://')):
                continue
            rel, _, fragment = address.partition('#')
            dest = (path.parent / rel).resolve() if rel else path
            require(dest.is_relative_to(ROOT) and dest.exists(), f'{path.name} → {address}')
            if fragment and dest.suffix == '.md':
                data = dest.read_text(encoding='utf-8')
                headings = [t.strip().lower().replace(' ', '-') for t in re.findall(r'^#+\s+(.+)$', data, re.M)]
                require(f'id="{fragment}"' in data or fragment in headings, f'{path.name} → {address}')
    for path in ASSETS.glob('*.svg'):
        ET.parse(path)
    print(f'{len(pages)} Markdown files · local links and SVG syntax OK')


if __name__ == '__main__':
    check_library()
    for edition in (ROOT / 'docs', ROOT / 'docs' / 'zh-CN'):
        check_figures(edition)
    check_links()
