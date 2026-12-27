# Project guide: wickham.ggplot2

`wickham.ggplot2` is a learnr2 tutorial package with 21 tutorials, one
per numbered chapter of *ggplot2: Elegant Graphics for Data Analysis*
(3rd edition, in progress online) by Hadley Wickham, Danielle Navarro,
and Thomas Lin Pedersen, covering aesthetic mappings and geoms (Part I),
individual and collective geoms, statistical summaries, maps (**sf**,
**ozmaps**), networks (**tidygraph**, **ggraph**), annotations
(**ggrepel**, **gghighlight**, **ggforce**, **ggtext**), and multi-plot
compositions (**patchwork**) (Part II), position, color, and
non-positional scales (Part III), the layered grammar of graphics,
guides, coordinate systems, faceting, and themes (Part IV), and
programming with tidy evaluation, **ggplot2** internals, **ggproto**
extensions, and **grid** grobs (Part V).

## Read first: making-tutorials

The rules for every tutorial live in
**[learnr2-tutorials/making-tutorials](https://github.com/learnr2-tutorials/making-tutorials)**
(locally:
[`../making-tutorials/`](https://learnr2-tutorials.github.io/making-tutorials/)):
its
[guide](https://github.com/learnr2-tutorials/making-tutorials/blob/main/guide.md)
and [style
rules](https://github.com/learnr2-tutorials/making-tutorials/blob/main/style.md).
Read them first. They are the default wherever this file is silent.

This file is the package’s `PROJECT-GUIDE.md`, which the guide requires
of every collection (§1, *The project guide*). It says only what is
specific to this package: its source, what the guide leaves to the
project, and the departures. `CLAUDE.md` only imports it. Both are
build-ignored.

## The source

**[*ggplot2: Elegant Graphics for Data
Analysis*](https://ggplot2-book.org/)** (3rd edition, in progress
online) by Hadley Wickham, Danielle Navarro, and Thomas Lin Pedersen,
built from its Quarto source repository,
[hadley/ggplot2-book](https://github.com/hadley/ggplot2-book).

**License: None stated** (“There is no license; just the publisher has
given me permission to publish online”; see
[hadley/ggplot2-book#163](https://github.com/hadley/ggplot2-book/issues/163)).

**The guide’s *restate* rules apply** (§7, *The source’s license*):

- Restate every chapter’s points in our own words, draw our own plots in
  R rather than copying figures, and write original R code rather than
  copying code from the book.
- Include no license acknowledgment paragraph in `## Summary`. The
  Introduction’s first sentence names and links the exact chapter and
  `[*ggplot2: Elegant Graphics for Data Analysis*](https://ggplot2-book.org/)`,
  and the Summary repeats that paragraph in the past tense.
- Check every tutorial against its chapter `.qmd` source with
  `python3 tools/overlap.py <tutorial.qmd> <chapter.qmd>`, which must
  report `0 copied run(s) of 8+ words`.

Each numbered chapter’s tutorial (the unnumbered part-landing overview
`mastery.qmd`, “The Grammar,” informs Chapter 13):

| \# | Directory | Chapter | Source file |
|----|----|----|----|
| 1 | `introduction` | [Chapter 1: Introduction](https://ggplot2-book.org/introduction.html) | `introduction.qmd` |
| 2 | `first-steps` | [Chapter 2: First steps](https://ggplot2-book.org/getting-started.html) | `getting-started.qmd` |
| 3 | `individual-geoms` | [Chapter 3: Individual geoms](https://ggplot2-book.org/individual-geoms.html) | `individual-geoms.qmd` |
| 4 | `collective-geoms` | [Chapter 4: Collective geoms](https://ggplot2-book.org/collective-geoms.html) | `collective-geoms.qmd` |
| 5 | `statistical-summaries` | [Chapter 5: Statistical summaries](https://ggplot2-book.org/statistical-summaries.html) | `statistical-summaries.qmd` |
| 6 | `maps` | [Chapter 6: Maps](https://ggplot2-book.org/maps.html) | `maps.qmd` |
| 7 | `networks` | [Chapter 7: Networks](https://ggplot2-book.org/networks.html) | `networks.qmd` |
| 8 | `annotations` | [Chapter 8: Annotations](https://ggplot2-book.org/annotations.html) | `annotations.qmd` |
| 9 | `arranging-plots` | [Chapter 9: Arranging plots](https://ggplot2-book.org/arranging-plots.html) | `arranging-plots.qmd` |
| 10 | `position-scales-and-axes` | [Chapter 10: Position scales and axes](https://ggplot2-book.org/scales-position.html) | `scales-position.qmd` |
| 11 | `colour-scales-and-legends` | [Chapter 11: Colour scales and legends](https://ggplot2-book.org/scales-colour.html) | `scales-colour.qmd` |
| 12 | `other-aesthetics` | [Chapter 12: Other aesthetics](https://ggplot2-book.org/scales-other.html) | `scales-other.qmd` |
| 13 | `plot-layer-by-layer` | [Chapter 13: Build a plot layer by layer](https://ggplot2-book.org/layers.html) | `layers.qmd` (with `mastery.qmd`) |
| 14 | `scales-and-guides` | [Chapter 14: Scales and guides](https://ggplot2-book.org/scales-guides.html) | `scales-guides.qmd` |
| 15 | `coordinate-systems` | [Chapter 15: Coordinate systems](https://ggplot2-book.org/coord.html) | `coord.qmd` |
| 16 | `faceting` | [Chapter 16: Faceting](https://ggplot2-book.org/facet.html) | `facet.qmd` |
| 17 | `themes` | [Chapter 17: Themes](https://ggplot2-book.org/themes.html) | `themes.qmd` |
| 18 | `programming-with-ggplot2` | [Chapter 18: Programming with ggplot2](https://ggplot2-book.org/programming.html) | `programming.qmd` |
| 19 | `internals-of-ggplot2` | [Chapter 19: Internals of ggplot2](https://ggplot2-book.org/internals.html) | `internals.qmd` |
| 20 | `extending-ggplot2` | [Chapter 20: Extending ggplot2](https://ggplot2-book.org/extensions.html) | `extensions.qmd` |
| 21 | `a-case-study` | [Chapter 21: A case study](https://ggplot2-book.org/ext-springs.html) | `ext-springs.qmd` |

## What this package sets

- **Package name:** `wickham.ggplot2` takes lead author Hadley Wickham’s
  surname and `ggplot2` from *ggplot2: Elegant Graphics for Data
  Analysis*, since the package cannot take the name of CRAN **ggplot2**.
- **Reference tutorial:** `inst/tutorials/first-steps/`. Copy its
  patterns.
- **Students arrive** having completed an introductory tidyverse
  workflow (such as `wickham.r4ds`), so they know **dplyr**, **tidyr**,
  **ggplot2** basics, VS Code, Git/GitHub, and Quarto. Leave out
  RStudio-specific references, since students work in VS Code.
- **Modern ggplot2 (\>= 3.5.0) and tidyverse syntax.** Use the native
  pipe `|>`, `linewidth` (not `size`) for lines and borders,
  `after_stat()` (never `..var..`),
  [`scales::oob_squish`](https://scales.r-lib.org/reference/oob.html) /
  [`scales::oob_censor`](https://scales.r-lib.org/reference/oob.html),
  `scale_color_colorblind()`, and
  [`tidyr::pivot_longer()`](https://tidyr.tidyverse.org/reference/pivot_longer.html)
  (never
  [`tidyr::gather_()`](https://tidyr.tidyverse.org/reference/deprecated-se.html)
  or `aes_()`).
- **Voice questions:** Every tutorial includes one sentence in
  `## Introduction` telling students to open the tutorial in Chrome or
  Edge, and includes 3 to 4 voice questions
  (`allow_audio = TRUE, allow_text = FALSE, max_seconds = 45, show_text = FALSE`)
  after finished plots, summary tables, or recent knowledge drops.
- **Help-page exercises:** Each of the first two tutorials
  (`introduction` and `first-steps`) has one help-page exercise
  ([`?ggplot2::msleep`](https://ggplot2.tidyverse.org/reference/msleep.html),
  [`?ggplot2::mpg`](https://ggplot2.tidyverse.org/reference/mpg.html));
  Chapters 3 to 21 have none.
- **Data:** Most tutorials use rich datasets bundled with CRAN packages:
  [`ggplot2::mpg`](https://ggplot2.tidyverse.org/reference/mpg.html),
  [`ggplot2::diamonds`](https://ggplot2.tidyverse.org/reference/diamonds.html),
  [`ggplot2::economics`](https://ggplot2.tidyverse.org/reference/economics.html),
  [`ggplot2::economics_long`](https://ggplot2.tidyverse.org/reference/economics.html),
  [`ggplot2::txhousing`](https://ggplot2.tidyverse.org/reference/txhousing.html),
  [`ggplot2::midwest`](https://ggplot2.tidyverse.org/reference/midwest.html),
  [`ggplot2::msleep`](https://ggplot2.tidyverse.org/reference/msleep.html),
  [`ggplot2::faithfuld`](https://ggplot2.tidyverse.org/reference/faithfuld.html),
  [`ggplot2::presidential`](https://ggplot2.tidyverse.org/reference/presidential.html),
  [`ggplot2::seals`](https://ggplot2.tidyverse.org/reference/seals.html),
  [`ggplot2::luv_colours`](https://ggplot2.tidyverse.org/reference/luv_colours.html),
  [`nlme::Oxboys`](https://rdrr.io/pkg/nlme/man/Oxboys.html),
  [`babynames::babynames`](https://rdrr.io/pkg/babynames/man/babynames.html),
  [`ozmaps::ozmap_states`](https://rdrr.io/pkg/ozmaps/man/ozmap_states.html),
  [`ozmaps::abs_ced`](https://rdrr.io/pkg/ozmaps/man/abs-data.html),
  [`ggraph::highschool`](https://ggraph.data-imaginist.com/reference/highschool.html),
  [`datasets::airquality`](https://rdrr.io/r/datasets/airquality.html),
  [`datasets::LakeHuron`](https://rdrr.io/r/datasets/LakeHuron.html),
  and
  [`palmerpenguins::penguins`](https://allisonhorst.github.io/palmerpenguins/reference/penguins.html).
  Chapter 12 (`other-aesthetics`) ships `data/planets.csv` (`8` Solar
  System planets with equatorial radius and orbital distance from NASA’s
  Planetary Fact Sheet), documented in `data/README.txt`. Every tutorial
  renders in under 15 seconds with no `cache: true` and no network
  calls.
- **Embracing braces in prose.** In Quarto prose, write `{{{ var }}}` to
  display `{{ var }}` inside inline code so Quarto’s shortcode parser
  does not strip a brace; fenced code blocks and `{r}` chunks keep plain
  `{{ var }}` (`programming-with-ggplot2`).

## Departures from the guide and style rules

- **Datasets brought into conceptual, toy-data, and extension chapters**
  (guide §7, *Its data*): Chapter 1 (`introduction`) introduces the
  grammar of graphics with no dataset of its own, Chapter 3
  (`individual-geoms`) uses only a three-row toy frame, and Chapters 18
  to 21 (`programming-with-ggplot2`, `internals-of-ggplot2`,
  `extending-ggplot2`, `a-case-study`) demonstrate plot functions,
  `ggplot_build()`, `ggproto`, and `grid` springs on brief examples.
  Their tutorials pair the chapter’s concepts with built-in **ggplot2**
  and **palmerpenguins** datasets (`msleep`, `txhousing`, `seals`,
  `mpg`, `diamonds`, `penguins`) so every topic follows a real
  analytical discovery path and ends on a finished plot.
- **Vector-only spatial workflow in `maps`** (guide §7, *Its data*):
  Chapter 6 ends with a 3.9 MB GeoTIFF satellite file read via
  **stars**. To keep package size small and avoid heavy raster driver
  dependencies while covering vector polygons, simple features,
  coordinate reference systems, interior holes, and island multipolygon
  casting in full, `maps` analyzes
  `ggplot2::map_data("county", "michigan")` joined to
  [`ggplot2::midwest`](https://ggplot2.tidyverse.org/reference/midwest.html)
  alongside
  [`ozmaps::ozmap_states`](https://rdrr.io/pkg/ozmaps/man/ozmap_states.html)
  and [`ozmaps::abs_ced`](https://rdrr.io/pkg/ozmaps/man/abs-data.html)
  with
  [`sf::st_simplify()`](https://r-spatial.github.io/sf/reference/geos_unary.html)
  (in place of **rmapshaper**), teaching GeoTIFF raster layers in a
  knowledge drop.
- **Alternative themes and custom color palettes where the chapter
  teaches them** (style rules §6, *Style*): Chapter 7 (`networks`) uses
  `theme_void()` for node-edge topologies and dendrograms whose layout
  axes carry no data units; Chapter 11 (`colour-scales-and-legends`)
  compares **viridisLite**, **scico**, **RColorBrewer**, **colorspace**,
  and **ggthemes** palettes because color scales are the chapter’s
  subject; and Chapters 17 and 20 (`themes`, `extending-ggplot2`)
  explore alternative complete themes (`theme_bw()`, `theme_light()`,
  **ggthemes**, and custom `%+replace%` themes) alongside
  `theme_minimal()`.
- **Named reusable objects in `arranging-plots`,
  `programming-with-ggplot2`, `internals-of-ggplot2`,
  `extending-ggplot2`, and `a-case-study`** (style rules §4, *One pipe
  expression over intermediate variables*): Multi-panel **patchwork**
  assemblies (`p1`, `p2`), reusable layer/plot functions,
  `ggplot_build()` / `gtable` inspections, and `ggproto` / `grid` class
  definitions (`StatChull`, `GeomBarbell`, `StatSpring`, `GeomSpring`)
  inherently require named objects that are reused across expressions.
