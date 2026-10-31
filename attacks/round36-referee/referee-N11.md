# Referee N11: round 36, batch S2820-S2825, S2827

Judged from Statement, `uses` and the proof pointer. No referee file and no History section was opened. Nothing was run: S2827 was judged by reading the script and the log in route section 6.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2820 | Correct | yes | Parity of $x_r+x_0$, constancy of coordinates on the hull, and S2420(1) on the projected flat give all three clauses; checked at $d=0$, $r_1=k$. |
| S2821 | Minor | yes for $r_1<k$; at $r_1=k$ the first display of clause 3 is undefined | Bounds and identity hold. Repaired: $1/(k-r_1)$ range; S0740 does not state the cited bound; S2561 gives no equality; $L_{\mathrm{code}}$, $b$, $P^{(3)}$ undefined. |
| S2822 | Minor | yes | Independence, weight law and all counts check by hand. Only slip: the chain $\bigcup_p\Lambda_{k+2pt_*}\subseteq A^{(k)}\setminus\Lambda_k$ is literally false and means points of $F$. |
| S2823 | Minor | yes | Packing bound and weights $k+2\lvert J\rvert$ check by hand. Only slip: the same layer-inside-hull chain. |
| S2824 | Minor | yes | Both clauses proved. S0425 does not state Reed-Muller distance, which is classical; same layer-inside-hull chain. |
| S2825 | Wrong | no | "In particular" fails at $n=18$, $k=2$, $M=171$, $T_*=\mu_0=1$: the only active cell is $\mathbb{F}_2^{18}$, hull dimension $17>d^{\mathrm{hull}}_{\mathrm{cut}}(1)=16$. Clause 1 and the first implication of clause 2 stand. |
| S2827 | Overclaimed | no | Script never tests $\deg(Q\vert_F)=\deg Q$, tests $\lvert A\cap\Lambda_k\rvert\le D_{k-r_1}$ only for $r_1\ge1$, and its array shape $(4096,12)$ is a hard-coded print. The mathematics is proved elsewhere. |

## 2. Clauses that stand

**S2825.**
- Clause 1 in full: all three bullets, including the Kraft inequality.
- The definition of $d^{\mathrm{hull}}_{\mathrm{cut}}$, whose closed form agrees with the recursion $d(m)=d(m+1)+k+1+3m+\lceil\log_2M\rceil+1$.
- The first implication of clause 2: if every $T'\supsetneq T$ whose flat $A_{T'}$ meets $(A_T^{(k)}\setminus\Lambda_k)\setminus U_{\le T_*}$ has $\dim(A_{T'}\cap A_T^{(k)})\le d^{\mathrm{hull}}_{\mathrm{cut}}(|T|+1)$, then $d^{(k)}(A_T)\le d^{\mathrm{hull}}_{\mathrm{cut}}(|T|)$.
- Fails: the "In particular" sentence and its $O_{\mu_0,k}(\log(nM))$.

**S2827.** These stand as script assertions, subject to the log in route section 6:
- item 1;
- the lower bound on ones in item 2, and the count of 720 polynomials;
- in item 3: parity, $C_0=\emptyset$, $0\notin A^{(k)}$ for odd $k$, the $|V_{\mathrm{var}}|$ bound, the $D_{k-r_1}$ bound at $r_1\ge1$, every quotient-code bullet, $q_{\mathrm{swap}}$, and the pivot subflats.

## 3. uses corrections

- **S2820:** listed, never invoked: S2140, S2540. S0047 appears only as "(or S0047)" and is not needed; S2420(1) does the work. S2541 and S2560 are used for definitions.
- **S2821:** S0740 is cited for $N_3\le D_2+\frac13\binom{d_{\mathrm{code}}}{2}$ and does not state it. Use S1640(b), last clause, or the two-line pivot count in the notes. S2542(2) gives the $k=3$ identity and is not listed. S2540 is never invoked.
- **S2822:** listed, never invoked: S2140, S2542, S2820. Only the definition of $A^{(k)}$ (S2541) is used.
- **S2823:** listed, never invoked: S2568. S2560 is reached only through S2821.
- **S2824:** remove S0425, whose Statement is about $a_{\max}$. Reed-Muller distance is a classical fact needing no card. S2421 is never invoked. S2420(1) (the pivot bijection) and S2820(2) are the real inputs.
- **S2825:** listed, never invoked: S2240, S2421, S2422 (the last two only as comparisons). S2545 is not needed, since S2303(2) gives the support bound. S2142 is cited for $P_T^{\ne0}$ but states only $B_T$; see notes. S2420 defines the cell notation and is not listed.
- **S2827:** no correction.

## 4. Notes

**S2820.** Checked: $F_1=\bigcap_x\mathrm{supp}(x)$, because $y_i$ is affine on the hull. $V_{\mathrm{var}}=V_k(A)\setminus F_1$, because two points of the section differ at $i$ exactly when $i$ lies in the support of a direction. $|V_k|\le r_1+(k-r_1)(d+1)=(k-r_1)d+k$. Projection is injective on the hull since all other coordinates are constant, and weight $k$ maps to weight $k-r_1$ because $A\cap\Lambda_k=A^{(k)}\cap\Lambda_k$ (S2541). At $r_1=k$: $d=0$ and $D_0(0)=\binom00=1$, so every display is well formed.

**S2821.** Four slips, each repaired in at most three lines. The bounds themselves hold.
1. Setup allows $r_1\in[0,k]$, but $r_1=k$ iff $d=0$ iff $|A\cap\Lambda_k|=1$. Then $V_{\mathrm{var}}=\emptyset$, $s^{(k)}_{\max}$ is an empty max, S2560 ($d\ge1$) does not apply, and clause 3 contains $1/0$ and $D_{-1}$. Read every clause with $d\ge1$. The outer display is trivial at $d=0$ with empty max $0$. The coordinator should note the sealed range.
2. $N_3\le D_2(c)+\frac13\binom c2$ with $c=d_{\mathrm{code}}$: take pivots $I$ of $\bar A^{(k)}$. Words of pivot weight $\le2$ inject, at most $D_2(c)$. Words of pivot weight 3 lie inside $I$ and form a linear 3-graph on $c$ points, at most $\frac13\binom c2$.
3. S2561 gives only "$\le$" with $E_2N_1^{\mathrm{odd}}$. The identity needs a direct count: $\tilde A=\pi^{-1}(\bar A)$, so a weight-3 point has $u=\pi(x)$ of weight 3 (one point in each of 3 classes) or $u=e_b$ (3 points in $C_b$, or 1 in $C_b$ and 2 in one other class). Set $s_b=0$ if $\bar A$ has no weight-1 word. With $P^{(3)}:=\sum_w\binom{s_w}{2}$, $\binom{s_b}{3}\le s_b\binom{s_b}{2}$ gives the upper bound.
4. $L_{\mathrm{code}}$ is any complement of $V_{\mathrm{pair}}$ in $\mathrm{dir}(A^{(k)})$, with dimension $\dim\pi(\mathrm{dir})=d_{\mathrm{code}}$. S2560 does not define it.

Checked, no repair: $(d_{\mathrm{code}}+1)^2$ via S2541(1) on $\bar A\cap\Lambda_3$; monotonicity of $\frac{m-1}2+\frac1m$ on $m\ge1$; S2562 at $m=1$, where $0\in\tilde A$ cannot occur because $C_0(\tilde A)=\emptyset$.

**S2822.** Hand check: on $K$ weight $k-t_*$; on $P_0$ weight $t_*$ if $|J|$ is even, $0$ if odd; on $\bigsqcup_{j\in J}P_j$ weight $|J|t_*$. Hence $k+2\lfloor|J|/2\rfloor t_*$. $\binom m{2p}+\binom m{2p+1}=\binom{m+1}{2p+1}$, and the sum over $p\ge0$ is $2^m$. For $J\supseteq\{1,2\}$ the weight is at least $k+2t_*$. Repair of the chain, used also in S2823 and S2824: read "$F\subseteq\bigcup_p\Lambda_{k+2pt_*}$ and $F\subseteq A^{(k)}\setminus\Lambda_k$".

**S2823.** $\sum_wr_w=k-r_1$ because $\mathrm{supp}(x_0)\cap V_{\mathrm{var}}=\mathrm{supp}(x_0)\setminus F_1$. $\lfloor(s_w-r_w)/2\rfloor\ge\frac{s_w-1}2-\frac{r_w}2$, and $\sum_{s_w\ge2}(s_w-1)=d^{(k)}_{\mathrm{pair}}$. Integrality gives the ceiling. The disjoint supports give $|y_J|=k+2|J|$ and dimension $q_{\mathrm{swap}}$. Holds at $k=1$ and $d=0$, though S2821 is stated for $k\ge2$: the swap classes do not need it.

**S2824.** $|y|\ge k+1$ on $F_{I_+}$ and $|y|\equiv k$ give $|y|\ge k+2$. Clause 2: a term of the restriction equals $\prod_{S_*}z_j$ only from $S=S_*\sqcup I'$ with $I'\subseteq I_+$, and $|S|\le r$ forces $I'=\emptyset$. So the coefficient stays 1 and the degree stays $r$. A nonzero polynomial of degree $r$ on $\mathbb{F}_2^m$ has at least $2^{m-r}$ ones.

**S2825.** Counterexample: $n=18$, $k=2$, $x_0=e_1+e_2$, $B_j=\{y:y_i=(x_0)_i\ (i<j),\ y_j\ne(x_0)_j\}$ of dimension $18-j$, which partition $\mathbb{F}_2^{18}\setminus\{x_0\}$. With all $\tau_l=1$, evaluating at any point confirms
$$\mathbf 1_{\Lambda_2}=\mathbf 1_{\mathbb{F}_2^{18}}-\sum_{j=1}^{18}\mathbf 1_{B_j}+\sum_{x\in\Lambda_2\setminus\{x_0\}}\mathbf 1_{\{x\}}.$$
$M=1+18+152=171$, $\lceil\log_2M\rceil=8$, $T_*=\mu_0=1$. $L$ = the 152 points, $B_{17}$, $B_{18}$; $H$ = $\mathbb{F}_2^{18}$, $B_1,\dots,B_{16}$. $x_0$ lies in no $B_j$ and is not a listed point, so $\Lambda_2\setminus U_{\le T_*}=\{x_0\}$ and its only $H$-flat is $\mathbb{F}_2^{18}$.
So the only active cell is $T=\{\mathbb{F}_2^{18}\}$, no active cell has $|T|=2$, and the hypothesis of "In particular" holds. But $d^{(2)}(\mathbb{F}_2^{18})=17$ (the even-weight hyperplane) and $d^{\mathrm{hull}}_{\mathrm{cut}}(1)=1+3+3+9=16$. General $n$ gives $n-1$ against $8+\lceil\log_2(n+\binom n2)\rceil$, so the $O_{\mu_0,k}(\log(nM))$ claim fails too.
Attacked: the first implication is not contradicted, because $T'=\{\mathbb{F}_2^{18},B_1\}$ has $\dim(A_{T'}\cap A_T^{(2)})=16>d^{\mathrm{hull}}_{\mathrm{cut}}(2)=1$, so its hypothesis fails. The decomposition is non-minimal, which the card allows.
Cause: that implication needs $\dim(A_{T'}\cap A_T^{(k)})$ for supersets meeting points **outside** $\Lambda_k$, while "In particular" controls only $d^{(k)}(A_{T'})$ of cells active **on** $\Lambda_k$ at $|T'|=\mu_0+1$. The route gives no step between them. $T_*$ is also unbounded in the $O(\cdot)$.
Repair for clause 1: $P_T^{\ne0}$ is not in S2142's Statement, but $g_T^H$ on $A_T$ is a function of the $2|T|$ bits $(\lambda_l,q_l)_{l\in T}$, of degrees 1 and 2, so its non-vanishing indicator has degree at most $3|T|$. $g_T^H|_{F_*}$ is a nonzero combination of $|T|$ $\mathbb{Z}_4$-quadratic phases, so S2303(2) applies.
Repair for clause 2: the route mixes $T'=T(y)\cap H$ with a count of $l'$. Use $T'=T\cup\{l'\}$, reading "meeting" as the flat $A_{T'}$ meeting the region: $|N|\le(|H|-|T|)2^{D}+|L|2^{T_*}<M2^{D}$. If $d<k+1+3|T|$ the conclusion is immediate. Under a cell reading the number of sets $T'$ is not bounded by $M$.

**S2827.** Line references are to `scripts/r31_27_layer_hull_check.py`.
- Line 250 prints the array shape as a literal. The largest array is the $n=11$ grid, $(2048,11)$, so the sealed $(4096,12)$ was never measured.
- Lines 245-246 check only the ones count. No line computes $\deg(Q|_{F_{I_+}})$.
- Lines 95-96 test $D_{k-r_1}$ only inside `if r1 >= 1`, while the card states it for all sections.
- Counts match the code: $3\cdot2\cdot3\cdot40=720$ polynomials, $299+305+295=899$. Sections 299, 305, 295 come from the log; they were not rerun.
- The script and `--floor` exist, so the card is not Unverifiable.

## 5. Flags outside the batch

- 14 cards list S2825 in `uses`: S2826, S2980, S2983, S2984, S2985, S3122, S3125, S3144, S3222, S3223, S3225, S3481, S3540, S3542. A refutation taints them. Any relying on the "In particular" sentence needs a new argument; the others can be re-pointed to a successor sealing clause 1 and the first implication of clause 2.
- S2826 (route Theorem 5.2) invokes only S2825 clause 1, which stands.
- S2983 has "downward induction" in its title and uses S2825: check it for the same outside-layer versus in-layer mismatch.
- S2561 and S2562 cite S0740 for a distance-3 layer bound its Statement does not contain. The bound is the last clause of S1640(b).
- S2422(2) cites S2142 for $P_T^{\ne0}$, which S2142's Statement does not contain.
- Other round-31 computation cards may seal a hard-coded print the way S2827 does; not checked.
