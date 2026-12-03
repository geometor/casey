=========
Changelog
=========

0.2.3 (2026-12-03)
------------------

- **100% Canonical Source-First Digital Scriptorium Architecture**: Migrated every non-folio track and book-embedded apparatus source into canonical sibling directories under ``resources/sequel_to_euclid/`` — ``summaries/`` (7 container + 24 unit summaries), ``notes/`` (24 prose-only unit notes without generated provenance tables), and ``apparatus/`` (``concordance.rst``, ``glossary.rst``, and 34 ``people/*.rst`` records) — alongside untouched ``folios/`` (276 scans, 270 diplomatic transcriptions, 42 calibrated SVGs) and ``structure_map.json["collections"]`` (7 ``.. collection::`` container pages).
- **Full Deterministic Assembly & Idempotence Tests**: Upgraded ``geometor.casey.assemble`` to compile 100% of ``docsrc/sequel_to_euclid/`` (all 164 files) strictly from ``resources/sequel_to_euclid/`` with untracked-file detection, and extended ``tests/test_assemble.py`` with byte-for-byte clean rebuild and completeness assertions.

0.2.2 (2026-12-01)
------------------

- **Declarative Collection Container Assembly**: Wired all 7 Book Codex ``.. collection::`` container pages into ``structure_map.json["collections"]`` so ``publish assemble`` deterministically builds every book/chapter container and live ``docsrc/sources/_stats.rst.inc`` coverage stats from source (0 diffs under ``--check``).

0.2.1 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.2.0 (2026-12-01)
------------------

- **added**: Complete 276-folio auditable archival layer under ``resources/sequel_to_euclid/``: canonical ``structure_map.json`` (270 visually verified content folios + 6 blank/Google-boilerplate leaves), ``resources/folio_reviews.json``, and direct 1-folio-per-turn multimodal scan-vision transcriptions (``<NNNN>.rst`` + ``<NNNN>.notes.rst``) across Preface, Contents, Books I–IV, Book VI, and the Supplementary Chapter on Recent Geometry of the Triangle.
- **added**: Deterministic ``geometor.casey.assemble`` pipeline (wired to ``publish assemble``) and ``tests/test_assemble.py`` compiling all 24 Book Codex units with verified mid-page section splits, synthetic heading stripping, unique footnote lifting, and auditable GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables in every ``notes.rst``.
- **added**: Complete ``summary.rst`` coverage across all Book Codex containers and section units.
- **changed**: Synced all 42 calibrated ``.euclid-graphic`` SVGs and 39 archival crops into ``resources/sequel_to_euclid/folios/``, pruned superseded routine diagram PNGs from ``docsrc/`` (switching the hero card to ``0205.g1.svg``), removed 48 duplicate root scans and 827 Google watermark fragments (``extracted_text/``, ``extracted_graphics/``), and migrated all inline ``.. folio::`` directives to footer-only ``:folios:`` frontmatter (``nav.book-footer-folios``).

0.1.5 (2026-11-15)
------------------

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4 (2026-11-15)
------------------

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3 (2026-11-14)
------------------

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2 (2026-11-14)
------------------

- **changed**: Standardized Book Title Page, top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author/Translator profiles in ``People``, and English structural terminology.

0.1.1 (2026-11-13)
------------------

- Resolve 100% of marginal ``.. folio::`` scan links (49 directives) to raw GitHub PNG page scans via ``publish folio-links``.

0.1.0 (2026-11-12)
------------------

- Established ``geometor-casey`` Digital Scriptorium **3-Track Book Codex** (``docsrc/sequel_to_euclid/``) across 6 thematic units covering John Casey's *A Sequel to the First Six Books of the Elements of Euclid* (5th ed. 1888 / 6th ed. ed. Patrick A. E. Dowling 1892).
- Verified 38 archival folios via 300-DPI multimodal scan vision (`PDF Folio = Printed Page + 26`) and authored full prosopographical (33 persons), bibliographic (22 citations), technical glossary (30 terms), and cross-repository concordance apparatus (`euclid`, `elements`, `altshiller-court`, `etc`, `pappus`), including a capability gap audit of ``sympy.geometry.Circle``.
- Implemented exact symbolic Euclidean circle & triangle modeling package ``geometor.casey`` (`invariants`, `feuerbach`, `coaxial`, `poles_polars`, `brocard`, `render`, `concordance`, `__main__`) with zero floating-point coordinates inside ``geometor.model.Model``.
- Added 4 runnable symbolic demonstration suites in ``demos/`` and 7 calibrated interactive ``.euclid-graphic`` SVGs.
