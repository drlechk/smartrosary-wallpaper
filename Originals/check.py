"""Check source coverage and integrity without downloading or modifying artwork."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
catalog = json.loads((HERE.parent / "manifest.json").read_text(encoding="utf-8"))
index = json.loads((HERE / "index.json").read_text(encoding="utf-8"))
checksums = {}
for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, filename = line.split("  ", 1)
    if filename in checksums:
        raise SystemExit(f"Duplicate checksum for {filename}")
    checksums[filename] = digest

subjects = {entry["id"].removesuffix("-graphic")
            for entries in catalog.values() for entry in entries}
if not subjects or subjects != set(index):
    raise SystemExit(f"Catalog and original index disagree: {sorted(subjects ^ set(index))}")

referenced = set()
for subject, files in index.items():
    if not isinstance(files, list) or not files:
        raise SystemExit(f"Missing original for {subject}")
    referenced.update(files)

sources = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
           if p.is_file() and p.suffix.lower() in {".png", ".svg", ".jpg", ".jpeg", ".webp"}}
for label, names in [("index.json", referenced), ("SHA256SUMS", set(checksums))]:
    if names != sources:
        raise SystemExit(f"Source mismatch in {label}: {sorted(names ^ sources)}")

for name in sorted(sources):
    if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != checksums[name]:
        raise SystemExit(f"Changed original: {name}")
print(f"Verified {len(subjects)} subjects and {len(sources)} original files.")

groups = json.loads((HERE.parent / "categories.json").read_text())
assert groups["version"] == 1
ids = set()
for group in groups["categories"]:
    key = group["id"]
    assert key and key not in ids and key != "all" and group["names"]["en"]
    ids.add(key)
    includes = group.get("include", [])
    assert len(set(includes)) == len(includes) and set(includes) <= subjects, key
for size, entries in catalog.items():
    assert all(row["category"] in ids for row in entries), size
print(f"Verified {len(ids)} categories.")

# Hero copy is optional. Validate any supplied text and dedicated crops.
import re
for row in catalog["466"]:
    meta = row.get("hero")
    if meta is None or meta is False:
        continue
    for lang, parts in meta.get("text", {}).items():
        assert isinstance(parts, list) and len(parts) in (2, 3), (row["id"], lang)
        assert all(isinstance(s, str) and s.strip() for s in parts)
        assert len(parts) == 2 or parts[2] == ","
    if "reflections" in meta:
        assert row["category"] == "mysteries"
        assert meta["mysterySet"] in {"joyful", "luminous", "sorrowful", "glorious"}
        assert set(meta["reflections"]) == {"de", "pl", "en", "fr", "es", "pt"}
        for lang, parts in meta["reflections"].items():
            assert isinstance(parts, list) and len(parts) == 3, (row["id"], lang)
            assert all(isinstance(s, str) and s.strip() for s in parts)
    if "country" in meta:
        assert re.fullmatch("[A-Z]{2}", meta["country"])
    if "image" in meta:
        path, digest = meta["image"].split("?v=")
        assert re.fullmatch(r"hero/[a-zA-Z0-9_-]+\.webp", path)
        assert hashlib.sha256((HERE.parent/path).read_bytes()).hexdigest()[:10] == digest, path
print("Verified slideshow copy and header images.")
