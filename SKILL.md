---
name: ai-method-figures
description: "Draw, redraw, or revise editable AI research figures from a paper, method description, sketch, or screenshot. Use for model architectures, training and inference pipelines, and agent interactions. Deliver a grouped native SVG, a publication SVG, and a PNG. Excludes standalone data plots, general illustrations, and posters."
---

# AI Method Figures

Follow one concrete input through the method. A reader should be able to point to the operation that changes the input, see the intermediate result, and explain how it determines the output. Respect the requested language, dimensions, reference style, and file formats. Draw only the requested figures.

## Choose a style

1. For a new figure or a full redraw with no style specified, show the [four examples](assets/styles.png) and **ask one single-choice question**. Use the host's interactive question tool, such as `request_user_input_async`, with the [question and options](references/styles.md). If the tool is unavailable or cannot show all four, list them together in chat. Accept a number, description, or reference layout. Ask once per batch unless the user wants separate choices.
2. Check the source material and trace the data flow while waiting. Start layout after the user submits a choice. A preselection, timeout, or empty answer does not select the default. Use **01 Open layout** when the user explicitly asks for the default, delegates the choice, or asks to proceed directly.
3. Honor a style or layout already supplied for this task. Preserve the original style for local edits. Skip the question for consultations, gallery searches, and changes to the skill. A one-time choice leaves the saved default unchanged. Produce multiple versions only for an explicit comparison.

| Style | Key | What the reader follows |
|---|---|---|
| [01 Open layout](assets/style-paper.svg) · Default | `paper` | One example across inputs, intermediate states and results. Use images, trajectories, features or symbols. |
| [02 Layered architecture](assets/style-layers.svg) | `layers` | Aligned tensors, ports, scales and operations with dimensions at the relevant edges. |
| [03 Workflow panels](assets/style-panels.svg) | `panels` | Stages, participants or responsibilities. Give each panel a short heading and a visible result. |
| [04 Monochrome line art](assets/style-mono.svg) | `mono` | Paths distinguished by outline, fill, symbols and direct labels for grayscale printing. |

For style 01, use white space, fine arrows and labels next to the objects. Use black and gray for shared paths. Brick red and deep blue can distinguish two actual branches. Set English in Times New Roman or Liberation Serif and Chinese in Noto Serif CJK SC. See [style guidance](references/styles.md) for the other layouts.

For new drawings, pass the confirmed choice to [`figure_styles.Figure`](references/authoring.md) as `style`. Preserve any requested colors or fonts. A screenshot supplied as evidence may serve a different purpose from a layout reference. Keep style numbers, schematic IDs and palette IDs separate.

## Establish the mechanism

1. Inspect the supplied originals, including sketches, PNGs and JPEGs. Use [the input reader](references/authoring.md) to extract only the paragraphs and pages you need. For a PDF, reconcile text, figures, captions and equations. Record its version, pages, section or figure number. Check Word figures, comments and equations in a rendered page. Resolve relative links from the document directory.
2. Follow each arrowhead to its destination. Distinguish joins from crossings. If sources disagree, check versions, coordinates and context. Follow the user's explicit scientific corrections and identify any departures from the source. Ask about unresolved ambiguities that affect the conclusion. State minor assumptions in the caption.
3. In working notes, summarize the mechanism in one sentence. List each critical connection as **producer → data or action → recipient**, including stage and condition. Trace forward computation, supervision and parameter updates separately. Distinguish observations from predictions, decisions from actions, and actions from responses. Mark inputs unavailable at inference. Recompute shapes, probabilities, thresholds and example outputs. Preserve unaffected elements during revision.

## Plan the drawing

- For published examples, search the [paper index](references/paper-figures.md) or [browse by style](assets/papers.html). The public package contains [32 CC BY 4.0 figures with credits](references/open-figures.md). Other entries link to the source. Check that an optional local copy exists before opening it. Inspect one or two relevant examples. Consult the original caption and text to establish the science. For reuse, preserve authors, version, source and license, describe changes and check any third-party material separately.
- For layout, choose the hardest relationship from the [schematic index](references/gallery.md). The [20 original schematics](assets/gallery.html) and [their metadata](references/gallery.json) illustrate connectivity. Join parallel streams at the actual operation. Give time and iteration separate axes. Route feedback to the state it changes, and mark training-only edges.
- Show an intermediate result that explains the outcome, such as rejected boxes, tokens at matching positions, a trajectory before and after an action, aligned features or a tool response. Reuse object IDs, axes and time indices across panels. Label illustrative data as schematic. Put equations beside their operations with the necessary conditions and indices.
- Keep colors consistent across panels. Consult the [palette guide](references/palette.md), [swatches](assets/palette.svg), [HEX values](assets/palette.csv) and [grayscale and color vision proofs](assets/palette-proof.svg) as needed. Reinforce color with labels, shapes or line patterns.
- For a crowded figure, an overly decorative look, or a submission requirement, consult the [revision guide](references/drawing-guide.md). Replace vague module names with visible transformations and trace connectors to their endpoints. At reduced size, check whether the entry point, flow and result are clear within three seconds. Return to full size to verify labels.

## Draw, review and deliver

- Use the [SVG tools and worked example](references/authoring.md) or a compatible vector editor. Reuse groups from the [primitive library](assets/primitives.svg) where useful. Keep text editable, groups named and edges independent. Move arrowheads with their endpoints. Embed individual photos or frames as separate objects. Keep the diagram itself in vectors.
- Test the easiest path to misread first. Export with [`publish.py`](scripts/publish.py) or equivalent tools. Unless specified otherwise, proof at 180 mm wide and render a 3,200 px long edge. Inspect the publication, editable and reduced grayscale renders. Zoom in on equations, arrowheads, overlaps, cropping and image quality. Verify each critical path against the user's inputs, fix problems and render again.
- Deliver one directory per figure with `figure.editable.svg`, `figure.svg` and `figure.png` by default. The publication SVG should preserve vectors, use the correct `viewBox` and embed assets without local paths. Include a short mechanism caption, traceable sources, assumptions and limits of verification. Distinguish simulations, estimates and hand annotations from measured results.
