---
id: S4234
aliases: [S4234]
kind: theorem
title: exact residual (corrected S0054): layer points off cl_k(U) have nu_T(y) > (2/k)(T+1-a_N)-3 at every k >= 2; at k = 5 a cheap decomposition has (1-o(1))N such points and off-U depth above that threshold
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0041, S0047, S4170]
assumes: []
concludes: []
related: [S0054, S0053, S0055, S0056, S0057, S0621, S0625]
proofs: [attacks/round24-k5/10-exact.md, attacks/round24-k5/02-schur.md, attacks/round29-depth/09-referee-01.md, attacks/round36-referee/referee-N63.md]
referees: [attacks/round36-referee/referee-N114.md]
superseded_by:
tags: [exact, Dicke, 2-adic, reduction, successor, round36]
lean:
statement_sha: 08f9121f1684fce9
---

## Statement

Let $k\ge2$, $n\ge k$, $\Lambda=\Lambda_k$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $\varpi=1+i$, $v=v_\varpi$, and let $\mathbf 1_\Lambda=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ be an exact decomposition as in [[S0041]], with $\mu_4$-valued $\tau_l$ and $b_l\in\mathbb C$. Fix a real $T\ge0$, let $H=\{l:\dim A_l>T\}$, and let $U\subseteq\mathbb F_2^n$ be any set containing $A_l$ for every $l\notin H$. Let $\mathcal W_T$ be the set of $G=\sum_{h\in H}g_h\tau_h\mathbf 1_{A_h}$ with $g\in\mathbb Z[i]^H$ and $G=0$ on $\mathbb F_2^n\setminus(U\cup\Lambda)$, and for $y\in\Lambda\setminus U$ put $\nu_T(y)=\min\{v(G(y)):G\in\mathcal W_T\}$. The off-$U$ system asks for $g\in\mathbb Q(i)^H$ with $\sum_hg_h\tau_h\mathbf 1_{A_h}=\mathbf 1_\Lambda$ on $\mathbb F_2^n\setminus U$; the depth of a solution is $e(g)=\max(0,-\min_hv(g_h))$, and $e^*_T$ is the least depth of a solution. If $b\in\mathbb Q(i)^M$ put $e_H(T)=e(b|_H)$. Put $\mathrm{thr}_T=\frac2k(T+1-a_N)-3$ and $\mathrm{Deep}_T=\{y\in\Lambda\setminus U:\nu_T(y)>\mathrm{thr}_T\}$.

1. The off-$U$ system is solvable, and $\nu_T(y)\le e^*_T$ for every $y\in\Lambda\setminus U$. If $b\in\mathbb Q(i)^M$ then $e^*_T\le e_H(T)$.

2. Let $y\in\Lambda\setminus U$, $G\in\mathcal W_T$ and $a=\lceil\log_2|\Lambda\setminus U|\rceil\le a_N$.
   - (i) If $v(G(y))\le\frac2k(T+1-a)-3$, then $y\in\mathrm{cl}_k(U)$.
   - (ii) Let $T$ be an integer and $r\ge1$. If $v(G(y))\le2r-1$ and $T+1\ge2k+2a+2r$, then every integer polynomial of degree $\le k$ whose values on $U$ lie in $2^r\mathbb Z$ is even at $y$.
   - (iii) Let $T$ be an integer. If $G(y)\ne0$ and a flat $\Phi\ni y$ of codimension $c$ misses $U$, then $v(G(y))\ge T+1-c-a$.

3. $\Lambda\setminus\mathrm{cl}_k(U)\subseteq\mathrm{Deep}_T$, so $N\le|\mathrm{Deep}_T|+h_U(k)$. If $U$ is the union of the $A_l$, $l\notin H$, then $h_U(k)\le\sum_{l\notin H}D_k(\dim A_l)\le M\,D_k(\lfloor T\rfloor)$.

4. Let $k=5$, $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $M\le n^{2+\epsilon}$, $T\le n^{3/5-\epsilon'}$, and let $U$ be the union of the $A_l$, $l\notin H$. Then $|\mathrm{Deep}_T|\ge N-M\,D_5(\lfloor T\rfloor)=(1-o(1))N$, uniformly in $T$. Hence for $n\ge n_0(\epsilon,\epsilon')$ and every such $T$, every solution of the off-$U$ system has depth $>\mathrm{thr}_T$, so $e^*_T>\mathrm{thr}_T$, and $e_H(T)>\mathrm{thr}_T$ when $b\in\mathbb Q(i)^M$. This is a depth somewhere in $H$; nothing is claimed about the pieces through a given $y$.

## Description

Corrected form of [[S0054]], which is Overclaimed in `attacks/round36-referee/referee-N63.md`. What cheap exact decompositions must look like: almost every layer point is deep, in a sense global over $H$.

What was wrong. S0054 ended "are covered only through pieces whose coefficients have large negative $\varpi$-adic valuation". The route proves only $\nu_T(y)>\mathrm{thr}_T$: the pairing sums over all high pieces meeting the flat $\{p_2=1\}$, not those through $y$. Read per piece the clause implies open [[S0045]]: from any exact decomposition append $+\mathbf 1_{\mathbb F_2^n}$, $-\mathbf 1_{\{x_1=0\}}$, $-\mathbf 1_{\{x_1=1\}}$, and now every point lies on a piece of valuation $0$. So no counterexample is available, and the clause goes. The reading note of 2026-10-10 on S0054 said the same.

What changed. The final clause is replaced by clause 4, as N63 proposed. "Large" now has a number. Further changes, all for exact re-pointing:

- The $\epsilon$ of $M$ and the $\epsilon'$ of $T$ are separate, with $\epsilon'>\epsilon/5$ and $\epsilon<3$, as in route Cor 10.2. S0054 tied them, and [[S0111]] and [[S0162]] need them apart (N85, N62). At $\epsilon=3$: $M=N$ point pieces, $T=0$, $U=\Lambda$.
- Clauses 1 to 3 are sealed at every $k\ge2$, which is what the route's proof gives. [[S0621]] and [[S0625]] cited the proof text at general $k$, because S0054 said only $k=5$. Route 09 re-derived it (`attacks/round29-depth/09-referee-01.md` section 2).
- $T$ may be real in clauses 1, 2(i), 3, 4, as [[S0111]] has it; 2(ii), 2(iii) stay at integer $T$. $b$ is allowed in $\mathbb C$: clauses 1 to 3 do not use it, and solvability is [[S4170]](2).
- $U$ is any set containing the low supports, so the shell of Def 10.0 is included.

Proof. Clause 1: by S4170(2) the same pieces have coefficients in $\mathbb Q(i)$, and their restriction to $H$ solves the system, since low pieces vanish off $U$. Scaling a best solution by $\varpi^{e^*_T}$ and an odd integer gives $G\in\mathcal W_T$ with $v(G(y))=e^*_T$ on $\Lambda\setminus U$ (Lemma 10.0(b), with odd denominators cleared).

Clause 2(i) is Thm 10.1(1). Take $p_1$ of degree $\le k$ vanishing on $U$ with $p_1(y)=1$, and $p_2$, a product of $a$ affine indicators isolating $y$ in $\Lambda\setminus U$. Then $\sum_xG(x)p_1(x)p_2(x)=G(y)$. Each high term has valuation $\ge\lceil2(\dim A_h-a)/k\rceil-2$ by S4170(1). As $\dim A_h>T$ and $\frac2k\le1$, this exceeds $\frac2k(T+1-a)-3$, for real $T$ too. Clause 2(ii) is route 02 Lemma 5.2 with $m=T+1$ and $E=\mathrm{supp}\,G\setminus U$; the Fourier divisibility is the second bound of S4170(1) with a linear twist. The conclusion is that $y$ lies in $Y^{(r)}_k(U)$ of route 02 Def 5.0. Clause 2(iii) is $\sum_xG(x)\mathbf 1_\Phi(x)p_2(x)=G(y)$ with the same bound.

Clause 3: Cor 10.2, from 2(i) with $a\le a_N$ and $|\Lambda\cap\mathrm{cl}_k(U)|\le h_U(k)$ from [[S0047]]. Clause 4: if $\epsilon'<\frac35$ and $T\ge1$ then $D_5(\lfloor T\rfloor)\le(T+1)^5\le32n^{3-5\epsilon'}$, so $MD_5(\lfloor T\rfloor)\le32n^{5+\epsilon-5\epsilon'}=o(N)$; in every other case $D_5(\lfloor T\rfloor)\le2$, and $2M=o(N)$ as $\epsilon<3$. A deep point and clause 1 give $e^*_T>\mathrm{thr}_T$.

Companion facts in the old Description: depth alone is cheap ([[S0055]]); junk reformulation $|\chi(D^n_5)-\chi(J)|\le n+4$ with $J=\mathbf 1\{|x|\equiv1\ (4),\ |x|\ge9\}$.

## Evidence

- `attacks/round24-k5/10-exact.md`, Def 10.0, Lemma 10.0, Thm 10.1, Cor 10.2. The pointer's "41 Lemma 4.4" is S4170(1).
- `attacks/round24-k5/02-schur.md`, Def 5.0, Lemma 2.2, Lemma 5.2.
- `attacks/round36-referee/referee-N63.md`, clauses that stand and the note on S0054; `attacks/round29-depth/09-referee-01.md` section 2.

## History

- 2026-10-31 created in round 36 by agent Y7 as the corrected form of [[S0054]] (`attacks/round36-referee/Y7-report.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N114.md`): Correct. Clauses 1 to 4 rederived at every $k\ge2$; real $T$ survives because $D+k/2>T+1$ when $D>T$; uniform count checked in all cases of $(\epsilon',T)$, including $\epsilon'\ge3/5$ and $T<1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
