/-
A Mathematical Theory of Opposites, Lean companion. Chapters 82 to 93: the ideal string,
symmetric modes, the displacement-resonance peak, the mean-field correlation length, and the
stability of a recirculating delay loop.
-/
import Mathlib

namespace AMTO

open Real

/-- Result 82.7.1. With `L = 1` m, `T = 100` N, `λ = 0.01` kg/m and amplitude `A = 1` mm:
`ωₙ = n ω₁` (an integer harmonic series), the largest slope is `πA/L`, and the energy
`λ L A² ω₁²/4` equals `2.5 × 10⁻⁵ π²` J. -/
theorem result_82_7_1 :
    (∀ n : ℕ, (n : ℝ) * π * 100 / 1 = n * (100 * π)) ∧
    π * 0.001 / 1 = 0.001 * π ∧
    0.01 * 1 * (0.001 : ℝ) ^ 2 * (100 * π) ^ 2 / 4 = 2.5e-5 * π ^ 2 := by
  refine ⟨fun n => by ring, by ring, by ring⟩

/-- Result 82.10.2. A linear symmetry `S` that commutes with the governing operator `A` maps each
eigenspace of `A` into itself (and may mix shapes within a degenerate eigenspace). -/
theorem result_82_10_2 {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    (A S : V →ₗ[K] V) (hcomm : A ∘ₗ S = S ∘ₗ A) (ev : K) (v : V) (hv : A v = ev • v) :
    A (S v) = ev • S v := by
  have := LinearMap.congr_fun hcomm v
  simp only [LinearMap.comp_apply] at this
  rw [this, hv, map_smul]

/-- Result 83.4.1. For the driven oscillator the squared denominator
`g(Ω) = (k - mΩ²)² + c²Ω²` has derivative `2Ω(2m²Ω² + c² - 2mk)`; when `c² < 2mk` it is smallest
(the amplitude largest) at `Ω_A² = k/m - c²/(2m²)`, and otherwise it increases on `Ω > 0`, so the
amplitude is largest at zero frequency. -/
theorem result_83_4_1 (m k c Ω : ℝ) (hm : 0 < m) :
    HasDerivAt (fun Ω => (k - m * Ω ^ 2) ^ 2 + c ^ 2 * Ω ^ 2)
      (2 * Ω * (2 * m ^ 2 * Ω ^ 2 + c ^ 2 - 2 * m * k)) Ω ∧
    (c ^ 2 < 2 * m * k → ∀ u : ℝ, 0 ≤ u →
      (k - m * (k / m - c ^ 2 / (2 * m ^ 2))) ^ 2 + c ^ 2 * (k / m - c ^ 2 / (2 * m ^ 2))
        ≤ (k - m * u) ^ 2 + c ^ 2 * u) ∧
    (2 * m * k ≤ c ^ 2 → ∀ u : ℝ, 0 < u → k ^ 2 < (k - m * u) ^ 2 + c ^ 2 * u) := by
  refine ⟨?_, ?_, ?_⟩
  · have h1 := ((hasDerivAt_pow 2 Ω).const_mul m).const_sub k
    have h2 := h1.pow 2
    have h3 := (hasDerivAt_pow 2 Ω).const_mul (c ^ 2)
    convert h2.add h3 using 1
    push_cast; ring
  · intro _ u _
    have e : ∀ w : ℝ, (k - m * w) ^ 2 + c ^ 2 * w
        = m ^ 2 * (w - (k / m - c ^ 2 / (2 * m ^ 2))) ^ 2
          + ((k - m * (k / m - c ^ 2 / (2 * m ^ 2))) ^ 2 + c ^ 2 * (k / m - c ^ 2 / (2 * m ^ 2))) := by
      intro w; field_simp; ring
    rw [e u]
    nlinarith [sq_nonneg (m * (u - (k / m - c ^ 2 / (2 * m ^ 2))))]
  · intro h u hu
    have e : (k - m * u) ^ 2 + c ^ 2 * u - k ^ 2 = u * (m ^ 2 * u) + u * (c ^ 2 - 2 * m * k) := by ring
    have h1 : 0 < u * (m ^ 2 * u) := by positivity
    have h2 : 0 ≤ u * (c ^ 2 - 2 * m * k) := mul_nonneg hu.le (by linarith)
    linarith

/-- Result 84.6.1. For `f(φ) = -(a₀ε/2)φ² + (u₀/4)φ⁴`, the curvature at the ordered minimum
`m² = a₀ε/u₀` is `2a₀ε` (twice the magnitude of the curvature `-a₀ε` at `φ = 0`), and the
correlation length `ξ₋ = √(c₀/(2a₀ε)) = ξ₀ ε^{-1/2}` has exponent `ν = 1/2`. -/
theorem result_84_6_1 (a₀ u₀ c₀ ε : ℝ) (ha : 0 < a₀) (hu : 0 < u₀) (hc : 0 < c₀) (hε : 0 < ε) :
    let f'' : ℝ → ℝ := fun φ => -(a₀ * ε) + 3 * u₀ * φ ^ 2
    f'' (Real.sqrt (a₀ * ε / u₀)) = 2 * a₀ * ε ∧ f'' 0 = -(a₀ * ε) ∧
    Real.sqrt (c₀ / (2 * a₀ * ε)) = Real.sqrt (c₀ / (2 * a₀)) * ε ^ (-(1 : ℝ) / 2) := by
  intro f''
  refine ⟨?_, by simp [f''], ?_⟩
  · simp only [f'']
    rw [Real.sq_sqrt (by positivity)]
    field_simp; ring
  · rw [show c₀ / (2 * a₀ * ε) = c₀ / (2 * a₀) * ε⁻¹ by field_simp, Real.sqrt_mul (by positivity),
      Real.sqrt_inv, Real.sqrt_eq_rpow, Real.sqrt_eq_rpow, ← Real.rpow_neg hε.le]
    congr 1; ring_nf

/-- The recirculating delay loop `y[n] = v[n] + g y[n-N]`, with zero earlier output. -/
def loop (g : ℝ) (N : ℕ) (v : ℕ → ℝ) : ℕ → ℝ
  | n => v n + if h : N ≤ n ∧ 0 < N then g * loop g N v (n - N) else 0
  decreasing_by omega

lemma loop_eq (g : ℝ) (N : ℕ) (v : ℕ → ℝ) (n : ℕ) :
    loop g N v n = v n + if N ≤ n ∧ 0 < N then g * loop g N v (n - N) else 0 := by
  rw [loop]; simp only [dite_eq_ite]

/-- Result 93.9.2, sufficiency. If `|g| < 1`, every input bounded by `B` gives an output bounded
by `B/(1 - |g|)`. -/
theorem result_93_9_2_bounded (g : ℝ) (hg : |g| < 1) (N : ℕ) (v : ℕ → ℝ) (B : ℝ)
    (hv : ∀ n, |v n| ≤ B) : ∀ n, |loop g N v n| ≤ B / (1 - |g|) := by
  have h1 : 0 < 1 - |g| := by linarith
  have hB : 0 ≤ B := (abs_nonneg _).trans (hv 0)
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rw [loop_eq]
    split_ifs with h
    · have := ih (n - N) (by omega)
      calc |v n + g * loop g N v (n - N)| ≤ |v n| + |g| * |loop g N v (n - N)| := by
            rw [← abs_mul]; exact abs_add_le _ _
        _ ≤ B + |g| * (B / (1 - |g|)) := by gcongr; exact hv n
        _ = B / (1 - |g|) := by field_simp; ring
    · rw [add_zero]
      calc |v n| ≤ B := hv n
        _ ≤ B / (1 - |g|) := by
            rw [le_div_iff₀ h1]; nlinarith [abs_nonneg g]

/-- Result 93.9.2, necessity. If `|g| ≥ 1` (and `N ≥ 1`), the bounded input
`v[jN] = s^j` (`s = ±1` the sign of `g`, zero elsewhere) gives `|y[jN]| ≥ j + 1`: the output is
unbounded. -/
theorem result_93_9_2_unbounded (g : ℝ) (hg : 1 ≤ |g|) (N : ℕ) (hN : 0 < N) :
    let s : ℝ := if 0 ≤ g then 1 else -1
    let v : ℕ → ℝ := fun n => if N ∣ n then s ^ (n / N) else 0
    (∀ n, |v n| ≤ 1) ∧ ∀ j : ℕ, (j : ℝ) + 1 ≤ |loop g N v (j * N)| := by
  intro s v
  have hs : |s| = 1 := by simp only [s]; split_ifs <;> simp
  have hgs : g = s * |g| := by
    simp only [s]; split_ifs with h
    · rw [abs_of_nonneg h, one_mul]
    · rw [abs_of_neg (not_le.1 h)]; ring
  have hss : s * s = 1 := by simp only [s]; split_ifs <;> norm_num
  refine ⟨fun n => ?_, ?_⟩
  · simp only [v]; split_ifs
    · rw [abs_pow, hs, one_pow]
    · simp
  -- y[jN] = s^j S_j with S_j = 1 + |g| S_{j-1} ≥ j + 1
  have key : ∀ j : ℕ, ∃ S : ℝ, (j : ℝ) + 1 ≤ S ∧ loop g N v (j * N) = s ^ j * S := by
    intro j
    induction j with
    | zero =>
      refine ⟨1, by norm_num, ?_⟩
      rw [zero_mul, loop_eq, if_neg (by omega)]
      simp [v]
    | succ j ih =>
      obtain ⟨S, hS, hy⟩ := ih
      refine ⟨1 + |g| * S, ?_, ?_⟩
      · have hS0 : 0 ≤ S := by have := (Nat.cast_nonneg j : (0:ℝ) ≤ j); linarith
        push_cast; nlinarith [mul_le_mul_of_nonneg_right hg hS0]
      · rw [loop_eq, if_pos ⟨by nlinarith, hN⟩, show (j + 1) * N - N = j * N by
          rw [add_mul, one_mul, Nat.add_sub_cancel], hy]
        simp only [v, if_pos (Dvd.intro_left (j + 1) rfl), Nat.mul_div_cancel _ hN]
        conv_lhs => rw [hgs]
        ring
  intro j
  obtain ⟨S, hS, hy⟩ := key j
  rw [hy, abs_mul, abs_pow, hs, one_pow, one_mul]
  exact hS.trans (le_abs_self S)

/-- Result 93.9.2, the poles. Every `z` with `z^N = g` (`N ≥ 1`) has `|z| = |g|^{1/N}`. -/
theorem result_93_9_2_poles (g z : ℂ) (N : ℕ) (hN : 0 < N) (hz : z ^ N = g) :
    ‖z‖ = ‖g‖ ^ ((1 : ℝ) / N) := by
  rw [← hz, norm_pow, ← Real.rpow_natCast, ← Real.rpow_mul (norm_nonneg _)]
  have : (N : ℝ) * (1 / N) = 1 := by field_simp
  rw [this, Real.rpow_one]

end AMTO
