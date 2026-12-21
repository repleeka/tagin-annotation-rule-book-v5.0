# Spelling normalization with the rule book — a guide for people and programs

This folder holds everything needed to normalize the spelling of a Tagin transcript corpus so that it
follows The Tagin Annotation Rule Book: the rules (the PDF and the edition 5.2 addendum), the decisions
and rulings as data, and the tools that apply them. The first corpus normalized this way was
Tungon_Speech (16–18 October 2026); its record is in
[`EDITION_5.2_REVIEW_RECORD.md`](EDITION_5.2_REVIEW_RECORD.md).

---

## 1. What is in this folder

| Path | For | Content |
|---|---|---|
| `tagin_annotation_book.pdf` | people | Edition 5.1: orthography (MRST), grammar, normalization table, particles, loanwords |
| [`EDITION_5.2_ADDENDUM.md`](EDITION_5.2_ADDENDUM.md) | people | The rulings R49–R76 that amend 5.1, with examples |
| [`EDITION_5.2_REVIEW_RECORD.md`](EDITION_5.2_REVIEW_RECORD.md) | reviewers | Method, evidence, rejected rules, known inconsistencies |
| `data/` | programs | The rules and decisions as JSON, read by the tools (§3) |
| `lexicon/` | people | The same data as CSV tables, for reading and checking (§3) |
| `tools/` | programs | The normalizer, the R70 syllable rule and the rule check (§4) |

`data/` is the source; `lexicon/` is written from it. If the two disagree, `data/` is right.

---

## 2. The order in which the rules are applied

Every sentence goes through these steps, in this order. A later step wins over an earlier one.

1. **Characters.** Lowercase; punctuation removed from `text` (it is kept in `text_punct`, for TTS);
   bare `c` → `ch` (§4.1).
2. **Edition 5.1 rules.** The §6.1 normalization table, the §7.2 particle splits, name + `nyi` written
   apart (R35, R56), joined compounds hyphenated (§4.3), and the `nyi`/`nyii` position tests (R45–R48).
3. **The lexicon** (`data/spelling_lexicon.json`): the annotator's spelling for a word, applied once
   per word as first written.
   - On Tungon_Speech, where it was made, every entry is used.
   - **On any other corpus, only the entries the lexicon CSV marks `general`.** Entries marked
     *speaker-specific* are how the Tungon speaker says a word (`vv` → `v`, `sa` → `saa`). Entries marked
     *check before reuse* fixed one Tungon recording. Entries marked *by meaning only* meet a word of its
     own (`anv` "mother" vs `aanv`). All three are left to a person.
   - A particle split off a word (`nv`, `a`, `bv`, …) never goes through the lexicon.
4. **Automatic proposals** of that corpus, if its work folder has any (§5). They are made only from
   that corpus's own reviewed words.
5. **The maintainer's rulings, last, on every sentence**, including sentences corrected by hand, and in
   `text_punct` too. A ruling's result is ruled again until nothing changes
   (`mingdvnvla` → `mingdvnv la` → `mingdv nv la`). Here also bare `c` → `ch` (R60) and `vla` →
   `hvla` (§6.1) wherever a split leaves them:
   - word rulings (`data/spelling_rulings.json`): `am` → `vm`, `na` → `nv`, `nyimv` → `nyemv`,
     `takw-yaji` → `taakw-yaji`, `aadww` → `aadw`, `toktok` → `tok-tok`, the R69/R70 splits, …
   - phrase rulings (`data/spelling_phrases.json`): `bv bv` → `bvbv` (R71), and every compound
     written apart → its hyphenated form (R75: `mwra keeki` → `mwra-keeki`)
   - the Mooya → Mookwng list (`data/spelling_mooya_mookwng.json`, R77): the Mookwng spelling is the
     standard for every corpus
   - on a corpus other than Tungon_Speech, that corpus's own rulings: its R70 splits and the
     corrections made for it (`_work/<corpus>/spelling_rulings_corpus.json`, §4)
   - the maintainer's rulings win over both lists

**What is never done automatically:**
- merging two words that look alike: `koma`/`kooma`, `lokv`/`lookv`, `achi`/`achialv`, `nw`/`nv`,
  `bvbv`/`bvvbv`, `anv`/`aanv`, `sii`/`si`, … (R72, R73; `data/spelling_distinct_words.json`)
- merging words that differ only in vowel length (right only 45% of the time)
- changing a sentence a person corrected by hand, except by a ruling of the maintainer
- adding `h`, a hyphen or a particle split where the rule book does not say so

---

## 3. The data

### `data/` (programs read these)

| File | Format | Meaning |
|---|---|---|
| `spelling_rulings.json` | `{"as written": "standard"}` | The maintainer's word rulings. Applied to every sentence. The standard may be several tokens (`"aaminv": "aami nv"`). |
| `spelling_phrases.json` | `[{"from": "a b", "to": "a-b", "rule": "…"}]` | The maintainer's phrase rulings. `from` matches whole words only. |
| `spelling_lexicon.json` | `{"as transcribed": "standard"}` | The annotator's 1,318 decisions on Tungon_Speech. See `lexicon/tungon_speech_spelling_lexicon.csv` for how far each can be reused. |
| `spelling_mooya_mookwng.json` | `{"mooya": "mookwng"}` | Mooya words confirmed by ear with their Mookwng spelling (R77). Applied to every corpus. |
| `accepted_words.json` | `{"word": "where from"}` | Words GinLish spells the same way that pass every rule check (`scripts/accept_ginlish.py`): final in every corpus. A GinLish spelling is never taken as final on its own. |
| `mooya_mookwng_list.json` | `{"mooya": "mookwng"}` | The maintainer's Mooya → Mookwng word list in rule-book form (R77); applied first. `mooya_mookwng_maintainer.json` holds the maintainer's rulings on single entries. |
| `standard_vocabulary.json` | `{"word": count}` | Every reviewed word of Tungon_Speech: the standard the tools check against. |
| `spelling_distinct_words.json` | `{"word": "meaning"}` | Words of their own that must never be merged into a look-alike (R72–R74). |
| `spelling_reviewed.json` | `["word", …]` | Every word the annotator reviewed (3,241). Used to test a rule before it is applied automatically. |
| `spelling_sentence_pairs.json` | `{"as transcribed": "as rewritten"}` | Word pairs aligned from the annotator's sentence rewrites (2,467). Used as evidence, never applied directly. |

### `lexicon/` (people read these)

| File | Content |
|---|---|
| `tungon_speech_spelling_lexicon.csv` | Every decision with its `type` and `reuse`: **general** (968), **speaker-specific** (281), **check before reuse** (49), **by meaning only** (20) |
| `rulings.csv` | All rulings, word and phrase (226) |
| `distinct_words.csv` | The words of their own, with their meaning |
| `kept_as_written.csv` | Places in Tungon_Speech kept as written by listening (R73) |
| `hyphenated_compounds.csv` | Every hyphenated compound in Tungon_Speech (184) |
| `kept_whole_forms.csv` | Words that end like a particle but are one word (1,185) |
| `dropped_utterances.csv` | Clips removed from Tungon_Speech as noise |
| `variant_groups.csv` | Words written several ways across all corpora (`egjampul`, `egjampol`, `ekjampul` → `egjampvl`), grouped by sound (`scripts/find_variant_groups.py`), with the rule-book spelling offered for each variant. Never applied blindly: each is confirmed in the annotator, and a confirmed variant becomes a ruling for every corpus. Two reviewed words are never grouped. |
| `asr_corrections.csv` | Every word or phrase the annotator corrected in an ASR transcript, from every corpus: as transcribed, corrected, how often, where. `reusable` = yes when it is short and not undone by a ruling; those are offered as suggestions wherever the same word or phrase occurs again (`scripts/corrections.py`; per corpus in `_work/<corpus>/corrections_log.jsonl`). |

### Adding to the data

- A new **ruling** of the maintainer goes into `spelling_rulings.json` (one word) or
  `spelling_phrases.json` (several words). It then applies to every corpus on the next run.
- A new **word of its own** goes into `spelling_distinct_words.json`, with its meaning.
- A **spelling decision** made while annotating goes into the lexicon. It applies to other corpora
  only once the lexicon CSV marks it `general`.
- Then record the change in the addendum (a ruling) and in the change log of the review record.

---

## 4. The tools

All three take a corpus folder, run with plain Python 3 (no packages to install), and send nothing
anywhere. They work on any corpus folder laid out like this:

```
<corpora>/
  <Corpus_Name>/
    metadata.jsonl     one JSON object per clip: "audio_id", "text", "text_original", …
    audio/
  _work/<Corpus_Name>/ created by the tools: the normalizer's input, logs, review lists
```

The corpus folder itself only ever gets its `metadata.jsonl` rewritten. Everything else goes to
`_work/<Corpus_Name>/`.

| Tool | What it does |
|---|---|
| `tools/normalize_spelling.py <corpus>` | Applies §2 to every sentence. The first run keeps the input in `_work/<corpus>/metadata.before_normalization.jsonl`, and every later run starts from it, so runs can be repeated. Writes `normalization_changes.csv` (every change and its rule) and `normalization_review.csv` (cases the book leaves to a person). |
| `NORM_OUT=<file> tools/normalize_spelling.py <corpus>` | **Dry run:** writes the result to `<file>` and changes nothing. |
| `tools/particle_rule_r70.py <corpus> [--write]` | R70 (on a corpus other than Tungon_Speech, only after a stem that is a standard word: an unknown word is usually a mishearing and stays joined, as heard, until a person corrects it): lists the words where a particle after a word of two or more syllables is still joined. `--write` adds those splits to the rulings: on Tungon_Speech to `data/spelling_rulings.json`, on any other corpus to its own `_work/<corpus>/spelling_rulings_corpus.json` (its transcripts join words in ways no other corpus does). Run the normalizer again afterwards, and repeat until it reports 0. |
| `tools/validate_rules.py <corpus> [--list]` | The rule check: every word against every rule a program can test (letters §4.1, endings §2.2, hyphens and compounds §4.3, the §6.1 table, R35/R56, R49/R70, the rulings, the lexicon). Changes nothing. A corpus is finished when it reports 0, or when a person has decided every place it reports. |

---

## 5. How to normalize a new corpus

**For a program:**

1. Make sure the corpus folder has `metadata.jsonl` with `text` and `text_original` in every row.
2. **Dry run** and read the result before anything is written:
   ```
   NORM_OUT=dry.jsonl python tools/normalize_spelling.py <corpus>
   ```
   Compare `dry.jsonl` with `metadata.jsonl`: only `text` (and `text_punct`) may change, and the rows
   must be the same.
3. **Normalize:** `python tools/normalize_spelling.py <corpus>`
4. **R70:** `python tools/particle_rule_r70.py <corpus>`. Review the list; if it is right, run it
   again with `--write`, then run the normalizer again. Repeat until it reports 0 (a split can leave
   a word that needs another split).
5. **Check:** `python tools/validate_rules.py <corpus> --list`. Give every word it reports to a
   person (§6).
6. Keep a copy of the corpus before step 3. The normalizer's input in `_work/` is also a backup.

**For a person**, after the program:

1. Listen to the sentences the rule check reports, to the Mooya words (R77) and to the words not
   yet reviewed, in the offline annotator (the same one used for Tungon_Speech), built per corpus:
   ```
   python scripts/prepare_corpus_annotation.py <corpus name>       # the lists: words that need you, unreviewed
   python scripts/build_annotation_audio.py annotator_local/<corpus name> <corpus name>   # once: the audio
   python scripts/build_local_annotator.py scripts/annotator_template.html <corpus name>
   ```
   Open `annotator_local/<corpus name>/index.html`, annotate, and press *Save my work to a file*. Apply
   the saved file with `python scripts/import_corpus_annotations.py <corpus name> <file> --write`, then
   `python scripts/apply_corrections.py <corpus name> --write` (your own corrections applied to the
   other sentences, where you were consistent), then
   run the normalizer, R70 and the three commands above again.
2. For each one, keep it, correct it, or rewrite the sentence to what is said.
3. A correction that will recur becomes a lexicon decision. A rule for every corpus is a ruling, which
   needs the maintainer.
4. Repeat steps 3–5 above until the rule check reports 0.

On Tungon_Speech most of what remained after the rules were mishearings in single recordings, which
only listening can fix.

---

## 6. What a person decides, and how

| Case | How to decide |
|---|---|
| A lexicon entry marked *check before reuse* or *by meaning only* | Listen. Apply it only where the audio has that word. |
| Two words that look alike (`koma` "not asking" / `kooma` "not wearing") | By meaning, every time |
| `achi alv bv`: "brother is good" or "very"? | By meaning (R71) |
| A word that needs more than one cut (`ogurinyilo` → `hugu rinyi lo`) | Listen and write it out |
| A letter alone (`n`, `ng`, `m`) | Write the word that is said, or rewrite the sentence (R76) |
| A clip of noise or babble | Remove it and list it |
| `um` or `vm` "yes" | `vm` is the standard; `um` may be left as spoken for now (R74) |
| A form that looks like a repeated word (`yaya`, `subu subu`) | Left as written unless already ruled (`tok-tok`) |
| A lexicon spelling made for Tungon that sounds different from another speaker | Write what this speaker says, and note it |

---

## 7. Checks after every run

- the same rows as before, and an audio file for each
- `text_original` unchanged
- `text`: letters `a–z`, `-` and space only; nothing empty
- no field other than `text` / `text_punct` changed
- the rule check reports 0, or every reported place has been decided by a person
