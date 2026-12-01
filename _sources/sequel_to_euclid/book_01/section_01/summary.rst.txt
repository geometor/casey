:tracks: English: index | Summary: summary | Notes: notes
:type: summary
:title: Book I, Section I Summary — Additional Propositions
:layout: book
:canonical_id: Book I, Section I Summary
:order: 1
:folio: 0027
:folios: 0027, 0028, 0029, 0030, 0031, 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0042, 0043

.. _casey-book-01-sec-01-summary:
.. _sequel-unit-1-summary:

Book I, Section I Summary: Additional Propositions
==================================================

.. rubric:: Structured Decomposition & Invariant Ledger for Casey's Book I Section I (pp. 1–16)

1. Architectural Overview
-------------------------

Section I extends :ref:`Euclid's Book I <euclid:book-i>` by deriving the classical triangle concurrencies and barycentric theory using strictly elementary methods (congruence and parallelograms, without appealing to Book III circle theorems or Book VI ratios):

* **Parallelogram & Midline Theorems (Props. 1–3):** Bisection of diagonals; midline parallel to base and equal to half the base (:math:`DE = \frac{1}{2} BC`).
* **Locus of Vertex under Difference of Squares (Props. 9–10):** The locus of vertices of triangles on a given base with given difference of squares of sides is a straight line perpendicular to the base.
* **Concurrency of Perpendiculars / The Orthocentre (Prop. 10 Cor. 1):** Proved via the anticomplementary triangle :math:`\triangle A'B'C'` whose perpendicular bisectors coincide with the altitudes of :math:`\triangle ABC`.
* **Concurrency of Medians / The Centroid (Prop. 11):** Proved via similar midline triangles; the centroid :math:`G = X(2)` trisects each median in ratio :math:`2:1`.
* **Centres of Mean Position (Props. 16–17):** Synthetic construction of weighted barycentres :math:`\bar{P} = (\sum m_i P_i)/(\sum m_i)`, establishing the foundation for barycentric coordinates.
* **Variational Extremes (Props. 20–22):** Isoperimetric properties of triangles and cyclic polygons.

----

2. Structured Decompositions
----------------------------

Orthocentre Concurrency (Prop. 10 Cor. 1)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Arbitrary triangle :math:`\triangle ABC` with altitudes :math:`A D_a, B D_b, C D_c`.
* **Construct:** Anticomplementary triangle :math:`\triangle A'B'C'` by drawing lines through :math:`A, B, C` parallel to :math:`BC, CA, AB` respectively.
* **Demonstrate:** Quadrilaterals :math:`ABCB'` and :math:`ABA'C` are parallelograms; hence :math:`B'A = BC = AC'`, making :math:`A` the midpoint of :math:`B'C'`. Similarly :math:`B` and :math:`C` are midpoints of :math:`C'A'` and :math:`A'B'`. Since :math:`A D_a \perp BC \parallel B'C'`, the altitude :math:`A D_a` is the perpendicular bisector of :math:`B'C'`. By :ref:`Euclid I <euclid:book-i>`, the perpendicular bisectors of :math:`\triangle A'B'C'` concur at a single point :math:`H`.
* **Invariants:**
  - :math:`AH = 2\,O M_a`, :math:`BH = 2\,O M_b`, :math:`CH = 2\,O M_c` (where :math:`O` is circumcentre and :math:`M_a, M_b, M_c` side midpoints).
  - Exact rational locus on Heronian :math:`\triangle ABC` :math:`(15, 13, 14)`: :math:`H = \left(5, \frac{15}{4}\right)`.

Medians Concurrency & Trisection (Prop. 11)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Triangle :math:`\triangle ABC` with midpoints :math:`M_a, M_b, M_c` on sides :math:`BC, CA, AB`.
* **Construct:** Join :math:`M_a M_b`; let medians :math:`A M_a` and :math:`B M_b` meet at :math:`G`.
* **Demonstrate:** :math:`M_a M_b \parallel AB` and :math:`M_a M_b = \frac{1}{2} AB` (Props. 2, 3). The vertically opposite triangles :math:`\triangle ABG` and :math:`\triangle M_a M_b G` are equiangular; hence :math:`AG = 2\,G M_a` and :math:`BG = 2\,G M_b`. The third median :math:`C M_c` likewise cuts :math:`A M_a` at the point trisecting it, so all three concur at :math:`G`.
* **Invariants:**
  - Barycentric weights: :math:`G = \frac{1}{3} A + \frac{1}{3} B + \frac{1}{3} C`.
  - Exact rational locus on Heronian :math:`\triangle ABC` :math:`(15, 13, 14)`: :math:`G = \left(\frac{19}{3}, 4\right)`.

----

3. Canonical Heronian Ledger on :math:`\triangle ABC` :math:`(15, 13, 14)`
--------------------------------------------------------------------------

Verified symbolically in :func:`~geometor.casey.feuerbach.construct_euler_nine_point` on :math:`A = (0, 0), B = (14, 0), C = (5, 12)`:

.. list-table:: Exact Rational Invariants for Book I Section I
   :header-rows: 1
   :widths: 30 35 35

   * - Geometric Object
     - Symbol
     - Value on :math:`(15, 13, 14)`
   * - Side lengths :math:`(a, b, c)`
     - :math:`a, b, c`
     - :math:`a = 15, \; b = 13, \; c = 14`
   * - Area & Semiperimeter
     - :math:`\Delta, s`
     - :math:`\Delta = 84, \; s = 21`
   * - Centroid
     - :math:`G = X(2)`
     - :math:`\left(\frac{19}{3}, 4\right)`
   * - Orthocentre
     - :math:`H = X(4)`
     - :math:`\left(5, \frac{15}{4}\right)`
   * - Circumcentre
     - :math:`O = X(3)`
     - :math:`\left(7, \frac{33}{8}\right)`
   * - Altitude feet :math:`(D_a, D_b, D_c)`
     - :math:`D_a, D_b, D_c`
     - :math:`\left(\frac{224}{25}, \frac{168}{25}\right), \; \left(\frac{350}{169}, \frac{840}{169}\right), \; (5, 0)`
   * - Side midpoints :math:`(M_a, M_b, M_c)`
     - :math:`M_a, M_b, M_c`
     - :math:`\left(\frac{19}{2}, 6\right), \; \left(\frac{5}{2}, 6\right), \; (7, 0)`
