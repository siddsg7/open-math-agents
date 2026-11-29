import FormalConjectures.ErdosProblems.«142»
import Mathlib

/-! Finite lower bounds for the progression-free extremal function in Erdős Problem 142. -/

namespace Erdos142Finite

/-- A finite interval subset represented by a natural-number bit mask. -/
def witness (N bits : ℕ) : Finset ℕ :=
  (Finset.Icc 1 N).filter fun i => bits.testBit i = true

-- The set-to-progression conversion follows the argument in Left to Solve's
-- Erdos142.erdos_142.variants.lower.R2.H1.R1 reduction.
private lemma free_of_noAP {V : Finset ℕ} {k : ℕ} (hk : 1 < k)
    (hno : ¬ ∃ a d : ℕ, 0 < d ∧ ∀ i < k, a + i * d ∈ V) :
    (V : Set ℕ).IsAPOfLengthFree k := by
  have hk' : (1 : ℕ∞) < (k : ℕ∞) := by exact_mod_cast hk
  intro T hsub hT
  obtain ⟨a, d, hcard, hterms⟩ := hT
  have hmem (i : ℕ) (hi : i < k) : a + i * d ∈ T := by
    rw [hterms]
    exact ⟨i, by exact_mod_cast hi, by simp⟩
  have hd : 0 < d := by
    by_contra! h
    have he : d = 0 := Nat.eq_zero_of_le_zero h
    have hs : T = {a} := by
      apply Set.Subset.antisymm
      · rw [hterms, he]
        rintro _ ⟨i, -, rfl⟩
        simp
      · apply Set.singleton_subset_iff.mpr
        simpa using hmem 0 (by omega)
    rw [hs] at hcard
    exact hk'.ne (by simpa using hcard)
  exact (hno ⟨a, d, hd, fun i hi => hsub (hmem i hi)⟩).elim

/-- Starting positions of progressions, found by intersecting shifted witness masks.
This finite certificate uses the bit-intersection method shared by carlgauss221. -/
private def starts (bits d : ℕ) : ℕ → ℕ
  | 0 => bits
  | k + 1 => starts bits d k &&& (bits >>> (k * d))

private lemma starts_testBit {bits a d : ℕ} (first : bits.testBit a = true) (k : ℕ)
    (every : ∀ i < k, bits.testBit (a + i * d) = true) :
    (starts bits d k).testBit a = true := by
  induction k with
  | zero => exact first
  | succ k ih =>
    rw [starts, Nat.testBit_and, Nat.testBit_shiftRight, Bool.and_eq_true]
    exact ⟨ih (fun i hi => every i (by omega)), by simpa [Nat.add_comm] using every k (by omega)⟩

/-- Translate a finite bit-mask certificate to the project's extremal function. -/
theorem certifiedLowerBound {N k bits size : ℕ} (hk : 1 < k)
    (hsize : size ≤ (witness N bits).card)
    (checked : ∀ d : Fin (N + 1), 0 < d.val → starts bits d.val k = 0) :
    size ≤ Erdos142.r k N := by
  have subset : witness N bits ⊆ Finset.Icc 1 N := Finset.filter_subset _ _
  have hfree : ((witness N bits : Finset ℕ) : Set ℕ).IsAPOfLengthFree k := by
    apply free_of_noAP hk
    rintro ⟨a, d, hd, happ⟩
    have h0 := Finset.mem_Icc.mp (subset (happ 0 (by omega)))
    have h1 := Finset.mem_Icc.mp (subset (happ 1 (by omega)))
    have hdd : d < N + 1 := by simp only [one_mul] at h1; omega
    have hzero := checked ⟨d, hdd⟩ hd
    have every (i : ℕ) (hi : i < k) : bits.testBit (a + i * d) = true :=
      (Finset.mem_filter.mp (happ i hi)).2
    have first : bits.testBit a = true := by simpa using every 0 (by omega)
    have hm := starts_testBit first k every
    change starts bits d k = 0 at hzero
    rw [hzero] at hm
    simp at hm
  apply hsize.trans
  change (witness N bits).card ≤ sSup
    {Finset.card S | (S : Finset ℕ) (_ : S ⊆ Finset.Icc 1 N) (_ : (S : Set ℕ).IsAPOfLengthFree k)}
  apply le_csSup
  · refine ⟨N, ?_⟩
    rintro _ ⟨S, hS, _, rfl⟩
    exact (Finset.card_le_card hS).trans (by simp)
  · exact ⟨witness N bits, subset, hfree, rfl⟩

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_119_lower : 68 ≤ Erdos142.r 5 119 := by
  exact certifiedLowerBound (bits := 1286345952199162222164500720780041970) (by decide) (by decide) (by decide)

#print axioms r5_119_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_120_lower : 69 ≤ Erdos142.r 5 120 := by
  exact certifiedLowerBound (bits := 2315203726033704120898978128570605238) (by decide) (by decide) (by decide)

#print axioms r5_120_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r6_151_lower : 96 ≤ Erdos142.r 6 151 := by
  exact certifiedLowerBound (bits := 3009881155178334851388557817211698515764246462) (by decide) (by decide) (by decide)

#print axioms r6_151_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_121_lower : 70 ≤ Erdos142.r 5 121 := by
  exact certifiedLowerBound (bits := 4970604654921838313618906344770985590) (by decide) (by decide) (by decide)

#print axioms r5_121_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_124_lower : 71 ≤ Erdos142.r 5 124 := by
  exact certifiedLowerBound (bits := 31537667238464971113434222782266984182) (by decide) (by decide) (by decide)

#print axioms r5_124_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_125_lower : 72 ≤ Erdos142.r 5 125 := by
  exact certifiedLowerBound (bits := 74065142959593399115010985114235264758) (by decide) (by decide) (by decide)

#print axioms r5_125_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_128_lower : 73 ≤ Erdos142.r 5 128 := by
  exact certifiedLowerBound (bits := 658597829582737965528853849657348611830) (by decide) (by decide) (by decide)

#print axioms r5_128_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_131_lower : 74 ≤ Erdos142.r 5 131 := by
  exact certifiedLowerBound (bits := 5092965863865502443165995247707929960182) (by decide) (by decide) (by decide)

#print axioms r5_131_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_132_lower : 75 ≤ Erdos142.r 5 132 := by
  exact certifiedLowerBound (bits := 10537766707295691674589936370167544798966) (by decide) (by decide) (by decide)

#print axioms r5_132_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_134_lower : 76 ≤ Erdos142.r 5 134 := by
  exact certifiedLowerBound (bits := 32315818069452814975806387957605099855606) (by decide) (by decide) (by decide)

#print axioms r5_134_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_135_lower : 77 ≤ Erdos142.r 5 135 := by
  exact certifiedLowerBound (bits := 75871919860734216812450334478296314207990) (by decide) (by decide) (by decide)

#print axioms r5_135_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_136_lower : 78 ≤ Erdos142.r 5 136 := by
  exact certifiedLowerBound (bits := 162954991573198694676174470377865304792822) (by decide) (by decide) (by decide)

#print axioms r5_136_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_139_lower : 79 ≤ Erdos142.r 5 139 := by
  exact certifiedLowerBound (bits := 1033978696930312092973923390791588778860278) (by decide) (by decide) (by decide)

#print axioms r5_139_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r4_147_lower : 59 ≤ Erdos142.r 4 147 := by
  exact certifiedLowerBound (bits := 331066189735254358603444938473510308024294006) (by decide) (by decide) (by decide)

#print axioms r4_147_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_140_lower : 80 ≤ Erdos142.r 5 140 := by
  exact certifiedLowerBound (bits := 2427687705009468645181588462416013400727286) (by decide) (by decide) (by decide)

#print axioms r5_140_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_141_lower : 81 ≤ Erdos142.r 5 141 := by
  exact certifiedLowerBound (bits := 5215450835756018767262402614596033290358518) (by decide) (by decide) (by decide)

#print axioms r5_141_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_142_lower : 82 ≤ Erdos142.r 5 142 := by
  exact certifiedLowerBound (bits := 10790611380968574815025730814790053604155126) (by decide) (by decide) (by decide)

#print axioms r5_142_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_144_lower : 83 ≤ Erdos142.r 5 144 := by
  exact certifiedLowerBound (bits := 33091356579499197956561449087438415110135542) (by decide) (by decide) (by decide)

#print axioms r5_144_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_145_lower : 84 ≤ Erdos142.r 5 145 := by
  exact certifiedLowerBound (bits := 77691281097952895115872570957358047840952054) (by decide) (by decide) (by decide)

#print axioms r5_145_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_151_lower : 85 ≤ Erdos142.r 5 151 := by
  exact certifiedLowerBound (bits := 2932186666509872657232444509856348320606445302) (by decide) (by decide) (by decide)

#print axioms r5_151_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_152_lower : 86 ≤ Erdos142.r 5 152 := by
  exact certifiedLowerBound (bits := 8641177437333712181465588387654328866137431798) (by decide) (by decide) (by decide)

#print axioms r5_152_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_155_lower : 88 ≤ Erdos142.r 5 155 := by
  exact certifiedLowerBound (bits := 77416667058726813537486944834632722238655946358) (by decide) (by decide) (by decide)

#print axioms r5_155_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_159_lower : 89 ≤ Erdos142.r 5 159 := by
  exact certifiedLowerBound (bits := 1084267359043862820578548279491149891011962722038) (by decide) (by decide) (by decide)

#print axioms r5_159_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_161_lower : 90 ≤ Erdos142.r 5 161 := by
  exact certifiedLowerBound (bits := 5467300508957795709813353199055459110545719549686) (by decide) (by decide) (by decide)

#print axioms r5_161_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_162_lower : 91 ≤ Erdos142.r 5 162 := by
  exact certifiedLowerBound (bits := 11313134227504789661462114792571418186573965680374) (by decide) (by decide) (by decide)

#print axioms r5_162_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_164_lower : 92 ≤ Erdos142.r 5 164 := by
  exact certifiedLowerBound (bits := 34698586279589078037299172471249088318173261061878) (by decide) (by decide) (by decide)

#print axioms r5_164_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_165_lower : 93 ≤ Erdos142.r 5 165 := by
  exact certifiedLowerBound (bits := 81466595466483028399298834775895688745303940521718) (by decide) (by decide) (by decide)

#print axioms r5_165_lower

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem r5_166_lower : 94 ≤ Erdos142.r 5 166 := by
  exact certifiedLowerBound (bits := 175002181763314032085949953995549218126425510633206) (by decide) (by decide) (by decide)

#print axioms r5_166_lower

end Erdos142Finite
