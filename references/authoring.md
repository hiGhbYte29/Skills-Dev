# Reading source material and drawing a figure

Run these commands in the drawing workspace. For an installation outside the default directory, set `S` to the directory containing `SKILL.md`. When working in a clone, use `S="$PWD"` at the repository root. Keep scripts, proofs and deliverables separate.

```bash
S="${CODEX_HOME:-$HOME/.codex}/skills/ai-method-figures"
export PYTHONPATH="$S/scripts${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONDONTWRITEBYTECODE=1
```

## Read the inputs

```bash
python3 "$S/scripts/read_input.py" method.md --out work/evidence
python3 "$S/scripts/read_input.py" manuscript.docx --out work/evidence
python3 "$S/scripts/read_input.py" paper.pdf --pages 3,5-6 --out work/evidence
python3 "$S/scripts/read_input.py" sketch.png --out work/evidence
```

- Plain text and Markdown retain source line numbers.
- DOCX extraction reads paragraphs from the main document XML, including paragraphs inside tables. A paragraph number differs from a page number. Inspect rendered pages for image references, edits, math and floating objects. Convert legacy DOC files on a copy using an isolated office profile.
- PDF pages start at one. The reader uses Poppler's `pdftotext` and `pdftoppm`. Record both the file page and the printed number if they differ. Inspect scans visually and use OCR when needed.
- For images, the reader checks the file and reports its path. Open the image to inspect its contents.

Record endpoints, inputs, outputs, direction, exceptional cases and unresolved details. For multiple sources, align references to the same objects. Keep scientific evidence separate from layout inspiration.

## Select a style and draw

Run `python3 "$S/scripts/figure_styles.py"` to list styles. Pass the output of `--query` to the host's question tool. Supply the submitted label to `Figure(..., style=answer)`. To get just a key, run `python3 "$S/scripts/figure_styles.py" --resolve '02 Layered architecture'`. Interpret free-form requests using the [style examples](styles.md) and user preferences. Use [figure_styles.Figure](../scripts/figure_styles.py) for new drawings. Existing projects can keep using `diagram.Figure`.

Save this example as `draw.py`. The user has selected style 01. A default constructor is also suitable for an explicit request to use the default or to reproduce an existing example.

```python
from figure_styles import Figure

f = Figure("Choose the class with the highest probability", w=1230, h=287, mm=180,
           desc="Schematic. Three example probabilities sum to one. Bird has the highest value.",
           style="01 Open layout (default)")
s = f.style
with f.group("Encoded features", key="features"):
    f.planes(76, 65, 112, 148, count=3, name="Sampled feature planes")
    f.head(132, 251, "Features", 32)
f.a(220, 141, 398, 141, name="Classifier output")
f.note(309, 105, "Classifier")
with f.group("Example probabilities", key="probabilities"):
    for i, (name, p) in enumerate([("Fish", .12), ("Bird", .70), ("Cat", .18)]):
        y = 65 + i*76
        c = s.first if p == .70 else s.muted
        f.t(462, y, name, 28, c)
        f.box(516, y-13, 258*p, 26, c)
        f.t(720, y, f"{p:.2f}", 27, c, p == .70, "start")
f.brace(808, 39, 244)
f.a(844, 141, 1020, 141, s.first, name="Select the largest value")
f.note(932, 105, "argmax", 31, s.first)
with f.group("Predicted class", key="prediction"):
    f.head(1113, 141, "Bird", 54, s.first)
print(f.save("out/figure.editable.svg"))
```

This example demonstrates the primitives and arrow placement. Plan a fresh layout for the mechanism, width and style of each real task.

### Coordinates and primitives

`f.style.ink` and `muted` are the main and secondary neutrals. Use `first` and `second` to distinguish roles. `f.note` adds a short annotation, `f.planes` draws schematic feature planes and `f.brace` groups inputs. By default `f.mod` uses direct labels in 01 and 04, square outlines in 02 and pale rounded panels in 03. Draw the intermediate object directly when a box adds no information. Check explicit colors, coordinates, examples and embedded photos separately when switching to monochrome.

Positions use SVG `viewBox` units. A text y-coordinate specifies its visual center. Modules, rectangles and images start at the upper left. The nominal print size in points is `font size × width in mm ÷ viewBox width × 72 ÷ 25.4`. Halving the width also halves the type size. Remove repetition or split a panel before shrinking text.

| Task | Example |
|---|---|
| Movable groups | Put related primitives and labels inside `with f.group("Part", key="part"):`. Draw cross-group edges separately. Recheck endpoints after moving a group. |
| Text | Use `f.t(x,y,"Value",26,s.ink,False,"start")` or `f.head(x,y,"Title")`. Allow room for the label. |
| Connectors | Use `f.a(x0,y0,x1,y1,s.first,name="Output")` or `f.arr([(x0,y0),(x1,y0),(x1,y1)],s.second,3.5,"10 7","Feedback")`. The polyline has a separate `marker-end`. |
| Equations | `f.eq(x,y,r"\frac{u}{v}",34,s.ink)` uses Matplotlib MathText's LaTeX subset to generate vector glyphs. The group title stores the expression. Redraw after editing. For complex expressions use a trusted TeX tool or editor. |
| Scenes | `f.photo("frame.jpg",x,y,w,h,"Observation")` embeds a separate bitmap at its original aspect ratio. Verify its source and quality. |
| Reuse | Copy groups and their referenced definitions from [primitives.svg](../assets/primitives.svg). Keep IDs unique and repair references. |

## Publish and inspect

```bash
python3 draw.py
python3 "$S/scripts/publish.py" out/figure.editable.svg --width-mm 180 --long-edge 3200 --proof-dir work/proof
```

If a publisher specifies a resolution, use a setting such as `--width-mm 89 --dpi 600` instead. Set either the long edge or the DPI. The PNG comes from the publication SVG, with the short edge rounded to pixels. Check for existing output files before writing.

The proof folder contains `print.png`, `gray.png`, `editable.png` and `export.json`. The proof images use the specified width at 150 dpi. Check the actual print width on paper or a ruler-calibrated display. Automated checks can identify some bounds, overlap and small-type issues. Inspect arrows, diagonal lines, transforms, local density and scientific meaning visually. In a copy, change one label, move one group, edit the points of a connector and export again.

## Runtime and SVG support

Use Python 3.9 or later with Pillow, fontTools and, for formulas, Matplotlib. The Linux renderer requires Fontconfig, librsvg 2, Cairo and GObject. For English, use Times New Roman or Liberation Serif and Liberation Sans. For Chinese, use Noto Serif CJK SC or Noto Sans CJK SC. Check regular, bold and Latin italic faces with `fc-match`. DOCX text extraction works offline without office software. Use Word or LibreOffice to inspect the rendered layout.

The exporter handles simple SVGs produced by `figure_styles.py` and `diagram.py`, including directly specified `font-style="italic"` on English text. Supply a root `viewBox`, direct attributes on horizontal text, groups with unique IDs, `data-role="node"` and `inkscape:label`, and independent paths or polylines with IDs and `data-role="edge"`. The exporter checks external links, duplicate IDs and missing references. By default, it converts lettering to reusable vector outlines and preserves groups and accessible labels. Keep the original and use a compatible editor for legacy SVGs, CSS, `tspan`, complex shaping or unsupported constructs. Avoid adding dummy objects to pass validation. Reserve `--keep-text` for proofs with available fonts and verify portability before publishing.
