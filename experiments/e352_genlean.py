"""e352_genlean: writes lean/BetArCertK.lean from the e352 tables.
Usage: python e352_cert_tables.py 20 15 --lean DIR; python e352_genlean.py DIR/tables.json lean/BetArCertK.lean
"""
import json, sys
d = json.load(open(sys.argv[1]))
A = d['A']; pt = d['pt']
H = ['2', '11', '20']
L = []
L.append("""/-!
# Coarse Theorem A_4 certificate, kernel part (R6): computable tables and `decide +kernel` checks

Everything here is over ℕ and checked by the kernel (`decide +kernel`; no `native_decide`, standard axioms).
Letters `0..20`, integer weights `pt a = ⌈P_a · 10^15⌉` for `P_a = (1−θ)θ^{a−1}`, `θ = 251/500` (`pt 0 = 0`).
For `h₀ ∈ {2, 11, 20}` (the cosets h ≡ h₀ mod 27, i.e. g ≡ h₀⁻¹ mod 27, together g ≡ 5 mod 9):
* `sigN h₀ a x y z` = `(Y₄ mod 81, Y'₃ mod 27)` of the 4-block `(a,x,y,z)`; `stN h₀ x y z` = state of the 3-block;
* `K1` : `sigN = phiN ∘ stN` on `[0,20]^4` (21 chunks by first letter);  `K2` : `candN b ∘ phiN b = id` on states `< 243`;
* `K3` (27 chunks of 9 states, to bound kernel memory) : the literal table `Ltab h₀` is the bucket mass `L(s) = Σ_{st(x,y,z) = s} pt x pt y pt z`;
* `K4` : `TOTN h₀ ≤ Tbd`, the final pair sum.
-/

namespace BetArCertK

/-- `Σ_{i < n} f i`, kernel-friendly. -/
def lsum (n : Nat) (f : Nat → Nat) : Nat := (List.range n).foldl (fun acc i => acc + f i) 0
""")
L.append(f"def ptL : List Nat := {pt}")
L.append("def pt (a : Nat) : Nat := ptL.getD a 0")
L.append("""
def sigN (h₀ a x y z : Nat) : Nat × Nat :=
  ((h₀ ^ a + 3 * h₀ ^ (a + x) + 9 * h₀ ^ (a + x + y) + 27 * h₀ ^ (a + x + y + z)) % 81,
   (a * h₀ ^ (a - 1) + 3 * (a + x) * h₀ ^ (a + x - 1) + 9 * (a + x + y) * h₀ ^ (a + x + y - 1)) % 27)

def stN (h₀ x y z : Nat) : Nat :=
  (h₀ ^ x + 3 * h₀ ^ (x + y) + 9 * h₀ ^ (x + y + z)) % 27 + 27 * ((x * h₀ ^ (x - 1) + 3 * (x + y) * h₀ ^ (x + y - 1)) % 9)

def phiN (h₀ a s : Nat) : Nat × Nat :=
  (h₀ ^ a % 81 * (1 + 3 * (s % 27)) % 81,
   (a * (h₀ ^ (a - 1) % 27) * (1 + 3 * (s % 27)) + 3 * (h₀ ^ a % 27) * (s / 27)) % 27)

def candN (h₀ b : Nat) (p : Nat × Nat) : Nat :=
  let Y := (p.1 * (h₀ ^ (54 - b % 54) % 81) % 81 + 80) % 81 / 3 % 27
  let r := (p.2 + 729 - b * (h₀ ^ (b - 1) % 27) * (1 + 3 * Y) % 27) % 27
  Y + 27 * (r / 3 * (h₀ ^ (6 - b % 6) % 9) % 9)

def LcompN (h₀ s : Nat) : Nat :=
  lsum 21 (fun x => lsum 21 (fun y => lsum 21 (fun z => if stN h₀ x y z = s then pt x * pt y * pt z else 0)))
""")
for h in H:
    L.append(f"def Ltab{h} : List Nat := {d['tables'][h]}")
L.append("""
def Ltab (h₀ : Nat) : List Nat := if h₀ = 2 then Ltab2 else if h₀ = 11 then Ltab11 else Ltab20

def TOTN (h₀ : Nat) : Nat :=
  lsum 21 (fun a => lsum 21 (fun b => if a = b then 0 else lsum 243 (fun s =>
    let c := candN h₀ b (phiN h₀ a s)
    if phiN h₀ b c = phiN h₀ a s then pt a * pt b * (Ltab h₀).getD s 0 * (Ltab h₀).getD c 0 else 0)))

/-- K1, chunk `a` (first letter). -/
def K1c (h₀ a : Nat) : Bool := (List.range 21).all fun x => (List.range 21).all fun y =>
  (List.range 21).all fun z => sigN h₀ a x y z == phiN h₀ a (stN h₀ x y z)

def K2b (h₀ : Nat) : Bool := (List.range 21).all fun b => (List.range 243).all fun s => candN h₀ b (phiN h₀ b s) == s

/-- K3, chunk `j` (states `9j … 9j+8`). -/
def K3c (h₀ j : Nat) : Bool := (List.range 9).all fun i => (Ltab h₀).getD (9 * j + i) 0 == LcompN h₀ (9 * j + i)
""")
mx = max(d['TOT'][h] for h in H)
L.append(f"/-- Common upper bound for the three pair sums. -/\ndef Tbd : Nat := {mx}")
for h in H:
    for a in range(21):
        L.append(f"theorem K1_{h}_{a} : K1c {h} {a} = true := by decide +kernel")
    L.append(f"theorem K2_{h} : K2b {h} = true := by decide +kernel")
    for j in range(27):
        L.append(f"theorem K3_{h}_{j} : K3c {h} {j} = true := by decide +kernel")
    L.append(f"theorem K4_{h} : TOTN {h} ≤ Tbd := by decide +kernel")
L.append("\nend BetArCertK\n")
open(sys.argv[2], "w").write("\n".join(L))
