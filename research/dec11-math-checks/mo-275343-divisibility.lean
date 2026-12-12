import Mathlib

open scoped BigOperators

namespace IncidenceDeterminant

theorem columnSumDividesDet {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (A : Matrix ι ι ℤ) (m : ℤ) (h : ∀ j : ι, m ∣ ∑ i, A i j) :
    m ∣ A.det := by
  classical
  let i : ι := Classical.choice inferInstance
  choose b hb using h
  have hrow : (∑ k, ((1 : ℤ) • A k)) = m • b := by
    ext j
    rw [Finset.sum_apply]
    simpa [Pi.smul_apply, smul_eq_mul] using hb j
  have hdet := Matrix.det_updateRow_sum A i (fun _ => (1 : ℤ))
  change (A.updateRow i (∑ k, (1 : ℤ) • A k)).det = (1 : ℤ) • A.det at hdet
  rw [hrow, Matrix.det_updateRow_smul, one_smul] at hdet
  exact ⟨(A.updateRow i b).det, hdet.symm⟩

end IncidenceDeterminant
