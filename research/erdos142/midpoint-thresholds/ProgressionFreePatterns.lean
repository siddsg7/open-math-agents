import Mathlib

/-! A classification of the five-point supports in the integers on which
every three-term-progression-free set has at most three points. -/
namespace FivePointCuts

/-- For four increasing entries these are exactly their possible three-term progressions. -/
def Triple (a b c d : ℕ) : Prop :=
  a+c=2*b ∨ a+d=2*b ∨ a+d=2*c ∨ b+d=2*c

def Covered (a b c d e : ℕ) : Prop :=
  Triple b c d e ∧ Triple a c d e ∧ Triple a b d e ∧ Triple a b c e ∧ Triple a b c d

/-- Each line describes consecutive gaps, up to multiplication by a positive integer. -/
def Seven (p q r s : ℕ) : Prop :=
  (q=p ∧ r=p ∧ s=3*p) ∨ (q=p ∧ r=2*p ∧ s=3*p) ∨
  (p=2*q ∧ r=q ∧ s=2*q) ∨ (p=2*r ∧ q=2*r ∧ s=3*r) ∨
  (p=3*q ∧ r=q ∧ s=q) ∨ (p=3*q ∧ r=2*q ∧ s=2*q) ∨
  (p=3*r ∧ q=2*r ∧ s=r)

set_option maxHeartbeats 1500000 in
theorem classify (a p q r s : ℕ) (hp : 0<p) (hq : 0<q) (hr : 0<r) (hs : 0<s) :
    Covered a (a+p) (a+p+q) (a+p+q+r) (a+p+q+r+s) ↔ Seven p q r s := by
  unfold Covered Triple Seven
  constructor
  · rintro ⟨h0,h1,h2,h3,h4⟩
    rcases h0 with (h0|h0|h0|h0) <;> rcases h1 with (h1|h1|h1|h1) <;>
      try (exfalso; omega)
    all_goals rcases h2 with (h2|h2|h2|h2) <;> try (exfalso; omega)
    all_goals rcases h3 with (h3|h3|h3|h3) <;> try (exfalso; omega)
    all_goals rcases h4 with (h4|h4|h4|h4) <;> try (exfalso; omega)
    all_goals first
      | exact Or.inl ⟨by omega,by omega,by omega⟩
      | exact Or.inr (Or.inl ⟨by omega,by omega,by omega⟩)
      | exact Or.inr (Or.inr (Or.inl ⟨by omega,by omega,by omega⟩))
      | exact Or.inr (Or.inr (Or.inr (Or.inl ⟨by omega,by omega,by omega⟩)))
      | exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨by omega,by omega,by omega⟩))))
      | exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨by omega,by omega,by omega⟩)))))
      | exact Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨by omega,by omega,by omega⟩)))))
  · rintro (h|h|h|h|h|h|h) <;> obtain ⟨h1,h2,h3⟩ := h <;> omega

private theorem exclude {A : Finset ℕ} (h : ThreeAPFree (A : Set ℕ))
    {a b c d : ℕ} (hab : a<b) (hbc : b<c) (hcd : c<d)
    (ha : a∈A) (hb : b∈A) (hc : c∈A) (hd : d∈A) : ¬Triple a b c d := by
  rintro (h1|h2|h3|h4)
  · have := h ha hb hc (by omega); omega
  · have := h ha hb hd (by omega); omega
  · have := h ha hc hd (by omega); omega
  · have := h hb hc hd (by omega); omega

theorem cardinal_cut {A : Finset ℕ} (h : ThreeAPFree (A : Set ℕ))
    {a b c d e : ℕ} (hab : a<b) (hbc : b<c) (hcd : c<d) (hde : d<e)
    (cut : Covered a b c d e) : (A ∩ {a,b,c,d,e}).card ≤ 3 := by
  obtain ⟨H1,H2,H3,H4,H5⟩ := cut
  have c1 h1 h2 h3 h4 := exclude h hbc hcd hde h1 h2 h3 h4 H1
  have c2 h1 h2 h3 h4 := exclude h (by omega : a<c) hcd hde h1 h2 h3 h4 H2
  have c3 h1 h2 h3 h4 := exclude h hab (by omega : b<d) hde h1 h2 h3 h4 H3
  have c4 h1 h2 h3 h4 := exclude h hab hbc (by omega : c<e) h1 h2 h3 h4 H4
  have c5 h1 h2 h3 h4 := exclude h hab hbc hcd h1 h2 h3 h4 H5
  have distinct : a≠b ∧ a≠c ∧ a≠d ∧ a≠e ∧ b≠c ∧ b≠d ∧ b≠e ∧ c≠d ∧ c≠e ∧ d≠e := by omega
  obtain ⟨ab,ac,ad,ae,bc,bd,be,cd,ce,de⟩ := distinct
  rw [Finset.inter_comm]
  by_cases ha:a∈A <;> by_cases hb:b∈A <;> by_cases hc:c∈A <;>
    by_cases hd:d∈A <;> by_cases he:e∈A <;>
    simp_all [Finset.insert_inter_of_mem, Finset.insert_inter_of_notMem]

private theorem free_four {a b c d : ℕ} (hab : a<b) (hbc : b<c) (hcd : c<d)
    (ht : ¬Triple a b c d) : ThreeAPFree (({a,b,c,d} : Finset ℕ) : Set ℕ) := by
  intro x hx y hy z hz he
  simp only [Finset.mem_coe, Finset.mem_insert, Finset.mem_singleton] at hx hy hz
  unfold Triple at ht
  rcases hx with (rfl|rfl|rfl|rfl) <;> rcases hy with (rfl|rfl|rfl|rfl) <;>
    rcases hz with (rfl|rfl|rfl|rfl) <;> omega

theorem sharp_criterion {a b c d e : ℕ} (hab : a<b) (hbc : b<c) (hcd : c<d) (hde : d<e) :
    (∀ A : Finset ℕ, ThreeAPFree (A:Set ℕ) → (A ∩ {a,b,c,d,e}).card ≤ 3) ↔ Covered a b c d e := by
  constructor
  · intro bound
    have forced (w x y z : ℕ) (hw : w<x) (hx : x<y) (hy : y<z)
        (sub : ({w,x,y,z} : Finset ℕ) ⊆ {a,b,c,d,e}) : Triple w x y z := by
      by_contra ht
      have H := bound _ (free_four hw hx hy ht)
      rw [Finset.inter_eq_left.mpr sub] at H
      have w1 : w ≠ x := by omega
      have w2 : w ≠ y := by omega
      have w3 : w ≠ z := by omega
      have x1 : x ≠ y := by omega
      have x2 : x ≠ z := by omega
      have y1 : y ≠ z := by omega
      simp [w1,w2,w3,x1,x2,y1] at H
    refine ⟨forced b c d e hbc hcd hde ?_, forced a c d e (by omega) hcd hde ?_,
      forced a b d e hab (by omega) hde ?_, forced a b c e hab hbc (by omega) ?_,
      forced a b c d hab hbc hcd ?_⟩ <;>
      intro x hx <;> simp only [Finset.mem_insert, Finset.mem_singleton] at hx ⊢ <;> tauto
  · exact fun cut A h => cardinal_cut h hab hbc hcd hde cut


set_option maxHeartbeats 400000 in
/-- Six increasing integers always contain four without a three-term progression.
The threshold is sharp because the five positions 0,1,2,4,7 have rank three. -/
theorem six_have_four (a p q r s t : ℕ) (hp : 0<p) (hq : 0<q)
    (hr : 0<r) (hs : 0<s) (ht : 0<t) :
    ∃ B : Finset ℕ, B ⊆ {a,a+p,a+p+q,a+p+q+r,a+p+q+r+s,a+p+q+r+s+t} ∧
      B.card = 4 ∧ ThreeAPFree (B : Set ℕ) := by
  by_contra no
  have four (b c d e : ℕ) (hbc : b<c) (hcd : c<d) (hde : d<e)
      (subset : ({b,c,d,e} : Finset ℕ) ⊆
        {a,a+p,a+p+q,a+p+q+r,a+p+q+r+s,a+p+q+r+s+t}) : Triple b c d e := by
    by_contra nt
    apply no
    refine ⟨_,subset,?_,free_four hbc hcd hde nt⟩
    have h1 : b≠c := by omega
    have h2 : b≠d := by omega
    have h3 : b≠e := by omega
    have h4 : c≠d := by omega
    have h5 : c≠e := by omega
    have h6 : d≠e := by omega
    simp [h1,h2,h3,h4,h5,h6]
  have cover1 : Covered a (a+p) (a+p+q) (a+p+q+r) (a+p+q+r+s) := by
    unfold Covered
    repeat' apply And.intro
    all_goals apply four <;> try omega
    all_goals intro x h; simp only [Finset.mem_insert, Finset.mem_singleton] at h ⊢; tauto
  have cover2 : Covered (a+p) (a+p+q) (a+p+q+r) (a+p+q+r+s) (a+p+q+r+s+t) := by
    unfold Covered
    repeat' apply And.intro
    all_goals apply four <;> try omega
    all_goals intro x h; simp only [Finset.mem_insert, Finset.mem_singleton] at h ⊢; tauto
  have v1 := (classify a p q r s hp hq hr hs).mp cover1
  have v2 := (classify (a+p) q r s t hq hr hs ht).mp cover2
  have obs0 := four a (a+p) (a+p+q) (a+p+q+r+s+t) (by omega) (by omega) (by omega) (by
    intro x h; simp only [Finset.mem_insert,Finset.mem_singleton] at h ⊢; tauto)
  unfold Seven at v1 v2
  unfold Triple at obs0
  rcases v1 with (h|h|h|h|h|h|h) <;> obtain ⟨h1,h2,h3⟩ := h <;>
    rcases v2 with (h|h|h|h|h|h|h) <;> obtain ⟨h4,h5,h6⟩ := h <;> omega

end FivePointCuts
#print axioms FivePointCuts.classify
#print axioms FivePointCuts.cardinal_cut

#print axioms FivePointCuts.sharp_criterion

#print axioms FivePointCuts.six_have_four
