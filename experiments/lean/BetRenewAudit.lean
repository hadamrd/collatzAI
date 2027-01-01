import BetRenew

/-!
# Statement audit for `BetRenew.renewal_tendsto` (wrong variants must fail)

* `hs` cannot be weakened to `1 ≤ ∑ w`: the constant sequence 1 with one block of weight 1 and length 1
  satisfies every other hypothesis and does not tend to infinity.
* `hpos` cannot be dropped: the zero sequence satisfies the recurrence for any weights.
-/

open Finset Filter Topology

namespace BetRenewAudit

theorem const_not_tendsto : ¬ Tendsto (fun _ : ℕ => (1 : ℝ)) atTop atTop := by
  intro h
  obtain ⟨n, hn⟩ := (tendsto_atTop.mp h 2).exists
  norm_num at hn

/-- With `∑ w = 1` all remaining hypotheses hold for `q ≡ 1`, yet `q` is bounded. -/
theorem weak_sum_variant_fails :
    (∀ b ∈ ({0} : Finset ℕ), (0 : ℝ) ≤ (fun _ => (1 : ℝ)) b) ∧
    (∀ b ∈ ({0} : Finset ℕ), 1 ≤ (fun _ => 1) b ∧ (fun _ => 1) b ≤ 1) ∧
    (1 ≤ ∑ b ∈ ({0} : Finset ℕ), (fun _ => (1 : ℝ)) b) ∧
    (∀ n : ℕ, 0 < (fun _ : ℕ => (1 : ℝ)) n) ∧
    (∀ n, 1 ≤ n → ∑ b ∈ ({0} : Finset ℕ), (fun _ => (1 : ℝ)) b * (fun _ : ℕ => (1 : ℝ)) (n - 1) ≤ 1) ∧
    ¬ Tendsto (fun _ : ℕ => (1 : ℝ)) atTop atTop := by
  refine ⟨?_, ?_, ?_, ?_, ?_, const_not_tendsto⟩ <;> intros <;> simp_all

/-- Dropping positivity: `q ≡ 0` satisfies the recurrence with `∑ w = 2`. -/
theorem no_pos_variant_fails :
    (∀ n, 1 ≤ n → ∑ b ∈ ({0} : Finset ℕ), (fun _ => (2 : ℝ)) b * (fun _ : ℕ => (0 : ℝ)) (n - 1) ≤ 0) ∧
    ¬ Tendsto (fun _ : ℕ => (0 : ℝ)) atTop atTop := by
  refine ⟨fun n _ => by simp, fun h => ?_⟩
  obtain ⟨n, hn⟩ := (tendsto_atTop.mp h 1).exists
  norm_num at hn

/-- Non-vacuity of the positive statement: an instance where every hypothesis holds. -/
theorem instance_holds : Tendsto (fun n : ℕ => (2 : ℝ) ^ n) atTop atTop :=
  BetRenew.renewal_tendsto ({0} : Finset ℕ) (fun _ => 2) (fun _ => 1) 1
    (fun _ _ => by norm_num) (fun _ _ => by norm_num) (by norm_num) _ (fun n => by positivity)
    (fun n hn => by
      simp only [sum_singleton]
      obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
      simp [pow_succ]; linarith [pow_pos (by norm_num : (0:ℝ) < 2) k])

end BetRenewAudit
