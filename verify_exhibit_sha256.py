#!/usr/bin/env python3
"""
Independent zero-dependency SHA-256 verifier for chat exhibit verification.txt manifests.
Supports standard `shasum -a 256` lines (`<64-hex>  <filename>`) as well as key-value lines
containing a filename and a 64-character SHA-256 hex digest.
"""

import argparse
import hashlib
import os
import re
import sys

HEX64_RE = re.compile(r"\b([a-fA-F0-9]{64})\b")


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def parse_manifest(manifest_path: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    with open(manifest_path, "r", encoding="utf-8") as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            m = HEX64_RE.search(line)
            if not m:
                continue
            digest = m.group(1).lower()
            remainder = (line[: m.start()] + " " + line[m.end() :]).strip(" :*-\t")
            if remainder:
                filename = remainder.split()[-1].strip("`\"'")
                entries.append((filename, digest))
    return entries


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify SHA-256 digests listed in verification.txt")
    parser.add_argument("manifest", help="Path to verification.txt")
    parser.add_argument("--base-dir", default="", help="Directory containing the referenced files")
    args = parser.parse_args()

    base_dir = args.base_dir or os.path.dirname(os.path.abspath(args.manifest))
    entries = parse_manifest(args.manifest)
    if not entries:
        print(f"[FAIL] No SHA-256 entries parsed from {args.manifest}", file=sys.stderr)
        return 2

    failures = 0
    for filename, expected in entries:
        target = os.path.join(base_dir, filename)
        if not os.path.isfile(target):
            print(f"[FAIL] Missing file: {filename} (looked in {target})")
            failures += 1
            continue
        actual = sha256_file(target)
        if actual == expected:
            print(f"[PASS] {filename}  {actual}")
        else:
            print(f"[FAIL] {filename}\n  expected: {expected}\n  actual:   {actual}")
            failures += 1

    if failures:
        print(f"\nVerification FAILED ({failures} mismatch/missing file(s)).", file=sys.stderr)
        return 1
    print(f"\nALL {len(entries)} SHA-256 CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
