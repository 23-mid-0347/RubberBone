# Reproduce the five-label cohort

Append a section called “Data Contract v2 — morphology support” after position 212 in [01_metadata_audit.ipynb](notebooks/01_metadata_audit.ipynb). Use the project kernel in notebooks/. These cells work after a restart. Skip the existing export cell, which creates a file only once.

## Cell 96 — Restore Stage 1 membership

Use the private v1 export only for the audited Stage 1 membership. The raw CSV supplies original AO codes, projections and study groups. Reading keys as strings preserves their formatting. The join must find exactly one match per view. Keep all rows until checking disagreements across companion views.

```python
import pandas as pd

keys_v2 = ["patient_id", "study_number", "laterality"]
raw_v2 = pd.read_csv(
    "../data/raw/dataset.csv",
    usecols=["filestem", *keys_v2, "projection", "ao_classification"],
    dtype="string"
)
stage1_v2 = pd.read_csv(
    "../data/processed/partition_input_v1.csv",
    usecols=["filestem", "patient_id", "primary", "target"],
    dtype={"filestem": "string", "patient_id": "string",
           "primary": "boolean", "target": "Int64"}
)
assert len(raw_v2) == len(stage1_v2) == 20327
assert raw_v2["filestem"].is_unique and stage1_v2["filestem"].is_unique
views_v2 = raw_v2.merge(
    stage1_v2, on=["filestem", "patient_id"], validate="one_to_one"
)
assert len(views_v2) == 20327
assert views_v2[keys_v2].notna().all().all()
positive_v2 = views_v2["primary"] & views_v2["target"].eq(1)
assert positive_v2.sum() == 4467
print("All views and primary positives:", len(views_v2), positive_v2.sum())
```

## Cell 97 — Encode multiple labels

Each AO stem covers the paired, radius and ulna variants. Insertion order fixes the five output positions. A set removes repeated tokens. A view with both torus and avulsion has the vector [0, 0, 1, 0, 1]. This describes image-level annotations without assigning labels to particular boxes.

```python
families_v2 = {
    "complete_transverse": ["22-D/4.1", "23-M/3.1"],
    "greenstick": ["22-D/2.1"],
    "torus": ["23-M/2.1"],
    "salter_ii": ["23-E/2.1"],
    "avulsion": ["23-E/7"]
}
lookup_v2 = {
    stem.replace("-", bone + "-"): family
    for family, stems in families_v2.items()
    for stem in stems
    for bone in ("", "r", "u")
}
assert len(lookup_v2) == 18
tokens_v2 = (
    views_v2["ao_classification"].fillna("").str.split(r"[,;]")
    .map(lambda parts: {part.strip() for part in parts})
)
complete_v2 = tokens_v2.map(lambda codes: codes <= lookup_v2.keys())
labels_v2 = pd.DataFrame({
    family: tokens_v2.map(
        lambda codes: any(lookup_v2.get(code) == family for code in codes)
    )
    for family in families_v2
})
assert (positive_v2 & complete_v2).sum() == 4316
print("Output order:", labels_v2.columns.tolist())
```

The subset test requires every token to be recognized. A missing string becomes a set containing an empty token, so it fails the test. The temporary flags for excluded views must never be treated as negative training labels.

## Cell 98 — Screen and count

The group transform repeats each group's number of distinct nonmissing AO strings on all its rows. Use the entire CSV for this check, including views that will later be excluded. Different raw strings can reflect formatting or real variation. This is a conservative screen.

```python
conflict_v2 = (
    views_v2.groupby(keys_v2)["ao_classification"]
    .transform("nunique").gt(1)
)
standard_v2 = views_v2["projection"].isin(["1", "2"])
candidate_v2 = positive_v2 & complete_v2 & standard_v2
supported_v2 = candidate_v2 & ~conflict_v2
assert candidate_v2.sum() == 4283
assert (candidate_v2 & conflict_v2).sum() == 20

y_v2 = labels_v2.loc[supported_v2].copy()
patients_v2 = views_v2.loc[supported_v2, "patient_id"]
patient_labels_v2 = y_v2.groupby(patients_v2).any()
support_v2 = pd.DataFrame({
    "views": y_v2.sum(),
    "patients": patient_labels_v2.sum()
})
assert y_v2.any(axis=1).all()
assert (len(y_v2), len(patient_labels_v2)) == (4263, 2237)
assert support_v2["views"].tolist() == [899, 101, 3318, 263, 501]
assert support_v2["patients"].tolist() == [454, 51, 1773, 144, 256]
display(support_v2)
print("Views and patients:", len(y_v2), len(patient_labels_v2))
print("Multi-label views:", y_v2.sum(axis=1).gt(1).sum())
print("Patients spanning labels:", patient_labels_v2.sum(axis=1).gt(1).sum())
print("Primary positives outside support:", (positive_v2 & ~supported_v2).sum())
```

Each patient contributes at most once per family through `.any()`. The expected final three counts are 795, 418 and 204. The last group needs a separate role review. Save only aggregate outputs and stop here. No exports or patient assignments.
