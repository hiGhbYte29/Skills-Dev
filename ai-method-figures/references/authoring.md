# 本地输入与出图工具

命令在当前绘图工作目录执行。下例假定默认技能位置，若位于其他目录则将 S 指向当前 SKILL.md 的父目录。把脚本、校样和交付文件分开存放。

```bash
S="${CODEX_HOME:-$HOME/.codex}/skills/ai-method-figures"
export PYTHONPATH="$S/scripts${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
```

## 读取输入

```bash
python3 "$S/scripts/read_input.py" method.md --out work/evidence
python3 "$S/scripts/read_input.py" manuscript.docx --out work/evidence
python3 "$S/scripts/read_input.py" paper.pdf --pages 3,5-6 --out work/evidence
python3 "$S/scripts/read_input.py" sketch.png --out work/evidence
```

纯文本、Markdown 记录原始行号。DOCX 读取正文 XML 中的段落，含表格内段落，段落号不等于页码。图像关系、带修订内容、数学排版和浮动框需要另看渲染页。老式 DOC 先在副本上用隔离配置转换。PDF 页序从 1 起，调用 Poppler 的 pdftotext 和 pdftoppm。若版面页码与物理页不一致，标示两者。对比扫描页实图，必要时 OCR。图片只验格式并给出路径，必须实际查看。记录端点、输入、输出、方向、例外和不确定处。混合输入先把各来源指向同一对象，不要把风格参考中的科学内容抄进来。

## 选择风格并创建一张图

用 `python3 "$S/scripts/figure_styles.py"` 列出四种风格。`--query` 输出对话选择题的 JSON。交给宿主提问后，将实际选择的完整标签传给 `Figure(..., style=answer)`。需要单独获取代码时用 `python3 "$S/scripts/figure_styles.py" --resolve '02 分层架构图'`。自由描述由绘图者解释，已有的个性化要求优先。[风格说明及同题样例](styles.md)提供构图依据。新图优先从 [figure_styles.py](../scripts/figure_styles.py) 导入 `Figure`。保留旧项目对 `diagram.Figure` 的调用可以复现旧图。

```python
from figure_styles import Figure

# 本例假设用户已经选中 01。无参数构造仅供明确使用默认、重现旧例等情况。
f = Figure("由三类示例分数确定类别", w=1140, h=287, mm=180,
           desc="自绘分类示意。示例概率之和为 1，取最大项。", style="01 开放式论文图（默认）")
s = f.style
with f.group("编码后的特征示意", key="features"):
    f.planes(61, 65, 112, 148, count=3, name="抽样特征")
    f.head(117, 251, "图像特征")
f.a(196, 141, 357, 141, name="分类头输出")
f.note(276, 105, "分类头")
with f.group("三个类别的示例概率", key="probabilities"):
    for i, (name, p) in enumerate([("鱼", .12), ("鸟", .70), ("猫", .18)]):
        y = 65 + i*76
        c = s.first if p == .70 else s.muted
        f.t(410, y, name, 28, c)
        f.box(455, y-13, 258*p, 26, c)
        f.t(661, y, f"{p:.2f}", 27, c, p == .70, "start")
f.brace(745, 39, 244)
f.a(781, 141, 957, 141, s.first, name="取最大值")
f.note(869, 105, "argmax", 31, s.first)
with f.group("预测类别", key="prediction"):
    f.head(1037, 141, "鸟", 54, s.first)
print(f.save("out/figure.editable.svg"))
```

将示例保存为 `draw.py`，再按下方命令发布。这个用例只示范图元和箭头。正式制图应按实际机制、目标版宽和所选风格重新布局。不要只改脚本参数便交付对照图。

`f.style` 的 `ink` 和 `muted` 是主次中性色，`first` 和 `second` 用于有意义的强调。`f.head` 设置标题，`f.note` 写短注，`f.planes` 画示意特征层，`f.brace` 可收拢一组输入。`f.mod` 在 01、04 默认直接标注，02 为直角线框，03 为浅底圆角。若不需要操作框，直接画中间对象。颜色、坐标、示例数据和内嵌照片等显式输入仍由绘图者控制。切换黑白风格时单独检查这些输入。

`Figure` 的 x、y 采用 viewBox 单位。文字纵坐标为视觉中心，模块、图片和矩形从左上角起算。字号换算用“图中字号 × 版宽 mm ÷ viewBox 宽 × 72 ÷ 25.4”。物理宽度减半，字号也减半，优先删减或分面。

| 操作 | 用法 |
|---|---|
| 可移模块 | `with f.group("名称", key="part"):` 内放图元和文字。把跨模块的连线画在组外。移动模块后检查相邻端点。 |
| 文字 | `f.t(x,y,"正文",26,s.ink,False,"start")` 或 `f.head(x,y,"标题")`。避免为塞字而缩小。 |
| 连线 | `f.a(x0,y0,x1,y1,s.first,name="输出")` 或 `f.arr([(x0,y0),(x1,y0),(x1,y1)],s.second,3.5,"10 7","上步反馈")`。独立 polyline 配 marker-end。 |
| 公式 | `f.eq(x,y,r"\frac{u}{v}",34,s.ink)` 使用 Matplotlib MathText 的 LaTeX 子集生成矢量字形，分组 title 记录表达式。修改表达式后重绘。复杂环境应改用可信 TeX 工具或编辑器。 |
| 场景 | `f.photo("frame.jpg",x,y,w,h,"原始观测")` 以原比例内嵌一个独立位图，需先确认来源及清晰度。 |
| 复用 | 可打开 [primitives.svg](../assets/primitives.svg) 复制组及关联 defs。维护唯一 ID 并修正引用。 |

## 发布与检查

```bash
python3 draw.py
python3 "$S/scripts/publish.py" out/figure.editable.svg --width-mm 180 --long-edge 3200 --proof-dir work/proof
```

若期刊规定 dpi，改用 `--width-mm 89 --dpi 600` 等实际要求。长边与 dpi 二选一，PNG 只从发布 SVG 渲染。短边四舍五入到整像素。进入输出目录前确认同名文件可覆盖。`work/proof` 下有按指定版宽 150 dpi 渲染的 print.png、gray.png、editable.png 和 export.json。按物理版宽或以标尺校准屏幕检查缩印，不能把像素宽度当成纸面尺寸。校样计算可以发现出界、部分重叠或过小的文字，人工仍要看全部箭头、斜线、复杂变换和局部密度。逐条核对科学语义。可在副本试改一个标签、移动一个组、改动一条边的 points，再导出确认。

### 本机环境与适用边界

默认 Python 3 使用 Pillow、fontTools、可选的 Matplotlib。需要 fontconfig、librsvg 2、Cairo 和 GObject。英文衬线优先 Times New Roman，备选 Liberation Serif。无衬线用 Liberation Sans。中文用 Noto Serif CJK SC 或 Noto Sans CJK SC。用 fc-match 核实对应的常规、粗体和英文斜体字形。读取普通 DOCX 无需办公软件，检查排版请再用 Word 或 LibreOffice 渲染。无网络依赖。

发布工具支持 figure_styles.py 和 diagram.py 生成的简单 SVG，包括直接设置 font-style="italic" 的英文标签。根节点必须有 viewBox，简单水平文字用直接属性，`<g>` 带独立 id、`data-role="node"` 和 inkscape:label，独立路径或折线带 id 和 `data-role="edge"`。工具检查外链、重复 ID 和缺失引用，默认把文字按字形转成可缩放的路径引用，保留图层与可访问标签。对旧 SVG、CSS、tspan、复杂文字塑形或不兼容格式，保留原件，用兼容的矢量编辑器处理和导出。不要为过检伪造对象。`--keep-text` 只用于字体可用的校样，发布前应验证可移植性。
