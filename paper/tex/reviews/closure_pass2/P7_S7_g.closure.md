# Closure report (Pass 2): P7_S7_g (unit P7.S7.R13, Local Theorem I)

File: `paper/tex/sections/P7_S7_g.tex`. Build `--name P7_S7_g_close`: OK, 41 pages (was 31 at end of Pass 1; `+10` pages), 0 undefined control sequences, 0 multiply defined labels, 80 undefined references (77 in `label_index.tsv` and 3 from `P7_S7_e.tex` Pass 2: `res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33`), 41 overfull boxes > 10pt (max 93pt, pre-existing). All 293 unique Lean names verified in `analysis/index/decls.sqlite`. Ledger remarks: 1 before (3 top-level items), 1 after (3 narrowed items covering only open internal sub-cones).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S7.R13.Ledger` | `(L1)` proof of `L9` (harmonic decomposition of two-letter model / lattice functor comparison; `~2,500` lines) | `(4)` real argument chain + `(5)` narrowed internal sub-cones | Added `res:P7.S7.R13.L25`, `res:P7.S7.R13.L26`, and `res:P7.S7.R13.L27` before `L9`, and proved `L9` from `L27`. Narrowed `(L1)` strictly to the internal sub-cones `Formalism.CountingSumsFrames.Top.{harProj,levelProj,gaussProj,gaussLemmaH,levelLattice}`, `ShapeCovering.signed_minors_alg_independent`, and `two_letter_lattice_gauss_inverse`. |
| `res:P7.S7.R13.Ledger` | `(L2)` proof of `L12` (cloud maps from contraction on standard lattices; `~4,200` lines) | `(4)` real argument chain + `(5)` narrowed internal sub-cones | Added `res:P7.S7.R13.L28` and `res:P7.S7.R13.L29` before `L12`, and proved `L12` from `L29`, `res:P7.S7.R40.L3`, and `res:P7.S7.R40.L7`. Narrowed `(L2)` strictly to the internal determinantal-lifting sub-cones inside `L28`: `tauP`, `detDivP`, `liftP`, `subMuP_of`, `topLineP_of`, and the bilinear-integration helpers of `contraction_of_pairing_lemmas` (`dom=25`). |
| `res:P7.S7.R13.Ledger` | `(L3)` proof of `L24` (discharge of admissibility hypothesis `(A)`; `~4,000` lines) | `(4)` real argument chain + `(5)` narrowed internal sub-cones | Added `res:P7.S7.R13.L30` and `res:P7.S7.R13.L31` before `L24`, connecting Local Theorem A (`res:P7.S7.R21`), `res:P7.S7.R40` (`L25`, `D1`, `D2`, `L33`), the GL-weight/splitting tool conclusions, and the `Joints.*` adapters; proved `L24` by specialising `L31` at `C_c=4`. Narrowed `(L3)` strictly to `GLWeightTheory.part_one_of_extremal_projector` (`dom=183`), `ColumnFamilies.splitting_package_holds` (`dom=428`), `ColumnFamilies.Top.b9`--`b19`, `PolBridge.combined_weight_of_nested_sets`, and the three open internal sub-cones of `res:P7.S7.R40.L33` recorded in `res:P7.S7.R40.R2`. |

## CHANGED OR ADDED RESULTS

- Added `res:P7.S7.R13.L25` (lemma: *Explicit minor map and two-letter model identification*, `\Origin{F}`, before `res:P7.S7.R13.L9`, with full proof).
- Added `res:P7.S7.R13.L26` (lemma: *Single-weight harmonic decomposition with bounded denominators*, `\Origin{F}`, before `res:P7.S7.R13.L9`, with full proof).
- Added `res:P7.S7.R13.L27` (lemma: *Lattice functor comparison for the two-letter model*, `\Origin{F}`, before `res:P7.S7.R13.L9`, with full proof).
- Added `res:P7.S7.R13.L28` (lemma: *Invariant pairing and contraction on a single standard lattice*, `\Origin{F}`, before `res:P7.S7.R13.L12`, with full proof modulo the narrowed internal sub-cones).
- Added `res:P7.S7.R13.L29` (lemma: *One-letter cloud contraction, primitive retraction, and tensor cloud lattices*, `\Origin{F}`, before `res:P7.S7.R13.L12`, with full proof).
- Added `res:P7.S7.R13.L30` (lemma: *Tool conclusions, the twenty admissions, and the extended window conclusions*, `\Origin{F}`, before `res:P7.S7.R13.L24`, with full proof modulo the narrowed internal sub-cones).
- Added `res:P7.S7.R13.L31` (lemma: *Admissibility clauses from extended conclusions and Local Theorem A*, `\Origin{F}`, before `res:P7.S7.R13.L24`, with full proof).
- Completed proofs of `res:P7.S7.R13.L9`, `res:P7.S7.R13.L12`, and `res:P7.S7.R13.L24` (statements, labels, `\Origin`, and `\Lean` preserved).
- Narrowed `res:P7.S7.R13.Ledger` to the remaining internal sub-cones of `(L1)`, `(L2)`, `(L3)` listed above.

## STILL OPEN

- `res:P7.S7.R13.Ledger` (narrowed to 3 items):
  - `(L1)` Internal sub-cones of `res:P7.S7.R13.L9` / `L25`--`L27`: `Formalism.CountingSumsFrames.Top.{harProj,levelProj,gaussProj,gaussLemmaH,levelLattice}`, `Formalism.MainNotions.flipOneThree.Pf.ShapeCovering.signed_minors_alg_independent`, `Formalism.MainNotions.flipOneThree.Pf.two_letter_lattice_gauss_inverse`.
  - `(L2)` Internal sub-cones of `res:P7.S7.R13.L12` / `L28`--`L29`: `Formalism.MainNotions.flipOneThree.Pf.{tauP,detDivP,liftP,subMuP_of,topLineP_of}` and the bilinear-integration helpers of `contraction_of_pairing_lemmas` (`dom=25`).
  - `(L3)` Internal sub-cones of `res:P7.S7.R13.L24` / `L30`--`L31`: `Formalism.MainNotions.G.GLWeightTheory.part_one_of_extremal_projector` (`dom=183`), `Formalism.MainNotions.G.ColumnFamilies.splitting_package_holds` (`dom=428`), `Formalism.MainNotions.G.ColumnFamilies.Top.{b9,b10,b11,b15,b19}`, `Formalism.MainNotions.G.PolBridge.combined_weight_of_nested_sets`, plus the three open internal sub-cones of `res:P7.S7.R40.L33` (`ExtendedClosedForm`) recorded in `P7_S7_e.tex` (`res:P7.S7.R40.R2`).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: register the new Pass 2 labels `res:P7.S7.R13.L25`--`res:P7.S7.R13.L31` (as well as `res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33` from `P7_S7_e.tex` Pass 2 referenced here).
- `P7_S7_e.tex` (`res:P7.S7.R40.R2`): item `(L3)` of `res:P7.S7.R13.Ledger` continues to depend on the three open internal sub-cones of `ExtendedClosedForm` (`res:P7.S7.R40.L33`) recorded in `res:P7.S7.R40.R2`.
- Global appendices / summary tables (`P16_S13_*`, `P16_S15.tex`): update ledger inventories for the narrowed status of `res:P7.S7.R13.Ledger`.

## EDITORS' ITEMS

- Evidence, Pass 1 disagreements 3 and 4: already dismissed (blueprint-only; `res:P7.S7.R40.R1` records package cross-dependencies, and no circularity exists inside `P7_S7_g.tex` because `L30`/`L31`/`L24` do not use `p13B`).
- Local variable conventions of `P7_S7_g.tex` checked: bare letter `m` avoided throughout all new text; local clash `y` in `L9` proof replaced by `v`.
