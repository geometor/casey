:title: Supplementary Chapter, Section I: Isogonal & Isotomic Conjugates, Antiparallels & Symmedians (1888 English)
:layout: book
:canonical_id: Supplementary Chapter, Section I
:order: 1
:folio: 0191–0199 (p. 165–173)
:tracks: English: section_01-en | Summary: section_01-summary | Notes: section_01-notes

.. _casey-supp-sec-01:
.. _casey-supp-sec-01-en:
.. _sequel-unit-5-en:
.. _unit-5-conjugates-antiparallels:
.. _unit-5-symmedians-lemoine:

Supplementary Chapter, Section I: Isogonal & Isotomic Conjugates, Antiparallels & Symmedians
============================================================================================

.. rubric:: John Casey — *Supplementary Chapter on the Recent Elementary Geometry of the Triangle* (5th ed., 1888, pp. 165–173)

.. contents:: In This Section
   :local:
   :depth: 2
   :backlinks: none

----

.. folio:: 0191
   :page: 165

SECTION I.
----------

THEORY OF ISOGONAL AND ISOTOMIC POINTS, AND OF ANTIPARALLEL AND SYMMEDIAN LINES.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Definition (:term:`Isogonal Conjugates <isogonal-conjugates>`).** Two straight lines :math:`AX, AY` are said to be *Isogonal Conjugates*, with respect to an angle :math:`BAC`, when they make equal angles with its bisector.

.. enunciation::

   **Section I, Proposition 1 (Isogonal Pairs & Pedal Circle).** *If from two points* :math:`X, Y` *on two lines* :math:`AX, AY`, *which are isogonal conjugates with respect to a given angle* :math:`BAC`, *perpendiculars* :math:`XM, YN, XP, YQ` *be drawn to its sides; then*—

   1. *The rectangle* :math:`XM \cdot YN = XP \cdot YQ`.
   2. *The points* :math:`M, N, P, Q` *are concyclic*.
   3. :math:`MP` *is perpendicular to* :math:`AY`, *and* :math:`NQ` *to* :math:`AX`.

   **Six-Point Pedal Circle Theorem (Prop. 2).** *If three lines drawn from the vertices* :g:`A <0191.g1:A>`, :g:`B <0191.g1:B>`, :g:`C <0191.g1:C>` *of* :g:`△ABC <0191.g1:< A B C >>` *concur at a point* :g:`P <0191.g1:P>`, *their three isogonal conjugates concur at its isogonal conjugate* :g:`Q <0191.g1:Q>`, *and the six pedal projections* :g:`X, Y, Z <0191.g1:X>`, :g:`X′, Y′, Z′ <0191.g1:X'>` *upon the sides lie upon the common Pedal Circle* :g:`(Mp X) <0191.g1:(Mp X)>` *centered at* :g:`Mp <0191.g1:Mp>` :math:`= \operatorname{midpoint}(P, Q)`.

.. picture:: 0191.g1.png
   :caption: Archival woodcut (1888, f. 0191, p. 165) — Supplementary Chapter, Sec. I, Prop. 1: isogonal conjugates AX, AY and concyclic feet M, N, P, Q.

.. picture:: 0191.g1.svg
   :caption: Calibrated 5-layer .euclid-graphic SVG — Supplementary Chapter, Sec. I, Props. 1–2: Isogonal Conjugate Pair P, Q & Six-Point Pedal Circle centered at Mp.

----

.. folio:: 0193
   :page: 167

**Definition (:term:`Isotomic Conjugates <isotomic-conjugates>`).** Two points :math:`D, D'` on side :math:`BC` equidistant from its midpoint :math:`M_a` (:math:`BD = D'C`) are called *isotomic*; by Ceva's Theorem, if :math:`AD, BE, CF` concur at :math:`P`, their isotomic cevians :math:`AD', BE', CF'` concur at the *Isotomic Conjugate* of :math:`P` (Prop. 3, f. ``0193``—for instance, the Gergonne and Nagel points).

----

.. folio:: 0195
   :page: 169

**Definition (:term:`Antiparallels <antiparallel>`).** A transversal cutting :math:`AB` and :math:`AC` at :math:`D` and :math:`E` so that :math:`\angle ADE = \angle ACB` and :math:`\angle AED = \angle ABC` is called *antiparallel* to :math:`BC` with respect to :math:`\angle A`. Every antiparallel to :math:`BC` makes a cyclic quadrilateral :math:`BCED` with :math:`BC`, and is parallel to the tangent to the circumcircle at :math:`A` (Euclid ``III.32``).

----

.. folio:: 0196
   :page: 170

Theory of Symmedians & Lemoine's Point :math:`K = X(6)`
-------------------------------------------------------

**Definition (:term:`Symmedians <symmedian>`).** *The isogonal conjugate of a median* :math:`AM` *of a triangle is called a* **Symmedian**.

It follows from Prop. 2 that the three symmedians of a triangle are concurrent. The point of concurrence (:math:`K`) is called *the symmedian point of the triangle*.

.. enunciation::

   **Section I, Proposition 5 (:person:`Lemoine's <lemoine>` Symmedian Point & Perpendiculars).** *The perpendiculars* :math:`x, y, z` *from the symmedian point* :math:`K` *on the sides* :math:`a, b, c` *of the triangle are proportional to the sides*:

   .. math::

      \frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{2\Delta}{a^2 + b^2 + c^2},

   *and among all points in the plane*, :math:`K` *strictly minimizes the sum of squares of perpendicular distances to the sides*, :math:`x^2 + y^2 + z^2 \ge \frac{4\Delta^2}{a^2 + b^2 + c^2}`.

**Dem.**—Let the perpendiculars from the median midpoint :math:`M` on the sides :math:`AB, AC` be :math:`MD, ME`, and from :math:`K` on the three sides :math:`x, y, z`. Then (Prop. 1, :math:`1^\circ`) :math:`MD \cdot z = ME \cdot y`; but :math:`MD \cdot AB = ME \cdot AC` since :math:`M` bisects :math:`BC`. Hence :math:`y : z :: AC : AB`, and by Lagrange's identity,

.. math::

   (a^2 + b^2 + c^2)(x^2 + y^2 + z^2) - (ax + by + cz)^2 = (bx - ay)^2 + (cy - bz)^2 + (az - cx)^2 \ge 0.

Because :math:`ax + by + cz = 2\Delta` is constant for every interior point, :math:`x^2 + y^2 + z^2` attains its unique minimum iff :math:`x : y : z = a : b : c`. Q.E.D.

.. picture:: 0196.g1.png
   :caption: Archival woodcut (1888, f. 0196, p. 170) — Supplementary Chapter, Sec. I, Prop. 5: tangential triangle A'B'C', median AM, and symmedian AK through Lemoine point K.

.. picture:: 0196.g1.svg
   :caption: Calibrated 5-layer .euclid-graphic SVG — Casey Supp. Ch. — Symmedian Point K and Isogonal Conjugate.

----

.. folio:: 0199
   :page: 173

**Concluding Antiparallel Properties of** :math:`K` (**Props. 6–8**).—Each symmedian :math:`AK` bisects every antiparallel to :math:`BC`, passes through the circumcircle tangent intersection :math:`A'` (pole of :math:`BC`), and divides :math:`BC` internally in the squared ratio of the adjacent sides (:math:`c^2 : b^2`), completing Section I before passing to two figures directly similar.
