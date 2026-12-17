import Main
/-! Dependency graph of `riemannHypothesis`, restricted to the project's own declarations
(modules `New.*`, `Lib.*`, `Main`, `Statements`).  Auxiliary/internal constants are traversed
and attributed to their user-facing parent.  Output: lines
  D <decl> <module>                 (reachable project declaration)
  E <decl> <dep>                    (direct dependency between project declarations)
Run (after `lake build`) from the project folder:  lake env lean <path>/DepGraph.lean > deps.txt -/
open Lean

def projMod? (env : Environment) (n : Name) : Option Name := do
  let idx ← env.getModuleIdxFor? n
  let m := env.header.moduleNames[idx.toNat]!
  if m.getRoot == `New || m.getRoot == `Lib || m == `Main || m == `Statements then some m else none

/-- Strip internal suffixes such as `_proof_3`, `match_1`, `_aux`, `eq_1`. -/
partial def userName (n : Name) : Name :=
  match n with
  | .str p s => if s.startsWith "_" || s.startsWith "match_" || s.startsWith "proof_" ||
                  s.startsWith "eq_" || n.isInternal then userName p else n
  | .num p _ => userName p
  | .anonymous => n

#eval show CoreM Unit from do
  let env ← getEnv
  let mut seen : NameSet := {}
  let mut stack : Array Name := #[`riemannHypothesis]
  let mut edges : Std.HashSet (Name × Name) := {}
  let mut decls : Std.HashMap Name Name := {}
  while !stack.isEmpty do
    let n := stack.back!
    stack := stack.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | continue
    let some m := projMod? env n | continue
    let u := userName n
    decls := decls.insert u m
    for d in ci.getUsedConstantsAsSet do
      if (projMod? env d).isSome then
        let ud := userName d
        if ud != u then edges := edges.insert (u, ud)
        unless seen.contains d do stack := stack.push d
  for (d, m) in decls.toList do
    IO.println s!"D {d} {m}"
  for (a, b) in edges.toList do
    IO.println s!"E {a} {b}"

#print axioms riemannHypothesis
#check (riemannHypothesis : RiemannHypothesis)
#print RiemannHypothesis
