# Statement audit, batch P0_e (results changed or added by the closure edit of Part 0)

Files: `E:/Riemann Hypothesis/paper/tex/sections/P0_S2_a.tex`, `E:/Riemann Hypothesis/paper/tex/sections/P0_S2_b.tex`,
`E:/Riemann Hypothesis/paper/tex/sections/P15_S1.tex`.
Source of truth: the Lean archive `E:/Riemann Hypothesis/lean-archive/lean/src` (read with `rhq.py sig/src/file/sql`, `rhx.py find/users`).
Scope: only the results listed in `closure_P0.md` (section "Numbered results whose statement was changed or added") that lie in
these three files, as they stand after the closure edit. What exactly had changed was established by a word-level comparison of
the three files with the copies in `build/scratch_closure_P0/before/` (script `build/scratch_audit_P0_e/wdiff.py`); every changed
passage was then read against the Lean, and against the place in the paper to which it points.

Edited by this audit: `P0_S2_a.tex` (three sentences) and `P0_S2_b.tex` (one sentence). `P15_S1.tex` was not changed.
Copies of the two files as they were before this audit: `build/scratch_audit_P0_e/P0_S2_a.before_audit_e.tex`,
`build/scratch_audit_P0_e/P0_S2_b.before_audit_e.tex` (byte counts 65976 and 86275, equal to those of the files before the edits).

Builds after the edits:

```
python build_section.py sections/P0_S2_a.tex --name P0_S2_a_audit
OK  P0_S2_a_audit  pages=19   undefined references: 93  | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0
python build_section.py sections/P0_S2_b.tex --name P0_S2_b_audit
OK  P0_S2_b_audit  pages=24   undefined references: 147 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0
```

The undefined references are to labels of other files. Verdicts: EXACT, DEVIATION (differs, stays true), WRONG (false, ill-defined
at a point of its range, or not what Lean proves). No proof was touched and none became incomplete: nothing to report under
proof repair.

## Table

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P0.S2.R01, items (3), (4), sentence on Appendix B | `Formalism.HC.ZeroFreeAll` (with `ZeroFreeOn`, `PChar.ZeroFreeAbove`, `Deduction.ZeroFree`, `Deduction.CharFamily`) | EXACT | nothing. The exclusion of $s=1$ for the trivial character is a declared difference and is an equivalence, since Mathlib's $\zeta(1)\ne0$ | nothing |
| P0.S2.R01a, item (iv) and closing paragraph | `Formalism.BasicNotions.wj` (a list of conventions; evidence: `LevelStarExponents.sgS`, `ParameterChoice'.SgWin`, `ParameterChoice'`, `FamP.cLast`, `Inhab.FC.cLast`, `LogSmallConstantBounds.Par`, `Par.Hyp`) | EXACT | nothing; agrees with R04a (4), R04d, R04f (5), R04i (1) | nothing |
| P0.S2.R03, item (a6) | `Formalism.MainNotions.FamCore` (for (a6): `Formalism.BasicNotions.Host`, `Host.topPlaces`, `Host.thickPlaces`, `Host.IsThin`, `Formalism.FrobeniusOrbits.NoRel`, `Formalism.HC.Frame.dig`) | EXACT | nothing; the two "other forms" agree with Section 1 and with P2.S5.R05, and with the Lean | nothing |
| P0.S2.R04, preamble, level 2, (7e), level 11 | `UpperTheory.Top.designS` | DEVIATION | (7e): the hypothesis is named for the finite subgroups of $\mathrm{GL}_N(\mathbb Z)$; in Lean (`MinkDiv`, `MinkMult`) it is a statement on the finite subgroups of $\mathrm{GL}_n(\mathbb Q)$. Level 11: "These are the quantities that enter Link N" stood after a list that begins with the class of $p$ and the five ledger functions; the statement of Link N (`LinkN_at`, `etaSum`, `vvTerm`) contains only the twisted places of the support, their congruence lengths and the recorded lengths. Preamble and level 2: nothing | (7e): one parenthesis added giving the Lean form and why the two forms concern the same orders. Level 11: last sentence now reads "Of these, the twisted places, their congruence lengths and the recorded lengths enter the statement of Link N" |
| P0.S2.R04b, pointer for the Sha sum | `Formalism.BasicNotions.SizeData₂` (for the pointer: `Formalism.MainNotions.vvTerm`, `UpperTheory.Top.VVle`) | DEVIATION | the sum $\sum_\ell V_\ell\log\ell$ had no range, two lines after $V_\ell$ is defined for all $\ell\in\mathbb N$; in Lean and in the definition before P0.S1.R06 the sum is over the primes | "over the primes $\ell$" inserted |
| P0.S2.R04i, opening sentence | `Formalism.CohomologicalDescent.LogSmallConstantBounds.SizeData₂` | EXACT | nothing | nothing |
| P0.S2.R04i.rem | `Formalism.CohomologicalDescent.LogSmallConstantBounds.TotalElementary` (proved by `totalElementary_holds`) | EXACT | nothing | nothing |
| P0.S2.R05 | `Formalism.HN.slope` | EXACT | nothing (the differences from the Lean are the declared total conventions; the case stated is totally complex $\mathbb K$, good framed lattices) | nothing |
| P0.S2.R05.rem, part (ii) | `Formalism.BasicNotions.bridge_hn_mu` (concerns part (i); part (ii) has no Lean counterpart) | EXACT | nothing; the computation was redone and Bost's definitions were compared with the saved pages of the source | nothing |
| P0.S2.R06, remark text | none (a table of notation) | WRONG (a remark on notation; no mathematical statement is affected) | "in Part 0 these are:" presents the list of letters with a second meaning as complete. It is not: $\tau$ (declared in R04a in the same sentence as $t$) and the letters $x,\varepsilon,b,b',a,k,m,\eta,X_\flat$ of (H), (Z) and Theorem B (declared before P0.S1.R05) are missing | "these are" replaced by "these include"; the two declared cases added |
| P0.S2.R06, six changed rows | none; each row checked at its place of definition | EXACT | nothing | nothing |
| A.1.4 (origin mark F, head of proof, citation) | `Formalism.LFunctionChainParameters.ThickSetMeanBounds.AN.psi_le_three` (first root of the archive; (a) is Mathlib's `primorial_le_4_pow`) | EXACT; origin F correct | nothing | nothing |
| A.1.5 (origin mark R, head of proof, citations) and remark `rem:A15-compare` | `Formalism.HC.Landau.landau_entire` | EXACT; origin R correct | nothing | nothing |

Counted as numbered results (`res:` labels): 12 (the two rows for R06 are one result; `rem:A15-compare` is counted with A.1.5).
EXACT 9, DEVIATION 2, WRONG 1.

## Details for the DEVIATION and WRONG verdicts

### P0.S2.R04 (DEVIATION): (7e) and level 11

**(7e).** Printed: "Design existence is conditional on Minkowski's bound for the orders of finite subgroups of $\mathrm{GL}_N(\mathbb Z)$".
Lean:

```
theorem UpperTheory.Top.designS : ∀ (Q : Par → PtProp) (cT : ℝ → ℝ → ℝ) (la : ℝ) (G : FReq), 1 < la → DC.MinkDiv →
    KitCPW la (...) → DC.DesignChoices (DC.WithTw fun Fm => (∃ κ : Par, Link κ Fm ∧ DC.cls (Q κ) Fm) ∧ G.cls la Fm) 3 cT
def Formalism.MainNotions.MinkDiv : Prop := ∀ n : ℕ, MinkMult n (minkM n)
def Formalism.MainNotions.MinkMult (n M : ℕ) : Prop :=
  ∀ H : Subgroup (Matrix.GeneralLinearGroup (Fin n) ℚ), Finite H → Nat.card H ∣ M
def minkowskiM (N : ℕ) : ℕ := ∏ p ∈ (Finset.range (N + 2)).filter Nat.Prime, p ^ minkowskiExp N p
```

So the hypothesis is a divisibility statement for the finite subgroups of $\mathrm{GL}_n(\mathbb Q)$. The printed name is that of the
same classical theorem (a finite subgroup of $\mathrm{GL}_n(\mathbb Q)$ fixes a lattice and is conjugate into $\mathrm{GL}_n(\mathbb Z)$),
so the sentence stays true; Part XIV (remark `rem:P14.S3.R03.form`) already names the Lean form with $\mathbb Q$, while P0.S1.R11
writes $\mathbb Z$. Change: a parenthesis after the sentence states the Lean form (finite subgroups of $\mathrm{GL}_N(\mathbb Q)$, order
dividing an explicit integer that is a product of powers of the primes $p\le N+1$) and the reason why the two forms concern the same
orders. The exponents `minkowskiExp` were not unfolded, and the text does not describe them.

The rest of (7e) agrees with the proof body of `designS`: the family is `setTu Fm (cT eps 9)` with `Fm` from `exists_famP_of_kits`,
it is linked to `⟨eps, C, max c1 c1', max c2 c2', C5, c6, Cb⟩`, it is $\mathbf K$-large at `C.P.CF` (`setTu_large`), and
`1 ≤ C.P.CF`; the parameter is restricted by `min ε0 (1/53)` as level 3 says.

**Level 11.** Printed after the edit of the closure: a list (class of $p$; $\mathrm{gain}_j(w)$, $F_j(w)$, $E_{u,j}(w)$, $\tau(w)$,
$\mathrm{io}(w)$; the recorded lengths; twist tuples, indices $A_j(w)$, congruence lengths), followed by "These are the quantities
that enter Link N". Lean:

```
def LinkN_at {D : D7} (L : SizeData₂ D) (j : ℕ) (C : ℝ) : Prop :=
  Summable (vvTerm D) →
    etaSum L j ≤ (L.dZ0 j : ℝ) * (C * ((D.R.f : ℝ) * D.R.m * L.sc.b * L.sc.L ^ 2 + Real.log L.sc.x ^ 2 * L.Nc) + ∑' l, vvTerm D l)
def etaSum {D : D7} (L : SizeData₂ D) (j : ℕ) : ℝ :=
  ∑ w ∈ L.supp.filter (fun w => D.what₂.muAt w ≠ D.what₂.mu0), SizeData₂.lwP w * (D.what₂.places.ramIdx w : ℝ) * (D.what₂.etaJ j w : ℝ)
def vvTerm (D : D7) (l : ℕ) : ℝ :=
  if l.Prime then ((∑ e ∈ Finset.Ico 1 D.R.t, D.what₂.shaLen l e : ℚ) : ℝ) * Real.log l else 0
```

The class of $p$, the five ledger functions and the indices $A_j(w)$ do not occur in the statement of Link N. The blueprint
(hierarchy table, level 11) and the text before the closure edit attributed to Link N only the data "per prime $\ell$ and twisted
place". Change: "Of these, the twisted places, their congruence lengths and the recorded lengths enter the statement of Link N".
NOT CHECKED: whether the indices $A_j(w)$ are used inside the proof of Link N (Part XI); the new sentence does not depend on it.

Preamble and level 2 are unchanged in content: the record data (class, raw selection of bundles at every point with $x>x_{\mathfrak F}$,
$c_T$, $c_{30}$, $c_{Ic}$) are (D1) to (D5) of P14.S4.R06; $c_T(\varepsilon,y)=\max(11,16+3\max(5,y+1))$ is the function of
P14.S4.R15, so $c_T(\varepsilon,9)=46$; the description of P14.S4.R15 (a record from linked bundles, row statements and family-free
statements) agrees with its statement (BE3), (ROWS), (FF); bundles are the automorphic realisations (conventions of P14.S4.R06).

### P0.S2.R04b (DEVIATION): range of the Sha sum

Printed: "$V_\ell=\sum_{0<i<t}\mathrm{length}_\ell(i)\ (\ell\in\mathbb N)$" and then "the sum $\sum_\ell V_\ell\log\ell$ is the Sha sum
$V_E(t)$ defined before P0.S1.R06". In Lean (`vvTerm`, above) the term of a non-prime $l$ is $0$, the inner sum is over
`Finset.Ico 1 t`, that is $0<i<t$, and the recorded numbers `D.what₂.shaLen l e` are arbitrary rational numbers for every
$l\in\mathbb N$. In `UpperTheory.Top.VVle` the sum is over `Finset Nat.Primes`, and before P0.S1.R06 the Sha sum is defined as
"the sum running over all primes $\ell$". With $\ell$ read over $\mathbb N$, as in the display two lines above, the printed sum is a
different number. Change: "the sum $\sum_\ell V_\ell\log\ell$ over the primes $\ell$ is the Sha sum". The pointers (before
P0.S1.R06; P2.S5.R07a) are right.

### P0.S2.R06, remark text (WRONG): the list of letters with two meanings is not complete

Printed: "A few letters also have a second, local meaning, which is declared where it occurs; in Part 0 these are: $t$ ...; $u$ ...;
$o$ ...; $n$ ...; $b$ ...; $p$ ...; and the letters of a parameter list". Two declared cases of Part 0 are missing:

- $\tau$. P0.S2.R04a: "The letter $\tau$ denotes an element of $\Phi$; the operator cost $\tau(w)$ of Definition R04b is a function
  of the places $w$ of $\mathbb L$, and the two uses are told apart by the argument. Likewise the letter $t$ ...". The remark lists
  $t$ from this sentence and not $\tau$.
- The letters of Section 1. Before P0.S1.R05: "In (H), (Z) and Theorem B the letters $x$, $\varepsilon$, $b$, $b'$, $a$, $k$, $m$,
  $\eta$, $X_\flat$ denote arbitrary numbers subject only to the conditions stated; they are not assumed to be the sizes of a scale
  and the ranks that carry these names in §2."

There is no Lean counterpart; the standard is the text of Part 0 itself. Change: "these are" replaced by "these include", and the two
cases added with their places of declaration. With "include" the sentence makes no claim of completeness; further letters of Part 0
with a local second use (for instance $Y$ in (P55) and in (V2), $z$, $C$, $s$, $\mu$) were seen and are not listed. The other
assertions of the remark were checked and are right: $t$ (R04a), $u$ (Theorem B: classes $u\in A$), $o$ (`\ord` prints $o$; index
$n/n_0$ in R02 (2)), $n$ (R01 (2), (4)), $b$, $A$, $N$ in R05, $p$ in R04f (5) and at level (7b).

## Evidence for the EXACT verdicts

**P0.S2.R01 (3), (4).** `PChar.ZeroFreeAbove ψ θ := ∀ s, θ < s.re → LFunction ψ.χ s ≠ 0`; `ZeroFreeOn Q := ∀ ψ, Q ψ → ψ.ZeroFreeAbove (1/2)`;
`ZeroFreeAll := ZeroFreeOn fun _ => True`; `CharFamily` has `adm : ∀ i, N i = 1 ∨ χ i ≠ 1` and positive weights; `ZeroFree F θ := ∀ i s, θ < s.re → LFunction (F.χ i) s ≠ 0`.
The printed predicates exclude $s=1$ for the trivial character and say so; the two forms are equivalent because the library value of
$\zeta(1)$ is not $0$ (`charFamily_LFunction_ne_zero_of_one_le_re` uses `riemannZeta_ne_zero_of_one_le_re hs` with `hs : 1 ≤ s.re`
only). The pointers are right: P1.S1.R02 defines "zero-free to the right of $\theta$" with the clause "$\xi\ne1$ or $s\ne1$";
P1.S2.R03 is the lemma on weighted families; P0.S1.R01 is the Main Theorem. In (4) the positive part is defined as in the macro
`\pos`; the list of total conventions of the library is correct; the two conventions quoted from Part III are in `P3_S3.tex`.

**P0.S2.R01a (iv), closing paragraph.** `sgS D := D.what₂.Dstar / (∑ u, (D.duS u : ℝ))` with `duS : ℕ`: the only quotient of the
records of a point whose denominator can vanish; R04a (4) states its value $0$ in that case. `SgWin P C0 := x^(-CF)/C0^2 ≤ sgS ∧ sgS ≤ x^(-CF)`
for every real `C0`; R04d defines the window for $C_0\ne0$ and records the Lean reading, and (iv) now says the same. All 23 constants
of `ParameterChoice'` carry a field `_pos`. `FamP.cLast` and `Inhab.FC.cLast` contain `cLL⁻¹`. `Par` has no conditions; `Par.Hyp`
consists of the twelve basic conditions and the two inequalities with $\ell^*$, as R04i (1) says. The denominators of R04a to R04h
were gone through once more: no further exception.

**P0.S2.R03 (a6).** `Host`: `TT : Finset R.A`, `T2 : Finset ℕ`, `u0 : R.A`, `Lw : ℕ`, `two_le_Lw`, `second_set_range : ∀ s ∈ T2, 4 * Lw * s < R.n0`,
`second_set_no_relation : NoRel T2 Lw`, `CT2 : ℝ`; `NoRel` is the printed condition with $(i,j)=(l,l')$; `thickPlaces := T2.image (fun s => R.tau2 (R.dig s + u0))`,
`dig s := s • a0`. The first other form: Section 1 has $\mathcal T_2\subseteq A_0$ and "the places thick at $u$ are $\tau_2(s+u)$";
in Lean the passage is `def T2 : Finset M.e.A := (Fm.D x M.i0).host.T2.image M.e.dig` and `IsThickAt T2 u0 ρ := ρ ∈ T2.image (fun t => thickPl (t + u0))`.
The second: P2.S5.R05 defines $\mathcal T_2=\{za_0+v_0\}\subseteq v_0+A_0$ and the thick places as $\tau_2(\mathcal T_2)$ (the base class
is written $v_0$ there).

**P0.S2.R04i, opening sentence; P0.S2.R04i.rem.**
```
def TotalElementary : Prop := PrimeCountingBound → ∀ P : Par, P.Hyp → P.Large → ∀ (ι : Type) [Fintype ι] (D : SizeData₂ ι),
  D.Inputs P → D.NoWindow P → ∀ Q : Finset ℕ, (∀ l ∈ Q, l.Prime) →
    ∑ l ∈ Q, (D.J l : ℝ) * Real.log (l : ℝ) ≤ totalBound P D.T2.card (30 * (P.m : ℝ) * P.b * P.L ^ 2)
def totalBound (P : Par) (T : ℕ) (X : ℝ) : ℝ := (T : ℝ) * (X + 2 * (P.k : ℝ) * (P.S + 1) * (P.L + 2))
    + 1.3 * (P.f : ℝ) * (P.Nr : ℝ) ^ 2 * P.b' + (P.S + P.η + (P.t : ℝ) + 2 * (P.kmax : ℝ) + 6) * (P.f : ℝ) * (P.Nr : ℝ) ^ 2 * P.L
def PrimeCountingBound : Prop := ∀ y : ℝ, 1 < y → ((pr y).card : ℝ) < 1.26 * y / Real.log y      -- pr y = primes in range (⌊y⌋₊ + 1)
theorem totalElementary_holds : TotalElementary
```
The display, the hypotheses and their order agree. `totalElementary_holds` is the last name of the Lean line; its only user is
`Formalism.CohomologicalDescent.E.recursion_sum_exceptional` ("whose formal proof rests on the present estimate"); the bound is
proved in the archive (`prime_count_bound`, `prime_count_bound_rs`, used by `GlobalTheory.sum_exponent_log_le_of_cut`). Part XIII:
`P13_S4_g.tex` has the lemma "Sum of the recorded exponents" (P13.S4.R47.L7), which uses "the recursion sum", and its Ledger remark
lists "the recursion sum and the tail bound" as entry (3); P13.S4.R07 is the exponent statement. Rosser and Schoenfeld, Corollary 1,
(3.6): confirmed in the saved copy of the paper (`build/scratch_closure_P0/web_rs/rs1962.pdf`, text of p. 69: "(3.6) $\pi(x)<1.25506\,x/\log x$ for $1<x$").
Both namespaces have a record named `SizeData₂`, as the opening sentence of R04i says.

**P0.S2.R05.** `HLat` (space, basis, `X : InfinitePlace K → Matrix ι ι ℂ`, `L : Submodule (𝓞 K) V`), `Good` (`IsUnit det`, `FG`, `span K L = ⊤`);
`vecAt b v x i = v.embedding (b.repr x i)`, `fcoord = (X v)⁻¹ *ᵥ vecAt`, `realize` (real and imaginary parts, in the Euclidean space on
`InfinitePlace K × ι × Fin 2`); `covol` (square root of the Gram determinant if discrete, else 0), `deg = -log covol`, `rk = finrank ℤ`,
`F.slope = deg / rk`; `HN.slope ρ N = F.slope (zl ρ N)`; `muDef = 2 * slope - log 2 + logDisc K / finrank ℚ K`; `muMax = sSup {slope ρ N | N ≤ L, N ≠ ⊥}`;
`muMin = sInf {F.slope (F.quot (zl ρ L) (zl ρ N)) | IsSat ρ L N, N ≠ L}`, `IsSaturated L N := N ≤ L ∧ ∀ x ∈ L, x ∈ span ℝ N → x ∈ N`,
`quot` = image under the orthogonal projection to `(span ℝ N)ᗮ`; `ht = 2^(nPl K * rkK L) * |discr K|^(-(rkK L)/2) * covol`, `lcv = (2 / finrank ℚ K) * log ht`;
`htMap = (1 / nPl K) * ∑ v, log (opNormAt ^ 2)`, `opNormAt = ‖(X' v)⁻¹ * [φ].map v.embedding * X v‖`. All printed formulas agree for totally
complex $\mathbb K$ (`nPl K` $=r_2$). The claims that the two sets of slopes are non-empty and bounded were checked by hand
(Minkowski's bound for a subgroup of rank $j$; finitely many ranks). The two pointers (A.3.2; "all Parts of the full paper") are as
in the blueprint entry A.3.2.

**P0.S2.R05.rem (ii).** With the Euclidean structure of Arakelov theory equal to twice that of $\rho$: $\mathrm{covol}'=2^{n\,\mathrm{rk}/2}\mathrm{covol}(\rho N)$;
$\widehat{\deg}=-\log\mathrm{covol}'+\tfrac{\mathrm{rk}}2\log|d|$ (checked on $\mathcal O^{\mathrm{rk}-1}\oplus\mathfrak a$: both sides are $-\log N\mathfrak a$);
dividing by $n\,\mathrm{rk}$ gives $\widehat\mu=\mathrm{slope}-\tfrac12\log2+\log|d|/(2n)=\tfrac12\mu$; $\mu(\mathcal O_{\mathbb K})=0$ with
$\mathrm{covol}(\rho\mathcal O_{\mathbb K})=2^{-r_2}|d|^{1/2}$. Bost's definitions were compared with the saved images of pp. 146 and 147
of the cited text (`build/scratch_closure_P0/bost_img/`): the degree of a hermitian line bundle is $\log\#(E/\mathcal O_Ks)-\sum_{\sigma:K\to\mathbb C}\log\|s\|_\sigma$,
the degree of $\overline E$ is that of $\det\overline E$, and $\widehat\mu(\overline E)=([K:\mathbb Q]\,\mathrm{rg}\,E)^{-1}\widehat{\deg}\,\overline E$. They agree with the text.

**P0.S2.R06, the six rows.**
1. $K_o(\psi)$: the row has the sum over $\xi\ne1$ and points to R04, level 1, which has the same sum with the Lean reading; Part I
   (`P1_S5.tex`) has $K_o=K_o(\psi)=\sum_{\xi\in\Lambda_\psi,\ \xi\ne1}|L'/L(1,\xi)|$.
2. $\nu$: an integer $\ge0$ of a frame (R02 (2)); `fieldChi` gives `φ.e = e ∧ φ.ord = c * 2 ^ e` with `1 ≤ c`, for `e ≥ e0`; with the
   window of explicit ranks for $n$ this is the inequality of the row, stated after P0.S1.R07 as read from the formal proof.
3. $g_0,g_1$; $p_{de},p'_{de}$; $q_0$: R03 (a4); $q_0$ in R04h (2) and in (G4) of P2.S5.R05a.
4. $d_u$, $D^*$, $D_{\mathrm{all}}$, $\delta$, $s_g$; $D_\Gamma(u)$: as in R04a (4); Lean `duS u = finrank ℂ (D.mem u).A.Mu0`, `ColumnsAtT.Dstar`, `sgS`.
   The row gives $s_g$ without the convention for a vanishing denominator, which is in R04a (4), the place it points to.
5. The Sha group and the Sha sum: as before P0.S1.R06; Lean `LData` (`S` = the places above $l$, `GS Ω S`, character `chi ^ (-e)` on $\mathbb Q_l/\mathbb Z_l$), `Sha`, `shaLen`.
6. $\mathrm{rc}$: defined in the passage before P0.S1.R09 as an admissible local map.

**A.1.4.** Lean: `psi_le_three {y} (hy : 0 ≤ y) : Chebyshev.psi y ≤ 3 * y`; `mertens_upper (k) (hk : 1 ≤ k) : A k ≤ log k + (log 4 + 4)`,
`mertens_lower : log k - 1 ≤ A k`, `A k = ∑ n ∈ Ioc 0 k, Λ n / n`; `PrimeLogSum : ∀ Y, 1 ≤ Y → ∀ s : Finset ℕ, (∀ p ∈ s, p.Prime ∧ p ≤ Y) → ∑ p ∈ s, log p / p ≤ log Y + log 4`;
`Places.mertens (y) (hy : 1 ≤ y) : ∑ p ∈ (range ⌈y⌉₊).filter Nat.Prime, log p / p ≤ 2 * log y` (the primes $p<y$). The four parts are
these statements. Origin F by rule W4 (CLASSICAL-VARIANT in mode prove; statement and proof follow the formalization): the printed
proof of (d) is the Lean proof of `sum_primesLE_log_div_le`, `prime_log_sum_bound` and `Places.mertens` step by step (the case $y<4$ is
done there by cases $\lceil y\rceil-1\in\{0,1,2,3\}$, in the text by "each term is at most $\tfrac12\log y$"); (b) is the Lean proof of
`psi_le_three`, with Mathlib's `Chebyshev.psi_le` written out and the same last step ($\log\sqrt y\le\sqrt y/e$, $\log4+4/e<3$); in
(c) the Lean proof calls Mathlib's `Chebyshev.psi_le_const_mul_self` where the text uses (b); (a) is Mathlib's `primorial_le_4_pow`,
written out. The sentence at the head of the proof says exactly this. Rosser and Schoenfeld, Theorem 12, (3.35), "$\psi(x)<1.03883\,x$
for $0<x$": confirmed in the saved copy.

**A.1.5 and `rem:A15-compare`.** Part (b) is `landau_entire` (first root): `P` differentiable on $\mathbb C$, `P s ≠ 0` for `1 ≤ s.re`,
`AP P a b 1 = 0` with `AP P a b s = deriv P s - (a + b * s) * P s`, `H` measurable and `0 ≤ H x` for `1 ≤ x`, integrability for every
real `σ > 1`, `0 < θ < 1`, `C` real, the identity for `1 < s.re`; conclusion `∀ s, θ < s.re → P s ≠ 0`. Part (a) is `LandauEq`
(proved by `landauEq`): `a < b`, `AEStronglyMeasurable H` on `Ioi 1`, `0 ≤ H x` for `1 < x`, integrability for `σ > b`, `Φ : ℂ → ℂ`
analytic at every `s` with `b < s.re` and at every real `σ` with `a < σ ≤ b`, equal to the integral for `b < s.re`; conclusion for every
real `σ > a`: integrability and `Φ σ =` the integral. Hypotheses, quantifiers and ranges agree. Origin R by rule W4: the printed proof
of (a) is a reduction to the cited theorem (checked: it is correct as a reduction), while Lean proves (a) inside the archive
(`landauEq` from `landauLemma_of mellinDeriv` and the identity theorem); the printed proof of (b) follows `landau_entire` step by
step (`lan`, `hreal`, the identity `P' = qP` on $\{\mathrm{Re}\,s>\theta\}$, `logDerivZeroFree`). The sentence at the head of the
proof says this. The remark is right: in the sections present, A.1.5 is cited only in remarks (`P1_S3.tex`, after P1.S3.R13;
`P0_S1.tex`), and P1.S3.R16 (c) is Theorem A.

## NOT CHECKED

- Widder, *The Laplace Transform*, Chapter II, §5, Theorem 5b (cited in A.1.5): not compared with the source; no copy was available.
  Landau 1905: of the saved scan only p. 535 was looked at (it has the hypothesis "$a_n>0$ for $n\ge m$" for power series); the
  description of §2 in the text was not compared further.
- Whether the indices $A_j(w)$ of level 11 are used in the proof of Link N (see above).
- The exponents of Minkowski's number (`minkowskiExp`) were not unfolded.
- Mathlib is not part of the archive, so the statements of its lemmas were not read. For `primorial_le_4_pow`,
  `Chebyshev.psi_le_const_mul_self` and `riemannZeta_ne_zero_of_one_le_re` the statement is fixed by the typed `have` or goal at
  the place of use. For `Chebyshev.psi_le` (used in `psi_le_three` as `Chebyshev.psi_le h1'` with `h1' : 1 ≤ y`) the form
  $\psi(y)\le y\log4+2\sqrt y\log y$ is INFERRED from the arithmetic that follows it in the Lean proof; the printed proof of
  A.1.4 (b) proves this inequality itself, so nothing in the text depends on the inference.
- P0.S2.R04, level 2, "do not depend on $\psi$", and the unnumbered paragraph after R04i (the dictionary for Part XIII): unchanged
  by the closure edit in content and not re-audited here.
- In R04i.rem the Lean statement of `recursion_sum_exceptional` was not unfolded; that it uses `totalElementary_holds` comes from
  the index of users.
