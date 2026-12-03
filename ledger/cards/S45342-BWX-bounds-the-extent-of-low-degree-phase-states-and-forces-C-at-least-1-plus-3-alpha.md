---
id: S45342
aliases: [S45342]
kind: theorem
title: reduction - BWX (S45100) with constants (A,C) implies xi(u_p) <= A 2^((C-1) j_r(n)) for degree-r phase states; a cubic family with xi >= 2^(alpha n - o(n)) forces C >= 1 + 3 alpha
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45100-cubic-phase-depth
uses: [S2301, S45340]
related: [S45100, S45341, S45103, S43110, S42214]
proofs: [attacks/auto-S45100-cubic-phase-depth/README.md#02-consequence]
referees: [attacks/auto-S45100-cubic-phase-depth/referees.md#04-referee-s45342]
superseded_by:
tags: [reduction, extent, phase-state, lattice]
lean:
statement_sha: 867a57698717c9a8
---

## Statement

Suppose [[S45100]] (BWX) holds with constants $(A,C)$: $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$, with $\xi$ the stabilizer extent of [[S2301]]. Let $j_r(n)$ be as in [[S45340]]. Then for every $n$, every $r\ge1$ and every $p:\mathbb F_2^n\to\mathbb F_2$ of degree at most $r$,
$$\xi(u_p)\le A\,2^{(C-1)j_r(n)} .$$
Consequently, if for some $\alpha$ there are cubic $p_n$ on $n$ qubits, for infinitely many $n$, with $\log_2\xi(u_{p_n})\ge\alpha n-o(n)$, then $C\ge1+3\alpha$.

## Description

**Proof** (`02-consequence.md`). NORM-BASED.
- [[S45340]] gives $b=\varphi^ju_p\in L_n$ with $j=j_r(n)$ and $\|b\|^2=2^j$.
- $\xi$ is homogeneous of degree 2, so $\xi(b)=2^j\xi(u_p)$, and BWX gives $2^j\xi(u_p)\le A2^{jC}$.
- For cubics $j_3(n)=\lfloor n/3\rfloor$; take logs, divide by $n$ and let $n\to\infty$.

**Question CUBX.** BWX with $C<4$ gives $\xi(u_p)\le A2^{\beta n}$ with $\beta=(C-1)/3<1$ for all cubic phase states, a positive answer to [[S45341]]. If some cubic family has $\xi\ge2^{n-o(n)}$, BWX can hold only with $C\ge4$. Then EXT_3 ([[S43110]]) through [[S45103]] survives only at $C=4$, and the route to [[S43105]] only for $C\in[4,4.2635]$.

**Known values.** $|{\rm CCZ}\rangle^{\otimes m}$ gives $\alpha\approx0.277$ and $C\ge1.83$, the bound already in [[S45100]]'s Description. [[S42214]] through [[S45103]] gives the stronger $C\ge2.263$. A cubic family beats that only if $\alpha>0.421$; none is known to be proved.

**What this tests.** It turns BWX into a statement about explicit states with no lattice computation: any lower bound on the extent of cubic phase states is a lower bound on $C$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45100, PR 164, run 52).
- 2026-12-03 refereed: Correct (`04-referee-S45342.md`, fresh-context referee). The corollary holds for either sign of $C-1$. The referee could not open S45100 and checked BWX in the form restated here. The prover confirmed that S45100's `## Statement` is the same, constants $A,C\ge1$ included. The referee noted that the CUBX remark needs $C\ge1$, which S45100 gives.
- 2026-12-03 note: BWX is a hypothesis inside the Statement. The card has no `assumes` field because the build requires `assumes` and `concludes` together, and this card concludes no ledger card. S45100 is listed under `related`.
