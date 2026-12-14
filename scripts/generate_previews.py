#!/usr/bin/env python3
"""Generate preview images for every model in the repo.

For each second-level category folder (e.g. Home/Kitchen) this writes
<category>/<subcategory>/images/<model-stem>.jpg for every .3mf / .stl found in
it (including project subfolders).

* .3mf files: the thumbnail embedded by Bambu Studio / OrcaSlicer is extracted
  (rendered with OpenSCAD if the file has none).
* .stl files: rendered with OpenSCAD, unless a .3mf with the same name exists or
  the STL is inside a project subfolder that has a .3mf (that gives the preview).

Images are flattened onto white, downscaled to at most MAX_SIZE px and saved as JPEG
to keep the repo small. Existing images are kept unless
--force is given.

Usage: python3 scripts/generate_previews.py [--force]
"""
import io
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = ["3D-Printer", "Home", "Organization", "Tech", "Kids", "Holidays", "Sports-Teams", "Recreation"]
MAX_SIZE = 300
# Preferred thumbnails inside a 3mf, best first.
THUMBNAILS_3MF = [
    "Auxiliaries/.thumbnails/thumbnail_3mf.png",  # designer's cover image (MakerWorld downloads)
    "Metadata/plate_1.png",                        # slicer render of plate 1
    "Metadata/thumbnail.png",
    "Metadata/top_1.png",
]


def save_image(data: bytes, out: Path) -> None:
    img = Image.open(io.BytesIO(data)).convert("RGBA")
    img.thumbnail((MAX_SIZE, MAX_SIZE))
    flat = Image.new("RGB", img.size, "white")
    flat.paste(img, mask=img.getchannel("A"))
    out.parent.mkdir(exist_ok=True)
    flat.save(out, "JPEG", quality=85, optimize=True)


def thumb_from_3mf(path: Path) -> bytes | None:
    try:
        with zipfile.ZipFile(path) as z:
            names = set(z.namelist())
            for name in THUMBNAILS_3MF:
                if name in names and z.getinfo(name).file_size > 0:
                    return z.read(name)
    except zipfile.BadZipFile:
        print(f"  ! not a zip (LFS pointer not pulled?): {path}")
    return None


def render_mesh(path: Path) -> bytes | None:
    with tempfile.TemporaryDirectory() as tmp:
        scad = Path(tmp) / "render.scad"
        png = Path(tmp) / "render.png"
        scad.write_text(f'color("SteelBlue") import("{path.as_posix()}");\n')
        cmd = ["openscad", "-o", str(png), "--imgsize=800,800", "--autocenter", "--viewall",
               "--colorscheme=Tomorrow", "--projection=p", str(scad)]
        try:
            subprocess.run(cmd, check=True, capture_output=True, timeout=300)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, FileNotFoundError) as e:
            # OpenSCAD needs an OpenGL context; on a headless box retry under xvfb-run.
            try:
                subprocess.run(["xvfb-run", "-a", *cmd], check=True, capture_output=True, timeout=300)
            except Exception:
                print(f"  ! render failed for {path}: {e}")
                return None
        return png.read_bytes() if png.exists() else None


def main() -> None:
    force = "--force" in sys.argv
    for cat in CATEGORIES:
        for sub in sorted(p for p in (ROOT / cat).iterdir() if p.is_dir()):
            images = sub / "images"
            for model in sorted(sub.rglob("*")):
                if images in model.parents or model.suffix.lower() not in (".3mf", ".stl"):
                    continue
                out = images / f"{model.stem}.jpg"
                if out.exists() and not force:
                    continue
                if model.suffix.lower() == ".3mf":
                    data = thumb_from_3mf(model) or render_mesh(model)
                else:
                    in_project = model.parent != sub
                    if model.with_suffix(".3mf").exists() or (in_project and any(model.parent.glob("*.3mf"))):
                        continue
                    data = render_mesh(model)
                if data:
                    save_image(data, out)
                    print(f"  + {out.relative_to(ROOT)}")
                else:
                    print(f"  - no preview for {model.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
