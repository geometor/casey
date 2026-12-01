:tracks: English: index | Summary: summary | Notes: notes
:type: notes
:title: Book I, Section I Notes — Historical & Cross-Canon Commentary
:layout: book
:canonical_id: Book I, Section I Notes
:order: 1
:folio: 0027
:folios: 0027, 0028, 0029, 0030, 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0042, 0043

.. _casey-book-01-sec-01-notes:
.. _sequel-unit-1-notes:

Book I, Section I Notes: Historical Provenance & Cross-Repository Commentary
============================================================================

.. rubric:: Collation of the 1888 & 1892 Editions and Links to ``euclid``, ``elements``, ``altshiller-court``, and ``etc``

1. Why Casey Attaches Orthocentre & Mean Centres Directly to Book I
-------------------------------------------------------------------

Unlike Euclid's *Elements*—which postpones the circumcentre and incentre until Book IV (:ref:`IV.4 <euclid:iv.4>`, :ref:`IV.5 <euclid:iv.5>`) and never names the orthocentre or centroid—:person:`John Casey <casey>` proves the concurrency of all four classical cevians directly in Book I (Props. 10–11, pp. 7–9) using only congruence (:ref:`I.4 <euclid:i.4>`, :ref:`I.26 <euclid:i.26>`) and parallelogram properties (:ref:`I.31 <euclid:i.31>`, :ref:`I.34 <euclid:i.34>`). Notice the elegance of Casey's anticomplementary proof of the orthocentre (Prop. 10 Cor. 1, f. ``0034``): instead of invoking cyclic quadrilaterals from Book III, he embeds :math:`\triangle ABC` as the medial triangle of :math:`\triangle A'B'C'` so that altitudes reduce immediately to perpendicular bisectors! In ``geometor/altshiller-court`` (:cite:`*College Geometry* <altshiller-court:1952>`, §§ 93–96), :person:`Nathan Altshiller-Court <altshiller-court>` adopts this exact anticomplementary reduction.

2. Centres of Mean Position & Barycentric Coordinates
-----------------------------------------------------

Casey's treatment of **Centres of Mean Position** (Book I, Props. 16–17, pp. 12–13) follows Simon Antoine Jean L'Huilier (1809) and August Ferdinand Möbius (*Der barycentrische Calcul*, 1827), translating static moments into pure Euclidean geometry so students reading "Mixed Mathematics" (mechanics and hydrostatics at Trinity College Dublin) could derive Leibniz's identity :math:`\sum m_i PA_i^2 = \sum m_i GA_i^2 + (\sum m_i) PG^2` without analytic coordinates. In ``geometor/casey`` (:func:`~geometor.casey.invariants.barycentric_point`) and ``geometor/etc``, every Kimberling triangle center is represented in exact homogeneous barycentric weights :math:`(u : v : w)`, directly realizing Casey's Mean Centre for :math:`A, B, C`.

3. Collation with the 1892 Sixth Edition
----------------------------------------

In :person:`Patrick A. E. Dowling's <dowling>` :cite:`1892 Sixth Edition <casey:sequel:1892>`, Book I Section I remains word-for-word aligned with the 1888 Fifth Edition, preserving Casey's enunciation numbering, notations, and demonstrations unchanged.

Folio Audit Trail & Scholarly Provenance
----------------------------------------

Every paragraph and figure in this section is compiled directly from visually vetted per-folio transcriptions. Scholars can inspect the original 300-DPI scan, diplomatic transcription, and philological decision log for each folio below, or propose refinements directly via a GitHub Pull Request:

.. list-table:: Primary-Source Folio Traceability
   :header-rows: 1
   :widths: 14 14 14 58

   * - Folio
     - Printed Page
     - Signature
     - Source Witness & Decision Log (GitHub)
   * - ``0027``
     - 1
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0027.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0027.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0027.notes.rst>`_
   * - ``0028``
     - 2
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0028.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0028.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0028.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0028.json>`_
   * - ``0029``
     - 3
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0029.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0029.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0029.notes.rst>`_
   * - ``0030``
     - 4
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0030.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0030.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0030.notes.rst>`_
   * - ``0031``
     - 5
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0031.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0031.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0031.notes.rst>`_
   * - ``0032``
     - 6
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0032.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0032.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0032.notes.rst>`_
   * - ``0033``
     - 7
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0033.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0033.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0033.notes.rst>`_
   * - ``0034``
     - 8
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0034.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0034.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0034.notes.rst>`_
   * - ``0035``
     - 9
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0035.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0035.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0035.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0035.json>`_
   * - ``0036``
     - 10
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0036.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0036.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0036.notes.rst>`_
   * - ``0037``
     - 11
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0037.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0037.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0037.notes.rst>`_
   * - ``0038``
     - 12
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0038.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0038.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0038.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0038.json>`_
   * - ``0039``
     - 13
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0039.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0039.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0039.notes.rst>`_
   * - ``0040``
     - 14
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0040.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0040.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0040.notes.rst>`_
   * - ``0041``
     - 15
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0041.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0041.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0041.notes.rst>`_
   * - ``0042``
     - 16
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0042.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0042.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0042.notes.rst>`_
   * - ``0043``
     - 17
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0043.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0043.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0043.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `sequel_to_euclid/book_01/section_01 <https://github.com/geometor/casey/blob/main/docsrc/sequel_to_euclid/book_01/section_01>`_.
