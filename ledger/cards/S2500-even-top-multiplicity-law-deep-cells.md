---
id: S2500
aliases: [S2500]
kind: theorem
title: "Even-Top-Multiplicity Law on all deep cells of an integral or 0/1 target"
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2120]
assumes: []
concludes: []
related: [S0925, S2124, S2125, S2501, S2502, S2503, S4251]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: [attacks/round35-repair/referee-R04.md]
superseded_by:
tags: [residue-parity, deep-cell, even-multiplicity, three-way-cell, valuation-tying, zero-one-target, round31]
statement_sha: 4d9248de4fd95383
---

## Statement

Let $B = (s_1, \dots, s_M)$ be a tuple of stabilizer states $s_l = \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($\tau_l : A_l \to \mu_4$), and let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ be any integral target (in particular, any $0/1$ target $t \in \{0,1\}^{2^n}$), with piece depths $e_l := -v_\varpi(c_l)$. For any realised atomic cell $\Omega_T = C_T \ne \emptyset$ ($T \in \mathcal{T}$), let
$$e_T := \max_{l \in T} e_l = \max_{l \in T} \big(-v_\varpi(c_l)\big), \qquad T_{\max} := \big\{ l \in T : e_l = e_T \big\}.$$
If $e_T \ge 1$, then the number of pieces in $T$ attaining the maximum depth $e_T$ is **even**:
$$|T_{\max}| = \big|\{l \in T : -v_\varpi(c_l) = e_T\}\big| \equiv 0 \pmod 2 \qquad \big(|T_{\max}| \in 2\mathbb{Z}_{\ge 1}\big).$$
In particular, on every realised cell $\Omega_T \ne \emptyset$ with $e_T \ge 1$:
1. **($|T| = 1$):** $|T_{\max}| = 1$ is odd, so $e_{\{l\}} \le 0$ whenever $\Omega_{\{l\}} \ne \emptyset$ (`S2121`).
2. **($|T| = 2$):** $|T_{\max}| = 2$, so $e_i = e_j = e_{\{i,j\}}$ whenever $\Omega_{\{i,j\}} \ne \emptyset$ and $\max(e_i, e_j) \ge 1$ (`S2122`).
3. **($|T| = 3$, 3-Cell Top-Pair Tying & No-3-Way-Tie Law):** For $T = \{i, j, k\}$ ordered with $e_i \ge e_j \ge e_k$ and $e_i \ge 1$, since $|T_{\max}| \in \{1, 2, 3\}$ is even, one has $|T_{\max}| = 2$, forcing
   $$e_i = e_j = e_{\{i,j,k\}} \ge e_k + 1.$$

## Description

Theorem 1.1 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Proved by multiplying $\sum_{l \in T} c_l \tau_l(x) = t(x) \in R$ ($x \in \Omega_T$) by $\varpi^{e_T}$ and reducing modulo $\varpi R$: since $e_T \ge 1$, $\varpi^{e_T} t(x) \equiv 0 \pmod{\varpi R}$, every unit $\varpi^{e_T} c_l \in R^\times$ ($l \in T_{\max}$) maps to $1 \in R/\varpi R \cong \mathbb{F}_2$, every phase $\tau_l(x) \in \mu_4$ maps to $1 \in \mathbb{F}_2$, and all shallower terms ($l \in T \setminus T_{\max}$) vanish modulo $\varpi R$, leaving $|T_{\max}| \equiv 0 \pmod 2$. On 3-cells, this rules out both a unique deepest piece ($|T_{\max}| = 1$) and a 3-way tie ($|T_{\max}| = 3$) at depth $\ge 1$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §1.1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Correct. Pointwise reduction mod $\varpi$ at one $x\in\Omega_T$ proves the parity law; clauses 1-3 are the case check $|T|\le3$. |
- 2026-10-30 The proof is parity mod $\varpi$; S2122 is a back-reference only. attacks/round36-referee/Y3-report.md.
- 2026-10-31 The proof is parity mod varpi; S2121 is a back-reference only. attacks/round36-referee/Y9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
