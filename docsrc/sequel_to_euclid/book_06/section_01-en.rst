:title: Book VI, Section I: Theory of Concurrent Lines & Transversals (1888 English)
:layout: book
:canonical_id: Book VI, Section I
:order: 1
:folio: 0093–0107 (p. 67–81)
:tracks: English: section_01-en | Summary: section_01-summary | Notes: section_01-notes

.. _casey-book-06-sec-01:
.. _casey-book-06-sec-01-en:
.. _sequel-unit-3-en:
.. _unit-3-ceva-menelaus:

Book VI, Section I: Theory of Concurrent Lines & Transversals
=============================================================

.. rubric:: *A Sequel to the First Six Books of the Elements of Euclid* (5th ed., 1888, pp. 67–81)

.. folio:: 0093
   :page: 67

BOOK SIXTH.
-----------

SECTION I.
~~~~~~~~~~

ADDITIONAL PROPOSITIONS.
^^^^^^^^^^^^^^^^^^^^^^^^

**Prop. 1.—If two triangles have a common base, but different vertices, they are to one another as the segments into which the line joining the vertices is divided by the common base or base produced.**

Let the two :math:`\triangle`\ s be :math:`AOB, AOC`, having the base :math:`AO` common; let :math:`AO` cut the line :math:`BC`, joining the vertices in :math:`A'`; then

.. math::

   AOB : AOC :: BA' : A'C.

**Dem.**—The :math:`\triangle ABA' : ACA' :: BA' : A'C`;
and :math:`OBA' : OCA' :: BA' : A'C`;
therefore

.. math::

   ABA' - OBA' : ACA' - OCA' :: BA' : A'C;

or

.. math::

   AOB : AOC :: BA' : A'C.

.. enunciation::

   **Prop. 2 (:person:`Ceva's <ceva>` Theorem, 1678).—If three concurrent lines** :math:`AO, BO, CO`, **drawn from the angular points of a triangle, meet the opposite sides in the points** :math:`A', B', C'`, **the product of the three ratios**

   .. math::

      \frac{BA'}{A'C}, \quad \frac{CB'}{B'A}, \quad \frac{AC'}{C'B}

   **is unity.**

.. folio:: 0094
   :page: 68

**Dem.**—From the last Proposition, we have

.. math::

   \frac{BA'}{A'C} = \frac{AOB}{AOC}; \qquad \frac{CB'}{B'A} = \frac{BOC}{BOA}; \qquad \frac{AC'}{C'B} = \frac{AOC}{BOC}.

Hence, multiplying out, we get the product equal to unity.

.. picture:: 0093.g1.png
   :caption: Archival woodcut (1888, f. 0093, p. 67) — Book VI, Sec. I, Prop. 2: Ceva's concurrence of cevians at O.

.. picture:: 0093.g1.svg
   :caption: Calibrated 5-layer .euclid-graphic SVG — Book VI, Sec. I, Prop. 2: Ceva's Theorem concurrent cevians at O.

*Cor.*—This may be written

.. math::

   AB' \cdot BC' \cdot CA' = A'B \cdot B'C \cdot C'A.

The symmetry of this expression is apparent. Expressed in words, it gives the product of three alternate segments of the sides equal to the product of the three remaining segments.

**Prop. 3.—If two parallel lines be intersected by three concurrent transversals, the segments intercepted by the transversals on the parallels are proportional.**

Let the :math:`\parallel`\ s be :math:`AB, A'B'`, and the transversals :math:`CA, CD, CB`; then

.. math::

   AD : DB :: A'D' : D'B'.

**Dem.**—The triangles :math:`ADC, A'D'C` are equiangular; therefore

.. math::

   AD : DC :: A'D' : D'C.

In like manner,

.. math::

   DC : DB :: D'C : D'B';

therefore *ex aequali* :math:`AD : DB :: A'D' : D'B'`.

*Cor.*—If from the points :math:`D, D'` we draw two :math:`\perp`\ s :math:`DE, D'E'` to :math:`AC`, and two :math:`\perp`\ s :math:`DF, D'F'` to :math:`BC`; then

.. math::

   DE : DF :: D'E' : D'F'.

----

.. folio:: 0095
   :page: 69

.. enunciation::

   **Prop. 4 (:person:`Menelaus's <menelaus>` Theorem).—If the sides of a triangle** :math:`ABC` **be cut by any transversal, in the points** :math:`A', B', C'`; **then the product of the three ratios**

   .. math::

      \frac{AB'}{B'C}, \quad \frac{BC'}{C'A}, \quad \frac{CA'}{A'B}

   **is equal to unity.**

**Dem.**—From the points :math:`A, B, C` let fall the :math:`\perp`\ s :math:`p', p'', p'''` on the transversal; then, by similar :math:`\triangle`\ s the three ratios are respectively

.. math::

   = \frac{p'}{p'''}, \quad \frac{p''}{p'}, \quad \frac{p'''}{p''},

and the product of these is evidently equal unity. Hence the proposition is proved.

.. picture:: 0095.g1.png
   :caption: Archival woodcut (1888, f. 0095, p. 69) — Book VI, Sec. I, Prop. 4: Menelaus's collinear transversal across sides of triangle ABC.

.. picture:: 0095.g1.svg
   :caption: Calibrated 5-layer .euclid-graphic SVG — Book VI, Sec. I, Prop. 4: Menelaus's Theorem transversal and perpendicular ratios.

*Observation.*—If we introduce the signs plus and minus, in this Proposition, it is evident that one of the three ratios must be negative. And when the transversal cuts all the sides of the triangle externally, all three will be negative. Hence their product will, in all cases, be equal to negative unity.

*Cor. 1.*—If :math:`A', B', C'` be three points on the sides of a triangle, either all external, or two internal and one external, such that the product of the three ratios

.. math::

   \frac{AB'}{B'C} \cdot \frac{BC'}{C'A} \cdot \frac{CA'}{A'B}

is equal to negative unity, then the three points are collinear.

*Cor. 2.*—The three external bisectors of the angles of a triangle meet the sides in three points, which are collinear.

For, let the meeting points be :math:`A', B', C'`, and we have the ratios

.. math::

   \frac{BA'}{A'C}, \quad \frac{CB'}{B'A}, \quad \frac{AC'}{C'B} = \text{to the ratios } \frac{BA}{AC}, \quad \frac{CB}{BA}, \quad \frac{AC}{CB}

respectively; and, therefore, their product is unity.

**Prop. 5.—In any triangle, the rectangle contained by two sides is equal to the rectangle contained by the perpendicular on the third side and the diameter of the circumscribed circle.**

.. folio:: 0096
   :page: 70

Let :math:`ABC` be the :math:`\triangle`, :math:`AD` the :math:`\perp`, :math:`AE` the diameter of the :math:`\odot`; then :math:`AB \cdot AC = AE \cdot AD`.

**Dem.**—Since :math:`AE` is the diameter, the :math:`\angle ABE` is right, and :math:`ADC` is right; :math:`\therefore ABE = ADC`; and :math:`AEB = ACD` (III., xxi.); therefore the :math:`\triangle`\ s :math:`ABE` and :math:`ADC` are equiangular; and :math:`AB : AE :: AD : AC` (iv.). Hence :math:`AB \cdot AC = AE \cdot AD`.

*Cor.*—If :math:`a, b, c` denote the three sides of a triangle, and :math:`R` the radius of the circumscribed circle, then the area of the triangle :math:`= \frac{abc}{4R}`.

For, let :math:`AD` be denoted by :math:`p`, we have (5)

.. math::

   2pR = bc;

therefore

.. math::

   2apR = abc, \qquad \frac{ap}{2} = \frac{abc}{4R};

that is, :math:`\text{area of triangle} = \frac{abc}{4R}`.

**Prop. 6.—If a figure of any even number of sides be inscribed in a circle, the continued product of the perpendiculars let fall from any point in the circumference on the odd sides is equal to the continued product of the perpendiculars on the even sides.**

We shall prove this Proposition for the case of a hexagon, and then it will be evident that the proof is general. Let :math:`ABCDEF` be the hexagon, :math:`O` the point, and let the :math:`\perp`\ s from :math:`O` on the lines :math:`AB, BC, \dots FA`, be denoted by :math:`\alpha, \beta, \gamma, \delta, \epsilon, \phi`; let :math:`D` denote the diameter of the :math:`\odot`, and let the lengths of the six lines :math:`OA, OB \dots OF` be denoted by :math:`l, m, n, p, q, r`; then we have :math:`D\alpha = lm`; :math:`D\gamma = np`; :math:`D\epsilon = qr`; therefore

.. math::

   D^3 \alpha \gamma \epsilon = lmnpqr.

In like manner,

.. math::

   D^3 \beta \delta \phi = lmnpqr;

therefore :math:`\alpha \gamma \epsilon = \beta \delta \phi`. (Q.E.D.)

.. folio:: 0097
   :page: 71

*Cor. 1.*—The six points :math:`A, B, C, D, E, F` may be taken in any order of sequence, and the Proposition will hold; or, in other words, if we draw all the diagonals of the hexagon, and take any three lines, such as :math:`AC, BD, EF`, which terminate in the six points :math:`A, B, C, D, E, F`, then the continuous product of the :math:`\perp`\ s on them will be equal to the continuous product of the :math:`\perp`\ s on any other three lines also terminating in the six points.

*Cor. 2.*—When the figure inscribed in the circle contains only four sides, this Proposition is the theorem proved (III., 11.).

*Cor. 3.*—If we suppose two of the angular points to become infinitely near; then the line joining these points, if produced, will become a tangent to the circle, and we shall in this way have a theorem that will be true for a polygon of an odd number of sides.

*Cor. 4.*—If perpendiculars be let fall from any point in the circumference of a circle on the sides of an inscribed triangle, their continued product is equal to the continued product of the perpendiculars from the same point on the tangents to the circle at the angular points.

**Prop. 7 (Circle of :person:`Apollonius <apollonius>`).—Given, in magnitude and position, the base** :math:`BC` **of a triangle and the ratio** :math:`BA : AC` **of the sides, it is required to find the locus of its vertex** :math:`A`.

Bisect the internal and the external vertical angles by the lines :math:`AD, AE`. Now, :math:`BA : AC :: BD : DC` (III.); but the ratio :math:`BA : AC` is given (Hyp.); therefore the ratio :math:`BD : DC` is given, and the base :math:`BC` is given in magnitude and position; hence the point :math:`D` is given (Book I., Sec. I., Prop. 16). In like manner, the point :math:`E` is given. Again, the angle :math:`DAE` is right (Book I., Sec. I., Prop. 4, Cor. 2), and the segment :math:`DE` is given in magnitude and position; therefore the locus of :math:`A` is the circle described on :math:`DE` as diameter.

----

.. folio:: 0104
   :page: 78

**Prop. 14.—When three triangles which are two by two in perspective have the same centre of homology, their three axes of homology are concurrent.**

Let :math:`abc, a'b'c', a''b''c''` be three :math:`\triangle`\ s, having the point :math:`O` as a common centre of perspective. Now, let us consider the two :math:`\triangle`\ s formed by the two systems of lines :math:`ab, a'b', a''b''`; and :math:`ac, a'c', a''c''`; these two :math:`\triangle`\ s are in perspective, the line :math:`Oaa'a''` being their axis of perspective. Hence the line joining their corresponding vertices are concurrent, which proves the Proposition.

*Cor.*—The two systems of :math:`\triangle`\ s, viz., that formed by the lines :math:`ab, a'b', a''b''`; :math:`bc, b'c', b''c''`; :math:`ca, c'a', c''a''`; and the system :math:`abc, a'b'c', a''b''c''`, have corresponding properties—namely, the three axes of perspective of either system meet in the centre of perspective of the other system.

**Prop. 15.—We shall conclude this section with the solution of a few Problems** (pp. 78–81): inscribing a square or rectangle in a given triangle, constructing a triangle given its angles and perimeter, and drawing lines through given points to concur upon given boundaries.
