"""R70 (maintainer, 18 Oct 2026): a particle after a word of two or more syllables is written apart.

Usage: python particle_rule_r70.py <corpus folder>            dry run: list every change
       python particle_rule_r70.py <corpus folder> --write    add the changes to the rulings
                                                              (then run normalize_spelling.py again)
On Tungon_Speech the changes go to data/spelling_rulings.json; on any other corpus to that corpus's
_work/<corpus>/spelling_rulings_corpus.json, and only the lexicon entries marked "general" are used.

Particles: -nv, -bv, -lo, -la, -to, and the single -v.
-ngto is split as -ng + to after any word (svngto -> svng to): -ng stays with the word, as a
variant of a long-vowel ending (§2.3).

Kept whole:
- R42 words and the closed-class words of Appendix A (alakv, okv, hokv, sokv, ngokv, …)
- the fixed endings -toku -laju -kula -laila -rido -ndo -ndu -jito
- ngonyi / ngunyi
- a one-syllable word + particle (mimpa, dvpa, chindo, vngla)
- a word that ends in one of the person's longer words (…tvla, …mvla): R51 decides those
- for -v: a word whose last two letters are themselves a particle (pv, bv, gv, kv, nv, ngv), so the
  v is not a separate particle (mabvkv, lwkpvpv)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
    sys.exit(__doc__)
CORPUS = Path(sys.argv[1])
DATA = Path(__file__).resolve().parent.parent / "data"
WORK = CORPUS.parent / "_work" / CORPUS.name
rows = [json.loads(l) for l in open(CORPUS / "metadata.jsonl", encoding="utf-8")]
cnt = Counter(w for r in rows for w in r["text"].split())
for r in rows:
    if r.get("text_punct"):
        cnt.update(re.findall(r"[a-z]+(?:-[a-z]+)*", r["text_punct"]))

R42 = set("hvla hvkv hvka vdw sinv nvdw kanw gvngv gvnga gvnam alvbv atugv arwnglo nyibv lakv sikunv "
          "minsunam mvngpunam vvsinam  hvbolo hvnam hogv nyia nyika nyilo nyingv naama soka sika "
          "sima sire kano kanam akoka aama aadu anw anyia asia aminv lookv hala yanam gvso gvlaak lodvbv "
          "nyipamv paadunv ngonyia nonyia".split())
APPENDIX_A = set("lo gv gvlo nyi bv hv vm am nv v lokv lookv kv bvlo tvlo vlo vdw vdwv vdwa gwdw wdw ka lvga "
                 "nam do du dun rin ro roku ku puku pvku pv pa pato pvn la tvla tola re riku ma madu mado mabv "
                 "maabv to kv bvkv yo ram kuram ju laju laka hai ri nvi ai tho ha ham yu ya ke na da a ah "
                 "ngo no bww mw nw ngunu ngulu ngun ngul nunu nulu bulu bunu ngunyi nunyi ninyia bunyi ngom "
                 "ngam nga nom ngvm ngokv nokv noogv ninyigv hugu hvyv hvye hwdw akw kvbi mwnww mwlww mwlw "
                 "mvnww gwdww mvygu alakv naakum ngv so si ho gu go mvnwng mwnwng hokv olo tolo bolo boolo "
                 "golo hvjak hvkv hoka hogu hvgu hvmi hookv nyepak sokv hvv nvngv okv hvbv gvla jeka rijeka "
                 "hvka ola jebv gvbv gola nyila nvpvla kam "
                 "bw kvvbi rije nvpv".split())  # Appendix A updated to the finished transcriptions, 2026-12-29
KEEP = R42 | APPENDIX_A | {"ngonyi", "ngunyi", "achialv"}
FIXED = ("toku", "laju", "kula", "laila", "rido", "ndo", "ndu", "jito")
LONGER = ("tvla", "mvla", "sula", "jado", "kaato", "nyido", "jeka", "bardo", "taro", "kumla", "gula",
          "doola", "mado", "yado", "rito", "bolo", "tolo", "golo")
TWO_LETTER = ("pv", "bv", "gv", "kv", "nv", "ngv")
syl = lambda s: len(re.findall(r"[aeiou]+|v+|w+", s))


lex = json.load(open(DATA / "spelling_lexicon.json", encoding="utf-8"))
SOURCE = CORPUS.name == "Tungon_Speech"         # the corpus the lexicon was made on
if not SOURCE:   # another corpus: only the lexicon entries marked "general" (never anv -> aanv, R73)
    import csv
    _general = {r["as_transcribed"] for r in csv.DictReader(open(
        DATA.parent / "lexicon" / "tungon_speech_spelling_lexicon.csv", encoding="utf-8")) if r["reuse"] == "general"}
    lex = {k: v for k, v in lex.items() if k in _general}
# forms the person produced deliberately (their lexicon outputs) stay as they are
PRODUCED = {t for v in lex.values() for t in v.split()}
V_BEFORE = "aeiouwmnkrp"          # v is split only after a vowel or m n k r p (ng ends in g, see below)
REVIEW_START = ("ogu", "ngo", "nga")   # likely more than one cut (ogulo, ngoagamv): the person decides
REVIEW = {"kuriumkulo", "achialavbv", "hindwagambv", "ogolo"}


# hyphenated compounds the person wrote, found by their letters (sidonyi -> si-donyi)
HYPH = {t.replace("-", ""): t for t in cnt if "-" in t}


def std(stem):
    """The stem takes the person's own spelling: lexicon first, then their hyphenated compounds."""
    return lex.get(stem) or HYPH.get(stem) or stem


_sv = DATA / "standard_vocabulary.json"
STANDARD = json.load(open(_sv, encoding="utf-8")) if _sv.exists() else {}


def r70(w):
    c = _r70(w)
    if c and (w in REVIEW or w.startswith(REVIEW_START)):
        return "REVIEW"                                    # only real candidates go to the person
    # on another corpus, only after a stem that is a standard word: a word nobody knows is usually a
    # mishearing, and is left joined, as heard, until a person corrects it (19 Oct 2026)
    if c and not SOURCE and c.split()[0] not in STANDARD:
        return None
    return c


def _r70(w):
    if "-" in w or w in KEEP or w.endswith(FIXED):
        return None
    if w in lex and lex[w] != w:
        return None                                        # the person already decided this word
    if w.endswith("ngto"):
        # -ng is a long-vowel variant, so svng / vng / mwng are ONE syllable and stay with -to
        # (svngto, vngto, mwngto); after two or more syllables -to is written apart: lvkwng to
        stem = w[:-2]
        return f"{std(stem)} to" if syl(stem) >= 2 else None
    if w in PRODUCED:
        return None
    if any(w.endswith(L) and len(w) - len(L) >= 2 for L in LONGER):
        return None                                        # R51 decides where to cut
    for p in ("nv", "bv", "lo", "la", "to"):
        stem = w[:-len(p)]
        if w.endswith(p) and syl(stem) >= 2 and stem not in KEEP:
            return f"{std(stem)} {p}"
    if w.endswith("v") and not w.endswith(TWO_LETTER) and not w.endswith(("vv", "wv")):
        stem = w[:-1]
        ok_end = stem[-1] in V_BEFORE or stem.endswith("ng")
        if ok_end and not stem.endswith(("mm", "nn", "kk")) and syl(stem) >= 2 and stem not in KEEP:
            return f"{std(stem)} v"
    return None


_all = {w: c for w in sorted(cnt) if (c := r70(w))}
review = sorted(w for w, c in _all.items() if c == "REVIEW")
changes = {w: c for w, c in _all.items() if c != "REVIEW"}
print("for the person (more than one cut likely):", ", ".join(review))
by = Counter()
for w, c in changes.items():
    by["-ngto" if w.endswith("ngto") else "-" + c.split()[-1]] += 1
print(f"R70 would change {len(changes)} words ({sum(cnt[w] for w in changes)} occurrences): {dict(by)}")
for end in sorted(by):
    ex = [f"{w}->{c}" for w, c in changes.items()
          if ("-ngto" if w.endswith("ngto") else "-" + c.split()[-1]) == end]
    print(f"  {end}: " + ", ".join(ex))

if "--write" in sys.argv:
    # on Tungon_Speech the splits are maintainer's rulings for every corpus; on another corpus they are
    # that corpus's own (its transcripts may join words in ways no other corpus does)
    p = DATA / "spelling_rulings.json" if SOURCE else WORK / "spelling_rulings_corpus.json"
    WORK.mkdir(parents=True, exist_ok=True)
    rul = json.load(open(p, encoding="utf-8")) if p.exists() else {}
    added = {w: c for w, c in changes.items() if w not in rul}
    rul.update(added)
    json.dump(dict(sorted(rul.items())), open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"written: {len(added)} rulings added ({len(rul)} in total)")
    WORK.mkdir(parents=True, exist_ok=True)
    json.dump([{"w": w, "suggest": "", "why": "R70: particle after a 2+-syllable word, but more than one cut is likely"}
               for w in review], open(WORK / "r70_review.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
