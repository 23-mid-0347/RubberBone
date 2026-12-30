# Milestone 2 · frozen benchmark

Executed in local project Python 3.12.16 Jupyter kernels. No model performance measured. Prior notebook cells preserved. Only new sections were executed. No weights or dependencies fetched.

## Cohort

[Audit positions 213–218](notebooks/01_metadata_audit.ipynb) reproduce [all five counts](morphology_feasibility.md) and write private data/processed/partition_input_v2.csv. 4,263 supported views from 2,237 patients, 795 multi-label views, 418 patients spanning labels. The remaining 204 primary positives keep Stage 1 eligibility. First matching exclusion wins.

| Reason | Views | Patients |
|---|---:|---:|
| Missing AO |46|29|
| Other projection |34|33|
| Conflicting raw study-side strings |21|12|
| Other standalone code, exploratory |33|20|
| Partly mapped |28|14|
| Unresolved |42|34|

The 21 conflicts include one outside the complete-token screen. Only the 33 views matched the provisional other-code list in Cell 99. They are unadjudicated, with only five patients in test. Never use the other 171 as confirmed negatives. No morphology targets exported for any of these 204.

## Approved allocation

[Partition positions 13–20](notebooks/02_patient_partition.ipynb) contain a four-archive scan, support and overlap tables, allocator, checks and graph. Restart at position 15 if the unchanged private cache exists. Rebuild positions 13–14 if needed. All private trial outputs are in artifacts/m2/. Use the approved read-only copies in `data/processed/frozen_v2/{patients,views}.csv`. The column `candidate` holds the frozen partition. The original trial files remain for provenance. Original notebook backups remain private.

The coarse 64-bit difference hash within two bits flagged 96,260 cross-patient pairs involving 4,951 patients. That trial was rejected and archived under rejected_coarse/. Independent all-pairs comparison of centered normalized 32×32 grayscale thumbnails found maximum cross-patient correlation 0.985404, below the provisional 0.9995 threshold. No quarantine under this screen. Different crops, rotations or edits can escape it. Earlier exact pixel scan found no repeats.

Seed 2026. One randomly sampled view per patient within each task, selected without model scores. The 30 practice patients have no secondary or mixed primary membership. Reserve 15 negatives and 15 positives with slots 4 complete, 1 greenstick, 5 torus, 2 SH-II and 3 avulsion. The initial coarse trial found zero eligible single-family avulsion candidates under its restrictions. Permit co-labels for avulsion slots. Selected positive practice views carry 5/1/7/2/3 labels respectively. Keep every practice view private and protected.

From 1,200 seeded permutations choose the lowest summed squared deviation from proportional membership targets divided by expected counts floored at one, weighting representative label counts fourfold. No model scores used. 222 patients excluded. Columns below count distinct patients. Only eligible training views may be used in future training.

| Population | Train | Validation | Calibration | Test |
|---|---:|---:|---:|---:|
| All benchmark |3503|876|584|876|
| Primary |2796|703|467|701|
| Secondary |1188|298|200|301|
| Supported |1325|342|218|337|
| Representative complete/transverse |260|55|43|75|
| Representative greenstick |31|6|5|8|
| Representative torus |1048|274|170|263|
| Representative SH-II |87|20|13|17|
| Representative avulsion |147|37|24|36|

Verified repeated assignment equality, one partition per patient, representative counts, all five families present, private CSV round trips, notebook schema and preservation of existing nonempty cells. Owner approved seed 2026. Rechecked both SHA-256 digests and the complete patient-to-view join before training. No model training or test performance evaluation.

SHA-256 recorded by the notebooks

- partition_input_v2.csv `36404b9739044e83af294df1785a9bd76d24343ab1a219dbc81e5e1d619da61b`
- trial_v2_patients.csv `b3784aaa455d5e9d72758efc58dfcaef249eab2daa76c6047b9a96213aa44653`
- trial_v2_views.csv `3d6eca4d5d9bb67c84c4619fd838e52643f700ab37d258b6dbbeb542b2d6a9df`
