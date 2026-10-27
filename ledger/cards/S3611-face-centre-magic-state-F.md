---
id: S3611
aliases: [S3611]
kind: definition
title: the face-centre magic state F (Bloch vector (1,1,1)/sqrt3, eigenvector of the order-3 Clifford SH) and its exponent c_F
status: stated
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0001, S0300]
assumes: []
concludes: []
related: [S3612, S3613, S3614]
proofs: []
referees: []
superseded_by:
tags: [definition, face-centre, magic-state, round33, xenon]
statement_sha: d590ab3e18f1b832
---

## Statement

The *face-centre state* is $F=(1+\sqrt3)|0\rangle+(1+i)|1\rangle$ (unnormalized), the single-qubit state with Bloch vector $(1,1,1)/\sqrt3$; it is an eigenvector of the order-3 Clifford $SH$, whose conjugation action cycles $X\to Z\to Y\to X$. Its Clifford orbit consists of the eight states with Bloch vectors $(\pm1,\pm1,\pm1)/\sqrt3$. Its stabilizer-rank exponent is $c_F=\lim_mm^{-1}\log_2\chi(F^{\otimes m})$ in the sense of S0300. The amplitudes of $F^{\otimes m}$ lie in $\mathbb Q(\sqrt3,i)=\mathbb Q(\zeta_{12})$.

## Description

The "T-type" magic state of Bravyi and Kitaev, called $|T\rangle$ in the sibling repository `../stabrank` and in Bevins (arXiv 2610.17500); this ledger reserves $T$ for the $\pi/8$ state, so the face-centre state gets the letter $F$. It is the only single-qubit state (up to Cliffords) whose two copies lie in a two-qubit stabilizer plane with three stabilizer rays (S3610), which is what makes Bevins's dictionary method work for it (S3612) and not for $T$ (S3608). Its field $\mathbb Q(\zeta_{12})$ meets the $\pi/8$ field $\mathbb Q(\zeta_8)$ only in $\mathbb Q(i)$, so no single postselected Clifford map converts powers of one into powers of the other (S3614); as a symmetric state it still satisfies $c_F\le c_{\mathrm{sym}}\le4c_T$ (S0304).

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Sections 1 and 8.

## History

- 2026-10-27 created in round 33 (xenon).
