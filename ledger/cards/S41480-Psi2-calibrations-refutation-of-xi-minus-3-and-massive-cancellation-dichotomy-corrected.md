---
id: S41480
aliases: [S41480]
kind: theorem
title: Tight calibrations of Psi_2^min(s) (s^-3 Kerdock multiplexer and s^-3.400 destructive-interference tensor power), refutation of Psi_2 >= xi^-3, and massive-cancellation dichotomy for SRE_gamma (corrects S41403)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S2305, S3505, S4456, S41165, S41280, S41400]
assumes: []
concludes: []
related: [S39565, S41166, S41168, S41401, S41402, S41403]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md, attacks/round62-dicke-beyond-32-25/28-referee-26.md]
referees: [attacks/auto-S41480-referee-sre-fid-barriers/01-referee-S41480.md]
superseded_by:
tags: [calibration, barrier, stabilizer-renyi, extent, fidelity, kerdock, gram, NORM-BASED, successor, round62]
lean:
statement_sha: ea8a100eb8b2b844
---

## Statement

1. *(Exact orthogonal Kerdock multiplexer calibration):* For every $k\ge1$, $m\ge k$, and $s=2^k$, let $\{|\sigma_\alpha\rangle\}_{\alpha\in\mathbb F_2^k}$ be $2^k$ distinct full-support $\mathbb Z_4$-quadratic phases on $m$ qubits whose symmetric matrices $B_\alpha(x,y)=\mathrm{Tr}_{\mathbb F_{2^m}/\mathbb F_2}(\alpha xy)$ (indexing $\alpha$ over a $2^k$-subset of $\mathbb F_{2^m}$) satisfy $\mathrm{rank}(B_\alpha+B_\beta)=m$ for all $\alpha\ne\beta$ (cf. [[S4456]]), and put $|f_{k,m}\rangle:=2^{-k/2}\sum_{\alpha\in\mathbb F_2^k}|\alpha\rangle|\sigma_\alpha\rangle\in(\mathbb C^2)^{\otimes(k+m)}$. Then $\chi(|f_{k,m}\rangle)\le s$,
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
   Combined with [[S41280]](2), for any fixed $\gamma\in(0,\frac12)$, the following are equivalent:
   - (i) There exists $C>0$ such that $\Psi_2(|f\rangle)\ge 2^{-C\chi(|f\rangle)^\gamma}$ holds for all $n\ge1$ and all unit vectors $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (i.e., [[S41166]] holds at exponent $\gamma$).
   - (ii) There exists $C'>0$ such that for every $s\ge2$ and every unit vector $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle$ on $m\le m(s):=\lfloor 2(s-1)\log_2(2s)\rfloor$ qubits obeying **massive $\ell_1$-cancellation** $\|c\|_1\ge 2^{\frac{C'}8 s^\gamma}$ (which implies that $u=c/\|c\|_2$ satisfies $\|\sum_{j=1}^s u_j|\phi_j\rangle\|_2\le\sqrt s\,2^{-\frac{C'}8 s^\gamma}$ and $\lambda_{\min}(G)\le s\,2^{-\frac{C'}4 s^\gamma}$), one has $\Psi_2(|f\rangle)\ge 2^{-C's^\gamma}$.
   - (iii) There exists $C'>0$ such that for every $s\ge2$ and every unit vector $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle$ on $m\le m(s)$ qubits whose Gram matrix satisfies $\lambda_{\min}(G)\le s\,2^{-\frac{C'}4 s^\gamma}$ (or which admits $u=c/\|c\|_2$ with $\|\sum_{j=1}^s u_j|\phi_j\rangle\|_2\le\sqrt s\,2^{-\frac{C'}8 s^\gamma}$), one has $\Psi_2(|f\rangle)\ge 2^{-C's^\gamma}$.

## Description

NORM-BASED. Clean corrected replacement for [[S41403]] (Referee 28 audit `28-referee-26.md`). Clauses (1), (2), and the first display of (3) are mathematically identical to [[S41403]]; the sole fix is in Clause (3)'s dichotomy wording: for a fixed unit decomposition $|f\rangle=\sum_{j=1}^s c_j|\phi_j\rangle$ and fixed $C'$, $\|c\|_1\ge 2^{\frac{C'}8 s^\gamma}$ implies $\|\sum_{j=1}^s u_j|\phi_j\rangle\|_2\le\sqrt s\,2^{-\frac{C'}8 s^\gamma}$ and $\lambda_{\min}(G)\le s\,2^{-\frac{C'}4 s^\gamma}$, NOT conversely (they differ by up to a factor $\sqrt s$ on geometrically decaying chains such as [[S40641]]). Splitting the global existential equivalence cleanly into (i) $\Leftrightarrow$ (ii) $\Leftrightarrow$ (iii) makes every logical implication exact: (i) $\Rightarrow$ (iii) $\Rightarrow$ (ii) is immediate (since $\|c\|_1\ge 2^{\frac{C'}8 s^\gamma}\implies\|c\|_2\ge s^{-1/2}2^{\frac{C'}8 s^\gamma}\implies\lambda_{\min}(G)\le s\,2^{-\frac{C'}4 s^\gamma}$), and (ii) $\Rightarrow$ (i) follows from $\Psi_2(|f\rangle)\ge\|c\|_1^{-8}$ together with [[S41280]](2).

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.4 (Theorem 4).
- `attacks/round62-dicke-beyond-32-25/28-referee-26.md`, Section 2.5 (independent re-derivation, brute-force verification of $|f_r^-\rangle$ for $r=2\dots8$, and Clause (3) fix).

## History

- 2026-11-25 created in round 62 by referee 28 as a corrected replacement for S41403 (fixing the fixed-$C'$ inline equivalence slip in Clause (3)).
- 2026-12-02 refereed (agent C, PR 27): fresh referee, Correct (`attacks/auto-S41480-referee-sre-fid-barriers/01-referee-S41480.md`). The referee recomputed the examples exactly ($r=6$: $\Psi_2=65/686$, exponent $\approx3.39970$; $r=8$: $227/2250$) and supplied two steps the source leaves implicit: the uniform coset distribution behind the $F_S$ bound in (1), and padding a rank-$s'<s$ state to $s$ terms in (3). Scope remark: $\Psi_q^{\min}(s)\le s^{1-2q}$ needs $q>1$, as the display already assumes. The refutation of $\Psi_2\ge\xi^{-3}$ holds already at $r=6$ without tensor powers ($0.10089<(15/32)^3$).
