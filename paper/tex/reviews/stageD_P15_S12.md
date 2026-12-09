# Stage D Audit Report — `P15_S12` (Appendix A.12)

## SUMMARY

Audited Appendix A.12 ([P15_S12.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P15_S12.tex)) across Stage D Tasks (i)–(v): all five 2-Dec entries (`res:A.12.11`–`res:A.12.15`), the `not_written` proposal from `map_A12.json`, the two A.12-relevant `## STATEMENTS TO REVIEW` items (`res:A.12.2`(b) and multiplicity one for $\mathrm{GL}_a$), and the two extra unchecked statements (`res:A.12.5` and `res:A.12.8`).

- **Entries checked**: 8 (`res:A.12.2`(b), `res:A.12.5`, `res:A.12.8`, `res:A.12.11`, `res:A.12.12`, `res:A.12.13`, `res:A.12.14`, `res:A.12.15`).
- **Entries revised**: 4 (`res:A.12.5`, `res:A.12.8`, `res:A.12.11`, `res:A.12.13`).
- **Entries added**: 0 (no renumbering; all existing `\label`, `\Origin`, and `\Lean` lines preserved intact).
- **Not checked**: 0.
- **Compilation (`P15_S12_stD`)**: `OK`, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines in `main.log`, 0 non-ASCII bytes in `P15_S12.tex`, 0 dangling `\cref` targets, 0 overfull boxes in edited entries.

---

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
| :--- | :--- | :--- |
| `res:A.12.11` | `REVISED` | **Citing check**: `res:P10.S8.R11` Step 1 (`P10_S8_b.tex:315`) invokes it for arbitrary-rank weak descent (W) of regular algebraic conjugate-self-dual cuspidal $\pi$ unramified at non-split places over everywhere finitely unramified CM $E/E^+$; exact match with statement and `UpperTheory.Gal.Desc.WeakAll`. **Math check**: $E/E^+$ everywhere finitely unramified forces $[E^+: \mathbb{Q}]$ even (via $\eta_{E/E^+}(-1)=1$) and makes $U(1_{\mathsf n})$ locally quasi-split at all finite places (even at inert residue char 2, since all units are norms); contains `res:A.12.2`(b) for $2\le\mathsf n\le 4$. **Revision (proof only)**: verified via `imj-prg.fr` that Labesse (2011), Vol. 1, pp. 429–470 states descent in §5.2 Théorème 5.4 (whereas Corollaire 5.3 is $U(\mathsf n)\to\mathrm{GL}_{\mathsf n}$); tightened the proof citation accordingly while noting exact inert-place unramifiedness wording in primary text to verify. |
| `res:A.12.12` | `EXACT` | **Citing check**: `res:P10.S8.R11` Step 3 (`P10_S8_b.tex:333`) and `rem:P14.S8.R03.ledger` item (2) (`P14_S8.tex:101`; also `P14_S8.tex:89`) both match verbatim, including $\mathsf a\ge 0$ and the definition of cuspidal representation in `res:A.7.2`. **Math & Lean check**: matches `GlobalTheory.Published.CuspidalMultiplicityOne`, Shalika (1974), and Piatetski-Shapiro (1979); $\mathsf a=0$ is trivial and noted. No changes required. |
| `res:A.12.13` | `REVISED` | **Citing check**: `res:P10.S8.R10a` (`P10_S8_b.tex:209`), `res:P10.S8.R11` Step 2 (`P10_S8_b.tex:322–328`), and `res:P12.S8.R18.L16` (`P12_S8_b.tex:513`). **Math & Lean check**: `AscEmb` (`indForms` + twist $-\mathrm{spehExp}+\mathsf a\,\mathrm{spehExp}$) gives normalised induction with increasing exponents $\mathsf c - (\mathsf d-1)/2$, dual to the decreasing residue point $((\mathsf d-1)/2,\dots,-(\mathsf d-1)/2)$. However, `res:P10.S8.R11` Step 2 uses both existence of local components (`HasSpehComp.exLoc`) and the converse unramified implication ($\mathrm{Speh}(P_w,\mathsf d)$ unramified $\Rightarrow P_w$ unramified with Satake multiset $S$, `GlobalTheory.SatInd.exists_sat_of_isSpeh`), whereas~(c) previously stated only the forward direction. **Revision**: updated~(c) to state existence of local components of $V$ and $P$ at every finite place $w$ and the exact biconditional ($\mathrm{Speh}(P_w,\mathsf d)$ unramified $\iff P_w$ unramified, with Satake multiset $\biguplus_{\mathsf c=0}^{\mathsf d-1}[\mathsf q_w^{(\mathsf d-1)/2-\mathsf c}\beta:\beta\in S]$). |
| `res:A.12.14` | `EXACT` | **Citing check**: `res:P12.S8.R00a.L4`(b) (`P12_S8_a.tex:120–130`) uses~(b) verbatim; matches `UpperTheory.ConvolutionTheory.RankTwoDescent.AsaiNV`. **Math check**: unitary $\omega$ and $\chi^2=\omega^{-2}$ force $\chi$ unitary, $\phi$ bounded (`res:A.6.3`(c)), and integrand $Z(\mathbb{A}_{\mathbb{Q}})$-invariant ($\omega(z^2)\chi(z^2)=1$); verified Euler-product factorisation $L_p(\mathrm{As}(P)\otimes\omega^{-1})L_p(\mathrm{As}(P)\otimes(\omega\eta)^{-1})=L_w(P\times P^\vee)$ at both split and inert primes and verified measure proportionality in~(b) via $\mathbb{A}_{\mathbb{Q}}^\times=\mathbb{Q}^\times\times\mathbb{R}_{>0}\times\widehat{\mathbb{Z}}^\times$ and compact quotient $K_0=\widehat{\mathbb{Z}}^\times/\{\pm 1\}$. Verified HLR (1986) and Flicker (1988) publication data. No changes required. |
| `res:A.12.15` | `EXACT` | **Citing check**: `res:P13.S5.R05.L6` (`P13_S5_a.tex:233–251`) and downstream `L7`, `L16`, `L17` match verbatim; matches `OmegaFactorization.HeckeWeightTwo` (`OmegaFactorization.lean:1–140`). **Math check**: independently recomputed both constant term ($p_2=0$ sum + `res:A.4.7`(c) at $s=-1$, giving $2^{-[F:\mathbb{Q}]}Z(-1)$) and non-constant terms (Poisson summation over $\mathfrak d^{-1}\mathfrak a^{-1}$ of covolume $D_F^{-1/2}(N\mathfrak a)^{-1}$ with dual lattice $\mathfrak a$ and one-variable Lipschitz transform, verifying exact factor of $1/2$ from $-1\in\mathcal O_F^\times$); verified Hecke (1924) and Shimura (1978) publication data. No changes required. |

---

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

### Task (ii): `not_written` proposals (1) & Pass 3 `## APPENDIX A REQUESTS` (0)
1. **`P12_S8_b (pass 2) #2`** (constant multiplicity $a(E,n,\lambda)>0$ of constituents weakly associated to $\pi$ on definite $U(n)$, $1\le n\le 4$, used at `res:P12.S8.R18.L10`(b)): **Omission stands.** Inspected `res:P12.S8.R18.L10`, its ledger `res:P12.S8.R18.R1`, and `UpperTheory.V.Z.Mult.{mult_free,Mult}`. The statement is proved from scratch in the formalization (producing an existential positive constant $a(E,n,\lambda)$, not $a=1$) via an internal trace-formula argument; Labesse (2011), Ch. 5 does not state this uniform constant-multiplicity theorem for definite $U(n)$ ($1\le n\le 4$), and Kaletha–Mínguez–Shin–White (2014 preprint) is an unpublished, partly conditional preprint rather than an unconditional published reference. No classical Appendix A entry should be fabricated for it.
2. **Pass 3 `## APPENDIX A REQUESTS` routed to A.12**: none.

### Task (iii): `P6_S9_b` Pass 2 proposals / `chunk_8` items
- None routed to `P15_S12`.

### Task (iv): `## STATEMENTS TO REVIEW` from `citations_A5_A12.md` (A.12 items only)
- **Item #5 (`res:A.12.2`(b), from `P10_S8_b`)**: **Statement of `res:A.12.2`(b) stands as printed; Labesse citation refined in `res:A.12.11`.** Checked `res:P10.S8.R11` Step 1 (`P10_S8_b.tex:315`), which already cites `\cref{res:A.12.11}` for arbitrary rank $\mathsf n\ge 1$. Meanwhile `res:A.12.2`(b) matches `UpperTheory.V.Z.Desc.DescWeak` ($2\le\mathsf n\le 4$, finite split set $S$ containing places above $\ell$) and is invoked in that exact form by `res:P12.S8.R00a` item (11) and Appendix B (`HypH'.descU`). In `res:A.12.11`'s proof, verified via `imj-prg.fr` that Labesse (2011), Vol. 1, pp. 429–470 states descent in §5.2 Théorème 5.4 (distinct from Corollaire 5.3 for $U(\mathsf n)\to\mathrm{GL}_{\mathsf n}$) and updated the citation accordingly.
- **Item #6 (Multiplicity one for $\mathrm{GL}_a$, from `P14_S8`)**: **Served cleanly by `res:A.12.12`; no change to `res:A.12.10` or `res:A.7.2`.** Verified that `res:P14.S8.R03` Step 4 (`P14_S8.tex:89`) and `rem:P14.S8.R03.ledger` item (2) (`P14_S8.tex:101`) already cite `\cref{res:A.12.12}`, whose statement and verified references (Shalika 1974; Piatetski-Shapiro 1979) match exactly.
- *(Items #1–#4 belong to Appendix A.5 and were out of scope for `P15_S12`.)*

---

## TASK (v): EXTRA UNCHECKED STATEMENTS

Blind Lean unfoldings were recorded first in [blind_lean_notes.md](file:///E:/Riemann%20Hypothesis/paper/tex/build/scratch_stageD_P15_S12/blind_lean_notes.md).

### 1. `res:A.12.5` — Galois representations for $\mathrm{GL}_{\mathsf a}$ over CM fields (comparison) — **`REVISED`**
- **Lean / Theorem G comparison checked**: `GlobalTheory.ContraPair.PolarizedPair`, `UpperTheory.GalStar.{Row0b,PropsB,AwayB,AboveB,IsQpBig}`, `res:P10.S2.R01`, `res:P10.S2.R05`, `res:P10.S9.R01`.
- **Defects found and repaired**:
  1. **Missing polarisation hypothesis in statement**: "polarised by a Hecke character $\chi$ of $E^+$" was previously undefined in `P15_S12.tex`, omitting the crucial archimedean sign condition $\chi_v(-1)=(-1)^{\mathsf a}$ for every $v\mid\infty$ of $E^+$ (without which BLGGT 2014 Thm. 2.1.1 fails for mixed-sign $\chi$). Explicitly unfolded it via `\cref{res:P10.S2.R01}`~(b): $\pi^c\simeq\pi^\vee\otimes(\chi\circ N_{E/E^+}\circ\det)$ with $\chi_v(-1)=(-1)^{\mathsf a}$ for all $v\mid\infty$.
  2. **Ambiguity in clause~(ii)**: clarified that $\WD$ means $\WD(\rho_{\pi,\iota}|_{W_{E_w}})^{F\text{-ss}}$ at $w\nmid\ell$ and $\WD(D_{\mathrm{pst}}(\rho_{\pi,\iota}|_{D_w}))^{F\text{-ss}}$ at $w\mid\ell$ (well defined by~(iii) and `\cref{res:A.10.4}`).
  3. **Inaccuracy in the Theorem G comparison paragraph (proof)**: the previous wording claimed de Rhamness, potential semistability, and $\WD(D_{\mathrm{pst}})$-compatibility above $w\mid\ell$ "in both toral $N_y=0$ and tame square-free $N_y=0$ cases", omitting the `IsQpBig` hypothesis ($E_w\cong\mathbb{Q}_\ell$ with $\mathsf a=1$ or $\ell>16\mathsf a^2$) on the tame square-free branch of `AboveB.nice` / `res:P10.S9.R01`(3)(b). Repaired to match `AboveB.nice` exactly, and added verified page numbers for BLGGT (2014, pp. 501–609, Thm. 2.1.1) and Caraiani (2014, *Algebra & Number Theory* 8, 1597–1646).

### 2. `res:A.12.8` — Hida theory and residually reducible modularity lifting (attribution) — **`REVISED`**
- **Lean roots unfolded**: `UpperTheory.V.W.{ModUAlt,HidaUAlt}`, `UpperTheory.V.J.ModNAlt`, `UpperTheory.V.Pa.PfromAut`, `UpperTheory.V.Aut.{ThmS6_s,ThmS6Core_s}`, together with `HidaSetting`, `HidaSetting.Lev`, `Resid`, `Resid.V0ok`, `Large`, `RingProps`, `Dense`, `PointTheoremBaseObject`, `ArithmeticPointDecomposition`, `IrrArithPointsAutomorphicAway`, `TwistOk`, `P1core`, `P3core`, `Num`, `CohP`, `LocCFT`, `HasAut`, `HostData`, `IsHostFrame`, `TypeI`, `BPrime_s`, `AutOnAlt`, `IsAutCsdA`, `cycBar`. Cross-checked against `res:P12.S8.R18.D1`, `res:P12.S8.R18.D4`, `res:P12.S8.R18`, `res:P12.S8.R08`(b), and `res:P12.S8.R08c`.
- **Defects found and repaired**:
  1. **Preamble**: added minimal level $V$ ($S'(V)=S$, `\cref{res:P12.S8.R18.D1}`) and explicit `Large` condition on $\mathcal O$.
  2. **`RingProps.unr0` overstatement**: $v_0$-unramifiedness was stated unconditionally in~(a), whereas `RingProps.unr0` requires `r.V0ok` (the auxiliary-$v_0$ condition of `\cref{res:P12.S8.R18.D1}`~(d)). Conditioned it explicitly.
  3. **`PointTheoremBaseObject` wrong local condition**: replaced "distinct local ordinary characters" ($\psi_{v,i}\ne\psi_{v,i'}$) with the true $U_\ell$-regularity condition $\psi_{v,i}\ne\psi_{v,i'}\chi_\ell|_{D_v}$ for all $i,i'$, and restored the automorphic window condition $\mathrm{Wit}_A$ from `IsAutCsdA`.
  4. **`ArithmeticPointDecomposition` misdescription**: replaced "decomposes into cyclotomic twists of irreducibles (satisfying Frobenius-ratio bounds when multiplicity-free)" with the actual Speh-type characteristic-polynomial factorisation $\prod_i\prod_{c=0}^{\mathsf m_i-1}\det(X-(\rho'_i\otimes\chi_\ell^{-c})(g))$ with continuous (not asserted irreducible) $\rho'_i$, and Frobenius-ratio bounds $\abs{\alpha}<\mathrm{N}(w')\abs{\alpha'}$ almost everywhere when all block lengths satisfy $\mathsf m_i=1$.
  5. **`ModNAlt` / `V0ok` precision**: replaced "the auxiliary $v_0$ unramifiedness hypothesis" with "the auxiliary-$v_0$ condition (`\cref{res:P12.S8.R18.D1}`~(d))" (which also requires all $\bar\chi_i$ equal on $D_{v_0}$ and $\bar\varepsilon_\ell|_{D_{v_0}}\ne 1$).
  6. **Part~(b) (`ThmS6_s` / `ThmS6Core_s`) errors**: fixed $\overline{\chi}_\ell^{-1}$ (misleading mod-$\ell$ bar) to the $\ell$-adic cyclotomic character $\chi_\ell^{-1}$ (`cycBar`); removed erroneous "local" from "(local Type~I)" (`TypeI F.η r` is global matrix irreducibility on $\ker(\eta_4)=G_K$); clarified $\mathcal G_3(\overline{\mathbb{Q}}_\ell)$-representation $\varrho$ and its restriction $\varrho|_{G_K}\otimes\chi_\ell^{-1}$ (with $\mathrm{Wit}_A$); and added `\cref{res:P12.S8.R08}` to the proof's attribution pointer alongside `res:P12.S8.R18` and `res:P12.S8.R08c` (since `ThmS6Core_s` is proved in `res:P12.S8.R08`~(b)).

---

## CHANGED OR ADDED RESULTS

res:A.12.5
res:A.12.8
res:A.12.11
res:A.12.13
