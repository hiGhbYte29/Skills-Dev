#!/usr/bin/env python3
"""Generate the GitHub gallery, attribution index and offline browser data."""
import json
import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / 'ai-method-figures'
REF = SKILL / 'references'
ASSETS = SKILL / 'assets'
FIELDS = ('key', 'id', 'model', 'figure', 'page', 'source', 'edition', 'author',
          'venue', 'year', 'file', 'style', 'topic', 'title', 'note', 'sketch',
          'sketch_caption', 'tags', 'reuse')
STYLES = ('开放式论文图', '分层架构图', '分区流程图', '黑白线稿')


def name(r):
    return f"{r['model']} 图 {r['figure']}"


def group(rows):
    for n, label in enumerate(STYLES, start=1):
        yield f'{n:02} {label}', [r for r in rows if r['style'] == f'{n:02}']


def selection(rows):
    """A compact matrix of the new collection. Every preview links to its full credit."""
    out = [
        f'# 方法图选集 · {len(rows)} 幅', '',
        f'本辑从 {len({r["title"] for r in rows})} 篇论文各选一幅方法图。'
        '点击图片或图名查看高清图、完整作者名单、原页和许可依据。点击作者查看论文。', '',
        '各图均为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。'
        '从标注版本的 PDF 裁出图或子图，省略图注并渲染为 PNG。'
        '转载时请保留[逐图署名及改动说明](../../references/open-figures.md)。', '',
        ' · '.join(f'[{title}](#{title.replace(" ", "-")})' for title, _ in group(rows)), '',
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
        '# 开放许可的论文方法图', '',
        f'这里收录 **{len(rows)} 幅**带有明确许可依据的图。'
        '点击图片可放大。每幅图下方都列出作者、版本、具体页码、许可与加工说明。', '',
        '[选集速览](../assets/open-figures/README.md) · [全部论文与图号](paper-figures.md) · '
        '[自绘结构示意](gallery.md) · [本地浏览器](../assets/papers.html)', '',
        '使用时请保留作者、作品、来源、版权说明与 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) '
        '链接，并说明裁切、翻译等改动。[许可全文](https://creativecommons.org/licenses/by/4.0/legalcode)包含免责条款。'
        '该许可仅覆盖列出的作品及相应权利人有权许可的部分。其他论文、数据集和本项目代码的授权单独判断。', '',
        '本页按具体版本核查。[ACL 的说明](https://aclanthology.org/faq/copyright/)适用于 2016 年起的 ACL 自有材料。'
        'JMLR 以文章首页为准。arXiv 以具体版本页面的 **view license** 为准，'
        '[普通 arXiv 分发许可](https://arxiv.org/licenses/nonexclusive-distrib/1.0/license.html)本身不足以确认公众转载权。', '',
        ' · '.join(f'[{title}](#{title.replace(" ", "-")})' for title, _ in group(rows)), '',
    ]
    for title, entries in group(rows):
        out.extend([f'## {title}', ''])
        for r in entries:
            info = r['reuse']
            alt = name(r) + '，' + r['topic']
            img = '../assets/' + r['file']
            out.extend([
                f'<a id="{r["key"].lower()}"></a>', '',
                f'### {name(r)} · {r["topic"]}', '',
                f'[![{alt}]({img})]({img})', '',
                r['note'], '',
                f'**{", ".join(info["authors"])}**<br>',
                f'[{r["title"]}]({info["record"]}) · {info["notice"]}<br>',
                f'[{r["edition"]} · 第 {r["page"]} 页 · 图 {r["figure"]}]({r["source"]}) · '
                f'[{info["license"]}]({info["license_url"]}) · [许可依据]({info["license_evidence"]})<br>',
                info['changes'], '',
            ])
    return '\n'.join(out)


def index(rows):
    public = sum(bool(r.get('reuse')) for r in rows)
    papers = len({r['title'].casefold() for r in rows})
    out = [
        '# 论文方法图与构图索引', '',
        f'共 **{papers} 篇论文，{len(rows)} 幅图**。其中 [**{public} 幅附图和完整署名**](open-figures.md)，'
        '其余提供具体版本的 PDF 页码链接。点击示例名称打开附有署名的图或论文原页。', '',
        '[浏览器文件](../assets/papers.html) · [自绘结构索引](gallery.md) · [图号、裁切范围与来源记录](paper-figures.json)', '',
        '请将浏览器文件连同其所在目录下载后打开。它可按主题、风格和许可筛选。'
        '条目中的页码从 PDF 首页起算。作者版本与会议版可能不同，图号与许可均以所列版本为准。', '',
        '“仅链接”表示本项目没有打包该图。部分预印本许可虽允许分享，插图内的照片、数据集样例或摘录还涉及独立来源。'
        '同一论文中的不同图片分别判断。`file` 标示可用的本地路径，只有含有 `reuse` 的条目随公开版分发。', '',
    ]
    for title, entries in group(rows):
        out.extend([f'## {title}', '', '| 图例 | 版本与原页 | 共享方式 | 可以借鉴的画法 |',
                    '|---|---|---|---|'])
        for r in entries:
            open_copy = bool(r.get('reuse'))
            target = 'open-figures.md#' + r['key'].lower() if open_copy else r['source']
            note = r['note'].replace('|', '&#124;')
            venue = f"{r['venue']} {r['year']}"
            out.append(f'| [{name(r)}]({target}) | [{venue} · p.{r["page"]}]({r["source"]}) | '
                       f'{"CC BY 4.0" if open_copy else "仅链接"} | {note} |')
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
