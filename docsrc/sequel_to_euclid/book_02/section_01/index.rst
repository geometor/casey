:title: Book II, Section I: Additional Propositions (1888 English)
:tracks: English: index | Summary: summary | Notes: notes
:excerpt: Quadratic segment identities extending Euclid's Book II: isosceles base-segment theorem, Apollonius's median theorem, Euler's quadrilateral identity, Stewart's theorem, and Leibniz's mean-centre moment theorem.
:card_image: sequel_to_euclid/book_02/0050.g1.svg
:layout: book
:canonical_id: Book II, Section I
:order: 1
:folio: 0047
:folios: 0047, 0048, 0049, 0050, 0051, 0052, 0053

.. _casey-book-02-sec-01:
.. _casey-book-02-sec-01-en:
.. _unit-1-book-ii:

Book II, Section I: Additional Propositions
===========================================

.. rubric:: *A Sequel to the First Six Books of the Elements of Euclid* (5th ed., 1888, pp. 21–27)

**Prop. 1.**—*If ABC be an isosceles triangle, whose equal sides are AC, BC; and if CD be a line drawn from C to any point D in the base AB; then* :math:`AD \cdot DB = BC^2 - CD^2`.

**Dem.**—Let fall the :math:`\perp` CE; then AB is bisected in E and divided unequally in D;

.. math::

   \begin{aligned}
   \text{therefore} \qquad & AD \cdot DB + ED^2 = EB^2; \\
   \text{adding to each side} \qquad & EC^2; \\
   \text{therefore} \qquad & AD \cdot DB + CD^2 = BC^2; \qquad \text{(I. xlvii.)} \\
   \text{therefore} \qquad & AD \cdot DB = BC^2 - CD^2.
   \end{aligned}

*Cor.*—If the point be in the base produced, we shall have :math:`AD \cdot BD = CD^2 - CB^2`. If we consider that DB changes its sign when D passes through B, we see that this case is included in the last.

**Prop. 2.**—*If ABC be any triangle, D the middle point of AB, then* :math:`AC^2 + BC^2 = 2AD^2 + 2DC^2`.

**Dem.**—Let fall the :math:`\perp` EC.

.. math::

   \begin{aligned}
   AC^2 &= AD^2 + DC^2 + 2AD \cdot DE; & \text{(xii.)} \\
   BC^2 &= BD^2 + DC^2 - 2DB \cdot DE. & \text{(xiii.)}
   \end{aligned}

Hence, by addition, since :math:`AD = DB`,

.. math::

   AC^2 + BC^2 = 2AD^2 + 2DC^2.

This is a simple case of a very general Prop., which we shall prove, on the properties of the centre of mean position for any system of points and any system of multiples. The :ref:`Props. ix. <euclid:ii.9>` and :ref:`x. <euclid:ii.10>` of the :ref:`Second Book <euclid:book-ii>` are particular cases of this Prop., viz., when the point C is in the line AB or the line AB produced.

*Cor.*—If the base of a :math:`\triangle` be given, both in magnitude and position, and the sum of the squares of the sides in magnitude, the locus of the vertex is a :math:`\odot`.

**Prop. 3.**—*The sum of the squares of the diagonals of a parallelogram is equal to the sum of the squares of its four sides.*

**Dem.**—Let ABCD be the :math:`\Box`. Draw :math:`CE \parallel` to BD; produce AD to meet CE.

Now, :math:`AD = BC` :just:`(xxxiv.) <euclid:i.34>`, and :math:`DE = BC`; :math:`\therefore AD = DE`; hence (2) :math:`AC^2 + CE^2 = 2AD^2 + 2DC^2`; but :math:`CE^2 = BD^2`; :math:`\therefore AC^2 + BD^2 = 2AD^2 + 2DC^2 =` sum of squares of the four sides of the parallelogram.

**Prop. 4.**—*The sum of the squares of the four sides of a quadrilateral is equal to the sum of the squares of its diagonals plus four times the square of the line joining the middle points of the diagonals.*

**Dem.**—Let ABCD be the quadrilateral, E, F the middle points of the diagonals.

.. math::

   \begin{aligned}
   \text{Now, in the } \triangle ABD,\quad & AB^2 + AD^2 = 2AF^2 + 2FB^2, & \text{(2)} \\
   \text{and in the } \triangle BCD,\quad & BC^2 + CD^2 = 2CF^2 + 2FB^2; & \text{(2)} \\
   \text{therefore}\quad & AB^2 + BC^2 + CD^2 + DA^2 = 2(AF^2 + CF^2) + 4FB^2 \\
   & \phantom{AB^2 + BC^2 + CD^2 + DA^2} = 4AE^2 + 4EF^2 + 4FB^2 = AC^2 + BD^2 + 4EF^2.
   \end{aligned}

**Prop. 5.**—*Three times the sum of the squares of the sides of a triangle is equal to four times the sum of the squares of the lines bisecting the sides of the triangle.*

**Dem.**—Let D, E, F be the middle points of the sides.

.. math::

   \begin{aligned}
   \text{Then}\qquad & AB^2 + AC^2 = 2BD^2 + 2DA^2; & \text{(2)} \\
   \text{therefore}\qquad & 2AB^2 + 2AC^2 = 4BD^2 + 4DA^2; \\
   \text{that is}\qquad & 2AB^2 + 2AC^2 = BC^2 + 4DA^2. \\
   \text{Similarly}\qquad & 2BC^2 + 2BA^2 = CA^2 + 4EB^2; \\
   \text{and}\qquad & 2CA^2 + 2CB^2 = AB^2 + 4FC^2. \\
   \text{Hence}\qquad & 3(AB^2 + BC^2 + CA^2) = 4(AD^2 + BE^2 + CF^2).
   \end{aligned}

*Cor.* If G be the point of intersection of the bisectors of the sides, :math:`3AG = 2AD`; hence :math:`9AG^2 = 4AD^2`;

.. math::

   \begin{aligned}
   \therefore\quad & 3(AB^2 + BC^2 + CA^2) = 9(AG^2 + BG^2 + CG^2); \\
   \therefore\quad & (AB^2 + BC^2 + CA^2) = 3(AG^2 + BG^2 + CG^2).
   \end{aligned}

**Prop. 6.**—*The rectangle contained by the sum and difference of two sides of a triangle is equal to twice the rectangle contained by the base, and the intercept between the middle point of the base and the foot of the perpendicular from the vertical angle on the base* (see Fig., Prop. 2).

Let CE be the :math:`\perp` and D the middle point of the base AB.

.. math::

   \begin{aligned}
   \text{Then}\qquad & AC^2 = AE^2 + EC^2, \\
   \text{and}\qquad & BC^2 = BE^2 + EC^2; \\
   \text{therefore,}\qquad & AC^2 - BC^2 = AE^2 - EB^2; \\
   \text{or}\qquad & (AC + BC)(AC - BC) = (AE + EB)(AE - EB). \\
   \text{Now,}\qquad & AE + EB = AB,\text{ and } AE - EB = 2ED; \\
   \text{therefore}\qquad & (AC + BC)(AC - BC) = 2AB \cdot ED.
   \end{aligned}

**Prop. 7.**—*If A, B, C, D be four points taken in order on a right line, then* :math:`AB \cdot CD + BC \cdot AD = AC \cdot BD`.

**Dem.**—Let :math:`AB = a`, :math:`BC = b`, :math:`CD = c`; then :math:`AB \cdot CD + BC \cdot AD = ac + b(a + b + c) = (a + b)(b + c) = AC \cdot BD`.

This theorem, which is due to Euler, is one of the most important in Elementary Geometry. It may be written in a more symmetrical form by making use of the convention regarding plus and minus: thus, since :math:`+ AC = - CA`, we get

.. math::

   AB \cdot CD + BC \cdot AD = - CA \cdot BD,

or

.. math::

   AB \cdot CD + BC \cdot AD + CA \cdot BD = 0.

**Prop. 8.**—*If perpendiculars be drawn from the angular points of a square to any line, the sum of the squares of the perpendiculars from one pair of opposite angles exceeds twice the rectangle of the perpendiculars from the other pair of opposite angles by the area of the square.*

**Dem.**—Let ABCD be the square, L the line; let fall the :math:`\perp\text{s}` AM, BN, CP, DQ, on L: through A draw :math:`EF \parallel` to L. Now, since the :math:`\angle BAD` is right, the sum of the :math:`\angle\text{s}` BAE, DAF = one right :math:`\angle`, and :math:`\therefore =` to the sum of the :math:`\angle\text{s}` BAE, ABE; :math:`\therefore \angle ABE = DAF`, and :math:`\angle E = F`, and :math:`AB = AD`; :math:`\therefore AE = DF`.

Again, put :math:`AM = a`, :math:`BE = b`, :math:`DF = c`. The four :math:`\perp\text{s}` can be expressed in terms of :math:`a`, :math:`b`, :math:`c`. For :math:`BN = a + b`, :math:`DQ = a + c`; and since O is the middle point both of AC and BD, we have :math:`BN + DQ = AM + CP`, each being :math:`=` twice the :math:`\perp` from O. Hence :math:`(a + b) + (a + c) = a + CP`;

.. math::

   \text{therefore}\qquad CP = (a + b + c).

.. math::

   \begin{aligned}
   \text{Now,}\qquad BN^2 + DQ^2 - 2AM \cdot CP &= (a + b)^2 + (a + c)^2 \\
   &\quad - 2a(a + b + c) = b^2 + c^2 = BE^2 + DF^2 \\
   &= BE^2 + EA^2 = BA^2 = \text{area of square.}
   \end{aligned}

**Prop. 9.**—*If the base AB of a triangle be divided in D, so that* :math:`m AD = n DB`; *then* :math:`m AC^2 + n BC^2 = m AD^2 + n BD^2 + (m + n) CD^2`.

.. picture:: ../0050.g1.svg
   :alt: Triangle ABC with base AB divided at D and altitude CE perpendicular to AB (Prop. 9, Stewart's Theorem)

**Dem.**—Let fall the :math:`\perp` CE; then

.. math::

   \begin{aligned}
   m AC^2 &= m(AD^2 + DC^2 + 2AD \cdot DE); & \text{(xii.)} \\
   n BC^2 &= n(BD^2 + DC^2 - 2DB \cdot DE). & \text{(xiii.)}
   \end{aligned}

Now, since :math:`m AD = n DB`, we have

.. math::

   m(2AD \cdot DE) = n(2DB \cdot DE).

Hence, by addition, the rectangles disappear, and we get

.. math::

   m AC^2 + n BC^2 = m AD^2 + n BD^2 + (m + n) CD^2.

*Cor.*—If the point D be in the line AB produced, and if :math:`m AD = n BD`, we shall have

.. math::

   m AC^2 - n BC^2 = m AD^2 - n DB^2 + (m - n) CD^2.

This case is included in the last, if we consider that DB changes sign when the point D passes through B.

**Prop. 10.**—*If A, B, C, D, &c., be any system of* :math:`n` *points, O their centre of mean position, P any other point, the sum of the squares of the distances of the points A, B, C, D, &c., from P exceeds the sum of the squares of their distances from O by* :math:`n OP^2`.

**Dem.**—For the sake of simplicity, let us take four points, A, B, C, D. The method of proof is perfectly general, and can be extended to any number of points. Let M be the middle point of AB; join MC, and divide it in NC, so that :math:`MN = \frac{1}{2} NC`; join ND, and divide in O, so that :math:`NO = \frac{1}{3} OD`; then O is the centre of mean position of the four points A, B, C, D.

Now, applying the theorem of the last article to the several :math:`\triangle\text{s}` APB, MPC, NPD, we have

.. math::

   \begin{aligned}
   AP^2 + BP^2 &= AM^2 + MB^2 + 2MP^2; \\
   2MP^2 + CP^2 &= 2MN^2 + NC^2 + 3NP^2; \\
   3NP^2 + DP^2 &= 3NO^2 + OD^2 + 4OP^2.
   \end{aligned}

Hence, by addition, and omitting terms that cancel on both sides, we get

.. math::

   \begin{aligned}
   AP^2 + BP^2 + CP^2 + DP^2 &= AM^2 + MB^2 \\
   &\quad + 2MN^2 + NC^2 + 3NO^2 + OD^2 + 4OP^2.
   \end{aligned}

Now, if the point P coincide with O, OP vanishes, and we have

.. math::

   \begin{aligned}
   & AO^2 + BO^2 + CO^2 + DO^2 = AM^2 + MB^2 \\
   & \qquad + 2MN^2 + NC^2 + 3NO^2 + OD^2; \\
   \text{therefore,}\quad & AP^2 + BP^2 + CP^2 + DP^2 \\
   \text{exceeds}\quad & AO^2 + BO^2 + CO^2 + DO^2 \text{ by } 4OP^2.
   \end{aligned}

*Cor.*—If O be the point of intersection of bisectors of the sides of a :math:`\triangle`, and P any other point; then

.. math::

   AP^2 + BP^2 + CP^2 = AO^2 + BO^2 + CO^2 + 3OP^2:

for the point of intersection of the bisectors of the sides is the centre of mean position.

**Prop. 11.**—*The last Proposition may be generalized thus: if A, B, C, D, &c., be any system of points, O their centre of mean position for any system of multiples* :math:`a, b, c, d,` *&c., then*

.. math::

   \begin{aligned}
   & a \cdot AP^2 + b \cdot BP^2 + c \cdot CP^2 + d \cdot DP^2,\ \text{\&c.}, \\
   \text{exceeds}\quad & a \cdot AO^2 + b \cdot BO^2 + c \cdot CO^2 + d \cdot DO^2,\ \text{\&c.}, \\
   \text{by}\quad & (a + b + c + d,\ \text{\&c.})\, OP^2.
   \end{aligned}

The foregoing proof may evidently be applied to this Proposition. The following is another proof from Townsend's *Modern Geometry*:—

From the points A, B, C, D, &c., let fall :math:`\perp\text{s}` :math:`AA'`, :math:`BB'`, :math:`CC'`, :math:`DD'`, &c., on the line OP; then it is easy to see that O is the centre of mean position for the points :math:`A'`, :math:`B'`, :math:`C'`, :math:`D'`, and the system of multiples :math:`a, b, c, d,` &c.

Now we have by :ref:`Props. xii. <euclid:ii.12>`, :ref:`xiii., Book II. <euclid:ii.13>`,

.. math::

   \begin{aligned}
   AP^2 &= AO^2 + OP^2 + 2A'O \cdot OP; \\
   BP^2 &= BO^2 + OP^2 + 2B'O \cdot OP; \\
   CP^2 &= CO^2 + OP^2 + 2C'O \cdot OP; \\
   DP^2 &= DO^2 + OP^2 + 2D'O \cdot OP,\ \text{\&c.};
   \end{aligned}

therefore, multiplying by :math:`a, b, c, d,` and adding, and remembering that

.. math::

   a \cdot A'O + b \cdot B'O + c \cdot C'O + d \cdot D'O + \text{\&c.} = 0\ \text{(see I., 18)},

we get

.. math::

   \begin{aligned}
   & a \cdot AP^2 + b \cdot BP^2 + c \cdot CP^2 + d \cdot DP^2,\ \text{\&c.}, \\
   &\qquad = a \cdot AO^2 + b \cdot BO^2 + c \cdot CO^2 + d \cdot DO^2 + \text{\&c.}, \\
   &\qquad + (a + b + c + d,\ \text{\&c.})\, OP^2.
   \end{aligned}

This Proposition evidently includes the last.

*Cor. 1.*—The locus of a point, the sum of the squares of whose distances from any number of given points, multiplied respectively by any system of constants :math:`a, b, c, d`, is a circle, whose centre is the centre of mean position of the given points for the system of multiples :math:`a, b, c, d`.

*Cor. 2.*—The sum of the squares for any system of multiples will be a minimum when the lines are drawn to the centre of mean position.

**Prop. 12.**—*From the Propositions* :ref:`vi. <euclid:ii.6>` *and* :ref:`ix. <euclid:ii.9>` *it follows that, if a line is divided into any two parts, the rectangle of the parts is a maximum, and the sum of their squares is a minimum, when the parts are equal.*

*Cor.*—If a line be divided into any number of parts, the continued product of all the parts is a maximum, and the sum of their squares is a minimum when they are all equal. For if we make any two of the parts unequal, we diminish the continued product, and we increase the sum of the squares.
