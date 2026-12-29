#!/usr/bin/env python3
"""
TokenTrim - Context packer & token reducer for AI coding agents.
Deduplicates repeated log lines, strips ANSI codes, ignores junk folders,
estimates token savings, and outputs a clean Markdown bundle.
Zero external dependencies (Python 3.8+).
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
TS_RE = re.compile(
    r"^\s*(\[?\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?\]?|\[\d{2}:\d{2}:\d{2}\])\s*"
)
IGNORE_DIRS = {
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    ".next",
    ".cache",
    "target",
    ".pytest_cache",
}


def estimate_tokens(text: str) -> int:
    """Fast heuristic token estimate (~4 characters per token)."""
    if not text:
        return 0
    return max(1, (len(text) + 3) // 4)


def trim_text(
    text: str,
    *,
    strip_ansi: bool = True,
    strip_timestamps: bool = False,
    dedupe_lines: bool = True,
    collapse_blanks: bool = True,
    max_lines: Optional[int] = None,
) -> Tuple[str, Dict[str, int]]:
    """Clean and compress text/logs, returning (cleaned_text, stats)."""
    orig_chars = len(text)
    orig_tokens = estimate_tokens(text)
    raw_lines = text.splitlines()
    orig_lines = len(raw_lines)

    out_lines: List[str] = []
    prev_norm: Optional[str] = None
    repeat_count = 0
    blank_run = 0

    def flush_repeat() -> None:
        nonlocal repeat_count
        if repeat_count > 0:
            out_lines.append(f"  ... ({repeat_count} repeated line(s) omitted)")
            repeat_count = 0

    for line in raw_lines:
        cur = line.rstrip()
        if strip_ansi:
            cur = ANSI_RE.sub("", cur)
        if strip_timestamps:
            cur = TS_RE.sub("", cur)

        if cur.strip() == "":
            if collapse_blanks:
                blank_run += 1
                if blank_run > 1:
                    continue
            flush_repeat()
            prev_norm = None
            out_lines.append("")
            continue

        blank_run = 0
        if dedupe_lines and cur == prev_norm:
            repeat_count += 1
            continue

        flush_repeat()
        prev_norm = cur
        out_lines.append(cur)

    flush_repeat()

    if max_lines is not None and len(out_lines) > max_lines:
        omitted = len(out_lines) - max_lines
        out_lines = out_lines[:max_lines] + [f"... ({omitted} line(s) truncated by --max-lines)"]

    cleaned = "\n".join(out_lines)
    new_chars = len(cleaned)
    new_tokens = estimate_tokens(cleaned)
    saved_tokens = max(0, orig_tokens - new_tokens)
    saved_pct = int(round((saved_tokens / orig_tokens) * 100)) if orig_tokens > 0 else 0

    stats = {
        "orig_lines": orig_lines,
        "new_lines": len(out_lines),
        "orig_chars": orig_chars,
        "new_chars": new_chars,
        "orig_tokens": orig_tokens,
        "new_tokens": new_tokens,
        "saved_tokens": saved_tokens,
        "saved_pct": saved_pct,
    }
    return cleaned, stats


def iter_files(root: Path, extensions: Optional[List[str]] = None) -> Iterable[Path]:
    ext_set = {e.lower().lstrip(".") for e in extensions} if extensions else None
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORE_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            if ext_set is not None and fpath.suffix.lower().lstrip(".") not in ext_set:
                continue
            yield fpath


def pack_directory(
    root: Path,
    *,
    extensions: Optional[List[str]] = None,
    max_file_kb: int = 128,
    dedupe_lines: bool = True,
) -> Tuple[str, Dict[str, int]]:
    sections: List[str] = []
    total_orig = 0
    total_new = 0
    file_count = 0
    max_bytes = max_file_kb * 1024

    for fpath in iter_files(root, extensions):
        try:
            if fpath.stat().st_size > max_bytes:
                continue
            content = fpath.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        cleaned, st = trim_text(content, dedupe_lines=dedupe_lines, collapse_blanks=True)
        rel = fpath.relative_to(root).as_posix()
        lang = fpath.suffix.lstrip(".")
        sections.append(f"### `{rel}`\n```{lang}\n{cleaned}\n```")
        total_orig += st["orig_tokens"]
        total_new += st["new_tokens"]
        file_count += 1

    bundle = "\n\n".join(sections)
    saved = max(0, total_orig - total_new)
    pct = int(round((saved / total_orig) * 100)) if total_orig > 0 else 0
    return bundle, {
        "files": file_count,
        "orig_tokens": total_orig,
        "new_tokens": total_new,
        "saved_tokens": saved,
        "saved_pct": pct,
    }


def print_summary(stats: Dict[str, int], stream=sys.stderr) -> None:
    if "files" in stats:
        print(
            f"[TokenTrim] Packed {stats['files']} file(s) | "
            f"~{stats['orig_tokens']} -> ~{stats['new_tokens']} tokens "
            f"(saved ~{stats['saved_tokens']} tokens, {stats['saved_pct']}%)",
            file=stream,
        )
    else:
        print(
            f"[TokenTrim] Lines: {stats['orig_lines']} -> {stats['new_lines']} | "
            f"Tokens: ~{stats['orig_tokens']} -> ~{stats['new_tokens']} "
            f"(saved ~{stats['saved_tokens']} tokens, {stats['saved_pct']}%)",
            file=stream,
        )


def interactive_menu() -> int:
    while True:
        print("\n" + "=" * 62)
        print("     TokenTrim - Context Packer & Token Reducer")
        print("=" * 62)
        print("  [1] Trim a log or text file")
        print("  [2] Pack a project folder into a clean Markdown context")
        print("  [0] Exit")
        print("-" * 62)
        try:
            choice = input("Select (0-2): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            return 0

        if choice == "1":
            src = Path(input("Input file path: ").strip().strip('"'))
            if not src.is_file():
                print(f"[ERROR] File not found: {src}")
                continue
            out_raw = input("Output file path (blank = print preview): ").strip().strip('"')
            text = src.read_text(encoding="utf-8", errors="ignore")
            cleaned, st = trim_text(text, strip_ansi=True, strip_timestamps=True, dedupe_lines=True)
            print_summary(st, stream=sys.stdout)
            if out_raw:
                Path(out_raw).write_text(cleaned, encoding="utf-8")
                print(f"[OK] Saved to: {out_raw}")
            else:
                print("\n--- PREVIEW (first 30 lines) ---")
                print("\n".join(cleaned.splitlines()[:30]))
        elif choice == "2":
            folder = Path(input("Folder path (blank = current dir): ").strip().strip('"') or ".")
            if not folder.is_dir():
                print(f"[ERROR] Folder not found: {folder}")
                continue
            ext_raw = input("Extensions comma-separated (e.g. py,js,ts or blank for all): ").strip()
            exts = [e.strip() for e in ext_raw.split(",") if e.strip()] if ext_raw else None
            out_file = input("Output markdown file (blank = context_bundle.md): ").strip().strip('"') or "context_bundle.md"
            bundle, st = pack_directory(folder, extensions=exts)
            Path(out_file).write_text(bundle, encoding="utf-8")
            print_summary(st, stream=sys.stdout)
            print(f"[OK] Saved bundle to: {out_file}")
        elif choice == "0":
            print("Bye.")
            return 0
        else:
            print("[WARN] Invalid selection.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tokentrim",
        description="Compress logs and pack project context to save AI tokens.",
    )
    sub = parser.add_subparsers(dest="subcommand")

    p_trim = sub.add_parser("trim", help="Clean and deduplicate a text/log file (or stdin).")
    p_trim.add_argument("file", nargs="?", help="Input file (omit to read stdin).")
    p_trim.add_argument("-o", "--output", help="Write trimmed output to file.")
    p_trim.add_argument("--strip-timestamps", action="store_true", help="Strip leading timestamps.")
    p_trim.add_argument("--max-lines", type=int, help="Cap output lines.")

    p_pack = sub.add_parser("pack", help="Pack a folder into a Markdown context bundle.")
    p_pack.add_argument("folder", nargs="?", default=".", help="Folder to scan.")
    p_pack.add_argument("-e", "--ext", help="Comma-separated extensions (e.g. py,ts,md).")
    p_pack.add_argument("-o", "--output", help="Write bundle to file (default stdout).")
    p_pack.add_argument("--max-file-kb", type=int, default=128, help="Skip files larger than N KB.")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    if args.subcommand is None:
        return interactive_menu()

    if args.subcommand == "trim":
        if args.file:
            p = Path(args.file)
            if not p.is_file():
                print(f"[ERROR] File not found: {p}", file=sys.stderr)
                return 1
            raw = p.read_text(encoding="utf-8", errors="ignore")
        else:
            raw = sys.stdin.read()
        cleaned, st = trim_text(
            raw,
            strip_ansi=True,
            strip_timestamps=args.strip_timestamps,
            dedupe_lines=True,
            collapse_blanks=True,
            max_lines=args.max_lines,
        )
        if args.output:
            Path(args.output).write_text(cleaned, encoding="utf-8")
        else:
            print(cleaned)
        print_summary(st, stream=sys.stderr)
        return 0

    if args.subcommand == "pack":
        root = Path(args.folder)
        if not root.is_dir():
            print(f"[ERROR] Folder not found: {root}", file=sys.stderr)
            return 1
        exts = [e.strip() for e in args.ext.split(",") if e.strip()] if args.ext else None
        bundle, st = pack_directory(root, extensions=exts, max_file_kb=args.max_file_kb)
        if args.output:
            Path(args.output).write_text(bundle, encoding="utf-8")
        else:
            print(bundle)
        print_summary(st, stream=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
