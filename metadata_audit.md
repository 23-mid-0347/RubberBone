# RubberBone metadata audit

[Project plan](plan.md) · [AO inventory](ao_inventory.md) · [Audit notebook](notebooks/01_metadata_audit.ipynb)

**Scope.** Saved notebook evidence through Cell 94 and an independent local archive scan. A view is one image. Patient counts are distinct within each row and can overlap. Counts are before any partition. Verified means reproduced from local annotations or checked against saved notebook outputs. Owner decisions are explicitly marked. The approved contract below supersedes historical alternatives.

**V1 result.** Of 20,327 views, 19,660 qualify for the binary visibility task. The primary cohort contains 4,467 positive views. Scenario A has 2,564 supported views. Scenario E adds 741 deferred views. Another 139 are candidates for evaluating rejection and 1,023 remain unassigned. These are annotation counts, with no model performance or clinical validation implied.

## Data contract v2

The owner approved the five-label direction. Keep v1 age, educational references, visibility and patient protections. Replace the v1 single-label task with the [five-family mapping and conservative screen](morphology_feasibility.md#ao-mapping-and-local-support). Use exact complete AO sets on frontal/lateral primary positives with no conflicting raw study-side AO strings. Report per-label metrics and macro F1, including exploratory greenstick. No external YOLO in scoring or practice. [Local v2 results](benchmark_v2.md) confirm 4,263 views and 2,237 patients and account for 204 other positives. The v1 subtype policies and roles below are historical.

## Data contract v1

**Milestone 1 complete.** The owner approved the following contract for a curated educational application. It fixes the reference labels and eligible cohorts before any patient allocation. Record and version future changes before reusing affected results.

- **Age scope.** Retain the full recorded range of 0.2–19.0 years, including 73 views from age 18 onward. Age and recorded gender are audit fields only.
- **References.** Use dataset annotations for visibility and image-level AO groups. No independent qualified clinical adjudication is documented. The [review boundaries](#review-boundaries) apply even when geometry checks pass. The project makes no diagnostic claim.
- **Stage 1.** The [visibility rules](#stage-1-visibility) give 0 for no visible fracture annotation and 1 for a visible fracture annotation. Primary has 5,825 negatives and 4,467 positives from 4,697 patients. Keep 9,368 secondary views separate for secondary evaluation.
- **Stage 2.** Use [Scenario A after conflict handling](#approved-conflict-handling), 2,564 views from 1,419 patients. IDs 0, 1 and 2 map respectively to `23r-M/2.1`, `23r-M/3.1` and `23r-E/2.1`. Defer E’s 741 additions unless validation warrants reconsideration before locked testing. Keep 139 unsupported candidates separate from 1,023 unassigned views.
- **Performance expectations.** Follow the [approved evaluation policy](#approved-evaluation-policy). Compare against simple baselines on validation, check meaningful recognition of every class, investigate overfitting and report withholding. Report raw counts, patient-level estimates and 95% uncertainty intervals where estimable. Sparse groups remain exploratory. There is no fixed accuracy guarantee. Verify saved-model reload, preprocessing parity, CPU latency and memory before serving.

Partition proportions, practice size, preprocessing details and confidence thresholds remain undecided. All counts below precede partitioning.

## Data and annotation checks

The owner reported using [GRAZPEDWRI-DX v2](https://figshare.com/articles/dataset/GRAZPEDWRI-DX/14825193/2). The [dataset paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9122976/) describes the projection and tag meanings in Figure 2 and Table 2. The audit reads `data/raw/dataset.csv` as UTF-8 with BOM handling, strings and preserved blanks. The 17 columns cover linkage, patient demographics, study and view, timing, AO classification, visibility and other flags, spacing and manufacturer.

- **Linkage.** 20,327 rows, 6,091 distinct patients, no blank patient or image keys and no duplicate image keys. All 20,327 Pascal VOC files under `data/raw/folder_structure/pascalvoc/` matched one-to-one by filename stem. Trim object names and count `fracture` objects with bounding rectangles. No unmatched rows or missing fracture rectangles. The alternative annotation formats were outside this check.
- **Geometry.** 18,090 fracture rectangles. Views with 0, 1, 2, 3 and 4 boxes numbered 6,777, 9,212, 4,137, 200 and 1. XML supplies locations without a bone-to-code assignment. All four image archives are now local. Historical Part 1 figures refer only to the 5,031 PNGs in the first ZIP.
- **View fields.** Projection 1 frontal 10,086, 2 lateral 10,148, 3 oblique 93. Left 11,135 and right 9,192. Ages parsed numerically over 0.2–19.0 years. No age filter is applied.
- **Tags.** Assigned / blank counts were initial examination 10,861 / 9,466, cast 5,776 / 14,551, metal 708 / 19,619, diagnostic uncertainty 537 / 19,790 and visible fracture 13,550 / 6,777. An assigned value is `1`. Blanks mean unassigned in this analysis. They cannot certify absence or establish follow-up timing.
- **AO.** 14,158 coded views include 8,686 single-token and 5,472 multi-token views. The [exact inventory](ao_inventory.md#exact-raw-values) preserves 107 nonblank raw strings and blank. Split on comma or semicolon and trim tokens without repairing punctuation. An early semicolon-only pass missed three views from one patient. Affected analyses were rerun. Of 50 tokens, 19 unresolved spellings involve 213 views and 71 patients. See the [token dictionary](ao_inventory.md#token-dictionary) and [coding references](ao_inventory.md#reference-and-interpretation).

### Age and recorded gender

Saved [Cells 83–86](notebooks/01_metadata_audit.ipynb) matched the local CSV/XML rerun. All 20,327 ages parsed. The median across views is 11.2 years. There are 73 views at age 18 or above, including 35 in Stage 1 primary and two in A. All remain eligible under the age policy. All 10,842 study-side groups have a consistent age. Across studies 1,378 patients have multiple ages. The recorded gender field is stable within all 6,091 patients. Preserve F, M and the rare O value without inferring its meaning. Avoid reporting outcomes for tiny subgroups.

Stage 1 primary median ages per view are 12.2 for negatives and 10.0 for positives. A medians in ID order are 10.45, 9.5 and 11.0. These are distribution checks. Repeated views give some patients more weight.

### Timing, spacing and other tags

All 10,842 study-side groups have populated linkage keys. Initial tags vary within 42 groups across the full dataset, including the 41 mixed-timing exact projection pairs reported below. Retain the approved per-view initial-tag rule. An unmarked timing tag cannot establish follow-up. No chronology was inferred.

All spacing values parsed and were positive. Siemens accounts for 20,215 views at 0.144 and Agfa for 112 at 0.143. Device and recorded spacing coincide in this export, so their effects cannot be separated from these counts. Osteopenia is tagged on 2,473 views and unmarked on 17,854. Only two Stage 1 primary views carry the tag. No additional filter is supported by these checks alone.

### Visibility and AO availability

Visibility matched positive box count on every view. The table gives views / patients before and after excluding explicit uncertainty on the current view.

| Box | AO | All | Uncertainty unmarked |
|---|---|---:|---:|
| No | Blank | 6,004 / 2,737 | 5,657 / 2,586 |
| No | Present | 773 / 630 | 686 / 557 |
| Yes | Blank | 165 / 86 | 159 / 82 |
| Yes | Present | 13,385 / 3,535 | 13,288 / 3,464 |

The remaining 19,790 views from 5,876 patients comprise 13,447 boxed and 6,343 unboxed views. A missing AO string cannot establish normality. A coded examination can include an unboxed projection.

### Earlier subtype exploration

An early filter required visibility, nonblank AO, no delimiter and no uncertainty tag. It allowed both cast states and all projections. Leading view / patient counts before and after requiring one box were:

| AO | Before | One box |
|---|---:|---:|
| 23r-M/2.1 | 2,716 / 1,344 | 2,692 / 1,338 |
| 23r-M/3.1 | 1,474 / 343 | 1,459 / 343 |
| 23-M/2.1 | 1,369 / 442 | 506 / 289 |
| 23-M/3.1 | 1,432 / 250 | 545 / 219 |
| 23r-E/2.1 | 462 / 114 | 462 / 114 |

The one-box subset had 6,037 views / 2,394 patients and the two-box subset 1,876 / 713. Observed AO × cast × projection strata numbered 117 before and 107 after the one-box restriction. These filters predate the Stage 1 primary rule. The earlier 114 patients for radial E/2.1 cannot be used as a test count. Part 1 sampling with seed 42 yielded 47 views from 14 patients. Decode, counts, areas and bounds passed. Clinical review remains pending. The sample cannot establish population accuracy.

## Stage 1 visibility

### Companion evidence

Group the full dataset by patient, study and wrist side before per-view exclusions. Patient and study alone produced 10,699 groups, including 143 with both sides. Adding side gave 10,842 groups, 1,369 singletons and 665 mixed-visibility groups. Adding the time hash split everything into singletons. Matching remains an operational proxy.

- Exactly one frontal and one lateral view gave 9,288 pairs from 5,701 patients. Zero, one and two boxed views occurred in 2,773, 658 and 5,857 pairs. Zero, one and two uncertainty tags occurred in 9,029, 9 and 250 pairs. Initial tags differed in 41 pairs.
- Across all pairs, 2,803 had both AO strings blank, 24 had one coded view, 6,417 had identical nonblank strings and 44 had different nonblank strings. Both images were available for 2,314 pairs.
- Among 658 mixed pairs, the unboxed view was frontal in 521 and lateral in 137. Of 619 with codes on both views, 617 had identical strings. All 12 with just one code had it on the boxed view. Of 589 with neither uncertainty tag, 586 also matched on initial tag. Of these 586, 549 of 550 dual-coded pairs agreed. Both images were available for 146 pairs from 131 patients. Eight pairs were previewed locally, with counts checked on 16 images.
- Among 686 coded unboxed views without explicit uncertainty, 553 had a boxed partner in exact pairs, 85 had an unboxed partner and 48 fell outside that pattern. Among 159 uncoded boxed views, 25 had an unboxed partner, 119 a boxed partner and 15 fell outside. The broader group rule below includes views with blank AO too.

### Owner decisions and priority order

| First matching condition | Views | Patients | Handling |
|---|---:|---:|---|
| Explicit uncertainty on this view | 537 | 269 | Exclude |
| At least one fracture box | 13,447 | 3,513 | Positive |
| Unboxed with a boxed group companion | 598 | 539 | Negative |
| No group box but AO somewhere in group | 130 | 74 | Review outside binary cohort |
| Remaining unboxed views | 5,615 | 2,550 | Negative |

**Owner approved the 598 negatives**, superseding the earlier proposal to hold them out. The target is visible annotation on this projection. A boxed companion explains how an injury code can coexist with an unboxed view. Copying the positive label would change the task to examination-level detection. Of the 598, 586 meet the stricter paired review criteria, three differ on timing, two have uncertain partners and seven are outside exact pairs. A negative answer must be worded as “no visible fracture on this view”.

**The 130 stay under review.** No view in their group provides a box to reconcile the AO evidence. The audit cannot distinguish incomplete annotation from an injury without a visible box. The group rule includes blank individual strings. Neither forced binary label is justified. This is why subtracting 598 from 686 does not give 130.

### Selection and shortcut risks

**Five-group comparison (view counts, age median per view).** Companion uncertainty counts a different view with an explicit tag within patient/study/side. Singletons cannot have a flagged companion. Timing mismatch counts views in groups with differing initial tags. Blank tags remain unassigned.

| Status | Cast | Metal | Frontal / lateral / oblique | Median age | Initial | With companion | Other uncertain | Timing mismatch |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| boxed | 5539 | 593 | 6528 / 6846 / 73 | 10.5 | 4474 | 12550 | 1 | 43 |
| candidate_negative | 35 | 84 | 2749 / 2847 / 19 | 12.3 | 5428 | 5207 | 6 | 31 |
| unboxed_companion | 121 | 25 | 465 / 132 / 1 | 12.6 | 409 | 598 | 2 | 3 |
| ao_without_box | 81 | 6 | 78 / 52 / 0 | 12.3 | 39 | 90 | 0 | 2 |
| uncertain | 0 | 0 | 266 / 271 / 0 | 12.5 | 511 | 513 | 504 | 6 |

All ages parsed numerically (0.2–19.0). Nine eligible views have uncertain companions. Keep flags for review. No patient-level rates inferred from view counts.

Cast tags occurred in 41.19% of eligible positives versus 2.51% of negatives. Initial tags occurred in 33.27% versus 93.95%. A descriptive rule predicting positive on blank timing alone would capture 8,973 of 13,447 positives and correctly reject 5,837 of 6,213 negatives. Even without cast or metal tags, 3,107 of 3,237 timing-blank views were positive. These are descriptive associations before any split.

| Restriction | Positive | Negative | Patients |
|---|---:|---:|---:|
| All eligible | 13447 | 6213 | 5869 |
| No cast tag | 7908 | 6057 | 5545 |
| No metal tag | 12854 | 6104 | 5808 |
| Neither tag | 7574 | 5955 | 5485 |
| Initial tag | 4474 | 5837 | 4706 |
| Initial tag and neither treatment tag | 4467 | 5825 | 4697 |


**Owner selected** initial-tagged views with neither treatment tag to reduce opportunities to exploit treatment and timing. This narrows applicability. The broader eligible pool remains available for secondary assessment within held-out patients.

| Population | Positive | Negative | Companion negatives included | Total | Patients |
|---|---:|---:|---:|---:|---:|
| Primary | 4,467 | 5,825 | 409 | 10,292 | 4,697 |
| Secondary | 8,980 | 388 | 189 | 9,368 | 1,987 |
| Eligible | 13,447 | 6,213 | 598 | 19,660 | 5,869 |

No views overlap. The 815 shared patients rule out treating secondary as an independent test set.

## Stage 2 scenario comparison

Start from the 4,467 Stage 1 primary positives from 2,334 patients. Restrict to 4,433 frontal or lateral views, still 2,334 patients. These include 46 blank, 834 multiple and 3,553 single AO strings. One fracture box leaves 3,298 views / 2,007 patients, including 2,935 / 1,707 with one nonblank code.

**Approved dictionary.** The notebook maps 0 to `23r-M/2.1` (buckle), 1 to `23r-M/3.1` (simple complete metaphyseal) and 2 to `23r-E/2.1` (Salter–Harris II). The radius prefix matters. A single bare forearm code can describe both bones. Do not derive a separate distal greenstick class. Use the [AO reference](ao_inventory.md#reference-and-interpretation) for interpretation limits. Counts below are image-level AO groups before conflict handling, given as views / patients.

| Scenario | Eligibility within standard projections | Total | ID 0 | ID 1 | ID 2 |
|---|---|---:|---:|---:|---:|
| A | Standalone target, one box | 2,566 / 1,419 | 2,155 / 1,215 | 296 / 149 | 115 / 69 |
| B | Standalone target, any positive box count | 2,577 / 1,423 | 2,165 / 1,218 | 297 / 150 | 115 / 69 |
| C | Exactly one target occurrence, other tokens allowed, one box | 2,870 / 1,688 | 2,240 / 1,290 | 453 / 296 | 177 / 128 |
| D | Exactly one target occurrence, other tokens allowed, any positive box count | 3,341 / 1,789 | 2,343 / 1,302 | 746 / 376 | 252 / 138 |
| E | A plus screened multi-code views, any positive box count for additions | 3,307 / 1,775 | 2,319 / 1,293 | 736 / 371 | 252 / 138 |

**Historical comparison.** The owner now starts with A alone. E is deferred unless validation warrants reconsideration before locked testing. A limits annotation ambiguity but has sparse minority classes. B adds only 11 standalone views. C adds 304 multi-code views, 280 lateral, and a single box cannot identify the target bone. D maximizes support but admits unresolved combinations. Of the standard projections, 1,089 had zero target occurrences, 3,341 had one and three had two. Multiple targets remain outside the single-label contract.

**How E was constructed.** The 764 multi-code additions in D over B span 385 patients, 26 trimmed strings and 23 sorted combinations. Exactly 746 passed the requirement that every extra token start with `23u-`. Exclude 18 failing that rule and five further views with unresolved tokens. The screen checked `23u-E/1`, `23u-M/2.` and `72B.(b)` in this pool. Retain 741 views from 374 patients, including 356 patients new to A. E covers 74.03% of primary positive views versus A's 57.44% before conflict handling. These percentages measure eligibility.

Two other alternatives were explored. Removing the 23 review views directly from D gives 3,318 / 1,779 and includes the 11 standalone multi-box views excluded from E. Adding two standalone paired-bone groups to A as separate strings gives 2,780 / 1,608, including 181 / 167 for `23-M/2.1` and 33 / 33 for `23-M/3.1`. Neither alternative defines the selected comparison.

### Approved conflict handling

All scenarios contain one study-side group with disagreeing candidate codes. A and E share the same two affected views, unavailable in Part 1. The notebook sets both aside in Stage 2 only. All 741 additions remain and no within-group disagreements remain. Across all studies, patients spanning multiple codes fell from 14 to 13 in A and 27 to 26 in E. Of those remaining, 11 and 21 differ only across sides. The remaining 2 and 5 have same-side differences across studies. In E these cover 15 eligible views across ten study-side groups, with two images available in Part 1. Recorded age differences of 1.0–4.4 years (median 1.1) make separate events plausible but unconfirmed. The owner approved retaining these patients with flags.

| ID | A views / patients | E views / patients | A frontal / lateral patients | E frontal / lateral patients | Added share of E views |
|---|---:|---:|---:|---:|---:|
| 0 | 2,154 / 1,215 | 2,318 / 1,293 | 875 / 1,199 | 956 / 1,277 | 164 / 2,318 (7.08%) |
| 1 | 295 / 148 | 735 / 370 | 146 / 145 | 365 / 357 | 440 / 735 (59.86%) |
| 2 | 115 / 69 | 252 / 138 | 48 / 66 | 116 / 133 | 137 / 252 (54.37%) |
| Total | 2,564 / 1,419 | 3,305 / 1,775 | — | — | 741 / 3,305 |

Frontal image shares in ID order are 41.97%, 50.17%, 42.61% for A and 42.54%, 50.61%, 47.22% for E. E improves minority support. The uneven additional-code shares create an opportunity to learn co-injury cues. Actual shortcut use remains untested.

### Anatomical attribution and box sensitivity

Before screening, 342 matched pairs had the same normalized code combination. Frontal box counts were higher in 248, lower in six and equal in 88. Both images were available for 87 pairs, of which 84 passed screening. Sampling one per candidate code × token count × frontal/lateral box-count combination (seed 42) yielded ten pairs from ten patients. The 20 images and 35 rectangles passed decoding, count and bounds checks. Seven pairs had no intersecting rectangles and three had intersections on the lateral view only. Of 61 available screened pairs with two frontal boxes and one lateral box, the queue included three, one per candidate class. All nine rectangles passed geometry checks. The sample overrepresents rare combinations. Geometry, anatomical superposition and clinical attribution are separate questions.

| Screened additions | One box | Two | Three | Total | Equal box and token count |
|---|---:|---:|---:|---:|---:|
| Frontal | 20 | 347 | 9 | 376 | 351 (93.35%) |
| Lateral | 273 | 88 | 4 | 365 | 87 (23.84%) |

There were 301 views with fewer boxes than tokens, 438 with equal counts and two with more. An equal-count rule would retain 438 views from 355 patients, including 84, 280 and 74 views by target ID. It removes 278 lateral but only 25 frontal views without establishing correspondence. Equal counts remain a sensitivity analysis only. Anatomical observations remain uncertain. Qualified review or explicit documentation of its absence is required before interpreting subtype results.

## Exclusion accounting

The 1,162 views outside deferred E belong to 622 patients. Of these patients, 559 have no E views and 63 also contribute E views. For A the analogous figures are 1,903 outside views, 915 outside-only patients and 69 shared. Apply the first matching reason below. A reason for exclusion does not establish an unsupported diagnosis.

| Priority condition | Views | Patients |
|---|---:|---:|
| Oblique projection | 34 | 33 |
| Missing AO | 46 | 29 |
| Conflicting candidate labels | 2 | 1 |
| Multiple target hits | 3 | 2 |
| Extra codes requiring review | 23 | 12 |
| Standalone target with multiple boxes | 11 | 10 |
| Exact paired metaphyseal code | 795 | 406 |
| Other strings with no target | 248 | 149 |

Of 805 exact paired strings (673 M/2.1 and 132 M/3.1), ten were counted as oblique first. The residual 248 views cover 37 trimmed strings. In priority order, unresolved tokens account for 44 views / 35 patients, paired metaphyseal combinations 28 / 15, other combinations 36 / 18 and remaining single tokens 140 / 83. The 13 remaining single-token strings form the exploratory rejection pool. All 25 two-box views in it have a both-bone shaft code.

### Unsupported reference evidence

Rechecking the full study-side groups yielded 127 candidate views with matching nonblank companion strings, nine singletons, three with blank companions and one disagreement that persisted after token normalization. Set the disagreement aside, retain evidence flags and leave Stage 1 unchanged. Agreement is not independent clinical validation.

| Group after conflict removal | Views | Patients |
|---|---:|---:|
| Both-bone shaft | 35 | 20 |
| Radius shaft | 31 | 17 |
| Other distal radius | 27 | 16 |
| Distal ulna | 26 | 19 |
| Ulna shaft | 20 | 11 |
| Unique total | 139 | 82 |

The distal radius group tests a closer anatomical comparison. Shaft cases may be easier to distinguish by location. No fourth class has been adopted. Missing labels, paired patterns and ambiguous combinations remain separate from proposed unsupported references.

## Evaluation roles and consistency

**Verified through Cells 80–82.** Roles partition the 4,467 primary positives by view. A and E shared all 2,564 baseline views with identical IDs. The role lookup matches E on all 3,305 labeled views. Every one of the remaining 1,162 views has a missing subtype ID.

| Role | Views | Patients | Working use |
|---|---:|---:|---|
| Baseline supported | 2,564 | 1,419 | Initial supported cohort |
| Experimental addition | 741 | 374 | Deferred additions |
| Unsupported candidate | 139 | 82 | Exploratory rejection assessment |
| Unassigned | 1,023 | 543 | No subtype scoring |

The diagonal below counts unique patients per role. Off-diagonal cells count patients in both roles. The notebook multiplies the transpose of a binary patient-by-role matrix by that matrix.

| Patients | Baseline | Addition | Unassigned | Unsupported |
|---|---:|---:|---:|---:|
| Baseline | 1,419 | 18 | 52 | 1 |
| Addition | 18 | 374 | 12 | 0 |
| Unassigned | 52 | 12 | 543 | 3 |
| Unsupported | 1 | 0 | 3 | 82 |

Among 2,334 patients, 2,252 appear in one role, 80 in two and two in three. The 18 shared patients explain why 374 addition patients increase the total by 356. A future shared patient partition must precede stage and role filtering, including calibration and practice. No partition exists.

### Approved evaluation policy

Start with A. Use validation F1 for Stage 1 with sensitivity and specificity, and macro F1 before withholding for Stage 2. If E is revisited, compare on the same held-out A cases. Keep additional views separate. Assess sigmoid and maximum softmax confidence, optionally fit temperature scaling and choose thresholds on calibration data. Evaluate Stage 2 directly on reference-eligible views, then evaluate predicted routing from the same input pixels. For each candidate class count correct final labels and any issued labels over all eligible true cases, including upstream misses and abstentions. Report coverage, error among answers, the coverage gap across classes and uncertainty intervals. With zero answers, conditional error is undefined.

For the exploratory unsupported group, report two rates over the same held-out candidates. Count any supported label issued by Stage 2 when called directly, then count any supported label issued through the full pipeline. Also report issuance among those routed, with raw counts and uncertainty. Report Stage 1 misses and both stages’ abstentions separately. Also measure false-positive referrals from Stage 1 negatives. Restrict advice if rejection is unreliable. An 80% coverage target is exploratory. Even 100 independent test patients per class give roughly ±8 percentage points near 80% under a simple binomial approximation. Baseline ID 2 has only 69 patients before splitting. Report sparse estimates as exploratory under the approved uncertainty policy.

## Release and license

**Attribution.** Eszter Nagy, Michael Janisch, Franko Hrzic, Erich Sorantin and Sebastian Tschauner (2022). [GRAZPEDWRI-DX, version 2](https://doi.org/10.6084/m9.figshare.14825193.v2). Figshare. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). RubberBone filters views and groups annotation codes for educational evaluation. Original files remain unchanged. See the [dataset paper](https://doi.org/10.1038/s41597-022-01328-z).

The [version-specific DataCite record](https://api.datacite.org/dois/10.6084/m9.figshare.14825193.v2) explicitly identifies CC BY 4.0. The [Figshare version API](https://api.figshare.com/v2/articles/14825193/versions/2) returned empty license fields but provides the release manifest below. Under the [license terms](https://creativecommons.org/licenses/by/4.0/legalcode), sharing and adaptation including display are permitted with attribution. Preserve supplied notices, link the source and license, state actual changes such as resizing or overlays and avoid implying endorsement or adding restrictions. Privacy and other rights still apply. Keep raw cases out of Git and public audit reports. Before public display review the specific examples for identifying information and include credit in the app.

| Release file | Bytes | Figshare MD5 | Local status |
|---|---:|---|---|
| dataset.csv | 1,850,724 | `f2e996300443654faa62983b7ef1b4c1` | Matched |
| folder_structure.zip | 26,304,897 | `e484b434286428750e9c838a7ed6ada7` | Extracted XML audited, original ZIP unavailable for comparison |
| images_part1.zip | 4,046,496,654 | `964fae38f2f2b6657463922838ddec0e` | Matched |
| images_part2.zip | 4,122,307,169 | `4c0e859f24166584bbb34800040d9b71` | Matched |
| images_part3.zip | 3,851,047,067 | `9c61c1acc2930d414d1e8141e265b01e` | Matched |
| images_part4.zip | 4,207,646,096 | `d35abc668fcec0b5805048760fe448de` | Matched |

Local SHA-256 fingerprints for reproducibility

- CSV `55a53cbe9673e5f29ef0f2f6074ae791f1c27a3b48efadcd0b771225ff6379e8`
- Part 1 `3fe5565a84f780119b28bd6294e73c6fedb1d9ad952f41975847eda25458a7c8`

## Full image coverage

The owner supplied Parts 2–4. The [combined checks](notebooks/01_metadata_audit.ipynb) ran locally outside Jupyter. All four release MD5 values matched. Parts 1–4 contain 5,031, 5,143, 4,842 and 5,311 PNGs respectively. The 20,327 distinct stems exactly matched the CSV and XML across 6,091 patients. This covers all 10,292 primary views, all 2,564 Scenario A views including 115 SH-II views from 69 patients, and all 139 unsupported candidates.

All 20,327 decoded as Pillow `I;16`. Zero processing failures, constant images or invalid fracture box bounds. Across all four parts there were zero repeated hashes of mode, size and decoded pixels. This check does not detect altered near-duplicates or validate clinical attribution. Repeat if inputs change. Saved Cells 91–94 matched the independent scan.

## Part 1 image availability

The local [image audit](notebooks/01_metadata_audit.ipynb) uses the original Part 1 ZIP listing before any lookup by stem. All 5,031 PNG entries have unique stems in the CSV. The remaining 15,296 CSV views are in Parts 2–4. The following table preserves the original Part 1 comparison.

| Group | Eligible views | Local views | Local patients |
|---|---:|---:|---:|
| Full audit | 20,327 | 5,031 | 1,499 |
| Stage 1 primary | 10,292 | 2,564 | 1,166 |
| Primary negative | 5,825 | 1,480 | 731 |
| Primary positive | 4,467 | 1,084 | 568 |
| Stage 1 secondary | 9,368 | 2,322 | 487 |
| Stage 2 A | 2,564 | 604 | 346 |
| A ID 0 | 2,154 | 523 | 305 |
| A ID 1 | 295 | 58 | 30 |
| A ID 2 | 115 | 23 | 15 |
| Unsupported candidates | 139 | 44 | 23 |

A patient counts as local with at least one matching view. The combined scan above supersedes this partial coverage snapshot. Availability alone does not change eligibility.

**Verified locally.** The first pass assumed XML size fields were populated and yielded no usable checks. The corrected scan used actual PNG dimensions. All 5,031 entries decoded as single-channel 16-bit images (Pillow `I;16`). Zero read failures, constant images, out-of-bounds or nonpositive fracture rectangles, or repeated decoded-pixel hashes. Bounds do not verify anatomical alignment. The hash covers mode, dimensions and pixel bytes, so altered near-duplicates are outside this result. Preserve 16-bit information during future preprocessing checks.

## Notebook map

Positions count all cells from one in [01_metadata_audit.ipynb](notebooks/01_metadata_audit.ipynb), including headings. They differ from kernel execution numbers. Use the project kernel from the notebook directory. Rebuild dependencies after a restart. Avoid running private review write cells unintentionally.

| Positions | Section and key variables |
|---|---|
| 1–29 | CSV, XML and early support. `df`, `box_counts`, `audit`, `candidate_boxes`, `one_box_candidates`, `image_members`, `support_all`, `support_one_box` |
| 30–45 | Stage 1 pairing. `stage1`, `study_keys`, `paired_studies`, `pair_breakdown`, `wide`, `review_pairs`, `show_pair` |
| 46–61 | Five groups and populations. `s1_review`, `a`, `eligible`, `primary`, `secondary` |
| 62–89 | Stage 2 A–D and box audit. `s2`, `standard`, `radius`, `pool`, `review_needed`, `expanded_candidates`, `paired_boxes` |
| 90–97 | Matched review. `ready`, `s2_queue`, `s2_review_table` |
| 100–127 | Cells 1–25. `E`, `populations`, `added`, `conflict_frames`, `provisional`, `wrist_studies` |
| 129–150 | Cells 26–44. `projection_support`, `multi_audit`, `focus_review`, `equal_box_additions`, `retention` |
| 152–170 | Cells 45–61. `eligibility_audit`, `outside_both`, `exclusion_audit`, `residual_audit`, `other_single`. Cell 53 reuses Cell 17’s `exclusion_summary` |
| 172–184 | Cells 62–73. `unsupported_candidates`, `reference_audit`, `unsupported_provisional` |
| 186–191 | Cells 74–79. `stage2_label_map`, `stage2_populations`, `label_support`, `stage2_roles`, `role_summary` |
| 193–195 | Cells 80–82. `baseline_labels`, `experimental_labels`, `role_labels`, `patient_role_matrix`, `role_overlap` |
| 197–200 | Cells 83–86. Remaining metadata and cohort summaries using `meta`, `groups` and `spacing` |
| 202–205 | Cells 87–90. Part 1 listing, cohort coverage, decoding and duplicate checks with `availability_summary`, `checks` and `duplicate_groups` |
| 207–210 | Cells 91–94. All-archive checksums, coverage, decoded pixels and exact duplicates via `parts`, `all_stems`, `all_checks` and `by_hash` |
| 212 | Private v1 export to `data/processed/partition_input_v1.csv`. Already created with exclusive write mode. Does not include raw AO. |
| 213–218 | V2 support, roles and private export. See [results](benchmark_v2.md). |

## Review boundaries

Automated geometry checks covered all 20,327 images. Earlier previews were small Part 1 convenience samples. No independent qualified clinical adjudication is documented for this project. Reference labels describe dataset annotations. Valid rectangles and matching AO strings cannot establish clinical correctness or visibility of the coded injury in a particular projection.

## Prior research context

See the [AO study cross-check](ao_inventory.md#study-cross-check) for nonreproducible mappings and the distinction between image and patch counts. The following sources and limitations are retained from the earlier project review.

Targeted review of public papers, indexed abstracts, publisher methods and preprints, December 2026. Searches included GRAZPEDWRI-DX with fracture morphology, AO, cast suppression, shortcuts, calibration, abstention, selective prediction, Grad-CAM, overlap, student feedback and decision switching. This was not a systematic review. Some findings rely on abstracts or indexed excerpts. Before a publication claim, repeat searches in PubMed, Scholar and arXiv, follow citations and record close studies, exclusions and dates.

| Research | What it establishes and what to carry forward |
|---|---|
| [Dataset paper](https://doi.org/10.1038/s41597-022-01328-z) · [Original release](https://figshare.com/articles/dataset/GRAZPEDWRI-DX/14825193) | 20,327 images, 6,091 patients, 14,158 images with AO codes. One view can lack a visible box despite a known fracture. Multiple codes can coexist. Counts of images overstate independent cases. |
| [Haupt et al., 2026](https://pubmed.ncbi.nlm.nih.gov/42310365/) · [Methods](https://doi.org/10.1038/s41598-026-58763-w) | Binary fracture detection. Inception v3 used ImageNet transfer learning, first training a new head and then fine-tuning upper layers. The balanced 1,000-child test cohort excluded casts, metal and diagnostic uncertainty. AUROC 0.905 and AUPRC 0.920. Three zero-shot LLMs each had accuracy below 55%. No direct performance target for our subtype task. |
| [Fracture morphology preprint](https://arxiv.org/abs/2512.14196) | Maps image-level AO codes to local regions using additional anatomical information. Avoid guessing which code belongs to which box. |
| [Five-class pilot](https://www.mdpi.com/2313-433X/12/7/307) | Transfer learning and Grad-CAM already exist for this task. Extended DenseNet training reported balanced accuracy 0.532, sensitivity 0.969 for no fracture and 0.393 for buckle/torus. Recall differences motivate measuring who receives an answer. They do not establish a coverage gap. |
| [Cast suppression study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13585798/) | Cast handling has already been studied in fracture detection. Our comparison concerns subtype coverage and errors under one fixed policy. A cast can also indicate a different stage of care. |
| [Domain shift and calibration study](https://doi.org/10.1186/s12880-026-03171-9) · [Safety audit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13886356/) | Existing work addresses distribution shift and reliability. A different dataset with different anatomy and labels cannot validate our exact subtype endpoint. |
| [Student annotation study](https://pubmed.ncbi.nlm.nih.gov/36264961/) · [AI as teacher](https://pubmed.ncbi.nlm.nih.gov/40227327/) · [Decision switching](https://doi.org/10.1371/journal.pone.0322051) | Human learning and reliance have precedents. The eight-person teaching study reported resident improvement from 71.3% to 77.5%. It does not establish a benefit from our interactive feedback. |

If publication becomes a future goal, revisit the literature on selective classification by subtype and cast status before claiming novelty. Replication and negative results are useful portfolio evidence.
