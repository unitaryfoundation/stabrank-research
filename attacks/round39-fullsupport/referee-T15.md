# Referee T15 (line L08): S4520, S4521, S4522, S4523, S4524

Proof note: `attacks/round39-fullsupport/L08-note.md`. Every step below was rechecked by hand, with no computation.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4520 | Correct | yes | Triple identity and (1.1) checked; induction base $n=3,5$ and $m,p$ ranges recomputed; even $n$ by restriction; lower bound is Chevalley-Warning on the fibre of $0$ with normalised quadrics. |
| S4521 | Correct | yes | Fourier expansion of $F$ on $\mathbb F_2^{r}$ gives $2^{r(n)}$ real quadratic phases, since $\sum_iu_iq_i$ is a quadric. Rests on S4520; $k=0,n$, $n=1,2,3$ and zero target checked. |
| S4522 | Correct | yes | Upper bounds verified directly. Third difference (2.2) and the two-circle step hold; $\sigma$ of a hyperplane is $0$ or $-4$. I rederived $s=3$ by a second route, using $f|_H$ linear. |
| S4523 | Correct | yes | $\rho=3$: $v_\pi(\det M)=3$. $\rho=0$: depth at most 4. Lemma 2.4 gives real $c$ for $\rho=1,2$; the class splitting, parity step and final contradictions all hold. S1481 clause exact. |
| S4524 | Correct | yes | Minimal real decomposition: $\pm1$ determinants and cofactors give $v_2(c_j)\ge-2$ at $s=4,5$, so $D\le4<5$ against S1481. $s\le3$ is excluded by S4522. |

## Notes

**S4520.** Lemma 1.2 by weight: $(\pi,\theta)=(0,0),(1,0),(0,1),(1,1)$ for $|y|=0,1,2,3$. Lemma 1.3 counts $3p+(m-p)=n$ and gives $m$ output bits. In Theorem 1.4, $3(n-2)\ge n$ iff $n\ge3$, so $m\le n-2$; $p\ge1$; $p\le m$ iff $n\le3m$. Recomputed: $n=3$: $(m,p)=(1,1)$; $n=5$: $(3,1)$; $n=7$: $(3,2)$; $n=9$: $(3,3)$; $n=27$: $(9,9)$, giving 2, 3, 4, 5, 14. Example $n=5$, $x=11111$: $\theta_1=1$, $y=111$, $\pi=1$, $\theta(y)=1$, total $1+2+2=5$. $x=11110$: total $0+2+2=4$. Chevalley-Warning needs $\sum\deg<n$, here $2r<n$, and $q_i(0)=0$; then a second zero $x\ne0$ has $q(x)=q(0)$, so $|x|=0$. For odd $n$ the bounds coincide. Small cases: $r(1)=1$, $1\le r(2)\le2$.

**S4521.** $F$ is defined on the image of $q$ and arbitrary elsewhere. The count is at most $2^{r(n)}$, and $(-1)^q$ with a constant term is a scalar times a phase. $n=3$: the four phases $1,(-1)^\pi,(-1)^\theta,(-1)^{\pi+\theta}$ span the 4-dimensional symmetric space, as they must. Description, not sealed: $C\ge2$ in S1485 follows from $n-1\le D\le C\log_2(2^{\lfloor n/2\rfloor+1}+1)$ with S1481 and S1482(a). Rechecked.

**S4522.** $\frac12(1-(-1)^{(1+x_1)(1+x_2)})$ checked at all four points. $Q(1)\le2$ is $\frac12(1+(-1)^x)$. $Q(3)\le Q(4)\le4$ by the tensor square and restriction. (N1), (N2), (2.2) rederived: $a$ is an integer polynomial of degree at most 2 mod 4. $s=3$ checked line by line: $\alpha_1\sigma_1+\alpha_2\sigma_2\equiv0$; $\sigma_2\equiv2$ gives $\alpha_1\equiv2\alpha_2$; $\sigma(\{c\cdot x=1\})=-4$ for $c=111$ and $0$ otherwise. Second route: if $\phi_2$ has a nonzero linear part $\ell$, constancy on the coset $\{\ell=1\}$ forces $f=a_2/2$ to be linear on $H=\{\ell=0\}$, so $\alpha_1=0$. Then $\phi_3$ cannot repair $P_1\ne(1,1)$. The real case gives a quadric equal to $1$ off $0$, of degree 3. Same conclusion.

**S4523.** Lemma 2.2(a): $b=0,i,i-1,-1$ for $a=0,1,2,3$ recomputed; $b\bmod\pi=a\bmod2$. With $s=4$ this gives $n\le3$. S1481 applies as sealed: $c_j\in\mathbb Q(i)$, $\mu_4$-valued primitive phases, $f=\delta_0$, degree $n$. Lemma 2.4: rows on $K\setminus0$ are $\pm1$; if $\dim W\le2$ there are at most two rows, and $u$ with $u\cdot p_1=u\cdot p_2=1$ gives a quadric of degree $\dim K\ge3$. Case $\rho=1$: $|E|=|O|=2$; $f$ constant on $K'$ makes $f|_K$ linear; the parity step gives $R_1=R_2\ni0$, a subspace of dimension at least 3, against $Q(3)=4$. Case $\rho=2$: both classes have size 2 at each of 3 points; the count 6 gives $e_2,e_3,e_4$ the three nonzero functionals; $\psi_{1,x}=1$ and the class $\{1,j\}$ force $\phi_j|_K$ to be a character. Then 4 characters against 8 Fourier coefficients. Cases $\rho=0,3$ are Lemma 2.2. All of $\rho\le3$ is covered.

**S4524.** $M$ is $\pm1$ and invertible by (N1), and normal form stays real. $s=4$: $|\det M|\in\{8,16\}$, cofactors divisible by 4, so $v_2(c_j)\ge2-4=-2$. $s=5$: $|\det M|\le5^{5/2}<56$, $16\mid\det M$, so $|\det M|\in\{16,32,48\}$, $v_2\le5$; cofactors divisible by 8, so $v_2(c_j)\ge3-5=-2$. $v_\pi=2v_2$ on $\mathbb Q$, so $D\le4$. Direct check: the coefficient of $x_1\cdots x_5$ in $(-1)^q$ has $v_2\ge3$, so each $c_j(-1)^{q_j}$ contributes $v_2\ge1$, while $\prod_i(1-x_i)$ has coefficient $-1$.

**Description slips, not sealed.** S4524: "Hadamard's bound gives $|\det M|\le48$" is loose: Hadamard gives $<56$, and 48 needs $16\mid\det M$. The note has it right. S4522: "Upper bounds are tensor products" omits $Q(1)$ and the restriction for $Q(3)$. Neither affects a verdict.

**`uses` corrections:** none. Chevalley-Warning and Hadamard's inequality are classical, not cards. All cited old cards are in good status: S1481 refereed, S0001 and S0041 definitions.

## Flags

- New cards relied on: S4521 uses S4520; S4523 and S4524 use S4522. Both were checked in this batch.
- Note sections 3 and 4 and Remark 2.6 (cards S4525-S4529) are outside this batch. I noticed no error there, but did not referee them.
