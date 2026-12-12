import Mathlib.Algebra.Order.Group.Lattice

namespace MO125636

theorem infStep {E : Type*} [Lattice E] [AddCommGroup E] [AddLeftMono E]
    (a p v : E) (n : ℕ) (hp : a ⊓ (n • v) ≤ p) :
    (a - p) ⊓ v ≤ a ⊓ ((n + 1) • v) - (a ⊓ (n • v)) := by
  let low := a ⊓ (n • v)
  let y := (a - p) ⊓ v
  change y ≤ _ - low
  apply le_sub_iff_add_le.mpr
  apply le_inf
  · calc
      y + low ≤ (a - p) + p := add_le_add inf_le_left hp
      _ = a := sub_add_cancel a p
  · simpa only [succ_nsmul, add_comm (n • v) v] using
      (add_le_add (inf_le_right : y ≤ v) (inf_le_right : low ≤ n • v))

#print axioms infStep

end MO125636
