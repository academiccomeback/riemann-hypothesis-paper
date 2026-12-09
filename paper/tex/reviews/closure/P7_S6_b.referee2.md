# Pass 2 Referee Report: P7_S6_b (unit P7.S6.R12)

Build (`P7_S6_b_g`): OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 5pt). Ledger remarks: 1 before Pass 2, 0 after.

## STATEMENT AUDIT

Every Pass 2 added result in `reviews/closure/P7_S6_b.closure.md` was checked against its first Lean root (`sig`) and unfolded structures/predicates (`src`), and `P7_S6_b.tex` was checked to confirm no other numbered result was modified or added in Pass 2 (`res:P7.S6.R12.L1`, `L2`, `L4`, `L3`, `R12` statements unchanged; all labels unique).

| Result | First Lean root | Verdict | Notes |
|---|---|---|---|
| `res:P7.S6.R12.L5` | `GlobalTheory.MomTop.jetMoments` | EXACT | Matches `JetMoments` (`AnaOk`, `MomAt`, `OffDatum`, `StdAtT`, `suppBar`, `suppP`, `ptTab`, `InIntClosure`, `seenC`, `seenBarC`, `IsDgen`). Clarified the conditions inside "valid row selection $(\mathrm{sel},S,\mu,\mathrm{cst})$" (explicitly noting $S$ contains the host and level primes, `hostS ... ⊆ S`). |
| `res:P7.S6.R12.L6` | `GlobalTheory.T.fivePointLaws_trueChains` | EXACT | Matches `laws_true_fam` (`Built.Dat`, `Dat.Sees`, `Dat.KerEq`, `Dat.KerDil`, `Dat.KerUK`, `Dat.KerBar`, `Dat.KerP`). Replaced the forward reference to `res:P7.S6.R12.L3` in the setup sentence with `res:P7.S6.R12.L4` (which already introduces $(B,\Pi,I,l,l_0,Z,D,u,\mu)$ without assuming the sign law). |
| `res:P7.S6.R12.L7` | `GlobalTheory.LvT.Built.Assemble.sharpBound_stability_latticeColumnChain` | EXACT | Matches `sharpBound_stability_latticeColumnChain` together with its proved intermediate conclusions `LevelChainUOperatorCommutation` (`(C)`) and `UKSharp` (`(U)`). Replaced the forward reference to `res:P7.S6.R12.L3`~(iii) in the hypotheses with direct references to `(W)` of `res:P7.S6.R12.L1` and `s^{\mathrm{div}}_i(\tau)\ge 0$ of `res:P3.S4.R01c`~(a). |

## PROOF AND POINTER CHECK

1. **All `\LeanRef` pointers verified**: All 70 `\LeanRef` occurrences (68 unique declarations) in `P7_S6_b.tex` were checked against the Lean index (`rhq.py sig`) and exist with exact spelling. All `\cref` targets resolve in `P7_S6_b.tex` or `reviews/label_index.tsv`.
2. **Proof of `res:P7.S6.R12.L7` (MAJOR — repaired)**:
   - In Step 4, the formula extending $K_i\varphi$ to $M_{i+1}.\mathrm{Pt}$ was truncated with a literal `\dots`: `$p'\mapsto\sum_{c\in\mathrm{Cl}_i}\abs{\Gamma_{i,c}}^{-1}\dots$`. Repaired using `GlobalTheory.T.levelChainTransition_isExt_kernel_sum` to the complete formula $p'\mapsto\sum_{c\in\mathrm{Cl}_i}\abs{\Gamma_{i,c}}^{-1}K^{\mathrm{pt}}_i(r_i(c),p')\bigl(\Phi(r_i(c))\bigr)$.
   - In Steps 3 and 4, the point kernel was denoted $K_i(p,p')$, clashing with the step operator $K_i\colon\mathcal F_i\to\mathcal F_{i+1}$, and Step 3 had a typo "matching $K_i$ at representatives" (instead of $k_i$). Renamed the point kernel to $K^{\mathrm{pt}}_i(p,p')$ and fixed "matching $k_i$ at representatives".
3. **Proof of `res:P7.S6.R12.L5` (MINOR — repaired)**:
   - In Link 1, `exists_multiplicativeChart_at_splitPrime` produces $\omega_0\in\C_q$ satisfying `M.MChart ω₀`, rather than explicitly constructing $\omega_0$ over $W(\overline{\F}_q)$. Changed "over $W(\overline{\F}_q)$" to "over $\C_q$".
4. **Remaining proofs (`L5` Links 2--4, `L6`, `L7` Steps 1, 2, 5, 6, `L3`~(iv), `rem:P7.S6.R12.cmp`~(4))**: Verified sound and faithful to the Lean declarations (`MomN.exists_per`, `MomN.transPrime_int`, `MomFin.moments_fin`, `MomT.jetMoments_of_unitPeriod`, `laws_true_fam`, `kerEq`, `kerDil`, `kernelCondition_at_row_family`, `kerBar`, `kerP`, `sharpBound_stability_latticeColumnChain`, `formsStable_of_tgtEq`, `UKS.ExtIn.drop`, `UKS.ukSharp`, `wtBounds_of_nonneg`).
5. **Delegated pointers**: All Pass 2 `\LeanRef` pointers correspond to routine verifications or accompany written chains; no real argument is hidden behind a routine pointer.

## REPAIRS APPLIED

- `paper/tex/sections/P7_S6_b.tex`: clarified "valid row selection" in `L5`; changed `over $W(\overline{\F}_q)$` to `over $\C_q$` in `L5` Link 1; removed forward references to `L3` in the statements of `L6` and `L7`; fixed the typo `matching $K_i$` -> `matching $k_i$`, renamed the point kernel to $K^{\mathrm{pt}}_i(p,p')$, and replaced the truncated `\dots` formula in `L7` Step 4 with the explicit formula from `levelChainTransition_isExt_kernel_sum`.
