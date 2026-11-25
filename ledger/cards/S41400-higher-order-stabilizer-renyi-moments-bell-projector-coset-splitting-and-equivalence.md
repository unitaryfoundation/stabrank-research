---
id: S41400
aliases: [S41400]
kind: theorem
title: Higher-order stabilizer Renyi moments Psi_q(|f>) (q >= 1) - 2q-copy Bell projector, m-fold self-dual convolution, Bell-sampling duality, generalized coset-splitting monotonicity, code floor 1/D, qubit reduction, and Renyi equivalence with SRE_gamma
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2305, S3611, S41160, S41165, S41280]
assumes: []
concludes: []
related: [S0023, S39565, S41166, S41167, S41401, S41402, S41403, S41404, S41405]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: [attacks/round62-dicke-beyond-32-25/28-referee-26.md]
superseded_by:
tags: [pauli-spectrum, bell-projector, stabilizer-renyi, gowers-u3, qubit-reduction, NORM-BASED, round62]
lean:
statement_sha: c458afebc192bf8e
---

## Statement

For every $n\ge1$, every real $q\ge1$, and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, define the order-$q$ stabilizer R\'enyi moment
$$\Psi_q(|f\rangle)\ :=\ \frac1{2^n}\sum_{P\in\overline{\mathcal P}_n}|\langle f|P|f\rangle|^{2q}\ =\ \frac1{2^n}\sum_{a,b\in\mathbb F_2^n}|\langle f|X^aZ^b|f\rangle|^{2q},$$
where $\overline{\mathcal P}_n=\{P_{a,b}:=i^{a\cdot b}X^aZ^b:a,b\in\mathbb F_2^n\}$. Then:

1. *(Basic invariants, magic-state values, and $2q$-copy Bell-projector identity):* $\Psi_q$ is Clifford-invariant, multiplicative on tensor products, and satisfies $\Psi_q(|\sigma\rangle)=1$ for all $|\sigma\rangle\in\mathrm{Stab}_n$, $\Psi_q(|T\rangle^{\otimes n})=(\frac12+2^{-q})^n$, and $\Psi_q(|F\rangle^{\otimes n})=(\frac12+\frac12\cdot3^{1-q})^n$ (with $|F\rangle$ the normalized face-centre state of [[S3611]]). For every integer $q\ge1$, $\{P_{a,b}^{\otimes q}\otimes(P_{a,b}^*)^{\otimes q}:a,b\in\mathbb F_2^n\}$ is an abelian stabilizer group of order $4^n$ with all $+1$ signs whose code projector $P_{\widetilde{\mathcal B}_n^{(q)}}$ satisfies $\Psi_q(|f\rangle)=2^n\|P_{\widetilde{\mathcal B}_n^{(q)}}(|f\rangle^{\otimes q}\otimes|f^*\rangle^{\otimes q})\|_2^2$ (and for every even integer $q\ge2$, $\{P_{a,b}^{\otimes 2q}\}$ itself has all $+1$ signs with $\Psi_q(|f\rangle)=2^n\|P_{\mathcal B_n^{(q)}}|f\rangle^{\otimes 2q}\|_2^2$).
2. *(Exact $m$-fold self-dual convolution and 2-copy Bell-sampling duality):* With $E_f(x):=|\langle f|P_x|f\rangle|^2$ ($x\in\mathbb F_2^{2n}$), for every integer $m\ge2$,
   $$\sum_{x_1+\dots+x_m=0}E_f(x_1)\cdots E_f(x_m)\ =\ 2^{(m-2)n}\sum_{u\in\mathbb F_2^{2n}}E_f(u)^m\ =\ 2^{(m-1)n}\Psi_m(|f\rangle).$$
   Moreover, with the $2$-copy Bell basis $|\Psi_x\rangle:=(P_x\otimes I)|\Phi^+\rangle^{\otimes n}$ ($x\in\mathbb F_2^{2n}$), the $4$-copy Bell code projector of [[S41165]](1) decomposes identically as $P_{\mathcal B_n}=\sum_{x\in\mathbb F_2^{2n}}|\Psi_x\rangle\langle\Psi_x|\otimes|\Psi_x\rangle\langle\Psi_x|$, whence $\Psi_2(|f\rangle)=2^n\sum_{x\in\mathbb F_2^{2n}}|\langle\Psi_x|f,f\rangle|^4=2^{-n}\sum_{x\in\mathbb F_2^{2n}}|\langle f^*|P_x|f\rangle|^4$.
3. *(Generalized coset-splitting monotonicity and $q$-independent code-dimension floor):* For every real $q\ge1$ and every stabilizer code $\mathcal C=\mathcal C(H)\subseteq(\mathbb C^2)^{\otimes n}$ with $\dim H=k=n-m$ and orthogonal syndrome coset codes $\{\mathcal C_\alpha\}_{\alpha\in\mathbb F_2^k}$,
   $$\Psi_q(|f\rangle)\ \ge\ \sum_{\alpha\in\mathbb F_2^k}\|P_{\mathcal C_\alpha}f\|^{4q}\,\Psi_q\!\left(\frac{P_{\mathcal C_\alpha}f}{\|P_{\mathcal C_\alpha}f\|}\right)$$
   (taking $0^{4q}\cdot\Psi_q(\cdot):=0$). Whenever $|f\rangle$ lies in a stabilizer code of dimension $D\ge1$,
   $$\Psi_q(|f\rangle)\ \ge\ \frac1D\left(1+\frac{D-1}{(D+1)^{q-1}}\right)\ \ge\ \frac1D.$$
4. *(Fidelity bound and exact R\'enyi monotonicity / equivalence across all $q>1$):* For every real $q\ge1$, $F_S(|f\rangle)^{2q}\le\Psi_q(|f\rangle)\le1$. For all real $1<q_1<q_2<\infty$,
   $$\Psi_{q_1}(|f\rangle)^{\frac{q_2-1}{q_1-1}}\ \le\ \Psi_{q_2}(|f\rangle)\ \le\ \Psi_{q_1}(|f\rangle).$$
5. *(Exact $O(s\log s)$ qubit reduction and exponent equivalence for all $q>1$):* With $\Psi_q^{\min}(s,m):=\inf\{\Psi_q(|f\rangle):|f\rangle\in(\mathbb C^2)^{\otimes m},\,\|f\|=1,\,\chi(|f\rangle)\le s\}$, $\Psi_q^{\min}(s):=\inf_{n\ge1}\Psi_q^{\min}(s,n)$, and $m(s):=\lfloor 2(s-1)\log_2(2s)\rfloor$, for every $q\ge1$ and $s\ge2$,
   $$\Psi_q^{\min}(s)\ \ge\ \frac1{(2s)^{2q}}\,\Psi_q^{\min}\big(s,m(s)\big).$$
   Consequently, for every fixed $\gamma\in(0,\frac12)$, the bound $\Psi_2(|f\rangle)\ge 2^{-C\chi(|f\rangle)^\gamma}$ for some $C>0$ holds across all $n\ge1$ if and only if $\Psi_q(|f\rangle)\ge 2^{-C_q\chi(|f\rangle)^\gamma}$ holds for any (equivalently, every) fixed real $q>1$ on $m\le m(s)$ qubits.

## Description

NORM-BASED (Clause (4) uses the fidelity definition [[S2305]]; all proofs are completely elementary and free of [[S2301]]/[[S2303]]/Lemma Q). Extends the degree-$4$ functional $\Psi_2$ ([[S41165]], [[S41280]]) to the entire one-parameter family $\Psi_q(|f\rangle)$ ($q\ge1$).

Key structural insights:
- The code-dimension floor $\Psi_q(|f\rangle)\ge 1/D$ is **independent of $q$** (coming from the identity Pauli $P=I$ alone), whereas the splitting norm exponent is $2q$ (so taking the $2q$-th root shrinks the code-dimension exponent to $1/(2q)$, which is the engine behind the 65% record sharpening of [[S41401]]).
- Single-Pauli splitting extends to all real $q\ge1$ via the elementary superadditivity $|u+v|^{2q}+|u-v|^{2q}\ge 2|u|^{2q}+2|v|^{2q}$ (from $(1+b)^{2q-1}\ge(1-b)^{2q-1}+(2b)^{2q-1}\ge(1-b)^{2q-1}+2b^{2q-1}$ on $b\in[0,1]$).
- Exact R\'enyi interpolation $\Psi_{q_1}^{(q_2-1)/(q_1-1)}\le\Psi_{q_2}\le\Psi_{q_1}$ (by Jensen on the Pauli probability distribution $p_f(P)=2^{-n}E_f(P)$) proves that [[S41166]] (`SRE_\gamma`) has the exact same exponent $\gamma$ for every real $q>1$.
- The Bell-basis diagonalization $P_{\mathcal B_n}=\sum_x|\Psi_x\rangle\langle\Psi_x|^{\otimes 2}$ links $\Psi_2$ identically to $2$-copy Bell sampling $q_f(x)=|\langle\Psi_x|f,f\rangle|^2$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.1 (Theorem 1).

## History

- 2026-11-25 created in round 62 by line 26.
