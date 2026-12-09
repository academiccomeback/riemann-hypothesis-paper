# Closure report (Pass 2): P7_S5_d (unit P7.S5.R13, kernel conditions for the true columns)

Ledger remarks: 5 before Pass 2 (`L5.ledger`, `L7.ledger`, `L8.ledger`, `L9.ledger`, `R13.ledger`), 3 after Pass 2 (`L9.ledger`, `L20.ledger`, `R13.ledger`). Build `P7_S5_d_g` (post-referee): OK, 30 pages (19 before; +11 pages), 0 undefined control sequences, 0 multiply defined labels, 19 overfull boxes > 10pt (max 92pt), 166 undefined references (all to labels in `label_index.tsv` or equations `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`). Details of the Lean read are recorded in `P7_S5_d.evidence.md` (`CLOSURE (PASS 2)` and `PASS 2 REFEREE`), and referee repairs in `P7_S5_d.referee2.md`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R13.L5.ledger | (ii) unitary substitution preserves integral host logarithm | (4) | Resolved in new Lemma `res:P7.S5.R13.L14` (using `res:P7.S5.R11.L9`, `L10`, `L12`). |
| res:P7.S5.R13.L5.ledger | (iii) one letter ($n_p=1$): theta expansion at real places | (4) | Resolved in new Lemma `res:P7.S5.R13.L15` (using `res:P7.S5.R11.L5`, `L9`–`L11`, `res:P7.S4.R02.L3`). |
| res:P7.S5.R13.L5.ledger | (iv) self-dual unit quotients for odd period $\mathsf n$ | (4) | Resolved in new Lemma `res:P7.S5.R13.L16` (Vandermonde lift + odd-trace Hermitian involution via Hensel lifting on $1+\mathfrak m$). |
| res:P7.S5.R13.L5.ledger | (v) orbit coordinate change for odd inert $n_p$ | (4) | Resolved in new Lemma `res:P7.S5.R13.L17` (from Steps 1–4 & 6 of `res:P7.S5.R11.L4` and `L16`). |
| res:P7.S5.R13.L5.ledger | (vi) theta product form from integral host logarithm of odd period | (4) | Resolved in new Lemma `res:P7.S5.R13.L18` (using `res:P7.S5.R11.L9`–`L11` and `res:P7.S4.R02.L3`). `res:P7.S5.R13.L5` rewritten to cite `L14`–`L18`; `L5.ledger` removed. |
| res:P7.S5.R13.L7.ledger | integral models at $p\ge5$, $p=2$, $p=3$ | (4) | Resolved in new Lemma `res:P7.S5.R13.L19` (`res:P7.S5.R05` (i)–(ii) + short/scaled/quadratic-factor curve constructions). |
| res:P7.S5.R13.L7.ledger | fourfold local normalisation of flattened theta family `latAt_all` | (4)+(5) | Top level & weak-approximation/power/intertwiner reduction written in new Lemma `res:P7.S5.R13.L20` (Step 1 via `res:P7.S5.R20.L5`, Step 2 via `res:P7.S5.R05.L6` (a) and `R20.L5`); base-vector deep subtrees isolated in single `res:P7.S5.R13.L20.ledger`. |
| res:P7.S5.R13.L7.ledger | integral jets of $p$-combinations away from $d$ (incl. $p=3$) | (4) | Resolved (modulo `L20`) in new Lemma `res:P7.S5.R13.L21` (using `L13`, `L19`, `L20`, `res:P7.S5.R20.L5` (R3), `res:P7.S5.R05` (iii)–(v), `L4`, `L6`, `L11`). Step 2 of `L7` updated to cite `L21`; Steps 1 & 4 already routine (`\LeanRef` kept); `L7.ledger` removed. |
| res:P7.S5.R13.L8.ledger | embedding separation `(ES)` | (4) | Resolved in new Lemma `res:P7.S5.R13.L22` (pure algebraic number theory / inertia group order $e(\mathfrak P/\mathfrak p)=1$). |
| res:P7.S5.R13.L8.ledger | eigenframe from dual standard bases at $d$ | (4) | Resolved in new Lemma `res:P7.S5.R13.L23` (`(E1)`–`(E7)` constructed via `inertia_d`, `(S3)`, and mod-$\sqrt{-d}$ pairing). |
| res:P7.S5.R13.L8.ledger | shape of $d$-combinations in dual standard bases at $d$ | (4) | Resolved (modulo `L20`) in new Lemma `res:P7.S5.R13.L24` (via `L19`, `L20`, `L22`, `L23`, `res:P7.S5.R05` (vi)). `L8` updated to cite `L24`; `L8.ledger` removed. |
| res:P7.S5.R13.L9.ledger | L9/L10/L11 (`kerEntTied_hyp`, `duty_of_std`, `unUnit_stdKer`) & un-unfolded column records | (5) | Kept unchanged as STILL OPEN (depends on Part XIV records not unfolded in `P14.S2.R30ab`/`R31b` and `res:P7.S5.R11.LG`). |
| res:P7.S5.R13.ledger | (i) `(K2)` (`vqTie_kerEntC`) & (ii) `(K3)` (`kFi_of_tie`, 335 decl) | (5) | Kept as STILL OPEN; cross-references updated to drop deleted `L5.ledger`, `L7.ledger`, `L8.ledger` and remove stale Part VI deferral wording. |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R13.L2` — proof updated: explicitly cites `res:P7.S5.R11.LG` as the open `(Hyp) => (Hyp*)` step.
- `res:P7.S5.R13.L5` — proof rewritten to cite `res:P7.S5.R13.L14`–`L18` (`res:P7.S5.R13.L5.ledger` deleted).
- `res:P7.S5.R13.L7` — Step 2 updated to cite `res:P7.S5.R13.L21`, Steps 1 & 4 retain identification pointers (`res:P7.S5.R13.L7.ledger` deleted).
- `res:P7.S5.R13.L8` — proof updated to cite `res:P7.S5.R13.L24` (`res:P7.S5.R13.L8.ledger` deleted).
- `res:P7.S5.R13` — `(CM-c)` updated to cite `\cref{res:P7.S5.R20.D1}~(d)` instead of the removed ledger of `res:P7.S2.R10`.
- `res:P7.S5.R13.ledger` — updated ledger list (`L9.ledger`, `L20.ledger`) and removed stale reference to Part VI ledgers deferring to Part VII.
- `res:P7.S5.R13.rem` — updated to list `res:P7.S5.R13.L1` through `res:P7.S5.R13.L24`.
- `res:P7.S5.R13.L14` — added (`\Origin{F}`): unitary invariance of the integral host logarithm.
- `res:P7.S5.R13.L15` — added (`\Origin{F}`): theta expansion at real places for one-letter orbits ($n_p=1$).
- `res:P7.S5.R13.L16` — added (`\Origin{F}`): self-dual unit quotients for odd period $\mathsf n$.
- `res:P7.S5.R13.L17` — added (`\Origin{F}`): orbit coordinate change at inert places of odd orbit length.
- `res:P7.S5.R13.L18` — added (`\Origin{F}`): theta product form from integral host logarithm of odd period.
- `res:P7.S5.R13.L19` — added (`\Origin{F}`): good Weierstrass models of $L_{\rm cm}=\Lambda_{\mathfrak c,\delta}$ at $p\ge5$, $p=2$, and $p=3$.
- `res:P7.S5.R13.L20` — added (`\Origin{F}`): local fourfold normalisation of the theta family at every prime.
- `res:P7.S5.R13.L20.ledger` — added: isolates the deep base-vector subtrees inside `L20` (`unimodular_local_standard`, `kappaAt`, `TripleEighth_proof`).
- `res:P7.S5.R13.L21` — added (`\Origin{F}`): integral jets of $p$-combinations away from $d$ (assuming `(Alg)`).
- `res:P7.S5.R13.L22` — added (`\Origin{F}`): embedding separation `(ES)` of `res:P7.S5.R05.D2`~(h).
- `res:P7.S5.R13.L23` — added (`\Origin{F}`): eigenframe from dual standard bases at $d$.
- `res:P7.S5.R13.L24` — added (`\Origin{F}`): shape of $d$-combinations in dual standard bases at $d$ (assuming `(Alg)`).

## STILL OPEN

- `res:P7.S5.R13.L20.ledger` — inside Step 2 of `L20`: fourfold local normalisation of the base theta vector (`GlobalTheory.ThLoc.LocMM.locNormMM`, 33 decl; transitive cone 1,601 decl), resting on (1) `unimodular_local_standard` (191 decl), (2) `Formalism.L2.Ker.KS.kappaAt` (87 decl), and (3) `Formalism.L2.Th1.H.tripleFormula` & `TripleEighth_proof` (31 decl; transitive cone 136 decl).
- `res:P7.S5.R13.L9.ledger` — unchanged from Pass 1: `GlobalTheory.kerEntTied_hyp` (46), `GlobalTheory.Pdv.duty_of_std` (57), `GlobalTheory.Pdv.unUnit_stdKer` (44), and un-unfolded records `(H0)`, `(H2)`, `(H4)`, `(H5)`, `(H7)` (`res:P14.S2.R30ab`, `R31b`).
- `res:P7.S5.R13.ledger` — unchanged mathematical scope from Pass 1: `(K2)` `GlobalTheory.PdvKm.vqTie_kerEntC` (75 lines, definitional: constructed entry data); `(K3)` `GlobalTheory.KFiClose.kFi_of_tie` (335 decl; kernel law `GlobalTheory.T.classSum_term_law_stabiliser_target`, 243 decl).

## APPENDIX A REQUESTS

(Carried forward from Pass 1: none.)
New Pass 2 request (optional; `res:P7.S5.R13.L22` also cites Neukirch directly and notes Lean's formalization):
- **Ramification index and order of the inertia group**: for a finite Galois extension $E_0/K'$ of number fields, nonzero primes $\mathfrak P \mid \mathfrak p$ of $\cO_{E_0}$ and $\cO_{K'}$, the inertia group $I(\mathfrak P/\mathfrak p) \subseteq \Gal(E_0/K')$ has order equal to the ramification index $e(\mathfrak P/\mathfrak p)$; in particular, $\mathfrak p\cO_{E_0}\not\subseteq\mathfrak P^2$ implies $I(\mathfrak P/\mathfrak p)=\{1\}$. Standard source: J. Neukirch, *Algebraic Number Theory*, I.§9. (Note: in Lean this is proved via Mathlib's `Ideal.card_inertia_eq_ramificationIdxIn` and `Ideal.ramificationIdx'_ne_one_iff`.)

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (lines 99–103, open-ledger summary table): please remove the resolved rows `\cref{res:P7.S5.R13.L5.ledger}`, `\cref{res:P7.S5.R13.L7.ledger}`, `\cref{res:P7.S5.R13.L8.ledger}`, and add `\cref{res:P7.S5.R13.L20.ledger}` (`Part~VII`, `\texttt{P7\_S5\_d}`, reachcount `1{,}601` for `GlobalTheory.ThLoc.LocMM.locNormMM`, or `1{,}601` + `136` if `TripleEighth_proof` is counted separately). Keep `\cref{res:P7.S5.R13.L9.ledger}` and `\cref{res:P7.S5.R13.ledger}`.
- `P16_S13_*.tex` / `label_index.tsv` regeneration: new labels `res:P7.S5.R13.L14` through `res:P7.S5.R13.L24` and `res:P7.S5.R13.L20.ledger` were added in `P7_S5_d.tex`.

## EDITORS' ITEMS

- `P7_S5_c.closure.md` request to `P7_S5_d`: APPLIED (`res:P7.S5.R13.L2` now cites `res:P7.S5.R11.LG` as the open `(Hyp) => (Hyp*)` step).
- `P7_S5_b.closure.md` request to `P7_S5_d`: CHECKED (no conditional wording on `res:P7.S5.R05` (iii), (v), (vi) concerning `(L-c)` is present in `P7_S5_d.tex`).
- `P7_S2.closure.md` request to `P7_S5_d`: APPLIED (`res:P7.S5.R13` `(CM-c)` now cites `\cref{res:P7.S5.R20.D1}~(d)` instead of the removed ledger of `res:P7.S2.R10`).
- `P6_S2.closure.md` request to `P7_S5_d`: APPLIED (`res:P7.S5.R13.ledger` no longer states that the ledgers of `res:P6.S2.R07,res:P6.S2.R08` defer to Part VII).
