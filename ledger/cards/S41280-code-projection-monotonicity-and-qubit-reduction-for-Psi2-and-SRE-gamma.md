---
id: S41280
aliases: [S41280]
kind: theorem
title: Stabilizer-code coset-splitting monotonicity for Psi_2 and exact O(s log s) qubit reduction for SRE_gamma (S41166)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S41160, S41165]
assumes: []
concludes: []
related: [S0023, S39565, S41162, S41166, S41167, S41168]
proofs: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
referees: [attacks/round62-dicke-beyond-32-25/28-referee-26.md]
superseded_by:
tags: [pauli-spectrum, gowers-u3, bell-projector, stabilizer-renyi, code-merging, qubit-reduction, NORM-BASED, round62]
lean:
statement_sha: 1f29f606d4444483
---

## Statement

1. *(Stabilizer-code coset-splitting monotonicity for $\Psi_2$):* Let $\mathcal C=\mathcal C(H)\subseteq(\mathbb C^2)^{\otimes n}$ be any stabilizer code with stabilizer group $H$ of dimension $k=n-m$ ($\dim\mathcal C=2^m$), and let $\{\mathcal C_\alpha\}_{\alpha\in\mathbb F_2^k}$ be the $2^k$ orthogonal syndrome coset codes of $H$ (with $\mathcal C_0=\mathcal C$). Then for every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, with $\Psi_2$ as in [[S41165]],
   $$\Psi_2(|f\rangle)\ \ge\ \sum_{\alpha\in\mathbb F_2^k}\|P_{\mathcal C_\alpha}f\|^8\,\Psi_2\!\left(\frac{P_{\mathcal C_\alpha}f}{\|P_{\mathcal C_\alpha}f\|}\right)\ \ge\ \|P_{\mathcal C}f\|^8\,\Psi_2\!\left(\frac{P_{\mathcal C}f}{\|P_{\mathcal C}f\|}\right)$$
   (taking $0^8\cdot\Psi_2(\cdot):=0$ whenever a projection vanishes).
2. *(Exact $O(s\log s)$ qubit reduction for $\Psi_2$ and [[S41166]]):* For integers $s\ge1$ and $m\ge1$, put
   $$\Psi_2^{\min}(s,m)\ :=\ \inf\big\{\Psi_2(|f\rangle):|f\rangle\in(\mathbb C^2)^{\otimes m},\ \|f\|=1,\ \chi(|f\rangle)\le s\big\},\qquad \Psi_2^{\min}(s)\ :=\ \inf_{n\ge1}\Psi_2^{\min}(s,n).$$
   Then $\Psi_2^{\min}(s,m)$ is nonincreasing in $m$, and for every $s\ge2$ with $m(s):=\lfloor 2(s-1)\log_2(2s)\rfloor$,
   $$\Psi_2^{\min}(s)\ \ge\ \frac1{16s^4}\,\Psi_2^{\min}\big(s,m(s)\big).$$
   Consequently, [[S41166]] (`SRE_\gamma`) holds for all $n\ge1$ if and only if it holds on $m\le 2(s-1)\log_2(2s)$ qubits (with the exact same exponent $\gamma\in(0,\frac12)$).

## Description

Elementary companion to [[S41160]], [[S41162]](3), and [[S41165]] completing the $O(s\log s)$ qubit-reduction quartet across all five open targets (`S4580`, `S39565`, `S40648`, `S40888`, `S41166`). Unlike `FID` ([[S41162]](3)(b)), which required an $\varepsilon$-dependent merge threshold $\eta=\sqrt\varepsilon/(2s)$ giving $O(s^{1+\gamma})$ qubits, $\Psi_2$ reduces directly to $m(s)=\lfloor 2(s-1)\log_2(2s)\rfloor=O(s\log s)$ qubits with only a fixed polynomial factor $(16s^4)^{-1}$, independent of $\gamma$ and $\varepsilon$.

Proof idea:
- Clause (1) iterates the single-Pauli splitting monotonicity [[S41165]](3) along any basis $g_1,\dots,g_k$ of $H$: the intermediate norm factors $\|P_{g_1}\cdots P_{g_{l-1}}f\|^8$ telescope identically across all $2^k$ orthogonal syndrome cosets $\mathcal C_\alpha$ (recovering $\Psi_2(|f\rangle)\ge F_S(|f\rangle)^4$ as the $k=n$ endpoint).
- Clause (2) applies [[S41160]](1) to a unit vector $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle=\sum_{a=1}^p|f_a\rangle$ ($|f_a\rangle\in\mathcal C_a$, $\dim\mathcal C_a=2^{m_a}$, $m_a\le m(s)$). Block Gershgorin gives $\sum_{a=1}^p\|f_a\|^2<2$, so Cauchy--Schwarz on $1=\sum_a\langle P_{\mathcal C_a}f|f_a\rangle$ forces some cluster $a^*$ with $\|P_{\mathcal C_{a^*}}f\|^2>\frac1{2s}$. Since $P_{\mathcal C_{a^*}}$ sends every stabilizer state to $0$ or a scaled stabilizer state in $\mathcal C_{a^*}$, the normalized projection $|w\rangle=P_{\mathcal C_{a^*}}f/\|P_{\mathcal C_{a^*}}f\|$ is Clifford-equivalent to $|\tilde w\rangle\otimes|0^{n-m_{a^*}}\rangle$ with $\chi(|\tilde w\rangle)\le s$, and Clause (1) plus monotonicity yields $\Psi_2(|f\rangle)\ge\|P_{\mathcal C_{a^*}}f\|^8\Psi_2(|w\rangle)>\frac1{16s^4}\Psi_2^{\min}(s,m(s))$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/23-referee-20.md`, Section 3 (Theorem A).

## History

- 2026-11-25 created in round 62 by referee 23 as an exact qubit-reduction companion to S41160 and S41165--S41166.
