"""Index, search and retrieve Autodesk Fusion Gallery assembly references."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "catalog" / "Assembly_Catalog.md"
ARCHIVE = re.compile(r"a1\.0\.0_(0[0-9]|10)\.7z")
ASSEMBLY = re.compile(r"[0-9]+_[0-9a-f]{8}")
MEMBERS = dict(preview="assembly.png", step="assembly.step",
               metadata="assembly.json")
BASE_URL = "https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0"


def batch_number(archive):
    match = ARCHIVE.fullmatch(archive.name)
    if not match:
        raise ValueError(f"Expected a numbered Autodesk archive, got {archive.name}")
    return match[1]


def listing(archive):
    return set(subprocess.check_output(
        ["bsdtar", "-tf", str(archive.resolve())], text=True
    ).splitlines())


def unpack(archive, destination, members):
    subprocess.run(
        ["bsdtar", "-xkf", str(archive.resolve()), "-C", str(destination),
         "--", *members], check=True
    )


def extract(args):
    batch = batch_number(args.archive)
    if not ASSEMBLY.fullmatch(args.assembly_id):
        raise ValueError("Use the exact assembly ID shown in the catalog.")
    paths = [f"{args.assembly_id}/{MEMBERS[kind]}" for kind in args.files]
    missing = set(paths) - listing(args.archive)
    if missing:
        raise ValueError(f"Missing from batch {batch}: {', '.join(sorted(missing))}")
    destination = args.output / f"batch-{batch}" / args.assembly_id
    if any((destination / Path(path).name).exists() for path in paths):
        raise ValueError(f"Requested file already exists in {destination}. Choose another output.")
    with tempfile.TemporaryDirectory() as temp:
        unpack(args.archive, temp, paths)
        destination.mkdir(parents=True, exist_ok=True)
        for path in paths:
            source = Path(temp) / path
            with source.open("rb") as reader, (destination / source.name).open("xb") as writer:
                shutil.copyfileobj(reader, writer)
    print(destination)


def safe_cell(value):
    return re.sub(r"[\x00-\x1f|<>`]", " ", str(value))


def index(args):
    archives = sorted(p for p in args.directory.glob("*.7z") if ARCHIVE.fullmatch(p.name))
    if not archives:
        raise ValueError("No numbered Autodesk Assembly archives in that folder.")
    lines = ["# Local STEP Assembly Catalog", "",
             "Generated from local archive metadata. Inspect previews to confirm product matches. "
             "Autodesk limits dataset use to non-commercial research.", "",
             "| Batch | Assembly ID | Source title | Tags | Component and body names |",
             "|---|---|---|---|---|"]
    for archive in archives:
        batch = batch_number(archive)
        members = sorted(path for path in listing(archive)
                         if path.endswith("/assembly.json")
                         and ASSEMBLY.fullmatch(path.split("/")[0])
                         and path.count("/") == 1)
        if not members:
            raise ValueError(f"No assembly metadata found in {archive.name}.")
        with tempfile.TemporaryDirectory() as temp:
            unpack(archive, temp, members)
            for member in members:
                model = json.loads((Path(temp) / member).read_text(encoding="utf-8"))
                props = model["properties"]
                names = sorted({item["name"] for group in ("components", "bodies")
                                for item in model.get(group, {}).values() if item.get("name")})
                fields = (batch, member.split("/")[0], props.get("name") or "Untitled",
                          ", ".join(props.get("categories") or []), ", ".join(names))
                lines.append("| " + " | ".join(map(safe_cell, fields)) + " |")
        print(f"Batch {batch}: indexed {len(members)} assemblies")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(args.output)


def search(args):
    terms = [term.casefold() for term in args.terms]
    batch = None
    seen = set()
    for line in args.catalog.read_text(encoding="utf-8").splitlines():
        heading = re.fullmatch(r"## Batch (\d\d)", line)
        if heading:
            batch = heading[1]
        if not line.startswith("|") or not all(term in line.casefold() for term in terms):
            continue
        columns = [value.strip().strip("`") for value in line.split("|")[1:-1]]
        if re.fullmatch(r"\d\d", columns[0]):
            row_batch = columns[0]
        else:
            row_batch = batch
        ids = re.findall(r"(?<!\w)\d+_[0-9a-f]{8}(?!\w)", line)
        if row_batch is None:
            continue
        new_ids = [id for id in dict.fromkeys(ids) if (row_batch, id) not in seen]
        if not new_ids:
            continue
        seen.update((row_batch, id) for id in new_ids)
        print(f"Batch {row_batch} · {', '.join(new_ids)}\n  {line}")
    print(f"{len(seen)} matching assemblies")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    finder = sub.add_parser("search")
    finder.add_argument("terms", nargs="+")
    finder.add_argument("--catalog", type=Path, default=STARTER)
    finder.set_defaults(handler=search)
    builder = sub.add_parser("index")
    builder.add_argument("directory", type=Path)
    builder.add_argument("--output", type=Path, required=True)
    builder.set_defaults(handler=index)
    retrieve = sub.add_parser("extract")
    retrieve.add_argument("archive", type=Path)
    retrieve.add_argument("assembly_id")
    retrieve.add_argument("--output", type=Path, required=True)
    retrieve.add_argument("--files", nargs="+", choices=MEMBERS, default=["preview", "step"])
    retrieve.set_defaults(handler=extract)
    args = parser.parse_args()
    try:
        args.handler(args)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
