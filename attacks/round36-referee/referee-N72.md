# Referee batch N72 (round 36)

Cards S3720, S3721, S3726, S3727, S3728, S3729, S3730, S3731. Proof pointer: `attacks/round35-repair/succ-14-note.md`. Verdicts were written before reading any History of these cards.

## 1. Table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S3720 | Correct | yes | Divide by $\tau_2(x)$, multiply by $\varpi^e$; $\chi(x)\equiv-\alpha_2/\alpha_1$ mod $\varpi^3$; $\mu_4$ injects; last clause is the identity. |
| S3721 | Correct | yes | Subtraction on $\Omega$; disjointness is all that is used. |
| S3726 | Correct | yes | Each clause rechecked: $e\ge3$ puts $t$ in $\varpi^{-(e-3)}R$; S3720 at $d=3$; $\lvert J\rvert$ drops; parity mod $\varpi$; two top terms and no collapse force a term in shell $e^*-1$ or $e^*-2$. |
| S3727 | Correct | yes | Walsh inversion on $\mathbb F_2^k$ at each fixed $x\notin A$. |
| S3728 | Correct | yes | $\pi(\mathrm{supp}\,\tilde s)=A$; Parseval $\lvert\sigma\rvert^2\lvert U\rvert\lvert A\rvert=2^k\lvert A\rvert2^d$ rederived; $\sigma=\mu_4\varpi^h$; $\dim U\le k$ and triangle inequality give $d\le h\le2d$. |
| S3729 | Wrong | no | Example K below, $L=3$, $k=1$, $\varphi=\mathbf 1$: both regimes hold, $s'_{B^0_a}(\cdot,1)=0$. The cited S2281(2) is false: two collapses at $j=1,3$ return a strand to level $3$. |
| S3730 | Wrong | no | Example K2 below, $L=3$, $k=2$, $\varphi=(-1)^{y_1y_2}$, regime (a), $\gamma=2$: $\lvert F_x\rvert=2\ne4=\lvert\gamma\rvert^2$. Also $k=0$: regime (b) is vacuous, $t_L$ has $\gamma=0$, not $1$. |
| S3731 | Wrong | no | Example K: on $F^0_a\times\{0\}$, $F_{u^0}(x)=\{0\}$ but $F_{B^0_a}(x)=\mathbb F_2$, and $\sigma_{u^0}=1$, $\sigma_{B^0_a}=2$. |

## 2. Clauses that stand

- **S3729.** Stands for the root pair only: $s'_{u^0}(\cdot,z),s'_{u'^0}(\cdot,z)$ are non-zero ([[S2282]](1)) and supported on $G_0\times\{0\}$ ([[S2282]](2)), hence $\mathrm{supp}(\tilde s_{u^0}),\mathrm{supp}(\tilde s_{u'^0})\subseteq A\times\mathbb F_2^k$ by [[S3727]] with non-empty fibres. This is as good as [[S2282]](2), which I did not re-prove (flag below). The rest fails at $L=3$. For $L\le2$ the level-offset step of the note's source survives (the offsets $1$, $3$ of $j=1,2$ do not cancel), but I did not complete that case.
- **S3730.** $\gamma=\sum_{y\in F_x}\varphi(y)$ stands, unconditionally: it is $c=\Phi_\varphi\tilde t$. $\lvert F_x\rvert=\lvert\gamma\rvert^2$ and its two consequences hold under the extra hypothesis (S): $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l,z$. The note's proof is correct then.
- **S3731.** Both clauses hold under the extra hypothesis (S), which gives the cylinder by [[S3727]]. I rechecked the whole proof under (S): the sign laws follow from supports, $x_{u^0}-x_{u'^0}=\gamma$, $x_{B^{j-1}_a}-x_{u'^j_a}=e^j_an^j_a$ and S3720; the three-piece and leaf arguments are right; connectivity is right; $h=d$ follows from [[S3728]](ii).

So the correct form of S3729-S3731 is conditional on (S), and (S) is not a consequence of regime (R).

## 3. `uses` corrections

- S3720, S3721, S3727: none.
- S3726: none. [[S2501]] is cited for the final parity, which the note also proves directly in one line.
- S3728: none needed. The Parseval step uses the referee note in the Evidence of [[S2180]], not its sealed first bullet of (2), which is false (flag below). The slice form also follows from [[S1680]](2).
- S3729: [[S2180]] and [[S2280]] are reached only through [[S2281]], [[S2282]]; [[S0663]] and [[S0562]] (piece basis) are not listed, though [[S0662]] carries [[S0562]].
- S3730: none.
- S3731: none.

## 4. Notes

### Common chain for Examples K and K2

$L=3$, $m=6$, $r=2$, levels in binary ($0=00$, $1=01$, $2=10$, $3=11$), $n=8$. This is the explicit chain of [[S0662]]: $q_0=x_0x_1+x_2$, $F^0_1=\{x_0=x_2=0\}$, $F^0_2=\{x_0=1,x_2=x_1\}$, all $e^k_a=1$, $T^1_a=F^0_a$, $q^1_a=x_3$, $T^2_a=F^1_a$, $q^2_a=x_4$, $T^3_a=F^2_a+w$, $q^3_a=x_5$, with $w=0$ in K and $w=\mathbf e_2$ in K2. In K2 the sets $T^3_1,T^3_2$ stay disjoint ($x_0$ differs) and directions are unchanged, so the chain is still non-degenerate ($\mathbf e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$). Write $r_l$ for the pieces. Strand coordinates, both strands: $x_{B^0_a}=x_{u'^1_a}=\frac18$, $x_{B^1_a}=x_{u'^2_a}=-\frac14$, $x_{B^2_a}=x_{u'^3_a}=\frac12$. Their sum telescopes to $\frac18\mathbf 1_{F^0_a\times0}+\mathbf 1_{H^3_a\times3}$: level $1$ gives $\frac14\mathbf 1_{H^1_a}-\frac14\mathbf 1_{F^1_a}=0$, level $2$ gives $-\frac12\mathbf 1_{H^2_a}+\frac12\mathbf 1_{F^2_a}=0$. Let $E$ be $(Ef)(x,\ell)=f(x+w,\ell\oplus01)$, so $E$ swaps levels $0\leftrightarrow1$, $2\leftrightarrow3$.

**The identity behind both.** $-\frac18Eu'^1_a+\frac14EB^1_a+\frac14Eu'^2_a+\frac12u'^3_a=\frac18\mathbf 1_{(F^0_a+w)\times0}+\mathbf 1_{H^3_a\times3}$. Level $0$: $-\frac18(-1)^{x_3}\mathbf 1_{T^1_a+w}+\frac14\mathbf 1_{F^1_a+w}=\frac18\mathbf 1_{T^1_a+w}$. Level $3$: $\frac14(1+(-1)^{x_4})\mathbf 1_{T^2_a+w}+\frac12(-1)^{x_5}\mathbf 1_{T^3_a}=\mathbf 1_{H^3_a}$, since $H^2_a+w=T^3_a$. Levels $1,2$ are empty. The pieces $B^0_a,B^2_a$ do not appear. So a strand has a second expression with the same coefficients.

### Example K (S3729, S3731)

$w=0$, $c=\mathbf 1_{N_0\times0}+\mathbf 1_{Z_3\times3}$, $x_{u^0}=\frac7{16}$, $x_{u'^0}=-\frac9{16}$. Check: on $Z_0$, $\frac7{16}-\frac9{16}+\frac18=0$; on $N_0$, $\frac7{16}+\frac9{16}=1$. Depth $8=2L+2$ by [[S1541]](1), so $\delta=2$, $\gamma=1$. Take $k=1$, $\varphi=(1,1)$ and $s'_l(\cdot,0)=r_l$ with $s'_l(\cdot,1)$: $u^0$, $u'^0$, $u'^3_a$ unchanged; $B^0_a,B^2_a\mapsto0$; $l\in\{u'^1_a,B^1_a,u'^2_a\}\mapsto-Er_l$. These are stabilizer on $n+1$ qubits (controlled Pauli, or $r_l\otimes\delta_0$, or $r_l\otimes(1,1)$). By the identity $b_1=c=b_0$, so $W^{-1}(\sum x_ls'_l)=c\otimes\delta_0\in\{0,1\}$, a lift by [[S1680]](1), with $\tilde s_{B^0_a}=r\otimes(1,1)$, $\sigma=2$; $\tilde s_{u^0}=r\otimes\delta_0$, $\sigma=1$; $\tilde s_l=r_l-(-1)^yEr_l$, $\sigma=2$ for the shifted three. Regime (a): $\gamma\ne0$, $\mathrm{supp}(b_z)\subseteq S_V$. Regime (b): $B_1(0)=\{0\}\not\ni1$. Conclusions failing: S3729 at $l=B^0_a$, $z=1$; S3731 at $x\in F^0_a\times0$, $l=u^0$, $l'=B^0_a$, and in $\lvert\sigma_l\rvert^2=2^d$.

### Example K2 (S3730)

$w=\mathbf e_2$, so $(F^0_1+w)\sqcup(F^0_2+w)=N_0$. $c=2\cdot\mathbf 1_{N_0\times0}+\mathbf 1_{Z_3\times3}$, $x_{u^0}=\frac{15}{16}$, $x_{u'^0}=-\frac{17}{16}$, depth $8$, $\delta=2$, $\gamma=2$. Take $k=2$, $\varphi(y_1,y_2)=(-1)^{y_1y_2}$, $z=(z_1,z_2)$, and put $g=(-1)^{z_2+z_1z_2}$, with $\ell_1\ell_0$ the level bits:

| piece | $s'_l(\cdot,z)$ |
|---|---|
| $u^0$ | $(-1)^{z_1z_2}u^0$ |
| $u'^0$ | $g\,u'^0$ |
| $B^0_a$ | $\mathbf 1_{z_2=0}\,B^0_a$ |
| $u'^1_a$ | $g\,E^{z_2}u'^1_a$ |
| $B^1_a$ | $g\,(-1)^{z_1\ell_1}E^{z_2}B^1_a$ |
| $u'^2_a$ | $(-1)^{z_1}g\,E^{z_2}u'^2_a$ |
| $B^2_a$ | $\mathbf 1_{z_2=0}(-1)^{z_1(1+\ell_0)}B^2_a$ |
| $u'^3_a$ | $u'^3_a$ |

All are quadratic phases on flats of $(x,\ell,z)$, with entries in $\{0,\pm1\}$ and slice $0$ equal to $r_l$. Then $b_{00}=b_{10}=c$, $b_{01}=2\cdot\mathbf 1_{Z_0\times0}+\mathbf 1_{Z_3\times3}$, $b_{11}=-2\cdot\mathbf 1_{Z_0\times0}+\mathbf 1_{Z_3\times3}$. At $z_2=1$ the root ratio is $-(-1)^{q_0}$, so $\tilde Z_{0,z}=N_0$, cancelled by the strands on $N_0$ through the identity. So $\mathrm{supp}(b_z)\subseteq S_V$ and regime (a) holds. Inverting: $\tilde t=\mathbf 1_{N_0\times0}\otimes\mathbf 1_{y_1=0}+\mathbf 1_{Z_0\times0}\otimes\mathbf 1_{y_1=1}+\mathbf 1_{Z_3\times3}\otimes\delta_{00}\in\{0,1\}$. Check: on $N_0$, $\sum_{y_2}(-1)^{z_2y_2}=1+(-1)^{z_2}$; on $Z_0$, $(-1)^{z_1}(1-(-1)^{z_2})$. Direct check of one entry at $x\in N_0$: $\tilde t(x,11)=\frac12(\frac{15}{16}-\frac{17}{16})-\frac1{16}(-1)^{x_3}+\frac18\mathbf 1_{x_3=0}=0$. For $x\in N_0\times0$: $F_x=\{y_1=0\}$, $\sum_{F_x}\varphi=2=\gamma$, $\lvert F_x\rvert=2$, $\lvert\gamma\rvert^2=4$.

### Per card

- **S3720.** Valid for every integer $e$, including $e\le0$; $D\ne\emptyset$ gives $\zeta$. The $d=2$ remark in the note is right.
- **S3726.** "At most $\lvert J\rvert$" is generous but true. When $J$ has exactly the two top terms, a collapse applies, so that case cannot be terminal.
- **S3728.** "Are the cosets of" means each $F(x)$ is a coset, not that all cosets occur. $\dim U$ makes sense because $W\tilde s$ is a stabilizer multiple, so $U$ is a flat through $0$. Both examples in the Description check.
- **S3729.** The proof is a correct composition, and the fault is in [[S2281]](2): its Possibility B step says a collapsed strand has no piece on level $L$. Offsets $(j-1)\oplus j$ cancel for $j=1,3$. Example K is exactly this. Hence the Description's "the active set is all of $\mathbb F_2^k$ for every piece" is false.
- **S3730.** Needs $b_z(x)=\gamma s'_{u^0}(x,z)$ for all $z$, which needs $\tilde N_{0,z}=N_0$. In K2 it fails at $z_2=1$. The clause "$\varphi=\mathbf 1_k\Rightarrow\gamma=1$" fails at $k=0$ (no $z\ne0$, $c=t_L$, $\gamma=0$; the note's "$\gamma\ne0$ since $0\in B_z(0)$" needs $k\ge1$). For $k\ge1$ I have no counterexample to it; it is unproved.
- **S3731.** Takes supports from S3729, so it falls with it. Nothing else in the proof is at fault.

## 5. Flags outside the batch

- [[S2281]](2) is false: Example K meets hypotheses (i) and (ii) with $k_0(z)=0$, and $o_{B^0_a}=0$. Its proof wrongly says a collapsed strand misses level $L$; also $\tilde Z_j$ then lies on two levels, outside the sealed (1).
- [[S2281]](1): Lemma 2.3(1) covers one coset per strand, but the proof applies it to two. When $\dim(D_1+D_2)=d+1$ (true at $j=1$) a third pattern solves the mod $\varpi$ equation: $u'^j_a$ on the other $D_a$-coset of a common $(D_1+D_2)$-coset.
- [[S2282]](2) rests on the same dichotomy. Its proof treats only $\gamma\not\equiv0$ mod $2$ under (b), and $\gamma o(x)\in B_z(0)$ is not excluded by $\gamma\notin B_z(0)$ for $o(x)=\pm i,-1$. Regime (a) was not rechecked either.
- [[S2283]] uses [[S2281]](2) for its unconditional exclusions; recheck at $L\ge3$.
- [[S3732]]: "every $\sigma_l\in\mu_4$" fails in Example K ($\gamma=1$, $\sigma_{B^0_a}=2$). [[S3733]] rests on S3730.
- Users of S3729-S3731 (10, 2 and 6 cards downstream) need (S) as a hypothesis; I did not read them.
- [[S2180]](2), first bullet: $\dim U=k-d$ is false as sealed ($\tilde s=r\otimes(1,1)$, $\varphi=(1,i)$); the fix stands only in its Evidence.
- [[S3534]] and any card taking cylinder or common fibre size from S3729, S3731 should be checked.
