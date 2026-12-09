# Closure report: P9_S1_a (Part IX, Section 1, chunk 1)

Ledger remarks: 1 before, 0 after. Build `P9_S1_a_close`: 28 pages (was 23), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt. The undefined references are all to labels of other files that are in the label index (`res:A.9.1`, `res:A.9.4`, `res:A.9.5`, `res:P14.S8.R03`, `res:P9.S1.R11`, `res:P9.S1.R16`, `res:P9.S1.R21`, `res:P9.S2.R09`, `res:P9.S3.R02`, `res:P9.S9.R11`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S1.R14.ledger | smooth open chart locus and homogeneous divisor on the Segre closure (`Ar.Giv.exists_snc_model_iso` / `T.multihomogeneous_lift_to_join`) | (4) | New lemmas res:P9.S1.R14.L2 (smooth Segre chart controlled by a form) and res:P9.S1.R14.L3 (algebraic SNC model on a join: resolution of the Segre closure by R14(i), block function field, SNC boundary on all charts, forms G_i for the extra block), with proofs following the Lean. |
| res:P9.S1.R14.ledger | chart-lifting embedding of an algebraic SNC model into an analytic log-resolution (`T.snc_model_embedded_log_resolution` / `Ar.Cmp.SncRes.isEmbedded_of_isSncModel`) | (2) | Classical (complex manifold of a smooth projective variety with SNC boundary). New lemma res:P9.S1.R14.L1, which defines "algebraic SNC boundary" and "embedded" in ordinary mathematics, cites Shafarevich and Griffiths--Harris, says that the formalization proves it from scratch with a pointer, and records the construction. Appendix A request 1. |
| res:P9.S1.R14.ledger | descent off the auxiliary join factor away from {ββ'=0} (`T.multihomogeneous_nonvanishing_on_join` / `Ar.Giv.anLogRes_of_embedded_join`) | (4) | New lemma res:P9.S1.R14.L4 with proof (cross relations on the join cone; surjectivity, injectivity, immersion, normal crossings, nullity). |

The proof of R14(ii) was rewritten as the assembly R01.L1 -> R14.L3 -> R14.L1 -> R14.L4 (following `Ar.Giv.resExists_of_resK`); the Ledger remark and its citation were removed.

Counts: 3 items. Kind (1): 0. Kind (2): 1. Kind (3): 0. Kind (4): 2. Kind (5): 0.

## CHANGED OR ADDED RESULTS

- res:P9.S1.R14.L1 - added: definition of an algebraic SNC boundary of dimension e for a point w, and existence of an embedded analytic log-resolution of (V(p_w), J) for such a boundary (first Lean root `GlobalTheory.T.snc_model_embedded_log_resolution`).
- res:P9.S1.R14.L2 - added: a homogeneous G divisible by X_{c0} with G(Segre ratios) non-zero, standard smooth localisation of relative dimension e, vanishing on the Segre image of {β=0} (composite of the Lean roots `GlobalTheory.CompanionTheory.Ar.SncRes.exists_smooth` and `...SncRes.exists_form`, composed as in `exists_snc_model_iso`).
- res:P9.S1.R14.L3 - added: β', M, y' with properties (a)-(d) and the algebraic SNC boundary J+ = β'Z[x+] on the join (first Lean root `GlobalTheory.T.multihomogeneous_lift_to_join`; stronger in that J+ is given explicitly, as constructed in the proof; the R14(i) hypothesis of the Lean root is discharged by R14(i)).
- res:P9.S1.R14.L4 - added: descent of an embedded analytic log-resolution of the join to one of (V(p_y), γZ[x]) (first Lean root `GlobalTheory.T.multihomogeneous_nonvanishing_on_join`; the description of the resolution obtained is the construction of the proof).

No existing printed statement was changed.

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. **Complex manifold of a smooth projective variety with a simple normal crossings boundary; generic smoothness.**
   (a) Let $Y\subseteq\prod_{\kappa\in K}\mathbb P^{N_\kappa}_\C$ be a closed subvariety, smooth of pure dimension $e$ over $\C$, and let $D\subseteq Y$ be a closed subset which is a simple normal crossings divisor: every point $y\in Y$ has a regular system of parameters $r_1,\dots,r_e$ of $\cO_{Y,y}$ and a subset $S\subseteq\{1,\dots,e\}$ with $D=\bigcup_{\nu\in S}\{r_\nu=0\}$ near $y$. Then $Y(\C)$ with the Euclidean topology is a compact complex manifold of dimension $e$; near every point the functions $r_1,\dots,r_e$ (quotients of polynomials in affine coordinates) are holomorphic coordinates; in each such chart $D$ is a finite union of coordinate hyperplanes, hence Lebesgue null; and every regular function on a neighbourhood of $y$ whose zero set is contained in $D$ is, near $y$, a nowhere-vanishing holomorphic function times $\prod_{\nu\in S}r_\nu^{m_\nu}$ with $m_\nu\in\N$.
   (b) If $A$ is a finitely generated domain over a field $\Bbbk$ of characteristic $0$ with $\operatorname{trdeg}_\Bbbk\operatorname{Frac}(A)=e$, there is $0\ne t\in A$ such that $A[t^{-1}]$ is standard smooth of relative dimension $e$ over $\Bbbk$.
   References: (a) I.R. Shafarevich, *Basic Algebraic Geometry 2*, Chapter VII (complex manifolds; the manifold structure of the complex points of a nonsingular variety); P. Griffiths and J. Harris, *Principles of Algebraic Geometry*, Chapter 0, §2 (analytic varieties, implicit function theorem); factoriality of regular local rings (Auslander--Buchsbaum), H. Matsumura, *Commutative Ring Theory*, §20. (b) R. Hartshorne, *Algebraic Geometry*, Chapter II, §8 (nonsingular varieties; a variety over a perfect field has a dense open nonsingular subset). Used in res:P9.S1.R14.L1 and res:P9.S1.R14.L2; the formalization proves both (`GlobalTheory.CompanionTheory.Ar.Cmp.SncRes.isEmbedded_of_isSncModel`, `GlobalTheory.T.exists_standard_smooth_localization`).

## REQUESTS TO OTHER FILES

None.

## EDITORS' ITEMS

None: the evidence file of P9_S1_a contains no line addressed to the editors. The referee review's blocker (R13, strict normal crossings by a product of parameters) and majors were already repaired by the drafting writer (REVIEW RESPONSES of the evidence file); no unrepaired finding remains. No status sentence ("not yet written", "planned", ...) was found in the file.
