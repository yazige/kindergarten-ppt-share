#!/usr/bin/env python3
"""Inspect a kindergarten story PPTX for slide text, notes, and media counts."""

from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}


def _numkey(name: str) -> int:
    match = re.search(r"(?:slide|notesSlide)(\d+)\.xml$", name)
    return int(match.group(1)) if match else 10**9


def _xml_text(zf: zipfile.ZipFile, name: str) -> list[str]:
    root = ET.fromstring(zf.read(name))
    return [
        node.text.strip()
        for node in root.findall(".//a:t", NS)
        if node.text and node.text.strip()
    ]


def _image_count(zf: zipfile.ZipFile, name: str) -> int:
    root = ET.fromstring(zf.read(name))
    return len(root.findall(".//a:blip", NS))


def inspect_pptx(path: Path) -> dict:
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        slides = sorted(
            [n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=_numkey,
        )
        media = [n for n in names if n.startswith("ppt/media/")]
        rows = []

        for slide_name in slides:
            idx = _numkey(slide_name)
            notes_name = f"ppt/notesSlides/notesSlide{idx}.xml"
            slide_text = _xml_text(zf, slide_name)
            notes_text = _xml_text(zf, notes_name) if notes_name in names else []
            rows.append(
                {
                    "slide": idx,
                    "slide_text": slide_text,
                    "notes_text": notes_text,
                    "image_count": _image_count(zf, slide_name),
                    "has_notes": bool(notes_text),
                    "visible_text_items": len(slide_text),
                }
            )

    warnings = []
    for row in rows:
        if row["image_count"] == 0:
            warnings.append(f"Slide {row['slide']}: no image detected.")
        if not row["has_notes"] and row["slide"] not in (len(rows),):
            warnings.append(f"Slide {row['slide']}: no speaker notes detected.")
        if row["visible_text_items"] > 8:
            warnings.append(
                f"Slide {row['slide']}: many visible text fragments; consider moving script to notes."
            )

    return {
        "file": str(path),
        "slide_count": len(rows),
        "media_count": len(media),
        "slides": rows,
        "warnings": warnings,
    }


def write_markdown(report: dict, out: Path) -> None:
    lines = [
        f"# PPT Inspection: {Path(report['file']).name}",
        "",
        f"- Slides: {report['slide_count']}",
        f"- Media files: {report['media_count']}",
        "",
        "## Warnings",
        "",
    ]
    if report["warnings"]:
        lines.extend(f"- {item}" for item in report["warnings"])
    else:
        lines.append("- No basic structural warnings.")

    lines.extend(["", "## Slide Notes Draft", ""])
    for row in report["slides"]:
        title = " / ".join(row["slide_text"][:3]) if row["slide_text"] else "(no visible text)"
        notes = "".join(row["notes_text"]).strip() or "(no speaker notes)"
        lines.extend(
            [
                f"### Slide {row['slide']}: {title}",
                "",
                f"- Images detected: {row['image_count']}",
                "",
                notes,
                "",
            ]
        )

    out.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx", type=Path, help="Path to the PPTX file.")
    parser.add_argument("--json", type=Path, help="Optional JSON report path.")
    parser.add_argument("--markdown", type=Path, help="Optional Markdown report/handbook draft path.")
    args = parser.parse_args()

    report = inspect_pptx(args.pptx)
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.markdown:
        write_markdown(report, args.markdown)


if __name__ == "__main__":
    main()
