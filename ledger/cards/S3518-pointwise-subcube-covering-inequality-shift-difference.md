---
id: S3518
title: Pointwise subcube covering inequality and weight-2^{k+1} shift-difference test under Pi_S^{(-)}
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N110.md]
priority: archived
tags: [Dicke, stabilizer-rank, walsh-hadamard, full-support, covering-bound]
uses: [S3504, S3505]
related: [S2545, S3515, S0001, S0004, S4260]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 467fbcb0836658fd
---

## Statement

Let $F_{B,k}(z) = \sum_{j=1}^{M'} \tilde{c}_j \hat{\tau}_j(z)$ ($M' \le 2M - 1$) be a full-support Walsh decomposition on $\mathbb{F}_2^n$, where $\hat{\tau}_j$ has bilinear form $M^{(j)} \in \mathrm{Sym}_n(\mathbb{F}_2)$. For any $k$-subset $S \in \binom{[n]}{k}$, let $A_{j,S} \subseteq \mathbb{F}_2^{\bar{S}}$ be the support flat of $\Pi_S^{(-)} \hat{\tau}_j$ on $\mathbb{F}_2^{\bar{S}}$ (`S3505`), of codimension $t_{j,S} = \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,[n]}) - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S})$ when non-empty. Then:
1. Because $\big(\Pi_S^{(-)} F_{B,k}\big)(0, z_{\bar{S}}) = i^{q_B(\mathbf{1}_S)} \ne 0$ for every point $z_{\bar{S}} \in \mathbb{F}_2^{\bar{S}}$, the support flats $A_{j,S}$ must cover all of $\mathbb{F}_2^{\bar{S}}$:
   $$
   \bigcup_{j=1}^{M'} A_{j,S} = \mathbb{F}_2^{\bar{S}}, \qquad \text{and hence} \qquad \sum_{j : A_{j,S} \ne \emptyset} 2^{-\big(\mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,[n]}) - \mathrm{rk}_{\mathbb{F}_2}(M^{(j)}_{S,S})\big)} \ge 1
   $$
   simultaneously for all $\binom{n}{k}$ subsets $S \in \binom{[n]}{k}$.
2. For every $S \in \binom{[n]}{k}$ and every shift $w \in \mathbb{F}_2^{\bar{S}}$, the weight-$2^{k+1}$ linear operator $L_{S,w} := (I - \tau_w) \Pi_S^{(-)}$ annihilates $F_{B,k}$ identically on $\{0\}^S \times \mathbb{F}_2^{\bar{S}}$, forcing $\sum_{j=1}^{M'} \tilde{c}_j (L_{S,w} \hat{\tau}_j)(0, z_{\bar{S}}) = 0$ for all $z_{\bar{S}} \in \mathbb{F}_2^{\bar{S}}$.

## Proof

By `S3504` Claim 2, $(\Pi_S^{(-)} F_{B,k})(0, z_{\bar{S}}) = i^{q_B(\mathbf{1}_S)}$ is a non-zero constant across all $2^{n-k}$ points $z_{\bar{S}} \in \mathbb{F}_2^{\bar{S}}$. By `S3505` Claim 2, each $\Pi_S^{(-)} \hat{\tau}_j$ is supported on $A_{j,S} \subseteq \mathbb{F}_2^{\bar{S}}$ of cardinality $2^{n-k-t_{j,S}}$ (or $0$ if empty). Pointwise non-vanishing on $\mathbb{F}_2^{\bar{S}}$ forces $\bigcup_j A_{j,S} = \mathbb{F}_2^{\bar{S}}$ and $\sum_{j : A_{j,S} \ne \emptyset} |A_{j,S}| / 2^{n-k} \ge 1$. Since $i^{q_B(\mathbf{1}_S)}$ is constant in $z_{\bar{S}}$, $(I - \tau_w)$ annihilates it for every $w \in \mathbb{F}_2^{\bar{S}}$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13); every step checked. Remark: covering inequality $\sum_j2^{-t_{j,S}}\ge1$ verified
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N110.md`): Minor. Cover and Kraft sum follow from S3504(2) and S3505(2); annihilation is constancy in $z_{\bar S}$. Only slip: "weight-$2^{k+1}$" needs $w\ne0$, since $L_{S,0}=0$, where annihilation is vacuous. |
- 2026-10-31 Listed, never invoked: the decomposition is a hypothesis (referee N110); moved to related; see attacks/round36-referee/Y10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
