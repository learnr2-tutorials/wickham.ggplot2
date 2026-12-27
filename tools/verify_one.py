"""Fast, comprehensive verifier for a single tutorial in wickham.ggplot2 (< 4s):
1. 0 copied runs of 8+ words against its chapter source(s) via tools/overlap.py
2. Package-level rules (ordering, filename_prefix, book link, restate rule,
   voice questions, Chrome/Edge note, no cache: true, no fig-width/fig-height,
   help-page rule, screenshot allow_image, exercise count 25..35, fig-alt on plot chunks,
   no leftover render artifacts in inst/tutorials/<slug>/)
3. learnr2::check_tutorial() with zero errors and zero warnings
4. Live execution of every {r} chunk in a clean R session (with working directory
   set to inst/tutorials/<slug>/ and graphics sent to a null PDF device) to prove
   every line of R code and every plot runs with zero errors!

Usage:
  python3 /workspaces/wickham.ggplot2/tools/verify_one.py <slug> <chapter_qmd> [extra_qmd ...]
"""
import os
import re
import subprocess
import sys
import tempfile

slug = sys.argv[1]
src_qmds = sys.argv[2:]

tut_dir = f"/workspaces/wickham.ggplot2/inst/tutorials/{slug}"
qmd_path = f"{tut_dir}/{slug}.qmd"

if not os.path.isfile(qmd_path):
    sys.exit(f"ERROR: Missing {qmd_path}")

# 1. Overlap check
cmd_overlap = ["python3", "/workspaces/wickham.ggplot2/tools/overlap.py", qmd_path, *src_qmds]
res = subprocess.run(cmd_overlap, capture_output=True, text=True)
if res.returncode != 0:
    print(res.stdout, res.stderr)
    sys.exit("ERROR: overlap.py failed (copied 8+-word run detected)")

text = open(qmd_path, encoding="utf-8").read()
lines = text.splitlines()

# 2. Structural & package-test checks
m_ord = re.search(r"^\s+ordering:\s*(\d+)\s*$", text, re.M)
if not m_ord:
    sys.exit("ERROR: Missing learnr2: ordering: <N>")
chapter = int(m_ord.group(1))

if f'filename_prefix = "{slug}"' not in text:
    sys.exit(f'ERROR: Missing filename_prefix = "{slug}"')
if "https://ggplot2-book.org/" not in text:
    sys.exit("ERROR: Missing link to https://ggplot2-book.org/")
if "Many sentences in this tutorial" in text:
    sys.exit("ERROR: Found 'Many sentences in this tutorial' (restate license forbids it)")
if "allow_audio = TRUE" not in text:
    sys.exit("ERROR: Missing voice questions (allow_audio = TRUE)")
if "Chrome or Edge" not in text:
    sys.exit("ERROR: Missing 'Chrome or Edge' note in Introduction")
if re.search(r"cache:\s*true|analysis_cache", text):
    sys.exit("ERROR: Caching found (tutorials must render fast without cache: true)")
if re.search(r"^#\|\s*fig-(width|height):", text, re.M):
    sys.exit("ERROR: Hidden #| fig-width or #| fig-height found")

in_fence = False
for idx_ln, ln in enumerate(lines, 1):
    if ln.startswith("```"):
        in_fence = not in_fence
        continue
    if not in_fence and re.search(r"`r\s+[^`]+`", ln):
        sys.exit(f"ERROR: Inline knitr `r ...` expression at line {idx_ln}: {ln}")

help_hits = sum(1 for l in lines if re.search(r"run `\?[A-Za-z]", l))
expected_help = 1 if chapter <= 2 else 0
if help_hits != expected_help:
    sys.exit(f"ERROR: Expected {expected_help} help-page prompt(s), found {help_hits}")

ex_count = sum(1 for l in lines if re.match(r"^### Exercise \d+\s*$", l))
if not (25 <= ex_count <= 35):
    sys.exit(f"ERROR: Exercise count {ex_count} outside [25, 35]")

q_calls = re.findall(r"learnr2::question\(\n.*?\n\)\n", text, re.S)
for qc in q_calls:
    if "screenshot" in qc and "allow_image = TRUE" not in qc:
        sys.exit(f"ERROR: Screenshot question missing allow_image = TRUE:\n{qc}")

chunks = re.findall(r"```\{r\}\n(.*?)```", text, re.S)
plot_fns = re.compile(r"\b(ggplot|ggraph|ggprint|grid\.draw|plot_layout|wrap_plots|piechart|pcp)\s*\(")
r_chunks_code = []
for idx, ch in enumerate(chunks, 1):
    ch_lines = ch.splitlines()
    opts = {}
    body_lines = []
    for cl in ch_lines:
        m_opt = re.match(r"^#\|\s*([A-Za-z0-9_-]+):\s*(.*)$", cl)
        if m_opt:
            opts[m_opt.group(1)] = m_opt.group(2).strip()
        else:
            body_lines.append(cl)
    body = "\n".join(body_lines)
    if opts.get("echo") == "true" and plot_fns.search(body):
        if re.search(r"\b(ggplot_build|ggplot_gtable|class\(|summary\(|names\(|length\(|tibble\()", body) and not re.search(r"\b(grid\.draw|ggprint)\(", body) and re.search(r"\b(tibble|select|arrange|slice|print)\(.*\)\s*$", body.strip(), re.S):
            pass
        elif "fig-alt" not in opts:
            sys.exit(f"ERROR: Plot chunk {opts.get('label', idx)} missing #| fig-alt:")
    if opts.get("eval", "true").lower() != "false":
        lbl = opts.get("label", f"chunk-{idx}")
        r_chunks_code.append((lbl, body))

for entry in os.listdir(tut_dir):
    if entry.endswith(".html") or entry.endswith("_files") or entry in ("_extensions", ".quarto"):
        sys.exit(f"ERROR: Leftover render artifact {entry} inside {tut_dir}")

# 3 & 4. learnr2::check_tutorial + live evaluation of every {r} chunk
with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False, encoding="utf-8") as tf:
    r_script_path = tf.name
    tf.write(f'probs <- learnr2::check_tutorial("{tut_dir}", error = FALSE)\n')
    tf.write('if (nrow(probs) > 0) { print(probs); stop("check_tutorial reported problems") }\n')
    tf.write(f'setwd("{tut_dir}")\n')
    tf.write('pdf_out <- tempfile(fileext = ".pdf"); grDevices::pdf(pdf_out); on.exit({ grDevices::dev.off(); unlink(pdf_out) }, add = TRUE)\n')
    for lbl, body in r_chunks_code:
        tf.write(f'\n# --- {lbl} ---\n')
        tf.write(f'tryCatch({{\n  .res <- withVisible({{\n{body}\n  }})\n  if (.res$visible && inherits(.res$value, c("ggplot", "patchwork", "ggraph"))) print(.res$value)\n}}, error = function(e) stop("Chunk {lbl} failed: ", conditionMessage(e), call. = FALSE))\n')
    tf.write(f'cat(sprintf("OK: %s (%d exercises, %d chunks verified, 0 overlap)\\n", "{slug}", {ex_count}, {len(r_chunks_code)}))\n')

try:
    res_r = subprocess.run(["Rscript", r_script_path], capture_output=True, text=True)
finally:
    os.unlink(r_script_path)

print(res_r.stdout, end="")
if res_r.returncode != 0:
    print(res_r.stderr, file=sys.stderr)
    sys.exit("ERROR: R check/execution failed")
