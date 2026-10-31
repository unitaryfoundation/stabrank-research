---
id: S0422
aliases: [S0422]
kind: lemma
title: A(M) is nondecreasing - adjoining a disjoint point state preserves L_V / L_S(V)
status: refereed
priority: normal
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0392]
related: [S0421, S0381, S0106]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: [attacks/round29-depth/25-referee-wave.md, attacks/round36-referee/referee-N57.md]
superseded_by:
tags: [exact, 2-adic, lattice]
statement_sha: f20a87831aa0acfa
---

## Statement

For a stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ let $V'=(V\otimes\delta_0)\oplus\mathbb Q(i)\,\delta_{0^n}\otimes\delta_1\subseteq\mathbb Q(i)^{2^{n+1}}$. Then $\dim V'=\dim V+1$, $L_S(V')=(L_S(V)\otimes\delta_0)\oplus R\,\delta_{0^n}\otimes\delta_1$, $L_{V'}=(L_V\otimes\delta_0)\oplus R\,\delta_{0^n}\otimes\delta_1$, so $L_{V'}/L_S(V')\cong L_V/L_S(V)$. In particular $A(M+1)\ge A(M)$ for all $M$.

## Description

A stabilizer state restricted to a coordinate hyperplane is a stabilizer state or $0$ (flats meet hyperplanes in flats), so every stabilizer ray of $V'$ splits into a stabilizer ray of $V$ (or $0$) on $x_{n+1}=0$ and a multiple of the point state on $x_{n+1}=1$. Used to fill in $A(3)\ge A(2)=2$ in [[S0421]]; makes statements "$A(M)\ge f(M)$ at $M=2^m$" valid for all $M$ with $f(2^{\lfloor\log_2M\rfloor})$.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` Lemma 1.1a.

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-06 round 27: `uses:` re-pointed from the question S0106 to the definition card S0392 (only the notation A(M) is used); S0106 kept in related.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 3): slice argument for $L_S(V')$ and coordinatewise integrality for $L_{V'}$ re-derived; checked exactly on $V_2$ ($[0,2]\to[0,0,2]$) and $V_1\otimes V_2$ ($[0,1,2,3]\to[0,0,1,2,3]$) by `scripts/r29_25_amax.py`. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N57.md`): Correct. A flat of $V'$ meets $x_{n+1}=1$ in at most the point $0^n$, so slices give both lattice splittings and the quotient is unchanged. $A$ is a sup over all $n$. |
