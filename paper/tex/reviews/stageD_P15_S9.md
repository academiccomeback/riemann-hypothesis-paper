# Stage D Audit Report: `P15_S9` (Appendix A.9)

## SUMMARY

- **Target file:** `E:/Riemann Hypothesis/paper/tex/sections/P15_S9.tex`
- **Entries audited:** 19 total — all 16 entries added on 2 Dec 2026 (`res:A.9.15`--`res:A.9.30`) plus 3 existing entries flagged in `citations_A9_A10.md` (`res:A.9.2`, `res:A.9.8`, `res:A.9.11`).
- **Verdicts:** 8 `EXACT`, 11 `REVISED` (8 from Task (i), 3 from Task (iv)), 2 newly appended (`res:A.9.31`, `res:A.9.32` from Pass 3 requests in `P9_S6_c`), 0 unchecked.
- **All 7 `not_written` omissions** in `map_A9.json` were verified against citing sections and Lean declarations and confirmed to stand.
- **Numbering & integrity:** Existing labels `res:A.9.1`--`res:A.9.30` untouched and unmoved; new classical entries appended strictly at the end as `res:A.9.31` and `res:A.9.32` (both verified free in `label_index.tsv`), with `\Origin{C}` and verified `\Lean` anchors. All existing `\label`, `\Origin`, `\Lean` lines preserved.
- **Compile status:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S9.tex" --name P15_S9_stD` succeeded: 24 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines, `0` overfull boxes `> 10pt`.

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
| :--- | :--- | :--- |
| `res:A.9.15` | `EXACT` | Checked against `P9_S1_a` (`res:P9.S1.R14.L1`, `res:P9.S1.R14.L2`), `P9_S6_c:741` (`res:P9.S6.R11.L9`), `P9_S9_c` (`res:P9.S9.R10a.L10`). Manifold/SNC coordinates, factoriality, Euclidean density for $\Q$-primes, and char-$0$ standard-smooth localisation all sound and match all callers. |
| `res:A.9.16` | `REVISED` | Checked against `P9_S7_d` (`res:P9.S7.R16.L1`), `P9_S1_c` (`res:P9.S1.R23.L6`), `P13_S4_c:197`, `P13_S4_i:222`. Part `(b)` previously claimed a unique centre on $X$ whenever $\operatorname{Spec}\kappa(X)\to S$ extends to $\operatorname{Spec}V\to S$, which fails if $S$ is not separated over $\Z$ (e.g. $X=S=$ affine line with doubled origin). Fixed `(b)` to fix an extension $\operatorname{Spec}V\to S$ and state uniqueness of the compatible centre (unique centre on $X$ when $S$ is separated over $\operatorname{Spec}\Z$). Verified Hartshorne II Thms. 4.3, 4.7, Ex. 4.5. |
| `res:A.9.17` | `REVISED` | Checked against `P9_S1_c` (`res:P9.S1.R23.L4`--`L6`), `P13_S4_a` (`res:P13.S4.R15.L1`), and `P13_S4_c:183`. Found silent caller mismatch: `P13_S4_c:183` cites `res:A.9.17(c)` for a complete DVR being Nagata, whereas `(c)` only stated it for localisations of finitely generated $\Z$-algebras. Broadened `(c)` to state that fields, $\Z$, char-$0$ Dedekind domains, and complete Noetherian local rings (in particular complete DVRs) are Nagata and closed under finitely generated algebras and localisations. Also corrected proof citation from Matsumura *Commutative Ring Theory* §33 (wrong book/section) to Matsumura *Commutative Algebra* Ch. 12 §31 Thm. 72; verified Atiyah--Macdonald Prop. 6.9 and Hartshorne I Prop. 1.5. |
| `res:A.9.18` | `REVISED` | Checked against `P9_S6_c` (`res:P9.S6.R09.L7`, `res:P9.S6.R09.L10`, `res:P9.S6.R11.L7`), `P10_S3_b:97`, `P13_S4_a` (`res:P13.S4.R15.L8`), `P13_S4_c:185`, and `P13_S4_i:227`. Found silent caller mismatch: `P13_S4_i:227` cites `res:A.9.18(c)` for the Gauss-valuation DVR (and completion) at $(\varpi)$ of $O[[X]]$ (`GlobalTheory.T.exists_gaussPoint'`), whereas `(c)` only covered $O[t]_{(\varpi)}$. Appended the $O[[X]]_{(\varpi)}$ and $\varpi$-adic completion clause (valid for non-zero $\sum_{n\ge0}c_n X^n\in O[[X]]$) to `(c)`. |
| `res:A.9.19` | `EXACT` | Checked against `P13_S4_e:54` (`res:P13.S4.R03.L2`). Faithful flatness, compatibility with finite intersections of submodules, $A/I\xrightarrow{\sim}\widehat A/I\widehat A$ for $\mathfrak m$-primary $I$, and length preservation are all exact; Matsumura *CRT* Ch. 3 §§7--8 verified. |
| `res:A.9.20` | `EXACT` | Checked against `P13_S4_j:201` (`res:P13.S4.R43.L13`) and `P9_S8_d:297` (`res:P9.S8.R06c.L4`). Local criterion of flatness, f.g. flat over arbitrary local ring = free, complete Nakayama, and Miracle Flatness (Matsumura *CRT* Thms. 8.4, 23.1, both verified) all exact. |
| `res:A.9.21` | `EXACT` | Checked against `P9_S8_d:297` (`res:P9.S8.R06c.L4`). Injectivity of each $g\in G$, finite order of extensions in $\operatorname{Gal}(\operatorname{Frac}R/\operatorname{Frac}A)$ giving surjectivity on $R$, $R\cap\operatorname{Frac}A=A$ by faithful flatness of nonzero free $A$-module $R$, and trace identity are completely sound. |
| `res:A.9.22` | `EXACT` | Checked against `P9_S8_d:302` (`res:P9.S8.R06c.L4`). Independently verified Scheja--Storch/Tate Bezoutian construction over complete Noetherian local $A$ for finite free $B=A[[X_1,\dots,X_m]]/(f_1,\dots,f_m)$: exact sign $+1$ in $\operatorname{Tr}_{B/A}(g)=\tau(Jg)$ and divisibility consequence. |
| `res:A.9.23` | `REVISED` | Checked against `P13_S4_j:125,129,265,319` (`res:P13.S4.R43.L21`, `L33`, `L35`). Found silent caller mismatch: `P13_S4_j:319` invokes `res:A.9.23` for *formal smoothness* of a smooth ring map, whereas `(b)` only stated formal étaleness of an étale ring map. Extended `(b)` and proof to state smooth $\implies$ formally smooth alongside étale $\implies$ formally étale. |
| `res:A.9.24` | `REVISED` | Checked against `P9_S1_b:123` (`res:P9.S1.R16`), `P9_S1_c:302` (`res:P9.S1.R23.L7`), `P9_S7_c:53,55,68,70,226` (`res:P9.S7.R13.L1`, `L2`). Fixed mathematical imprecision in `(c)`: a cycle *class* $\alpha$ has no well-defined support $|\alpha|$; restated for a cycle class $\alpha$ on a closed subscheme $W\subseteq X$ in $A_*(|D|\cap|D'|\cap W)$ (Fulton §2.4), wrote $\mathcal S=\operatorname{Spec}O$ for a DVR $O$, and added $k\ge0$. |
| `res:A.9.25` | `REVISED` | Checked against `P9_S9_c:447` (`res:P9.S9.R10a.L5`) and `P9_S3_a:204` (`res:P9.S3.R05`). Explicitly verified $d=0$ cases (including non-geometrically-irreducible $Z_K$ and non-normal models), sign/transpose conventions, and unit-sphere shift $(H_{n-1}-H_{N-1})/2$. Fixed minor typo in proof: $C=gB_\sigma\to C=\sigma(g)B_\sigma$. |
| `res:A.9.26` | `EXACT` | Checked against `P9_S8_d` (`res:P9.S8.R06c.R1` and lemmas), `P13_S4_j` (`res:P13.S4.R43.L13`, `L33`, `L35`), `P10_S3_a`, `P9_S4_b`, `P9_S6_c`. Verified global $[N]^*L\cong L^{\otimes N^2}$ (valid globally because $L$ is rigidified along $e$), Weil pairing compatibility $e^L_{NM}(x,y)=e^L_N(Mx,y)$, cohomology & base change, fibrewise Lefschetz, and quotients over affine Noetherian base with relatively ample $L$. |
| `res:A.9.27` | `EXACT` | Checked against `P9_S4_b:397,429,520,544,583,611` (`res:P9.S4.R12.L2`, `L5`, `L10`) and `P10_S3_b:208`. Exact sequence $0\to H^1(A,\cO_A)\to\operatorname{Pic}(A_{R[\varepsilon]})\to\operatorname{Pic}(A)$, Čech computation on separated $A$ over affine $W=\operatorname{Spec}R$, and sign caveat match all callers. |
| `res:A.9.28` | `REVISED` | Checked against `P9_S7_a:610,627` (`res:P9.S7.R06.L8`), `P6_S9_a:320,606` (`res:P6.S9.R01`), `P9_S6_c:728-745`, and `P9_S4_b:218-222`. Specified that $H$ is $\C$-linear in the first variable (required for holomorphicity of $e_a(z)$ and cocycle law); added ampleness $\iff H>0$ and $[-1]^*L(H,\chi)\cong L(H,\chi^{-1})$ (so symmetry $\iff\chi(\Lambda)\subseteq\{\pm1\}$) to `(a)` to directly supply `P9_S4_b:218-222`; changed `(the Pfaffian of E|_\Lambda)` to `(the absolute value of the Pfaffian of E|_\Lambda)` in `(b)` since the Pfaffian depends on basis orientation up to sign. |
| `res:A.9.29` | `EXACT` | Checked against `P10_S3_a:127,139,153` (`res:P10.S3.R04.L2`), `P6_S4_a:357` (`res:P6.S4.R02a.L1`), `P13_S4_j:261`. Representability, cyclotomic morphism over $\Z[1/n]$, principal-polarisation $\leftrightarrow$ symmetric birigidified bundle dictionary, and odd-$n$ fibre over $\zeta\mapsto\zeta_n^2$ are exact. |
| `res:A.9.30` | `REVISED` | Checked against `P9_S4_b:9,659,664,827` (`res:P9.S4.R13`, `res:P9.S4.R09`, `rem:P9.S4.R13.ledger`) and Lean `exists_invariant_smoothProjFan_noSelfIntersections` / `exists_fine_invariant_fan`. Verified superadditivity ($\varphi\le\ell_\sigma$) matches `P9_S4_b:9`, and proved existence of a *rational* supporting form $\ell_\sigma\in B(X)^\vee\otimes\Q$ for every cone $\sigma\in\Sigma_X$ (including boundary faces). Revised `(iii)` to state $\ell_\sigma\in B(X)^\vee\otimes\Q$ (supplying `P9_S4_b:9`'s integral $N_0\ell_\sigma$) and clarify that maximal domains of linearity are the maximal cones of $\Sigma_X$. |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

### Task (ii) — `not_written` Proposals in `map_A9.json` (7 items)

1. **`P9_S6_d (pass 1) #1` & `P9_S6_d (pass 2) #1` — Complex uniformisation of unitary PEL moduli (`res:P9.S6.R12.L1`):** **Omission stands.** `res:P9.S6.R12.L1` is packaged in the paper's custom definitions (`Riemann lattices`, `fibre lattices`, level groups $\Gamma_k$, PEL hosts of `res:P9.S6.R01.D1`), already cites Shimura (1963), Deligne (Sém. Bourbaki 389, §4), Kottwitz (1992, §8), `res:A.9.7(d)`, and `res:A.4.4(c)`, and is proved from scratch in Lean (`SheetDecomposition.baseUnifEx2`).
2. **`P9_S7_d (pass 1) #2` & `P9_S7_d (pass 2) #2` — Complex uniformisation families (`res:P9.S7.R15.L7`, `GlobalTheory.familyUnif_of_laws`):** **Omission stands.** This exact family uniformisation is proved on the page in `P9_S6_c` (`res:P9.S6.R11.L9`, 7-step proof) from the classical single-variety inputs already in Appendix A (`res:A.9.7`, `res:A.9.26`, `res:A.9.28`, `res:A.9.15`, and newly appended `res:A.9.32`).
3. **`P9_S7_d (pass 1) #1` & `P9_S7_d (pass 2) #1` — Integral toroidal compactification at good primes (`res:P9.S7.R15` "Integral models", `GlobalTheory.T.good_reduction_dvr_model_exists`):** **Omission stands.** Inspected `P9_S7_d:677` and `good_reduction_dvr_model_exists`: the requested model is the formalization's semistable-reduction construction (`GlobalTheory.partI_of_semistableReduction`, abelian locus equal to $(X_o)_{F_{c_0}}$), distinct from the classical Faltings--Chai / Lan theorem already recorded in `res:A.9.8(b),(c)`.
4. **`P10_S3_c (pass 1) #1` — Prime-to-$p$ Hecke action on PEL moduli (`P10_S3_c`):** **Omission stands.** Inspected `P10_S3_c:16-18`: the prime-to-$p$ Hecke translate is constructed directly on the page from finite étale quotients (`res:A.9.26(e)`) and moduli representability (`res:A.9.9(a)`), using the paper's custom normalisation (`res:P10.S3.R01`, $\eta(N f_{Nk_0}(x))$ and $P^{\otimes k_0^2/c}$), and formalized from scratch (`UpperTheory.Gal.G3.pTransDeep`, `GlobalTheory.UPel.HT.Gen.HeckeGen.exists_gHeckeMap_finite_etale_surjective`).

### Task (ii) — Pass 3 `## APPENDIX A REQUESTS` from `P9_S6_c` (2 classical theorems)

1. **Converse Raynaud--Mumford semi-abelian uniformisation over complete DVRs (used in `res:P9.S6.R09.L11` Step 1, complementing `res:A.9.8(a)`):** **ADDED as `res:A.9.31`** (`\Origin{C}`, `\Lean{GlobalTheory.LN.uDvrSt_holds}`). Genuine classical theorem (Faltings--Chai, *Degeneration of Abelian Varieties*, Ch. II §§1--2, Ch. III §§6--7, Thm. 7.1 & Cor. 7.2, verified), not previously stated in Appendix A (`res:A.9.8(a)` only states the forward algebraisation direction). Citing file `P9_S6_c.tex` (`res:P9.S6.R09.L11`, lines 75 & 83) can cite `\cref{res:A.9.31}`.
2. **Biholomorphicity of injective holomorphic maps between equidimensional domains in $\C^d$ (used in `res:P9.S6.R11.L9` Step 5):** **ADDED as `res:A.9.32`** (`\Origin{C}`, `\Lean{GlobalTheory.InjHol.bijective_fderiv_of_injOn}`). Genuine classical theorem of several complex variables (Bochner--Martin, Ch. III; Narasimhan, Ch. 5; no unverified theorem numbers printed), not previously covered by `res:A.1.11` or `P15_S9`. Citing file `P9_S6_c.tex` (`res:P9.S6.R11.L9`, line 743) can cite `\cref{res:A.9.32}`.

### Task (iii) — `P6_S9_b` Pass 2 Proposals

None routed to `P15_S9`.

### Task (iv) — `## STATEMENTS TO REVIEW` from `citations_A9_A10.md`

1. **`res:A.9.2 (d)` (GAGA for proper schemes):** **REVISED.** Verified `GagaSections` in `GlobalTheory.CompanionTheory.Ar.Flat.gaga_rat` (proper smooth schemes, used in `res:P9.S6.R11.L12`, `res:P9.S7.R15.L7`, `res:P9.S7.R15`) and verified *SGA 1*, Exp. XII, §4, Thm. 4.4. Updated `(d)` to cover proper (in particular projective) $Y/\C$ and smooth proper (e.g. smooth projective) $Y/\C$, citing *SGA 1* Exp. XII §4 Thm. 4.4 alongside Serre (1956, Thm. 1).
2. **`res:A.9.8 (b)` (cross-reference to `res:A.9.29`):** **REVISED.** Added `\cref{res:A.9.29}` identifying $\mathcal A_{g,1,l}/\mathcal R_l$ as Mumford's fine moduli scheme.
3. **`res:A.10.3`:** Out of scope for `P15_S9` (belongs to Appendix A.10).
4. **`not_written` requests in `map_A9.json`:** Addressed in full under Task (ii) above; all 7 omissions stand.
5. **`res:A.9.11 (a)` (multiplicative absolute value notation):** **REVISED.** Verified `v : Valuation C NNReal` in `HodgeTateCokerSharp`; clarified in `res:A.9.11` that $v$ is a "multiplicative non-archimedean absolute value" to prevent confusion with the additive valuation of `res:A.10.12`.

## TASK (v): EXTRA UNCHECKED STATEMENTS

None routed to `P15_S9`.

## CHANGED OR ADDED RESULTS

res:A.9.2
res:A.9.8
res:A.9.11
res:A.9.16
res:A.9.17
res:A.9.18
res:A.9.23
res:A.9.24
res:A.9.25
res:A.9.28
res:A.9.30
res:A.9.31
res:A.9.32
