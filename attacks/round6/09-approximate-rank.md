# R9 — the approximate rank of $W_n$ at constant error (Problem 8.3)

**Summary.** Target: Problem 8.3, is $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$? **No sublinear approximation exists in any class I could reach, and I did not prove there is none; what I did prove is that the problem is not an error-accounting problem at all.** Results. (1) *Weight-one rigidity*: an affine subspace containing $b$ of the points $e_i$ has dimension $\ge b-1$ and contains the whole odd-weight subcube on them; hence $F(W_n)=9/(4n)$ exactly. (2) *The disjoint case is completely solved*: for every decomposition with pairwise disjoint supports, $\delta^2\ge\max\big(1-\frac94\frac rn,\ \frac34-\frac32\frac rn\big)$, **with matching constructions in both regimes** ($r$ disjoint $3$-simplices for $\delta\ge\frac12$; $n-2r$ triples plus $3r-n$ pairs for $\delta\le\frac12$, which recovers $\chi(W_n)=\lceil n/2\rceil$ at $\delta=0$). So $\chi_\delta(W_n)=\frac49n(1-\delta^2)$ exactly in that class — a proof with **no induction and no error propagation**, which is the shape a solution must have. (3) *Numerics*: exhaustive over all $36\,720$ ($n=4$) and near-exhaustive over all $2\,423\,520$ ($n=5$) stabilizer states, plus a rich overlapping simplex dictionary at $n=9$: $F_1(n)=9/(4n)$, $F_r(9)=\frac94\frac rn$ for $r\le3$ — **overlap gains nothing whenever $3r\le n$**; the single place it helps is $F_2(5)=64/75$, a $2.2\%$ gain, whose mechanism is *leak chaining*. (4) *Unconditional consequence*: $r\cdot\sum_j\lvert c_j\rvert^2\ge\frac{4n}9(1-\delta)^2$ for **every** decomposition of **every** approximant; so a sublinear approximation is forced to have unbounded coefficient mass at unit norm. (5) *Exact reduction*: $\Xi(\chi_\delta(W_n))\ge\frac{4n}9\big(\frac{1-\delta}{1+\delta}\big)^2$, $\Xi(r)$ the largest stabilizer extent of a rank-$r$ state — a sublinear approximation **is** a super-linear extent-versus-rank separation; but the method has a hard ceiling of $\Omega(n^{0.792})$ (Remark 15.1). (6) *A separate new result*: $\xi\le\chi$ is **false** — $\psi=(\ket{000}+e^{3i\pi/4}\ket{+\!+\!+})/\sqrt{3/2}$ has $\chi=2$ and $F=5/12$, $\xi=12/5$ (primal LP, dual LP and the certificate $\xi\ge1/F$ all agree); with multiplicativity this gives $\Xi(r)\ge r^{1.263}$. Since *any* polynomial bound on $\Xi$ implies Bravyi--Gosset ($\xi(\ket T)=\sec^2(\pi/8)$, computed), the general quantity is out of reach and **the residual content of Problem 8.3 is the restricted statement $\Xi_W(r,\delta)=O_\delta(r)$ for states concentrated and flat on $E_n$** (Open Lemma L1). Also: Remark 3.4 makes the $O(\log(1/\delta))$ ceiling unconditional for **every** one-term-per-projection induction, R1's cost-free contractions included, so route (ii) of the brief is a dead end. Secondary: $\Xi(\chi_\delta(D^n_2))=\Omega(n^2)$ and approximate tiles compose, so $c^\ast_\delta$ exists for every $\delta<1$. **Verdict: $\chi_\delta(W_n)=\Theta_\delta(n)$, conjecturally $=\frac49n(1-\delta^2)$ for $\delta\ge\frac12$; proved in the disjoint class, unproved in general.**

## 1. Setup and two exact facts

$W_n=n^{-1/2}\sum_{i\le n}\delta_{e_i}$, $E_n=\{e_1,\dots,e_n\}$. A stabilizer state is $s=2^{-d/2}i^{q}\mathbf 1_A$ with $A=p+V$ affine, $\dim V=d$, and $q$ a $\mathbb Z_4$-valued quadratic form on $A$; in particular **$\lvert s\rvert$ is constant on its support**.

### Lemma 1.1 (weight-one rigidity). Proved.
For an affine $A$ of dimension $d$, put $B=\{i\in[n]:e_i\in A\}$ and $b=\lvert B\rvert$. Then $d\ge b-1$.

*Proof.* If $b=0$ there is nothing to prove. Fix $i_0\in B$. For every $i\in B$ we have $e_i+e_{i_0}\in V$, and the $b-1$ vectors $\{e_i+e_{i_0}:i\in B\setminus i_0\}$ are $\mathbb F_2$-linearly independent (a nonempty subset sums to $\sum_{i\in S}e_i+\lvert S\rvert e_{i_0}\ne0$). Hence $\dim V\ge b-1$. $\square$

So a stabilizer state that touches $b$ of the $n$ weight-one points has modulus at most $2^{-(b-1)/2}$ there: **covering many $e_i$ is exponentially expensive in amplitude.**

### Lemma 1.2 (exact stabilizer fidelity of $W_n$). Proved.
For $n\ge3$, $F(W_n):=\max_s\lvert\braket{s}{W_n}\rvert^2=\dfrac{9}{4n}$.

*Proof.* Upper: $\lvert\braket s{W_n}\rvert\le b\,2^{-d/2}n^{-1/2}\le b\,2^{-(b-1)/2}n^{-1/2}$ by Lemma 1.1; $h(b)=b2^{-(b-1)/2}$ takes the values $1,\sqrt2,\tfrac32,\sqrt2,\tfrac54,\dots$ and is maximised at $b=3$ with $h(3)=3/2$. Lower: $A=\{e_1,e_2,e_3,e_1+e_2+e_3\}$ is an affine plane ($=e_1+\langle e_1+e_2,e_2+e_3\rangle$), its uniform superposition $s$ is a stabilizer state with amplitude $\tfrac12$, and $\braket s{W_n}=3\cdot\tfrac12\cdot n^{-1/2}$. $\square$

(Consistent with the paper's $\delta_k\le9/(8k)$: at $k=\chi(W_n)=\lceil n/2\rceil$ one has $9/(4n)=9/(8k)$.)

## 2. An error-free reduction: Problem 8.3 becomes "$\xi\le\mathrm{poly}(\chi)$"

This is route (iii) of the brief: an argument with **no error accounting at all**, hence insensitive to $\delta$.

Write $\lVert\psi\rVert_{\mathrm{St}}=\min\{\sum_j\lvert c_j\rvert:\psi=\sum_jc_js_j,\ s_j\text{ stabilizer}\}$ (the stabilizer atomic norm); the *stabilizer extent* is $\xi(\psi)=\lVert\psi\rVert_{\mathrm{St}}^2$ for unit $\psi$. Recall $F(\psi)\ge1/\xi(\psi)$ for unit $\psi$ (dual pairing), and $\xi$ is a squared norm, so it is convex and Clifford-invariant.

### Proposition 2.1 (approximate extent of $W_n$). Proved.
Let $\lVert W_n-\phi\rVert\le\delta<1$. Then
$$\lVert\phi\rVert_{\mathrm{St}}\ \ge\ \tfrac23\sqrt n\,(1-\delta),\qquad\text{hence}\qquad \xi\big(\phi/\lVert\phi\rVert\big)\ \ge\ \frac{4n}{9}\Big(\frac{1-\delta}{1+\delta}\Big)^2 .$$

*Proof.* $\lVert W_n-\phi\rVert^2\le\delta^2$ gives $2\,\mathrm{Re}\braket{W_n}{\phi}\ge1+\lVert\phi\rVert^2-\delta^2$. Since $\lVert\phi\rVert\ge1-\delta$ and $t\mapsto1+t^2-\delta^2$ is increasing on $t\ge0$, $2\,\mathrm{Re}\braket{W_n}{\phi}\ge1+(1-\delta)^2-\delta^2=2(1-\delta)$. For any decomposition $\phi=\sum c_js_j$, $\mathrm{Re}\braket{W_n}{\phi}\le\sum_j\lvert c_j\rvert\,\lvert\braket{W_n}{s_j}\rvert\le\tfrac{3}{2\sqrt n}\sum_j\lvert c_j\rvert$ by Lemma 1.2. Also $\lVert\phi\rVert\le1+\delta$. $\square$

### Definition. $\Xi(r):=\sup\{\xi(\psi):\lVert\psi\rVert=1,\ \chi(\psi)\le r\}$, the largest stabilizer extent of a rank-$r$ state.

### Corollary 2.2 (the reduction). Proved.
$$\Xi\big(\chi_\delta(W_n)\big)\ \ge\ \frac{4n}{9}\Big(\frac{1-\delta}{1+\delta}\Big)^2 .$$
Consequently:
* if $\xi(\psi)\le\chi(\psi)$ for all $\psi$ (i.e. $\Xi(r)\le r$) then $\chi_\delta(W_n)\ge\frac{4n}{9}\big(\frac{1-\delta}{1+\delta}\big)^2=\Omega(n)$ — **Problem 8.3 settled affirmatively**;
* if merely $\Xi(r)\le Cr^{\alpha}$ then $\chi_\delta(W_n)=\Omega_\delta(n^{1/\alpha})$, a polynomial improvement on the known $\Omega(\log n)$;
* the known $\chi_\delta(W_n)=\Omega(\log(1/F))=\Omega(\log n)$ is exactly the case $\Xi(r)\le2^{O(r)}$ of this scheme.

### Corollary 2.3 (unconditional: no cancellation, no sublinearity). Proved.
Let $\lVert W_n-\phi\rVert\le\delta<1$ and let $\phi=\sum_{j\le r}c_js_j$ be *any* decomposition. Then
$$r\ \cdot\ \sum_j\lvert c_j\rvert^2\ \ge\ \frac{4n}9(1-\delta)^2 .$$
In particular:
* if $\sum_j\lvert c_j\rvert^2\le M$ then $r\ge\frac{4n}{9M}(1-\delta)^2$ — **any approximant of bounded total coefficient mass has linear rank**;
* if $\max_j\lvert c_j\rvert\le Cn^{-1/2}$ (the scale of the pairing decomposition) then $r\ge\frac{2(1-\delta)}{3C}n$;
* decompositions with pairwise disjoint supports have $\sum_j\lvert c_j\rvert^2=\lVert\phi\rVert^2\le(1+\delta)^2$, so this already gives $r\ge\frac49n\big(\frac{1-\delta}{1+\delta}\big)^2$ (Theorem 4.3 sharpens the constant to $\frac49n(1-\delta^2)$).

*Proof.* Cauchy--Schwarz, $\sum_j\lvert c_j\rvert\le\sqrt r\big(\sum_j\lvert c_j\rvert^2\big)^{1/2}$, in Proposition 2.1. $\square$

**Consequence: a sublinear approximation must have $\sum_j\lvert c_j\rvert^2\ge\frac{4n}{9r}(1-\delta)^2=\omega(1)$ while $\lVert\phi\rVert\le1+\delta$** — unbounded cancellation is not merely allowed, it is *forced*. This is the single obstruction, and it is exactly the extent--rank question.

So **the whole of Problem 8.3 for $W_n$ is the single question: how large can the stabilizer extent of a rank-$r$ state be?** No induction, no projections, no error propagation.

## 3. What is known about $\Xi(r)$, and why $W_n$ is the extremal test case

### Proposition 3.1 (conditioning bound). Proved.
Let $\mu(r)=\inf\{\lambda_{\min}(G)\}$ over Gram matrices $G$ of $r$ linearly independent stabilizer states (any number of qubits). Then $\Xi(r)\le r/\mu(r)$.

*Proof.* Let $\lVert\psi\rVert=1$, $\psi=\sum_{j\le r}c_js_j$ with the $s_j$ independent (else drop terms), $V=\mathrm{span}(s_j)$. By duality $\lVert\psi\rVert_{\mathrm{St}}=\max\{\lvert\braket\psi y\rvert:\lvert\braket sy\rvert\le1\ \forall s\}$. For such $y$, $\lvert\braket\psi y\rvert=\lvert\braket\psi{P_Vy}\rvert\le\lVert P_Vy\rVert$. Writing $P_Vy=\sum_ja_js_j$ we have $Ga=w$ with $w_j=\braket{s_j}y$, $\lVert w\rVert\le\sqrt r$, and $\lVert P_Vy\rVert^2=a^*Ga=w^*G^{-1}w\le r/\mu(r)$. $\square$

### Fact 3.2 (the bound is not vacuous but not polynomial either). Proved.
$\mu(2)=1-2^{-1/2}=0.2929$ (stabilizer overlaps are $0$ or $2^{-k/2}$, $k\ge1$). Gram matrices tensorise, so $\mu(p^m)\le\mu(p)^m$ and hence $\mu(r)\le r^{\log_2\mu(2)}=r^{-1.7716}$ along $r=2^m$. **No exponential lower bound for $\mu$ is known to me, and no polynomial one either** — this is exactly where the scheme currently stops.

### Proposition 3.3 ($W_n$ almost certifies $\Xi(r)=\Theta(r)$). Proved.
$\dfrac{4n}{9}\ \le\ \xi(W_n)\ \le\ \dfrac n2$, while $\chi(W_n)=\lceil n/2\rceil$.

*Proof.* Lower: $\xi\ge1/F=4n/9$ (Lemma 1.2). Upper: the pairing decomposition $W_n=\sum_{k\le\lceil n/2\rceil}c_k s_k$ with $s_k=2^{-1/2}(\delta_{e_{2k-1}}+\delta_{e_{2k}})$ and $c_k=\sqrt{2/n}$ gives $\sum_k\lvert c_k\rvert=\lceil n/2\rceil\sqrt{2/n}\simeq\sqrt{n/2}$. $\square$

So $\xi(W_n)/\chi(W_n)\in[8/9,1+o(1)]$: **$W_n$ saturates the inequality $\xi\le\chi$ up to the factor $8/9$.** This says two things.
1. If one wants to refute "$\xi\le\mathrm{poly}(\chi)$", $W_n$ is not a counterexample; and any *sublinear* approximation $\phi$ of $W_n$ would be a state with $\xi(\phi)\ge\frac49n(\frac{1-\delta}{1+\delta})^2$ and $\chi(\phi)=o(n)$, i.e. a **super-linear separation between extent and rank**. Such a separation is not known to exist.
2. Conversely a sublinear approximation is *exactly as strong as* such a separation restricted to this one family. This is the cleanest statement of Problem 8.3 I can find, and it says the problem is not about error accounting at all.

### Remark 3.4 (why the paper's induction is the wrong tool). Proved.
Every rank-decreasing projector $\Pi_{\epsilon Q}$ with $a\ne0$ satisfies $\lVert\Pi_{\epsilon Q}g_n\rVert^2=\tfrac12(\lVert g_n\rVert^2+\epsilon\langle g_n,Qg_n\rangle)=\tfrac12(n+1)+O(1)$, because $Qg_n$ is supported on $(E_n\cup\{0\})+a$, which meets $E_n\cup\{0\}$ in at most $2$ points when $\lvert a\rvert=1$ and in at most $1$ otherwise. So the target loses half its squared norm at **every** step while the absolute error is only non-increasing: after $k$ steps one needs $2^{-k}(n+1)\gg\eta^2=\delta^2n$, i.e. $k\le2\log_2(1/\delta)+O(1)$. **The $O(\log(1/\delta))$ ceiling is intrinsic to any one-term-per-projection induction, whatever is used in place of the restrictions** (R1's cost-free contractions included: they can at best remove the *second* factor $2$, changing $\log_2$ to $2\log_2$).

## 4. An upper bound: the simplex family. Proved.

Nothing was known in the direction of an upper bound for $\chi_\delta(W_n)$ beyond $\chi_0=\lceil n/2\rceil$. Here is the natural family, and it is exactly the one Lemma 1.1 predicts.

For $I\subseteq[n]$ with $\lvert I\rvert=b$ let
$$A_I=\{x:\ \mathrm{supp}(x)\subseteq I,\ \lvert x\rvert\ \text{odd}\},\qquad s_I=2^{-(b-1)/2}\mathbf 1_{A_I}.$$
$A_I=e_{i_1}+\{\text{even-weight vectors supported in }I\}$ is affine of dimension $b-1$, so $s_I$ is a stabilizer state; it contains all $b$ points $e_i$, $i\in I$ (the extremal case of Lemma 1.1) and $2^{b-1}-b$ further points.

### Theorem 4.1. Proved.
Partition $[n]$ into $\lceil n/b\rceil$ blocks of size $\le b$ and set $\phi_b=\lambda\sum_I s_I$. Then for the optimal $\lambda$ (namely $\lambda=\tfrac{b}{2^{b-1}}\cdot\tfrac{2^{(b-1)/2}}{\sqrt n}$, i.e. $u:=\lambda2^{-(b-1)/2}=b2^{1-b}n^{-1/2}$),
$$\lVert W_n-\phi_b\rVert^2=1-\frac b{2^{b-1}},\qquad \chi(\phi_b)\le\Big\lceil\frac nb\Big\rceil .$$
Hence, for $b\mid n$,
$$\boxed{\ \chi_\delta(W_n)\ \le\ \frac nb\quad\text{for}\quad \delta=\sqrt{1-b\,2^{1-b}}\ }$$
and in particular $\chi_{1/2}(W_n)\le n/3$, $\chi_{0.708}(W_n)\le n/4$, $\chi_{0.830}(W_n)\le n/5$; asymptotically $\chi_\delta(W_n)\le(1+o(1))\,n/\log_2\frac1{1-\delta^2}$.

*Proof.* The $A_I$ over disjoint blocks are pairwise disjoint (a common point would have empty support but odd weight). So $\phi_b$ equals $u$ on each of the $\lceil n/b\rceil(2^{b-1}-b)+n$ points of $\bigcup A_I$ and $0$ elsewhere, and with $t=u\sqrt n$,
$$\lVert W_n-\phi_b\rVert^2=n\big(n^{-1/2}-u\big)^2+\frac nb(2^{b-1}-b)u^2=(1-t)^2+\beta t^2,\quad\beta=\frac{2^{b-1}-b}b,$$
minimised at $t=1/(1+\beta)$ with value $\beta/(1+\beta)=1-b2^{1-b}$ since $1+\beta=2^{b-1}/b$. $\square$

At $b=2$ this is the pairing decomposition and $\delta=0$: the family interpolates from the exact decomposition to the trivial $\delta\to1$. **It is linear in $n$ for every constant $\delta<1$**, degrading only in the constant, and a constant-error approximation of sublinear rank would have to beat it by an unbounded factor.

### Theorem 4.3 (sharp for disjoint decompositions). Proved.
Let $\phi=\sum_{j\le r}c_js_j$ with the supports $A_j$ **pairwise disjoint** and $\lVert W_n-\phi\rVert\le\delta$. Then
$$r\ \ge\ \tfrac49\,n\,(1-\delta^2).$$
At $\delta=\tfrac12$ this reads $r\ge n/3$, **exactly matching Theorem 4.1 with $b=3$**: the simplex family is optimal in this class.

*Proof.* Write $m_j=\lvert c_j\rvert2^{-d_j/2}$ (the constant modulus of $c_js_j$ on $A_j$), $b_j=\lvert\{i:e_i\in A_j\}\rvert$, $\gamma_j=b_j2^{-d_j}\in[0,1]$ (the fraction of the mass of $s_j$ sitting on $E_n$), so $\lvert c_j\rvert^2=m_j^2b_j/\gamma_j$ when $b_j\ge1$. By disjointness each $e_i$ is covered by at most one $A_j$ and $\lVert\phi\rVert^2=\sum_j\lvert c_j\rvert^2$, so with $t_j=m_j\sqrt n$
$$\lVert W_n-\phi\rVert^2\ \ge\ \sum_j\Big[b_j\big(n^{-1/2}-m_j\big)^2+\lvert c_j\rvert^2(1-\gamma_j)\Big]+\frac{n-\sum_jb_j}{n}
=\sum_j\frac{b_j}{n}\Big[(1-t_j)^2+t_j^2\tfrac{1-\gamma_j}{\gamma_j}\Big]+\frac{n-\sum_jb_j}{n}.$$
Minimising each bracket over $t_j$ gives $1-\gamma_j$, so $\delta^2\ge1-\frac1n\sum_jb_j\gamma_j$. Finally $b_j\gamma_j=b_j^22^{-d_j}\le b_j^22^{1-b_j}=:\rho(b_j)$ by Lemma 1.1, and $\rho(1)=1,\rho(2)=2,\rho(3)=\tfrac94,\rho(4)=2,\rho(5)=\tfrac{25}{16},\dots$ is maximised at $b=3$. Hence $\delta^2\ge1-\tfrac94\frac rn$. $\square$

**This is the shape a solution of Problem 8.3 should have**: no induction, no error propagation, a $\delta$-dependence of the right form ($r\ge cn(1-\delta^2)$, vacuous only at $\delta=1$), and the only missing ingredient is **overlap between the supports $A_j$**. Section 5 is about exactly that.

## 5. The structure of any constant-error approximant. Proved.

Let $\lVert W_n-\phi\rVert\le\delta$, $\phi=\sum_{j\le r}c_js_j$.

**(S1) Concentration.** $\sum_{x\notin E_n}\lvert\phi(x)\rvert^2\le\delta^2$ and $\sum_i\lvert\phi(e_i)-n^{-1/2}\rvert^2\le\delta^2$: at least a $1-\delta^2$ fraction of the mass of $\phi$ sits on the $n$ points of $E_n$, almost flat. So an approximant is a **low-rank state concentrated and flat on $E_n$**.

**(S2) Full simplices.** If $e_i,e_{i'},e_{i''}\in A_j$ then $e_i+e_{i'}+e_{i''}\in A_j$ (affineness). Hence $A_j\supseteq A_{B_j}$, the *whole* odd-weight subcube on $B_j$: a term touching $b$ points of $E_n$ necessarily carries $2^{b-1}-b$ further points of odd weight, all with the same modulus.

**(S3) Terms inside $E_n$ are tiny.** If $A_j\subseteq E_n$ then $\lvert A_j\rvert\le2$. (An affine $A$ of dimension $\ge2$ inside $E_n$ would contain $e_i,e_{i'},e_{i''}$ and hence, by (S2), the weight-$3$ point $e_i+e_{i'}+e_{i''}\notin E_n$.) Consequently every term with $b_j\ge3$, and every term with $b_j\le2$ and $d_j\ge2$, leaks at least a fraction $1-\gamma_j\ge\tfrac14$ of its own mass off $E_n$, with $\gamma_j=b_j2^{-d_j}$.

So the only way to be sublinear is to let $\Omega(r)$ terms have $b_j=\omega(1)$ and to cancel their $\Omega(1)$-fractions of leaked mass against each other. That is exactly a large-coefficient, large-cancellation decomposition, i.e. large extent at small rank.

### Everything funnels into $\Xi$. Proved.
Every route I tried (the $\ell_1$ count on $E_n$, the flatness count, the leaked-mass count) terminates in the same inequality
$$\sum_j\lvert c_j\rvert\ \ge\ \tfrac23\sqrt n\,(1-\delta)\qquad\text{with}\qquad\lVert\phi\rVert\le1+\delta,$$
because $b_jm_j\le\tfrac32\lvert c_j\rvert$ is exactly saturated at $b_j=3$, $d_j=2$ (Lemma 1.1/1.2). There is no second, independent inequality: **the problem really is $\Xi(r)=O(r)$?** (equivalently, for $V$ the span of $r$ stabilizer states, is $\max\{\lVert P_Vy\rVert^2:\lvert\braket sy\rvert\le1\ \forall s\}=O(r)$?). If $V$ happens to have an orthonormal basis of stabilizer states the answer is $\le r$ on the nose; the content is non-orthogonal spans.

## 6. Numerics: exact best rank-$r$ approximations

`scripts/approx_wstate.py` (exhaustive over all pairs of stabilizer states, $n\le4$) and `scripts/approx_wstate_ls.py` (greedy + swap local search over the full stabilizer set, $n=5$: $2\,423\,520$ states, 6 restarts, all restarts agree). $F_r(n)=\max_{\dim V\le r}\lVert P_VW_n\rVert^2$, $\epsilon_r=1-F_r$ is the squared error.

| $n$ | $F_1$ | $F_2$ | $F_3$ | $\epsilon_1$ | $\epsilon_2$ |
|---|---|---|---|---|---|
| $3$ | $3/4$ | $1$ | $1$ | $1/4$ | $0$ |
| $4$ | $9/16$ | $1$ | $1$ | $7/16$ | $0$ |
| $5$ | $9/20$ | $64/75$ | $1$ | $11/20$ | $11/75=0.14667$ |

* $F_1(n)=9/(4n)$ exactly at $n=3,4,5$ — Lemma 1.2 verified, and **Theorem 4.3 is tight at $r=1$ for every $n$**.
* $F_2(5)=64/75$: the best *disjoint* construction (a $b=3$ simplex plus a pair) gives $\epsilon=3/20=0.15$; the true optimum $11/75=0.1467$ is $2.2\%$ better. **Overlap helps, but only marginally.** Theorem 4.3's bound at $(n,r)=(5,2)$ is $\epsilon\ge0.1$.
* $\chi_\delta(W_n)$ for $n\le5$: $\chi_\delta(W_5)\le2$ iff $\delta\ge\sqrt{11/75}=0.383$, $\le1$ iff $\delta\ge\sqrt{11/20}=0.742$.

## 7. Main theorem: Problem 8.3 $=$ extent versus rank

### Theorem 7.1. Proved.
Let $\Xi(r)=\sup\{\xi(\psi):\lVert\psi\rVert=1,\ \chi(\psi)\le r\}$ be the largest stabilizer extent of a rank-$r$ state. Then for every $\delta<1$ and every $n$,
$$\text{(a)}\qquad \Xi\big(\chi_\delta(W_n)\big)\ \ge\ \frac{4n}9\Big(\frac{1-\delta}{1+\delta}\Big)^2,\qquad\qquad \text{(b)}\qquad \Xi(r)\ \ge\ \frac{4n}9\,F_r(n),$$
where $F_r(n)=\max_{\dim V\le r}\lVert P_VW_n\rVert^2$. Consequently:
1. **If $\Xi(r)=O(r)$ then $\chi_\delta(W_n)=\Omega_\delta(n)$** and Problem 8.3 is settled affirmatively; $\Xi(r)\le r$ (i.e. $\xi\le\chi$) gives the explicit $\chi_\delta(W_n)\ge\frac{4n}9\big(\frac{1-\delta}{1+\delta}\big)^2$.
2. **Conversely, a sublinear approximation ($\chi_\delta(W_n)=o(n)$ for some fixed $\delta<1$) forces $\Xi(r)/r\to\infty$**: it *is* a super-linear separation between stabilizer extent and stabilizer rank.
3. More generally $\Xi(r)\le Cr^\alpha$ gives $\chi_\delta(W_n)=\Omega_\delta(n^{1/\alpha})$.

*Proof.* (a) is Prop. 2.1 applied to the optimal approximant, whose rank is $\chi_\delta(W_n)$. (b): if $\phi\in V$ is the maximiser then $\lvert\braket{W_n}\phi\rvert\le\frac3{2\sqrt n}\lVert\phi\rVert_{\mathrm{St}}$ by Lemma 1.2 and the definition of the atomic norm, so $F_r(n)=\lvert\braket{W_n}{\hat\phi}\rvert^2\le\frac9{4n}\xi(\hat\phi)\le\frac9{4n}\Xi(r)$. For 2., take $r_n=\chi_\delta(W_n)=o(n)$ in (a). $\square$

### Corollary 7.2 (numerical lower bound on $\Xi$). Proved.
$F_2(5)=64/75$ (Section 6) gives $\Xi(2)\ge\frac{20}9\cdot\frac{64}{75}=\frac{1280}{675}=1.8963$. So already at $r=2$ the inequality $\xi\le\chi$ would be saturated to within $5.2\%$, **and $W_5$ is the witness**. Likewise $F_1(n)=\frac9{4n}$ gives $\Xi(1)=1$ exactly (sharp).

### Remark 7.3. Sketch.
$\Xi$ is supermultiplicative wherever extent is multiplicative ($\xi(\psi_1\otimes\psi_2)=\xi(\psi_1)\xi(\psi_2)$ is known for tensor factors on at most three qubits), since $\chi$ is submultiplicative. Hence $\Xi(r)\ge r^{\log_2\Xi(2)}$ along $r=2^m$, and Corollary 7.2 gives $\Xi(r)\ge r^{0.9232}$. **If $\Xi(2)>2$ then $\xi\le\chi$ is false and this route cannot reach $\Omega(n)$** — and Section 13 shows exactly that, $\Xi(2)\ge12/5$. Deciding $\Xi(2)$ is a finite computation: any two stabilizer states are Clifford-equivalent to $\ket{0^m}\otimes\ket{0^k}$ and $\ket{0^m}\otimes\ket{+^k}$, and $\xi$ ignores stabilizer tensor factors, so
$$\Xi(2)=\sup_{k\ge1}\ \max_{a,b\in\mathbb C}\ \xi\big(a\ket{0^k}+b\ket{+^k}\big).$$

## 8. How strong is "$\Xi(r)=O(r)$"? — an honest calibration. Proved.

### Proposition 8.1. Proved.
$\Xi(r)\le Cr$ for all $r$ implies $F(\psi)\ge\frac1{C\chi(\psi)}$ for every state, i.e. **the Mehraban--Tahmasbi fidelity--rank conjecture $\delta_k\ge1/(Ck)$ in its strongest form**, and hence
$$\chi(\ket T^{\otimes n})\ \ge\ \frac1C\,\xi(\ket T)^n=\frac1C\sec^{2n}(\pi/8)=2^{0.2284n-O(1)},$$
the Bravyi--Gosset conjecture. *(Proof: $F\ge1/\xi\ge1/\Xi(\chi)$; and $\xi(\ket T)=\sec^2(\pi/8)=1.171573$, computed exactly by LP in `scripts/approx_extent1q.py`, with $\xi$ multiplicative on one-qubit factors.)*

So Theorem 7.1(1) in full generality is **not** a usable route: the sufficient condition is harder than the target of the whole subject. Note also that this corrects a natural guess: $\xi(\ket T)$ is $\sec^2(\pi/8)=1.1716$, *not* $1+\tan(\pi/8)=\sqrt2$; $\ket T$ saturates $\xi=1/F$ and is therefore **useless** as a candidate counterexample to $\xi\le\chi$ (its extent is far below its rank).

### What is actually needed. Proved.
Only the restricted quantity matters:
$$\Xi_W(r,\delta)=\sup\Big\{\xi(\psi):\ \chi(\psi)\le r,\ \psi\ \text{a unit vector with}\ \textstyle\sum_{x\notin E_n}\lvert\psi(x)\rvert^2\le\tfrac{\delta^2}{(1-\delta)^2},\ \psi\big\vert_{E_n}\ \text{flat to within}\ \delta\Big\},$$
i.e. the extent--rank question **restricted to states concentrated and flat on $E_n$** (structure (S1)). Theorem 4.3 proves $\Xi_W(r,\delta)=O(r)$ for decompositions with disjoint supports, and Corollary 7.2 plus Section 6 show the restricted quantity is already $\ge1.896$ at $r=2$. **Open Lemma L1: $\Xi_W(r,\delta)=O_\delta(r)$.** This is the precise residual content of Problem 8.3, and unlike $\Xi(r)=O(r)$ it does not imply Bravyi--Gosset (all the states involved have polynomial rank).

### Numerics on $\Xi(2)$ (`scripts/approx_Xi2.py`).
Two stabilizer states are Clifford-equivalent to $\ket{0^{n-k}}\otimes\ket{0^k}$ and $\ket{0^{n-k}}\otimes\ket{+^k}$, and $\xi$ ignores stabilizer tensor factors, so $\Xi(2)=\sup_k\max_{a,b}\xi(a\ket{0^k}+b\ket{+^k})$. LP (dual, $64$-gon relaxation, valid lower bounds):

| $k$ | $1$ | $2$ | from $F_2(5)$ |
|---|---|---|---|
| $\max\xi$ | $1.2565$ | $1.5973$ | $\ge1.8963$ |

**Superseded by Section 13**: the correct $k=3$ value is $\xi=12/5=2.4$ (the table's $k=1,2$ entries stand), so $\Xi(2)\ge12/5>2$ and $\xi\le\chi$ is **false**.

## 9. The mechanism of overlap, read off the $n=5$ optimum. Proved (computation).

The exact optimal rank-$2$ approximant of $W_5$ ($F_2=64/75$) is $\phi=0.8348\,s_1+0.6559\,s_2$ with
$$s_1=\tfrac12\big(\delta_{e_1}+\delta_{e_4}+\delta_{e_5}+\delta_{p}\big),\qquad
s_2=\tfrac12\big(\delta_{e_2}+\delta_{e_3}-\delta_{p}-\delta_{1^5}\big),\qquad p=e_1+e_4+e_5 .$$
$s_1$ is the $b=3$ simplex of Theorem 4.1; $s_2$ is an affine plane that covers the two remaining points of $E_5$ **and cancels $s_1$'s leak at $p$ with the opposite sign**, at the price of a new leak at $1^5$. So the mechanism of overlap is *leak chaining*: each new term covers new points of $E_n$ and cancels the leak of the previous one.

**Why chaining does not go sublinear (heuristic, consistent with $\chi(W_n)=\lceil n/2\rceil$).** A term of dimension $d$ covers $b\le d+1$ points of $E_n$ and carries $2^d-b$ other points, so it can cancel at most $2^d-b$ old leaks and creates that many new ones; to cancel it must match moduli, which forces the coefficients to grow by $2^{1/2}$ per level of $d$. The bookkeeping "new points covered per term" never exceeds $d+1$ while the leak budget grows like $2^d$, and the *exact* theorem $\chi(W_n)=\lceil n/2\rceil$ says that with perfect cancellation the best possible rate is $2$ points per term. Overlap bought $2.2\%$ at $(n,r)=(5,2)$, not a factor.

## 10. Secondary target: $\chi_\delta(D^n_2)$, and the graph reformulation

Everything above transfers verbatim with $F(W_n)=9/(4n)$ replaced by $F(D^n_2)=225/\big(32\binom n2\big)$ (round 4).

### Proposition 10.1. Proved.
For $\lVert D^n_2/\lVert D^n_2\rVert-\phi\rVert\le\delta$, $\ \xi(\hat\phi)\ge\frac{32}{225}\binom n2\big(\frac{1-\delta}{1+\delta}\big)^2$, hence
$$\Xi\big(\chi_\delta(D^n_2)\big)\ \ge\ \frac{32}{225}\binom n2\Big(\frac{1-\delta}{1+\delta}\Big)^2 .$$
So $\Xi(r)=O(r)$ would give $\chi_\delta(D^n_2)=\Omega(n^2)$ — in particular $\chi(D^n_2)=\Theta(n^2)$, $\chi(W_m\otimes W_m)=\Theta(m^2)$ and Conjecture H on this family. By Proposition 8.1 that hypothesis also implies Bravyi--Gosset, so this is a calibration, not a route.

### Proposition 10.2 (approximate tiles). Sketch.
Let $K_n$ be edge-decomposed into $N$ cliques $K^{(1)},\dots,K^{(N)}$ on $s$ vertices, so $D^n_2=\sum_t D^{(t)}$ with $D^{(t)}$ the Dicke state of $K^{(t)}$ (embedded with $\ket0$ off the block) and $\binom n2=N\binom s2$. If each $D^{(t)}$ is replaced by a rank-$\rho$ approximant $\phi_t$ **supported on vectors of weight $\ge2$ inside its block**, with $\lVert D^{(t)}-\phi_t\rVert\le\delta\sqrt{\binom s2}$, then the error vectors are pairwise orthogonal (two blocks meet in at most one vertex, so their subcubes meet only in $\{0\}\cup\{e_v\}$, which the weight-$\ge2$ hypothesis excludes), whence
$$\Big\lVert D^n_2-\sum_t\phi_t\Big\rVert^2\le N\delta^2\binom s2=\delta^2\binom n2,\qquad \chi_\delta(D^n_2)\le N\rho .$$
**Approximate tiles compose exactly like exact ones**; hence $c^\ast_\delta=\inf_s\chi_\delta(D^s_2)/(s(s-1))$ exists for every fixed $\delta$, and $c^\ast_\delta>0$ for all $\delta<1$ is equivalent to $\chi_\delta(D^n_2)=\Theta(n^2)$. Without the weight hypothesis the cross terms live only on $\{0\}\cup E_n$ and can be absorbed at a constant loss. The simplex family of Section 4 has no direct $D_2$ analogue because $\{x:\lvert x\rvert=2,\ \mathrm{supp}(x)\subseteq I\}$ is not affine; the correct analogue is a $K_s$-tile plus its own leak.

## 11. Where it breaks, open lemmas, verdict

### Where it breaks
Every attack on Problem 8.3 that I found — the $\ell_1$ count on $E_n$, the flatness count, the leaked-mass count, and the paper's induction with R1's cost-free contractions substituted for the restrictions — terminates at the **same** inequality, $\sum_j\lvert c_j\rvert\ge\frac23\sqrt n(1-\delta)$ with $\lVert\phi\rVert\le1+\delta$, saturated exactly by the $b=3$, $d=2$ simplex. The missing step is always the same: bounding $\sum_j\lvert c_j\rvert$ by $O(\sqrt r)\lVert\phi\rVert$, i.e. controlling how ill-conditioned a family of $r$ stabilizer states can be. That quantity ($\mu(r)$, Prop. 3.1) is **exponentially small already at $r\le6$** on $3$ qubits (`scripts/approx_wstate.py mu`: $\mu\le0.293,0.134,0.0341,0.0188,0.00736$ for $r=2,\dots,6$, a decay of roughly $2^{-1.3r}$), so Prop. 3.1 by itself recovers only the known $\Omega(\log n)$. The extent $\Xi(r)$ is much smaller than $r/\mu(r)$ (near-dependence of stabilizer states typically produces *stabilizer* states: e.g. $\ket{00}+\ket{++}-\sqrt2\ket{0+}=\tfrac1{\sqrt2}(\ket{0-}+\ket{1+})$, extent $1$ at $r=3$), but no polynomial upper bound on $\Xi$ is known to me.

### Open lemmas
* **L1 (the whole problem).** $\Xi_W(r,\delta)=O_\delta(r)$: a state of rank $r$ with $\ge1-\delta^2$ of its mass flat on $E_n$ has stabilizer extent $O_\delta(r)$. Proved for disjoint supports (Theorem 4.3, with the sharp constant $9/4$). Equivalent to $\chi_\delta(W_n)=\Omega_\delta(n)$.
* **L2 (partly settled, Section 13).** $\Xi(2)\ge12/5$; is $\Xi(2)=\sup_k\max_{a,b}\xi(a\ket{0^k}+b\ket{+^k})$ finite and what is it? More importantly: is $\Xi(r)=\Theta(r^{1.263})$, i.e. is the $\ket{000}+\omega\ket{+\!+\!+}$ tensor power extremal?
* **L3 (sharpened by Section 14).** Is $F_r(n)=\frac94\frac rn$ exactly whenever $3r\le n$? True for $r=1$ and all $n$ (Lemma 1.2), true for $r\le3$ at $n=9$ against a rich overlapping dictionary, and proved for all disjoint decompositions (Theorem 14.1).
* **L4 (conjecture, sharp form).** $\chi_\delta(W_n)=\lceil\frac49n(1-\delta^2)\rceil$ for $\delta\ge\frac12$ and $\lceil\frac n2(1-\frac23\delta^2)\rceil$ for $\delta\le\frac12$ — i.e. the disjoint optimum of Theorem 14.1 is the truth. Known: upper bound always, lower bound in the disjoint class, and numerically at $(n,r)=(9,\le3)$ and $(4,\cdot),(5,1)$; **false as stated at $(n,r)=(5,2)$ by $2.2\%$**, so the right conjecture is asymptotic.

### Verdict
**No sublinear approximation was found, and I believe there is none: $\chi_\delta(W_n)=\Theta_\delta(n)$ (Conjecture).** Evidence: (i) Theorem 4.3 proves $r\ge\frac49n(1-\delta^2)$ for all disjoint-support decompositions, with the *sharp* constant, matched exactly by Theorem 4.1 at $\delta=\frac12$; (ii) exhaustive/near-exhaustive optimisation over all stabilizer states for $n\le5$ shows overlap improves on the disjoint optimum by only $2.2\%$ at the one place it can be measured; (iii) the exact theorem $\chi(W_n)=\lceil n/2\rceil$ says that even *perfect* cancellation buys only $2$ points of $E_n$ per term, and the $n=5$ optimum shows the approximate mechanism is the same leak-chaining; (iv) a sublinear approximation would be a super-linear extent-versus-rank separation (Theorem 7.1(2)) — **but see Remark 15.1: such separations do exist ($\Xi(r)\ge r^{1.263}$), so this is evidence only against a very sublinear approximation, not against $n^{0.8}$.**
**What I could not do is prove it**, and Section 8 explains why the obvious sufficient condition is too strong (it implies Bravyi--Gosset). The problem's real content is Open Lemma L1, an extent--rank statement for states concentrated on $E_n$; it is *not* an error-accounting problem, and the paper's remark that the loss of a factor $2$ per step is intrinsic is correct but is a statement about the wrong method (Remark 3.4 makes the ceiling $O(\log(1/\delta))$ unconditional for every one-term-per-projection induction, contractions included).

**Net for the paper:** Problem 8.3 should be restated as Open Lemma L1, with Theorem 4.1 (the simplex upper bound $\chi_\delta(W_n)\le n/b$, $\delta^2=1-b2^{1-b}$) and Theorem 4.3 (the matching disjoint lower bound $\frac49n(1-\delta^2)$) as the new content.

## 12. Numerical verification of Theorem 4.1 (`scripts/approx_simplex_verify.py`)

Every term is checked to be a *uniform superposition over an affine subspace* (support is a coset, size a power of $2$, closed under differences), hence a genuine stabilizer state, and the achieved error is computed exactly:

| $n$ | $b$ | rank | $\lVert W_n-\phi_b\rVert^2$ | predicted $1-b2^{1-b}$ | $\delta$ |
|---|---|---|---|---|---|
| $6$ | $2$ | $3$ | $0$ | $0$ | $0$ |
| $6,9,12$ | $3$ | $2,3,4$ | $0.25$ | $0.25$ | $0.5$ |
| $12$ | $4$ | $3$ | $0.5$ | $0.5$ | $0.7071$ |
| $10$ | $5$ | $2$ | $0.6875$ | $0.6875$ | $0.8292$ |
| $12$ | $6$ | $2$ | $0.8125$ | $0.8125$ | $0.9014$ |

All match the formula exactly. (At $b=2$ this is the exact pairing decomposition, $\delta=0$, rank $\lceil n/2\rceil$.)

## 13. NEW: $\xi\le\chi$ is false — an explicit rank-$2$ state of extent $12/5$. Proved (finite computation, primal and dual agree).

Let $\omega=e^{3i\pi/4}$ and
$$\psi\ =\ \frac{\ket{000}+\omega\,\ket{+\!+\!+}}{\sqrt{3/2}},\qquad \lVert\ket{000}+\omega\ket{+\!+\!+}\rVert^2=2+2\cos(3\pi/4)2^{-3/2}=\tfrac32 .$$
It is a superposition of **two** stabilizer states, so $\chi(\psi)=2$ (it is not itself stabilizer). Then
$$F(\psi)=\tfrac5{12},\qquad \xi(\psi)=\tfrac{12}5=2.4\ >\ 2=\chi(\psi).$$

*Certificates.* (i) $\lvert\braket{000}\psi\rvert^2=\tfrac23\lvert1+\omega2^{-3/2}\rvert^2=\tfrac23\big(1-2^{-1/2}2^{-1/2}\cdot\ldots\big)=\tfrac23\cdot\tfrac58=\tfrac5{12}$, and an exhaustive maximisation over all $1080$ stabilizer states on $3$ qubits gives $F=5/12$ exactly; since $\xi\ge1/F$ this gives $\xi\ge12/5$. (ii) The primal LP $\min\sum_j\lvert c_j\rvert$ over all $1080$ atoms (inner $48$-gon relaxation, so the value is $\ge\sqrt\xi\cos(\pi/48)$) returns $1.545903$, i.e. $\xi\le2.4000$. (iii) Independently the dual LP (outer $64$-gon, `scripts/approx_Xi2.py`) returns $\xi\ge2.396$. The three agree: $\xi(\psi)=12/5$.

### Corollary 13.1. Proved.
$\Xi(2)\ge\tfrac{12}5$. **The inequality $\xi(\psi)\le\chi(\psi)$ is false**, already at rank $2$ and on $3$ qubits, and Corollary 7.2's $\Xi(2)\ge1.8963$ (from $W_5$) is not the extremal example.

### Corollary 13.2. Sketch (uses multiplicativity of $\xi$ for $\le3$-qubit tensor factors).
$\Xi(2^m)\ge(12/5)^m$, i.e. $\Xi(r)\ge r^{\log_2(12/5)}=r^{1.2630}$. Hence:
* $\Xi(r)=O(r)$ is **false**, so Theorem 7.1(1) in the form $\xi\le C\chi$ is not merely hard, it is wrong;
* the general-$\Xi$ route gives at best $\chi_\delta(W_n)=\Omega(n^{0.7918})$, and only if the matching upper bound $\Xi(r)=O(r^{1.263})$ could be proved;
* but **any** polynomial bound $\Xi(r)=O(r^\alpha)$ still implies $\chi(\ket T^{\otimes n})\ge(\xi(\ket T)^n/C)^{1/\alpha}=2^{0.2284n/\alpha-O(1)}$, i.e. Bravyi--Gosset. So the general quantity $\Xi$ is out of reach in both directions, and Section 8's conclusion stands, strengthened: **only the restricted $\Xi_W$ (Open Lemma L1) can settle Problem 8.3.**

*(This corrects Remark 7.3 and the $\Xi(2)=2$ guess in Section 8; the table there should read $k=1:1.2565$, $k=2:1.5973$, $k=3:2.4$.)*

## 14. NEW: the disjoint case is completely solved, and the numerics say it is the truth

### Theorem 14.1 (sharp two-regime bound, disjoint supports). Proved.
For $\phi=\sum_{j\le r}c_js_j$ with pairwise disjoint supports and $\lVert W_n-\phi\rVert=\delta$,
$$\delta^2\ \ge\ \max\Big(1-\frac94\frac rn,\ \ \frac34-\frac32\frac rn\Big),$$
and **both regimes are attained**: with $x$ disjoint $3$-simplices $A_I$ ($\lvert I\rvert=3$) and $y$ disjoint pairs, $x+y=r$,
$$\delta^2=1-\frac{\tfrac94x+2y}{n}\quad\text{(each block using its own optimal coefficient }t_j=\gamma_j),$$
maximise $\tfrac94x+2y$ subject to $3x+2y\le n$: for $3r\le n$ take $x=r$ (all triples), giving $\delta^2=1-\frac94\frac rn$; for $3r>n$ take $x=n-2r$, $y=3r-n$, giving $\delta^2=\frac34-\frac32\frac rn$. The second regime hits $\delta=0$ exactly at $r=n/2$, **recovering $\chi(W_n)=\lceil n/2\rceil$**.

*Proof of the bound.* As in Theorem 4.3, $\delta^2\ge1-\frac1n\sum_jb_j\gamma_j$ with $b_j\gamma_j=b_j^22^{-d_j}\le\rho(b_j)=b_j^22^{1-b_j}$, $\rho=1,2,\tfrac94,2,\tfrac{25}{16},\dots$; also $\sum_jb_j\le n$ (disjointness). Maximise $\sum\rho(b_j)$ over $r$ terms with $\sum b_j\le n$: $\rho(b)\le\tfrac94$ gives the first bound, and $\rho(b)\le\tfrac32+\tfrac b4$ for all $b\ge1$ (equality at $b=2,3$) gives $\sum\rho\le\tfrac32r+\tfrac n4$, the second. $\square$

So in the disjoint class, $\chi_\delta(W_n)=\tfrac49n(1-\delta^2)$ for $\delta\ge\tfrac12$ and $=\tfrac n2\big(1-\tfrac23\delta^2\big)$ for $\delta\le\tfrac12$, exactly.

### Numerical check against overlapping decompositions (`scripts/approx_simplex_search.py`).
At $n=9$, local search over a dictionary of $A_I$-supported stabilizer states with all real quadratic phase patterns for $\lvert I\rvert\le5$ (overlaps allowed):

| $r$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|
| $F_r(9)$ found | $0.25$ | $0.5$ | $0.75$ | $0.9167$ |
| $\frac94\frac rn$ (Thm 14.1) | $0.25$ | $0.5$ | $0.75$ | $1$ |

**The disjoint optimum is attained exactly for $r=1,2,3$ ($3r\le n$) and overlap gains nothing.** ($r=1$ matches the global optimum $F_1=9/(4n)$ of Lemma 1.2.) The only place overlap was seen to help is $n=5$, $r=2$, where $3r>n$ and the gain was $2.2\%$.

## 15. Barrier and corrected verdict

### Remark 15.1 (the extent method has a hard ceiling). Proved, modulo Corollary 13.2.
Theorem 7.1(2) says a sublinear approximation forces $\Xi(r)=\omega(r)$. **That is no longer a contradiction**: by Corollary 13.2 $\Xi(r)\ge r^{1.2630}$ already. Concretely, $\chi_\delta(W_n)=\Theta(n^{0.792})$ would give $\Xi(r)\gtrsim r^{1.263}$, exactly the known growth. Hence:
$$\textbf{the extent/fidelity method cannot prove more than }\chi_\delta(W_n)=\Omega\big(n^{1/1.263}\big)=\Omega(n^{0.7918}),$$
and even that needs the (unknown, and Bravyi--Gosset-hard) matching upper bound $\Xi(r)=O(r^{1.263})$. The method is *consistent with* a sublinear approximation of rank about $n^{0.79}$. This is the exact analogue for $\chi_\delta$ of the $\mathrm{sfc}$ ceiling for coefficient-blind methods and of R2's Efficiency Principle for projection methods; it should be recorded in the paper.

### Corrected verdict.
* **Answer conjectured: $\chi_\delta(W_n)=\Theta_\delta(n)$**, sharply $\frac49n(1-\delta^2)$ for $\delta\ge\frac12$ (Conjecture; the upper bound is Proved, the lower bound is Proved in the disjoint class and verified numerically at $n\le9$ for all $r$ with $3r\le n$).
* **Not proved, and not provable by the two natural methods.** Projection inductions are capped at $O(\log(1/\delta))$ unconditionally (Remark 3.4). The extent method is capped at $\Omega(n^{0.79})$ unconditionally (Remark 15.1). A proof needs the restricted extent statement L1, i.e. an argument that uses the *concentration of $\phi$ on $E_n$* and not only its overlap with $W_n$ — Theorem 14.1 is exactly such an argument in the disjoint case (it uses the leaked mass, a quantity invisible to $\xi$), and extending it to overlapping supports is the whole problem.
* **The search for a sublinear approximation (route A) failed** at $n\le9$ over the full stabilizer set ($n\le5$) and over a rich overlapping simplex dictionary ($n=9$), and the exact theorem $\chi(W_n)=\lceil n/2\rceil$ plus the two-regime disjoint formula (which reproduces $n/2$ at $\delta=0$) make a sublinear family implausible. But Remark 15.1 shows the standard tools would not see one of rank $n^{0.8}$, so this is not decided.
* **Spin-off worth publishing separately:** $\xi\le\chi$ is false (Section 13); $\xi(\ket T)=\sec^2(\pi/8)$ so $\ket T$ is extremally *bad* as a counterexample; the witness is $\ket{000}+e^{3i\pi/4}\ket{+\!+\!+}$ with $\xi/\chi=6/5$.
