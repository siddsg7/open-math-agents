import Mathlib.RingTheory.LocalRing.ResidueField.Ideal
import Mathlib.RingTheory.Spectrum.Prime.Topology
import Mathlib.Data.Nat.Prime.Int

/-! # What is the zero locus of a morphism of the derived category?
https://mathoverflow.net/questions/151027

Test closedness on affine schemes and maps of two-term strictly perfect
complexes `[R --d--> R]` and `[R --e--> R]`. The components of the map
are multiplication by `a,b` respectively. Derived base change is termwise
for these free complexes. Over the residue field a map is derived-zero iff
null-homotopic; a degree-lowering homotopy is a single scalar `h`.
-/
namespace OMA.S_mo_151027

def zeroLocus {R : Type} [CommRing R] (d e a b : R) : Set (PrimeSpectrum R) :=
  {p | ∃ h : p.asIdeal.ResidueField,
    algebraMap R p.asIdeal.ResidueField a = h * algebraMap R p.asIdeal.ResidueField d ∧
    algebraMap R p.asIdeal.ResidueField b = algebraMap R p.asIdeal.ResidueField e * h}

def Claim : Prop := ∀ (R : Type) [CommRing R] (d e a b : R), e*a = b*d →
    IsClosed (zeroLocus d e a b) 
end OMA.S_mo_151027


open OMA.S_mo_151027 PrimeSpectrum in
theorem alternateCounterexample : ¬ OMA.S_mo_151027.Claim := by
  intro closed
  have missing : algebraMap ℤ (⊥ : PrimeSpectrum ℤ).asIdeal.ResidueField 2 ≠ 0 := by
    rw [Ne, Ideal.algebraMap_residueField_eq_zero]
    simp
  have generic : (⊥ : PrimeSpectrum ℤ) ∈ zeroLocus (2 : ℤ) 0 1 0 := by
    exact ⟨_, by simpa using (inv_mul_cancel₀ missing).symm, by simp⟩
  obtain ⟨p, hmem⟩ : ∃ p : PrimeSpectrum ℤ, (2 : ℤ) ∈ p.asIdeal :=
    ⟨⟨_, (Ideal.span_singleton_prime two_ne_zero).2 Int.prime_two⟩, Ideal.mem_span_singleton_self 2⟩
  have member := (closed ℤ 2 0 1 0 (by simp)).closure_subset
    (closure_mono (Set.singleton_subset_iff.2 generic) ((PrimeSpectrum.le_iff_mem_closure _ p).1 bot_le))
  obtain ⟨_, impossible, _⟩ := member
  letI : p.asIdeal.IsPrime := p.isPrime
  rw [Ideal.algebraMap_residueField_eq_zero.2 hmem, mul_zero, map_one] at impossible
  exact one_ne_zero impossible

#print axioms alternateCounterexample
