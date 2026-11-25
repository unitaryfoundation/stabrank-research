---
id: S41160
aliases: [S41160]
kind: theorem
title: Dimension-free elementary superspace healing tau_stab(V) <= 2^((2 sqrt(2) + o(1)) sqrt(s) log2 s) and exact qubit reduction to 2(s-1) log2(2s) qubits
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S4547, S40887]
assumes: []
concludes: []
related: [S2301, S4391, S4462, S4580, S41161, S41162]
proofs: [attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md]
referees: [attacks/round62-dicke-beyond-32-25/23-referee-20.md]
superseded_by:
tags: [conditioning, superspace, stabilizer-basis, healing, code-merging, qubit-reduction, subexponential, round62]
lean:
statement_sha: b30ee39971769bb7
---

## Statement

For every integer $s\ge2$, put $m(s):=\lfloor 2(s-1)\log_2(2s)\rfloor$.

1. *(Exact qubit reduction via [[S2300]](2) code merging):* For every $n\ge1$ and every list $S$ of $s\ge2$ normalized stabilizer states on $n$ qubits, greedy [[S2300]](2) code merging at threshold $(2s)^{-1}$ partitions $S=C_1\sqcup\dots\sqcup C_p$ ($p\le s$, $s_a:=|C_a|\ge1$) inside stabilizer codes $\mathcal C_1,\dots,\mathcal C_p\subseteq(\mathbb C^2)^{\otimes n}$ such that $\dim\mathcal C_a=2^{m_a}$ with $m_a\le\lfloor 2(s_a-1)\log_2(2s)\rfloor\le m(s)$, $\|P_{\mathcal C_a}P_{\mathcal C_b}\|_{\mathrm{op}}<(2s)^{-1}$ for all $a\ne b$, and each $\mathcal C_a$ is Clifford-isometric to $(\mathbb C^2)^{\otimes m_a}$. If $S\subseteq\mathcal P_{\mathrm{fs}}$ consists of full-support $\mathbb Z_4$-quadratic phases, then for any $i_0\in C_a$ the diagonal Clifford $D_{i_0}=\mathrm{diag}(\phi_{i_0})$ satisfies $D_{i_0}^\dagger H_{\mathcal C_a}D_{i_0}=\{X^u:u\in U_a\}$ ($\mathrm{codim}_{\mathbb F_2^n}(U_a)=m_a$), and any linear surjection $\pi_a:\mathbb F_2^n\to\mathbb F_2^{m_a}$ with $\ker\pi_a=U_a$ induces an isometry $\tilde f\mapsto D_{i_0}(\tilde f\circ\pi_a)$ from $(\mathbb C^2)^{\otimes m_a}$ onto $\mathcal C_a$ preserving full-support $\mathbb Z_4$-quadratic phases and linear shifts bijectively.
2. *(Dimension-free superspace healing for $\tau_{\mathrm{stab}}(V)$, sharpening [[S40887]](2)):* For every $n\ge1$ and every subspace $V\subseteq(\mathbb C^2)^{\otimes n}$ spanned by $s\ge2$ stabilizer states, there exists a superspace $W\supseteq V$ admitting a normalized stabilizer basis $P$ with $\lambda_{\min}(G(P))>\frac14$ and
   $$\dim W\ \le\ s\cdot 2^{2\sqrt2\sqrt{s\log_2(2s)\log_2(2(s-1)\log_2(2s))}},$$
   hence unconditionally and independently of $n$ (without Sinha--Lovitz [[S2301]] Pauli averaging),
   $$\tau_{\mathrm{stab}}(V)\ \le\ 4s\cdot 2^{2\sqrt2\sqrt{s\log_2(2s)\log_2(2(s-1)\log_2(2s))}}\ =\ 2^{(2\sqrt2+o(1))\sqrt s\log_2 s}.$$
3. *(Exact qubit reduction for [[S4580]] full-support $\tau(V)$):* Letting $\tau_{\max}(s,m')$ be the supremum of full-support $\tau(V)$ ([[S4547]]) over all $m'$-qubit spans of $s$ full-support phases, $\tau_{\max}(s,\le m):=\max_{1\le m'\le m}\tau_{\max}(s,m')$, and $\tau_{\max}(s):=\sup_{n\ge1}\tau_{\max}(s,n)$, for every $s\ge2$:
   $$\tau_{\max}(s)\ \le\ 2s\cdot\tau_{\max}\big(s,\le m(s)\big)^2.$$

## Description

Elementary (Sinha--Lovitz-free) 15-line sharpening of [[S40887]](2) that collapses the dimension-free exponent from $6s^{2/3}\log_2(2s)$ all the way down to $(2\sqrt2+o(1))\sqrt s\log_2 s$, matching [[S40887]](1)'s $n=\mathrm{poly}(s)$ bound uniformly over ALL $n\ge1$ (and giving an elementary, Pauli-averaging-free proof of $\xi(|v\rangle)\le 2^{(2\sqrt2+o(1))\sqrt s\log_2 s}\||v\rangle\|^2$ via $\xi\le\tau_{\mathrm{stab}}$).

Proof idea: instead of greedy truncated subgroups inside [[S40887]](2) (whose projector count $L_h$ grew as $(3s)^h$), first merge all pairs of clusters with $\|P_{\mathcal C_a}P_{\mathcal C_b}\|_{\mathrm{op}}\ge(2s)^{-1}$ via [[S2300]](2). Each terminal cluster code $\mathcal C_a$ has dimension $2^{m_a}\le(2s)^{2(s_a-1)}$, so $m_a\le 2(s-1)\log_2(2s)$, while cross-cluster overlaps are strictly below $(2s)^{-1}$. Running [[S40887]](1) inside each $m_a$-qubit code $\mathcal C_a$ and combining by block Gershgorin yields $\lambda_{\min}>\frac14$ and the stated dimension bound. For full-support phases, conjugating $H_{\mathcal C_a}$ by $D_{i_0}=\mathrm{diag}(\phi_{i_0})$ produces a pure-$X$ translation group $\{X^u:u\in U_a\}$, giving a phase-preserving pullback isometry from $\mathbb F_2^{m_a}$ onto $\mathcal C_a$ and reducing [[S4580]] to $n\le 2(s-1)\log_2(2s)$ qubits.

## Evidence

- `attacks/round62-dicke-beyond-32-25/20-pauli-energy-and-elementary-tau-sharpening.md`, Section 1.1 (Theorem 1).

## History

- 2026-11-25 created in round 62 by line 20.
