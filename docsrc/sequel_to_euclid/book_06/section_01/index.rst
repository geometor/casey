:title: Book VI, Section I: Additional Propositions (1888 English)
:tracks: English: index | Summary: summary | Notes: notes
:excerpt: Proportional geometry and transversals: Ceva's concurrency and Menelaus's collinearity theorems, Desargues's perspective triangles, Apollonius's ratio circle, and Euler's OI² = R² − 2Rr theorem.
:card_image: sequel_to_euclid/book_06/0093.g1.svg
:layout: book
:canonical_id: Book VI, Section I
:order: 1
:folio: 0093
:folios: 0093, 0094, 0095, 0096, 0097, 0098, 0099, 0100, 0101, 0102, 0103, 0104, 0105, 0106, 0107, 0108

.. _casey-book-06-sec-01:
.. _casey-book-06-sec-01-en:
.. _sequel-unit-3-en:
.. _unit-3-ceva-menelaus:

Book VI, Section I: Additional Propositions
===========================================

.. rubric:: *A Sequel to the First Six Books of the Elements of Euclid* (5th ed., 1888, pp. 67–82)

*Additional Propositions.*

**Prop. 1.**—*If two triangles have a common base, but different vertices, they are to one another as the segments into which the line joining the vertices is divided by the common base or base produced.*

.. picture:: ../0093.g1.svg
   :alt: Triangle ABC with interior point O and concurrent cevians AO, BO, CO meeting the opposite sides BC, CA, AB in A', B', C' respectively.

Let the two :math:`\triangle\text{s}` be AOB, AOC, having the base AO common; let AO cut the line BC, joining the vertices in :math:`A'`; then

.. math::

   AOB : AOC :: BA' : A'C.

**Dem.**—The :math:`\triangle\ ABA' : ACA' :: BA' : A'C;`

and :math:`OBA' : OCA' :: BA' : A'C;`

therefore

.. math::

   ABA' - OBA' : ACA' - OCA' :: BA' : A'C;

or

.. math::

   AOB : AOC :: BA' : A'C.

**Prop. 2.**—*If three concurrent lines* AO, BO, CO, *drawn from the angular points of a triangle, meet the opposite sides in the points* :math:`A'`, :math:`B'`, :math:`C'`, *the product of the three ratios*

.. math::

   \frac{BA'}{A'C}, \quad \frac{CB'}{B'A}, \quad \frac{AC'}{C'B}

*is unity.*

**Dem.**—From the last Proposition, we have

.. math::

   \frac{BA'}{A'C} = \frac{AOB}{AOC};

.. math::

   \frac{CB'}{B'A} = \frac{BOC}{BOA};

.. math::

   \frac{AC'}{C'B} = \frac{AOC}{BOC}.

Hence, multiplying out, we get the product equal to unity.

*Cor.* This may be written

.. math::

   AB' \cdot BC' \cdot CA' = A'B \cdot B'C \cdot C'A.

The symmetry of this expression is apparent. Expressed in words, it gives the product of three alternate segments of the sides equal to the product of the three remaining segments.

**Prop. 3.**—*If two parallel lines be intersected by three concurrent transversals, the segments intercepted by the transversals on the parallels are proportional.*

Let the :math:`\parallel\text{s}` be AB, :math:`A'B'`, and the transversals CA, CD, CB; then

.. math::

   AD : DB :: A'D' : D'B'.

**Dem.**—The triangles ADC, :math:`A'D'C` are equiangular;

therefore :math:`AD : DC :: A'D' : D'C.`

In like manner, :math:`DC : DB :: D'C : D'B';`

therefore *ex æquali* :math:`AD : DB :: A'D' : D'B'.`

*Cor.*—If from the points D, :math:`D'` we draw two :math:`\perp\text{s}` DE, :math:`D'E'` to AC, and two :math:`\perp\text{s}` DF, :math:`D'F'` to BC; then

.. math::

   DE : DF :: D'E' : D'F'.

.. rubric:: Prop. 4.

.. enunciation::

   *If the sides of a triangle* :math:`ABC` *be cut by any transversal, in the points* :math:`A'`, :math:`B'`, :math:`C'`; *then the product of the three ratios*

   .. math::

      \frac{AB'}{B'C}, \quad \frac{BC'}{C'A}, \quad \frac{CA'}{A'B}

   *is equal to unity.*

.. picture:: ../0095.g1.svg
   :alt: Triangle ABC cut by transversal C'B'A' with perpendiculars p', p'', p''' dropped from A, B, C onto the transversal.

**Dem.**—From the points :math:`A`, :math:`B`, :math:`C` let fall the :math:`\perp\text{s}` :math:`p'`, :math:`p''`, :math:`p'''` on the transversal; then, by similar :math:`\triangle\text{s}` the three ratios are respectively

.. math::

   = \frac{p'}{p'''}, \quad \frac{p''}{p'}, \quad \frac{p'''}{p''},

and the product of these is evidently equal unity. Hence the proposition is proved.

.. rubric:: Observation.

If we introduce the signs plus and minus, in this Proposition, it is evident that one of the three ratios must be negative. And when the transversal cuts all the sides of the triangle externally, all three will be negative. Hence their product will, in all cases, be equal to negative unity.

.. rubric:: Cor. 1.

If :math:`A'`, :math:`B'`, :math:`C'` be three points on the sides of a triangle, either all external, or two internal and one external, such that the product of the three ratios

.. math::

   \frac{AB'}{B'C}, \quad \frac{BC'}{C'A}, \quad \frac{CA'}{A'B}

is equal to negative unity, then the three points are collinear.

.. rubric:: Cor. 2.

The three external bisectors of the angles of a triangle meet the sides in three points, which are collinear.

For, let the meeting points be :math:`A'`, :math:`B'`, :math:`C'`, and we have the ratios

.. math::

   \frac{BA'}{A'C}, \quad \frac{CB'}{B'A}, \quad \frac{AC'}{C'B}
   = \text{to the ratios }
   \frac{BA}{AC}, \quad \frac{CB}{BA}, \quad \frac{AC}{CB},

respectively; and, therefore, their produce is unity.

.. rubric:: Prop. 5.

.. enunciation::

   *In any triangle, the rectangle contained by two sides is equal to the rectangle contained by the perpendicular on the third side and the diameter of the circumscribed circle.*

Let :math:`ABC` be the :math:`\triangle`, :math:`AD` the :math:`\perp`, :math:`AE` the diameter of the :math:`\odot`; then :math:`AB \cdot AC = AE \cdot AD`.

**Dem.**—Since :math:`AE` is the diameter, the :math:`\angle ABE` is right, and :math:`ADC` is right; :math:`\therefore ABE = ADC`; and :math:`AEB = ACD` :just:`(III., xxi.) <euclid:iii.21>`; therefore the :math:`\triangle\text{s}` :math:`ABE` and :math:`ADC` are equiangular; and :math:`AB : AE :: AD : AC` :just:`(iv.) <euclid:vi.4>`. Hence :math:`AB \cdot AC = AE \cdot AD`.

.. rubric:: Cor.

If :math:`a, b, c` denote the three sides of a triangle, and :math:`R` the radius of the circumscribed circle, then the area of the triangle :math:`= \frac{abc}{4R}`.

For, let :math:`AD` be denoted by :math:`p`, we have (5)

.. math::

   \begin{aligned}
   & 2pR = bc; \\
   \text{therefore} \qquad & 2apR = abc, \\
   & \frac{ap}{2} = \frac{abc}{4R}; \\
   \text{that is, area of triangle} \qquad & = \frac{abc}{4R}.
   \end{aligned}

.. rubric:: Prop. 6.

.. enunciation::

   *If a figure of any even number of sides be inscribed in a circle, the continued product of the perpendiculars let fall from any point in the circumference on the odd sides is equal to the continued product of the perpendiculars on the even sides.*

We shall prove this Proposition for the case of a hexagon, and then it will be evident that the proof is general.

Let :math:`ABCDEF` be the hexagon, :math:`O` the point, and let the :math:`\perp\text{s}` from :math:`O` on the lines :math:`AB, BC \ldots FA`, be denoted by :math:`\alpha, \beta, \gamma, \delta, \epsilon, \phi`; let :math:`D` denote the diameter of the :math:`\odot`, and let the lengths of the six lines :math:`OA, OB \ldots OF` be denoted by :math:`l, m, n, p, q, r`; then we have :math:`D\alpha = lm`; :math:`D\gamma = np`; :math:`D\epsilon = qr`;

.. math::

   \begin{aligned}
   \text{therefore} \qquad & D^3 \alpha\gamma\epsilon = lmnpqr. \\
   \text{In like manner,} \qquad & D^3 \beta\delta\phi = lmnpqr; \\
   \text{therefore} \qquad & \alpha\gamma\epsilon = \beta\delta\phi. \qquad \text{(Q.E.D.)}
   \end{aligned}

.. rubric:: Cor. 1.

The six points :math:`A, B, C, D, E, F` may be taken in any order of sequence, and the Proposition will hold; or, in other words, if we draw all the diagonals of the hexagon, and take any three lines, such as :math:`AC, BD, EF`, which terminate in the six points :math:`A, B, C, D, E, F`, then the continuous product of the :math:`\perp\text{s}` on them will be equal to the continuous product of the :math:`\perp\text{s}` on any other three lines also terminating in the six points.

.. rubric:: Cor. 2.

When the figure inscribed in the circle contains only four sides, this Proposition is the theorem proved (III., 11.)

.. rubric:: Cor. 3.

If we suppose two of the angular points to become infinitely near; then the line joining these points, if produced, will become a tangent to the circle, and we shall in this way have a theorem that will be true for a polygon of an odd number of sides.

.. rubric:: Cor. 4.

If perpendiculars be let fall from any point in the circumference of a circle on the sides of an inscribed triangle, their continued product is equal to the continued product of the perpendiculars from the same point on the tangents to the circle at the angular points.

.. rubric:: Prop. 7.

.. enunciation::

   *Given, in magnitude and position, the base* :math:`BC` *of a triangle and the ratio* :math:`BA : AC` *of the sides, it is required to find the locus of its vertex* :math:`A`.

Bisect the internal and the external vertical angles by the lines :math:`AD, AE`. Now, :math:`BA : AC :: BD : DC` :just:`(III.) <euclid:vi.3>`; but the ratio :math:`BA : AC` is given (Hyp.); therefore the ratio :math:`BD : DC` is given, and :math:`BC` is given (Hyp.); :math:`\therefore` the point :math:`D` is given. In like manner the point :math:`E` is given. Again, the angle :math:`DAE` is evidently equal half the sum of the angles :math:`BAC, CAF`. Hence :math:`DAE` is right, and the circle described on the line :math:`DE` as diameter will pass through :math:`A`, and will be the required locus.

.. rubric:: Cor. 1.

The circle described about the triangle :math:`ABC` will cut the circle :math:`DAE` orthogonally.

For, let :math:`O` be the centre of the :math:`\odot DAE`. Join :math:`AO`; then the angle :math:`DAO = ADO`, that is, :math:`DAC + CAO = BAD + ABO`; but :math:`BAD = DAC`; :math:`\therefore CAO = ABO`; :math:`\therefore AO` touches the :math:`\odot` described about the :math:`\triangle BAC`. Hence the :math:`\odot\text{s}` cut orthogonally.

.. rubric:: Cor. 2.

Any circle passing through the points :math:`B, C`, is cut orthogonally by the circle :math:`DAE`.

.. rubric:: Cor. 3.

If we consider each side of the triangle as base in succession, the three circles which are the loci of the vertices have two points common.

.. rubric:: Prop. 8.

.. enunciation::

   *If through* :math:`O`, *the intersection of the diagonals of a quadrilateral* :math:`ABCD`, *a line* :math:`OH` *be drawn parallel to one of the sides* :math:`AB`, *meeting the opposite side* :math:`CD` *in* :math:`G`, *and the third diagonal in* :math:`H`, :math:`OH` *is bisected in* :math:`G`.

**Dem.**—Produce :math:`HO` to meet :math:`AD` in :math:`I`, and let it meet :math:`BC` in :math:`J`.

.. math::

   \begin{aligned}
   \text{Now} \qquad & IJ : JH :: AB : BF, \qquad \text{(Prop. 3.)} \\
   \text{and} \qquad & OJ : JG :: AB : BF; \\
   \text{therefore} \qquad & IO : GH :: AB : BF; \\
   \text{but} \qquad & AB : BF :: IO : OG; \quad \therefore OG = GH.
   \end{aligned}

.. rubric:: Cor.

:math:`GO` is a mean proportional between :math:`GJ` and :math:`GI`.

.. rubric:: Prop. 9.

.. enunciation::

   *If a triangle given in species have one angular point fixed, and if a second angular point moves along a given line, the third will also move along a given line.*

Let :math:`ABC` be the :math:`\triangle` which is given in species; let the point :math:`A` be fixed; the point :math:`B` move along a given line :math:`BD`: it is required to find the locus of :math:`C`.

From :math:`A` let fall the :math:`\perp AD` on :math:`BD`; on :math:`AD` describe a :math:`\triangle ADE` equiangular to the :math:`\triangle ABC`; then the :math:`\triangle ADE` is given in position; :math:`\therefore E` is a given point. Join :math:`EC`. Now, since the :math:`\triangle\text{s}` :math:`ADE, ABC` are equiangular, we have

.. math::

   \begin{aligned}
   & AD : AE :: AB : AC; \\
   \text{therefore} \qquad & AD : AB :: AE : AC:
   \end{aligned}

and the angle :math:`DAB` is evidently :math:`= EAC`. Hence the :math:`\triangle\text{s}` :math:`DAB, EAC` are equiangular; :math:`\therefore` the angle :math:`ADB = AEC`. Hence the angle :math:`AEC` is right, and the line :math:`EC` is given in position; :math:`\therefore` the locus of :math:`C` is a right line.

.. rubric:: Cor.

By an obvious modification of the foregoing demonstration we can prove the following theorem:—If a :math:`\triangle` be given in species, and have one angular point given in position; then if a second angular point move along a given :math:`\odot`, the locus of the third angular point is a circle.

.. rubric:: Prop. 10.

.. enunciation::

   *If* :math:`O` *be the centre of the inscribed circle of the triangle* :math:`ABC`, *then* :math:`AO^2 : AB \cdot AC :: s - a : s`.

**Dem.**—Let :math:`O'` be the centre of the escribed :math:`\odot` touching :math:`BC` externally; let fall the :math:`\perp\text{s}` :math:`OD, O'E`. Join :math:`OB, OC, O'B, O'C`. Now, the :math:`\angle\text{s}` :math:`O'BO, O'CO` are evidently right :math:`\angle\text{s}`; :math:`\therefore OBO'C` is a quadrilateral inscribed in a circle, and :math:`\angle BO'O = BCO = ACO`; and :math:`BAO' = OAC`. Hence the triangles :math:`O'BA` and :math:`COA` are equiangular; :math:`\therefore O'A : BA :: AC : AO`; :math:`\therefore O'A \cdot OA = AB \cdot AC`. Hence :math:`OA^2 : AB \cdot AC :: OA^2 : O'A \cdot OA :: OA : O'A :: AD : AE`; but :math:`AD = s - a`, and :math:`AE = s`;

.. math::

   \text{therefore} \qquad OA^2 : AB \cdot AC :: (s - a) : s.

.. rubric:: Cor. 1.

.. math::

   \frac{OA^2}{bc} + \frac{OB^2}{ca} + \frac{OC^2}{ab} = 1.

.. math::

   \begin{aligned}
   \text{For} \qquad & \frac{OA^2}{bc} = \frac{s - a}{s}. \\
   \text{In like manner,} \qquad & \frac{OB^2}{ca} = \frac{s - b}{s}, \\
   \text{and} \qquad & \frac{OC^2}{ab} = \frac{s - c}{s};
   \end{aligned}

therefore, by addition,

.. math::

   \frac{OA^2}{bc} + \frac{OB^2}{ca} + \frac{OC^2}{ab} = 1.

.. rubric:: Cor. 2.

If :math:`O', O'', O'''` be the centres of the escribed circles,

.. math::

   \frac{O'B^2}{ca} + \frac{O'C^2}{ab} - \frac{O'A^2}{bc} = -1, \text{ \&c.}

.. rubric:: Prop. 11.

.. enunciation::

   *If* :math:`r, R` *be the radii of the inscribed and circumscribed circles of a plane triangle,* :math:`\delta` *the distance between their centres; then*

   .. math::

      \frac{r}{R + \delta} + \frac{r}{R - \delta} = 1.

**Dem.**—Let :math:`O, P` be the centres of the :math:`\odot\text{s}`. Join :math:`CP`, and let it meet the circumscribed :math:`\odot` in :math:`D`. Join :math:`DO`, and produce to meet the circumscribed :math:`\odot` in :math:`E`. Join :math:`EB, OP, PF, PB, BD`. Since :math:`P` is the centre of the inscribed :math:`\odot`, :math:`CP` bisects the :math:`\angle ACB`; :math:`\therefore` the arc :math:`AD =` the arc :math:`DB`. Hence the :math:`\angle ABD = DCB` :just:`(III., 21) <euclid:iii.21>`; and because :math:`PB` bisects the :math:`\angle ABC`, the :math:`\angle PBA = PBC`; :math:`\therefore` the :math:`\angle PBD = PCB + PBC = DPB`; :math:`\therefore DP = DB`.

Again, the :math:`\triangle\text{s}` :math:`DEB, PCF` are equiangular; because the angles :math:`DEB` and :math:`PCF` are equal, being in the same segment, and the angles :math:`DBE` and :math:`PFC` are right. Hence :math:`DE : DB :: CP : PF` :just:`(iv.) <euclid:vi.4>`; :math:`\therefore DE \cdot PF = DB \cdot PC = DP \cdot PC`.

Now, since the triangle :math:`OCD` is isosceles, :math:`DP \cdot PC = OC^2 - OP^2` (II., I.);

.. math::

   \begin{aligned}
   \text{therefore} \qquad & DE \cdot PF = OC^2 - OP^2; \\
   \text{that is,} \qquad & 2Rr = R^2 - \delta^2; \\
   \text{therefore} \qquad & \frac{r}{R - \delta} + \frac{r}{R + \delta} = 1.
   \end{aligned}

.. rubric:: Cor. 1.

If :math:`r', r'', r'''` denote the radii of the escribed :math:`\odot\text{s}`, and :math:`\delta', \delta'', \delta'''` the distances of their centres from the centre of the circumscribed :math:`\odot`, we get in like manner

.. math::

   \frac{r'}{R - \delta'} + \frac{r'}{R + \delta'} = -1, \text{ \&c.}

.. rubric:: Cor. 2.

If :math:`O'T', O''T'', O'''T'''` be the tangents from the points :math:`O', O'', O'''` to the circumscribed :math:`\odot`; then

.. math::

   2Rr' = O'T'^2, \text{ \&c.}

.. rubric:: Cor. 3.

If through :math:`O` we describe a :math:`\odot`, touching the circumscribed :math:`\odot`, and touching the diameter of it, which passes through :math:`P`, this :math:`\odot` will be equal to the inscribed :math:`\odot`; and similar Propositions hold for circles passing through the points :math:`O', O'', O'''`.

.. rubric:: Prop. 12.

.. enunciation::

   *If two triangles be such that the lines joining corresponding vertices are concurrent, then the points of intersection of the corresponding sides are collinear.*

Let :math:`ABC, A'B'C'` be the two :math:`\triangle\text{s}`, having the lines joining their corresponding vertices meeting in a point :math:`O`: it is required to prove that the three points :math:`X, Y, Z`, which are the intersections of corresponding sides, are collinear.

**Dem.**—From :math:`A, B, C` let fall three pairs of :math:`\perp\text{s}` on the sides of the :math:`\triangle A'B'C'`; and from :math:`O` let fall three :math:`\perp\text{s}` :math:`p', p'', p'''` on the sides :math:`B'C', C'A', A'B'`.

Now we have, from *Cor.*, Prop. 3,

.. math::

   \frac{AP}{AP'} = \frac{p'''}{p''}, \quad \frac{BQ}{BQ'} = \frac{p'}{p'''}, \quad \frac{CR}{CR'} = \frac{p''}{p'}.

Hence the product of the ratios,

.. math::

   \frac{AP}{AP'}, \quad \frac{BQ}{BQ'}, \quad \frac{CR}{CR'} = \text{unity}.

Again we have, independent of sign, :math:`\text{(IV.)}`

.. math::

   \frac{AZ}{ZB} = \frac{AP}{BQ'}, \quad \frac{BX}{XC} = \frac{BQ}{CR'}, \quad \frac{CY}{AY} = \frac{CR}{AP'}.

Hence the product of the three ratios

.. math::

   \frac{AZ}{ZB}, \quad \frac{BX}{XC}, \quad \frac{CY}{YA}

is equal to the product of the three ratios

.. math::

   \frac{AP}{BQ'}, \quad \frac{BQ}{CR'}, \quad \frac{CR}{AP'};

and, therefore, equal to unity. Hence, by *Cor.*, Prop. 4, the points :math:`X, Y, Z` are collinear.

.. rubric:: Cor.

If two :math:`\triangle\text{s}` be such that the points of intersection of corresponding sides are collinear, then the lines joining corresponding vertices are concurrent.

.. rubric:: Observation.

Triangles whose corresponding vertices lie on concurrent lines have received different names from geometers. Salmon and Poncelet call such triangles *homologous*. These writers call the point :math:`O` the *centre of homology*; and the line :math:`XYZ` the *axis of homology*. Townsend and Clebsch call them triangles in *perspective*; and the point :math:`O`, and the line :math:`XYZ` the *centre* and the *axis of perspective*.

.. rubric:: Prop. 13.

.. enunciation::

   *When three triangles are two by two in perspective, and have the same axis of perspective, their three centres of perspective are collinear.*

Let :math:`abc, a'b'c', a''b''c''` be the three :math:`\triangle\text{s}` whose corresponding sides are concurrent in the collinear points :math:`A, B, C`. Now let us consider the two :math:`\triangle\text{s}` :math:`aa'a''`, :math:`bb'b''`, formed by joining the corresponding vertices :math:`a, a', a''`, :math:`b, b', b''`, and we see that the lines :math:`ab, a'b', a''b''` joining corresponding vertices are concurrent, their centre of perspective being :math:`C`. Hence the intersections of their corresponding sides are collinear; but the intersections of the corresponding sides of these :math:`\triangle\text{s}` are the centres of perspective of the :math:`\triangle\text{s}` :math:`abc, a'b'c', a''b''c''`. Hence the Proposition is proved.

.. rubric:: Cor.

The three :math:`\triangle\text{s}` :math:`aa'a''`, :math:`bb'b''`, :math:`cc'c''` have the same axis of perspective; and their centres of perspective are the points :math:`A, B, C`. Hence the centres of perspective of this triad of :math:`\triangle\text{s}` lie on the axis of perspective of the system :math:`abc, a'b'c', a''b''c''`, and conversely.

.. rubric:: Prop. 14.

.. enunciation::

   *When three triangles which are two by two in perspective have the same centre of homology, their three axes of homology are concurrent.*

Let :math:`abc, a'b'c', a''b''c''` be three :math:`\triangle\text{s}`, having the point :math:`O` as a common centre of perspective. Now, let us consider the two :math:`\triangle\text{s}` formed by the two systems of lines :math:`ab, a'b', a''b''`; and :math:`ac, a'c', a''c''`; these two :math:`\triangle\text{s}` are in perspective, the line :math:`Oaa'a''` being their axis of perspective. Hence the line joining their corresponding vertices are concurrent, which proves the Proposition.

.. rubric:: Cor.

The two systems of :math:`\triangle\text{s}`, viz., that formed by the lines :math:`ab, a'b', a''b''`; :math:`bc, b'c', b''c''`; :math:`ca, c'a', c''a''`; and the system :math:`abc, a'b'c', a''b''c''`, have corresponding properties—namely, the three axes of perspective of either system meet in the centre of perspective of the other system.

.. rubric:: Prop. 15.

We shall conclude this section with the solution of a few Problems:—

.. rubric:: (1).

.. enunciation::

   *To describe a rectangle of given area, whose four sides shall pass through four given points.*

**Analysis.**—Let :math:`ABCD` be the required rectangle; :math:`E, F, G, H` the four given points. Through :math:`E` draw :math:`EI \parallel` to :math:`AD`; and through :math:`H` draw :math:`HJ \parallel` to :math:`AB`, and :math:`HO \perp` to :math:`EG`; and draw :math:`JK \perp` to :math:`HO` produced.

Now it is evident that the :math:`\triangle\text{s}` :math:`EIG, JHK`, are equiangular; :math:`\therefore` the rectangle :math:`EI \cdot JH = EG \cdot HK`; but :math:`EI \cdot JH =` area of rectangle, and is given; :math:`\therefore` the rectangle :math:`EG \cdot HK` is given, and :math:`EG` is given; :math:`\therefore HK` is given. Hence the line :math:`KJ` is given in position; and since the angle :math:`FJH` is right, the semicircle described on :math:`HF` will pass through :math:`J`, and is given in position. Hence the point :math:`J`, being the intersection of a given line and a given :math:`\odot`, is given in position; therefore the line :math:`FJ` is given in position.

.. rubric:: (2).

.. enunciation::

   *Given the base of a triangle, the perpendicular, and the sum of the sides, to construct it.*

**Analysis.**—Let :math:`ABC` be the :math:`\triangle`, :math:`CP` the :math:`\perp`; and let :math:`DE` be the diameter of the circumscribed :math:`\odot`, which is :math:`\perp` to :math:`AB`; draw :math:`CH \parallel` to :math:`AB`.

Now the rectangle :math:`DH \cdot EG` is equal to the square of half sum of the sides (IV., 8); :math:`\therefore DH \cdot EG` is given; and :math:`DG \cdot GE =` square of :math:`GB`, and is given. Hence the ratio of :math:`DH \cdot GE : DG \cdot GE` is given; :math:`\therefore` the ratio of :math:`DH : DG` is given. Hence the ratio of :math:`GH : DG` is given; but :math:`GH` is :math:`=` to the :math:`\perp`, and is given; hence :math:`DG` is given; then, if :math:`AB` be given in position, the point :math:`D` is given; :math:`\therefore` the :math:`\odot ADB` is given in position, and :math:`CH` at a given distance from :math:`AB` is given in position. Hence the point :math:`C` is given in position.

The method of construction derived from this analysis is evident.

.. rubric:: Cor.

If the base, the perpendicular, and the difference of the sides be given, a slight modification of the foregoing analysis will give the solution.

.. rubric:: (3).

.. enunciation::

   *Given the base of a triangle, the vertical angle, and the bisector of the vertical angle, to construct the triangle.*

**Analysis.**—Let :math:`ABC` be the required :math:`\triangle`, and let the base :math:`AB` be given in position; then, since :math:`AB` is given in position and magnitude, and the :math:`\angle ACB` is given in magnitude, the circumscribed :math:`\odot` is given in position. Let :math:`CD`, the bisector of the vertical :math:`\angle`, meet the circumscribed :math:`\odot` in :math:`E`, then :math:`E` is a given point. Hence :math:`EB` is given in magnitude.

Now :math:`ED \cdot EC = EB^2` (III., 20, *Cor.* 2); :math:`\therefore` the rectangle :math:`ED \cdot EC` is given, and :math:`CD` is given (Hyp.). Hence :math:`ED, EC` are each given, and the :math:`\odot` described from :math:`E` as centre, with :math:`EC` as radius, is given in position. Hence the point :math:`C` is given, and the method of construction is evident.

.. rubric:: Cor.

From the foregoing we may infer the method of solving the Problem: Given the base, vertical angle, and external bisector of the vertical angle.

.. rubric:: (4).

.. enunciation::

   *Given the base of a triangle, the difference of the base angles, and the difference of the sides, to construct it.*

**Analysis.**—Let :math:`ABC` be the required :math:`\triangle`; then the rectangle :math:`EF \cdot GD =` the square of half the difference of the sides (IV., 8); :math:`\therefore EF \cdot GD` is given; and :math:`EF \cdot FD = FB^2` is given. Hence the ratio of :math:`EF \cdot GD : EF \cdot FD` is given. Hence the ratio of :math:`FD : GD` is given.

Again, the :math:`\angle CED =` half the difference of the base :math:`\angle\text{s}`, and is given; and :math:`DCE` is a right :math:`\angle`; :math:`\therefore \triangle DCE` is given in species, and :math:`CGD` is equiangular to :math:`DCE`; :math:`\therefore CGD` is given in species; :math:`\therefore` the ratios of :math:`GD : DC` and of :math:`DC : DE` are given. Hence the ratio of :math:`FD : DE` is given; therefore the ratio of :math:`DF : FE` is given, and their rectangle is given. Hence :math:`DF` and :math:`FE` are each given. Hence the Proposition is solved.

.. rubric:: Cor.

In a like manner we may solve the Problem: Given the base, the difference of the base angles, and the sum of the sides to construct the triangle.

.. rubric:: (5).

.. enunciation::

   *To construct a quadrilateral of given species whose four sides shall pass through four given points.*

**Analysis.**—Let :math:`ABCD` be the required quadrilateral, :math:`P, Q, R, S` the four given points. Let :math:`E, F` be the extremities of the third diagonal. Now, let us consider the :math:`\triangle ADF`; it is evidently given in species, and :math:`PQR` is an inscribed triangle given in species. Hence, if :math:`M` be the point of intersection of circles described about the :math:`\triangle\text{s}` :math:`PAQ, QDR`, the :math:`\triangle MAD` is given in species.—See Demonstration of (III., 17).

In like manner, if :math:`N` be the point of intersection of the :math:`\odot\text{s}` about the :math:`\triangle\text{s}` :math:`QAP, PBS`, the :math:`\triangle ABN` is given in species. Hence the ratios :math:`AM : AD` and :math:`AN : AB` are given; but the ratio of :math:`AB` to :math:`AD` is given, because the figure :math:`ABCD` is given in species. Hence the ratio of :math:`AM : AN` is given; and :math:`M, N` are given points; therefore the locus of :math:`A` is a circle (7); and where this circle intersects the circle :math:`PAQ` is a given point. Hence :math:`A` is given.

.. rubric:: Cor.

A suitable modification of the foregoing, and making use of (III., 16), will enable us to solve the cognate Problem—To describe a quadrilateral of given species whose four vertices shall be on four given lines.

.. rubric:: (6).

.. enunciation::

   *Given the base of a triangle, the difference of the base angles, and the rectangle of the sides, construct it.*

.. rubric:: (7).

.. enunciation::

   *Given the base of a triangle, the vertical angle, and the ratio of the sum of the sides to the altitude: construct it.*

----
