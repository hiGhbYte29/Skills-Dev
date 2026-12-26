#!/usr/bin/env python3
"""Generate the GitHub gallery, attribution index and offline browser data."""
import json
import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
REF = SKILL / 'references'
ASSETS = SKILL / 'assets'
FIELDS = ('key', 'id', 'model', 'figure', 'page', 'source', 'edition', 'author',
          'venue', 'year', 'file', 'style', 'topic', 'title', 'note', 'sketch',
          'sketch_caption', 'tags', 'reuse')
STYLES = ('Open layout', 'Layered architecture', 'Workflow panels', 'Monochrome line art')


def name(r):
    return f"{r['model']} · Fig. {r['figure']}"


def group(rows):
    for n, label in enumerate(STYLES, start=1):
        yield f'{n:02} {label}', [r for r in rows if r['style'] == f'{n:02}']


def selection(rows):
    """A compact matrix of the new collection. Every preview links to its full credit."""
    out = [
        f'# Method figures at a glance · {len(rows)} examples', '',
        f'One figure from each of {len({r["title"] for r in rows})} papers. Select an image or its title '
        'to see the full-size figure, author list, source page and license evidence. Author links lead to papers.', '',
        'All images here use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). '
        'Figures or panels were cropped from the cited PDFs and rendered as PNGs without their captions. '
        'Keep the [full credits and change notes](../../references/open-figures.md) when sharing.', '',
        ' · '.join(f'[{title}](#{title.lower().replace(" ", "-")})' for title, _ in group(rows)), '',
    ]
    for title, entries in group(rows):
        out.extend([f'## {title}', ''])
        # Use short tables so a tall figure never sets the height of the entire grid.
        for offset in range(0, len(entries), 3):
            batch = entries[offset:offset+3]
            labels, previews, notes, authors = [], [], [], []
            for r in batch:
                target = '../../references/open-figures.md#' + r['key'].lower()
                labels.append(f'[{name(r)}]({target})')
                w, h = r['resolution']
                width = min(255, round(w * 170 / h))
                image = Path(r['file']).name
                previews.append(f'<a href="{target}"><img src="{image}" width="{width}" alt="{r["topic"]}"></a>')
                notes.append(r['topic'])
                info = r['reuse']
                authors.append(f'[{r["author"]}]({info["record"]}) · [CC BY 4.0]({info["license_url"]})')
            for row in (labels, [':---:'] * len(batch), previews, notes, authors):
                out.append('| ' + ' | '.join(row) + ' |')
            out.append('')
    return '\n'.join(out)


def credits(rows):
    out = [
        '# Openly licensed figures', '',
        f'Enlarge any of these **{len(rows)} figures** by selecting the image. Each entry gives the authors, '
        'edition, PDF page, license evidence and changes made to the source.', '',
        '[Contact sheet](../assets/open-figures/README.md) · [All paper figures](paper-figures.md) · '
        '[Original schematics](gallery.md) · [Offline browser](../assets/papers.html)', '',
        'When sharing a figure, retain the authors, work, source, copyright notice and '
        '[CC BY 4.0 link](https://creativecommons.org/licenses/by/4.0/). Describe any cropping, translation or other '
        'changes. The [legal text](https://creativecommons.org/licenses/by/4.0/legalcode) includes disclaimers. '
        'These licenses cover only the material the respective rights holders can license. '
        'Check other papers, datasets and project code separately.', '',
        'Evidence is edition-specific. The [ACL copyright statement](https://aclanthology.org/faq/copyright/) '
        'covers ACL-owned material from 2016 onward. For JMLR, see the first page of the article. '
        'For arXiv, check **View license** on the linked version. The '
        '[standard arXiv distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html) '
        'alone does not establish public redistribution rights.', '',
        ' · '.join(f'[{title}](#{title.lower().replace(" ", "-")})' for title, _ in group(rows)), '',
    ]
    for title, entries in group(rows):
        out.extend([f'## {title}', ''])
        for r in entries:
            info = r['reuse']
            alt = name(r) + ', ' + r['topic']
            img = '../assets/' + r['file']
            out.extend([
                f'<a id="{r["key"].lower()}"></a>', '',
                f'### {name(r)} · {r["topic"]}', '',
                f'[![{alt}]({img})]({img})', '',
                r['note'], '',
                f'**{", ".join(info["authors"])}**<br>',
                f'[{r["title"]}]({info["record"]}) · {info["notice"]}<br>',
                f'[{r["edition"]} · p. {r["page"]} · Fig. {r["figure"]}]({r["source"]}) · '
                f'[{info["license"]}]({info["license_url"]}) · [License evidence]({info["license_evidence"]})<br>',
                info['changes'], '',
            ])
    return '\n'.join(out)


def index(rows):
    public = sum(bool(r.get('reuse')) for r in rows)
    papers = len({r['title'].casefold() for r in rows})
    out = [
        '# Index of paper figures', '',
        f'**{len(rows)} figures from {papers} papers** · [**{public} images with full credits**](open-figures.md). '
        'Choose an example to see its credited image or open the corresponding PDF page.', '',
        '[Offline browser](../assets/papers.html) · [Schematic index](gallery.md) · '
        '[Figure numbers, crops and sources](paper-figures.json)', '',
        'Open the browser from a local copy of the entire directory to filter by topic, style and license. '
        'Count pages from the first PDF page. Figure numbers and licenses refer to the linked edition. '
        'An author version may differ from the proceedings.', '',
        '“Link only” means the public package omits that image. Photos, dataset samples and excerpts within a paper '
        'may have separate rights. Review each figure individually. The `file` field points to a possible local copy. '
        'Only records with `reuse` include a paper image in the public package.', '',
    ]
    for title, entries in group(rows):
        out.extend([f'## {title}', '', '| Example | Paper and page | Access | What to look for |',
                    '|---|---|---|---|'])
        for r in entries:
            open_copy = bool(r.get('reuse'))
            target = 'open-figures.md#' + r['key'].lower() if open_copy else r['source']
            note = r['note'].replace('|', '&#124;')
            venue = f"{r['venue']} {r['year']}"
            out.append(f'| [{name(r)}]({target}) | [{venue} · p.{r["page"]}]({r["source"]}) | '
                       f'{"CC BY 4.0" if open_copy else "Link only"} | {note} |')
        out.append('')
    return '\n'.join(out)


def rebuild():
    rows = json.loads((REF / 'paper-figures.json').read_text(encoding='utf-8'))
    by_style = sorted(rows, key=lambda r: (r['style'], not bool(r.get('reuse')), r['model']))
    reusable = [r for r in by_style if r.get('reuse')]
    selected = [r for r in reusable if r['file'].startswith('open-figures/')]
    (ASSETS / 'open-figures' / 'README.md').write_text(selection(selected), encoding='utf-8')
    (REF / 'open-figures.md').write_text(credits(reusable), encoding='utf-8')
    (REF / 'paper-figures.md').write_text(index(by_style), encoding='utf-8')
    # Keep JavaScript embedded for direct file:// use.
    view = ASSETS / 'papers.html'
    raw = view.read_text(encoding='utf-8')
    records = [{k: r[k] for k in FIELDS if k in r} for r in by_style]
    js = json.dumps(records, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    raw, count = re.subn(r'^const data=\[.*?\];?$', lambda _: 'const data='+js+';',
                         raw, count=1, flags=re.M)
    if not count:
        raise ValueError('Gallery template must contain one const data line.')
    view.write_text(raw, encoding='utf-8')
    print(f'{len(rows)} references, {len(reusable)} distributable figures')


if __name__ == '__main__':
    rebuild()
