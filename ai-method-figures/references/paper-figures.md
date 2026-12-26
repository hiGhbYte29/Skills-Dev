# 论文方法图与构图索引

共 **49 篇论文，55 幅图**。其中 [**32 幅附图和完整署名**](open-figures.md)，其余提供具体版本的 PDF 页码链接。点击示例名称打开附有署名的图或论文原页。

[浏览器文件](../assets/papers.html) · [自绘结构索引](gallery.md) · [图号、裁切范围与来源记录](paper-figures.json)

请将浏览器文件连同其所在目录下载后打开。它可按主题、风格和许可筛选。条目中的页码从 PDF 首页起算。作者版本与会议版可能不同，图号与许可均以所列版本为准。

“仅链接”表示本项目没有打包该图。部分预印本许可虽允许分享，插图内的照片、数据集样例或摘录还涉及独立来源。同一论文中的不同图片分别判断。`file` 标示可用的本地路径，只有含有 `reuse` 的条目随公开版分发。

## 01 开放式论文图

| 图例 | 版本与原页 | 共享方式 | 可以借鉴的画法 |
|---|---|---|---|
| [BART 图 2](open-figures.md#o03-fig2) | [ACL 2020 · p.3](https://aclanthology.org/2020.acl-main.703.pdf#page=3) | CC BY 4.0 | 固定字母序列，只改变一次扰动。遮盖、删除、填空、句序调整和文档旋转可以直接比较。 |
| [KAN 图 2.2](open-figures.md#o08-fig2-2) | [arXiv 2025 · p.4](https://arxiv.org/pdf/2404.19756v5#page=4) | CC BY 4.0 | 左侧画清层间连接，右侧只放大一条边上的样条函数。全局网络和局部细节通过两根引线对应。 |
| [LLaVA 图 1](open-figures.md#o01-fig1) | [arXiv 2023 · p.4](https://arxiv.org/pdf/2304.08485v2#page=4) | CC BY 4.0 | 从底部读起。图像先经过视觉编码和投影，再与指令词元一起送入语言模型。不同形状标清视觉输入和语言回复。 |
| [Mamba 图 1](open-figures.md#o04-fig1) | [arXiv 2024 · p.3](https://arxiv.org/pdf/2312.00752v2#page=3) | CC BY 4.0 | 追踪橙色状态沿时间传递的方向，再看蓝色选择路径如何从输入生成参数。不要把内存层级当成第三条预测支路。 |
| [Mamba-2 图 2](open-figures.md#o29-fig2) | [arXiv 2024 · p.9](https://arxiv.org/pdf/2405.21060v1#page=9) | CC BY 4.0 | 从序列输入连到下三角矩阵。放大后的条目说明从每个历史位置传到当前输出的路径。 |
| [Mixtral 图 1](open-figures.md#o06-fig1) | [arXiv 2024 · p.2](https://arxiv.org/pdf/2401.04088v1#page=2) | CC BY 4.0 | 输入进入路由器后，激活的专家分别计算。上方的门控权重绕过专家，到右端才参与加权汇合。 |
| [Pointer-Generator 图 3](open-figures.md#o02-fig3) | [ACL 2017 · p.3](https://aclanthology.org/P17-1099.pdf#page=3) | CC BY 4.0 | 先沿绿色分布看生成，再沿蓝色连线找回原文中的词。两路概率在顶端合成一个最终分布。 |
| [Swin Transformer 图 4](open-figures.md#s02-fig4) | [arXiv 2021 · p.5](https://arxiv.org/pdf/2103.14030v2#page=5) | CC BY 4.0 | 从左到右追同一块区域。循环移位让窗口可以批量处理，掩码限制可见关系，逆移位恢复空间位置。 |
| [Transformer-XL 图 2](open-figures.md#o05-fig2) | [ACL 2019 · p.4](https://aclanthology.org/P19-1285.pdf#page=4) | CC BY 4.0 | 看训练图里前一片段的状态如何连向下一片段，再跟右图逐步复用上下文的方式对照。 |
| [CLIP 图 1](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf#page=2) | [ICML 2021 · p.2](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf#page=2) | 仅链接 | 图像排成行，文字排成列。两条编码路径在相似度矩阵上相遇，右侧再用同样的布局展示分类。 |
| [DETR 图 1](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123460205.pdf#page=2) | [ECCV 2020 · p.2](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123460205.pdf#page=2) | 仅链接 | 先看中间的一组预测槽，再看连到右侧框与空类的虚线。画训练图时可把监督关系与前向计算分开。 |
| [HOV-SG 图 5](https://arxiv.org/pdf/2403.17846v2#page=5) | [RSS 2024 · p.5](https://arxiv.org/pdf/2403.17846v2#page=5) | 仅链接 | 上排把楼层点云逐步投影成可走区域，下排把楼梯位置接回平面图。画导航闭环时可以复用同一楼层与轨迹。 |
| [I-JEPA 图 3](https://arxiv.org/pdf/2301.08243v3#page=3) | [CVPR 2023 · p.3](https://arxiv.org/pdf/2301.08243v3#page=3) | 仅链接 | 上方是上下文预测，下方是目标表示。沿相同颜色的图块追到右侧，可以看到每组预测与目标在哪里比较。 |
| [I-JEPA 图 4](https://arxiv.org/pdf/2301.08243v3#page=4) | [CVPR 2023 · p.4](https://arxiv.org/pdf/2301.08243v3#page=4) | 仅链接 | 每一行始终使用同一张输入。上下文和各个目标块共用同一坐标，适合说明区域选择。 |
| [MAE 图 1](https://arxiv.org/pdf/2111.06377v3#page=1) | [CVPR 2022 · p.1](https://arxiv.org/pdf/2111.06377v3#page=1) | 仅链接 | 左侧保留可见图块，中间抽出可见序列，右侧重新排回空间位置。判断遮挡发生在哪一步时，看灰色标记出现的位置。 |
| [RAFT 图 1](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123470392.pdf#page=2) | [ECCV 2020 · p.2](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123470392.pdf#page=2) | 仅链接 | 看左下方重复的第一帧。它单独连到上下文编码器，读者能分清哪一路负责相关性，哪一路为更新提供上下文。 |
| [SAM 2 图 3](https://arxiv.org/pdf/2408.00714v2#page=5) | [ICLR 2025 · p.5](https://arxiv.org/pdf/2408.00714v2#page=5) | 仅链接 | 帧叠放在主路径左侧，掩码出现在相同场景上。记忆回读沿图的上缘返回，避免遮住本帧的分割路径。 |

## 02 分层架构图

| 图例 | 版本与原页 | 共享方式 | 可以借鉴的画法 |
|---|---|---|---|
| [BiLSTM-CNNs-CRF 图 3](open-figures.md#o14-fig3) | [ACL 2016 · p.4](https://aclanthology.org/P16-1101.pdf#page=4) | CC BY 4.0 | 下方按单词对齐词向量与字符表示，中间的双向状态保留时间方向，最上层标出标签间的依赖。 |
| [ConvNeXt 图 4](open-figures.md#o11-fig4) | [arXiv 2022 · p.5](https://arxiv.org/pdf/2201.03545v2#page=5) | CC BY 4.0 | 从三列的输入沿捷径走到加法点，比较空间混合与通道变换的次序。把相同功能的运算对齐。 |
| [DiT 图 3](open-figures.md#o09-fig3) | [arXiv 2023 · p.3](https://arxiv.org/pdf/2212.09748v2#page=3) | CC BY 4.0 | 左侧保留完整去噪路径，右侧展开一个 Transformer 块。沿时间步与类别标签追到调制位置。 |
| [ESIM 图 1](open-figures.md#o15-fig1) | [ACL 2017 · p.3](https://aclanthology.org/P17-1152.pdf#page=3) | CC BY 4.0 | 纵向对照输入编码、局部对齐和推断组合。横向比较序列与树形结构，避免把它们误连成串行计算。 |
| [PVT 图 4](open-figures.md#o12-fig4) | [arXiv 2021 · p.5](https://arxiv.org/pdf/2102.12122v2#page=5) | CC BY 4.0 | 比较两组 Q、K、V 的入口。右侧的空间降采样只处理键和值，查询路径保持不变。 |
| [Position-aware LSTM 图 2](open-figures.md#o16-fig2) | [EMNLP 2017 · p.3](https://aclanthology.org/D17-1004.pdf#page=3) | CC BY 4.0 | 把实体相对位置放在对应词的下方，再沿每个位置的路径追到加权汇合点。 |
| [RWKV 图 3](open-figures.md#o10-fig3) | [arXiv 2023 · p.4](https://arxiv.org/pdf/2305.13048v2#page=4) | CC BY 4.0 | 同一列自下向上处理一个词元。横向虚线只在相邻时间步传递状态，便于区分时间与网络深度。 |
| [Swin Transformer V2 图 1](open-figures.md#o13-fig1) | [arXiv 2022 · p.1](https://arxiv.org/pdf/2111.09883v2#page=1) | CC BY 4.0 | 上下两行复用同一端口顺序。先看右侧残差块中归一化的位置，再对照左侧的注意力计算。 |
| [FPN 图 3](https://arxiv.org/pdf/1612.03144v2#page=3) | [CVPR 2017 · p.3](https://arxiv.org/pdf/1612.03144v2#page=3) | 仅链接 | 上方标出金字塔中的一个连接，下方用相同的端口方向展开上采样、投影和相加。 |
| [Inception 图 2](https://arxiv.org/pdf/1409.4842v1#page=5) | [CVPR 2015 · p.5](https://arxiv.org/pdf/1409.4842v1#page=5) | 仅链接 | 两种结构共用分叉与拼接的主轮廓。观察图 2(b) 中各个 1×1 卷积相对大卷积和池化的位置。 |
| [PointNet++ 图 2](https://papers.nips.cc/paper/2017/file/d8bf84be3800d12f74d8b05e9b89836f-Paper.pdf#page=3) | [NeurIPS 2017 · p.3](https://papers.nips.cc/paper/2017/file/d8bf84be3800d12f74d8b05e9b89836f-Paper.pdf#page=3) | 仅链接 | 用点集、局部邻域和颜色区分各次集合抽象。上分支把特征插值回点上，下分支直接给出分类结果。 |
| [SlowFast 图 1](https://arxiv.org/pdf/1812.03982v3#page=1) | [ICCV 2019 · p.1](https://arxiv.org/pdf/1812.03982v3#page=1) | 仅链接 | 左侧的帧数体现时间采样，右侧的特征体表现不同的通道容量。两路之间的竖向连接有明确落点。 |
| [Swin Transformer 图 1](https://arxiv.org/pdf/2103.14030v2#page=1) | [ICCV 2021 · p.1](https://arxiv.org/pdf/2103.14030v2#page=1) | 仅链接 | 两个结构沿相同的高度比较。关注左侧图 1(a) 的空间尺度变化，再看右侧等尺度序列。 |
| [Swin Transformer 图 2](https://arxiv.org/pdf/2103.14030v2#page=2) | [ICCV 2021 · p.2](https://arxiv.org/pdf/2103.14030v2#page=2) | 仅链接 | 两层复用同一个背景，小格表示图块，较粗的边界圈出局部窗口，移位产生的分组变化一目了然。 |
| [Transformer 图 2](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=4) | [NeurIPS 2017 · p.4](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=4) | 仅链接 | 左侧展开注意力算子，右侧把同一运算重复并合并。两部分各自标清输入端口，便于核对 Q、K、V 的去向。 |

## 03 分区流程图

| 图例 | 版本与原页 | 共享方式 | 可以借鉴的画法 |
|---|---|---|---|
| [3D Diffusion Policy 图 2](open-figures.md#o18-fig2) | [arXiv 2024 · p.4](https://arxiv.org/pdf/2403.03954v7#page=4) | CC BY 4.0 | 上排分开示范学习和环境交互，下排展开同一条策略中的点云编码与动作去噪。注意闭环只出现在执行侧。 |
| [BERT 图 1](open-figures.md#l04-fig1) | [NAACL-HLT 2019 · p.3](https://aclanthology.org/N19-1423.pdf#page=3) | CC BY 4.0 | 两个阶段沿用相同的编码器形状和输入高度，重点观察输出头发生的变化以及参数迁移方向。 |
| [CodeBERT 图 2](open-figures.md#o21-fig2) | [Findings of EMNLP 2020 · p.4](https://aclanthology.org/2020.findings-emnlp.139.pdf#page=4) | CC BY 4.0 | 沿上、下两条路径分别读自然语言与代码的候选替换。两条支路在共享判别器中汇合，逐位置判断是否被替换。 |
| [Multi-Passage QA 图 1](open-figures.md#o23-fig1) | [ACL 2018 · p.3](https://aclanthology.org/P18-1178.pdf#page=3) | CC BY 4.0 | 每一列跟踪一个段落。答案边界和内容先各自预测，再利用跨段信息核验候选答案。 |
| [PET 与 iPET 图 2](open-figures.md#o22-fig2) | [EACL 2021 · p.4](https://aclanthology.org/2021.eacl-main.20.pdf#page=4) | CC BY 4.0 | 先看多种提示怎样得到多个分类器，再沿中间区域追踪伪标签如何用于下一轮，最后读出蒸馏后的模型。 |
| [Prefix-Tuning 图 1](open-figures.md#o19-fig1) | [ACL-IJCNLP 2021 · p.1](https://aclanthology.org/2021.acl-long.353.pdf#page=1) | CC BY 4.0 | 上下两组都保留多个任务。比较需要独立保存的模型和前缀，就能判断哪些参数随任务改变。 |
| [Prompt Tuning 图 2](open-figures.md#o28-fig2) | [EMNLP 2021 · p.2](https://aclanthology.org/2021.emnlp-main.243.pdf#page=2) | CC BY 4.0 | 左边为每个任务保留模型，右边把不同提示送入同一冻结模型。对照参数规模和批次去向。 |
| [Reflexion 图 2a](open-figures.md#o17-fig2a) | [arXiv 2023 · p.4](https://arxiv.org/pdf/2303.11366v4#page=4) | CC BY 4.0 | 从动作沿外圈回到观测和奖励，再追评估结果如何触发反思并写入长期记忆。图中只展示左侧智能体结构。 |
| [SimCSE 图 1](open-figures.md#o20-fig1) | [EMNLP 2021 · p.2](https://aclanthology.org/2021.emnlp-main.552.pdf#page=2) | CC BY 4.0 | 左侧用同一句子的两次编码，右侧引入蕴含与矛盾样本。视线落在正负配对位置即可比较监督信号。 |
| [TwASP 图 2](open-figures.md#o24-fig2) | [ACL 2020 · p.2](https://aclanthology.org/2020.acl-main.735.pdf#page=2) | CC BY 4.0 | 固定底部的同一句中文，沿特征与知识两条路径追踪自动分析结果如何参与联合预测。 |
| [Active Neural SLAM 图 1](https://arxiv.org/pdf/2004.05155v1#page=4) | [ICLR 2020 · p.4](https://arxiv.org/pdf/2004.05155v1#page=4) | 仅链接 | 地图、位姿、候选目标和动作都画在传递位置。下方的动作返回环境，上方策略负责长期目标。 |
| [Active Neural SLAM 图 2](https://arxiv.org/pdf/2004.05155v1#page=5) | [ICLR 2020 · p.5](https://arxiv.org/pdf/2004.05155v1#page=5) | 仅链接 | 上下两路输入对应不同时刻。沿估计出的位姿和地图继续追踪，可以看清哪些量会传到下一步。 |
| [HOV-SG 图 2](https://arxiv.org/pdf/2403.17846v2#page=3) | [RSS 2024 · p.3](https://arxiv.org/pdf/2403.17846v2#page=3) | 仅链接 | 从左到右依次看观测、三维分割与层级场景图。颜色分区内部保留实际掩码、点云和对象，方便找回各阶段的输出。 |
| [MuZero 图 1](https://arxiv.org/pdf/1911.08265v2#page=3) | [Nature 2020 · p.3](https://arxiv.org/pdf/1911.08265v2#page=3) | 仅链接 | 左侧是搜索树，右侧分开呈现交互与训练。原索引重点看 A、B，本页保留包含 C 的整幅图。 |
| [ReAct 图 1](https://arxiv.org/pdf/2210.03629v3#page=2) | [ICLR 2023 · p.2](https://arxiv.org/pdf/2210.03629v3#page=2) | 仅链接 | 同一任务下的多条轨迹放在相邻位置。可借鉴动词标签和局部高亮，避免把每段文本都写进总览。 |
| [Transformer 图 1](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) | [NeurIPS 2017 · p.3](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) | 仅链接 | 用两组边界收拢重复层。编码器提供的表示进入解码器的跨注意力，残差支路留在各子层旁。 |

## 04 黑白线稿

| 图例 | 版本与原页 | 共享方式 | 可以借鉴的画法 |
|---|---|---|---|
| [BLIP-2 图 2 右](open-figures.md#o30-fig2-right) | [arXiv 2023 · p.3](https://arxiv.org/pdf/2301.12597v3#page=3) | CC BY 4.0 | 右侧子图使用相同的查询和文字位置，分别显示图文匹配、图像条件生成与对比学习的注意力掩码。 |
| [Dialogue Distillation 图 2](open-figures.md#o27-fig2) | [EMNLP 2020 · p.3](https://aclanthology.org/2020.emnlp-main.277.pdf#page=3) | CC BY 4.0 | 沿编号追到排序模块，检查得分偏低时走向舍弃路径、满足条件时才输出样本对。 |
| [Relative Position 图 1](open-figures.md#o26-fig1) | [NAACL-HLT 2018 · p.3](https://aclanthology.org/N18-2074.pdf#page=3) | CC BY 4.0 | 从同一词元向外追踪不同距离的边。远处标签复用同一距离表示，说明截断的作用。 |
| [Sentence-BERT 图 1](open-figures.md#o25-fig1) | [EMNLP-IJCNLP 2019 · p.3](https://aclanthology.org/D19-1410.pdf#page=3) | CC BY 4.0 | 两句话分别编码和池化，两个向量与逐元素绝对差共同进入分类器。左右对齐能显示两路结构相同。 |
| [T5 图 3](open-figures.md#t01-fig3) | [JMLR 2020 · p.15](https://jmlr.org/papers/volume21/20-074/20-074.pdf#page=15) | CC BY 4.0 | 行表示输出位置，列表示输入位置。固定坐标和黑白格含义，便于逐格比较因果掩码和带前缀的掩码。 |
| [DDPM 图 2](https://papers.nips.cc/paper_files/paper/2020/file/4c5bcfec8584af0d967f1ab10179ca4b-Paper.pdf#page=2) | [NeurIPS 2020 · p.2](https://papers.nips.cc/paper_files/paper/2020/file/4c5bcfec8584af0d967f1ab10179ca4b-Paper.pdf#page=2) | 仅链接 | 关注状态链上下的实线与虚线，它们对应不同方向的过程。底下的少量彩色样本用来说明状态。 |
| [ResNet 图 2](https://arxiv.org/pdf/1512.03385v1#page=2) | [CVPR 2016 · p.2](https://arxiv.org/pdf/1512.03385v1#page=2) | 仅链接 | 看恒等捷径如何绕开两层权重并进入加号。单靠线条、端点和算子就能讲清残差关系。 |
