:tracks: English: index | Summary: summary | Notes: notes
:type: notes
:title: Book VI, Section IV Notes — Casey (1861, 1866) & Hart (1861)
:layout: book
:canonical_id: Book VI, Section IV Notes
:order: 4
:folio: 0121
:folios: 0121, 0122, 0123, 0124, 0125, 0126, 0127, 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135, 0136, 0137, 0138

.. _casey-book-06-sec-04-notes:
.. _sequel-unit-4-notes:

Book VI, Section IV Notes: Casey's Dublin Memoirs & Hart's Circle
=================================================================

.. rubric:: Historical Context of Casey's Discoveries & Cross-Canon Links

1. John Casey's Two Famous Memoirs (1861 & 1866)
------------------------------------------------

Section IV preserves **John Casey's own most celebrated contributions to pure mathematics**, integrated directly into his text:

* **1861 Feuerbach Inversion Proof (:cite:`QJM 4, 1861 <casey:1861:feuerbach>`):** When :person:`Karl Wilhelm Feuerbach <feuerbach>` proved his nine-point tangency theorem in :cite:`1822 <feuerbach:1822>`, his proof relied on heavy trigonometric computation. While still an undergraduate pensioner at Trinity College Dublin in 1860–1861, Casey noticed that the circle centered at :math:`M_a` of radius :math:`\frac{1}{2}|b-c|` cuts :math:`(I)` and :math:`(I_a)` orthogonally and inverts their fourth common tangent into the Nine-Points Circle! Immediately upon seeing Casey's proof, Trinity Vice-Provost :person:`Andrew Searle Hart <hart>` extended it to three arbitrary circles (:cite:`QJM 4, 1861 <hart:1861>`), discovering **Hart's Circle** (Book VI, Sec. IV, Prop. 11).
* **1866 Generalized Ptolemy Theorem (:cite:`Proc. R.I.A. 9, 1866 <casey:1866:circles>`):** Five years later, Casey discovered the bitangent criterion :math:`\overline{12}\cdot\overline{34} \pm \overline{14}\cdot\overline{23} \pm \overline{13}\cdot\overline{24} = 0` while investigating systems of circles touching three fixed circles on the plane and sphere—turning Feuerbach's theorem into a three-line algebraic corollary! Note that for sufficiency, modern expositions (Zacharias, Altshiller-Court § 502) specify compatible contact orientations (signed radii), which :func:`~geometor.casey.feuerbach.prove_casey_theorem_symbolic` verifies explicitly for both internal incircle and external excircle cases.

2. Cross-Canon Links (`etc`, `pappus`)
--------------------------------------

* **Kimberling's ETC (`geometor/etc`):** The Feuerbach Point :math:`F_e = X(11)` has homogeneous barycentric coordinates :math:`((b-c)^2(s-a) : (c-a)^2(s-b) : (a-b)^2(s-c))`. On our canonical :math:`(15, 13, 14)` triangle (:math:`s = 21, s-a = 6, s-b = 8, s-c = 7`), these evaluate to :math:`(1\cdot 6 : 1\cdot 8 : 4\cdot 7) = (3 : 4 : 14)`, yielding :math:`\frac{3(0,0) + 4(14,0) + 14(5,12)}{21} = (6, 8)`—in 100% agreement with both the ray intersection of :math:`[NI]` (:math:`x = 6`) with :math:`(I, 4)` and Casey's orthogonal inversion of :math:`T_s = \left(\frac{614}{65}, \frac{392}{65}\right)` in :math:`(M_a, \frac{1}{2})`!
* **Pappus's Arbelos (`geometor/pappus`):** Proposition 9, Corollary 1 provides the modern inversion proof of Pappus of Alexandria's ancient shoemaker's knife theorem (*Synagoge*, Book IV), establishing that the :math:`n`-th circle in the arbelos chain has centre height :math:`2n r_n`.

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
   * - ``0121``
     - 95
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0121.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0121.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0121.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0121.json>`_
   * - ``0122``
     - 96
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0122.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0122.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0122.notes.rst>`_
   * - ``0123``
     - 97
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0123.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0123.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0123.notes.rst>`_
   * - ``0124``
     - 98
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0124.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0124.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0124.notes.rst>`_
   * - ``0125``
     - 99
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0125.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0125.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0125.notes.rst>`_
   * - ``0126``
     - 100
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0126.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0126.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0126.notes.rst>`_
   * - ``0127``
     - 101
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0127.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0127.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0127.notes.rst>`_
   * - ``0128``
     - 102
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0128.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0128.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0128.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0128.json>`_
   * - ``0129``
     - 103
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0129.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0129.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0129.notes.rst>`_
   * - ``0130``
     - 104
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0130.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0130.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0130.notes.rst>`_
   * - ``0131``
     - 105
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0131.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0131.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0131.notes.rst>`_ · `Graphics (.json) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0131.json>`_
   * - ``0132``
     - 106
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0132.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0132.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0132.notes.rst>`_
   * - ``0133``
     - 107
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0133.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0133.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0133.notes.rst>`_
   * - ``0134``
     - 108
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0134.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0134.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0134.notes.rst>`_
   * - ``0135``
     - 109
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0135.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0135.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0135.notes.rst>`_
   * - ``0136``
     - 110
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0136.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0136.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0136.notes.rst>`_
   * - ``0137``
     - 111
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0137.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0137.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0137.notes.rst>`_
   * - ``0138``
     - 112
     - —
     - `Scan (.png) <https://raw.githubusercontent.com/geometor/casey/main/resources/sequel_to_euclid/folios/0138.png>`_ · `Transcription (.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0138.rst>`_ · `Folio Notes (.notes.rst) <https://github.com/geometor/casey/blob/main/resources/sequel_to_euclid/folios/0138.notes.rst>`_

* **Contribute or Audit on GitHub**: Browse or edit this unit's files at `sequel_to_euclid/book_06/section_04 <https://github.com/geometor/casey/blob/main/docsrc/sequel_to_euclid/book_06/section_04>`_.
