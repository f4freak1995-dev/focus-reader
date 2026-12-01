"""Stage the bilingual website and the verified, prebuilt web reader for GitHub Pages."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ("index.html", "copyright.html", "third-party.html", "privacy.html")
SITE_FILES = (*PAGES, *("en/" + page for page in PAGES), "icon.svg", "wordmark.svg",
              "styles.css", "site.js", "language.js", "release-manifest.json", ".nojekyll",
              "README.md", "LICENSE.txt", "THIRD_PARTY_NOTICES.md", "DEPENDENCY_LICENSES.txt")


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verified_reader():
    files = json.loads((ROOT / "reader-manifest.json").read_text("utf-8"))
    reader = ROOT / "read"
    if reader.is_symlink() or reader.resolve() != reader or not reader.is_dir():
        raise ValueError("Expected a physical read/ directory")
    for name in ("index.html", "sw.js", "corpus/ready.json", "third-party.html"):
        if name not in files:
            raise ValueError(f"Missing required reader file: {name}")
    found = set()
    for source in reader.rglob("*"):
        if source.resolve() != source or source.is_symlink():
            raise ValueError(f"Linked content in reader: {source}")
        if source.is_dir():
            continue
        path = source.relative_to(reader).as_posix()
        if not source.is_file() or path not in files or digest(source) != files[path]:
            raise ValueError(f"Unexpected reader file or hash: {path}")
        found.add(path)
    if found != set(files):
        raise ValueError(f"Missing reader resources: {sorted(set(files) - found)}")
    return reader, sorted(found)


def stage(output, paused):
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("Use a new or empty staging directory")
    subprocess.run([sys.executable, str(ROOT / "scripts/build-english.py")], check=True)
    reader, files = verified_reader()
    approved = list(SITE_FILES)
    for name in ("site.js", "language.js", "styles.css"):
        stem, suffix = name.split(".")
        data = (ROOT / name).read_text("utf-8").encode("utf-8")
        approved.append(f"assets/{stem}.{hashlib.sha256(data).hexdigest()[:12]}.{suffix}")
    for name in approved:
        source = ROOT / name
        if source.resolve() != source or not source.is_file():
            raise ValueError(f"Missing or linked website file: {name}")
        dest = output / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, dest)
    target = output / "read"
    target.mkdir()
    if paused:
        for name in ("index.html", "sw.js"):
            shutil.copyfile(ROOT / "scripts/paused-reader" / name, target / name)
    else:
        for name in files:
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(reader / name, dest)
    print(f"Staged {len(approved)} website files and {2 if paused else len(files)} reader files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("--pause-reader", action="store_true")
    args = parser.parse_args()
    stage(args.output.resolve(), args.pause_reader)
