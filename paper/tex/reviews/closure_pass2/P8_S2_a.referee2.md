# Pass 2 Referee Report: P8_S2_a

Verdict: **PASS** (no blockers, no majors, no minors found; no edits to `P8_S2_a.tex` required).
Build (`P8_S2_a_g`): OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 2 pre-existing overfull boxes > 10pt (max 41pt), 64 undefined cross-file references.

## STATEMENT AUDIT

Checked all Pass 2 added/changed results in `P8_S2_a.closure.md` and verified no other numbered result in `P8_S2_a.tex` was added or modified in Pass 2. Label uniqueness verified against `label_index.tsv`.

| Label | First Lean root (`\Lean`) | Verdict | Faults checked (a)--(e) & notes |
|---|---|---|---|
| `res:P8.S2.R05.L5` | `PI.SchurPlaces.nfRat` (`PI.SchurPlaces.NFRat`, calling `Formalism.HermitianLatticeCounting.Final.S6.normalForm` = `existsNormalForm` and `Formalism.MainNotions.KappaEndpoints.nf_gen`) | **EXACT** | (a)--(e) clean. All intermediate conclusions ($j\in\{0,\dots,r_S\}$, $c\in E^\times$, $c\bar c\,\Tu u=\Tu{u'}$, $D_j\ne0$, $X(F_u)=X_j(F_u)\oplus I_{\mathfrak t}$, $X(F'_{\mathfrak t})=X_j(F'_{\mathfrak t})\oplus I_{\mathfrak t}$, $\gamma_{\mathfrak t}z_{u'}-cz_u\in X(F_u)+X(F'_{\mathfrak t})$) match `S6.NormalForm` / `S6.NFFull` / `S6.NFShape` and `nf_gen`, and `(NP1)`--`(NP3)` match `NFRat`. Label `res:P8.S2.R05.L5` is unique (absent from `label_index.tsv`). |

## PROOF AND POINTER CHECK

- **`res:P8.S2.R05.L5` proof**: Checked all four steps against `ExistsHasLeadingCoeffOfMemSpanBelow.lean` (`existsNormalForm`, lines 1421--1458) and verified mathematically:
  - Step 1 (signature $(k+r_S, r_S+1)$ gives positivity on $X^+(F_1)^\perp \smallsetminus X(F_1)$ and anisotropy of $F, F'$): sound.
  - Step 2 ($z, z' \notin X(F) + X(F')$): sound.
  - Step 3 Case A ($I = \{0\}$): $D_{r_S}(F,F')\ne 0$ by singular-matrix kernel + anisotropy; $\tilde z,\tilde z'\in (X(F)+X(F'))^\perp$, $D_{r_S+1}=D_{r_S}h(\tilde z,\tilde z')$, and reverse Cauchy--Schwarz via Step 1 on $w=\tilde z'-(h(\tilde z,\tilde z')/h(\tilde z,\tilde z))\tilde z$ gives $\tilde z'=c\tilde z$ ($c\in E^\times$). Sound.
  - Step 3 Case B ($I \ne \{0\}$): rank-two skew-hermitian operator $Y_t(y)=h(v_t,y)x-h(x,y)v_t\in\mathfrak n(F)\cap\mathfrak n(F')$ and relevance $d\psi_F(Y_t)=d\psi_{F'}(Y_t)$ with $t=\mu\,\overline{h(v,\dots)}$ ($\mu=T>0$) give $\alpha\hat F_{a+1}-\alpha'\hat F'_{a'+1}\in X_{a+1}(F)+X_{a'+1}(F')$; descending induction on $r_S-1-a$ and minimal level $j<r_S$ yield $c=\alpha_0/\alpha'_0\in E^\times$, $z'-cz\in X(F)+X(F')$, $X(F)=X_j(F)\oplus I$ and $X(F')=X_j(F')\oplus I$. Sound.
  - Step 4 ($D_j\ne 0$ in Case B, $c\bar c\,T=T'$, and (NP1)--(NP3)): sound.
  - No new `\LeanRef` delegations were added in `P8_S2_a.tex`.
- **Updated citations and Ledger removal**: Normal-position paragraph before `res:P8.S2.R05.L4` and `res:P8.S2.R05` (c)(i), (ii) now cite `\cref{res:P8.S2.R05.L5}` validly. `rem:P8.S2.R05.ledger` is removed; no Ledger remarks remain.
