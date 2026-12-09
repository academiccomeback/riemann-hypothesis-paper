# Referee 4 report: P4_S3_b (independent check of the Pass 3 work, 9 Dec 2026)

File: `paper/tex/sections/P4_S3_b.tex` (11 lines edited, all inside the proofs of `L8`, `L9`, `L10`, `L11`, `L12`, `L13`, `L15`: lines 733, 781, 798, 827, 865, 896, 914, 933, 967, 1047, 1077; no statement changed; no label added). Build `P4_S3_b_ref4`: OK, 80 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all cross-references resolve locally or in `label_index.tsv`; all Lean names exist; ASCII, pure CRLF. Evidence with pasted Lean: `P4_S3_b.evidence.md`, section "REFEREE 4". Backup of the file before this pass: `build/scratch_ref4_P4_S3_b/P4_S3_b.before_ref4.tex`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P4.S3.R14.L8 | PositivityTheory.Rg.Rsw.mapsExist | EXACT | (b)(i) is a stronger form than `PcBound` (there the compact set may depend on $b_0$, quantified first); the stronger form is what the proof builds ($C_g=C_0g$) | none |
| res:P4.S3.R14.L9 | PositivityTheory.Rg.Rsw.rSec | EXACT | matches `RSec`, `FJEis` | none |
| res:P4.S3.R14.L10 | PositivityTheory.Rg.Rsw.sphBound | EXACT | matches `SphBound`, `ResMu`/`IsResMu` (via the definition in `L2`(c)) | none |
| res:P4.S3.R14.L11 | GlobalTheory.PlaceGen.exists_levelOff_le | EXACT | matches `exists_levelOff_le`, `WMaj`, `LatBound` | none |
| res:P4.S3.R14.L12 | GlobalTheory.CompanionTheory.Jp.jPos_of_idemEx | EXACT | matches `JPos` (`Pl D` = finite places; `Cut`, `Cut.Kills`, `cutR`) | none |
| res:P4.S3.R14.L13 | PositivityTheory.Rg.Rsw.L.bumpEx | EXACT | matches `BumpEx`, `Major`, `ThProd`, `RowTotal`, `GenG`, `FixTh` | none |
| res:P4.S3.R14.L14 | GlobalTheory.CompanionTheory.RgTrans.idemEx_trans | EXACT | matches `Trans`, `NullSing`, `Free`, `IsOrb` | none |
| res:P4.S3.R14.L15 | PositivityTheory.Rg.Rsw.Cell.muCell | EXACT | matches `MuCell`, `FibEx`/`IsFib` (with `BC.W`, `BC.Jt`), `PartFT`, `RCell`, `PosExt`, `ApproxId`, `EisMeas` (= hypothesis (i) of `L5` in its setting) | none |
| res:P4.S3.R14.L16 | GlobalTheory.CompanionTheory.QKAvg.qk | EXACT | matches `QK` (`RegSW.stab` = stabiliser of the frame $e$, `absDet` = $\abs{\det}$ on it) and `ThetaSideMeasure` (for every Haar $\mu$) | none |
| res:P4.S3.R14.ledger | (remark; cites PositivityTheory.Rg.Rsw.resCore) | DEVIATION | its claim that the proof of `res:P4.S3.R14` is complete was premature before the repairs below (`L9`, `L12`, `L15`); accurate after them | none (text accurate after the proof repairs) |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P4.S3.R14.L8 | SOUND | minor | (a) continuity of $H(p\varkappa)=\abs{\det a_P(p)}$ not argued; Lean `HtEx.isHt_of_isHeight` uses `HtEx.continuous_of_decomp` | closed-map argument and pointer added |
| res:P4.S3.R14.L9 | REPAIRED | blocker + major | Step 1 (blocker): the cosets with $K(q)\ne0$ were killed by a rank-one direction $\nu=v_0v_0^*$ with an asserted non-trivial character; false when $v_0^*b_0v_0=0$ ($b_0$ isotropic, e.g. $\mathrm{diag}(1,-1)$, which occurs). Lean `ZUnf.unfold_on` uses `T.nondegenerate_centre_character_cell` (some $\nu\in\mathrm{Herm}_\rho(\A_E)$ with `chz ψ b₀ ν ≠ 1` and `γ * u = q * γ`, `q ∈ P`, `det a = 1`). Step 2 (major): closure under multiplication of the twist set was unjustified with base point $1$; Lean `ThTw.St` quantifies over all base points `h` and `ThTw.St_mul` uses `h₁ (γ₂ * h)` | Step 1: $\nu=s(kw^*+wk^*)$, lower-left block $-C_\rho\nu C_\rho^*=0$, orbit-wise unfolding and translation argument written; Step 2: "good" elements with arbitrary base point, closure proved |
| res:P4.S3.R14.L10 | SOUND | minor | Step 2: why $\int_{U_1}\Phi_\varepsilon\le\int_{\mathcal F}\Phi_\varepsilon$ not said | sentence and pointer `SphPole.setLIntegral_le_of_disjoint` added |
| res:P4.S3.R14.L11 | SOUND | minor | (c): $N_0$ must clear denominators of $x_{0,f}$ (since $\xi\in x_{0,f}k_f\operatorname{supp}g_f$), not of $x_{0,f}^{-1}$; Lean `LLatBound.gen_all` applies the bound to `x₀⁻¹` acting | corrected |
| res:P4.S3.R14.L12 | REPAIRED | blocker (outline at the essential step) | Step 4(d): $P_-$-averaging, $i_D(T(\varkappa))=\rk c_{\bar\varkappa}$ and the counting identity were asserted ("counting fibres ... proportional"); Lean `Jp.Cmp.jpCmp` proves them with `twist_low`, `red_rank`, `dbl`, `count` (32 decls), `card_by_rank`, `sum_weight`. Step 5: "choosing a shift $Y_0$ so that the kernel splits cleanly" asserted; Lean `Jp.Pos.split_exists`, `count_sV`, `iD_card_sub`. Step 3: the pair $(\det a,(\det d)^{-1})$ left implicit (minor) | Step 4(d) rewritten with steps (1)--(3) including the full count ($q^{\mathsf n^2}\#\{\rk c=i\}=q^{2\mathsf ni}\#\{i_D=i\}$, both $=c_1R_iP_{\mathsf n-i}q^{\mathsf n^2+\mathsf ni}$); Step 5 splitting lemma written out; Step 3 made explicit; pointers added |
| res:P4.S3.R14.L13 | SOUND | minor | (a)(ii): multiplying $F_0$ by the full row bumps of (i) kills the majorant for large $x_\infty$; Lean `LMajor.bumpMaj` gives $\Phi_0=F_0(x_\infty)$ on `IntOff S` and the finite box | only the finite-adelic factors $\mathbf 1_W$ used; pointer added |
| res:P4.S3.R14.L14 | SOUND | none | Free from left inverses, frame completion Gram computation, covering exponents re-derived against `RgTrans.idemEx_trans`, `L.nullSing` | none |
| res:P4.S3.R14.L15 | REPAIRED | major (+ minor) | (c)(iii): passage from $A$ to $\xi_P$ and vague convergence asserted in one clause, and $f_1=\Phi_1([z])\overline{\Theta(1,y_B(z))}\notin A$; Lean `Em.Dens` needs a majorant $f_0$ with integrable $x$-integrand and compactly supported approximations. (a) (minor): the $(1-e)$-component of $u$ must be $w^{-1}k_0$ (`Cell.Decomp`) | (c)(iii): vague convergence via a Stone--Weierstrass approximant, Fatou-type bound, majorant from $\Phi_0$ and a bump family $\Theta_0$, $\varepsilon$-argument written; (a) corrected |
| res:P4.S3.R14.L16 | SOUND | none | Witt-parabolic modular character and the $K_I$-average identity, support identities and Fubini order re-derived against `QKAvg.qk`, `QKAvg.modular_stab`, `ColumnSplitting.main` | none |
| res:P4.S3.R14 | SOUND | none | assembly matches `PositivityTheory.Rg.Rsw.resCore` and `L.resCore`: hypotheses (i)--(iv) of `L2` from `L8`--`L10`, (i)--(iv) of `L5` from `L15`(c)(iii), `L14`(b), `L14`(a)(ii), `L16`(b), (i)--(ii) of `L6` from `L10`(b), `L13`(b) | none |
| res:P4.S3.R14.ledger | SOUND after repairs | none | non-Ledger remark; claim of completeness now accurate | none |

## LEDGER REMARKS

None in the file before or after this pass (`grep Ledger`: 0). The 31 items of the 2 Dec Ledger remark (cone of `PositivityTheory.Rg.Rsw.resCore`, about 3,987 declarations) are written on the page after the repairs to `L9`(b), `L12` and `L15`(c)(iii); nothing restored; the inherited remark `res:P4.S3.R14.ledger` is resolved (kept as a non-Ledger remark).

## CHANGED BY THE REFEREE

(none: no printed statement changed, no result added)

## REQUESTS TO OTHER FILES

- `P16_S15.tex` / Appendix D: as requested by Pass 3, the open-Ledger entry for `res:P4.S3.R14.ledger` should be removed on regeneration (0 Ledger remarks remain).
- Videos built from Part IV (if any cover the regularised Siegel--Weil residue argument): the corrected Fourier--Jacobi unfolding (`L9`(b) Step 1, a rank-two direction $kw^*+wk^*$ instead of a rank-one direction) should be checked against the narration.
