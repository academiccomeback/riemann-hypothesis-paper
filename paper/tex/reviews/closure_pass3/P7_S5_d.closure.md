# Closure report (Pass 3): P7_S5_d (unit P7.S5.R13, kernel conditions for the true columns)

Ledger remarks: 3 before Pass 3 (`res:P7.S5.R13.L20.ledger`, `res:P7.S5.R13.L9.ledger`, `res:P7.S5.R13.ledger`), 2 after Pass 3 (`res:P7.S5.R13.L9.ledger` shortened, `res:P7.S5.R13.ledger` shortened; `res:P7.S5.R13.L20.ledger` completely resolved and deleted). Build `P7_S5_d_close3`: OK, 48 pages (30 before; +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` matches in `main.log`, 20 overfull boxes > 10pt (max 92pt, pre-existing), 223 undefined references (all verified in `label_index.tsv` or `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`). Details of all Lean declarations read and all new `\LeanRef` pointers are recorded in `P7_S5_d.evidence.md` under `## CLOSURE (PASS 3)`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R13.L20.ledger | Pillar 1: eighth powers of quadratic Gauss sums & triple-intertwiner formula (`gaussSumEighthPower`, `TripleFormula_proof`, `TripleEighth_proof`) | (4) | Resolved in new Lemmas `res:P7.S5.R13.L25` (using `res:A.1.16`) and `res:P7.S5.R13.L26`. |
| res:P7.S5.R13.L20.ledger | Pillar 2: Cayley Gaussian integral, unitary pullback constant & fourfold kernel ratio (`UnitaryConstant_proof`, `UnitaryEighth_proof`, `kernelRatio`) | (4) | Resolved in new Lemmas `res:P7.S5.R13.L27` and `res:P7.S5.R13.L28`. |
| res:P7.S5.R13.L20.ledger | Pillar 3: local standardness of unimodular CM hermitian lattices (`unimodular_local_standard`, 191 decl) | (4) | Resolved in new Lemma `res:P7.S5.R13.L29` (all 5 steps: good generator, mod-$l$ split/unramified and ramified $l=d$ cases, quadratic Newton lift, rational secant, quasi-reflection diagonalisation, avoiding eigenvalue $1$). |
| res:P7.S5.R13.L20.ledger | Pillar 4: local $p$-adic norm identity for $\kappa_B$ and unitary determinants (`Formalism.L2.Ker.KS.kappaAt`, 87 decl) & base theta vector normalisation (`locNormMM`) | (4) | Resolved in new Lemma `res:P7.S5.R13.L30` and updated Steps 2--3 of `res:P7.S5.R13.L20`; `res:P7.S5.R13.L20.ledger` deleted (0 external references). |
| res:P7.S5.R13.L9.ledger | (L11) unit pair scalars from determinant characters of finite-order type (`GlobalTheory.KerJ.unUnit_of_mtType`, 41 of 44 decl: `rhoThreeOf_of_mtType`, `brRho_holds`, `norm_det_eq_nrmId`, `KFTie.unUnit_of`, `KFTie.norm_un`) | (4) | Resolved in new Lemma `res:P7.S5.R13.L31`; proof of `res:P7.S5.R13.L11` updated to cite `L31`. |
| res:P7.S5.R13.L9.ledger | (L9) `kerEntTied_hyp` (46 decl), (L10) `duty_of_std` (57 decl), and (L11) `mtType_stdO` (2 decl) on un-unfolded Part XIV records `(H0),(H2),(H4),(H5),(H7)` | (5) | Kept in shortened `res:P7.S5.R13.L9.ledger` (narrowing `(L11)` to only `mtType_stdO`). |
| res:P7.S5.R13.ledger | (i) `(K2)` for constructed entry data (`frameWeightPolyDivByDet_proof`, `vqTie_kerEntC'`, `kmapRat_kerEntC'`) | (4) | Resolved in new Lemmas `res:P7.S5.R13.L33` (using `res:P5.S2.R11`~(a) and `res:P6.S2.R04`) and `res:P7.S5.R13.L34` (unfolding `kerEntC`'s `polV`/`evP`/`ValQ`/`evC` and applying `L32`, `L33`, `res:P6.S2.R05`, `res:P6.S2.R08`~(i)). |
| res:P7.S5.R13.ledger | (ii) `(K3)` entireness of kernels (`kerTie_entire`, 6 decl) and Fock ties (`t.unf`) | (4) | Entireness resolved in new Lemma `res:P7.S5.R13.L32`; Fock ties noted as carried by the tied kernel datum $\mathfrak k'$. |
| res:P7.S5.R13.ledger | (ii) `(K3)` stabiliser kernel law (`classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law`, 242 decl inside `kFi_of_tie`) | (5) | Kept as the sole remaining item in shortened `res:P7.S5.R13.ledger`. |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R13.L25` — added (`\Origin{F}`): eighth powers of finite quadratic Gauss sums (`Formalism.L2.Th1.H.gaussSumEighthPower`).
- `res:P7.S5.R13.L26` — added (`\Origin{F}`): triple-intertwiner composition formula and eighth-root-of-unity scalar (`Formalism.L2.Th1.H.TripleFormula_proof`).
- `res:P7.S5.R13.L27` — added (`\Origin{F}`): Cayley Gaussian integral and unitary pullback constant (`Formalism.L2.Th1.H.UnitaryConstant_proof`).
- `res:P7.S5.R13.L28` — added (`\Origin{F}`): kernel ratio for two fourfold isometries (`Formalism.L2.Th1.H.kernelRatio`).
- `res:P7.S5.R13.L29` — added (`\Origin{F}`): local standardness of unimodular CM hermitian lattices (`unimodular_local_standard`).
- `res:P7.S5.R13.L30` — added (`\Origin{F}`): local $p$-adic norm identity for $\kappa_B$ and unitary determinants (`Formalism.L2.Ker.KS.kappaAt`).
- `res:P7.S5.R13.L20` — changed (proof only): Steps 2--3 rewritten using `L26`, `L28`, `L29`, `L30`, `res:P6.S2.R08.L6`--`L7`; `res:P7.S5.R13.L20.ledger` deleted.
- `res:P7.S5.R13.L31` — added (`\Origin{F}`): unit pair scalars from determinant characters of finite-order type (`GlobalTheory.KerJ.unUnit_of_mtType`).
- `res:P7.S5.R13.L11` — changed (proof only): rewritten to cite `res:P7.S5.R13.L31`, leaving only `mtType_stdO` in `res:P7.S5.R13.L9.ledger`.
- `res:P7.S5.R13.L9.ledger` — changed: narrowed `(L11)` from 44 declarations to the single 2-declaration record step `GlobalTheory.Pdv.UnStd.mtType_stdO`.
- `res:P7.S5.R13.L32` — added (`\Origin{F}`): entireness of the kernels of a tied kernel datum (`GlobalTheory.KerTieEntire.kerTie_entire`).
- `res:P7.S5.R13.L33` — added (`\Origin{F}`): determinant divisibility of weight polynomials (`GlobalTheory.PdvKm.frameWeightPolyDivByDet_proof`).
- `res:P7.S5.R13.L34` — added (`\Origin{F}`): rational value vectors and `(K2)` for constructed entry data (`GlobalTheory.PdvKm.vqTie_kerEntC'`).
- `res:P7.S5.R13` — changed (proof only): `(K2)` proved via `L10`~(b),(c) and `L34`~(b); `(K3)` cites `L32` and Fock ties, leaving only `classSum_term_law_stabiliser_target` in `res:P7.S5.R13.ledger`.
- `res:P7.S5.R13.ledger` — changed: removed deleted `L20.ledger` citation, resolved `(K2)`, and resolved entireness/Fock ties of `(K3)`, leaving only `classSum_term_law_stabiliser_target`.
- `res:P7.S5.R13.rem` — changed: updated lemma list to `res:P7.S5.R13.L1` through `res:P7.S5.R13.L34`.

## STILL OPEN

- `res:P7.S5.R13.L9.ledger` — record-level plumbing on Part XIV true-column inputs (`res:P14.S2.R30ab`, `res:P14.S2.R31b`) described by components: (L9) `GlobalTheory.kerEntTied_hyp` (46 declarations), (L10) `GlobalTheory.Pdv.duty_of_std` (57 declarations), and (L11) `GlobalTheory.Pdv.UnStd.mtType_stdO` (2 declarations).
- `res:P7.S5.R13.ledger` — single remaining Part VII/Part XIV reading-record interface input for `(K3)`: the stabiliser kernel law for pinned stabiliser data of column-side readings, `GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law` (242 declarations: `pairKernelLaw_of_finiteDatumLaw` 50 + `lastStepDatum_law_topLevelStabilizer` 169, called inside `GlobalTheory.KFiClose.kFi_of_tie`).

## APPENDIX A REQUESTS

none (Lagrange's four-square theorem in `L25` already cites `res:A.1.16`; finiteness of the ideal class group in `L31` is standard algebraic number theory, citing Neukirch, *Algebraic Number Theory*, Ch.~I, Theorem~6.3 directly).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated open-ledger summary table): remove the completely resolved and deleted row `\cref{res:P7.S5.R13.L20.ledger}`, and update the descriptions/declaration counts of `\cref{res:P7.S5.R13.L9.ledger}` (`L11` reduced to 2-decl `mtType_stdO`) and `\cref{res:P7.S5.R13.ledger}` (reduced to the single 242-decl `classSum_term_law_stabiliser_target`).
- `label_index.tsv` / `P16_S13_*.tex` (generated indices): regenerate to register the ten new labels `res:P7.S5.R13.L25` through `res:P7.S5.R13.L34` and remove deleted `res:P7.S5.R13.L20.ledger`.

## EDITORS' ITEMS

none
