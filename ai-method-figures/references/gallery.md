# 方法图参考图库

[浏览论文图号与出处](../assets/papers.html) · [按论文、图号与来源定位](paper-figures.md) · [浏览 20 张自绘示意](../assets/gallery.html) · [结构数据](gallery.json)

先找一句能概括关键关系的话，再按下面的编号定位。通常查一条主结构即可。需要局部放大时，再选一条补充结构。缩略图均为自绘，省略了非关键路径。图中数据量和图块数仅示意布局，科学内容以本次材料为准。

[开放许可图集](open-figures.md)提供随附图片和署名，其他原图按链接查看。此处的自绘示意按结构检索，可能只抽取一个子图，或者合并多幅图。两套索引以 F01、L02 等编号对应，页码应对照各自的版本。

## 快速选图

| 结构 | 先判断 | 机制和编号 |
|---|---|---|
| 多分支融合 | 分支在哪里汇合，执行什么运算？ | [F01 在通道维拼接](#f01) · [F02 旁路与主路相加](#f02) · [F03 两路表示交叉打分](#f03) · [F04 交叉注意力分清来源](#f04) |
| 时序 | 同一位置能看见什么，沿哪条轴更新？ | [T01 用矩阵界定可见范围](#t01) · [T02 同一时段分两种采样率](#t02) · [T03 分开加噪和反向采样](#t03) · [T04 逐帧读写目标记忆](#t04) |
| 反馈 | 哪条新证据改变了下一步决策？ | [R01 把工具返回值接回决策](#r01) · [R02 从地图到动作再到观测](#r02) · [R03 固定证据反复查表](#r03) · [R04 分开模拟分支和真实执行](#r04) |
| 空间层级 | 变化的是网格、邻域、尺度还是空间归属？ | [S01 对齐粗细两级特征](#s01) · [S02 分辨率和窗口各有尺度](#s02) · [S03 从点集逐层提取邻域](#s03) · [S04 语义归属与通行路径分层](#s04) |
| 训练监督 | 监督信号和参数分别从哪里来？ | [L01 只在缺失区域计算像素误差](#l01) · [L02 按目标位置匹配特征](#l02) · [L03 让匹配关系决定监督](#l03) · [L04 区分预训练和下游微调](#l04) |

## 组合时怎样取舍

- **视频生成与续写**　T03 表达去噪方向，另用 T01 表达条件可见性。视频帧轴与扩散步轴要分开。原始片段需原样保留时，单画直达拼接端的数据路径。
- **识别与跟踪**　S01 说明多尺度融合，T04 说明跨帧记忆。若当前方法没有记忆写入，就不用 T04 的更新边。
- **具身智能与工具调用**　R02 解释观测如何改变导航，R04 区分模拟与执行，R01 适合放大一次失败回执如何改变下一步。只保留材料中真实存在的模块。
- **预训练目标**　比较 L01 和 L02，先确认误差在像素空间还是特征空间。若要表达参数迁移，L04 指向下一阶段的初始化，L02 的 EMA 表示训练中的反复更新。

## 查阅方式

搜编号或关键词，逐条看适用条件、构图做法和易错点。JSON 为对象数组，按 `id`、`category` 或 `tags` 过滤即可。`thumbnail` 相对于索引文件解析。`url` 的页码从 PDF 首页算起，指向每例列出的第一张图。跨页图在条目中另标位置。年度按正式发表时间记录，早期 NIPS 统一写作 NeurIPS。

原文链接用于查阅。各示意抽取的是连接与组织方式，不复刻论文版式。需要重绘特定论文时，重新核对该版本的原图、图注、公式和正文。

## 多分支融合

<a id="f01"></a>
### F01　Inception · 在通道维拼接

Szegedy 等 · CVPR 2015 · 图 2(b)。*Going Deeper With Convolutions*。[原文 · 论文集或期刊版，PDF 第 4 页](https://openaccess.thecvf.com/content_cvpr_2015/papers/Szegedy_Going_Deeper_With_2015_CVPR_paper.pdf#page=4) · [自绘 SVG](../assets/gallery-f01.svg)

- **适用**　同一特征图经过不同感受野的分支，所有响应都要保留。
- **借鉴**　把各路末端对齐，在汇合处写明拼接维度。把降维画在大卷积之前，把池化支的投影画在池化之后。
- **核对**　拼接要求空间尺寸对齐，输出通道数等于各路之和。若通道数不变且逐项求和，参看 F02。
- **检索**　GoogLeNet CNN 多尺度 卷积 降维 池化 拼接 concat

<a id="f02"></a>
### F02　ResNet · 旁路与主路相加

He 等 · CVPR 2016 · 图 2。*Deep Residual Learning for Image Recognition*。[原文 · 论文集或期刊版，PDF 第 2 页](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=2) · [自绘 SVG](../assets/gallery-f02.svg)

- **适用**　模块学的是输入的修正量，输入本身仍直达汇合点。
- **借鉴**　让捷径从输入处分叉，绕开变换，再进入独立的加号。图 2 是恒等捷径，若尺寸变化，另按正文式 (2) 标投影。
- **核对**　相加前两个张量的形状必须一致。加号后不叠厚度，激活函数按当前模型的位置绘制。
- **检索**　CNN 捷径 旁路 残差 跳连 投影 逐元素加法 skip add

<a id="f03"></a>
### F03　CLIP · 两路表示交叉打分

Radford 等 · ICML 2021 · 图 1。*Learning Transferable Visual Models From Natural Language Supervision*。[原文 · 论文集或期刊版，PDF 第 2 页](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf#page=2) · [自绘 SVG](../assets/gallery-f03.svg)

- **适用**　两路输入各自编码，决策依赖跨路的两两相似度。
- **借鉴**　让两组表示分别占据矩阵的行和列。若批次已按真实配对排序，在对角线上标正对，保留其余候选格。
- **核对**　对角线表示已知配对关系，不保证是预测最大值。零样本分类要另画类别文本和待测图像。
- **检索**　对比训练 多模态 图文 双塔 检索 余弦相似度 矩阵 对齐 contrastive

<a id="f04"></a>
### F04　Transformer · 交叉注意力分清来源

Vaswani 等 · NeurIPS 2017 · 图 1、2。*Attention Is All You Need*。[原文 · 论文集或期刊版，PDF 第 3 页](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) · [自绘 SVG](../assets/gallery-f04.svg)

- **适用**　一条序列的当前状态要从另一条序列读取相关内容。
- **借鉴**　沿两条主线分别标出编码结果和解码状态，再把 Q 与 K、V 写在进入交叉注意力的边上。用局部放大解释权重计算。
- **核对**　图 1 在第 3 页，图 2 在第 4 页。解码器产生 Q，源端提供 K、V。目标端的因果限制放在自注意力内部。
- **检索**　翻译 Transformer 编解码器 注意力 query key value Q K V 自回归 cross attention

## 时序

<a id="t01"></a>
### T01　T5 · 用矩阵界定可见范围

Raffel 等 · JMLR 2020 · 图 3。*Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer*。[原文 · 论文集或期刊版，PDF 第 15 页](https://jmlr.org/papers/volume21/20-074/20-074.pdf#page=15) · [自绘 SVG](../assets/gallery-t01.svg)

- **适用**　并行计算多个位置，但每个位置可读取的输入范围不同。
- **借鉴**　固定行列顺序，用同一图例并排画全可见、因果、前缀三种矩阵。行是查询位置，列是输入位置。
- **核对**　因果掩码通常含主对角线。前缀可相互读取，后缀只可读前缀及不晚于自身的位置。监督标签另外对齐。
- **检索**　因果掩码 前缀 语言模型 并行训练 注意力 可见性 prefix mask causal

<a id="t02"></a>
### T02　SlowFast · 同一时段分两种采样率

Feichtenhofer 等 · ICCV 2019 · 图 1。*SlowFast Networks for Video Recognition*。[原文 · 论文集或期刊版，PDF 第 1 页](https://openaccess.thecvf.com/content_ICCV_2019/papers/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.pdf#page=1) · [自绘 SVG](../assets/gallery-t02.svg)

- **适用**　相同视频跨度内，语义和快速运动由不同采样密度的分支表示。
- **借鉴**　两行共用起止刻度，以点距表示采样频率，把快路传向慢路的侧连画在对应处理阶段。输出端再合并两路。
- **核对**　采样频率与通道宽度是两个量。示意帧数只解释密度，报告实际模型时另标采样率和通道比。
- **检索**　视频 动作识别 时间轴 帧率 采样 多分支 快慢 双速 lateral

<a id="t03"></a>
### T03　DDPM · 分开加噪和反向采样

Ho 等 · NeurIPS 2020 · 图 2。*Denoising Diffusion Probabilistic Models*。[原文 · 论文集或期刊版，PDF 第 2 页](https://papers.nips.cc/paper_files/paper/2020/file/4c5bcfec8584af0d967f1ab10179ca4b-Paper.pdf#page=2) · [自绘 SVG](../assets/gallery-t03.svg)

- **适用**　同一状态序列上存在方向相反的扰动过程和生成过程。
- **借鉴**　让两条方向相反的箭头共用一组状态列，在两侧分别写出数据端和噪声端。标清哪条路径用于采样。
- **核对**　扩散步 k 表示噪声水平。若迁移到视频，另设帧时间轴。只画推理时可省去正向加噪。
- **检索**　扩散 反向过程 生成 去噪 迭代 噪声 diffusion sampling

<a id="t04"></a>
### T04　SAM 2 · 逐帧读写目标记忆

Ravi 等 · ICLR 2025 · 图 3。*SAM 2: Segment Anything in Images and Videos*。[原文 · 论文集或期刊版，PDF 第 5 页](https://openreview.net/pdf?id=Ha6RTeWMd0#page=5) · [自绘 SVG](../assets/gallery-t04.svg)

- **适用**　每帧的预测依赖历史状态，当前结果又参与后续状态更新。
- **借鉴**　在当前帧上方标帧号，分开历史读取和当前写入。给当前提示单独入口，保留帧特征通往记忆编码器的路径。
- **核对**　没有当前提示时仍可读取先前记忆。当前掩码写入后供后续帧使用，不能倒流成为自身预测前提。
- **检索**　视频 跟踪 掩码 分割 记忆 传播 提示 跨帧 时序 反馈 memory

## 反馈

<a id="r01"></a>
### R01　ReAct · 把工具返回值接回决策

Yao 等 · ICLR 2023 · 图 1。*ReAct: Synergizing Reasoning and Acting in Language Models*。[原文 · 论文集或期刊版，PDF 第 2 页](https://openreview.net/pdf?id=WE_vluYUL-X#page=2) · [自绘 SVG](../assets/gallery-r01.svg)

- **适用**　下一步动作依赖外部查询、环境返回、用户补充或失败回执。
- **借鉴**　把交互轨迹按模型和环境分行。让动作下行、观测上行，落在下一次决策之前。保留结束动作或回复出口。
- **核对**　原图用多条任务轨迹作对比，这里只抽取一次交互。模型提出的动作不能充当环境已经执行成功的证据。
- **检索**　智能体 工具调用 观察 回执 对话 交互 agent environment action

<a id="r02"></a>
### R02　Active Neural SLAM · 从地图到动作再到观测

Chaplot 等 · ICLR 2020 · 图 1、2。*Learning to Explore Using Active Neural SLAM*。[原文 · 论文集或期刊版，PDF 第 4 页](https://openreview.net/pdf?id=HklXn1BKDH#page=4) · [自绘 SVG](../assets/gallery-r02.svg)

- **适用**　需要同时交代在线建图、长程选点、局部执行和观测更新。
- **借鉴**　把长程目标与短程目标分开，执行动作之后再画环境返回。图 1 读整体控制链，图 2 读上一时刻地图和位姿怎样参与更新。
- **核对**　图 2 在第 5 页。局部策略还接收当前观测。不要把地图中的长程目标当成一步可执行动作。
- **检索**　机器人 具身 探索 视觉导航 建图 位姿 长期目标 局部策略 控制 SLAM

<a id="r03"></a>
### R03　RAFT · 固定证据反复查表

Teed 与 Deng · ECCV 2020 · 图 1。*RAFT: Recurrent All-Pairs Field Transforms for Optical Flow*。[原文 · 论文集或期刊版，PDF 第 2 页](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123470392.pdf#page=2) · [自绘 SVG](../assets/gallery-r03.svg)

- **适用**　输入固定，估计值反复改变，每次用新估计检索同一份证据。
- **借鉴**　把只需一次构建的相关体放在循环外。在循环内依次标出当前光流、局部查询和增量更新。另标首帧上下文。
- **核对**　迭代次数与视频帧数无关。每轮重新取样的位置由当前光流决定，相关体本身无需重算。
- **检索**　光流 循环 迭代 相关体 查表 递归 更新 GRU refinement optical flow

<a id="r04"></a>
### R04　MuZero · 分开模拟分支和真实执行

Schrittwieser 等 · Nature 2020 · 图 1A–B。*Mastering Atari, Go, chess and shogi by planning with a learned model*。[原文 · 作者公开版，PDF 第 3 页](https://arxiv.org/pdf/1911.08265#page=3) · [正式发表页](https://www.nature.com/articles/s41586-020-03051-4) · [自绘 SVG](../assets/gallery-r04.svg)

- **适用**　模型先评估多个假设行动，环境只接收其中一个动作。
- **借鉴**　把模型内展开的候选树放在规划区，单独画一条从搜索策略进入环境的动作边。真实观测和奖励从环境返回。
- **核对**　图号和页码按链接中的作者公开版。预测的候选状态属于规划，只有执行后的环境响应可以作为新观测。
- **检索**　规划 搜索 蒙特卡洛 树搜索 强化学习 实测 预测 模拟 反馈 前瞻 MCTS

## 空间层级

<a id="s01"></a>
### S01　FPN · 对齐粗细两级特征

Lin 等 · CVPR 2017 · 图 3。*Feature Pyramid Networks for Object Detection*。[原文 · 论文集或期刊版，PDF 第 3 页](https://openaccess.thecvf.com/content_cvpr_2017/papers/Lin_Feature_Pyramid_Networks_CVPR_2017_paper.pdf#page=3) · [自绘 SVG](../assets/gallery-s01.svg)

- **适用**　浅层的空间细节需要与更深层传回的语义合并。
- **借鉴**　将相同空间分辨率的张量对齐。把上采样和侧向投影分别画在加号之前，输出卷积放在加号之后。
- **核对**　向更细一级传递的是融合后的中间表示。区分该连接与当前尺度经 3×3 卷积产生的输出。
- **检索**　金字塔 多尺度 检测 侧向连接 上采样 融合 特征图 backbone pyramid

<a id="s02"></a>
### S02　Swin Transformer · 分辨率和窗口各有尺度

Liu 等 · ICCV 2021 · 图 1(a)、2。*Swin Transformer: Hierarchical Vision Transformer Using Shifted Windows*。[原文 · 论文集或期刊版，PDF 第 1 页](https://openaccess.thecvf.com/content/ICCV2021/papers/Liu_Swin_Transformer_Hierarchical_Vision_Transformer_Using_Shifted_Windows_ICCV_2021_paper.pdf#page=1) · [自绘 SVG](../assets/gallery-s02.svg)

- **适用**　需要区分阶段间的降采样与阶段内局部注意力范围的改变。
- **借鉴**　用网格密度标记图块合并，再用相同密度的两张网格标注意力窗口平移。强调框只圈当前交互范围。
- **核对**　图 2 在第 2 页。移动窗口使邻窗可以交换信息，本身不改变 token 数量。缩略图省略边界掩码。
- **检索**　视觉 Transformer 分块 局部 窗口 平移 视野 层次 网格 shift window

<a id="s03"></a>
### S03　PointNet++ · 从点集逐层提取邻域

Qi 等 · NeurIPS 2017 · 图 2。*PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space*。[原文 · 论文集或期刊版，PDF 第 3 页](https://papers.nips.cc/paper/2017/file/d8bf84be3800d12f74d8b05e9b89836f-Paper.pdf#page=3) · [自绘 SVG](../assets/gallery-s03.svg)

- **适用**　数据落在不规则空间，模型先选择中心，再聚合中心附近的点。
- **借鉴**　让各级中心保持可追踪的位置关系。用虚线圈显示取样邻域，用实心标记显示聚合后的代表点。
- **核对**　邻域圈表示距离范围，允许交叠。若任务是逐点分割，还需要从粗级向原始点传播特征。
- **检索**　点云 点集 邻域 采样 分组 三维 特征提取 set abstraction point cloud

<a id="s04"></a>
### S04　HOV-SG · 语义归属与通行路径分层

Werby 等 · RSS 2024 · 图 2、5。*Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation*。[原文 · 论文集或期刊版，PDF 第 3 页](https://www.roboticsproceedings.org/rss20/p077.pdf#page=3) · [正式发表页](https://roboticsproceedings.org/rss20/p077.html) · [自绘 SVG](../assets/gallery-s04.svg)

- **适用**　目标按语义层级检索，机器人却需要沿独立的可通行网络运动。
- **借鉴**　给语义树和导航图独立的行与边型。让目标实例通过位置对应落到可达点，楼梯连接不同楼层的通行子图。
- **核对**　图 5 在第 5 页。包含边不能充当行驶路径。把实例到可达点的关联与机器人实际路线明确区分。
- **检索**　三维 场景图 楼层 房间 物体 多楼层 开放词汇 机器人 导航 语义 图检索 Voronoi

## 训练监督

<a id="l01"></a>
### L01　MAE · 只在缺失区域计算像素误差

He 等 · CVPR 2022 · 图 1。*Masked Autoencoders Are Scalable Vision Learners*。[原文 · 论文集或期刊版，PDF 第 1 页](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=1) · [自绘 SVG](../assets/gallery-l01.svg)

- **适用**　编码器只看可见图块，训练目标是还原被遮挡的像素。
- **借鉴**　在编码前筛出可见块，在解码前补入位置对应的掩码标记。将原始缺失块从旁路直接接到像素误差。
- **核对**　原始缺失内容仅提供监督。可见块参与编码，重建损失仅计算被遮区域。若目标是特征，参看 L02。
- **检索**　自监督 重建 遮挡 预训练 掩码 像素 视觉编码器 reconstruction pixel

<a id="l02"></a>
### L02　I-JEPA · 按目标位置匹配特征

Assran 等 · CVPR 2023 · 图 3、4。*Self-Supervised Learning From Images With a Joint-Embedding Predictive Architecture*。[原文 · 论文集或期刊版，PDF 第 3 页](https://openaccess.thecvf.com/content/CVPR2023/papers/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.pdf#page=3) · [自绘 SVG](../assets/gallery-l02.svg)

- **适用**　根据可见内容预测一个或多个目标位置的表征，另有慢更新目标网络。
- **借鉴**　对齐预测和目标两行。上行只读可见内容和目标位置，下行先编码完整图像再按位置取特征。参数平均单用虚线标注。
- **核对**　特征损失只反传至上下文编码器和预测器。目标分支停止梯度，EMA 从上下文编码器指向目标编码器。
- **检索**　自监督 可见上下文 表征预测 掩码 位置 目标编码器 EMA 停止梯度 JEPA

<a id="l03"></a>
### L03　DETR · 让匹配关系决定监督

Carion 等 · ECCV 2020 · 图 1。*End-to-End Object Detection with Transformers*。[原文 · 论文集或期刊版，PDF 第 2 页](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123460205.pdf#page=2) · [自绘 SVG](../assets/gallery-l03.svg)

- **适用**　若干预测没有固定顺序，必须先分配目标，再计算监督信号。
- **借鉴**　将预测与真值分列，用无箭头的配对线表明训练分配。保留一条未配对预测，并在对应目标侧写明空类别。
- **核对**　真实框参与训练匹配。推理时没有真值输入，也不运行这条监督分支。空类别不承担真实框的定位损失。
- **检索**　目标检测 集合 预测框 二分图分配 一对一 匈牙利算法 空类别 matching loss

<a id="l04"></a>
### L04　BERT · 区分预训练和下游微调

Devlin 等 · NAACL-HLT 2019 · 图 1。*BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*。[原文 · 论文集或期刊版，PDF 第 3 页](https://aclanthology.org/N19-1423.pdf#page=3) · [正式发表页](https://aclanthology.org/N19-1423/) · [自绘 SVG](../assets/gallery-l04.svg)

- **适用**　两个阶段沿用相同的网络主体，但数据、标签与输出头发生变化。
- **借鉴**　让两个阶段各自具备输入、主干及任务头。只在主干之间绘制带有“参数初始化”标签的跨阶段虚线。
- **核对**　微调时使用预训练参数初始化。预训练的样本或预测分布不持续流入下游任务，参数也未必冻结。
- **检索**　预训练 微调 参数迁移 初始化 任务头 阅读理解 掩码语言模型 MLM NSP fine-tuning
