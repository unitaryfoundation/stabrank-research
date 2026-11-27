---
id: S2125
aliases: [S2125]
kind: theorem
title: "Saturated Local Kernel Theorem for deep pieces"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S2100, S2120, S4252]
assumes: []
concludes: []
related: [S2126, S2130, S4212]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md, attacks/round36-referee/referee-N64.md]
superseded_by:
tags: [local-kernel, glue-group, smith-normal-form, carry-recursion, valuation-filtration]
statement_sha: 106ccc6764346f07
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap R^{2^n}$ have presented depth $e = \max_{l \in [M]} (-v_\varpi(b_l)) \ge 0$, and let $e_{\mathrm{loc}} = \max_{T \in \mathcal{T}} \epsilon_T(V, t) \le e(B^{\mathrm{cell}})$. Set $g = \varpi^e b \in R^M$ (so $v_\varpi(g) = 0$) and $\Delta e = e - e_{\mathrm{loc}} \ge 0$.

1. **(Local congruence to an integral kernel vector on every cell):** On every realised cell $T \in \mathcal{T}$, the submodule $\ker_R(N_T) = \ker_K(N_T) \cap R^T \subseteq R^T$ is saturated ($R^T / \ker_R(N_T)$ is torsion-free), and there exists an integral local kernel vector $\tilde{\kappa}_T \in \ker_R(N_T)$ ($\sum_{l \in T} \tilde{\kappa}_{T, l} s_l|_{C_T} = 0$) such that
   $$g|_T \equiv \tilde{\kappa}_T \pmod{\varpi^{\Delta e} R^T}.$$
2. **(Top-slice local kernel relation):** For every $1 \le r \le \Delta e$, the $\pmod{\varpi^r}$ reduction of $g|_T$ lies in the image of $\ker_R(N_T) \to (R / \varpi^r R)^T$. In particular, for $r = 1$ (when $e > e_{\mathrm{loc}}$), the top valuation slice $W_0 = \{l \in [M] : -v_\varpi(b_l) = e\}$ satisfies on every cell $T \in \mathcal{T}$:
   $$\sum_{l \in T \cap W_0} \bar{g}_l \tau_l(x) \equiv 0 \pmod{\varpi R} \qquad (\forall x \in C_T),$$
   and moreover there exists $\tilde{\kappa}_T \in \ker_R(N_T)$ with $\tilde{\kappa}_{T, l} \equiv g_l \not\equiv 0 \pmod{\varpi}$ for all $l \in T \cap W_0$ and $\tilde{\kappa}_{T, l} \equiv 0 \pmod{\varpi}$ for all $l \in T \setminus W_0$.

## Notes

Theorem 2.2 of `attacks/round30-structure/23-cell-01-rank.md`. Strengthens the top-slice $\mathbb{F}_2$-kernel observation to an exact $\pmod{\varpi^{\Delta e}}$ congruence to a characteristic-$0$ local kernel vector $\tilde{\kappa}_T \in \ker_R(N_T)$ on every cell $T$, proved via Smith Normal Form over the PID $R = \mathbb{Z}[i]$.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.5): saturation of ker_R(N_T) and mod varpi^{Delta e} congruence verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Correct. $\tilde\kappa_T=g|_T-\varpi^ec_T$ proves item 1; saturation, $\Delta e\ge0$ and the top slice are immediate. |
- 2026-10-31 Per attacks/round36-referee/referee-N64.md, S0164 is never invoked; the same referee's S0165 is left to the repair agents.
- 2026-10-31 Edge S0165 dropped: route 23 Thm 2.2 never invokes it, as referee N64 records; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 Takes notation and the bound on e_loc from the preamble, kept in S4252. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
