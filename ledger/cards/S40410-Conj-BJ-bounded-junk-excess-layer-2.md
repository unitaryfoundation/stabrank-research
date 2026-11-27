---
id: S40410
aliases: [S40410]
kind: conjecture
title: Conj BJ(delta) - bounded junk excess at layer 2 - some optimal decomposition of W_a (x) W_m has at most |T|^(1 - delta) terms with block-A junk excess above max(a ceil(m/2)/(16 |T|) - 1, 0)
status: stated
priority: parked
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S36780]
assumes: []
concludes: []
related: [S37385, S37820, S37940, S38090, S40408, S40411]
proofs: []
referees: []
superseded_by:
tags: [W-state, second-layer, junk-excess, structure, open]
lean:
statement_sha: 34eb1973163c5461
---

## Statement

For a real $\delta\in(0,1]$, $\mathrm{BJ}(\delta)$ is the assertion: there exists $m_0$ such that for all integers $m\ge m_0$ and $a\in[\lceil m/2\rceil,m]$, some optimal decomposition $T$ of $W_a\otimes W_m$ (with block $A$ of size $a$) satisfies
$$\left|\left\{w\in T:\pi_w^A-\max(|I_w^A|-1,0)>\max\left(\frac{a\lceil m/2\rceil}{16|T|}-1,\,0\right)\right\}\right|\ \le\ |T|^{1-\delta},$$
where $I_w^A=\{i\in A:e_i\in\pi_A(A_w)\}$ is the set of weight-$1$ slices of $A$ met by $A_w$ and $\pi_w^A=\dim\pi_A(V_w)$.

## Description

Isolates the exact structural property needed for thin-frame local closure ([[S40408]]) to push unconditional lower bounds on $\chi(D^n_2)$ strictly past $n^{6/5}$ (up to $n^{16/13-o(1)}$) and $\chi(D^n_3)$ strictly past $n^{32/25}$ (up to $n^{84/65-o(1)}$), without improving the Sinha–Lovitz threshold $\Lambda(K)=K^{1/2+o(1)}$ ([[S40411]]). A term has large block-$A$ junk excess $\Delta_w^A=\pi_w^A-\max(|I_w^A|-1,0)$ only when its $A$-support flat has high dimension far exceeding the number of weight-1 slices it serves (high-dimensional junk-only flats).

Restatement check: (1) Non-vacuous under lower bounds on $\gamma(m,m)$: even if $|T|=\lceil m/2\rceil^2$, the threshold $\max(\frac{a\lceil m/2\rceil}{16|T|}-1,0)$ equals $0$, so $\mathrm{BJ}(\delta)$ asserts that at most $|T|^{1-\delta}$ terms have $\Delta_w^A\ge1$, a structural property not implied by any rank lower bound. (2) Satisfied with $\Delta_w^A=0$ on every term ($N_{\mathrm{junk}}=0$, hence $\mathrm{BJ}(1)$ holds) by every known $W$-product construction: pair products, spread decompositions ([[S37940]]), padded odd-parity states $O_k$ ([[S0318]], [[S38090]]), and junk basis states. (3) Existential form ("some optimal decomposition"), unaffected by universal-sharing barriers; its proved consequence [[S40411]] stays well below $n^{3/2}$.

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.6 (Theorem 1.9) and Section 2.1.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/15-attacking-BJ4-SC-and-directional-diversity.md` **barrier**: [[S41040]] constructs linearly independent decompositions of W_a (x) W_m of size <= (1 + m^(-beta)) gamma(a, m) (beta < 1/5) violating constant-floor BJ^(c_fl)(delta) for all c_fl < a/12 and delta > beta (even matching the S37384/S40726 shell d = floor(a^(4/5))), and [[S41041]] closes both support-collapse epoch/Sym-TDAC escape hatches of [[S40801]](b) while upgrading the unconditional small-drop single-Pauli cluster to m^(3/10).
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md` **partial**: [[S41240]](b) sharpens layer-1 exact-optimality dimension caps 4x to floor(Lambda(ceil(m/2))) + 3 and gives log-free stagewise layer-k caps 2 G_a H_K^sub + 1 (pinning high-junk terms at m^(6/5) into the shell m^(4/5 +/- o(1))), while [[S41125]](c) builds an exact-size m^2/4 decomposition of W_{18r} (x) W_{18r} with 2/27 of all terms having I_w^A = empty and Delta_w^A = 4 (refuting universal BJ^(c_fl) for c_fl < 4 and saturating c_fl = 4); existential pruning above c_fl >= 5 remains open.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/25-bounded-distance-connectivity-and-shell-pruning.md` **partial**: [[S41521]](a)-(d) proves the non-NORM-BASED layer-1 X-intersection-one, Z_4 flat-vanishing, and code-projector ball-size laws (eliminating dim V_w >= 6 on W_8), upgrades layer-1 pure junk to Delta_w = 4 on W_{16r}, and reduces breaking universal BJ^(c_fl) at exact size m^2/4 to attaining pi_w^A > c_fl in any exact-size k^2/4 decomposition of W_k (x) W_k; whether pi_w^A >= 5 is achievable at exact size k^2/4 (or existential BJ^(5) holds) remains open.

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
