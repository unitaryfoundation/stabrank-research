---
id: S2144
aliases: [S2144]
kind: theorem
title: Master Dicke layer cell-pruning theorem via Mobius-polynomial closure
status: deprecated
priority: high
date: 2026-04-14
round: attacks/round30-structure
uses: [S0001, S0047, S0425, S0621, S1640, S1901, S1920, S2142, S2143]
assumes: []
concludes: []
related: [S1724, S1922, S1926, S1927, S2145, S2146, S2147, S2148, S2240, S2243, S2244]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-31]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by: S2243
lean:
statement_sha: de04ce5a697c6a82
---

## Statement

Let $\sum_{l=1}^M c_l \tau_l = \mathbf{1}_{\Lambda_k}$ be an exact stabilizer decomposition over $R \subseteq \mathbb{Q}(\zeta_8)$ with support flats $A_l = \operatorname{supp}(\tau_l)$, shallow/deep split $[M] = S \sqcup W$, and shallow exceptional set $E_{\mathrm{sh}} = \{x \in \Lambda_k : \sum_{l \in S} c_l \tau_l(x) \notin \varpi R\}$. For any integer $\mu \ge 1$, let $a_N = \lceil k \log_2 n \rceil$ and $T_0(\mu, k, n) = 3\mu + k + a_N$ (or $2\mu + k + a_N$ when the active phases are real up to constant multiples), and partition $W = W_{\le T_0} \sqcup W_{> T_0}$ at dimension threshold $T_0$, with $M_{\mathrm{lo}} = |W_{\le T_0}|$. Define the high-deep heavy locus
$$H_{\mu, > T_0} := \left\{x \in \Lambda_k : m_{W_{> T_0}}(x) := |\{l \in W_{> T_0} : x \in A_l\}| \ge \mu + 1\right\},$$
and let $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ denote the family of inclusion-maximal affine flats in $\{A_{T'} : T' \subseteq W_{> T_0},\ 2 \le |T'| \le \mu,\ 0 \le \dim A_{T'} \le T_0\}$. Then:
1. **Zero-Cost Pruning of High Intersection Flats:** On $\Lambda_k \setminus (E_{\mathrm{sh}} \cup H_{\mu, > T_0} \cup \bigcup_{l \in W_{\le T_0}} A_l)$, the indicator $\mathbf{1}_{\Lambda_k}$ equals $\sum_{\emptyset \ne T' \subseteq W_{> T_0}, |T'| \le \mu} \Psi_{T'}(x) \mathbf{1}_{A_{T'}}(x) \pmod 2$, where $\Psi_{T'} = \sum_{\emptyset \ne T \subseteq T'} B_T^{\mathrm{hi}} \pmod 2$ has $\deg_{\mathbb{F}_2}(\Psi_{T'}|_{A_{T'}}) \le 3|T'| \le 3\mu$. Every $T'$ with $\dim A_{T'} > T_0$ satisfies $\Psi_{T'} \mathbf{1}_{A_{T'}} \perp \operatorname{RM}(k + a_N, n)$ over $\mathbb{F}_2$ and contributes zero to the layer shadow bound.
2. **Master Layer Coverage Bound:**
   $$\binom{n}{k} - |E_{\mathrm{sh}} \cup H_{\mu, > T_0}| \le \left(M_{\mathrm{lo}} + |\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)|\right) D_k(T_0).$$

## Description

Proves the master cell-pruning theorem on the Dicke layer $\Lambda_k$. Instead of slicing each Venn cell $C_T$ individually by boundary hyperplanes (which incurs $m_T \le M$ dimension loss in `S2143`) or expanding $\mathbf{1}_{A_l}$ into $2n+5$ Dickson monomials (`S1724`, `S1922`), we first absorb all low-dimension deep pieces ($\dim A_l \le T_0$) directly at union cost $M_{\mathrm{lo}} D_k(T_0)$ via `S1920`, and then apply truncated Boolean Möbius inversion $\mathbf{1}_{C_T^{\mathrm{hi}}} = \sum_{T' \supseteq T} \mathbf{1}_{A_{T'}}$ on the remaining high deep pieces $W_{> T_0}$ where $m_{W_{> T_0}}(x) \le \mu$. Rearranging the sum over $1 \le |T'| \le \mu$ expresses $\mathbf{1}_{\Lambda_k}$ mod $2$ on the pruned locus as a sum of $\Psi_{T'} \mathbf{1}_{A_{T'}}$ with $\deg_{\mathbb{F}_2}(\Psi_{T'}|_{A_{T'}}) \le 3\mu$. By `S0047`, every term with $\dim A_{T'} > 3\mu + k + a_N = T_0$ annihilates $\operatorname{RM}(k + a_N, n)$ and is pruned at zero cost, leaving only low-dimension intersection flats $\dim A_{T'} \le T_0$ of $|T'| \ge 2$ high pieces, which collapse to the inclusion-maximal family $\mathcal{F}_{\mathrm{lo}}^{\max}(W_{> T_0}, \mu, T_0)$ and are bounded by `S1920`.

## Evidence

Proved in `attacks/round30-structure/24-layer-cell-pruning.md` (Section 3.1, Theorem 3.1).

**Referee Audit (`29-referee-24-layer-protrusion.md`):** Parts (1) and (2) are refereed `Correct` and unconditional. Part (3)'s downward Mobius induction has an outside-layer gap whenever $(A_{T'} \setminus E_{\mathrm{sh}}) \setminus \Lambda_k \ne \emptyset$ and $\dim A_{T'} > d_{\mathrm{cut}}$. Repaired and superseded at $\mu_0 = 2$ by the unconditional 2-adic pair-web reduction in `S2243` and `S2244`.

## History

- 2026-04-14 created in round 30 by Agent 3 (Route 24).
- 2026-10-14 audited by round 30 route 29 (attacks/round30-structure/29-referee-24-layer-protrusion.md Section 1.2): Parts (1)-(2) verified Correct; outside-layer induction gap identified in Part (3) and repaired via S2243-S2244. Marked deprecated (superseded_by: S2243).
