import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3

/-! An upper bound close to a block endpoint `m * k`.
The packing argument extends the `m * k - 1` argument shared by Pixelstorm44.
-/

namespace Erdos142AdjacentEndpoint

open Finset Erdos142 OMA.R_Erdos142_erdos_142_variants_lower_R3

/-- If a hole lies away from the last residue classes, it can be excluded
from a packing of `t` disjoint consecutive `k`-blocks. -/
private lemma manyHoles {k t slack : ℕ} (hk : 0 < k) (hslack : 0 < slack) (hgap : slack < k) {S : Finset ℕ}
    (free : (S : Set ℕ).IsAPOfLengthFree k) {x : ℕ}
    (hx : x ∈ Icc 1 ((t + 1) * k - slack)) (hmiss : x ∉ S)
    (hres : 0 < x % k ∧ x % k ≤ k - slack) :
    t + 1 ≤ (Icc 1 ((t + 1) * k - slack) \ S).card := by
  classical
  let q := x / k
  let start (i : ℕ) := i * k + if i < q then 1 else k - slack + 1
  let holes := Icc 1 ((t + 1) * k - slack) \ S
  have hxholes : x ∈ holes := mem_sdiff.mpr ⟨hx, hmiss⟩
  have xDivision : x = q * k + x % k := by
    dsimp [q]
    simpa [Nat.mul_comm, Nat.add_comm] using (Nat.mod_add_div x k).symm
  have missed (i : Fin t) : ∃ j < k, start i.val + j ∉ S := by
    by_contra! all
    exact (apFree_iff (by omega : 1 < k)).mp free
      ⟨start i.val, 1, by decide, by simpa using all⟩
  let hole (i : Fin t) := start i.val + Classical.choose (missed i)
  have range (i : Fin t) : start i.val ≤ hole i ∧ hole i ≤ start i.val + (k - 1) := by
    have h := (Classical.choose_spec (missed i)).1
    dsimp [hole]
    omega
  have memHoles (i : Fin t) : hole i ∈ holes := by
    have hi := range i
    have hmul := Nat.mul_le_mul_right k (show i.val + 1 ≤ t by omega)
    rw [Nat.add_mul, one_mul] at hmul
    have hNk : (t + 1) * k = t * k + k := by rw [Nat.add_mul, one_mul]
    refine mem_sdiff.mpr ⟨mem_Icc.mpr ?_, (Classical.choose_spec (missed i)).2⟩
    dsimp [start] at hi
    split_ifs at hi <;> omega
  have notX (i : Fin t) : hole i ≠ x := by
    have hi := range i
    dsimp [start] at hi
    split_ifs at hi with h
    · have hmul := Nat.mul_le_mul_right k (show i.val + 1 ≤ q by omega)
      rw [Nat.add_mul, one_mul] at hmul
      omega
    · have hmul := Nat.mul_le_mul_right k (show q ≤ i.val by omega)
      omega
  have separated {i j : ℕ} (hij : i < j) : start i + (k - 1) < start j := by
    have hmul := Nat.mul_le_mul_right k (show i + 1 ≤ j by omega)
    rw [Nat.add_mul, one_mul] at hmul
    dsimp [start]
    split_ifs <;> omega
  have distinct : Function.Injective hole := by
    intro i j heq
    apply Fin.ext
    have hi := range i
    have hj := range j
    rcases lt_trichotomy i.val j.val with h | h | h
    · have := separated h
      omega
    · exact h
    · have := separated h
      omega
  have hcard : t ≤ (holes.erase x).card := by
    have h := Finset.card_le_card_of_injOn (s := (univ : Finset (Fin t)))
      (t := holes.erase x) hole
      (fun i _ => mem_erase.mpr ⟨notX i, memHoles i⟩)
      (fun _ _ _ _ h => distinct h)
    simpa using h
  have herase := Finset.card_erase_add_one hxholes
  change t + 1 ≤ holes.card
  omega

/-- For a divisor `p ≥ 3` of the progression length and `p ≤ m`, an interval of
length `m * k - slack` requires at least `m` holes. -/
theorem adjacentEndpoint {m k p slack : ℕ} (hkpos : 0 < k) (hs : 0 < slack)
    (hsp : slack < p) (hdiv : p ∣ k) (hm : p ≤ m) : r k (m * k - slack) ≤ m * (k - 1) - slack := by
  have hk : p ≤ k := Nat.le_of_dvd hkpos hdiv
  obtain ⟨t, rfl⟩ : ∃ t : ℕ, m = t + 1 := ⟨m - 1, by omega⟩
  obtain ⟨S, hS, hfree, hcard⟩ := exists_maximizer (by omega : 1 < k) ((t + 1) * k - slack)
  obtain ⟨i, hi, hmiss⟩ : ∃ i < k, 1 + i * p ∉ S := by
    by_contra! hall
    exact (apFree_iff (by omega : 1 < k)).mp hfree ⟨1, p, by omega, hall⟩
  let x := 1 + i * p
  have hx : x ∈ Icc 1 ((t + 1) * k - slack) := by
    have h1 := Nat.mul_le_mul_left i hm
    have h2 := Nat.mul_le_mul_right (t + 1) (show i + 1 ≤ k by omega)
    rw [Nat.add_mul, one_mul, Nat.mul_comm k] at h2
    exact mem_Icc.mpr ⟨by dsimp [x]; omega, by dsimp [x]; omega⟩
  have noX : ¬ p ∣ x := by
    intro h
    have hone := (Nat.dvd_add_left (dvd_mul_left p i)).mp h
    exact (by omega : p ≠ 1) (Nat.dvd_one.mp hone)
  have hres : 0 < x % k ∧ x % k ≤ k - slack := by
    have hlt := Nat.mod_lt x hkpos
    have hne0 : x % k ≠ 0 := fun h => noX (hdiv.trans (Nat.dvd_of_mod_eq_zero h))
    refine ⟨by omega, ?_⟩
    by_contra! h
    let offset := k - x % k
    have hpos : 0 < 1 + offset := by omega
    have hsmall : 1 + offset < p := by dsimp [offset]; omega
    have hmod := Nat.mod_add_div x k
    have hEq : x + offset = k * (x / k + 1) := by
      rw [Nat.mul_add, mul_one]
      dsimp [offset]
      omega
    have hsum : p ∣ x + offset := hdiv.trans ⟨x / k + 1, hEq⟩
    rw [show x + offset = (1 + offset) + i * p by dsimp [x]; omega] at hsum
    exact (not_le_of_gt hsmall) (Nat.le_of_dvd hpos ((Nat.dvd_add_left (dvd_mul_left p i)).mp hsum))
  have hh := manyHoles hkpos hs (lt_of_lt_of_le hsp hk) hfree hx hmiss hres
  rw [Finset.card_sdiff_of_subset hS, Nat.card_Icc] at hh
  have hmul : (t + 1) * (k - 1) + (t + 1) = (t + 1) * k := by
    rw [← Nat.mul_succ]
    congr 1
    omega
  omega

#print axioms adjacentEndpoint

/-- Coprime steps hit residue zero. The modular-inverse argument is from the
Erdős 142 team notes by Pixelstorm44. -/
private lemma residueHit {k d : ℕ} (hk : 1 < k) (h : d.Coprime k) (a : ℕ) :
    ∃ i < k, k ∣ a + i * d := by
  have : NeZero k := ⟨by omega⟩
  let u := ZMod.unitOfCoprime d h
  let z : ZMod k := -(a : ZMod k) * ↑u⁻¹
  refine ⟨z.val, z.val_lt, (ZMod.natCast_eq_zero_iff ..).mp ?_⟩
  push_cast
  rw [ZMod.natCast_zmod_val, ← ZMod.coe_unitOfCoprime d h]
  change (a : ZMod k) + (-(a : ZMod k) * ↑u⁻¹) * ↑u = 0
  rw [mul_assoc, ← Units.val_mul, inv_mul_cancel, Units.val_one, mul_one, add_neg_cancel]

/-- At the first interval admitting a progression of step `k.minFac`,
exactly `k.minFac` holes are necessary and sufficient. -/
theorem firstNoncoprimeStep {k : ℕ} (hk : 1 < k) :
    r k (k.minFac * (k - 1) + 1) = k.minFac * (k - 1) + 1 - k.minFac := by
  classical
  let p := k.minFac
  let N := p * (k - 1) + 1
  change r k N = N - p
  have hp : 2 ≤ p := (Nat.minFac_prime (by omega : k ≠ 1)).two_le
  have hdvd : p ∣ k := Nat.minFac_dvd k
  have hpk : p ≤ k := Nat.le_of_dvd (by omega) hdvd
  have scale : p * (k - 1) + p = p * k := by
    rw [← Nat.mul_succ]
    congr 1
    omega
  have hN : p * k - (p - 1) = N := by dsimp [N]; omega
  have hNlt : N < p * k := by dsimp [N]; omega
  have hupper := adjacentEndpoint (m := p) (k := k) (p := p) (slack := p - 1)
    (by omega) (by omega) (by omega) hdvd le_rfl
  rw [hN] at hupper
  refine le_antisymm (hupper.trans (by dsimp [N]; omega)) ?_
  let excluded := insert 1 ((Icc 1 (p - 1)).image fun j => j * k)
  let S := Icc 1 N \ excluded
  have hexcluded : excluded ⊆ Icc 1 N := by
    intro x hx
    rcases mem_insert.mp hx with rfl | hx
    · exact mem_Icc.mpr ⟨le_rfl, by dsimp [N]; omega⟩
    · obtain ⟨j, hj, rfl⟩ := mem_image.mp hx
      obtain ⟨hj1, hj2⟩ := mem_Icc.mp hj
      have hprod := Nat.mul_le_mul_right k (show j + 1 ≤ p by omega)
      rw [Nat.add_mul, one_mul] at hprod
      exact mem_Icc.mpr ⟨Nat.mul_pos (by omega) (by omega), by dsimp [N]; omega⟩
  have hcount : excluded.card ≤ p := by
    have hc := Finset.card_insert_le 1 ((Icc 1 (p - 1)).image fun j => j * k)
    have hi : ((Icc 1 (p - 1)).image fun j => j * k).card ≤ (Icc 1 (p - 1)).card :=
      Finset.card_image_le
    rw [Nat.card_Icc] at hi
    change excluded.card ≤ _ at hc
    omega
  have free : (S : Set ℕ).IsAPOfLengthFree k := by
    rw [apFree_iff hk]
    rintro ⟨a, d, hd, hA⟩
    have first := mem_sdiff.mp (show a + 0 * d ∈ S from hA 0 (by omega))
    simp only [zero_mul, add_zero] at first
    have ha0 := (mem_Icc.mp first.1).1
    have ha1 : a ≠ 1 := fun h => first.2 (mem_insert.mpr (Or.inl h))
    have last := (mem_Icc.mp (mem_sdiff.mp (hA (k - 1) (by omega))).1).2
    have hsmall : d < p := by
      by_contra! hlarge
      have hmul := Nat.mul_le_mul_left (k - 1) hlarge
      rw [Nat.mul_comm (k - 1) p] at hmul
      dsimp [N] at last
      omega
    obtain ⟨i, hi, hdiv⟩ := residueHit hk (Nat.coprime_of_lt_minFac (by omega : d ≠ 0) hsmall).symm a
    have hit := mem_sdiff.mp (hA i hi)
    obtain ⟨q, hqeq⟩ := hdiv
    obtain ⟨hlo, hup⟩ := mem_Icc.mp hit.1
    have hqpos : 1 ≤ q := by
      by_contra! h
      have hz : q = 0 := by omega
      simp [hz] at hqeq
      omega
    have hqsmall : q < p := by
      by_contra! h
      have hmul := Nat.mul_le_mul_left k h
      rw [Nat.mul_comm k p] at hmul
      omega
    apply hit.2
    refine mem_insert_of_mem (mem_image.mpr ⟨q, mem_Icc.mpr ⟨hqpos, by omega⟩, ?_⟩)
    simpa [Nat.mul_comm] using hqeq.symm
  refine le_trans ?_ (card_le_r (Finset.sdiff_subset : S ⊆ Icc 1 N) free)
  change N - p ≤ (Icc 1 N \ excluded).card
  rw [Finset.card_sdiff_of_subset hexcluded, Nat.card_Icc]
  omega

#print axioms firstNoncoprimeStep

end Erdos142AdjacentEndpoint
