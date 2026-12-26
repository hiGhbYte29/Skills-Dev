<h1 align="center">
  <img src="docs/title.svg" width="100%" alt="[SKILLS]AI Method Figures">
</h1>

<p align="center"><strong>English</strong>　·　<a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>
<p align="center">
  <a href="#four-layouts">Four layouts</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="assets/open-figures/README.md">Gallery</a> ·
  <a href="#reproduce-the-figures">Reproduce</a>
</p>

**AI Method Figures** is a [Codex skill](SKILL.md) for drawing research methods, model architectures and training pipelines. Give it a paper, a rough sketch or a few paragraphs. Codex traces the data flow, draws a native SVG and checks it at print size. You can change a label, move a module or reroute an arrow in the editable file.

## Four layouts

The skill drew its own architecture four ways. Each version follows the same two-branch sketch from the source material to the final files. Choose the one that answers your reader's question.

### 01　Open layout　·　Default

[![A two-branch sketch becomes an editable drawing. The upper branch is selected, then both branches are checked in grayscale.](docs/architecture/01-paper/figure.png)](docs/architecture/01-paper/figure.svg)

**What changed along the way?** Follow the fork in the manuscript through the editable drawing. The handles identify a single selectable head. The final proof shows whether the two outputs remain distinct in grayscale.

[Editable SVG](docs/architecture/01-paper/figure.editable.svg) · [Publication SVG](docs/architecture/01-paper/figure.svg) · [Full-size PNG](docs/architecture/01-paper/figure.png)

### 02　Layered architecture

[![Inputs, planning, drawing primitives and export form four layers. An open triangle points to the Python base class.](docs/architecture/02-layers/figure.png)](docs/architecture/02-layers/figure.svg)

**Which component does what?** Follow the solid arrows from inputs to export. The hollow triangle points to the base class `diagram.Figure`. Its subclass `figure_styles.Figure` adds typography, color and line styles.

[Editable SVG](docs/architecture/02-layers/figure.editable.svg) · [Publication SVG](docs/architecture/02-layers/figure.svg) · [Full-size PNG](docs/architecture/02-layers/figure.png)

### 03　Workflow panels

[![Four panels follow a clockwise path from user input through drawing, review and delivery. A dashed arrow returns to drawing.](docs/architecture/03-panels/figure.png)](docs/architecture/03-panels/figure.svg)

**Who checks the result?** Read A → B → C → D clockwise. The exporter checks the SVG references. Codex compares each arrow with the source. A failed check sends the drawing back to panel B.

[Editable SVG](docs/architecture/03-panels/figure.editable.svg) · [Publication SVG](docs/architecture/03-panels/figure.svg) · [Full-size PNG](docs/architecture/03-panels/figure.png)

### 04　Monochrome line art

[![Two black circles marked A connect the authoring and proofing rows. A decision diamond routes failed proofs back for revision.](docs/architecture/04-mono/figure.png)](docs/architecture/04-mono/figure.svg)

**Can the workflow be read without color?** The two circles marked A refer to the same source file. The diamond asks whether the drawing is accurate and legible. The dashed line takes revisions back to the source.

[Editable SVG](docs/architecture/04-mono/figure.editable.svg) · [Publication SVG](docs/architecture/04-mono/figure.svg) · [Full-size PNG](docs/architecture/04-mono/figure.png)

## Quick start

Clone the repository and install the skill. The installer uses `$CODEX_HOME/skills/ai-method-figures` or `~/.codex/skills/ai-method-figures` and leaves existing installations untouched.

```bash
git clone https://github.com/hiGhbYte29/SKILLS-AI-Method-Figures.git ai-method-figures
cd ai-method-figures
python3 tools/install.py
```

<details>
<summary><strong>Linux rendering environment and dependencies</strong></summary>

The bundled renderer uses Linux shared libraries. On Debian or Ubuntu, run these commands from the repository root.

```bash
sudo apt-get install python3-venv fontconfig fonts-liberation fonts-noto-cjk \
  librsvg2-2 libcairo2 libglib2.0-0 poppler-utils
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Use this Python environment when drawing in Codex. Poppler reads PDF pages and Matplotlib typesets equations. The default layout uses Times New Roman or Liberation Serif for English. Chinese text uses Noto Serif or Sans CJK SC. Recheck the proof if fonts change.

[Supported inputs, commands and primitives](references/authoring.md) · [Style selection](references/styles.md)

</details>

Attach your material in a new Codex conversation and try this prompt.

> Use $ai-method-figures to redraw the method on pages 3–5 in style 01. Follow one input through both branches and show where they merge. Keep the original module names, check the figure at 180 mm wide and deliver the editable SVG, publication SVG and PNG.

**Choosing a style.** Leave out the style number to see [all four options](assets/styles.png). Codex asks once per batch. Say “use the default” for 01. Local edits preserve the current style.

**Revising a figure.** Specify what should remain fixed. For example, “Move the validation branch below the backbone. Keep the inputs in place and check both ends of every affected arrow.”

## Paper figures

**[Browse 30 examples](assets/open-figures/README.md)** · [32 licensed images and credits](references/open-figures.md) · [All 55 figure references](references/paper-figures.md)

Start with the relationship you need to explain. These examples show where two inputs meet and how an input affects a state update.

| Where do image and text meet? | How does the input change state? |
|:---:|:---:|
| [![LLaVA Fig. 1. Visual features and instructions enter a language model.](assets/open-figures/O01-fig1-LLaVA.png)](references/open-figures.md#o01-fig1) | [![Mamba Fig. 1. A selective state space model.](assets/open-figures/O04-fig1-Mamba.png)](references/open-figures.md#o04-fig1) |
| [LLaVA · Fig. 1](https://arxiv.org/abs/2304.08485v2) · Haotian Liu, Chunyuan Li, Qingyang Wu, Yong Jae Lee | [Mamba · Fig. 1](https://arxiv.org/abs/2312.00752v2) · Albert Gu, Tri Dao |

Both images are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). They were cropped from the linked PDF editions and rendered as PNGs without captions. See the [full credits and license evidence](references/open-figures.md).

| What are you working on? | Resource |
|---|---|
| Branches, time, feedback, space or supervision | [20 original schematics](references/gallery.md) |
| Color and grayscale reproduction | [100 palettes](assets/palette.svg) · [Color vision proofs](assets/palette-proof.svg) |
| Crowded layouts, unclear arrows or small labels | [Drawing and revision guide](references/drawing-guide.md) |

Open `assets/papers.html` in a local browser to filter by collection, style or model. Use the arrow keys to move between figures. The index covers **55 figures from 49 papers**. The public package includes one figure from each of 30 selected papers plus BERT and T5. The remaining 23 entries point to source pages and include separate schematic guides. Reading the original papers online requires a connection.

## Reproduce the figures

Run these commands at the repository root after installing the rendering dependencies. The first command writes new artwork and proofs to `build/`. The second checks the committed examples, credits, images and internal links.

```bash
python3 tools/draw_architecture.py --out build/docs --proof-dir build/proof
python3 tools/check_repo.py
```

To draw one layout, append `--style paper`, `--style layers`, `--style panels` or `--style mono` to the first command. Add `--language zh-CN` for the Chinese README artwork. Both editions use [the same drawing code](tools/draw_architecture.py).

| File | Use |
|---|---|
| `figure.editable.svg` | Edit text, named groups and independent connectors in a vector editor. |
| `figure.svg` | Use outlined lettering to keep the layout stable across machines. |
| `figure.png` | Insert a raster rendering of the publication SVG. The default long edge is 3,200 px. |

[Skill instructions](SKILL.md) · [Input reader](scripts/read_input.py) · [Style selector](scripts/figure_styles.py) · [SVG primitives](scripts/diagram.py) · [Checks and export](scripts/publish.py)
