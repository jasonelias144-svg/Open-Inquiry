/-
A Mathematical Theory of Opposites, Lean companion. Chapters 56 to 58: nominal capture,
viability and reachability in finite models, certificates, and robust invariance.

Admitted pressure and disturbance histories are piecewise continuous with finitely many
switches on each finite interval (Section 56.2). Changing a history at finitely many instants
does not change the solution, so we take histories right-continuous; the solution is then
continuous and has a right derivative at every instant, given by the equation. The theorems
below assume exactly that: continuity on `[0, ∞)` and the equation for the right derivative.
-/
import Mathlib

namespace AMTO

open Real Filter Topology Set

/-- Linear lower comparison: if the right derivative satisfies `ξ' ≥ ω (ξ - c)` at every
`t ≥ 0`, then `ξ(t) ≥ c + (ξ(0) - c) e^{ωt}`. -/
theorem ge_of_rderiv_linear {ξ g : ℝ → ℝ} {ω c : ℝ}
    (hcont : ContinuousOn ξ (Ici 0)) (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ (g t) (Ici t) t)
    (hg : ∀ t, 0 ≤ t → ω * (ξ t - c) ≤ g t) :
    ∀ t, 0 ≤ t → c + (ξ 0 - c) * Real.exp (ω * t) ≤ ξ t := by
  intro T hT
  apply le_of_forall_pos_le_add
  intro δ hδ
  set E := Real.exp ((ω + 1) * T) with hE
  have hEpos : 0 < E := Real.exp_pos _
  set ε := δ / E with hε
  have hεpos : 0 < ε := div_pos hδ hEpos
  have hF : ∀ t, HasDerivAt (fun s => c + (ξ 0 - c) * Real.exp (ω * s) - ε * Real.exp ((ω + 1) * s))
      ((ξ 0 - c) * (ω * Real.exp (ω * t)) - ε * ((ω + 1) * Real.exp ((ω + 1) * t))) t := by
    intro t
    have h1 := ((hasDerivAt_id t).const_mul ω).exp
    have h2 := ((hasDerivAt_id t).const_mul (ω + 1)).exp
    simp only [id, mul_one] at h1 h2
    have := ((h1.const_mul (ξ 0 - c)).const_add c).sub (h2.const_mul ε)
    convert this using 1; ring
  have key := image_le_of_deriv_right_lt_deriv_boundary'
    (f := fun s => c + (ξ 0 - c) * Real.exp (ω * s) - ε * Real.exp ((ω + 1) * s))
    (f' := fun t => (ξ 0 - c) * (ω * Real.exp (ω * t)) - ε * ((ω + 1) * Real.exp ((ω + 1) * t)))
    (a := 0) (b := T) (B := ξ) (B' := g)
    (fun t _ => (hF t).continuousAt.continuousWithinAt)
    (fun t _ => (hF t).hasDerivWithinAt)
    (by simp only [mul_zero, Real.exp_zero, mul_one]; linarith)
    (hcont.mono Icc_subset_Ici_self)
    (fun t ht => hd t ht.1)
    (by
      intro t ht heq
      have h := hg t ht.1
      rw [← heq] at h
      have hE1 : 0 < Real.exp ((ω + 1) * t) := Real.exp_pos _
      nlinarith)
  have hT' := key ⟨hT, le_rfl⟩
  have : ε * E = δ := by rw [hε]; field_simp
  linarith

/-- Upper barrier: if `ξ(0) ≤ R` and the right derivative satisfies `ξ' ≤ ω (ξ - R)` whenever
`ξ > R`, then `ξ(t) ≤ R` for all `t ≥ 0`. -/
theorem le_of_rderiv_barrier {ξ g : ℝ → ℝ} {ω R : ℝ}
    (hcont : ContinuousOn ξ (Ici 0)) (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ (g t) (Ici t) t)
    (hg : ∀ t, 0 ≤ t → R < ξ t → g t ≤ ω * (ξ t - R)) (h0 : ξ 0 ≤ R) :
    ∀ t, 0 ≤ t → ξ t ≤ R := by
  intro T hT
  apply le_of_forall_pos_le_add
  intro δ hδ
  set E := Real.exp ((ω + 1) * T) with hE
  have hEpos : 0 < E := Real.exp_pos _
  set ε := δ / E with hε
  have hεpos : 0 < ε := div_pos hδ hEpos
  have hB : ∀ t, HasDerivAt (fun s => R + ε * Real.exp ((ω + 1) * s))
      (ε * ((ω + 1) * Real.exp ((ω + 1) * t))) t := by
    intro t
    have h2 := ((hasDerivAt_id t).const_mul (ω + 1)).exp
    simp only [id, mul_one] at h2
    convert (h2.const_mul ε).const_add R using 1; ring
  have key := image_le_of_deriv_right_lt_deriv_boundary (f := ξ) (f' := g) (a := 0) (b := T)
    (B := fun s => R + ε * Real.exp ((ω + 1) * s))
    (B' := fun t => ε * ((ω + 1) * Real.exp ((ω + 1) * t)))
    (hcont.mono Icc_subset_Ici_self) (fun t ht => hd t ht.1)
    (by simp only [mul_zero, Real.exp_zero, mul_one]; linarith) hB
    (by
      intro t ht heq
      have hE1 : 0 < Real.exp ((ω + 1) * t) := Real.exp_pos _
      have hgt : R < ξ t := by rw [heq]; linarith [mul_pos hεpos hE1]
      have h := hg t ht.1 hgt
      rw [heq] at h
      nlinarith)
  have hT' := key ⟨hT, le_rfl⟩
  have : ε * E = δ := by rw [hε]; field_simp
  linarith

/-- A function continuous on `[0, ∞)` with a limit at infinity is bounded there. -/
lemma bounded_of_tendsto {f : ℝ → ℝ} {c : ℝ} (hf : ContinuousOn f (Ici 0))
    (hlim : Tendsto f atTop (𝓝 c)) : ∃ M, ∀ t, 0 ≤ t → |f t| ≤ M := by
  obtain ⟨T, hT⟩ := (Metric.tendsto_atTop.1 hlim) 1 one_pos
  set T' := max T 0
  obtain ⟨M, hM⟩ := (isCompact_Icc (a := 0) (b := T')).exists_bound_of_continuousOn
    (hf.mono Icc_subset_Ici_self)
  refine ⟨max M (|c| + 1), fun t ht => ?_⟩
  by_cases h : t ≤ T'
  · exact (hM t ⟨ht, h⟩).trans (le_max_left _ _)
  · push Not at h
    have := hT t (le_trans (le_max_left _ _) h.le)
    rw [Real.dist_eq] at this
    have : |f t| ≤ |c| + 1 := by
      have := abs_sub_abs_le_abs_sub (f t) c; linarith
    exact this.trans (le_max_right _ _)

/-- Result 56.7.2, necessity, in the capture coordinate `ξ = x + v/ω₀`, which obeys
`ξ' = ω₀ (ξ - p)`: if every pressure value lies in `[-b, b]` and `ξ` stays bounded, then
`|ξ(0)| ≤ b`. -/
theorem result_56_7_2_necessity_xi {ω₀ b : ℝ} (hω : 0 < ω₀) {ξ p : ℝ → ℝ}
    (hc : ContinuousOn ξ (Ici 0))
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ (ω₀ * (ξ t - p t)) (Ici t) t)
    (hp : ∀ t, 0 ≤ t → |p t| ≤ b) (hbdd : ∃ M, ∀ t, 0 ≤ t → |ξ t| ≤ M) : |ξ 0| ≤ b := by
  obtain ⟨M, hM⟩ := hbdd
  -- growth when ξ(0) > b, and its mirror image when ξ(0) < -b
  have grow : ∀ η : ℝ → ℝ, ContinuousOn η (Ici 0) →
      (∀ t, 0 ≤ t → ∃ q, |q| ≤ b ∧ HasDerivWithinAt η (ω₀ * (η t - q)) (Ici t) t) →
      (∀ t, 0 ≤ t → |η t| ≤ M) → η 0 ≤ b := by
    intro η hηc hηd hηM
    by_contra hgt
    push Not at hgt
    choose! q hq hqd using hηd
    have hlow := ge_of_rderiv_linear (g := fun t => ω₀ * (η t - q t)) (c := b) hηc hqd
      (fun t ht => by
        have := (abs_le.1 (hq t ht)).2
        nlinarith)
    have hlim : Tendsto (fun t => b + (η 0 - b) * Real.exp (ω₀ * t)) atTop atTop :=
      tendsto_atTop_add_const_left _ _ ((Real.tendsto_exp_atTop.comp
        (tendsto_id.const_mul_atTop hω)).const_mul_atTop (by linarith))
    obtain ⟨t, ht⟩ := (hlim.eventually_gt_atTop M).exists_forall_of_atTop
    have h1 := ht (max t 0) (le_max_left _ _)
    have h2 := hlow (max t 0) (le_max_right _ _)
    have h3 := (abs_le.1 (hηM (max t 0) (le_max_right _ _))).2
    linarith
  have up := grow ξ hc (fun t ht => ⟨p t, hp t ht, hd t ht⟩) hM
  have down := grow (fun t => -ξ t) hc.neg
    (fun t ht => ⟨-p t, by rw [abs_neg]; exact hp t ht, by
      have := (hd t ht).neg
      convert this using 1; ring⟩)
    (fun t ht => by rw [abs_neg]; exact hM t ht)
  rw [abs_le]; constructor <;> linarith

/-- Result 56.7.2, necessity, in the full state. If `x' = v`, `v' = ω₀² (x - p)` with every
pressure value in `[-b, b]`, and the state is captured (`x → c`, `v → 0`), then
`|x(0) + v(0)/ω₀| ≤ b`. -/
theorem result_56_7_2_necessity {ω₀ b c : ℝ} (hω : 0 < ω₀) {x v p : ℝ → ℝ}
    (hxc : ContinuousOn x (Ici 0)) (hvc : ContinuousOn v (Ici 0))
    (hx : ∀ t, 0 ≤ t → HasDerivWithinAt x (v t) (Ici t) t)
    (hv : ∀ t, 0 ≤ t → HasDerivWithinAt v (ω₀ ^ 2 * (x t - p t)) (Ici t) t)
    (hp : ∀ t, 0 ≤ t → |p t| ≤ b)
    (hcap : Tendsto x atTop (𝓝 c) ∧ Tendsto v atTop (𝓝 0)) :
    |x 0 + v 0 / ω₀| ≤ b := by
  have hξc : ContinuousOn (fun t => x t + v t / ω₀) (Ici 0) := hxc.add (hvc.div_const ω₀)
  have hξd : ∀ t, 0 ≤ t → HasDerivWithinAt (fun t => x t + v t / ω₀)
      (ω₀ * ((x t + v t / ω₀) - p t)) (Ici t) t := by
    intro t ht
    have := (hx t ht).add ((hv t ht).div_const ω₀)
    convert this using 1; field_simp; ring
  have hlim : Tendsto (fun t => x t + v t / ω₀) atTop (𝓝 (c + 0 / ω₀)) :=
    hcap.1.add (hcap.2.div_const ω₀)
  exact result_56_7_2_necessity_xi hω hξc hξd hp (bounded_of_tendsto hξc hlim)

/-- Result 56.7.2, sufficiency. If `|x₀ + v₀/ω₀| ≤ b`, holding the pressure point at
`c = x₀ + v₀/ω₀` captures the state: `x(t) = c + (x₀ - c) e^{-ω₀ t}`,
`v(t) = -ω₀ (x₀ - c) e^{-ω₀ t}` solve the equations from `(x₀, v₀)` and tend to `(c, 0)`. -/
theorem result_56_7_2_sufficiency {ω₀ b x₀ v₀ : ℝ} (hω : 0 < ω₀) (hb : |x₀ + v₀ / ω₀| ≤ b) :
    ∃ c, |c| ≤ b ∧ ∃ x v : ℝ → ℝ, x 0 = x₀ ∧ v 0 = v₀ ∧ (∀ t, HasDerivAt x (v t) t) ∧
      (∀ t, HasDerivAt v (ω₀ ^ 2 * (x t - c)) t) ∧
      Tendsto x atTop (𝓝 c) ∧ Tendsto v atTop (𝓝 0) := by
  set c := x₀ + v₀ / ω₀ with hc
  refine ⟨c, hb, fun t => c + (x₀ - c) * Real.exp (-ω₀ * t),
    fun t => -ω₀ * (x₀ - c) * Real.exp (-ω₀ * t), by simp, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [mul_zero, Real.exp_zero, mul_one, hc]; field_simp; ring
  · intro t
    have h := ((hasDerivAt_id t).const_mul (-ω₀)).exp
    simp only [id, mul_one] at h
    convert (h.const_mul (x₀ - c)).const_add c using 1; ring
  · intro t
    have h := ((hasDerivAt_id t).const_mul (-ω₀)).exp
    simp only [id, mul_one] at h
    convert h.const_mul (-ω₀ * (x₀ - c)) using 1; ring
  · have : Tendsto (fun t => Real.exp (-ω₀ * t)) atTop (𝓝 0) :=
      Real.tendsto_exp_atBot.comp (tendsto_id.const_mul_atTop_of_neg (by linarith))
    simpa using (this.const_mul (x₀ - c)).const_add c
  · have : Tendsto (fun t => Real.exp (-ω₀ * t)) atTop (𝓝 0) :=
      Real.tendsto_exp_atBot.comp (tendsto_id.const_mul_atTop_of_neg (by linarith))
    simpa using this.const_mul (-ω₀ * (x₀ - c))

section Finite

variable {X U : Type*} [Nonempty U] (K : Set X) (Avail : X → Set U) (F : X → U → X)

/-- Definition 57.5.1: `Pre_K(S) = {x ∈ K : ∃ u ∈ Avail(x), F(x, u) ∈ S}`. -/
def preK (S : Set X) : Set X := {x | x ∈ K ∧ ∃ u ∈ Avail x, F x u ∈ S}

/-- `V₀ = K`, `V_{n+1} = Pre_K(V_n)`. -/
def Vseq : ℕ → Set X
  | 0 => K
  | n + 1 => preK K Avail F (Vseq n)

/-- `A₀ = G ∩ K`, `A_{n+1} = A_n ∪ Pre_K(A_n)`. -/
def Aseq (G : Set X) : ℕ → Set X
  | 0 => G ∩ K
  | n + 1 => Aseq G n ∪ preK K Avail F (Aseq G n)

/-- An admitted path of `n` updates from `x` that stays in `K`. -/
def PathIn (x : X) (z : ℕ → X) (u : ℕ → U) (n : ℕ) : Prop :=
  z 0 = x ∧ (∀ i < n, u i ∈ Avail (z i) ∧ z (i + 1) = F (z i) (u i)) ∧ ∀ i ≤ n, z i ∈ K

/-- The nominal viability kernel (Definition 57.4.1, finite form): starts with an admitted
continuation that stays in `K` for ever. -/
def Viab : Set X :=
  {x | ∃ z : ℕ → X, ∃ u : ℕ → U, z 0 = x ∧ ∀ i, u i ∈ Avail (z i) ∧ z (i + 1) = F (z i) (u i) ∧ z i ∈ K}

lemma pathIn_succ_iff (x : X) (n : ℕ) :
    (∃ z u, PathIn K Avail F x z u (n + 1)) ↔
      x ∈ K ∧ ∃ a ∈ Avail x, ∃ z u, PathIn K Avail F (F x a) z u n := by
  constructor
  · rintro ⟨z, u, hz0, hstep, hK⟩
    refine ⟨hz0 ▸ hK 0 (Nat.zero_le _), u 0, hz0 ▸ (hstep 0 (Nat.succ_pos _)).1,
      fun i => z (i + 1), fun i => u (i + 1), ?_, ?_, ?_⟩
    · simp only; rw [(hstep 0 (Nat.succ_pos _)).2, hz0]
    · intro i hi; exact hstep (i + 1) (by omega)
    · intro i hi; exact hK (i + 1) (by omega)
  · rintro ⟨hx, a, ha, z, u, hz0, hstep, hK⟩
    refine ⟨fun i => Nat.casesOn i x (fun j => z j), fun i => Nat.casesOn i a (fun j => u j),
      rfl, ?_, ?_⟩
    · intro i hi
      cases i with
      | zero => exact ⟨ha, by simp [hz0]⟩
      | succ j => exact hstep j (by omega)
    · intro i hi
      cases i with
      | zero => exact hx
      | succ j => exact hK j (by omega)

/-- Result 57.5.2. `V_n` is exactly the set of starts from which `n` admitted updates can stay
within `K`. -/
theorem result_57_5_2_V (n : ℕ) (x : X) :
    x ∈ Vseq K Avail F n ↔ ∃ z u, PathIn K Avail F x z u n := by
  induction n generalizing x with
  | zero =>
    simp only [Vseq, PathIn]
    constructor
    · intro hx
      exact ⟨fun _ => x, fun _ => Classical.arbitrary U, rfl, by simp, by simpa using hx⟩
    · rintro ⟨z, u, hz0, -, hK⟩
      exact hz0 ▸ hK 0 le_rfl
  | succ n ih =>
    rw [pathIn_succ_iff]
    simp only [Vseq, preK, Set.mem_ofPred_eq]
    constructor
    · rintro ⟨hx, a, ha, hF⟩; exact ⟨hx, a, ha, (ih _).1 hF⟩
    · rintro ⟨hx, a, ha, hF⟩; exact ⟨hx, a, ha, (ih _).2 hF⟩

/-- Result 57.5.2. The sets `V_n` decrease. -/
theorem result_57_5_2_antitone : Antitone (Vseq K Avail F) := by
  apply antitone_nat_of_succ_le
  intro n
  induction n with
  | zero => intro x hx; exact hx.1
  | succ n ih =>
    intro x ⟨hx, a, ha, hF⟩
    exact ⟨hx, a, ha, ih hF⟩

/-- Result 57.5.2. On a finite state carrier the sets `V_n` stabilize after finitely many
removals, and the stable set is the viability kernel. -/
theorem result_57_5_2_kernel [Finite X] :
    ∃ N, (∀ n, N ≤ n → Vseq K Avail F n = Vseq K Avail F N) ∧
      Vseq K Avail F N = Viab K Avail F := by
  -- stabilization by pigeonhole on the finite lattice of subsets
  obtain ⟨i, j, hij, heq⟩ := Finite.exists_ne_map_eq_of_infinite (Vseq K Avail F)
  have hanti := result_57_5_2_antitone K Avail F
  wlog hlt : i < j generalizing i j
  · exact this j i hij.symm heq.symm (lt_of_le_of_ne (not_lt.1 hlt) hij.symm)
  have hstab : Vseq K Avail F (i + 1) = Vseq K Avail F i := by
    apply le_antisymm (hanti (Nat.le_succ i))
    rw [heq]; exact hanti (by omega)
  have hall : ∀ n, i ≤ n → Vseq K Avail F n = Vseq K Avail F i := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => rfl
    | succ n hn ih =>
      show preK K Avail F (Vseq K Avail F n) = _
      rw [ih]; exact hstab
  refine ⟨i, hall, ?_⟩
  set W := Vseq K Avail F i with hW
  have hfix : preK K Avail F W = W := hstab
  ext x
  constructor
  · -- a retained state has an admitted successor in the set; choose successors for ever
    intro hx
    have hnext : ∀ y : W, ∃ a ∈ Avail y.1, F y.1 a ∈ W := fun y =>
      ((Set.ext_iff.1 hfix y.1).2 y.2).2
    choose a ha hFa using hnext
    let step : W → W := fun y => ⟨F y.1 (a y), hFa y⟩
    let zz : ℕ → W := fun n => step^[n] ⟨x, hx⟩
    refine ⟨fun n => (zz n).1, fun n => a (zz n), by simp [zz], fun n => ⟨ha _, ?_, ?_⟩⟩
    · simp only [zz, Function.iterate_succ_apply']; rfl
    · exact ((Set.ext_iff.1 hfix (zz n).1).2 (zz n).2).1
  · -- a viable start lies in every V_n
    rintro ⟨z, u, hz0, hz⟩
    have : ∀ n m, z m ∈ Vseq K Avail F n := by
      intro n
      induction n with
      | zero => intro m; exact (hz m).2.2
      | succ n ih =>
        intro m
        exact ⟨(hz m).2.2, u m, (hz m).1, (hz m).2.1 ▸ ih (m + 1)⟩
    exact hz0 ▸ this i 0

/-- Result 57.5.2. `A_n` is exactly the set of starts that reach `G` in at most `n` admitted
updates while respecting `K`. -/
theorem result_57_5_2_A (G : Set X) (n : ℕ) (x : X) :
    x ∈ Aseq K Avail F G n ↔ ∃ k ≤ n, ∃ z u, PathIn K Avail F x z u k ∧ z k ∈ G := by
  induction n generalizing x with
  | zero =>
    simp only [Aseq, Set.mem_inter_iff, nonpos_iff_eq_zero, exists_eq_left]
    constructor
    · rintro ⟨hG, hK⟩
      exact ⟨fun _ => x, fun _ => Classical.arbitrary U, ⟨rfl, by simp, by simpa using hK⟩, hG⟩
    · rintro ⟨z, u, ⟨hz0, -, hK⟩, hG⟩
      exact ⟨hz0 ▸ hG, hz0 ▸ hK 0 le_rfl⟩
  | succ n ih =>
    simp only [Aseq, Set.mem_union, preK, Set.mem_ofPred_eq, ih]
    constructor
    · rintro (⟨k, hk, h⟩ | ⟨hx, a, ha, k, hk, z, u, hp, hG⟩)
      · exact ⟨k, by omega, h⟩
      · obtain ⟨z', u', hp'⟩ := (pathIn_succ_iff K Avail F x k).2 ⟨hx, a, ha, z, u, hp⟩
        refine ⟨k + 1, by omega, ?_⟩
        -- rebuild the prepended path explicitly so that its last state is `z k`
        refine ⟨fun i => Nat.casesOn i x (fun j => z j), fun i => Nat.casesOn i a (fun j => u j),
          ⟨rfl, ?_, ?_⟩, hG⟩
        · intro i hi
          cases i with
          | zero => exact ⟨ha, by simp [hp.1]⟩
          | succ j => exact hp.2.1 j (by omega)
        · intro i hi
          cases i with
          | zero => exact hx
          | succ j => exact hp.2.2 j (by omega)
    · rintro ⟨k, hk, z, u, hp, hG⟩
      rcases Nat.lt_or_ge k (n + 1) with h | h
      · exact Or.inl ⟨k, by omega, z, u, hp, hG⟩
      · have hk' : k = n + 1 := by omega
        subst hk'
        right
        obtain ⟨hz0, hstep, hK⟩ := hp
        refine ⟨hz0 ▸ hK 0 (Nat.zero_le _), u 0, hz0 ▸ (hstep 0 (Nat.succ_pos _)).1, n, le_rfl,
          fun i => z (i + 1), fun i => u (i + 1), ⟨?_, ?_, ?_⟩, hG⟩
        · simp only; rw [(hstep 0 (Nat.succ_pos _)).2, hz0]
        · intro i hi; exact hstep (i + 1) (by omega)
        · intro i hi; exact hK (i + 1) (by omega)

/-- Result 57.11.1. Holding everything else fixed, adding admitted controls can only enlarge
(or keep) the sets of starts that can stay in `K` for `n` updates, the viability kernel, and
the sets that reach `G` within `n` updates. -/
theorem result_57_11_1 (Avail' : X → Set U) (hsub : ∀ x, Avail x ⊆ Avail' x) (G : Set X) (n : ℕ) :
    Vseq K Avail F n ⊆ Vseq K Avail' F n ∧ Viab K Avail F ⊆ Viab K Avail' F ∧
    Aseq K Avail F G n ⊆ Aseq K Avail' F G n := by
  have hpath : ∀ x z u k, PathIn K Avail F x z u k → PathIn K Avail' F x z u k :=
    fun x z u k ⟨h0, hs, hK⟩ => ⟨h0, fun i hi => ⟨hsub _ (hs i hi).1, (hs i hi).2⟩, hK⟩
  refine ⟨fun x hx => ?_, ?_, fun x hx => ?_⟩
  · obtain ⟨z, u, hp⟩ := (result_57_5_2_V K Avail F n x).1 hx
    exact (result_57_5_2_V K Avail' F n x).2 ⟨z, u, hpath _ _ _ _ hp⟩
  · rintro x ⟨z, u, h0, h⟩
    exact ⟨z, u, h0, fun i => ⟨hsub _ (h i).1, (h i).2⟩⟩
  · obtain ⟨k, hk, z, u, hp, hG⟩ := (result_57_5_2_A K Avail F G n x).1 hx
    exact (result_57_5_2_A K Avail' F G n x).2 ⟨k, hk, z, u, hpath _ _ _ _ hp, hG⟩

end Finite

/-- Result 57.5.2, the example: the only update is `0 → 2 → 1 → 1`, with `K = {0, 1}` and
`G = {1}`. Then every `A_n` and every `V_n` with `n ≥ 1` is `{1}`, and the viability kernel is
`{1}`; from `0` the target is two unconstrained updates away, through `2 ∉ K`. -/
theorem result_57_5_2_example :
    let F : Fin 3 → Unit → Fin 3 := fun x _ => if x = 0 then 2 else 1
    let K : Set (Fin 3) := {0, 1}
    let Av : Fin 3 → Set Unit := fun _ => Set.univ
    (∀ n, Aseq K Av F {1} n = {1}) ∧ (∀ n, 1 ≤ n → Vseq K Av F n = {1}) ∧
      Viab K Av F = {1} ∧ F (F 0 ()) () = 1 ∧ F 0 () ∉ K := by
  intro F K Av
  have hA : ∀ n, Aseq K Av F {1} n = {1} := by
    intro n
    induction n with
    | zero => ext x; fin_cases x <;> simp [Aseq, K]
    | succ n ih =>
      simp only [Aseq, ih]
      ext x; fin_cases x <;> simp [preK, K, F, Av]
  have hV1 : Vseq K Av F 1 = {1} := by
    ext x; fin_cases x <;> simp [Vseq, preK, K, F, Av]
  have hV : ∀ n, 1 ≤ n → Vseq K Av F n = {1} := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => exact hV1
    | succ n hn ih =>
      show preK K Av F (Vseq K Av F n) = _
      rw [ih]; ext x; fin_cases x <;> simp [preK, K, F, Av]
  refine ⟨hA, hV, ?_, by simp [F], by simp [F, K]⟩
  obtain ⟨N, hN, hker⟩ := result_57_5_2_kernel K Av F
  rw [← hker, ← hN (max N 1) (le_max_left _ _)]
  exact hV _ (le_max_right _ _)

/-- Result 57.12.1. A sufficient certificate `S ⊆ A` proves membership but a start outside `S`
need not lie outside `A`; a necessary condition `A ⊆ N` proves that a start outside `N` lacks the
property; an exact characterization supplies both. For EX09, the conservative region
`|ξ| ≤ b/2` is sufficient for capture (by Result 56.7.2) and the state `ξ = 3b/4` lies outside it
yet is capturable. -/
theorem result_57_12_1 {α : Type*} {A S N : Set α} (hS : S ⊆ A) (hN : A ⊆ N) :
    (∀ x, x ∈ S → x ∈ A) ∧ (∀ x, x ∉ N → x ∉ A) ∧ (S = N → A = S) := by
  refine ⟨fun x hx => hS hx, fun x hx hA => hx (hN hA), fun h => ?_⟩
  exact le_antisymm (h ▸ hN) hS

theorem result_57_12_1_example {b : ℝ} (hb : 0 < b) :
    ¬ (|3 * b / 4| ≤ b / 2) ∧ |3 * b / 4| ≤ b ∧ (∀ ξ : ℝ, |ξ| ≤ b / 2 → |ξ| ≤ b) := by
  refine ⟨?_, ?_, fun ξ h => h.trans (by linarith)⟩
  · rw [abs_of_pos (by positivity)]; linarith
  · rw [abs_of_pos (by positivity)]; linarith

/-- The clipped linear feedback of Section 58.4: `p(ξ) = max(-b, min(b, kξ))`. -/
noncomputable def clipP (b k ξ : ℝ) : ℝ := max (-b) (min b (k * ξ))

/-- Result 58.5.1 (G19). With `0 ≤ D < ω₀ b`, `R = b - D/ω₀` and `k = b/R`, the clipped feedback
preserves `K = [-R, R]`: every solution of `ξ' = ω₀ (ξ - p(ξ)) + d` that starts in `K` stays in
`K`, for every disturbance history with `|d| ≤ D`. -/
theorem result_58_5_1 {ω₀ b D : ℝ} (hω : 0 < ω₀) (hb : 0 < b) (hD : 0 ≤ D) (hDb : D < ω₀ * b)
    {ξ d : ℝ → ℝ} (hc : ContinuousOn ξ (Ici 0))
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ
      (ω₀ * (ξ t - clipP b (b / (b - D / ω₀)) (ξ t)) + d t) (Ici t) t)
    (hdist : ∀ t, 0 ≤ t → |d t| ≤ D) (h0 : |ξ 0| ≤ b - D / ω₀) :
    ∀ t, 0 ≤ t → |ξ t| ≤ b - D / ω₀ := by
  set R := b - D / ω₀ with hR
  have hRpos : 0 < R := by
    rw [hR, sub_pos, div_lt_iff₀ hω]; linarith
  have hωR : ω₀ * R = ω₀ * b - D := by rw [hR]; field_simp
  set k := b / R with hk
  have hkR : k * R = b := by rw [hk]; field_simp
  have hk0 : 0 < k := div_pos hb hRpos
  have up := le_of_rderiv_barrier (g := fun t => ω₀ * (ξ t - clipP b k (ξ t)) + d t)
    (R := R) hc hd
    (by
      intro t ht hgt
      have hkx : b ≤ k * ξ t := by rw [← hkR]; exact mul_le_mul_of_nonneg_left hgt.le hk0.le
      have hclip : clipP b k (ξ t) = b := by
        simp only [clipP, min_eq_left hkx]; exact max_eq_right (by linarith)
      rw [hclip]
      have := (abs_le.1 (hdist t ht)).2
      nlinarith)
    (abs_le.1 h0).2
  have down := le_of_rderiv_barrier (ξ := fun t => -ξ t)
    (g := fun t => -(ω₀ * (ξ t - clipP b k (ξ t)) + d t)) (R := R) hc.neg
    (fun t ht => (hd t ht).neg)
    (by
      intro t ht hgt
      have hkx : k * ξ t ≤ -b := by
        have : ξ t < -R := by linarith
        have := mul_le_mul_of_nonneg_left this.le hk0.le
        linarith
      have hclip : clipP b k (ξ t) = -b := by
        simp only [clipP, min_eq_right (show k * ξ t ≤ b by linarith)]
        exact max_eq_left hkx
      rw [hclip]
      have := (abs_le.1 (hdist t ht)).1
      nlinarith)
    (by linarith [(abs_le.1 h0).1])
  intro t ht
  rw [abs_le]
  exact ⟨by linarith [down t ht], up t ht⟩

/-- Result 58.5.1, the margins. Along a solution that stays in `K` (where clipping is inactive
and `ξ' = -γ ξ + d` with `γ = D/R`), the margins `h₊ = R - ξ` and `h₋ = R + ξ` satisfy
`h±(t) ≥ e^{-γt} h±(0)`, so nonnegative initial margins stay nonnegative. -/
theorem result_58_5_1_margins {γ R D : ℝ} (hγ : 0 ≤ γ) (hγR : γ * R = D) {ξ d : ℝ → ℝ}
    (hc : ContinuousOn ξ (Ici 0))
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ (-γ * ξ t + d t) (Ici t) t)
    (hdist : ∀ t, 0 ≤ t → |d t| ≤ D) :
    ∀ t, 0 ≤ t → Real.exp (-γ * t) * (R - ξ 0) ≤ R - ξ t ∧
      Real.exp (-γ * t) * (R + ξ 0) ≤ R + ξ t := by
  -- each margin h obeys h' ≥ -γ h; compare with e^{-γt} h(0)
  have margin : ∀ h g : ℝ → ℝ, ContinuousOn h (Ici 0) →
      (∀ t, 0 ≤ t → HasDerivWithinAt h (g t) (Ici t) t) → (∀ t, 0 ≤ t → -γ * h t ≤ g t) →
      ∀ t, 0 ≤ t → Real.exp (-γ * t) * h 0 ≤ h t := by
    intro h g hhc hhd hg t ht
    set w : ℝ → ℝ := fun s => h s * Real.exp (γ * s) with hw
    have hwc : ContinuousOn w (Ici 0) :=
      hhc.mul (Real.continuous_exp.comp (continuous_const.mul continuous_id)).continuousOn
    have hwd : ∀ s, 0 ≤ s → HasDerivWithinAt w
        (g s * Real.exp (γ * s) + h s * (Real.exp (γ * s) * γ)) (Ici s) s := by
      intro s hs
      have he := ((hasDerivAt_id s).const_mul γ).exp
      simp only [id, mul_one] at he
      exact (hhd s hs).mul he.hasDerivWithinAt
    have hw0 := ge_of_rderiv_linear (ξ := w) (ω := 0) (c := 0) hwc hwd
      (fun s hs => by
        have := hg s hs
        have hE := Real.exp_pos (γ * s)
        simp only [zero_mul]
        nlinarith)
    have h1 := hw0 t ht
    simp only [zero_mul, mul_zero, Real.exp_zero, mul_one, zero_add, sub_zero, hw] at h1
    have hE : Real.exp (-γ * t) * Real.exp (γ * t) = 1 := by rw [← Real.exp_add]; simp
    calc Real.exp (-γ * t) * h 0 ≤ Real.exp (-γ * t) * (h t * Real.exp (γ * t)) :=
          mul_le_mul_of_nonneg_left h1 (Real.exp_pos _).le
      _ = h t := by rw [mul_comm (h t), ← mul_assoc, hE, one_mul]
  intro t ht
  constructor
  · exact margin (fun s => R - ξ s) (fun s => -(-γ * ξ s + d s)) (continuousOn_const.sub hc)
      (fun s hs => (hd s hs).const_sub R)
      (fun s hs => by have := (abs_le.1 (hdist s hs)).2; nlinarith) t ht
  · exact margin (fun s => R + ξ s) (fun s => -γ * ξ s + d s) (continuousOn_const.add hc)
      (fun s hs => (hd s hs).const_add R)
      (fun s hs => by have := (abs_le.1 (hdist s hs)).1; nlinarith) t ht

/-- Result 58.7.1. Outside `K` no admitted controller can guarantee bounded `ξ`: if
`ξ(0) > R = b - D/ω₀`, the constant admitted disturbance `d = D` gives, for every pressure
history with `p ≤ b`, `ξ(t) ≥ R + (ξ(0) - R) e^{ω₀ t}`, which grows without bound (and
symmetrically for `ξ(0) < -R` with `d = -D` and `p ≥ -b`). With Result 58.5.1, `K` is exactly
the set of starts from which bounded `ξ` can be guaranteed. -/
theorem result_58_7_1 {ω₀ b D : ℝ} (hω : 0 < ω₀) {ξ p : ℝ → ℝ} (hc : ContinuousOn ξ (Ici 0))
    (hd : ∀ t, 0 ≤ t → HasDerivWithinAt ξ (ω₀ * (ξ t - p t) + D) (Ici t) t)
    (hp : ∀ t, 0 ≤ t → p t ≤ b) (h0 : b - D / ω₀ < ξ 0) :
    (∀ t, 0 ≤ t → (b - D / ω₀) + (ξ 0 - (b - D / ω₀)) * Real.exp (ω₀ * t) ≤ ξ t) ∧
    ∀ M, ∃ t, 0 ≤ t ∧ M < ξ t := by
  have hlow := ge_of_rderiv_linear (c := b - D / ω₀) hc hd
    (fun t ht => by
      have := hp t ht
      have : ω₀ * (b - D / ω₀) = ω₀ * b - D := by field_simp
      nlinarith)
  refine ⟨hlow, fun M => ?_⟩
  have hlim : Tendsto (fun t => (b - D / ω₀) + (ξ 0 - (b - D / ω₀)) * Real.exp (ω₀ * t))
      atTop atTop :=
    tendsto_atTop_add_const_left _ _ ((Real.tendsto_exp_atTop.comp
      (tendsto_id.const_mul_atTop hω)).const_mul_atTop (by linarith))
  obtain ⟨t, ht⟩ := (hlim.eventually_gt_atTop M).exists_forall_of_atTop
  exact ⟨max t 0, le_max_right _ _, lt_of_lt_of_le (ht _ (le_max_left _ _))
    (hlow _ (le_max_right _ _))⟩

end AMTO
