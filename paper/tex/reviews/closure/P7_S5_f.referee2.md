# Pass 2 Referee Report: P7_S5_f (unit P7.S5.R20)

Build (`P7_S5_f_g`): OK, 25 pages, 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (max 18pt, inline `\LeanRef` / expression in `L10` Step 5). Ledger remarks: 1 before Pass 2, 0 after.

## STATEMENT AUDIT

Every Pass 2 added result in `reviews/closure/P7_S5_f.closure.md` was checked against its first Lean root (`sig`) and unfolded structures/predicates (`src`), and `P7_S5_f.tex` was checked to confirm no other numbered result was modified or added in Pass 2 (`res:P7.S5.R20.D1`, `L5`, `L1`, `L4`, `L2`, `L3`, `R20` statements unchanged; all labels unique).

| Result | First Lean root | Verdict | Notes |
|---|---|---|---|
| `res:P7.S5.R20.L6` | `GlobalTheory.CurveDictionary.curveDict_of_cm` | EXACT | Lean takes `CM2`, `CM3` (unused), `CM4`; `CM4` is proved unconditionally in `ReciprocityTheory.ChartRestriction.L1.cm4` (`res:P7.S2.R10`~(a)), as discharged in `torsionTaylorAlgebraic_latticeExists_of_cm`. Unfolding `Rep.CurveDict`, `CurveAt`, `DictInt`, `ModelOverW`, `Wp`, `At`, `LTIso`, `beLT`, `beOf`, `BeRat` confirms exact match with `res:P7.S5.R20.D1`~(d). |
| `res:P7.S5.R20.L7` | `Formalism.L2.KerInert.AlgP.algebraic_fact_kernels` | EXACT | Unfolding `AlgFact` and `AlgZero` (`zero_value_algebraic`) matches `(I-c)`~(i) and~(ii) of `res:P7.S5.R20.L5`. Uses ($\Theta 1$), ($\Theta 2$) of `res:P6.S2.R03.rem` (existence noted in `res:P6.S2.R03.ledger` / `res:P6.S2.R08.ledger`~(I)). |
| `res:P7.S5.R20.L8` | `Formalism.L2.KerInert.locInv_of` | EXACT | With `basisInv_of_loc` and `unit_substitution_local`; `genus_one_witt_exists` -> `genus_one_datum_exists` uses `CM2` (`cm2`) and `CM3` (proved unconditionally in `res:P7.S2.R09`). Unfolding `LocInv` and `BasisInv` matches `(I-b)`~(i) and~(ii). |
| `res:P7.S5.R20.L9` | `Formalism.L2.KerInert.oneCopyLoc_of_isom` | EXACT | Supplied with `isomONB_ofLB` and `zero_value_algebraic`; `scale_lattice_bound` and `scale_integrality` use `CM2` via `modelInert`. Unfolding `OneCopyLoc` matches `(I-a)`. |
| `res:P7.S5.R20.L10` | `Formalism.L2.PairingIndexBounds.Eq.SqG.eulerProduct_eq_of_curve_ideal` | EXACT | Proves `B.EqP χ` = `eq22 D B.tor χ (B.eNat χ)`, whose three conjuncts are `(I-d)` and the two right/left intertwining-operator relations. |

## PROOF AND POINTER CHECK

1. **All `\LeanRef` pointers verified**: All 89 `\LeanRef` occurrences (87 unique declarations) in `P7_S5_f.tex` were checked against the Lean index (`rhq.py sig`) and exist with exact spelling. All `\cref` targets resolve in `P7_S5_f.tex` or `reviews/label_index.tsv`.
2. **Proof of `res:P7.S5.R20.L6` (MAJOR — repaired)**:
   - In Step 1, the displayed Frobenius--Stickelberger identity for $\sigma^\ast_\Lambda(\phi_0(\alpha)z)$ had three errors: it omitted the squares on $\sigma^\ast_\Lambda(\phi_0(\alpha)z)^2$ and $\sigma^\ast_\Lambda(z)^{2(\abs S+1)}$ (cf. `res:A.8.4`~(ii) and `HasCMByIsogeny`), erroneously inserted $\exp\bigl(\tfrac{\abs S+1-\phi_0(\alpha)^2}2 s_2(\Lambda)z^2\bigr)$ (which appears only for the unstarred $\sigma_\Lambda$, not $\sigma^\ast_\Lambda$), and wrote $\prod_{P\in S}(1-\wp_\Lambda(P)^{-1}\wp_\Lambda(z))$ instead of $\prod_{P\in S}(\wp_\Lambda(z)-\wp_\Lambda(P))$. Repaired to the exact `res:A.8.4`~(ii) identity and the explicit $z^4$-coefficient matching giving $-2d\,s_2(\Lambda)=\sum_{P\in S}\wp_\Lambda(P)\in\Qbar$.
   - In Step 2, the text wrote $\abs{\sigma^\ast_{W_g}(\alpha z)/\sigma^\ast_{W_g}(z)^{\alpha^2}}$ with spurious absolute-value bars and the wrong exponent $\alpha^2=-d$ instead of $2(\abs S+1)=2d$. Repaired to apply $\varkappa^{-2}\lambda$ directly to $-2d\,s_2(\Lambda)=\sum_{P\in S}\wp_\Lambda(P)$ using `res:P7.S2.R10`~(a) at scaling parameter $\varkappa^{-1}$, giving $-2d\,s_2\in\breve{\Q}_p$ and hence $s_2\in\breve{\Q}_p$ (as $p\ge 5$, $p\nmid d$).
3. **Proof of `res:P7.S5.R20.L9` (MINOR — repaired)**:
   - In Step 1, the text claimed that the Frobenius lift $\sigma$ on $W(\overline{\F}_p)$ "induces $\sigma_p$ on $\C_p$". In Lean (`isomONB_of`, `conjugation_extension_inert`, `conjugation_fixed_closure`), $\sigma$ and $\sigma_p$ are constructed independently and agree on the $\sigma^2$-fixed subring of $\breve{\Q}_p$, which equals the closure of $\lambda(\Kd)$. Repaired to state this accurately, and tightened the reference to `hermFrame_holds` and `isomONB_ofLB` (removing the inaccurate mention of `L5` Step 7's four-square construction here).
   - In Step 2, cited the fourfold product identity $\theta_B^{\otimes 4}=\kappa_B\mathbb K_B$ (`B.thMM_spec`, `res:P6.S2.R03.rem`) explicitly and corrected the exponential factor on the $4$-copy coordinates $(X_{c',i})_{1\le c'\le 4,\, i\in I}$ to $\exp\bigl(-\sum_{c'=1}^4\sum_{i\in I}\varphi(X_{c',i})\bigr)$ (matching `ThetaFourthTensorPowerProductShape`).
4. **Proof of `res:P7.S5.R20.L10` (MINOR — repaired)**:
   - In Step 5, clarified $\det_{V_{N,1}}(1-\gamma^{-1})=\prod_{\tau\in\Pl}\tau(\det(1-\gamma^{-1}))$ for the $\C$-linear determinant on $V_{N,1}$ in the Cayley identity, and wrapped the displayed `(J1)` formula in `multline*`.
5. **Remaining proofs (`L1` items (4)--(5), `L7`, `L8`, `R20` first sentence)**: Verified sound and faithful to the Lean declarations (`curveDict_of_inputs`, `algFact_of_kerTrans`, `kerTransAlg_of`, `locInv_of`, `unit_substitution_local`, `reduction_of`, `const_copies`, `gaussRow_of`, `gauss_sq`, `local_cartan_pair`, `square_pair_local`, `square_pair_glue`, `eqP`).
6. **Delegated pointers**: All Pass 2 `\LeanRef` pointers correspond to routine verifications or accompany written proofs; no real argument is hidden behind a routine pointer.

## REPAIRS APPLIED

- `paper/tex/sections/P7_S5_f.tex`: repaired `L6` Steps 1 and 2 (`res:A.8.4`~(ii) formula and $s_2\in\breve{\Q}_p$ deduction), `L9` Steps 1 and 2 ($\sigma$/$\sigma_p$ relationship, `hermFrame_holds` reference, $\theta_B^{\otimes 4}$ citation, and $4$-copy exponential factor), and `L10` Step 5 (`\det_{V_{N,1}}` notation and `multline*`).
