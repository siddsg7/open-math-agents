import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3

/-! A digit construction using progression-free residue classes. -/

namespace Erdos142CyclicDigits

open Finset Erdos142 OMA.R_Erdos142_erdos_142_variants_lower_R3

/-- Nonzero progression steps modulo `p` always visit a residue outside `D`. -/
def avoidsCyclicProgressions (D : Finset ℕ) (k p : ℕ) : Prop :=
  ∀ a d : ℕ, 0 < d → d < p → ∃ i < k, (a + i * d) % p ∉ D

/-- Cyclic avoidance permits base `p` without the extra spacing of an interval product. -/
theorem cyclicProductLowerBound {D : Finset ℕ} {k p M : ℕ}
    (hk : 1 < k) (hp : 0 < p) (hM : 0 < M)
    (within : D ⊆ range p) (avoids : avoidsCyclicProgressions D k p) :
    D.card * r k M ≤ r k (p * M) := by
  classical
  obtain ⟨B, hB, freeB, cardB⟩ := exists_maximizer hk M
  let encode (q : ℕ × ℕ) := 1 + q.1 + p * (q.2 - 1)
  let S := (D.product B).image encode
  have lowerDigit (q : ℕ × ℕ) (hq : q.1 < p) : (encode q - 1) % p = q.1 := by
    have he : encode q - 1 = q.1 + p * (q.2 - 1) := by dsimp [encode]; omega
    rw [he, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hq]
  have injective : Set.InjOn encode (D.product B : Set (ℕ × ℕ)) := by
    intro x hx y hy he
    obtain ⟨hx0, hx1⟩ := mem_product.mp hx
    obtain ⟨hy0, hy1⟩ := mem_product.mp hy
    have hxy : x.1 = y.1 := by
      rw [← lowerDigit x (mem_range.mp (within hx0)), he, lowerDigit y (mem_range.mp (within hy0))]
    apply Prod.ext hxy
    change 1 + x.1 + p * (x.2 - 1) = 1 + y.1 + p * (y.2 - 1) at he
    rw [hxy] at he
    have hQ := Nat.eq_of_mul_eq_mul_left hp (Nat.add_left_cancel he)
    have hxpos := (mem_Icc.mp (hB hx1)).1
    have hypos := (mem_Icc.mp (hB hy1)).1
    omega
  have subset : S ⊆ Icc 1 (p * M) := by
    intro x hx
    obtain ⟨q, hq, rfl⟩ := mem_image.mp hx
    obtain ⟨hd, hb⟩ := mem_product.mp hq
    have hlow := mem_range.mp (within hd)
    have hhigh := (mem_Icc.mp (hB hb)).2
    have hm := Nat.mul_le_mul_left p (show q.2 - 1 ≤ M - 1 by omega)
    have hsplit : p * M = p * (M - 1) + p := by
      rw [← Nat.mul_succ]
      congr 1
      omega
    exact mem_Icc.mpr ⟨by dsimp [encode]; omega, by dsimp [encode]; omega⟩
  have free : (S : Set ℕ).IsAPOfLengthFree k := by
    rw [apFree_iff hk]
    rintro ⟨a, d, hd, h⟩
    have ha : 1 ≤ a := by
      have ha0 := (mem_Icc.mp (subset (h 0 (by omega)))).1
      simpa using ha0
    have belongs (i : ℕ) (hi : i < k) :
        ∃ x ∈ D, ∃ y ∈ B, (a - 1) + i*d = x + p*(y - 1) := by
      obtain ⟨q, hq, e⟩ := mem_image.mp (h i hi)
      obtain ⟨hqd, hqb⟩ := mem_product.mp hq
      refine ⟨q.1, hqd, q.2, hqb, ?_⟩
      dsimp [encode] at e
      omega
    have divisible : d % p = 0 := by
      by_contra! hd0
      obtain ⟨i, hi, hmiss⟩ := avoids (a - 1) (d % p) (by omega) (Nat.mod_lt d hp)
      obtain ⟨x, hx, y, hy, e⟩ := belongs i hi
      have he : ((a - 1) + i * (d % p)) % p = ((a - 1) + i * d) % p := by
        rw [Nat.add_mod (a - 1) (i * (d % p)) p, Nat.mul_mod_mod, ← Nat.add_mod]
      rw [he, e, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (mem_range.mp (within hx))] at hmiss
      exact hmiss hx
    obtain ⟨step, rfl⟩ := Nat.dvd_of_mod_eq_zero divisible
    have stepPos : 0 < step := by
      by_contra! hz
      have hs : step = 0 := by omega
      simp [hs] at hd
    refine (apFree_iff hk).mp freeB ⟨(a - 1) / p + 1, step, stepPos, fun i hi => ?_⟩
    obtain ⟨x, hx, y, hy, e⟩ := belongs i hi
    have q := congrArg (fun n : ℕ => n / p) e
    rw [show i * (p * step) = p * (i * step) by ring,
      Nat.add_mul_div_left _ _ hp, Nat.add_mul_div_left _ _ hp,
      Nat.div_eq_of_lt (mem_range.mp (within hx)), zero_add] at q
    have hypos := (mem_Icc.mp (hB hy)).1
    rwa [show (a - 1) / p + 1 + i * step = y by omega]
  have cardinality : S.card = D.card * B.card :=
    (card_image_of_injOn injective).trans (card_product D B)
  rw [cardB, ← cardinality]
  exact card_le_r subset free

/-- Repeatedly choosing a digit from `D` gives a set of size `D.card ^ j`. -/
theorem cyclicPowerLowerBound {D : Finset ℕ} {k p : ℕ}
    (hk : 1 < k) (hp : 0 < p) (within : D ⊆ range p)
    (avoids : avoidsCyclicProgressions D k p) (j : ℕ) : D.card ^ j ≤ r k (p ^ j) := by
  induction j with
  | zero =>
    have sub : ({1} : Finset ℕ) ⊆ Icc 1 1 := by decide
    have free : (({1} : Finset ℕ) : Set ℕ).IsAPOfLengthFree k := by
      rw [apFree_iff hk]
      rintro ⟨a, d, hd, h⟩
      have h0 := h 0 (by omega)
      have h1 := h 1 (by omega)
      simp only [zero_mul, add_zero, one_mul, mem_coe, mem_singleton] at h0 h1
      omega
    simpa using card_le_r sub free
  | succ j ih =>
    rw [pow_succ', pow_succ']
    exact (Nat.mul_le_mul_left D.card ih).trans
      (cyclicProductLowerBound hk hp (Nat.pow_pos hp) within avoids)

#print axioms cyclicPowerLowerBound


private def digits (p mask : ℕ) : Finset ℕ :=
  (range p).filter (fun i => mask.testBit i = true)

private lemma verifyCyclic {p k mask : ℕ} (hp : 0 < p)
    (checked : ∀ a d : Fin p, 0 < d.val →
      ∃ i : Fin k, mask.testBit ((a.val + i.val * d.val) % p) = false) :
    avoidsCyclicProgressions (digits p mask) k p := by
  intro a d hd hdp
  obtain ⟨i, hi⟩ := checked ⟨a % p, Nat.mod_lt _ hp⟩ ⟨d, hdp⟩ hd
  refine ⟨i, i.isLt, ?_⟩
  intro hmem
  have bit := (mem_filter.mp hmem).2
  change mask.testBit ((a % p + (i : ℕ) * d) % p) = false at hi
  rw [Nat.mod_add_mod, bit] at hi
  cases hi

set_option maxRecDepth 100000 in
theorem fiveAtPowersOfFive (j : ℕ) : 4^j ≤ r 5 (5^j) := by
  have hcard : (digits 5 15).card = 4 := by decide
  rw [← hcard]
  exact cyclicPowerLowerBound (by decide) (by decide) (filter_subset _ _)
    (verifyCyclic (by decide) (by decide)) j

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem fiveAtPowersOfTwentyNine (j : ℕ) : 16^j ≤ r 5 (29^j) := by
  have hcard : (digits 29 398278743).card = 16 := by decide
  rw [← hcard]
  exact cyclicPowerLowerBound (by decide) (by decide) (filter_subset _ _)
    (verifyCyclic (by decide) (by decide)) j

#print axioms fiveAtPowersOfFive
#print axioms fiveAtPowersOfTwentyNine


/-- A prime base uses one fewer digit than the smaller of the base and the target length. -/
theorem primeBaseLowerBound {k p : ℕ} (hk : 1 < k) (hp : p.Prime) (j : ℕ) :
    (min k p - 1)^j ≤ r k (p^j) := by
  let D := range (min k p - 1)
  have within : D ⊆ range p := range_mono (by omega)
  have avoids : avoidsCyclicProgressions D k p := by
    intro a d hd hdp
    by_contra! hall
    let t := min k p
    let f (i : ℕ) := (a + i * d) % p
    have incl : (range t).image f ⊆ D := by
      intro x hx
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
      exact hall i ((mem_range.mp hi).trans_le (min_le_left k p))
    have inj : Set.InjOn f (range t : Set ℕ) := by
      intro i hi l hl eq
      have hip : i < p := (mem_range.mp hi).trans_le (min_le_right k p)
      have hlp : l < p := (mem_range.mp hl).trans_le (min_le_right k p)
      have same : a + i*d ≡ a + l*d [MOD p] := eq
      have mods := Nat.ModEq.add_left_cancel' a same
      have cancel (x y : ℕ) (hx : x < p) (hy : y < p) (hxy : x ≤ y)
          (em : x*d ≡ y*d [MOD p]) : x = y := by
        have divided := (Nat.modEq_iff_dvd' (Nat.mul_le_mul_right d hxy)).mp em
        rw [← Nat.sub_mul] at divided
        rcases hp.dvd_mul.mp divided with h | h
        · by_contra hne
          have pos : 0 < y - x := by omega
          have hle := Nat.le_of_dvd pos h
          omega
        · exact (False.elim (not_lt_of_ge (Nat.le_of_dvd hd h) hdp))
      rcases le_total i l with h | h
      · exact cancel i l hip hlp h mods
      · exact (cancel l i hlp hip h mods.symm).symm
    have tooMany := card_le_card incl
    rw [card_image_of_injOn inj, card_range] at tooMany
    change t ≤ (range (t - 1)).card at tooMany
    rw [card_range] at tooMany
    have ht : 1 < t := lt_min hk hp.one_lt
    omega
  simpa [D] using cyclicPowerLowerBound hk hp.pos within avoids j

#print axioms primeBaseLowerBound

end Erdos142CyclicDigits
