#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Submission package self-checker.

Scans a directory for required submission files and metadata.
Outputs:
  - submission_report.md   (human-readable)
  - submission_report.json (machine-readable)
  - Exit 0 if ready_to_submit, else 1

Usage:
    python submission_check.py --package-dir <DIR>
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

REQUIRED_FILES = {
    "manuscript": [
        "manuscript.docx", "manuscript.tex",
        "main.docx", "main.tex",
    ],
    "cover_letter": [
        "cover_letter.docx", "cover_letter.txt", "cover_letter.md",
    ],
    "highlights": [
        "highlights.docx", "highlights.txt",
    ],
    "figures_dir": [
        "figures", "figs", "images",
    ],
    "supplementary": [
        "supplementary.docx", "supplementary.pdf",
        "supplement.docx", "supp.docx", "supplementary.pdf",
    ],
    "graphical_abstract": [
        "graphical_abstract.png", "graphical_abstract.jpg",
        "graphical_abstract.jpeg", "graphical_abstract.tiff",
        "graphical_abstract.pdf",
    ],
}

METADATA_KEYWORDS = {
    "orcid":   re.compile(r"orcid.{0,8}\d{4}-?\d{4}-?\d{4}-?\d{3}[0-9Xx]", re.IGNORECASE),
    "coi":     re.compile(r"(conflict.{0,5}of.{0,5}interest|coi|declaration.{0,5}of.{0,5}interest)", re.IGNORECASE),
    "funding": re.compile(r"(fund(ed|ing).{0,30}by|grant.{0,30}number|financial.{0,30}support)", re.IGNORECASE),
    "credit":  re.compile(r"(c?r?e?d?i?t|contributorship).{0,5}roles?", re.IGNORECASE),
    "license": re.compile(r"(creative.{0,5}commons|cc.{0,5}by|license.{0,5}agreement|copyright.{0,5}transfer)", re.IGNORECASE),
    "ethics":  re.compile(r"(ethical.{0,5}approval|institutional.{0,5}review|IRB|ethics.{0,5}committee)", re.IGNORECASE),
}


def find_file(root, candidates):
    for name in candidates:
        p = root / name
        if p.exists():
            return p
    return None


def list_figures(figures_dir):
    if not figures_dir or not figures_dir.exists() or not figures_dir.is_dir():
        return []
    exts = {".png", ".jpg", ".jpeg", ".tiff", ".tif", ".eps", ".pdf", ".svg"}
    return sorted([p for p in figures_dir.iterdir() if p.is_file() and p.suffix.lower() in exts])


def extract_text(path):
    if not path or not path.exists():
        return ""
    try:
        if path.suffix.lower() == ".docx":
            from docx import Document
            doc = Document(str(path))
            return "\n".join(para.text for para in doc.paragraphs)
        elif path.suffix.lower() in {".txt", ".md", ".tex"}:
            return path.read_text(encoding="utf-8", errors="replace")
    except Exception as e:
        return f"[extract error: {e}]"
    return ""


def check_metadata(text):
    return {key: bool(pat.search(text)) for key, pat in METADATA_KEYWORDS.items()}


def check_package(pkg_dir):
    pkg_dir = Path(pkg_dir).resolve()
    files_found = {}
    for key, cands in REQUIRED_FILES.items():
        p = find_file(pkg_dir, cands)
        files_found[key] = str(p.relative_to(pkg_dir)) if p else None

    figures_dir = next((pkg_dir / d for d in REQUIRED_FILES["figures_dir"]
                        if (pkg_dir / d).exists() and (pkg_dir / d).is_dir()), None)
    figures = list_figures(figures_dir)

    cl_text = extract_text(pkg_dir / files_found["cover_letter"]) if files_found["cover_letter"] else ""
    ms_text = extract_text(pkg_dir / files_found["manuscript"]) if files_found["manuscript"] else ""
    combined = cl_text + "\n" + ms_text
    meta = check_metadata(combined)

    required_keys = list(REQUIRED_FILES.keys())
    present_count = sum(1 for k in required_keys if files_found.get(k))
    total = len(required_keys)
    meta_count = sum(1 for v in meta.values() if v)
    meta_total = len(METADATA_KEYWORDS)

    core_meta_ok = meta["orcid"] and meta["coi"] and meta["license"]
    ready = (present_count == total) and core_meta_ok

    return {
        # Use a relative path so the report is portable / not tied to the local user.
        "package_dir": ".",
        "package_dir_abs": str(pkg_dir),
        "checked_at": datetime.now().isoformat(timespec="seconds"),
        "files": files_found,
        "figures": {
            "directory": str(figures_dir.relative_to(pkg_dir)) if figures_dir else None,
            "count": len(figures),
            "names": [p.name for p in figures],
        },
        "metadata": meta,
        "scores": {
            "files": f"{present_count}/{total}",
            "metadata": f"{meta_count}/{meta_total}",
            "ready_to_submit": ready,
        },
    }


def write_markdown(result, out_path):
    r = result
    lines = []
    lines.append("# Submission Package Self-Check Report")
    lines.append("")
    lines.append(f"- **Package directory**: `{r['package_dir']}`")
    lines.append(f"- **Checked at**: {r['checked_at']}")
    lines.append(f"- **Files score**: {r['scores']['files']}")
    lines.append(f"- **Metadata score**: {r['scores']['metadata']}")
    lines.append(f"- **Ready to submit**: {'YES' if r['scores']['ready_to_submit'] else 'NO'}")
    lines.append("")
    lines.append("## Required files")
    lines.append("")
    lines.append("| File type | Found |")
    lines.append("|---|---|")
    for key, name in r["files"].items():
        lines.append(f"| {key} | {('`' + name + '`') if name else 'MISSING'} |")
    lines.append("")
    lines.append("## Figures")
    lines.append("")
    if r["figures"]["directory"]:
        lines.append(f"- Directory: `{r['figures']['directory']}`")
        lines.append(f"- Count: {r['figures']['count']}")
        for n in r["figures"]["names"]:
            lines.append(f"  - {n}")
    else:
        lines.append("- MISSING (need a `figures/` (or `figs/`, `images/`) directory)")
    lines.append("")
    lines.append("## Metadata keywords")
    lines.append("")
    lines.append("| Key | Found |")
    lines.append("|---|---|")
    for k, v in r["metadata"].items():
        lines.append(f"| {k} | {'YES' if v else 'NO'} |")
    lines.append("")
    lines.append("## Action items")
    lines.append("")
    for key, name in r["files"].items():
        if not name:
            lines.append(f"- [ ] Add {key} (expected: {', '.join(REQUIRED_FILES[key][:2])}, ...)")
    for k, v in r["metadata"].items():
        if not v:
            lines.append(f"- [ ] Add {k} mention to cover letter or manuscript")
    if not r["figures"]["count"]:
        lines.append("- [ ] Add at least one figure to the figures directory")
    lines.append("")
    Path(out_path).write_text("\n".join(lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Submission package self-checker")
    ap.add_argument("--package-dir", required=True, help="Directory containing the submission package")
    ap.add_argument("--out-prefix", default="submission_report", help="Output file prefix (md + json)")
    args = ap.parse_args()

    result = check_package(args.package_dir)
    pkg_dir = Path(args.package_dir).resolve()

    md_path = pkg_dir / (args.out_prefix + ".md")
    json_path = pkg_dir / (args.out_prefix + ".json")

    write_markdown(result, md_path)
    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")

    print("Submission package self-check complete.")
    print(f"  Package: {result['package_dir_abs']}")
    print(f"  Files:    {result['scores']['files']}")
    print(f"  Metadata: {result['scores']['metadata']}")
    print(f"  Ready:    {result['scores']['ready_to_submit']}")
    print(f"  Report:   {md_path}")
    print(f"  JSON:     {json_path}")

    sys.exit(0 if result["scores"]["ready_to_submit"] else 1)


if __name__ == "__main__":
    main()