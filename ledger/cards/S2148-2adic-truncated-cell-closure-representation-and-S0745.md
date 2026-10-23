---
id: S2148
aliases: [S2148]
kind: theorem
title: 2-adic truncated cell-closure representation of Dicke states and bridge to S0745
status: deprecated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0052, S0425]
assumes: []
concludes: []
related: [S0745, S0828, S0744, S1926, S2144, S2145, S2147, S2243, S2244]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-41]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S2244
lean:
statement_sha: 79e140be6895b9a4
---

## Statement

Let $\sum_{l=1}^M c_l \tau_l = \mathbf{1}_{\Lambda_k}$ be an exact stabilizer decomposition over $R = \mathbb{Z}[\zeta_8]_{(\varpi)}$ with shallow/deep split $[M] = S \sqcup W$ at 2-adic threshold $e_0 \ge 1$ ($\max_{l \in S} \max(0, -v_2(c_l)) \le e_0$), and for any integer $\mu \ge 1$ let $H_\mu = \{x \in \mathbb{F}_2^n : m_W(x) \ge \mu + 1\}$ and $\bar{s}(\mu) = \sum_{j=1}^{\mu-1} v_2(j!) \le \mu \log_2 \mu - \mu + 2$ be the Smith-normal-form ceiling (`S0425`). For any dimension threshold $T_n \ge 0$:
1. **Truncated 2-Adic Möbius Cell Representation:** There exists an exact stabilizer decomposition $\mathbf{1}_{\Lambda_k} = \sum_{r=1}^{M'} \tilde{c}_r \tilde{\tau}_r$ over $R$ such that:
   - Every piece with $\dim \operatorname{supp}(\tilde{\tau}_r) > T_n$ has 2-adic depth $\max(0, -v_2(\tilde{c}_r)) \le \max(e_0, \bar{s}(\mu))$, which depends only on $(e_0, \mu)$ and is independent of $n$ and $\max_{l \in W}(-v_2(c_l))$.
   - The number of pieces with $\dim \operatorname{supp}(\tilde{\tau}_r) \le T_n$ is at most
     $$M'_{\le T_n} \le |S_{\le T_n}| + |H_\mu| + \sum_{j=1}^\mu j \binom{|W|}{j} \le M + |H_\mu| + \mu (|W| + 1)^\mu,$$
     completely free of any Dickson-ladder factor in $n$.
2. **Direct Reduction to Log-Enlargement (`S0745`):** If every optimal decomposition of $|D^n_k\rangle$ can be modified by $n^{O(1)}$ states so that $|H_{\mu_0}| \le n^{C_0}$ for constants $\mu_0, C_0$ independent of $n$, then `S0745` holds with $e_0 = \bar{s}(\mu_0)$ and polynomial budget $n^{\max(C_0, \mu_0 C)}$.

## Description

Provides the exact 2-adic upgrade of the mod-2 cell-pruning framework and bridges bounded deep multiplicity (`S1926`) directly to the Log-Enlargement Conjecture (`S0745`) and the $k$-wise intersection obstacle (`S0828`). On the locus $\{m_W \le \mu\} = \mathbb{F}_2^n \setminus H_\mu$, the truncated Möbius identity $\sum_{\emptyset \ne T \subseteq W, |T| \le \mu} \mathbf{1}_{C_T^W} \Sigma_T = \sum_{\emptyset \ne T' \subseteq W, |T'| \le \mu} \Lambda_{T'} \mathbf{1}_{A_{T'}}$ holds with $\Lambda_{T'} = \sum_{\emptyset \ne T \subseteq T'} (-1)^{|T' \setminus T|} \Sigma_T = \sum_{l \in T'} (-1)^{|T'|-1} c_l \tau_l|_{A_{T'}}$. By `S0425` (Sub-Sum Universal Ceiling), on each intersection flat $A_{T'}$ ($|T'| \le \mu$), the states $\{\tau_l|_{A_{T'}}\}_{l \in T'}$ can be replaced by at most $|T'| \le \mu$ stabilizer states on $A_{T'}$ with coefficients of 2-adic valuation $\ge -\bar{s}(\mu)$ whenever $\Lambda_{T'}$ is $R$-integral on $A_{T'}$ (which holds whenever $A_{T'} \cap C_{T'}^W \ne \emptyset$), while high-dimension flats $A_{T'}$ with $C_{T'}^W = \emptyset$ already vanish inside the union of $(\mu+1)$-fold intersections $H_\mu$. Absorbing $H_\mu$ into $|H_\mu|$ point states of valuation $0$ yields the stated decomposition and proves that bounded deep multiplicity off a polynomial exceptional set directly implies `S0745`.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 4.1, Theorem 4.1). Connects `S0420`, `S0425`, `S0745`, `S0828`, and `S1926`.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 audited by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.2): superseded by the unconditional 2-adic pair-web reduction and slicing theorem S2243-S2244.
