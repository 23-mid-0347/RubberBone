# Image availability, integrity and exact duplicates

Add one section after Cell 86 in [the notebook](notebooks/01_metadata_audit.ipynb). Use the project kernel from the notebook folder. Reuse `zip_path` from position 16 and the cohort tables through Cell 82. Run locally, leaving member names, fingerprints and failures in memory. No extraction or image display is needed.

### Cell 87 — Check archive membership

A dictionary can silently overwrite duplicate stems. Check the original ZIP listing before creating a lookup.

```python
from pathlib import Path
from zipfile import ZipFile

with ZipFile(zip_path) as archive:
    members = [
        n for n in archive.namelist()
        if n.lower().endswith(".png") and not n.startswith("__MACOSX/")
    ]

stems = pd.Index([Path(n).stem for n in members])
print("PNG entries", len(stems))
print("Repeated stems", stems.duplicated().sum())
print("Outside CSV", (~stems.isin(audit["filestem"])).sum())
print("CSV views absent here", (~audit["filestem"].isin(stems)).sum())
assert len(stems) and stems.is_unique and audit["filestem"].is_unique
assert stems.isin(audit["filestem"]).all()
```

### Cell 88 — Count available views and patients

A patient counts as present if at least one eligible view is present. Class totals can overlap.

```python
def availability(frame):
    local = frame.loc[frame["filestem"].isin(stems)]
    return [len(frame), len(local), local["patient_id"].nunique()]

cohorts = {
    "All": audit, "Primary": primary, "Secondary": secondary,
    "A": stage2_populations["A"], "Unsupported": unsupported_provisional
}
for prefix, frame, label in [
    ("Primary", primary, "target"),
    ("A", stage2_populations["A"], "subtype_id")
]:
    for code, subset in frame.groupby(label):
        cohorts[f"{prefix} {code}"] = subset

display(pd.DataFrame.from_dict(
    {k: availability(v) for k, v in cohorts.items()},
    orient="index", columns=["eligible_views", "local_views", "local_patients"]
))
```

### Cell 89 — Decode and fingerprint every PNG once

This is the slow cell. Reading a whole member checks its ZIP CRC. Pillow loads the pixels, then we check XML fracture rectangles against the decoded dimensions and flag flat images. Hashing decoded pixels catches identical arrays even when file compression differs. The mode and dimensions are part of the fingerprint. Keep the raw bytes only for the current iteration.

```python
import hashlib
import io
import xml.etree.ElementTree as ET
from PIL import Image

rows_checked = []
failures = []
with ZipFile(zip_path) as archive:
    for stem, member in zip(stems, members):
        try:
            with Image.open(io.BytesIO(archive.read(member))) as im:
                im.load()
                if im.format != "PNG":
                    raise ValueError("Unexpected format")
                xml = ET.parse(annotation_dir / f"{stem}.xml")
                bad_box = False
                for obj in xml.findall("object"):
                    if obj.findtext("name", "").strip() != "fracture":
                        continue
                    box = obj.find("bndbox")
                    left, top, right, bottom = [
                        float(box.findtext(k)) for k in ("xmin", "ymin", "xmax", "ymax")
                    ]
                    if not (0 <= left < right <= im.width and 0 <= top < bottom <= im.height):
                        bad_box = True
                digest = hashlib.sha256(f"{im.mode}:{im.size}".encode())
                digest.update(im.tobytes())
                flat = all(lo == hi for lo, hi in im.getextrema()) if len(im.getbands()) > 1 else len(set(im.getextrema())) == 1
                rows_checked.append((stem, im.mode, bad_box, flat, digest.hexdigest()))
        except Exception as error:
            failures.append((stem, type(error).__name__))

checks = pd.DataFrame(rows_checked, columns=[
    "filestem", "mode", "bad_box", "flat", "pixel_hash"
])
print("Checked", len(checks), "Failures", len(failures))
display(checks["mode"].value_counts())
display(checks[["bad_box", "flat"]].sum())
assert len(checks) + len(failures) == len(stems)
assert not failures, "Inspect failure types before continuing"
```

### Cell 90 — Check duplicate groups

The first count includes every view in a duplicate group. The last count is especially important because duplicates across patients can leak across a patient-level split.

```python
checked = checks.merge(
    audit[["filestem", "patient_id", "fracture_visible", "ao_classification"]],
    on="filestem", validate="one_to_one", how="left"
)
assert checked["patient_id"].notna().all()
duplicates = checked.loc[checked["pixel_hash"].duplicated(keep=False)]
duplicate_groups = duplicates.groupby("pixel_hash")
print("Views in duplicate groups", len(duplicates))
print("Duplicate groups", duplicate_groups.ngroups)
print("Different visibility", duplicate_groups["fracture_visible"].nunique().gt(1).sum())
print("Different raw AO", duplicate_groups["ao_classification"].nunique().gt(1).sum())
print("Cross-patient groups", duplicate_groups["patient_id"].nunique().gt(1).sum())
```

Stop for review of any failures, box bounds issues, flat images or duplicates. Keep originals unchanged. This checks exact pixels only. Cropped, resized or re-encoded images with changed pixels may evade detection. Repeat across all intended archives together before partitioning.

## All four archives

Keep all four ZIPs compressed in `data/raw/` with their [official names](metadata_audit.md#release-and-license). Add the heading **Full archive checks** after Cell 90. Run the next four code blocks in order. After a kernel restart, rebuild `audit` and `annotation_dir` with notebook positions 1, 2, 10 and 11. The Part 1 scan can be skipped. Cell 93 prints progress after each archive, so allow several minutes. Do not display member names, hashes of individual images or failure records.

### Cell 91 — Match release checksums

MD5 is used here only to compare against published file checksums. Reading in chunks keeps memory use small.

```python
from pathlib import Path
from zipfile import ZipFile
from PIL import Image
import hashlib
import io
import xml.etree.ElementTree as ET

expected_md5 = [
    "964fae38f2f2b6657463922838ddec0e",
    "4c0e859f24166584bbb34800040d9b71",
    "9c61c1acc2930d414d1e8141e265b01e",
    "d35abc668fcec0b5805048760fe448de",
]
archives = [Path(f"../data/raw/images_part{i}.zip") for i in range(1, 5)]

def release_match(path, expected):
    digest = hashlib.md5()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest() == expected

for path, expected in zip(archives, expected_md5):
    assert path.is_file(), f"Missing {path.name}"
    assert release_match(path, expected), f"Checksum mismatch for {path.name}"
    print(path.name, "matched")
```

### Cell 92 — Check combined coverage

Keep every archive and member pair until uniqueness has been established. Exact set equality guarantees every filtered metadata cohort is covered.

```python
def png_members(path):
    with ZipFile(path) as archive:
        return [n for n in archive.namelist()
                if n.lower().endswith(".png") and not n.startswith("__MACOSX/")]

parts = {path: png_members(path) for path in archives}
all_stems = pd.Index([Path(n).stem for names in parts.values() for n in names])
print("Entries", len(all_stems), "Repeated stems", all_stems.duplicated().sum())
print("Missing", (~audit["filestem"].isin(all_stems)).sum())
print("Unexpected", (~all_stems.isin(audit["filestem"])).sum())
assert len(parts) == 4 and all_stems.is_unique and audit["filestem"].is_unique
assert len(all_stems) == len(audit) == 20327
assert set(all_stems) == set(audit["filestem"])
```

### Cell 93 — Scan all archives together

The helper checks one member at a time. Identical pixels across different ZIPs are compared together in Cell 94.

```python
def inspect_png(archive, member):
    stem = Path(member).stem
    with Image.open(io.BytesIO(archive.read(member))) as im:
        im.load()
        if im.format != "PNG":
            raise ValueError("Unexpected format")
        xml = ET.parse(annotation_dir / f"{stem}.xml")
        bad = False
        for obj in xml.findall("object"):
            if obj.findtext("name", "").strip() != "fracture":
                continue
            box = obj.find("bndbox")
            l, t, r, b = [float(box.findtext(k)) for k in ("xmin","ymin","xmax","ymax")]
            if not (0 <= l < r <= im.width and 0 <= t < b <= im.height):
                bad = True
        ranges = [im.getextrema()] if len(im.getbands()) == 1 else im.getextrema()
        digest = hashlib.sha256(f"{im.mode}:{im.size}".encode())
        digest.update(im.tobytes())
        return stem, im.mode, bad, all(a == b for a, b in ranges), digest.hexdigest()

results, errors = [], []
for path, names in parts.items():
    with ZipFile(path) as archive:
        for member in names:
            try:
                results.append(inspect_png(archive, member))
            except Exception as exc:
                errors.append((path, member, type(exc).__name__))
    print(path.name, "cumulative failures", len(errors))

all_checks = pd.DataFrame(results, columns=[
    "filestem", "mode", "bad_box", "flat", "pixel_hash"
])
display(all_checks["mode"].value_counts())
display(all_checks[["bad_box", "flat"]].sum())
assert not errors and len(all_checks) == len(all_stems)
```

### Cell 94 — Reconcile duplicate groups

```python
all_checked = all_checks.merge(
    audit[["filestem", "patient_id", "fracture_visible", "ao_classification"]],
    on="filestem", how="left", validate="one_to_one"
)
assert all_checked["patient_id"].notna().all()
repeated = all_checked.loc[all_checked["pixel_hash"].duplicated(keep=False)]
by_hash = repeated.groupby("pixel_hash")
print("Repeated views", len(repeated), "Groups", by_hash.ngroups)
for field in ["patient_id", "fracture_visible", "ao_classification"]:
    print("Groups differing in", field, by_hash[field].nunique().gt(1).sum())
```

Stop here. Review exceptions and duplicates before deciding how to handle them. Do not delete originals or split patients.
