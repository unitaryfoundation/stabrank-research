---
id: S4170
aliases: [S4170]
kind: theorem
title: 2-adic closure at k >= 2 with the exact threshold and an exceptional set, and the twisted Gauss-sum lemma
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0047]
assumes: []
concludes: []
related: [S0052, S3783, S3620, S3621, S4060, S0620, S1120]
proofs: [attacks/round24-k5/04-slack.md, attacks/round35-repair/W2-A-note.md#sec-3, attacks/round36-referee/referee-N35.md]
referees: [attacks/round36-referee/referee-N42.md]
superseded_by:
tags: [exact, Dicke, class-theorem, 2-adic, closure, ax-mceliece, successor, round36]
lean:
statement_sha: e76779e032bdc883
---

## Statement

Let $k\ge2$, $n\ge k$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $\varpi=1+i$, and let $v=v_\varpi$ be the valuation of $\mathbb Q(i)$, so that $v(2)=2$. Let $\Lambda_k$, $D_k$ and Clifford phases be as in [[S0041]], with Clifford phases valued in $\mu_4$. For $E\subseteq\mathbb F_2^n$, as in [[S0047]], $\mathrm{cl}_k(E)$ is the set of points at which every $\mathbb F_2$-polynomial of degree $\le k$ vanishing on $E$ vanishes, and $h_E(k)$ is the dimension of the space of restrictions to $E$ of such polynomials.

1. (Gauss sums.) Let $A'$ be an affine flat of dimension $d'$, $\tau$ a Clifford phase on $A'$ and $P$ an $\mathbb F_2$-polynomial of degree $\le k$. Then $v\big(\sum_{x\in A'}\tau(x)(-1)^{P(x)}\big)\ge2d'/k$ and $v\big(\sum_{x\in A'}\tau(x)\big)\ge d'$. For every $d'\equiv0,1\pmod k$ there are $A'$, $\tau$, $P$ with $v\big(\sum_{x\in A'}\tau(x)(-1)^{P(x)}\big)=\lceil2d'/k\rceil$.

2. (Rationality.) If $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $b_l\in\mathbb C$, then the same pieces admit coefficients in $\mathbb Q(i)$. If moreover the pieces $\tau_l\mathbf 1_{A_l}$ are linearly independent, then every $b_l$ lies in $\mathbb Q(i)$.

3. (Closure off an exceptional set.) Let $E\subseteq\mathbb F_2^n$, let $a\ge0$ be an integer with $|\Lambda_k\setminus E|\le2^a$, for instance $a=a_N$, and let $G=\sum_\alpha b_\alpha\tau_\alpha\mathbf 1_{B_\alpha}$ be a finite sum with $b_\alpha\in\mathbb Q(i)$, $B_\alpha$ affine flats and $\tau_\alpha$ Clifford phases on them, such that $G(x)=\mathbf 1_{\Lambda_k}(x)$ at every $x\in\mathbb F_2^n\setminus E$, on and off the layer. If every $\alpha$ satisfies
$$\Big\lceil\frac{2(\dim B_\alpha-a)}k\Big\rceil+v(b_\alpha)\ \ge\ 3,$$
then $\Lambda_k\setminus E\subseteq\mathrm{cl}_k(E)$ and $N\le h_E(k)$. This condition holds whenever $e$ is an integer, $T\ge a-1+\frac k2(e+3)$ is real, and every $\alpha$ has $v(b_\alpha)\ge-e$ and $\dim B_\alpha>T$.

4. (Theorem 4.2 of the proof.) Let $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ with $b_l\in\mathbb Q(i)$ and $d_l=\dim A_l$, let $e$ be an integer and let $T\ge0$ be real with $T\ge a_N-1+\frac k2(e+3)$ (for integer $T$: $T\ge a_N-1+\lceil\frac k2(e+3)\rceil$), such that $v(b_l)\ge-e$ whenever $d_l>T$. Put $L=\{l:d_l\le T\}$ and $U=\bigcup_{l\in L}A_l$. Then $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$ and
$$N\ \le\ h_U(k)\ \le\ \sum_{l\in L}D_k(d_l)\ \le\ |L|\,D_k(\lfloor T\rfloor),\qquad\text{so}\qquad M\ \ge\ N/D_k(\lfloor T\rfloor).$$
The coefficients of the low pieces are unrestricted.

## Description

Successor of S0052, which is Wrong in `attacks/round36-referee/referee-N35.md`.

What was wrong. S0052 dropped the proof's hypothesis $k\ge2$. At $k=1$, $n=13$, $T=12$, $e=13$, the point indicators expand in the phases $i^{\epsilon\cdot x}$ with coefficients in $(i-1)^{-13}\mathbb Z[i]$. This exact decomposition of $\mathbf 1_{\Lambda_1}$ has no low piece, so $U=\emptyset$, and $\mathrm{cl}_1(\emptyset)=\emptyset$. The ingredient fails too: at $d'=1$, $\tau=i^y$ gives $1+i$, of valuation $1<2$. At $k=1$ only $v\ge d'$ holds.

What changed, besides the range.

1. The threshold. S0052 sealed $T\ge\log_2N+\frac k2(e+3)$. Theorem 4.2 of the proof has $T\ge a_N-1+\frac k2(e+3)$, up to 1 lower, and S0620, S2880, S3640, S3840, S4060 and their users sit at $T_*(e)=a_N-1+\lceil\frac k2(e+3)\rceil$ (N06, N10, N14, N15). Clause 4 is that threshold. The sealed form at $k\ge2$ follows, with $\lfloor e\rfloor$ for a real $e$.
2. The exceptional set. S0052 spoke of an exact decomposition. Clause 3 takes a web that matches the layer only off $E$, which is what users apply. Nothing is needed about $G$ on $E$, and the ceiling is kept, so it is the sharp form of the pairing.
3. "Sharp, including odd valuations" is now a precise claim. It is not attained at every $d'$: at $k=5$, $d'=2$ the minimum is $2$ (N35).
4. Clause 2 is the remark before Lemma 4.1 of the proof. S3628, S3643, S3646 and S3911 cite it through S0052.

Proof. Clause 1 is Lemma 4.1: expand $i^{\ell}$ and $(-1)^{\mathrm{monomial}}$ as integer polynomials in the $0/1$ variables. Each variable carries valuation $\ge\min(1,2/k)=2/k$, which is where $k\ge2$ enters, and $\sum_yy^R=2^{d'-|R|}$. For the second bound the rate is $1$. Attainment: on $k$-blocks $(-1)^{y_1\cdots y_k}$ sums to $2^k-2$, of valuation $2$, and one extra $i^y$ adds $1$.

Clause 2: the system has coefficients in $\mathbb Q(i)$, so solvability and uniqueness over $\mathbb C$ pass to $\mathbb Q(i)$.

Clause 3 is the pairing of Theorem 4.2. Let $y\in\Lambda_k\setminus E$ and suppose $p_1$ has degree $\le k$, $p_1|_E=0$, $p_1(y)=1$. Take a product $p_2$ of at most $a$ affine forms isolating $y$ in $\Lambda_k\setminus E$ (02 Lemma 2.1, the isolation behind S0047) and put $p=p_1p_2$. Then $1=\sum_xp(x)G(x)=\sum_\alpha b_\alpha\sum_{x\in B_\alpha\cap\{p_2=1\}}\tau_\alpha(x)p_1(x)$, since $p=0$ on $E$. On a flat of dimension $d'\ge\max(0,\dim B_\alpha-a)$ write $p_1=\frac12(1-(-1)^{p_1})$; clause 1 and integrality of valuations give valuation $\ge\lceil2(\dim B_\alpha-a)/k\rceil-2$. So every term has valuation $\ge1$, a contradiction. The count is S0047's: $h_{\Lambda_k}(k)=N$ since the monomials $x^S$, $|S|=k$, separate layer points. For the sufficient form, $\dim B_\alpha-a>\frac k2(e+3)-1$ gives $2(\dim B_\alpha-a)/k>e+3-\frac2k\ge e+2$, so the ceiling is at least $e+3$.

Clause 4 is clause 3 with $E=U$, $a=a_N$ and $G$ the sum of the pieces with $d_l>T$, plus $h_F(k)=D_k(\dim F)$ and subadditivity.

Relation to other cards. S3783 is clause 3 on a flat $F$, in the same ceiling form, and stays the citation for closure on a proper flat. S3620 and S3621 are per-piece forms with a congruence hypothesis, and S3621 has $a\ge\min(k,\lceil\log_2|\Lambda_k\setminus E|\rceil)$, which is not claimed here. S4060 is the count with a family of flats and no closure clause. S0620 is the span form, S1120 the form with an exempt set. None of them states clauses 1, 2 or 4, and each rests on this card for clause 1, so none can replace S0052 without a cycle.

## Evidence

- `attacks/round24-k5/04-slack.md`, section 4: remark before Lemma 4.1, Lemma 4.1, Theorem 4.2.
- `attacks/round35-repair/W2-A-note.md`, section 3: the pairing with an exceptional set and the ceiling.
- `attacks/round36-referee/referee-N35.md`, note on S0052: the counterexample at $k=1$ and attainment.
- Referees N15, N14, N10, N06 for the threshold and exceptional set; N16 rechecked the pairing in S3783.

## History

- 2026-10-30 created in round 36 by agent Y1, successor of S0052.
- 2026-10-30 Successor of S0052, attacks/round36-referee/Y1-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N42.md`): Correct. All four clauses checked. Lemma 4.1 needs $k\ge2$; strict $\dim B_\alpha>T$ plus the ceiling gives threshold $a-1+\frac k2(e+3)$ at every $k\ge2$, real $T$ and negative $e$; attainment and rationality hold. |
