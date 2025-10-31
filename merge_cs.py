#!/usr/bin/env python3
import argparse
import os
from pathlib import Path
from datetime import datetime

DEFAULT_EXCLUDES = [
    "Library", "Logs", "Temp", "Obj", ".git", ".vs", "Build", "Bin",
    "UserSettings"
]

PREFERRED_ENCODINGS = ["utf-8", "utf-8-sig", "cp1254", "latin-1"]

def parse_args():
    p = argparse.ArgumentParser(
        description="Merge all .cs files from a directory and its subdirectories into a single .txt file."
    )
    p.add_argument("--root", default=None,
                   help="Root directory to scan (default: script's directory)")
    p.add_argument("--out", help="Output .txt file (default: merged_cs.txt in script's directory)")
    p.add_argument("--exclude-dirs", default=",".join(DEFAULT_EXCLUDES),
                   help="Comma-separated directory names to exclude (default: typical Unity folders)")
    p.add_argument("--newline", choices=["lf", "crlf"], default="lf",
                   help="Output line ending format (default: lf)")
    p.add_argument("--sort", choices=["path", "name", "mtime"], default="path",
                   help="Sort files by criterion (default: path)")
    p.add_argument("--max-file-size", type=int, default=None,
                   help="Maximum file size in bytes; larger files will be skipped (optional)")
    p.add_argument("--follow-symlinks", action="store_true",
                   help="Follow symbolic links (default: false)")
    p.add_argument("--dry-run", action="store_true",
                   help="Report which files would be processed without writing")
    return p.parse_args()

def should_exclude_dir(dir_name: str, excludes: set) -> bool:
    return dir_name in excludes

def gather_cs_files(root: Path, excludes: set, follow_symlinks: bool) -> list[Path]:
    files = []
    for current_root, dirnames, filenames in os.walk(root, followlinks=follow_symlinks):
        dirnames[:] = [d for d in dirnames if not should_exclude_dir(d, excludes)]
        for fn in filenames:
            if fn.lower().endswith(".cs"):
                files.append(Path(current_root) / fn)
    return files

def sort_files(files: list[Path], mode: str) -> list[Path]:
    if mode == "name":
        return sorted(files, key=lambda p: p.name.lower())
    elif mode == "mtime":
        return sorted(files, key=lambda p: p.stat().st_mtime)
    return sorted(files, key=lambda p: str(p).lower())

def read_text_safely(path: Path, max_size: int | None) -> str | None:
    try:
        if max_size is not None and path.stat().st_size > max_size:
            return None
    except OSError:
        return None

    for enc in PREFERRED_ENCODINGS:
        try:
            with open(path, "r", encoding=enc, errors=None) as f:
                return f.read()
        except Exception:
            continue
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception:
        return None

def normalize_newlines(text: str, mode: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if mode == "crlf":
        return text.replace("\n", "\r\n")
    return text

def main():
    args = parse_args()
    # Default root: script's directory
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent
    # Default output: merged_cs.txt in script's directory
    out_path = Path(args.out).resolve() if args.out else Path(__file__).resolve().parent / "merged_cs.txt"
    excludes = set([x.strip() for x in args.exclude_dirs.split(",") if x.strip()])

    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Root directory not found or not a directory: {root}")

    files = gather_cs_files(root, excludes, args.follow_symlinks)
    files = [p for p in files if p.resolve() != out_path]
    files = sort_files(files, args.sort)

    if args.dry_run:
        print("Dry-run: Files to be processed:")
        for p in files:
            try:
                size = p.stat().st_size
            except OSError:
                size = -1
            print(f"- {p} ({size} bytes)")
        print(f"Total: {len(files)} files")
        return

    out_path.parent.mkdir(parents=True, exist_ok=True)

    written_count = 0
    skipped_count = 0
    with open(out_path, "w", encoding="utf-8", newline="") as out_f:
        for p in files:
            content = read_text_safely(p, args.max_file_size)
            if content is None:
                skipped_count += 1
                continue
            content = normalize_newlines(content, args.newline)
            header = f"===== {p.name} =====" + ("\r\n" if args.newline == "crlf" else "\n")
            try:
                out_f.write(header)
                out_f.write(content)
                out_f.write("\r\n" if args.newline == "crlf" else "\n")
                written_count += 1
            except Exception:
                skipped_count += 1
                continue

    try:
        size_bytes = out_path.stat().st_size
    except OSError:
        size_bytes = -1
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] Completed.")
    print(f"- Files written: {written_count}")
    print(f"- Files skipped: {skipped_count}")
    print(f"- Output: {out_path} ({size_bytes} bytes)")

if __name__ == "__main__":
    main()
