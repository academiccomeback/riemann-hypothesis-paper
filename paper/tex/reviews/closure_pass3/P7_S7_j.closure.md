# Closure report: P7_S7_j (unit P7.S7.R41a, the local operator system)

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S7.R41a.L2.ledger | inclusion eq:R41a-weyledge, p^{Ar_i(lambda_{j,v})} H_j(L[v<-L'']) in H_j(L) for every edge of every level (Lean `restWeylEdge`, dominator 26) | (4) | written: new lemmas res:P7.S7.R41a.L12 (GL_N(R)-stability of the Weyl module, independence of the basis, rescaling by diag(w^{-1},...,1) with the row-weight dominance bound of P7.S7.R40.L1 (b)) and res:P7.S7.R41a.L13 (the inclusion along an edge via the edge basis of P7.S7.R40.L3); remark retitled "Where the inclusion is used" (label kept) |
| res:P7.S7.R41a.L5.ledger | (1) normed extension K' of K_c with |x|<=1 iff x in O_c, |p|=1/p, root of X^{p^2-1}-p (Lean `nm_restNorm_of_place`) | (2) | new lemma res:P7.S7.R41a.L16: real valuation of the rank-one valuation ring O_c constructed in the proof; extension to an algebraic closure of the completion cited (Neukirch); Appendix A request 2 |
| res:P7.S7.R41a.L5.ledger | (2) translation of (A2c) into the hypotheses of P7.S3.R08 / P7.S3.R16 and the cocycle constant c (Lean `restBeta`) | (1) | new lemma res:P7.S7.R41a.L14, citing P7.S3.R08, rem:P7S3b.lawexists, Step 1 of P7.S3.R16; Witt vector facts cited (Serre), Appendix A request 1 |
| res:P7.S7.R41a.L5.ledger | (3) clauses (d), (e): Gaussian-class statements over an arbitrary extension (K', varpi', R') (Lean `theta_kernel_expansion`, `expansions_multiply`, through `restGc`, `restGcA`, `th_reduce`, `exists_mu`) | (4) | written: new lemma res:P7.S7.R41a.L15 (ring form of P7.S3.R10.L2: exact identity with R_p-integral V, class membership with R'-integrality) and Steps 1-3 of the new proof of res:P7.S7.R41a.L5 |
| res:P7.S7.R41a.L5.ledger | (4) clauses (a), (b), (c): place bounds (Lean `ea_A1U`, `ea_A2U`, `ea_BU`, `eb_brJet`, `ea_brScale`, `ea_brNum`) | (1) | P7.S3.R16 (1)-(3) applied as stated; Steps 4-7 of the proof of res:P7.S7.R41a.L5 verify (K1)-(K6), identify the frame (C_s = [nu(s,1)], heights ht <= N_j, P^{(i)}_v = p^{N_i} P_v or 0) and the numbers (G^exc = g_{0,v}(j+1), G^cap = g_v(j+1), alEven); remark retitled "The route of the formalization" (label kept) |
| res:P7.S7.R41a.ledger | (i) the inclusion, for the theorem | (4) | resolved by res:P7.S7.R41a.L13; the theorem's proof now opens with this |
| res:P7.S7.R41a.ledger | (ii) Lemma L5, for the theorem | (4) | resolved by the proof of res:P7.S7.R41a.L5 |
| res:P7.S7.R41a.ledger | (iii) Lean root `stmt6G` | (1) | res:P7.S7.R13a.L6 (already cited); remark retitled "On the statement" (label kept), Lean identifier removed from running text |

## CHANGED OR ADDED RESULTS

res:P7.S7.R41a.L12 added: Weyl lattices under a diagonal rescaling (GL_N(R)-stability of Delta_R(nu); basis independence of Delta(lambda, gO^N); w^{sum_{c<min(r,N)} lambda_c} Delta(lambda, gO^N) in Delta(lambda, g D_w O^N)); first root `Pf.dl_pos`.
res:P7.S7.R41a.L13 added: the inclusion eq:R41a-weyledge for every edge of the datum of every level; first root `Pf.restWeylEdge`.
res:P7.S7.R41a.L14 added: the cocycle constant (K_0 = Frac W satisfies (K1); F satisfies (K2); beta o L satisfies (K3) and (beta1)-(beta4); c in W with sigma^2 c = c and exp(beta o L - G_{c,sigma c}) W-integral; translation of the relation of the conventions); first root `Pf.restBeta`, stated without its unused DworkLemma hypothesis (stronger form).
res:P7.S7.R41a.L15 added: the substitution theorem over a subring (mu in Z[varpi'][[X]], mu = alt mod p; exp(-Sum G)(sub) = exp(-varpi'^{p+1} hh(u)/p) V with V R_p-integral; class membership with R'-integrality); first root `Pf.restGc`.
res:P7.S7.R41a.L16 added: a normed extension of K_c (p^{-1} not in O_c; K', |.|, varpi'; geC from the norm; isometry on K_0); first root `Pf.nm_restNorm_of_place`.

## STILL OPEN

None.

## APPENDIX A REQUESTS

1. (Witt vectors of an algebraic closure of F_p.) Let p be a prime, k an algebraic closure of F_p, W = W(k) the ring of Witt vectors of k and K_0 = Frac W. Then: W is a complete discrete valuation ring with maximal ideal pW and residue field k (so K_0 is complete for |y| = p^{-v_p(y)}, of characteristic 0, with |K_0^x| = p^Z and unit ball W); the Witt vector Frobenius sigma is a ring automorphism of W, extended to K_0, with sigma(x) - x^p in pW for every x in W; every element of k^x has a unique lift to a root of unity of order prime to p in W (Teichmueller representative), so W contains a primitive N-th root of unity for every N prime to p, in particular for N = p^2 - 1. Reference: J.-P. Serre, Local Fields, Chapter II, Sections 4 to 6 (multiplicative representatives, strict p-rings, Witt vectors).

2. (Absolute values: completion and algebraic extensions.) Let K be a field with an absolute value |.| (ultrametric in the application). (i) The completion of K carries a unique absolute value extending |.|, ultrametric if |.| is. (ii) If K is complete with respect to |.|, then |.| extends in exactly one way to an absolute value on every algebraic extension L of K, given on a finite subextension L' by |x| = |N_{L'/K}(x)|^{1/[L':K]}; in particular it extends to an algebraic closure of K, which then contains all roots of polynomials over K. Reference: J. Neukirch, Algebraic Number Theory, Chapter II (the sections on completions and on the extension of valuations of complete fields).

## REQUESTS TO OTHER FILES

None.

## EDITORS' ITEMS

- Evidence "Notation proposals" and review finding 12 (letter reuse, W6/C.1): dismissed. The reused letters are bound where used and the local symbols are declared in the conventions paragraph of the subsection; a global renaming would touch every result and is a blueprint-level notation decision. The one clash introduced inside a single proof (cocycle constant c against the column index c in the proof of L5) is avoided by writing c_beta.
- Review findings 4 and 5 (the two ledgers, "not reconstructed"): applied, resolved by L12-L16 and the proof of L5.
- No other line of the evidence is addressed to the editors.
