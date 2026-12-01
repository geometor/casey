:tracks: English: index | Summary: summary | Notes: notes
:type: summary
:title: Book IV, Section I Summary — Additional Propositions
:layout: book
:canonical_id: Book IV, Section I Summary
:order: 1
:folio: 0079
:folios: 0079, 0080, 0081, 0082, 0083, 0084, 0085, 0086, 0087, 0088, 0089

.. _casey-book-04-sec-01-summary:

Book IV, Section I Summary: Additional Propositions
====================================================

.. rubric:: Structured Decomposition & Invariant Ledger for Casey's Book IV Section I (pp. 53–63)

1. Architectural Overview
-------------------------

Section I extends :ref:`Euclid's Book IV <euclid:book-iv>` into the modern geometry of triangles and regular polygons:

* **Inscribed & Escribed Contact Segments and Radii Relations (Prop. 1):** Contact segments :math:`s-a, s-b, s-c`; area relations :math:`\Delta = rs = r'(s-a) = \sqrt{s(s-a)(s-b)(s-c)} = \sqrt{r\,r'\,r''\,r'''}`.
* **Metric Properties of Regular Polygons (Props. 2–4):**
  - Sum of perpendiculars from any interior point to sides of regular :math:`n`-gon is :math:`n R_{\text{in}}`.
  - Sum of perpendiculars from contact points to any tangent is :math:`nR`.
  - Sum of squared distances from any point :math:`P` at distance :math:`R'` from centre is :math:`n(R^2 + R'^2)`; on the circumference (:math:`R'=R`), the sum is :math:`2n R^2`.
* **The Nine-Points Circle (Prop. 5):** Concyclicity of the 3 side midpoints (:math:`G, H, I`), the 3 altitude feet (:math:`D, E, F`), and the 3 Euler midpoints (:math:`K, L, M`) of :math:`OA, OB, OC`.
* **Fourth Common Tangent to Escribed Circles (Prop. 6):** Constructing the transverse common tangent to two excircles touching the base produced without describing the circles.
* **Inversion & Feuerbach's Theorem (Prop. 7):**
  - The Nine-Points Circle is the inverse of the fourth common tangent with respect to the circle on the midpoint of the base cutting the excircles orthogonally (radius :math:`\frac{b+c}{2}`).
  - *Feuerbach's Theorem:* The Nine-Points Circle touches the inscribed circle and the three escribed circles of the triangle.
* **Circumcircle Perpendicular Diameter Projections (Prop. 8):** Projections of vertical angle bisectors and side relations (:math:`DL \cdot EF = \left(\frac{b+c}{2}\right)^2`, :math:`EL \cdot FD = \left(\frac{b-c}{2}\right)^2`).
* **Incentre & Excentres as Centres of Mean Position (Prop. 9):**
  - Incentre :math:`O` is the mean centre of vertices :math:`A, B, C` for system of multiples :math:`a, b, c`.
  - Excentres :math:`O', O'', O'''` are mean centres for :math:`(-a, b, c)`, :math:`(a, -b, c)`, and :math:`(a, b, -c)`.

----

2. Structured Decompositions
----------------------------

The Nine-Points Circle (Prop. 5)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Triangle :math:`ABC` with orthocentre :math:`O`, feet of altitudes :math:`D, E, F`, side midpoints :math:`G, H, I`, and midpoint segments :math:`K, L, M` of :math:`OA, OB, OC`.
* **Construct:** Join :math:`HK, HG, IK, IG`.
* **Demonstrate:**
  - :math:`HK \parallel CO` and :math:`HG \parallel AB`; since :math:`CO \perp AB`, :math:`\angle GHK = 90^\circ`.
  - Circle on diameter :math:`GK` passes through :math:`H`, and similarly through :math:`I`.
  - Since :math:`\angle KDG = 90^\circ`, it also passes through altitude foot :math:`D`.
  - By symmetry on diameters :math:`HL` and :math:`IM`, the circle passes through all nine points :math:`D, E, F; G, H, I; K, L, M`.
* **Invariants:**
  - Nine-points centre :math:`N` bisects the segment between circumcentre and orthocentre (:math:`ON = NH`).
  - Nine-points radius :math:`R_9 = \frac{1}{2} R`.

Feuerbach's Theorem via Inversion (Prop. 7)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* **Given:** Triangle :math:`ABC`, its incircle and three excircles, and the midpoint :math:`D` of base :math:`BC`.
* **Construct:** Circle centred at :math:`D` with radius :math:`DG = \frac{1}{2}(b+c)` cutting the two excircles touching :math:`BC` produced orthogonally.
* **Demonstrate:**
  - The fourth common tangent :math:`HI` is shown to have inverse points lying on the Nine-Points Circle.
  - Since inversion preserves tangency and the orthogonal circle leaves the excircles invariant, the inverse of the fourth common tangent (the Nine-Points Circle) must touch both excircles.
  - Extending to the incircle and the third excircle via the difference circle (radius :math:`\frac{1}{2}|b-c|`) completes the proof of contact with all four tritangent circles.

----

3. Canonical Heronian Ledger on :math:`\triangle ABC` :math:`(15, 13, 14)`
--------------------------------------------------------------------------

Verified on :math:`a=14, b=15, c=13`:

.. list-table:: Exact Rational Coordinates & Radii on :math:`(15, 13, 14)`
   :header-rows: 1
   :widths: 30 35 35

   * - Geometric Object
     - Casey Symbol
     - Exact Rational Value
   * - Semiperimeter & Area
     - :math:`s, \Delta`
     - :math:`s = 21, \; \Delta = 84`
   * - Inradius & Exradii
     - :math:`r, r_a, r_b, r_c`
     - :math:`r = 4, \; r_a = 12, \; r_b = 14, \; r_c = \frac{21}{2}`
   * - Circumradius
     - :math:`R`
     - :math:`R = \frac{65}{8}`
   * - Nine-Points Radius
     - :math:`R_9 = \frac{1}{2}R`
     - :math:`R_9 = \frac{65}{16}`
   * - Radii Product Relation
     - :math:`\sqrt{r\,r_a\,r_b\,r_c}`
     - :math:`\sqrt{4 \cdot 12 \cdot 14 \cdot \frac{21}{2}} = \sqrt{7056} = 84 = \Delta`
   * - Exradii Sum Relation
     - :math:`r_a + r_b + r_c - r`
     - :math:`12 + 14 + \frac{21}{2} - 4 = \frac{65}{2} = 4R`
