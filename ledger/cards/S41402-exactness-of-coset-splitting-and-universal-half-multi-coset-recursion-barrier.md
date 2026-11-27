---
id: S41402
aliases: [S41402]
kind: theorem
title: Asymptotic exactness of coset-splitting monotonicity (S41280/S41400) and universal gamma = 1/2 multi-coset splitting recursion barrier on the compressed chain at n = ceil(sqrt(s))
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S3505, S4456, S4461, S40641, S41165, S41280, S41400]
assumes: []
concludes: []
related: [S41000, S41161, S41166, S41401, S41403]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: [attacks/round62-dicke-beyond-32-25/28-referee-26.md]
superseded_by:
tags: [barrier, stabilizer-renyi, coset-splitting, compressed-chain, kerdock, exponent, round62]
lean:
statement_sha: 712c54c93a8d28aa
---

## Statement

1. *(Asymptotic exactness of coset-splitting monotonicity [[S41280]](1) / [[S41400]](3)):* For every $k\ge1$, every $m\ge k$, and every probability vector $(p_\alpha)_{\alpha\in\mathbb F_2^k}$ ($\sum_\alpha p_\alpha=1$), let $\{|\sigma_\alpha\rangle\}_{\alpha\in\mathbb F_2^k}$ be $2^k$ distinct full-support $\mathbb Z_4$-quadratic phases on $m$ qubits with trace symmetric matrices $B_\alpha(x,y)=\mathrm{Tr}_{\mathbb F_{2^m}/\mathbb F_2}(\alpha xy)$ (so $\mathrm{rank}(B_\alpha+B_\beta)=m$ for all $\alpha\ne\beta$, cf. [[S4456]]), and put $|f\rangle:=\sum_{\alpha\in\mathbb F_2^k}\sqrt{p_\alpha}\,|\alpha\rangle|\sigma_\alpha\rangle\in(\mathbb C^2)^{\otimes(k+m)}$. For the $Z$-coset subgroup $H=\langle Z_1,\dots,Z_k\rangle$ on the first $k$ qubits ($P_{\mathcal C_\alpha}|f\rangle=\sqrt{p_\alpha}|\alpha\rangle|\sigma_\alpha\rangle$, $\Psi_q(|\alpha\rangle|\sigma_\alpha\rangle)=1$) and every real $q>1$,
   $$\sum_{\alpha\in\mathbb F_2^k}p_\alpha^{2q}\ \le\ \Psi_q(|f\rangle)\ \le\ \sum_{\alpha\in\mathbb F_2^k}p_\alpha^{2q}+2^{-m}+2^{k-(q-1)m}.$$
   Thus the coset-splitting inequality [[S41400]](3) (and [[S41280]](1) at $q=2$) has zero slack in constant or exponent as $m\to\infty$.
2. *(Universal $\gamma=\frac12$ multi-coset splitting recursion barrier):* Fix any real $q\ge1$. For any list $\Phi=(|\phi_1\rangle,\dots,|\phi_s\rangle)$ of $s$ stabilizer states on $n$ qubits, any isotropic Pauli subgroup $H\le\mathcal P_n$ of dimension $k\in\{1,\dots,n\}$ (with coset codes $\{\mathcal C_\alpha\}_{\alpha\in\mathbb F_2^k}$ of dimension $D=2^{n-k}$ and surviving counts $s_\alpha:=\#\{j\in[s]:P_{\mathcal C_\alpha}|\phi_j\rangle\ne0\}$), any absorption set $\mathcal A\subseteq\mathbb F_2^k$, and any nondecreasing sequence $M:\mathbb N\to[1,\infty)$ (bounding $\Psi_q^{\min}(t)^{-1/(2q-1)}$), the worst-case coset-weight H\"older bound from [[S41400]](3) is
   $$M_{\mathrm{rec}}(\Phi;H,\mathcal A)\ :=\ \sum_{\alpha\in\mathcal A}D^{\frac1{2q-1}}+\sum_{\alpha\notin\mathcal A,\,s_\alpha\ge1}M(s_\alpha).$$
   There exists an absolute constant $s_0$ ($s_0=30000$ suffices) such that for every integer $s\ge s_0$ and $n=\lceil\sqrt s\rceil$, there exists a linearly independent list $\Phi=(1,B_1,\dots,B_{s-1})$ of $s$ full-support $\mathbb Z_4$-quadratic phases on $n$ qubits (a [[S40641]] compressed chain with $\lambda_{\min}(G(\Phi))<2^{-(s-1)}$) obeying simultaneously for **every** isotropic subgroup $H$ of dimension $k\in\{1,\dots,n\}$:
   - (a) if $1\le k\le\lfloor n/24\rfloor$, at most $12kn$ phases $\phi\in\Phi$ satisfy $\overline{H}\cap\overline{H_\phi}\ne\{0\}$, whence $s_\alpha\ge s-12kn>0$ for every $\alpha\in\mathbb F_2^k$ and $M_{\mathrm{rec}}(\Phi;H,\mathcal A)\ge\min\!\big(2^{(n-k)/(2q-1)},\,2^kM(s-12kn)\big)$ for every $\mathcal A\subseteq\mathbb F_2^k$;
   - (b) if $k>\lfloor n/24\rfloor$, at least $2^{k/2-1}\ge2^{n/48-1}$ cosets $\alpha\in\mathbb F_2^k$ satisfy $s_\alpha\ge1$, whence $M_{\mathrm{rec}}(\Phi;H,\mathcal A)\ge 2^{n/48-1}$ for every $\mathcal A\subseteq\mathbb F_2^k$.

   Consequently, every nondecreasing sequence $M:\mathbb N\to[1,\infty)$ closing the multi-coset splitting recursion $M(s)\ge\min_{H,\mathcal A}M_{\mathrm{rec}}(\Phi;H,\mathcal A)$ on all lists $\Phi$ of size $s$ must satisfy
   $$\log_2M(s)\ \ge\ \frac1{50q}(\sqrt s-\sqrt{s_0})\qquad\text{for all }s\ge s_0,$$
   so no vector-blind multi-coset splitting recursion via [[S41280]](1)/[[S41400]](3) can prove [[S41166]] (`SRE_\gamma`) for any $\gamma<\frac12$.

## Description

Elementary barrier sealing Route 1A (multi-coset splitting via [[S41280]](1)/[[S41400]](3)) against breaking $\gamma=\frac12$ for [[S41166]]:
- Clause (1) shows that retaining all $2^k$ orthogonal syndrome cosets in [[S41280]](1) cannot be strengthened by any universal constant or exponent (the Kerdock multiplexer matches the lower bound up to $2^{-m}+2^{k-(q-1)m}$).
- Clause (2) proves that even allowing arbitrary $k$-dimensional isotropic subgroups $H$ ($1\le k\le n$) and arbitrary subsets $\mathcal A$ of absorbed cosets, vector-blind coset-splitting recursions still hit an exact $\sqrt s$ pincer on the compressed chain [[S40641]] at $n=\lceil\sqrt s\rceil$:
  - For small $k\le n/24$, a martingale bound on fresh landings of the symmetric rank-$1$ walk $M_r=\sum_{j=1}^r\ell_j\ell_j^T$ into $\overline{H}$ (probability $<2^{k-n}$ per step, union-bounded over all $\le 2^{2nk}$ subspaces $\overline{H}$) combined with the max plateau length $<2n$ proves that at most $12kn$ phases intersect $\overline{H}$, giving ratio $k/\text{drop}\ge\frac1{12\sqrt s}$ independent of $k$, while absorbing even a single coset costs $2^{(n-k)/(2q-1)}=2^{\Omega_q(\sqrt s)}$.
  - For large $k>n/24$, Markov's inequality on $|\ker M_L\setminus\{0\}|$ gives $\mathrm{rank}(M_L)\ge n-2$, forcing $\min(\dim(\overline{H}\cap\overline{H_0}),\dim(\overline{H}\cap\overline{H_L}))\le\frac k2+1$ and hence $\ge 2^{k/2-1}\ge 2^{n/48-1}$ nonempty cosets.
- Thus breaking $\gamma=\frac12$ for [[S41166]] requires genuinely vector-aware or cross-coset arguments (exploiting the actual coset mass distribution $p_\alpha=\|P_{\mathcal C_\alpha}f\|^2$, off-diagonal Pauli interference, or the algebraic structure of massive-cancellation linear dependencies).

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.3 (Theorem 3).

## History

- 2026-11-25 created in round 62 by line 26.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
