:tracks: English: index | Summary: summary | Notes: notes
:type: summary
:title: Book III, Section I Summary — Additional Propositions
:layout: book
:canonical_id: Book III, Section I Summary
:order: 1
:folio: 0055
:folios: 0055, 0056, 0057, 0058, 0059, 0060, 0061, 0062, 0063, 0064, 0065, 0066, 0067, 0068, 0069, 0070, 0071, 0072, 0073, 0074

.. _casey-book-03-sec-01-summary:
.. _sequel-unit-2-summary:

Book III, Section I Summary: Additional Propositions
====================================================

.. rubric:: Structured Decomposition & Invariant Ledger for Casey's Book III Section I (pp. 29–48)

1. Architectural Overview
-------------------------

Section I develops the foundational theory of the circle beyond Euclid (pp. 29–48, Folios 0055–0074):

* **Touching Circles & Common Tangents (Props. 1–8):** Equal tangents, parallel diameters through points of contact, touching semicircle–chord relations, and direct/transverse common tangents.
* **Cyclic Quadrilaterals, :term:`Simson's Line <simson-line>` & Extremal Chords (Props. 9–19):** Rectangle identity :math:`OE \cdot OF = OG \cdot OH` on opposite sides vs. diagonals (`0060.g1.svg`), **Simson's Pedal Line** of collinear perpendicular feet from circumcircle point :math:`P` (Prop. 12, f. ``0060–0061``) and **Miquel's four-line pedal point** (Prop. 12 Cor. 2, `0061.g1.svg`), bisection of orthocentre chord :math:`OP` by Simson's line (Prop. 14), and minimum-intercept tangent triangles (Props. 18–19).
* **Inverse Points with respect to a Circle (Prop. 20):** :math:`OP \cdot OP' = r^2`. For any boundary point :math:`A`, the distance ratio :math:`AP : AP' = r / OP'` is constant (Apollonian circle property).
* **Power of a Point & Orthogonal Circles (Props. 21–22):** Power :math:`\operatorname{pow}(P, C) = |PO|^2 - r^2 = |PT|^2`. Two circles cut orthogonally iff :math:`|O_1 O_2|^2 = r_1^2 + r_2^2`.
* **The Radical Axis & Radical Centre (Prop. 23):** Locus of points of equal power with respect to two non-concentric circles is a straight line perpendicular to the line of centres. The radical axes of three circles concur at the **Radical Centre** :math:`R_c`.
* **Poncelet's Limiting Points (Prop. 23 Def.):** The point-circles (:math:`r = 0`) of a coaxal pencil, given by :math:`DI = DI' = \sqrt{\operatorname{pow}(D, C_1)}`.
* **Casey's Difference of Powers (Prop. 24):** :math:`\operatorname{pow}(P, C_1) - \operatorname{pow}(P, C_2) = 2\,|O_1 O_2| \cdot PN`.
* **Poles, Polars & Reciprocity (Props. 25–28):** Harmonic conjugation on secants; :person:`La Hire's <la-hire>` reciprocity: :math:`A \in \operatorname{polar}(B) \iff B \in \operatorname{polar}(A)`.

----

2. Structured Decompositions
----------------------------

Radical Axis & Poncelet Limiting Points (Prop. 23)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Two non-concentric circles :math:`C_1 = (O_1, r_1)` and :math:`C_2 = (O_2, r_2)` with line of centres :math:`O_1 O_2`.
* **Construct:** Find point :math:`D` on :math:`O_1 O_2` such that :math:`O_1 D^2 - O_2 D^2 = r_1^2 - r_2^2`. Erect perpendicular :math:`DG \perp O_1 O_2`.
* **Demonstrate:** For any point :math:`G \in DG`, :math:`G O_1^2 - r_1^2 = (GD^2 + O_1 D^2) - r_1^2 = GD^2 + (O_1 D^2 - r_1^2) = GD^2 + (O_2 D^2 - r_2^2) = G O_2^2 - r_2^2`.
  Hence :math:`\operatorname{pow}(G, C_1) = \operatorname{pow}(G, C_2)` identically, proving that equal-power tangents :math:`|GE| = |GE'|` hold for all :math:`G \in DG`.
* **Invariants:**

  - Verified symbolically in :func:`~geometor.casey.coaxial.construct_radical_axis_and_coaxial_pencil`:
    - Centers: :math:`O_1 = (-9, 0), r_1 = 5`; :math:`O_2 = (16, 0), r_2 = 12`; :math:`O_3 = (0, 19), r_3 = 13`.
    - Radical foot: :math:`D = (0, 0)`; Radical axis: :math:`x = 0`.
    - Limiting points: :math:`L_1 = (-8, 0), L_2 = (8, 0)`.
    - Radical centre: :math:`R_c = (0, -6)`.

La Hire's Reciprocity (Prop. 25)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Circle :math:`C = (O, r)` and points :math:`A, B` such that :math:`B` lies on the polar of :math:`A`.
* **Construct:** Polar of :math:`A` is :math:`PB \perp OA` where :math:`OP \cdot OA = r^2`. Drop :math:`AQ \perp OB`.
* **Demonstrate:** Concyclic quadrilateral :math:`OPBQ` has right angles at :math:`P` and :math:`Q`. By :ref:`Euclid III.36 <euclid:iii.36>`, :math:`OQ \cdot OB = OP \cdot OA = r^2`.
  Since :math:`AQ \perp OB` and passes through the inverse point :math:`Q` of :math:`B`, the line :math:`AQ` is the polar of :math:`B`, which passes through :math:`A`.
* **Invariants:**
  - Bilinear symmetry: :math:`(x_A - x_O)(x_B - x_O) + (y_A - y_O)(y_B - y_O) = r^2`.
  - Secant cross-ratio: :math:`(P_1, P_2; A, B) = -1` (harmonic range).
