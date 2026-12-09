# Stage D Appendix A Audit: `P15_S4` (Appendix A.4)

## SUMMARY

- **Target file:** `E:/Riemann Hypothesis/paper/tex/sections/P15_S4.tex` (`res:A.4.1`–`res:A.4.46`).
- **Scope audited:** All 33 entries added on 2 Dec 2026 (`res:A.4.14`–`res:A.4.46`) plus `res:A.4.6` (and cross-checks of `res:A.4.3`, `res:A.4.5`) under `## STATEMENTS TO REVIEW` from `citations_A4.md`. Every listed Lean root was checked via `rhq.py sig`/`src`, and every citation to `res:A.4.14`–`res:A.4.46` across `paper/tex/sections/*.tex` was inspected (`build/scratch_stageD_P15_S4/all_citations_A4_14_46.txt`).
- **Outcome:** 34 entries audited (33 Task (i) + `res:A.4.6` Task (iv)); **27 `EXACT`**, **7 `REVISED`** (`res:A.4.6`, `res:A.4.18`, `res:A.4.25`, `res:A.4.33`, `res:A.4.36`, `res:A.4.43`, `res:A.4.46`); **0 entries added**; **0 not checked**. All 46 existing `\label`, `\Origin`, and `\Lean` lines remain intact in their original order.
- **Compile check:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S4.tex" --name P15_S4_stD` — **OK** (23 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 0 non-ASCII characters in `P15_S4.tex`, 11 expected cross-section undefined references to A.5/A.10/A.11/A.12).

## TASK (i): 2-DEC ENTRIES AUDIT

| Label | Verdict | Citing check & notes |
|---|---|---|
| `res:A.4.14` | `EXACT` | Mathematically exact (parts (a)–(e), char equality in (c) forced by $\varphi\colon k\to k'$). Checked all 15 citations across `P6_S2`, `P7_S5_e`, `P14_S2_c`, `P14_S2_d`, `P14_S2_e`, `P14_S2_f` and all 5 Lean roots; full match. |
| `res:A.4.15` | `EXACT` | Mathematically exact (including non-discrete ultrametric, archimedean, trivial, and inseparable cases; continuity hypothesis in (a) prevents wild extensions). Checked `P7_S7_j.tex:389` (a, b) and `P15_S12.tex:92` (a); full match. |
| `res:A.4.16` | `EXACT` | Exact statement of Hensel's lemma for simple roots over a complete DVR. Checked `P10_S6_c.tex:39`, `P10_S7_d.tex:336`, `P14_S7_a.tex:410`, `P6_S9_c.tex:350`; all apply to complete DVRs with $g(a_0)\in\mathfrak m$, $g'(a_0)\in\cO^\times$. |
| `res:A.4.17` | `EXACT` | Exact (including $L=0$; $B_i$ non-field Dedekind domain, localisation at maximal ideals gives DVRs). Checked `P13_S4_a.tex:61,380` and `PublishedIntClos`; full match. |
| `res:A.4.18` | `REVISED` | Statement (a)–(b) exact and matches `P9_S8_d.tex:235` and `PlaceIdemSt`. Fixed proof of (b): distinguished the rational prime $p_0\in\mathfrak P\cap\Z$ from the prime $p$ of (a), and handled $\operatorname{char} k>0$ explicitly. |
| `res:A.4.19` | `EXACT` | Exact signs and normalisations ($\operatorname{mod}_{F_v}(a)=Nv^{-v(a)}$, $\operatorname{mod}_{F_\infty}(a)=\abs{N_{F/\Q}(a)}$, product formula, weak approximation). Checked `P13_S4_a.tex:532,536`, `P13_S5_b.tex:170`, `P14_S2_c.tex:111,235,266,348` and all 3 Lean roots. |
| `res:A.4.20` | `EXACT` | Re-verified (a), (b) ($v_{\mathfrak P}(\mathfrak D_L)[L:\Q]=\mathsf a\,v_{\mathfrak P}(\ell)$), and (c) ($e-1\le v_\lambda(\mathfrak D_{L/K})\le e-1+v_\lambda(e)$, yielding $v_\lambda(\mathfrak D_{L/K})\le e_0^2-1<e_0^2+1$). Checked `P13_S4_a.tex:536`, `P14_S2_h.tex:49`, `P8_S5_a.tex:347`, `P9_S8_d.tex:233` and all 3 Lean roots. |
| `res:A.4.21` | `EXACT` | Exact ($I(\mathfrak P/\mathfrak p)\subseteq D(\mathfrak P/\mathfrak p)$ automatic, $\abs{I}=e$). Checked `P7_S5_d.tex:623`; exact match. |
| `res:A.4.22` | `EXACT` | Re-verified: every $A$-algebra endomorphism of $R$ is injective, $r$ distinct ones extend to $\Gal(L/K)$ (automatically a group), and $R$ free of positive rank over $A$ forces $R\cap K=A$ (faithful flatness). Checked `P9_S8_d.tex:297` and Lean root. |
| `res:A.4.23` | `EXACT` | Re-verified index $4q^{v_K(2)}=4\abs{2}_K^{-1}$ for both odd and even residue characteristics ($p=2$: $[\Z:2\Z]\cdot[U_1:U_1^2]=2\cdot 2 q^{v_K(2)}$). Checked `P6_S8_c.tex:74`; exact match. |
| `res:A.4.24` | `EXACT` | Exact (quaternion left-multiplication matrix $A$ satisfies $A^{\mathrm T}A=\alpha 1_4$). Checked `P14_S2_c.tex:474` and `FourCopiesIso.nonempty_isoKG`. |
| `res:A.4.25` | `REVISED` | Verified (a) independence of $\theta_n$ from $\varpi$ and $\pi$, (b) factorisation even for abstract homomorphisms to arbitrary groups (every element of pro-$p$ $P$ is a $(q-1)$-th power), and (c) splitting of $D_B/P_\ell\cong\Zl\rtimes\widehat\Z$ for every arithmetic Frobenius lift $\phi$. Added the explicit conjugation relation $\phi\gamma\phi^{-1}\equiv\gamma^q\pmod P$ to part (a) so `P11_S5_d.tex:555` and `P10_S1.tex:188` are directly covered; checked all 10 citations across `P10_S1`, `P11_S4_a`, `P11_S5_d`, `P14_S2_a`, `P14_S2_d`, `P14_S2_e` and all 5 Lean roots. |
| `res:A.4.26` | `EXACT` | Exact ($\operatorname{Frac}\cO$ has char $0$ via $e$; minimal polynomial of a primitive element splits over $K_{0,\mathfrak p_0}^{\mathrm{unr}}\subseteq\operatorname{Frac}\cO$). Checked `P14_S2_h.tex:33` and Lean root. |
| `res:A.4.27` | `EXACT` | Exact with narrow ray class fields of `res:A.4.1`~(c) (crucial for (a) when $K_0$ has real places, and re-verified (b) via $\cO_{K_0}^\times=\{\pm1\}$ and $2\notin q\cO_{K_0}$). Checked `P14_S2_h.tex:28,33` and all 3 Lean roots. |
| `res:A.4.28` | `EXACT` | Exact conductor--discriminant formula and tower bound $N(N\cO_E)^{[M:E]}=N^{[M:\Q]}$. Checked `P14_S2_j.tex:170` and `ray_qb`. |
| `res:A.4.29` | `EXACT` | Exact (covers $r=0$ and $n=1$; $v_{\mathfrak P}(a_i)\equiv 0\pmod n$ gives unramifiedness away from $n d_E$). Checked `P14_S2_j.tex:173` and `prime_dvd_discr_iSup_kPsi`. |
| `res:A.4.30` | `EXACT` | Exact Bauer's theorem ($R/K$ Galois, $M/K$ arbitrary finite). Checked `P14_S2_d.tex:124,242` and `Bauer.le_of_finite_split_not_split`. |
| `res:A.4.31` | `EXACT` | Exact (non-unitary $\nu$ forced unitary via $\abs{\nu}=\abs{\cdot}_{\A}^{s_0}$; two distinct degree-1 primes force $\tau_0=0$; CM degree-1 unramified primes split over $\Ep$). Checked `P14_S2_m.tex:266` and both Lean roots. |
| `res:A.4.32` | `EXACT` | Exact (finite image on $\prod_w\cO_{E_w}^\times$ + finite ray class group gives values in a finite extension of the Galois closure of $E$). Checked `P13_S5_b.tex:409` and both Lean roots. |
| `res:A.4.33` | `REVISED` | Statement exact (checked signs $Y_\infty(p)=p^{-1}\implies Y(\varpi_w)=p\chi(p)^{-1}$, $A\cap U=\{\pm1\}$ for $N\ge 3$, and necessity of $\ell\nmid d_K$ for $K=\Q(\sqrt{-3}),\ell=3$). Clarified proof phrasing: "of order whose prime factors divide $\abs{\cO_K^\times}$" (instead of "divisible only by $2$ and by $\abs{\cO_K^\times}$"). Verified `res:P12.S8.R40.L12` (`P12_S8_h.tex:211,225`) and `res:P12.S8.R40.L4` (`P12_S8_h.tex:243`) both carry $\ell\nmid d_{K'}$ and $\ell$ odd. |
| `res:A.4.34` | `EXACT` | Exact ($\mathsf n\ne 0$ eliminates polar terms in Hecke's integral representation). Checked `P13_S5_c.tex:136,140,349`, `P6_S7_a.tex:151,167`, and both Lean roots. |
| `res:A.4.35` | `EXACT` | Exact ($K\ne\Q(i),\Q(\sqrt{-3})$ ensures $g_2,g_3\ne 0$ for every lattice with $\End=\cO_K$; scaling invariance reduces to fractional $\cO_K$-ideals). Checked `P13_S4_i.tex:334` and `weberIn_of_containsRayField`. |
| `res:A.4.36` | `REVISED` | Parts (b) and (c) exact (non-degeneracy of $\operatorname{tr}(y\beta)$ on $\mathrm{Herm}_n(E)$ verified). Expanded part (a) and proof with: the conjugate standard character $\overline\psi$ (matching Lean's `stdChar` and `P8_S5_a.tex:373`), the additive product formula $\prod_v\psi_v(z)=\psi_\infty(z)^{-1}$ cited at `P8_S5_a.tex:373`, and the local different conductor property $\psi_v(\xi\cO_{F_v})=\{1\}\iff\xi\in\mathfrak D_{F/\Q,v}^{-1}$ (`GlobalTheory.HeckeEps.psiAt_conductor`, Task (iv) item 1(ii)). Checked `P14_S2_c.tex:264,313,348`, `P4_S3_b.tex:1182`, `P8_S5_a.tex:373`. |
| `res:A.4.37` | `EXACT` | Exact (re-verified integrality at unramified places via $\varpi_v\in F_v$ fixed by conjugation, and at split places via $(a,1)$). Checked `P6_S7_c.tex:694,1250` and `exists_isDetRoot`. |
| `res:A.4.38` | `EXACT` | Exact, including a full verification of the split case $R=K\times K$ even for degenerate/isotropic free submodules $U\subseteq W$. Checked all 9 citations across `P6_S6_c`, `P8_S5_a`, `P8_S5_b`, `P8_S5_c` and both Lean roots. |
| `res:A.4.39` | `EXACT` | Exact Sylvester's law of inertia bound. Checked `P8_S5_a.tex:107` and `card_le_of_negFamily`. |
| `res:A.4.40` | `EXACT` | Re-verified every part (a)–(e) in both unramified (including residue char $2$: $\operatorname{Tr}\colon\cO_v\to\cO_{F_v}$ and $N\colon\cO_v^\times\to\cO_{F_v}^\times$ surjective, unit $\delta_v=\alpha-\bar\alpha$ with $\overline{\delta_v}=-\delta_v$ exists even in residue char $2$) and split cases, plus global localisation in (d). Checked all 27 citations across `P4_S4`, `P5_S3`, `P6_S7_c`, `P7_S5_f`, `P8_S5_a`, `P8_S5_b`, `P8_S5_g`, `P8_S6_a`, `P9_S6_d`, `P9_S7_b`, `P13_S5_b`, `P14_S2_g` and all 8 Lean roots. |
| `res:A.4.41` | `EXACT` | Exact ($N=2$ gives $\SU(J)(F)\cong\SL_2(F)$; $N\ge 3$ char $0$ isotropic $\SU$ satisfies Kneser--Tits; $\exp(\frac1n\log u)\in\SU(J)(F)$ verified directly). Checked `P9_S6_d.tex:578` and `PositivityTheory.EqVol.divisible`. |
| `res:A.4.42` | `EXACT` | Exact (char $0$ unipotent groups are split iterated extensions of $\mathbb G_a$, $H^1(F',N')=1$). Checked all 7 citations across `P4_S7_a`, `P6_S8_c`, `P8_S5_a`, `P13_S5_b`. |
| `res:A.4.43` | `REVISED` | Statement (a)–(b) exact (checked that $\Hom(L,K)$ is conjugation-stable inside $\Hom(L,\overline K)$, so any $(B_\sigma)_{\sigma\in\Hom(L,K)}$ extends by $1_n$ to $G(\overline K)$; also $n=0$ and $\Hom(L,K)=\emptyset$). Fixed proof typo `$\Ep$` $\to$ "the maximal totally real subfield $L^+$ of $L$". Checked `P14_S2_d.tex:328`, `P14_S2_e.tex:216` and both Lean roots. |
| `res:A.4.44` | `EXACT` | Exact over any field (and proof notes the formalisation proves it over every commutative local ring). Checked `P11_S4_a.tex:148` and both Lean roots. |
| `res:A.4.45` | `EXACT` | Exact (including $r=0$ under the stated definition). Checked `P11_S4_a.tex:413`, `P11_S5_c.tex:517`, `P14_S2_f.tex:242` and Lean root. |
| `res:A.4.46` | `REVISED` | Generalised $A$ from a complete local noetherian ring to any commutative local ring (encompassing both complete local noetherian rings and arbitrary DVRs, matching `P11_S4_a.tex:421`, `P11_S4_b.tex:57`, and Lean's `exists_conj_of_trace_eq_residually_absIrreducible_DVR`), and verified and recorded the direct proof via linear independence of traces of simple modules, `res:A.4.45`, Nakayama's lemma, and local Skolem--Noether. |

## TASK (ii)-(iv): PROPOSALS & STATEMENTS TO REVIEW

- **`not_written` in `map_A4.json` (Task (ii)):** None.
- **Pass 3 `## APPENDIX A REQUESTS` routed to A.4 (Task (ii)):** None.
- **`P6_S9_b` Pass 2 proposals routed to A.4 (Task (iii)):** None.
- **`## STATEMENTS TO REVIEW` from `citations_A4.md` (Task (iv)):**
  1. **`res:A.4.6` and missing entry (`P13_S5_a`, passes 1 & 2):**
     - **(i) Hecke's weight-two Eisenstein series:** Already merged on 2 Dec 2026 as `res:A.12.15` in `P15_S12.tex` and cited in `res:P13.S5.R05.L6` (confirmed in `P13_S5_a.closure.md` Pass 3 and directly in `P15_S12.tex:203-211`). Not duplicated in `P15_S4.tex`.
     - **(ii) Conductor of the standard additive character (`GlobalTheory.HeckeEps.psiAt_conductor`):** Verified in `HeckeTateFunctionalEquationCM.lean:59-70` and `DualLatticeDifferentIndex.lean:132-152`. Added the exact statement $\psi_v(\xi\cO_{F_v})=\{1\}\iff\xi\in\mathfrak D_{F/\Q,v}^{-1}$ (i.e.\ $v(\xi)\ge-v(\mathfrak D_F)$) to `res:A.4.36`~(a) (with proof) and cross-referenced it inside `res:A.4.6`~(b) where $\psi_w$ and $D_w=v_w(\mathfrak d_{E/\Q})$ appear (`res:A.4.6` marked `REVISED`).
  2. **`res:A.4.3` (`P9_S6_d` & `P9_S7_b`):** Served by `res:A.4.40`. Verified that `P9_S6_d.tex:606` and `P9_S7_b.tex:99,191` already cite `res:A.4.40` (parts (c)–(e)). `res:A.4.3` stands untouched.
  3. **`res:A.4.5` (`P13_S4_i`):** Served by `res:A.4.35`. Verified that `res:P13.S4.R10a.L9` (`P13_S4_i.tex:334`) already cites `res:A.4.35`. `res:A.4.5` stands untouched.
  4. **`res:A.4.33` ($\ell\nmid d_{K'}$ check):** Verified that `res:P12.S8.R40.L12` (`P12_S8_h.tex:211`, Step 1 `P12_S8_h.tex:225`) and its caller `res:P12.S8.R40.L4` (`P12_S8_h.tex:243`) already carry the explicit hypothesis $\ell\nmid d_{K'}$ and $\ell$ odd.
  5. **Requests of `P6_S2` and `P14_S2_e`:** Verified that `P6_S2.tex:408,412` and `P14_S2_e.tex:97,123,216,319` already cite `res:A.4.14`, `res:A.4.25`, and `res:A.4.43`.

## TASK (v): EXTRA UNCHECKED STATEMENTS

None routed to `P15_S4`.

## CHANGED OR ADDED RESULTS

res:A.4.6
res:A.4.18
res:A.4.25
res:A.4.33
res:A.4.36
res:A.4.43
res:A.4.46
