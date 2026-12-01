:title: Book IV, Section I: Additional Propositions (1888 English)
:tracks: English: index | Summary: summary | Notes: notes
:excerpt: Incircle and excircle contact segments, Heron's area formula, regular-polygon squared-distance sums, the Nine-Points Circle, and Casey's orthogonal-inversion proof of Feuerbach's theorem.
:card_image: sequel_to_euclid/book_04/0083.g1.svg
:layout: book
:canonical_id: Book IV, Section I
:order: 1
:folio: 0079
:folios: 0079, 0080, 0081, 0082, 0083, 0084, 0085, 0086, 0087, 0088, 0089

.. _casey-book-04-sec-01:
.. _casey-book-04-sec-01-en:
.. _unit-1-nine-points:

Book IV, Section I: Additional Propositions
===========================================

.. rubric:: *A Sequel to the First Six Books of the Elements of Euclid* (5th ed., 1888, pp. 53–63)

.. rubric:: Prop. 1.

.. enunciation::

   If a circle be inscribed in a triangle, the distances from the angular points of the triangle to the points of contact on the sides are respectively equal to the remainders that are left, when the lengths of the sides are taken separately from their half sum.

.. picture:: ../0079.g1.svg
   :alt: Triangle ABC with inscribed circle centred at O touching sides BC, CA, AB at D, E, F (Prop. 1)

**Dem.**—Let :math:`ABC` be the :math:`\triangle`, :math:`D`, :math:`E`, :math:`F`, the points of contact. Now, since the tangents from an external point are equal, we have :math:`AE = AF`, :math:`BD = BF`, :math:`CD = CE`. Hence :math:`AE + BC = AB + CE =` half sum of the three sides :math:`BC`, :math:`CA`, :math:`AB`; and denoting these sides by the letters :math:`a`, :math:`b`, :math:`c`, respectively, and half their sum by :math:`s`, we have

.. math::

   \begin{aligned}
   & AE + a = s \\
   \text{therefore}\qquad & AE = s - a. \\
   \text{In like manner}\qquad & BD = s - b;\quad CE = s - c.
   \end{aligned}

*Cor. 1.*—If :math:`r` denote the radius of the inscribed :math:`\odot`, the area of the triangle :math:`= rs`.

For, let :math:`O` be the centre of the inscribed :math:`\odot`, then we have

.. math::

   \begin{aligned}
   & BC \cdot r = 2\triangle BOC, \\
   & CA \cdot r = 2\triangle COA, \\
   & AB \cdot r = 2\triangle AOB; \\
   \text{therefore}\qquad & (BC + CA + AB)r = 2\triangle ABC;
   \end{aligned}

.. math::

   \begin{aligned}
   \text{that is,}\qquad & 2sr = 2\triangle ABC; \\
   \text{therefore}\qquad & sr = \triangle ABC. & (\alpha)
   \end{aligned}

*Cor. 2.*—If the :math:`\odot` touch the side :math:`BC` externally, and the sides :math:`AB`, :math:`AC` produced; that is, if it be an escribed :math:`\odot`, and if the points of contact be denoted by :math:`D'`, :math:`E'`, :math:`F'`, it may be proved in the same manner that :math:`AE' = AF' = s`; :math:`BD' = BF' = s - c`; :math:`CD' = CE' = s - b`.

These Propositions, though simple, are very important.

*Cor. 3.*—If :math:`r'` denote the radius of the escribed :math:`\odot`, which touches the side :math:`BC` (:math:`a`) externally,

.. math::

   r'(s - a) = \triangle ABC.

.. math::

   \begin{aligned}
   \textbf{Dem.}\text{—}\qquad & E'O' \cdot AC = 2\triangle AO'C; \\
   \text{that is}\qquad & r' \cdot b = 2\triangle AO'C. \\
   \text{In like manner}\qquad & r' \cdot c = 2\triangle AO'B, \\
   \text{and}\qquad & r' \cdot a = 2\triangle BO'C. \\
   \text{Hence}\qquad & r'(b + c - a) = 2\triangle ABC; \\
   \text{that is}\qquad & r' \cdot 2(s - a) = 2\triangle ABC; \\
   \text{therefore}\qquad & r' \cdot (s - a) = \triangle ABC. & (\beta)
   \end{aligned}

*Cor. 4.*—*The rectangle* :math:`r \cdot r' = (s - b)(s - c)`.

**Dem.**—Since :math:`CO` bisects the :math:`\angle ACB`, and :math:`CO'` bisects the :math:`\angle BCE'`, :math:`CO` is at right :math:`\angle\text{s}` to :math:`CO'`; :math:`\therefore` the :math:`\angle ECO + E'CO' =` a right :math:`\angle`; and :math:`\angle ECO + COE =` one right :math:`\angle`; :math:`\therefore E'CO' = COE`. Hence the :math:`\triangle\text{s}` :math:`E'CO'`, :math:`EOC` are equiangular; and, therefore,

.. math::

   \begin{aligned}
   & E'O' \cdot EO = E'C \cdot CE; & \text{(III. 9.)} \\
   \text{that is}\qquad & r \cdot r' = (s - b)(s - c). & (\gamma)
   \end{aligned}

*Cor. 5.*—If we denote the area of the :math:`\triangle ABC` by :math:`N`, we shall have

.. math::

   N = \sqrt{s(s - a)(s - b)(s - c)}.

For, by equations :math:`(\alpha)` and :math:`(\beta)`, we have

.. math::

   rs = N,\quad \text{and}\quad r'(s - a) = N.

Therefore, multiplying and substituting from :math:`(\gamma)`, we get

.. math::

   \begin{aligned}
   & N^2 = s(s - a)(s - b)(s - c); \\
   \text{therefore}\qquad & N = \sqrt{s(s - a)(s - b)(s - c)}.
   \end{aligned}

*Cor. 6.*—:math:`N = \sqrt{r \cdot r' \cdot r'' \cdot r'''}`;

where :math:`r''`, :math:`r'''` denote the radii of the escribed circles, which touch the sides :math:`b`, :math:`c`, externally.

*Cor. 7.*—If the :math:`\triangle ABC` be right-angled, having the angle :math:`C` right,

.. math::

   r = s - c;\quad r' = s - b;\quad r'' = s - a;\quad r''' = s.

.. rubric:: Prop. 2.

.. enunciation::

   If from any point perpendiculars be let fall on the sides of a regular polygon of :math:`n` sides, their sum is equal to :math:`n` times the radius of the inscribed circle.

**Dem.**—Let the given polygon be, say a pentagon :math:`ABCDE`, and :math:`P` the given point, and the :math:`\perp\text{s}` from :math:`P` on the sides :math:`AB`, :math:`BC`, &c., be denoted by :math:`p_1`, :math:`p_2`, :math:`p_3`, &c., and let the common length of the sides of the polygon be :math:`s`; then

.. math::

   \begin{aligned}
   2\triangle APB &= s p_1; \\
   2\triangle BPC &= s p_2; \\
   2\triangle CPD &= s p_3; \\
   \text{\&c.,}\quad & \text{\&c.;}
   \end{aligned}

therefore, by addition, twice the pentagon

.. math::

   = s(p_1 + p_2 + p_3 + p_4 + p_5).

Again, if we suppose :math:`O` to be the centre of the inscribed circle, and :math:`R` its radius, we get, evidently,

.. math::

   2\triangle AOB = Rs;

but the pentagon :math:`= 5\triangle AOB`; therefore

.. math::

   \begin{aligned}
   & \text{twice pentagon} = 5Rs; \\
   \text{therefore}\qquad & s(p_1 + p_2 + p_3 + p_4 + p_5) = 5Rs. \\
   \text{Hence}\qquad & p_1 + p_2 + p_3 + p_4 + p_5 = 5R.
   \end{aligned}

.. rubric:: Prop. 3.

.. enunciation::

   If a regular polygon of :math:`n` sides be described about a circle, the sum of the perpendiculars from the points of contact on any tangent to the circle equal :math:`nR`.

**Dem.**—Let :math:`A`, :math:`B`, :math:`C`, :math:`D`, :math:`E`, &c., be the points of contact of the sides of the polygon with the :math:`\odot`, :math:`L` any tangent to the :math:`\odot`, and :math:`P` its point of contact. Now, the :math:`\perp\text{s}` from the points :math:`A`, :math:`B`, :math:`C`, &c., on :math:`L`, are respectively equal to the :math:`\perp\text{s}` from :math:`P` on the tangents at the same points; but the sum of the :math:`\perp\text{s}` from :math:`P` on the tangents at the points :math:`A`, :math:`B`, :math:`C`, &c., :math:`= nR` (2). Hence the sum of the :math:`\perp\text{s}` from the points :math:`A`, :math:`B`, :math:`C`, &c., on :math:`L = nR`.

*Cor. 1.*—The sum of the :math:`\perp\text{s}` from the angular points of an inscribed polygon of :math:`n` sides upon any line equal :math:`n` times the :math:`\perp` from the centre on the same line.

*Cor. 2.*—The centre of mean position of the angular points of a regular polygon is the centre of its circumscribed circle.

For, since there are :math:`n` points, the sum of the :math:`\perp\text{s}` from these points on any line equal :math:`n` times the :math:`\perp` from their centre of mean position on the line (I., 17); therefore the :math:`\perp` from the centre of the circumscribed :math:`\odot` on any line is equal to the :math:`\perp` from the centre of mean position on the same line; and, consequently, these centres must coincide.

*Cor. 3.*—The sum of the :math:`\perp\text{s}` from the angular points of an inscribed polygon on any diameter is zero; or, in other words, the sum of the :math:`\perp\text{s}` on one side of the diameter is equal to the sum of the :math:`\perp\text{s}` on the other side.

.. rubric:: Prop. 4.

.. enunciation::

   If a regular polygon of :math:`n` sides be inscribed in a circle, whose radius is :math:`R`, and if :math:`P` be any point whose distance from the centre of the circle is :math:`R'`, then the sum of the squares of all the lines from :math:`P` to the angular points of the polygon is equal to :math:`n(R^2 + R'^2)`.

**Dem.**—Let :math:`O` be the centre of the :math:`\odot`, then :math:`O` is the mean centre of the angular points; hence (II., 10) the sum of the squares of the lines drawn from :math:`P` to the angular points exceeds the sum of the squares of the lines drawn from :math:`O` by :math:`n OP^2`, that is by :math:`n R'^2`; but all the lines drawn from :math:`O` to the angular points are equal to one another, each being the radius. Hence the sum of their squares is :math:`n R^2`. Hence the Proposition is proved.

*Cor. 1.*—If the point :math:`P` be in the circumference of the :math:`\odot`, we have the following theorem:—*The sum of the squares of the lines drawn from any point in the circumference of a circle to the angular points of an inscribed polygon is equal to* :math:`2nR^2`.

The following is an independent proof of this theorem:—It is seen at once, if we denote the :math:`\perp\text{s}` from the angular points on the tangent at :math:`P` by :math:`p_1`, :math:`p_2`, &c., that

.. math::

   \begin{aligned}
   2R \cdot p_1 &= AP^2; \\
   2R \cdot p_2 &= BP^2; \\
   2R \cdot p_3 &= CP^2,\ \text{\&c.}
   \end{aligned}

Hence

.. math::

   \begin{aligned}
   & 2R(p_1 + p_2 + p_3 + \text{\&c.}) = AP^2 + BP^2 + CP^2,\ \text{\&c.}; \\
   \text{or}\qquad & 2R \cdot nR = AP^2 + BP^2 + CP^2,\ \text{\&c.};
   \end{aligned}

therefore the sum of the squares of all the lines from :math:`P = 2nR^2`.

*Cor. 2.*—The sum of the squares of all the lines of connexion of the angular points of a regular polygon of :math:`n` sides, inscribed in a :math:`\odot` whose radius is :math:`R`, is :math:`n^2 R^2`.

This follows from supposing the point :math:`P` to coincide with each angular point in succession, and adding all the results, and taking half, because each line occurs twice.

.. rubric:: Prop. 5.

.. enunciation::

   If :math:`O` be the point of intersection of the three perpendiculars :math:`AD`, :math:`BE`, :math:`CF` of a triangle :math:`ABC`, and if :math:`G`, :math:`H`, :math:`I` be the middle points of the sides of the triangle, and :math:`K`, :math:`L`, :math:`M` the middle points of the lines :math:`OA`, :math:`OB`, :math:`OC`; then the nine points :math:`D`, :math:`E`, :math:`F`; :math:`G`, :math:`H`, :math:`I`; :math:`K`, :math:`L`, :math:`M`, are in the circumference of a circle.

.. picture:: ../0083.g1.svg
   :alt: Triangle ABC with Euler line and Nine-Points Circle through altitude feet, side midpoints, and Euler points (Prop. 5)

**Dem.**—Join :math:`HK`, :math:`HG`, :math:`IK`, :math:`IG`; then, because :math:`AO` is bisected in :math:`K`, and :math:`AC` in :math:`H`, :math:`HK` is :math:`\parallel` to :math:`CO`. In like manner, :math:`HG` is :math:`\parallel` to :math:`AB`. Hence the :math:`\angle GHK` is equal to the :math:`\angle` between :math:`CO` and :math:`AB`; :math:`\therefore` it is a right :math:`\angle`; consequently, the :math:`\odot` described on :math:`GK` as diameter passes through :math:`H`. In like manner, it passes through :math:`I`; and since the :math:`\angle KDG` is right, it passes through :math:`D`; :math:`\therefore` the circle through the three points :math:`G`, :math:`H`, :math:`I`, passes through the two points :math:`D`, :math:`K`. In like manner, it may be proved that it passes through the pairs of points :math:`E`, :math:`L`; :math:`F`, :math:`M`. Hence it passes through the nine points.

.. picture:: ../0084.g1.svg
   :alt: Triangle ABC with altitudes AD, BE, CF meeting at orthocentre O and Nine-Points Circle through D, E, F, G, H, I, K, L, M (Prop. 5)

**Def.**—*The circle through the middle points of the sides of a triangle is called, on account of the property we have just proved, "The Nine-points Circle of the Triangle."*

.. rubric:: Prop. 6.

.. enunciation::

   To draw the fourth common tangent to the two escribed circles of a plane triangle, which touch the base produced, without describing those circles.

**Con.**—From :math:`B`, one of the extremities of the base, let fall a :math:`\perp BG` on the external bisector :math:`AI` of the vertical :math:`\angle` of the :math:`\triangle ABC`; produce :math:`BG` and :math:`AI` to meet the sides :math:`CA`, :math:`CB` of the :math:`\triangle` in the points :math:`H` and :math:`I`; then the line joining the points :math:`H` and :math:`I` is the fourth common tangent.

**Dem.**—The :math:`\triangle\text{s}` :math:`BGA`, :math:`HGA` have the side :math:`AG` common, and the :math:`\angle\text{s}` adjacent to this side in the two :math:`\triangle\text{s}` equal each to each; hence :math:`AH = AB`. Again the :math:`\triangle\text{s}` :math:`AHI`, :math:`ABI` have the sides :math:`AH`, :math:`AI` and the included :math:`\angle` in the one equal to the two sides :math:`AB`, :math:`AI` and the included :math:`\angle` in the other; :math:`\therefore` the :math:`\angle HIA = BIA`.

Now, bisect the :math:`\angle ABI` by the line :math:`BO`, and it is evident, by letting fall :math:`\perp\text{s}` on the four sides of the quadrilateral :math:`ABIH` from the point :math:`O`, that the four :math:`\perp\text{s}` are equal to one another. Hence the :math:`\odot`, having :math:`O` as centre, and any of these :math:`\perp\text{s}` as radius, will be inscribed in the quadrilateral; :math:`\therefore HI` is a tangent to the escribed :math:`\odot`, which touches :math:`AB` externally. In like manner, it may be proved that :math:`HI` touches the escribed :math:`\odot`, which touches :math:`AC` externally. Hence :math:`HI` is the fourth common tangent to these two circles.

*Cor. 1.*—If :math:`D` be the middle point of the base :math:`BC`, the :math:`\odot`, whose centre is :math:`D` and whose radius is :math:`DG`, is orthogonal to the two escribed :math:`\odot\text{s}` which touch :math:`BC` produced.

For, let :math:`P` be the point of contact of the escribed :math:`\odot`, which touches :math:`AB` externally, then

.. math::

   PD = CP - CD = \frac{1}{2}(a + b + c) - \frac{1}{2}a = \frac{1}{2}(b + c);

and since :math:`BH` is bisected in :math:`G`, and :math:`BC` in :math:`D`,

.. math::

   DG = \frac{1}{2}CH = \frac{1}{2}(AB + AC) = \frac{1}{2}(b + c);

therefore the :math:`\odot`, whose centre is :math:`D` and radius :math:`DG`, will cut orthogonally the :math:`\odot` which touches at :math:`P`.

*Cor. 2.*—Let :math:`DG` cut :math:`AB` in :math:`M`, and :math:`HI` in :math:`K`, and from :math:`A` let fall the :math:`\perp AL`, then the quadrilateral :math:`LMKI` is inscribed in a circle.

For, since the :math:`\angle\text{s}` :math:`ALB`, :math:`AGB` are right, :math:`ALBG` is a quadrilateral in a :math:`\odot`, and :math:`M` is the centre of the :math:`\odot`; :math:`\therefore ML = MB`, and :math:`\angle MLB = MBL`. Again, :math:`\angle MKI = AHI = ABI`; :math:`\therefore MKI + MLI = ABI + MBL =` two right :math:`\angle\text{s}`. Hence :math:`MKIL` is a quadrilateral inscribed in a circle.

.. rubric:: Prop. 7.

.. enunciation::

   The "Nine-points Circle" is the inverse of the fourth common tangent to the two escribed circles which touch the base produced, with respect to the circle whose centre is at the middle point of the base, and which cuts these circles orthogonally.

**Dem.**—The :math:`\angle DML` (see fig., last Prop.) :math:`=` twice :math:`DGL` :just:`(III. xx.) <euclid:iii.20>`; and the :math:`\angle HIL =` twice :math:`AIL`; but :math:`DML = HIL`, since :math:`MKIL` is a quadrilateral in a :math:`\odot`; :math:`\therefore` the :math:`\angle DGL = GIL`. Hence, if a :math:`\odot` be described about the :math:`\triangle GIL` it will touch the line :math:`GD` :just:`(III. xxxii.) <euclid:iii.32>`; :math:`\therefore DL \cdot DI = DG^2`; :math:`\therefore` the point :math:`L` is the inverse of the point :math:`I`, with respect to the :math:`\odot` whose centre is :math:`D` and radius :math:`DG`. Again, since :math:`MKIL` is a quadrilateral in a :math:`\odot`, :math:`DM \cdot DK = DL \cdot DI`, and, :math:`\therefore = DG^2`. Hence the point :math:`M` is the inverse of :math:`K`, and :math:`\therefore` the :math:`\odot` described through the points :math:`DLM` is the inverse of the line :math:`HI` (III. 20); that is, the "Nine-points Circle" is the inverse of the fourth common tangent, with respect to the :math:`\odot` whose centre is the middle point of the base, and whose radius is equal to half the sum of the two remaining sides.

*Cor. 1.*—In like manner, it may be proved that the "Nine-points Circle" is the inverse of the fourth common tangent to the inscribed :math:`\odot` and the escribed :math:`\odot`, which touches the base externally, with respect to the :math:`\odot` whose centre is the middle point of the base, and whose radius is :math:`=` to half the difference of the remaining sides.

*Cor. 2.*—The "Nine-points Circle" touches the inscribed and the escribed circles of the triangle.

For, since it is the inverse of the fourth common tangent to the two escribed :math:`\odot\text{s}` which touch the base produced, with respect to the :math:`\odot` whose centre is :math:`D`, and which cuts these :math:`\odot\text{s}` orthogonally; if we join :math:`D` to the points of contact of the fourth common tangent, the points where the joining lines meet these :math:`\odot\text{s}` again will be the inverses of the points of contact. Hence they will be common both to the "Nine-points Circle" and the escribed :math:`\odot\text{s}`; :math:`\therefore` the "Nine-points Circle" touches these escribed :math:`\odot\text{s}` in these points; and in a similar way the points of contact with the inscribed :math:`\odot` and the escribed :math:`\odot` which touch the base externally may be found.

*Cor. 3.*—Since the "Nine-points Circle" of a plane :math:`\triangle` is also the "Nine-points Circle" of each of the three :math:`\triangle\text{s}` into which it is divided by the lines drawn from the intersection of its :math:`\perp\text{s}` to the angular points, we see that the "Nine-points Circle" touches also the inscribed and escribed circles of each of these triangles.

.. rubric:: Prop. 8.

The following Propositions, in connexion with the circle described about a triangle, are very important:—

.. enunciation::

   (1). The lines which join the extremities of the diameter, which is perpendicular to the base of a triangle, to the vertical angle, are the internal and external bisectors of the vertical angle.

**Dem.**—Let :math:`DE` be the diameter :math:`\perp` to :math:`BC`. Join :math:`AD`, :math:`AE`. Produce :math:`AE` to meet :math:`CB` in :math:`I`. Now, from the construction, we have the arc :math:`CD =` the arc :math:`BD`. Hence the :math:`\angle CAD = DAB`; :math:`\therefore AD` is the internal bisector of the :math:`\angle CAB`. Again, since :math:`DE` is the diameter of the :math:`\odot`, the :math:`\angle DAE` is right; :math:`\therefore` the :math:`\angle DAE = DAH`; and from these, taking away the equal :math:`\angle\text{s}` :math:`CAD`, :math:`DAB`, we have the :math:`\angle CAE = BAH`; :math:`\therefore JAH = BAH`. Hence :math:`AH` is the external bisector.

.. enunciation::

   (2). If from :math:`D` a perpendicular be let fall on :math:`AC`, the segments :math:`AG`, :math:`GC` into which it divides :math:`AC` are respectively the half sum and the half difference of the sides :math:`AB`, :math:`AC`.

**Dem.**—Join :math:`CD`, :math:`GF`. Draw :math:`FH \parallel` to :math:`AC`. Since the :math:`\angle\text{s}` :math:`CGD`, :math:`CFD` are right, the figure :math:`CGFD` is a quadrilateral in a :math:`\odot`. Hence the :math:`\angle AGF = CDE` :just:`(III., xxii.) <euclid:iii.22>` :math:`= CAE` :just:`(III., xxi.) <euclid:iii.21>`; :math:`\therefore GF` is :math:`\parallel` to :math:`AE`. Hence :math:`AHFG` is a :math:`\Box`; and :math:`AG = FH = \frac{1}{2}` sum of :math:`AB`, :math:`AC` (I., 11, *Cor. 1*). Again, :math:`GC = AC - AG = AC - \frac{1}{2}(AB + AC) = \frac{1}{2}(AC - AB)`.

.. enunciation::

   (3). If from :math:`E` a perpendicular :math:`EG'` be drawn to :math:`AC`, :math:`CG'` and :math:`AG'` are respectively the half sum and the half difference of :math:`AC`, :math:`AB`.

This may be proved like the last.

.. enunciation::

   (4). Through :math:`A` draw :math:`AL` perpendicular to :math:`DE`. The rectangle :math:`DL \cdot EF` is equal to the square of half the sum of the sides :math:`AC`, :math:`AB`.

**Dem.**—The :math:`\triangle\text{s}` :math:`ALD`, :math:`EFI` have evidently the :math:`\angle\text{s}` at :math:`D` and :math:`I` equal, and the right :math:`\angle\text{s}` at :math:`L` and :math:`F` are equal. Hence the :math:`\triangle\text{s}` are equiangular; :math:`\therefore DL \cdot EF = AL \cdot FI = FK \cdot FI =` the square of half the sum of the sides (Prop. 7).

.. enunciation::

   (5). In like manner it may be proved that :math:`EL \cdot FD` is equal to the square of half the difference of :math:`AC`, :math:`AB`.

.. rubric:: Prop. 9.

.. enunciation::

   If :math:`a`, :math:`b`, :math:`c` denote, as in Prop. 1, the lengths of the sides of the triangle :math:`ABC`, then the centre of the inscribed circle will be the centre of mean position of its angular points for the system of multiples :math:`a`, :math:`b`, :math:`c`.

**Dem.**—Let :math:`O` be the centre of the inscribed :math:`\odot`. Join :math:`CO`; and on :math:`CO` produced let fall the :math:`\perp\text{s}` :math:`AL`, :math:`BM`. Now, the :math:`\triangle\text{s}` :math:`ACL`, :math:`BCM` have the :math:`\angle ACL = BCM`; and the :math:`\angle ALC = BMC`. Hence they are equiangular

.. math::

   \begin{aligned}
   \text{therefore}\qquad & BC \cdot AL = AC \cdot BM; & \text{(III. 9)} \\
   \text{or}\qquad & a \cdot AL = b \cdot BM. & (a)
   \end{aligned}

Now, if we introduce the signs :math:`+` and :math:`-`, since the :math:`\perp\text{s}` :math:`AL`, :math:`BM` fall on different sides of :math:`CL`, they must be affected with contrary signs; :math:`\therefore` the equation :math:`(a)` expresses that :math:`a` times the :math:`\perp` from :math:`A` on :math:`CO + b` times the :math:`\perp` from :math:`B` on :math:`CO = 0`; and since the :math:`\perp` from :math:`C` on :math:`CO` is evidently :math:`= 0`, we have the sum of :math:`a` times perpendicular from :math:`A`; :math:`b` times perpendicular from :math:`B`; :math:`c` times perpendicular from :math:`C`, on the line :math:`CO = 0`. Hence the line :math:`CO` passes through the centre of mean position for the system of multiples :math:`a`, :math:`b`, :math:`c`. In like manner, :math:`AO` passes through the centre of mean position. And since a point which lies on each of two lines must be their point of intersection, :math:`O` must be the centre of mean position for the system of multiples :math:`a`, :math:`b`, :math:`c`.

*Cor. 1.*—If :math:`O'`, :math:`O''`, :math:`O'''` be the centres of the escribed :math:`\odot\text{s}`, :math:`O'` is the centre of mean position for the system of multiples :math:`-a, +b, +c`; :math:`O''` for the system :math:`+a, -b, +c`: and :math:`O'''` for the system :math:`+a, +b, -c`.
