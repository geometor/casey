"""Deterministic source-first folio-to-codex assembler for John Casey's *A Sequel to Euclid* (5th ed., 1888).

Deterministically compiles 100% of ``docsrc/sequel_to_euclid/`` from canonical
source layers under ``resources/sequel_to_euclid/``:

- ``structure_map.json``: Audits all 276 archival scans (270 content + 6 non-content
  leaves) and compiles all 7 ``.. collection::`` container ``index.rst`` pages
  (Book Title Page + Books I–IV, Book VI, and Supplementary Chapter).
- ``folios/``: Compiles all 24 section ``index.rst`` primary tracks directly from
  visually vetted ``<NNNN>.rst`` witnesses via ``assemble_unit_folios(...,
  emit_inline_folios=False)``—healing cross-page hyphenations and split paragraphs
  while recording ordered source folios in ``:folios:`` frontmatter—and syncs all
  42 calibrated 5-layer ``.euclid-graphic`` SVGs while pruning superseded routine
  diagram PNGs from ``docsrc/``.
- ``summaries/``: Compiles all 7 container ``summary.rst`` tracks and all 24 unit
  ``summary.rst`` tracks with authoritative ``:folios:`` and ``:tracks:`` metadata.
- ``notes/``: Compiles all 24 unit ``notes.rst`` commentary tracks from prose-only
  sources, injecting live ``:folios:`` metadata and GitHub PR ``Folio Audit Trail
  & Scholarly Provenance`` tables.
- ``apparatus/``: Syncs all 36 book-embedded scholarly apparatus pages
  (``concordance.rst``, ``glossary.rst``, ``people/*.rst``).
"""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
    )

EDITION_SLUG = "sequel_to_euclid"
GH_ORG = "geometor"
GH_REPO = "casey"
GH_BRANCH = "main"

_PROVENANCE_HEADING = "Folio Audit Trail & Scholarly Provenance"
_PICTURE_RE = re.compile(r"^(\.\.\s+picture::\s+)(\d{4}\.g\d+\.svg)\s*$", re.MULTILINE)

# Shared boundary folios where a new section starts mid-page: (unit, folio_id) -> (side, heading_regex)
_SHARED_BOUNDARY_SPLITS: dict[tuple[str, str], tuple[str, str]] = {
    ("book_01/section_01", "0043"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_01/section_02", "0043"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_02/section_01", "0053"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_02/section_02", "0053"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_06/section_01", "0108"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_06/section_02", "0108"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("book_06/section_05", "0152"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+vi\b"),
    ("book_06/section_06", "0152"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+vi\b"),
    ("book_06/section_07", "0174"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+viii\b"),
    ("book_06/section_08", "0174"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+viii\b"),
    ("supplementary_chapter/section_01", "0199"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("supplementary_chapter/section_02", "0199"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+ii\b"),
    ("supplementary_chapter/section_02", "0205"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+iii\b"),
    ("supplementary_chapter/section_03", "0205"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+iii\b"),
    ("supplementary_chapter/section_03", "0215"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+iv\b"),
    ("supplementary_chapter/section_04", "0215"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+iv\b"),
    ("supplementary_chapter/section_04", "0220"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+v\b"),
    ("supplementary_chapter/section_05", "0220"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+v\b"),
    ("supplementary_chapter/section_06", "0249"): ("before", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+vii\b"),
    ("supplementary_chapter/section_07", "0249"): ("from", r"(?i)^\s*(?:\.\.\s+rubric::\s*)?(?:\*\*)?section\s+vii\b"),
}

# Preserve every canonical Sphinx anchor, curated excerpt, iconic card image & metadata across all 24 sections
SECTION_SPECS: list[dict[str, Any]] = [
    {
        "unit": "book_01/section_01",
        "order": 1,
        "cid": "Book I, Section I",
        "title": "Book I, Section I: Additional Propositions",
        "excerpt": "Parallelogram diagonals, triangle midlines, concurrency of altitudes (orthocentre), medians (centroid), and perpendicular bisectors, centres of mean position, and deductions from Euclid I.47.",
        "card_image": "sequel_to_euclid/book_01/0035.g1.svg",
        "anchors": ["casey-book-01-sec-01", "casey-book-01-sec-01-en", "sequel-unit-1-en", "unit-1-orthocentre", "unit-1-mean-centres"],
    },
    {
        "unit": "book_01/section_02",
        "order": 2,
        "cid": "Book I, Section II",
        "title": "Book I, Section II: Exercises",
        "excerpt": "Forty-six graded Book I exercises covering angle-bisector concurrencies (incentre and excentres), Pappus's area generalization of Euclid I.47, Fagnano's orthic perimeter problem, and mean-centre projections.",
        "anchors": ["casey-book-01-sec-02", "casey-book-01-sec-02-en"],
    },
    {
        "unit": "book_02/section_01",
        "order": 1,
        "cid": "Book II, Section I",
        "title": "Book II, Section I: Additional Propositions",
        "excerpt": "Quadratic segment identities extending Euclid's Book II: isosceles base-segment theorem, Apollonius's median theorem, Euler's quadrilateral identity, Stewart's theorem, and Leibniz's mean-centre moment theorem.",
        "card_image": "sequel_to_euclid/book_02/0050.g1.svg",
        "anchors": ["casey-book-02-sec-01", "casey-book-02-sec-01-en", "unit-1-book-ii"],
    },
    {
        "unit": "book_02/section_02",
        "order": 2,
        "cid": "Book II, Section II",
        "title": "Book II, Section II: Exercises",
        "excerpt": "Seventeen Book II exercises exploring Law of Cosines specializations at 60° and 120°, golden-section identities from Euclid II.11, Vecten outer-square flank sums, and weighted quadratic loci.",
        "anchors": ["casey-book-02-sec-02", "casey-book-02-sec-02-en"],
    },
    {
        "unit": "book_03/section_01",
        "order": 1,
        "cid": "Book III, Section I",
        "title": "Book III, Section I: Additional Propositions",
        "excerpt": "Modern circle geometry: touching circles, common tangents, Simson's pedal line, inverse points, orthogonal circles, the radical axis and radical centre, Poncelet's limiting points, and La Hire's poles and polars.",
        "card_image": "sequel_to_euclid/book_03/0069.g1.svg",
        "anchors": ["casey-book-03-sec-01", "casey-book-03-sec-01-en", "sequel-unit-2-en", "unit-2-simson-line", "unit-2-inverse-and-orthogonal", "unit-2-radical-axis"],
    },
    {
        "unit": "book_03/section_02",
        "order": 2,
        "cid": "Book III, Section II",
        "title": "Book III, Section II: Exercises",
        "excerpt": "Forty-nine Book III exercises on circle tangency, orthocentric reflections, golden-section chords, radical axes, coaxal loci, and elementary polar geometry.",
        "anchors": ["casey-book-03-sec-02", "casey-book-03-sec-02-en"],
    },
    {
        "unit": "book_04/section_01",
        "order": 1,
        "cid": "Book IV, Section I",
        "title": "Book IV, Section I: Additional Propositions",
        "excerpt": "Incircle and excircle contact segments, Heron's area formula, regular-polygon squared-distance sums, the Nine-Points Circle, and Casey's orthogonal-inversion proof of Feuerbach's theorem.",
        "card_image": "sequel_to_euclid/book_04/0083.g1.svg",
        "anchors": ["casey-book-04-sec-01", "casey-book-04-sec-01-en", "unit-1-nine-points"],
    },
    {
        "unit": "book_04/section_02",
        "order": 2,
        "cid": "Book IV, Section II",
        "title": "Book IV, Section II: Exercises",
        "excerpt": "Thirty-three Book IV exercises on inscribed pentagon-hexagon-decagon relations, inradius and exradius identities, barycentric weights of excentres, and the Nine-Points centre locus.",
        "anchors": ["casey-book-04-sec-02", "casey-book-04-sec-02-en"],
    },
    {
        "unit": "book_06/section_01",
        "order": 1,
        "cid": "Book VI, Section I",
        "title": "Book VI, Section I: Additional Propositions",
        "excerpt": "Proportional geometry and transversals: Ceva's concurrency and Menelaus's collinearity theorems, Desargues's perspective triangles, Apollonius's ratio circle, and Euler's OI² = R² − 2Rr theorem.",
        "card_image": "sequel_to_euclid/book_06/0093.g1.svg",
        "anchors": ["casey-book-06-sec-01", "casey-book-06-sec-01-en", "sequel-unit-3-en", "unit-3-ceva-menelaus"],
    },
    {
        "unit": "book_06/section_02",
        "order": 2,
        "cid": "Book VI, Section II",
        "title": "Book VI, Section II: Centres of Similitude",
        "excerpt": "External and internal centres of similitude of circles, Monge's four axes of similitude for three circles, circles of similitude, and variable circles tangent to two fixed circles.",
        "card_image": "sequel_to_euclid/book_06/0109.g1.svg",
        "anchors": ["casey-book-06-sec-02", "casey-book-06-sec-02-en", "unit-3-similitude"],
    },
    {
        "unit": "book_06/section_03",
        "order": 3,
        "cid": "Book VI, Section III",
        "title": "Book VI, Section III: Theory of Harmonic Section",
        "excerpt": "Harmonic ranges and pencils, invariance under transversal projection, harmonic properties of the complete quadrilateral, and polar harmonic conjugation with respect to a circle.",
        "card_image": "sequel_to_euclid/book_06/0117.g1.svg",
        "anchors": ["casey-book-06-sec-03", "casey-book-06-sec-03-en", "unit-3-harmonic-quadrilateral"],
    },
    {
        "unit": "book_06/section_04",
        "order": 4,
        "cid": "Book VI, Section IV",
        "title": "Book VI, Section IV: Theory of Inversion",
        "excerpt": "Circular inversion of lines and circles, angle and tangent-ratio invariance, Pappus's arbelos chain, Casey's Generalized Ptolemy Theorem, Feuerbach's theorem, and Hart's circle.",
        "card_image": "sequel_to_euclid/book_06/0130.g1.svg",
        "anchors": ["casey-book-06-sec-04", "casey-book-06-sec-04-en", "sequel-unit-4-en", "unit-4-inversion-arbelos", "unit-4-casey-feuerbach"],
    },
    {
        "unit": "book_06/section_05",
        "order": 5,
        "cid": "Book VI, Section V",
        "title": "Book VI, Section V: Coaxal Circles",
        "excerpt": "Intersecting and non-intersecting coaxal pencils, orthogonal conjugate systems through Poncelet's limiting points, Gergonne's solution of Apollonius's tangency problem, and Poncelet's closure theorem.",
        "card_image": "sequel_to_euclid/book_06/0148.g1.svg",
        "anchors": ["casey-book-06-sec-05", "casey-book-06-sec-05-en", "unit-2-coaxial-systems"],
    },
    {
        "unit": "book_06/section_06",
        "order": 6,
        "cid": "Book VI, Section VI",
        "title": "Book VI, Section VI: Theory of Anharmonic Section",
        "excerpt": "Chasles's cross-ratio invariant on lines and circles, Pascal's mystic hexagram, Pappus's hexagon theorem, Desargues's perspective theorem, involution, and homographic division.",
        "card_image": "sequel_to_euclid/book_06/0156.g1.svg",
        "anchors": ["casey-book-06-sec-06", "casey-book-06-sec-06-en", "unit-3-anharmonic-desargues-pascal"],
    },
    {
        "unit": "book_06/section_07",
        "order": 7,
        "cid": "Book VI, Section VII",
        "title": "Book VI, Section VII: Theory of Poles and Polars, and Reciprocation",
        "excerpt": "Self-conjugate triangles, polar duality and reciprocation with respect to an auxiliary circle, Brianchon's theorem dualized from Pascal's hexagon, and Salmon's theorem.",
        "card_image": "sequel_to_euclid/book_06/0167.g1.svg",
        "anchors": ["casey-book-06-sec-07", "casey-book-06-sec-07-en", "unit-4-poles-polars"],
    },
    {
        "unit": "book_06/section_08",
        "order": 8,
        "cid": "Book VI, Section VIII",
        "title": "Book VI, Section VIII: Miscellaneous Exercises",
        "excerpt": "One hundred and forty-two capstone Book VI research exercises spanning Miquel's pentagram theorem, Malfatti's problem, coaxal envelopes, Simson-line orthogonality, and Weill's theorem.",
        "card_image": "sequel_to_euclid/book_06/0178.g1.svg",
        "anchors": ["casey-book-06-sec-08", "casey-book-06-sec-08-en"],
    },
    {
        "unit": "supplementary_chapter/section_01",
        "order": 1,
        "cid": "Supplementary Chapter, Section I",
        "title": "Supplementary Chapter, Section I: Isogonal & Isotomic Points, Antiparallels & Symmedians",
        "excerpt": "Isogonal and isotomic conjugate pairs, antiparallel transversals, symmedian lines, Lemoine's symmedian point K = X(6), and its minimum-squared-distance and harmonic properties.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0196.g1.svg",
        "anchors": ["casey-supp-sec-01", "casey-supp-sec-01-en", "sequel-unit-5-en", "unit-5-conjugates-antiparallels", "unit-5-symmedians-lemoine"],
    },
    {
        "unit": "supplementary_chapter/section_02",
        "order": 2,
        "cid": "Supplementary Chapter, Section II",
        "title": "Supplementary Chapter, Section II: Two Figures Directly Similar",
        "excerpt": "Homothetic systems, centres of similitude and double points of two directly similar plane figures, equiangular inscribed triangles, Brocard points Ω and Ω', and the Brocard angle ω.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0203.g1.svg",
        "anchors": ["casey-supp-sec-02", "casey-supp-sec-02-en", "sequel-unit-6-en", "unit-6-brocard-points", "supp-sec-02-brocard-points"],
    },
    {
        "unit": "supplementary_chapter/section_03",
        "order": 3,
        "cid": "Supplementary Chapter, Section III",
        "title": "Supplementary Chapter, Section III: Lemoine's, Tucker's, and Taylor's Circles",
        "excerpt": "Lemoine's First (triplicate-ratio) Circle, the Cosine (Second Lemoine) Circle, the one-parameter Tucker family of six-point circles, and Taylor's Circle through six altitude-foot projections.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0205.g1.svg",
        "anchors": ["casey-supp-sec-03", "casey-supp-sec-03-en", "unit-5-lemoine-circles", "unit-6-tucker-taylor", "supp-sec-02-tucker-taylor"],
    },
    {
        "unit": "supplementary_chapter/section_04",
        "order": 4,
        "cid": "Supplementary Chapter, Section IV",
        "title": "Supplementary Chapter, Section IV: General Theory of a System of Three Similar Figures",
        "excerpt": "Tarry and Neuberg's theory of three directly similar plane figures: invariant points and lines, the Circle of Similitude, the triangle of similitude, and collinear homologous triads.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0216.g1.svg",
        "anchors": ["casey-supp-sec-04", "casey-supp-sec-04-en"],
    },
    {
        "unit": "supplementary_chapter/section_05",
        "order": 5,
        "cid": "Supplementary Chapter, Section V",
        "title": "Supplementary Chapter, Section V: Special Applications (Brocard & Nine-Points Circles)",
        "excerpt": "The seven-point Brocard Circle on diameter OK, Brocard's First and Second Triangles, M'Cay's circle, and Casey's similar-figures proof of Feuerbach's nine-points tangency theorem.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0220.g1.svg",
        "anchors": ["casey-supp-sec-05", "casey-supp-sec-05-en", "unit-6-brocard-circle-feuerbach", "supp-sec-02-brocard-feuerbach"],
    },
    {
        "unit": "supplementary_chapter/section_06",
        "order": 6,
        "cid": "Supplementary Chapter, Section VI",
        "title": "Supplementary Chapter, Section VI: Theory of Harmonic Polygons",
        "excerpt": "Casey's 1886 theory of cyclic harmonic n-gons obtained by projecting or inverting regular polygons, with generalized symmedian points, Brocard circles, and Lemoine–Tucker extensions.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0236.g1.svg",
        "anchors": ["casey-supp-sec-06", "casey-supp-sec-06-en"],
    },
    {
        "unit": "supplementary_chapter/section_07",
        "order": 7,
        "cid": "Supplementary Chapter, Section VII",
        "title": "Supplementary Chapter, Section VII: General Theory of Associated Figures",
        "excerpt": "General theory of associated polygons inscribed in a circle, centres of perspective, Tarry's point X(98), Steiner's point X(99), and antipodal circumcircle configurations.",
        "card_image": "sequel_to_euclid/supplementary_chapter/0249.g1.svg",
        "anchors": ["casey-supp-sec-07", "casey-supp-sec-07-en"],
    },
    {
        "unit": "supplementary_chapter/section_08",
        "order": 8,
        "cid": "Supplementary Chapter, Section VIII",
        "title": "Supplementary Chapter, Section VIII: Miscellaneous Exercises & Longchamps Circle",
        "excerpt": "One hundred and fifty-eight advanced triangle-geometry exercises culminating in Neuberg's circles, Schoute's coaxial theorem, Steiner–Tarry properties, and de Longchamps' point and circle X(20).",
        "card_image": "sequel_to_euclid/supplementary_chapter/0257.g1.svg",
        "anchors": ["casey-supp-sec-08", "casey-supp-sec-08-en", "unit-6-harmonic-steiner-tarry-neuberg", "supp-sec-02-harmonic-steiner-tarry-neuberg"],
    },
]


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of ``path``."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _slice_boundary_record(rec: FolioRecord, unit: str) -> FolioRecord:
    """Slice ``body_blocks`` on shared mid-page section boundaries when applicable."""
    spec = _SHARED_BOUNDARY_SPLITS.get((unit, rec.folio_id))
    if spec is None:
        return rec
    side, pat_str = spec
    pat = re.compile(pat_str)
    split_idx: int | None = None
    for idx, blk in enumerate(rec.body_blocks):
        if pat.search(blk):
            split_idx = idx
            break
    if split_idx is None:
        return rec
    sliced = rec.body_blocks[:split_idx] if side == "before" else rec.body_blocks[split_idx:]
    return dataclasses.replace(rec, body_blocks=sliced)


def _sync_text(path: Path, expected: str, *, check: bool, diffs: list[str], rel_root: Path) -> None:
    """Write ``expected`` to ``path`` or record a diff in ``check`` mode."""
    current = path.read_text(encoding="utf-8") if path.is_file() else None
    if current != expected:
        if check:
            diffs.append(f"text_drift:{path.relative_to(rel_root).as_posix()}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")


def _sync_asset(src: Path, dst: Path, *, check: bool, diffs: list[str], rel_root: Path) -> None:
    """Copy ``src`` to ``dst`` deterministically or record drift in ``check`` mode."""
    same = dst.is_file() and _sha256_file(src) == _sha256_file(dst)
    if not same:
        if check:
            diffs.append(f"asset_drift:{dst.relative_to(rel_root).as_posix()}")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)


def _update_notes_provenance(notes_text: str, provenance_block: str) -> str:
    """Replace or append the auditable GitHub PR provenance table in ``notes.rst``."""
    marker = f"\n{_PROVENANCE_HEADING}\n"
    if marker in notes_text:
        head = notes_text.split(marker, 1)[0].rstrip()
        return f"{head}\n\n{provenance_block.strip()}\n"
    if notes_text.startswith(f"{_PROVENANCE_HEADING}\n"):
        return f"{provenance_block.strip()}\n"
    return f"{notes_text.rstrip()}\n\n{provenance_block.strip()}\n"


def _ensure_tracks_line(rst_text: str) -> str:
    """Ensure ``:tracks: English: index | Summary: summary | Notes: notes`` is declared in frontmatter."""
    tracks_line = ":tracks: English: index | Summary: summary | Notes: notes"
    if re.search(r"^:tracks:", rst_text, re.MULTILINE):
        return re.sub(r"^:tracks:.*$", tracks_line, rst_text, count=1, flags=re.MULTILINE)
    return f"{tracks_line}\n{rst_text}"


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    check: bool = False,
    notes_only: bool = False,
    output_dir: Path | str | None = None,
) -> dict[str, Any]:
    """Assemble and verify John Casey's *Sequel to Euclid* Book Codex deterministically.

    Compiles 100% of ``docsrc/sequel_to_euclid/`` strictly from canonical source
    layers under ``resources/sequel_to_euclid/`` (``structure_map.json``, ``folios/``,
    ``summaries/``, ``notes/``, and ``apparatus/``), never reading generated pages
    back from ``docsrc/`` as inputs.

    Args:
        repo_root: Repository root directory (defaults to package ancestor).
        check: If ``True``, report drift without writing any files.
        notes_only: If ``True``, update/verify only unit ``notes.rst`` tracks and
            provenance tables.
        output_dir: Optional override for the compiled book output directory
            (defaults to ``<repo_root>/docsrc/sequel_to_euclid``).

    Returns:
        Structured summary dictionary consumed by ``publish assemble``.
    """
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    res_dir = root / "resources" / EDITION_SLUG
    folios_dir = res_dir / "folios"
    summaries_dir = res_dir / "summaries"
    notes_dir = res_dir / "notes"
    apparatus_dir = res_dir / "apparatus"
    book_dir = (
        Path(output_dir).expanduser().resolve()
        if output_dir is not None
        else root / "docsrc" / EDITION_SLUG
    )
    rel_root = root if output_dir is None else book_dir

    audit = audit_edition_structure(res_dir)
    smap = load_structure_map(res_dir)
    folios_meta: dict[str, Any] = smap.get("folios", {}) if isinstance(smap, dict) else {}
    units_ranges: dict[str, tuple[int, int]] = {
        str(u["unit"]): (int(u["start"]), int(u["end"]))
        for u in smap.get("units", [])
    }

    diffs: list[str] = []
    units_summary: list[dict[str, Any]] = []
    collections_res: list[dict[str, Any]] = []
    expected_files: set[Path] = set()
    synced_svg_targets: set[Path] = set()
    synced_svgs = 0
    synced_container_summaries = 0
    synced_apparatus = 0
    pruned_pngs = 0

    record_cache: dict[str, FolioRecord] = {}

    def _get_record(fid: str) -> FolioRecord:
        if fid not in record_cache:
            rec = parse_folio_rst(
                folios_dir / f"{fid}.rst",
                structure_entry=folios_meta.get(fid, {}),
            )
            body = list(rec.body_blocks)
            fns = list(rec.footnote_blocks)
            # Strip per-folio synthetic heading ("Folio 0131 (p. 105)\n===") so pages merge seamlessly
            if body and re.match(r"^Folio\s+\d{4}\b", body[0]):
                body.pop(0)
            # Lift symbol footnotes (`.. [*]`, `.. [†]`, etc.) into footnote_blocks with unique labels
            cleaned_body: list[str] = []
            sym_counter = 0
            sym_map: dict[str, str] = {}
            for blk in body:
                m_fn = re.match(r"^\.\.\s+\[([^\]]+)\]\s+", blk)
                if m_fn and not m_fn.group(1).startswith("#"):
                    sym = m_fn.group(1)
                    sym_counter += 1
                    uid = f"#f{fid}_{sym_counter}"
                    sym_map[sym] = uid
                    fns.append(re.sub(r"^\.\.\s+\[[^\]]+\]", f".. [{uid}]", blk, count=1))
                else:
                    cleaned_body.append(blk)
            if sym_map:
                rewritten: list[str] = []
                for blk in cleaned_body:
                    nb = blk
                    for sym, uid in sym_map.items():
                        nb = nb.replace(f"[{sym}]_", f"[{uid}]_")
                    rewritten.append(nb)
                cleaned_body = rewritten
            record_cache[fid] = dataclasses.replace(rec, body_blocks=cleaned_body, footnote_blocks=fns)
        return record_cache[fid]

    # 1. Prune superseded diagram PNGs, compile collection containers, container summaries & apparatus
    if not notes_only:
        if book_dir.is_dir():
            for png_path in sorted(book_dir.rglob("*.g*.png")):
                pruned_pngs += 1
                if check:
                    diffs.append(f"pruned_png:{png_path.relative_to(rel_root).as_posix()}")
                else:
                    png_path.unlink()

        collections_res = assemble_collection_containers(res_dir, book_dir, write=not check)
        for col_res in collections_res:
            expected_files.add(Path(col_res["target"]).resolve())
            if check and col_res.get("changed"):
                diffs.append(f"collection_drift:{col_res['path']}")

        raw_collections = smap.get("collections") or smap.get("containers") or []
        for col_spec in raw_collections:
            rel = str(col_spec.get("path") or "").strip().strip("/")
            src_sum = summaries_dir / ("index.rst" if not rel else f"{rel}.rst")
            dst_sum = book_dir / ("summary.rst" if not rel else f"{rel}/summary.rst")
            expected_files.add(dst_sum.resolve())
            if not src_sum.is_file():
                diffs.append(f"missing_source:{src_sum.relative_to(root).as_posix()}")
            else:
                _sync_text(
                    dst_sum,
                    src_sum.read_text(encoding="utf-8"),
                    check=check,
                    diffs=diffs,
                    rel_root=rel_root,
                )
                synced_container_summaries += 1

        app_sources = sorted(apparatus_dir.rglob("*.rst")) if apparatus_dir.is_dir() else []
        if not app_sources:
            diffs.append(f"missing_source:{apparatus_dir.relative_to(root).as_posix()}")
        for src_app in app_sources:
            rel_app = src_app.relative_to(apparatus_dir)
            dst_app = book_dir / rel_app
            expected_files.add(dst_app.resolve())
            _sync_text(
                dst_app,
                src_app.read_text(encoding="utf-8"),
                check=check,
                diffs=diffs,
                rel_root=rel_root,
            )
            synced_apparatus += 1

    # 2. Compile all 24 sections from folios/, summaries/, and notes/
    for spec in SECTION_SPECS:
        unit = str(spec["unit"])
        book_slug = unit.split("/", 1)[0]
        unit_dir = book_dir / unit
        lo, hi = units_ranges[unit]
        folio_ids = [f"{n:04d}" for n in range(lo, hi + 1)]
        records = [
            _slice_boundary_record(_get_record(fid), unit)
            for fid in folio_ids
            if (folios_dir / f"{fid}.rst").is_file()
        ]
        if not records:
            continue

        # Collect and sync all calibrated SVGs belonging to this section's folios
        sec_svgs: list[str] = []
        for fid in folio_ids:
            for svg_p in sorted(folios_dir.glob(f"{fid}.g*.svg")):
                sec_svgs.append(svg_p.name)
                if not notes_only:
                    dst_svg = (book_dir / book_slug / svg_p.name).resolve()
                    expected_files.add(dst_svg)
                    if dst_svg not in synced_svg_targets:
                        synced_svg_targets.add(dst_svg)
                        _sync_asset(svg_p, dst_svg, check=check, diffs=diffs, rel_root=rel_root)
                        synced_svgs += 1

        if not notes_only:
            compiled = assemble_unit_folios(
                records,
                edition_slug="",
                heading=str(spec["title"]),
                canonical_id=str(spec["cid"]),
                order=int(spec["order"]),
                track_type="",
                rst_class="",
                anchor="",
                skip_leading_headings=True,
                strip_superseded_pngs=True,
                emit_inline_folios=False,
            )
            # Rewrite bare `<NNNN>.g<k>.svg` picture paths to `../<NNNN>.g<k>.svg` (book dir layout)
            compiled = _PICTURE_RE.sub(r"\1../\2", compiled)
            # Collapse adjacent transitions if a boundary folio ended with `----` before footnotes
            compiled = re.sub(r"\n----\n\n----\n", "\n----\n", compiled)

            # Inject any section SVGs not already embedded in folio text so zero SVGs are unreferenced
            missing_embeds = [s for s in sec_svgs if f"../{s}" not in compiled]
            if missing_embeds:
                extra_lines = ["", "Calibrated Geometric Figures", "----------------------------", ""]
                for s in missing_embeds:
                    extra_lines.append(f".. picture:: ../{s}")
                    extra_lines.append(f"   :alt: Calibrated .euclid-graphic vector diagram {s}")
                    extra_lines.append("")
                compiled = compiled.rstrip() + "\n" + "\n".join(extra_lines)

            # Prepend :title:, :tracks:, :excerpt:, :card_image:, and all canonical Sphinx anchors cleanly
            fm_head, body_rest = compiled.split("\n\n", 1)
            fm_lines = [
                f":title: {spec['title']} (1888 English)",
                ":tracks: English: index | Summary: summary | Notes: notes",
            ]
            if spec.get("excerpt"):
                fm_lines.append(f":excerpt: {spec['excerpt']}")
            if spec.get("card_image"):
                fm_lines.append(f":card_image: {spec['card_image']}")
            fm_lines.extend(fm_head.splitlines())
            anchors_block = "\n".join(f".. _{a}:" for a in spec["anchors"])
            page_lo, page_hi = lo - 26, hi - 26
            rubric_line = f".. rubric:: *A Sequel to the First Six Books of the Elements of Euclid* (5th ed., 1888, pp. {page_lo}–{page_hi})"
            heading_lines = body_rest.split("\n\n", 1)
            heading_blk = heading_lines[0]
            content_blk = heading_lines[1] if len(heading_lines) > 1 else ""
            final_en = (
                "\n".join(fm_lines)
                + "\n\n"
                + anchors_block
                + "\n\n"
                + heading_blk
                + "\n\n"
                + rubric_line
                + "\n\n"
                + content_blk.strip()
                + "\n"
            )
            idx_dst = unit_dir / "index.rst"
            expected_files.add(idx_dst.resolve())
            _sync_text(idx_dst, final_en, check=check, diffs=diffs, rel_root=rel_root)

            # Compile unit summary.rst from resources/sequel_to_euclid/summaries/<unit>.rst
            sum_src = summaries_dir / f"{unit}.rst"
            sum_dst = unit_dir / "summary.rst"
            expected_files.add(sum_dst.resolve())
            if not sum_src.is_file():
                diffs.append(f"missing_source:{sum_src.relative_to(root).as_posix()}")
            else:
                sum_mig = migrate_inline_folios_to_frontmatter(
                    sum_src.read_text(encoding="utf-8"),
                    explicit_folios=folio_ids,
                )
                sum_mig = _ensure_tracks_line(sum_mig)
                _sync_text(sum_dst, sum_mig, check=check, diffs=diffs, rel_root=rel_root)

        # Compile unit notes.rst from resources/sequel_to_euclid/notes/<unit>.rst + provenance table
        notes_src = notes_dir / f"{unit}.rst"
        notes_dst = unit_dir / "notes.rst"
        expected_files.add(notes_dst.resolve())
        if not notes_src.is_file():
            diffs.append(f"missing_source:{notes_src.relative_to(root).as_posix()}")
        else:
            notes_mig = migrate_inline_folios_to_frontmatter(
                notes_src.read_text(encoding="utf-8"),
                explicit_folios=folio_ids,
            )
            notes_mig = _ensure_tracks_line(notes_mig)
            prov = render_provenance_table(
                records,
                repo_root=root,
                gh_org=GH_ORG,
                gh_repo=GH_REPO,
                gh_branch=GH_BRANCH,
                unit_rel_docsrc=f"{EDITION_SLUG}/{unit}",
            )
            notes_final = _update_notes_provenance(notes_mig, prov)
            _sync_text(notes_dst, notes_final, check=check, diffs=diffs, rel_root=rel_root)

        units_summary.append({"unit": unit, "folios": len(records), "svgs": len(sec_svgs)})

    # 3. Verify 100% source-first coverage: zero untracked/orphan files in compiled book_dir
    if not notes_only and book_dir.is_dir():
        for existing in sorted(book_dir.rglob("*")):
            if not existing.is_file():
                continue
            if existing.name.endswith(".png") and ".g" in existing.name:
                continue
            if existing.resolve() not in expected_files:
                diffs.append(f"untracked_docsrc:{existing.relative_to(rel_root).as_posix()}")

    return {
        "edition": EDITION_SLUG,
        "ok": bool(audit.get("ok")) and not diffs,
        "mode": "check" if check else "assembled",
        "audit": audit,
        "units": units_summary,
        "collections": collections_res,
        "collections_count": len(collections_res),
        "synced_container_summaries": synced_container_summaries,
        "synced_apparatus": synced_apparatus,
        "synced_svgs": synced_svgs,
        "pruned_pngs": pruned_pngs,
        "expected_files_count": len(expected_files),
        "diffs": diffs,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for ``python -m geometor.casey.assemble``."""
    parser = argparse.ArgumentParser(description="Assemble and verify GEOMETOR Casey codex.")
    parser.add_argument("--repo", default=None, help="Repository root path")
    parser.add_argument("--check", action="store_true", help="Verify deterministic parity without writing")
    parser.add_argument("--notes-only", action="store_true", help="Update/verify provenance tables only")
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, check=args.check, notes_only=args.notes_only)
    print(json.dumps({k: v for k, v in res.items() if k != "units"}, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
