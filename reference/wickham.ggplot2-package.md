# Tutorials for ggplot2: Elegant Graphics for Data Analysis

The wickham.ggplot2 package provides 21 interactive tutorials covering
the layered grammar of graphics, geoms, statistical summaries, spatial
maps, networks, annotations, multi-plot compositions, scales and guides,
coordinate systems, faceting, themes, tidy-evaluation plot functions,
and ggproto and grid extensions.

## Details

A collection of interactive tutorials, one per chapter, accompanying
*ggplot2: Elegant Graphics for Data Analysis* (3rd edition) by Hadley
Wickham, Danielle Navarro, and Thomas Lin Pedersen. Tutorials are built
with the learnr2 package: Quarto documents rendered to static web pages.
Students do the work in their own `analysis.qmd`, using AI, and submit
evidence of each step.

## Tutorials

- **Introduction** (introduction): Chapter 1 — components of the layered
  grammar of graphics, R graphics systems, and iterative layering from
  raw observations to model summaries

- **First Steps** (first-steps): Chapter 2 — data, aesthetic mappings,
  setting versus mapping, faceting, smoothers, distributions, and
  macroeconomic path plots

- **Individual Geoms** (individual-geoms): Chapter 3 — point, line,
  path, area, bar, rectangle, tile, raster, and text building blocks

- **Collective Geoms** (collective-geoms): Chapter 4 — the group
  aesthetic, longitudinal spaghetti plots, per-layer grouping,
  discrete-axis overrides, and multi-variable interactions

- **Statistical Summaries** (statistical-summaries): Chapter 5 —
  uncertainty intervals, population-weighted summaries, fine-grained
  histogram binning, overplotting with 2D hex bins, and contour surfaces

- **Maps** (maps): Chapter 6 — polygon vertex maps versus simple
  features, layered Australian electoral maps, coordinate reference
  systems, projections, and multipolygon island casting

- **Networks** (networks): Chapter 7 — tidygraph node and edge tables,
  centrality algorithms, ggraph stress layouts, edge clipping, network
  faceting, and circular dendrograms

- **Annotations** (annotations): Chapter 8 — plot titles and ggtext
  markdown, selective text and ggrepel labels, curve callouts,
  background presidential era shading, and cross-facet reference
  baselines

- **Arranging Plots** (arranging-plots): Chapter 9 — patchwork
  side-by-side and stacked operators, shared legends, subplot tags,
  custom text grid designs, and inset zoom panels

- **Position Scales and Axes** (position-scales-and-axes): Chapter 10 —
  numeric limits versus coordinate zooming, axis expansion, formatted
  breaks, log transformations, date axes, dodged discrete labels, and
  binned position scales

- **Colour Scales and Legends** (colour-scales-and-legends): Chapter 11
  — HCL perceptual color spaces, viridis and scico continuous palettes,
  missing-value styling, colorblind-safe discrete scales, binned color
  steps, and legend placement

- **Other Aesthetics** (other-aesthetics): Chapter 12 — area versus
  radius size scaling, binned size guides, solid and hollow shapes,
  linewidth versus size, linetypes, named manual scales, and identity
  scales

- **Build a Plot Layer by Layer** (plot-layer-by-layer): Chapter 13 —
  explicit layer components, global versus layer data and mappings,
  pairing geoms with stats, computed variables with after_stat(), and
  position adjustments

- **Scales and Guides** (scales-and-guides): Chapter 14 — scale naming,
  out-of-bounds censoring versus squishing, guide customization, legend
  merging and splitting, override.aes, key glyphs, and ggnewscale

- **Coordinate Systems** (coordinate-systems): Chapter 15 — Cartesian
  zooming, conditional regression under coord_flip(), fixed aspect
  ratios, non-linear segment munching, log back-transformation with
  coord_trans(), polar charts, and map projections

- **Faceting** (faceting): Chapter 16 — facet_wrap() versus
  facet_grid(), fixed versus free scales, proportional panel space,
  ungrouped background context layers, and discretizing continuous
  variables

- **Themes** (themes): Chapter 17 — complete themes, plot, axis, legend,
  panel, and strip element functions, title alignment, aspect ratios,
  and vector versus raster export

- **Programming with ggplot2** (programming-with-ggplot2): Chapter 18 —
  saved layer objects, component wrapper functions with ..., conditional
  list bundles, tidy-evaluation embracing, and functional iteration

- **Internals of ggplot2** (internals-of-ggplot2): Chapter 19 — lazy
  plot specification, inspecting ggplot_build() data stages,
  ggplot_gtable() layout grobs, and stateless ggproto classes and
  inheritance

- **Extending ggplot2** (extending-ggplot2): Chapter 20 — complete theme
  constructors, custom Stat subclasses, setup_params() shared
  parameters, custom Geom defaults and setup_data(), and multi-grob
  composite geoms

- **A Case Study** (a-case-study): Chapter 21 — sinusoidal spring
  geometry, StatSpring, physical-unit grid grobs with makeContent(),
  GeomSpring, custom tension scales, and custom legend key glyphs

## Running Tutorials

To run a tutorial, use:
`learnr2::run_tutorial(name = "first-steps", package = "wickham.ggplot2")`

## See also

Useful links:

- <https://learnr2-tutorials.github.io/wickham.ggplot2/>

- <https://github.com/learnr2-tutorials/wickham.ggplot2>

- Report bugs at
  <https://github.com/learnr2-tutorials/wickham.ggplot2/issues>

## Author

**Maintainer**: David Kane <dave.kane@gmail.com>
([ORCID](https://orcid.org/0000-0002-6660-3934)) \[copyright holder\]

Authors:

- David Kane <dave.kane@gmail.com>
  ([ORCID](https://orcid.org/0000-0002-6660-3934)) \[copyright holder\]
