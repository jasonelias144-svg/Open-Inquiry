/-
A Mathematical Theory of Opposites, Lean companion. Chapter 55: phase populations, the
alignment measures `Z_m`, antiphase targets on a graph, and the three-phase shape.
-/
import Mathlib

namespace AMTO

open Real Filter Topology Set

section Alignment

open Complex

/-- Definition 55.1.1: `Z_m(θ) = (1/N) Σ_j exp(i m θ_j)`. -/
noncomputable def Zm {N : ℕ} (m : ℕ) (θ : Fin N → ℝ) : ℂ :=
  (1 / (N : ℂ)) * ∑ j, Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I)

lemma norm_Zm {N : ℕ} (m : ℕ) (θ : Fin N → ℝ) :
    ‖Zm m θ‖ = ‖∑ j, Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I)‖ / N := by
  simp only [Zm, norm_mul, norm_div, norm_one, Complex.norm_natCast]
  ring

/-- Result 55.2.1 (and its last paragraph). `r_m = 1` exactly when all the unit vectors
`exp(i m θ_j)` coincide; `m = 1` is complete in-phase alignment. -/
theorem result_55_2_1_rm_eq_one {N : ℕ} (hN : 0 < N) (m : ℕ) (θ : Fin N → ℝ) :
    ‖Zm m θ‖ = 1 ↔ ∀ j k, Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I)
      = Complex.exp ((((m : ℝ) * θ k : ℝ) : ℂ) * I) := by
  set u : Fin N → ℂ := fun j => Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I) with hu
  have hnorm : ∀ j, ‖u j‖ = 1 := fun j => norm_exp_ofReal_mul_I _
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hsum : ∑ j, ‖u j‖ = N := by simp [hnorm]
  rw [norm_Zm, div_eq_one_iff_eq hNr.ne', ← hsum,
    norm_sum_eq_iff_pairwise_sameRay]
  constructor
  · intro h j k
    by_cases hjk : j = k
    · rw [hjk]
    · have hs : SameRay ℝ (u j) (u k) :=
        h (Finset.mem_coe.2 (Finset.mem_univ j)) (Finset.mem_coe.2 (Finset.mem_univ k)) hjk
      exact hs.eq_of_norm_eq (by rw [hnorm, hnorm])
  · intro h j _ k _ _
    have : u j = u k := h j k
    show SameRay ℝ (u j) (u k)
    rw [this]

/-- Result 55.2.1. A common phase shift `α` multiplies `Z_m` by `exp(i m α)` and leaves `r_m`
unchanged. -/
theorem result_55_2_1_shift {N : ℕ} (m : ℕ) (θ : Fin N → ℝ) (α : ℝ) :
    Zm m (fun j => θ j + α) = Complex.exp ((((m : ℝ) * α : ℝ) : ℂ) * I) * Zm m θ ∧
    ‖Zm m (fun j => θ j + α)‖ = ‖Zm m θ‖ := by
  have h : Zm m (fun j => θ j + α) = Complex.exp ((((m : ℝ) * α : ℝ) : ℂ) * I) * Zm m θ := by
    simp only [Zm, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [mul_left_comm, ← Complex.exp_add]
    congr 1; congr 1; push_cast; ring
  refine ⟨h, ?_⟩
  rw [h, norm_mul, norm_exp_ofReal_mul_I, one_mul]

/-- Result 55.2.1. Permuting oscillator labels leaves every `Z_m` unchanged. -/
theorem result_55_2_1_perm {N : ℕ} (m : ℕ) (θ : Fin N → ℝ) (σ : Equiv.Perm (Fin N)) :
    Zm m (θ ∘ σ) = Zm m θ := by
  simp only [Zm, Function.comp]
  congr 1
  exact Equiv.sum_comp σ (fun j => Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I))

/-- Result 55.2.1. Reflecting all phases replaces `Z_m` by its complex conjugate and keeps
every `r_m`. -/
theorem result_55_2_1_reflect {N : ℕ} (m : ℕ) (θ : Fin N → ℝ) :
    Zm m (fun j => -θ j) = (starRingEnd ℂ) (Zm m θ) ∧ ‖Zm m (fun j => -θ j)‖ = ‖Zm m θ‖ := by
  have h : Zm m (fun j => -θ j) = (starRingEnd ℂ) (Zm m θ) := by
    simp only [Zm, map_mul, map_sum, map_div₀, map_one, map_natCast]
    congr 1; congr 1; funext j
    rw [← Complex.exp_conj]; congr 1
    simp [Complex.conj_ofReal]
  exact ⟨h, by rw [h, Complex.norm_conj]⟩

/-- Result 55.2.1, last paragraph. When all `exp(i m θ_j)` coincide (`m > 0`), each phase
differs from a reference phase by a multiple of `2π/m`: the phases occupy at most `m`
equally spaced directions. Conversely any such arrangement, with any populations, has all
`exp(i m θ_j)` equal. -/
theorem result_55_2_1_directions {N : ℕ} {m : ℕ} (hm : 0 < m) (θ : Fin N → ℝ) (j₀ : Fin N) :
    (∀ j k, Complex.exp ((((m : ℝ) * θ j : ℝ) : ℂ) * I)
      = Complex.exp ((((m : ℝ) * θ k : ℝ) : ℂ) * I)) ↔
    ∀ j, ∃ k : ℤ, θ j = θ j₀ + 2 * π * k / m := by
  have hm' : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  have hmC : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  constructor
  · intro h j
    obtain ⟨n, hn⟩ := Complex.exp_eq_exp_iff_exists_int.1 (h j j₀)
    refine ⟨n, ?_⟩
    have := congrArg Complex.im hn
    simp at this
    field_simp
    linarith
  · intro h j k
    obtain ⟨a, ha⟩ := h j
    obtain ⟨b, hb⟩ := h k
    rw [Complex.exp_eq_exp_iff_exists_int]
    refine ⟨a - b, ?_⟩
    rw [ha, hb]
    push_cast
    field_simp
    ring

/-- Result 55.2.1, second paragraph. `r₁ = 0` does not identify disorder: two antipodal
oscillators have `r₁ = 0` while `r₂ = 1`. -/
theorem result_55_2_1_antipodal :
    Zm 1 ![(0 : ℝ), π] = 0 ∧ ‖Zm 2 ![(0 : ℝ), π]‖ = 1 := by
  constructor
  · simp [Zm, Fin.sum_univ_two, Complex.exp_pi_mul_I]
  · rw [result_55_2_1_rm_eq_one (by norm_num)]
    intro j k
    fin_cases j <;> fin_cases k <;> simp

end Alignment

section Antiphase

open Complex

/-- Result 55.7.1. All antiphase targets on a graph (`exp(iθ_v) = -exp(iθ_w)` on every edge)
can be met exactly when the graph is bipartite. -/
theorem result_55_7_1 {V : Type*} (G : SimpleGraph V) :
    (∃ θ : V → ℝ, ∀ v w, G.Adj v w →
      Complex.exp ((θ v : ℂ) * I) = -Complex.exp ((θ w : ℂ) * I)) ↔ G.IsBipartite := by
  constructor
  · rintro ⟨θ, hθ⟩
    have key : ∀ v w, G.Adj v w → ∃ k : ℤ, θ v / π = θ w / π + (2 * k + 1) := by
      intro v w hvw
      have h0 := hθ v w hvw
      have h : Complex.exp ((θ v : ℂ) * I) = Complex.exp (((θ w + π : ℝ) : ℂ) * I) := by
        rw [h0]; push_cast; rw [add_mul, Complex.exp_add, Complex.exp_pi_mul_I]; ring
      rw [Complex.exp_eq_exp_iff_exists_int] at h
      obtain ⟨n, hn⟩ := h
      refine ⟨n, ?_⟩
      have := congrArg Complex.im hn
      simp at this
      field_simp
      linarith
    refine ⟨SimpleGraph.Coloring.mk (fun v => if Even ⌊θ v / π⌋ then 0 else 1) ?_⟩
    intro v w hvw
    obtain ⟨k, hk⟩ := key v w hvw
    have hf : ⌊θ v / π⌋ = ⌊θ w / π⌋ + (2 * k + 1) := by
      rw [hk, show (2 * (k : ℝ) + 1) = ((2 * k + 1 : ℤ) : ℝ) by push_cast; ring,
        Int.floor_add_intCast]
    have hpar : Even ⌊θ v / π⌋ ↔ ¬ Even ⌊θ w / π⌋ := by
      rw [hf, Int.even_add, Int.even_add_one, Int.even_mul]
      simp
    by_cases hw : Even ⌊θ w / π⌋
    · simp [hw, hpar.not.2 (not_not.2 hw)]
    · simp [hw, hpar.2 hw]
  · rintro ⟨c⟩
    refine ⟨fun v => if c v = 0 then 0 else π, fun v w hvw => ?_⟩
    have hne : c v ≠ c w := c.valid hvw
    have h01 : ∀ i : Fin 2, i = 0 ∨ i = 1 := fun i => by fin_cases i <;> simp
    rcases h01 (c v) with hv | hv <;> rcases h01 (c w) with hw | hw
    · exact absurd (hv.trans hw.symm) hne
    · simp [hv, hw, Complex.exp_pi_mul_I]
    · simp [hv, hw, Complex.exp_pi_mul_I]
    · exact absurd (hv.trans hw.symm) hne

/-- Result 55.7.1, last paragraph. A four-cycle and the complete graph on four nodes are
different constraint systems: the four-cycle's antiphase targets can all be met, the complete
graph's cannot (it contains a triangle). -/
theorem result_55_7_1_examples :
    (∃ θ : Fin 4 → ℝ, ∀ v w : Fin 4, (w = v + 1 ∨ v = w + 1) →
      Complex.exp ((θ v : ℂ) * I) = -Complex.exp ((θ w : ℂ) * I)) ∧
    ¬ (∃ θ : Fin 4 → ℝ, ∀ v w : Fin 4, v ≠ w →
      Complex.exp ((θ v : ℂ) * I) = -Complex.exp ((θ w : ℂ) * I)) := by
  constructor
  · refine ⟨![0, π, 0, π], ?_⟩
    intro v w h
    fin_cases v <;> fin_cases w <;> simp at h <;> simp [Complex.exp_pi_mul_I]
  · rintro ⟨θ, hθ⟩
    have h01 := hθ 0 1 (by decide)
    have h12 := hθ 1 2 (by decide)
    have h02 := hθ 0 2 (by decide)
    have h2 : Complex.exp ((θ 2 : ℂ) * I) = 0 := by
      have : Complex.exp ((θ 2 : ℂ) * I) = -Complex.exp ((θ 2 : ℂ) * I) := by
        rw [← h02, h01, h12, neg_neg]
      linear_combination this / 2
    exact Complex.exp_ne_zero _ h2

end Antiphase

section ThreePhase

/-- Section 55.9: `Q₃ = Σ_{i<j} [1 + cos(θ_i - θ_j)]` for three phases. -/
noncomputable def Q3 (a b c : ℝ) : ℝ :=
  (1 + cos (a - b)) + (1 + cos (a - c)) + (1 + cos (b - c))

/-- The gradient of `Q₃`: `∂Q/∂θ_j = -Σ_{k≠j} sin(θ_j - θ_k)`. -/
noncomputable def gQ0 (a b c : ℝ) : ℝ := -(sin (a - b) + sin (a - c))
noncomputable def gQ1 (a b c : ℝ) : ℝ := -(sin (b - a) + sin (b - c))
noncomputable def gQ2 (a b c : ℝ) : ℝ := -(sin (c - a) + sin (c - b))

lemma sin_sub_swap (x y : ℝ) : sin (y - x) = -sin (x - y) := by
  rw [← sin_neg, neg_sub]

/-- The gradient sums to zero (Section 55.10). -/
lemma gQ_sum (a b c : ℝ) : gQ0 a b c + gQ1 a b c + gQ2 a b c = 0 := by
  simp only [gQ0, gQ1, gQ2, sin_sub_swap a b, sin_sub_swap a c, sin_sub_swap b c]; ring

/-- The directional derivative of `Q₃` along `(η₀, η₁, η₂)` is `Σ η_j ∂Q/∂θ_j`. -/
lemma hasDerivAt_Q3_line (a b c p q r t : ℝ) :
    HasDerivAt (fun s => Q3 (a + s * p) (b + s * q) (c + s * r))
      (p * gQ0 (a + t * p) (b + t * q) (c + t * r) + q * gQ1 (a + t * p) (b + t * q) (c + t * r)
        + r * gQ2 (a + t * p) (b + t * q) (c + t * r)) t := by
  have hl : ∀ (x y u v : ℝ), HasDerivAt (fun s => (x + s * u) - (y + s * v)) (u - v) t :=
    fun x y u v => by
      have h1 : HasDerivAt (fun s => x + s * u) u t := by
        simpa using ((hasDerivAt_id t).mul_const u).const_add x
      have h2 : HasDerivAt (fun s => y + s * v) v t := by
        simpa using ((hasDerivAt_id t).mul_const v).const_add y
      exact h1.sub h2
  have h1 := ((hl a b p q).cos.const_add 1).add ((hl a c p r).cos.const_add 1) |>.add
    ((hl b c q r).cos.const_add 1)
  simp only [Q3]
  convert h1 using 1
  simp only [gQ0, gQ1, gQ2, sin_sub_swap (a + t * p) (b + t * q),
    sin_sub_swap (a + t * p) (c + t * r), sin_sub_swap (b + t * q) (c + t * r)]
  ring

lemma cos_two_pi_div_three : cos (2 * π / 3) = -1 / 2 := by
  rw [show 2 * π / 3 = π - π / 3 by ring, cos_pi_sub, cos_pi_div_three]; norm_num
lemma sin_two_pi_div_three : sin (2 * π / 3) = √3 / 2 := by
  rw [show 2 * π / 3 = π - π / 3 by ring, sin_pi_sub, sin_pi_div_three]
lemma cos_four_pi_div_three : cos (4 * π / 3) = -1 / 2 := by
  rw [show 4 * π / 3 = π / 3 + π by ring, cos_add_pi, cos_pi_div_three]; norm_num
lemma sin_four_pi_div_three : sin (4 * π / 3) = -(√3 / 2) := by
  rw [show 4 * π / 3 = π / 3 + π by ring, sin_add_pi, sin_pi_div_three]

/-- The deviation from the equally spaced shape `(0, 2π/3, 4π/3)`: the pair differences are
`d₀₁ = -2π/3`, `d₀₂ = -4π/3`, `d₁₂ = -2π/3`. The quantity `η · ∇Q(θ* + η)`. -/
noncomputable def Pdot (x y z : ℝ) : ℝ :=
  x * gQ0 (0 + x) (2 * π / 3 + y) (4 * π / 3 + z) + y * gQ1 (0 + x) (2 * π / 3 + y) (4 * π / 3 + z)
    + z * gQ2 (0 + x) (2 * π / 3 + y) (4 * π / 3 + z)

/-- `η · ∇Q(θ* + η)` written by pairs: `-Σ e sin(d + e)` with `e = η_i - η_j`. -/
lemma Pdot_pairs (x y z : ℝ) :
    Pdot x y z = -((x - y) * sin (-(2 * π / 3) + (x - y)) + (x - z) * sin (-(4 * π / 3) + (x - z))
      + (y - z) * sin (-(2 * π / 3) + (y - z))) := by
  simp only [Pdot, gQ0, gQ1, gQ2]
  rw [sin_sub_swap (0 + x) (2 * π / 3 + y), sin_sub_swap (0 + x) (4 * π / 3 + z),
    sin_sub_swap (2 * π / 3 + y) (4 * π / 3 + z)]
  have e1 : 0 + x - (2 * π / 3 + y) = -(2 * π / 3) + (x - y) := by ring
  have e2 : 0 + x - (4 * π / 3 + z) = -(4 * π / 3) + (x - z) := by ring
  have e3 : 2 * π / 3 + y - (4 * π / 3 + z) = -(2 * π / 3) + (y - z) := by ring
  rw [e1, e2, e3]; ring

/-- Result 55.11.1. The gradient vanishes at the equally spaced shape. -/
theorem result_55_11_1_gradient :
    gQ0 0 (2 * π / 3) (4 * π / 3) = 0 ∧ gQ1 0 (2 * π / 3) (4 * π / 3) = 0 ∧
    gQ2 0 (2 * π / 3) (4 * π / 3) = 0 := by
  have h1 : sin (0 - 2 * π / 3) = -(√3 / 2) := by rw [zero_sub, sin_neg, sin_two_pi_div_three]
  have h2 : sin (0 - 4 * π / 3) = √3 / 2 := by rw [zero_sub, sin_neg, sin_four_pi_div_three, neg_neg]
  have h3 : sin (2 * π / 3 - 4 * π / 3) = -(√3 / 2) := by
    rw [show 2 * π / 3 - 4 * π / 3 = -(2 * π / 3) by ring, sin_neg, sin_two_pi_div_three]
  simp only [gQ0, gQ1, gQ2, sin_sub_swap 0 (2 * π / 3), sin_sub_swap 0 (4 * π / 3),
    sin_sub_swap (2 * π / 3) (4 * π / 3), h1, h2, h3]
  refine ⟨by ring, by ring, by ring⟩

/-- Result 55.11.1. The second derivative of `Q₃` along any perturbation `η` at the equally
spaced shape is `(1/2) Σ_{i<j} (η_i - η_j)²` (the Hessian's quadratic form). -/
theorem result_55_11_1_hessian (p q r : ℝ) :
    HasDerivAt (fun t => p * gQ0 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r)
        + q * gQ1 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r)
        + r * gQ2 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r))
      ((1 / 2) * ((p - q) ^ 2 + (p - r) ^ 2 + (q - r) ^ 2)) 0 := by
  -- direct computation of the derivative of the pair form
  have hl : ∀ (d u : ℝ), HasDerivAt (fun t => u * sin (d + t * u)) (u * (cos (d + 0 * u) * u)) 0 :=
    fun d u => by
      have := (((hasDerivAt_id (0:ℝ)).mul_const u).const_add d).sin.const_mul u
      simpa using this
  have hsum := ((hl (-(2 * π / 3)) (p - q)).add (hl (-(4 * π / 3)) (p - r))).add
    (hl (-(2 * π / 3)) (q - r))
  have heq : (fun t => p * gQ0 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r)
        + q * gQ1 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r)
        + r * gQ2 (0 + t * p) (2 * π / 3 + t * q) (4 * π / 3 + t * r))
      = fun t => -((p - q) * sin (-(2 * π / 3) + t * (p - q)) + (p - r) * sin (-(4 * π / 3) + t * (p - r))
          + (q - r) * sin (-(2 * π / 3) + t * (q - r))) := by
    funext t
    simp only [gQ0, gQ1, gQ2]
    rw [sin_sub_swap (0 + t * p) (2 * π / 3 + t * q), sin_sub_swap (0 + t * p) (4 * π / 3 + t * r),
      sin_sub_swap (2 * π / 3 + t * q) (4 * π / 3 + t * r)]
    have e1 : 0 + t * p - (2 * π / 3 + t * q) = -(2 * π / 3) + t * (p - q) := by ring
    have e2 : 0 + t * p - (4 * π / 3 + t * r) = -(4 * π / 3) + t * (p - r) := by ring
    have e3 : 2 * π / 3 + t * q - (4 * π / 3 + t * r) = -(2 * π / 3) + t * (q - r) := by ring
    rw [e1, e2, e3]; ring
  rw [heq]
  have h := hsum.neg
  convert h using 1
  have c1 : cos (-(2 * π / 3) + 0 * (p - q)) = -1 / 2 := by
    rw [zero_mul, add_zero, cos_neg, cos_two_pi_div_three]
  have c2 : cos (-(4 * π / 3) + 0 * (p - r)) = -1 / 2 := by
    rw [zero_mul, add_zero, cos_neg, cos_four_pi_div_three]
  have c3 : cos (-(2 * π / 3) + 0 * (q - r)) = -1 / 2 := by
    rw [zero_mul, add_zero, cos_neg, cos_two_pi_div_three]
  rw [c1, c2, c3]; ring

/-- Result 55.11.1. On centered perturbations the pairwise squared differences sum to
`3 Σ η_j²`, so the Hessian acts there as `3/2` times the identity: with matrix entries `1` on
the diagonal and `-1/2` off it, `H η = (3/2) η`, and the linearized descent law has rate
`-3a/2`. -/
theorem result_55_11_1_centered (p q r : ℝ) (h : p + q + r = 0) :
    (p - q) ^ 2 + (p - r) ^ 2 + (q - r) ^ 2 = 3 * (p ^ 2 + q ^ 2 + r ^ 2) ∧
    (p - q / 2 - r / 2 = 3 / 2 * p ∧ -p / 2 + q - r / 2 = 3 / 2 * q ∧
      -p / 2 - q / 2 + r = 3 / 2 * r) ∧
    (1 / 2) * ((p - q) ^ 2 + (p - r) ^ 2 + (q - r) ^ 2)
      = p * (p - q / 2 - r / 2) + q * (-p / 2 + q - r / 2) + r * (-p / 2 - q / 2 + r) := by
  have hr : r = -p - q := by linarith
  subst hr
  refine ⟨by ring, ⟨by ring, by ring, by ring⟩, by ring⟩

/-- One pair's contribution to `η · ∇Q(θ* + η)`, with `σ = sin d`, `cos d = -1/2`:
`-e sin(d + e) ≥ e²/4 - e σ` whenever `|e| ≤ 1/2` and `|σ| ≤ 7/8`. -/
lemma pair_bound (d e : ℝ) (hcos : cos d = -1 / 2) (hsin : |sin d| ≤ 7 / 8) (he : |e| ≤ 1 / 2) :
    e ^ 2 / 4 - e * sin d ≤ -(e * sin (d + e)) := by
  rw [sin_add, hcos]
  have h1 : 0 ≤ 1 - cos e := by linarith [cos_le_one e]
  have h2 : 1 - cos e ≤ e ^ 2 / 2 := by linarith [one_sub_sq_div_two_le_cos (x := e)]
  have h3 : e ^ 2 - e ^ 4 / 6 ≤ e * sin e := by
    rcases lt_trichotomy e 0 with h | h | h
    · have := sin_gt_sub_cube (x := -e) (by linarith)
      rw [sin_neg] at this
      nlinarith
    · subst h; simp
    · have := sin_gt_sub_cube h; nlinarith
  have he2 : e ^ 2 ≤ 1 / 4 := by
    have := sq_abs e; nlinarith [abs_nonneg e]
  have h4 : |e * sin d * (1 - cos e)| ≤ (7 / 32) * e ^ 2 := by
    rw [abs_mul, abs_mul, abs_of_nonneg h1]
    have : |e| * |sin d| * (1 - cos e) ≤ (1 / 2) * (7 / 8) * (e ^ 2 / 2) := by
      apply mul_le_mul (mul_le_mul he hsin (abs_nonneg _) (by norm_num)) h2 h1 (by norm_num)
    linarith
  have h5 := (abs_le.1 h4).1
  nlinarith [h5, h3, he2]

/-- Result 55.11.1, the local nonlinear estimate. For every perturbation whose pair
differences are at most `1/2` in size, `η · ∇Q(θ* + η) ≥ (1/4) Σ_{i<j} (η_i - η_j)²`; on
centered perturbations this is `≥ (3/4) ‖η‖²`. -/
theorem result_55_11_1_estimate (x y z : ℝ) (h1 : |x - y| ≤ 1 / 2) (h2 : |x - z| ≤ 1 / 2)
    (h3 : |y - z| ≤ 1 / 2) :
    (1 / 4) * ((x - y) ^ 2 + (x - z) ^ 2 + (y - z) ^ 2) ≤ Pdot x y z := by
  have hs3 : √3 < 7 / 4 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hs3' : 0 ≤ √3 := Real.sqrt_nonneg 3
  have sA : sin (-(2 * π / 3)) = -(√3 / 2) := by rw [sin_neg, sin_two_pi_div_three]
  have sB : sin (-(4 * π / 3)) = √3 / 2 := by rw [sin_neg, sin_four_pi_div_three, neg_neg]
  have cA : cos (-(2 * π / 3)) = -1 / 2 := by rw [cos_neg, cos_two_pi_div_three]
  have cB : cos (-(4 * π / 3)) = -1 / 2 := by rw [cos_neg, cos_four_pi_div_three]
  have bA : |sin (-(2 * π / 3))| ≤ 7 / 8 := by
    rw [sA, abs_neg, abs_of_nonneg (by positivity)]; linarith
  have bB : |sin (-(4 * π / 3))| ≤ 7 / 8 := by
    rw [sB, abs_of_nonneg (by positivity)]; linarith
  have p1 := pair_bound _ _ cA bA h1
  have p2 := pair_bound _ _ cB bB h2
  have p3 := pair_bound _ _ cA bA h3
  rw [Pdot_pairs]
  rw [sA] at p1 p3
  rw [sB] at p2
  nlinarith [p1, p2, p3]

/-- Result 55.11.1, the dynamics. In coordinates rotating at `ω`, the descent law
`θ_j' = ω - a ∂Q/∂θ_j` makes the deviation `(x, y, z)` from the equally spaced shape obey
`x' = -a ∂₀Q(θ* + η)` and so on. Then the sum `x + y + z` is constant, and a centered start with
`x² + y² + z² < 1/8` stays in the estimate's neighborhood and satisfies
`‖η(t)‖² ≤ ‖η(0)‖² exp(-(3a/2) t)` for all `t ≥ 0`. -/
theorem result_55_11_1_stable {a : ℝ} (ha : 0 < a) {x y z : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt x (-a * gQ0 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hy : ∀ t, HasDerivAt y (-a * gQ1 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hz : ∀ t, HasDerivAt z (-a * gQ2 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hc : x 0 + y 0 + z 0 = 0) (hsmall : x 0 ^ 2 + y 0 ^ 2 + z 0 ^ 2 < 1 / 8) :
    ∀ t, 0 ≤ t → x t ^ 2 + y t ^ 2 + z t ^ 2
      ≤ (x 0 ^ 2 + y 0 ^ 2 + z 0 ^ 2) * Real.exp (-(3 * a / 2) * t) := by
  -- the sum is conserved
  have hS : ∀ t, x t + y t + z t = 0 := by
    have hd : ∀ t, HasDerivAt (fun s => x s + y s + z s) 0 t := by
      intro t
      have := ((hx t).add (hy t)).add (hz t)
      convert this using 1
      have := gQ_sum (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)
      linear_combination a * this
    intro t
    have := is_const_of_deriv_eq_zero (f := fun s => x s + y s + z s)
      (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t 0
    simpa [hc] using this
  -- the squared norm and its derivative
  set W : ℝ → ℝ := fun t => x t ^ 2 + y t ^ 2 + z t ^ 2 with hW
  have hWd : ∀ t, HasDerivAt W (-(2 * a) * Pdot (x t) (y t) (z t)) t := by
    intro t
    have := (((hx t).pow 2).add ((hy t).pow 2)).add ((hz t).pow 2)
    convert this using 1
    simp only [Pdot]; push_cast; ring
  have hcont : Continuous W := continuous_iff_continuousAt.2 fun t => (hWd t).continuousAt
  -- inside the ball W ≤ 1/8 the pair differences are at most 1/2
  have hball : ∀ t, W t ≤ 1 / 8 → (1 / 4) * ((x t - y t) ^ 2 + (x t - z t) ^ 2 + (y t - z t) ^ 2)
      ≤ Pdot (x t) (y t) (z t) := by
    intro t hWt
    simp only [hW] at hWt
    apply result_55_11_1_estimate
    all_goals
      rw [abs_le]; constructor <;> nlinarith [sq_nonneg (x t + y t), sq_nonneg (x t + z t),
        sq_nonneg (y t + z t), sq_nonneg (x t - y t), sq_nonneg (x t - z t), sq_nonneg (y t - z t)]
  have hdecay : ∀ t, W t ≤ 1 / 8 → -(2 * a) * Pdot (x t) (y t) (z t) ≤ -(3 * a / 2) * W t := by
    intro t hWt
    have h1 := hball t hWt
    have h2 := (result_55_11_1_centered (x t) (y t) (z t) (hS t)).1
    simp only [hW]
    nlinarith
  -- step 1: the ball is never left (barrier with a slower exponential)
  have hstay : ∀ t, 0 ≤ t → W t < 1 / 8 := by
    intro T hT
    set ε := (1 / 8 - W 0) / 2 with hε
    have hεpos : 0 < ε := by simp only [hε, hW]; linarith
    have hB : ∀ t, HasDerivAt (fun s => (W 0 + ε) * Real.exp (-(3 * a / 4) * s))
        (-(3 * a / 4) * ((W 0 + ε) * Real.exp (-(3 * a / 4) * t))) t := by
      intro t
      have h := ((hasDerivAt_id t).const_mul (-(3 * a / 4))).exp.const_mul (W 0 + ε)
      simp only [id, mul_one] at h
      convert h using 1; ring
    have hW0 : 0 ≤ W 0 := by simp only [hW]; positivity
    have key := image_le_of_deriv_right_lt_deriv_boundary' (f := W)
      (f' := fun t => -(2 * a) * Pdot (x t) (y t) (z t)) (a := 0) (b := T)
      (B := fun s => (W 0 + ε) * Real.exp (-(3 * a / 4) * s))
      (B' := fun t => -(3 * a / 4) * ((W 0 + ε) * Real.exp (-(3 * a / 4) * t)))
      hcont.continuousOn (fun t _ => (hWd t).hasDerivWithinAt)
      (by simp; linarith)
      (fun t _ => (hB t).continuousAt.continuousWithinAt)
      (fun t _ => (hB t).hasDerivWithinAt)
      (by
        intro t ht hWB
        have hE : Real.exp (-(3 * a / 4) * t) ≤ 1 := by
          rw [Real.exp_le_one_iff]; nlinarith [ht.1]
        have hBpos : 0 < (W 0 + ε) * Real.exp (-(3 * a / 4) * t) := by positivity
        have hWt : W t ≤ 1 / 8 := by
          rw [hWB]
          calc (W 0 + ε) * Real.exp (-(3 * a / 4) * t) ≤ (W 0 + ε) * 1 :=
                mul_le_mul_of_nonneg_left hE (by linarith)
            _ ≤ 1 / 8 := by simp only [hε]; linarith
        have := hdecay t hWt
        rw [hWB] at this
        nlinarith)
    have hT' := key ⟨hT, le_rfl⟩
    have hE : Real.exp (-(3 * a / 4) * T) ≤ 1 := by
      rw [Real.exp_le_one_iff]; nlinarith
    calc W T ≤ (W 0 + ε) * Real.exp (-(3 * a / 4) * T) := hT'
      _ ≤ (W 0 + ε) * 1 := mul_le_mul_of_nonneg_left hE (by linarith)
      _ < 1 / 8 := by simp only [hε]; linarith
  -- step 2: the sharp rate, from W(t) exp((3a/2) t) not increasing
  have hanti : AntitoneOn (fun t => W t * Real.exp ((3 * a / 2) * t)) (Ici 0) := by
    have hd : ∀ t, HasDerivAt (fun t => W t * Real.exp ((3 * a / 2) * t))
        (-(2 * a) * Pdot (x t) (y t) (z t) * Real.exp ((3 * a / 2) * t)
          + W t * ((3 * a / 2) * Real.exp ((3 * a / 2) * t))) t := by
      intro t
      have h := ((hasDerivAt_id t).const_mul (3 * a / 2)).exp
      simp only [id, mul_one] at h
      convert (hWd t).mul h using 1; ring
    apply antitoneOn_of_deriv_nonpos (convex_Ici 0)
      (fun t _ => (hd t).continuousAt.continuousWithinAt)
      (fun t _ => (hd t).differentiableAt.differentiableWithinAt)
    intro t ht
    rw [interior_Ici] at ht
    rw [(hd t).deriv]
    have := hdecay t (hstay t (le_of_lt ht)).le
    have hE := Real.exp_pos ((3 * a / 2) * t)
    nlinarith
  intro t ht
  have h := hanti (mem_Ici.2 le_rfl) (mem_Ici.2 ht) ht
  simp only [mul_zero, Real.exp_zero, mul_one] at h
  have hE : Real.exp ((3 * a / 2) * t) * Real.exp (-(3 * a / 2) * t) = 1 := by
    rw [← Real.exp_add]; simp
  have hE2 := Real.exp_pos (-(3 * a / 2) * t)
  calc W t = W t * Real.exp ((3 * a / 2) * t) * Real.exp (-(3 * a / 2) * t) := by
        rw [mul_assoc, hE, mul_one]
    _ ≤ W 0 * Real.exp (-(3 * a / 2) * t) := mul_le_mul_of_nonneg_right h hE2.le

/-- Result 55.11.1, the reversed law. Under gradient ascent `x' = +a ∂₀Q(θ* + η)` (and so on),
a centered solution that stays in the ball `‖η‖² ≤ 1/8` for all later times must start at the
shape itself: the minimizing shape is unstable. -/
theorem result_55_11_1_reversed {a : ℝ} (ha : 0 < a) {x y z : ℝ → ℝ}
    (hx : ∀ t, HasDerivAt x (a * gQ0 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hy : ∀ t, HasDerivAt y (a * gQ1 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hz : ∀ t, HasDerivAt z (a * gQ2 (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)) t)
    (hc : x 0 + y 0 + z 0 = 0)
    (hball : ∀ t, 0 ≤ t → x t ^ 2 + y t ^ 2 + z t ^ 2 ≤ 1 / 8) :
    x 0 = 0 ∧ y 0 = 0 ∧ z 0 = 0 := by
  have hS : ∀ t, x t + y t + z t = 0 := by
    have hd : ∀ t, HasDerivAt (fun s => x s + y s + z s) 0 t := by
      intro t
      have := ((hx t).add (hy t)).add (hz t)
      convert this using 1
      have := gQ_sum (0 + x t) (2 * π / 3 + y t) (4 * π / 3 + z t)
      linear_combination -a * this
    intro t
    have := is_const_of_deriv_eq_zero (f := fun s => x s + y s + z s)
      (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t 0
    simpa [hc] using this
  set W : ℝ → ℝ := fun t => x t ^ 2 + y t ^ 2 + z t ^ 2 with hW
  have hWd : ∀ t, HasDerivAt W ((2 * a) * Pdot (x t) (y t) (z t)) t := by
    intro t
    have := (((hx t).pow 2).add ((hy t).pow 2)).add ((hz t).pow 2)
    convert this using 1
    simp only [Pdot]; push_cast; ring
  have hgrow : ∀ t, 0 ≤ t → (3 * a / 2) * W t ≤ (2 * a) * Pdot (x t) (y t) (z t) := by
    intro t ht
    have hWt := hball t ht
    have h1 : (1 / 4) * ((x t - y t) ^ 2 + (x t - z t) ^ 2 + (y t - z t) ^ 2)
        ≤ Pdot (x t) (y t) (z t) := by
      apply result_55_11_1_estimate
      all_goals
        rw [abs_le]; constructor <;> nlinarith [sq_nonneg (x t + y t), sq_nonneg (x t + z t),
          sq_nonneg (y t + z t), sq_nonneg (x t - y t), sq_nonneg (x t - z t), sq_nonneg (y t - z t)]
    have h2 := (result_55_11_1_centered (x t) (y t) (z t) (hS t)).1
    simp only [hW]
    nlinarith
  have hmono : MonotoneOn (fun t => W t * Real.exp (-(3 * a / 2) * t)) (Ici 0) := by
    have hd : ∀ t, HasDerivAt (fun t => W t * Real.exp (-(3 * a / 2) * t))
        ((2 * a) * Pdot (x t) (y t) (z t) * Real.exp (-(3 * a / 2) * t)
          + W t * (-(3 * a / 2) * Real.exp (-(3 * a / 2) * t))) t := by
      intro t
      have h := ((hasDerivAt_id t).const_mul (-(3 * a / 2))).exp
      simp only [id, mul_one] at h
      convert (hWd t).mul h using 1; ring
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun t _ => (hd t).continuousAt.continuousWithinAt)
      (fun t _ => (hd t).differentiableAt.differentiableWithinAt)
    intro t ht
    rw [interior_Ici] at ht
    rw [(hd t).deriv]
    have := hgrow t (le_of_lt ht)
    have hE := Real.exp_pos (-(3 * a / 2) * t)
    nlinarith
  -- W(0) exp((3a/2) t) ≤ W(t) ≤ 1/8 for all t ≥ 0 forces W(0) = 0
  have hW0 : W 0 = 0 := by
    by_contra hne
    have hpos : 0 < W 0 := lt_of_le_of_ne (by simp only [hW]; positivity) (Ne.symm hne)
    have hlim : Tendsto (fun t => W 0 * Real.exp ((3 * a / 2) * t)) atTop atTop :=
      (Real.tendsto_exp_atTop.comp (tendsto_id.const_mul_atTop (by positivity))).const_mul_atTop hpos
    obtain ⟨t, ht⟩ := (hlim.eventually_gt_atTop (1 / 8)).exists_forall_of_atTop
    set T := max t 0
    have hT := ht T (le_max_left _ _)
    have hm := hmono (mem_Ici.2 le_rfl) (mem_Ici.2 (le_max_right t 0)) (le_max_right t 0)
    simp only [mul_zero, Real.exp_zero, mul_one] at hm
    have hE : Real.exp (-(3 * a / 2) * T) * Real.exp ((3 * a / 2) * T) = 1 := by
      rw [← Real.exp_add]; simp
    have : W 0 * Real.exp ((3 * a / 2) * T) ≤ W T := by
      calc W 0 * Real.exp ((3 * a / 2) * T)
          ≤ W T * Real.exp (-(3 * a / 2) * T) * Real.exp ((3 * a / 2) * T) :=
            mul_le_mul_of_nonneg_right hm (Real.exp_pos _).le
        _ = W T := by rw [mul_assoc, hE, mul_one]
    have := hball T (le_max_right t 0)
    simp only [hW] at *
    linarith
  simp only [hW] at hW0
  refine ⟨by nlinarith [sq_nonneg (x 0), sq_nonneg (y 0), sq_nonneg (z 0)],
    by nlinarith [sq_nonneg (x 0), sq_nonneg (y 0), sq_nonneg (z 0)],
    by nlinarith [sq_nonneg (x 0), sq_nonneg (y 0), sq_nonneg (z 0)]⟩

end ThreePhase

end AMTO
