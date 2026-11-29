import Mathlib

/-!
# OEIS A056856 and A130534

Sources: https://oeis.org/A056856 and https://oeis.org/A130534
Credit: @siddsg7

Mathar's identity uses one-based coordinates for A056856. The corresponding
A130534 entry is at row `n - 1`, column `k - 1` in its published zero-based
coordinates. For example, the third A056856 row is `2, 9, 9`, obtained from
A130534's row `2, 3, 1` by multiplying by `1, 3, 9` respectively.
-/

namespace OMA.S_oeis_a056856

open Polynomial

/-- The A056856 entry in one-based row `n` and one-based column `k`. -/
noncomputable def a056856 (n k : ℕ) : ℕ :=
  (∏ j ∈ Finset.Icc 1 (n - 1), (C j + C n * X : ℕ[X])).coeff (k - 1)

/-- The A130534 entry in zero-based row `r` and zero-based column `c`. -/
noncomputable def a130534 (r c : ℕ) : ℕ :=
  (∏ j ∈ Finset.Icc 1 r, (C j + X : ℕ[X])).coeff c

private theorem coeff_comp_scale (p : ℕ[X]) (n j : ℕ) :
    (p.comp (C n * X)).coeff j = p.coeff j * n ^ j := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simp only [add_comp, coeff_add, hp, hq, add_mul]
  | monomial d a =>
    rw [monomial_comp, mul_pow, ← map_pow, ← mul_assoc, ← map_mul,
      C_mul_X_pow_eq_monomial, coeff_monomial, coeff_monomial]
    split <;> rename_i h
    · subst j
      rfl
    · simp

theorem main : ∀ n k : ℕ, 1 ≤ k → k ≤ n →
    a056856 n k = a130534 (n - 1) (k - 1) * n ^ (k - 1) := by
  intro n k _ _
  unfold a056856 a130534
  have scaleRow :
      (∏ j ∈ Finset.Icc 1 (n - 1), (C j + X : ℕ[X])).comp (C n * X) =
        ∏ j ∈ Finset.Icc 1 (n - 1), (C j + C n * X : ℕ[X]) := by
    simp only [prod_comp, add_comp, C_comp, X_comp]
  rw [← scaleRow, coeff_comp_scale]

end OMA.S_oeis_a056856

#print axioms OMA.S_oeis_a056856.main
