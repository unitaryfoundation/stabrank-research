---
id: S40803
aliases: [S40803]
kind: conjecture
title: Conj SC(eta) (corrects S40690) - sublinear average block-A coordinate support at layer 2 for eta in (0, 1) - some optimal decomposition of W_a (x) W_m has mean |C(pi_A(V_w))| <= a^(1 - eta)
status: stated
priority: parked
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S36780]
assumes: []
concludes: []
related: [S0318, S0319, S37385, S37820, S37940, S37883, S38090, S40410, S40690, S40800, S40802, S40804]
proofs: []
referees: []
superseded_by:
tags: [W-state, second-layer, coordinate-support, structure, open, round62]
lean:
statement_sha: 882625deebdcc743
---

## Statement

For a real $\eta\in(0,1)$, $\mathrm{SC}(\eta)$ is the assertion: there exists $m_0$ such that for all integers $m\ge m_0$ and $a\in[\lceil m/2\rceil,m]$, some optimal decomposition $T$ of $W_a\otimes W_m$ (with block $A$ of size $a$) satisfies
$$\frac{1}{|T|}\sum_{w\in T}\big|C\big(\pi_A(V_w)\big)\big|\ \le\ a^{1-\eta},$$
where $V_w$ is the support direction space of $w$ ([[S36780]]) and $C(V):=\{i\in A:\exists v\in V\text{ with }v_i=1\}$ is the coordinate support of $V\le\mathbb F_2^A$.

## Description

Corrected replacement for [[S40690]], restricting the parameter range from $\eta\in(0,1]$ to $\eta\in(0,1)$ and adding [[S36780]] to `uses` for $V_w$.

**Why $\eta=1$ in [[S40690]] is unconditionally false (Referee 11):** For every even $m=2k\ge 2$ and every optimal decomposition $T$ of $W_{2k}\otimes W_{2k}$, [[S0318]] gives $|T|\le k^2$, while slice service gives $\sum_{w\in T}s_w\ge 2k^2\ge 2|T|$. Thus at least one term has $s_w\ge 2$, so $K_1:=|\{w\in T:s_w=1\}|\le |T|-1$. Since $|C(\pi_A(V_w))|\ge s_w$ whenever $s_w\ge 2$ (as $e_i+e_{i_0}\in\pi_A(V_w)$ for all $i,i_0\in I_w^A$), we have $\sum_{w\in T}|C(\pi_A(V_w))|\ge\sum_{s_w\ge 2}s_w\ge 2|T|-K_1\ge |T|+1$, hence $\frac{1}{|T|}\sum_{w\in T}|C(\pi_A(V_w))|\ge 1+\frac{1}{|T|}>1=m^{1-1}$! (Likewise at $a=m=3^j\ge 9$, [[S0319]] gives $\ge 1+\frac{2m-6}{m^2+3}>1$.) Thus $\mathrm{SC}(1)$ is refuted unconditionally.

**Restatement check for $\eta\in(0,1)$:**
1. *Calibrated against every known construction (fixing [[S40410]]'s conflict with [[S0319]]):* Since $a^{1-\eta}\to\infty$ for every $\eta\in(0,1)$, pair products ($|C|=2$), spread decompositions ([[S37940]], $|C|=2$), box decompositions ([[S37883]], $|C|=2$), fixed-$k$ padded $O_k$ identities ([[S38090]]), and [[S0319]] ($\frac{1}{K_j}\sum|C|<4$ by [[S40802]](b)) all satisfy $\mathrm{SC}(\eta)$ for every $\eta\in(0,1)$ once $m\ge m_0(\eta)$.
2. *Non-vacuous under rank lower bounds:* Even if $\gamma(m,m)=\Theta(m^2)$, $\mathrm{SC}(\eta)$ is a geometric sparsity claim not implied by any rank lower bound.
3. *Non-circular / not equivalent to the goal:* Implies $\gamma(m,m)\ge m^{(6+\eta)/5-o(1)}$ and $\chi(D^n_3)\ge n^{(32+2\eta)/25-o(1)}$ ([[S40804]]), well below $n^{3/2}$ and $n^2$.
4. *Existential form:* Unaffected by universal-sharing counterexamples.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Sections 1.3 and 2.1.
- `attacks/round62-dicke-beyond-32-25/11-referee-08.md`, Section 2.3 (unconditional refutation of $\mathrm{SC}(1)$).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md` **barrier**: staircase dense-junk construction ([[S41040]]) produces linearly independent decompositions of W_a (x) W_m of size <= (1 + m^(-beta)) gamma(a, m) (beta < 1/5) with average block-A coordinate support Omega(m^(1-beta)) and genuine dense junk in any shell d <= a/6, proving no non-exact zero-sum-free argument can settle SC(eta); exact-optimality pruning surgery remains open.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **barrier**: exact optimal chain decomposition T_chain(m) ([[S41125]](a)-(b)) unconditionally refutes universal SC(eta) for all eta > 0 on layer-1 exact optima of W_m (avg support > (m-1)/2) and at exact size ceil(a/2) ceil(m/2) on W_a (x) W_m (while obeying Delta_w^A <= 1, separating SC from BJ^(4)); only existential canonicalization of exact optima remains open.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **partial**: [[S41520]](c) constructs exact-size m^2/4 zero-junk F_4-spread decompositions T_spread^(4) of W_m (x) W_m that satisfy SC(eta) (|C| = 4) and BJ^(0) while breaking universal kappa_5 <= o(m^2) and C_bar_cp(.; 5) <= o(m^2), sharply separating SC(eta) from bounded-distance connectivity; existential SC(eta) remains open.

## History

- 2026-11-25 created in round 62 by referee 11 as corrected replacement for S40690.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
