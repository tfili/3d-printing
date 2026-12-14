#!/usr/bin/env python3
"""Report what is known about loose print files in the repo root (or given paths).

For each file prints: size, title, designer, origin (original/remix/profile),
MakerWorld model ids found in embedded image URLs (DSM000...<id> -> models/<id>),
source links found in the description, duplicates of files already in the repo,
and extracts a thumbnail to the given scratch dir so it can be looked at.

Usage: python3 inspect_files.py [--thumbs DIR] [files...]
"""
import hashlib
import re
import sys
import zipfile
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODEL_EXT = {".3mf", ".stl", ".step", ".stp", ".obj", ".scad", ".blend"}
THUMBS = ["Auxiliaries/.thumbnails/thumbnail_3mf.png", "Metadata/plate_1.png", "Metadata/thumbnail.png"]
LINK_RE = re.compile(r"https?://(?:www\.)?(?:makerworld\.com|printables\.com|thingiverse\.com)/[^\s\"'<>&\\]+")


def sha1(p: Path) -> str:
    return hashlib.sha1(p.read_bytes()).hexdigest()


def meta_3mf(p: Path, thumb_dir: Path | None) -> None:
    try:
        z = zipfile.ZipFile(p)
    except zipfile.BadZipFile:
        print("  not a zip (Git LFS pointer?)")
        return
    with z:
        model = z.read("3D/3dmodel.model")[:600_000].decode("utf-8", "replace") if "3D/3dmodel.model" in z.namelist() else ""
        for key in ("Title", "Designer", "Origin", "ProfileTitle", "DesignProfileId", "ModificationDate"):
            m = re.search(rf'<metadata name="{key}">([^<]*)', model)
            if m and m.group(1).strip():
                print(f"  {key}: {unescape(unescape(m.group(1).strip()))}")
        ids = sorted({str(int(x)) for x in re.findall(r"DSM0*(\d+)", model)})
        if ids:
            print("  MakerWorld ids from images: " + ", ".join(f"https://makerworld.com/en/models/{i}" for i in ids))
        links = sorted(set(LINK_RE.findall(unescape(unescape(model)))))
        if links:
            print("  links in description (may be the designer's OTHER models):")
            for link in links[:10]:
                print(f"    {link}")
        if thumb_dir:
            for name in THUMBS:
                if name in z.namelist() and z.getinfo(name).file_size:
                    out = thumb_dir / f"{p.stem}.png"
                    out.write_bytes(z.read(name))
                    print(f"  thumbnail: {out}")
                    break
            else:
                print("  no embedded thumbnail")


def main() -> None:
    args = sys.argv[1:]
    thumb_dir = None
    if "--thumbs" in args:
        i = args.index("--thumbs")
        thumb_dir = Path(args[i + 1])
        thumb_dir.mkdir(parents=True, exist_ok=True)
        del args[i:i + 2]
    files = [Path(a) for a in args] or sorted(
        p for p in ROOT.iterdir() if p.is_file() and p.name not in ("README.md", "LICENSE") and not p.name.startswith("."))
    existing = {}
    for p in ROOT.rglob("*"):
        if p.is_file() and p.suffix.lower() in MODEL_EXT and p.parent != ROOT and "venv" not in p.parts and ".git" not in p.parts:
            existing.setdefault(p.stat().st_size, []).append(p)
    for p in files:
        size = p.stat().st_size
        print(f"== {p.name}  ({size / 1e6:.1f} MB)")
        if p.suffix.lower() not in MODEL_EXT:
            print("  NOT A PRINT FILE: ask the user what it is")
        for other in existing.get(size, []):
            if other.resolve() != p.resolve() and sha1(other) == sha1(p):
                print(f"  EXACT DUPLICATE of {other.relative_to(ROOT)}")
        if p.suffix.lower() == ".3mf":
            meta_3mf(p, thumb_dir)


if __name__ == "__main__":
    main()
