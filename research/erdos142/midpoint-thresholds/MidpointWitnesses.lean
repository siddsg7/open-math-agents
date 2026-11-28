import Mathlib

namespace MidpointWitnesses

/-- A decidable finite test for absence of an increasing midpoint triple. -/
def safe (s : Finset ℕ) : Bool :=
  decide (∀ a ∈ s, ∀ b ∈ s, a < b → 2*b-a ∉ s)

theorem safe_of_free {s : Finset ℕ} (hs : ThreeAPFree (s : Set ℕ)) : safe s = true := by
  rw [safe, decide_eq_true_eq]
  intro a ha b hb hab hc
  have h := hs ha hb hc (by omega : a + (2*b-a) = b+b)
  omega

theorem cap_of_check (s : Finset ℕ) (m : ℕ)
    (cert : ∀ t ∈ s.powersetCard m, safe t = false)
    {a : Finset ℕ} (ha : a ⊆ s) (hf : ThreeAPFree (a : Set ℕ)) : a.card < m := by
  by_contra! h
  obtain ⟨t, ht, hcard⟩ := Finset.exists_subset_card_eq h
  have member : t ∈ s.powersetCard m := Finset.mem_powersetCard.mpr ⟨ht.trans ha, hcard⟩
  have valid : ThreeAPFree (t : Set ℕ) := by
    intro x hx y hy z hz he
    exact hf (ht hx) (ht hy) (ht hz) he
  have := cert t member
  simp [safe_of_free valid] at this

def eleven : Finset ℕ := {0,2,4,6,8,9,10,12,14,16,18}

set_option maxRecDepth 50000 in
set_option maxHeartbeats 0 in
theorem eleven_cap {a : Finset ℕ} (ha : a ⊆ eleven) (hf : ThreeAPFree (a : Set ℕ)) :
    a.card < 6 := cap_of_check eleven 6 (by decide +kernel) ha hf

def thirteen : Finset ℕ := {0,2,4,6,8,10,11,12,14,16,18,20,22}

set_option maxRecDepth 50000 in
set_option maxHeartbeats 0 in
theorem thirteen_cap {a : Finset ℕ} (ha : a ⊆ thirteen) (hf : ThreeAPFree (a : Set ℕ)) :
    a.card < 7 := cap_of_check thirteen 7 (by decide +kernel) ha hf

theorem thirteen_card : thirteen.card = 13 := by decide +kernel

def sixteen : Finset ℕ := {0,2,4,6,8,10,11,12,13,14,15,16,17,20,22,24}

set_option maxRecDepth 50000 in
set_option maxHeartbeats 0 in
theorem sixteen_cap {a : Finset ℕ} (ha : a ⊆ sixteen) (hf : ThreeAPFree (a : Set ℕ)) :
    a.card < 8 := cap_of_check sixteen 8 (by decide +kernel) ha hf

theorem sixteen_card : sixteen.card = 16 := by decide +kernel

end MidpointWitnesses
#print axioms MidpointWitnesses.eleven_cap
#print axioms MidpointWitnesses.thirteen_cap
#print axioms MidpointWitnesses.sixteen_cap
