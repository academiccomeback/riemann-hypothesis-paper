# Review of P6_S6_h (unit P6.S6.R45, Corollary "Bessel identity")

Referee pass on `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_h.tex` (writer's draft) and its evidence file.
Findings below describe the draft BEFORE repair; the repairs are listed at the end and in the evidence file
(section REVIEW RESPONSES).

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S6.R45 | `Formalism.L2.SG.JoinSI.adm13_of_colJoin` | DEVIATION | (a) the draft assumed the frames $X^c_{u'}(v_0)\in\GL_{\mathsf a_{u'}}(\C)$; in Lean `DefCols.Xc u v` is an arbitrary complex matrix and `fnorm Y x = cnorm (Y⁻¹.mulVec x)` uses Mathlib's matrix inverse, which is the zero matrix for a singular matrix. The printed statement was therefore a special case, and the Remark's claim "the formal hypotheses imply (I) to (IV)" was false on this point. (e) Hypothesis (I) referred to "complex data with a face function as in P6.S6.R44" and to "the twisted period identity of P6.S6.R44 for these data": P6.S6.R44 does not define complex data over a general number field nor the identity as a predicate (it is a theorem about the real package over $\mathbb L$, with base tuple $\mu_0$); the general notion is defined only in Part XIV (P14.S4.D07, D07a), after this point; $\mathrm{HH}$ was not said to be an inner product space and $\mathrm{FR}_{\tau_0}$ was undefined. Otherwise EXACT: conclusion = `adm13 D`; (J1)-(J5) = `ChainTieT`, `GoodPartHasComplexCoordinates`, `RowTieT`, `ColNormT`, `PairTieT`; twist = `JoinAt.twist`; (H1)-(H3) = `SIso.Pu_eq`, `hRow`, `ColJoinS`; (IV) = `Rows.BuDefQ`, `hon`; the hypotheses (II) are weakenings of `FinX`, `SIso`, `GoodOp`/`EEC`, `Transport` (only the components used), so the printed statement (after repair) contains the formal one. The "Consequently" clause matches `BesselId D = D.BuRational ∧ adm13 D` (definitions read). |

All objects of the repaired statement are unfolded to: P3.S4.R01b (R4)-(R7), P3.S4.R01c, P3.S4.R01e (X3), P3.S4.R02 (P5), (P8), derived notation $\mathrm{bes}_u$, P3.S4.R15 (a), (b), (B), (B$_\Q$), P3.S4.R18 (DIV4), P6.S6.R43a, R43b, R43f. No Lean identifier in the printed statement.

## Unit P6.S6.R45: verdict MAJOR (draft), repaired

### Evidence (Lean read)
- `adm13_of_colJoin` (AdmissibleOfTransported.lean:150-154): `besselId_of_joins hF I Tr G (j hF) hRow hCol (kerJoinS_of_joinAt2 hM J hF) hB hon`. PROOF-READ.
- `kernelJoin_of_multiplicity` (same file:27-130): Step 1 = `exists_conj_op` + `hV1n`; Step 2 = `U1`, `hU1`, `hU1n`; Step 3 = `B1 := (perColL D u).compl₁₂ (cφ u).symm cF`, `B2 := cj s (a·lam·⟪S y, Q x⟫)`, `hbas` (via `cpt_single`, `perColL_apply`, `hRΘ`, `hin`, `cjv_single`, `hI`, `hUn.2.2.2`, `hs`, `cj_cj`), `hall` (`bil_expand`), final rewriting with `hV1`, `hU1`, `hT'`. Scalar `cj s (d.a (m u) * lam) * κ`. PROOF-READ; the printed Steps 1-3 follow it exactly.
- `besselId_of_joins`, `exists_Q_iota`, `besS_conc`, `ColJoinS`, `colS` (KerJoinS.lean): Step 4; isometry `U.trans W` = $W_u\circ U^\circ_u$. PROOF-READ.
- Definitions read: `adm13`, `BesselId`, `D7.besS`, `D7.BuRational`, `Rows.BuDefQ`, `Rows.Data.{iota,V0,Usp,Qsp,sec,sec_iota,iotaQ_inj}`, `CxData`, `MIstar2`, `MIUnit2`, `MIDat`, `MIid`, `AuNZ`, `cpt`, `DefCols`, `SPer`, `DefFace`, `fnorm`, `cnorm`, `cj`, `cjv*`, `ChainTieT`, `RowTieT`, `ColNormT`, `PairTieT`, `JoinAt`, `GoodPartHasComplexCoordinates`, `perColL`, `KerJoinS`, `FinX`, `ColT`, `colCore`, `puL`, `puC`, `sOf`, `SIso`, `PuFun` (junk $0$ off $L^2$), `Pu`, `InHH`, `PuLinear`, `conjHH`, `EEC`, `goodSub`, `GoodOp`, `colDictL`, `LinkDIV_at` (4th conjunct `BesselId D`).

### Findings

1. **[major, statement]** $X^c_{u'}(v_0)\in\GL$ added; Lean's junk convention for the inverse of a singular matrix silently dropped (see table). The proof never uses invertibility. Fix: take $X^c_{u'}(v_0)\in M_{\mathsf a_{u'}}(\C)$ and state the convention "$X^{-1}$ is the inverse if $X$ is invertible and $0$ otherwise"; correct the Remark.
2. **[major, statement]** (I) used objects not defined at this point (complex data with a face function, the twisted period identity for general data; Part XIV) and left $\mathrm{HH}$, $\mathrm{FR}_{\tau_0}$, $\mathrm{FC}_{\tau_0}$ unspecified. Fix: state (I) self-contained: the data used (number field, embedding, $\mathrm{EE}\supseteq\mathrm{EE}^{(1)}$, $e^V,j^R,\Theta$ with domains, $\mathrm{Mem}$, $\mathsf a_{u'}$, matrices, $\mathrm{Pt}$, inner product space $\mathrm{HH}$, $\mathrm{Pu}_{u'}$, $s$) and the three identities used ((T1), (T2), (T3) with $\zeta(u',\tau_0)=1$ folded in) and $\alpha'_{u'}\ne0$; the correspondence with the clauses (1), (2), (4), (5), (6) of P6.S6.R44 goes to the Remark.
3. **[minor, notation W6 / C.1.7]** $\omega_u$ was attributed to (X3), where the isometric isomorphism is $\kappa_u$; $\kappa_u$ was then reused for the scalar of (J5); $\beta_u$ duplicated the Bessel pairing $\mathrm{bes}_u$ of P3.S4.R02 (derived notation), which (DIV4) uses. Fix: $\kappa_u$ for the isomorphism, $\mathrm{bes}_u$ for the pairing, $\varpi_u$ for the scalar of (J5).
4. **[minor, notation]** $\mathfrak F_0(u)$ for the space $\mathscr F_0(u)$ of P3.S4.R02 (P5). Fix: $\mathscr F_0(u)$.
5. **[minor, statement]** (II) did not say that the Hida setting satisfies the level conditions, which P6.S6.R43b needs to define $C^{\mathscr X}_u$; the Poincaré-series clause cited P6.S6.R43f as if proved there although it is assumed (Lean: `FinX.inHH`, `FinX.puLin`). Fix: add the level conditions; state the clause as an assumption ("the conclusions of P6.S6.R43f").
6. **[minor]** Last paragraph of the proof: the parenthetical "with $\mathcal M_u=\mathsf C_u$ identified ..., and $\mathcal E=\mathsf E$" names symbols that do not occur in (DIV4) as printed. Fix: removed; with $\mathrm{bes}_u$ the conjunction is literal.
7. **[minor, Remark]** "the proof uses only its linearity" (of $\mathrm{dict}_u$) is inaccurate: the proof uses $\mathrm{dict}_u$ only through (H3) and (J5). "(B$_\Q$) is not a consequence of (I) to (IV)" is an unproved claim. The Remark did not say how the formal data give (I) nor that $j$ is onto the good subspace in Lean. Fix: rewritten.
8. **[minor, letters W6]** $c_\varphi(u)$, $c_F$ carry the letters $\varphi$, $F$ next to the variables $\varphi$, $F$; standard basis vectors $e_i$ next to the maps $e_u$, $e_{\mathsf H}$, $e_{\mathsf E}$, $e^V$; $A$ (fixed: the group of the frame) reused for a dimension; $M$ (bottom lattices) for a matrix. Fix: $c^{\mathrm{col}}_u$, $c^{\mathrm{top}}$, $\mathbf e_i$, $\mathsf a$, $\mathsf n$, $U'$.
9. **[minor, citation]** $\mathcal B_u$ and $\operatorname{per}_{u,\mu_0}$ were cited to (P5), (P8) of P3.S4.R02; they are introduced in (R7) of P3.S4.R01b. Fix.
10. **[minor, density]** The bilinearity of $B_1$ was justified by two consecutive displays reusing $\varphi$, $F$ with other types. Fix: one sentence.

### Proof check (redone)
- Step 1: $e_{\mathsf E}$ injective ($\norm{e_{\mathsf E}F}=c\norm F$, $c>0$), $V'e_{\mathsf E}F\in\mathrm{EE}^{(1)}=e_{\mathsf E}(\mathsf E)$; linearity from $\mathfrak c$-semilinearity of $e_{\mathsf E}$ applied twice; $c\norm{VF}=\norm{V'e_{\mathsf E}F}=\norm{e_{\mathsf E}F}=c\norm F$. Correct.
- Step 2: $(c^{\mathrm{col}}_uU^\circ_u\varphi)^{\mathfrak c}=U'(c^{\mathrm{col}}_u\varphi)^{\mathfrak c}$ as $\mathfrak c$ is an involution; norm identity by (J4), (T2) with $z=(c^{\mathrm{col}}_u\varphi)^{\mathfrak c}$. Correct for any matrix $X^{-1}$ (convention).
- Step 3: semilinearity bookkeeping of $B_2$ checked ($\overline{\mathfrak c}$ in $y$, conjugate-linear first slot gives $\mathfrak c$, outer $\mathfrak c$ gives linear). Basis values: $B_1(\mathbf e_i,\mathbf e_k)=\sigma'(\mathrm{Pt})$ by (J1); $B_2(\mathbf e_i,\mathbf e_k)=(\alpha'\lambda\lambda^{-1}\langle\dots\rangle)^{\mathfrak c}=(\sigma_{v_0}\mathrm{Pt})^{\mathfrak c}=\sigma'(\mathrm{Pt})$ by (J3), (T3), $\sigma_{v_0}=\mathfrak c\circ\sigma'$. Final scalar $((\alpha'\lambda)(\varpi_u\langle\cdot,\cdot\rangle)^{\mathfrak c})^{\mathfrak c}=(\alpha'\lambda)^{\mathfrak c}\varpi_u\langle\cdot,\cdot\rangle$. Matches Lean.
- Step 4: (a) = `exists_Q_iota`; (b) (B) and P3.S4.R15 (b); (c) (H3) with $\psi=U^\circ_u\varphi$; (d) (H2), (H1), inner products preserved by the linear isometry $e_{\mathsf H}$. Correct.
- Nothing used after its point in the order; all cited results precede P6.S6.R45.

### Completeness, rules
- 1 unit, label `res:P6.S6.R45`, origin [F], `\Lean` line with first root first (the three mis-resolved roots of the blueprint replaced by the declarations actually used, reported in the evidence). No Ledger needed: every step PROOF-READ.
- W1-W12: no Lean identifiers in running text; no forbidden phrases; British spelling; no em dashes. Density adequate (about 4 pages); no textbook re-derivation beyond the bilinearity sentence (condensed).

### Build
`build_section.py ... --name P6_S6_h_ref` (draft): OK, 5 pages, 0 undefined control sequences, 0 multiply defined labels, 18 undefined references (other chunks).

## Repairs made
All ten findings repaired in place in `P6_S6_h.tex` (statement (I) rewritten self-contained, matrix-inverse convention stated, notation aligned with P3.S4.R01e/R02, (II) level conditions, Remark rewritten, proof updated to the new labels). Rebuilt under `--name P6_S6_h`: see the evidence file, REVIEW RESPONSES.
