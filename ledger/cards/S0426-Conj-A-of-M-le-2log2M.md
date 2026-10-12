---
id: S0426
aliases: [S0426]
kind: conjecture
title: Conj - sharp logarithmic law A(M) <= 2 log2 M for every M >= 2
status: refuted
priority: high
date: 2026-10-05
round: attacks/round26-towers
uses: [S0100, S0106]
related: [S0132, S0131, S0384, S0381, S0382, S0421, S0424, S0425, S0125]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, lattice, open, log-law]
statement_sha: ad57238e88ff4e54
---

## Statement

For every $M\ge2$ and every stabilizer-spanned $V$ with $\dim V=M$: $a_{\max}(V)\le2\log_2M$. Equivalently $A(M)\le2\log_2M$ ([[S0106]]), with equality at every power of $2$.

## Description

The sharp form of [[S0132]] and the right replacement for the refuted second clause of [[S0187]] ([[S0421]]). By [[S0381]]/[[S0384]] it is equivalent to the exchange-stable tower law and implies the log exchange law [[S0157]] (hence $\Omega((n/\log n)^5)$ via [[S0382]]), so it is at least as hard as those. Evidence: exact at $M=2,3$ ($A=2$, [[S0183]], [[S0421]]); equality at $M=2^m$ by the sieve tower [[S0125]]; true for every single-flat span with $M\le4$ and real single-flat spans with $M=5$ ([[S0425]]); true for all full-image character families up to rounding ([[S0424]]: $2\lceil\log_2M\rceil$); randomized exact searches over spans with $n\le7$, $M\le8$ (route 04 of round 26, section 4) never exceeded it. The only known mechanism with linear depth (halving chains, [[S0055]]) is killed by its own extra rays (round 25 route 02 Prop 4.5). Danger zone: thin realised phase patterns, which pass the matrix ceiling already at $M=6$ (route file Computation 3.1) but collapse in the only realisations found.

## Evidence

`attacks/round26-towers/04-exchange-depth-growth.md` sections 1 to 4.

Counterexample (2026-10-10): the two-strand sign chain with $L=3$ ([[S0662]]) on $8$ qubits, $M=14$, $18$ rays, Smith exponents $[0^{13},8]$, $a_{\max}=8>2\log_214=7.61$; proof `attacks/round29-depth/03-catch-up.md` Theorem 3.2, exact checks `scripts/r29_03_halving.py`, independent re-derivation and enumeration `attacks/round29-depth/12-referee-03.md` (`scripts/r29_12_verify.py`: $a_{\max}=6,8,10,12$ at $M=10,14,18,22$), third enumerator `scripts/r29_02_rays.py` (route 02).

## History

- 2026-10-05 created in round 26 by agent 04 (route 04).
- 2026-10-06 claimed by round 28 route 01 (attacks/round28-amax/00-brief.md)
- 2026-10-10 **refuted** in round 29 (route 03, refereed by route 12 with an independent enumeration; route 02 independently): two-strand sign chains ([[S0662]], [[S0663]]) have $a_{\max}=2(L+1)$ at $M=4L+2$, so $A(14)\ge8>2\log_214$ (exact, [[S0668]]) and $A(M)\ge M/2-1$ ([[S0664]]); first failure at $M=14$, also at $15$ and every $M\ge18$ (not contradicted at $16,17$). Route 02's half-flip chains give $A(22)\ge10$ (`attacks/round29-depth/02-sign-chains.md`). Counterexample recorded in Evidence.
- 2026-10-07 round 28 closed without a refutation: no exact value above $2\log_2M$ found at $M=5,6$ on $\le5$ qubits (S0546 beam search, S0545 thin patterns, S0542 sieve square plus one state; sign chains S0560/S0561 give $A(6)\ge4$, $A(12)\ge6$). Mechanisms closed: products/sums (S0543, S0104), adjunction outside the atom algebra (S0541). Open route recorded in `attacks/round28-amax/01-adversary.md` Hand-back and REPORT.md. Back to `stated`.
