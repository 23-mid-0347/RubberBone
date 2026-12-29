# GRAZPEDWRI-DX v2 — AO inventory before class selection

Source: local unmodified [Figshare v2](https://figshare.com/articles/dataset/GRAZPEDWRI-DX/14825193/2) dataset.csv and the existing Part 1 ZIP member list. All 20,327 unique images and 6,091 patients are included. No uncertainty, view, box, age or treatment exclusions. The image-level [dataset paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9122976/) reports 14,158 coded images, matching the CSV.

Each row below counts distinct patient IDs and filestems within that row. Split only on commas and semicolons, trim outer token whitespace, preserve spelling and order in the raw inventory. Single means one token, which may describe both bones. Visible counts images marked 1, previously verified against box presence. It cannot identify which injury is visible. Part 1 counts matched PNG stems. Groups overlap across images and patients. A recognized token still counts when a companion is unresolved. No inferred diagnoses, box assignments or final class decisions.

## Reference and interpretation

[AO/OTA pediatric compendium, shaft tables S126–127](https://media.aofoundation.org/trauma/-/media/project/aocd/aotrauma/documents/classification/aoota_classification_2018_compendium.pdf?rev=8be490d5b65f44688bd11af197bbe55e#page=129) and [distal tables S128–129](https://media.aofoundation.org/trauma/-/media/project/aocd/aotrauma/documents/classification/aoota_classification_2018_compendium.pdf?rev=8be490d5b65f44688bd11af197bbe55e#page=131) define the patterns. [AO coding rules](https://surgeryreference.aofoundation.org/orthopedic-trauma/pediatric-trauma/further-reading/classification-of-childrens-fractures) explain paired bones and severity. 22 is shaft, 23 distal, r radius, u ulna. A bare 22 or 23 forearm prefix denotes a shared pattern in both bones. Separate r and u codes can describe distinct patterns. M means metaphysis, D shaft, E epiphyseal region. E/7 denotes styloid avulsion, outside SH I–IV. The suffix .1 indicates simple and .2 multifragmentary where applicable.

Confidence applies to the code meaning only. High for direct table matches. The distal table names M/2.1 torus/buckle while the general reference uses broader incomplete terminology. Actual buckle morphology needs review. Never derive greenstick from M/2.1. SH variants use the E/1–4 family rule, with moderate confidence for differing suffixes or table inconsistencies. The [AO pediatric brochure p. 22](https://media.aofoundation.org/-/media/ao-surgery/pdf/pediatric-classification-brochure-2010.pdf?rev=5632d69ac2bc44c099478452f97589f5#page=22) supports radial E/4.2 as SH IV. The mapping is conservative and excludes unresolved variants below. Complete here groups only explicit M/3.1 and shaft D/4.1 or D/5.1.

## Group counts

| Pattern | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| Distal metaphyseal torus/buckle | 2341 | 7378 | 1839 | 4636 | 6903 | 1819 |
| Distal metaphyseal complete | 1239 | 6921 | 590 | 2946 | 6853 | 1682 |
| Salter–Harris I | 34 | 118 | 30 | 88 | 80 | 50 |
| Shaft greenstick | 82 | 312 | 57 | 199 | 305 | 88 |
| Styloid avulsion | 592 | 3238 | 21 | 60 | 3133 | 860 |
| Salter–Harris II | 275 | 1547 | 126 | 555 | 1437 | 416 |
| Salter–Harris IV | 3 | 17 | 0 | 0 | 17 | 3 |
| Shaft complete oblique/spiral | 3 | 16 | 2 | 4 | 16 | 4 |
| Shaft complete transverse | 30 | 138 | 13 | 48 | 137 | 21 |
| Salter–Harris III | 8 | 40 | 3 | 18 | 34 | 6 |
| Shaft bowing | 13 | 46 | 8 | 24 | 41 | 0 |
| Any mapped Salter–Harris | 320 | 1722 | 159 | 661 | 1568 | 475 |
| Any mapped complete | 1261 | 7032 | 603 | 2998 | 6963 | 1707 |

| Audit flag | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| 1 tokens | 2666 | 8686 | 2666 | 8686 | 8007 | 2086 |
| Paired code | 769 | 3246 | 720 | 2950 | 3227 | 729 |
| 0 tokens | 2793 | 6169 | 0 | 0 | 165 | 1538 |
| 2 tokens | 935 | 5106 | 0 | 0 | 5013 | 1318 |
| Separate r and u prefixes | 918 | 5160 | 0 | 0 | 5069 | 1353 |
| 3 tokens | 50 | 364 | 0 | 0 | 364 | 89 |
| 4 tokens | 1 | 2 | 0 | 0 | 1 | 0 |
| At least one unresolved token | 71 | 213 | 51 | 108 | 162 | 36 |

5,472 multi-code images involve 978 patients. Paired-code and separate-prefix flags are syntax checks and can overlap. Even a single paired code can have just one box. The one-box provisional pool included 545 images coded 23-M/3.1 and 506 coded 23-M/2.1. Compare 773 coded views without boxes and 165 blank-AO views with boxes. Blank AO never establishes normality.

## Study cross-check

**Source verification update.** The [five-label review](morphology_feasibility.md#ao-mapping-and-local-support) now verifies the full-image 18-token mapping and distinguishes it from the broader inventory below. Box assignments remain unverified.

- [Five-class pilot, methods and Table 1](https://www.mdpi.com/2313-433X/12/7/307) reports 940 of 5,031 Part 1 images, grouped as no fracture, buckle, greenstick, Salter–Harris and other. Table 1 totals 200 greenstick images. Only 88 Part 1 images carry a strict shaft greenstick token, including combinations. The table note calls complete M/4.x absent. No M/4.x occurs here, but 1,682 Part 1 images carry distal complete M/3.1 tokens. Of 5,031 images, 1,538 have blank AO. Blank fields alone cannot account for 4,091 exclusions. The exact mapping, negative rule and exclusions could not be reproduced from the paper. Do not assume which codes the authors reassigned.
- [Fracture Morphology Classification, sections 2.2–2.3 and Figure 3](https://arxiv.org/pdf/2512.14196) reports transverse, greenstick, torus, Salter II and avulsion. The preprint uses anatomical masks to associate global codes with boxes and expands paired codes. All five families have plausible counterparts here. Its transverse category cannot be assumed identical to all M/3.1 fractures. The code groups M/3.1 with shaft D/4.1 under Transverse. This implementation choice does not establish anatomical equivalence. Their patch counts and our image counts have different units.
- The [original paper, p. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC9122976/pdf/#page=6) repeats the same combination at 1,683 and 1,501. In this CSV the 1,501 row is standalone 23r-M/3.1.

## Token dictionary

Unresolved means excluded from mapped totals. 72B and 76/77 strings require separate hand/carpal coding verification. Keep punctuation variants distinct. Distal D codes conflict with shaft location, 22r-D/3.1 lacks an established forearm match here, and incomplete or nonstandard suffixes and separators need review. In particular 23u-E/1 and 23u-E/4 are possible SH variants kept separate from strict counts.

| Token and group | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| 22-D/1.1 — Shaft bowing | 3 | 10 | 3 | 10 | 7 | 0 |
| 22-D/2.1 — Shaft greenstick | 24 | 88 | 22 | 84 | 85 | 33 |
| 22-D/4.1 — Shaft complete transverse | 8 | 31 | 8 | 31 | 31 | 4 |
| 22-D/5.1 — Shaft complete oblique/spiral | 1 | 2 | 1 | 2 | 2 | 2 |
| 22r-D/1 — unresolved | 2 | 6 | 1 | 2 | 5 | 0 |
| 22r-D/1.1 — Shaft bowing | 3 | 10 | 3 | 10 | 9 | 0 |
| 22r-D/2.1 — Shaft greenstick | 42 | 162 | 25 | 90 | 158 | 32 |
| 22r-D/3.1 — unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| 22r-D/4.1 — Shaft complete transverse | 18 | 83 | 5 | 17 | 82 | 17 |
| 22r-D/5.1 — Shaft complete oblique/spiral | 2 | 14 | 1 | 2 | 14 | 2 |
| 22u-D/1.1 — Shaft bowing | 7 | 26 | 2 | 4 | 25 | 0 |
| 22u-D/2.1 — Shaft greenstick | 18 | 62 | 11 | 25 | 62 | 23 |
| 22u-D/4.1 — Shaft complete transverse | 4 | 24 | 0 | 0 | 24 | 0 |
| 23-E/1 — Salter–Harris I | 1 | 2 | 1 | 2 | 2 | 0 |
| 23-E/2.1 — Salter–Harris II | 7 | 30 | 2 | 8 | 28 | 2 |
| 23-E/7 — Styloid avulsion | 1 | 2 | 0 | 0 | 2 | 2 |
| 23-M/2.1 — Distal metaphyseal torus/buckle | 452 | 1412 | 443 | 1377 | 1405 | 319 |
| 23-M/3.1 — Distal metaphyseal complete | 283 | 1669 | 250 | 1436 | 1665 | 367 |
| 23r-D/2.1 — unresolved | 2 | 4 | 2 | 4 | 4 | 4 |
| 23r-E/1 — Salter–Harris I | 32 | 106 | 29 | 86 | 68 | 40 |
| 23r-E/2.1 — Salter–Harris II | 254 | 1433 | 122 | 539 | 1326 | 386 |
| 23r-E/2.2 — Salter–Harris II | 1 | 6 | 1 | 6 | 6 | 0 |
| 23r-E/3 — Salter–Harris III | 3 | 18 | 3 | 18 | 13 | 6 |
| 23r-E/4.1 — Salter–Harris IV | 2 | 9 | 0 | 0 | 9 | 3 |
| 23r-E/4.2 — Salter–Harris IV | 1 | 8 | 0 | 0 | 8 | 0 |
| 23r-E/7 — Styloid avulsion | 3 | 24 | 2 | 20 | 12 | 0 |
| 23r-M/2.1 — Distal metaphyseal torus/buckle | 1535 | 3637 | 1408 | 3221 | 3190 | 942 |
| 23r-M/3.1 — Distal metaphyseal complete | 956 | 5174 | 343 | 1501 | 5112 | 1289 |
| 23r-M3.1 — unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| 23u-D/2.1 — unresolved | 1 | 2 | 0 | 0 | 2 | 0 |
| 23u-E/1 — unresolved | 11 | 66 | 1 | 2 | 65 | 12 |
| 23u-E/1.1 — Salter–Harris I | 1 | 10 | 0 | 0 | 10 | 10 |
| 23u-E/2.1 — Salter–Harris II | 13 | 78 | 1 | 2 | 77 | 28 |
| 23u-E/3 — Salter–Harris III | 5 | 22 | 0 | 0 | 21 | 0 |
| 23u-E/4 — unresolved | 1 | 5 | 1 | 5 | 5 | 0 |
| 23u-E/7 — Styloid avulsion | 589 | 3212 | 19 | 40 | 3119 | 858 |
| 23u-E7 — unresolved | 1 | 8 | 0 | 0 | 8 | 0 |
| 23u-M/2. — unresolved | 1 | 5 | 0 | 0 | 5 | 0 |
| 23u-M/2.1 — Distal metaphyseal torus/buckle | 405 | 2333 | 17 | 38 | 2312 | 562 |
| 23u-M/3.1 — Distal metaphyseal complete | 15 | 78 | 4 | 9 | 76 | 26 |
| 23u/E/7 — unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| 72B(b) — unresolved | 23 | 52 | 21 | 42 | 30 | 8 |
| 72B(c) — unresolved | 19 | 38 | 19 | 38 | 17 | 8 |
| 72B.(b) — unresolved | 5 | 10 | 4 | 8 | 7 | 4 |
| 76.2.A — unresolved | 1 | 2 | 1 | 2 | 1 | 0 |
| 77.1.1A — unresolved | 1 | 3 | 1 | 3 | 3 | 0 |
| 77.2.1A — unresolved | 1 | 2 | 0 | 0 | 1 | 0 |
| 77.3.1C — unresolved | 1 | 2 | 0 | 0 | 1 | 0 |
| 77.4.1A — unresolved | 1 | 2 | 0 | 0 | 1 | 0 |
| 77.5.1A — unresolved | 2 | 4 | 1 | 2 | 2 | 0 |

## Exact raw values

JSON quotes preserve whitespace. Empty quotes indicate blank AO. Flags identify combinations, paired codes, separate radius and ulna prefixes, unresolved tokens and formatting variants. A dash means none of these flags.

| Raw AO and flags | Patients | Images | Single patients | Single images | Visible images | Part 1 images |
|---|---:|---:|---:|---:|---:|---:|
| `""` missing | 2793 | 6169 | 0 | 0 | 165 | 1538 |
| `"23r-M/2.1"` — | 1408 | 3221 | 1408 | 3221 | 2778 | 830 |
| `"23r-M/3.1; 23u-M/2.1"` multi, r+u | 293 | 1683 | 0 | 0 | 1673 | 407 |
| `"23r-M/3.1; 23u-E/7"` multi, r+u | 272 | 1529 | 0 | 0 | 1505 | 437 |
| `"23r-M/3.1"` — | 343 | 1501 | 343 | 1501 | 1474 | 335 |
| `"23-M/3.1"` paired | 250 | 1436 | 250 | 1436 | 1432 | 333 |
| `"23-M/2.1"` paired | 443 | 1377 | 443 | 1377 | 1370 | 305 |
| `"23r-E/2.1; 23u-E/7"` multi, r+u | 92 | 630 | 0 | 0 | 587 | 192 |
| `"23r-E/2.1"` — | 122 | 539 | 122 | 539 | 475 | 129 |
| `"23r-M/2.1; 23u-E/7"` multi, r+u | 118 | 316 | 0 | 0 | 312 | 72 |
| `"23r-M/3.1; 23u-M/2.1; 23u-E/7"` multi, r+u | 35 | 252 | 0 | 0 | 252 | 62 |
| `"23-M/3.1; 23u-E/7"` multi, paired | 36 | 219 | 0 | 0 | 219 | 34 |
| `"23r-E/2.1; 23u-M/2.1"` multi, r+u | 33 | 193 | 0 | 0 | 193 | 51 |
| `"22r-D/2.1"` — | 25 | 90 | 25 | 90 | 88 | 24 |
| `"23r-E/1"` — | 28 | 84 | 28 | 84 | 54 | 28 |
| `"22-D/2.1"` paired | 22 | 84 | 22 | 84 | 81 | 33 |
| `"22r-D/2.1; 23u-M/2.1"` multi, r+u | 16 | 68 | 0 | 0 | 66 | 6 |
| `"23r-M/3.1; 23u-E/2.1"` multi, r+u | 9 | 54 | 0 | 0 | 54 | 18 |
| `"72B(b)"` unresolved | 21 | 42 | 21 | 42 | 20 | 8 |
| `"23u-E/7"` — | 19 | 40 | 19 | 40 | 25 | 10 |
| `"23u-M/2.1"` — | 17 | 38 | 17 | 38 | 29 | 17 |
| `"72B(c)"` unresolved | 19 | 38 | 19 | 38 | 17 | 8 |
| `"23r-M/3.1; 23u-E/1"` multi, r+u, unresolved | 5 | 34 | 0 | 0 | 34 | 12 |
| `"23-M/2.1; 23u-E/7"` multi, paired | 8 | 31 | 0 | 0 | 31 | 10 |
| `"22-D/4.1"` paired | 8 | 31 | 8 | 31 | 31 | 4 |
| `"23r-M/2.1; 23u-M/3.1"` multi, r+u | 5 | 30 | 0 | 0 | 30 | 14 |
| `"23r-E/2.1; 23u-M/2.1; 23u-E/7"` multi, r+u | 3 | 30 | 0 | 0 | 30 | 0 |
| `"22u-D/2.1"` — | 11 | 25 | 11 | 25 | 25 | 4 |
| `"23r-E/1; 23u-E/7"` multi, r+u | 3 | 20 | 0 | 0 | 14 | 12 |
| `"23r-E/7"` — | 2 | 20 | 2 | 20 | 9 | 0 |
| `"23r-E/3"` — | 3 | 18 | 3 | 18 | 13 | 6 |
| `"22r-D/4.1"` — | 5 | 17 | 5 | 17 | 17 | 2 |
| `"22r-D/4.1; 23u-M/3.1"` multi, r+u | 3 | 17 | 0 | 0 | 17 | 0 |
| `"23r-M/3.1; 22u-D/4.1; 23u-E/7"` multi, r+u | 2 | 15 | 0 | 0 | 15 | 0 |
| `"22r-D/4.1; 23u-M/2.1"` multi, r+u | 4 | 14 | 0 | 0 | 14 | 6 |
| `"22r-D/4.1; 23u-E/7"` multi, r+u | 2 | 14 | 0 | 0 | 14 | 0 |
| `"23r-M/3.1; 23u-E/3"` multi, r+u | 2 | 14 | 0 | 0 | 14 | 0 |
| `"23-E/2.1; 23u-E/7"` multi, paired | 4 | 12 | 0 | 0 | 12 | 2 |
| `"23r-E/2.1; 23u-M/3.1; 23u-E/7"` multi, r+u | 1 | 12 | 0 | 0 | 12 | 12 |
| `"22r-D/5.1; 23u-M/2.1"` multi, r+u | 1 | 12 | 0 | 0 | 12 | 0 |
| `"23-M/3.1; 23u-M/2.1"` multi, paired | 2 | 12 | 0 | 0 | 12 | 0 |
| `"23r-M/3.1; 23u-E/1.1"` multi, r+u | 1 | 10 | 0 | 0 | 10 | 10 |
| `"23r-M/2.1; 23u-E/2.1"` multi, r+u | 1 | 10 | 0 | 0 | 10 | 10 |
| `"23r-M/3.1; 23u-E/1; 23u-E/7"` multi, r+u, unresolved | 1 | 10 | 0 | 0 | 10 | 0 |
| `"22-D/1.1"` paired | 3 | 10 | 3 | 10 | 7 | 0 |
| `"22r-D/1.1"` — | 3 | 10 | 3 | 10 | 9 | 0 |
| `"23r-M/3.1; 22u-D/1.1; 23u-E/7"` multi, r+u | 1 | 10 | 0 | 0 | 10 | 0 |
| `"23-E/2.1; 23u-M/2.1"` multi, paired | 1 | 10 | 0 | 0 | 10 | 0 |
| `"22u-D/2.1; 23r-M/2.1; 23u-E/7"` multi, r+u | 1 | 10 | 0 | 0 | 10 | 0 |
| `"23r-E/4.1; 23u-E/7"` multi, r+u | 2 | 9 | 0 | 0 | 9 | 3 |
| `"22r-D/4.1; 22u-D/2.1; 23u-M/2.1"` multi, r+u | 1 | 9 | 0 | 0 | 9 | 9 |
| `"23u-M/3.1"` — | 4 | 9 | 4 | 9 | 8 | 0 |
| `"23r-M/3.1; 22u-D/4.1"` multi, r+u | 3 | 9 | 0 | 0 | 9 | 0 |
| `"23r-M/2.1;23u-E/7"` multi, r+u, format | 1 | 8 | 0 | 0 | 8 | 8 |
| `"72B.(b)"` unresolved | 4 | 8 | 4 | 8 | 5 | 2 |
| `"23r-M/3.1; 22u-D/2.1"` multi, r+u | 2 | 8 | 0 | 0 | 8 | 6 |
| `"23r-M/3.1; 23u-E/7 "` multi, r+u, format | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-M/2.1; 23u-E/1"` multi, r+u, unresolved | 2 | 8 | 0 | 0 | 8 | 0 |
| `"23r-E/2.1;  23u-E/7"` multi, r+u, format | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-M/2.1; 23u-E7"` multi, r+u, unresolved | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-E/2.1; 23u-E/1"` multi, r+u, unresolved | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-M/3.1; 23u-M/2.1 "` multi, r+u, format | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-E/4.2; 23u-E/7"` multi, r+u | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23-E/2.1"` paired | 2 | 8 | 2 | 8 | 6 | 0 |
| `"22r-D/4.1; 23u-E/2.1"` multi, r+u | 1 | 8 | 0 | 0 | 7 | 0 |
| `"23r-M/3.1; 23u-E/7; 72B(b)"` multi, r+u, unresolved | 1 | 8 | 0 | 0 | 8 | 0 |
| `"23r-E/2.2"` — | 1 | 6 | 1 | 6 | 6 | 0 |
| `"23r-M/2.1; 23u-E/3"` multi, r+u | 2 | 6 | 0 | 0 | 6 | 0 |
| `"23u-E/4"` unresolved | 1 | 5 | 1 | 5 | 5 | 0 |
| `"23r-M/3.1; 23u-M/2."` multi, r+u, unresolved | 1 | 5 | 0 | 0 | 5 | 0 |
| `"23-M/2.1; 22u-D/2.1"` multi, paired | 1 | 4 | 0 | 0 | 4 | 4 |
| `"23r-D/2.1"` unresolved | 2 | 4 | 2 | 4 | 4 | 4 |
| `"23r-E/2.1; 23r-M/2.1"` multi | 2 | 4 | 0 | 0 | 4 | 2 |
| `"23r-E/2.1; 22u-D/1.1"` multi, r+u | 1 | 4 | 0 | 0 | 4 | 0 |
| `"23r-M/3.1; 23u/E/7"` multi, unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| `"22u-D/1.1"` — | 2 | 4 | 2 | 4 | 3 | 0 |
| `"23r-M/2.1; 22u-D/2.1"` multi, r+u | 1 | 4 | 0 | 0 | 4 | 0 |
| `"23r-M/2.1; 22u-D/1.1"` multi, r+u | 2 | 4 | 0 | 0 | 4 | 0 |
| `"22r-D/3.1; 23u-E/2.1"` multi, r+u, unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| `"22r-D/1; 23u-M/3.1"` multi, r+u, unresolved | 1 | 4 | 0 | 0 | 3 | 0 |
| `"23r-M/3.1; 23r-E/7"` multi | 1 | 4 | 0 | 0 | 3 | 0 |
| `"23r-M/3.1; 22u-D/1.1"` multi, r+u | 1 | 4 | 0 | 0 | 4 | 0 |
| `"23r-M3.1; 23u-E/1"` multi, r+u, unresolved | 1 | 4 | 0 | 0 | 4 | 0 |
| `"77.1.1A"` unresolved | 1 | 3 | 1 | 3 | 3 | 0 |
| `"23r-E/2.1, 23u-E/7"` multi, r+u, format | 1 | 3 | 0 | 0 | 3 | 0 |
| `"23r-M/2.1; 23-E/7"` multi, paired | 1 | 2 | 0 | 0 | 2 | 2 |
| `"22r-D/5.1"` — | 1 | 2 | 1 | 2 | 2 | 2 |
| `"23r-M/2.1; 22r-D/2.1; 23u-M/2.1"` multi, r+u | 1 | 2 | 0 | 0 | 2 | 2 |
| `"23r-M/3.1; 23u-E/7; 72B.(b)"` multi, r+u, unresolved | 1 | 2 | 0 | 0 | 2 | 2 |
| `"22-D/5.1"` paired | 1 | 2 | 1 | 2 | 2 | 2 |
| `"23r-M/2.1; 23u-M/2.1; 23u-E/7"` multi, r+u | 1 | 2 | 0 | 0 | 2 | 2 |
| `"23r-M/3.1; 23u-D/2.1"` multi, r+u, unresolved | 1 | 2 | 0 | 0 | 2 | 0 |
| `"23-M/3.1; 22r-D/4.1"` multi, paired | 1 | 2 | 0 | 0 | 2 | 0 |
| `"23u-E/2.1"` — | 1 | 2 | 1 | 2 | 2 | 0 |
| `"22r-D/4.1; 22u-D/2.1"` multi, r+u | 1 | 2 | 0 | 0 | 2 | 0 |
| `"23-E/1"` paired | 1 | 2 | 1 | 2 | 2 | 0 |
| `"22-D/2.1; 23u-M/3.1"` multi, paired | 1 | 2 | 0 | 0 | 2 | 0 |
| `"77.2.1A; 77.3.1C; 77.4.1A; 77.5.1A"` multi, unresolved | 1 | 2 | 0 | 0 | 1 | 0 |
| `"23r-E/1 "` format | 1 | 2 | 1 | 2 | 0 | 0 |
| `"23u-E/3; 23u-E/7"` multi | 1 | 2 | 0 | 0 | 1 | 0 |
| `"22r-D/1"` unresolved | 1 | 2 | 1 | 2 | 2 | 0 |
| `"23r-E/2.1; 23u-M/3.1"` multi, r+u | 1 | 2 | 0 | 0 | 2 | 0 |
| `"77.5.1A"` unresolved | 1 | 2 | 1 | 2 | 1 | 0 |
| `"22r-D/2.1; 23u-M/3.1"` multi, r+u | 1 | 2 | 0 | 0 | 2 | 0 |
| `"22-D/2.1; 23u-E/7"` multi, paired | 1 | 2 | 0 | 0 | 2 | 0 |
| `"23u-E/1"` unresolved | 1 | 2 | 1 | 2 | 1 | 0 |
| `"23r-M/2.1; 23u-E/7; 72B(b)"` multi, r+u, unresolved | 1 | 2 | 0 | 0 | 2 | 0 |
| `"76.2.A"` unresolved | 1 | 2 | 1 | 2 | 1 | 0 |
