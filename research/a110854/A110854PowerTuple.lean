import Mathlib

namespace A110854PowerTuple

theorem odd_or_next (j : ℕ) : j % 2 = 1 ∨ (j + 1) % 2 = 1 := by
  omega

theorem power_outer_difference_pos {i j k l : ℕ} (hjk : j < k) (hkl : k < l) :
    0 < (2 : ℤ) ^ l - 2 ^ k - (2 ^ j - 2 ^ i) := by
  have hnat : (2 : ℕ) ^ (k + 1) ≤ 2 ^ l := pow_le_pow_right' (by norm_num) (by omega)
  have hdouble : (2 : ℤ) ^ k * 2 ≤ 2 ^ l := by
    rw [← pow_succ]
    exact_mod_cast hnat
  have hgap_nat : (2 : ℕ) ^ j < 2 ^ k := Nat.pow_lt_pow_right (by norm_num) hjk
  have hgap : (2 : ℤ) ^ j < 2 ^ k := by exact_mod_cast hgap_nat
  have hfirst : 0 ≤ (2 : ℤ) ^ i := by positivity
  linarith

theorem translated_power_outer_difference {i j k l : ℕ} (t q : ℤ) :
    ((t + q * 2 ^ l) - (t + q * 2 ^ k)) - ((t + q * 2 ^ j) - (t + q * 2 ^ i)) =
      q * (2 ^ l - 2 ^ k - (2 ^ j - 2 ^ i)) := by
  ring

end A110854PowerTuple

#print axioms A110854PowerTuple.odd_or_next
#print axioms A110854PowerTuple.power_outer_difference_pos
#print axioms A110854PowerTuple.translated_power_outer_difference
