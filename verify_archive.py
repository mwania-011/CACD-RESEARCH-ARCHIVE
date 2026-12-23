#!/usr/bin/env python3
"""Verify the original private evidence ZIP, without extracting or running it."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    expected = json.loads(Path(__file__).with_name("EXPECTED_MEMBERS.json").read_text())
    with ZipFile(args.archive) as z:
        members = Counter(z.namelist())
        if members != Counter(expected.keys()):
            raise SystemExit("FAIL: unexpected, missing, or duplicate archive members")
        for name, record in expected.items():
            info = z.getinfo(name)
            if info.file_size != record["bytes"]:
                raise SystemExit("FAIL: size mismatch: " + name)
            h = hashlib.sha256()
            with z.open(info) as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b""):
                    h.update(chunk)
            if h.hexdigest() != record["sha256"]:
                raise SystemExit("FAIL: SHA-256 mismatch: " + name)
            print("PASS", name)
    print("PASS: all seven members match the preserved size and SHA-256 receipt.")
    print("No extraction, annotation disclosure, or model inference performed.")

if __name__ == "__main__":
    main()
