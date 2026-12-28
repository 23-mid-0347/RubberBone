# Remaining metadata checks

One short section in [the notebook](notebooks/01_metadata_audit.ipynb) after Cell 82. This replaces the longer demographic exercise. Use the project kernel with pandas as `pd`, `audit`, `study_keys`, `primary` and `stage2_populations` loaded. Use the [notebook map](metadata_audit.md#notebook-map) after a restart. Skip private review writes.

### Cell 83 — Age and recorded gender

Parse on a copy. The 18+ flag is descriptive only.

```python
meta = audit.copy()
meta["age_num"] = pd.to_numeric(meta["age"], errors="coerce")
display(meta["age_num"].describe())
print("Missing or invalid ages", meta["age_num"].isna().sum())
print("Views aged 18+", meta["age_num"].ge(18).sum())
display(meta["gender"].value_counts(dropna=False))
print("Inconsistent gender", meta.groupby("patient_id")["gender"].nunique(dropna=False).gt(1).sum())
```

### Cell 84 — Study and timing consistency

Compare within patient, study and wrist side. Age can legitimately change across studies. A mixed initial tag needs a flag, not an automatic relabel.

```python
print("Blank key rows", meta[study_keys].isin([""]).any(axis=1).sum())
groups = meta.groupby(study_keys, dropna=False)
print("Study-side groups", groups.ngroups)
display(groups[["age_num", "initial_exam"]].nunique(dropna=False).gt(1).sum())
display(meta["initial_exam"].replace("", "unmarked").value_counts())
```

### Cell 85 — Device, spacing and osteopenia

Check whether spacing varies with the device. Preserve blank tags as unmarked.

```python
spacing = pd.to_numeric(meta["pixel_spacing"], errors="coerce")
print("Missing or nonpositive spacing", (~spacing.gt(0)).sum())
display(pd.crosstab(meta["device_manufacturer"], spacing))
display(meta["osteopenia"].replace("", "unmarked").value_counts())
```

### Cell 86 — Compare working cohorts

Summarize by target to spot differences in the training populations. Patient counts may overlap. The median is per view. Do not feed these metadata fields to either classifier.

```python
for name, frame, label in [
    ("Stage 1", primary, "target"),
    ("Stage 2 A", stage2_populations["A"], "subtype_id")
]:
    print(name)
    display(frame.groupby(label).agg(
        views=("filestem", "size"),
        patients=("patient_id", "nunique"),
        median_age=("age_num", "median"),
        age_18_plus=("age_num", lambda x: x.ge(18).sum()),
        osteopenia_tags=("osteopenia", lambda x: x.eq("1").sum())
    ))
    display(pd.crosstab(frame[label], frame["gender"]))
```

Save and compare with the [audit findings](metadata_audit.md#age-and-recorded-gender). Keep all records unchanged. No further demographic breakdown is planned unless an issue affects eligibility.
