import Mathlib.Data.Int.ModEq
import Mathlib.Tactic

/-!
# A002000: a(n+1) = a(n)*(a(n)^2 - 3) with a(0) = 7

Source: https://oeis.org/A002000
Credit: @jagong-cmu

Formalizes Peter Bala's OEIS A002000 conjecture (Nov 15 2022), offset 0:
`Conjecture: a(n+1) == a(n) (mod 3^(n+r+2)) for n >= r.`

Conventions:
* The sequence follows the OEIS definition `a(0) = 7`, `a(n+1) = a(n)*(a(n)^2 - 3)`.
  It takes values in `ℤ`, so the subtraction `a(n)^2 - 3` is the usual one (all terms are positive).
* `r` ranges over the natural numbers (`r >= 0`), and the claim is stated for every pair `n >= r`.
* The congruence is written with `Int.ModEq`.
-/

namespace OMA.S_oeis_a002000

/-- `a(0) = 7`, `a(n+1) = a(n)*(a(n)^2 - 3)`. -/
def a : ℕ → ℤ
  | 0 => 7
  | n + 1 => a n * (a n ^ 2 - 3)

/-- The shifted term has exactly 2n+2 factors of three, with quotient congruent to 1. -/
theorem shift_certificate (n : ℕ) :
    ∃ t : ℤ, a n + 2 = 3^(2*n+2) * (1+3*t) := by
  induction n with
  | zero => refine ⟨0, ?_⟩; norm_num [a]
  | succ n ih =>
    obtain ⟨t, ht⟩ := ih
    let u : ℤ := 3^(2*n) * (1+3*t)
    have hshift : a n - 1 = 3 * (3*u-1) := by
      have h := ht
      rw [pow_add] at h
      dsimp [u]
      nlinarith only [h]
    refine ⟨3*u^2 - 2*u + t*(3*u-1)^2, ?_⟩
    rw [show a (n+1) + 2 = (a n+2)*(a n-1)^2 by rw [a]; ring,
      ht, hshift, show 2*(n+1)+2 = (2*n+2)+2 by omega, pow_add]
    ring

/-- The congruence exponent for consecutive terms is exactly 2n+2. -/
theorem exact_consecutive_modulus (n : ℕ) :
    a n ≡ a (n+1) [ZMOD 3^(2*n+2)] ∧
      ¬ a n ≡ a (n+1) [ZMOD 3^(2*n+3)] := by
  obtain ⟨t, ht⟩ := shift_certificate n
  obtain ⟨u, hu⟩ := shift_certificate (n+1)
  rw [show 2*(n+1)+2 = (2*n+2)+2 by omega, pow_add] at hu
  have hd : a (n+1) - a n = (3 : ℤ)^(2*n+2) * (9*(1+3*u)-(1+3*t)) := by
    linear_combination hu - ht
  rw [Int.modEq_iff_dvd, Int.modEq_iff_dvd, hd]
  refine ⟨dvd_mul_right _ _, ?_⟩
  rintro ⟨q, eq⟩
  have nextPower : (3 : ℤ)^(2*n+3) = 3^(2*n+2)*3 := by
    rw [show 2*n+3 = (2*n+2)+1 by omega, pow_succ]
  rw [nextPower, mul_assoc] at eq
  have h := mul_left_cancel₀ (pow_ne_zero (2*n+2) (by decide : (3 : ℤ) ≠ 0)) eq
  omega

#print axioms shift_certificate
#print axioms exact_consecutive_modulus

end OMA.S_oeis_a002000
