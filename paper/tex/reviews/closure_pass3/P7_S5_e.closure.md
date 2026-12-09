# Closure Report (Pass 3): `P7_S5_e`

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S5.R19.L13.ledger` | Rationality properties (R1) (`readsAt`) and (R2) (`eqTarget`) of true-column step kernels (~112 decls) | (4) REAL ARGUMENT | Proved (R1) and (R2) in full in Step 4 of `res:P7.S5.R19.L13`~(a) (`inBox_xiAt`, `map_kerOf`, `rhoIs`, `kmap_of_jet`, `ratStep`, `kerOf_gmap_frames`, `MatLaw.kAt_equiv`, `CoupledLaw.kAt_equiv`, `TopEq.kAt_top_equiv`); deleted `res:P7.S5.R19.L13.ledger`. |
| `res:P7.S5.R19.L2.ledger` | Five chart and site constructors in Step 3 (`goodCharts_all`, `adTie_true`, `cmpJHyp_inTw_site`, `oneHyp_lev0At`, `formsSharpAt_of_pins`; ~324 decls) | (4) REAL ARGUMENT | Proved all five constructors in Steps 1--2 of `res:P7.S5.R19.L13`~(a) and Steps 1--3 of `res:P7.S5.R19.L13`~(b), including the chart-rank dimension chain; converted `res:P7.S5.R19.L2.ledger` to a 1-sentence non-Ledger `[Note]` remark to preserve the label cited by `P14_S2_c.tex:162`. |
| `res:P7.S5.R19.L5.ledger` | Constructions of $\xi_{\rm ad}$, $\mu_T$ and 10 leaf theorems in `L14` (~550 decls) | (4) REAL ARGUMENT | Added explicit constructions of $\xi_{\rm ad}(A_{\rm ad},\alpha)$ and $\mu_T=\mu(\mathfrak k,u,\mu,\operatorname{dt}_U)$ and full 4-step proof of all ten leaf theorems in `res:P7.S5.R19.L14`; deleted `res:P7.S5.R19.L5.ledger`. |
| `res:P7.S5.R19.L6.ledger` | Local kernel-site leaf theorems in `L16` ((Move)), `L17` ((Away)), `L18` ((Xi)), `L19` ((Del$_j$)) (~640 decls) | (4) REAL ARGUMENT | Added numbered lemmas `res:P7.S5.R19.L25` (completion $\Hom$-lattices and $P$-adic volume), `res:P7.S5.R19.L26` (split-place local models and move composition), and `res:P7.S5.R19.L27` (split-place kernel theta relations); expanded proofs of `L16`, `L17`, `L18`, `L19` in full; deleted `res:P7.S5.R19.L6.ledger`. |
| `res:P7.S5.R19.L11.ledger` | Leaf proofs for `(CM2) => (AE2)` in `L20` ((A2), (A2b), (A3)), `L21` ((A2c), (A9), (A3b), (A4), (A5b), (A6)), `L22` ((A7)) (~380 decls) | (4) REAL ARGUMENT + (1) WRITTEN ELSEWHERE NOW | Added numbered lemmas `res:P7.S5.R19.L28` ((A2c) at an inert prime) and `res:P7.S5.R19.L29` ((A9) from (A2c) via Hurwitz integrality); expanded proofs of `L20` (reusing `res:P7.S5.R11.L13`), `L21`, `L22` (reusing `res:P7.S7.R40.L1`, `L3`, `L20`, `res:P7.S7.R41a.L12`) and updated `L11`; deleted `res:P7.S5.R19.L11.ledger`. |
| `res:P7.S5.R19.ledger` | Theorem summary Ledger for `res:P7.S5.R19` | (4) REAL ARGUMENT | All subsidiary Ledger remarks closed; parts (a), (b), (c) proved in full; deleted `res:P7.S5.R19.ledger`. |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R19.L25` — added — completion $\Hom$-lattices and $P$-adic volume at a split place (`GlobalTheory.T.homLattice_volume_completion_splitPlace`)
- `res:P7.S5.R19.L26` — added — split-place local models and composition of intertwining moves (`Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds`, `split_place_moves_compose`)
- `res:P7.S5.R19.L27` — added — kernel theta relations from $P$-adic indicator relations at a split prime (`GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split`)
- `res:P7.S5.R19.L28` — added — curve-series property (A2c) at an inert prime (`Formalism.L2.KerInert.admissible_second_inert`)
- `res:P7.S5.R19.L29` — added — low-order vanishing (A9) from (A2c) via Hurwitz integrality (`Formalism.L2.KerInert.Jet.adm11OfBeProp`)
- `res:P7.S5.R19.L13` — changed — proof expanded for all five chart/site constructors and rationality properties (R1)--(R2); `L13.ledger` deleted (statement unchanged)
- `res:P7.S5.R19.L2.ledger` — changed — converted from `[Ledger]` to 1-sentence `[Note]` remark preserving label cited by `P14_S2_c.tex:162`
- `res:P7.S5.R19.L14` — changed — proof expanded with constructions of $\xi_{\rm ad}, \mu_T$ and all ten leaf character-law theorems; `L5.ledger` deleted (statement unchanged)
- `res:P7.S5.R19.L16` — changed — proof expanded for rational unitary moves at step $0$ and positive steps and scalar power-of-$p$ identity (statement unchanged)
- `res:P7.S5.R19.L17` — changed — proof expanded for two uniformising units, off-$P$ lattice congruence and away-scalar identity (statement unchanged)
- `res:P7.S5.R19.L18` — changed — proof of (Xi) completed via `L25`, `L26`, `L27` (statement unchanged)
- `res:P7.S5.R19.L19` — changed — proof expanded for step determinant constant, moved forms, frame equivalence, series pullback and operator-half contraction; `L6.ledger` deleted (statement unchanged)
- `res:P7.S5.R19.L20` — changed — proof expanded with hyperbolic pair $(f_K,f'_K)$, hyperbolic factorisation via `res:P7.S5.R11.L13`, and deductions of (A2) and (A3) via `L28`, `L29` (statement unchanged)
- `res:P7.S5.R19.L21` — changed — proof expanded for (A2c), (A9) via `L28`, `L29`, and (A3b), (A4), (A5b), (A6) (statement unchanged)
- `res:P7.S5.R19.L22` — changed — proof expanded into five complete steps for (A7) via edge frames, Weyl spanning, blockwise Fock pairing, valuation cancellation and bideterminant duality (statement unchanged)
- `res:P7.S5.R19.L11` — changed — proof updated to cite `L28`, `L29` and closed `L20`--`L22`; `L11.ledger` deleted (statement unchanged)
- `res:P7.S5.R19` — changed — `res:P7.S5.R19.ledger` deleted after all subsidiary Ledgers closed (statement unchanged)

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P14_S2_c.tex` (line 162): references `(compare \cref{res:P7.S5.R19.L2.ledger})`. Because `res:P7.S5.R19.L2.ledger` is kept on a 1-sentence `[Note]` remark pointing to `res:P7.S5.R19.L13`, there is no dangling reference; an editorial pass on `P14_S2_c.tex` may optionally update that remark to note that the `P7.S5.R19.L2` chart constructors are now proved in `res:P7.S5.R19.L13`.
- `P14_S4_f.tex` (`res:P14.S4.R14f.L1.ledger`): also lists `GlobalTheory.Mem.Col2.KerRat.kernelsOver_of_ok` as open; its two components `(R1)` (`readsAt`) and `(R2)` (`eqTarget`) are now proved in Step~4 of `res:P7.S5.R19.L13`~(a).

## EDITORS' ITEMS

- Build `P7_S5_e_close3`: `OK`, `67` pages (+20 pages over 47-page Pass 2/editorial baseline, within ~31-page guide), `0` undefined control sequences, `0` multiply defined labels, `0` Missing character, `0` non-ASCII characters, `0` overfull boxes > 10pt (max 9pt), `217` expected external undefined references (all present in `label_index.tsv`).
- All 527 unique Lean names (`311` `\LeanRef`, `380` `\Lean`) verified present in `analysis/decls.sqlite`.
- No existing printed statements were altered; all 5 added statements (`L25`--`L29`) were checked field-by-field against their first Lean roots (`rhq.py sig`/`src`), with explicit totality conventions (`0^{-1}:=0`, `0^{-1/2}:=0`, infinite index $=0$, `beLT` $0$-extension outside $K_0$), zero `\texttt` in statements, and zero fixed-letter clashes.
