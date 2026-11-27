---
id: S2485
aliases: [S2485]
kind: theorem
title: Punctured-cell density and Kraft thresholds for S2108 at mu = 6 and real mu = 8
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2100, S2162, S2260, S2262, S2481, S3801, S4192, S4241]
assumes: []
concludes: []
related: [S1908, S2108, S2220, S2483, S2488, S4243]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round35-repair/referee-R03.md]
superseded_by:
tags: [cells, punctured-flat, S2108, mu6, mu-8, dual-residue, kraft-inequality, round31]
statement_sha: 4d5fb88fc1bbcca1
---

## Statement

Let $B = \{s_l = \tau_l \mathbf{1}_{A_l}\}_{l=1}^M$ be a stabilizer basis of $V$, and let $T \subseteq [M]$ be a realised non-flat cell with affine hull $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T) \subseteq A_T$ and active punctures $\{B_l \cap F_* \ne \emptyset\}_{l \notin T}$ of codimension $c^*_l = \mathrm{codim}_{F_*}(B_l \cap F_*) \ge 2$.
1. **(Unconditional $\frac{1}{4}$-Kraft / $\frac{3}{4}$-Density Bound for $|T| \le 5$ at $\mu = 6$ with Arbitrary $\mu_4$ Phases):** Suppose $|T| \le 5$ with arbitrary $\mu_4$ phases $\tau_j(x) = \kappa_j i^{\lambda_j(x)}(-1)^{q_j(x)}$. If there exists an affine subflat $F \subseteq A_T$ such that $\Omega'_T := F \cap \Omega_T$ has $\mathrm{rank}_K(N_T|_{\Omega'_T}) = \rho_T$ and inside $F'_* := \mathrm{aff}_{\mathbb{F}_2}(\Omega'_T)$ either the mod-2 affine imaginary-phase map $L = (\lambda_j - \lambda_{j_0})_{j \in T} : F'_* \to \mathbb{F}_2^{|T|-1}$ satisfies $L(\Omega'_T) = L(F'_*)$ or $|L(\Omega'_T)| \ge 7$, or
   $$\frac{|\Omega'_T|}{|F'_*|} > \frac{3}{4} \qquad \Bigg(\text{in particular, whenever } \sum_{l \notin T : B_l \cap F'_* \ne \emptyset} 2^{-\mathrm{codim}_{F'_*}(B_l \cap F'_*)} < \frac{1}{4}\Bigg),$$
   then with zero hypothesis on the quadratic forms $q_j$ or their isotropic subspaces:
   $$\epsilon_T(V) \le \epsilon_T \le 6 = 2\lceil\log_2 6\rceil.$$
2. **(Pattern-Size and $\frac{3}{4}$-Kraft Bound for $|T| \le 7$ at $\mu = 8$ with Real Phases / $V_8^{\mathrm{icell}}$):** Suppose $|T| \le 7$ with real phase ratios $\tau_j/\tau_{j_0} = (-1)^{q_j \oplus q_{j_0}}$ on $\Omega_T$, and let $\Phi = (q_j \oplus q_{j_0})_{j \in T \setminus \{j_0\}} : A_T \to \mathbb{F}_2^{|T|-1}$ ($0 \in \Phi(\Omega_T)$).
   - **(a) Universal Pattern-Count Bound:** Every rank-$7$ subset $Q \subseteq P_z \subseteq \mathbb{F}_2^6$ at depth $e = 8$ has $|Q| \in \{7, 8\}$ and $|\mathrm{aff}_{\mathbb{F}_2}(Q)| = 32$. Hence whenever $|\Phi(\Omega_T)| \ge 9$ or $|\mathrm{aff}_{\mathbb{F}_2}(\Phi(\Omega_T))| \ne 32$, we have unconditionally $\epsilon_T(V) \le \epsilon_T \le 6 = 2\lceil\log_2 8\rceil$.
   - **(b) Affine-Character / Isotropic-Coset $\frac{3}{4}$-Kraft Bound:** If $\Phi|_{F_*}$ is $\mathbb{F}_2$-affine on $F_* = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T)$ (in particular, on every cell of $V_8^{\mathrm{icell}}(W)$ in `S2262`), then whenever
     $$\frac{|\Omega_T|}{|F_*|} > \frac{1}{4} \qquad \Bigg(\text{in particular, whenever } \sum_{l \notin T : B_l \cap F_* \ne \emptyset} 2^{-c^*_l} < \frac{3}{4}\Bigg),$$
     we have $\epsilon_T(V) \le \epsilon_T \le 6 = 2\lceil\log_2 8\rceil$. Because $c^*_l \ge 2$ for all $l \notin T$, this holds for every affine-character cell $F_*$ at $|T| = 7$ with at most $2$ active punctures, with at most $3$ active punctures not consisting of $3$ pairwise-disjoint codimension-$2$ subflats, or with at most $3$ active punctures of any codimensions when $\Phi|_{F_*}$ is injective.

## Description

Combines `S2484` with exhaustive dual residue classifications at the two frontier cases of `S2108`:
- At $|T| = 5$ ($\mu = 6$, arbitrary $\mu_4$ phases), all $16,440$ maximal rank-$5$ sets $P_z \subseteq \mathbb{Z}_4^4$ at $e = 7$ have $|\mathrm{aff}_{\mathbb{F}_2}(P_z \bmod 2)| = 8$ and $|P_z \bmod 2| \in \{4, 5, 6\}$, so at least $2/8 = 1/4$ of the mod-$2$ affine phase fibres in $F'_*$ must be completely covered by punctures for $\epsilon_T \ge 7$ to occur. This yields $\epsilon_T \le 6$ whenever the puncture Kraft sum is $< 1/4$, without needing any isotropic subspace!
- At $|T| = 7$ ($\mu = 8$, real phases), all rank-$7$ subsets $Q \subseteq P_z \subseteq \mathbb{F}_2^6$ at $e = 8$ have $|Q| \in \{7, 8\}$ and $|\mathrm{aff}_{\mathbb{F}_2}(Q)| = 32$, so on any affine-character cell $F_*$ (such as every cell of $V_8^{\mathrm{icell}}$), at least $24/32 = 3/4$ of $F_*$ must be covered by punctures for $\epsilon_T = 8$ to occur, yielding $\epsilon_T \le 6$ whenever the puncture Kraft sum is $< 3/4$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 4.2 (Theorem 4.2).
- Verified by exhaustive enumeration in `scripts/r31_10_kraft_slicing_verify.py`.

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Minor. Holds given computed data of `S2161`, `S2162`. Route's $|W|=8$ step is unsound and its 3-flat check is not in the script; repaired by hull-size cases and minimum-weight words of $RM(2,m)$. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: needs only $c^*_l\ge2$ and the set identity; rank is its own hypothesis (R03).
- 2026-10-30 Needs restriction to the subset $\Omega'_T$, which S4192(1) states; S2165 stated flats only. attacks/round36-referee/Y3-report.md.
- 2026-10-31 (1) uses the $M=5$ dual reduction, kept; (2) rests on S2162 alone, S2221 is never invoked in the proof; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
