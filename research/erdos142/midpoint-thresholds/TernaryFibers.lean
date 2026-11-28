import Mathlib

namespace MidpointFibers

/-- A three-term progression modulo three is constant or visits every residue. -/
theorem same_fiber {x y z r s : ℕ}
    (hx : x % 3 = r ∨ x % 3 = s) (hy : y % 3 = r ∨ y % 3 = s)
    (hz : z % 3 = r ∨ z % 3 = s) (h : x + z = y + y) :
    (x % 3 = r ∧ y % 3 = r ∧ z % 3 = r) ∨
    (x % 3 = s ∧ y % 3 = s ∧ z % 3 = s) := by
  have hx' := Nat.mod_lt x (by decide : 0<3)
  have hy' := Nat.mod_lt y (by decide : 0<3)
  have hz' := Nat.mod_lt z (by decide : 0<3)
  have hm : (x%3+z%3)%3 = (y%3+y%3)%3 := by
    simpa only [← Nat.add_mod] using congrArg (fun i => i%3) h
  rcases hx with hx|hx <;> rcases hy with hy|hy <;> rcases hz with hz|hz <;> omega

theorem union_free {A B : Finset ℕ} {r s : ℕ} (hrs : r ≠ s)
    (ha : ∀ x ∈ A, x%3=r) (hb : ∀ x ∈ B, x%3=s)
    (fa : ThreeAPFree (A : Set ℕ)) (fb : ThreeAPFree (B : Set ℕ)) :
    ThreeAPFree ((A ∪ B : Finset ℕ) : Set ℕ) := by
  intro x hx y hy z hz he
  change x ∈ A ∪ B at hx
  change y ∈ A ∪ B at hy
  change z ∈ A ∪ B at hz
  have residues (t) (ht : t ∈ A ∪ B) : t%3=r ∨ t%3=s :=
    (Finset.mem_union.mp ht).imp (ha t) (hb t)
  have intoA (t) (ht : t ∈ A ∪ B) (htr : t%3=r) : t ∈ A :=
    (Finset.mem_union.mp ht).resolve_right (fun hh => hrs (htr.symm.trans (hb t hh)))
  have intoB (t) (ht : t ∈ A ∪ B) (hts : t%3=s) : t ∈ B :=
    (Finset.mem_union.mp ht).resolve_left (fun hh => hrs ((ha t hh).symm.trans hts))
  rcases same_fiber (residues x hx) (residues y hy) (residues z hz) he with h|h
  · exact fa (intoA x hx h.1) (intoA y hy h.2.1) (intoA z hz h.2.2) he
  · exact fb (intoB x hx h.1) (intoB y hy h.2.1) (intoB z hz h.2.2) he

end MidpointFibers

#print axioms MidpointFibers.union_free
