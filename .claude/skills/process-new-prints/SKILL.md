---
name: process-new-prints
description: Sort new 3D print files (.3mf/.stl/etc.) dropped in the repo root into the category folders, find their source links, generate previews and update the READMEs. Use when the user says they added new files, asks to "process" or "organize" new prints, or loose model files appear in the repo root.
---

# Process new print files

The repo is organized as `<Category>/<Subcategory>/` and every README is generated
by `scripts/generate_readmes.py` from its `DATA` table. **Never edit README.md files
by hand**: edit `DATA` and rerun the script.

## 1. Inspect the new files

```bash
python3 .claude/skills/process-new-prints/inspect_files.py --thumbs <scratchpad>/thumbs
```

For each loose file in the root this prints title, designer, origin, MakerWorld ids,
links from the description, exact duplicates, and saves a thumbnail.

- **MakerWorld ids from images** (`DSM000…<id>`) are usually the model's own id, so
  `https://makerworld.com/en/models/<id>` works without a slug. If a file shows a
  single id, trust it; if several, verify.
- **Links in the description** are often the designer's *other* models or the
  original a remix is based on. Don't assume they're the source. A Thingiverse or
  Printables link on a `remix` usually points to the original: mention it in notes.
- **No metadata at all** means the user made it, it came from a generator, or the
  slicer stripped it. Look at the thumbnail (Read the PNG), then ask the user.
- **Duplicate checks:** an EXACT DUPLICATE goes. If the title or DesignProfileId
  matches a file already in the repo but the hash differs, compare ModificationDate
  and tell the user which is newer before deleting anything.
- **Not a print file** (e.g. .dxf, .pdf, .zip): ask. Don't commit big non-LFS files.
  Only .3mf and .blend are stored in Git LFS (`.gitattributes`).

## 2. Find missing source links

For files without an id, run WebSearch (standard mode, in parallel) for
`makerworld "<Title>" <Designer>`. Accept a result only when the title matches. If
the match is uncertain, add "Link found by search, please verify" to the notes. If
nothing turns up, use `MISSING` and put `"<Title>" by <Designer>` in the notes so the
user can find it later.

## 3. Choose a folder

Current categories (check `ORDER` and `DATA` in `scripts/generate_readmes.py` for
the up-to-date list):

| Category | Subcategories |
|---|---|
| 3D-Printer | Bambu-P1S (printer, AMS and AMS Flipper add-ons; A1 items live here too), Filament (spools, clips, drying, Sunlu heater), Printing-Tools |
| Home | Kitchen, Bathroom (incl. Manscaped stands), Soaps (TimePlast soap filament), Household (incl. O-Rings/) |
| Organization | Gridfinity, Batteries, Desk-Office, General-Storage |
| Tech | Phone, Smart-Home, Computer |
| Kids | Fidgets-Flexi, Toys-Props, Accessories |
| Holidays | Halloween, Christmas (Elf on the Shelf), Easter |
| Sports-Teams | one folder per team (Phillies, …) |
| Recreation | Travel, Drinks-Coolers, Golf, Games, Novelty-Gifts |

Rules:
- Any Gridfinity bin goes in `Organization/Gridfinity`. Gridfinity files with no
  metadata (e.g. `gf-rebuilt-bin-…`) come from the Perplexing Labs generator: source
  `PERPLEXING`.
- Designs that include .scad/.py/.blend sources with no outside source are usually
  the user's own: source `OWN`. Confirm if unsure.
- Several files for one design (variants, STL + 3MF + sources) go in a project
  subfolder, listed as one row `["Folder/"]`. Related single files (e.g. a design
  and its cap) share one row: `["a.3mf", "b.3mf"]`.
- If nothing fits, propose a new subcategory to the user rather than forcing it.
  A new subcategory is a new key in `DATA` (add a display name to `NAMES` if it is
  hyphenated). A new category also needs `ORDER` and `_desc`.
- Clean up ugly download names only when they're unclear (e.g. drop `(3)` suffixes,
  translate non-English names). Keep normal download names as they are.

## 4. Move, then update DATA

Use `git mv` for tracked files and `mv -n` for untracked ones (new root files are
usually untracked). Then add rows to `DATA` in `scripts/generate_readmes.py`:

```python
(["File.3mf"], "File", MW + "123456-slug", "notes"),   # image stem = file stem
(["Project/"], "main-file-stem", OWN, "OpenSCAD source included"),
```

Helpers: `MW` (MakerWorld), `PR` (Printables), `TV` (Thingiverse), `OWN`,
`PERPLEXING`, `MISSING`.

## 5. Generate and check

```bash
python3 scripts/generate_previews.py && python3 scripts/generate_readmes.py
```

`generate_readmes.py` must print `no problems`. Otherwise fix the listed unlisted
files, missing files or images, or loose root files. If an STL preview fails,
OpenSCAD may need `xvfb-run`; the script already retries that way. Look at one or
two new previews to check they render properly.

## 6. Report and commit

Give the user a table: file → folder → source (found / verify / missing). List
anything left in the root and why, and any duplicates removed. Then ask before
committing, unless they already said to commit. Commit with a short summary of
what was added, ending with the Co-Authored-By line. Don't push unless asked.
