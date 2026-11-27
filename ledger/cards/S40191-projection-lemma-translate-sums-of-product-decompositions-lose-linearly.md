---
id: S40191
aliases: [S40191]
kind: theorem
title: projection lemma for column states - translate sharing on any product of fixed block decompositions of delta_0 loses a factor linear in m
status: proved
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0030, S40024]
assumes: []
concludes: []
related: [S40025, S40192, S40023, S4532, S4487, S39601]
proofs: [attacks/round61-gain/08-referee-04.md]
referees: []
superseded_by:
tags: [full-support, W-state, gain, translates, barrier, product, round61]
lean:
statement_sha: 717faad5d3d73a9c
---

## Statement

Notation of [[S40024]]: for a decomposition $D:\ \delta_0=\sum_jc_j\varphi_j$ of the point on $\mathbb F_2^m$, $S_j=\varphi_j^{-1}(\sum_iX_i)\varphi_j$, $C_j=\sum_i\varepsilon_{ji}\delta_{M_je_i}$ (equal columns merged), and $\mathrm{TS}(D)=\sum_j\mathrm{fs}(S_j)$.
1. (Lemma P) Let $C=\sum_va_v\delta_v$ on $\mathbb F_2^m$. Let $I=\{v_1,\dots,v_k\}\subseteq\mathrm{supp}\,C\setminus\{0\}$ be linearly independent, with $\mathrm{span}(I)\cap\mathrm{supp}\,C\subseteq I\cup\{0\}$ and $a_{v_1},\dots,a_{v_k}\in a\,\mu_4$ for some $a\ne0$. Then $\chi(C)\ge\lceil k/2\rceil-[a_0\ne0]$. In particular $\mathrm{fs}(S_j)\ge\lceil k/2\rceil-1$ for every such $I$ in $C_j$.
2. (Products) Let $D_0$ be a decomposition of $\delta_0$ on $\mathbb F_2^b$ into $\mathbb Z_4$-quadratic phases. Let $p$ be the fraction of its terms with non-constant translate sum, and $c$ the number of classes, under $a\sim a'\iff a/a'\in\mu_4$, of chosen amplitudes $C_j(u_j)\ne0$, $u_j\ne0$, one for each such term. Then for every $t\ge1$
$$\mathrm{TS}(D_0^{\otimes t})\ \ge\ |D_0|^t\Big(\frac{pt}{2c}-1\Big).$$
The same per-term bound $\mathrm{fs}(S_\varphi)\ge s(\varphi)/(2c)-1$ holds for products $D_1\otimes\dots\otimes D_t$ of different block decompositions, with $s(\varphi)$ the number of blocks of $\varphi$ with non-constant translate sum.

## Description

Proof.
- (1) An invertible linear $L$ with $Lv_l=e_l$ gives a Clifford permutation. The projector $\bigotimes_{r>k}|0\rangle\langle0|_r$ keeps exactly the points of $L(\mathrm{span}\,I)$, which in $\mathrm{supp}\,C$ are $I\cup\{0\}$. Then $\bigotimes_l\mathrm{diag}(1,a/a_{v_l})$ gives $a_0\delta_0+aW_k\otimes|0\rangle$. None of these steps increases $\chi$; use $\chi(W_k)=\lceil k/2\rceil$ ([[S0030]]) and subadditivity. Finally $\mathrm{fs}(S_j)\ge\chi(C_j)$ by [[S40024]](2).
- (2) $\sum_iX_i$ splits over blocks, so $S_\varphi=\sum_kS_{j_k}(x^{(k)})$ and $C_\varphi=\sum_k\iota_k(C_{j_k})$, where $\iota_k$ places a block function on block $k$ (all zero frequencies land on $0$). Take $I=\{\iota_k(u_{j_k})\}$ over the blocks of the largest amplitude class, at least $s(\varphi)/c$ of them. Every point of $\mathrm{supp}\,C_\varphi\setminus\{0\}$ lies in one block, and the only vectors of $\mathrm{span}\,I$ supported in one block $k$ are $0$ and $\iota_k(u_{j_k})$, so (1) applies. Average over the $|D_0|^t$ terms, where $s$ has mean $pt$.

Meaning.
- (1) contains [[S40024]](2) (invertible $M$: $I$ = all columns) and S40024(5) (tower: $I$ = the $\varphi$-block columns).
- (2) proves line 04's SKETCH that tensor-power decompositions fail TS$_{o(1)}$ ([[S40025]]), including the non-orthogonal block case it left open. Translate sharing on any product of fixed blocks with $p>0$ costs $\Theta(m)$ per term, so it certifies at best $G(m)=O(m)$, the order of the pairing bound [[S39601]](a). The mechanism is a W state over the blocks inside each column state.
- Consequence for [[S40025]]: a yes needs a near-optimal point decomposition that is not a product of fixed blocks and in which almost every term has $\kappa_j=m^{o(1)}$, where $\kappa_j$ is the largest admissible $I$ in $C_j$. Every known decomposition below the tower is such a product (powers of [[S4532]], possibly with tower blocks), so all of them fail; see [[S40192]].
- If $p=0$, every block term is an eigenvector of $\sum_iX_i$ (for example characters, or $i^{x_1+3x_2+2x_1x_2}$, which is annihilated). (2) is then empty, and $\mathrm{TS}$ can be below $|D|$.
- Scope: (2) bounds one construction route (translate sharing on products), not $\mathrm{fs}(W_m)$. Lemma P certifies only stabilizer rank, so it is additive and does not multiply with $Q$.

## Evidence

`attacks/round61-gain/08-referee-04.md` §2.3.

## History

- 2026-11-23 created in round 61 by referee 08 (of line 04).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
