# Referee R33 (round 37)

Date 2026-10-31. Batch: S4132, S4140, S4144, S4155, S4162, S4193.

Each verdict rests on the Statement, `uses` and the listed proof pointers. No card History was read, and no referee file was opened except those that are a card's own proof pointer. Checks are by hand. No script was run.

## 1. Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4132 | Correct | yes | All four $\varpi^3$ regimes recomputed, including $c$ at gap 1. Containment, Möbius on weights $\le2$, Reed-Muller, Kraft and the forcing bound all check. $s_0\le1$ and empty intersections are harmless. |
| S4140 | Minor | yes | Clause 1 with $Z\ge0$ and clause 2 re-derived, including 130/131. Slip: at $m=2$ the note cites S2242(2) when the cell may be empty; a direct $\varpi^3$ count repairs it. |
| S4144 | Correct | yes | Clause 1: $X=d-k-3m+2$, $|L|2^{T_*}\le2^{X-2}$, one piece holds $\frac342^X/M$. Clauses 2 and 3 follow from S2560, S2761, S4042 and the $\mathbb Z_4$ expansion. |
| S4155 | Correct | yes | $\tilde r_{12}\le2r_{12}+2$ with S4261(2) gives clause 1. Hyperplane rank drop and Dickson give clause 2. Clause 3 is S4154(1) with $|\mathcal F_{\mathrm{iso}}|\le m\le M$. |
| S4162 | Correct | yes | $s_i$ strictly increase, so step costs are distinct terms; S3880's contrapositive gives each step. Padding is injective for fixed $j$; the hockey-stick identity gives the closed form. |
| S4193 | Correct | yes | Translation law (T) and all three core cases re-derived; six classes confirmed by an orbit count of the 32 phases. Odd-$k$ split, contraction law and slice identity check directly. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and all clauses hold.

## 3. `uses` corrections

- **S4132.** Invoked, not listed: S0001 or S0041, since the bit split needs $\tau_l$ to be Clifford phases, which the setting of S2400 does not say. Listed, never invoked: S2740 ($\mathbb F_2$ Möbius suffices). S4130: its Statement is not invoked; the note uses only the low and high bit degrees inside the proof of route 23, Theorem 3.1(1). S2400 supplies notation only.
- **S4140.** S2782 supplies the setting only. S2242(2) can be dropped once the direct count in the notes replaces it. Listed S4262(1) correctly replaces the refuted S2341(1) that Z7 still names.
- **S4144.** None. S2620 enters only through S2621; S0001 and S0004 are notation.
- **S4155.** None. The Description names refuted S2340(2); the listed S4261(2) is the card that carries the formula.
- **S4162.** S0001 is never invoked directly. S4040 enters only through S3880. S3887 supplies the tree only.
- **S4193.** Listed, never invoked: S1684, since the slice identity is a direct sum and (1) is an analogy. S1681 supplies the term and the $k=2$ class list.

## 4. Notes

**S4132.** With $\mu_4\cong(R/\varpi^3)^\times$ (valuations of $1-\eta$ are $\infty,1,2,1$), $h\equiv u_1(1-\eta)+\varpi^\delta u_3\omega_{13}$. Regimes: $\delta\ge3$ or $|T|=2$ gives $\eta=1$; $\delta=2$ gives $\eta=-1$, since $2u_1\equiv\varpi^2$ and $2\varpi^2\equiv0$; $\delta=1$ gives $\eta=\pm i$ with $1-i=-i\varpi$, $1+i=\varpi$, then equality of units in $R/2$, so $w_1+\ell_{13}=a_1+a_3+1$ where $u_j\equiv i^{a_j}$. The $v_\varpi\ge-e_{\mathrm{sh}}$ bound uses a cell point of $A_T$, which need not lie in $\mathcal Q_0$. Forcing: the sum is $\ge\frac18$ over $N=|H_{\mathrm{deep}}|-|T|$ terms, and $N=0$ is excluded by the same sum. Only blemish: $\log_2(8|L|)$ needs $L\ne\emptyset$; for $L=\emptyset$ the Kraft sum is $\ge\frac14$ and the bound is stronger.

**S4140.** Clause 1: $D_k(d)\le2d^k$ for $d\ge2k$, since successive terms of $\sum d^j/j!$ at least double. Also $d'\le\dim A_T$, and the contradiction step needs $\rho\ge1$, which $g(x_0)=1$ gives. Clause 2: $3(m-1)\le12\sqrt{m\log_2(2m)}$ up to $m=130$ ($387\le387.5$) and fails at $131$ ($390>389.3$). The count $|W_T|<M2^D\le2^{d-\lceil b^*(m)\rceil-2}$ needs $|L|+|\mathcal W\setminus T|\le M-1$, true since $T\ne\emptyset$.
Slip and repair, $m=2$, $e\ge e_{\mathrm{sh}}+3$: S2242(2) is sealed under a non-empty 2-cell, which (a) does not assume. Direct: $u_1+u_2\zeta\equiv0\pmod{\varpi^3}$ fixes $\zeta$ uniquely, so the zero set of $P$ lies in one atom. If $\zeta$ is constant, $P$ is constant, so $P\not\equiv0$ gives $P\equiv1$; otherwise S4262(1) gives density $\le\frac34$.

**S4144.** $P_T^{\ne0}$ has degree $\le3(m-1)$ on $A_T$ and $g(x_0)=1$, so S2824(2) applies with $r\le3(m-1)$. Hull points have parity $k$, which gives the $\Lambda_{k+2}\cup\dots$ claim. The strict second hypothesis gives $d\ge T_*+k+3m+\lceil\log_2M\rceil$, so $X\ge T_*+\lceil\log_2M\rceil+2$. Points of the flat with $g\ne0$ miss $\Lambda_k$, so they lie in $U$ or in $H\setminus T$. Then $\dim(A_{l'}\cap F)\ge X-1-\lceil\log_2M\rceil$. Clause 2: $u$ has support off $x_0$, so $|y|=k+|u|$, and even pairs in one column class lie in $\mathrm{dir}(A_T)$. Clause 3: shells give $c_0$, $a_r$, $2b_{rs}$ mod 4.

**S4155.** $\widetilde B_1-\widetilde B_2=B_{\beta_{12}}+\ell\otimes\ell$ (recomputed), so the rank on $W_{12}$ is at most $2r_{12}+2$, and the exponent in S4261(2) is at most $1+c_1+c_2+2R_0+2$. Clause 2: an alternating form loses rank 0 or 2 on a hyperplane. Dickson on $A_{12}$, fixing one coordinate of each of the $r'$ hyperbolic pairs, gives the partition; S2524(1) is only that fact. Clause 3: distinct flats number at most $m$. Spot check of S4154(1): $|S_{12}|\ge\frac142^{d_{12}}$ at $r_{12}\ge2$, each flat $\le2^{d_{12}-r_{12}}$. If $r_{12}>R_0\ge\lceil\log_2M\rceil+3$ then $2^{r_{12}-3}>M\ge m$.

**S4162.** Step exists: $d_i\ge\dim F_0-\mathrm{Codim}_{\max}(r_0,\mu_{\max})>T_*+3\mu_{\max}+\lceil\log_2M\rceil+1>A+T_*+\lceil\log_2M\rceil+1$, and if every proper piece had $\dim(A_l\cap F_i)\le d_i-A-\lceil\log_2M\rceil-1$ then S3880 empties the bad locus. So some piece has codimension $\le A+\lceil\log_2M\rceil\le3s_i+\lceil\log_2M\rceil+1$. The new piece joins $F_{\mathrm{full}}$, so $s_{i+1}\ge s_i+1$. First bullet: $s_0<\dots<s_{q-1}\le s_q-1$ gives $\mathrm{Codim}_{\max}(r_0,s_q)$. Edge $\mu_{\max}=r_0$: no step; both bullets hold at $q=0$. Clause 2: two leaves with equal padded word and labels would be ancestor and descendant, impossible. Edge $m_*=0$: root alone, count 1.

**S4193.** (T) checked from $a\oplus b=a+b-2ab$. Case $\mathrm{rad}\subseteq\ker\ell$: $\ell=\Omega(\cdot,f)$, translation by $f$ adds $a$, by $e$ adds $a+b$, and these reach $\alpha=\beta=0$ without touching $P^\perp$. Case $e\in\mathrm{rad}$, $\ell(e)=1$: block translations by $c\in\ker\ell$ fix the core since $\Omega(e,c)=0$. $k=2$: the 32 phases up to $\lambda$ split into orbits of size $1,3,4$ ($\ell=0$) and $6,6,12$ ($\ell\ne0$), so six classes without using conjugation, matching S1681's list. Clause 2: factors of a product stabilizer state are stabilizer up to a scalar, since they are slices; so S1320(1) applies. Each $\Phi_{\varphi_{k-j}}\tilde s_l\ne0$ because its further contraction is $\sigma_lr_l\ne0$, so $t^{(j)}$ is a lift in $V$. "Lift in $V$" here allows non-$0/1$ entries, as in S1684(1).

## 5. Flags outside the batch

- `attacks/round36-referee/Z7-note.md`, S4140 and the $m=2$ step, names S2341(1), which is refuted (superseded by S4262).
- S4155's Description names S2340(2), which is refuted (superseded by S4261).
- Route 25, Definition 3.1 table: the row $m=116$, "Crossover", is wrong. $12\sqrt{116\log_2232}\approx362.3>345$; the true crossover is $m=130/131$.
- No card states the bit degrees of a $\mathbb Z_4$-quadratic form (low bit $\le1$, high bit $\le2$). S4132 takes them from inside a proof.
- Decomposition settings S2240, S2400 and S4130 do not say the phases are Clifford. Only S0041 does.
