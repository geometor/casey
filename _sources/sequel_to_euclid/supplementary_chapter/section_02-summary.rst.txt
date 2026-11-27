:title: Supplementary Chapter, Section II Summary — Spiral Similarity & Brocard Points
:layout: book
:canonical_id: Supplementary Chapter, Section II Summary
:order: 2
:folio: 0199–0204 (p. 173–178)
:tracks: English: section_02-en | Summary: section_02-summary | Notes: section_02-notes

.. _casey-supp-sec-02-summary:
.. _sequel-unit-6-summary:

Supplementary Chapter, Section II Summary: Two Figures Directly Similar & Brocard Points
========================================================================================

.. rubric:: Mathematical Synthesis of Casey's Supplementary Chapter, Section II (pp. 173–178)

.. folio:: 0199
   :page: 173

1. Spiral Similarity & The Brocard Invariants
---------------------------------------------

Section II establishes the synthetic theory of **two directly similar plane figures** and derives the **Brocard Points** :math:`(\Omega, \Omega')` as canonical double points:

* **Brocard Angle** :math:`\omega`: Governed purely by rational quadratic invariants via :math:`\cot\omega = \frac{a^2 + b^2 + c^2}{4\Delta}` and Heron's identity :math:`(a^2+b^2+c^2)^2 + 16\Delta^2 = 4(a^2 b^2 + b^2 c^2 + c^2 a^2)`:

  .. math::

     \sin^2\omega = \frac{4\Delta^2}{a^2 b^2 + b^2 c^2 + c^2 a^2}, \qquad \csc^2\omega = \frac{1}{\sin^2 A} + \frac{1}{\sin^2 B} + \frac{1}{\sin^2 C}.

* **Bicentric Brocard Pair** :math:`(\Omega, \Omega')` (**f. ``0203``**): Homogeneous barycentrics :math:`\Omega = \left(\frac{1}{b^2} : \frac{1}{c^2} : \frac{1}{a^2}\right)` and :math:`\Omega' = \left(\frac{1}{c^2} : \frac{1}{a^2} : \frac{1}{b^2}\right)`, whose midpoint :math:`X(39)` lies on diameter :math:`[OK]`.

----

.. folio:: 0203
   :page: 177

2. Verified Exact Ledger on :math:`\triangle ABC` :math:`(15, 13, 14)` (:mod:`geometor.casey.brocard`)
------------------------------------------------------------------------------------------------------

Constructed in :func:`~geometor.casey.brocard.construct_brocard_and_lemoine_circles`:

.. list-table:: Exact Rational Brocard Pair & Angle Invariants on :math:`(15, 13, 14)`
   :header-rows: 1
   :widths: 34 26 40

   * - Geometric Object
     - Symbol
     - Exact Symbolic Value
   * - Brocard Cotangent & Sine-Squared
     - :math:`\cot\omega, \; \sin^2\omega`
     - :math:`\cot\omega = \frac{295}{168}, \quad \sin^2\omega = \frac{28224}{115249}`
   * - **First Brocard Point**
     - :math:`\Omega`
     - :math:`\left(\frac{697970}{115249}, \frac{397488}{115249}\right)`
   * - **Second Brocard Point**
     - :math:`\Omega'`
     - :math:`\left(\frac{684236}{115249}, \frac{529200}{115249}\right)`
   * - Brocard Midpoint
     - :math:`X(39) = \frac{1}{2}(\Omega + \Omega')`
     - Midpoint of the bicentric pair on :math:`[OK]`
