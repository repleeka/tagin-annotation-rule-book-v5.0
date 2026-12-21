# Edition 5.2 — Review record

**What this is.** The complete record behind
[`EDITION_5.2_ADDENDUM.md`](EDITION_5.2_ADDENDUM.md): what data was annotated, how, what each rule
rests on, which rules were tried and rejected, what is still open, and how to repeat the work. It is
written for a future reviewer or maintainer who was not part of the annotation.

**Period:** 16–18 October 2026. **Annotation and rulings:** the rule book's maintainer (Tungon Dugi,
ai4arunachal). **Prepared:** 18 October 2026; brought up to date at the end of the review, when every
word of Tungon_Speech had been reviewed.

Contents:

1. [The corpus](#1-the-corpus)
2. [How the annotation was done](#2-how-the-annotation-was-done)
3. [How a rule earns automatic use](#3-how-a-rule-earns-automatic-use)
4. [Evidence for each ruling](#4-evidence-for-each-ruling)
5. [Rules tried and rejected](#5-rules-tried-and-rejected)
6. [Exceptions and known inconsistencies](#6-exceptions-and-known-inconsistencies)
7. [Data files](#7-data-files)
8. [Tools](#8-tools)
9. [How to repeat or extend the work](#9-how-to-repeat-or-extend-the-work)
10. [Work still to do](#10-work-still-to-do)
11. [Change log](#11-change-log)

---

## 1. The corpus

**Tungon_Speech:** recorded Tagin speech by one male speaker, aged 28 (speaker ID `TGN`).
The audio is stored at 48, 44.1 or 16 kHz. It includes everyday sentences, drills (`talin nyi …`),
cultural narration (`si-donyi`, `abu-tanyi`, `nyibu`) and readings from Matthew 1–2.

| | Before (16 Oct) | After (end of 18 Oct) |
|---|---|---|
| Utterances | 1,777 | 1,764 (13 dropped) |
| Audio | 136.9 min | 135.9 min |
| Running words (tokens) | 13,318 | 16,407 |
| Different words (types) | 4,974 | 3,255 |
| Utterances whose text changed | — | 1,544 of 1,764 (88%) |
| Sentences corrected or rewritten by hand | — | 925 |
| Sentences confirmed as right by listening | — | 247 |
| Sentences with a punctuated version (`text_punct`) | — | 45 |
| Words still unreviewed | 4,974 | 0 |
| Words breaking a rule a program can check | — | 0 |

There are more running words because joined words were split. There are fewer different words
because variant spellings were merged.

**Clips removed** (only noise, babble, laughter or garbled mixed speech; listed in
[`lexicon/dropped_utterances.csv`](lexicon/dropped_utterances.csv)):

| Clip | Text (as first transcribed) | Length |
|---|---|---|
| TGN0343 | jsojito taro naam chv vdo | 5.3 s |
| TGN1086 | aoba aaa bloaalaba | 3.5 s |
| TGN1088 | aaaoaa baa a a | 5.0 s |
| TGN0970 | pakpakakpakpakvrak pakpak vrak | 5.7 s |
| TGN0977 | aaaaaaababa vbva | 2.8 s |
| TGN1248 | aaa van ss saaa | 2.4 s |
| TGN0602 | ngo hapok v jjarmvdo bvs dvss olbokdv aab kabard ananrid sentensis | 7.2 s |
| TGN1087 | aaba babalaba v baasa babababaa bababa abaalaaa | 9.1 s |
| TGN1090 | baoaba balvalalaa baa abba | 3.7 s |
| TGN0033 | av laaaaa bo la alaaa | 3.7 s |
| TGN0603 | v osore ayapgabar onnujn sentenses pm taginperal dossbi | 5.2 s |
| TGN0206 | mobaa bao ba loaasa | 2.8 s |
| TGN1006 | anababo saa laa lalababa | 2.6 s |

The first transcript of every clip is kept unchanged in
`Speech_corpus/Processed-corpus/_work/Tungon_Speech/metadata.original_2026-10-16.jsonl`, and in the field
`text_original` of every row.

---

## 2. How the annotation was done

The work went in five stages. Each stage was applied to the whole corpus before the next began.

1. **Rule-book normalization (16 Oct).** The rules of edition 5.1 were applied automatically:
   - the §6.1 normalization table (`vla` → `hvla`, `um` → `vm`, `adw` → `vdw`, …)
   - the §7.2 particle splits (`lvga bv`, `bunu gv`, …)
   - name + `nyi` (R35)
   - the `nyi`/`nyii` position tests (R45–R48)
   - bare `c` → `ch`
   - lowercase, and punctuation removed from the ASR text
2. **Word-by-word review (16–17 Oct).** The annotator went through the vocabulary from the most
   frequent word down, listening to each example. They typed the standard spelling where a word was
   wrong and left it where it was right. This gave the first 575 decisions.
3. **Pattern learning (17 Oct).** Patterns in those decisions were measured (§3) and applied where
   they were consistent. The rest became short review lists for the annotator.
4. **Sentence rewrites by listening (17–18 Oct).** For the remaining doubtful sentences, the
   annotator listened and rewrote the whole sentence: 357 in all, 45 with punctuation for TTS. They
   also marked sentences as right. Word pairs from these rewrites became further evidence.
5. **Rule-book rules and maintainer rulings (18 Oct).**
   - Classifier-numerals, compounds and `-nv` after `-ng` were applied (R53–R55).
   - The maintainer ruled on eight open questions (R61–R68), applied to every sentence.
   - R64 (repeated words) was revised the same day: they stay hyphenated.
   - R69–R72: particles, the syllable rule, `bvbv`/`achialv`, look-alikes.
6. **Rule check and conflicts (18 Oct, morning).** A program checked every word against the rules it
   can test (§8). The places that broke one were shown on an offline page, with audio, where the
   annotator chose for each one: keep it, use the lexicon spelling, type another, or rewrite the
   sentence. This produced R73, R74 and R76, and R75 for compounds.
7. **Full review by listening (18 Oct, evening and night).** The annotator went through every
   remaining sentence in the offline annotator: 527 more sentences rewritten, 242 confirmed as right,
   13 more word decisions. The pipeline was run after each save, and the rule check again. At the end,
   the annotator asked for the remaining conflicts to be settled by the existing rulings. Two
   look-alikes (`bvdv`, `gvnv`) were kept by the annotator's own ruling.

**Where decisions came from:**

| Source | Count |
|---|---|
| Typed corrections (the lexicon) | 1,318 |
| Word rulings / phrase rulings of the maintainer | 186 / 33 |
| Word pairs aligned from sentence rewrites | 2,467 |
| Words reviewed | 3,241 |
| Places kept as written although the lexicon differs | 45 |

---

## 3. How a rule earns automatic use

Every candidate rule was tested on the annotator's own decisions **with the annotator's answer
hidden**: the rule was asked what it would write, and the result was compared with what the
annotator actually wrote. Its consistency is the share of decisions it reproduced.

| Consistency on the annotator's decisions | Use |
|---|---|
| 100%, with enough cases | Applied automatically |
| 97% or more | Applied automatically, listed so the annotator could undo any |
| Below 97% | Offered as a one-click suggestion; never applied without a person |
| Below 70% | Not used |

Three further safeguards:
- A sentence rewritten by hand is never changed by a pattern rule. Only the maintainer's rulings
  (R61–R68) apply to it.
- A rule that disagrees with any new decision stops itself. This happened twice:
  - when `kaamorre` was kept whole; the annotator then ruled `kaamor re`, and the rule resumed
  - when `cheeka` and `chiyama` were kept whole (evening of 18 Oct); `-ka` and `-ma` were then moved
    from automatic use to suggestions, and the remaining rules matched 158 of 158
- Before every run, `metadata.jsonl` is compared with what the pipeline would produce. Any direct edit
  the annotator made in the file is first folded into the lexicon, so a run never undoes it (this
  happened twice: §6).
- After the run, the rule check (`validate_rules.py`) must report 0, or every place it reports must
  be decided by the annotator.
- After every run, these checks must pass:
  - same rows and an audio file for each
  - `text_original` equal to the first transcript
  - no punctuation in `text`, letters `a–z`, `-` and space only
  - no empty text
  - no other field changed

---

## 4. Evidence for each ruling

The examples are in the addendum; the figures are here.

| Ruling | Evidence |
|---|---|
| R49 particle written apart | After a word the annotator wrote themselves: `-gv -ma -ka -ro -du` (4+ letters) and `-do -la -nyi -re -pa` (5+ letters) matched **183 of 183** decisions. After any word, the cut at `-do -to -la -ro -re -du -ka` (5+ letters) was right **134 of 136** times; the misses are `bvlwkto` and `sikarla`, kept whole. |
| R49, per particle (any stem, 5+ letters) | `-do` 35/37, `-to` 40/43, `-la` 22/25, `-ro` 6/6, `-re` 8/8, `-du` 6/6, `-ka` 3/3 |
| R49, with a stem of 4+ letters (earlier measure) | `-bv` 48/51, `-to` 42/46, `-do` 35/38, `-lo` 29/30, `-la` 24/27, `-gv` 20/20, `-gu` 10/10, `-ma` 9/10, `-ka` 8/8; `-nv` 32/40, `-nyi` 19/23, `-re` 14/18, `-ku` 12/15, `-pa` 9/12 |
| R50 kept whole | At the end of the review, 1,185 words end in the letters of a particle or fixed ending but are one word ([`kept_whole_forms.csv`](lexicon/kept_whole_forms.csv)). One-letter endings dominate: `-v` 238, `-a` 205. (The first draft counted 887 forms seen in the word review.) |
| R50, one-letter `-v` / `-a` | Split in only 7 of 20 (`-v`) and 4 of 13 (`-a`) cases; therefore kept whole |
| R51 cut before a longer word | With this exception added, the particle cut went from 87% right to 98% right |
| R52 two words written as one | 427 of 489 decided cases (87%): suggestion only |
| R53 compounds | 184 hyphenated compounds in the corpus at the end of the review (125 in the first draft) ([`hyphenated_compounds.csv`](lexicon/hyphenated_compounds.csv)) |
| R54 classifier-numerals | Applied to the classifiers that cannot be ordinary words. With `do-`/`bu-` included, the rule split `ayudonyi` and `ikibunyi` wrongly (0 of 2). |
| R55 `-nv` after `-ng` | Annotator's examples `bardung nv`, `koodung nv`; `chungnv` kept whole |
| R61–R68 | Rulings of the maintainer, 18 October 2026; they need no measure |
| R49 at the end of the review | Automatic part (`-gv -ro -du` 4+, `-do -la -nyi -re -pa` 5+): 158 of 158. Any-stem cut: 128 of 128 |
| R52 at the end of the review | 525 of 587 (89%): still a suggestion only |
| R69–R76 | Rulings of the maintainer, 18 October 2026 |
| R73 kept as written | 45 sentences where the annotator, listening, kept a word the lexicon spells otherwise (`lexicon/kept_as_written.csv`) |
| R75 compounds | 65 sentences made consistent; afterwards no hyphenated compound is written apart or joined anywhere (checked by `validate_rules.py`) |

---

## 5. Rules tried and rejected

These were tested in the same way and **not** adopted. They are recorded so they are not tried again
without new evidence.

| Rule tried | Consistency | Why rejected |
|---|---|---|
| Use GinLish's closest spelling for an unknown word | The annotator used it 16 times of 200 (8%) | Most remaining errors are mishearings of a single clip, not spelling variants |
| Split a word when its stem is known only from GinLish | 0 of about 40 | GinLish joins particles (`jisunyi`, `ogulvgavbolo`), so its stems mislead |
| Merge words that differ only in vowel length | 77 of 170 (45%) | Length is meaningful (`aanv` / `anv`, `aaru` / `aru`) |
| Add `h` before any initial `v` | 8 of 12 (67%); before `vb`/`vy` 17 of 22 | Superseded by R63, which adds `h` only where the standard word has it |
| Replace a word with a frequent word one letter away | 48 of 366 (13%) | Near words are usually different words |
| Split a pronoun or determiner off the front of a word | 4 of 14 (29%) | The annotator keeps `nooku`, `siroku`, `songa` |
| Read `-na` as `-nv` | 1 of 6 (17%) before R68 | Settled by the maintainer's ruling R68 |
| Split progressive `dunv` | 0 of 1 (`tvvdu nv`) | Too little evidence; suggestion only |
| Hyphenate every word said twice | 4 of 20 | R64: hyphens are kept where written, not added. R75 later hyphenates a compound only where it is already hyphenated somewhere |
| Split `-ma`, `-ka` automatically after 4+ letters | Disagreed with `cheeka`, `chiyama` | Moved to suggestions (R49) |
| Apply every lexicon entry to every occurrence | 20 entries meet a word of its own (`anv`, `sii`, `sudu`, …) | R72, R73: these entries are *by meaning only* |
| Merge `um` into `vm` | — | R74: left as spoken, depends on the speaker |

---

## 6. Exceptions and known inconsistencies

Points a reviewer should check. None of them is a broken rule; each is a decision that was made one
word at a time, or is still pending.

- **Repeated short words.** Settled by R75: `bakbak` and `pakpak` are now `bak-bak`, `pak-pak`.
  `dvdv` "all" (19) is a word of its own. `toktok` → `tok-tok` (maintainer). Other forms that look
  like a repeat are left as written for now (13 joined, 22 apart; listed in the addendum, R75).
- **Lexicon entries that meet a word of its own.** 20 entries (marked *by meaning only*) would turn a
  real word into another: `anv` → `aanv`, `sii` → `si`, `aro` → `aaro`, `acho` → `achcho`,
  `dw` → `hvdw`, `sudu` → `sudo`, `namv` → `nwmw`, `mvnam` → `mwnam`, `yu` → `uyu`, … They were
  right for the clip where they were decided, but are not spelling rules. Both forms are now in the
  corpus: `mvnam` 6 / `mwnam` 6, `sudu` 9 / `sudo` 3, `koma` 2 / `kooma` 2.
- **`um` (R74).** One `um` is left as spoken (TGN1617); `vm` occurs 140 times.
- **Direct edits, evening of 18 Oct.** The annotator changed `svjwk` → `svjak` (TGN0036, 0060, 0090,
  0096), also in `text_original`, and `mvvtum` → `mootum` (TGN0082). Folded into the lexicon
  (`svjwk` → `svjak`, `mvtmmto` → `mootum vm vvmu to`); `text_original` restored to the first
  transcript.
- **`-kula`.** Kept whole in `tokula`, `mvlakula`, `pikula`, `vnglakula`, but split in `hiku la`,
  `laku la`, `tvku la`. The rule of thumb in R50 (split where `-la` follows a verb in `-ku`) fits
  these, but has not been tested more widely.
- **`-nv` kept whole.** `mimpvnv`, `svngnv`, `chungnv`, although `-nv` is usually written apart
  (`aakum nv`). `mimpanv`, `darwknv` and `kumdunv` were split by R69.
- **After R69 (18 Oct):** this inconsistency was then resolved by **R70**, which split 143 of these
  words. The table below is the state before R70. Still joined after R70 are:
  - the R42 / Appendix A words
  - `-v` after a two-letter particle (49, e.g. `mvlakv`, `ayakv`, `mabvkv`)
  - `-v` after a consonant cluster (16, e.g. `anvdv`, `dodaatv`)
  - long vowels (5, e.g. `amvv`)
  - 12 words left for review

  Before R70, each of these followed a word of two or more syllables:

  | Ending | Still joined | Examples |
  |---|---|---|
  | `-v` | 89 | `kunamv`, `nyibuv`, `alakv`, `rinamv`, `ayakv`, `mooduv` |
  | `-nv` | 52 | `aminv`, `nampunv`, `lidunv`, `dvkunv`, `apinv`, `sudunv` |
  | `-bv` | 36 | `nvgobv`, `lvngdwbv`, `choyobv`, `mvdubv`, `nyilubv` |
  | `-lo` | 32 | `minbolo`, `ribolo`, `mabolo`, `vgialo`, `rvkulo` |
  | `-la` | 21 | `mvtvla`, `tokula`, `sujila`, `peekula` |
  | `-to` | 18 | `bvlwkto`, `gujito`, `vvmwto`, `rvjito`, `minjito` |

  `alvbv`, `hvbolo` and `aminv` are R42 words and stay whole. `achialvbv` was split by R71
  (`achialv bv`).
- **`lokv` and `lookv` (R62).** In this corpus every case is `lokv` "from"; `lookv` "six days" does
  not occur. In other corpora, `alo lookv` must be checked by ear and never merged.
- **`nw` and `nv` (R59).** The standalone pronoun is `nw` (47 in the corpus); the relative particle
  is `nv` (178). An early decision mapped every standalone `nv` to `nw`. Where `nv` follows a split,
  it is kept as the particle.
- **Lexicon entries that fix one recording.** 49 entries correct a mishearing rather than a spelling
  (`a` → `v`, `d` → `gv`, `g` → `go`, `uu` → `ku`, `kaaa` → `kama`). They are marked *check before
  reuse* in the lexicon file and must not be applied blindly to other corpora.
- **Direct edits.** On 18 October the annotator edited `metadata.jsonl` directly
  (`ringo` → `rvngo`, `myotum` → `miotum`, `koleje` → `kolej`, `orto` → `horto`).
  - Those edits are now in the lexicon.
  - A find-and-replace had also changed `text_original` in 9 rows.
  - TGN1409's `text_original` read `nyii` where the first transcript has `nyi`.
  - All 10 were restored to the first transcript.
- **GinLish differs from this standard** in joining particles (`jisunyi`, `ogulvgavbolo`) and in some
  spellings. Its spelling `debid` agrees with the annotation.

---

## 7. Data files

| File | Content |
|---|---|
| [`lexicon/tungon_speech_spelling_lexicon.csv`](lexicon/tungon_speech_spelling_lexicon.csv) | 1,318 decisions: `as_transcribed`, `standard`, `type`, `reuse` |
| [`lexicon/rulings.csv`](lexicon/rulings.csv) | The maintainer's 226 rulings applied to every sentence: `as_written`, `standard`, `kind` (`word`, `phrase`) |
| [`lexicon/distinct_words.csv`](lexicon/distinct_words.csv) | The 10 words of their own of R72–R74, with their meaning |
| [`lexicon/kept_as_written.csv`](lexicon/kept_as_written.csv) | The 45 places kept as written by listening (R73), with what the lexicon would give |
| [`lexicon/kept_whole_forms.csv`](lexicon/kept_whole_forms.csv) | 1,185 words that end in the letters of a particle or fixed ending but are one word (`-v` 238, `-a` 205, `-nv` 67, `-to` 66, `-la` 66, …) |
| [`lexicon/hyphenated_compounds.csv`](lexicon/hyphenated_compounds.csv) | 184 hyphenated compounds, with their counts |
| [`lexicon/dropped_utterances.csv`](lexicon/dropped_utterances.csv) | The 13 clips removed |

All of these are written by `scripts/export_rulebook_files.py` from [`data/`](data/), so they can be
brought up to date at any time. The data formats are described in
[`NORMALIZATION_GUIDE.md`](NORMALIZATION_GUIDE.md) §3.

**Lexicon types:**

| Type | Count | Meaning |
|---|---|---|
| written apart | 820 | same letters, split into words |
| written apart + respelled | 230 | split and respelled |
| respelled | 159 | other spelling change |
| vowel or consonant length | 52 | only length differs |
| initial `h` restored | 32 | `h` added at the start |
| hyphenated | 25 | joined with a hyphen |

The `reuse` column marks 968 entries as *general*, 281 as *speaker-specific* (a respelling or vowel
length heard from this speaker; marked on 19 Oct 2026 before the lexicon was used on another corpus),
49 as *check before reuse* (a mishearing in one
recording) and 20 as *by meaning only* (R73).

**In the rule book's [`data/`](data/)** (read by the tools; the source of the CSV files above):

| File | Content |
|---|---|
| `spelling_lexicon.json` | The lexicon |
| `spelling_rulings.json` | The maintainer's word rulings |
| `spelling_phrases.json` | The maintainer's phrase rulings (`bv bv` → `bvbv`, compounds) |
| `spelling_distinct_words.json` | Words of their own (R72–R74) |
| `spelling_reviewed.json` | Every word the annotator saw |
| `spelling_sentence_pairs.json` | Word pairs from sentence rewrites |

**In the corpus folders** (`Speech_corpus/Processed-corpus/`, since 19 October 2026):

| Path | Content |
|---|---|
| `Tungon_Speech/` | The corpus only: `metadata.jsonl` and `audio/` |
| `_work/Tungon_Speech/metadata.before_normalization.jsonl` | The normalizer's input, with the hand corrections |
| `_work/Tungon_Speech/metadata.original_2026-10-16.jsonl` | The first transcript |
| `_work/Tungon_Speech/dropped_utterances.csv` | The clips removed |
| `_work/Tungon_Speech/spelling_conflicts_kept.json` | Places kept as written (R73) |
| `_work/Tungon_Speech/` (other files) | Logs of the last run, review lists, the annotator's sync state |
| `_work/annotator_archive_2026-10-18/` | Everything that had been stored in the online annotator before it was deleted |
| `_work/old/` | Superseded files (snapshots of accepted automatic changes, an old word list) |

---

## 8. Tools

They run on the local machine and send nothing anywhere.

**In the rule book's [`tools/`](tools/)**, for any corpus (see [`NORMALIZATION_GUIDE.md`](NORMALIZATION_GUIDE.md)):

| Tool | What it does |
|---|---|
| `normalize_spelling.py <corpus>` | Applies the rule book (§6.1, §7.2, R35, R45–R48), the lexicon, the automatic changes and the maintainer's rulings, in that order |
| `particle_rule_r70.py <corpus>` | The syllable rule R70; `--write` adds its splits to the rulings |
| `validate_rules.py <corpus>` | The rule check: every word against the rules a program can test; changes nothing |

**In `F:\Tagin_ASR\scripts\`**, the Tungon_Speech annotation workflow. `normalize_tungon_spelling.py`,
`particle_rule_r70.py` and `validate_rules.py` there run the rule book's tools on Tungon_Speech; the
paths are set in `tagin_paths.py`.

| Script | What it does |
|---|---|
| `edit_utterance.py` | Writes a whole-sentence correction (`text`, `text_punct`; marks it hand-corrected) |
| `drop_utterance.py` | Removes a clip and its audio, and logs it |
| `auto_annotate.py` | Measures particle and two-word patterns on the decisions; proposes automatic changes and suggestions |
| `segment_words.py` | The particle rules of R49–R51, tested on the decisions before use |
| `rulebook_rules.py` | Classifier-numerals, compounds, `-nv` after `-ng`, and the rules kept as suggestions |
| `parallel_hints.py` | Looks up unreviewed words in GinLish and the Tagin dictionary (meaning and attested spelling) |
| `record_sentence_pairs.py` | Aligns sentence rewrites word by word as evidence |
| `sync_lexicon.py`, `import_local_annotations.py` | Bring the annotator's saved work into the lexicon |
| `apply_sentence_edits.py` | Writes the sentence rewrites and "looks right" marks from a save |
| `build_conflicts_page.py` | Builds `annotator_local\conflicts.html`, the offline page for the places the rule check reports |
| `import_conflicts.py` | Applies a save from the conflicts page (dry run first; keeps the marks of `text_punct`) |
| `export_rulebook_files.py` | Writes the files in `lexicon/` and prints the figures of §1 |
| `build_annotation_data.py`, `build_local_annotator.py` | Build the offline annotator in `annotator_local\` |

---

## 9. How to repeat or extend the work

**To continue on Tungon_Speech:**

1. Compare `metadata.jsonl` with the pipeline's output (`NORM_OUT=<file>` with
   `normalize_tungon_spelling.py`). Fold any direct edit into the lexicon first. (All scripts below
   are in `F:\Tagin_ASR\scripts\`.)
2. Open `annotator_local\index.html` and annotate. Press *Save my work to a file*.
3. Import the file with `import_local_annotations.py`, then run in order:
   1. `apply_sentence_edits.py`
   2. `record_sentence_pairs.py`
   3. `sync_lexicon.py --accept-auto`
   4. `normalize_tungon_spelling.py`
   5. `auto_annotate.py`
   6. `segment_words.py --apply`
   7. `rulebook_rules.py --apply`
   8. `normalize_tungon_spelling.py`
   9. `particle_rule_r70.py --write`, then `normalize_tungon_spelling.py` again
   10. `validate_rules.py`; if it reports anything, `build_conflicts_page.py`, then
       `import_conflicts.py` with the saved choices
   11. `build_annotation_data.py annotator_local` and `build_local_annotator.py`
   12. `export_rulebook_files.py`
4. Check that all the safety checks of §3 pass.

**To apply this standard to another Tagin corpus:** follow
[`NORMALIZATION_GUIDE.md`](NORMALIZATION_GUIDE.md) §5. In short:

1. Apply the edition 5.1 rules and the maintainer's rulings R61–R76 in full (`lexicon/rulings.csv`).
   Some rulings were made for words that do not occur in Tungon_Speech but do occur elsewhere, such
   as `ngooga` → `ngo gv` (Baman_Gyama, Lardwk_Karv, Taliha).
2. Apply the lexicon entries marked *general*. Review those marked *check before reuse* and *by
   meaning only* with the audio; never apply them automatically.
3. Apply the particle rules of R49–R51 only where they are re-tested on that corpus's own reviewed
   words, because another speaker may differ.
4. Review the remaining words by listening, sentence by sentence.

---

## 10. Work still to do

| Item | Size |
|---|---|
| Tungon_Speech: unreviewed words, sentences to check, rule breaks | **0, done** |
| Forms that look like a repeat (`yaya`, `riri`, `lala`, `jaja`, `jvjv`, `bwbw`, `chichi`; pairs such as `subu subu`, `rego rego`): hyphenate or keep? | left as written for now |
| `um` / `vm` in other speakers' corpora (R74) | to be watched |
| Apply the standard to the other 8 corpora | 8 corpora |
| Merge the accepted rulings into the PDF (source not on this computer) | R49–R76 |
| Punctuated text (`text_punct`) for TTS | 45 of 1,764 sentences so far |

---

## 11. Change log

| Date | Change |
|---|---|
| 16 Oct 2026 | Edition 5.1 rules applied to Tungon_Speech; first word-by-word review |
| 17 Oct 2026 | Pattern learning; first sentence rewrites; clips of noise removed |
| 18 Oct 2026 | Particle rule extended to unknown stems (R49); rule-book rules R53–R55; work moved offline; online annotator deleted at the maintainer's request (local archive kept) |
| 18 Oct 2026 | Draft addendum written; the maintainer ruled Q1–Q8 (R61–R68) |
| 18 Oct 2026 | R64 revised: repeated words stay hyphenated (`bak-bak`) |
| 18 Oct 2026 | This review record written |
| 18 Oct 2026 | R69: 19 words split; `ngonyi`/`ngunyi` and verb + `pa` (`mimpa`, `dvpa`, `tvpa`) stay whole |
| 18 Oct 2026 | R71: `bvbv` one word (`bv bv` merged in TGN0301, TGN0300); 7 multi-cut words ruled (`hugu rinyi lo`, `nga acham v`, `hugu lo`, …). |
| 18 Oct 2026 | R71 revised: `achialv` is a word with its particle apart (`achialv bv` / `ma` / `do`); `achialvbv` → `achialv bv` (17), and the 8 `achi alv(bv)` ruled "very" → `achialv bv`. Doubled particles: `minchi nvnv`, `morta bv nv`; also `hindi agam bv`, `hugu mvbv`. |
| 18 Oct 2026 | `svriminv nv` kept (TGN0908). R72: look-alike words are never merged (`koma`/`kooma`, `lokv`/`lookv`, `achi`/`achialv`, `nw`/`nv`, `bvbv`/`bvvbv`). The early decision `koma` → `kooma` was withdrawn; TGN0906, TGN0908, TGN1777 are `koma` again. |
| 18 Oct 2026 | R70: a particle after a word of 2+ syllables is written apart (also single `-v`). 143 words, 147 sentences. One-syllable roots keep their particle; `-ng` counts as a long vowel, so `svngto`, `vngto`, `mwngto` stay whole. 12 words left for review. |
| 18 Oct 2026 | `lw` → `lww` everywhere (TGN1147). `aadww` → `aadw` "coming time" everywhere (TGN0119, TGN0120); `aadwku` → `aadw ku`. Words of their own, never merged into a look-alike (R72; list in `spelling_distinct_words.json`): `anv` "mother" (other meanings too, not always `aanv`), `sii` "earth, the ground" (not `si`), `aro` "nothing, zero" (not `aaro`), `acho` "silent" (not `achcho`), `dw` "time" (not `hvdw`), `adw` (not `hvdw`). `um` "yes" = `vm`: left as spoken for now since it depends on the speaker; `vm` is the standard. Rule check (`scripts/validate_rules.py`): 23 words left, 20 conflicting with the lexicon (39 places, kept for review in `annotator_local/conflicts.html`) and 3 hesitation sounds (`n`, `ng`, `m`, 8 sentences). |
| 18 Oct 2026 | Lexicon conflicts reviewed (`annotator_local/conflicts.html`, `scripts/import_conflicts.py`): 12 sentences changed (e.g. `pvpw` → `pwpw`, `segoi` → `segui`, `darkido` → `darki do`, TGN0412 `manam`, TGN0596 `da`; `n`/`ng` → `no`/`ngo` in TGN0256, 0286, 0404, 0433), 31 places kept as written (`namv` ×10, `sudu` ×6, `rachik`, `ribolo`, `yu`, `ari`, `mvnam` …; recorded in `spelling_conflicts_kept.json`). TGN0101, TGN0163, TGN0179 held back for a whole-sentence rewrite. |
| 18 Oct 2026 | TGN0101, TGN0163, TGN0179 rewritten to match the audio (letters alone removed). Rule check (`validate_rules.py`): 0 words break a mechanically testable rule. |
| 18 Oct 2026 | §4.3 compounds made consistent (43 sentences): written apart → hyphenated for `akam-tarv`, `abak-abak`, `nyumchi-nyumtv`, `abu-apa`, `seelin-reelin`, `abo-tanyi`, `haalung-haalung`, `nampam-nampam`, `gwwnv-harnv`, `taakw-yaji`, `mwra-keeki`, `dvri-dvgu`, `nyeya-nyeya`, `atu-topo`, `vtwng-taaki`, `kunyi-bokar`, `chvngo-doogo`, `svching-panv` (phrase rules in the normalizer); written as one word → hyphenated: `bak-bak`, `pak-pak`, `milak-vlak`, `dvpa-tvpa`, `yabor-yachi`; `ta-ado` → `taado` (one word). `validate_rules.py` now also checks that a hyphenated compound is never written apart or joined. |
| 18 Oct 2026 (evening) | Annotator save imported: 444 sentences rewritten, 223 confirmed as right, 10 word decisions (e.g. `alvyachok` → `alv yachok`, `ogolodw` → `hugu lo dw`, `taradooku` → `tara dooku`). Direct edits folded in: `svjwk` → `svjak` (TGN0036, 0060, 0090, 0096; `text_original` restored to day-1) and `mvtmmto` → `mootum vm vvmu to` (TGN0082). `segment_words.py`: `-ma` and `-ka` moved from automatic to suggestion (the person kept `cheeka`, `chiyama` whole); the automatic rules now match 156/156. R70: `dutola` → `duto la`, `pikunv` → `piku nv`. §4.3: 12 more compounds hyphenated where written apart (`siti-pota`, `gungri-gungga`, `kurium-kulu`, `dukup-dulik`, `rwga-gaama`, `dvnam-tvngnam`, `svlu-meeru`, `rajo-poolu`, `kilin-haglin`, `nyido-gwngdung`, `nyiram-donyi`, `anv-abu`). Rule check: 15 words left, all in hand-rewritten sentences (22 places, on the conflicts page). |
| 18 Oct 2026 (night) | Annotator save imported: 83 sentences rewritten, 19 confirmed, 3 word decisions (`moodwborta` → `moodw borta`, `dvtungnam` → `dvtung nam`, `rvgagama` → `rwga-gaama`). 0 unreviewed words left. R70: `aaminv` → `aami nv`. §4.3: `dooli-yalam`, `jvtv-kootung` hyphenated. Open: 15 lexicon conflicts in hand-rewritten sentences and `funying` (TGN0742, first transcript `punying`; no `f` in Tagin words), on the conflicts page. |
| 18 Oct 2026 (night) | Conflicts settled by the existing rulings (maintainer asked): changed `funying` → `punying` (§4.1), `sijak` → `svjak` ×3, `oka` → `hoka` (Q3), `rikulo` → `riku lo`, `minvnv` → `minv nv`, `yachoknv` → `yachok nv` (R70), `gaamv` → `gaam v`, `taunam` → `tau nam` ×2, `masugui` → `masu gui` (lexicon); kept as written, as in the morning review: `mvnam` ×4, `yu` ×3, `ari` ×2, `sudu` ×2, `hvbo`. Left to the maintainer (look-alikes, R72): `bvdv`/`bvde` (TGN0512), `gvnv`/`gwwnv` (TGN1272). |
| 18 Oct 2026 (night) | `bvdv` (TGN0512) and `gvnv` (TGN1272) kept as written (maintainer). Rule check: 0 words break a mechanically testable rule; 0 unreviewed words. |
| 18 Oct 2026 (night) | `ngooga` → `ngo gv` and `nooga` → `no gv` (maintainer); `no gv` in TGN0171, TGN0172. Rule book brought up to date: addendum R73–R76, R49/R50/R52/R53/R58 amended to match the review, decision register and effects table; this record (§1–§10); `lexicon/` regenerated by `scripts/export_rulebook_files.py`, with the new files `rulings.csv`, `distinct_words.csv`, `kept_as_written.csv`. |
| 18 Oct 2026 (night) | `koma` "not asking, did not ask" and `kooma` "not wearing, did not wear" added to the words of their own (`distinct_words.csv`). R72 corrected: TGN0109 and TGN0906 are `koma`, TGN0908 and TGN1777 `kooma`, as the maintainer wrote them in the evening review (the earlier note that all three were restored to `koma` was out of date). |
| 18 Oct 2026 (night) | `toktok` → `tok-tok` (TGN0962, TGN0987). The maintainer asked for repeated words to be hyphenated; the other forms that look like a repeat were listed and left as written for now. |
| 19 Oct 2026 | The rule book made self-contained for future normalization: [`NORMALIZATION_GUIDE.md`](NORMALIZATION_GUIDE.md) (order of the rules, data formats, tools, steps for a new corpus, what a person decides); the data moved to `data/` (the phrase rulings out of the code into `spelling_phrases.json`; the built-in standards `am`, `na`, `nyimv`, `vkam`, `takw-yaji` into the rulings); the normalizer, R70 and the rule check moved to `tools/` and take any corpus folder (on a corpus other than Tungon_Speech they use only the lexicon entries marked *general*). `Tungon_Speech/` cleaned to `metadata.jsonl` and `audio/`; its working files moved to `_work/Tungon_Speech/`, old files to `_work/old/`. Checked: the corpus, the rule check, R70, the annotator data and the 8-corpus dry run are identical before and after. R73 corrected: `adw` differs from `hvdw` (§6.1 still writes the plural `adw` as `vdw`). |
| 19 Oct 2026 | **Lardwk_Karv_Speech normalized** with the rule book (`tools/`): 1,114 of 1,663 sentences changed; 16,545 running words, 6,065 different words (from 15,017 and 6,435); only `text` changed; every audio file present. 821 R70 splits kept in `_work/Lardwk_Karv_Speech/spelling_rulings_corpus.json` (the shared rulings untouched). Before it, 281 lexicon entries were marked *speaker-specific* (respellings and vowel length heard from the Tungon speaker, such as `vv` → `v`, `sa` → `saa`), so another corpus does not take them. The tools now apply a ruling again to what it produces, and apply bare `c` → `ch` (R60) and `vla` → `hvla` (§6.1) wherever a split leaves them; Tungon_Speech is unchanged by this. Rule check on Lardwk_Karv: 60 words left for a person (letters alone, word endings, joined `nonu…` forms, 10 words needing more than one cut, `akin akin`, `nampamnampam`). |
| 19 Oct 2026 | Lardwk_Karv_Speech: the maintainer's corrections `nonam` → `nunam` (22), `takyin` → `tagin` (4; `takying` is a word and stays), `taagin` → `tagin`, `tisias` → `tisis` (TCS), `malinvnga` → `mvlin nvngv`, `mindam` → `mintam`, `regvdo` → `regv do`, recorded as Lardwk_Karv rulings (`_work/Lardwk_Karv_Speech/spelling_rulings_corpus.json`); 28 sentences. The maintainer's direct edit of LDK0001 (`gumpu nv aru`) kept as corrected by hand. **R77:** the Mookwng spelling is the standard for every corpus; Mooya words are confirmed by ear and collected in `data/spelling_mooya_mookwng.json` (empty so far; the 570-word list of §5.2 is not on this computer). Review page for Lardwk_Karv: 407 Mooya candidates and 59 rule-check words. |
| 19 Oct 2026 | Lardwk_Karv_Speech, first annotator save: 75 sentences rewritten by listening; 5 Mooya words confirmed and added to `data/spelling_mooya_mookwng.json` (`nyiv` → `nyii v`, `nala` → `naala`, `gvdw` → `gwdw`, `kaalaka` → `kaala ka`, `hoogv` → `hoo gv`; 40 more sentences); 2 more R70 splits. Tungon_Speech unchanged. Left: 415 words that need the annotator, 1,529 sentences to check, 4,535 unreviewed words. |
| 19 Oct 2026 | Character-level rules learned from the Tungon_Speech review tested (`scripts/char_rules.py`): 4,092 decided words (571 respelled). No character change reaches 97% (best with one letter of context: `i` → `v` in `s_n` 25%; with two letters: 60% on 5 cases). Not adopted; the systematic changes are already rules (R60 `c` → `ch`, R63 initial `h`, R33 `nonu` → `nunu`, §5.2 / R77 Mooya → Mookwng). |
| 19 Oct 2026 | **R77 word list loaded:** the maintainer's Mooya vs Mookwng list (671 pairs; `Speech_corpus/others/mooya_vs_mookwng.csv`) cleaned by `scripts/load_mooya_list.py` into `data/mooya_mookwng_list.json` (519 used; the rest and why in `lexicon/mooya_mookwng_list.csv`). It is the normalizer's first step; particles are then split off where the rest is a standard word (`data/standard_vocabulary.json`, the 3,254 reviewed Tungon words). Mooya forms with a meaning of their own (dictionary / GinLish) are held for decision by meaning: `sum`, `vji`, `ogu`, `vsi`, `vkv`, `oo`, `vbi`, `oolin`. Lardwk_Karv: 160 sentences changed (`singnv` → `svngv` 54, `vbv` → `hvbv` 22, `vbolo` → `hvbolo` 19, `vring` → `vrwng` 12, `vdu` → `hvdu` 11, `vdwgo` → `hwdw go` 9, …); hand-corrected sentences untouched. Tungon_Speech: not applied until confirmed (19 sentences would change). |
| 19 Oct 2026 | Maintainer on the Mooya list: `hvmi` → `hvmii` (ruling, every corpus; Tungon 6 sentences), `singnv` → `svngnv` (not `svngv`, another word), `iki`, `vring`, `lvko` stay, `lvku` also correct, `lvkodv`/`lvkodw` both correct (speaker variants). The list's Mookwng side rewritten in rule-book form (224 entries: particles apart, joined phrases split, compounds, `mwnwng`). Lardwk_Karv re-normalized with it; hand-corrected sentences untouched; Tungon unchanged except `hvmi`. |
| 19 Oct 2026 | Maintainer on the Mooya list: `oguglvga` → `hugu lvga`, `ogugukama` → `hugu go kaama`, `vjvlodvbv` → `hvjv loodv bv`, `vmajvka` → `hvma jvka`, `vminyilo` → `hvmii nyilo`, `vkvlvgavbolo` → `hvkv lvga bv hvbolo` (rulings, every corpus; `data/mooya_mookwng_maintainer.json`); `oogv` → `hoogv` or `ho gv` by meaning; `okvku` open. Faster review: (1) R70 on corpora other than Tungon only after a standard stem (670 Lardwk_Karv splits after unknown, mostly misheard, words withdrawn; they stay joined as heard); (2) words GinLish spells the same way accepted only after the full rule check (`scripts/accept_ginlish.py`): 606 of 788 for Lardwk_Karv in `data/accepted_words.json`, final in every corpus; refused: Mooya candidates 138, R70/R49 22, `nonu…`/`ngonu…` 6, letters, vowels alone; (3) keyboard shortcuts in the offline annotator. Lardwk_Karv: 380 words need the annotator, 1,476 sentences to check, 4,105 unreviewed words. |
| 19 Oct 2026 | **Corrections log:** every sentence the annotator rewrites is compared with the text it replaced, and each changed word or phrase is logged (`_work/<corpus>/corrections_log.jsonl`; all corpora in `lexicon/asr_corrections.csv`, 268 pairs, 172 reusable). Reusable corrections are offered in the annotator wherever the same word or phrase occurs again, in any corpus; a phrase decision becomes a phrase rule of that corpus (`_work/<corpus>/spelling_phrases_corpus.json`). Earlier corrections (first save, direct edits) logged afterwards from backups. Lardwk_Karv second save: 97 sentences; 5 Mooya words (`kvvlogv` → `kvvlo gv`, `arogv` → `aro gv`, `aropa` → `aro pa`, `asoo` → `aso`, `laai` → `la ai`); `laaju` → `laju` (Lardwk_Karv). Left: 371 words need the annotator, 1,450 sentences to check, 4,030 unreviewed. Annotator: editing while the clip plays; Ctrl+Space / Alt+P in the editor. |
| 19 Oct 2026 | Maintainer: `alvbv` "well" is one word (R42); `alv bv` → `alvbv` as a phrase ruling in every corpus (Tungon_Speech: 17 places in 14 sentences, also in hand-corrected ones; Lardwk_Karv already wrote it whole). `achialv bv` unchanged (R71). |
| 20 Oct 2026 | Lardwk_Karv third save: 141 sentences in all (44 new), `yajigv` → `yaji gv` (Mookwng list), 141 more changes in the corrections log. Annotator: a stray `/` or `\` (a keyboard typing `/m` for `m`) is dropped before a sentence or word is checked and saved; the importer drops it too. Left: 329 words need the annotator, 1,407 sentences to check, 3,865 unreviewed. |
| 20 Oct 2026 | Lardwk_Karv fourth save: 234 sentences in all (91 new), `svvjak` → `svjak` (Mookwng list), 303 more changes in the corrections log. Left: see the annotator. |
| 20 Oct 2026 | Lardwk_Karv direct edit: `egjampl` → `egjampvl` "example" (LDK0072, LDK0725), kept as a Lardwk_Karv ruling and logged; the find-and-replace had also changed `text_original` in those two rows, restored to the first transcript. |
| 20 Oct 2026 | Maintainer: every spelling of "example" is `egjampvl` (`egjampl`, `egjampul`, `egjampol`, `egjampo`, `egjampu`, `ekjampul`, `ekjampol`; particles apart: `egjampvl bv`, `egjampvl v`, `egjampvl la`, `egjampvl la ai`) — rulings for every corpus; Lardwk_Karv 16 sentences. **Spelling variants** across all corpora found by sound (`scripts/find_variant_groups.py` → `lexicon/variant_groups.csv`: 917 groups, 2,648 variant occurrences), each with its rule-book spelling; offered in the annotator (Lardwk_Karv: 378 words) and, once confirmed, ruled for every corpus. |
| 20 Oct 2026 | Maintainer confirmed: sentences edited by hand are kept as typed in the normalizer's input and logged, and the maintainer's rulings (word rulings, compounds, particles) still apply to them (Tungon 64, Lardwk_Karv 22 edited sentences adjusted). |
| 20 Oct 2026 | Lardwk_Karv fifth save: 239 sentences in all (5 new); 6 spelling variants confirmed, rulings for every corpus: `svjakko` → `svjak`, `meotum` → `mootum`, `okvkaatam` → `okv kaatam`, `mvnyikvnyi` / `manyikinyi` / `mvnyikenyi` → `mvnyi-kenyi`; 26 more changes logged. |
| 20 Oct 2026 | Lardwk_Karv sixth save: 263 sentences in all (24 new); `inglisi` → `inglis` (every corpus); 72 more changes logged. **The annotator's own corrections applied to the other sentences** (`scripts/apply_corrections.py`), only where consistent: the old spelling is not a real word, was never kept in an edited sentence, was always corrected the same way, and is not a one-off rewording: 43 corrections, 124 places in 103 sentences (`nunua` → `nunu a` 18, `takarrvrv` → `takar rvrv` 15, `kaatamre` → `kaatam re` 9, `taging` → `tagin` 8, …); 89 stay suggestions. "Words that need you" shows a different example sentence per word where one exists. |
| 20 Oct 2026 | Withdrawn: the dropping of a stray `/` or `\` in the annotator and the importer (added on 20 Oct without the maintainer asking). The annotator checks typed text as before. |
| 20 Oct 2026 | Lardwk_Karv: clip LDK1317 removed at the maintainer's request (`svkamabolo tabwngago svkvbolu svjak ngunu ssi vkvv`, 5.2 s); audio kept in `_work/Lardwk_Karv_Speech/dropped_audio/`, listed in `dropped_utterances.csv`. 1,662 clips. |
| 20 Oct 2026 | Lardwk_Karv seventh save: 360 sentences in all (97 new, incl. LDK1209); clip LDK1634 removed from the page (`pilu jvrjo kaaralai …`; audio in `dropped_audio/`); 273 more changes logged; 15 more of the annotator's corrections applied to 26 other sentences. 1,661 clips. |
| 20 Oct 2026 | Maintainer rulings (every corpus): `hindwbv` → `hindi bv`, `hindw` → `hindi`, `vbvrido` → `hvbv rido`, `vlanai` → `hvla na ai` (phrase `hvla nv ai` → `hvla na ai` after R68), `mvtlap` → `mvtlvb`, `mingngdvnv` → `mingv dvnv`, `purirulaka` → `puri ru laka`, `jolwkto` / `joolwkto` → `joolwk to`, `singnvlo` → `svngnv lo`, `plage` → `pv lage`, `vbvritokurla` → `hvbv rito kula`. Lardwk_Karv: 31 sentences; Tungon none. |
| 20 Oct 2026 | Tungon_Speech declared finished by the maintainer and locked (`_work/Tungon_Speech/FINISHED`): the normalizer no longer writes to it; it was unchanged by the rulings of 20 Oct. |
| 20 Oct 2026 | Maintainer: `na` / `nv` before `ai` left as R68 has it (`nv`); `na` and `nv` can depend on the speaker. Only `hvla na ai` is fixed. |
| 20 Oct 2026 | Lardwk_Karv: clip LDK1519 removed (part of a rhyme); audio in `dropped_audio/`. 1,660 clips. |
| 21 Oct 2026 | Lardwk_Karv eighth save: 538 sentences in all (178 new); clip LDK1081 removed (audio in `dropped_audio/`); 491 more changes logged; 20 more of the annotator's corrections applied to 41 other sentences. 1,659 clips, 542 edited. Left: 195 words need the annotator, 960 sentences to check, 2,334 unreviewed. |
| 21 Oct 2026 | Lardwk_Karv ninth save: 626 sentences in all (88 new); clip LDK1516 removed (part of the same rhyme as LDK1519; audio in `dropped_audio/`). |
| 23 Oct 2026 | Lardwk_Karv tenth save: 723 sentences in all (97 new). |
| 29 Oct 2026 | Lardwk_Karv eleventh save: 754 sentences in all (31 new; the last "Words that need you" settled by editing their sentences). |
| 29 Oct 2026 | Maintainer: `hvbolo` is one word (R42); phrase ruling `hvbo lo` → `hvbolo` for every corpus (Tungon locked). |
| 29 Oct 2026 | Lardwk_Karv twelfth save: 766 sentences in all (12 new). |
| 29 Oct 2026 | Maintainer: `minbolo` is one word; phrase ruling `minbo lo` → `minbolo` for every corpus. `ngo naam`, `nono`, `aka`, `nyii v`, `s` kept as written in Lardwk_Karv. |
| 30 Oct 2026 | Lardwk_Karv thirteenth save: 1,066 sentences in all (300 new). |
| 30 Oct 2026 | Lardwk_Karv fourteenth save: 1,073 sentences (7 new); `mvlap` → `matlvb` (Lardwk_Karv). |
| 30 Oct 2026 | Lardwk_Karv fifteenth save: 1,075 sentences (2 new). |
| 30 Oct 2026 | Lardwk_Karv sixteenth save: the last word that needed the annotator settled. |
| 31 Oct 2026 | Lardwk_Karv seventeenth save: 1,510 sentences in all (434 new); clips LDK0874, LDK0568, LDK1517, LDK1518, LDK1520 removed (audio in `dropped_audio/`). |
| 31 Oct 2026 | Maintainer: pairs already hyphenated in earlier saves or in Tungon_Speech are hyphenated everywhere (R75): `arium-aru`, `hvbv-hvbv`, `tvru-kaya`, `sinyik-svlv`, `nyemv-nyipak`, `milak-vvlak`, `svkor-rikor`, `bormv-boru`, `regv-doogv`, `hugu-hugu`, `pingko-pingko`, `tvrwng-tvrwng`, `soomin-nyormin`, `pvta-pvga`, `naasu-naam`, `chvnggo-doogo`, `akin-akin` (phrase rulings, every corpus). Hyphenated only in the latest save, left as written (a word the speaker says twice): `svpa svpa`, `nyordv nyordv`, `mwnwng mwnwng`, `aala aala`. |
| 31 Oct 2026 | Lardwk_Karv eighteenth save: 1,511 sentences (1 new). |
| 31 Oct 2026 | Corrections log fixed: a re-saved sentence was compared with its ruled form, so rulings were logged as the annotator's changes (e.g. `hvbolo` → `hvbo lo`). The importer now compares with the typed text; the false entries were removed. |
| 31 Oct 2026 | Tungon_Speech (locked): only `hvbo lo` → `hvbolo` and `minbo lo` → `minbolo` changed, at the maintainer's request; nothing else. |
| 31 Oct 2026 | Maintainer: `nunam`/`unam`, `dumpo`/`dumpu`, `yalwng`/`yalung`, `kanw`/`kaanw`, `nyebu`/`nyibu`, `jaring`/`jvring`, `kinam`/`kainam` are different words with different meanings, not spelling variants; recorded as words of their own (R72, `distinct_words.csv`). |
| 31 Oct 2026 | Tungon_Speech (locked): only `nyemv nyipak` → `nyemv-nyipak` and `soomin nyormin` → `soomin-nyormin` changed (R75), at the maintainer's request. |
| 31 Oct 2026 | Tungon_Speech (locked): `siching` → `svching` in TGN0643, TGN1297, and `siching panv` → `svching-panv` in TGN1099 (Mooya → Mookwng, R77), at the maintainer's request. Tungon now follows the Mooya list fully. |
| 31 Oct 2026 | Mooya → Mookwng list brought in line with both corpora: `silumelu` → `svlu-meeru` (was `svlumeru`; the corpora write `svlu-meeru`, R75). All other Mookwng forms already agree with the corpora (the particle `nv` stays `nv`, R59; `ribolo` kept as the annotator chose). |
| 31 Oct 2026 | Review page for the Mooya → Mookwng list (`annotator_local/mooya_mookwng_review.html`, `scripts/build_mooya_review_page.py`, `scripts/import_mooya_review.py`): 294 entries — 6 with no Mookwng spelling decided, 288 whose Mookwng form has a word found in neither corpus; suggestions from the maintainer's own decisions first (3), else a split into known words (177, to check). No list entry breaks a mechanically testable rule. |
| 31 Oct 2026 | Mooya → Mookwng list: 216 Mookwng forms set by the maintainer on the review page (e.g. `okvku` → `ho kooching`, `pwknamyarnam` → `pwknam-yarnam`, `vdw—vka` → `vdw hvka`, `bunuam` → `bunu vm`, `lvkonyika` → `lvku nyi ka`), 4 kept. Written exactly as typed; 526 pairs now used. Lardwk_Karv unchanged (these words do not occur in it); Tungon locked. 74 entries left on the page. |
| 31 Oct 2026 | Mooya → Mookwng list: the remaining 74 entries kept as they are (maintainer); `ogu—ogu` → `hugu-hugu`. Every entry of the list has now been checked by the maintainer. |
| 31 Oct 2026 | `lexicon/mooya_mookwng_list.csv` simplified (maintainer): columns `mooya, mookwng, note`, the 527 pairs applied, with the maintainer's form where one is set (`note` = maintainer, 225 pairs). The `as_in_list` and `used` columns are removed from it; the full record (every entry, list spelling, used) is kept in `data/mooya_mookwng_entries.csv`, and the entries not applied, with the reason, are in `lexicon/mooya_mookwng_not_applied.csv`. No Mookwng form or corpus text changed. |
| 31 Oct 2026 | `lexicon/mooya_mookwng_list.csv`: the `note` column removed too (maintainer); the list is now two columns, `mooya, mookwng`. Which forms are the maintainer's is recorded in `data/mooya_mookwng_maintainer.json`. |
| 31 Oct 2026 | Lardwk_Karv_Speech: the maintainer reviewed the last 138 sentences not yet edited (save 2026-10-31-12-20): 68 rewritten, 12 re-saved unchanged, 58 "looks right". Every sentence of the corpus is now checked by the maintainer (1,595 edited by hand). Rulings still applied: `hvbo lo` → `hvbolo` (3), R68 `na` → `nv` (1), `nvgw` → `nvgwng` (1). |
| 31 Oct 2026 | **R68 suspended** (maintainer: "keep hv na ai, don't apply the rule, we need to reconsider R68"): `na` → `nv` taken out of the normalizer's word table and out of `data/spelling_rulings.json`; `na` / `nv` are kept as written. Lardwk_Karv_Speech: 34 hand-edited sentences get back the `na` the maintainer typed (LDK0447 `hv na ai`, …). Tungon_Speech is finished and locked: unchanged (it would otherwise get `na` back in 11 sentences). Also: the Lardwk_Karv ruling `nvgw` → `nvgwng` removed; LDK1382 keeps `pvga nvgw nvgwng` as typed. |
| 31 Oct 2026 | Maintainer rulings (every corpus, also in hand-edited sentences): `nonu` → `nunu`, `nonuka` → `nunu ka`, `lvgabv` → `lvga bv` (as §6.1 / R33 / R41); `tani` stays as written in Lardwk_Karv. Lardwk_Karv_Speech: 10 sentences changed (`nonu` 8, `nonuka` 1, `lvgabv` 1). Tungon_Speech locked, unchanged. |
| 31 Oct 2026 | **Lardwk_Karv_Speech finished and locked** (`_work/Lardwk_Karv_Speech/FINISHED`). Workspace cleaned: retired scripts (`import_conflicts.py`, `build_conflicts_page.py`, `import_corpus_review.py`, `build_corpus_review_page.py`), the old conflicts page, `_work/old/` (old review page and automatic-lexicon snapshots), Lardwk_Karv `recheck.json` (done) and Python caches removed. |
| 31 Oct 2026 | **Take_Lusi_Speech: first normalization** (662 clips). Rule book (general lexicon, shared rulings, Mooya → Mookwng list, phrases; R68 suspended), 73 of the maintainer's consistent Lardwk_Karv corrections reused (`apply_corrections.py`, 166 places), R70 after known stems (52 words). 365 sentences changed; words spelled as in Tungon/Lardwk_Karv 47.8% → 58.8%. Not yet reviewed by the maintainer. |
| 31 Oct 2026 | Maintainer rulings (every corpus): `mvnyikinyi` and `mvnyi-kenyi` (and the older `manyikinyi`, `mvnyikenyi`, `mvnyikvnyi`) → `mvnyii-keenyi`; `okochinbv` → `ho kooching bv`; `sibvlwkto` → `sibv lwkto`. Lardwk_Karv_Speech (locked; targeted change on request): 4 sentences (LDK0405, LDK0516, LDK1257, LDK1578). Tungon_Speech: no occurrence. Take_Lusi_Speech: 42 sentences. |
| 31 Oct 2026 | `siching` → `svching` made permanent (maintainer): shared ruling `siching` → `svching`; Tungon lexicon `sichingbv` → `svching bv`, `sichingpanvnyi` → `svching-panv nyi` (they gave `siching`). Tungon_Speech already writes `svching` in all 22 sentences; a re-normalization no longer brings `siching` back (before, only the lock prevented it in TGN0643, TGN1099, TGN1297). No corpus text changed. |
| 31 Oct 2026 | Maintainer: the Take_Lusi candidates normalized (shared rulings): `mvnyingkinyi`, `mvnyikinying`, `mvnyinkinyin`, `mvnyi-keenyi` → `mvnyii-keenyi` (with particles: `mvnyikinyigv` → `mvnyii-keenyi gv`, …; `kumvnyikinyi` → `ku mvnyii-keenyi`, `laakmvnyikinyi` → `laak mvnyii-keenyi`); `okochin`, `hokochin` → `ho kooching`, `hokochinbv`, `hokochingbv` → `ho kooching bv`; `sibvlwk…` → `sibv lwk…`. Take_Lusi: 28 sentences. Lardwk_Karv (locked; targeted): `mvnyi-keenyi` → `mvnyii-keenyi`, LDK0994, LDK1561. |
| 31 Oct 2026 | **One spelling: `mvnying-kinying`** (maintainer, for ASR: one spelling per word). Every form → `mvnying-kinying` in every corpus: `mvnyii-keenyi`, `mvnyi-keenyi`, `mvnyi-kenyi`, `mvnyikinyi`, `mvnyingkinyi`, `mvnyii-keenyii`, `mvnyii-kinyii`, `mvnyikyin`, `mvnyikni`, `mvnyiknyi`, `mvnyiknin`, `minyikinyi`, `mvnyikvyi`, `mvnyikanyi`, `mvnyikvnyi`, `manyikinyi` (with particles: `… gv`, `… si`, `… ngv`; `vlamvnyikvnyi` → `hvla mvnying-kinying`). Lardwk_Karv (locked; targeted): 6 sentences. Take_Lusi: re-normalized. Tungon: no occurrence. |
| 31 Oct 2026 | **`mvnying-kinying`: three accepted spellings, by pronunciation** (maintainer, replaces the single spelling of the same day): `mvnying-kinying` (short vowels), `mvnyii-keenyii`, `mvnyii-kinyii` (long vowels); listed in the new `data/spelling_variant_choices.json`. Lardwk_Karv (locked; targeted): `mvnyi-kenyi` (4) and `mvnyi-keenyi` (2) → `mvnyii-keenyii`; `mvnying-kinying` (2) kept. Take_Lusi: the ASR forms get the closest spelling by their letters (`mvnyikinyi` → `mvnyii-kinyii`, `mvnyingkinyi` → `mvnying-kinying`, …): 51 `mvnyii-kinyii`, 8 `mvnying-kinying`, to be confirmed by listening. The annotator offers the three spellings as buttons in "Sentences to check" (57 sentences). Take_Lusi annotator built (`annotator_local/Take_Lusi_Speech/`). |
| 31 Oct 2026 | **Take_Lusi writes `mvnyii-kinyii`** (maintainer: the speaker's form). Corpus rulings `mvnying-kinying`, `mvnyii-keenyii` → `mvnyii-kinyii` (`_work/Take_Lusi_Speech/spelling_rulings_corpus.json`): all 59 occurrences now `mvnyii-kinyii`. The annotator no longer offers the three spellings for a corpus whose own rulings settle the group (`build_annotation_data.py`). 20 Take_Lusi sentences edited by hand imported (TKLS0019–TKLS0139). |
| 31 Oct 2026 | Take_Lusi annotation save (18:02) applied: 9 more sentences edited by hand (29 in all), 1 marked "looks right". |
| 1 Nov 2026 | **`mimbolo` = `minbolo`, one word** (maintainer): root `min-` (`minto`, `mintu`, `mindw`, `minma`/`mima`, `minbolo`/`mimbolo`); `m` or `n` as the speaker says, both kept. A different root `mi` "blow" (`mima`, `mito`, `miyo`): `mima` is decided by meaning, never merged. Shared phrase ruling `mimbo lo` → `mimbolo` (data/spelling_phrases.json). Take_Lusi: 54 hand-edited sentences imported (save 19:06), `mimbolo` in TKLS0086, 0256, 0477 and the not yet edited ones; `chinbv` → `kooching bv` (17 places) and `vnamai` → `hvnam ai` from the corrections log. Lardwk_Karv (locked; targeted, only `mimbo lo` differs from the dry run): 11 sentences. Tungon (locked): TGN0672 only, edited directly (a full run would bring back `na` in 11 sentences, R68 suspended). |
| 1 Nov 2026 | Take_Lusi annotation save (21:39) applied: 151 sentences edited by hand in all, 1 "looks right". Reused from the corrections log (Take_Lusi): `komputor` → `kompiutor`, `oko ngv` → `ho koongv`, `kakatvka` → `kaaka tvka`, `pvrido` → `pvri do`, `chato` → `chaato`, `lvkuta` → `lvku ta`, `sikato` → `si kaato`, `bvdw` → `bwdw`, `svlung` → `svlu`, `himi` → `himii`, `kokubolo` → `pvku bolo`. Open: TKLS0037 typed `svre`, but the corpus ruling `svre` → `svree` (from LDK0416) writes `svree`. |
| 1 Nov 2026 | **`svre` / `svree`: the person's judgement, never automatic** (maintainer: in Take_Lusi the speaker contrasts how it was written before and how it is written now). Take_Lusi corpus ruling `svre` → `svree` removed; both added to data/spelling_distinct_words.json. TKLS0037 keeps `svre` as typed; TKLS0298, TKLS0300 (not yet edited) put first in "Sentences to check". |
| 1 Nov 2026 | Take_Lusi annotation save (10:26): "Words that need you" done, 389 sentences edited by hand in all, 1 "looks right". 15 corrections reused from the corrections log (21 places; `taima` → `taim a`, `ongonu` → `ho ngunu`, `anyigv` → `anyi gv`, `kaalara` → `kaalar a`, …); R70 added `arinv` → `ari nv`. Open: the typed `tarw` (TKLS0165, TKLS0276; `tarv` typed in TKLS0282), `arinv` (TKLS0009), `hvjakpi` (TKLS0454), `takgin` (TKLS0253) are changed by Take_Lusi rulings; the maintainer is asked. |
| 1 Nov 2026 | Maintainer: `takgin` → `tagin` made a shared ruling (every corpus); TKLS0253 reads `tagin`. |
| 1 Nov 2026 | Maintainer: `tarw`/`tarv` left as it is (Take_Lusi ruling `tarw` → `tarv` kept); `arinv` and `hvjakpi` follow Lardwk_Karv: `ari nv` (as `ari bv`, 32 in LDK), `hvjakpi` one word (5 of 6 in LDK). Take_Lusi ruling `hvjakpi` → `hvjak pi` removed; TKLS0443 keeps `hvjak pi` as typed. |
| 1 Nov 2026 | Maintainer: TKLS0443 `hvjak pi` → `hvjakpi` (Take_Lusi phrase ruling). |
| 1 Nov 2026 | Take_Lusi annotation save (10:54) applied: 414 sentences edited by hand in all, 1 "looks right". Reused from the corrections log: `jidw` → `jiidw` (3), `kapital` → `kepitel`, `tvlakai` → `tvla ka ai`, `kalarv` → `kalar v`, `mintar sijon` → `uintar sijvn`, `apiabvsi` → `apia bv si`. |
| 1 Nov 2026 | Take_Lusi annotation save (10:59) applied: 421 sentences edited by hand in all. |
| 1 Nov 2026 | Take_Lusi annotation save (11:02) applied: 424 sentences edited by hand in all; "Words that need you" empty (0). |
| 3 Nov 2026 | Take_Lusi annotation save (18:00): "Sentences to check" done, 619 sentences edited by hand in all, 1 "looks right". Open: typed `sijvnv` (TKLS0483, R70 added `sijvnv` → `sijv nv`), `milala` (TKLS0550, ruling → `mila la`), `lwkbolo` (TKLS0326, ruling → `lwkbo lo` from LDK0792), `akinv` (TKLS0548, shared ruling → `akin v`); the maintainer is asked. |
| 4 Nov 2026 | **`lwkbolo` one word** (maintainer, every corpus): shared phrase ruling `lwkbo lo` → `lwkbolo`; Take_Lusi ruling `lwkbolo` → `lwkbo lo` (from LDK0792) removed. Take_Lusi: 5 places (TKLS0326 keeps the typed `lwkbolo`). Lardwk_Karv (locked; targeted, only `lwkbo lo` differs from the dry run): 8 places. Tungon: none. Taliha already `lwkbolo`. |
| 4 Nov 2026 | Take_Lusi annotation save (18:50): the 42 sentences never opened checked (24 edited, 18 "looks right"). All 662 clips annotated: 643 edited by hand, 19 "looks right". Annotator lists empty. |
| 4 Nov 2026 | Maintainer, after listening: TKLS0483 `sijvnv` → `sijvn v` (this sentence only; typed text changed in the normalizer input, logged). |
| 4 Nov 2026 | Maintainer: TKLS0550 `mila la` and TKLS0548 `akin v` kept (R70, as in every corpus). No open questions left for Take_Lusi. |
| 4 Nov 2026 | **Take_Lusi_Speech finished and locked** (maintainer): `_work/Take_Lusi_Speech/FINISHED`. 662 clips: 643 edited by hand, 19 "looks right". |
| 4 Nov 2026 | **Ayo_Sarpa_Speech started** (212 clips, 18 min): normalized with the rule book, 20 corrections reused from the finished corpora (24 places), R70 loop (27 splits). Words spelled as in the finished corpora: 54.5% → 69.5%. Annotator built (`annotator_local/Ayo_Sarpa_Speech/`): 192 words that need you, 193 sentences to check, 389 unreviewed. |
| 4 Nov 2026 | Ayo_Sarpa_Speech, Sentences to check done (maintainer): 185 rewritten, 8 "looks right". Typed text wins: reused corpus rulings `bolu`→`bulu`, `dvro`→`dero`, `mana`→`manv`, `siro`→`si rv` removed (they undid 7 typed sentences). 2 own corrections applied (`lwwv`→`lww v`, `siyv`→`siyi`). Left: 13 words that need you; 19 clips not opened. |
| 4 Nov 2026 | Ayo_Sarpa_Speech, the 19 unopened clips done (maintainer): 10 more rewritten, 9 more "looks right". All 212 clips opened (195 edited, 17 "looks right"); typed text checked, all kept. Nothing left to review. |
| 4 Nov 2026 | Ayo_Sarpa_Speech finished and locked (`_work/Ayo_Sarpa_Speech/FINISHED`). **Tagin_Proverbs_Female_Speech started** (34 clips, 2.9 min, 6 speakers): normalized with the rule book, 7 corrections reused from the finished corpora (7 places), R70 loop (0 splits). Annotator built (`annotator_local/Tagin_Proverbs_Female_Speech/`): 72 words that need you, 34 sentences to check, 136 unreviewed. |
| 4 Nov 2026 | Tagin_Proverbs_Female_Speech, first save (maintainer): 13 sentences rewritten, typed text all kept. PRV03_0011 audio trimmed to 0–7.70 s (was 13.17 s; the rest after `laju ai` is not speech); original in `_work/Tagin_Proverbs_Female_Speech/trimmed_audio_original/`, listed in `trimmed_audio.csv`. Left: 42 words that need you, 20 sentences to check. |
| 4 Nov 2026 | Tagin_Proverbs_Female_Speech, Sentences to check (20) done (maintainer): 33 of 34 clips now edited by hand, typed text all kept. PRV04_0013 not yet opened (recheck.json); 1 word left (`do`, LDK had `hvdo`). |
| 4 Nov 2026 | Tagin_Proverbs_Female_Speech: PRV04_0013 "looks right" (`do` kept). Direct edit in metadata.jsonl: PRV01_0003 `sulin` → `suulin` (carried into the normalizer input). All 34 clips done, nothing left to review. |
| 4 Nov 2026 | **Tagin_Proverbs_Female_Speech finished and locked** (maintainer): `_work/Tagin_Proverbs_Female_Speech/FINISHED`. 34 clips: 33 edited by hand, 1 "looks right"; PRV03_0011 trimmed to 7.70 s. |
| 4 Nov 2026 | **Baman_Gyama_Speech started** (251 clips, 20.8 min, one male speaker BMGM): normalized with the rule book, 28 corrections reused from the finished corpora (62 places), R70 loop (0 splits). Words spelled as in the finished corpora: 44.8% → 58.1%. Annotator built (`annotator_local/Baman_Gyama_Speech/`): 288 words that need you, 235 sentences to check, 783 unreviewed. |
| 4 Nov 2026 | Baman_Gyama_Speech, first save (maintainer): 25 sentences rewritten, typed text kept (BMGM0196 `kunamv` → `kunam v` by the shared ruling). 2 own corrections copied (`sitwng`→`svtwng`, `svlungrakrenyi`→`sulung rakre nyi`). BMGM0127 audio trimmed to 2.55–7.055 s (the words before `svbv ngv tvvto kula` cut, text now starts there); original in `_work/Baman_Gyama_Speech/trimmed_audio_original/`. Left: 241 words that need you, 210 sentences to check. |
