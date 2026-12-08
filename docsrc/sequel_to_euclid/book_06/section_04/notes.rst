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

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0121``–``0138`` (pp. 95–112) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/casey/tree/main/resources/sequel_to_euclid/folios>`_ · `Edit this unit <https://github.com/geometor/casey/tree/main/docsrc/sequel_to_euclid/book_06/section_04>`_.
