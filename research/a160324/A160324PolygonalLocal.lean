import Mathlib

namespace A160324PolygonalLocal

def doubled (a x : ℤ) : ℤ := a * x ^ 2 + (2 - a) * x

theorem doubled_even (a x : ℤ) : Even (doubled a x) := by
  rcases Int.even_or_odd x with ⟨k, hk⟩ | ⟨k, hk⟩
  · refine ⟨a * k * (x - 1) + x, ?_⟩
    rw [hk]
    unfold doubled
    ring
  · refine ⟨a * x * k + x, ?_⟩
    rw [hk]
    unfold doubled
    ring

theorem derivative_odd {a x : ℤ} (ha : Odd a) : Odd (2 * a * x + 2 - a) := by
  obtain ⟨k, hk⟩ := ha
  refine ⟨a * x - k, ?_⟩
  rw [hk]
  ring

theorem shift (a x q t : ℤ) :
    doubled a (x + q * t) - doubled a x =
      q * t * (2 * a * x + 2 - a) + a * q ^ 2 * t ^ 2 := by
  unfold doubled
  ring

end A160324PolygonalLocal

#print axioms A160324PolygonalLocal.doubled_even
#print axioms A160324PolygonalLocal.derivative_odd
#print axioms A160324PolygonalLocal.shift
