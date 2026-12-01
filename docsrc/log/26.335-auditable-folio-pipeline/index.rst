:type: log
:date: 2026-12-01
:title: Complete 276-Folio Auditable Pipeline, Deterministic Assembly & Footer-Only Folios (v0.2.0)

Complete 276-Folio Auditable Pipeline & Deterministic Assembly (v0.2.0)
=======================================================================

.. rubric:: Multimodal Vision Transcription of All 270 Content Folios, Routine PNG Pruning & GitHub PR Provenance Tables

Summary of Changes
------------------

1. **Canonical 276-Folio Archival Layer (``resources/sequel_to_euclid/``)**:
   Mapped all 276 scans in ``structure_map.json`` (270 content folios + 6 blank/Google-boilerplate leaves), retired 48 duplicate root scans and 827 legacy watermark/OCR fragments (``extracted_text/``, ``extracted_graphics/``), and transcribed all 270 content folios via 1-folio-per-turn multimodal scan inspection into ``folios/<NNNN>.{rst,notes.rst}``.
2. **Deterministic Assembly & Curated Vector Graphics (``geometor.casey.assemble``)**:
   Implemented ``assemble.py`` wired to ``publish assemble`` with all 10 verified mid-page section splits, unique footnote lifting, synced 42 calibrated ``.euclid-graphic`` SVGs, pruned superseded routine diagram PNGs from ``docsrc/``, switched the Book Codex hero card to ``0205.g1.svg``, migrated all inline ``.. folio::`` directives to footer-only ``:folios:`` frontmatter, and injected GitHub PR ``Folio Audit Trail & Scholarly Provenance`` tables into all 24 ``notes.rst`` files.
3. **3-Way Apparatus Alignment & Full Test Parity**:
   Updated ``tests/test_casey.py`` to verify citation anchors across the unified 3-way apparatus split (``docsrc/bibliography/``, ``docsrc/sources/``, ``docsrc/concordance/``) and added ``tests/test_assemble.py`` enforcing zero-diff assembly parity, zero inline folio directives, and zero sketch SVGs.
