"""For a book whose text may not be copied, list every run of N or more words
that a tutorial .qmd shares with the chapter's .qmd or .txt source.

Usage: python3 tools/overlap.py <tutorial.qmd> <chapter.qmd> [N, default 8]

Code chunks, YAML headers, HTML comments, and LaTeX index macros are ignored.
A run inside quotation marks is reported as QUOTED, which is fine for a short
attributed quotation; any other run is COPIED and must be restated in our own
words.
"""
import re
import sys

qmd_path = sys.argv[1]
src_paths = sys.argv[2:-1] if len(sys.argv) > 3 and sys.argv[-1].isdigit() else sys.argv[2:]
n = int(sys.argv[-1]) if len(sys.argv) > 3 and sys.argv[-1].isdigit() else 8

LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"}


def strip_non_prose(text):
    text = re.sub(r"^---\n.*?\n---\s*", "", text, count=1, flags=re.S | re.M)
    text = re.sub(r"^(`{3,}).*?^\1\s*$", "", text, flags=re.S | re.M)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\\index[a-z]*\{[^}]*\}", "", text)
    return text


def words(text):
    for a, b in LIGATURES.items():
        text = text.replace(a, b)
    text = re.sub(r"-\s*\n\s*", "", text)
    text = text.lower().replace("’", "'")
    return re.findall(r"[a-z0-9']+", text)


grams = set()
for sp in src_paths:
    src_raw = open(sp, encoding="utf-8", errors="replace").read()
    book = words(strip_non_prose(src_raw))
    for i in range(max(0, len(book) - n + 1)):
        grams.add(tuple(book[i:i + n]))

body = strip_non_prose(open(qmd_path, encoding="utf-8").read())

hits = 0
for para in re.split(r"\n\s*\n", body):
    w = words(para)
    i = 0
    while i <= len(w) - n:
        if tuple(w[i:i + n]) in grams:
            j = i + n
            while j < len(w) and tuple(w[j - n + 1:j + 1]) in grams:
                j += 1
            run = " ".join(w[i:j])
            quoted = bool(re.search(r"[\"“][^\"”]*" + re.escape(w[i]) + r"[^\"”]*[\"”]",
                                    para.lower()))
            print(("QUOTED  " if quoted else "COPIED  ") + run)
            hits += 0 if quoted else 1
            i = j
        else:
            i += 1

print(f"\n{hits} copied run(s) of {n}+ words")
sys.exit(1 if hits else 0)
