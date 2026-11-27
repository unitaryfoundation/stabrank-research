---
id: S4220
aliases: [S4220]
kind: theorem
title: a_max(V) <= 2 for dim V <= 3 and e_min(t) <= 2 for chi(t) <= 3, with the corrected list of pair exchanges (halves, real phases, twisted half or quarter)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0100, S0184, S4181]
assumes: []
concludes: []
related: [S0183, S0205, S0122, S0055, S0057, S0056, S0421, S0584]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md, attacks/round36-referee/referee-N59.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-3, lattice]
lean:
statement_sha: e0ee579ba5e9be90
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be spanned by at most $3$ independent stabilizer states. Then every integral $t\in V$ satisfies $e^{\min}(V,t)\le2$, i.e. the exponent $a_{\max}(V)$ of $L_V/L_S(V)$ ([[S0100]]) is at most $2$. Consequently $e^{\min}(t)\le2$ for every integral $t$ with $\chi(t)\le3$. The presented depth of an integral vector in a $3$-dimensional stabilizer basis can be $4$. Whenever it exceeds $2$ it is reduced to $\le2$ by one pair exchange inside $V$, of one of three kinds: (i) a $Z$-type Pauli pair $\{s,(-1)^\ell s\}$ replaced by the two halves $s|_{\ell=0},s|_{\ell=1}$; (ii) a pair $\{\tau s,\bar\tau s\}$, $\tau=i^\lambda(-1)^q$, replaced by the real phases $(-1)^qs,(-1)^{q+\lambda}s$; (iii) a pair on one flat $A$, of overlap $\frac12$ or $2^{-1/2}$, with one member replaced by another stabilizer ray of the pair's span, supported on a hyperplane of $A$ (a twisted half) or on a subflat of codimension $2$ in $A$ (a quarter). In particular, if the three states of the basis have one common support $F$, the reduced basis consists of stabilizer rays on subflats of $F$ of codimension $\le2$.

## Description

Corrected form of [[S0183]], rank-3 ground truth for the exchange question [[S0057]]. The bounds are unchanged. Only the last sentence of S0183 was false: it listed a twisted half as the only outcome of an overlap-$\frac12$ exchange. `attacks/round36-referee/referee-N59.md` gives a $4$-qubit span $V$ with presented depth $4$ and exactly five rays, containing no Pauli pair, no pair $\{\tau s,\bar\tau s\}$ and no half of any kind: there the exchange replaces $(-1)^{x_1x_2}$ by the quarter $\mathbf 1_{\{x_1=x_2=1\}}$. Also $\{s,i^\ell s\}$ has overlap $2^{-1/2}$, not $\frac12$. What changed: kind (iii) now names both outcomes and both overlaps, "whenever it exceeds $2$" replaces "always", and the last clause states what [[S3881]] and [[S3886]] read off the list.

Proof. By the configuration lemma [[S0184]] a deep web of size $3$ is same-flat, nested, a split, or a triangle of cosets. Splits and triangles have presented depth $\le2$ directly. The nested case (b') reduces to a pair after replacing $s_2$ by $\varpi^{-a}(s_2-\tau_0s_1)$, a Clifford piece on a subflat. The same-flat case (c) is a lattice computation in $R^2/L'$, $L'$ spanned by the difference vectors $(\tau(x)-1,\tau'(x)-1)$, showing presented depth $\ge3$ only for the triples (T1), (T2) below, both of which contain shallower bases. Every pair is handled by [[S4181]] (depth $\le2$ in the pair). Minimality is not used. Last clause: with one common support the case is (c), so only (T1), real phases on $F$, and (T2), halves plus an unchanged piece, occur.

Precise list. Presented depth $\ge3$ occurs only in (b') with the ratio $\tau=\bar\tau_1\tau_2$ constant off $A_3$ (presented $\le4$) and in (c) for (T1) $\{1,\tau,\bar\tau\}$, $\tau$ with $\ge3$ values, and (T2) $\{1,(-1)^\ell,i^\ell(-1)^{q'}\}$ (presented $\le3$); [[S0185]] uses this finer list. Exchanges: (i) is (T2), and real (b') of codimension $1$ with $q'\equiv1$ on $A_3$. (ii) is (T1). (iii) is $\mathbb Z_4$ (b'), $\{s,\tau_0i^\ell(-1)^{\ell q'}s\}\to\{s,i^{q'}s|_{\ell=1}\}$, a twisted half, of overlap $\frac12$ if $q'$ is non-constant on $A_3$ and $2^{-1/2}$ if constant; and real (b') of codimension $2$, or of codimension $1$ with $q'$ non-constant on $A_3$, $\{s,(-1)^{\ell_1\ell_2}s\}\to\{s,s|_{\ell_1=\ell_2=1}\}$, a quarter, of overlap $\frac12$.

Example with presented depth $4$ and $\chi=3$: $\mathbf 1_{\{\ell=0\}}+\mathbf 1_{\{\ell=1,\,y_1y_2+y_3y_4=1\}}=\frac34\mathbf 1_A+\frac14(-1)^\ell\mathbf 1_A-\frac12(-1)^{q''}\mathbf 1_{\{\ell=1\}}$ on $\mathbb F_2^5$.

## Evidence

- `attacks/round25-exchange/05-small-rank-ground-truth.md` Theorem 2.1, Example 2.2, Theorem 6.1. Its Theorem 6.1 still repeats the false list ("(b')-real are (i)"); read it with this card.
- `attacks/round36-referee/referee-N59.md`: section 2, and the S0183 note with the counterexample.
- `attacks/round29-depth/24-referee-r25-05.md`, section S0183: the same list. Random check `scripts/r29_24_rank3.py` (log `attacks/round29-depth/logs/r29_24_rank3.log`), Example 2.2 exactly in `scripts/r29_24_rank2.py`.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0183 (`attacks/round36-referee/Y6-report.md`).
- 2026-10-31 Created as the corrected form of S0183: same bounds, and the exchange list now names the quarter and both overlaps; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Every case re-derived: splits, triangles, (b'), (c) with (T1), (T2); all exchanges and overlaps recomputed; both halves in (i) checked by private points. The route's false Thm 6.1 list is not what the card says. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
