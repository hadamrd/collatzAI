"""Static spine of the compact GRH proof: key declarations with file:line, file sizes, and the
module import graph restricted to src/New (read-only; regex over source, not the kernel graph).
usage: python -I spine.py <grh-compact/src> <out.md>"""
import os, re, sys, collections
src, out = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding='utf-8')

KEY = [  # (step, declaration) -- the spine named in New/Main.lean's comment, plus each step's core
 ('final', 'riemannHypothesis'), ('final', 'New.zeta_zeros_on_line'), ('final', 'New.zeros_on_line'), ('final', 'New.grh'),
 ('1', 'entireL_ne_zero_of_primeError_le'), ('1', 'IsPolar.exists_window_sub_mul_le'), ('1', 'IsPolar.eventually_moment_le'),
 ('1', 'primeError'), ('1', 'lambdaClass'), ('1', 'primeError_eq_sum'), ('1', 'isPolar_primeError'),
 ('1,8', 'eventually_primeError_le_rpow'), ('2', 'star_inequality'),
 ('2', 'Data.integral_forms_long'), ('2', 'Data.exists_family_covolumeSq_le'), ('2', 'Data.heightLe_volume_rows'),
 ('2', 'Data.heightLe_volume_ratio_sq'), ('2', 'HeightLe'), ('2', 'HeightLe.nonneg'), ('2', 'log_product_formula'),
 ('3', 'Data.localAsk'), ('3', 'Data.gain'), ('3', 'Data.forcedPart'), ('3', 'Data.primeSum'), ('3', 'Data.short_forms'),
 ('3', 'exists_rat_log_eq_and_padic_norm_eq'), ('3', 'exists_null_coupling_frames'), ('3', 'stepanov_count'),
 ('4', 'Data.heightPerRow_le'), ('4', 'Data.mainAsk'), ('4', 'Data.jetSize'), ('4', 'Data.mainHeight'), ('4', 're_logDerivMean_one'),
 ('5', 'exists_isFitFamily'), ('5', 'volume_iota_eq_prod_liftVolume'), ('5', 'heightLe_liftVolume_ratio'),
 ('6', 'Data.enough_forms'), ('6', 'exists_few_translates'), ('6', 'ramifiedColumns_fill_rows'),
 ('7', 'Data'), ('7', 'towerDeg'), ('8', 'Data.remainder_eq'), ('8', 'exists_data'), ('8', 'Data.abs_mainHeight_add_remainder_le'),
]

files = {}
for root, _, fs in os.walk(src):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(root, f)
            files[os.path.relpath(p, src).replace(os.sep, '/')] = open(p, encoding='utf8').read().splitlines()

decl_re = r'^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|protected\s+|private\s+)*(?:lemma|theorem|def|abbrev|structure|class|instance)\s+{}(?=[\s:({{\[]|$)'
rows = []
for step, name in KEY:
    hits = []
    cands = {name, name.split('.', 1)[-1] if name.startswith(('Data.', 'New.')) else name}
    for fp, lines in files.items():
        for i, l in enumerate(lines):
            for c in cands:
                if re.match(decl_re.format(re.escape(c)), l):
                    hits.append((fp, i + 1))
    rows.append((step, name, hits[:2]))

# module import graph inside New
mods = {fp[:-5].replace('/', '.'): [m for l in lines for m in re.findall(r'^import\s+(\S+)', l)] for fp, lines in files.items()}
newmods = {m: [i for i in imps if i.startswith('New.')] for m, imps in mods.items() if m.startswith('New.')}
cone = {}
def closure(m):
    if m in cone: return cone[m]
    s = set()
    for i in newmods.get(m, []):
        s.add(i); s |= closure(i)
    cone[m] = s; return s
for m in newmods: closure(m)
reach_main = closure('New.Main') | {'New.Main'}
reach_all = set()
for m in mods.get('New.Main', []):
    pass
# Lib modules transitively imported by Main
allimps = {m: imps for m, imps in mods.items()}
seen, stack = set(), ['Main']
while stack:
    m = stack.pop()
    if m in seen or m not in allimps: continue
    seen.add(m); stack += allimps[m]
loc = lambda m: sum(1 for l in files.get(m.replace('.', '/') + '.lean', []) if l.strip() and not l.strip().startswith('--'))

with open(out, 'w', encoding='utf-8') as fo:
    fo.write('| step | declaration | file:line | file lines |\n|---|---|---|---|\n')
    for step, name, hits in rows:
        if hits:
            fp, ln = hits[0]
            fo.write(f'| {step} | `{name}` | `{fp}:{ln}` | {len(files[fp])} |\n')
        else:
            fo.write(f'| {step} | `{name}` | (in Lib or not found by regex) | |\n')
    fo.write(f'\nProject modules transitively imported by `Main`: {len(seen)} of {len(mods)} '
             f'(New: {sum(1 for m in seen if m.startswith("New."))}, Lib: {sum(1 for m in seen if m.startswith("Lib."))}).\n')
    fo.write('\nNew-module import cones (number of New modules each depends on), largest 15:\n\n')
    for m in sorted(newmods, key=lambda m: -len(cone[m]))[:15]:
        fo.write(f'- `{m}`: {len(cone[m])} New modules below it, {len(files[m.replace(".", "/") + ".lean"])} lines\n')
    # mermaid graph of the endgame + top folders
    fo.write('\n```mermaid\ngraph TD\n')
    top = ['New.Main', 'New.Data.DataExist', 'New.Endgame.LongForms', 'New.Endgame.ShortAndEnough',
           'New.Endgame.OneSidedCriterion', 'New.Endgame.PrimeError', 'New.Exchange.CrudeRows', 'New.Selmer.FitTwistsExist',
           'New.Rows.LiftVolumeHeight', 'New.Columns.LocalStatement', 'New.Rows.RowVolume', 'New.Seesaw.SeesawTheorem',
           'New.Heights.Heights', 'New.Heights.OneDeterminant']
    for a in top:
        for b in newmods.get(a, []):
            if b in top:
                fo.write(f'  {a.replace(".", "_")}["{a}"] --> {b.replace(".", "_")}["{b}"]\n')
        for b in mods.get(a, []):
            if b.startswith('Lib.') and a.startswith('New.Endgame'):
                fo.write(f'  {a.replace(".", "_")} --> {b.replace(".", "_")}["{b}"]\n')
    fo.write('```\n')
print(open(out, encoding='utf-8').read())
