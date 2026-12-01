:tracks: English: index | Summary: summary | Notes: notes
:type: summary
:title: Book VI, Section I Summary — Theory of Concurrent Lines & Transversals
:layout: book
:canonical_id: Book VI, Section I Summary
:order: 1
:folio: 0093
:folios: 0093, 0094, 0095, 0096, 0097, 0098, 0099, 0100, 0101, 0102, 0103, 0104, 0105, 0106, 0107, 0108

.. _casey-book-06-sec-01-summary:
.. _sequel-unit-3-summary:

Book VI, Section I Summary: Concurrent Lines & Transversals
============================================================

.. rubric:: Mathematical Synthesis of Casey's Book VI, Section I (pp. 67–81)

1. Architectural Overview
-------------------------

Section I marks the fundamental transition in Casey's *Sequel* from metric Euclidean geometry to projective and transversal invariants:

* **Ceva vs. Menelaus Duality (Props. 2 & 4):** Both theorems evaluate the cyclic product of ratios :math:`\frac{BA'}{A'C} \cdot \frac{CB'}{B'A} \cdot \frac{AC'}{C'B}` along the sides of :math:`\triangle ABC`: :math:`+1` characterizes **concurrency** of three lines from the vertices (Ceva, 1678), while :math:`-1` characterizes **collinearity** of three points on the sides (Menelaus).
* **Parallels & Harmonic Proportions (Prop. 3):** Concurrent transversals cut parallel lines into proportional segments; perpendicular distances from points on transversals maintain constant ratios.
* **Circumradius Area Formula (Prop. 5):** The rectangle contained by two sides equals the altitude times the circumdiameter (:math:`bc = 2pR`), yielding the invariant area identity :math:`\Delta = \frac{abc}{4R}`.
* **Inscribed Polygon Perpendicular Product (Prop. 6):** For any inscribed :math:`2n`-gon, the product of perpendiculars from any circumference point to the odd sides equals the product to the even sides (:math:`\prod \perp_{\text{odd}} = \prod \perp_{\text{even}}`).
* **Circle of Apollonius (Prop. 7):** The locus of a point whose distances from two fixed points have a constant ratio is a circle whose diameter is bounded by the internal and external harmonic division points.
* **Perspective Triangles (Prop. 14):** When three triangles are pairwise in perspective with the same centre of homology, their three axes of homology are concurrent.

----

2. Structured Decompositions
----------------------------

Ceva's Theorem (Prop. 2)
~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Triangle :math:`\triangle ABC` and concurrent cevians :math:`AA', BB', CC'` meeting at :math:`O`.
* **Construct:** Base lines :math:`AO, BO, CO` meeting opposite sides in :math:`A', B', C'`.
* **Demonstrate:** By Prop. 1, triangles on common base :math:`AO` satisfy :math:`\frac{BA'}{A'C} = \frac{\triangle AOB}{\triangle AOC}`. Cyclically permuting vertices gives :math:`\frac{CB'}{B'A} = \frac{\triangle BOC}{\triangle BOA}` and :math:`\frac{AC'}{C'B} = \frac{\triangle AOC}{\triangle BOC}`. Multiplying the three ratios cancels the triangle areas identically:

  .. math::

     \frac{BA'}{A'C} \cdot \frac{CB'}{B'A} \cdot \frac{AC'}{C'B} = \frac{\triangle AOB}{\triangle AOC} \cdot \frac{\triangle BOC}{\triangle BOA} \cdot \frac{\triangle AOC}{\triangle BOC} \equiv +1.

* **Invariants:** Concurrency of medians (:math:`1 \cdot 1 \cdot 1 = 1`), internal angle bisectors (:math:`\frac{c}{b} \cdot \frac{a}{c} \cdot \frac{b}{a} = 1`), altitudes, symmedians, Gergonne lines, and Nagel lines all follow as direct corollaries.

Menelaus's Theorem (Prop. 4)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Triangle :math:`\triangle ABC` cut by transversal line :math:`L` in points :math:`A', B', C'` on sides :math:`BC, CA, AB`.
* **Construct:** Drop perpendiculars :math:`p', p'', p'''` from vertices :math:`A, B, C` onto transversal :math:`L`.
* **Demonstrate:** Right triangles give similar ratio identities :math:`\frac{AB'}{B'C} = \frac{p'}{p'''}`, :math:`\frac{BC'}{C'A} = \frac{p''}{p'}`, and :math:`\frac{CA'}{A'B} = \frac{p'''}{p''}`. Taking directed segments introduces one or three negative signs, giving product :math:`-1`. Conversely, if product is :math:`-1`, the points are collinear.
* **Invariants:** External bisector collinearity (Cor. 2); Monge's axes of similitude (Section II); Desargues's axis of homology (Section VI).

----

3. Canonical Heronian Ledger on :math:`\triangle ABC` :math:`(15, 13, 14)`
--------------------------------------------------------------------------

Verified in :mod:`geometor.casey.invariants`:

.. list-table:: Exact Rational Transversal Invariants for :math:`(15, 13, 14)`
   :header-rows: 1
   :widths: 34 32 34

   * - Theorem / Object
     - Formulation
     - Exact Value on :math:`(15, 13, 14)`
   * - Circumradius :math:`R`
     - :math:`R = \frac{abc}{4\Delta}`
     - :math:`\frac{15 \cdot 13 \cdot 14}{4 \cdot 84} = \frac{65}{8}`
   * - Inradius :math:`r`
     - :math:`r = \frac{\Delta}{s}`
     - :math:`\frac{84}{21} = 4`
   * - Area Identity
     - :math:`\Delta = \frac{abc}{4R} = rs`
     - :math:`84`
   * - Medians Ceva Ratio
     - :math:`\frac{BA'}{A'C} \cdot \frac{CB'}{B'A} \cdot \frac{AC'}{C'B}`
     - :math:`1 \cdot 1 \cdot 1 = +1`
   * - Bisectors Ceva Ratio
     - :math:`\frac{c}{b} \cdot \frac{a}{c} \cdot \frac{b}{a}`
     - :math:`\frac{14}{13} \cdot \frac{15}{14} \cdot \frac{13}{15} = +1`
   * - External Bisectors Menelaus
     - :math:`\left(-\frac{c}{b}\right) \cdot \left(\frac{a}{c}\right) \cdot \left(\frac{b}{a}\right)`
     - :math:`-1`
