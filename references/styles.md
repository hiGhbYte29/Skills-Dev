# Choosing a figure style

[Compare the same example in all four styles](../assets/styles.png) · [Browse papers by style](../assets/papers.html) · [Find a paper version and figure number](paper-figures.md)

## Ask for a choice

For a new figure or a complete redraw without an agreed style, show the comparison and ask once. Run `python3 "$S/scripts/figure_styles.py" --query` to print the following object, then pass it to the host's `request_user_input_async` tool or equivalent. The script prints parameters. The host displays the question.

```json
{
  "questions": [
    {
      "title": "Which style should I use? Choose one or describe your own layout.",
      "options": [
        "01 Open layout (default)",
        "02 Layered architecture",
        "03 Workflow panels",
        "04 Monochrome line art"
      ]
    }
  ]
}
```

- Ask once for a batch. Accept exceptions such as “Use 02 for the second figure and 01 for the rest.” If the host cannot present four options together, list the four numbered names in chat. Keep the choice in the conversation and avoid a second selection round.
- While waiting, check sources, shapes and critical paths. An asynchronous delivery receipt, a highlighted option, a timeout or an empty string does not establish a choice. Use 01 when the user delegates, requests the default or asks to proceed immediately. Honor a choice already made.
- Pass a submitted menu label from `answer` to `Figure(..., style=answer)`. Interpret a free-form brief first. For “01 with Chinese sans-serif labels,” use the composition of 01 and override the font. Preserve the existing style for local changes. In comparisons, keep the example, operations and dependencies fixed.

## 01 Open layout

**Default** · `paper` · [Editable example](../assets/style-paper.svg) · [RAFT, Fig. 1](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123470392.pdf#page=2) · [I-JEPA, Fig. 3](https://arxiv.org/pdf/2301.08243v3#page=3)

Use this style when an example can explain how the model works. Place the input, the most informative intermediate state and the output first. Leave room for arrows and labels. Use a white background. Break long paths at a meaningful transition or put training below inference.

- Carry the same object across stages. Align masks with images, keep room and object IDs stable in navigation, or align tokens, masked positions and predictions in language tasks. Use clearly identified schematics when no observations are available.
- Group with alignment and white space. Label objects directly. A brace can collect multiple inputs. Slices, grids and sparse graphs can show internal structure. Put operation names beside arrows. Reserve 3D feature grids for tensors that warrant them.
- Use neutral ink for shared computation. Brick red `#A3382B` and deep blue `#15588C` can mark two real branches. A single path needs only one accent. Draw fine continuous lines and use a small filled dot at a true junction. Route loops outside the main path and name the state they update. Add heads or training stages only when the mechanism requires them.
- Use Times New Roman or Liberation Serif for English and Noto Serif CJK SC for Chinese. Bold headings at the same level consistently. Use italics sparingly for asides and mathematical typesetting for variables. Cover the module names and check whether the transformation still reads.

## 02 Layered architecture

`layers` · [Editable example](../assets/style-layers.svg) · [SlowFast, Fig. 1](https://arxiv.org/pdf/1812.03982v3#page=1)

Use this style for changes in CNN resolution, Transformer sequence dimensions or encoder–decoder interfaces. Give activations, operators and shapes distinct positions.

- Align feature maps, matrices or token sequences. Place an operator on the relevant edge and dimensions near its output. State the axis order in the caption. Use an ellipsis or caption to identify sampled slices. Retain symbols when a resolution is unknown.
- Use sans-serif labels, straight connectors and clear ports. Dark slate can mark the shared path, with ochre and teal for branches. Route skip connections around the outside to the correct addition, concatenation or attention input.
- Recompute concatenations, projections, strides and upsampling. At each transition check that the reader can recover the operation and the next tensor shape.

## 03 Workflow panels

`panels` · [Editable example](../assets/style-panels.svg) · [HOV-SG, Fig. 2](https://arxiv.org/pdf/2403.17846v2#page=3)

Use panels for training and inference, system responsibilities, device boundaries or interaction stages. Size each panel to its contents.

- Define a few large regions with pale fills, thin borders and short left-aligned titles. Keep actual inputs, local results and actions visible within each region. Frame an operation only when it needs emphasis. Use a sans-serif face for English and Chinese.
- Draw a shared component once. Label cross-panel arrows with the data or action they carry. Mark training conditions and send feedback to the state it updates. Hide panel fills and verify that responsibilities and arrow destinations remain clear.

## 04 Monochrome line art

`mono` · [Editable example](../assets/style-mono.svg) · [ResNet, Fig. 2](https://arxiv.org/pdf/1512.03385v1#page=2)

Use this style for monochrome print, mathematical structure or a narrow column. Keep essential inputs and changes visible with contours, text and formulas. Break dense layouts into rows.

- Use black or gray lines, white space and serif type. Distinguish paths with open and filled marks, sparse hatching, shapes and direct labels. Give dashes one unambiguous meaning. Keep arrow semantics consistent.
- Re-encode distinctions previously carried by color, then proof in grayscale. Check photos and measured color separately and retain their originals and sources. If color is a research variable, include a color version or an annotated equivalent.
- Inspect fine strokes, subscripts, arrowheads and adjacent gray levels at the final width. Reflow a wide drawing before fitting it to a narrow column.

## Requests and overrides

| User request | Response |
|---|---|
| “Draw the JEPA method.” | Show the four choices and wait. Distinguish what the target and prediction paths can see. |
| “Use the default. Go ahead.” | Start with 01. |
| “Style 2. Show CNN shapes.” | Use 02 and verify dimensions and shortcuts. |
| “Use 03 to separate training and deployment.” | Mark training-only inputs in their panel. |
| “Use mono.” | Use 04 and check lines, lettering and embedded images. |
| “Follow this layout but use sans-serif type.” | Follow the supplied layout and override the font. A reference supplied only for scientific content need not set the layout. |
| “What styles are available?” | List numbers, names, uses and links. Identify the default. |

Pass a number, name or key to the [drawing tools](authoring.md). The preset sets primitive styles. The author decides the composition. Keep style metadata in the editable SVG for later revisions. Change the persistent default only when explicitly requested. Update `DEFAULT` in `scripts/figure_styles.py`, the skill entry point, query example, comparison image and interface copy together.

## Reading the example

All four versions use the same original bird drawing and hypothetical network. Tensors use height × width × channels. A 128 × 128 × 3 image becomes 16 × 16 × 64 shared features. Global average pooling (GAP) and a linear layer produce three class scores. The largest score selects the class. A second branch applies a 1 × 1 convolution, upsamples its single-channel score map by eight, then thresholds it. The small bird identifies the class. The mask shows the foreground. Cells, slices and predictions are illustrative. You can ungroup the SVGs in a vector editor. Derive the architecture and numbers for each new task from its own source.
