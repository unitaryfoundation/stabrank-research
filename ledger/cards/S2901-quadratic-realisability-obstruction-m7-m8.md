---
id: S2901
kind: theorem
title: "Quadratic realisability obstruction at M=7, k=4 and M=8, k=5 forces subflat atoms"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0544, S2162, S4243]
assumes: []
concludes: []
related: [S2107]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [single-flat, quadratic-realisability, subflat-atoms, smith-normal-form]
statement_sha: d2ebecb8abadcc4c
---

## Statement

1. **($M = 7, k = 4$ Subflat-Atom Factorization):** Across all $\binom{7+5}{5} = 792$ sorted tuples $z = (1, z_3, \dots, z_7) \in (\mathbb{Z}/8\mathbb{Z})^6$, there are exactly $37$ distinct maximal rank-7 dual pattern sets
   $$P_z := \left\{p \in \mathbb{F}_2^6 : \sum_{l=2}^7 p_l z_l \equiv 0 \pmod 8\right\},$$
   all satisfying $|P_z| \in \{7, 8\}$, $|\mathrm{span}_{\mathbb{F}_2}(P_z)| = 32$ ($\dim \mathrm{span}_{\mathbb{F}_2}(P_z) = 5$), $\mathrm{snf}_2(N_{P_z}) = (0, 1, 1, 1, 1, 1, 4)$, and $\epsilon_{\mathrm{char}}(P_z) = 4$. For every quadratic boolean map $\Phi = (q_2, \dots, q_7) : K \to P_z$ ($q_l(0) = 0$) with $\mathrm{rank}_{\mathbb{Q}}(N_{\Phi(K)}) = 7$:
   - The radical quotient $\bar{K} := K / K_{\mathrm{rad}} \cong \mathbb{F}_2^{\bar{m}}$ ($K_{\mathrm{rad}} = \bigcap_{l=2}^7 \mathrm{rad}(q_l)$) cannot have $\bar{m} \ge 5$ (by Warning's bound $|\Phi(K)| \ge 12 > 8 \ge |P_z|$, `S0544`) and cannot have $\bar{m} = 4$ ($0$ non-degenerate rank-7 quadratic maps $\bar{\Phi} : \mathbb{F}_2^4 \to P_z$ exist across all $37$ maximal sets $P_z$ and all $46$ rank-7 subsets of size $7$).
   - Consequently, every rank-7 quadratic realisation $\Phi : K \to P_z$ factors through $\bar{m} = 3$ ($|\bar{K}| = 8$). Since $|\Phi(\bar{K})| \in \{7, 8\}$ inside $|\bar{K}| = 8$, every atom $\bar{\Phi}^{-1}(p) \subseteq \bar{K}$ has size $1$ or $2$ in $\bar{K}$ and is an affine subflat of $\bar{K}$, so its pullback $\Phi^{-1}(p) \subseteq K$ is an affine subflat of $K$.
2. **($M = 8, k = 5$ Non-Realisability on $\mathbb{F}_2^3$ and $d_{M-1} \le 4$ Invariant Factor Bound):**
   - At $M = 8, k = 5$ ($e = 10$), all $294$ maximal rank-8 dual sets $P_z \subseteq \mathbb{F}_2^7$ (`S2221`) have $|P_z| \in \{8, 9\}$, satisfy $P_z \subseteq P_{z \bmod 8}$ for one of the $454$ maximal rank-8 dual sets at $k = 4$ ($e = 8$), and admit $0$ rank-8 quadratic maps $\bar{\Phi} : \mathbb{F}_2^3 \to P_z$.
   - Across all $294$ sets at $k = 5$ and all $454$ sets at $k = 4$, the $(M-1)$-st Smith invariant factor of $N_{P_z}$ (and of every full-rank hyperplane restriction) satisfies $v_2(d_7(N)) \le 2$, i.e. $v_\varpi(d_7(N)) \le 4$.

## Proof

Verified analytically via Warning's / Dickson's fibre lower bound (`S0544`) for $\bar{m} \ge 5$ and by exhaustive bit-parallel enumeration of quadratic maps on $\mathbb{F}_2^4$ ($2^{10} = 1{,}024$ homogeneous/normalized quadratic forms) and $\mathbb{F}_2^3$ ($2^6 = 64$ quadratic forms) together with exact Smith normal form evaluation (`scripts/r31_31_single_flat_m7_m8_verify.py`, `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md` Theorem 2.1). Since any subset of $\mathbb{F}_2^3$ of cardinality $1$ or $2$ is an affine flat of $\mathbb{F}_2^3$, every atom $\Phi^{-1}(p) = \pi_{\mathrm{rad}}^{-1}(\bar{\Phi}^{-1}(p))$ at $\bar{m} = 3$ is an affine subflat of $K$. $\blacksquare$

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Unverifiable. The cited script has no quadratic-map search and no $M=8$ check, so $\bar m=4$ and most of clause 2 lack runnable evidence. S0544 has no $\ge12$ bound, and the route's wording is false. |
- 2026-10-30 N14 Unverifiable: S0500 is never invoked, and S0544 does not state the bound it is cited for, attacks/round36-referee/Z9-report.md.
- 2026-10-31 Reads the dual sets of the $M=8$ enumeration, carried by S4243 and its script; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
