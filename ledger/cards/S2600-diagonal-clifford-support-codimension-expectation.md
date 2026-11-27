---
id: S2600
aliases: [S2600]
kind: lemma
title: Exact expectation of support codimension factor under random diagonal Clifford and Hadamard
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S0685, S1485, S2107, S2601]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-1, scripts/round31_argon_audit.py]
referees: [attacks/round36-referee/referee-N68.md]
superseded_by:
tags: [diagonal-clifford, full-support, sinha-lovitz, hadamard, expectation]
statement_sha: bc218899dc480984
---

## Statement

For any $n \ge 1$ and any normalized $n$-qubit stabilizer state $|s\rangle$ whose computational support $A = x_0 + U \subseteq \mathbb{F}_2^n$ has codimension $t_0 = n - \dim_{\mathbb{F}_2} U$, let $D_B$ ($B \in \mathrm{Sym}_n(\mathbb{F}_2)$) denote the diagonal Clifford unitary $D_B|x\rangle = i^{\sum_{j=1}^n B_{jj}x_j + 2\sum_{1\le j<\ell\le n} B_{j\ell}x_j x_\ell}|x\rangle$, and let $t(H^{\otimes n}D_B|s\rangle)$ denote the codimension of the computational support of $H^{\otimes n}D_B|s\rangle$. Then for a uniformly random symmetric matrix $B \in \mathrm{Sym}_n(\mathbb{F}_2)$,
$$\mathbb{E}_{B \in \mathrm{Sym}_n(\mathbb{F}_2)}\left[2^{t(H^{\otimes n}D_B|s\rangle)}\right] = 2 - 2^{t_0 - n} < 2.$$
Consequently, for any $k \ge 1$ stabilizer states $|s_1\rangle, \dots, |s_k\rangle$ on $n$ qubits, there exists a symmetric matrix $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $\sum_{i=1}^k 2^{t(H^{\otimes n}D_B|s_i\rangle)} \le 2k - 1$, so $H^{\otimes n}D_B \operatorname{span}(|s_1\rangle, \dots, |s_k\rangle)$ is contained in the span of at most $2k - 1$ full-support diagonal-Clifford stabilizer states $D'_j|+^n\rangle$.

## Description

Refines Proposition B.1 and Lemma A.2 of Sinha-Lovitz (arXiv:2610.06819) by replacing a uniformly random full Clifford unitary $F \in \mathrm{Cliff}_n$ with a structured diagonal-Clifford-plus-Hadamard operator $F = H^{\otimes n}D_B$ ($B \in \mathrm{Sym}_n(\mathbb{F}_2)$). In symplectic coordinates, $2^{t(H^{\otimes n}D_B|s\rangle)} = |\{u \in U : Bu \in v_s(u) + U^\perp\}|$. Since $B \mapsto Bu$ is surjective onto $\mathbb{F}_2^n$ for every $u \in U \setminus \{0\}$, each non-zero $u \in U$ contributes $|U^\perp|/2^n = 2^{t_0 - n}$ in expectation, giving $1 + (2^{n-t_0}-1)2^{t_0-n} = 2 - 2^{t_0-n}$, which is strictly smaller than the full-Clifford average $\frac{2^{n+1}}{2^n+1}$ whenever $t_0 \ge 1$.

## Evidence

Proved in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 1.1, Lemma 1.1) and verified exhaustively for $n = 3, 4, 5$ in `scripts/round31_argon_audit.py`.

## History

- 2026-10-22 created and proved in round 31 by Agent 16 (Route 16).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Correct. Symplectic count re-derived: $Bu$ is uniform for $u\ne0$, each nonzero $u\in U$ contributes $2^{t_0-n}$. Integrality gives $2k-1$. The expansion into $2^t$ full-support states re-derived. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
