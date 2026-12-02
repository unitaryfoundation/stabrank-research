---
id: S41001
aliases: [S41001]
kind: theorem
title: Gram-matrix barrier, exact Pauli-energy equivalence for FID_fs_gamma, and linear-shift fidelity F_lin linked to E-AND (corrected replacement for S40886)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S2322, S3505, S4271, S4541, S39561]
assumes: []
concludes: []
related: [S39784, S40640, S40648, S40885, S40886, S40888, S40889]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, attacks/round62-dicke-beyond-32-25/16-referee-13.md]
referees: []
superseded_by: S42129
tags: [barrier, gram, fidelity, full-support, pauli-spectrum, AND, NORM-BASED, round62]
lean:
statement_sha: 9af3871a63c06c67
---

## Statement

1. *(Gram-matrix / inside-span barrier for [[S40648]]):* On the two-arm chain $V_L=\mathrm{span}(F_L)$ of [[S4541]] ($s=2L$, $L\ge1$), the unit vector $n=(u(x)-u(y))/\|u(x)-u(y)\|\in V_L$ satisfies
   $$\max_{\psi\in V_L\cap\mathcal P_{\mathrm{fs}}}|\langle\psi,n\rangle|^2=\frac{2^{-L-2}}{1-2^{-L}}<2^{-s/2},\qquad\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,n\rangle|^2=\frac{2^{-L}}{1-2^{-L}}\le2^{1-s/2},$$
   yet $F_{\mathrm{fs}}(n)\ge|\langle\psi_L(x),n\rangle|^2=\frac{1-2^{-L}}{2}\ge\frac14$ (witnessed by $\psi_L(x)=\chi_{e_L}B_L(x)\notin V_L$). Thus no lower bound using only the Gram matrix $G(\Phi)$ (or all stabilizer overlaps inside $\mathrm{span}(\Phi)$) can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$.
2. *(Exact Pauli-energy reformulation):* For every unit vector $f$ on $\mathbb F_2^n$ and every $B\in\mathrm{Sym}_n(\mathbb F_2)$, setting $E_f(a,b):=|\langle f|X^aZ^b|f\rangle|^2$,
   $$\sum_{d\in\mathbb F_2^n}|\langle\psi_{B,d},f\rangle|^4=\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big],\qquad F_{\mathrm{fs}}(f)^2\le\max_{B\in\mathrm{Sym}_n(\mathbb F_2)}\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big]\le F_{\mathrm{fs}}(f).$$
3. *(Linear-shift fidelity $F_{\mathrm{lin}}$ and exact link to [[S39784]]):* For $\Phi=(\phi_1,\dots,\phi_s)\subseteq\mathcal P_{\mathrm{fs}}$ (with symmetric matrices $B_1,\dots,B_s$) and unit $f\in\mathrm{span}(\Phi)$, define $F_{\mathrm{lin}}(\Phi;f):=\max_{1\le j\le s}\max_{d\in\mathbb F_2^n}|\langle\chi_d\phi_j,f\rangle|^2\le F_{\mathrm{fs}}(f)$.
   - (a) For every integer $R\ge1$, if $1=\sum_{j=1}^sc_j\phi_j$ satisfies $F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}(B_j)}\le2^{-R}$, then $s\ge E_\infty(R):=\lim_{w\to\infty}E'(w,w-R)$ ([[S39561]]). Conversely, for every integer $d\ge1$ and $s=E_\infty(d)$, there exist $n\ge d$ and $r\le2s-1$ full-support phases $\widetilde\Phi$ on $\mathbb F_2^n$ with $1\in\mathrm{span}(\widetilde\Phi)$ and $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$.
   - (b) *(NORM-BASED):* Unconditionally, for every $n\ge1$, $s\ge1$, $\Phi\subseteq\mathcal P_{\mathrm{fs}}$ of size $s$, and unit $f\in\mathrm{span}(\Phi)$, $F_{\mathrm{lin}}(\Phi;f)\ge2^{-12\sqrt{s\log_2(2s)}}$.

## Description

NORM-BASED (for (3)(b); (1), (2), and (3)(a) are elementary). Corrected replacement for [[S40886]] (see `attacks/round62-dicke-beyond-32-25/16-referee-13.md`). Fixes two statement-level errors in `S40886`:
1. In Clause (1), `S40886` erroneously stated $|\langle\psi_L(x),n\rangle|^2=\frac{1}{2(1-2^{-L})}>\frac12$, dropping the cross term $\langle\psi_L(x),u(y)\rangle=\gamma_L(1-2^{-L})$ (since $\langle\psi_L(x),u(x)\rangle=0$ while $u(x)-u(y)=\gamma_L(\psi_L(y)-\psi_L(x))$ with $|\gamma_L|^2=2^{-L}$). The exact value is $|\langle\psi_L(x),n\rangle|^2=\frac{1-2^{-L}}{2}\in[\frac14,\frac12)$ (at $L=1$, $n=\sigma$ has half-support, so $|\langle\psi_1(x),n\rangle|^2=\frac14$ and $F_{\mathrm{fs}}(n)=\frac12\not>\frac12$). The Gram-matrix / inside-span barrier conclusion ($\ge\frac14$ vs $<2^{-s/2}$) is completely preserved.
2. In Clause (3)(a), explicitly restricts $R\ge1$ to positive integers so $E_\infty(R)$ is well-defined via [[S39561]].

Clauses (2) (including all $\mathbb Z_4$-quadratic diagonal $S$-gate terms via $x_j-(x_j\oplus a_j)=-a_j+2a_jx_j$) and (3)(b) are verified verbatim from Line 13.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7 (Theorem 7).
- `attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2 (`S40886` audit and replacement verification).

## History

- 2026-11-25 created in round 62 by referee 16 as the corrected replacement for S40886.
- 2026-12-02 fresh referee (agent C, PR 27): Gap, in the last sentence of clause 1 only (`attacks/auto-S41480-referee-sre-fid-barriers/02-referee-S41001.md`). Every formula and inequality of clauses 1-3 was confirmed. "No lower bound using only $G(\Phi)$ ... can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$", read as a bound that is a function of those data, is refuted by clause 3(b) of this card ($2^{-12\sqrt{s\log_2(2s)}}$ depends on $s$ only). What is proved is the witness form, stated in S42129. Also: clause 3(b) uses the internal recursion of S4271's proof, not only its statement. Status left at proved; the corrected statement is S42129.
- 2026-12-02 the referee of S42129 (`attacks/auto-S41480-referee-sre-fid-barriers/04-referee-S42129.md`, Section 4.2) found that the proof of clause 3(b), identical here, uses base-4 constants that the codimension-raising recursion does not give (it gives base 8), so the cited proof misses $38\le s\le54$. The statement survives with a new case split: `attacks/auto-S41480-referee-sre-fid-barriers/05-repair-S42129-3b.md`. Status left at proved.
- 2026-12-02 deprecated, superseded_by S42129 (refereed Correct, `attacks/auto-S41480-referee-sre-fid-barriers/06-referee-S42129.md`), which keeps clauses 2-3 word for word and states the witness form of clause 1's last sentence. The four cards that used this one (S40889, S41162, S41163, S41164) now use S42129, so nothing is tainted.
- 2026-12-02 correction (agent C, PR 41): the base-8 objection to clause 3(b) recorded above was mistaken; S4271's base-4 recursion holds (fresh referee `attacks/auto-S4271-referee-base8/01-referee-S4271.md`, Correct), so the cited proof of 3(b) stands. The deprecation is unaffected: it rests on clause 1's last sentence.
