"""Check a corpus's transcripts against every rule of the rule book that can be tested mechanically.

Usage: python validate_rules.py <corpus folder> [--list]

Prints, per rule, how many different words (and occurrences) break it, with examples.
--list prints every word. Changes nothing.
Places a person kept as written are read from <corpus parent>/_work/<corpus>/spelling_conflicts_kept.json.
"""
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
    sys.exit(__doc__)
CORPUS = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
DATA = BOOK / "data"
WORK = CORPUS.parent / "_work" / CORPUS.name
rows = [json.loads(l) for l in open(CORPUS / "metadata.jsonl", encoding="utf-8")]
cnt = Counter(w for r in rows for w in r["text"].split())
text = "\n".join(r["text"] for r in rows)
lex = json.load(open(DATA / "spelling_lexicon.json", encoding="utf-8"))
if CORPUS.name != "Tungon_Speech":   # another corpus: only the lexicon entries marked "general" apply
    _general = {r["as_transcribed"] for r in csv.DictReader(
        open(BOOK / "lexicon" / "tungon_speech_spelling_lexicon.csv", encoding="utf-8")) if r["reuse"] == "general"}
    lex = {k: v for k, v in lex.items() if k in _general}
rulings = json.load(open(DATA / "spelling_rulings.json", encoding="utf-8"))
_cp = WORK / "spelling_rulings_corpus.json"           # this corpus's own R70 splits
rulings = {**(json.load(open(_cp, encoding="utf-8")) if _cp.exists() else {}), **rulings}
DISTINCT = json.load(open(DATA / "spelling_distinct_words.json", encoding="utf-8"))   # words of their own (R72-R74)
LOAN_OK = {"lazu", "pestibel", "aiskrim", "kolej", "ettin", "sikstin", "kriket", "bol", "iskutar", "saikil",
           "elekson", "atendens", "selebresvn", "hospitel", "epvl",
           "ahaj", "judah", "boaj", "perej", "hejekiah", "ujjiah"}       # loanwords and names (§5.4)
SPLIT_PARTICLES = set("nv v a la lo gv bv do to ka ma re pa ro du nyi ku ke so no go gu dunv".split())

_kp = WORK / "spelling_conflicts_kept.json"     # places the person kept as written (conflicts page)
KEPT = json.load(open(_kp, encoding="utf-8")) if _kp.exists() else {}
UNKEPT = {w for r in rows for w in r["text"].split() if w not in KEPT.get(r["audio_id"], [])}

problems = defaultdict(set)


def flag(rule, w):
    problems[rule].add(w)


for w in cnt:
    if w in DISTINCT:
        continue
    native = w not in LOAN_OK
    # §4.1 letters
    if native and re.search(r"c(?!h)|[fqxz]", w):
        flag("§4.1 letter not used in native words (bare c, f, q, x, z)", w)
    # §2.2 endings
    if re.search(r"(ch|j|y|ny|h)$", w) and native:
        flag("§2.2 word ends in ch / j / y / ny / h", w)
    # §4.3 hyphen
    if w.count("-") > 1:
        flag("§4.3 more than one hyphen", w)
    if w.startswith("-") or w.endswith("-"):
        flag("§4.3 begins or ends with a hyphen", w)
    # no vowel at all
    if not re.search(r"[aeiouvw]", w):
        flag("no vowel (hesitation sound, not a word)", w)
    # §6.1 normalization table (forms that must not remain)
    if w in {"vh", "vla", "helo", "aalle", "tani", "bongv", "tavk", "kunyibokar", "ataranya", "ataranyabv",
             "vdwgv", "vdwlo", "vdwgvlo", "lvgabv", "bunugv", "hugulo", "gvrila", "ngogv", "nonyi", "um", "adw"} \
            or w.startswith("nonu"):
        flag("§6.1 form from the normalization table", w)
    # name + nyi joined (R35, R56)
    if w in {"jisunyi", "kristonyi", "merinyi", "martwngnyi", "netajinyi", "talinyi", "abutanyinyi"}:
        flag("R35/R56 name joined to nyi", w)
    # the maintainer's rulings
    if w in {"am", "na", "nyimv", "takw-yaji", "takwyaji", "achialvbv", "lw", "si-doonyi", "doonyi-polo"}:
        flag("R61-R72 maintainer's ruling not applied", w)
    if w in rulings:
        flag("R61-R72 maintainer's ruling not applied", w)
    if w in lex and lex[w] != w and w not in SPLIT_PARTICLES and w in UNKEPT:   # a split-off particle keeps its form
        flag("lexicon decision not applied", w)

# §4.3 a hyphenated compound must not also be written apart or as one word
for w in [w for w in cnt if w.count("-") == 1]:
    a, b = w.split("-")
    if re.search(rf"(?<![a-z-]){a} {b}(?![a-z-])", text):
        flag("§4.3 hyphenated compound also written apart", f"{a} {b}")
    if a + b in cnt and a + b not in DISTINCT:
        flag("§4.3 hyphenated compound also written as one word", a + b)

for m in re.finditer(r"(?<![a-z-])bv bv(?![a-z-])", text):
    flag("R71 'bv bv' should be bvbv", "bv bv")

# the particle rules (R49, R70): what the rule scripts would still change
out = subprocess.run([sys.executable, str(HERE / "particle_rule_r70.py"), str(CORPUS)], capture_output=True, text=True,
                     encoding="utf-8").stdout
r70 = re.findall(r"(\w+)->", out)
for w in r70:
    flag("R70 particle after a 2+-syllable word still joined", w)
review = re.search(r"for the person \(more than one cut likely\): (.*)", out)
for w in (review.group(1).split(", ") if review and review.group(1).strip() else []):
    flag("R70 particle joined, needs a person (more than one cut)", w)

total_types = set().union(*problems.values()) if problems else set()
print(f"{CORPUS.name}: {len(cnt):,} different words, {sum(cnt.values()):,} running words\n")
for rule in sorted(problems):
    ws = sorted(problems[rule], key=lambda x: -cnt.get(x, 1))
    occ = sum(cnt.get(x, 1) for x in ws)
    shown = ws if "--list" in sys.argv else ws[:12]
    print(f"{rule}: {len(ws)} words ({occ} times)\n    {', '.join(shown)}{' …' if len(ws) > len(shown) else ''}")
print(f"\nTOTAL: {len(total_types)} different words break at least one rule")
