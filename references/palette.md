# Color for method figures

Decide which roles the reader must distinguish. One palette and neutral lines often suffice for a forward pass. Add color for a meaningful distinction such as measured versus predicted, supervision versus inference, or success versus retry. **The 100 palettes are alternatives. Pick only the ones your figure needs.**

[Swatch sheet](../assets/palette.svg) · [HEX values and pairings](../assets/palette.csv) · [Grayscale and color vision proofs](../assets/palette-proof.svg) · [Per-palette checks](palette-checks.csv)

## A starting point for white paper at 180 mm

| ID | Example role | Primary | Fill | Stroke | Accent | Text |
|---|---|---|---|---|---|---|
| P056 | Forward pass | #234C83 | #DCEAFF | #3E608E | #003F86 | #182737 |
| P045 | Prediction | #E9A347 | #FFECD6 | #986416 | #754900 | #182737 |
| P036 | History | #138678 | #D7F2ED | #237469 | #00564C | #182737 |

- **Forward pass and output.** Point a solid P056 arrow to a P045 prediction. The ochre primary has only 2.14∶1 contrast against white. Give its diamond a #754900 outline. If history affects the prediction, add a P036 dot. Label all three marks.
- **Observation and prediction.** Mark measured positions with P036 dots and predicted positions with P045 diamonds. Use a column heading or a time axis for history so a dot has one meaning.
- **Training and inference.** Use solid P087 arrows for forward computation and dashed P028 arrows for supervision. Identify training-only paths. For parameter updates, name the parameters receiving the update.
- **Retry on failure.** A solid P094 arrow can show the normal route. Use a dark P005 return arrow for a retry. Write the trigger beside the loop.

Use `fill` for light backgrounds, `stroke` for borders, `accent` for key arrows or outlines and `text` on white or pale fills. Reserve the primary color for supporting marks. Recheck photos, masks, patterns, translucent layers and dark backgrounds in context. Give labels an opaque background when necessary. Check type, strokes and arrows at the final width and inspect a grayscale proof. The [Nature artwork instructions](https://www.nature.com/nature/for-authors/final-submission) also discuss final size and differences between RGB and printed CMYK.

In the table, `use` suggests a role, `with_id` suggests a partner and `example` pairs shapes or lines. Preserve established color meanings across panels. Start from the user's or paper's mapping and adjust contrast. For continuous weights, depth or attention, use an ordered scale with a stated range. Palette IDs have no quantitative meaning. See [Rougier et al., Rule 6](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1003833) and [Crameri et al.](https://www.nature.com/articles/s41467-020-19160-7).

## Coverage and evaluation

1. **sRGB grid.** For each 8-bit channel compute `floor(value × bins / 256)`. The red and green intervals are 0–51, 52–102, 103–153, 154–204 and 205–255. Blue uses 0–63, 64–127, 128–191 and 192–255. With zero-based bin indices, calculate `1 + r + 5g + 25b`, pad to three digits and prefix P. The table has 100 different cells and 100 different primary colors.
2. **Nearby colors.** Fix the three starting colors in their cells. In each remaining cell sample seven equally spaced points per channel from 4% to 96% of the interval, giving 343 candidates. Start at the center, prioritize cells with close neighbors, consider simulations, lightness and chroma, then refine the integer RGB values inside the cell. This deterministic grid covers the gamut without implying uniform perceptual distances.
3. **Derived colors.** Use [Ottosson's Oklab transform](https://bottosson.github.io/posts/oklab/) to obtain lightness L, chroma C and hue. Keep hue fixed. For the fill use `L′ = 0.91 + 0.055L` and `C′ = min(0.042, 0.31C)`. For the stroke use `0.408 + 0.18L` and `min(0.110, 0.82C)`. For the accent use `0.300 + 0.19L` and `min(0.17, 1.36C)`. Reduce chroma at fixed hue and lightness to fit sRGB, then quantize to eight bits. Text uses #182737 throughout.
4. **Five viewing conditions.** Compare original sRGB, relative-luminance grayscale and the Protan, Deutan and Tritan simulations from [Machado et al.](https://doi.org/10.1109/TVCG.2009.113) at the maximum tabulated severity of 1.0. Apply the [precomputed matrices](https://rdrr.io/rforge/colorspace/src/R/cvd.R) in [linear RGB](https://colorspace.r-forge.r-project.org/reference/simulate_cvd.html). Clip each channel to 0–1 and re-encode to eight bits before measuring. Simulation helps screen candidates. Actual perception varies by reader, display and paper.
5. **Distances and pairings.** Check all 4,950 primary pairs under each condition, along with fills, strokes and accents. Distances are Euclidean distances in Oklab multiplied by 100. Flag distances below 5. Suggested pairs require a minimum primary distance of 12 across the five conditions, then account for roles, strokes and fills. Both cutoffs are heuristics for this collection. Among the 100 suggestions, the minimum primary distance was 17.997 and the minimum fill distance was only 0.904. Retain direct labels and non-color cues. See [W3C guidance on color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).

| Condition | Closest primaries | Minimum distance | Pairs below 5 |
|---|---|---:|---:|
| Original | P020 and P025 | 7.873 | 0 |
| Grayscale | P024 and P098 | 0.302 | 709 |
| Protan | P022 and P025 | 0.530 | 120 |
| Deutan | P020 and P023 | 0.776 | 127 |
| Tritan | P072 and P096 | 1.940 | 96 |

## Contrast and proofing

Use the [W3C relative luminance and contrast calculation](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). After decoding sRGB to linear values, `Y = 0.2126R + 0.7152G + 0.0722B`. Contrast is `(lighter Y + 0.05) / (darker Y + 0.05)`. Screen unrounded ratios against 4.5∶1 for normal text and [3∶1 for essential graphical details](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). These are digital screening benchmarks. Follow the venue's submission instructions.

| Foreground and adjacent background | Minimum across 100 originals | Minimum across all five conditions |
|---|---:|---:|
| Text on its own fill | 12.06∶1 | 11.47∶1 |
| Text on white | 15.17∶1 | 14.73∶1 |
| Stroke on its own fill | 3.79∶1 | 3.60∶1 |
| Stroke on white | 4.20∶1 | 3.90∶1 |
| Accent on its own fill | 5.76∶1 | 5.47∶1 |
| Accent on white | 6.38∶1 | 5.91∶1 |

Forty original primaries fall below 3∶1 against white. Across every stroke and fill combination, the minimum under all five conditions is 3.03∶1. Prefer an accent for thin lines crossing regions. Inspect the rendered figure for fine lines lightened by antialiasing.

In [the check table](palette-checks.csv), `min5_…` is a within-palette minimum contrast and `pair_…_min5` is the minimum distance to the suggested partner. Each condition's `…_primary` gives the simulated primary, `…_nearest` and `…_distance` identify the nearest primary and distance, and `…_pair` gives the primary distance to the suggested partner. Check the swatch and simulation sheets at 180 mm and 150 or 300 dpi. Copy the exact HEX values from the table.
