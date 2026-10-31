---
id: S1342
aliases: [S1342]
kind: proposition
title: linear T-count of t_(q,j) and maj_n - chi <= chi(T^(4(n - h(n)) + O(log n log q))), so polynomial lower bounds transfer
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0302, S1340, S1420]
related: [S0303, S1341, S1346]
proofs: [attacks/round38-prove/P12-note.md]
referees: [attacks/round38-prove/referee-Q21.md]
superseded_by:
tags: [targets, T-count, transfer, round29]
lean:
statement_sha: 455c3dcbd7774e3e
---

## Statement

There is an absolute constant $C$ such that for all $n\ge2$, $q\ge2$, $0\le j<q$: $\chi(t_{q,j})\le\chi\big(T^{\otimes(4(n-h(n))+C\lceil\log_2(n+1)\rceil\lceil\log_2q\rceil^2)}\big)$ and $\chi(\mathrm{maj}_n)\le\chi\big(T^{\otimes(4(n-h(n))+C\lceil\log_2(n+1)\rceil)}\big)$. Consequently $\chi(t_{q,j})=\Omega(n^\alpha)$ for a fixed $q$, or $\chi(\mathrm{maj}_n)=\Omega(n^\alpha)$, implies $\chi(T^{\otimes m})=\Omega(m^\alpha)$.

## Description

Sketch (route 37 section 1): run the carry-save weight circuit of [[S0302]] ($n-h(n)$ Toffolis, four magic states each, outputs the binary weight $w$ in $\lceil\log_2(n+1)\rceil$ qubits); for $t_{q,j}$ accumulate $r=\sum_tw_t(2^t\bmod q)$ mod $q$ into a $\lceil\log_2q\rceil$-qubit register by controlled constant additions mod $q$ ($O(\log^2q)$ Toffolis each), for $\mathrm{maj}_n$ compare $w$ with $\lceil n/2\rceil$ ($O(\log n)$ Toffolis); postselect the output register in the $Z$ basis and erase every other register with $\langle+|$ (the erasure gadget of S0302 works for any garbage $g(x)$, with no phase). The whole map is postselected Clifford on $|+\rangle^{\otimes n}\otimes|T\rangle^{\otimes t}$, so projection monotonicity gives the bound. Status `stated` because the modular adder and comparator gadget counts are not written out; the $O(n)$ claim is routine. For $q=2^a$ the second term is not needed (postselect the low $a$ bits of $w$).

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 1, items (c), (c'), (e).

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1342): verdict Sketch. The architecture (S0302 weight register, reversible post-processing of the weight, $Z$-postselection, $\langle+|$ erasure) is right and the counts are plausible ($O(\log q)$ Toffolis per controlled modular constant addition suffice), but the modular adder and comparator are not written out and $C$ is not exhibited. Not refereed; status stays `stated`. A superpolynomial transfer from $t_{3,j}$ to $T$ does not need this card (S1341 with S0307 gives it); a polynomial-exponent transfer does.
- 2026-10-10 round 29 route 41 (referee route 43): proved in sharper form by [[S1420]] for $q=3$ and majority: one-hot mod-$q$ counter of Fredkin gates, $\chi(t_{q,j})\le\chi(T^{\otimes4(q-1)n})$, $\chi(t_{3,j})\le\chi(T^{\otimes(4(n-h(n))+8\lceil\log_2(n+1)\rceil)})$, majority with $C=4$, plus a converse $\frac16\chi(T^{\otimes\lfloor n/3\rfloor})\le\max_j\chi(t_{3,j})$. This card's general-$q$ Statement is not what S1420 proves (the counter gives $4(q-1)n$, linear for fixed $q$, which covers the Consequently clause), so it stays `stated`; cite S1420 for the exponent equivalence.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q21.md`): Correct. $C=16$ rechecked: Lemma 2 costs $a+(a+1)+a$ ANDs, $4L(3a+1)\le16La^2$; majority is S1420's third inequality; F1 to F4 read in `01_transfer.tex`; Consequently holds with $n=\lfloor m/8\rfloor$. |
- 2026-10-31 Proved with $C=16$: AND-program transfer, controlled modular addition with $3a+1$ ANDs, majority from S1420; see attacks/round38-prove/P12-report.md.
