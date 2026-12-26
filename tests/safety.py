#!/usr/bin/env python3
"""Checks that the keyboard stays plain data and that no file hides text.

* The source must not load outside code or files.
* The package may hold only the keyboard, its on-screen layout and its documents.
* No text file may hold invisible direction controls, which can disguise code in review.
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {".kmx", ".kvk", ".htm", ".md", ".json", ".inf"}
HIDDEN = re.compile("[\u202a-\u202e\u2066-\u2069]")
BINARY = {".pdf", ".png"}
problems = []

source = (ROOT / "source" / "marathi_remington2.kmn").read_text(encoding="utf-8-sig")
code = "\n".join(line for line in source.splitlines() if not re.match(r"c(\s|$)", line))
for pattern, reason in {
    r"\bcall\s*\(": "calls an outside library",
    r"\.dll\b": "names a DLL",
    r"&(INCLUDECODES|KMW_\w+|ETHNOLOGUECODE)": "uses a store this keyboard does not need",
}.items():
    if re.search(pattern, code, re.I):
        problems.append("marathi_remington2.kmn " + reason)

package = ROOT / "build" / "marathi_remington2.kmp"
if package.exists():
    for name in zipfile.ZipFile(package).namelist():
        if Path(name).suffix.lower() not in ALLOWED or "/" in name or "\\" in name:
            problems.append("unexpected file in the package: " + name)
    for page in ("welcome.htm", "readme.htm"):
        text = zipfile.ZipFile(package).read(page).decode("utf-8")
        if re.search(r"<script|<iframe|\son\w+\s*=|(src|href)\s*=\s*[\"']?https?:", text, re.I):
            problems.append(page + " has a script or loads something from the web")
else:
    problems.append("no package in build/, so it could not be checked")

tracked = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
for name in filter(None, tracked.split("\0")):
    path = ROOT / name
    if path.suffix not in BINARY and path.is_file() and HIDDEN.search(path.read_text(encoding="utf-8")):
        problems.append("hidden direction control in " + name)

print("\n".join("FAIL " + p for p in problems) or "safety checks passed")
sys.exit(1 if problems else 0)
