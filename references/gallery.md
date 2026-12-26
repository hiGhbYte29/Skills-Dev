# Schematic gallery

[Browse paper figures](../assets/papers.html) · [Find a version and figure number](paper-figures.md) · [Explore all 20 schematics](../assets/gallery.html) · [Layout data](gallery.json)

Describe the hardest relationship in one sentence and choose its ID below. Usually one example is enough. Add a second when an inset needs a different construction. These original drawings omit secondary paths. Patch counts and sample sizes illustrate layout. Establish scientific details from the material supplied for the current task.

The [licensed collection](open-figures.md) includes images and attribution. Other papers are linked. A schematic may isolate a subfigure or combine several figures. Shared IDs such as F01 and L02 connect the two indexes. Check page numbers against the edition of each entry.

## Choose a relationship

| Structure | Start with this question | Examples |
|---|---|---|
| Fusion | Where do the streams meet and what operation joins them? | [F01 Concatenate channels](#f01) · [F02 Add a residual path](#f02) · [F03 Score pairs across modalities](#f03) · [F04 Trace the sources of cross-attention](#f04) |
| Time and sequence | What can a position read, and which axis advances? | [T01 Map visibility with a matrix](#t01) · [T02 Sample one clip at two rates](#t02) · [T03 Separate noising and sampling](#t03) · [T04 Read and write memory across frames](#t04) |
| Feedback | What new evidence changes the next decision? | [R01 Feed a tool response into the next decision](#r01) · [R02 Close the loop from map to action](#r02) · [R03 Query fixed evidence repeatedly](#r03) · [R04 Distinguish simulation from execution](#r04) |
| Spatial hierarchy | Does the grid, neighborhood, scale or containment change? | [S01 Align coarse and fine features](#s01) · [S02 Separate window shifts from scale changes](#s02) · [S03 Aggregate point neighborhoods](#s03) · [S04 Separate containment from navigation](#s04) |
| Supervision | Where do the supervision signal and parameters come from? | [L01 Score missing pixels only](#l01) · [L02 Match features at target positions](#l02) · [L03 Assign targets before computing loss](#l03) · [L04 Separate pretraining and fine-tuning](#l04) |

## Combining examples

- **Video generation and continuation.** T03 shows denoising direction. T01 adds conditioning visibility. Keep frame time separate from the diffusion step. If the output preserves the original clip, draw a direct path to the final concatenation.
- **Recognition and tracking.** S01 shows multiscale fusion. T04 shows memory across frames. Include a memory write only if the method performs one.
- **Embodied agents and tools.** R02 shows how observations change navigation. R04 separates simulation from execution. Use R01 to enlarge the effect of one failed request. Include only the modules actually present.
- **Pretraining objectives.** Compare L01 and L02 to distinguish pixel loss from feature loss. L04 shows one-time initialization of a later stage. The EMA in L02 repeatedly updates parameters during training.

## Reading an entry

Search by ID or keyword. The JSON array supports filtering on `id`, `category` or `tags`. Resolve `thumbnail` relative to the index. The page fragment of `url` counts from the first PDF page and leads to the first figure cited. Entries identify additional pages where needed. Years refer to publication. The index uses NeurIPS for earlier NIPS proceedings too.

The original diagrams illustrate relationships. To reproduce a particular paper, check its actual figure, caption, equations and text in the cited edition.

## Fusion

<a id="f01"></a>

### F01 Inception · Concatenate channels

Szegedy et al. · CVPR 2015 · Fig. 2(b) · *Going Deeper With Convolutions*<br>
[Published version, PDF p. 4](https://openaccess.thecvf.com/content_cvpr_2015/papers/Szegedy_Going_Deeper_With_2015_CVPR_paper.pdf#page=4) · [Editable schematic](../assets/gallery-f01.svg)

- **Use when** — One feature map feeds branches with different receptive fields. The output keeps the channels from each branch.
- **Layout** — Align the ends of the branches and name the concatenation axis. Show channel reduction before large convolutions and a projection after pooling.
- **Check** — Spatial shapes must agree and output channels must sum across branches. For an elementwise sum with unchanged width, see F02.
- **Keywords** — GoogLeNet CNN multiscale convolution reduction pooling concatenation concat

<a id="f02"></a>

### F02 ResNet · Add a residual path

He et al. · CVPR 2016 · Fig. 2 · *Deep Residual Learning for Image Recognition*<br>
[Published version, PDF p. 2](https://openaccess.thecvf.com/content_cvpr_2016/papers/He_Deep_Residual_Learning_CVPR_2016_paper.pdf#page=2) · [Editable schematic](../assets/gallery-f02.svg)

- **Use when** — A module learns a correction while the original input also reaches the join.
- **Layout** — Split the shortcut at the input and connect it to a separate plus sign. Figure 2 shows an identity shortcut. If shapes change, label the projection as in Eq. (2).
- **Check** — Check equal shapes before addition. Preserve channel count at the plus sign and place activation where the actual network uses it.
- **Keywords** — CNN residual skip shortcut identity addition projection ReLU

<a id="f03"></a>

### F03 CLIP · Score pairs across modalities

Radford et al. · ICML 2021 · Fig. 1 · *Learning Transferable Visual Models From Natural Language Supervision*<br>
[Published version, PDF p. 2](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf#page=2) · [Editable schematic](../assets/gallery-f03.svg)

- **Use when** — Two streams are encoded separately. A decision depends on all pairwise similarities.
- **Layout** — Put the embeddings on the two axes of a score matrix. If pairs are ordered, mark the positives on the diagonal and retain all other candidates.
- **Check** — A known match need not have the largest score. For zero-shot classification draw the class prompts and test image separately.
- **Keywords** — contrastive vision language multimodal similarity matrix diagonal batch dual encoder

<a id="f04"></a>

### F04 Transformer · Trace the sources of cross-attention

Vaswani et al. · NeurIPS 2017 · Fig. 1, 2 · *Attention Is All You Need*<br>
[Published version, PDF p. 3](https://papers.nips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf#page=3) · [Editable schematic](../assets/gallery-f04.svg)

- **Use when** — One sequence reads relevant content from another.
- **Layout** — Follow encoder output and decoder state separately. Mark Q, K and V on their incoming edges. Use a detail view for the weights.
- **Check** — Figure 1 is on page 3 and Figure 2 on page 4. The decoder supplies Q and the source supplies K and V. Show causal masking within target self-attention.
- **Keywords** — encoder decoder QKV attention translation causal queries keys values

## Time and sequence

<a id="t01"></a>

### T01 T5 · Map visibility with a matrix

Raffel et al. · JMLR 2020 · Fig. 3 · *Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer*<br>
[Published version, PDF p. 15](https://jmlr.org/papers/volume21/20-074/20-074.pdf#page=15) · [Editable schematic](../assets/gallery-t01.svg)

- **Use when** — Queries are processed in parallel but can read different inputs.
- **Layout** — Keep the same row order, column order and legend for full, causal and prefix masks. Rows are queries and columns are inputs.
- **Check** — A causal mask usually includes the diagonal. Prefix tokens see one another. A suffix token sees the prefix and suffix positions up to itself. Align training labels separately.
- **Keywords** — attention mask prefix causal bidirectional visibility language model autoregressive

<a id="t02"></a>

### T02 SlowFast · Sample one clip at two rates

Feichtenhofer et al. · ICCV 2019 · Fig. 1 · *SlowFast Networks for Video Recognition*<br>
[Published version, PDF p. 1](https://openaccess.thecvf.com/content_ICCV_2019/papers/Feichtenhofer_SlowFast_Networks_for_Video_Recognition_ICCV_2019_paper.pdf#page=1) · [Editable schematic](../assets/gallery-t02.svg)

- **Use when** — A sparse stream carries semantic content and a dense stream captures fast motion over the same interval.
- **Layout** — Align start and end times. Show sampling rate with dot spacing and connect fast to slow at corresponding stages. Combine the streams at the output.
- **Check** — Sampling rate and channel width differ. Use illustrative frame counts only for density. State the actual rate and channel ratios for a specific model.
- **Keywords** — video sampling rate temporal lateral fusion motion classification

<a id="t03"></a>

### T03 DDPM · Separate noising and sampling

Ho et al. · NeurIPS 2020 · Fig. 2 · *Denoising Diffusion Probabilistic Models*<br>
[Published version, PDF p. 2](https://papers.nips.cc/paper_files/paper/2020/file/4c5bcfec8584af0d967f1ab10179ca4b-Paper.pdf#page=2) · [Editable schematic](../assets/gallery-t03.svg)

- **Use when** — Corruption and generation move in opposite directions through the same state sequence.
- **Layout** — Use a shared set of state columns with opposing arrows. Label the data and noise ends and identify the path used for sampling.
- **Check** — The diffusion index k tracks noise level. Give video time a different axis. An inference-only drawing may omit the forward process.
- **Keywords** — diffusion denoising noise generation reverse sampling timestep video

<a id="t04"></a>

### T04 SAM 2 · Read and write memory across frames

Ravi et al. · ICLR 2025 · Fig. 3 · *SAM 2: Segment Anything in Images and Videos*<br>
[Published version, PDF p. 5](https://openreview.net/pdf?id=Ha6RTeWMd0#page=5) · [Editable schematic](../assets/gallery-t04.svg)

- **Use when** — A prediction depends on prior state and helps form the next state.
- **Layout** — Label the current frame. Separate past reads from current writes. Give prompts their own input and retain the frame features going to the memory encoder.
- **Check** — The model can read earlier memory without a fresh prompt. The current mask becomes available to later frames after the write. Avoid a circular dependency on itself.
- **Keywords** — segmentation tracking video memory mask attention prompt read write SAM2

## Feedback

<a id="r01"></a>

### R01 ReAct · Feed a tool response into the next decision

Yao et al. · ICLR 2023 · Fig. 1 · *ReAct: Synergizing Reasoning and Acting in Language Models*<br>
[Published version, PDF p. 2](https://openreview.net/pdf?id=WE_vluYUL-X#page=2) · [Editable schematic](../assets/gallery-r01.svg)

- **Use when** — An external result, user clarification or failure changes what the model does next.
- **Layout** — Draw separate model and environment rows. Send an action down and an observation up before the next decision. Include a finish action or reply.
- **Check** — The paper compares several trajectories. This sketch isolates one exchange. A proposed action alone cannot confirm a successful execution.
- **Keywords** — agent reasoning acting tools environment observation feedback trajectory retry

<a id="r02"></a>

### R02 Active Neural SLAM · Close the loop from map to action

Chaplot et al. · ICLR 2020 · Fig. 1, 2 · *Learning to Explore Using Active Neural SLAM*<br>
[Published version, PDF p. 4](https://openreview.net/pdf?id=HklXn1BKDH#page=4) · [Editable schematic](../assets/gallery-r02.svg)

- **Use when** — Online mapping, long-range goal choice, local control and observations must fit in one view.
- **Layout** — Separate long- and short-term goals. Show the environment response after execution. Figure 1 gives the control path. Figure 2 shows how the prior map and pose affect the update.
- **Check** — Figure 2 is on page 5. The local policy also sees the current observation. A long-term map goal still needs conversion into an executable action.
- **Keywords** — navigation SLAM planning mapping pose policy exploration control robot

<a id="r03"></a>

### R03 RAFT · Query fixed evidence repeatedly

Teed and Deng · ECCV 2020 · Fig. 1 · *RAFT: Recurrent All-Pairs Field Transforms for Optical Flow*<br>
[Published version, PDF p. 2](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123470392.pdf#page=2) · [Editable schematic](../assets/gallery-r03.svg)

- **Use when** — The inputs stay fixed while each estimate changes where the next lookup occurs.
- **Layout** — Keep the correlation volume outside the loop. Inside it, show current flow, a local lookup and an incremental update. Identify context from frame one separately.
- **Check** — Iteration count is independent of frame count. The current flow changes sampling locations while the volume stays fixed.
- **Keywords** — optical flow correlation lookup recurrent GRU update refinement iteration

<a id="r04"></a>

### R04 MuZero · Distinguish simulation from execution

Schrittwieser et al. · Nature 2020 · Fig. 1A–B · *Mastering Atari, Go, chess and shogi by planning with a learned model*<br>
[Author version, PDF p. 3](https://arxiv.org/pdf/1911.08265#page=3) · [Publication](https://www.nature.com/articles/s41586-020-03051-4) · [Editable schematic](../assets/gallery-r04.svg)

- **Use when** — A model evaluates multiple hypothetical actions. Only the chosen action reaches the environment.
- **Layout** — Put the search tree inside the planning region. Draw one outgoing action from the search policy and return real observations and rewards from the environment.
- **Check** — Follow the linked author version for numbering. Predicted states belong in planning. The next observation comes from actual execution.
- **Keywords** — tree search planning MCTS reinforcement learning rollout action reward environment

## Spatial hierarchy

<a id="s01"></a>

### S01 FPN · Align coarse and fine features

Lin et al. · CVPR 2017 · Fig. 3 · *Feature Pyramid Networks for Object Detection*<br>
[Published version, PDF p. 3](https://openaccess.thecvf.com/content_cvpr_2017/papers/Lin_Feature_Pyramid_Networks_CVPR_2017_paper.pdf#page=3) · [Editable schematic](../assets/gallery-s01.svg)

- **Use when** — Shallow spatial detail combines with semantics from deeper layers.
- **Layout** — Align tensors at equal resolution. Put upsampling and lateral projection before the plus sign and the output convolution after it.
- **Check** — The fused intermediate passes to the next finer level. Distinguish this edge from the current scale's output after a 3 × 3 convolution.
- **Keywords** — pyramid CNN lateral top-down multiscale resolution upsample projection

<a id="s02"></a>

### S02 Swin Transformer · Separate window shifts from scale changes

Liu et al. · ICCV 2021 · Fig. 1(a), 2 · *Swin Transformer: Hierarchical Vision Transformer Using Shifted Windows*<br>
[Published version, PDF p. 1](https://openaccess.thecvf.com/content/ICCV2021/papers/Liu_Swin_Transformer_Hierarchical_Vision_Transformer_Using_Shifted_Windows_ICCV_2021_paper.pdf#page=1) · [Editable schematic](../assets/gallery-s02.svg)

- **Use when** — Attention windows move within a stage while resolution changes between stages.
- **Layout** — Vary grid density for patch merging. Use the same grid density for the two window positions. Highlight only the active interaction region.
- **Check** — Figure 2 is on page 2. A shift exchanges information across windows and preserves token count. This schematic omits boundary masks.
- **Keywords** — vision transformer patch merging window shift hierarchy attention resolution

<a id="s03"></a>

### S03 PointNet++ · Aggregate point neighborhoods

Qi et al. · NeurIPS 2017 · Fig. 2 · *PointNet++: Deep Hierarchical Feature Learning on Point Sets in a Metric Space*<br>
[Published version, PDF p. 3](https://papers.nips.cc/paper/2017/file/d8bf84be3800d12f74d8b05e9b89836f-Paper.pdf#page=3) · [Editable schematic](../assets/gallery-s03.svg)

- **Use when** — Irregular spatial data requires selecting centers and pooling nearby points.
- **Layout** — Keep positions traceable across levels. Show neighborhoods as dashed circles and aggregate representatives as filled points.
- **Check** — Radius neighborhoods may overlap. Pointwise segmentation also requires propagation back to the original points.
- **Keywords** — point cloud 3D set abstraction sampling grouping radius local pooling

<a id="s04"></a>

### S04 HOV-SG · Separate containment from navigation

Werby et al. · RSS 2024 · Fig. 2, 5 · *Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation*<br>
[Published version, PDF p. 3](https://www.roboticsproceedings.org/rss20/p077.pdf#page=3) · [Publication](https://roboticsproceedings.org/rss20/p077.html) · [Editable schematic](../assets/gallery-s04.svg)

- **Use when** — A semantic hierarchy retrieves a goal while a different network describes where the robot can travel.
- **Layout** — Give the hierarchy and navigation graph separate rows and edge styles. Connect the selected instance to a reachable location. Use stairs to join floor graphs.
- **Check** — Figure 5 is on page 5. A containment edge cannot serve as a route. Distinguish a goal's position association from the robot's path.
- **Keywords** — scene graph navigation hierarchy floor room object reachability stairs spatial

## Supervision

<a id="l01"></a>

### L01 MAE · Score missing pixels only

He et al. · CVPR 2022 · Fig. 1 · *Masked Autoencoders Are Scalable Vision Learners*<br>
[Published version, PDF p. 1](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=1) · [Editable schematic](../assets/gallery-l01.svg)

- **Use when** — The encoder sees visible patches and the training objective is reconstruction of hidden pixels.
- **Layout** — Select visible patches before encoding, then restore mask tokens at the correct positions before decoding. Route the hidden originals directly to the pixel loss.
- **Check** — The original hidden content supplies supervision only. Visible patches enter the encoder and the loss covers only missing regions. For feature targets see L02.
- **Keywords** — masked autoencoder pixel reconstruction loss encoder decoder mask token

<a id="l02"></a>

### L02 I-JEPA · Match features at target positions

Assran et al. · CVPR 2023 · Fig. 3, 4 · *Self-Supervised Learning From Images With a Joint-Embedding Predictive Architecture*<br>
[Published version, PDF p. 3](https://openaccess.thecvf.com/content/CVPR2023/papers/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.pdf#page=3) · [Editable schematic](../assets/gallery-l02.svg)

- **Use when** — Visible context predicts representations at one or more locations. A separate target network changes slowly.
- **Layout** — Align prediction and target rows. The upper row reads context and positions. The lower row encodes the full image and selects matching features. Label parameter averaging with a separate dashed arrow.
- **Check** — Feature loss backpropagates through the context encoder and predictor. Stop gradients at the target branch. Direct EMA from context to target encoder.
- **Keywords** — JEPA representation feature prediction target encoder stop gradient EMA masking

<a id="l03"></a>

### L03 DETR · Assign targets before computing loss

Carion et al. · ECCV 2020 · Fig. 1 · *End-to-End Object Detection with Transformers*<br>
[Published version, PDF p. 2](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123460205.pdf#page=2) · [Editable schematic](../assets/gallery-l03.svg)

- **Use when** — Predictions have no fixed order. Supervision depends on an assignment.
- **Layout** — Put predictions and targets in separate columns. Use undirected lines for matches. Retain an unmatched prediction and show the no-object class.
- **Check** — Ground-truth boxes participate during training only. Omit matching at inference. A no-object label carries no real-box localization loss.
- **Keywords** — detection matching Hungarian assignment bipartite queries supervision no-object

<a id="l04"></a>

### L04 BERT · Separate pretraining and fine-tuning

Devlin et al. · NAACL-HLT 2019 · Fig. 1 · *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*<br>
[Published version, PDF p. 3](https://aclanthology.org/N19-1423.pdf#page=3) · [Publication](https://aclanthology.org/N19-1423/) · [Editable schematic](../assets/gallery-l04.svg)

- **Use when** — Two stages share an architecture but differ in data, labels and heads.
- **Layout** — Give each stage its own input, backbone and task head. Connect only the backbones with a dashed arrow labeled parameter initialization.
- **Check** — Fine-tuning starts from pretrained weights. Pretraining examples and predictions do not flow into the downstream task. Initialization does not imply frozen weights.
- **Keywords** — MLM NSP pretraining fine-tuning transfer initialization QA masked language model
