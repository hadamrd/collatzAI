import BetArInf
import BetDigitAE

/-!
# Haar-a.e. packaging of Theorem A_r at θ = 251/500 (cosets g ≡ 5, 14, 23 mod 27)

A 3-adic g ≡ g₀ (mod 27) is written g = g₀ + 27·Σ_i ω_i 3^i with free digits ω : ℕ → Fin 3; Haar measure on the
coset is the uniform digit measure `BetDigitAE.μ3`. Its residue mod 3^{N+3} is `Gr g₀ N ω`, and
`QgInf (Gr g₀ N ω) (Pgeo θ) (N+3)` is Q_{N+3}(g).

* `haar_ae_502` : for μ3-almost every digit sequence (Haar-a.e. g in the coset), N ↦ Q_{N+3}(g) is bounded above.
  Since Q_n(g) is monotone in n (`BetAE.QgInf_mono`), this means sup_n Q_n(g) < ∞.

Inputs: `BetArInf.ae_502` (the finite Markov bound, from Theorem A_r's certificate), `BetAE.QgInf_mono`,
`BetAE.QgInf_mod`, and the generic `BetDigitAE.ae_bddAbove_of_markov`.
Not formalized: the identification of ℤ₃ with its digit space, and sup Q_n < ∞ ⇒ L² density.
-/

open Finset MeasureTheory

namespace BetHaar502

open BetDigitAE BetKinf BetA10

/-- The value Σ_{i<N} v_i 3^i of a digit prefix. -/
def val {N : ℕ} (v : Fin N → Fin 3) : ℕ := (finFunctionFinEquiv v : ℕ)

theorem val_lt {N : ℕ} (v : Fin N → Fin 3) : val v < 3 ^ N := (finFunctionFinEquiv v).2

theorem val_inj {N : ℕ} : Function.Injective (val (N := N)) := by
  intro v w h
  exact finFunctionFinEquiv.injective (Fin.ext h)

theorem val_succ (N : ℕ) (ω : ℕ → Fin 3) : val (pre (N + 1) ω) = val (pre N ω) + (ω N : ℕ) * 3 ^ N := by
  simp only [val, finFunctionFinEquiv_apply, Fin.sum_univ_castSucc]
  simp [pre]

/-- Residue of g mod 3^{N+3} on the coset g₀ mod 27. -/
def Gr (g₀ N : ℕ) (v : Fin N → Fin 3) : ℕ := g₀ + 27 * val v

theorem Gr_mem {g₀ : ℕ} (hg₀ : g₀ < 27) (N : ℕ) (v : Fin N → Fin 3) : Gr g₀ N v ∈ BetArInf.C (N + 3) g₀ := by
  simp only [BetArInf.C, Finset.mem_filter, Finset.mem_range, Gr]
  have h := val_lt v
  constructor
  · rw [pow_add]; norm_num; omega
  · omega

theorem Gr_mod3 {g₀ : ℕ} (hg₀ : g₀ % 3 = 2) (N : ℕ) (v : Fin N → Fin 3) : Gr g₀ N v % 3 = 2 := by
  simp only [Gr]; omega

theorem Gr_succ_mod {g₀ : ℕ} (hg₀ : g₀ < 27) (N : ℕ) (ω : ℕ → Fin 3) :
    Gr g₀ (N + 1) (pre (N + 1) ω) % 3 ^ (N + 3) = Gr g₀ N (pre N ω) := by
  have h := val_lt (pre N ω)
  have hlt : Gr g₀ N (pre N ω) < 3 ^ (N + 3) := by
    simp only [Gr]; rw [pow_add]; norm_num; omega
  simp only [Gr, val_succ]
  have : g₀ + 27 * (val (pre N ω) + (ω N : ℕ) * 3 ^ N) = (g₀ + 27 * val (pre N ω)) + 3 ^ (N + 3) * (ω N : ℕ) := by
    rw [pow_add]; ring
  rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by simpa [Gr] using hlt)]

theorem coprime_of_mod {g : ℕ} (h : g % 3 = 2) : Nat.Coprime 3 g := by
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]; omega

/-- The sequence F N ω = Q_{N+3}(g_ω). -/
noncomputable def F (g₀ : ℕ) (N : ℕ) (ω : ℕ → Fin 3) : ℝ := QgInf (Gr g₀ N (pre N ω)) (Pgeo (251 / 500)) (N + 3)

theorem haar_ae_502 (g₀ : ℕ) (hg : g₀ = 5 ∨ g₀ = 14 ∨ g₀ = 23) :
    ∀ᵐ ω ∂μ3, BddAbove (Set.range (fun N => QgInf (Gr g₀ N (pre N ω)) (Pgeo (251 / 500)) (N + 3))) := by
  have hg27 : g₀ < 27 := by rcases hg with rfl | rfl | rfl <;> norm_num
  have hg3 : g₀ % 3 = 2 := by rcases hg with rfl | rfl | rfl <;> norm_num
  have hδ : 0 < BetArCert.δ := BetArCert.δ_pos
  refine ae_bddAbove_of_markov (F g₀) (fun N => N) ?_ ?_ (3 ^ 6 / BetArCert.δ) (by positivity) ?_
  · intro N ω; simp only [F, pre_ext]
  · intro N ω
    simp only [F]
    calc QgInf (Gr g₀ N (pre N ω)) (Pgeo (251 / 500)) (N + 3)
        = QgInf (Gr g₀ (N + 1) (pre (N + 1) ω) % 3 ^ (N + 3)) (Pgeo (251 / 500)) (N + 3) := by
          rw [Gr_succ_mod hg27]
      _ = QgInf (Gr g₀ (N + 1) (pre (N + 1) ω)) (Pgeo (251 / 500)) (N + 3) := BetAE.QgInf_mod _ _ _
      _ ≤ QgInf (Gr g₀ (N + 1) (pre (N + 1) ω)) (Pgeo (251 / 500)) (N + 1 + 3) :=
          BetAE.QgInf_mono (coprime_of_mod (Gr_mod3 hg3 _ _)) (by norm_num) (by norm_num) (by omega)
  · intro N T hT
    classical
    have hsub : ((Finset.univ : Finset (Fin N → Fin 3)).filter (fun v => T < F g₀ N (ext v))).card ≤
        ((BetArInf.C (N + 3) g₀).filter
          (fun g => ∃ n ∈ Finset.Icc 3 (N + 3), T < QgInf g (Pgeo (251 / 500)) n)).card := by
      apply Finset.card_le_card_of_injOn (Gr g₀ N)
      · intro v hv
        simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq, F, pre_ext] at hv
        simp only [Finset.coe_filter, Set.mem_ofPred_eq]
        exact ⟨Gr_mem hg27 N v, N + 3, Finset.mem_Icc.mpr ⟨by omega, le_rfl⟩, hv⟩
      · intro v _ w _ h
        exact val_inj (by simp only [Gr] at h; omega)
    have hae := BetArInf.ae_502 g₀ hg (N + 3) (by omega) T hT
    simp only [Nat.add_sub_cancel] at hae
    calc (((Finset.univ : Finset (Fin N → Fin 3)).filter (fun v => T < F g₀ N (ext v))).card : ℝ)
        ≤ (((BetArInf.C (N + 3) g₀).filter
          (fun g => ∃ n ∈ Finset.Icc 3 (N + 3), T < QgInf g (Pgeo (251 / 500)) n)).card : ℝ) := by
          exact_mod_cast hsub
      _ ≤ 3 ^ 6 / BetArCert.δ * 3 ^ N / T := by convert hae using 2
      _ = 3 ^ 6 / BetArCert.δ * 3 ^ N / T := rfl

end BetHaar502
