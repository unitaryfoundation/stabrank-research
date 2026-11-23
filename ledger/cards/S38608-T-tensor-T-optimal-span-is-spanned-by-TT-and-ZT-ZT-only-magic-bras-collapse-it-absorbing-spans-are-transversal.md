---
id: S38608
aliases: [S38608]
kind: theorem
title: Calibration - the optimal span of T tensor T is span{TT, ZT ZT}, only the magic bras <T| (merge) and <ZT| (kill) collapse it; whenever chi(phi tensor Psi) = chi(Psi) and phi is orthogonal to no stabilizer state, every stabilizer bra on the block is injective on every optimal span
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S38600]
assumes: []
concludes: []
related: [S0005, S0010, S0011, S38332, S38604, S38607, S38601, S38610, S38613]
proofs: [attacks/round59-bk-star/01-linear-merge-law.md]
referees: [attacks/round59-bk-star/07-referee-01.md]
superseded_by:
tags: [calibration, magic-state, T-state, kernel, absorption]
lean:
statement_sha: 2889ec2d76ef5f9a
---

## Statement

Let $T=|0\rangle+e^{i\pi/4}|1\rangle$, $ZT=|0\rangle-e^{i\pi/4}|1\rangle$, $t_1=|00\rangle+i|11\rangle$, $t_2=|01\rangle+|10\rangle$. (i) $\mathrm{span}\{t_1,t_2\}=\mathrm{span}\{T\otimes T,ZT\otimes ZT\}$. (ii) For a nonzero vector $f$ on the first qubit, $\dim(\langle f|\otimes I)\mathrm{span}\{t_1,t_2\}\le1$ iff $f$ is a multiple of $T$ or of $ZT$; in particular every one-qubit stabilizer state $f$ gives an injective map on $\mathrm{span}\{t_1,t_2\}$. (iii) If $\phi$ on a qubit set $C$ and $\Psi$ on $R$ satisfy $\chi(\phi\otimes\Psi)=\chi(\Psi)$ and $\langle\sigma|\phi\rangle\ne0$ for every stabilizer state $\sigma$ on $C$, then for every optimal span $V$ of $\phi\otimes\Psi$ and every stabilizer state $\sigma$ on $C$, $\langle\sigma|_C\otimes I$ is injective on $V$, and $V$ contains no nonzero vector $u\otimes w$ with $u$ a stabilizer state on $C$.

## Description

Proof. (i) $(|0\rangle\pm\omega|1\rangle)^{\otimes2}=t_1\pm\omega t_2$, $\omega=e^{i\pi/4}$, $\omega^2=i$. (ii) $\langle f|V=\mathrm{span}\{\langle f|T\rangle T,\langle f|ZT\rangle ZT\}$ with $T\perp ZT$; $\langle T|_1t_1=T$ and $\langle T|_1t_2=\bar\omega T$, a merge of both terms under a non-stabilizer bra. (iii) S38600: $\dim\langle\sigma|V\ge\chi(\langle\sigma|\phi\rangle\Psi)=\chi(\Psi)=\dim V$; a stabilizer $\sigma\perp u$ (e.g. $Pu$, $P$ anticommuting with a stabilizer of $u$) would kill $u\otimes w$.

(iii) applies to $T^{\otimes2}$ and to $T^{\otimes6}=T\otimes T^{\otimes5}$ across any single-qubit cut ($\chi(T^{\otimes6})=\chi(T^{\otimes5})$, ledger S0010, S0011). It strengthens referee 08's remark (no term of a 6-term decomposition of $T^{\otimes6}$ is a product across a single qubit) from the terms to every vector of every optimal span.

Calibration of round 59 line 01: every statement of the file holds on $T\otimes T$ (LK with equality $2\ge2+0$, one slice class with excess $0$, no Pauli partners, skeleton sum $0$), and BK$^*_{\dim}$, BK$^*_\theta$, SK$_\theta$ all fail for this absorbing pair, as they must. Lesson: an absorbing span has a *magic product skeleton*; a proof for $W_m$ must exclude optimal tower spans of this kind.

## Evidence

`attacks/round59-bk-star/01-linear-merge-law.md` §1.5.

## History

- 2026-11-23 created in round 59 by line 01.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/07-referee-01.md (fixes listed there).
