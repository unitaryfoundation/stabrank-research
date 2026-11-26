---
id: S2522
aliases: [S2522]
kind: proposition
title: exact symplectic index formula for phase-free stabilizer intersection and orthogonal code merging
status: refereed
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S1421, S1425, S2520, S2521, S2523, S2524]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)"]
referees: [attacks/round35-repair/referee-R04.md]
superseded_by:
tags: [stabilizer-codes, code-merging, symplectic, quadratic-forms, Sinha-Lovitz, round31]
lean:
statement_sha: fa2ae2fb8a3a708b
---

## Statement

For a normalized $n$-qubit stabilizer state $|s\rangle$ with support flat $A_s=x_s+V_s\subseteq\mathbb F_2^n$ and $\mathbb Z_4$-quadratic phase $p_s(x)$, let $\tilde B_s:\mathbb F_2^n\to(\mathbb F_2^n)^*$ be the binary symmetric bilinear form defined by $p_s(x\oplus a)-p_s(x)-p_s(a)+p_s(0)\equiv 2\,x^T\tilde B_sa\pmod4$, and let $G_s\le\overline{\mathcal P}_n\cong\mathbb F_2^n\times\mathbb F_2^n$ be its phase-free stabilizer group. Then:
1. $G_s=\{(a,b)\in\mathbb F_2^n\times\mathbb F_2^n:a\in V_s\text{ and }b\in\tilde B_sa+V_s^\perp\}$.
2. For any two stabilizer states $|s_1\rangle,|s_2\rangle$, their phase-free stabilizer intersection $G_{s_1}\cap G_{s_2}$ satisfies the exact identity
$$\log_2\frac{2^n}{|G_{s_1}\cap G_{s_2}|}=\dim\bigl(V_1/(V_1\cap V_2)\bigr)+\dim\bigl(V_2/(V_1\cap V_2)\bigr)+\mathrm{rank}_{\mathbb F_2}\bigl((\tilde B_1-\tilde B_2)\big|_{V_1\cap V_2}\bigr),$$
where $(\tilde B_1-\tilde B_2)|_{V_1\cap V_2}:V_1\cap V_2\to(V_1\cap V_2)^*$ is the restricted difference bilinear form; and whenever $\langle s_1|s_2\rangle\ne0$, $|\langle s_1|s_2\rangle|^2=|G_{s_1}\cap G_{s_2}|/2^n$.
3. For any two stabilizer codes $\mathcal C_1,\mathcal C_2\subseteq(\mathbb C^2)^{\otimes n}$ with signed stabilizer groups $H_1,H_2$ and phase-free stabilizer groups $G_1,G_2$ (even when $P_{\mathcal C_1}P_{\mathcal C_2}=0$), $[G_1\cap G_2:H_1\cap H_2]\in\{1,2\}$, so the common $+1$ eigenspace $\mathcal C$ of $H_1\cap H_2$ is a stabilizer code containing $\mathcal C_1\cup\mathcal C_2$ with $\dim\mathcal C\le 2\cdot 2^n/|G_1\cap G_2|$.

## Description

Translates Sinha-Lovitz code merging (arXiv:2610.06819, Lemma 3.2) into the computational-basis feature geometry $(V_s,\tilde B_s)$ and extends it to orthogonal codes ($P_1P_2=0$). The index $[G_{s_1}:G_{s_1}\cap G_{s_2}]=2^n/|G_{s_1}\cap G_{s_2}|$ is governed by the sum of the subspace distance $\dim(V_1+V_2)-\dim(V_1\cap V_2)$ and the symplectic rank of $(\tilde B_1-\tilde B_2)|_{V_1\cap V_2}$. When two codes $\mathcal C_1,\mathcal C_2$ are orthogonal because of conflicting stabilizer signs ($g\in H_1$, $-g\in H_2$, e.g. parallel disjoint flats or orthogonal characters sharing the same quadratic form), the sign discrepancy $\sigma:G_1\cap G_2\to\{\pm1\}$ is a group homomorphism with kernel $H_1\cap H_2$, so $[G_1\cap G_2:H_1\cap H_2]=2$ and merging still costs at most one extra qubit of code dimension beyond $2^n/|G_1\cap G_2|$. Used in [[S2523]] and [[S2524]].

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 3.1, Proposition 3.1.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Minor. All three clauses verified. Clause 2's last sentence needs $H_1\cap H_2=G_1\cap G_2$ from S2300's proof, and S2300 is absent from `uses`; repaired in two lines. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
