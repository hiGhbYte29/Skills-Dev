<h1 align="center">
  <img src="docs/title.svg" width="100%" alt="AI Method Figures · 用论文、文字与草图，绘制可编辑的科研方法图">
</h1>

<p align="center">
  <a href="#四种构图"><strong>四种构图</strong></a> ·
  <a href="#快速使用">快速使用</a> ·
  <a href="ai-method-figures/references/open-figures.md">开放图集</a> ·
  <a href="#复现本页">复现本页</a>
</p>

**AI Method Figures** 是一个用于科研绘图的 [Codex Skill](ai-method-figures/SKILL.md)。给它一段方法描述、一页论文或一张草图，Codex 会核对数据流，安排模块、标注和连线，再用原生 SVG 绘图。交付后，你仍然可以单独修改一个标签、移动一组模块或调整一条箭头。

## 四种构图

下面四张图都由这个 Skill 绘制，画的正是**它自己如何工作**。可以沿着同一条线索对照阅读，看看一份带有双分支草图的材料，怎样变成一张可编辑的论文插图。

### 01　开放式论文图　·　默认

[![开放式论文图。文稿和风格经 Codex 组织成带有编辑手柄的双分支图，再以灰度校样检查。](docs/architecture/01-paper/figure.png)](docs/architecture/01-paper/figure.svg)

最适合追踪同一个样本。看左边的分叉草图，再看源图中选中的上支，最后检查灰度下能否分清两个输出。

[可编辑 SVG](docs/architecture/01-paper/figure.editable.svg)　·　[发布 SVG](docs/architecture/01-paper/figure.svg)　·　[高清 PNG](docs/architecture/01-paper/figure.png)

### 02　分层架构图

[![分层架构图。输入层、设计层、图元层和交付层从上到下排列，空心三角表示 Python 类的继承。](docs/architecture/02-layers/figure.png)](docs/architecture/02-layers/figure.svg)

最适合读模块接口。实心箭头表示处理方向，空心三角指向基类 `diagram.Figure`。样式类在基础图元之上定义字体、配色和线型。

[可编辑 SVG](docs/architecture/02-layers/figure.editable.svg)　·　[发布 SVG](docs/architecture/02-layers/figure.svg)　·　[高清 PNG](docs/architecture/02-layers/figure.png)

### 03　分区流程图

[![分区流程图。材料、绘制、发布和交付按顺时针排列，复核发现问题时返回绘制阶段。](docs/architecture/03-panels/figure.png)](docs/architecture/03-panels/figure.svg)

最适合划清职责。沿 A → B → C → D 顺时针阅读。脚本检查文件，Codex 对照原文检查箭头含义。需要修订时，沿虚线回到 B。

[可编辑 SVG](docs/architecture/03-panels/figure.editable.svg)　·　[发布 SVG](docs/architecture/03-panels/figure.svg)　·　[高清 PNG](docs/architecture/03-panels/figure.png)

### 04　黑白线稿

[![黑白线稿。两行由黑色圆点 A 连接，菱形表示校样是否通过，虚线为修改回路。](docs/architecture/04-mono/figure.png)](docs/architecture/04-mono/figure.svg)

适合单色印刷。上下两行的黑圆点 A 代表同一份源图。下行的菱形给出交付条件，文字或箭头有误就回到源图修改。

[可编辑 SVG](docs/architecture/04-mono/figure.editable.svg)　·　[发布 SVG](docs/architecture/04-mono/figure.svg)　·　[高清 PNG](docs/architecture/04-mono/figure.png)

## 快速使用

将 [`ai-method-figures/`](ai-method-figures) 放入 Codex 的技能目录。下面的命令适用于 Linux，目标目录已经存在时会保留原安装。

```bash
git clone https://github.com/hiGhbYte29/Skills-Dev.git
cd Skills-Dev
python3 tools/install.py
```

在 Codex 的新对话里附上材料，可以直接这样说。

> $ai-method-figures 读附件的第 3 至 5 页，用 01 开放式论文图重画方法。选一个输入样本贯穿两条分支，标出它们在哪里汇合。保留英文模块名，按 180 mm 双栏宽度检查，交付可编辑 SVG、发布 SVG 和 PNG。

**还没决定风格**时可以省略编号。新图或整体重绘会先给出[四种风格对照](ai-method-figures/assets/styles.png)，同一批图通常只问一次。说“按默认画”会采用 01。局部修图沿用原图风格。

**继续修改**时可以指定要保留的内容，例如“只把验证分支移到下方，保留输入和主干位置，检查移动后两端的箭头”。

<details>
<summary><strong>本地绘图环境与依赖</strong></summary>

内置渲染脚本使用 Linux 共享库。在 Ubuntu 或 Debian 上，可在仓库根目录准备下列依赖。

```bash
sudo apt-get install python3-venv fontconfig fonts-liberation fonts-noto-cjk \
  librsvg2-2 libcairo2 libglib2.0-0 poppler-utils
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

绘图时须让 Codex 使用装好依赖的 Python 环境。Poppler 用于 PDF 选页，Matplotlib 用于公式。英文字体优先 Times New Roman，缺失时用 Liberation Serif。中文使用 Noto Serif / Sans CJK SC。不同字体可能造成宽度变化，请重新检查缩印校样。

[输入格式、命令与图元](ai-method-figures/references/authoring.md)　·　[风格选择方式](ai-method-figures/references/styles.md)

</details>

## 论文参考图

**[30 幅方法图速览](ai-method-figures/assets/open-figures/README.md)**　·　[32 幅开放许可图及署名](ai-method-figures/references/open-figures.md)　·　[全部 55 个图号](ai-method-figures/references/paper-figures.md)

从你要讲清的关系入手。下面两张图分别展示了多模态输入如何汇合，以及历史状态如何影响下一步。

| 两种输入如何进入同一模型 | 当前输入如何影响状态更新 |
|:---:|:---:|
| [![LLaVA 图 1，视觉表示与指令进入语言模型](ai-method-figures/assets/open-figures/O01-fig1-LLaVA.png)](ai-method-figures/references/open-figures.md#o01-fig1) | [![Mamba 图 1，选择性状态空间模型](ai-method-figures/assets/open-figures/O04-fig1-Mamba.png)](ai-method-figures/references/open-figures.md#o04-fig1) |
| [LLaVA · 图 1](https://arxiv.org/abs/2304.08485v2) · Haotian Liu, Chunyuan Li, Qingyang Wu, Yong Jae Lee | [Mamba · 图 1](https://arxiv.org/abs/2312.00752v2) · Albert Gu, Tri Dao |

两幅图均按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 使用，从上方链接所指版本的 PDF 裁出图区并渲染为 PNG，省略图注。完整署名和许可依据在[开放图集](ai-method-figures/references/open-figures.md)中逐图列出。

| 需要解决的问题 | 参考资源 |
|---|---|
| 分支、时序、反馈、空间层级或训练监督怎么排 | [20 张自绘结构示意](ai-method-figures/references/gallery.md) |
| 如何配色并兼顾灰度印刷 | [100 套色卡](ai-method-figures/assets/palette.svg) · [色觉与灰度校样](ai-method-figures/assets/palette-proof.svg) |
| 图里框太多、连线难追或缩印后看不清 | [科研绘图与改图指南](ai-method-figures/references/drawing-guide.md) |

下载后用浏览器打开 `ai-method-figures/assets/papers.html`，可以按图集、风格和模型筛选，用左右方向键切图。新增选集从 30 篇论文各选一图，另有 BERT 与 T5 两幅开放许可图。完整索引覆盖 49 篇论文的 55 幅图。公开包中 23 个仅链接条目附有自绘结构示意，查看论文原页时需要联网。

## 复现本页

在配置好绘图依赖的仓库根目录运行。下列命令把文件写到 `build/`，保留仓库里的原稿。

```bash
python3 tools/draw_architecture.py --out build/docs --proof-dir build/proof
python3 tools/check_repo.py
```

只想绘制一种风格时，可在第一条命令末尾加 `--style paper`，也可以选 `layers`、`panels` 或 `mono`。四种布局都在[绘图源码](tools/draw_architecture.py)中，可单独调整。

| 文件 | 用途 |
|---|---|
| `figure.editable.svg` | 保留文字、语义分组和独立连线，适合在矢量编辑器中修改 |
| `figure.svg` | 文字转为轮廓，换一台电脑也能保持排版 |
| `figure.png` | 从发布 SVG 渲染，默认长边 3200 像素 |

[技能入口](ai-method-figures/SKILL.md)　·　[材料读取](ai-method-figures/scripts/read_input.py)　·　[风格选择](ai-method-figures/scripts/figure_styles.py)　·　[SVG 图元](ai-method-figures/scripts/diagram.py)　·　[检查与导出](ai-method-figures/scripts/publish.py)
