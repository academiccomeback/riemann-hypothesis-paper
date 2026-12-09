# Closure report (Pass 2): P7_S6_c (unit P7.S6.R15)

File: `paper/tex/sections/P7_S6_c.tex`. Build `--name P7_S6_c_close`: OK, 24 pages (was 20; +4 pages), 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (14pt); all 132 undefined references point to labels of other files listed in `label_index.tsv`. Ledger remarks: 1 before (5 items), 1 after (3 items).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S6.R15.Ledger | (1) standard tied symmetric column forms and lower-map tie (`colsTiedSym_std`, dom 417; `lowerMap_tie`, 46 lines) | (5) still open | kept as item (1), referencing `res:P14.S4.O12.D1` which now defines `ColsTiedSym`/`FormsTiedSym` |
| res:P7.S6.R15.Ledger | (2) standard symmetric twisted columns at primes (`colsTwPTiedS_std`, dom 281) | (5) still open | kept as item (2) |
| res:P7.S6.R15.Ledger | (3) integral coordinates at the base tuple (`exists_integralPendingObject_symmetricFormsLevel`, dom 79) | (4) real argument | closed: new lemma `res:P7.S6.R15.L12` (`exists_isLocBasis_clsP`, `exists_isLocBasis_dual`, `exists_onP`, `brExists_of_rest4S`, `exP_ofS`, `coMTS_of_gaInv`, `exists_ptEmb_of_coord_int`, `mem_SP_of_coord_integral`); proof of `res:P7.S6.R15` (i) updated |
| res:P7.S6.R15.Ledger | (4) class-map properties of tied symmetric forms (`symmetric_level_clauses_hold`, dom 274) | (4) real argument | closed: new lemmas `res:P7.S6.R15.L9` (`til` injective and `s_c` bijective via `[E:Q] < T - 1` and orthogonal-vector rigidity), `res:P7.S6.R15.L10` (`Pt_u(Fi_m) \subseteq pt_C` via adelic block extension and `LowerMapTieS`), and `res:P7.S6.R15.L11` (Archimedean norm bound via `chi_m` torsion, branching-norm identity, and `L9`); proof of `res:P7.S6.R15` (i) updated |
| res:P7.S6.R15.Ledger | (5) coordinates for the twisted point maps (`lowerTieTwAt_all`, dom 69) | (5) still open | kept and renumbered as item (3) |

## CHANGED OR ADDED RESULTS

- `res:P7.S6.R15.L9` — added: injectivity of $\mathrm{til}\colon\mathrm{cls}_P\to\mathrm{Cl}_m(u)$ and bijectivity of $s_c\colon\Gamma^P_c\to\operatorname{Stab}_m(\mathrm{til}(c))$ for tied symmetric column forms (`res:P14.S4.O12.D1`).
- `res:P7.S6.R15.L10` — added: extension of point values $\mathrm{Pt}_u(\varphi)$ ($\varphi\in\mathrm{Fi}_m(u)$) into $\mathrm{pt}_C$ for tied symmetric column forms satisfying the lower-map tie.
- `res:P7.S6.R15.L11` — added: Archimedean norm bound $\re\norm{\mathrm{Pt}^{\LL}_u\xi}^2_{\Lambda_{\mathrm{pt}},v}\le\mathrm{pt}_B(u)\re\norm{\xi}^2_{\Lambda_m,v}$ for any rational structure of the point map, infinite place $v$ of $\LL$, and $\xi\in V_m$, under the lower-map tie and the branching-norm identity.
- `res:P7.S6.R15.L12` — added: existence of an integral coordinate system (`res:P7.S6.R15.L4`) for $\mathsf M(u)$ from tied symmetric column forms satisfying the lower-map tie, the branching-norm identity, and finite-order $\sigma_0(\LL)$-valued step-$m$ character.
- `res:P7.S6.R15` — proof updated (statement unchanged): (i) now cites `L9`, `L10`, `L11`, `L12` instead of old Ledger items (3)–(4); (ii) cites renumbered Ledger item (3); (i) and (v) cite `res:P14.S4.O12.D1`.
- `res:P7.S6.R15.Ledger` — updated: reduced from 5 items to 3 items (1)–(3); prose updated to reference `res:P14.S4.O12.D1` and `L9`–`L12`.

## STILL OPEN

`res:P7.S6.R15.Ledger` — three statements about the point $D(\mathsf w,Z)$ of column data (`res:P14.S2.R31b`~(a)), each constructing data from the unopened internal records of the column input (`ColIn`, `TC.Laws`, `TC.Pins`, `TC.Later` of `rem:P14.S2.R31b.ledger`):
- (1) standard tied symmetric column forms (`res:P14.S4.O12.D1`) with period tie, level-character shape, and lower-map tie; entry points `GlobalTheory.Mem.Col2.TC.colsTiedSym_std` (dom 417) and `GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie` (via `lowerMap_std`, 46 lines); used in (i), (iii), (iv), (v).
- (2) standard symmetric twisted columns at primes; entry point `GlobalTheory.Mem.Col2.TC.colsTwPTiedS_std` (dom 281); used in (iv).
- (3) coordinates for the twisted point maps into `pt_C`, interlacing, and (C1)–(C3) with standard branching maps; entry point `GlobalTheory.PerQ.lowerTieTwAt_all` (dom 69); used in (ii).
Approximate total: 767 dominated declarations (down from 1,120).

## APPENDIX A REQUESTS

None (no Pass 1 requests and no new Pass 2 requests).

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add `res:P7.S6.R15.L9`, `res:P7.S6.R15.L10`, `res:P7.S6.R15.L11`, `res:P7.S6.R15.L12` (placed after `L8` and before `res:P7.S6.R15`).
- `P16_S15` (Appendix D ledger table): `res:P7.S6.R15.Ledger` now has 3 items instead of 5.
- Carried forward from Pass 1: `P7_S6_b.tex` (`res:P7.S6.R12.Ledger` item (5) can cite `res:P7.S6.R15.L8`), `P14_S4_f.tex` (`P7.S6.R15` is now proved modulo the 3 remaining `TC` items in `res:P7.S6.R15.Ledger`), `P5_S2_b.tex` (optional: `res:P5.S2.R28` raising map identification in `L7`).

## EDITORS' ITEMS

- All Pass 1 editors' items were resolved or dismissed in Pass 1; no new editors' items.
