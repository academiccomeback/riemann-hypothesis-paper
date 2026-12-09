# Closure report: P9_S1_c (Part IX, Section 1, chunk 3)

Ledger remarks: 1 before, 0 after. Build `P9_S1_c_close`: 28 pages (was 21), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 5pt). All undefined references are to labels of other files that are in the label index (`res:A.9.5`, `res:P9.S1.R01`, `R01.L1`, `R02`, `R02.L1`, `R03`, `R04`, `R06`, `R07`, `R08`, `R14`, `R15`, `R16`, `R18`, `R20`, `R21`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S1.R23.L2.ledger | analytic pushforward and nullity of the exceptional set on the log-resolution R (`Inter.pullbackPushforward_holds.full`, `Inter.pullbackBadImage_holds.full`) | (4) | New lemma res:P9.S1.R23.L5 (a), (b) with proof: generic finiteness, non-degeneracy of the Jacobian by the rank theorem, coordinate exchange for Ψ_0, nullity of analytic zero sets, isolated points of algebraic sets, Sard. Step 1 of R23.L2 cites it. |
| res:P9.S1.R23.L2.ledger | generic fibre degree counting on R (`Inter.PullbackDegreeCount.of_remaining`) | (4) | New lemma res:P9.S1.R23.L4 (points of X' over a general point of X: primitive element, spreading out, specialisation) and R23.L5 (c) with proof. |
| res:P9.S1.R23.L2.ledger | local sheet Monge--Ampère density comparison on R (`Inter.pullbackDensity_holds.proof`) | (4) | R23.L5 (d) with proof (inverse function theorem, pluriharmonic difference of potentials, Jacobian factor, sheet independence by R06(d)). |
| res:P9.S1.R23.L2.ledger | mod-p algebraic projection formula (`ForSecondHalf.projDeg_all`) | (2) | Classical projection formula over a field (Fulton). New lemma res:P9.S1.R23.L7 (a) defines the chart rank fd (Lean `fnDeg`) and states the formula in the form used; the proof cites Fulton and says that the formalization proves it from scratch, with a pointer. Appendix A request 2. Step 2 of R23.L2 cites it. |
| res:P9.S1.R23.L2.ledger | vertical chart-degree comparison (`Inter.VerticalDegree.full`) | (4) | R23.L7 (b) with proof (scaling-variable computation in characteristic p). Step 2 of R23.L2 cites it. |
| res:P9.S1.R23.L2.ledger | semilocal generic rank and length identifications over A_W (`Inter.SemilocRank.of_remaining`, `Inter.SemilocLength.of_remaining`) | (4) | New lemma res:P9.S1.R23.L6 (a), (b) with structured proof (valuative integrality, Nagata finiteness, rank via fraction fields and scaling; incomparability of primes over W, maximal ideals and localisations, length formula, multiplicities, residue degrees). Step 2 of R23.L2 cites it. |

The Ledger remark and its three citations in the proof of R23.L2 were removed; Step 1 (bullets), the vertical bullet of Step 2 and the semilocal paragraph of Step 2 were rewritten to cite R23.L4--L7.

Counts: 6 items. Kind (1): 0. Kind (2): 1. Kind (3): 0. Kind (4): 5. Kind (5): 0.

## CHANGED OR ADDED RESULTS

- res:P9.S1.R23.L4 - added: for a block map between arithmetic varieties of equal dimension with generic-fibre datum G and chart (j), if Φ(S) is finite over Φ, there is E outside v^{-1}(p') such that over every cone point w with E(w)≠0 the normalised fibre N(w) has exactly [Φ(S):Φ] points, with non-vanishing coordinates where z' does not vanish (first Lean root `GroundTheory.Heights₂.Heights.AutoClose.chart_norm_count`, statement `Inter.ChartNormCount.Statement`).
- res:P9.S1.R23.L5 - added: for an analytic log-resolution R of (X',J'), a good projection Ψ of X and the maps q, w and set Bad: (a) Bad null in charts, finite fibres off Bad; (b) q(Bad ∩ {Ψ_0≠0}) null; (c) a.e. count deg_Φ(f_G); (d) a.e. density identity (Lean roots `Inter.pullbackPushforward_holds.full`, `Inter.pullbackBadImage_holds.full`, `Inter.PullbackDegreeCount.of_remaining`, `Inter.pullbackDensity_holds.proof`, one per part).
- res:P9.S1.R23.L6 - added: (a) B_W finite torsion-free over A_W of rank deg_Φ(f_G); (b) length of B_W/ξ_W B_W equals the sum of m_{W'}(v^*s) E(W') (Lean roots `Inter.SemilocFinite.full`, `Inter.SemilocRank.of_remaining`, `Inter.SemilocLength.of_remaining`, with the remaining hypotheses discharged as in `GlobalTheory.CompanionTheory.Ar.Pub.genDeg_of_resExists`).
- res:P9.S1.R23.L7 - added: (a) projection formula I'_F(V'; κ_!a) = fd(v,V',i') I_F(V; a) over a field (first Lean root `GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all`, i.e. `ProjDegStatement`); (b) fd(v, W̄', i') = J'(f_{G'};∅) for a vertical prime W' (Lean root `Inter.VerticalDegree.full`; the hypothesis "W' multiprojective prime" is implied by those of the Lean statement, since W' is the preimage of its reduction).

No existing printed statement was changed.

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. **Standard theorems of several-variable real and complex analysis.** (a) If $O\subseteq\C^n$ is open and connected and $f\colon O\to\C$ is holomorphic and not identically zero, then $\{f=0\}$ has Lebesgue measure zero. (b) Holomorphic inverse function theorem; rank theorem in the form: if $F\colon O\to\C^n$ is holomorphic on a non-empty open $O\subseteq\C^n$ and $\det DF$ vanishes identically on $O$, then some fibre of $F$ contains infinitely many points of $O$. (c) Sard's theorem and its easy companion: for a $C^1$ map $F\colon U\to\R^m$, $U\subseteq\R^m$ open, the image of the set of critical points and the image of any Lebesgue-null subset of $U$ are Lebesgue-null. (d) Change of variables for a map with finite fibres: if $F\colon U\to\R^m$ is $C^1$, $N\subseteq U$ is null, $F$ is a local diffeomorphism at every point of $U\setminus N$ and $F^{-1}(y)\setminus N$ is finite for every $y$, then $\int_U g\,\abs{\det DF}\,\mathrm d\lambda=\int_{\R^m}\sum_{x\in F^{-1}(y)\setminus N}g(x)\,\mathrm dy$ for every integrable (or non-negative measurable) $g$. References: W. Rudin, *Real and Complex Analysis*, Chapter 7 (differentiable transformations); R.C. Gunning and H. Rossi, *Analytic Functions of Several Complex Variables*, Chapter I; J. Milnor, *Topology from the Differentiable Viewpoint*, §3 (Sard); H. Federer, *Geometric Measure Theory*, §3.2 (area formula). Used in res:P9.S1.R23.L5 and in Step 1 of res:P9.S1.R23.L2; the formalization proves these uses (`ReciprocityTheory.ChartRestriction.G.Geo.pushForward_null`, `GroundTheory.Heights₂.Heights.Inter.pullbackBadImage_holds.proof`, `...pullbackPushforward_holds.ram_pull_null`, `...not_flat_pull`).
2. **Projection formula for intersection numbers over a field.** Let $F$ be a field, $f\colon V'\to V$ a surjective morphism of integral projective $F$-schemes of the same dimension $e$, and $L_1,\dots,L_e$ line bundles on $V$. Then $(f^*L_1\cdots f^*L_e\cdot V')=[F(V'):F(V)]\,(L_1\cdots L_e\cdot V)$. Reference: W. Fulton, *Intersection Theory*, §1.4 (proper push-forward, $f_*[V']=[F(V'):F(V)][V]$) and Chapter 2 (projection formula for first Chern classes of line bundles). Used in res:P9.S1.R23.L7 (a); the formalization proves it from scratch (`GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all`).
3. **Commutative algebra used for the semilocal ring and the generic count.** (a) Primitive element theorem for finite separable extensions (S. Lang, *Algebra*, Chapter V, §4). (b) The integral closure of a subring $A$ of a field $L$ is the intersection of the valuation rings of $L$ containing $A$ (M.F. Atiyah and I.G. Macdonald, *Introduction to Commutative Algebra*, Chapter 5). (c) Every valuation ring of the function field of an integral projective scheme over $\Z$ has a centre on it (valuative criterion of properness; R. Hartshorne, *Algebraic Geometry*, Chapter II, §4). (d) A localisation of a finitely generated $\Z$-algebra which is a domain is a Nagata ring: its integral closure in a finite extension of its fraction field is a finite module (H. Matsumura, *Commutative Ring Theory*, §33; M. Nagata, *Local Rings*). (e) Length formula: if $A$ is a local ring, $B$ a finite $A$-algebra with maximal ideals $\mathfrak m_1,\dots,\mathfrak m_r$, and $M$ a $B$-module of finite length, then $\len_A(M)=\sum_i\len_{B_{\mathfrak m_i}}(M_{\mathfrak m_i})\,\len_A(B/\mathfrak m_i)$ (W. Fulton, *Intersection Theory*, Appendix A.1). (f) An affine algebraic set over $\C$ has only finitely many isolated points. Used in res:P9.S1.R23.L4, L5, L6; the formalization proves these uses.

## REQUESTS TO OTHER FILES

None.

## EDITORS' ITEMS

None: the evidence file of P9_S1_c contains no line addressed to the editors. The referee's two blockers (R23.L2, R24.L1) and three majors were already repaired by the drafting writer (REVIEW RESPONSES of the evidence file); no unrepaired finding remains. No status sentence was found in the file.
