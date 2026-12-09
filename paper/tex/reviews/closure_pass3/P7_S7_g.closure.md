# Closure report (Pass 3): P7_S7_g (unit P7.S7.R13, Local Theorem I)

File: `paper/tex/sections/P7_S7_g.tex`. Build `--name P7_S7_g_close3`: OK, 62 pages (was 45 before Pass 3; `+17` pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` in `main.log`, 132 undefined references (39 distinct external labels, all verified present in `label_index.tsv`; 0 local undefined refs), 69 overfull boxes > 10pt (max 93pt, pre-existing at line 666). All 317 unique `\Lean` names and 114 unique `\LeanRef` names verified in `analysis/index/decls.sqlite`. Pure CRLF line endings and 0 non-ASCII characters verified. Ledger remarks: 1 before (3 items `(L1)`--`(L3)`), 1 after (narrowed to 1 item `(L1)`; `\label{res:P7.S7.R13.Ledger}` retained because `P14_S3_a.tex` and `P14_S3_b.tex` cite it).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S7.R13.Ledger` | `(L1)` internal sub-cones of `L9` and `L25`--`L27` (`CountingSumsFrames.Top.{harProj,levelProj,gaussProj,gaussLemmaH,levelLattice}`, `signed_minors_alg_independent`, `two_letter_lattice_gauss_inverse`) | `(4)` real argument (closed) | Completed proofs of `res:P7.S7.R13.L25`~(a),(c); added `res:P7.S7.R13.L32` proving `harProj`, `levelProj`, `gaussProj`, `gaussLemmaH`, `levelLattice` in full; updated `res:P7.S7.R13.L26` proof to cite `L32`. Dropped `(L1)` completely from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(L2)` internal sub-cones of `L12` and `L28`--`L29` (`tauP`, `detDivP`, `liftP`, `subMuP_of`, `topLineP_of`, and bilinear-integration helpers of `contraction_of_pairing_lemmas`) | `(4)` real argument (closed) | Added `res:P7.S7.R13.L33` (`detDivP`, `tauP`) and `res:P7.S7.R13.L34` (`subCoeffP`, `liftP`, `subMuP_of`, `topLineP_of`, `lamEquivP`, `lamEvalP`, `lamMulP`, `lamMemP`); completed proofs of `res:P7.S7.R13.L28`~(a),(b) (and corrected Pass 2 proof typo $d_0=2c_{\mathrm{cl}}\to d_0=Q+2c_{\mathrm{cl}}$). Dropped `(L2)` completely from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(L3)` internal sub-cones of `L24` and `L30`--`L31` (`GLWeightTheory.part_one_of_extremal_projector`, `ColumnFamilies.splitting_package_holds`, `ColumnFamilies.Top.{a2,b9..b19}`, `PolBridge.combined_weight_of_nested_sets`, and external `res:P7.S7.R40.L33`/`res:P7.S7.R40.R2`) | `(1)` written elsewhere + `(4)` real argument + `(5)` still open (narrowed) | Verified `res:P7.S7.R40.L33` (`ExtendedClosedForm`) is now proved in full in `P7_S7_e.tex` (`res:P7.S7.R40.R2`). Added `res:P7.S7.R13.L35` (all 5 clauses of `ProjectionTheorems`), `res:P7.S7.R13.L36` (`ValuationLemmaField`/`(Adm4)`, `ConclusionE`, `UnitProductLemmas`/`(Adm12)`(i)+`(Adm13)`, `DerivativeLemmaField`/`(Adm14)`, `(Adm1)`, `(Adm19)`), and `res:P7.S7.R13.L37` (`(Adm7)`, `(Adm10)`, `ColumnFamilies.Top.b11`, `PolBridge.combined_weight_of_nested_sets`). Updated `res:P7.S7.R13.L30`~(a) statement and proof and `res:P7.S7.R13.L31` proof. Narrowed `res:P7.S7.R13.Ledger` to a single open item `(L1)` covering only the remaining `ColumnFamilies` path-basis & splitting sub-cones. |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R13.L32`: added (lemma: *Harmonic and level projectors on bihomogeneous polynomials with Gauss-lattice bounds*, `\Origin{F}`, first Lean root `Formalism.CountingSumsFrames.Top.gaussProj`, before `res:P7.S7.R13.L26`).
- `res:P7.S7.R13.L33`: added (lemma: *Determinantal divisibility and the adjugate-twist operator*, `\Origin{F}`, first Lean root `Formalism.MainNotions.flipOneThree.Pf.tauP`, before `res:P7.S7.R13.L28`).
- `res:P7.S7.R13.L34`: added (lemma: *Middle-block restriction, determinantal padding, and highest-weight line characterization*, `\Origin{F}`, first Lean root `Formalism.MainNotions.flipOneThree.Pf.liftP`, before `res:P7.S7.R13.L28`).
- `res:P7.S7.R13.L35`: added (lemma: *Controlled-denominator invariant and isotypic projections for $\mathfrak{gl}_n$*, `\Origin{F}`, first Lean root `Formalism.MainNotions.G.GLWeightTheory.isotypic_projector_theorem_field`, before `res:P7.S7.R13.L30`).
- `res:P7.S7.R13.L36`: added (lemma: *Letter-polynomial valuations, determinant divisibility, unit-product approximations, and the derivative lemma*, `\Origin{F}`, first Lean root `Formalism.MainNotions.G.GLWeightTheory.valuation_field`, before `res:P7.S7.R13.L30`).
- `res:P7.S7.R13.L37`: added (lemma: *Pieri path splitting, plane invariance, graded-lattice stability, and nested-set weight conversion*, `\Origin{F}`, first Lean root `Formalism.MainNotions.LemmaBAlt.prvB1_of_D7`, before `res:P7.S7.R13.L30`).
- `res:P7.S7.R13.L30`: changed (statement of part `(a)` updated to cite `\cref{res:P7.S7.R13.L35}` and `\cref{res:P7.S7.R13.L36}` instead of "that this paper does not unfold"; proof updated; Pass 2 `\LeanRef{...ColumnFamilies.Top.a2}` downgraded to `\texttt{...}` because `a2` wraps open `psiPath_basis`).
- `res:P7.S7.R13.L25`: changed (proof completed for parts `(a)` and `(c)`; statement unchanged).
- `res:P7.S7.R13.L26`: changed (proof updated to cite `res:P7.S7.R13.L32`; statement unchanged).
- `res:P7.S7.R13.L28`: changed (proof completed for parts `(a)` and `(b)` from `res:P7.S7.R13.L33` and `res:P7.S7.R13.L34`, fixing proof typo $d_0=2c_{\mathrm{cl}}\to d_0=Q+2c_{\mathrm{cl}}$; statement unchanged).
- `res:P7.S7.R13.L31`: changed (proof updated to cite `res:P7.S7.R13.L35` and `res:P7.S7.R13.L37`~(c),(d); statement unchanged).
- `res:P7.S7.R13.Ledger`: changed (narrowed from 3 items `(L1)`--`(L3)` to 1 item `(L1)`; label preserved).

## STILL OPEN

- `res:P7.S7.R13.Ledger` (1 narrowed item `(L1)`): remaining internal column-family path-basis and splitting sub-cones of `res:P7.S7.R13.L30`~(a) and `res:P7.S7.R13.L31` ($\approx 1{,}690$ declarations, $\approx 19{,}200$ lines across `Formalism/ThetaLogCoordinates/JacobiPathWeights/` and `Formalism/SharpRestriction/GrowthBounds/{FrobeniusPaths,BinomialPolynomialIdentities*}`):
  - Integral path-polynomial basis `(Adm15)`: `Formalism.MainNotions.G.ColumnFamilies.Top.a2` via `Formalism.InvariantFactorPaths.GelfandTsetlinBases.Top.psiPath_basis` (`dom=20`; 762 declarations, 8,142 lines in `JacobiPathWeights/`).
  - Remaining five splitting conclusions of `Formalism.MainNotions.G.ColumnFamilies.splitting_package_holds` (`dom=428`): `(Adm5)` (`Formalism.MainNotions.LemmaBAlt.automorphicSideConclusion_of_pathBasis`, `dom=55`), `(Adm6)` (`Formalism.MainNotions.G.ColumnFamilies.splitting_third_part_holds`, `dom=110`), `(Adm8)` (`Formalism.MainNotions.LemmaBAlt.lemma_B2`, `dom=9`), `(Adm9)` (`Formalism.MainNotions.LemmaBAlt.nested_sets_lemma_of_admitted`, `dom=49`), and `(Adm11)`/`(Adm20)` (`Formalism.MainNotions.LemmaBAlt.canonical_translate_jet_identity`, `dom=4`).
  - Saturated lower-set span theorem: `Formalism.MainNotions.G.ColumnFamilies.Top.b15` / `admissible_lowerSet_span` (`dom=5`, via `psiPath_basis` and `Formalism.MainNotions.G.ColumnFamilies.lower_set_types_span`, `dom=12`), used for clause `(A8)` in `res:P7.S7.R13.L37`~(d); plus the three auxiliary formal-package clauses unused by `res:P7.S7.R13.L23` and `res:P7.S7.R13`: `Formalism.MainNotions.G.ColumnFamilies.Top.b9` (`global_sections_schur`, `dom=70`), `b10` (`bracket_polynomial_span`, `dom=132`), and `b19` (`admissible_lattice_biduality`, `dom=59`).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: register the six newly added Pass 3 labels `res:P7.S7.R13.L32`--`res:P7.S7.R13.L37` (and equations `eq:R13-L32-sl2`, `eq:R13-L35-invbound`).
- Global generated inventories (`P16_S13_c.tex`, `P16_S15.tex`): refresh the Ledger summary for `res:P7.S7.R13.Ledger` (now narrowed from 3 items to 1).
- Cross-file references: `P14_S3_a.tex` (line 468) and `P14_S3_b.tex` (lines 164, 172) cite `res:P7.S7.R13.Ledger`; label was preserved in place so zero dangling references were created.

## EDITORS' ITEMS

None.
