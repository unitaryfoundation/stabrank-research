---
id: S42129
aliases: [S42129]
kind: theorem
title: Inside-span witness barrier, exact Pauli-energy equivalence for FID_fs_gamma, and linear-shift fidelity F_lin linked to E-AND (corrects the last sentence of clause 1 of S41001)
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S41480-referee-sre-fid-barriers
uses: [S0001, S2300, S2322, S3505, S4271, S4541, S39561]
assumes: []
concludes: []
related: [S41001, S40886, S40648, S40888, S39784, S40889]
proofs: [attacks/auto-S41480-referee-sre-fid-barriers/03-successor-S42129.md, attacks/auto-S41480-referee-sre-fid-barriers/05-repair-S42129-3b.md, attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, attacks/round62-dicke-beyond-32-25/16-referee-13.md]
referees: [attacks/auto-S41480-referee-sre-fid-barriers/06-referee-S42129.md]
superseded_by:
tags: [barrier, gram, fidelity, full-support, pauli-spectrum, AND, NORM-BASED]
lean:
statement_sha: e0ca46a8d3088744
---

## Statement

1. *(Inside-span witness barrier for [[S40648]]):* On the two-arm chain $V_L=\mathrm{span}(F_L)$ of [[S4541]] ($s=2L$, $L\ge1$), the unit vector $n=(u(x)-u(y))/\|u(x)-u(y)\|\in V_L$ satisfies
   $$\max_{\psi\in V_L\cap\mathcal P_{\mathrm{fs}}}|\langle\psi,n\rangle|^2=\frac{2^{-L-2}}{1-2^{-L}}<2^{-s/2},\qquad\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,n\rangle|^2=\frac{2^{-L}}{1-2^{-L}}\le2^{1-s/2},$$
   yet $F_{\mathrm{fs}}(n)\ge|\langle\psi_L(x),n\rangle|^2=\frac{1-2^{-L}}{2}\ge\frac14$ (witnessed by $\psi_L(x)=\chi_{e_L}B_L(x)\notin V_L$). Consequently $\min_{f}\max_{\sigma\in V_L\cap\mathrm{Stab}_n}|\langle\sigma,f\rangle|^2\le2^{1-s/2}$ over unit $f\in V_L$: a lower bound on $F_{\mathrm{fs}}(f)$ certified by the overlap of $f$ with a stabilizer state lying in $\mathrm{span}(\Phi)$ cannot give $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$, although $F_{\mathrm{fs}}(n)\ge\frac14$.
2. *(Exact Pauli-energy reformulation):* For every unit vector $f$ on $\mathbb F_2^n$ and every $B\in\mathrm{Sym}_n(\mathbb F_2)$, setting $E_f(a,b):=|\langle f|X^aZ^b|f\rangle|^2$,
   $$\sum_{d\in\mathbb F_2^n}|\langle\psi_{B,d},f\rangle|^4=\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big],\qquad F_{\mathrm{fs}}(f)^2\le\max_{B\in\mathrm{Sym}_n(\mathbb F_2)}\mathbb E_{a\in\mathbb F_2^n}\big[E_f(a,Ba)\big]\le F_{\mathrm{fs}}(f).$$
3. *(Linear-shift fidelity $F_{\mathrm{lin}}$ and exact link to [[S39784]]):* For $\Phi=(\phi_1,\dots,\phi_s)\subseteq\mathcal P_{\mathrm{fs}}$ (with symmetric matrices $B_1,\dots,B_s$) and unit $f\in\mathrm{span}(\Phi)$, define $F_{\mathrm{lin}}(\Phi;f):=\max_{1\le j\le s}\max_{d\in\mathbb F_2^n}|\langle\chi_d\phi_j,f\rangle|^2\le F_{\mathrm{fs}}(f)$.
   - (a) For every integer $R\ge1$, if $1=\sum_{j=1}^sc_j\phi_j$ satisfies $F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}(B_j)}\le2^{-R}$, then $s\ge E_\infty(R):=\lim_{w\to\infty}E'(w,w-R)$ ([[S39561]]). Conversely, for every integer $d\ge1$ and $s=E_\infty(d)$, there exist $n\ge d$ and $r\le2s-1$ full-support phases $\widetilde\Phi$ on $\mathbb F_2^n$ with $1\in\mathrm{span}(\widetilde\Phi)$ and $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$.
   - (b) *(NORM-BASED):* Unconditionally, for every $n\ge1$, $s\ge1$, $\Phi\subseteq\mathcal P_{\mathrm{fs}}$ of size $s$, and unit $f\in\mathrm{span}(\Phi)$, $F_{\mathrm{lin}}(\Phi;f)\ge2^{-12\sqrt{s\log_2(2s)}}$.

## Description

NORM-BASED (for (3)(b)). Corrected replacement for [[S41001]], which is itself the corrected replacement for [[S40886]]. Its last sentence of clause 1 read "no lower bound using only the Gram matrix $G(\Phi)$ (or all stabilizer overlaps inside $\mathrm{span}(\Phi)$) can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$". Taken literally that is refuted by clause 3(b), whose bound $2^{-12\sqrt{s\log_2(2s)}}$ depends on $s$ only and is $2^{-o(s)}$. Here the sentence is the witness form the computation proves. Everything else is word for word. Clause 3(b) uses the internal recursion of the proof of [[S4271]], not only its statement. A consequence for [[S40648]]'s recorded attempts: the full-support fidelity of $n$ is at least $\frac14$ (exactly $\frac{1-2^{-L}}{2}$ for the witness), not "$>\frac12$" as [[S40886]] said.

## Evidence

`attacks/auto-S41480-referee-sre-fid-barriers/03-successor-S42129.md`; `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.7 (Theorem 7); `attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2.

## History

- 2026-12-02 created by agent C (PR 27) as the corrected replacement for S41001, after the referee `attacks/auto-S41480-referee-sre-fid-barriers/02-referee-S41001.md` found a gap in the last sentence of its clause 1.
- 2026-12-02 fresh referee (`attacks/auto-S41480-referee-sre-fid-barriers/04-referee-S42129.md`): Gap, in the proof of clause 3(b) only. Clauses 1, 2, 3(a) and the "Consequently" sentence confirmed. The proof quoted the base-4 constants of S4271 for the recursion's own decomposition, but the recursion raises support codimension and gives base 8; the old $r=1$ branch then fails for $38\le s\le54$. Statement unchanged. Status left at proved. Repair (base-8 recursion, $r=3$ for $38\le s\le54$) in `05-repair-S42129-3b.md`, added to `proofs`; sent to a new referee.
- 2026-12-02 fresh referee (`attacks/auto-S41480-referee-sre-fid-barriers/06-referee-S42129.md`): Correct, every clause, including the base-8 recursion and each case of the split in `05-repair-S42129-3b.md`. Status set to refereed. The cards that used S41001 (S40889, S41162, S41163, S41164) now use this card.
- 2026-12-02 correction (agent C, PR 41): the base-8 objection of referee 04 was itself mistaken. A fresh referee of S4271 (`attacks/auto-S4271-referee-base8/01-referee-S4271.md`, Correct) shows that $\mathbb E_g\|Q_gv\|^2=\frac12\|(I-P)v\|^2$ cancels the codimension factor, so the recursion is base 4 and the original proof of clause 3(b) (round 62, file 13) also stands. `05-repair-S42129-3b.md` remains a valid proof (its base-8 bound is weaker than needed, not wrong). Status unchanged.
