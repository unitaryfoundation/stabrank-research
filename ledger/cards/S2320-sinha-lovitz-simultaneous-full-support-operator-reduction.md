---
id: S2320
aliases: [S2320]
kind: theorem
title: Sinha-Lovitz simultaneous full-support reduction and operator-to-state extent bound
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S2321, S2322, S2323, S2324]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, "literature: Sinha-Lovitz, Improved bounds on stabilizer extent and Clifford rank, arXiv:2610.06819v1, Proposition B.1 and Theorem B.2", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N65.md]
superseded_by:
tags: [stabilizer-rank, stabilizer-extent, Clifford-rank, full-support, sinha-lovitz, round31]
statement_sha: 0f9af9eb176a1784
---

## Statement

1. **(Simultaneous Full-Support Reduction, Sinha–Lovitz Proposition B.1):** If $V \subseteq (\mathbb{C}^2)^{\otimes n}$ is spanned by $k \ge 1$ stabilizer states, then there exist a Clifford unitary $F \in \mathcal{C}_n$ and diagonal Clifford unitaries $D_1, \dots, D_r \in \mathcal{D}_n$ with $r \le 2k - 1$ such that
   $$F V \subseteq \mathrm{span}\{D_j |+^n\rangle : 1 \le j \le r\}.$$
2. **(Operator Bounds Imply State Bounds, Sinha–Lovitz Theorem B.2):** Suppose a nondecreasing function $B : \mathbb{N} \to \mathbb{R}_{\ge 0}$ satisfies $\Lambda_C(A)^2 \le B(m) 2^{-n} \|A\|_F^2$ for every $n$-qubit operator $A$ of Clifford rank $\chi_C(A) \le m$, where $\Lambda_C(A) = \min\{\sum_j |c_j| : A = \sum_j c_j C_j,\ C_j \in \mathcal{C}_n\}$. Then every vector $|v\rangle \in (\mathbb{C}^2)^{\otimes n}$ of stabilizer rank $\chi(|v\rangle) \le k$ satisfies
   $$\xi(|v\rangle) \le B(2k - 1) \||v\rangle\|^2.$$

## Description

Records the linear-overhead state-to-operator reduction from Appendix B of Sinha–Lovitz (`arXiv:2610.06819v1`). For any stabilizer state $|s_i\rangle$ and uniformly random full Clifford $F \in \mathcal{C}_n$, the computational support codimension $t_i(F) = \mathrm{codim}(\mathrm{supp}(F|s_i\rangle))$ satisfies $\mathbb{E}_F[2^{t_i(F)}] = \mathbb{E}_F[|G_{Fs_i} \cap \mathcal{Z}_n|] = 1 + \frac{2^n - 1}{2^n + 1} = \frac{2^{n+1}}{2^n + 1} < 2$. By linearity of expectation, $\mathbb{E}_F[\sum_{i=1}^k 2^{t_i(F)}] < 2k$, so some $F \in \mathcal{C}_n$ satisfies $\sum_{i=1}^k 2^{t_i(F)} \le 2k - 1$. Expanding each $F|s_i\rangle$ into $2^{t_i(F)}$ full-support states $D|+^n\rangle$ via the characters of its support equations proves (1). For (2), lifting $F|v\rangle$ to the diagonal operator $A_v = \sqrt{2^n}\mathrm{diag}((F|v\rangle)_x)_{x \in \mathbb{F}_2^n} \in \mathrm{span}\{D_1, \dots, D_r\}$ gives $\chi_C(A_v) \le r \le 2k - 1$, $2^{-n}\|A_v\|_F^2 = \||v\rangle\|^2$, and $\Lambda_S(|v\rangle) \le \Lambda_C(A_v)$.

In [[S2322]], we prove a stronger structural refinement of (1): it suffices to take $F = H^{\otimes n} D_B$ where $D_B$ is a canonical diagonal Clifford ($S$ and $CZ$ gates only), which achieves the even smaller expectation $\mathbb{E}_B[2^{t_i(H^{\otimes n}D_B)}] = 2 - 2^{t_{i,0} - n} < 2$.

## Evidence

- arXiv:2610.06819 Appendix A–B (Lemma A.1, Lemma A.2, Proposition B.1, Theorem B.2, pages 28–30).
- `attacks/round31-argon/02-diagonal-clifford-full-support.md` Section 1.

## History

- 2026-10-22 created in round 31 by agent 02.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N65.md`): Correct. Clause 1 is Prop. B.1, clause 2 is Thm B.2; both checked against the PDF and re-derived. Route Theorem 1.3 proves both again. |
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
