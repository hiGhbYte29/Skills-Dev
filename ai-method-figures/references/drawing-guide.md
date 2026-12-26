# AI 论文方法图绘制与改图指南

一张图应让读者沿着同一个例子，指出**输入从哪里来、哪一步改变了信息、这个变化如何决定输出**。改图时按症状查表即可。A 讲构图，B 讲连线与阶段，C 讲中间结果，D 讲文字和图例，E 讲缩印，F 列出版方的具体要求。

“去 AI 味”在这里指消除装饰造成的误读。表中的反例是为说明问题而构造的。改法是从论文机制和制图研究提炼的实践建议，连线样式、配色和阅读方向均可因图而异。只有 F 节按具体投稿场景列出规格。

## A　分组、对齐与留白

| 适用场景 | 容易误读的画法 | 改法与复查 | 依据或原图 |
|---|---|---|---|
| A1 读者看不出入口与终点 | 画面中央一个发光的“大模型”，四周悬浮素材，任一方向都能开始读 | 选一个具体样本作入口，把系统真正返回的对象放在路径末端。遮住标题，试着从输入说到输出。若只能说出模块名称，补上关键转换。 | [Marshall 等，表 6 D、E、L 及图 6](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) |
| A2 并行预测或多源融合 | 为了排成一行，把同时读取区域特征的两个预测头首尾相连 | 共享结果只画一次，从分叉点分别连到各头。若各支确实汇合，在汇合处写出拼接、相加或选择。试着读出每支实际接收的数据。 | [Mask R-CNN 图 1](https://arxiv.org/pdf/1703.06870#page=1) · [ResNet 图 2](https://arxiv.org/pdf/1512.03385#page=2) |
| A3 多尺度或多行对照 | 上下两行按模块名称长短排开，读者把相邻但尺度不同的特征当成一对 | 让同尺度的特征、同一时刻的观测或同一位置的 token 共用一条对齐线。例如 FPN 的上层特征上采样后，与经 1×1 卷积的同尺度横向特征相加。逐对核对汇合端的形状。 | [FPN 图 2](https://arxiv.org/pdf/1612.03144#page=2) · [图 3、§3](https://arxiv.org/pdf/1612.03144#page=3) |
| A4 层级过多或标签归属不清 | 每个小操作都套卡片，组内外间距相等，箭头标签反而更靠近另一组 | 先移除不承载阶段或归属的边框。缩短组内距离，把多出的空间留给跨组连线。让标签靠近对应线段。暂时隐藏底色，检查分组是否仍然成立。 | [Jambor 与 Bornhäuser，规则 6](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011789) |
| A5 总览里塞不下关键运算 | 所有重复层等大展开，决定输出的匹配运算只剩一个缩写 | 总览保留输入、分支和结果。相同结构可用“× N”收起，必要时注明参数是否共享。给关键模块加局部放大，用相同端口名接回总览，检查两处的输入输出是否一致。 | [Transformer 图 1](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) · [图 2](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=4) |
| A6 两种顺序同时出现 | 把整段视频的采样迭代和播放帧号排成一根时间轴，看起来一次迭代只生成一帧 | 给两种索引取不同名字。可用行表示更新步、列表示帧，或用回路表示更新，另画输出帧序列。核对一次更新究竟覆盖哪些帧。 | [Video Diffusion Models §2–3、图 1](https://proceedings.neurips.cc/paper_files/paper/2022/file/39235c56aef13fb05a6adc95eb9d8d66-Paper-Conference.pdf#page=3) |

## B　箭头、线型与阶段

| 适用场景 | 容易误读的画法 | 改法与复查 | 依据或原图 |
|---|---|---|---|
| B1 线条很多，数据含义不明 | 发光曲线从图像绕到解码器，箭头尖被模块盖住，几条线交叉处像做了融合 | 去掉光晕，同类数据流统一箭头。把“区域特征”“对象查询”等写在易混淆的线段旁，尖端落在接收端边界。可先调换节点位置消除交叉。确实汇合才画运算节点，普通交叉不加圆点。 | [Marshall 等，表 6 B、F、G](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) · [DETR 图 2](https://arxiv.org/pdf/2005.12872#page=7) |
| B2 多种关系叠在一起 | 一条虚线有时表示可选输入，有时表示参数共享，有时又是放大引线 | 先把每种关系读成动词。可用实线箭头表示传递、带文字的虚线箭头表示更新、无箭头细引线表示指示。若短虚线缩印后难分，直接标字或分面。任取一条线都应能说清两端关系。 | [Jambor 与 Bornhäuser，图 6、规则 6](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011789) |
| B3 训练和推理共用模块 | 标注与预测特征一起流入推理主干，读者误以为部署时已有答案 | 把监督数据连到实际使用它的匹配器或损失，标出仅训练可见的区域。临时隐藏训练部分，再从推理输入追到输出。需保留的共享模块应仍然可见。 | [DETR 图 1](https://arxiv.org/pdf/2005.12872#page=2) · [§3.1](https://arxiv.org/pdf/2005.12872#page=5) · [MAE 图 1](https://arxiv.org/pdf/2111.06377#page=1) |
| B4 目标网络使用滑动平均 | 损失用双向箭头连接两个网络，看似都由梯度训练 | 将目标表征连到损失，在目标网络输出旁标出停止梯度。梯度更新指向可训练参数，滑动平均另从在线参数指向目标参数。分别追踪一次前向传值和一次参数更新。 | [BYOL 图 2、§3](https://proceedings.neurips.cc/paper_files/paper/2020/file/f3ada80d5c4ee70142b17b8192b2958e-Paper.pdf#page=4) |
| B5 智能体调用工具或控制环境 | 用一个循环图标表示“持续优化”，把发出请求直接连到成功 | 分别写出动作和返回观测。用两步短例子展示第一次返回如何改变下一次选择。若有重试，标明触发条件，回到真正重新执行的动作。沿失败路径检查能否误达成功。 | [ReAct 图 1，两个交互任务](https://arxiv.org/pdf/2210.03629#page=2) · [§2](https://arxiv.org/pdf/2210.03629#page=3) |

## C　真实中间结果与示意的边界

| 适用场景 | 容易误读的画法 | 改法与复查 | 依据或原图 |
|---|---|---|---|
| C1 有模型输出或实验素材 | 每个阶段换一张好看的样图，分割轮廓与输入物体位置对不上 | 取同一次运行的同一样本，保留样本标识、帧号或图块位置。用相同裁剪对照输入、掩码和输出。若做了缩放或拼接，在图注说明。核对一处边界或关键点。 | [MAE 图 2–3](https://arxiv.org/pdf/2111.06377#page=2) · [Mask R-CNN 图 2](https://arxiv.org/pdf/1703.06870#page=2) |
| C2 没有实测权重、轨迹或特征 | 随机噪声纹理写成“第 8 层激活”，凭空填出精确到小数点后四位的置信度 | 用位置格、少量 token 或空心轮廓说明结构。自绘内容就近标“示意”，示例值标明来源或假设。若数值决定结论，拿不到依据就保留符号或先确认，避免把假设画成实验发现。 | [Marshall 等，表 6 C、F](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) · [PLOS Biology 的图像完整性要求](https://journals.plos.org/plosbiology/s/figures) |
| C3 读者容易混淆预测与真值 | 将真实图像放在预测分支末端，重建失败区域又用原图补齐 | 分列标出“可见输入”“模型重建”“真实参考”，参照图放在计算路径之外，除非它确实参与计算。若展示合成结果，标出哪些区域使用原像素。 | [MAE 图 2–3 及图 2 脚注](https://arxiv.org/pdf/2111.06377#page=2) |
| C4 用热图解释中间作用 | 一团彩色高亮没有标查询位置，图注直接声称高亮处决定输出 | 有实际权重时标明对应对象或查询、层和聚合方式，必要时给色标。跨图比较强弱须共用尺度。若逐图归一化，注明处理方式，只比较图内分布。仅凭颜色深浅不下因果结论。 | [DETR 图 3](https://arxiv.org/pdf/2005.12872#page=11) · [图 6](https://arxiv.org/pdf/2005.12872#page=13) · [Jain 与 Wallace](https://aclanthology.org/N19-1357/) · [Wiegreffe 与 Pinter](https://aclanthology.org/D19-1002/) |
| C5 中间对象是向量或张量 | 每层画一摞透视玻璃片，读者把画出来的片数当成实际通道数 | 标出维度次序和必要形状。只在空间分辨率有意义时按比例画网格。抽样通道可用省略号标明。若两支逐元素相加，核对合并前的形状，画出实际存在的投影。 | [ResNet §3.2、式 (1)–(2)](https://arxiv.org/pdf/1512.03385#page=3) · [Marshall 等，表 3](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) |

## D　字体、公式与图例

| 适用场景 | 容易误读的画法 | 改法与复查 | 依据或原图 |
|---|---|---|---|
| D1 标签像宣传语 | 写着“智能增强”“深度洞察”，芯片和星光图标占了大半个框 | 以论文实际操作替换空泛形容词，例如“按余弦相似度选邻居”。删除不表达关系的图标、渐变与阴影。若渐变表示连续量，保留它并注明方向和范围。 | [Marshall 等，图 6–8](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) · [Rougier 等，规则 8](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833) |
| D2 中英文、符号混排 | 每组换字体强调，导出后希腊字母变成方框，下标侵入下一行 | 正文用稳定的字体组合，为汉字和数学符号指定覆盖相应字形的后备字体。用字重区分层次，按同级标签对齐基线。以实际导出引擎检查“θ、θ̄、×、−、上下标”和最长标签。 | [W3C 字体匹配与字形选择](https://www.w3.org/TR/css-fonts-3/#font-matching-algorithm) · [SVG 文字](https://www.w3.org/TR/SVG2/text.html) |
| D3 公式控制分支或融合 | 把整段推导缩小塞进页脚，图中的输入却没有标出 Q、K、V | 在对应运算旁放决定结果的式子，沿输入边标变量。以交叉注意力为例，指明查询来自哪一路，键和值来自哪一路，再查转置、缩放项、归一化范围及乘值顺序。推导移到正文。 | [Transformer 图 2、式 (1)](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=4) · [§3.2.3](https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=5) |
| D4 图例过重或对不上图 | 图例摆一排色块，实际区别却靠虚实线和箭头方向，关键符号没有解释 | 仅出现一次的含义就地写。多次复用的符号在图例中按原尺寸复制线段、端点和标记，补上短释义。逐项来回核对，去掉未使用项。图注解释非常用缩写和示意范围。 | [Marshall 等，图 7](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) · [PLOS Biology 图注指南](https://journals.plos.org/plosbiology/s/figures) |
| D5 仅靠颜色区分状态 | 实测与预测只分红绿，同一颜色跨面板又分别代表“目标”和“被拒绝” | 让相同语义沿用相同编码。给关键类别再配文字、点形或边界样式。转灰度重读图例和结果，区分不出就先改标记或明暗，再调色相。 | [ACLPUB 的 Figures and tables](https://acl-org.github.io/ACLPUB/formatting.html#figures-and-tables) · [W3C 颜色使用原则](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) |

## E　按实际版宽验图

| 适用场景 | 容易漏掉的错误 | 改法与复查 | 依据 |
|---|---|---|---|
| E1 从 SVG 推算印刷字号和线宽 | 把 SVG 中的 24 个用户单位读成 24 pt，或认为提高 PNG 分辨率就能把版面上的字变大 | 等比按宽度放置时，设图宽为 W 毫米、viewBox 宽为 U、字号或笔画宽度为 s 个用户单位，成品点数为 `s × W ÷ U × 72 ÷ 25.4`。例如 U 为 1800、W 为 180、s 为 24 时，约为 6.80 pt。若有局部缩放、按高度适配或不缩放描边，须按最终变换另算。 | [W3C SVG 视口与变换](https://www.w3.org/TR/SVG2/coords.html#ViewBoxAttribute) · [绝对长度单位](https://www.w3.org/TR/css-values-3/#absolute-lengths) |
| E2 大图清晰，缩到栏宽后模糊 | 只放大 PNG 检查，漏掉回路箭头、上下标和图例短虚线在最终版宽消失 | 将图按目标宽度放进排版页，查看彩色和灰度成品。可按实际尺寸打印或用实物尺校准屏幕。先读最小字，再追最长路径及每个分叉。若读不清，先删重复标注、扩大局部或拆分面板。放大后另查裁切与叠线。 | [ACLPUB 屏幕与印刷检查](https://acl-org.github.io/ACLPUB/formatting.html#figures-and-tables) · [PLOS Biology 分辨率与留边](https://journals.plos.org/plosbiology/s/figures) |
| E3 交付图需要后续编辑 | 整图是一张位图，或拖动一个模块后箭头仍指向原处 | 把同一模块的框和标签放进有明确名称的分组，保留可编辑文字和独立连线。照片等单独嵌入。复制编辑版，试改一个长标签、平移模块并调整关联箭头，再渲染核对。 | [SVG 分组](https://www.w3.org/TR/SVG2/struct.html#Groups) · [SVG 文字](https://www.w3.org/TR/SVG2/text.html) |
| E4 路径出现歧义 | 图注说有两种结局，图上却只能走到其中一个 | 先遮住图注，从一个输入走到输出，再换一个条件重走。找出首次改变结果的节点和依据。若必须依赖图外知识才能选路，把条件移到分叉处。 | [Marshall 等，表 6 G、L](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318800) · [Jambor 与 Bornhäuser，规则 10](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1011789) |

## F　按投稿场景核对规格

以下为不同投稿场景的例子。稿件采用哪一版模板、处于哪个投稿阶段，会影响适用规格。生成的 SVG 和预览 PNG 与期刊要求上传的文件类型可能不同。

| 适用场景 | 反例 | 按该来源调整 | 出版方或会议原文 |
|---|---|---|---|
| F1 *Nature* 主刊印刷终稿 | 把所有图中文字都设为 8 pt，并转成不可编辑的轮廓 | 该终稿指南列出单栏 89 mm、双栏 183 mm。分面字母用 8 pt 粗体正体小写，其他文字 5–7 pt。保留可编辑文字。此处的栏宽与字号只用于对应终稿。 | [Nature 终稿制图指南，第 1 页](https://www.nature.com/documents/nature-final-artwork.pdf#page=1) · [终稿页面的 Lettering、Sizing](https://www.nature.com/nature/for-authors/final-submission) |
| F2 *PLOS Biology* 单独提交图件 | 直接套用上一行的字号，上传预览 PNG | 其图件规范列出 Arial、Times 或 Symbol，8–12 pt。单独图件用 TIFF 或 EPS，按目标尺寸检查 300–600 dpi 的栅格素材。需要时从编辑源另导出投稿副本。 | [PLOS Biology，Figure File Requirements、Text within Figures](https://journals.plos.org/plosbiology/s/figures) |
| F3 采用 ACLPUB 论文格式 | 局部图只占半个栏宽，旁边环绕正文，彩色屏幕上能看懂就交稿 | 按该格式图表至少占一栏，可跨两栏。检查 A4 打印与 PDF 屏幕阅读效果。规范鼓励灰度可读，关键区分另配标记或文字。 | [ACLPUB，Figures and tables](https://acl-org.github.io/ACLPUB/formatting.html#figures-and-tables) |
