import Mathlib

namespace A109905PrimeFormRoots

def form {R : Type*} [Ring R] (k n : R) : R := k * (n - k) + 1

theorem collision {R : Type*} [CommRing R] (k l n : R) :
    l * form k n - k * form l n = (l - k) * (k * l + 1) := by
  unfold form
  ring

theorem form_eq_zero_iff {K : Type*} [Field K] {k n : K} (hk : k ≠ 0) :
    form k n = 0 ↔ n = k - k⁻¹ := by
  have hi := mul_inv_cancel₀ hk
  constructor
  · intro hn
    have h : k * (n - k + k⁻¹) = 0 := by
      rw [mul_add, hi]
      exact hn
    have hz := (mul_eq_zero.mp h).resolve_left hk
    linear_combination hz
  · intro hn
    subst n
    have he : k - k⁻¹ - k = -k⁻¹ := by ring
    simp [form, he, hi]

theorem two_distinct_roots {K : Type*} [Field K] {k l : K} (hk : k ≠ 0) (hl : l ≠ 0)
    (hdet : (l - k) * (k * l + 1) ≠ 0) :
    ∃ a b : K, a ≠ b ∧ ∀ n : K, form k n * form l n = 0 ↔ n = a ∨ n = b := by
  refine ⟨k - k⁻¹, l - l⁻¹, ?_, fun n ↦ ?_⟩
  · intro he
    have h1 : form k (k - k⁻¹) = 0 := (form_eq_zero_iff hk).mpr rfl
    have h2 : form l (k - k⁻¹) = 0 := (form_eq_zero_iff hl).mpr he
    apply hdet
    simpa only [h1, h2, mul_zero, sub_zero] using (collision k l (k - k⁻¹)).symm
  · exact mul_eq_zero.trans (or_congr (form_eq_zero_iff hk) (form_eq_zero_iff hl))

end A109905PrimeFormRoots

#print axioms A109905PrimeFormRoots.collision
#print axioms A109905PrimeFormRoots.two_distinct_roots
