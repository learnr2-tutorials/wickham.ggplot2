
<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# ggplot2: Elegant Graphics for Data Analysis Tutorials

<!-- badges: start -->

[![R build
status](https://github.com/learnr2-tutorials/wickham.ggplot2/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/wickham.ggplot2/actions)
<!-- badges: end -->

Package website: <https://learnr2-tutorials.github.io/wickham.ggplot2/>

## About this package

**wickham.ggplot2** is a collection of 21 interactive tutorials, one per
chapter, accompanying [*ggplot2: Elegant Graphics for Data
Analysis*](https://ggplot2-book.org/) (3rd edition) by Hadley Wickham,
Danielle Navarro, and Thomas Lin Pedersen. Students work through
aesthetic mappings, individual and collective geoms, statistical
summaries, spatial maps (**sf**, **ozmaps**), network graphs
(**tidygraph**, **ggraph**), annotations (**ggrepel**, **gghighlight**,
**ggforce**, **ggtext**), multi-plot compositions (**patchwork**),
position and color scales, the layered grammar of graphics, coordinate
systems, faceting, themes, tidy-evaluation plot functions, and
**ggproto** and **grid** extensions in R, using AI to build an analysis
in their own Quarto document and explaining their findings out loud.
Built with **[learnr2](https://cran.r-project.org/package=learnr2)**
from CRAN.

## Installation

``` r
pak::pkg_install("learnr2-tutorials/wickham.ggplot2", dependencies = TRUE)
```

## Suggested paths

[*ggplot2: Elegant Graphics for Data
Analysis*](https://ggplot2-book.org/) is organized into five parts that
progress from practical plotting recipes to the formal grammar and
package extension development. Depending on course goals, instructors
can assign the full sequence in order or one of three focused paths:

- **Practical data visualization (11 tutorials):** Tutorials 1 and 2
  (*Introduction*, *First Steps*) for core concepts, Tutorials 3 through
  5 and 8 through 9 (*Individual Geoms*, *Collective Geoms*,
  *Statistical Summaries*, *Annotations*, *Arranging Plots*) for
  everyday visualization layers and multi-panel layouts, Tutorials 10
  and 11 (*Position Scales and Axes*, *Colour Scales and Legends*) for
  readable axes and accessible color palettes, and Tutorials 16 and 17
  (*Faceting*, *Themes*) for small multiples and publication polish.
- **Mastering the layered grammar (17 tutorials):** Tutorials 1 through
  17 in book order, adding spatial vector mapping (Tutorial 6, *Maps*),
  network topology and dendrograms (Tutorial 7, *Networks*), size,
  shape, linewidth, and identity aesthetics (Tutorial 12, *Other
  Aesthetics*), and the formal grammar chapters on layer mechanics,
  out-of-bounds scale handling, and coordinate transformations
  (Tutorials 13 through 15).
- **Reusable visualization functions and extensions (6 tutorials):**
  Tutorials 2 and 13 (*First Steps*, *Build a Plot Layer by Layer*) for
  grammar foundations, followed by Tutorials 18 through 21 (*Programming
  with ggplot2*, *Internals of ggplot2*, *Extending ggplot2*, *A Case
  Study*), where Tutorial 21 depends directly on the `ggplot_build()`,
  `ggproto`, and `grid` concepts introduced in Tutorials 19 and 20.

Every tutorial stands on standard CRAN packages installed with
`dependencies = TRUE`; no external API keys are required.

## Tutorials

``` r
learnr2::run_tutorial(name = "first-steps",
                      package = "wickham.ggplot2")
```

- *Introduction* (“introduction”). [Chapter
  1](https://ggplot2-book.org/introduction.html).
- *First Steps* (“first-steps”). [Chapter
  2](https://ggplot2-book.org/getting-started.html).
- *Individual Geoms* (“individual-geoms”). [Chapter
  3](https://ggplot2-book.org/individual-geoms.html).
- *Collective Geoms* (“collective-geoms”). [Chapter
  4](https://ggplot2-book.org/collective-geoms.html).
- *Statistical Summaries* (“statistical-summaries”). [Chapter
  5](https://ggplot2-book.org/statistical-summaries.html).
- *Maps* (“maps”). [Chapter 6](https://ggplot2-book.org/maps.html).
- *Networks* (“networks”). [Chapter
  7](https://ggplot2-book.org/networks.html).
- *Annotations* (“annotations”). [Chapter
  8](https://ggplot2-book.org/annotations.html).
- *Arranging Plots* (“arranging-plots”). [Chapter
  9](https://ggplot2-book.org/arranging-plots.html).
- *Position Scales and Axes* (“position-scales-and-axes”). [Chapter
  10](https://ggplot2-book.org/scales-position.html).
- *Colour Scales and Legends* (“colour-scales-and-legends”). [Chapter
  11](https://ggplot2-book.org/scales-colour.html).
- *Other Aesthetics* (“other-aesthetics”). [Chapter
  12](https://ggplot2-book.org/scales-other.html).
- *Build a Plot Layer by Layer* (“plot-layer-by-layer”). [Chapter
  13](https://ggplot2-book.org/layers.html).
- *Scales and Guides* (“scales-and-guides”). [Chapter
  14](https://ggplot2-book.org/scales-guides.html).
- *Coordinate Systems* (“coordinate-systems”). [Chapter
  15](https://ggplot2-book.org/coord.html).
- *Faceting* (“faceting”). [Chapter
  16](https://ggplot2-book.org/facet.html).
- *Themes* (“themes”). [Chapter
  17](https://ggplot2-book.org/themes.html).
- *Programming with ggplot2* (“programming-with-ggplot2”). [Chapter
  18](https://ggplot2-book.org/programming.html).
- *Internals of ggplot2* (“internals-of-ggplot2”). [Chapter
  19](https://ggplot2-book.org/internals.html).
- *Extending ggplot2* (“extending-ggplot2”). [Chapter
  20](https://ggplot2-book.org/extensions.html).
- *A Case Study* (“a-case-study”). [Chapter
  21](https://ggplot2-book.org/ext-springs.html).
