import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3

/-! A digit-product bound for progression-free subsets, with spacing that prevents carry. -/

namespace Erdos142ProductBound

open Finset Erdos142 OMA.R_Erdos142_erdos_142_variants_lower_R3

private lemma affine {u : ℕ → ℤ} {k : ℕ}
    (h : ∀ i, i + 2 < k → u (i + 2) = 2 * u (i + 1) - u i) :
    ∀ i < k, u i = u 0 + i * (u 1 - u 0) := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    rcases i with _ | i
    · simp
    rcases i with _ | i
    · simp
    have h0 := ih i (by omega) (by omega)
    have h1 := ih (i + 1) (by omega) (by omega)
    change u (i + 2) = u 0 + ((i + 2 : ℕ) : ℤ) * (u 1 - u 0)
    rw [h i hi, h0, h1]
    push_cast
    ring

/-- An integer affine progression of length `k` inside an AP-free finite set must be constant. -/
private lemma affineStepZero {k : ℕ} (hk : 1 < k) {A : Finset ℕ}
    (free : (A : Set ℕ).IsAPOfLengthFree k) (x : ℕ → ℕ)
    (mem : ∀ i < k, x i ∈ A) (d : ℤ)
    (linear : ∀ i < k, (x i : ℤ) = (x 0 : ℤ) + i * d) : d = 0 := by
  rw [apFree_iff hk] at free
  by_contra hd
  apply free
  rcases lt_or_gt_of_ne hd with hneg | hpos
  · let u : ℕ := (-d).toNat
    have hu : (u : ℤ) = -d := Int.toNat_of_nonneg (by omega)
    refine ⟨x (k - 1), u, by omega, fun i hi => ?_⟩
    have he : x (k - 1) + i * u = x (k - 1 - i) := by
      apply Int.ofNat_inj.mp
      push_cast
      rw [linear (k - 1) (by omega), linear (k - 1 - i) (by omega), hu]
      have hi' : ((k - 1 - i : ℕ) : ℤ) = ((k - 1 : ℕ) : ℤ) - i := by omega
      rw [hi']
      ring
    rw [he]
    exact mem _ (by omega)
  · let u : ℕ := d.toNat
    have hu : (u : ℤ) = d := Int.toNat_of_nonneg hpos.le
    refine ⟨x 0, u, by omega, fun i hi => ?_⟩
    have he : x 0 + i * u = x i := by
      apply Int.ofNat_inj.mp
      push_cast
      rw [linear i hi, hu]
    rw [he]
    exact mem _ hi

/-- A multiple of `w` in the open interval `(-w,w)` must vanish. -/
private lemma noCarry {w a b : ℤ} (hw : 0 < w) (hl : -w < a) (hu : a < w)
    (h : a = w * b) : a = 0 := by
  rcases lt_trichotomy b 0 with hb | rfl | hb
  · have hmul := mul_le_mul_of_nonneg_left (show b ≤ -1 by omega) hw.le
    rw [mul_neg_one, ← h] at hmul
    omega
  · simpa using h
  · have hmul := mul_le_mul_of_nonneg_left (show 1 ≤ b by omega) hw.le
    rw [mul_one, ← h] at hmul
    omega

#print axioms affineStepZero

/-- Spacing the second set by `2 * N - 1` makes the Cartesian product progression-free. -/
theorem productLowerBound {k N M : ℕ} (hk : 1 < k) (hN : 2 ≤ N) :
    r k N * r k M ≤ r k (N + (2 * N - 1) * (M - 1)) := by
  classical
  obtain ⟨A, hA, freeA, cardA⟩ := exists_maximizer hk N
  obtain ⟨B, hB, freeB, cardB⟩ := exists_maximizer hk M
  let w := 2 * N - 1
  have hw : 0 < w := by dsimp [w]; omega
  let encode (p : ℕ × ℕ) := p.1 + w * (p.2 - 1)
  let S := (A.product B).image encode
  have injective : Set.InjOn encode (A.product B : Set (ℕ × ℕ)) := by
    intro x hx y hy hxy
    obtain ⟨hxA, hxB⟩ := mem_product.mp hx
    obtain ⟨hyA, hyB⟩ := mem_product.mp hy
    have hx1 := mem_Icc.mp (hA hxA)
    have hy1 := mem_Icc.mp (hA hyA)
    have hx2 := mem_Icc.mp (hB hxB)
    have hy2 := mem_Icc.mp (hB hyB)
    have hxlt : x.1 < w := by dsimp [w]; omega
    have hylt : y.1 < w := by dsimp [w]; omega
    have he := congrArg (fun n : ℕ => n % w) hxy
    simp only [encode, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hxlt, Nat.mod_eq_of_lt hylt] at he
    apply Prod.ext he
    change x.1 + w * (x.2 - 1) = y.1 + w * (y.2 - 1) at hxy
    rw [he] at hxy
    have vertical := Nat.eq_of_mul_eq_mul_left hw (Nat.add_left_cancel hxy)
    omega
  have subset : S ⊆ Icc 1 (N + w * (M - 1)) := by
    intro x hx
    obtain ⟨p, hp, rfl⟩ := mem_image.mp hx
    obtain ⟨hl, hr⟩ := mem_product.mp hp
    have hlow := mem_Icc.mp (hA hl)
    have hhigh := mem_Icc.mp (hB hr)
    have hmul := Nat.mul_le_mul_left w (show p.2 - 1 ≤ M - 1 by omega)
    exact mem_Icc.mpr ⟨by dsimp [encode]; omega, by dsimp [encode]; omega⟩
  have free : (S : Set ℕ).IsAPOfLengthFree k := by
    rw [apFree_iff hk]
    rintro ⟨a, d, hd, hall⟩
    have candidates (i : Fin k) : ∃ l t : ℕ, l ∈ A ∧ t ∈ B ∧ a + i.val * d = encode (l,t) := by
      obtain ⟨p, hp, e⟩ := mem_image.mp (hall i i.isLt)
      exact ⟨p.1, p.2, (mem_product.mp hp).1, (mem_product.mp hp).2, e.symm⟩
    choose L T hL hT e using candidates
    let low (i : ℕ) := if h : i < k then L ⟨i,h⟩ else 0
    let high (i : ℕ) := if h : i < k then T ⟨i,h⟩ else 0
    have lowMem (i : ℕ) (hi : i < k) : low i ∈ A := by
      simpa only [low, dif_pos hi] using hL ⟨i,hi⟩
    have highMem (i : ℕ) (hi : i < k) : high i ∈ B := by
      simpa only [high, dif_pos hi] using hT ⟨i,hi⟩
    have coded (i : ℕ) (hi : i < k) : a + i * d = low i + w * (high i - 1) := by
      simpa only [low, high, dif_pos hi, encode] using e ⟨i,hi⟩
    have signed (i : ℕ) (hi : i < k) :
        (a : ℤ) + i * d = (low i : ℤ) + w * ((high i : ℤ) - 1) := by
      have hpos := (mem_Icc.mp (hB (highMem i hi))).1
      have ee := congrArg (fun n : ℕ => (n : ℤ)) (coded i hi)
      simpa only [Nat.cast_add, Nat.cast_mul, Nat.cast_sub hpos, Nat.cast_one] using ee
    have recurrences (i : ℕ) (hi : i + 2 < k) :
        (low (i + 2) : ℤ) = 2 * (low (i + 1) : ℤ) - low i ∧
        (high (i + 2) : ℤ) = 2 * (high (i + 1) : ℤ) - high i := by
      have el : (low i : ℤ) + low (i + 2) - 2 * (low (i + 1) : ℤ) =
          (w : ℤ) * (2 * (high (i + 1) : ℤ) - high i - high (i + 2)) := by
        have e0 := signed i (by omega)
        have e1 := signed (i + 1) (by omega)
        have e2 := signed (i + 2) hi
        push_cast at e1 e2
        linear_combination -e0 - e2 + 2 * e1
      have hl0 := mem_Icc.mp (hA (lowMem i (by omega)))
      have hl1 := mem_Icc.mp (hA (lowMem (i + 1) (by omega)))
      have hl2 := mem_Icc.mp (hA (lowMem (i + 2) hi))
      have hwz : 0 < (w : ℤ) := by exact_mod_cast hw
      have hwidth : (w : ℤ) = 2 * (N : ℤ) - 1 := by
        dsimp [w]
        rw [Nat.cast_sub (by omega)]
        push_cast
        rfl
      have zeroLow := noCarry hwz (by omega) (by omega) el
      have zeroProduct : (w : ℤ) * (2 * (high (i + 1) : ℤ) - high i - high (i + 2)) = 0 :=
        el.symm.trans zeroLow
      have zeroHigh := (mul_eq_zero.mp zeroProduct).resolve_left hwz.ne'
      exact ⟨by omega, by omega⟩
    have lowAffine := affine (u := fun i => (low i : ℤ)) (k := k)
      (fun i hi => (recurrences i hi).1)
    have highAffine := affine (u := fun i => (high i : ℤ)) (k := k)
      (fun i hi => (recurrences i hi).2)
    have lowStep := affineStepZero hk freeA low lowMem _ lowAffine
    have highStep := affineStepZero hk freeB high highMem _ highAffine
    have lowEq : low 1 = low 0 := by omega
    have highEq : high 1 = high 0 := by omega
    have e0 := coded 0 (by omega)
    have e1 := coded 1 (by omega)
    rw [lowEq, highEq] at e1
    simp only [zero_mul, one_mul, add_zero] at e0 e1
    omega
  have cardinality : S.card = A.card * B.card :=
    (card_image_of_injOn injective).trans (card_product A B)
  rw [cardA, cardB, ← cardinality]
  exact card_le_r subset free

#print axioms productLowerBound

/-- Iteration gives a progression-free set whose size grows as a power on the digit scales. -/
theorem iteratedProductLowerBound {k N : ℕ} (hk : 1 < k) (hN : 2 ≤ N) (j : ℕ) :
    (r k N) ^ j ≤ r k (((2 * N - 1) ^ j + 1) / 2) := by
  let w := 2 * N - 1
  change (r k N) ^ j ≤ r k ((w ^ j + 1) / 2)
  have hw : Odd w := ⟨N - 1, by dsimp [w]; omega⟩
  have hscale : 2 * N = w + 1 := by dsimp [w]; omega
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
    let M := (w ^ j + 1) / 2
    have powOdd : Odd (w ^ j) := hw.pow
    obtain ⟨t, ht⟩ := powOdd
    have htM : M = t + 1 := by dsimp [M]; omega
    have next : (w ^ (j + 1) + 1) / 2 = N + w * (M - 1) := by
      rw [pow_succ', ht, htM, Nat.add_sub_cancel]
      have h : w * (2 * t + 1) + 1 = 2 * (N + w * t) := by
        calc
          _ = (w + 1) + 2 * (w * t) := by ring
          _ = _ := by rw [← hscale]; ring
      rw [h]
      omega
    rw [pow_succ', next]
    exact (Nat.mul_le_mul_left (r k N) ih).trans (productLowerBound hk hN)

#print axioms iteratedProductLowerBound


/-- An ordinary progression-free set in [1,N] also avoids nonzero-step cyclic
progressions modulo p once p is greater than twice the interval's diameter. -/
theorem intervalAvoidsCyclicProgressions {A : Finset ℕ} {k N p : ℕ}
    (hk : 1 < k) (hp : 2 * N < p + 2)
    (inside : A ⊆ Icc 1 N) (free : (A : Set ℕ).IsAPOfLengthFree k) :
    ∀ a d : ℕ, 0 < d → d < p → ∃ i < k, (a + i*d) % p ∉ A := by
  intro a d hd hdp
  by_contra! all
  let x (i : ℕ) := (a + i*d) % p
  let q (i : ℕ) := (a + i*d) / p
  have mem (i : ℕ) (hi : i < k) : x i ∈ A := all i hi
  have digit (i : ℕ) : (x i : ℤ) + (p : ℤ) * q i = (a : ℤ) + i*d := by
    exact_mod_cast Nat.mod_add_div (a+i*d) p
  have recurrence (i : ℕ) (hi : i + 2 < k) :
      (x (i+2) : ℤ) = 2 * (x (i+1) : ℤ) - x i := by
    have balance : (x i : ℤ) + x (i+2) - 2 * (x (i+1) : ℤ) =
        (p : ℤ) * (2 * (q (i+1) : ℤ) - q i - q (i+2)) := by
      have h0 := digit i
      have h1 := digit (i+1)
      have h2 := digit (i+2)
      push_cast at h1 h2
      linear_combination h0 + h2 - 2*h1
    have h0 := mem_Icc.mp (inside (mem i (by omega)))
    have h1 := mem_Icc.mp (inside (mem (i+1) (by omega)))
    have h2 := mem_Icc.mp (inside (mem (i+2) hi))
    have zero := noCarry (show (0 : ℤ) < p by omega) (by omega) (by omega) balance
    omega
  have linear := affine (u := fun i => (x i : ℤ)) (k := k) recurrence
  have zero := affineStepZero hk free x mem ((x 1 : ℤ) - x 0) linear
  have equal : x 1 = x 0 := by omega
  have modulo : a+d ≡ a+0 [MOD p] := by
    change (a+d) % p = (a+0) % p
    simpa [x] using equal
  have cancel := Nat.ModEq.add_left_cancel' a modulo
  change d % p = 0 % p at cancel
  simp [Nat.mod_eq_of_lt hdp, Nat.ne_of_gt hd] at cancel

#print axioms intervalAvoidsCyclicProgressions


abbrev CyclicAPFree (S : Finset ℕ) (k p : ℕ) : Prop :=
  ∀ a d : ℕ, 0 < d → d < p → ∃ i < k, (a + i*d) % p ∉ S

/-- The maximum size of a progression-free subset of residues modulo p.
A progression must have a nonzero step modulo p, even for a composite modulus. -/
noncomputable def cyclicExtremalNumber (k p : ℕ) : ℕ := by
  classical
  exact ((range p).powerset.filter fun S => CyclicAPFree S k p).sup card

theorem cyclicExtremalNumber_le {k p : ℕ} (hk : 1 < k) :
    cyclicExtremalNumber k p ≤ r k p := by
  classical
  unfold cyclicExtremalNumber
  apply Finset.sup_le_iff.mpr
  intro S hS
  obtain ⟨inside, avoids⟩ := mem_filter.mp hS
  have within := mem_powerset.mp inside
  let T := S.map ⟨Nat.succ, Nat.succ_injective⟩
  have subset : T ⊆ Icc 1 p := by
    intro y hy
    obtain ⟨x, hx, hxy⟩ := mem_map.mp hy
    change x+1 = y at hxy
    have hxlt := mem_range.mp (within hx)
    exact mem_Icc.mpr ⟨by omega, by omega⟩
  have free : (T : Set ℕ).IsAPOfLengthFree k := by
    rw [apFree_iff hk]
    rintro ⟨a, d, hd, h⟩
    have ha : 1 ≤ a := by
      simpa using (mem_Icc.mp (subset (h 0 (by omega)))).1
    have ha₁ : a+d ≤ p := by
      simpa using (mem_Icc.mp (subset (h 1 (by omega)))).2
    obtain ⟨i, hi, missing⟩ := avoids (a-1) d hd (by omega)
    obtain ⟨x, hx, eq⟩ := mem_map.mp (h i hi)
    change x+1 = a+i*d at eq
    rw [show a-1+i*d = x by omega, Nat.mod_eq_of_lt (mem_range.mp (within hx))] at missing
    exact missing hx
  simpa [T] using card_le_r subset free

theorem interval_le_cyclicExtremalNumber {k p : ℕ} (hk : 1 < k) (hp : 2 ≤ p) :
    r k ((p+1)/2) ≤ cyclicExtremalNumber k p := by
  classical
  obtain ⟨A, hA, free, hcard⟩ := exists_maximizer hk ((p+1)/2)
  rw [hcard]
  unfold cyclicExtremalNumber
  apply le_sup
  refine mem_filter.mpr ⟨mem_powerset.mpr ?_, intervalAvoidsCyclicProgressions hk
    (by omega) hA free⟩
  intro x hx
  have h := (mem_Icc.mp (hA hx)).2
  exact mem_range.mpr (by omega)

/-- The cyclic and interval extrema differ by at most a factor of two. -/
theorem compareCyclicAndInterval {k p : ℕ} (hk : 1 < k) (hp : 2 ≤ p) :
    cyclicExtremalNumber k p ≤ r k p ∧ r k p ≤ 2 * cyclicExtremalNumber k p := by
  refine ⟨cyclicExtremalNumber_le hk, ?_⟩
  calc
    r k p ≤ r k (2 * ((p+1)/2)) := r_mono hk (by omega)
    _ ≤ 2 * r k ((p+1)/2) := r_mul_le hk ((p+1)/2) 2
    _ ≤ 2 * cyclicExtremalNumber k p :=
      Nat.mul_le_mul_left 2 (interval_le_cyclicExtremalNumber hk hp)

#print axioms compareCyclicAndInterval


private lemma exists_cyclic_maximizer {k : ℕ} (hk : 0 < k) (p : ℕ) :
    ∃ S ⊆ range p, CyclicAPFree S k p ∧ cyclicExtremalNumber k p = S.card := by
  classical
  let pool := (range p).powerset.filter fun S => CyclicAPFree S k p
  have empty_mem : (∅ : Finset ℕ) ∈ pool :=
    mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _), fun a d hd hdp => ⟨0, hk, by simp⟩⟩
  obtain ⟨S, hS, hcard⟩ := exists_mem_eq_sup pool ⟨∅, empty_mem⟩ card
  have h := mem_filter.mp hS
  exact ⟨S, mem_powerset.mp h.1, h.2, hcard⟩

/-- Cyclic progression-free sets can be compounded in a mixed radix,
including when the moduli are composite or share prime factors. -/
theorem cyclicExtremalNumber_mul_ge {k p q : ℕ} (hk : 0 < k) (hp : 0 < p) :
    cyclicExtremalNumber k p * cyclicExtremalNumber k q ≤ cyclicExtremalNumber k (p*q) := by
  classical
  obtain ⟨D, hD, avoidsD, cardD⟩ := exists_cyclic_maximizer hk p
  obtain ⟨E, hE, avoidsE, cardE⟩ := exists_cyclic_maximizer hk q
  let encode (u : ℕ × ℕ) := u.1 + p*u.2
  let S := (D.product E).image encode
  have digits (u : ℕ × ℕ) (hu : u ∈ D.product E) :
      encode u % p = u.1 ∧ encode u / p = u.2 := by
    have ht := mem_range.mp (hD (mem_product.mp hu).1)
    exact ⟨by simp [encode, Nat.mod_eq_of_lt ht],
      by simp [encode, Nat.add_mul_div_left _ _ hp, Nat.div_eq_of_lt ht]⟩
  have inj : Set.InjOn encode (D.product E : Set (ℕ × ℕ)) := by
    intro u hu v hv eq
    apply Prod.ext
    · rw [← (digits u hu).1, eq, (digits v hv).1]
    · rw [← (digits u hu).2, eq, (digits v hv).2]
  have within : S ⊆ range (p*q) := by
    intro x hx
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hx
    have hd := mem_range.mp (hD (mem_product.mp hu).1)
    have he := mem_range.mp (hE (mem_product.mp hu).2)
    have h := Nat.mul_le_mul_left p (show u.2 + 1 ≤ q by omega)
    rw [Nat.mul_succ] at h
    apply mem_range.mpr
    dsimp [encode]
    omega
  have free : CyclicAPFree S k (p*q) := by
    intro a d hd hdp
    by_contra! all
    have divisible : d % p = 0 := by
      by_contra! nd
      obtain ⟨i, hi, miss⟩ := avoidsD a (d%p) (by omega) (Nat.mod_lt _ hp)
      obtain ⟨u, hu, e⟩ := mem_image.mp (all i hi)
      have step : (a + i*(d%p)) % p = (a+i*d) % p := by
        rw [Nat.add_mod a (i*(d%p)) p, Nat.mul_mod_mod, ← Nat.add_mod]
      rw [step, ← Nat.mod_mul_right_mod (a+i*d) p q, ← e, (digits u hu).1] at miss
      exact miss (mem_product.mp hu).1
    obtain ⟨t, rfl⟩ := Nat.dvd_of_mod_eq_zero divisible
    have ht : 0 < t := by
      by_contra! h
      have : t = 0 := by omega
      simp [this] at hd
    have htq : t < q := by
      by_contra! h
      exact hdp.not_ge (Nat.mul_le_mul_left p h)
    obtain ⟨i, hi, miss⟩ := avoidsE (a/p) t ht htq
    obtain ⟨u, hu, e⟩ := mem_image.mp (all i hi)
    have step : (a+i*(p*t)) % (p*q) / p = (a/p+i*t) % q := by
      rw [Nat.mod_mul_right_div_self, show i*(p*t) = p*(i*t) by ring,
        Nat.add_mul_div_left _ _ hp]
    rw [← step, ← e, (digits u hu).2] at miss
    exact miss (mem_product.mp hu).2
  have hcard : S.card = D.card * E.card :=
    (card_image_of_injOn inj).trans (card_product D E)
  rw [cardD, cardE, ← hcard]
  unfold cyclicExtremalNumber
  exact le_sup (mem_filter.mpr ⟨mem_powerset.mpr within, free⟩)

#print axioms cyclicExtremalNumber_mul_ge


/-- Interval extrema are supermultiplicative with a factor-two loss. -/
theorem intervalProductFactorTwo {k p q : ℕ} (hk : 1 < k) (hp : 0 < p) (hq : 0 < q) :
    r k p * r k q ≤ 2 * r k (p*q) := by
  let n := (p+1)/2
  have hp2 : p ≤ 2*n := by dsimp [n]; omega
  have hm : r k p ≤ 2 * r k n :=
    (r_mono hk hp2).trans (r_mul_le hk n 2)
  have hs : r k n * r k q ≤ r k (p*q) := by
    by_cases hn : 2 ≤ n
    · have hn' : n ≤ p := by dsimp [n]; omega
      have hwidth : 2*n - 1 ≤ p := by dsimp [n]; omega
      have hstep : p + p*(q-1) = p*q := by
        rw [add_comm, ← Nat.mul_succ, show (q-1).succ = q by omega]
      have length : n + (2*n-1)*(q-1) ≤ p*q :=
        (Nat.add_le_add hn' (Nat.mul_le_mul_right (q-1) hwidth)).trans_eq hstep
      exact (productLowerBound hk hn).trans (r_mono hk length)
    · obtain ⟨A, hA, _, hcard⟩ := exists_maximizer hk n
      have ha : r k n ≤ n := hcard.le.trans (by simpa using card_le_card hA)
      have hqle : q ≤ p*q := by simpa using Nat.mul_le_mul_right q (show 1 ≤ p by omega)
      calc
        _ ≤ 1 * r k q := Nat.mul_le_mul_right _ (by omega)
        _ = r k q := one_mul _
        _ ≤ _ := r_mono hk hqle
  exact (Nat.mul_le_mul_right (r k q) hm).trans
    (by simpa [Nat.mul_assoc] using Nat.mul_le_mul_left 2 hs)

#print axioms intervalProductFactorTwo


/-- The factor two in the cyclic-to-interval comparison cannot be reduced uniformly. -/
theorem cyclicComparisonSharp : cyclicExtremalNumber 3 2 = 1 ∧ r 3 2 = 2 := by
  have rTwo : r 3 2 = 2 := by
    apply le_antisymm
    · obtain ⟨A, hA, _, hcard⟩ := exists_maximizer (k := 3) (by decide) 2
      rw [hcard]
      simpa using card_le_card hA
    · have free : ((Icc 1 2 : Finset ℕ) : Set ℕ).IsAPOfLengthFree 3 := by
        rw [← show ((3 : ℕ) : ℕ∞) = 3 by decide, apFree_iff (k := 3) (by decide)]
        rintro ⟨a, d, hd, h⟩
        have h₀ := (mem_Icc.mp (h 0 (by decide))).1
        have h₂ := (mem_Icc.mp (h 2 (by decide))).2
        omega
      have lower := card_le_r (Subset.rfl : Icc 1 2 ⊆ Icc 1 2) free
      simpa using lower
  obtain ⟨S, sub, free, size⟩ := exists_cyclic_maximizer (k := 3) (by decide) 2
  have upper : S.card ≤ 1 := by
    by_contra! h
    have all : S = range 2 := Finset.eq_of_subset_of_card_le sub (by simpa using Nat.succ_le_of_lt h)
    obtain ⟨i, hi, missing⟩ := free 0 1 (by decide) (by decide)
    exact missing (by rw [all]; exact mem_range.mpr (Nat.mod_lt _ (by decide)))
  have lower := (compareCyclicAndInterval (k := 3) (p := 2) (by decide) (by decide)).2
  exact ⟨by omega, rTwo⟩

#print axioms cyclicComparisonSharp

end Erdos142ProductBound
