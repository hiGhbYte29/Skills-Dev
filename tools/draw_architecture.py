#!/usr/bin/env python3
"""Render the README artwork from this checkout, including the four editable figures."""
import argparse
from base64 import b64encode
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ai-method-figures" / "scripts"))
from figure_styles import Figure, style_for, tint
from publish import publish, read_svg, outline, inspect, render
from xml.etree import ElementTree as ET

WHITE = "#FFFFFF"
DESC = ("Codex 对照 SKILL.md 和参考图库，结合原始材料与风格要求规划信息流。"
        "figure_styles.py 和 diagram.py 用原生图元生成可编辑 SVG。"
        "publish.py 检查引用、转曲并渲染。Codex 复核语义和缩印表现，有问题就回到源图修订。")


def canvas(style, width, height):
    return Figure("AI Method Figures · " + style_for(style).name,
                  w=width, h=height, mm=180, desc=DESC, style=style)


def handles(f, x, y, w, h, color):
    """Four corner handles mark the object that can be independently repositioned."""
    f.box(x, y, w, h, "none", color, 1.5)
    for a in (x, x + w):
        for b in (y, y + h):
            f.box(a - 4, b - 4, 8, 8, WHITE, color, 1.5)


def mechanism(f, x, y, scale=1, *, mode="print", label="双分支示意"):
    """One shared encoder, two heads. A constant miniature across all four layouts."""
    s = f.style
    mono = mode == "gray" or s.key == "mono"
    ink, one, two = (s.ink, "#484848", "#151515") if mono else (s.muted, s.first, s.second)
    with f.group(label, transform=f"translate({x} {y}) scale({scale})"):
        f.planes(0, 55, 68, 89, ink, rows=6, cols=4, count=3, name="共享特征")
        f.line([(76, 100), (105, 100)], ink, 3)
        for i, (c, yy) in enumerate(((one, 43), (two, 157))):
            f.arr([(105, 100), (105, yy), (145, yy)], c, 2.9,
                  name="共享编码到预测支路 " + str(i + 1), ah=13)
            f.planes(155, yy - 36, 57, 72, c, rows=6, cols=4, count=2, name="支路特征")
            f.a(220, yy, 251, yy, c, 2.8, name="读出结果 " + str(i + 1), ah=12)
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
    with f.group("文稿里的双分支草图", transform=f"translate({x} {y}) scale({scale})"):
        f.poly([(0, 0), (145, 0), (174, 29), (174, 162), (0, 162)], WHITE, g, 2.2)
        f.poly([(145, 0), (145, 29), (174, 29)], tint(g, .16), g, 2.2)
        f.line([(17, 20), (77, 20)], g, 5)
        f.line([(17, 36), (127, 36)], tint(g, .53), 3)
        f.line([(17, 48), (97, 48)], tint(g, .53), 3)
        f.box(20, 90, 38, 32, tint(g, .08), g, 2)
        for c, ty in ((red, 78), (blue, 134)):
            f.arr([(58, 106), (83, 106), (83, ty), (113, ty)], c, 2, ah=10, name="示意分支")
            f.box(120, ty - 13, 34, 26, tint(c, .12), c, 2)
        f.dot(83, 106, 3.7, g)


def masthead():
    """A compact editorial plate for GitHub light and dark backgrounds."""
    f = Figure("AI Method Figures", w=1600, h=360, mm=180, style="paper",
               desc="Codex 科研绘图。右侧是一个共享表征接入两路预测的矢量示意。")
    navy, red, blue = "#142D43", "#A73728", "#15588C"
    f.box(0, 0, 1600, 360, "#F8F8F3")
    with f.group("Title"):
        f.line([(60, 63), (135, 63)], red, 5)
        f.t(159, 62, "SKILLS-DEV     /     CODEX", 26, navy, True, "start", family="Liberation Sans")
        f.t(56, 169, "AI Method", 117, navy, True, "start", family="Liberation Serif")
        f.t(636, 169, "Figures", 117, red, True, "start", italic=True, family="Liberation Serif")
        f.t(63, 279, "用论文、文字与草图，绘制可编辑的科研方法图", 36, navy, False, "start")
    # The small input / fork / output image also appears in the diagrams.
    with f.group("共享特征与两个预测头"):
        f.planes(1072, 97, 112, 165, navy, count=4, cols=5, rows=8, name="共享编码")
        f.line([(1196, 180), (1233, 180)], navy, 4)
        for y, c, n in [(100, red, 1), (260, blue, 2)]:
            f.arr([(1233, 180), (1233, y), (1291, y)], c, 4, name=f"预测分支 {n}", ah=17)
            f.planes(1307, y - 57, 90, 114, c, rows=7, cols=5, count=3, name=f"预测头 {n}")
            f.a(1414, y, 1460, y, c, 4, name=f"读出 {n}", ah=17)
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
    with f.group("输入与对话", key="inputs"):
        f.head(165, 54, "论文与草图", 36)
        sketch(f, 78, 110)
        f.t(165, 320, "read_input.py", 34, k, True)
        f.note(165, 367, "定位段落和原图", 27)
        f.head(165, 469, "风格选择", 33, red)
        for i, x in enumerate((69, 133, 197, 261)):
            f.t(x, 524, f"0{i+1}", 35, red if not i else g, not i)
        f.line([(52, 554), (86, 554)], red, 4)
        f.note(165, 590, "未指定时由对话询问", 25)
    f.brace(323, 104, 535, reach=24, c=g)
    f.a(354, 320, 401, 320, k, name="材料与风格约束")
    with f.group("按规则进行构图", key="design"):
        f.head(563, 54, "SKILL.md", 41)
        f.note(563, 114, "绘图与检查规则", 26)
        f.a(563, 151, 563, 212, g, name="指引绘图")
        f.head(563, 263, "Codex", 55)
        f.head(563, 325, "梳理信息流", 35)
        f.t(563, 385, "选参考图，定布局", 28, g)
        f.a(563, 496, 563, 433, g, name="参考构图和配色")
        f.head(563, 536, "references/ + assets/", 33, blue)
        f.note(563, 588, "论文索引、构图与色卡", 25)
    f.a(730, 320, 806, 320, k, name="布局和图元")
    with f.group("构建矢量源图", key="svg-source"):
        f.head(960, 54, "原生 SVG 绘制", 35)
        f.t(960, 120, "figure_styles.py", 33, red, True)
        f.note(960, 163, "字体、配色与线型", 26)
        mechanism(f, 822, 222, .97, mode="edit", label="双分支示意，选中上支")
        f.t(960, 469, "diagram.py", 33, blue, True)
        f.note(960, 512, "分组、标注与连线", 26)
        f.head(960, 565, "figure.editable.svg", 32)
    f.a(1117, 320, 1177, 320, k, name="可编辑源图")
    with f.group("发布与缩印", key="proof"):
        f.head(1335, 54, "发布与复核", 36)
        f.t(1335, 120, "publish.py", 33, blue, True)
        f.note(1335, 163, "检查、转曲与渲染", 26)
        mechanism(f, 1197, 222, .97, mode="gray", label="同一张图的灰度校样")
        f.t(1335, 469, "Codex 核对灰度校样", 27, g)
        f.head(1335, 531, "figure.svg  +  figure.png", 30)
    f.arr([(1335, 561), (1335, 608), (960, 608), (960, 590)],
          blue, 2.4, "9 7", "按复核结果修订可编辑源图")
    f.t(1200, 581, "有误则修订", 24, blue, True)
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
            (93, "输入层", "Inputs"), (267, "设计层", "Planning"),
            (468, "图元层", "Drawing"), (706, "交付层", "Export")], 1):
        with f.group(title):
            f.t(34, y-38, f"{i:02}", 25, teal, True, "start")
            f.head(34, y+2, title, 34, k, "start")
            f.note(34, y+43, sub, 25, g, "start")
    for y in (177, 355, 614):
        f.line([(34, y), (173, y)], tint(g, .4), 1.9)
    x0, middle, right = 228, 820, 1412
    centers = (410, middle, 1230)
    for i, (title, sub, col) in enumerate([
            ("read_input.py", "按需读取论文、文字与图像信息", k),
            ("SKILL.md", "结合参考图库与配色规范", k),
            ("风格选择", "用户指定或由对话询问", russet)]):
        cx = centers[i]
        unit(cx-182, 37, 364, title, sub, col)
        f.a(cx, 145, cx, 212, col, name=title+"传给 Codex")
        port(cx, 145, col)
    with f.group("构图决策", key="plan"):
        f.box(x0, 212, right-x0, 116, k)
        f.head(359, 267, "Codex", 48, WHITE)
        f.line([(480, 233), (480, 306)], tint(k, .68), 2)
        for i, (x, note) in enumerate(((633, "梳理依赖"), (931, "布局与连线"), (1240, "设定视觉样式"))):
            f.head(x, 267, note, 31, WHITE)
            if i < 2:
                f.a(x+108, 267, x+179, 267, WHITE, 2.6, name="下一步构图")
    # Inheritance is read from the subclass towards the open triangle.
    unit(228, 415, 452, "figure_styles.Figure", "应用字体、配色与线型", russet, h=114)
    unit(950, 415, 462, "diagram.Figure", "提供分组、文本和箭头图元", teal, h=114)
    f.a(454, 328, 454, 414, russet, name="按选定样式编写绘图脚本")
    port(454, 328, russet)
    f.t(481, 372, "生成绘图脚本", 25, russet, False, "start")
    f.line([(680, 472), (927, 472)], k, 2.6)
    f.poly([(927, 460), (949, 472), (927, 484)], WHITE, k, 2.6)
    f.t(815, 442, "继承", 27, k, True)
    f.t(815, 504, "Python 类", 24, g)
    f.a(454, 529, 454, 646, teal, name="保存图元和文本")
    port(454, 529, teal)
    f.t(481, 586, "保存源图", 25, teal, False, "start")
    unit(228, 647, 452, "figure.editable.svg", "可编辑文字与独立连线", k)
    unit(780, 647, 258, "publish.py", "检查、转曲、渲染", teal)
    unit(1138, 647, 274, "SVG  +  PNG", "Codex 复核校样", teal)
    for x1, x2 in ((680, 780), (1038, 1138)):
        f.a(x1, 701, x2, 701, teal, name="源图发布" if x1 == 680 else "导出校样")
        port(x1, 701, teal)
    f.arr([(1412, 701), (1480, 701), (1480, 268), (1413, 268)],
          russet, 2.6, "9 7", "校样有误则回到构图")
    f.t(1447, 588, "返修", 24, russet, True)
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

    area(31, 30, 569, 335, green, "A   提供材料", "用户与对话")
    area(683, 30, 806, 335, blue, "B   规划与绘制", "Codex 与绘图脚本")
    area(683, 457, 806, 345, violet, "C   发布与复核", "脚本检查与读图")
    area(31, 457, 569, 345, amber, "D   交付文件", "三种用途")

    with f.group("取证与选择", key="request"):
        sketch(f, 72, 162, .94)
        f.head(272, 169, "read_input.py", 32, green, "start")
        f.t(272, 214, "读取论文、文字或草图", 26, k, False, "start")
        f.head(272, 273, "选择风格", 29, green, "start")
        f.note(272, 318, "未指定时先询问", 25, g, "start")
    f.a(600, 215, 682, 215, green, 3.2, name="材料和样式要求")
    with f.group("设计和矢量绘制", key="authoring"):
        f.head(721, 175, "Codex", 39, blue, "start")
        f.t(722, 230, "结合 SKILL.md 与图库", 27, k, False, "start")
        f.note(722, 279, "梳理依赖，安排布局", 26, g, "start")
        f.a(1023, 228, 1113, 228, blue, name="绘图方案")
        f.head(1144, 172, "figure_styles.py", 31, blue, "start")
        f.t(1144, 213, "字体、线型与配色", 25, g, False, "start")
        f.head(1144, 270, "diagram.py", 31, blue, "start")
        f.t(1144, 310, "可编辑图元与连线", 25, g, False, "start")
    f.a(1387, 365, 1387, 456, blue, name="可编辑 SVG")
    f.head(1354, 409, "figure.editable.svg", 27, blue, "end")
    f.arr([(803, 457), (803, 366)], violet, 3, "10 7", "有误则回到构图")
    f.head(835, 410, "有误则修订", 25, violet, "start")

    with f.group("复核内容", key="checks"):
        f.head(895, 608, "Codex", 35, violet)
        f.t(895, 667, "按原文复查箭头", 27)
        f.note(895, 721, "缩印后检查可读性", 25)
        f.a(1160, 664, 1065, 664, violet, name="输出用于复核的校样")
        f.head(1308, 608, "publish.py", 34, violet)
        f.t(1308, 666, "检查引用与转曲", 27)
        f.note(1308, 721, "导出发布图和校样", 25)
    f.a(683, 664, 602, 664, violet, 3.2, name="通过复核")
    f.t(641, 627, "通过", 24, violet, True)
    with f.group("交付", key="delivery"):
        for idx, (title, use) in enumerate((("figure.editable.svg", "继续改图"),
                                            ("figure.svg", "矢量排版"),
                                            ("figure.png", "插入文稿"))):
            y = 603+70*idx
            f.dot(77, y, 6, amber)
            f.head(103, y, title, 30, k, "start")
            f.t(562, y, use, 26, amber, False, "end")
    return f


def mono():
    """Trace the proofreading decision with a pair of paper flowchart connectors."""
    f = canvas("mono", 1520, 746)
    k, g = f.style.ink, f.style.muted
    f.section(47, "a", "构图与源文件", "Authoring")
    f.section(414, "b", "发布与复核", "Proofing")
    f.line([(43, 88), (1477, 88)], k, 2.2)
    f.line([(43, 454), (1477, 454)], k, 2.2)
    with f.group("请求", key="request"):
        for y, title, note in ((149, "论文或草图", "read_input.py"),
                               (274, "风格选择", "指定或询问")):
            f.dot(56, y, 8, WHITE, k, 2.7)
            f.head(86, y, title, 32, k, "start")
            f.note(86, y+42, note, 26, g, "start")
    f.brace(280, 127, 315, 20, k, 2.4)
    f.a(305, 221, 367, 221, k, name="输入与约束")
    with f.group("构图", key="planning"):
        f.head(521, 150, "SKILL.md + 参考图库", 26)
        f.a(521, 178, 521, 213, k, name="设计依据")
        f.head(521, 253, "Codex", 47)
        f.note(521, 313, "梳理依赖并安排版面", 26)
    f.a(673, 221, 737, 221, k, name="确定布局")
    with f.group("SVG 作者工具", key="authoring"):
        f.head(912, 147, "figure_styles.py", 34)
        f.note(912, 191, "配置图元样式", 26)
        f.line([(755, 226), (1069, 226)], k, 1.7)
        f.head(912, 261, "diagram.py", 34)
        f.note(912, 308, "绘制分组与箭头", 26)
    f.a(1085, 221, 1151, 221, k, name="保存矢量对象")
    with f.group("源图", key="source"):
        mechanism(f, 1173, 112, .78, label="源图内可单独编辑的两个预测头")
        f.head(1306, 311, "figure.editable.svg", 31)
    f.brace(1403, 114, 266, 12, k, 1.8)
    for x, y in ((1465, 190), (71, 582)):
        f.dot(x, y, 24, k)
        f.head(x, y, "A", 29, WHITE)
    f.a(95, 582, 202, 582, k, name="读取源图")
    f.a(1419, 190, 1440, 190, k, name="接续到发布流程", ah=10)
    with f.group("发布脚本", key="export"):
        f.head(345, 552, "publish.py", 38)
        f.note(345, 611, "检查引用与转曲", 27)
    f.a(493, 582, 534, 582, k, name="候选成图和校样")
    with f.group("质量复核", key="review"):
        f.head(711, 527, "Codex 复核", 31)
        f.t(711, 581, "原文与箭头是否一致", 26)
        f.t(711, 627, "缩印后能否读清", 26)
    f.a(881, 582, 933, 582, k, name="综合判断")
    with f.group("通过条件", key="gate"):
        f.poly([(934, 582), (1024, 509), (1114, 582), (1024, 655)], WHITE, k, 2.6)
        f.head(1024, 582, "通过", 32)
    f.a(1115, 582, 1217, 582, k, name="通过，交付三份文件")
    f.head(1165, 548, "是", 26)
    with f.group("最终文件", key="deliverables"):
        f.brace(1246, 498, 662, -18, k)
        for i, label in enumerate(("figure.editable.svg", "figure.svg", "figure.png")):
            f.t(1261, 524+57*i, label, 28, k, True, "start")
    f.arr([(1024, 655), (1024, 705), (71, 705), (71, 608)], k, 2.4, "9 7",
          "未通过则修订源图并再次发布")
    f.head(557, 672, "否，修订源图后重新发布", 26)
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
        title = style.name + ('　·　默认' if i == 0 else '')
        plate.extend([
            f'<g transform="translate({1024*(i%2)} {612*(i//2)})">',
            f'<text x="42" y="54" font-family="Liberation Serif" font-weight="bold" '
            f'font-size="39" fill="{style.first}">{style.number}</text>',
            f'<text x="105" y="53" font-family="Noto Serif CJK SC" font-weight="bold" '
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
    args = parser.parse_args()
    draw(args.out, args.proof_dir, args.style)
