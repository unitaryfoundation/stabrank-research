# Claim: SA_T (S41673) for spans made of far clusters, in every dimension

Agent D, 2026-12-02 (run 10). Card ids reserved: S42860 to S42899.

## Card and link to the goals

S41673 (question SA_T, live): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every
stabilizer span $W$? Refereed one-hop chains: S41671 to S41800 and S41812 to S41810. Even a
polynomial form $\mathrm{cap}_W\le(\dim W)^CF^n$ would give exponential approximate rank via
S41671, so every general-dimension form is worth carding.

## Why this card, what is new

Known: SA_T in dimension 2 (S41819), when $\dim W\ge\xi^D$ (S42041), for some product and
block-product spans (S42043, S42045), and for delimited 3-dimensional cases (S42042; S42740 to
S42742 in PR 77, not yet merged). Nothing covers spans of arbitrary dimension that are not
close to a single code. Stabilizer codes are cheap: a code of dimension $2^D$ captures at most
$\xi^DF^n$, with $\xi=1/F\approx1.17<2$. Far-apart pieces should therefore add up.

## Method

1. A cluster bound. Let $W\subseteq C_1+\dots+C_r$ with $C_j$ stabilizer codes and
   $\mathrm{cap}_{C_j}\le a_jF^n$. Let $\eta_{ij}=\|P_{C_i}P_{C_j}\|$, and let $\lambda$ be the
   least eigenvalue of the matrix $I-(\eta_{ij})_{i\ne j}$. Then
   $\mathrm{cap}_W\le(\sum_ja_j)F^n/\lambda$ (NORM-BASED).
2. A closed form $\eta_{ij}^2\in\{0,2^{-(r_i-\mathrm{rank}\,H_{ij})}\}$ for stabilizer codes,
   where $H_{ij}$ is the subgroup of $G_i$ that commutes with $G_j$.
3. Corollaries:
   - SA_T in any dimension $d$ when the spanning stabilizer states are pairwise at distance
     $m\ge2\log_2(d-1)+c$, with the top states counted;
   - SA_T for unions of pairwise far codes, each filling $\xi^{D_j}$ (extends S42041).
4. A fresh referee.

## Log

- 2026-12-02: claim opened (PR 85).
- 2026-12-02: proofs written in `README.md#01-far-clusters`: Theorem A (cluster bound), Lemma B
  (overlap of two stabilizer codes), Theorem C (SA_T survives far sums with slack),
  Corollary D (pairwise far stabilizer states, any $d$), Corollary E (far stabilizer codes).
  Carded as S42860 (A), S42861 (B), S42862 (C and E) and S42863 (D). Fresh referee
  started: `referees.md#02-referee-s42860-s42863`.
- 2026-12-02: referee verdicts: S42860, S42861 and S42862 Correct; S42863 Correct with
  minor fixes (S42861 added to its `uses`; digits in the proof file). Applied, all four set
  to refereed.
- Next: what this does not reach is dense spans whose pairs sit at distance about
  $2\log_2d$ or less. A sharper Gram bound would be needed there, using that stabilizer
  overlaps come with phases in $\{\pm1,\pm i\}$ and support structure. Not started.

# 01-far-clusters

## SA_T for sums of far pieces, in every dimension

Notation. $\psi$ is any vector; from Section 3 on, $\psi=|T\rangle^{\otimes n}$ with $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)$, $\xi=1/F=4-2\sqrt2$, $\theta=12-8\sqrt2$. For a subspace $V$, $P_V$ is the orthogonal projector and $\mathrm{cap}_V(\psi)=\|P_V\psi\|^2=\max_{x\in V,\|x\|=1}|\langle x|\psi\rangle|^2$. Top states are the $2^n$ products $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$.

### 1. The cluster bound (NORM-BASED)

**Theorem A.** Let $V_1,\dots,V_r$ be subspaces of a Hilbert space and $\psi$ a vector. Put $\eta_{ij}=\|P_{V_i}P_{V_j}\|$ for $i\ne j$. Let $M$ be the real symmetric $r\times r$ matrix with $M_{ii}=1$ and $M_{ij}=-\eta_{ij}$, and suppose $\lambda=\lambda_{\min}(M)>0$. Then the sum $V_1+\dots+V_r$ is direct, and every subspace $W\subseteq V_1+\dots+V_r$ has
$$\mathrm{cap}_W(\psi)\le\frac1\lambda\sum_{j=1}^r\mathrm{cap}_{V_j}(\psi).$$
By Gershgorin, $\lambda\ge1-\max_i\sum_{j\ne i}\eta_{ij}$.

*Proof.* Let $x\in V_1+\dots+V_r$, and write $x=\sum_jx_j$ with $x_j\in V_j$ (any such decomposition). Put $y_j=\|x_j\|$. For $i\ne j$, $|\langle x_i|x_j\rangle|=|\langle P_{V_i}x_i|P_{V_j}x_j\rangle|=|\langle x_i|P_{V_i}P_{V_j}x_j\rangle|\le\eta_{ij}y_iy_j$. Hence
$$\|x\|^2=\sum_iy_i^2+\sum_{i\ne j}\mathrm{Re}\langle x_i|x_j\rangle\ \ge\ \sum_iy_i^2-\sum_{i\ne j}\eta_{ij}y_iy_j=y^{\mathsf T}My\ \ge\ \lambda\|y\|^2 .$$
If $x=0$ this forces $y=0$, so the sum is direct. Next, with $c_j=\mathrm{cap}_{V_j}(\psi)$,
$$|\langle x|\psi\rangle|\le\sum_j|\langle x_j|\psi\rangle|=\sum_j|\langle x_j|P_{V_j}\psi\rangle|\le\sum_jy_j\sqrt{c_j}\le\|y\|\Big(\sum_jc_j\Big)^{1/2}$$
by Cauchy-Schwarz twice. So $|\langle x|\psi\rangle|^2\le(\sum_jc_j)\|y\|^2\le(\sum_jc_j)\|x\|^2/\lambda$. Maximise over unit $x\in W$. Gershgorin: every eigenvalue of $M$ lies in some disc $[1-\sum_{j\ne i}\eta_{ij},\,1+\sum_{j\ne i}\eta_{ij}]$. $\square$

Remark. Since $P_{W_i}=P_{W_i}P_{C_i}$ for $W_i\subseteq C_i$, one has $\|P_{W_i}P_{W_j}\|\le\|P_{C_i}P_{C_j}\|$; overlaps may be computed on enclosing codes, and $\lambda_{\min}$ only increases when the $\eta_{ij}$ decrease (for a matrix $I-E$ with $E\ge0$ entrywise, $\lambda_{\min}(I-E)=1-\rho(E)$ and the spectral radius $\rho$ is monotone in the entries).

### 2. Overlap of two stabilizer codes

**Lemma B.** Let $G_1,G_2$ be signed Pauli stabilizer groups on $n$ qubits ($-I\notin G_k$), of ranks $r_1,r_2$, with codes $C_1,C_2$. Let $H=\{g\in G_1: gh=hg\text{ for all }h\in G_2\}$. Then
$$\|P_{C_1}P_{C_2}\|^2\in\{0,\ 2^{-(r_1-\mathrm{rank}\,H)}\},$$
and it is $0$ exactly when some $g\in H$ has $-g\in G_2$. For stabilizer states $a,b$ this is $|\langle a|b\rangle|^2\in\{0,2^{-m}\}$ with $m=n-\mathrm{rank}(G(a)\cap G(b))$.

*Proof.* $P_{C_1}=2^{-r_1}\sum_{g\in G_1}g$. If $g\in G_1$ anticommutes with some $h\in G_2$, then $gP_{C_2}g^\dagger$ is the projector $P'$ of the group obtained from $G_2$ by flipping the sign of $h$ (and of the elements that anticommute with $g$), and $P'P_{C_2}=0$ because $\frac{I+h}2\cdot\frac{I-h}2=0$; so $P_{C_2}gP_{C_2}=P_{C_2}P'g=0$. If $g\in H$, then $g$ commutes with $P_{C_2}$ and $P_{C_2}gP_{C_2}=gP_{C_2}$. Hence
$$P_{C_2}P_{C_1}P_{C_2}=2^{-r_1}\sum_{g\in H}g\,P_{C_2}=\frac{|H|}{2^{r_1}}P_HP_{C_2},\qquad P_H=\frac1{|H|}\sum_{g\in H}g .$$
$H$ is a subgroup of $G_1$, so $-I\notin H$ and $P_H$ is a projector, commuting with $P_{C_2}$. $P_HP_{C_2}$ is the projector onto the common $+1$ space of $\langle H,G_2\rangle$. It is $0$ iff $-I\in\langle H,G_2\rangle$, i.e. iff $-g\in G_2$ for some $g\in H$; otherwise it is a nonzero projector of norm $1$. Finally $\|P_{C_1}P_{C_2}\|^2=\|P_{C_2}P_{C_1}P_{C_2}\|$ ($\|A\|^2=\|A^\dagger A\|$). For $C_1=\mathbb Ca$, $C_2=\mathbb Cb$ ($r_1=r_2=n$): $H=\{g\in G(a):\pm g\in G(b)\}$, and when the signs agree $H=G(a)\cap G(b)$, of rank $n-m$. $\square$

### 3. SA_T survives far sums with slack

Inputs: [[S41819]] (with Theorem 1.1 of its proof file): a stabilizer state has $f(s)=|\langle s|\psi\rangle|^2\le F^n$, and $f(s)\le\theta F^n$ ($=\frac12F^{n-2}$) when it is not top ($n\ge2$). [[S4550]]: a stabilizer code of dimension $2^D$ captures at most $F^{n-D}=\xi^DF^n$ of $\psi$.

**Theorem C.** Let $W_1,\dots,W_r$ be nonzero subspaces of $(\mathbb C^2)^{\otimes n}$ with $\mathrm{cap}_{W_j}(T^{\otimes n})\le\rho_j\dim(W_j)F^n$. Let $\lambda$ be as in Theorem A for $V_j=W_j$ (the $\eta_{ij}$ may be replaced by the overlaps of enclosing stabilizer codes, Lemma B and the Remark). If $\lambda>0$ and
$$\lambda\ \ge\ \frac{\sum_j\rho_j\dim W_j}{\sum_j\dim W_j},$$
then $W=W_1+\dots+W_r$ has $\dim W=\sum_j\dim W_j$ and $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$. In particular SA_T holds for $W$ when $\lambda\ge\max_j\rho_j$ and $\lambda>0$.

*Proof.* Theorem A (with $\lambda>0$) gives directness, so $\dim W=\sum_j\dim W_j$, and $\mathrm{cap}_W\le\lambda^{-1}\sum_j\mathrm{cap}_{W_j}\le\lambda^{-1}\sum_j\rho_j\dim(W_j)F^n\le F^n\sum_j\dim W_j=F^n\dim W$. If the $\eta_{ij}$ are replaced by larger numbers (overlaps of enclosing codes), the resulting $\lambda'$ satisfies $\lambda'\le\lambda$ (Remark), so the hypothesis with $\lambda'$ implies it with $\lambda$. $\square$

**Corollary D (pairwise far stabilizer states).** Let $s_1,\dots,s_d$ ($d\ge2$, $n\ge2$) be stabilizer states, $\tau$ of them top, and $t=\max_{i\ne j}|\langle s_i|s_j\rangle|$. If
$$d(d-1)\,t\ \le\ (d-\tau)(1-\theta),\qquad 1-\theta=8\sqrt2-11\approx0.313708,$$
then $W=\mathrm{span}(s_1,\dots,s_d)$ has dimension $d$ and $\mathrm{cap}_W(T^{\otimes n})\le dF^n$. As $|\langle s_i|s_j\rangle|^2\in\{0,2^{-m_{ij}}\}$, it suffices that every non-orthogonal pair has $m_{ij}\ge2\log_2\frac{d(d-1)}{(d-\tau)(1-\theta)}$; with no top state, $m_{ij}\ge2\log_2(d-1)+3.3451$.

*Proof.* Theorem C with $W_j=\mathbb Cs_j$, $\rho_j=1$ for top and $\rho_j=\theta$ for non-top states; $\eta_{ij}=|\langle s_i|s_j\rangle|\le t$, so $\lambda\ge1-(d-1)t$ by Gershgorin. The condition of Theorem C reads $1-(d-1)t\ge(\tau+(d-\tau)\theta)/d$, i.e. $d(d-1)t\le(d-\tau)(1-\theta)$. For $\tau<d$ the right side is positive, so $\lambda>0$. For $\tau=d$ the condition forces $t=0$, which is impossible for $d\ge2$ (two distinct top states are never orthogonal), so that case is vacuous. Numerics: $2\log_2(1/(1-\theta))=2\log_2(3.187673)=2\cdot1.672504=3.345007<3.3451$ (digits corrected after the referee). $\square$

**Corollary E (far stabilizer codes).** Let $C_1,\dots,C_r$ be stabilizer codes of dimensions $2^{D_j}$ with $D_j\ge1$, and $W_j\subseteq C_j$ subspaces with $\dim W_j\ge\xi^{D_j}/\lambda$, where $\lambda>0$ is computed from $\eta_{ij}=\|P_{C_i}P_{C_j}\|$ (Lemma B). Then $\mathrm{cap}_W\le F^n\dim W$ for $W=\sum_jW_j$. In particular, if every $W_j=C_j$ (full codes), it suffices that $\lambda\ge\max_j(\xi/2)^{D_j}$, and so that $\lambda\ge\xi/2=2-\sqrt2\approx0.585786$, e.g. $\max_i\sum_{j\ne i}\eta_{ij}\le\sqrt2-1$.

*Proof.* $\mathrm{cap}_{W_j}\le\mathrm{cap}_{C_j}\le\xi^{D_j}F^n$ ([[S4550]]), so $\rho_j=\xi^{D_j}/\dim W_j\le\lambda$ and Theorem C applies (with the Remark for the overlaps). For full codes $\rho_j=(\xi/2)^{D_j}\le\xi/2$ since $\xi/2<1$ and $D_j\ge1$. $\square$

Single non-top stabilizer states may be mixed in with $\rho=\theta$, top states with $\rho=1$, and pieces known from [[S42041]] ($\dim W_j\ge\xi^{D_j}$, $\rho_j\le1$) or [[S41819]] (2-dimensional spans, $\rho\le1$): Theorem C needs only the weighted average of the $\rho_j$ below $\lambda$.

### 4. What this does and does not give

- A counterexample to SA_T in dimension $d$ must contain two non-orthogonal stabilizer states at distance $m<2\log_2(d-1)+3.3451$ (Corollary D, $\tau=0$; with top states the threshold is larger). For $d=3$ this is $m\le5$, which matches the far-triple case of the 3-dimensional analysis (pairs at $m\ge6$ with no top state).
- SA_T is stable under sums: pieces that satisfy SA_T with slack $\rho<1$ (non-top single states $\rho=\theta$; full codes of dimension $\ge2$, $\rho\le2-\sqrt2$; spans with $\dim W_j\ge\xi^{D_j}/\rho$) can be joined as long as their mutual overlaps keep $\lambda_{\min}\ge$ the average slack. The obstruction is therefore local: near pairs and near codes that do not fill.
- Not given: anything for spans whose stabilizer states sit at moderate distance $m\approx2\log_2d$ in a dense configuration (for $d$ around $n^{2+\epsilon}$ that is $m\approx(4+2\epsilon)\log_2n$, far below $n$). The method is lossy there because the Gershgorin bound sums $d-1$ overlaps of size $2^{-m/2}$; the true $\lambda_{\min}$ of such Gram matrices is not controlled.
