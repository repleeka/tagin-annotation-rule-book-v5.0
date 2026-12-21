"""Spelling normalization of a Tagin speech corpus following The Tagin Annotation Rule Book
(ed. 5.x): ch. 4 (MRST letters), ch. 5.4 (loanwords), ch. 6.1 (normalization table), ch. 7.2
(particles written apart), §4.3 (hyphenated compounds), the nyi/nyii position tests R45-R48 (§11.1),
the annotator's lexicon and the maintainer's rulings R61-R76 (edition 5.2).

Usage: python normalize_spelling.py <corpus folder>                    normalize in place
       NORM_OUT=<file> python normalize_spelling.py <corpus folder>    dry run: write the result there

The corpus folder holds metadata.jsonl (one JSON row per clip, with "text" and "text_original").
Only `text` (and `text_punct`, if present) is rewritten; `text_original` is left untouched.
Punctuation is dropped from `text`.

Reads (the rule book's data/ folder):
  spelling_rulings.json   word rulings, applied to every row
  spelling_phrases.json   phrase rulings (bv bv -> bvbv, compounds), applied to every row
  spelling_lexicon.json   the annotator's decisions. On a corpus other than the one they were made
                          on (Tungon_Speech), only the entries the lexicon CSV marks "general" are used
Writes, in <corpus parent>/_work/<corpus name>/ (the corpus folder itself only gets metadata.jsonl):
  metadata.before_normalization.jsonl  the input, kept on the first run; every run starts from it
  normalization_changes.csv            every change, with the rule applied
  normalization_review.csv             cases the book says a person decides
Options (environment): NORM_NO_AUTO=1 skips the automatic proposals in the corpus's work folder;
NORM_FULL_LEXICON=1 uses every lexicon entry.
"""
import csv
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)
CORPUS = Path(sys.argv[1])
BOOK = Path(__file__).resolve().parent.parent          # the rule book folder
DATA = BOOK / "data"
LEXICON_SOURCE = "Tungon_Speech"                         # the corpus the lexicon was made on
WORK = CORPUS.parent / "_work" / CORPUS.name             # working files of this corpus
META = CORPUS / "metadata.jsonl"
BACKUP = WORK / "metadata.before_normalization.jsonl"
PUNCT = set(',.;:!?"\'')

# ---- whole-token replacements: token -> (replacement tokens, rule) ----------
TOKEN_MAP = {
    # §6.1 normalization table
    "vh": ("v", "§6.1 vh→v"),
    "vla": ("hvla", "§6.1 vla→hvla (R14)"),
    "helo": ("heloo", "§6.1 helo→heloo"),
    "aalle": ("alle", "§6.1 aalle→alle"),
    "tani": ("tanyi", "§6.1 tani→tanyi"),
    "bongv": ("boongv", "§6.1 bongv→boongv"),
    "atubongv": ("atu boongv", "R36 atu boongv"),
    "nonu": ("nunu", "R33 nonu→nunu"),
    "nonua": ("nunua", "R33 nonu→nunu"),
    "nonugv": ("nunu gv", "R33 + §7.2"),
    "nonyi": ("nunyi", "R34 nonyi→nunyi"),
    "um": ("vm", "§6.1/R17 um inside a phrase→vm"),
    "adw": ("vdw", "§6.1/R16 plural adw→vdw"),
    "tavk": ("tawk", "§6.1 tavk→tawk"),
    "ataranya": ("atar-anya", "§6.1"),
    "ataranyabv": ("atar-anya bv", "§6.1"),
    "kunyibokar": ("kunyi-bokar", "§6.1 paired compound"),
    # §7.2 / R41 particles written apart
    "lvgabv": ("lvga bv", "R41 lvga bv"),
    "holvgabv": ("ho lvga bv", "R41 lvga bv"),
    "holvga": ("ho lvga", "§5.2 split joined phrase"),
    "vkvlvgabv": ("hvkv lvga bv", "§5.2 restore h + R41 lvga bv"),
    "hvkvlvgabv": ("hvkv lvga bv", "R41 lvga bv"),
    "vkvlvgavbolo": ("hvkv lvga bv hvbolo", "§5.2 restore h + split joined phrase"),
    "vbvridanam": ("hvbv rida nam", "§5.2 restore h + split joined phrase"),
    "mookugv": ("mooku gv", "§7.2 particle written apart"),
    "talinyi": ("talin nyi", "R35 name + nyi"),
    "tarlinnyi": ("tarlin nyi", "R35 name + nyi"),
    "bunugv": ("bunu gv", "R41"),
    "hugulo": ("hugu lo", "R41"),
    "gvrila": ("gvri la", "R41"),
    "ngogv": ("ngo gv", "R41"),
    "vdwgv": ("vdw gv", "§6.1 plural marker its own token"),
    "vdwgvlo": ("vdw gvlo", "§6.1 plural marker its own token"),
    "mwnwngnga": ("mwnwng nga", "§7.2"),
    "naamlo": ("naam lo", "§7.2"),
    # R35 a name and nyi are two tokens
    "jisunyi": ("jisu nyi", "R35 name + nyi"),
    "kristonyi": ("kristo nyi", "R35 name + nyi"),
    "merinyi": ("meri nyi", "R35 name + nyi"),
    "martwngnyi": ("martwng nyi", "R35 name + nyi"),
    "netajinyi": ("netaji nyi", "R35 name + nyi"),
    "abutanyinyi": ("abu-tanyi nyi", "R35 name + nyi; §4.3 abu-tanyi"),
    "abutaninyi": ("abu-tanyi nyi", "R35 + tani→tanyi; §4.3 abu-tanyi"),
    # §4.3 compounds written joined
    "sidonyi": ("si-donyi", "§4.3 compound"),
    "abutanyi": ("abu-tanyi", "§4.3 compound"),
    "atutopo": ("atu-topo", "§4.3 compound"),
    "nyikumvku": ("nyiku-mvku", "§4.3 compound"),
    "kuriumkulu": ("kurium-kulu", "§4.3 compound (as written elsewhere)"),
    "doonyipolo": ("doonyi-polo", "§4.3 fixed name donyi-polo"),
    # §4.1 bare c is not a native letter: c → ch (§5.1)
    "aciakavbv": ("achiakavbv", "§4.1 c→ch"),
    "acinduab": ("achinduab", "§4.1 c→ch"),
    "aokapcinn": ("aokapchinn", "§4.1 c→ch"),
    "bicum": ("bichum", "§4.1 c→ch"),
    "biyicu": ("biyichu", "§4.1 c→ch"),
    "canyijima": ("chanyijima", "§4.1 c→ch"),
    "cenvyapwnyi": ("chenvyapwnyi", "§4.1 c→ch"),
    "chacar": ("chachar", "§4.1 c→ch"),
    "chincido": ("chinchido", "§4.1 c→ch"),
    "cijwkdo": ("chijwkdo", "§4.1 c→ch"),
    "cirup": ("chirup", "§4.1 c→ch"),
    "cito": ("chito", "§4.1 c→ch"),
    "cukripv": ("chukripv", "§4.1 c→ch"),
    "gocin": ("gochin", "§4.1 c→ch"),
    "yacok": ("yachok", "§4.1 c→ch"),
    "yacoknyi": ("yachoknyi", "§4.1 c→ch"),
    # §5.4 loanwords: English f → p
    "faib": ("paib", "§5.4 loanword f→p"),
}

# ---- two-word compounds written apart → one hyphenated token (§4.3) --------
BIGRAMS = {
    ("si", "donyi"): "si-donyi",
    ("abu", "tanyi"): "abu-tanyi",
    ("atu", "topo"): "atu-topo",
    ("svching", "panv"): "svching-panv",
    ("poolu", "alu"): "poolu-alu",
    ("donyi", "polo"): "donyi-polo",
    ("doonyu", "polo"): "doonyu-polo",
    ("kurium", "kulu"): "kurium-kulu",
    ("atu", "ayu"): "atu-ayu",
    ("risum", "ribum"): "risum-ribum",
    ("atar", "anya"): "atar-anya",
}

# ---- per-utterance decisions made from context -----------------------------
# Mooya "vdwlo" = "when" → hwdwlo (R40), in every utterance.
NYI_KEEP = {("TGN1318", 0)}            # (audio_id, nth nyi) left as the marker

# nyi (object marker) vs nyii (person, people) decided by meaning where the
# position tests do not settle it (§11.1 test 7). Key: (audio_id, nth token
# that is nyi or nyii after step 1), value: the form.
NYI_MEANING = {
    ("TGN0137", 0): "nyii",   # si-donyi rijobv nyii  'people celebrating si-donyi'
    ("TGN0387", 0): "nyii",   # nyii naambv darcha  'people floor the house'
    ("TGN0388", 1): "nyii",
    ("TGN0747", 0): "nyii",   # nyii gaam  'human language'
    ("TGN0748", 0): "nyii",
    ("TGN0994", 0): "nyii",
    ("TGN0802", 0): "nyii",   # nyii bv ritola  'became a person'
    ("TGN0846", 0): "nyii",   # nyii am  person + object marker
    ("TGN0985", 0): "nyii",   # nyii gunyi  'two people'
    ("TGN1025", 1): "nyii",   # nyii alamanv  'a bad person'
    ("TGN1026", 0): "nyii",   # nga nyii v
    ("TGN1036", 0): "nyii",   # nampam nyii am
    ("TGN1037", 0): "nyii",
    ("TGN1242", 0): "nyii",   # nyii mwnwngngv  'all people'
    ("TGN1338", 0): "nyii",   # israel nyii vdwa  'the people of Israel'
    ("TGN1418", 0): "nyii",
    ("TGN0987", 0): "nyi",    # repeats TGN0986 'atendens nyi anam am'
}
# Joined nyi + particle where nyi is 'person' (parallel utterances show it).
UTT_TOKEN = {
    ("TGN0138", "nyiv"): "nyii v",
    ("TGN0388", "nyiv"): "nyii v",
    ("TGN1027", "nyiv"): "nyii v",
    ("TGN0434", "nyigvdw"): "nyii gvdw",
    ("TGN0848", "nyigv"): "nyii gv",
}

# ---- nyi / nyii position tests (§11.1, R45-R48) -----------------------------
PRON = set("ngo no bww mw nw bw ngunu ngulu ngun ngul nunu nulu bulu bunu "
           "ngunyi nunyi ninyi ninyia bunyi ngam ngom nga nam nom bunua nunua "
           "ngonu ngonua hvye hvyv".split())
KIN = set("abu anv achi anyi atv nyilo nying atu apa ayu nyiga nyimv yaapa "
          "nyijar anga abu-apa abuapa nikam heu ai abu-tanyi".split())
QUANT = set("mvnwng mwnwng mwnww mwlww mvnww vdw vdwa vdwv hvdw hvdwa hvdwv hvdwgv "
            "gwdw gvdw kvbi kvvbi aku ako angv achialv".split())
NOUN_FOLLOW = set("v hv gv nga vm go gunv ngv akin anyi mego dvdv".split())
DET_BEFORE = set("ho so si hvkv hoka kvvbi".split())
POSS = set("gv ngoogv ninyigv soogv nokv noogv ngokv".split())


def names_from_original(rows):
    """Words capitalised mid-sentence in text_original are names (R18)."""
    names = set()
    for r in rows:
        toks = re.findall(r"[A-Za-z-]+|[,.;:!?\"]", r["text_original"])
        for i, t in enumerate(toks):
            if i and toks[i - 1] not in PUNCT and t[0].isupper():
                names.add(t.lower())
    return names - {"gv", "nam", "ham", "akin", "ju", "anyung", "iki"}


def nyi_reading(prev, nxt, clause_start, names):
    """Return (form, rule). prev/nxt are None at a clause/utterance edge.
    The end-of-sentence clause of R47 is not used: an ASR segment boundary
    is not a sentence boundary (e.g. 'ho alu nyi' = the chant word 'alunyi')."""
    person = PRON | KIN | names
    if prev and (prev in person or any(p in person for p in prev.split("-"))):
        return "nyi", None
    if clause_start:
        return "nyii", "R45 nyi at clause start→nyii"
    if nxt in QUANT:
        return "nyii", "R46 nyi before plural/quantifier→nyii"
    if nxt in NOUN_FOLLOW:
        return "nyii", "R47 nyi before particle/determiner/number→nyii"
    if prev in DET_BEFORE:
        return "nyii", "§11.1 test 5 nyi after ho/so/si/hvkv→nyii"
    if prev and (prev.endswith("nv") or prev in POSS):
        return "nyii", "R48 nyi after -nv/possessive→nyii"
    return "nyi", None


import os

def _load(name, folder=DATA):
    p = folder / name
    return json.load(open(p, encoding="utf-8")) if p.exists() else {}

LEXICON = _load("spelling_lexicon.json")
# NORM_GENERAL_ONLY=1 (another corpus): only the entries the rule book marks "general"; the ones that
# fix one Tungon recording, or that meet a word of its own (R73), are left to a person
if (CORPUS.name != LEXICON_SOURCE or os.environ.get("NORM_GENERAL_ONLY")) and not os.environ.get("NORM_FULL_LEXICON"):
    _book = BOOK / "lexicon" / "tungon_speech_spelling_lexicon.csv"
    _general = {r["as_transcribed"] for r in csv.DictReader(open(_book, encoding="utf-8")) if r["reuse"] == "general"}
    LEXICON = {k: v for k, v in LEXICON.items() if k in _general}
# Automatic proposals (auto_annotate.py), minus the ones a person rejected.
# NORM_NO_AUTO=1 skips them; auto_annotate.py uses that to learn from the person's work only.
MOOYA = _load("mooya_mookwng_list.json")      # R77: the maintainer's Mooya -> Mookwng word list
STANDARD = _load("standard_vocabulary.json")  # every reviewed word of Tungon_Speech
_PARTICLES = sorted("v bv ka go gu lo la nv to do gv ma re ro du nyi pa".split(), key=len, reverse=True)


def split_particle(x):
    """huguv -> hugu v: a particle written apart where the rest is a standard word and the whole is not"""
    if x in STANDARD:
        return x
    for p in _PARTICLES:
        stem = x[:-len(p)]
        # a stem of 3+ letters seen 3+ times (not ho + gu from hogu, nor the rare hvja + ka); a stem
        # with a ruling takes its ruled form (hvmiv -> hvmii v, after the ruling hvmi -> hvmii)
        if not x.endswith(p) or len(stem) < 3:
            continue
        ruled = RULINGS.get(stem, stem)
        if STANDARD.get(stem, 0) >= 3 or (ruled != stem and STANDARD.get(ruled, 0) >= 3):
            return f"{ruled} {p}"
    return x

# Tungon_Speech was reviewed word by word before the list came (19 Oct 2026): the list is not applied
# there until the maintainer confirms its changes (NORM_MOOYA=1 shows them in a dry run)
if CORPUS.name == LEXICON_SOURCE and not os.environ.get("NORM_MOOYA"):
    MOOYA = {}
_rejects = set(_load("spelling_auto_rejects.json", WORK))
AUTO = {} if os.environ.get("NORM_NO_AUTO") else {
    k: v["s"] for k, v in _load("spelling_lexicon_auto.json", WORK).items() if k not in _rejects}


SPLIT_PARTICLES = set("nv v a la lo gv bv do to ka ma re pa ro du nyi ku ke so no go gu dunv".split())


def apply_lexicon(toks, on_change=None):
    """Person's lexicon once; then the automatic proposals once. A word that an
    automatic split produces (e.g. 'aring' from 'aringbv') still gets the
    person's spelling for it."""
    out = []
    for t in toks:
        rep = LEXICON.get(t)
        if rep and rep != t:
            if on_change:
                on_change(t, rep)
            out += rep.split()
        else:
            out.append(t)
    final = []
    for t in out:
        rep = AUTO.get(t)
        if rep and rep != t:
            # the person's spellings apply to the content parts, never to a split-off particle
            # (their standalone nv -> nw must not turn the relative -nv into nw)
            parts = [x if x in SPLIT_PARTICLES else LEXICON.get(x, x) for x in rep.split()]
            rep = " ".join(parts)
            if on_change:
                on_change(t, rep + "  (automatic)")
            final += rep.split()
        else:
            final.append(t)
    return final


def lexicon_punct(s):
    """Apply the lexicon to a hand-punctuated text, keeping its marks."""
    parts = re.split(r"([a-z]+(?:-[a-z]+)*)", s)
    return "".join(" ".join(apply_lexicon([p])) if i % 2 else p for i, p in enumerate(parts))


# ---- the maintainer's rulings (rule book 5.2, Q1-Q8, 18 Oct 2026): applied to EVERY row,
# hand-corrected ones too, and to text_punct, after all other steps --------------------------
import re as _re
_VOW = _re.compile(r"([aeiouvw])*")   # each vowel letter is a vowel (gv-in = 2); aa = one long vowel


# word-level rulings of the maintainer (spelling_rulings.json), e.g. akinv -> akin v
_rp = DATA / "spelling_rulings.json"
RULINGS = json.load(open(_rp, encoding="utf-8")) if _rp.exists() else {}
# this corpus's own rulings (R70 splits and corrections on a corpus other than Tungon_Speech), and the
# Mooya -> Mookwng list (R77: the Mookwng spelling is the standard for every corpus);
# the maintainer's rulings win over both
_cp = WORK / "spelling_rulings_corpus.json"
_mp = DATA / "spelling_mooya_mookwng.json"
RULINGS = {**(json.load(open(_cp, encoding="utf-8")) if _cp.exists() else {}),
           **(json.load(open(_mp, encoding="utf-8")) if _mp.exists() else {}), **RULINGS}


# §4.1 / R60: no bare c in a Tagin word: c -> ch (loanwords and names keep their spelling, §5.4)
LOAN_C = set()


def standardize_token(t):
    if t in RULINGS:
        return RULINGS[t]
    if _re.search(r"c(?!h)", t) and t not in LOAN_C:
        t = _re.sub(r"c(?!h)", "ch", t)
    if t == "vla":                 # §6.1 vla -> hvla, also where a split leaves it (vlanv -> vla nv)
        return "hvla"
    if "-" in t:
        parts = t.split("-")
        # Q4 (revised 18 Oct): a repeated word written with a hyphen stays hyphenated (bak-bak)
        # Q1: in compounds the sun is donyi (si-donyi, donyi-polo); standalone it is doonyi
        t = "-".join("donyi" if x == "doonyi" else x for x in parts)
        # Q6: taakw-yaji
        return {"takw-yaji": "taakw-yaji"}.get(t, t)
    return {
        "nyimv": "nyemv",          # Q5
        "am": "vm",                # Q7
        # "na": "nv",  R68 suspended (31 Oct 2026, maintainer): na / nv kept as written, to be reconsidered
        "vkam": "hvkam",           # Q3: initial h preferred
        "takwyaji": "taakw-yaji",  # Q6
    }.get(t, t)


# phrase rulings of the maintainer (spelling_phrases.json), applied after the word rulings:
# bv bv -> bvbv (R71); a compound written apart -> its hyphenated form (R75); joined forms are rulings.
# NOT "achi alv bv" / "achi alvbv": achi can be "brother" (achi alv bv doodo); decided by meaning
PHRASES = [(rf"(?<![a-z-]){_re.escape(p['from'])}(?![a-z-])", p["to"]) for p in _load("spelling_phrases.json")]
# this corpus's own phrase corrections (the annotator's decisions on phrases from the corrections log)
PHRASES += [(rf"(?<![a-z-]){_re.escape(p['from'])}(?![a-z-])", p["to"])
            for p in _load("spelling_phrases_corpus.json", WORK) or []]


def standardize_text(s):
    # a ruling's result can itself hold a word with a ruling (mingdvnvla -> mingdvnv la -> mingdv nv la):
    # apply again until nothing changes (a few rounds at most)
    for _ in range(5):
        new = _re.sub(r"[a-z]+(?:-[a-z]+)*", lambda m: standardize_token(m.group(0)), s)
        if new == s:
            break
        s = new
    for pat, rep in PHRASES:
        s = _re.sub(pat, rep, s)
    return s


def clean_chars(s):
    s = unicodedata.normalize("NFC", s)
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", s)
    s = re.sub(r"\s", " ", s)
    s = re.sub(r"-{2,}", "-", s)
    return s.lower()


def normalize(row, names, log):
    aid = row["audio_id"]
    toks = re.findall(r"[a-z-]+|[,.;:!?\"']", clean_chars(row["text"]))

    def note(rule, before, after):
        log.append((aid, rule, before, after))

    # 0. Mooya -> Mookwng (R77, the maintainer's list data/mooya_mookwng_list.json), before every other
    #    step, so the rule book's rules (particles, compounds, mvnwng, …) then apply to the Mookwng form.
    #    On Tungon_Speech the annotator's own decision for a word wins over the list.
    conv = []
    for t in toks:
        if t in MOOYA and t not in TOKEN_MAP and t != "vdwlo" \
                and not (CORPUS.name == LEXICON_SOURCE and t in LEXICON):   # the book's own table wins
            # the list writes particles joined, as the Bible does (huguv, hvnamv); the rule book
            # writes them apart (R41, R49): split one off where the rest is a standard word
            rep = [split_particle(x) for x in MOOYA[t].split()]
            note("R77 Mooya→Mookwng (word list)", t, " ".join(rep))
            conv += " ".join(rep).split()
        else:
            conv.append(t)
    toks = conv

    # 1. token map
    out = []
    for t in toks:
        if t.startswith("mvnwng"):
            note("mvnwng→mwnwng", t, "mwnwng" + t[6:])
            t = "mwnwng" + t[6:]
        if (aid, t) in UTT_TOKEN:
            rep = UTT_TOKEN[(aid, t)]
            note("§11.1 nyii 'person' + particle written apart", t, rep)
            out += rep.split()
        elif t == "vdwlo":
            note("R40 Mooya vdwlo 'when'→hwdwlo", t, "hwdwlo")
            out.append("hwdwlo")
        elif t in TOKEN_MAP:
            rep, rule = TOKEN_MAP[t]
            note(rule, t, rep)
            out += rep.split()
        else:
            out.append(t)

    # 2. compounds written apart
    toks, out, i = out, [], 0
    while i < len(toks):
        pair = tuple(toks[i:i + 2])
        if pair in BIGRAMS:
            note("§4.3 compound hyphenated", " ".join(pair), BIGRAMS[pair])
            out.append(BIGRAMS[pair])
            i += 2
        else:
            out.append(toks[i])
            i += 1

    # 3. nyi → nyii by position
    toks, k = out, -1
    for i, t in enumerate(toks):
        if t != "nyi":
            continue
        k += 1
        if (aid, k) in NYI_KEEP:
            continue
        p = toks[i - 1] if i else None
        clause_start = p is None or p in PUNCT
        nxt = toks[i + 1] if i + 1 < len(toks) and toks[i + 1] not in PUNCT else None
        form, rule = nyi_reading(None if clause_start else p, nxt, clause_start, names)
        if form != t:
            window = slice(max(0, i - 2), i + 3)
            before = " ".join(toks[window])
            toks[i] = form
            note(rule, before, " ".join(toks[window]))

    # 3b. nyi / nyii decided by meaning
    k = -1
    for i, t in enumerate(toks):
        if t not in ("nyi", "nyii"):
            continue
        k += 1
        form = NYI_MEANING.get((aid, k))
        if form and form != t:
            window = slice(max(0, i - 2), i + 3)
            before = " ".join(toks[window])
            toks[i] = form
            note("§11.1 nyi/nyii by meaning", before, " ".join(toks[window]))

    # 3c. the annotator's lexicon (a person's decisions), one pass, no chaining
    toks = apply_lexicon(toks, lambda b, a: note("lexicon (annotator)", b, a))

    # 4. drop punctuation (ASR text), keep hyphens inside words
    words = [t.strip("-") for t in toks if t not in PUNCT]
    return " ".join(w for w in words if w)


def review_items(rows):
    """Cases the rule book leaves to a person (§5.1, §6.1, §11.1)."""
    items = []
    pats = [
        (r"\bnam\b", "nam: verbal-noun ending / 'you', or misspelt naam 'house'? (§11.2)"),
        (r"\bnyi\b", "nyi left as marker by the position tests; confirm by meaning (§11.1 test 7)"),
        (r"\b(aotanyinyi|ayudonyinyi|abutapanyi|mirinyi)\b", "possible name/being + nyi joined (R35)"),
        (r"\bogulvgavbolo\b", "Mooya joined phrase, cf. holvgavbolo→ho lvga bv hvbolo (§5.2)"),
        (r"\bnyiv\b", "nyiv: nyii v 'person' + topic, or another word? (§11.1)"),
        (r"\bduchobongv\b", "contains bongv; boongv? (§6.1)"),
        (r"\b(vdwv|vdwa|vdwalo|vdwn|vdwnam|vdwlosin)\b", "plural vdw joined to a particle? (§7.2)"),
        (r"\bpaib\b", "loanword 'five': book spells f→p (§5.4); check the reading"),
        (r"\bhwdwlo\b", "Mooya vdwlo read as 'when' (R40); check"),
        (r"\bvm\b", "um→vm: confirm it is not the verb um 'hold in mouth/forget'"),
        (r"\bnunyi\b", "nonyi→nunyi 'you two': confirm it is not no + nyi"),
    ]
    for r in rows:
        for pat, why in pats:
            if re.search(pat, r["text"]):
                items.append((r["audio_id"], why, r["text"]))
    return items


def main():
    # Always start from the un-normalized backup so re-runs are idempotent.
    out_path = Path(os.environ["NORM_OUT"]) if os.environ.get("NORM_OUT") else META
    # a finished corpus is locked: _work/<corpus>/FINISHED (dry runs with NORM_OUT still work)
    if out_path == META and (WORK / "FINISHED").exists():
        print(f"{CORPUS.name} is finished and locked ({WORK / 'FINISHED'}); nothing written.")
        return
    if not BACKUP.exists() and out_path == META:     # a dry run writes nothing at all
        WORK.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(META, BACKUP)
    rows = [json.loads(l) for l in open(BACKUP if BACKUP.exists() else META, encoding="utf-8")]
    names = names_from_original(rows)
    log = []
    for r in rows:
        if r.get("text_manual"):    # corrected by hand (edit_utterance.py): keep as written
            continue
        r["text"] = normalize(r, names, log)
        if r.get("text_punct"):
            new = lexicon_punct(r["text_punct"])
            if new != r["text_punct"]:
                log.append((r["audio_id"], "lexicon (annotator) text_punct", r["text_punct"], new))
                r["text_punct"] = new
    for r in rows:   # the maintainer's rulings apply everywhere, hand-corrected rows included
        for field in ("text", "text_punct"):
            if r.get(field):
                new = standardize_text(r[field])
                if new != r[field]:
                    log.append((r["audio_id"], "rule book 5.2 ruling", r[field], new))
                    r[field] = new
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    if out_path != META:          # a dry run for auto_annotate.py: leave the logs alone
        print(f"{len(rows)} rows written to {out_path}")
        return
    with open(WORK / "normalization_changes.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["audio_id", "rule", "before", "after"])
        w.writerows(log)
    review = review_items(rows)
    with open(WORK / "normalization_review.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["audio_id", "question", "text"])
        w.writerows(review)
    print(f"{len(rows)} rows, {len(log)} changes, "
          f"{len({a for a, *_ in log})} rows changed, {len(review)} review items")


if __name__ == "__main__":
    main()
