---
id: S41361
aliases: [S41361]
kind: theorem
title: subspace-packed staircase and bridging-free tower near-optimal barriers against non-exact proofs of S41043(a.3) and S41123(b.4), plus S41122 closure-axiom ceiling on C_cp and kappa (partly NORM-BASED in (c))
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0301, S0318, S36660, S36780, S37385, S37700, S40721, S41042, S41043, S41122, S41123, S41520]
assumes: []
concludes: []
related: [S37881, S37911, S38297, S41040, S41120, S41241]
proofs: [attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/29-referee-25.md]
superseded_by:
tags: [W-state, second-layer, connectivity, common-Pauli, staircase, tower, grassmannian, barrier, ceiling, NORM-BASED, round62]
lean:
statement_sha: d34afea85c8be3d1
---

## Statement

Use $T^{(0)}(L_0), \bar T_A^{(0)}(L_0), \kappa_s$ from [[S41042]], $\mathcal C_{\mathrm{cp}}, \overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}$ from [[S41123]], and $\gamma(a, m) = \chi(W_a \otimes W_m)$ from [[S0301]].
- (a) *(Pure subspace-packed staircase barrier for $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T^*; P)$; pure algebra, non-NORM-BASED.)* For all integers $a \ge 24$, $m \in [a, 2 a]$ (so $a \in [\lceil m/2 \rceil, m]$), every integer $P \in [1, \lfloor a/8 \rfloor]$, and every $\epsilon \in (0, 1]$ satisfying $\epsilon \gamma(a, m) \ge 2 a$, there exists a linearly independent decomposition $T^*$ of $W_a \otimes W_m$ of size $\gamma(a, m) \le |T^*| \le (1 + \epsilon)\gamma(a, m)$ such that
  $$\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T^*;\, P) \ > \ \frac{\epsilon}{25(P + 2)}\, |T^*|.$$
- (b) *(Bridging-free subspace-packed tower barrier for $\mathbb E_{L_0}[\kappa_\rho(\bar T_A^{(0)}(L_0))]$; pure algebra, non-NORM-BASED.)* For all integers $a \ge 64$, $m \in [a, 2 a]$, every integer $\rho \ge 1$ satisfying $\rho \le \lfloor a/16 \rfloor$ and $2^{\rho + 1} \le a/4$, and every $\epsilon \in (0, 1]$ satisfying $\epsilon \gamma(a, m) \ge 2 a$, there exists a linearly independent decomposition $T^*$ of $W_a \otimes W_m$ of size $\gamma(a, m) \le |T^*| \le (1 + \epsilon)\gamma(a, m)$ such that
  $$\mathbb E_{L_0}\!\left[\kappa_\rho\big(\bar T_A^{(0)}(L_0)\big)\right] \ > \ \frac{\epsilon}{25 \cdot 2^{\rho + 1}}\, |T^*|.$$
- (c) *(Unconditional asymptotic near-optimal barriers against non-exact proofs of [[S41043]](a.3) and [[S41123]](b.4); NORM-BASED via [[S37385]].)* For every real $\beta \in [0, \frac{1}{5})$ there exists $m_0(\beta)$ such that for all $m \ge m_0(\beta)$ and every $a \in [\lceil m/2 \rceil, m]$:
  1. for every integer $P \in [1, \lfloor a/8 \rfloor]$, $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta})\gamma(a, m)$ with $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T^*; P) > \frac{m^{-\beta}}{25(P + 2)} |T^*|$;
  2. for every fixed integer $\rho \ge 1$ (and for every $\delta > 0$ and integer $1 \le \rho \le \lfloor (\frac{8}{15} - \beta - \delta)\log_2 m \rfloor$ once $m \ge m_1(\beta, \delta)$), $W_a \otimes W_m$ admits a linearly independent decomposition $T^*$ of size $|T^*| \le (1 + m^{-\beta})\gamma(a, m)$ with $\mathbb E_{L_0}[\kappa_\rho(\bar T_A^{(0)}(L_0))] > \frac{m^{-\beta}}{25 \cdot 2^{\rho + 1}} |T^*| \gg m^{2/3}$, refuting any non-exact $(1 + m^{-\beta})\gamma$ proof of [[S41043]](a.3).
- (d) *(Closure-axiom ceiling on $\mathcal C_{\mathrm{cp}}$ and $\kappa_\rho$ from [[S41122]]; 100% non-NORM-BASED.)*
  1. On every realizable $N$-qubit ensemble $X$ of size $K = 2 r m_{\mathrm{cyc}}$ from [[S41122]](a) (which satisfies full SSC and TSSC across all subgroups $H \le L_x$ and radii $\rho$), for every integer $0 \le P \le N - t$ ($t = \lceil \sqrt{2\log_2(4 K^2)} \rceil + 1$),
     $$\mathcal C_{\mathrm{cp}}(X;\, P) \ \ge \ \frac{K}{2 r} \ = \ \frac{K}{2\lfloor N / H_0 \rfloor} \ = \ \Omega\!\left(\frac{K \Lambda(K)}{N}\right),$$
     and $\kappa_\rho(X) = K$ for all $0 \le \rho < H_0$. At $N = m$, $K = (m^2 g)^{2/5 - o(1)}$, this matches [[S41123]](b.4)'s rigidity threshold $\frac{m g}{768 K}$ to the exact exponent ($m^{4/5}$ at layer 2).
  2. On every realizable $N$-qubit unit-step ($\Lambda \equiv 1$) ensemble $X$ of size $K = 2 N m_{\mathrm{cyc}}$ from [[S41122]](b), for every integer $0 \le P \le N - 1$, $\mathcal C_{\mathrm{cp}}(X; P) \ge \frac{K}{4 N}$ (matching [[S41123]](b.3) at $K = \Theta(N^2)$).

## Description

Completes the near-optimal and closure-axiom barrier picture for bounded-distance connectivity ([[S41043]](a.3)) and common-Pauli covering ([[S41123]](b.4)). Part (a) uses greedy $\mathbb F_2$-Grassmannian packing of $(P + 1)$-dimensional subspaces $V_{i, j} \le \mathrm{Even}_{A \setminus \{1..q\}}$ ($\dim(V_{i,j} \cap V_{i',j'}) \le \lfloor (P+1)/2 \rfloor$) inside pure indicator staircases $|e_i\rangle = \mathbf 1_{e_i + V_{i,j}} - \sum_{k=1}^{P+1} \mathbf 1_{H_{i,j,k}}$ on a size-$b_1$ split of block $B$; because $\mathcal C_{\mathrm{cp}}(\cdot; P)$ is immune to bridging by intermediate-dimension staircase steps, this yields $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T^*; P) > \frac{\epsilon}{25(P + 2)} |T^*|$ with zero logarithmic loss for all $P \le \lfloor a/8 \rfloor$. For $\kappa_\rho$, staircase steps form a distance-$1$ bridging path to dimension $0$; part (b) eliminates bridging completely by replacing each staircase with the exact $2^{\rho+1}$-term full-support quadratic-phase tower $|e_i\rangle = 2^{-(\rho+1)}\sum_{c \in \mathbb F_2^{\rho+1}} (-1)^{\sum c_\ell(y_{2\ell-1} + y_{2\ell} + y_{2\ell-1} y_{2\ell})} \mathbf 1_{e_i + V_{i,j}}$ on Grassmannian-packed $(2\rho + 2)$-subspaces avoiding both each other and all low-dimensional terms of $T_1 \cup T_{\mathrm{rem}}$ via [[S41360]](a), isolating every tower block as its own $\kappa_\rho$-component. Part (d) derives the exact matching closure-axiom ceiling directly from [[S41122]](a)(3) and (b)(3): any cover set of codimension $\le N - t$ shares a subgroup of dim $\ge t$ and hence has size $\le 2 r$, proving closure axioms alone cannot lower $\mathcal C_{\mathrm{cp}}(X; P_a)$ below [[S41123]](b.4)'s threshold below $m^{6/5}$ (or below $N^2$ at $\Lambda \equiv 1$). Parts (a), (b), and (d) are non-NORM-BASED; part (c) is NORM-BASED solely via [[S37385]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 (wave 5) by line 25.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
