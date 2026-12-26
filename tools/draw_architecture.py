#!/usr/bin/env python3
"""Render the README artwork from this checkout, including the four editable figures."""
import argparse
import json
from base64 import b64encode
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from figure_styles import Figure as BaseFigure, style_for, tint
from publish import publish, read_svg, outline, inspect, render
from xml.etree import ElementTree as ET

LABELS = {}


def tr(text):
    """Translate the README artwork when the Chinese edition is requested."""
    return LABELS.get(text, text)


class Figure(BaseFigure):
    """Use the same language for rendered text, layer names and connector titles."""

    def t(self, x, y, s, *args, **kwargs):
        super().t(x, y, tr(s), *args, **kwargs)

    def group(self, name, *args, **kwargs):
        return super().group(tr(name), *args, **kwargs)

    def arr(self, pp, c=None, sw=None, dash="", name="", ah=None, key=None):
        super().arr(pp, c, sw, dash, tr(name), ah, key)


WHITE = "#FFFFFF"
DESC = ("Codex uses SKILL.md, the reference library and the requested style to plan the information flow. "
        "figure_styles.py and diagram.py build an editable SVG from vector primitives. "
        "publish.py checks references, outlines text and renders the figure. Codex verifies the meaning and print proof, then revises the source if necessary.")


def canvas(style, width, height):
    return Figure("AI Method Figures · " + tr(style_for(style).name),
                  w=width, h=height, mm=180, desc=tr(DESC), style=style)


def handles(f, x, y, w, h, color):
    """Four corner handles mark the object that can be independently repositioned."""
    f.box(x, y, w, h, "none", color, 1.5)
    for a in (x, x + w):
        for b in (y, y + h):
            f.box(a - 4, b - 4, 8, 8, WHITE, color, 1.5)


def mechanism(f, x, y, scale=1, *, mode="print", label="Two-branch example"):
    """One shared encoder, two heads. A constant miniature across all four layouts."""
    s = f.style
    mono = mode == "gray" or s.key == "mono"
    ink, one, two = (s.ink, "#484848", "#151515") if mono else (s.muted, s.first, s.second)
    with f.group(label, transform=f"translate({x} {y}) scale({scale})"):
        f.planes(0, 55, 68, 89, ink, rows=6, cols=4, count=3, name=tr("Shared features"))
        f.line([(76, 100), (105, 100)], ink, 3)
        for i, (c, yy) in enumerate(((one, 43), (two, 157))):
            f.arr([(105, 100), (105, yy), (145, yy)], c, 2.9,
                  name=tr("Shared features to branch {n}").format(n=i + 1), ah=13)
            f.planes(155, yy - 36, 57, 72, c, rows=6, cols=4, count=2, name=tr("Branch features"))
            f.a(220, yy, 251, yy, c, 2.8, name=tr("Readout for branch {n}").format(n=i + 1), ah=12)
            for j in range(5 if i == 0 else 3):
                height = 11 if i == 0 else 15
                f.box(261, yy + (j - (2 if i == 0 else 1)) * (height + 2) - height / 2,
                      24, height, tint(c, (.29, .77, 1, .63, .42)[j]))
        f.dot(105, 100, 5.5, ink)
        if mode == "edit":
            handles(f, 149, 0, 69, 86, one)


def sketch(f, x, y, scale=1):
    """A folded manuscript with a simple branch sketch."""
    s = f.style
    g, red, blue = s.muted, s.first, s.second
    with f.group("Two-branch sketch in a manuscript", transform=f"translate({x} {y}) scale({scale})"):
        f.poly([(0, 0), (145, 0), (174, 29), (174, 162), (0, 162)], WHITE, g, 2.2)
        f.poly([(145, 0), (145, 29), (174, 29)], tint(g, .16), g, 2.2)
        f.line([(17, 20), (77, 20)], g, 5)
        f.line([(17, 36), (127, 36)], tint(g, .53), 3)
        f.line([(17, 48), (97, 48)], tint(g, .53), 3)
        f.box(20, 90, 38, 32, tint(g, .08), g, 2)
        for c, ty in ((red, 78), (blue, 134)):
            f.arr([(58, 106), (83, 106), (83, ty), (113, ty)], c, 2, ah=10, name="Example branch")
            f.box(120, ty - 13, 34, 26, tint(c, .12), c, 2)
        f.dot(83, 106, 3.7, g)


def masthead():
    """A compact editorial plate for GitHub light and dark backgrounds."""
    f = Figure("[SKILLS]AI Method Figures", w=1600, h=360, mm=180, style="paper",
               desc=tr("A Codex skill for research figures. A shared representation feeds two prediction heads."))
    navy, red, blue = "#142D43", "#A73728", "#15588C"
    f.box(0, 0, 1600, 360, "#F8F8F3")
    with f.group("Title"):
        f.line([(60, 63), (135, 63)], red, 5)
        f.t(159, 62, "[SKILLS]     /     CODEX", 26, navy, True, "start", family="Liberation Sans")
        f.t(56, 169, "AI Method", 117, navy, True, "start", family="Liberation Serif")
        f.t(636, 169, "Figures", 117, red, True, "start", italic=True, family="Liberation Serif")
        f.t(63, 279, "Turn papers and sketches into editable research figures.", 36, navy, False, "start")
    # The small input / fork / output image also appears in the diagrams.
    with f.group("Shared features with two prediction heads"):
        f.planes(1072, 97, 112, 165, navy, count=4, cols=5, rows=8, name=tr("Shared encoder"))
        f.line([(1196, 180), (1233, 180)], navy, 4)
        for y, c, n in [(100, red, 1), (260, blue, 2)]:
            f.arr([(1233, 180), (1233, y), (1291, y)], c, 4, name=tr("Prediction branch {n}").format(n=n), ah=17)
            f.planes(1307, y - 57, 90, 114, c, rows=7, cols=5, count=3, name=tr("Prediction head {n}").format(n=n))
            f.a(1414, y, 1460, y, c, 4, name=tr("Output {n}").format(n=n), ah=17)
            for a in range(5):
                for b in range(2):
                    v = ((.28,.51),(.56,.37),(.85,.67),(.52,.93),(.33,.75))[a][b]
                    f.box(1476+b*21, y-52+a*21, 19, 19, tint(c, v if n == 1 else 1.18 - v))
        f.dot(1233, 180, 8, navy)
        handles(f, 1299, 35, 107, 130, red)
    return f


def paper():
    f = canvas("paper", 1520, 635)
    s = f.style
    k, g, red, blue = s.ink, s.muted, s.first, s.second
    with f.group("Sources and user choices", key="inputs"):
        f.head(165, 54, "Source material", 36)
        sketch(f, 78, 110)
        f.t(165, 320, "read_input.py", 34, k, True)
        f.note(165, 367, "Locate text and figures", 27)
        f.head(165, 469, "Style selection", 33, red)
        for i, x in enumerate((69, 133, 197, 261)):
            f.t(x, 524, f"0{i+1}", 35, red if not i else g, not i)
        f.line([(52, 554), (86, 554)], red, 4)
        f.note(165, 590, "Ask if unspecified", 25)
    f.brace(323, 104, 535, reach=24, c=g)
    f.a(354, 320, 401, 320, k, name="Source and style constraints")
    with f.group("Plan the composition", key="design"):
        f.head(563, 54, "SKILL.md", 41)
        f.note(563, 114, "Drawing and review rules", 26)
        f.a(563, 151, 563, 212, g, name="Guide the layout")
        f.head(563, 263, "Codex", 55)
        f.head(563, 325, "Trace data flow", 35)
        f.t(563, 385, "Choose a layout", 28, g)
        f.a(563, 496, 563, 433, g, name="Consult examples and palettes")
        f.head(563, 536, "references/ + assets/", 33, blue)
        f.note(563, 588, "Papers, layouts and palettes", 25)
    f.a(730, 320, 806, 320, k, name="Layout and primitives")
    with f.group("Build the vector source", key="svg-source"):
        f.head(960, 54, "Native SVG", 35)
        f.t(960, 120, "figure_styles.py", 33, red, True)
        f.note(960, 163, "Type, colors and strokes", 26)
        mechanism(f, 822, 222, .97, mode="edit", label="Two branches with the upper head selected")
        f.t(960, 469, "diagram.py", 33, blue, True)
        f.note(960, 512, "Groups, labels and edges", 26)
        f.head(960, 565, "figure.editable.svg", 32)
    f.a(1117, 320, 1177, 320, k, name="Editable source")
    with f.group("Publication and print proof", key="proof"):
        f.head(1335, 54, "Publish and review", 36)
        f.t(1335, 120, "publish.py", 33, blue, True)
        f.note(1335, 163, "Check, outline and render", 26)
        mechanism(f, 1197, 222, .97, mode="gray", label="Grayscale proof of the same diagram")
        f.t(1335, 469, "Codex checks the proof", 27, g)
        f.head(1335, 531, "figure.svg  +  figure.png", 30)
    f.arr([(1335, 561), (1335, 608), (960, 608), (960, 590)],
          blue, 2.4, "9 7", "Revise the editable source after review")
    f.t(1200, 581, "Revise", 24, blue, True)
    return f


def layers():
    """Show actual Python inheritance and the hand-offs between workflow layers."""
    f = canvas("layers", 1520, 800)
    s = f.style
    k, g, russet, teal = s.ink, s.muted, s.first, s.second

    def unit(x, y, w, label, subtitle, color, *, h=108):
        with f.group(label):
            f.box(x, y, w, h, tint(color, .041), color, 2.2)
            f.box(x, y, w, 7, color)
            f.head(x+w/2, y+h/2-15, label, 32, color, mw=w-26)
            f.note(x+w/2, y+h/2+26, subtitle, 25, g, mw=w-22)

    def port(x, y, c=g):
        f.box(x-5, y-5, 10, 10, WHITE, c, 2)

    for i, (y, title, sub) in enumerate([
            (93, "Inputs", "Evidence"), (267, "Planning", "Flow"),
            (468, "Drawing", "Primitives"), (706, "Export", "Proofs")], 1):
        with f.group(title):
            f.t(34, y-38, f"{i:02}", 25, teal, True, "start")
            f.head(34, y+2, title, 34, k, "start")
            f.note(34, y+43, sub, 25, g, "start")
    for y in (177, 355, 614):
        f.line([(34, y), (173, y)], tint(g, .4), 1.9)
    x0, middle, right = 228, 820, 1412
    centers = (410, middle, 1230)
    for i, (title, sub, col) in enumerate([
            ("read_input.py", "Read text and image metadata", k),
            ("SKILL.md", "Guide layout and color", k),
            ("Style selection", "Ask when unspecified", russet)]):
        cx = centers[i]
        unit(cx-182, 37, 364, title, sub, col)
        f.a(cx, 145, cx, 212, col, name=tr("{source} to Codex").format(source=tr(title)))
        port(cx, 145, col)
    with f.group("Layout decisions", key="plan"):
        f.box(x0, 212, right-x0, 116, k)
        f.head(359, 267, "Codex", 48, WHITE)
        f.line([(480, 233), (480, 306)], tint(k, .68), 2)
        for i, (x, note) in enumerate(((633, "Trace paths"), (931, "Place nodes"), (1240, "Set styles"))):
            f.head(x, 267, note, 31, WHITE)
            if i < 2:
                f.a(x+108, 267, x+179, 267, WHITE, 2.6, name="Next design step")
    # Inheritance is read from the subclass towards the open triangle.
    unit(228, 415, 452, "figure_styles.Figure", "Apply fonts, colors and strokes", russet, h=114)
    unit(950, 415, 462, "diagram.Figure", "Group objects, text and arrows", teal, h=114)
    f.a(454, 328, 454, 414, russet, name="Write a drawing script for the selected style")
    port(454, 328, russet)
    f.t(481, 372, "Write drawing script", 25, russet, False, "start")
    f.line([(680, 472), (927, 472)], k, 2.6)
    f.poly([(927, 460), (949, 472), (927, 484)], WHITE, k, 2.6)
    f.t(815, 442, "Inherits from", 27, k, True)
    f.t(815, 504, "Python class", 24, g)
    f.a(454, 529, 454, 646, teal, name="Save primitives and text")
    port(454, 529, teal)
    f.t(481, 586, "Save source", 25, teal, False, "start")
    unit(228, 647, 452, "figure.editable.svg", "Editable text and connectors", k)
    unit(780, 647, 258, "publish.py", "Check and outline", teal)
    unit(1138, 647, 274, "SVG  +  PNG", "Proof in Codex", teal)
    for x1, x2 in ((680, 780), (1038, 1138)):
        f.a(x1, 701, x2, 701, teal, name="Publish source" if x1 == 680 else "Export proof")
        port(x1, 701, teal)
    f.arr([(1412, 701), (1480, 701), (1480, 268), (1413, 268)],
          russet, 2.6, "9 7", "Return to layout if the proof fails")
    f.t(1447, 588, "Fix", 24, russet, True)
    return f


def panels():
    """A two-row, asymmetric layout divided by who performs the work."""
    f = canvas("panels", 1520, 836)
    s = f.style
    k, g, violet, blue, green, amber = s.ink, s.muted, s.first, s.second, "#09675B", "#974422"

    def area(x, y, w, h, c, heading, note):
        with f.group(heading, "panel"):
            f.box(x, y, w, h, tint(c, .052), tint(c, .52), 2.1, 15)
            f.head(x+28, y+51, heading, 36, c, "start")
            f.note(x+w-28, y+52, note, 25, g, "end")
            f.line([(x+28, y+92), (x+w-28, y+92)], tint(c, .32), 1.9)

    area(31, 30, 569, 335, green, "A   Supply inputs", "User and Codex")
    area(683, 30, 806, 335, blue, "B   Plan and draw", "Codex and scripts")
    area(683, 457, 806, 345, violet, "C   Publish and review", "Checks and inspection")
    area(31, 457, 569, 345, amber, "D   Deliver files", "Three uses")

    with f.group("Collect evidence and select a style", key="request"):
        sketch(f, 72, 162, .94)
        f.head(272, 169, "read_input.py", 32, green, "start")
        f.t(272, 214, "Read text or a sketch", 26, k, False, "start")
        f.head(272, 273, "Choose a style", 29, green, "start")
        f.note(272, 318, "Ask if unspecified", 25, g, "start")
    f.a(600, 215, 682, 215, green, 3.2, name="Material and style")
    with f.group("Design and vector drawing", key="authoring"):
        f.head(721, 175, "Codex", 39, blue, "start")
        f.t(722, 230, "SKILL.md and gallery", 27, k, False, "start")
        f.note(722, 279, "Trace paths, set layout", 26, g, "start")
        f.a(1023, 228, 1113, 228, blue, name="Drawing plan")
        f.head(1144, 172, "figure_styles.py", 31, blue, "start")
        f.t(1144, 213, "Type, strokes and color", 25, g, False, "start")
        f.head(1144, 270, "diagram.py", 31, blue, "start")
        f.t(1144, 310, "Editable groups and edges", 25, g, False, "start")
    f.a(1387, 365, 1387, 456, blue, name="Editable SVG")
    f.head(1354, 409, "figure.editable.svg", 27, blue, "end")
    f.arr([(803, 457), (803, 366)], violet, 3, "10 7", "Return to layout if necessary")
    f.head(835, 410, "Revise", 25, violet, "start")

    with f.group("Review content", key="checks"):
        f.head(895, 608, "Codex", 35, violet)
        f.t(895, 667, "Verify each arrow", 27)
        f.note(895, 721, "Read at print size", 25)
        f.a(1160, 664, 1065, 664, violet, name="Supply proofs for review")
        f.head(1308, 608, "publish.py", 34, violet)
        f.t(1308, 666, "Check links and outline", 27)
        f.note(1308, 721, "Export image and proofs", 25)
    f.a(683, 664, 602, 664, violet, 3.2, name="Review passed")
    f.t(641, 627, "Pass", 24, violet, True)
    with f.group("Deliverables", key="delivery"):
        for idx, (title, use) in enumerate((("figure.editable.svg", "Edit"),
                                            ("figure.svg", "Typeset"),
                                            ("figure.png", "Insert"))):
            y = 603+70*idx
            f.dot(77, y, 6, amber)
            f.head(103, y, title, 30, k, "start")
            f.t(562, y, use, 26, amber, False, "end")
    return f


def mono():
    """Trace the proofreading decision with a pair of paper flowchart connectors."""
    f = canvas("mono", 1520, 746)
    k, g = f.style.ink, f.style.muted
    f.section(47, "a", "Design the source figure", "Authoring")
    f.section(414, "b", "Publish and review", "Proofing")
    f.line([(43, 88), (1477, 88)], k, 2.2)
    f.line([(43, 454), (1477, 454)], k, 2.2)
    with f.group("Request", key="request"):
        for y, title, note in ((149, "Paper or sketch", "read_input.py"),
                               (274, "Style selection", "Set or ask")):
            f.dot(56, y, 8, WHITE, k, 2.7)
            f.head(86, y, title, 30, k, "start", mw=184)
            f.note(86, y+42, note, 26, g, "start")
    f.brace(280, 127, 315, 20, k, 2.4)
    f.a(305, 221, 367, 221, k, name="Inputs and constraints")
    with f.group("Composition", key="planning"):
        f.head(521, 150, "SKILL.md + examples", 26)
        f.a(521, 178, 521, 213, k, name="Design guidance")
        f.head(521, 253, "Codex", 47)
        f.note(521, 313, "Map paths and layout", 26)
    f.a(673, 221, 737, 221, k, name="Choose layout")
    with f.group("SVG authoring tools", key="authoring"):
        f.head(912, 147, "figure_styles.py", 34)
        f.note(912, 191, "Style the primitives", 26)
        f.line([(755, 226), (1069, 226)], k, 1.7)
        f.head(912, 261, "diagram.py", 34)
        f.note(912, 308, "Draw groups and arrows", 26)
    f.a(1085, 221, 1151, 221, k, name="Save vector objects")
    with f.group("Source figure", key="source"):
        mechanism(f, 1173, 112, .78, label="Two independently editable prediction heads")
        f.head(1306, 311, "figure.editable.svg", 31)
    f.brace(1403, 114, 266, 12, k, 1.8)
    for x, y in ((1465, 190), (71, 582)):
        f.dot(x, y, 24, k)
        f.head(x, y, "A", 29, WHITE)
    f.a(95, 582, 202, 582, k, name="Read source")
    f.a(1419, 190, 1440, 190, k, name="Continue to publication", ah=10)
    with f.group("Export script", key="export"):
        f.head(345, 552, "publish.py", 38)
        f.note(345, 611, "Check links and outline", 27)
    f.a(493, 582, 534, 582, k, name="Publication draft and proofs")
    with f.group("Quality review", key="review"):
        f.head(711, 527, "Codex review", 31)
        f.t(711, 581, "Match the source?", 26)
        f.t(711, 627, "Legible at print size?", 26)
    f.a(881, 582, 933, 582, k, name="Combine review results")
    with f.group("Acceptance test", key="gate"):
        f.poly([(934, 582), (1024, 509), (1114, 582), (1024, 655)], WHITE, k, 2.6)
        f.head(1024, 582, "Pass?", 32)
    f.a(1115, 582, 1217, 582, k, name="Deliver the three files on success")
    f.head(1165, 548, "Yes", 26)
    with f.group("Final files", key="deliverables"):
        f.brace(1246, 498, 662, -18, k)
        for i, label in enumerate(("figure.editable.svg", "figure.svg", "figure.png")):
            f.t(1261, 524+57*i, label, 28, k, True, "start")
    f.arr([(1024, 655), (1024, 705), (71, 705), (71, 608)], k, 2.4, "9 7",
          "Revise the source and republish after a failed check")
    f.head(557, 672, "No. Revise the source and republish.", 26)
    return f


DESIGNS = (paper, layers, panels, mono)


def comparison(destination, proof):
    """Render a two-by-two proof from the four self-contained vector drawings."""
    plate = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        'viewBox="0 0 2048 1224"><rect width="2048" height="1224" fill="white"/>',
        '<path d="M1024 30V1194 M28 612H2020" fill="none" stroke="#D5DCDF" stroke-width="2"/>',
    ]
    for i, design in enumerate(DESIGNS):
        style = style_for(design.__name__)
        svg = destination / 'architecture' / f'{style.number}-{style.key}' / 'figure.svg'
        source = b64encode(svg.read_bytes()).decode('ascii')
        title = tr(style.name) + ('   ·   ' + tr('Default') if i == 0 else '')
        family = 'Noto Serif CJK SC' if LABELS else 'Liberation Serif'
        plate.extend([
            f'<g transform="translate({1024*(i%2)} {612*(i//2)})">',
            f'<text x="42" y="54" font-family="Liberation Serif" font-weight="bold" '
            f'font-size="39" fill="{style.first}">{style.number}</text>',
            f'<text x="105" y="53" font-family="{family}" font-weight="bold" '
            f'font-size="30" fill="#182737">{title}</text>',
            f'<image x="26" y="68" width="972" height="526" preserveAspectRatio="xMidYMid meet" '
            f'xlink:href="data:image/svg+xml;base64,{source}"/></g>',
        ])
    plate.append('</svg>')
    render(''.join(plate).encode(), 2560, 1530).save(proof / 'overview.png')


def draw(destination, proof, selected):
    for design in DESIGNS:
        if selected and design.__name__ != selected:
            continue
        f = design()
        name = f.style.number + '-' + f.style.key
        src = destination / 'architecture' / name / 'figure.editable.svg'
        errors = f.save(src)
        if errors:
            raise ValueError(f'{name}: {errors}')
        stats = publish(src, 3200, 180, proof / name)
        if stats['warnings']:
            raise ValueError(f'{name}: {stats["warnings"]}')
        print(f"{name}  {stats['px']}  {stats['labels']} labels  "
              f"{stats['edges']} connectors  {stats['min_nominal_pt']} pt")
    if selected:
        return
    # Only the outlined title plate belongs in the README. Keep editable proofs outside Git.
    hero = masthead()
    tmp = proof / 'title.editable.svg'
    issues = hero.save(tmp)
    if issues:
        raise ValueError(issues)
    document = read_svg(tmp)
    inspect(document)
    outline(document)
    inspect(document, False)
    data = ET.tostring(document, encoding='utf-8', xml_declaration=True)
    (destination / 'title.svg').write_bytes(data)
    render(data, 1200, 270).save(proof / 'title.png')
    comparison(destination, proof)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT/'docs')
    parser.add_argument('--proof-dir', type=Path, default=ROOT/'proof')
    parser.add_argument('--style', choices=[fn.__name__ for fn in DESIGNS])
    parser.add_argument('--language', default='en', choices=('en', 'zh-CN'),
                        help='Draw the English figures or the Chinese README edition.')
    args = parser.parse_args()
    if args.language == 'zh-CN':
        LABELS.update(json.loads((ROOT / 'tools' / 'labels.zh-CN.json').read_text(encoding='utf-8')))
        args.out = args.out / 'zh-CN'
        args.proof_dir = args.proof_dir / 'zh-CN'
    draw(args.out, args.proof_dir, args.style)
