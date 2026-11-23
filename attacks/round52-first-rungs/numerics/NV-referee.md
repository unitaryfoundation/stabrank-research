# NV referee report

Referee of task NV (`NV-verification.md`, `nv_*.py`, `logs/`, `cards-NV/` S35000–S35002). I did not write any of the checked material. Fix-card ids S35150–S35179 (`cards-NVR/`).

Status: DONE. Verdicts: (1) stabilizer test Correct; (2) constructions Correct; (3) L5 search Correct with fixes (Statement wording of S35001, fix card S35150); (4) $\chi_{\rm sub}$ values Correct.

## 1 Stabilizer test

Code read: `nv_lib.stab_info`. It (i) requires $|{\rm supp}\,v|=2^k$ and the $\mathbb F_2$-span of ${\rm supp}\,v-a_0$ ($a_0=\min{\rm supp}$) to have dimension $k$, so the support is exactly the flat $a_0+{\rm span}(b_1,\dots,b_k)$; (ii) requires every ratio $v(x)/v(a_0)$ to be one of $\pm1,\pm i$ (exact lookup in `Z4`); (iii) reads $c_j=F(b_j)$ and $D_{jl}=F(b_j+b_l)-c_j-c_l\in\{0,2\}$ and then checks $F(t)\equiv\sum_jc_jt_j+\sum_{j<l}D_{jl}t_jt_l\pmod 4$ at **all** $2^k$ points $t$. Mathematically this is the right class: $i^{l(t)}(-1)^{q(t)}$ ($l$ $\mathbb F_2$-linear, $q$ quadratic) equals $i^{F(t)}$ with $F$ of this shape because $l_1t_1\oplus\dots\oplus l_kt_k\equiv\sum l_jt_j-2\sum_{j<l}l_jl_lt_jt_l\pmod4$, and conversely; the shape is preserved under $t_1\mapsto t_1\oplus t_2$ (it becomes $(c_1+c_2+D_{12})t_1'+c_2t_2'+(D_{12}+2c_2)t_1't_2'$) and under translation, so the verdict does not depend on $a_0$ or the echelon basis. Inputs are sparse dicts without zero values; `vec`, `lin`, `ind` drop zeros, and I found no script building a dict with explicit zeros that is passed to `stab_info`.

Counts: I re-ran `nv_selftest.py` (Section 5): 24, 240, 4320 accepted $\{0,\pm1,\pm i\}$-vectors $=4\times(6,60,1080)$, identical to the log. The counts alone do not show the accepted set is right, so I added an independent check, `nvr_stab.py` (log `logs/nvr_stab.log`): it generates the stabilizer rays as the orbit of $|0\cdots0\rangle$ under $H,S,\mathrm{CNOT}$ with its own exact arithmetic (no `nv_lib`), gets $6,60,1080,36720$ rays for $n=1,\dots,4$, and finds that for $n\le3$ the set of $\{0,\pm1,\pm i\}$-rays accepted by `stab_info` **equals** the orbit (symmetric difference $0$), and for $n=4$ every one of the $36720$ orbit rays is accepted. It also takes each $4$-qubit orbit ray, multiplies one support entry by $i$ or by $-1$, and checks that `stab_info` accepts the result exactly when it is again an orbit ray: $807840$ perturbed vectors, $0$ misclassified (12/12 PASS, 144 s). The first attempt was killed by the system-memory floor of `run_capped` (other jobs; child RSS $0.11$ GiB), and the second run completed.

**Verdict (1): Correct.** The test accepts exactly the stabilizer states: exactly on $n\le3$ by exhaustion against an independent orbit, and for all $n$ by the normal-form argument above.

## 2 Constructions

General: every identity is checked with `same`, which compares the two sparse vectors on the union of their supports; off that union both sides vanish, so it is an entrywise check at all $2^n$ points. All arithmetic is `Fraction`-based $\mathbb Q(i)$ or integer; the one numpy use (hexad, dense) is int64 on integer data. I read each card's Statement against the code.

| card | built as the card defines? | identity exact, all points? | verdict |
|---|---|---|---|
| S34761 | yes: 21 edges of $K_6$ + $C_6$ ($\{a,a+1\}$ mod 6), $B_a$ = edges at $a$, sieve pair $\frac12\mathbf 1_{O_B}+\frac i2i^{|x|}\mathbf 1_{O_B}$, the two cleaners with $\ell=j_1+j_2+j_3$ | yes (sparse, and dense at all $2^{21}$ points) | Correct |
| S34760 | yes ($\ell$ with $\pm\lambda$ in the two planes) | yes per instance; exhaustive at $n=4$ ($448$ zero-sum hexads $\times64\times2=57344$; I rechecked $448$ by hand with a character sum), random for $5\le n\le60$; S35000 claims only $\mathbb F_2^4$ | Correct |
| S33000 / S33001 | yes: $(G5)$ with $e_2=\binom{|y|}2$; each level maps $y\mapsto\sum y_kq_k$ with phase $\prod w_k^{y_k}$ and exports $\sum q_k$ with weight $-\prod w_k$, which is what $U(\mathbf 1_{E_5})=U(t_1)+U(t_2)-U(\delta_{11111})$ requires; every term is tested by `stab_info` directly | yes, $m\le626$ | Correct |
| S34340 | yes: hulls $\{p_{j1},p_{j2},p_{j3},1^6\}$, all $6$ one-factorisations, direction weight $4$ | yes | Correct |
| S34463 | yes: $u_g,w_g$ on $\{1,2,3\},\{4,5,6\}$, $p_g$ the triple sum; "after deleting any one member" is $\chi^{(2)}$ of [[S33862]] ($A-1=1$) | yes (exact `solve`) | Correct |
| S34161, S34280 | yes: $(\pi_{12}+\pi_{34})\otimes W_b$, $W_b$ as $\lceil b/2\rceil$ pairings/singletons; $P_0$ needs only span, a sum is stronger | yes | Correct |
| S33252 | yes: $\varpi_\sigma(e_k)=f_{\sigma(k)}$, $\sigma=(123)$, $t^-$; Schmidt rank across $L|R$, $L$-odd and $R$-odd; tilings place the $R$-part on block $k$ | yes | Correct |
| S34583 | yes: base families of [[S34343]](c), doubling of (d) with Jamison chains (lowest set coordinate $j+1\le k-1$, a partition of $E_k\setminus0$), cleaner = support and directions free of weight $1$ ([[S34342]]); phase-free by [[S34580]] | yes (sum $=\mathbf 1_{J_\mu}$, a partition) | Correct |
| S34640 (family) | yes: $z_0,z_1,z_2$ on $q_2q_3$, $s_\star$ = the even-weight points; functional $(2,-1)Sh$ | yes (rank $7$, exact `solve`) | Correct |
| S34610 | yes: index $2x_1+x_2$; $H\otimes H=\frac12[(-1)^{r\cdot c}]$ exactly; CNOT maps, $D$, $T_2,T_3$ as in the card; $X_2\otimes X_2$ = flip of key bits $0$ and $2$ (mask $5$) for key $4x+y'$ | yes ($4\times4$ exact, all four $y$) | Correct |
| S34734 | yes: $C_P$ with $P\subseteq[n-3]$ (0-based bits), must-one/must-zero masks; sieve of [[S34554]] | yes, $7\le n\le14$ | Correct |

The Description finding on S34734 is right: a cell $C_P$ has dimension $n-p_4-1$, so the cells of dimension $\ge D_1$ number $\binom{n-1-D_1}4$ for $2\le D_1\le n-1$, and $\mathbf 1_{\rm Odd}$ (dimension $n-1$) adds one; for $D_1\le1$ all $\binom{n-3}4$ cells count. Description only, no statement change needed.

Scope is stated correctly everywhere: the lower-bound halves (S34190, S34462, S0321, S33866(a),(b), $\rho(6)\ge5$) are not claimed. Cosmetic: `NV-verification.md` has an empty duplicate heading "1.7 S34583" (line 115).

**Verdict (2): Correct.**

## 3 L5 exhaustive search (S35001)

Read `nv_l5.py` against [[S34160]]. The reduction is right: $O_4\to\mathbb F_2^3$, $x\mapsto(x_1,x_2,x_3)$, is an affine bijection, so stabilizer states supported in $O_4$ are exactly the $1080$ three-qubit rays and $W_4\mapsto g=\delta_0+\delta_1+\delta_2+\delta_4$ (`ind([0,1,2,4])`). $\pi(v)=v-v(0)g$ has kernel $\mathbb Cg$ and $V=\pi^{-1}(\pi V)$ for every $V\ni g$. If five states of $V$ have all triples independent, their images cannot lie on one line (else all five lie in the $2$-space $\pi^{-1}(\text{line})$), so $\pi V$ is spanned by two distinct $\pi$-lines. Every pair of distinct $\pi$-lines in a plane gives that plane's (canonical RREF) key, so `planes[key]` collects **all** $\pi$-lines of the plane and `sts` is the full set of stabilizer rays in $V$ ($g$ itself is not one, checked). The general-position test is exact: a triple counts as independent iff `zi_rank` of the three $8$-vectors is $3$, and the search over subsets of size $\ge5$ is exhaustive. **Enumeration complete, test right.**

Independent re-implementation `nvr_l5.py` (log `logs/nvr_l5.log`, 7.8 s): states from the Clifford orbit (`nvr_lib.orbit`, not `stab_rays`), lines and planes keyed by primitive Gaussian-integer and Plücker representatives (not RREF), own fraction-free rank. Same numbers: $1065$ lines, $464289$ planes, rays per $V$ $\{2{:}412398,3{:}47880,4{:}2352,5{:}336,6{:}1197,7{:}42,8{:}84\}$, largest general-position set $4$, no counterexample.

**One error, in the Statement and title of S35001** (the same words appear in `NV-verification.md` §1.5, in line 31 of `nv_l5.py` and in line 5 of `nv_l5.log`): the $464289$ spaces are called "subspaces $V\ni W_4$ of dimension $3$ spanned by stabilizer states". They are the $V\ni W_4$ **spanned by $W_4$ and stabilizer states** (equivalently: containing two stabilizer states whose span misses $W_4$). The rank of the stabilizer rays in $V$ (my run) is: $(2,2){:}412398$, $(3,2){:}36960$, $(3,3){:}10920$, $(4,3){:}2352$, $(5,3){:}336$, $(6,2){:}1134$, $(6,3){:}63$, $(7,3){:}42$, $(8,3){:}84$ as (rays, rank); so only $13797$ of them are spanned by stabilizer states. L5 itself is unaffected. Fix: card S35150 (`cards-NVR/`), superseding S35001 with the corrected Statement.

**Verdict (3): Correct with fixes** (Statement wording of S35001; the search and the conclusion L5 are right).

## 4 chi_sub values 4 and 7 (S35002)

Read `nv_clifford.py` (exhaustive part). $\pi(v)[w]=2v(0,w)-v(1,w)$ ($q_1$ = bit 0) has kernel exactly $U=\phi\otimes\mathbb C^{2^{n-1}}$, and ${\rm span}F\supseteq U$ iff $\dim{\rm span}F-\dim\pi({\rm span}F)=\dim U$.
- $n=2$: all $\binom{60}3$ triples are tested with exact `solve` on both targets $\phi\otimes|w\rangle$; families of $\le2$ states are covered because a working pair extends to a working triple. Complete.
- $n=3$, $|F|\le6$: $d=\dim\pi({\rm span}F)\le2$. $d=0$ needs $F\subseteq U$, excluded (no stabilizer state in $U$). $d=1$: ${\rm span}F=\pi^{-1}(\ell)$ ($\dim5$) must be spanned by the states over the line $\ell$, so one needs rank $5$ over some $\pi$-line; the code takes the rank over every line (max $2$). $d=2$: ${\rm span}F=\pi^{-1}(W)$ ($\dim6$), and the images of $F$ span $W$, so $W$ is spanned by two $\pi$-lines, i.e. it is an enumerated plane; the code takes the rank of all states over $W$ for every plane with $\ge6$ states (max $4$). Complete.

Independent re-implementation `nvr_chisub.py` (log `logs/nvr_chisub.log`, 2.8 s; orbit states, Plücker keys, own ranks, rank taken over **all** planes): $\max_T\dim({\rm span}T\cap U)=1$ over all triples at $n=2$; $780$ lines, max rank $2$; $225830$ planes, $22790$ with $\ge6$ states, max rank $4$; the seven-family of [[S34640]] consists of orbit states, has rank $7$ and contains $\phi\otimes\mathbb C^4$. All as in `nv_clifford_exh.log`.

Remark (no fix needed): the Statement's "no six three-qubit stabilizer states span ..." means "no family of at most six"; this follows, since adding states only enlarges the span.

**Verdict (4): Correct.** $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)=7$ for $\phi=|0\rangle+2|1\rangle$.

## 5 Re-runs

All laptop, `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/round52-first-rungs/numerics/<script> ARGS`, Python 3.13.5. Re-running a script rewrites its log, so I compared stdout with the logs as I first read them.

| script (args) | NV log | my run | match |
|---|---|---|---|
| `nv_selftest.py` | 11/0, 1.78 s | 11/0, 1.77 s | identical lines |
| `nv_small.py` | 32/0, 0.02 s | 32/0, 0.02 s | identical lines, including all solve coefficients |
| `nv_rho.py` | 9/0, 0.01 s | 9/0, 0.01 s | identical lines, including the cleaner sizes |
| `nv_wgadget.py 4` | 27/0, 0.22 s | 27/0, 0.21 s | identical lines |
| `nv_star.py 14` | 56/0, 1.1 s | 56/0, 1.16 s | identical; $|E_n|$ and term counts as in NV §1.10 |

Independent scripts (mine, in `numerics/`): `nvr_lib.py` (Clifford orbit, ranks over $\mathbb Z[i]$, canonical keys), `nvr_stab.py` (§1), `nvr_l5.py` (§3, every number agrees), `nvr_chisub.py` (§4, all numbers agree), and `nvr_find.py` (a read-only helper that lists files; no mathematical content). Logs: `logs/nvr_stab.log`, `logs/nvr_l5.log`, `logs/nvr_chisub.log`. Not re-run: `nv_hexad.py`, `nv_clifford.py`, `nv_l5.py`. The last two were replaced by independent re-implementations, and the hexad identity was checked by reading the code (§2).

## 6 Cards S35000–S35002

- **S35000** (constructions): Statement matches what the scripts check, item by item, with the right scope ($\mathbb F_2^4$ for S34760, $H\le4$ for S33000, $7\le n\le14$ for S34734). **Correct.** Its Description finding on S34734 is also correct.
- **S35001** (L5): computation correct. The Statement wrongly calls the $464289$ spaces "spanned by stabilizer states". **Correct with fixes**: replace it by **S35150** (`cards-NVR/`), which has the corrected wording plus the spanned count $13797$. The same wording should be fixed in `NV-verification.md` §1.5 and in the message on line 31 of `nv_l5.py`.
- **S35002** ($\chi_{\rm sub}$ $4$ and $7$): **Correct.**

## Hand-back

The NV referee report is done; one card needs a fix (S35001).
- (1) Stabilizer test: **Correct.** I re-ran the self-test and got the same counts (6, 60, 1080). Against an independently generated Clifford orbit, the rays the test accepts equal the stabilizer rays on $n\le3$. All 36720 four-qubit orbit rays are accepted, and 807840 single-entry phase perturbations are classified correctly. The normal-form criterion does not depend on the choice of basis.
- (2) Constructions: **Correct.** All eleven are built as their cards define them. Every identity is checked exactly over $\mathbb Q(i)$ at all points, never on a sample. S34760 is exhaustive only at $n=4$, and S35000 says so.
- The S34734 Description off-by-one that NV reported is real: $+1$ for $\mathbf 1_{\rm Odd}$, valid for $D_1\ge2$.
- (3) L5 search: **Correct with fixes.** The enumeration is complete and the general-position test is right. My independent re-implementation (`nvr_l5.py`: orbit states, Plücker keys) gives the same 1065 lines, 464289 spaces, the same distribution, and a maximum of 4.
- The fix: S35001's Statement calls the 464289 spaces "spanned by stabilizer states". In fact only 13797 are; the rest are spanned by $W_4$ together with stabilizer states. Fix card S35150 (`cards-NVR/`) replaces S35001. The same wording needs fixing in S35001's title, NV §1.5 and line 31 of `nv_l5.py`.
- (4) $\chi_{\rm sub}$ values 4 and 7 (S35002): **Correct.** The case analysis $d=\dim\pi({\rm span}F)\in\{0,1,2\}$ is complete. `nvr_chisub.py` reproduces 780 lines, 225830 planes (22790 with $\ge6$ states) and maximum ranks 2 and 4, and confirms the seven-family.
- Re-runs through run_capped: `nv_selftest`, `nv_small`, `nv_rho`, `nv_wgadget 4` and `nv_star 14` all match their logs line for line.
- Cards: S35000 Correct, S35001 superseded by S35150, S35002 Correct. Fix ids S35151–S35179 are unused. New referee scripts: `nvr_lib.py`, `nvr_stab.py`, `nvr_l5.py`, `nvr_chisub.py`, plus the read-only helper `nvr_find.py`.
