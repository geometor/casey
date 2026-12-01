"""Tests for the deterministic Casey folio-to-codex assembler and archival invariants."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from geometor.casey.assemble import EDITION_SLUG, assemble_edition

REPO_ROOT = Path(__file__).resolve().parents[1]
RES_DIR = REPO_ROOT / "resources" / EDITION_SLUG
FOLIOS_DIR = RES_DIR / "folios"
DOCSRC = REPO_ROOT / "docsrc"
BOOK_DIR = DOCSRC / EDITION_SLUG


def test_structure_map_covers_all_276_casey_scans() -> None:
    """Every 1888 Casey scan must be canonically mapped in structure_map.json with zero duplicates."""
    smap = json.loads((RES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios = smap["folios"]
    disk_scans = {p.stem for p in FOLIOS_DIR.glob("[0-9][0-9][0-9][0-9].png")}
    assert len(disk_scans) == 276
    assert set(folios.keys()) == disk_scans
    # Zero duplicate scans directly in resources/sequel_to_euclid/
    assert list(RES_DIR.glob("[0-9][0-9][0-9][0-9].png")) == []


def test_assembler_check_mode_is_clean() -> None:
    """Deterministic assembler --check mode must report ok=True with zero diffs."""
    res = assemble_edition(REPO_ROOT, check=True)
    assert res["audit"]["ok"] is True, res["audit"]
    assert res["diffs"] == [], res["diffs"][:10]
    assert res["ok"] is True


def test_zero_inline_folio_directives_in_docsrc() -> None:
    """Source folio provenance must live exclusively in frontmatter :folios:, never inline."""
    offenders = [
        rst.relative_to(DOCSRC).as_posix()
        for rst in sorted(DOCSRC.rglob("*.rst"))
        if re.search(r"^\.\.\s+folio::", rst.read_text(encoding="utf-8"), re.MULTILINE)
    ]
    assert offenders == [], offenders[:10]


def test_all_casey_svgs_are_valid_non_sketch_vectors() -> None:
    """All 42 content SVGs must parse cleanly and contain zero Hough-line sketch dumps."""
    svgs = sorted(BOOK_DIR.rglob("*.g*.svg"))
    assert len(svgs) == 42
    for svg in svgs:
        root = ET.fromstring(svg.read_text(encoding="utf-8"))
        geom_lines = 0
        circles = 0
        polys = 0
        for el in root.iter():
            tag = el.tag.split("}")[-1]
            if tag == "circle":
                circles += 1
            elif tag == "polygon":
                polys += 1
            elif tag == "path" and "geom-line" in (el.attrib.get("class") or ""):
                geom_lines += 1
        assert not (geom_lines >= 60 and circles == 0 and polys == 0), svg.name
