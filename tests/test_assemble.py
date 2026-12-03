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
    assert res["collections_count"] == 7
    assert res["synced_container_summaries"] == 7
    assert res["synced_apparatus"] == 36
    assert res["synced_svgs"] == 42
    assert res["expected_files_count"] == 164
    assert res["ok"] is True


def test_resources_source_layers_complete() -> None:
    """Verify canonical source-first folders under resources/sequel_to_euclid/."""
    smap = json.loads((RES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    units = [str(u["unit"]) for u in smap["units"]]
    collections = smap["collections"]

    assert len(units) == 24
    assert len(collections) == 7

    # All 7 container summaries + 24 unit summaries live under resources/sequel_to_euclid/summaries/
    summaries_dir = RES_DIR / "summaries"
    assert len(list(summaries_dir.rglob("*.rst"))) == 31
    for col in collections:
        rel = str(col.get("path") or "").strip().strip("/")
        expected_sum = summaries_dir / ("index.rst" if not rel else f"{rel}.rst")
        assert expected_sum.is_file(), f"Missing container summary source: {expected_sum}"

    # All 24 unit notes live under resources/sequel_to_euclid/notes/ without generated provenance tables
    notes_dir = RES_DIR / "notes"
    assert len(list(notes_dir.rglob("*.rst"))) == 24
    for unit in units:
        assert (summaries_dir / f"{unit}.rst").is_file(), f"Missing unit summary source: {unit}"
        note_src = notes_dir / f"{unit}.rst"
        assert note_src.is_file(), f"Missing unit notes source: {unit}"
        note_txt = note_src.read_text(encoding="utf-8")
        assert "Folio Audit Trail & Scholarly Provenance" not in note_txt, (
            f"Generated provenance table leaked into source file {note_src}"
        )

    # All 36 book-embedded scholarly apparatus pages live under resources/sequel_to_euclid/apparatus/
    apparatus_dir = RES_DIR / "apparatus"
    assert (apparatus_dir / "concordance.rst").is_file()
    assert (apparatus_dir / "glossary.rst").is_file()
    assert (apparatus_dir / "people" / "index.rst").is_file()
    assert len(list(apparatus_dir.rglob("*.rst"))) == 36


def test_full_source_first_rebuild_idempotence(tmp_path: Path) -> None:
    """Rebuilding into an empty directory from resources/ reproduces 100% of docsrc/ byte-for-byte."""
    out_dir = tmp_path / EDITION_SLUG
    built = assemble_edition(REPO_ROOT, check=False, output_dir=out_dir)
    assert built["ok"] is True, built["diffs"]
    assert built["diffs"] == []
    assert built["expected_files_count"] == 164

    rebuilt_files = {p.relative_to(out_dir).as_posix() for p in out_dir.rglob("*") if p.is_file()}
    docsrc_files = {p.relative_to(BOOK_DIR).as_posix() for p in BOOK_DIR.rglob("*") if p.is_file()}
    assert rebuilt_files == docsrc_files
    assert len(rebuilt_files) == 164

    for rel in sorted(docsrc_files):
        assert (out_dir / rel).read_bytes() == (BOOK_DIR / rel).read_bytes(), f"Byte drift on {rel}"

    # Verify strict check-mode idempotence on the clean rebuild
    checked = assemble_edition(REPO_ROOT, check=True, output_dir=out_dir)
    assert checked["ok"] is True, checked["diffs"]
    assert checked["diffs"] == []

    # Verify notes_only check mode also passes cleanly
    notes_chk = assemble_edition(REPO_ROOT, check=True, notes_only=True, output_dir=out_dir)
    assert notes_chk["ok"] is True, notes_chk["diffs"]
    assert notes_chk["diffs"] == []

    # Verify untracked stray files in the compiled tree are caught by --check
    stray = out_dir / "stray_untracked.rst"
    stray.write_text("stray\n", encoding="utf-8")
    drift = assemble_edition(REPO_ROOT, check=True, output_dir=out_dir)
    assert drift["ok"] is False
    assert "untracked_docsrc:stray_untracked.rst" in drift["diffs"]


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
