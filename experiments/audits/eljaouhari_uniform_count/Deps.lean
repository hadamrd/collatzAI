import PaperUniformCountMain
import MixingBridge
open Lean Elab Command Meta

partial def depClosure (env : Environment) (root : Name) : NameSet := Id.run do
  let mut seen : NameSet := {}
  let mut stack := [root]
  while !stack.isEmpty do
    let n := stack.head!
    stack := stack.tail!
    if seen.contains n then continue
    seen := seen.insert n
    match env.find? n with
    | some ci =>
      for c in ci.type.getUsedConstants do stack := c :: stack
      match ci.value? (allowOpaque := true) with
      | some v => for c in v.getUsedConstants do stack := c :: stack
      | none => pure ()
    | none => pure ()
  return seen

run_cmd do
  let env ← getEnv
  let s := depClosure env `SyracuseReport.full_paper_uniform_count_main
  logInfo m!"closure size {s.size}"
  for n in [`Erdos1135.Tao.taoProp114FineScaleMixing, `SyracuseReport.paper_thm_mixing,
            `SyracuseReport.full_paper_central_atoms, `SyracuseReport.full_capped_paper_cylinder_pointwise,
            `sorryAx, `Lean.ofReduceBool, `Lean.trustCompiler] do
    logInfo m!"{n}: {s.contains n}"
  let mut opaq : Nat := 0
  let mut axs : Array Name := #[]
  let mut nonMathlib : Nat := 0
  for n in s.toList do
    match env.find? n with
    | some (.opaqueInfo _) => opaq := opaq + 1
    | some (.axiomInfo _) => axs := axs.push n
    | _ => pure ()
    if (`SyracuseReport).isPrefixOf n || (`Erdos1135).isPrefixOf n then nonMathlib := nonMathlib + 1
  logInfo m!"opaque {opaq}, axioms {axs}, project decls {nonMathlib}"
run_cmd do
  let env ← getEnv
  let s := depClosure env `SyracuseReport.full_paper_uniform_count_main
  let mut l : Array Name := #[]
  for n in s.toList do
    if let some (.opaqueInfo _) := env.find? n then l := l.push n
  logInfo m!"{l}"
