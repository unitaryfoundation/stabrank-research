---
id: S41403
aliases: [S41403]
kind: theorem
title: Tight calibrations of Psi_2^min(s) (s^-3 Kerdock multiplexer and s^-3.400 destructive-interference tensor power), refutation of Psi_2 >= xi^-3, and massive-cancellation dichotomy for SRE_gamma
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S2305, S3505, S4456, S41165, S41280, S41400]
assumes: []
concludes: []
related: [S39565, S41166, S41168, S41401, S41402]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: []
superseded_by: S41480
tags: [calibration, barrier, stabilizer-renyi, extent, fidelity, kerdock, gram, NORM-BASED, round62]
lean:
statement_sha: e445647f8583afc3
---

## Statement

1. *(Exact orthogonal Kerdock multiplexer calibration):* For every $k\ge1$, $m\ge k$, and $s=2^k$, let $\{|\sigma_\alpha\rangle\}_{\alpha\in\mathbb F_2^k}$ be $2^k$ distinct full-support $\mathbb Z_4$-quadratic phases on $m$ qubits whose symmetric matrices $B_\alpha(x,y)=\mathrm{Tr}_{\mathbb F_{2^m}/\mathbb F_2}(\alpha xy)$ satisfy $\mathrm{rank}(B_\alpha+B_\beta)=m$ for all $\alpha\ne\beta$ (cf. [[S4456]]), and put $|f_{k,m}\rangle:=2^{-k/2}\sum_{\alpha\in\mathbb F_2^k}|\alpha\rangle|\sigma_\alpha\rangle\in(\mathbb C^2)^{\otimes(k+m)}$. Then $\chi(|f_{k,m}\rangle)\le s$,
   $$\frac1s\ \le\ F_S(|f_{k,m}\rangle)\ \le\ \frac1s+\frac1{2^m},\qquad \frac{s}{1+(s-1)2^{-m}}\ \le\ \xi(|f_{k,m}\rangle)\ \le\ s,$$
   and for every real $q>1$,
   $$s^{1-2q}\ \le\ \Psi_q(|f_{k,m}\rangle)\ \le\ s^{1-2q}+2^{-m}+s\,2^{-(q-1)m}.$$
   In particular, $\Psi_2^{\min}(s)\le s^{-3}$ for every power of two $s=2^k$ (and $\Psi_q^{\min}(s)\le s^{1-2q}$).
2. *(Destructive-interference calibration beating $s^{-3}$ and refutation of $\Psi_2\ge\xi^{-3}$):* For every integer $r\ge2$, put $|f_r^-\rangle:=(|0^r\rangle-|+^r\rangle)/\sqrt{2(1-2^{-r/2})}$. Then $\chi(|f_r^-\rangle)\le2$ (equal to $2$ for $r\ge3$), $\xi(|f_r^-\rangle)\le\frac2{1-2^{-r/2}}$, and
   $$\Psi_2(|f_r^-\rangle)\ =\ \frac1{2^r}+2(1-2^{-r})\left(\frac{1-2^{1-r/2}}{2(1-2^{-r/2})}\right)^4+\frac{(1-2^{-r})(1-2^{1-r})}{2^{r+1}(1-2^{-r/2})^4}.$$
   In particular:
   - (a) At $r=6$, $\Psi_2(|f_6^-\rangle)=\frac{65}{686}\approx0.094752$, so for every $k\ge1$ ($s=2^k$, $n=6k$), $|f_6^-\rangle^{\otimes k}$ has $\chi\le s$ and
     $$\Psi_2^{\min}(s)\ \le\ \Psi_2(|f_6^-\rangle^{\otimes k})\ =\ \left(\frac{65}{686}\right)^k\ =\ s^{-\log_2(686/65)}\ \approx\ s^{-3.39970}.$$
   - (b) At $r=8$, $\Psi_2(|f_8^-\rangle)=\frac{227}{2250}$ while $\xi(|f_8^-\rangle)\le\frac{32}{15}$, so $\Psi_2(|f_8^-\rangle)\,\xi(|f_8^-\rangle)^3\le\frac{227}{2250}(\frac{32}{15})^3=\frac{3719168}{3796875}<0.9796<1$; taking $k$-fold tensor powers yields $\Psi_2(|f_8^-\rangle^{\otimes k})\le\xi(|f_8^-\rangle^{\otimes k})^{-\log(2250/227)/\log(32/15)}\approx\xi^{-3.0273}$, refuting the universal inequality $\Psi_2(|f\rangle)\ge\xi(|f\rangle)^{-3}$.
3. *(Exact massive-cancellation dichotomy for [[S41166]]):* For every $n\ge1$, every real $q\ge1$, and every unit vector $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle$ ($|\phi_j\rangle\in\mathrm{Stab}_n$, Gram matrix $G_{jk}=\langle\phi_j|\phi_k\rangle$),
   $$\Psi_q(|f\rangle)\ \ge\ F_S(|f\rangle)^{2q}\ \ge\ \xi(|f\rangle)^{-2q}\ \ge\ \|c\|_1^{-4q}\qquad\Big(\text{and }\ge\Big(\frac{\lambda_{\min}(G)}s\Big)^{2q}\text{ if }G\succ0\Big).$$
   Combined with [[S41280]](2), for any fixed $\gamma\in(0,\frac12)$, the bound $\Psi_2(|f\rangle)\ge 2^{-C\chi(|f\rangle)^\gamma}$ holds for all $n\ge1$ and some $C>0$ if and only if there exists $C'>0$ such that every unit vector $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle$ on $m\le m(s)=\lfloor 2(s-1)\log_2(2s)\rfloor$ qubits obeying **massive $\ell_1$-cancellation** $\|c\|_1\ge 2^{\frac{C'}8 s^\gamma}$ (equivalently admitting a unit vector $u=c/\|c\|_2$ with $\|\sum_{j=1}^s u_j|\phi_j\rangle\|_2\le\sqrt s\,2^{-\frac{C'}8 s^\gamma}$, hence $\lambda_{\min}(G)\le s\,2^{-\frac{C'}4 s^\gamma}$) satisfies $\Psi_2(|f\rangle)\ge 2^{-C's^\gamma}$.

## Description

NORM-BASED. Calibrates the true minimum $\Psi_2^{\min}(s)$, sharply separates $\Psi_2$ from $\xi^{-3}$, and isolates the exact hard regime of [[S41166]]:
- Clause (1) evaluates $F_S$, $\xi$, and $\Psi_q$ asymptotically exactly on the uniform Kerdock multiplexer ($F_S=s^{-1}+o(1)$, $\xi=s-o(1)$, $\Psi_q=s^{1-2q}+o(1)$), beating previous calibrations of [[S41166]] ($s^{-0.887}$ from $T^{\otimes m}$ and $7s^{-2}$ from $W_s$) down to $s^{-3}$.
- Clause (2) exploits destructive Pauli interference on $|f_r^-\rangle\propto|0^r\rangle-|+^r\rangle$: for every $P\in H_j\setminus\{I\}$, the cross term $-2c^2 2^{-r/2}$ aligns negatively across all $2^r-1$ stabilizers simultaneously, pushing $\Psi_2(|f_r^-\rangle)=\frac18-\frac12 2^{-r/2}+O(2^{-r})$ strictly below $\frac18=2^{-3}$ for all $r\ge 5$. At $r=6$ this gives $\Psi_2=\frac{65}{686}$ and tensor powers $s^{-3.39970}$; at $r=8$ it refutes $\Psi_2\ge\xi^{-3}$ (showing that the exponent $4$ in $\Psi_2\ge F_S^4\ge\xi^{-4}$ of [[S41165]](1) cannot be lowered to $3$).
- Clause (3) formalizes the massive-cancellation dichotomy on $m\le O(s\log s)$ qubits: every well-conditioned or bounded-$\ell_1$ decomposition satisfies $\Psi_2\ge\|c\|_1^{-8}$ automatically, so proving [[S41166]] reduces completely to controlling exponentially near-dependent $s$-tuples of stabilizer states on $O(s\log s)$ qubits.

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.4 (Theorem 4).

## History

- 2026-11-25 created in round 62 by line 26.
