# Tagin Annotation Rule Book v6.0

This repository contains the official **Tagin Annotation Rule Book (Edition 6.0, 21 December 2026)** and related linguistic resources for the Tani Corpus.

## Contents

1. **`tagin_annotation_book.pdf`**: The primary document outlining the comprehensive annotation guidelines, orthography, and sound system for the Tagin language (Modified Roman Script for Tagin - MRST). It also covers Tagin-Galo correspondences. Edited by Tungon Dugi (ai4arunachal).
2. **`SPELLING_GUIDE.md`**: A detailed spelling and pronunciation guide for the languages featured in the Tani corpus (`tani_corpus.json`). It provides IPA values, examples, and orthographic conventions for:
   - Tagin (`tgj_Latn`)
   - Galo (`adl_Latn`)
   - Nyishi (`njz_Latn`)
   - Apatani (`apt_Latn`)
   - Adi (`adi_Latn`)
   - Mising (`mrg_Latn`)
   - Hruso / Aka (`hru_Latn`) - A non-Tani language included in the corpus

## What's new in Edition 6.0

Edition 6.0 writes the object marker and the noun "person, people" with **one spelling, `nyi`** (ruling R55). The old spelling `nyii` is no longer standard, because the pair confuses models that see a word without its context.

- The tag tells the two words apart: the marker is PART, the noun is NOUN.
- The position tests of section 11.1 (R45–R48) stay in force and now decide the tag, not the spelling.
- This reverses an earlier rule, so it is a major edition. In data prepared under an earlier edition, change every `nyii` to `nyi` and keep its tags.

It also settles three spellings (ruling R56): **`ikki`** "dog", not `iki`; **`minjik`** "right, correctly said", not `minjwk`; and **`debid`** for the name David, not `devid` or `dabid`.

Rulings R57–R72 come from a native speaker's correction of recorded speech:

- **`nunu v`**, not `nonua`. `nonu` is a spoken variant; the standard spelling is `nunu`.
- **`vm`** is the only spelling of the object marker, not `am` (`tagin vm`, `vm bv`).
- **Single words:** `sengv` (not `seengv`), `lai` (not `layi`, `laayi`), `kaama` (not `kama`), `svnwng` (not `svning`), `jeka` (not `jeeka`), `naato` (not `nato`), `yaala` (not `yala`), `nungring` (not `nungringng`), `ratv` (not `raatv`), `iimu to` (not `imuto`) and `ikki bunyi` (not `ikibunyi`). `ratv poolu` has no hyphen.
- **Kept whole:** `minbolo`, `mimbolo`, `mvbolo`, `ribolo`, `baarto`, `pakto`, `yito`, `kumare`, `minre`, `riare`.
- **Two words:** `amsik v`, `ayak v`, `porok v`, `bvlwk to`, `mvri nyi`, `tvbv nyi`.
- **`pudu`** and **`pvdu`** are different words.
- **`ugu`** and **`agu`** "hot, warm" are different words from **`hugu`** "what, where", and are never changed to it (R66). Only `ogu` is written `hugu`.
- **`donyi`**, not `doonyi`, with a hyphen in its compounds (`nyiram-donyi`, `ayu-donyi`).
- **`lazu`** is written with `z`.
- **`atu gv`** and **`bunu v`** are two words, not `atugv` or `bunua`.
- **`adin`** "meat" (not `adwn`), **`hugu`** (not `ogu`, a spoken variant that is always written `hugu`), **`atu`** (not `ahtu`), **`metiu`** Matthew (not `meitu`) and **`yilwk to`** (not `yilwkto`; `yelwk to` and `yvlwk to` are variants).
- **Compound loan numbers take a hyphen** (R67): `tuenti-siks` (26), `tuenti-por`, `tarti-uan`, `nainti-leks`, `tu-taujvn` (2000); not `tuentisiks` or `tutaujvn`. A one-part loan number takes none: the tens `ten`, `tuenti`, `tarti` … `nainti`, and `handred` (100), `taujvn` (1000). Five is `paib` (`paib-taujvn`); `tens op taujvn` "tens of thousands" is three words. Years: `naintin sebenti-por` (1974); "to" stays apart: `naintin tu tuenti-uan` (19 to 21). All the hyphen rules are now in one section, §4.3.
- **`jidv`** and **`jidw`** (give, giving) are two different words; **`jiidv`** and **`jiidw`** are two spellings of one word, a season or cultural word. Short and long forms are never merged (R68).
- **`twbw`** (snake) / **`tvbw`** (hearing), **`nyeetv`**, also `ngeetv` (diminish, disappear) / **`nyetv`**, also `nyitv` (rich), and **`jaarii`**, also `jaaring` (open ground, field) / **`jari`** (10,000) are different words and are never merged (R69).
- A root's **`p`** or **`k`** stays in writing before a consonant, though it sounds like b or g: **`laklwk`** (said laglwk), **`lwknam`**, **`yupnam`**, **`yupri`**. The sleep roots **`yup`** and **`nyup`** are both standard (R70).
- **`puom`** and **`poum`** are two standard words for three, used for different kinds of object, and are never merged (R71).
- **`aam v`** (`aam` "paddy, rice" with the particle, written apart) and **`aamv`** "let it come" (one word) are told apart by meaning; `aam` alone can also mean "let come" (R72).

## What's new in Edition 5.2

Edition 5.2 settles these spellings (rulings R49–R54):

- **`mwnwng`** "all". `mvnwng` is also correct, but the standard uses `mwnwng`.
- **`piinw`** 8, not `pinw`.
- **`doogum bv`** "stormy", not `dogum bv`.
- **`charkin`** "one small round thing", not `carkin`. `charking` is a variant. The classifier prefix is `char-`.
- **`pa`** (particle; "cut") and **`paa`** "morning, bright" are different words, and so are **`ai`** (question particle) and **`hai`** (shamanic word for water).
- **`aado`** "has come", not `ado`.
- **`aii`** or **`vii`** "heavy", not `ai`. Both are correct.
- **`ma bvju`** as two words, not `mabvju` or `mabv ju`.

Data prepared under an earlier edition should be updated to these spellings.

## What's new in Edition 5.1

Edition 5.1 adds **position tests for `nyi` and `nyii`** (section 11.1, rulings R45–R48), drawn from a review of all 9,521 standalone `nyi` in the Tagin–English parallel corpus:

- Directly after a person's name, a pronoun or a kinship term, it is the object/recipient marker **`nyi`** (`jisu nyi`, `takar nyi`, `bunu nyi`).
- Wherever it stands as a noun, it is the noun "person, people", spelled `nyii` until edition 6.0: at the start of a clause; before a quantifier or plural (`mwnwng`, `hvdwa`, `kvbi`, `ako`, `angv`), a case or topic particle (`v`, `hv`, `gv`, `nga`), a determiner or a number; at the end of a sentence; and after a `-nv` word, a possessive or `kvvbi` "other".

No earlier rule is reversed, so data prepared under edition 5.0 needs only these checks.

## About the Tagin Annotation Rule Book

The rule book establishes standard conventions for spelling, grammar annotation, and handling of loanwords, punctuation, and compound words in Tagin. It is the foundational guide used for projects like the Tagin Bible and GinLish.

## How to Use

- For the complete set of annotation rules, consult the **PDF**.
- If you are working with the `tani_corpus.json` data and need a quick reference for how sounds map to letters across different Tani languages, refer to the **Spelling Guide**.

## Building the PDF

The source is `tagin_annotation_book.tex`, which uses the `elsarticle` class. Run XeLaTeX three times so the contents and cross-references settle:

```
xelatex tagin_annotation_book.tex
```

It needs the fonts Times New Roman and Consolas.

## Developer / Contact

**Tungon Dugi**  
Email: [tungondugi@gmail.com](mailto:tungondugi@gmail.com)
