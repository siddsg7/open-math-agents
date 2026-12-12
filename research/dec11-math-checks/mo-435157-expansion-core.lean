import Mathlib

open scoped BigOperators

namespace WeightedSimplex

theorem anchorCoefficient {ι : Type*} [Fintype ι] [DecidableEq ι]
    (w r : ι → ℝ) (x : ℝ) (i : ι) :
    (∑ j, w j * (if j = i then (x + 1) * r i else x * r j - r i)) =
      x * (∑ j, w j * r j) - ((∑ j, w j) - 2 * w i) * r i := by
  have hterm (j : ι) :
      w j * (if j = i then (x + 1) * r i else x * r j - r i) =
        x * (w j * r j) - w j * r i + (if j = i then 2 * w i * r i else 0) := by
    by_cases h : j = i
    · subst j
      simp
      ring
    · simp [h]
      ring
  simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.sum_mul]
  simp
  ring

theorem noStrictAnchorInequalities {ι : Type*} [Fintype ι] [Nonempty ι]
    (w a r : ι → ℝ) (x : ℝ)
    (hw : ∀ i, 0 < w i) (ha : ∀ i, 0 < a i) (hr : ∀ i, 0 ≤ r i)
    (hx : 1 ≤ x * (∑ i, w i / a i)) :
    ¬ ∀ i, x * (∑ j, w j * r j) < a i * r i := by
  intro h
  have hstrict (i : ι) :
      (x * (∑ j, w j * r j)) * (w i / a i) < w i * r i := by
    calc
      _ < (a i * r i) * (w i / a i) :=
        mul_lt_mul_of_pos_right (h i) (div_pos (hw i) (ha i))
      _ = w i * r i := by
        field_simp [(ha i).ne']
  have hsum := Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty
    (fun i (_ : i ∈ Finset.univ) => hstrict i)
  rw [← Finset.mul_sum] at hsum
  have hnonneg : 0 ≤ ∑ i, w i * r i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hw i).le (hr i)
  have hbound := mul_le_mul_of_nonneg_right hx hnonneg
  nlinarith only [hbound, hsum]

end WeightedSimplex
