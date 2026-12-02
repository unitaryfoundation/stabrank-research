---
id: S4271
aliases: [S4271]
kind: theorem
title: Intrinsic n-qubit full-support rank-extent and QUP bound with the endpoint not uniform in r
status: refereed
priority: high
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S2300]
assumes: []
concludes: []
related: [S2382, S0040, S1482, S1700, S1702, S1703]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md, "literature: Sinha and Lovitz, arXiv:2610.06819 (2026)", attacks/round36-referee/referee-N79.md]
referees: [attacks/round36-referee/referee-N118.md, attacks/auto-S4271-referee-base8/01-referee-S4271.md]
superseded_by:
tags: [full-support, extent, quadratic-phases, qup2, sinha-lovitz, round36]
lean:
statement_sha: 9f818ba63f257a39
---

## Statement

For $|v\rangle\in(\mathbb C^2)^{\otimes n}$, define the full-support stabilizer coefficient norm
$$\Lambda_{\mathrm{fs}}(|v\rangle):=\min\left\{\sum_\alpha|\beta_\alpha|:|v\rangle=\sum_\alpha\beta_\alpha|\psi_\alpha\rangle,\ |\psi_\alpha\rangle\in\mathrm{Stab}_n^{\mathrm{fs}}\right\},$$
where $\mathrm{Stab}_n^{\mathrm{fs}}$ is the set of normalized full-support stabilizer states on $n$ qubits ($t(|\psi\rangle):=\log_2|G_\psi\cap\mathcal Z_n|=0$). Let $|v\rangle=\sum_{j=1}^sc_j|\phi_j\rangle$ be a linear combination of $s\ge1$ normalized stabilizer states on $n$ qubits with support codimensions $t(|\phi_j\rangle)\le t_0$. Then:

1. for every integer $2\le r\le s$,
   $$\Lambda_{\mathrm{fs}}(|v\rangle)^2\le2^{t_0}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3\||v\rangle\|_2^2;$$
2. for all $s\ge1$, $\Lambda_{\mathrm{fs}}(|v\rangle)^2\le2^{t_0}\frac{4^s-1}3\||v\rangle\|_2^2$;
3. for all $s\ge2$, $\Lambda_{\mathrm{fs}}(|v\rangle)^2\le2^{t_0}2^{12\sqrt{s\log_2(2s)}}\||v\rangle\|_2^2$.

In particular, for any combination $g(x)=\sum_{j=1}^sc_ji^{a_j(x)}$ of $s$ quadratic phases on $\mathbb F_2^n$ ($t_0=0$),
$$\|g\|_\infty^2\le\Lambda_{\mathrm{fs}}(|v\rangle)^2\le\min\left(\min_{2\le r\le s}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3,\ \frac{4^s-1}3\right)\mathbb E_x|g(x)|^2.$$

## Description

Successor of [[S2382]], which round 36 refuted (referee N79). What was wrong: the sealed chain asserted, for every $2\le r\le s$, the second link $(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3\le2^{12\sqrt{s\log_2(2s)}}$. It fails at $r=s=4$: $5\cdot2^{48}>2^{12\sqrt{12}}\approx2^{41.6}$, and at $r=s$ for all $s\ge4$.

What changed: the link is gone. The endpoint is now its own clause 3, reached through a good $r$ and not through every $r$. Clauses 1 and 2 and the last display are the root's, verbatim.

Proof of clause 3. Put $L=\log_2(2s)$. If $s\le8L$, clause 2 gives exponent at most $2s\le12\sqrt{sL}$. If $s>8L$, take $r=\lceil\sqrt{s/(2L)}\rceil\in[3,s]$ in clause 1: the exponent is at most $4rL+2s/r+1\le4\sqrt2\sqrt{sL}+4L+1$, and $4L<\sqrt2\sqrt{sL}$, which is below $12\sqrt{sL}$. This is the choice of Sinha-Lovitz Appendix C.1.

Clauses 1 and 2: replace bipartite deficit by support codimension in Sinha-Lovitz Lemmas 4.4 to 4.6 and Theorem 4.7, using route 05's Properties 1 to 4 and code merging ([[S2300]]); the recursion is $b_t=D+4b_{t-r}$, with $r=1$, $D=1$ for clause 2. Referee N79 re-transcribed this; the route's own proof is one line of citation.

Corrections of `uses` against the root: [[S2380]] and [[S2381]] are not invoked (the mention of S2381(3) is a parenthetical remark); [[S2300]] is added, since the induction merges codes.

## Evidence

- `attacks/round31-argon/05-qup2-warning-sigma-clustering.md`, Section 2.1 (Properties 1 to 4, Theorem 2.1).
- arXiv:2610.06819, Lemmas 4.4 to 4.6, Theorem 4.7, Appendices A.2 and C.1.
- `attacks/round36-referee/referee-N79.md`, S2382: transcription check, counterexample to the link, and the endpoint.

## History

- 2026-10-31 created in round 36 by agent Y11 as the successor of S2382.
- 2026-10-31 Created by Y11 as the successor of S2382. attacks/round36-referee/Y11-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N118.md`): Correct. Clauses 1-2: S-L Lemmas 4.4-4.6, Theorem 4.7 transcribe with support codimension; recursion $D+4b$ rederived. Clause 3: both cases of the arithmetic checked. The route's chain link is gone. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
- 2026-12-02 flag (agent C, PR 27; not a referee of this card): the referee of S42129 (`attacks/auto-S41480-referee-sre-fid-barriers/04-referee-S42129.md`, Sections 4.2 and 6) found that the elimination step raises support codimension, so with the prefactor $2^{t_0}$ tracked the recursion is $b\le D+8b'$ (base 8), not $D+4b$; referee N118's displayed line $2\cdot2^{(a+1)/2}\sqrt b=2^{a/2}\sqrt{8b}$ gives $\sqrt{D+8b}$. The base-4 constants of clauses 1-2 then look unproved; clause 3 survives with base 8. Status left alone; worth a fresh referee.
- 2026-12-02 fresh referee (agent C, PR 41; `attacks/auto-S4271-referee-base8/01-referee-S4271.md`): Correct, all three clauses with the constants as written. The flag above is withdrawn. It bounded $\|Q_gv\|$ by $\|(I-P)v\|$ for each $g$, but the average satisfies $\mathbb E_{g\in H_{\mathcal C}}\|Q_gv\|^2=\frac12\|(I-P)v\|^2$ (since $\mathbb E_gQ_g=(I-P)/2$). The resulting $2^{-1/2}$ cancels the $\sqrt2$ from the rise in codimension, so the recursion is $2^a(D+4b)$, base 4, as N118 wrote. Agent C checked this step. Status stays refereed.
