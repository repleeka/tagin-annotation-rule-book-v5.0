# The Tagin Annotation Rule Book — Edition 5.2 (draft addendum)

**Status:** draft, 18 October 2026 (updated at the end of the day). It amends edition 5.1
(6 October 2026) and is read together with `tagin_annotation_book.pdf`. Section and ruling numbers
refer to that book. The maintainer's rulings R61–R76 are in force; the rest stays a draft until the
maintainer accepts it (Chapter 22).

**Where the rules come from.** The rulings below record how the Tungon_Speech corpus was annotated
by hand between 16 and 18 October 2026. At the end of 18 October the whole corpus had been reviewed:

- 1,764 recorded utterances, each checked against its audio
- 925 sentences corrected or rewritten by hand by the annotator
- 1,318 word-level spelling decisions, and 184 word and 33 phrase rulings
- 13 clips of noise or babble removed
- 0 words left unreviewed, and 0 words that break a rule a program can check

Each ruling gives the pattern, its examples, and how consistently the annotator followed it. The
consistency figure is measured with the annotator's answer hidden: the share of their decisions that
the rule reproduces. The full list of decisions is in
[`lexicon/tungon_speech_spelling_lexicon.csv`](lexicon/tungon_speech_spelling_lexicon.csv).

**For review.** [`EDITION_5.2_REVIEW_RECORD.md`](EDITION_5.2_REVIEW_RECORD.md) holds everything a
reviewer needs:
- the corpus figures and the clips removed
- how the annotation was done, and the evidence behind each ruling
- the rules tried and rejected
- known inconsistencies, data files, tools, and how to repeat the work
- what is still to do

---

## 1. Summary of changes

| Area | What changes | Rulings |
|---|---|---|
| Particles (§7.2) | A particle after a full word is written apart, also after a word not seen before | R49–R51 |
| Joined words (§7.2) | Two words written together are written apart | R52 |
| Hyphen (§4.3) | Paired compounds take a hyphen; more attested compounds | R53 |
| Numerals (App. B) | A noun and the classifier-numeral after it are two tokens | R54 |
| `-nv` (App. A.1) | `-nv` after a stem in `-ng` is written apart | R55 |
| Names (R35) | Every name, not only *jisu*, is written apart from `nyi` | R56 |
| Spelling (§6.1) | Standard forms for frequent variants | R57–R60 |
| Maintainer's rulings | `donyi`/`doonyi`, `lokv`/`lookv`, initial `h`, `bak-bak`, `nyemv`, `taakw-yaji`, `vm`, `nv` | R61–R68 |
| Particles (§7.2) | Particles written apart in 19 words; general syllable rule; `bvbv`, `achialv`; look-alikes never merged | R69–R72 |
| Words of their own (§6.3) | `anv`, `sii`, `aro`, `acho`, `dw`, `aadw`, `adw` and words kept as written; `lw` → `lww`, `aadww` → `aadw` | R73 |
| `um` / `vm` | `vm` is the standard; `um` left as spoken for now | R74 |
| Hyphen (§4.3) | A compound is written the same way everywhere | R75 |
| Letters (§4.1) | A letter alone is not a word; no `f` in Tagin words | R76 |
| Loanwords (§5.4) | More attested loanwords | §5.4 below |
| Speech data | New conventions for ASR and TTS transcripts | §8a below |

---

## 2. Particles written apart (amends §7.2)

### R49 — A particle after a full word is written apart

A tense, aspect, mood or case particle (Appendix A) that ends a word is written as its own token,
**whether or not the word before it is known**. The part before the particle must be a full word of
at least five letters (four for `-gv`, `-ma`, `-ka`, `-ro`, `-du`).

| Particle | Examples |
|---|---|
| `-do` | `palado` → `pala do`; `kangodo` → `kango do`; `japkindo` → `japkin do`; `rikardo` → `rikar do` |
| `-to` | `apchoto` → `apcho to`; `haamuto` → `haamu to`; `dorkarto` → `dorkar to`; `gokdumto` → `gokdum to` |
| `-la` | `yanila` → `yani la`; `harchakla` → `harchak la`; `bvngtola` → `bvngto la`; `tamurla` → `tamur la` |
| `-ro` | `rigakro` → `rigak ro`; `machiro` → `machi ro`; `atarro` → `atar ro` |
| `-re` | `machinre` → `machin re`; `kaamorre` → `kaamor re`; `aamare` → `aama re` |
| `-du` | `tvchadu` → `tvcha du`; `babamdu` → `babam du` |
| `-ka` | `guyoka` → `guyo ka`; `bokcheka` → `bokche ka` |
| `-gv` | `lvkwnggv` → `lvkwng gv`; `bunyigv` → `bunyi gv` |
| `-ma` | `joknyima` → `joknyi ma`; `dvdwma` → `dvdw ma` |
| `-pa` | `jokdumpa` → `jokdum pa`; `dvgakpa` → `dvgak pa` |
| `-nyi` | `minrinyi` → `minri nyi`; `chijinyi` → `chiji nyi` |
| `-bv`, `-lo`, `-nv`, `-gu` | `agambv` → `agam bv`; `yarbolo` → `yarbo lo`; `aakumnv` → `aakum nv`; `achamgu` → `acham gu` |

**Consistency:**
- After a word the annotator had written themselves, the splits `-gv -ro -du` (4+ letters) and
  `-do -la -nyi -re -pa` (5+ letters) match every decision: 158 of 158 at the end of the review.
- `-ma` and `-ka` after 4+ letters were automatic until the evening of 18 October. The annotator then
  kept `cheeka` and `chiyama` whole, so they are now decided word by word: `joknyi ma`, `guyo ka`,
  but `cheeka`, `chiyama`.
- After any word, the cut at `-do -to -la -ro -re -du -ka` (5+ letters) was right 128 times of 128.
- `-bv`, `-lo`, `-nv` and `-gu` are split in most cases, but are decided word by word. R70 makes the
  syllable count decide them.

### R50 — What stays one word

These look like a word and a particle but are written as one word:

- **Short forms**, where the part before the particle is short: `dvnv`, `madv`, `gamso`, `mabv`,
  `gubv`, `rito`, `bolo`, `dunv`, `baagv`, `dvbv`, `dvku`.
- **A one-letter `-a`**: `kaama`, `nunua`, `dooria`, `ninyia`. **A one-letter `-v`** stays whole
  only after a one-syllable word or in the cases listed under R70 (`alakv`, `mabvkv`, `amvv`).
  After a word of two or more syllables it is written apart: `akin v`, `tagin v`, `kunam v`,
  `nyibu v` (R69, R70).
- **A one-syllable verb + `pa`**: `mimpa`, `dvpa`, `tvpa`, `kaapa`, `ripa`, `doopa`, `lvpa`, `dumpa`,
  `gokpa`, `svpa` (R69).
- **Fixed endings** kept as a unit:

  | Ending | Examples |
  |---|---|
  | `-toku` | `jitoku`, `mintoku`, `matoku` |
  | `-laju` | `jilaju`, `sulaju` |
  | `-laila` | `naalaila` |
  | `-rido` | `vbvrido`, `amrido` |
  | `-ndo`, `-ndu` | `chindo`, `guindo`, `chindu` |
  | `-jito` | `minjito` |
  | `-ngto` | `svngto` |

  The ending `-kula` is usually kept (`tokula`, `mvlakula`, `pikula`). It is split where `-la`
  follows a verb in `-ku`: `hiku la`, `laku la`, `tvku la`.
- **Words of R42**, and these words checked against the audio: `bvlwkto`, `sikarla`, `chungnv`,
  `ikibunyi`, `cheeka`, `chiyama`. (`mvrakeki`, kept whole in the first draft, is the compound
  `mwra-keeki`, R75.)

### R51 — Cut before a longer word, not before the particle

If a word ends in another word, the cut goes before that whole word:

| Written together | Standard | Not |
|---|---|---|
| `puritvla` | `puri tvla` | ~~puritv la~~ |
| `mvdumsula` | `mvdum sula` | ~~mvdumsu la~~ |
| `alvjado` | `alv jado` | ~~alvja do~~ |
| `ikikaato` | `iki kaato` | ~~ikikaa to~~ |
| `svchinyido` | `svchi nyido` | ~~svchinyi do~~ |
| `uyujeka` | `uyu jeka` | ~~uyuje ka~~ |
| `uyubardo` | `uyu bardo` | ~~uyubar do~~ |
| `nyidamvla` | `nyida mvla` | ~~nyidamv la~~ |

Examples of such longer words: `tvla`, `mvla`, `sula`, `jado`, `kaato`, `nyido`, `jeka`,
`bardo`, `taro`, `kumla`.

---

## 3. Joined words, compounds and numerals

### R52 — Two words written together are written apart

Two words written as one are separated: `mirigaam` → `miri gaam`; `kulukuryum` → `kulu kuryum`;
`angagaam` → `anga gaam`; `svchinyido` → `svchi nyido`. If the two words form a paired compound,
they take a hyphen instead (R53, R75): `rajopoolu` → `rajo-poolu`, `rvgagama` → `rwga-gaama`.

This holds for 525 of 587 decided cases (89%). The rest are single words that only look like two:
`ikibunyi`, `okampaklo`, `taado`. Joined words are therefore separated after checking the audio,
never automatically.

### R53 — Paired compounds take a hyphen (extends §4.3)

A compound of two parts that pair, rhyme or repeat is one token with one hyphen.

- **From the speech corpus:** `achar-abar`, `kosok-korok`, `bvngdv-bvngdv`, `kaadv-kaadv`,
  `gvin-gvin`, `padv-padv`, `svnwng-svmin`, `tapum-tarup`, `ator-torya`, `cherin-cherv`,
  `kaachik-doochik`, `lakchik-lakbik`, `nyumchi-nyumtv`, `rioktv-boktung`, `taakw-yaji`,
  `nampam-nampam`, `abu-abu`, `abu-apa`, `anv-abu`, `achi-riabu`, `seelin-reelin`, `dvri-dvgu`,
  `mwra-keeki`, `akam-tarv`, `gwwnv-harnv`, `chvngo-doogo`, `abo-tanyi`, `vtwng-taaki`,
  `siti-pota`, `gungri-gungga`, `kurium-kulu`, `dukup-dulik`, `rwga-gaama`, `dvnam-tvngnam`,
  `svlu-meeru`, `rajo-poolu`, `kilin-haglin`, `nyido-gwngdung`, `nyiram-donyi`, `dooli-yalam`,
  `jvtv-kootung`, `milak-vlak`, `dvpa-tvpa`, `yabor-yachi`, `paakup-paalik`, `mvtu-mvkik`,
  `soosin-sooyin`. The full list (184 in the corpus) is in
  [`lexicon/hyphenated_compounds.csv`](lexicon/hyphenated_compounds.csv).
- **Already in §4.3:** `si-donyi`, `abu-tanyi`, `atu-topo`, `kunyi-bokar`, `nyiku-mvku`,
  `loonyi-loum`, `svching-panv`, `poolu-alu`.

A particle after the compound stays apart: `taakw-yaji nyi`, `svnwng-svmin v`, `si-donyi gv`.

A word said twice and written with a hyphen keeps the hyphen (R64): `bak-bak`, `pak-pak`,
`dwk-dwk`, `byak-byak`, `hor-hor`, `gvin-gvin`, `kaadv-kaadv`, `padv-padv`, `bvngdv-bvngdv`.

### R54 — Noun + classifier-numeral are two tokens (applies Appendix B)

The classifier-numeral is one token (§3.6), and the noun it counts is written apart from it:
`subudorkin` → `subu dorkin` "one mithun". Likewise `subu dornyi` "two mithuns",
`subu dorrom` "three", `subu dorpi` "four".

The classifiers `dor-`, `pv-`, `car-`, `tak-`, `bar-`, `bor-`, `rum-`, `kar-`, `paa-` and `bung-`
are separated this way. Words such as `donyi` "sun" and `bunyi` "they two" are not
classifier-numerals and are never split.

### R55 — `-nv` after a stem in `-ng` is written apart

`bardungnv` → `bardung nv`; `koodungnv` → `koodung nv`; `rimchingnv` → `riumching nv`.

A short form stays whole: `chungnv`.

### R56 — Every name is written apart from `nyi` (extends R35)

Examples: `talin nyi`, `martwng nyi`, `netaji nyi`, `meri nyi`, `kristo nyi`, `abu-tanyi nyi`,
`riumching nyi`, `taakw-yaji nyi`, `svching panv nyi`.

---

## 4. Standard spellings (amends §6.1)

### R57 — "When" is two tokens: `hwdw lo` (amends R40)

R40 wrote Mooya `vdwlo` as `hwdwlo`. In line with R41 (particles written apart), it is now
`hwdw lo`.

### R58 — One spelling for frequent variants

These replacements apply as whole tokens:

| Variant | Standard | Note |
|---|---|---|
| `ngonu`, `ngono` | `ngunu` / `nunu` | "we" / "you all" (cf. R33) |
| `mvnwng`, `mvwnwng` | `mwnwng` | "all, everyone" |
| `mvngla`, `mvngto` | `mwngla`, `mwngto` | `mvnam` → `mwnam` only where the audio has `w`: the annotator kept `mvnam` in 6 sentences (R73) |
| `ogu`, `vgu` | `hugu` | "what"; also `ogulo` → `hugu lo`, `oguaringbv` → `hugu aring bv` |
| `vjak` | `hvjak` | "now" |
| `vkv`, `vka`, `vma`, `vnam`, `vdo`, `vya`, `vkam` | `hvkv`, `hvka`, `hvma`, `hvnam`, `hvdo`, `hvyv`, `hvkam` | initial `h` written (R63) |
| `donyi` (standalone) | `doonyi` | the sun; in compounds `donyi` (R61) |
| `dabid` | `debid` | as in GinLish |
| `loko`, `lookv` meaning "from" | `lokv` | "from (there)"; `lookv` in `alo lookv` is another word (R62) |
| `nyimv` | `nyemv` | "woman" (R65) |
| `am` | `vm` | object marker (R67) |
| `na` | `nv` | relative particle (R68) |
| `jaring`, `halung`, `chala`, `koching` | `jaaring`, `haalung`, `chaala`, `kooching` | long vowels (cf. R38). Not `koma` → `kooma`: they are different words (R72) |
| `svjwk`, `sijak` | `svjak` | annotator's direct corrections, 18 Oct |
| `lw` | `lww` | everywhere (R73) |
| `aadww` | `aadw` | "coming time"; `aadwku` → `aadw ku` (R73) |
| `funying` | `punying` | no `f` in Tagin words (R76) |
| `ngooga`, `nooga` | `ngo gv`, `no gv` | pronoun + particle `gv`, two tokens (maintainer, 18 Oct) |
| `nyemu`, `ngemu` | `ngeemu` | |
| `ahtu`, `ahto` | `atu` | |
| `rimching`, `rumching…` | `riumching…` | as in `riumchingjering` |

The complete list of 1,318 decisions is in the lexicon file. Its `reuse` column says how far each one
can be trusted on another corpus:
- **general** (968): a spelling rule, applied to every corpus.
- **speaker-specific** (281): a respelling or vowel length as this speaker says the word
  (`vv` → `v`, `sa` → `saa`, `rongo` → `rvngo`). On another speaker it is checked by ear. The
  standards the rule book sets for everyone (R58: `ngunu`, `mwnwng`, `hugu`, `jaaring`, …; loanwords
  §5.4; compounds R75) stay *general*.
- **check before reuse** (49): a mishearing in a single recording, such as `kaaa` → `kama` or
  `d` → `gv`. It corrects one transcript and is not a spelling rule.
- **by meaning only** (20): the word as written is also a word of its own (R73), such as `anv`
  "mother" vs `aanv`, or `sii` "earth" vs `si`. Decide it by listening, never automatically.

### R59 — The pronoun `nw` and the particle `nv`

The third-person pronoun (he, she, self) is written `nw`. The relative particle "one who, that which"
is written `nv` (Appendix A.1). Where a split leaves `nv` as a particle, it stays `nv`: `aakum nv`,
`bardung nv`.

### R60 — Lowercase letters only, also in loanwords

No `c` without `h`, and no `f`, `q` or `x` in native words (§4.1). Bare `c` is corrected to `ch`:
`gocin` → `gochin`, `yacok` → `yachok`. This was applied to the whole corpus by the normalizer, not
word by word.

---

## 5. Loanwords (amends §5.4)

Loanwords are written as the speakers in the corpus pronounce them:

| English | Tagin |
|---|---|
| school | `iskul` |
| hospital | `hospitel` |
| college | `kolej` |
| festival | `pestibel` |
| ice cream | `aiskrim` |
| apple | `epvl` |
| David | `debid` |
| Amminadab | `aminadab` |
| eighteen | `ettin` |
| sixteen | `sikstin` |
| election | `elekson` |
| attendance | `atendens` |
| celebration | `selebresvn` |
| cricket ball | `kriket bol` |
| motorcycle, scooter | `motor saikil iskutar` |
| 1970s, said "nineteen seventy …" | `naintin sebenti por` |
| 2024, said "twenty twenty-four" | `tuenti tuenti por` |

A number said in English is written as the words that are said, not as digits.

---

## 8a. Transcribing speech (new section, after Chapter 8)

These conventions apply to speech corpora prepared for ASR and TTS.

1. **Write what is said.** The transcript follows the audio, not a text the speaker read. Where a
   reader departs from the printed Bible text, the transcript records the reading.
2. **Repetitions and false starts stay** when they are heard, such as a word cut off and said again:
   `nokv gv abu ab, nokv gv ab`.
3. **Three fields:**

   | Field | Content |
   |---|---|
   | `text` | Standard spelling, lowercase, no punctuation (for ASR) |
   | `text_punct` | The same words with punctuation, where a person added it (for TTS): `ngo naam aanv hvyv la? ngo naam, ngo no naam aanwng do.` |
   | `text_original` | The first transcript, never changed |

4. **Noise is removed, not transcribed.** A clip that holds only babble, laughter or noise
   (`aaaoaa baa a a`) is dropped and listed in `dropped_utterances.csv`.
5. **A sentence corrected by hand is final.** Later automatic normalization does not change it. The
   only exception is a ruling of the maintainer (R61–R76), which applies to every sentence,
   including those corrected by hand, and to `text_punct`.
6. **Automatic changes are checked first.** A rule is applied automatically only where it matched
   the annotator's own decisions at least 97% of the time. Everything else is a suggestion that a
   person accepts or rejects. A rule that disagrees with a single new decision is withdrawn from
   automatic use (as `-ma` and `-ka` were, R49).
7. **A rule check before release.** Every transcript is checked by a program against the rules it
   can test (§4.1 letters, §2.2 endings, §4.3 hyphens and compounds, §6.1 table, R35/R56, R49/R70,
   the maintainer's rulings, the lexicon). A place that breaks one is either corrected or decided by
   the annotator and recorded. Tungon_Speech passed with 0 on 18 October 2026.
8. **A hand correction never silently undoes a rule, and a rule never silently undoes a hand
   correction.** Where they disagree, the place is shown to the annotator, who decides by listening.

---

## Decision register additions (Appendix G)

| ID | Question | Ruling | See |
|---|---|---|---|
| R49 | Is a particle after an unknown word written apart? | Yes, after a full word of 5+ letters (4+ for `-gv -ro -du`; `-ma`, `-ka` decided word by word) | §2 |
| R50 | Which forms stay whole? | Short forms, one-letter `-v`/`-a`, the endings `-toku -laju -laila -rido -ndo -jito -ngto`, usually `-kula` | §2 |
| R51 | Where to cut when a word ends in another word? | Before that word (`puri tvla`) | §2 |
| R52 | Two words written as one? | Written apart, after checking the audio | §3 |
| R53 | Paired compounds? | One hyphen; particles apart | §3 |
| R54 | Noun + classifier-numeral? | Two tokens (`subu dorkin`) | §3 |
| R55 | `-nv` after `-ng`? | Written apart (`bardung nv`) | §3 |
| R56 | Name + `nyi`? | Always two tokens, for every name | §3 |
| R57 | "When"? | `hwdw lo` (amends R40) | §4 |
| R58 | Frequent variants? | Table in §4 | §4 |
| R59 | `nw` or `nv`? | Pronoun `nw`; relative particle `nv` | §4 |
| R60 | Bare `c`? | `ch` (`gocin` → `gochin`) | §4 |
| R61 | `donyi` or `doonyi`? | Standalone `doonyi`; in compounds `donyi` | §6 |
| R62 | `lokv` or `lookv`? | Different words: `lokv` "from (there)"; `lookv` as in `alo lookv` "six days, the sixth day" | §6 |
| R63 | Initial `h`? | Preferred: `hugu`, `hvjak`, `hvkv`, `hvkam` | §6 |
| R64 | Repeated word? | Stays hyphenated: `bak-bak` | §6 |
| R65 | "Woman"? | `nyemv` | §6 |
| R66 | `taakw-yaji` or `takw-yaji`? | `taakw-yaji` | §6 |
| R67 | `am` or `vm`? | `vm` | §6 |
| R68 | `-na` or `-nv`? | `nv` preferred; `na` is a speaker variant | §6 |
| R69 | Particles in words kept whole until now? | Written apart in 19 listed words; `ngonyi`/`ngunyi` and verb + `pa` (`mimpa`, `dvpa`, `tvpa`) stay whole | §6 |
| R70 | When is a particle written apart? | After a word of two or more syllables; after a one-syllable root it stays joined. With the single `v` too | §6 |
| R71 | `bv bv`, `achialv`, `achi`? | `bvbv` one word; `bvvbv`/`bvvbw(w)` one word; `achialv` is a word and its particle is written apart (`achialv bv`, `achialv ma`, `achialv do`; amends R42); `achi` "brother" decided by meaning | §6 |
| R72 | Which look-alike words are never merged? | `koma`/`kooma`, `lokv`/`lookv`, `achi`/`achialv`, `nw`/`nv`, `bvbv`/`bvvbv` (table in §6) | §6 |
| R73 | More words of their own? | `anv`, `sii`, `aro`, `acho`, `dw`, `aadw`, `adw`; words kept as written by listening; `lw` → `lww`, `aadww` → `aadw` | §6 |
| R74 | `um` or `vm` "yes"? | `vm` is the standard; `um` left as spoken for now | §6 |
| R75 | A compound written apart or joined somewhere? | Hyphenated everywhere (`mwra-keeki`, `bak-bak`); `ta-ado` → `taado` | §6 |
| R76 | A letter alone (`n`, `ng`, `m`)? `f`? | Not a word: write the word said or rewrite the sentence; no `f` (`funying` → `punying`) | §6 |
| — | `ngooga`, `nooga`? | `ngo gv`, `no gv` | §4 (R58) |
| R77 | Mooya or Mookwng spelling? | Mookwng, in every corpus; each Mooya word confirmed by ear once (`data/spelling_mooya_mookwng.json`) | §6 |

---

## 6. The maintainer's rulings (R61–R76)

These were ruled by the maintainer on 18 October 2026 and are applied to the whole Tungon_Speech
corpus, sentences corrected by hand and `text_punct` included. R61–R68 answer the eight open
questions of the first draft; R69–R76 were ruled during the review that followed.

### R61 — `doonyi` standalone, `donyi` in compounds (spelling; tagging stays as in R6)

The sun on its own is `doonyi`. In a compound it is `donyi`: `si-donyi`, `donyi-polo`,
`ayu-donyi`, `donyi-poolv`. `si-doonyi` and `doonyi-polo` are corrected to `si-donyi` and
`donyi-polo`. The moon, `poolu`, `poolo` and `poolv`, are all valid forms (§6.2).

### R62 — `lokv` and `lookv` are different words (amends Appendix A.1, §6.1)

- `lokv` means "from (there)": `ho alu lokv` "from that day", `aom alu lokv` "from the third day".
- `lookv` is another word, as in `alo lookv` "six days, the sixth day". It is never changed to
  `lokv`; check it by ear.

### R63 — Initial `h` is preferred (amends §2.3)

Where a word has an initial `h` in the standard, it is written even if the speaker drops it:
`hugu`, `hvjak`, `hvkv`, `hvka`, `hvma`, `hvnam`, `hvdo`, `hvyv`, `hvkam`. This does not add `h` to
words that never take it: `v`, `vm`, `vdw`, `vlw`, `vrik`, `okv`.

### R64 — A repeated word stays hyphenated (§4.3)

A word said twice that is written with a hyphen keeps it: `bak-bak`, `pak-pak`, `dwk-dwk`,
`byak-byak`, `hor-hor`, `gvin-gvin`, `kaadv-kaadv`. It is not joined to `bakbak`.

### R65 — "Woman" is `nyemv` (amends Appendix E)

`nyimv` → `nyemv`, also in compounds and phrases (`khu nyemv` "daughter").

### R66 — `taakw-yaji` (amends R53)

Both `takw-yaji` and `taakw-yaji` occurred. The standard is `taakw-yaji`, also with particles:
`taakw-yaji nyi`, `taakw-yaji gv`.

### R67 — The object marker is `vm` (amends §6.1, R17)

`am` → `vm` in every use as the object marker or "that".

### R68 — `nv` is preferred for the relative particle (amends Appendix A.1)

Speakers say `na` or `nv`; it is written `nv`: `regv na` → `regv nv`, `hormin na` → `hormin nv`.

**Suspended (31 Oct 2026, maintainer), to be reconsidered:** `na` and `nv` are kept as written (`hv na ai`). The normalizer no longer changes `na` to `nv`; Tungon_Speech, already finished, keeps its `nv`.

### R69 — Particles written apart in words that were kept whole (amends R50; §3.5 ADV list)

The maintainer ruled, on 18 October 2026, that the particle is written apart in these words:

| Was | Now |
|---|---|
| `alvnv` | `alv nv` |
| `lvkwnglo` | `lvkwng lo` |
| `darwknv` | `darwk nv` |
| `kumdunv` | `kumdu nv` |
| `mimpanv` | `mimpa nv` |
| `doosiknv` | `doosik nv` |
| `bagato` | `baga to` |
| `tvkato` | `tvka to` |
| `jikato` | `jika to` |
| `luralo` | `lura lo` |
| `naambv` | `naam bv` |
| `sudubv` | `sudu bv` |
| `loodwbv` | `loodw bv` |
| `mvnvla` | `mvnv la` |
| `kubolo` | `kubo lo` |
| `lvgulo` | `lvgu lo` |
| `vbvrima` | `hvbv rima` |
| `taginv` | `tagin v` |
| `akinv` | `akin v` |

These stay whole:
- the pronoun `ngonyi` / `ngunyi` "we two"
- a one-syllable verb + `pa`: `mimpa`, `dvpa`, `tvpa`, and the like

Edition 5.1 lists `alvnv` among the adverbs (§3.5, POS examples); that entry now reads `alv nv`.

### R70 — A particle after a word of two or more syllables is written apart (general rule)

Ruled by the maintainer on 18 October 2026, to make R49, R50 and R69 consistent.

**The rule.** A particle at the end of a word is written as its own token when the word before it has
**two or more syllables**. After a **one-syllable** root, the particle stays joined to it.

**Particles covered:** `-nv`, `-bv`, `-lo`, `-la`, `-to`, and the single `-v` (subject/topic marker).
R49 already covers `-do -ro -re -du -ka -gv -ma -pa -nyi`.

**Counting syllables.**
- Every vowel `a e i o u v w` makes a syllable. A long vowel (`aa`, `ee`, `vv`, `ww`) and a vowel
  cluster (`ui`, `ia`, `io`) count as one.
- Final `-ng` is a variant of a long vowel (§2.3: `vvming` ~ `vvmii`). It belongs to its syllable and
  never adds one: `svng`, `vng` and `mwng` are one syllable each.

| Two or more syllables: written apart | One syllable: stays joined |
|---|---|
| `nampunv` → `nampu nv` | `chindo`, `chindu`, `guindo`, `guinto` |
| `choyobv` → `choyo bv` | `mimpa`, `dvpa`, `tvpa`, `kaapa`, `ripa` |
| `rvkulo` → `rvku lo` | `svngto`, `vngto`, `mwngto`, `bvngto` |
| `tatula` → `tatu la` | `vngla`, `mwngla` |
| `vvmwto` → `vvmw to` | |
| `kunamv` → `kunam v` | |
| `nyibuv` → `nyibu v` | |
| `takarv` → `takar v` | |
| `sidonyiv` → `si-donyi v` | |

**The word before takes its standard spelling** when it is split off: `vkato` → `hvka to` (R63),
`vmvto` → `vmw to`, `mooduv` → `moodw v`, `sidonyiv` → `si-donyi v` (R53).

**Never split, whatever the syllables:**
1. R42 words and the closed-class words of Appendix A: `alvbv`, `hvbolo`, `aminv`,
   `alakv`, `okv`, `hokv`, `sokv`, `ngokv`, `nokv`, `noogv`.
2. The pronoun `ngonyi` / `ngunyi` "we two".
3. The fixed endings `-toku`, `-laju`, `-kula`, `-laila`, `-rido`, `-ndo`, `-ndu`, `-jito` (R50).
4. A word that ends in a longer word (`…tvla`, `…mvla`, `…rito`, `…bolo`): R51 decides where to cut.
5. For the single `-v`, four further cases:
   - the word ends in a two-letter particle (`-pv -bv -gv -kv -nv -ngv`): `mabvkv`, `lwkpvpv`
   - the `v` is part of a long vowel (`amvv`, `anvv`)
   - the `v` follows a consonant cluster that would leave an impossible ending (`anvdv`, `dodaatv`,
     `oguglv`)
   - the `v` follows a doubled consonant (`minammv`)

**Words that need more than one cut** are decided by a person. The maintainer ruled these:

| Was | Now |
|---|---|
| `ogurinyilo` | `hugu rinyi lo` |
| `ngachamv` | `nga acham v` |
| `ngoagamv` | `ngo agam v` |
| `oguvringbv` | `hugu aring bv` |
| `ogolo` | `hugu lo` |
| `kuriumkulo` | `kurium-kulu` |
| `tarabvbv` | `tara bvbv` |

### R71 — `bvbv`, `bvvbv`, `achialv` and `achi` (18 Oct 2026)

- **`bvbv`** "down there; numerous" is one word. A doubled `bv bv` is written `bvbv`:
  `tarap bvbv doodu`, `tara bvbv`.
- **`bvvbv`, `bvvbw`, `bvvbww`** "still holding, always holding" are one word each and are never
  split.
- **`achialv` "very, much" is a word, and the particle after it is written apart** (amends R42, which
  kept `achialvbv` whole). The same stem takes several particles: `achialv bv`, `achialv ma`,
  `achialv do`. So `achialvbv` is written `achialv bv`, and `achialavbv` / `achivlvbv` too. A bare
  `achialv` is not given a `bv` it does not have.
- **`alvbv` "well" is one word** (R42; maintainer, 19 Oct 2026). `alv bv` written apart is joined:
  `puri ham alv bv ribo lo` → `puri ham alvbv ribo lo` (17 places in Tungon_Speech). This does not touch
  `achialv bv`, whose particle stays apart.
- **`achi` "brother" is a separate word.** In `achi alv bv doodo` "the brother is good",
  `achi alv bv` is three words. Whether `achi alvbv` / `achi alv bv` means "brother …" or "very …" is
  decided by the meaning of the sentence, never automatically. In Tungon_Speech the maintainer ruled
  all 9 cases to be `achialv bv` "very": TGN0782, TGN0825, TGN1205, TGN1270, TGN1445, TGN1486,
  TGN1615, TGN1676 and TGN1683.
- **Doubled particles decided by the maintainer:**
  - `minchinvnv` → `minchi nvnv`
  - `mortabvnv` → `morta bv nv`
  - `hindwagambv` → `hindi agam bv`
  - `ogumvbv` → `hugu mvbv`

**Effect on Tungon_Speech:** 143 words changed (`-nv` 49, `-bv` 29, `-v` 26, `-lo` 17, `-to` 14,
`-la` 8), in 147 sentences, 9 of them corrected by hand. 12 words are left for review.

### R72 — Words that look alike but are different: never merge (extends §6.3)

| Pair | Difference |
|---|---|
| `koma` / `kooma` | `koma` "not asking, did not ask"; `kooma` "not wearing, did not wear" (the vowel length changes the meaning) |
| `lokv` / `lookv` | `lokv` "from (there)"; `lookv` as in `alo lookv` "six days, the sixth day" (R62) |
| `achi` / `achialv` | `achi` "brother"; `achialv` "very, much" (R71) |
| `nw` / `nv` | `nw` pronoun "he, she, self"; `nv` relative particle "one who, that which" (R59) |
| `bvbv` / `bvvbv` | `bvbv` "down there; numerous"; `bvvbv`, `bvvbw`, `bvvbww` "still holding, always holding" (R71) |

A spelling decision must never turn one of these into the other. Where the corpus has one of these
words, it is checked by meaning, never replaced automatically.

**`koma` and `kooma` in Tungon_Speech.** An early lexicon decision `koma` → `kooma` was withdrawn on
18 October 2026, and no lexicon entry or ruling now changes either word. Each place was then decided by
the annotator, listening, in the evening review:

| Clip | Word | Sentence |
|---|---|---|
| TGN0109 | `koma` | `… nomv naala vvgv koma re` |
| TGN0906 | `koma` | `vdv vdar gorwng lvpam koma vring hokchit svkam` |
| TGN0908 | `kooma` | `vdv svriminv nv kooma moodw doogv nv …` |
| TGN1777 | `kooma` | `vdv vdar gorwng lvpam kooma vrwng hokchit svkam` |

Both words are protected in `distinct_words.csv`, so the rule check never reports them.

### R73 — More words of their own; `lww`, `aadw` (extends R72)

Ruled by the maintainer on 18 October 2026. These words are words in their own right. A spelling
decision for a similar word must never replace them:

| Word | Meaning | Not to be merged into |
|---|---|---|
| `anv` | mother (and other meanings) | `aanv` |
| `sii` | earth, the ground (`svching`) | `si` |
| `aro` | nothing, zero | `aaro` |
| `acho` | silent | `achcho` |
| `dw` | time | `hvdw` |
| `aadw` | coming time | `aadww` (written `aadw`) |
| `adw` | a word of its own | `hvdw` (§6.1 still writes the plural `adw` as `vdw`) |

Two spellings are standardized everywhere:
- `lw` → `lww`
- `aadww` → `aadw`, and `aadwku` → `aadw ku`

**Words kept as written by listening.** In these places the annotator heard and kept the word as
written, although the lexicon has another spelling for a similar form elsewhere. Both spellings are
words. Each such place is listed in [`lexicon/kept_as_written.csv`](lexicon/kept_as_written.csv):

| Kept | Lexicon elsewhere | Places |
|---|---|---|
| `sudu` | `sudo` | 8 |
| `namv` | `nwmw` | 8 |
| `mvnam` | `mwnam` | 6 |
| `yu` | `uyu` | 5 |
| `ari` | `arww` | 4 |
| `rachik` | `raachik` | 3 |
| `hvbo` | `hvv bo` | 2 |
| `ribolo` | `ribo lo` | 2 |
| `bvdv` | `bvde` | 1 (TGN0512) |
| `gvnv` | `gwwnv` | 1 (TGN1272) |
| `vmv`, `gama`, `hvbin`, `vji`, `jvlwng` | `vmw`, `kaama`, `hwbin`, `iji`, `jeelwng` | 1 each |

In the lexicon file these 20 entries are marked *by meaning only*.

### R74 — `um` and `vm` "yes"

`um` and `vm` mean the same and are used interchangeably. Which one a speaker uses depends on the
speaker, so `um` is left as spoken for now (1 place in Tungon_Speech, TGN1617). **`vm` is the
standard**, and the object marker is always `vm` (R67).

### R75 — A compound is written the same way everywhere (extends §4.3, R53, R64)

Once a compound is written with a hyphen, it is written with the hyphen in every sentence. It is
never written apart in one sentence and joined in another.

- **Written apart → hyphenated** (32 compounds): `mwra keeki` → `mwra-keeki`, `akam tarv`,
  `abak abak`, `nyumchi nyumtv`, `abu apa`, `seelin reelin`, `abo tanyi`, `haalung haalung`,
  `nampam nampam`, `gwwnv harnv`, `taakw yaji`, `dvri dvgu`, `nyeya nyeya`, `atu topo`,
  `vtwng taaki`, `kunyi bokar`, `chvngo doogo`, `svching panv`, `siti pota`, `gungri gungga`,
  `kurium kulu`, `dukup dulik`, `rwga gaama`, `dvnam tvngnam`, `svlu meeru`, `rajo poolu`,
  `kilin haglin`, `nyido gwngdung`, `nyiram donyi`, `anv abu`, `dooli yalam`, `jvtv kootung`.
- **Written as one word → hyphenated:** `bakbak` → `bak-bak`, `pakpak` → `pak-pak`,
  `milakvlak` → `milak-vlak`, `dvpatvpa` → `dvpa-tvpa`, `yaboryachi` → `yabor-yachi`. This settles
  the joined repeats left open in R64.
- **Exception:** `ta-ado` is one word, `taado`.
- **A repeated word is hyphenated:** `toktok` / `tok tok` → `tok-tok` (TGN0962, TGN0987).
- **Left as written for now:** the other forms that look like a repeat. Some are single words or
  ruled earlier: `nunu` "you all" (R58), `dvdv` "all", `bvbv` (R71), `nvnv` (`minchi nvnv`), `pwpw`.
  Others are not yet decided (`yaya`, `riri`, `lala`, `jaja`, `jvjv`, `bwbw`, `chichi`). A word
  said twice in speech stays as heard (§8a): `hai hai`, `mwnwng mwnwng`, `tuenti tuenti`, …

The list of phrase rules is in [`lexicon/rulings.csv`](lexicon/rulings.csv) (kind `phrase`).

### R76 — A letter alone is not a word; no `f` in Tagin words (applies §4.1)

- **A letter alone** (`n`, `ng`, `m`) is a hesitation or a word cut short in the transcript, not a
  word. The sentence is corrected to what is said:
  - where it stands for a word, write the word: `n` → `no`, `ng` → `ngo` (TGN0256, TGN0286,
    TGN0404, TGN0433, TGN0516)
  - where the transcript is garbled around it, rewrite the sentence by listening (TGN0101, TGN0163,
    TGN0179)
- **No `f`, `q`, `x`, `z` or bare `c` in a Tagin word** (§4.1). `funying` → `punying` (TGN0742; the
  first transcript has `punying`). Loanwords and names keep their spelling (§5.4).


### R77 — The Mookwng spelling is the standard for every corpus (19 Oct 2026; applies §5.2)

Ruled by the maintainer: a word written in its **Mooya** form is converted to its **Mookwng** form in
every corpus, as §5.2 describes for the Bible text. The §5.2 patterns are: restore initial `h`
(`vjak` → `hvjak`), split joined phrases, `v` → `w` (`mvngpa` → `mwngpa`), `o` → `u`
(`nonam` → `nunam`), and vowel or consonant length (`taagin` → `tagin`, `koching` → `kooching`).

How it is applied (the procedure of §5.1):
- A candidate Mookwng spelling counts only if it is attested in the standard vocabulary (the reviewed
  Tungon_Speech corpus).
- Each Mooya word is confirmed by ear once. It then goes into
  [`data/spelling_mooya_mookwng.json`](data/spelling_mooya_mookwng.json), and the normalizer applies it
  to every corpus.
- Words of their own (R72–R74) are never converted.
- The rulings of this book win over the list: `okv` stays `okv` (R15), the plural marker stays `vdw`
  (R16), `um` → `vm` (R17).

**The maintainer's word list** (19 Oct 2026; 671 pairs, kept in
[`lexicon/mooya_mookwng_list.csv`](lexicon/mooya_mookwng_list.csv): the pairs applied; the entries not
applied, and why, in [`lexicon/mooya_mookwng_not_applied.csv`](lexicon/mooya_mookwng_not_applied.csv)) is applied **first**, before any other step, so the rest of the rule book then applies to the
Mookwng form: particles are written apart (`huguv` → `hugu v`, `hvjakgv` → `hvjak gv`), `mvnwng` →
`mwnwng`, R70. 519 pairs are used. Left out:
- where the list contradicts this book (§5.2: the book wins): `okv` stays `okv` (R15); the plural
  `vdw`, `vdwgv`, `vdwa`, … stay `vdw` (R16); `um` → `vm` (R17), not `hvm`; `vrik` stays (R63)
- **a Mooya form that is a word of its own**, with a meaning it does not share with its Mookwng form
  (the Tagin dictionary or a one-word GinLish pair): `sum` "hide, secret" (not `sim` "this"), `vji`
  "sun god" (not `iji`), `ogu` "mountain pass" (not `hugu` "why"), `vsi` "there" (not `isi` "water"),
  `vkv` "yes, agree" (not `hvkv`), `oo` "flow" (not `ho`), `vbi`, `oolin`. These are decided by meaning
  in each sentence (R72). Longer forms the list gives explicitly (`vjibv` → `iji bv`) are used.
- a Mooya word given two different Mookwng words, unless they differ only by a space (the form written
  apart is used) or the word means "when" (`vdwgo` → `hwdw go`, R40, R57): `oogv`, `okvku`,
  `oguglvga`, `ogugukama`, `vjvlodvbv`, `vmajvka`, `vminyilo`, `vkvlvgavbolo`
- entries with no Mookwng word or with a long dash

**The maintainer's rulings on the list (19 Oct 2026):**
- `hvmi` → `hvmii`, in every corpus (a ruling)
- `singnv` → `svngnv`; `svngv` is another word and stays
- `iki` stays (not `ikki`); `vring` stays (not `vrwng`); `lvko` stays, and `lvku` is also correct
- `lvkodv` and `lvkodw` are both correct: speaker variants, whose meaning can differ

These words are in `data/spelling_distinct_words.json` and are never merged.

**The list in rule-book form.** The Mookwng side of the list is written as the rule book writes it
(`scripts/finalize_mooya_list.py`), so `lexicon/mooya_mookwng_list.csv` shows the final form in
`mookwng` (the maintainer's form where one is set); the list's own spelling and
whether each entry is used are kept in `data/mooya_mookwng_entries.csv`:
- particles written apart (R41, R49, R70): `hugulo` → `hugu lo`, `hvnamv` → `hvnam v`
- joined phrases split (§5.2): `huguaingbv` → `hugu aing bv`, `huguhvla` → `hugu hvla`,
  `hvbvritola` → `hvbv rito la`, `hwdwlo` → `hwdw lo`
- compounds hyphenated (R75): `svchingpanv` → `svching-panv`
- `mvnwng` → `mwnwng` (R58)
- the annotator's own decisions kept: `vbvrinamv` → `hvbv rinamv`

A particle is split off only after a stem of 3+ letters seen 3+ times in the standard vocabulary, so
`hogu`, `hvlo`, `hvjaka` stay whole.

**Tungon_Speech** was reviewed word by word before the list came, so the list is not applied there;
after the rulings above, only `siching` → `svching` (1 place) would be left.

---

## Effect on the Tungon_Speech corpus

The rulings R61–R68 changed:

| Ruling | Change | Times |
|---|---|---|
| R67 | `am` → `vm` | 94 |
| R68 | `na` → `nv` | 17 |
| R66 | `takw-yaji` → `taakw-yaji` | 7 |
| R65 | `nyimv` → `nyemv` | 2 |
| R61 | `si-doonyi`, `doonyi-polo`, `doonyi-poolv` → `donyi` forms | 3 |
| R63 | `vkam` → `hvkam` | 1 |
| R62 | none (all 4 `alu lokv` mean "from that day") | 0 |
| R69 | 16 of the 19 words still in the corpus written apart (`mvnvla` ×6, `alvnv` ×4, `tvkato` ×4, …) | 40 |
| R70 | 143 words written apart after a word of 2+ syllables (`-nv` 49, `-bv` 29, `-v` 26, `-lo` 17, `-to` 14, `-la` 8); later 6 more in the evening review (`duto la`, `piku nv`, `aami nv`, `riku lo`, `minv nv`, `yachok nv`) | 147 + 6 sentences |
| R73 | `aadww` → `aadw` (2), `lw` → `lww` (1); 45 places kept as written | 3 |
| R74 | none (`um` left in TGN1617) | 0 |
| R75 | compounds hyphenated where written apart or joined | 65 sentences |
| R76 | letters alone resolved; `funying` → `punying` | 9 sentences |
| R58 | `nooga` → `no gv` (TGN0171, TGN0172); `ngooga` is not in Tungon_Speech but occurs in Baman_Gyama, Lardwk_Karv and Taliha | 2 |
