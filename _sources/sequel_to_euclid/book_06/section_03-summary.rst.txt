:title: Book VI, Section III Summary — Harmonic Section & Complete Quadrilateral
:layout: book
:canonical_id: Book VI, Section III Summary
:order: 3
:folio: 0113–0120 (p. 87–94)
:tracks: English: section_03-en | Summary: section_03-summary | Notes: section_03-notes

.. _casey-book-06-sec-03-summary:

Book VI, Section III Summary: Harmonic Section & The Complete Quadrilateral
===========================================================================

.. rubric:: Modern Geometric & Invariant Analysis of Casey's Book VI, Section III (pp. 87–94)

.. folio:: 0113
   :page: 87

1. Definitions & Metric Criteria
--------------------------------

* **Harmonic Conjugates:** Four collinear points :math:`A, B, C, D` satisfy :math:`(A, B; C, D) = -1` when:

  .. math::

     \frac{AC}{CB} = -\frac{AD}{DB} \iff \frac{2}{AB} = \frac{1}{AC} + \frac{1}{AD} \iff OC \cdot OD = OB^2,

  where :math:`O = \operatorname{midpoint}(AB)`.
* **Harmonic Orthogonality:** The circle on diameter :math:`AB` cuts the circle on diameter :math:`CD` orthogonally if and only if :math:`(A, B; C, D) = -1`.
* **Harmonic Pencil:** Four concurrent rays :math:`O(A, B; C, D)` cut every transversal in a harmonic range, and any transversal parallel to one ray is bisected by its conjugate ray.

----

2. The Complete Quadrilateral Harmonic Theorem (Prop. 7)
--------------------------------------------------------

* **Given:** Complete quadrilateral with four sides :math:`[AB]`, :math:`[BC]`, :math:`[CD]`, :math:`[DA]`, whose opposite pairs meet at :math:`E = [AB]\cap[CD]` and :math:`F = [AD]\cap[BC]`.
* **Diagonals:** The three diagonals are :math:`[AC]`, :math:`[BD]`, and :math:`[EF]`.
* **Intersections:**
  - :math:`P = [AC] \cap [BD]` (diagonal cross);
  - :math:`Q_a = [AC] \cap [EF]`;
  - :math:`Q_b = [BD] \cap [EF]`.
* **Harmonic Invariants:** Each diagonal is harmonically divided by the other two:

  .. math::

     (A, C; P, Q_a) = -1, \qquad (B, D; P, Q_b) = -1, \qquad (E, F; Q_a, Q_b) = -1.

----

3. Verified Exact Rational Ledger (:mod:`geometor.casey.poles_polars`)
----------------------------------------------------------------------

Constructed in :func:`~geometor.casey.poles_polars.construct_complete_quadrilateral_harmonic` (`0117.g1.svg`):

.. list-table:: Exact Rational Coordinates & Cross-Ratios of the Complete Quadrilateral
   :header-rows: 1
   :widths: 36 32 32

   * - Projective Element
     - Incidence Definition
     - Exact Rational Value
   * - Quadrangle Base Vertices
     - :math:`A, B, C, D`
     - :math:`(0, 0), \; (6, 0), \; (4, 2), \; (2, 3)`
   * - Opposite Side Intersections
     - :math:`E = [AB]\cap[CD], \; F = [AD]\cap[BC]`
     - :math:`E = (8, 0), \; F = \left(\frac{12}{5}, \frac{18}{5}\right)`
   * - Internal Diagonal Centre
     - :math:`P = [AC]\cap[BD]`
     - :math:`P = \left(\frac{18}{5}, \frac{9}{5}\right)`
   * - Third Diagonal Harmonic Meets
     - :math:`Q_a = [AC]\cap[EF], \; Q_b = [BD]\cap[EF]`
     - :math:`Q_a = \left(\frac{9}{2}, \frac{9}{4}\right), \; Q_b = (-6, 9)`
   * - Verified Cross-Ratios
     - :math:`(A,C;P,Q_a), \; (B,D;P,Q_b), \; (E,F;Q_a,Q_b)`
     - :math:`-1, \; -1, \; -1`
