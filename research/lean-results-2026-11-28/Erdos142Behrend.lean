import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3
import Mathlib.Combinatorics.Additive.AP.Three.Behrend

/-! Behrend’s lower bound for the extremal function in Erdős Problem 142. -/

namespace Erdos142Behrend

open Finset Erdos142 OMA.R_Erdos142_erdos_142_variants_lower_R3

theorem threeAPFree_iff_isAPOfLengthFree {S : Set ℕ} :
    ThreeAPFree S ↔ S.IsAPOfLengthFree 3 := by
  have bridge := apFree_iff (A := S) (k := 3) (by decide)
  norm_num at bridge
  rw [bridge, threeAPFree_iff_eq_right]
  constructor
  · intro free a d hd
    by_contra! h
    have h₀ : a ∈ S := by simpa using h 0 (by decide)
    have h₁ : a + d ∈ S := by simpa using h 1 (by decide)
    have h₂ := h 2 (by decide)
    have eq := free h₀ h₁ h₂ (by omega)
    omega
  · intro free a ha b hb c hc h
    have ordered {x z : ℕ} (hx : x ∈ S) (hz : z ∈ S)
        (hmid : x + z = b + b) (hlt : x < z) : False := by
      obtain ⟨i, hi, hm⟩ := free x (b-x) (by omega)
      apply hm
      interval_cases i
      · simpa using hx
      · have eq : x + 1 * (b-x) = b := by omega
        rwa [eq]
      · have eq : x + 2 * (b-x) = z := by omega
        rwa [eq]
    rcases lt_trichotomy a c with hlt | heq | hgt
    · exact (ordered ha hc h hlt).elim
    · exact heq
    · exact (ordered hc ha (by omega) hgt).elim

theorem r_three_eq_rothNumberNat (N : ℕ) : r 3 N = rothNumberNat N := by
  have hinterval : addRothNumber (Icc 1 N) = rothNumberNat N := by
    have hIcc : Ico 1 (N+1) = Icc 1 N := by
      ext x
      simp only [mem_Ico, mem_Icc]
      omega
    rw [← hIcc, addRothNumber_Ico]
    simp
  apply le_antisymm
  · obtain ⟨S, hS, free, hcard⟩ := exists_maximizer (k := 3) (by decide) N
    rw [hcard, ← hinterval]
    exact (threeAPFree_iff_isAPOfLengthFree.mpr free).le_addRothNumber hS
  · obtain ⟨S, hS, cardS, free⟩ := addRothNumber_spec (Icc 1 N)
    rw [← hinterval, ← cardS]
    exact card_le_r hS (threeAPFree_iff_isAPOfLengthFree.mp free)

theorem monotone_length (N : ℕ) {k l : ℕ} (hk : 1 < k) (hkl : k ≤ l) :
    r k N ≤ r l N := by
  obtain ⟨S, hS, free, hcard⟩ := exists_maximizer hk N
  rw [hcard]
  apply card_le_r hS
  rw [apFree_iff (by omega : 1 < l)]
  rintro ⟨a, d, hd, h⟩
  exact (apFree_iff hk).mp free ⟨a, d, hd, fun i hi => h i (hi.trans_le hkl)⟩

/-- An explicit Behrend lower bound for every progression length at least three. -/
theorem behrendLowerBound (N : ℕ) {k : ℕ} (hk : 3 ≤ k) :
    (N : ℝ) * Real.exp (-4 * Real.sqrt (Real.log N)) ≤ (r k N : ℝ) := by
  calc
    _ ≤ (rothNumberNat N : ℝ) := Behrend.roth_lower_bound
    _ = (r 3 N : ℝ) := by rw [r_three_eq_rothNumberNat]
    _ ≤ (r k N : ℝ) := by exact_mod_cast (monotone_length N (by decide) hk)

#print axioms r_three_eq_rothNumberNat
#print axioms behrendLowerBound


open Filter

set_option maxHeartbeats 50000 in
/-- For every fixed length at least three, every exponent strictly below one is eventually a lower bound. -/
theorem eventually_rpow_le (k : ℕ) (hk : 3 ≤ k) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, (N : ℝ) ^ (1 - ε) ≤ (r k N : ℝ) := by
  have hlog : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hlog.eventually_ge_atTop ((4 / ε) ^ 2), eventually_ge_atTop (1 : ℕ)]
    with N hlarge hN
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hL : 0 ≤ Real.log (N : ℝ) := (sq_nonneg _).trans hlarge
  have hsmall : 0 ≤ 4 / ε := by positivity
  have hsqrt : 4 / ε ≤ Real.sqrt (Real.log N) :=
    (Real.le_sqrt hsmall hL).2 hlarge
  have hmul : 4 ≤ ε * Real.sqrt (Real.log N) := by
    rw [mul_comm]
    exact (div_le_iff₀ hε).mp hsqrt
  have hgap : 4 * Real.sqrt (Real.log N) ≤ ε * Real.log N := by
    calc
      _ ≤ (ε * Real.sqrt (Real.log N)) * Real.sqrt (Real.log N) :=
        mul_le_mul_of_nonneg_right hmul (Real.sqrt_nonneg _)
      _ = _ := by rw [mul_assoc, ← pow_two, Real.sq_sqrt hL]
  calc
    (N : ℝ) ^ (1 - ε) = Real.exp (Real.log N * (1 - ε)) :=
      Real.rpow_def_of_pos hNpos _
    _ ≤ Real.exp (Real.log N + -4 * Real.sqrt (Real.log N)) := by
      apply Real.exp_le_exp.mpr
      linarith only [hgap]
    _ = (N : ℝ) * Real.exp (-4 * Real.sqrt (Real.log N)) := by
      rw [Real.exp_add, Real.exp_log hNpos]
    _ ≤ (r k N : ℝ) := behrendLowerBound N hk

#print axioms eventually_rpow_le


/-- The logarithmic growth exponent of the extremal function is one. -/
theorem logGrowthExponent (k : ℕ) (hk : 3 ≤ k) :
    Tendsto (fun N : ℕ => Real.log (r k N : ℝ) / Real.log (N : ℝ))
      atTop (nhds 1) := by
  rw [tendsto_order]
  constructor
  · intro a ha
    have hε : 0 < (1 - a) / 2 := by linarith
    filter_upwards [eventually_rpow_le k hk hε, eventually_ge_atTop (2 : ℕ)] with N hpower hN
    have hpos : (1 : ℝ) < N := by exact_mod_cast (show 1 < N by omega)
    have hlog := Real.log_pos hpos
    have hNpos := zero_lt_one.trans hpos
    have hr := Real.log_le_log (Real.rpow_pos_of_pos hNpos _) hpower
    rw [Real.log_rpow hNpos] at hr
    apply (lt_div_iff₀ hlog).mpr
    nlinarith only [hr, mul_pos (show 0 < 1 - a by linarith) hlog]
  · intro a ha
    filter_upwards [eventually_rpow_le k hk (by norm_num : 0 < (1 : ℝ)), eventually_ge_atTop (2 : ℕ)]
      with N hpower hN
    have hpos : (1 : ℝ) < N := by exact_mod_cast (show 1 < N by omega)
    have hlog := Real.log_pos hpos
    have hrpos := (Real.rpow_pos_of_pos (zero_lt_one.trans hpos) _).trans_le hpower
    obtain ⟨S, hS, _, hcard⟩ := exists_maximizer (k := k) (by omega) N
    have hsize : r k N ≤ N := by
      rw [hcard]
      simpa using card_le_card hS
    have hr := Real.log_le_log hrpos (show (r k N : ℝ) ≤ N by exact_mod_cast hsize)
    apply (div_lt_iff₀ hlog).mpr
    nlinarith only [hr, mul_pos (show 0 < a - 1 by linarith) hlog]

#print axioms logGrowthExponent

end Erdos142Behrend
