# Closure report: P9_S6_c (Pass 3)

Ledger remarks before: 2 (`res:P9.S6.R09.Rem` with 4 remaining sub-items `(ii)`--`(v)` under item `(i)`; `res:P9.S6.R11.Rem` with 2 remaining sub-items `(i)`--`(ii)`; 6 open sub-items total).
Ledger remarks after: 1 (`res:P9.S6.R09.Rem`, shortened to the single global moduli-system construction `GlobalTheory.partI_closed` inside `key_integral`; `res:P9.S6.R11.Rem` is 100% closed and converted to a 1-sentence non-Ledger `[Note]` remark retaining `\label{res:P9.S6.R11.Rem}` for cross-file reference stability).
Build: `P9_S6_c_close3`, 58 pages (+15 over the 43-page pre-Pass-3 baseline), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 0 `Missing character` warnings, 0 non-ASCII characters; all 529 Lean references (370 unique names, 35 first roots) verified in `decls.sqlite`; all 273 `\cref`/`\ref`/`\eqref` targets verified against local labels + `label_index.tsv`; pure CRLF line endings preserved.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S6.R09.Rem | (iii) Generic-family key-rule unit theorem (`GlobalTheory.KeyFamUnit.famUnit`) | (4) | Added `res:P9.S6.R09.L10` with full 2-step proof (height-$1$ Krull intersection via `\cref{res:A.9.18}`(a) + dominating complete DVR for non-zero kernels); dropped `R09.Rem`(iii) hypothesis from `res:P9.S6.R09.L7`. |
| res:P9.S6.R09.Rem | (iv) Good-reduction relative ampleness and chart key-rule units (`GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart`) | (4) + (2) | Added `res:P9.S6.R09.L11` with full 3-step proof (properness over $\widehat{R}$ via converse Raynaud--Mumford complete-DVR uniformisation `GlobalTheory.LN.uDvrSt_holds` [Appendix A request], relative ampleness via theorem of the square `\cref{res:A.9.26}`(c) + Henselian $n$-torsion lifting `\cref{res:A.9.26}`(a), trivial kernel spread and DVR unit descent). |
| res:P9.S6.R09.Rem | (v) Bad-reduction formal arc extraction and Siegel normal form (`GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension`, `GlobalTheory.ArcNormal.arc_normal_form`) | (4) + (1) | Added `res:P9.S6.R09.L12` (unramified torus splitting + ramified $Q_{2M'}$-torsion extension) and `res:P9.S6.R09.L13` (citing `\cref{res:P9.S8.R06a.L2}`(c) for `GlobalTheory.arcClause_closed` [written elsewhere] and `\cref{res:P9.S6.R11.L9}` [acyclic], plus 3-step theta-coefficient and Lie-determinant normal-form bounds); dropped all `R09.Rem` hypotheses from `res:P9.S6.R09.L8` and `res:P9.S6.R09.L9`. |
| res:P9.S6.R09.Rem | (ii) Global integral moduli-system construction (`GlobalTheory.partI_closed`) feeding `PositivityTheory.HtPt.Kftwo.key_integral` | (5) | Kept single concise shortened `Ledger` remark `res:P9.S6.R09.Rem` isolating ONLY `GlobalTheory.partI_closed` (~2,450 dominated declarations across `exists_fullLevelAmpleModel_of_semistableReduction` [1,160], `exists_localModelSystems_ampleFrames` [137], `arcFam_closed` [925], `modelSystems_jointProperties_of_laws` [171]). |
| res:P9.S6.R11.Rem | (i) Universal complex family uniformisation (`GlobalTheory.familyUnif_of_laws`) | (4) + (2) | Dropped `R11.Rem`(i) from `res:P9.S6.R11.L9`, assumed Appendix A laws `\cref{res:A.9.7,res:A.9.26}` and `\cref{res:A.9.28}`(c) (`ThetaUnifAV`), and wrote out the full 7-step promotion proof (`familyUnif_of_thetaUnif` / `familyUnif_of_parts`, requesting Bochner--Martin biholomorphicity `GlobalTheory.InjHol.bijective_fderiv_of_injOn` in Appendix A). |
| res:P9.S6.R11.Rem | (ii) Boundary Hodge--Gram determinant bounds (`GlobalTheory.T.hodge_gram_bound_near_boundary`) | (4) | Added acyclic 4-lemma chain `res:P9.S6.R11.L14` (`exists_logPeriods_isRiem`), `res:P9.S6.R11.L15` (`ImTauBounds.cond` + `Tau0Holomorphic.cond` discharged unconditionally), `res:P9.S6.R11.L16` (`period_matrix_local_trivialization`), and `res:P9.S6.R11.L17` (`hodge_gram_bound_near_boundary`); updated `res:P9.S6.R11.L12`, `L13`, `L5b` to drop `R11.Rem` and assume Appendix A laws; converted `res:P9.S6.R11.Rem` to a 1-sentence `[Note]` remark. |

## CHANGED OR ADDED RESULTS

- `res:P9.S6.R09.L10` -- added: generic-family unit theorem for key rules over Noetherian normal domains (`GlobalTheory.KeyFamUnit.famUnit`).
- `res:P9.S6.R09.L7` -- changed: statement and proof drop `res:P9.S6.R09.Rem`(iii) and cite `res:P9.S6.R09.L10`.
- `res:P9.S6.R09.L11` -- added: good-reduction relative ampleness and chart key-rule units (`GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart`).
- `res:P9.S6.R09.L12` -- added: formal arc extraction at a bad-reduction discrete valuation (`GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension`).
- `res:P9.S6.R09.L13` -- added: Siegel normal form and determinant bounds along a complex boundary arc (`GlobalTheory.ArcNormal.arc_normal_form`).
- `res:P9.S6.R09.L8` -- changed: statement and proof drop `res:P9.S6.R09.Rem`(iii)--(v), assume classical Appendix A laws (`res:A.8.8, res:A.9.7, res:A.9.8, res:A.9.26, res:A.9.28`), and cite `res:P9.S6.R09.L11`--`L13`.
- `res:P9.S6.R09.L9` -- changed: statement drops `res:P9.S6.R09.Rem`(iii)--(v) and assumes classical Appendix A laws (`res:A.8.8, res:A.9.7, res:A.9.8, res:A.9.26, res:A.9.28`).
- `res:P9.S6.R09.Rem` -- changed: shortened to isolate ONLY the remaining single moduli-system construction `GlobalTheory.partI_closed` inside `key_integral`.
- `res:P9.S6.R11.L9` -- changed: statement drops `res:P9.S6.R11.Rem`(i) and assumes `\cref{res:A.9.7,res:A.9.26}` and `\cref{res:A.9.28}`(c); full 7-step proof written (`GlobalTheory.familyUnif_of_laws`, `familyUnif_of_thetaUnif`, `familyUnif_of_parts`).
- `res:P9.S6.R11.L14` -- added: logarithmic period family on a boundary chart (`GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem`).
- `res:P9.S6.R11.L15` -- added: holomorphic extension and logarithmic bounds for a period polydisc (`GroundTheory.Heights₂.Heights.Regular.ImTauBounds.cond`, unconditionally discharging its three slice hypotheses alongside `Tau0Holomorphic.cond`).
- `res:P9.S6.R11.L16` -- added: period-polydisc trivialisation of a logarithmic period family (`GlobalTheory.T.period_matrix_local_trivialization`).
- `res:P9.S6.R11.L17` -- added: boundary Hodge--Gram determinant bounds (`GlobalTheory.T.hodge_gram_bound_near_boundary`).
- `res:P9.S6.R11.L12` -- changed: statement drops `res:P9.S6.R11.Rem`(ii) and assumes `\cref{res:A.9.7,res:A.9.26,res:A.9.28}`; Step 2 proof cites `\cref{res:P9.S6.R11.L17}`.
- `res:P9.S6.R11.L13` -- changed: statement drops `res:P9.S6.R11.Rem` and assumes `\cref{res:A.9.7,res:A.9.26,res:A.9.28}`.
- `res:P9.S6.R11.L5b` -- changed: statement drops `res:P9.S6.R11.Rem` and assumes `\cref{res:A.9.7,res:A.9.26,res:A.9.28}`.
- `res:P9.S6.R11.Rem` -- changed: converted from `[Ledger]` to a 1-sentence `[Note]` remark (label retained for cross-file reference stability).

## STILL OPEN

- `res:P9.S6.R09.Rem`: integrality of the key-formula invariant at bad-reduction discrete valuations (`PositivityTheory.HtPt.Kftwo.key_integral`, item `(i)`), now reduced on the page via `res:P9.S6.R09.L1` and `res:P9.S6.R09.L7`--`L13` to a single remaining global moduli-system construction: `GlobalTheory.partI_closed` (existence of compatible systems of integral unitary PEL moduli models over valuation subrings $W \subset \C$ good at all primes satisfying $\mathrm{N}_0, \mathrm{N}_2, \mathrm{N}_3, \mathrm{N}_4, \mathrm{N}_6$ and split fibres, proved via `GlobalTheory.partI_of_semistableReduction` from semistable reduction `\cref{res:A.9.7}`(e) through `GlobalTheory.modelsSt_of_semistableReduction` [`GlobalTheory.T.exists_fullLevelAmpleModel_of_semistableReduction`, 1,160 dom; `GlobalTheory.T.exists_localModelSystems_ampleFrames`, 137 dom], `GlobalTheory.arcFam_closed` [`GlobalTheory.Ex.arcFam`, 925 dom], and `GlobalTheory.T.modelSystems_jointProperties_of_laws` [171 dom]; about 2,450 dominated declarations in all).

## APPENDIX A REQUESTS

- **Converse Raynaud--Mumford semi-abelian uniformisation over complete DVRs (used in `res:P9.S6.R09.L11`, complementing `res:A.9.8`(a)).** Let $T$ be a complete discrete valuation ring with fraction field $K_T$ of characteristic~$0$, and let $(G, P)$ be a semi-abelian $\cO_E$-scheme over $\operatorname{Spec} T$ whose generic fibre $G_{K_T}$ is a principally polarised abelian variety and whose closed fibre has split torus part. Then $(G, P)$ arises from a PEL Raynaud--Mumford degeneration datum over $T$ (a semi-abelian extension $0 \to T_{\mathrm{tor}} \to \widetilde{G} \to B \to 0$ with $B/T$ an abelian scheme, character lattice $X_{\mathrm{tor}}$ of $T_{\mathrm{tor}}$, and positive symmetric period pairing on $X_{\mathrm{tor}}$); in particular, if the closed fibre of $G$ is abelian (equivalently $X_{\mathrm{tor}} = 0$), then $G/\operatorname{Spec} T$ is an abelian scheme (hence proper). Reference: G. Faltings and C.-L. Chai, *Degeneration of Abelian Varieties*, Springer, 1990, Chapter II, \S\S1--2 (Raynaud extensions) and Chapter III, \S\S6--7 (equivalence of semi-abelian schemes with degeneration data over complete Noetherian normal bases). Formalized as `GlobalTheory.LN.uDvrSt_holds`.
- **Biholomorphicity of injective holomorphic maps between equidimensional domains in $\C^d$ (used in Step 5 of `res:P9.S6.R11.L9`).** Let $d \ge 1$, let $U \subseteq \C^d$ be an open subset, and let $f\colon U \to \C^d$ be an injective holomorphic map. Then at every point $z \in U$, the complex Jacobian $Df(z) \in \End_\C(\C^d)$ is invertible (hence $f(U)$ is open in $\C^d$ and $f\colon U \xrightarrow{\sim} f(U)$ is a biholomorphism). Reference: S. Bochner and W. T. Martin, *Several Complex Variables*, Princeton University Press, 1948, Chapter III, Theorem 9; or H. Grauert and R. Remmert, *Coherent Analytic Sheaves*, Springer, 1984, Chapter 7, \S1. Formalized as `GlobalTheory.InjHol.bijective_fderiv_of_injOn`.

## REQUESTS TO OTHER FILES

- `P9_S7_d.tex` (`res:P9.S7.R15.L7.Rem`, line 300): currently cites `\cref{res:P9.S6.R11.Rem}\textup{(ii)}` for `GlobalTheory.T.hodge_gram_bound_near_boundary`; that theorem is now proved unconditionally from Appendix A laws in `\cref{res:P9.S6.R11.L17}` (chained through `L14`--`L16`), so `P9_S7_d.tex` can close its Ledger remark by citing `\cref{res:P9.S6.R11.L17}`. (The label `res:P9.S6.R11.Rem` has been retained on a `[Note]` remark in `P9_S6_c.tex` so no dangling reference exists in the meantime.)
- `P16_S13_a.tex` (lines 1920, 1931) and generated `P16_S15.tex` (lines 106, 107): summary tables citing `res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem` can be updated on regeneration to reflect that `res:P9.S6.R11.Rem` is closed (`[Note]`) and `res:P9.S6.R09.Rem` isolates only `GlobalTheory.partI_closed`.

## EDITORS' ITEMS

none
