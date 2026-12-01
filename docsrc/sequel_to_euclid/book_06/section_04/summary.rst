:tracks: English: index | Summary: summary | Notes: notes
:type: summary
:title: Book VI, Section IV Summary — Theory of Inversion
:layout: book
:canonical_id: Book VI, Section IV Summary
:order: 4
:folio: 0121
:folios: 0121, 0122, 0123, 0124, 0125, 0126, 0127, 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135, 0136, 0137, 0138

.. _casey-book-06-sec-04-summary:
.. _sequel-unit-4-summary:

Book VI, Section IV Summary: Theory of Inversion
================================================

.. rubric:: Mathematical Synthesis of Casey's Book VI, Section IV (pp. 95–112)

1. Crown Jewels of Casey's Theory of Inversion
----------------------------------------------

Section IV contains the mathematical climax of Casey's treatise:

* **Conformal Circle Inversion (Props. 1–3):** :math:`P \mapsto O + \frac{k^2}{|OP|^2}(P - O)` linearizes circles through :math:`O`, fixes orthogonal circles globally, preserves angles and cross-ratios, and transforms circles not through :math:`O` into circles with :math:`O` as a centre of similitude.
* **Invariant Bitangent Quadrances (Prop. 9):** If two circles invert into two circles, their direct common tangents satisfy :math:`\frac{t_{12}^2}{r_1 r_2} = \frac{t_{12}'^{\,2}}{r_1' r_2'}`.
* **Pappus's Ancient Arbelos Chain (Prop. 9 Cor. 1):** In the shoemaker's knife, inverting from the common cusp straightens the boundary semicircles into parallel lines, proving that the height of the :math:`n`-th inscribed circle equals :math:`2n` times its radius (:math:`h_n = 2 n r_n`).
* **Casey's Generalized Ptolemy Theorem (1866, Prop. 10):** Four circles tangent to a fifth satisfy :math:`\overline{12} \cdot \overline{34} + \overline{14} \cdot \overline{23} = \overline{13} \cdot \overline{24}`, proved in six lines by inverting from a contact point on the fifth circle into Euler's collinear four-point identity!
* **Feuerbach's Theorem at** :math:`F_e = X(11)` (**Prop. 10 Cor. 2**): Proved both algebraically (as the point-circle midpoint specialization :math:`\frac{1}{4}[a(c-b) + b(a-c) - c(a-b)] = 0` of Casey's Theorem) and synthetically (via Casey's 1861 orthogonal circle :math:`(M_a, \frac{1}{2}|b-c|)` inverting the fourth common tangent :math:`[C T_s]` of :math:`(I)` and :math:`(I_a)` onto the Nine-Points Circle!).
* **Hart's Extension (Prop. 11):** Any circular triangle has four Apollonius circles touched by a fourth circle—Hart's Circle.
* **Bicentric Quadrilateral Relation (Prop. 14):** Inscribed in radius :math:`R` and circumscribed about :math:`r` with centre distance :math:`\delta`, :math:`\frac{1}{(R+\delta)^2} + \frac{1}{(R-\delta)^2} = \frac{1}{r^2}` (Durège / R. F. Davis).
* **Four Mutually Orthogonal Circles (Props. 15–16):** Successive inversions in four mutually orthogonal circles return any figure to itself, reducing bicircular quartics to elliptic integrals.

----

2. Verified Exact Symbolic Ledgers (:mod:`geometor.casey.feuerbach`)
---------------------------------------------------------------------

.. list-table:: Exact Feuerbach Coordinates Verified in ``geometor.casey``
   :header-rows: 1
   :widths: 34 32 34

   * - Theorem / Element
     - Symbol
     - Exact Symbolic Value
   * - Incentre & Inradius on :math:`(15, 13, 14)`
     - :math:`I = X(1), \; r`
     - :math:`I = (6, 4), \; r = 4`
   * - Nine-Points Centre & Radius
     - :math:`N = X(5), \; R_9`
     - :math:`N = \left(6, \frac{63}{16}\right), \; R_9 = \frac{65}{16}`
   * - Internal Centre Distance
     - :math:`|N I| = R_9 - r`
     - :math:`\frac{1}{16} = \frac{65}{16} - 4`
   * - **Feuerbach Point**
     - :math:`F_e = X(11)`
     - :math:`F_e = (6, 8)`
   * - Three Excircle Feuerbach Touch Points
     - :math:`F_a, \; F_b, \; F_c`
     - :math:`\left(\frac{2709}{289}, \frac{1792}{289}\right), \; \left(\frac{553}{233}, \frac{1344}{233}\right), \; \left(\frac{1672}{257}, -\frac{24}{257}\right)`
   * - Casey Orthogonal Circle & Contact Inverse
     - :math:`(M_a, T_a), \; T_s \mapsto F_e`
     - Centre :math:`\left(\frac{19}{2}, 6\right)`, radius :math:`\frac{1}{2}`; :math:`T_s = \left(\frac{614}{65}, \frac{392}{65}\right) \mapsto (6, 8)`
