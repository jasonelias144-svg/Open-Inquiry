/-
A Mathematical Theory of Opposites, Lean companion. Chapters 113 to 127: power balance,
reciprocal feasibility, dependence and recovery, additive interaction, normalized recovery,
finite agreement, and a transferred minimizer.
-/
import Mathlib

namespace AMTO

open Real Filter Topology Set

/-- Result 113.3.1. Suppose `a(t) = A t^α f(t)` and `b(t) = B t^{-β} g(t)` for `t > 0`, with
`A, B > 0` and `f, g → 1` as `t ↓ 0`. Then `a^r b = A^r B t^{rα-β} f^r g`, so the product tends to
`A^{β/α} B` when `r = β/α`, to `0` when `rα - β > 0`, and to `+∞` when `rα - β < 0`. -/
theorem result_113_3_1 (A B α β r : ℝ) (hA : 0 < A) (hB : 0 < B) (f g : ℝ → ℝ)
    (hf : Tendsto f (𝓝[>] 0) (𝓝 1)) (hg : Tendsto g (𝓝[>] 0) (𝓝 1))
    (hfpos : ∀ t, 0 < f t) :
    let P : ℝ → ℝ := fun t => (A * t ^ α * f t) ^ r * (B * t ^ (-β) * g t)
    (∀ t, 0 < t → P t = A ^ r * B * t ^ (r * α - β) * (f t ^ r * g t)) ∧
    (r * α - β = 0 → Tendsto P (𝓝[>] 0) (𝓝 (A ^ r * B))) ∧
    (0 < r * α - β → Tendsto P (𝓝[>] 0) (𝓝 0)) ∧
    (r * α - β < 0 → Tendsto P (𝓝[>] 0) atTop) := by
  intro P
  have hform : ∀ t, 0 < t → P t = A ^ r * B * t ^ (r * α - β) * (f t ^ r * g t) := by
    intro t ht
    simp only [P]
    rw [Real.mul_rpow (by positivity) (hfpos t).le, Real.mul_rpow hA.le (by positivity),
      ← Real.rpow_mul ht.le, Real.rpow_sub ht, Real.rpow_neg ht.le]
    field_simp
  have hfac : Tendsto (fun t => f t ^ r * g t) (𝓝[>] 0) (𝓝 1) := by
    have := (hf.rpow_const (p := r) (Or.inl one_ne_zero)).mul hg
    simpa using this
  have hev : (fun t => A ^ r * B * t ^ (r * α - β) * (f t ^ r * g t)) =ᶠ[𝓝[>] 0] P :=
    eventually_nhdsWithin_of_forall fun t ht => (hform t ht).symm
  have hc : 0 < A ^ r * B := by positivity
  refine ⟨hform, ?_, ?_, ?_⟩
  · intro h0
    refine Tendsto.congr' hev ?_
    have : Tendsto (fun t : ℝ => A ^ r * B * t ^ (r * α - β) * (f t ^ r * g t)) (𝓝[>] 0)
        (𝓝 (A ^ r * B * 1 * 1)) := by
      refine (tendsto_const_nhds.mul ?_).mul hfac
      rw [h0]
      exact tendsto_const_nhds.congr' (eventually_nhdsWithin_of_forall fun t _ => by simp)
    simpa using this
  · intro hpos
    refine Tendsto.congr' hev ?_
    have h1 : Tendsto (fun t : ℝ => t ^ (r * α - β)) (𝓝[>] 0) (𝓝 0) := by
      have := ((Real.continuousAt_rpow_const 0 (r * α - β) (Or.inr hpos.le)).tendsto).mono_left
        (nhdsWithin_le_nhds (s := Set.Ioi 0))
      simpa [Real.zero_rpow hpos.ne'] using this
    have := ((tendsto_const_nhds (x := A ^ r * B)).mul h1).mul hfac
    simpa using this
  · intro hneg
    refine Tendsto.congr' hev ?_
    have h1 : Tendsto (fun t : ℝ => t ^ (r * α - β)) (𝓝[>] 0) atTop :=
      tendsto_rpow_neg_nhdsGT_zero hneg
    have h2 : Tendsto (fun t : ℝ => A ^ r * B * t ^ (r * α - β)) (𝓝[>] 0) atTop :=
      h1.const_mul_atTop hc
    exact h2.atTop_mul_pos one_pos hfac

/-- Result 113.3.1, the example. With `a(t) = 2t²` and `b(t) = 3t^{-3}`, `r = 3/2` and
`a^{3/2} b = 3 · 2^{3/2}` exactly, for every `t > 0`. -/
theorem result_113_3_1_example (t : ℝ) (ht : 0 < t) :
    (2 * t ^ (2 : ℝ)) ^ ((3 : ℝ) / 2) * (3 * t ^ (-(3 : ℝ))) = 3 * 2 ^ ((3 : ℝ) / 2) := by
  rw [Real.mul_rpow (by norm_num) (by positivity), ← Real.rpow_mul ht.le, Real.rpow_neg ht.le]
  have : (2 : ℝ) * (3 / 2) = 3 := by norm_num
  rw [this]
  have ht3 : t ^ (3 : ℝ) ≠ 0 := by positivity
  field_simp

/-- Result 114.9.1. With both members of the pair in `D = [L, U]` (`0 ≤ L ≤ U`), a pair with
product `K` exists exactly when `L² ≤ K ≤ U²` (equivalently `√K ∈ D`); and reversing a feasible
pair gives a feasible pair. -/
theorem result_114_9_1 (L U K : ℝ) (hL : 0 ≤ L) (hLU : L ≤ U) :
    ((∃ x ∈ Icc L U, ∃ y ∈ Icc L U, x * y = K) ↔ L ^ 2 ≤ K ∧ K ≤ U ^ 2) ∧
    (∀ x y, x ∈ Icc L U → y ∈ Icc L U → x * y = K → y * x = K) := by
  refine ⟨⟨?_, ?_⟩, fun x y _ _ h => by rw [mul_comm]; exact h⟩
  · rintro ⟨x, hx, y, hy, rfl⟩
    constructor
    · nlinarith [hx.1, hy.1]
    · nlinarith [hx.2, hy.2, hx.1, hy.1]
  · rintro ⟨h1, h2⟩
    have hK : 0 ≤ K := le_trans (sq_nonneg L) h1
    refine ⟨Real.sqrt K, ⟨?_, ?_⟩, Real.sqrt K, ⟨?_, ?_⟩, Real.mul_self_sqrt hK⟩
    all_goals first
      | exact Real.le_sqrt_of_sq_le h1
      | exact (Real.sqrt_le_sqrt h2).trans_eq (Real.sqrt_sq (hL.trans hLU))

/-- Result 116.2.1. On `{0,1}²`: dependence on an input (some change of that input alone changes
the output) and recovery of the ordered pair (injectivity), for the six rules of the table. -/
def dependsA {β : Type*} (F : Bool → Bool → β) : Prop := ∃ a a' b, F a b ≠ F a' b
def dependsB {β : Type*} (F : Bool → Bool → β) : Prop := ∃ a b b', F a b ≠ F a b'
def recovers {β : Type*} (F : Bool → Bool → β) : Prop := ∀ a b a' b', F a b = F a' b' → a = a' ∧ b = b'

instance {β : Type*} [DecidableEq β] (F : Bool → Bool → β) : Decidable (dependsA F) := by
  unfold dependsA; infer_instance
instance {β : Type*} [DecidableEq β] (F : Bool → Bool → β) : Decidable (dependsB F) := by
  unfold dependsB; infer_instance
instance {β : Type*} [DecidableEq β] (F : Bool → Bool → β) : Decidable (recovers F) := by
  unfold recovers; infer_instance

theorem result_116_2_1 :
    let C : Bool → Bool → ℕ := fun _ _ => 0
    let Pa : Bool → Bool → ℕ := fun a _ => a.toNat
    let S : Bool → Bool → ℕ := fun a b => a.toNat + b.toNat
    let Q : Bool → Bool → Bool := fun a b => xor a b
    let M : Bool → Bool → ℕ := fun a b => a.toNat * b.toNat
    let P : Bool → Bool → Bool × Bool := fun a b => (a, b)
    (¬ dependsA C ∧ ¬ dependsB C ∧ ¬ recovers C) ∧
    (dependsA Pa ∧ ¬ dependsB Pa ∧ ¬ recovers Pa) ∧
    (dependsA S ∧ dependsB S ∧ ¬ recovers S) ∧
    (dependsA Q ∧ dependsB Q ∧ ¬ recovers Q) ∧
    (dependsA M ∧ dependsB M ∧ ¬ recovers M) ∧
    (dependsA P ∧ dependsB P ∧ recovers P) := by
  decide

/-- Result 116.3.2. On the square `{0,1}²`, the contrast
`ΔF = F(1,1) - F(1,0) - F(0,1) + F(0,0)` vanishes exactly when `F(a, b) = f(a) + g(b)`; the
squared sum has values `0, 1, 1, 4` and contrast `2`. -/
theorem result_116_3_2 (F : Bool → Bool → ℝ) :
    (F true true - F true false - F false true + F false false = 0 ↔
      ∃ f g : Bool → ℝ, ∀ a b, F a b = f a + g b) ∧
    (let G : Bool → Bool → ℝ := fun a b => ((a.toNat : ℝ) + b.toNat) ^ 2;
      G true true - G true false - G false true + G false false = 2) := by
  refine ⟨⟨fun h => ⟨fun a => F a false, fun b => F false b - F false false, ?_⟩, ?_⟩, ?_⟩
  · intro a b; cases a <;> cases b <;> simp <;> linarith
  · rintro ⟨f, g, hfg⟩
    rw [hfg, hfg, hfg, hfg]; ring
  · simp; norm_num

/-- Result 118.8.1. With `u = r/r_*` (`r_* = √(μ/g)`) and `τ = μ t`, the radial equation
`ṙ = r(μ - g r²)` becomes `du/dτ = u(1 - u²)`. -/
theorem result_118_8_1_normalize (μ g : ℝ) (hμ : 0 < μ) (hg : 0 < g) (r : ℝ → ℝ)
    (hr : ∀ t, HasDerivAt r (r t * (μ - g * r t ^ 2)) t) (τ : ℝ) :
    let rs := Real.sqrt (μ / g)
    let u : ℝ → ℝ := fun τ => r (τ / μ) / rs
    HasDerivAt u (u τ * (1 - u τ ^ 2)) τ := by
  intro rs u
  have hrs : 0 < rs := Real.sqrt_pos.2 (div_pos hμ hg)
  have hrs2 : rs ^ 2 = μ / g := Real.sq_sqrt (div_pos hμ hg).le
  have h1 : HasDerivAt (fun τ => τ / μ) (1 / μ) τ := by
    simpa using (hasDerivAt_id τ).div_const μ
  have h2 := ((hr (τ / μ)).comp τ h1).div_const rs
  refine h2.congr_deriv ?_
  simp only [u]
  have hsq : (r (τ / μ) / rs) ^ 2 = r (τ / μ) ^ 2 * g / μ := by
    rw [div_pow, hrs2]; field_simp
  rw [hsq]
  field_simp

/-- Result 118.8.1. Two points on the circle of radius `r_*` with phase difference `Δθ` are
`2 r_* |sin(Δθ/2)|` apart. -/
theorem result_118_8_1_separation (rs θ₁ θ₂ : ℝ) (hrs : 0 ≤ rs) :
    ‖(rs : ℂ) * Complex.exp (θ₁ * Complex.I) - (rs : ℂ) * Complex.exp (θ₂ * Complex.I)‖
      = 2 * rs * |Real.sin ((θ₁ - θ₂) / 2)| := by
  rw [← mul_sub, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg hrs]
  have key : ‖Complex.exp (θ₁ * Complex.I) - Complex.exp (θ₂ * Complex.I)‖
      = 2 * |Real.sin ((θ₁ - θ₂) / 2)| := by
    rw [Complex.exp_mul_I, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
      ← Complex.ofReal_cos, ← Complex.ofReal_sin]
    have e : (Real.cos θ₁ : ℂ) + Real.sin θ₁ * Complex.I - (Real.cos θ₂ + Real.sin θ₂ * Complex.I)
        = ((Real.cos θ₁ - Real.cos θ₂ : ℝ) : ℂ) + ((Real.sin θ₁ - Real.sin θ₂ : ℝ) : ℂ) * Complex.I := by
      push_cast; ring
    rw [e, Complex.norm_add_mul_I]
    rw [show (2 : ℝ) * |Real.sin ((θ₁ - θ₂) / 2)| = Real.sqrt ((2 * Real.sin ((θ₁ - θ₂) / 2)) ^ 2) by
      rw [Real.sqrt_sq_eq_abs, abs_mul, abs_two]]
    congr 1
    rw [Real.cos_sub_cos, Real.sin_sub_sin]
    have h1 := Real.sin_sq_add_cos_sq ((θ₁ + θ₂) / 2)
    nlinarith [h1]
  rw [key]; ring

/-- Result 119.7.1. For `k ≥ 1` distinct sampled inputs and any rule `f`, the rule
`g(x) = f(x) + c ∏ (x - x_j)` (`c ≠ 0`) agrees with `f` at every sample and differs from it at every
other input; but two distinct inputs determine an affine rule. -/
theorem result_119_7_1 {k : ℕ} (xs : Fin k → ℝ) (f : ℝ → ℝ) (c : ℝ) (hc : c ≠ 0) :
    let g : ℝ → ℝ := fun x => f x + c * ∏ j, (x - xs j)
    (∀ j, g (xs j) = f (xs j)) ∧ (∀ x, (∀ j, x ≠ xs j) → g x ≠ f x) := by
  intro g
  constructor
  · intro j
    simp only [g]
    rw [Finset.prod_eq_zero (Finset.mem_univ j) (sub_self _), mul_zero, add_zero]
  · intro x hx h
    simp only [g, add_eq_left, mul_eq_zero, hc, false_or] at h
    obtain ⟨j, _, hj⟩ := Finset.prod_eq_zero_iff.1 h
    exact hx j (sub_eq_zero.1 hj)

theorem result_119_7_1_affine (x₁ x₂ y₁ y₂ : ℝ) (hx : x₁ ≠ x₂) (p q p' q' : ℝ)
    (h1 : p * x₁ + q = y₁) (h2 : p * x₂ + q = y₂) (h1' : p' * x₁ + q' = y₁)
    (h2' : p' * x₂ + q' = y₂) : p = p' ∧ q = q' := by
  have hsub : x₁ - x₂ ≠ 0 := sub_ne_zero.2 hx
  have hp : p = p' := by
    have : (p - p') * (x₁ - x₂) = 0 := by linarith
    rcases mul_eq_zero.1 this with h | h
    · linarith
    · exact absurd h hsub
  exact ⟨hp, by rw [hp] at h1; linarith⟩

/-- Result 127.7.1. The transferred minimizer `v_*(t) = (6W/T³) t (T - t)` has integral `W`,
vanishing endpoints, cost `J[v_*] = ∫ (v_*')² = 12W²/T³`, and state
`z_*(t) = W (3(t/T)² - 2(t/T)³)` with `z_*(0) = 0`, `z_*(T) = W`, `z_*' = v_*`. -/
theorem result_127_7_1 (W T : ℝ) (hT : 0 < T) :
    let v : ℝ → ℝ := fun t => 6 * W / T ^ 3 * t * (T - t)
    let z : ℝ → ℝ := fun t => W * (3 * (t / T) ^ 2 - 2 * (t / T) ^ 3)
    (∫ t in (0)..T, v t) = W ∧ v 0 = 0 ∧ v T = 0 ∧
    (∫ t in (0)..T, (6 * W / T ^ 3 * (T - 2 * t)) ^ 2) = 12 * W ^ 2 / T ^ 3 ∧
    z 0 = 0 ∧ z T = W ∧ (∀ t, HasDerivAt z (v t) t) ∧
    (∀ t, HasDerivAt v (6 * W / T ^ 3 * (T - 2 * t)) t) := by
  intro v z
  have hT0 : T ≠ 0 := hT.ne'
  have hz : ∀ t, HasDerivAt z (v t) t := by
    intro t
    have h1 := (hasDerivAt_pow 2 t).const_mul (3 * W / T ^ 2)
    have h2 := (hasDerivAt_pow 3 t).const_mul (2 * W / T ^ 3)
    have h := h1.sub h2
    convert h using 1
    · funext x; simp only [z, Pi.sub_apply]; field_simp
    · simp only [v]; push_cast; field_simp; ring
  have hv : ∀ t, HasDerivAt v (6 * W / T ^ 3 * (T - 2 * t)) t := by
    intro t
    have h1 := (hasDerivAt_id' t).const_mul (6 * W / T ^ 3 * T)
    have h2 := (hasDerivAt_pow 2 t).const_mul (6 * W / T ^ 3)
    have h := h1.sub h2
    convert h using 1
    · funext x; simp only [v, Pi.sub_apply]; ring
    · push_cast; ring
  have hvc : Continuous v := by simp only [v]; fun_prop
  refine ⟨?_, by simp [v], by simp [v], ?_, by simp [z], ?_, hz, hv⟩
  · rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hz t) (hvc.intervalIntegrable _ _)]
    simp only [z]; field_simp; ring
  · have hF : ∀ t, HasDerivAt (fun t => -((6 * W / T ^ 3) ^ 2 * (T - 2 * t) ^ 3 / 6))
        ((6 * W / T ^ 3 * (T - 2 * t)) ^ 2) t := by
      intro t
      have h := (((hasDerivAt_id' t).const_mul 2).const_sub T).pow 3
      have h' := (h.const_mul ((6 * W / T ^ 3) ^ 2)).div_const 6 |>.neg
      convert h' using 1
      push_cast; ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hF t)
      ((by fun_prop : Continuous fun t : ℝ => (6 * W / T ^ 3 * (T - 2 * t)) ^ 2).intervalIntegrable _ _)]
    field_simp; ring
  · simp only [z]; field_simp; ring

end AMTO
