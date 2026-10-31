# Referee N120 (round 36): successors S4290-S4295

Date 2026-10-31. Pointers read: `attacks/round36-referee/Y13-note.md`, `attacks/round30-structure/31-referee26-off-support-lifts.md`, `attacks/round35-repair/succ-14-note.md`. Verdicts below were written before any History or referee file was opened. No script run: every check is by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4290 | Correct | yes | Y13 Section 3 is complete: invariance under $D_1+D_2$ plus coset sizes gives (A)/(B)/(C); exclusivity through $g_{\kappa\oplus\Delta_j}$; $E=\emptyset$ forces all four slices to zero since $D_1\ne D_2$. |
| S4291 | Correct | yes | (1) by induction with S4290 at $E=\emptyset$ and leaf parity; (2) by valuations of $x_B+\rho x_{u'}$ for $\rho\in\mu_4$; (3) by Walsh inversion and Parseval. |
| S4292 | Correct | yes | (S) plus S3727 gives the cylinder; $\sigma_lr_l(x)\ne0$ gives non-empty fibres. |
| S4293 | Correct | yes | $\gamma=c(x)=\Phi_\varphi\tilde t(x)$ needs no (S); Parseval under (S) gives $|F_x|=|\gamma|^2$; the two corollaries follow. |
| S4294 | Correct | yes | Sign laws of S4291(2) reduce each point to two terms of negative valuation; every overlap is covered; the strands link all pieces; S3728 gives $d$ and $|\sigma_l|^2=|F_l(x)|$. |
| S4295 | Correct | yes | $|F_x|=1$, $F_x=F_{u^0}(x)$, so $d=0$, $\sigma_l\in\mu_4$; $\tilde r_l=\sigma_l^{-1}\tilde s_l$ meet every hypothesis of S1542. |

No Statement goes beyond its pointers.

## 2. Clauses that stand

All clauses of all six cards.

## 3. `uses` corrections

- S4290, S4291, S4292, S4293, S4294: none. Each listed card is invoked, and nothing else is needed. $\sigma_l\in\mathbb Z[i]$ in S4294 and S4295 is immediate from $\mu_4$ entries (normalisation of S0100).
- S4295: add S4292. Its Statement is set there; it is reached anyway through S4293 and S4294, so no status changes.

## 4. Notes

### S4290

All steps of Y13 Section 3 rechecked. (F1): a slice is $0$ or $\mu Pr_l$ (S1680(2)), so $u'$ gives one $D_a$-coset on one level, $B$ one on each of two levels $p,p\oplus\Delta_j$. (F2): $D_1\ne D_2$ since $G_j=T^j_1\sqcup T^j_2$ is not a flat. For $k\ne\kappa$, $g_k=s_1|_k=s_2|_k$ is $D_1+D_2$-invariant and $s_a|_k$ has size $\le2^{d+1}$, so $g_k\ne0$ forces (C), and $k'=k\oplus\Delta_j=\kappa$ because a single coset cannot equal a non-zero $g_{k'}$. If all $g_k=0$, then (A) or (B). Exclusive: (C) has $g_{\kappa\oplus\Delta_j}=\mathbf 1_Q\ne0$. At $E=\emptyset$, $s_1=s_2$ on level $\kappa$ would be a coset of both $D_1$ and $D_2$ unless empty; (A) has $s_a\ne0$. So the exclusion of (C) is rightly not claimed, and nothing else is claimed.

### S4291

(1) The Level-0 Lock needs $v(x_{u^0})=v(x_{u'^0})=v_0$ exactly, while S1541(3) states only $\le-3$; Y13 Section 5 supplies it: $v(P)=v_1$ from integrality on $F^0_a$, then $2x_{u^0}=P+\gamma$ gives $v_1-2=v_0$, also at $L=1$. The induction on $j$ reduces $\varpi^{-v_j}b_z$ mod $\varpi$ with the lower pieces zero and $-v_j\ge1$; all level-$j$ coefficients have valuation exactly $v_j$. Then $b_z=0$ against $b_z\equiv c$ and $x_{B^{L-1}_a}=\frac12e^L_a(h^L_a+n^L_a)\notin\mathbb Z[i]$.

(2) With $\rho\in\mu_4$: $x_B+\rho x_{u'}=e\,n+(1+\rho)x_{u'}$ is integral at $\rho=-1$, has valuation $v_j+2<0$ at $\rho=1$, and $v_j+1<0$ at $\rho=\pm i$ because $v_j\le-3$ for $j\le L-1$. Under (S) exactly two pieces cover $N^j_a\times j$ and exactly three cover $H^j_a\times j$, since $T^j_1\cap T^j_2=\emptyset$. The root is the same with $P$, $\gamma$. The range stops at $L-1$, where the argument stops.

(3) Walsh inversion at fixed $x$; $|o_{u^0}(x)|=1$ by (S); Parseval; a Gaussian integer of norm $2^f$ is $\mu_4\varpi^f$. Sanity: $\tilde t=c_0\otimes(1,1)$, $\varphi=(1,i)$ (succ-14 Section 8) gives $\gamma=\varpi$, $|F_x|=2$.

### S4292, S4293

S4292 is S3727 applied to $f=\tilde s_l$; non-empty fibres from $\sigma_lr_l(x)\ne0$. It is non-vacuous: $\tilde s_l=r_l\otimes\delta_0$ satisfies (S). S4293: the first formula is $\Phi_\varphi\tilde t=c$ and $c=x_{u^0}-x_{u'^0}$ on $N_0\times0$, no (S). Under (S) the size law also covers $\gamma=0$ (empty fibre). At $\varphi=\mathbf 1_k$, $\gamma=|F_x|=\gamma^2$.

### S4294

Every overlap checked: $N_0$; $Z_0$ (three pieces); $N^j_a$; $H^j_a$ (three pieces); $T^L_a$ (two pieces, no sign law needed); strands are disjoint on each level. Each case leaves two terms of negative valuation, and $v(\hat s_l(x,y))\le0$ on a fibre, so a $y$ in one fibre only gives non-integral $\tilde t(x,y)$. The sealed S3728 gives $v(\sigma_l)=d$ only; $|\sigma_l|^2=2^d$ is in its proof (succ-14 Section 5), and more directly Parseval at fixed $x$ with $|s'_l(x,z)|=1$ gives $|\sigma_l|^2=|F_l(x)|$. Normalisation of $\tilde s_l$ is S0100's, so the clause is well posed.

### S4295

$\tilde r_l=\sigma_l^{-1}\tilde s_l$ have $\mu_4$ entries, $\Phi_\varphi\tilde r_l=r_l$, $\tilde t=\sum_lx_l\tilde r_l$, and the piece basis is a ray basis: all hypotheses of S1542. The value clause is also direct: all pieces through $x$ share one singleton fibre. The bound $2L+3$ is S0921 for values in $\mu_4\cup\{0\}$, checked in its Statement.

### Counterexample check

Opened after the verdicts above. Neither example affects them: S4291(2),(3) and S4292-S4295 are conditional on (S).

**Example K3 (Y13 Section 2, against S2282(2)): VALID.** Chain legal: $F^0_1\sqcup F^0_2=\{q_0=0\}$; $T^3_1,T^3_2$ differ in $x_0$; $\mathbf e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$, so $Z_k$, $G_k$ are not flats; $m=L+3$. Valuations $-8,-8,-6,-6,-4,-4,-2,-2$ match $v_j$ with $\delta=2$. Slice 0: level $00$: $N_0$ gives $-\frac1{16}+\frac{17}{16}=1$, $Z_0$ gives $-\frac{18}{16}+\frac98=0$. Level $01$: $\frac98+\frac18-\frac14=1$ at $x_3=0$, $\frac98-\frac18=1$ at $x_3=1$. Level $10$: $0$. Level $11$: $\mathbf 1_{H^3_a}$. So $c$ is $0/1$, depth $8$, $\gamma=1$. Slice 1: each of the eight table rows recomputed from $X$, $E$; level $01$: root $1$ on $Z_0$, $-\frac98$ on $N_0$, and $(F^0_1+w)\sqcup(F^0_2+w)=N_0$ (both have $q_0=1$, total size $2^5$) cancels it. Level $00$: $\mathbf 1_{N_0}$ by the same two sums. Level $10$: no piece. Level $11$: $\frac14(1+(-1)^{x_4})\mathbf 1_{F^1_a+w}=\frac12\mathbf 1_{T^3_a}$, plus $\frac12(-1)^{x_5}\mathbf 1_{T^3_a}$. So $b_1=b_0=c$, $\tilde t=c\otimes\delta_0$.

Stabilizer check in $(x,\ell,z)$, each row a phase on a flat: $s'_{B^1_a}$ has phase $(-1)^{za}$ on a flat with $a$ the level coordinate; $s'_{u'^0}$, $s'_{u'^2_a}$ carry $(-1)^z$; $B^2_a$ is $r\otimes\delta_0$; $u'^3_a$ is $r\otimes(1,1)$. All $\mu_4$-valued with slice $0$ equal to $r_l$. Regime (a): $\gamma\ne0$, $\mathrm{supp}(b_z)\subseteq S_V$. Regime (b): $\delta=2$, $B_1(0)=\{0\}\not\ni1$. And $o_{u^0}=\mathbf 1_{\ell=01}$, so $k_0(1)=01$. S2282(2) is false; it stays refuted. Cascade recomputed: $\tilde Z_{0,1}=N_0\times01$, $\tilde Z_{1,1}$ on level $00$, $\tilde Z_{2,1}$ on level $11$, strand levels $01\to00\to11\to11$, as in Y13.

**Example K (`referee-N72.md` Section 4; Y13 Section 1; against S2281(2), S3732): VALID.** $w=0$; $x_{u^0}=\frac7{16}$, $x_{u'^0}=-\frac9{16}$, strand coordinates $\frac18,\frac18,-\frac14,-\frac14,\frac12,\frac12$. Slice 0: $\mathbf 1_{N_0}$ on level $00$ ($\frac7{16}-\frac9{16}+\frac18=0$ on $Z_0$), levels $01,10$ vanish, $\mathbf 1_{H^3_a}$ on level $11$. Depth $8$, $\gamma=1$. Slice 1: $u^0,u'^0,u'^3_a$ unchanged, $B^0_a,B^2_a\mapsto0$, the rest $\mapsto-Er_l$. Level $00$: strand sum $-\frac18(-1)^{x_3}+\frac14\mathbf 1_{x_3=0}=\frac18$ replaces $B^0_a$. Levels $01,10$ empty. Level $11$: $\frac14(1+(-1)^{x_4})\mathbf 1_{F^1_a}+\frac12(-1)^{x_5}\mathbf 1_{F^2_a}=\mathbf 1_{H^3_a}$. So $b_1=c$. All $s'_l$ are stabilizer. Direct entry test at $x\in F^0_a\times00$, for $y=0,1$ and $x_3=0,1$: $\sum_lx_l\hat s_l(x,y)=0$, as $c\otimes\delta_0$ requires.

Against S2281(2): at $z=1$, $o_{u^0}=u^0$, $k_0=0$, (i) and (ii) both hold, and $o_{B^0_a}=0$; false. Cascade: (B) at $j=1$, (A) at $j=2$ with $\kappa=00$, (B) at $j=3$ with $\kappa=11$; $\Delta_1=\Delta_3=01$ is what returns the strand to level $11$. The route's step "a collapsed strand has no piece on level $L$" is the error.

Against S3732: all hypotheses of S3729 hold under (a) and (b), $\gamma=1\in\mu_4$. $\tilde s_{B^0_a}=B^0_a\otimes(1,1)$ with $\mu_4$ entries forces $\sigma_{B^0_a}=2\notin\mu_4$; false as sealed. Its clauses $c(x)\in\{0\}\cup\mu_4$ and $\chi(c)\le2L+3$ hold for this $c$. Both S2281(2) and S3732 stay refuted.

## 5. Flags outside the batch

- S3732 Evidence says the counterexample is in `Y13-note.md`, "under this card". Y13 has no such entry; it is Example K of `referee-N72.md`. Fix the pointer.
- S3728's sealed Statement gives $v(\sigma)$, not $|\sigma|^2=2^h$, which S4294 needs. It is in the proof, and Parseval gives it. Worth one sentence in S3728's Description.
- S1541(3) seals $v(x_{u^0}),v(x_{u'^0})\le-3$, while S2280 and route 31 use the exact value $v_0$. The derivation is only in Y13 Section 5.
