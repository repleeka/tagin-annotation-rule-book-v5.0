# Tagin Annotation Rule Book v5.2

This repository contains the official **Tagin Annotation Rule Book (Edition 5.2, 21 December 2026)** and related linguistic resources for the Tani Corpus.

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
- Wherever it stands as a noun, it is **`nyii`** "person, people": at the start of a clause; before a quantifier or plural (`mwnwng`, `hvdwa`, `kvbi`, `ako`, `angv`), a case or topic particle (`v`, `hv`, `gv`, `nga`), a determiner or a number; at the end of a sentence; and after a `-nv` word, a possessive or `kvvbi` "other".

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
