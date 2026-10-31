---
id: S2761
aliases: [S2761]
kind: lemma
title: "Zero-support even-swap subflats, singleton Dicke-layer pinning, and empty deeper-cell layer intersection"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2560, S2760, S0041]
assumes: []
concludes: []
related: [S2762, S2763, S2766]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N09.md]
tags: [dicke, affine-flats, zero-support-even-swap, singleton-pinning, outside-layer-protrusion, venn-cell]
statement_sha: f58ff703f8b1197b
---

## Statement

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be a non-empty intersection flat and let $x_0 \in A_T \cap \Lambda_k$ ($|x_0| = k$). Define the zero-support coordinate subsets
$$C_0^{(0)}(x_0) := C_0(A_T) \setminus \mathrm{supp}(x_0), \qquad C_v^{(0)}(x_0) := C_v(A_T) \setminus \mathrm{supp}(x_0) \quad \big(v \in \mathcal{V}_{\mathrm{nz}}(A_T)\big),$$
with $r_0(x_0) := |C_0(A_T) \cap \mathrm{supp}(x_0)|$ and $r_v(x_0) := |C_v(A_T) \cap \mathrm{supp}(x_0)|$, so $r_0(x_0) + \sum_{v \ne 0} r_v(x_0) = k$. Define the single-class zero-support even-swap subflat $E_v^{(0)}(x_0) := x_0 + \mathrm{Even}(C_v^{(0)}(x_0))$, the multi-class zero-support even-swap subflat
$$V_{\mathrm{pair}}^{(0)}(x_0) := \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Even}\!\big(C_v^{(0)}(x_0)\big), \qquad E_{\mathrm{pair}}^{(0)}(x_0) := x_0 + V_{\mathrm{pair}}^{(0)}(x_0) \subseteq E_{\mathrm{pair}}(x_0) \subseteq A_T,$$
and the upward zero-support kernel subflat
$$V_{\ker}^{(0)}(x_0) := \mathbb{F}_2^{C_0^{(0)}(x_0)} \oplus V_{\mathrm{pair}}^{(0)}(x_0), \qquad E_{\ker}^{(0)}(x_0) := x_0 + V_{\ker}^{(0)}(x_0) \subseteq A_T.$$
Then:

1. **(Dimension Lower Bounds):**
   $$\dim E_v^{(0)}(x_0) = \max\big(0,\, s_v(A_T) - r_v(x_0) - 1\big) \ge s_v(A_T) - 1 - k,$$
   $$d_{\mathrm{pair}}^{(0)}(x_0) := \dim E_{\mathrm{pair}}^{(0)}(x_0) = \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \max\big(0,\, s_v(A_T) - r_v(x_0) - 1\big) \ge d_{\mathrm{pair}}(A_T) - k + r_0(x_0) \ge d_{\mathrm{pair}}(A_T) - k,$$
   $$d_{\ker}^{(0)}(x_0) := \dim E_{\ker}^{(0)}(x_0) = \big(s_0(A_T) - r_0(x_0)\big) + d_{\mathrm{pair}}^{(0)}(x_0) \ge s_0(A_T) + d_{\mathrm{pair}}(A_T) - k.$$

2. **(Exact Singleton Layer Pinning and Pure Upward Protrusion):** Every $y = x_0 + u \in E_{\ker}^{(0)}(x_0)$ satisfies $\mathrm{supp}(u) \cap \mathrm{supp}(x_0) = \emptyset$ and $|y| = k + |u|$. Consequently,
   $$E_v^{(0)}(x_0) \cap \Lambda_{\le k+1} = E_{\mathrm{pair}}^{(0)}(x_0) \cap \Lambda_{\le k+1} = E_{\ker}^{(0)}(x_0) \cap \Lambda_{\le k} = \{x_0\},$$
   and all $2^{d_{\mathrm{pair}}^{(0)}(x_0)} - 1$ points of $E_{\mathrm{pair}}^{(0)}(x_0) \setminus \{x_0\}$ lie strictly in the upward even-step outside layers $\Lambda_{k+2} \sqcup \Lambda_{k+4} \sqcup \dots \subseteq A_T \setminus \Lambda_k$.

3. **(Total Emptiness of $\Lambda_k$ on All Deeper Subflats Inside $E_{\ker}^{(0)}(x_0)$):** Let $H' \subseteq [M]$ be any family of pieces with $T \subseteq H'$, and suppose $x_0 \in C_T^{H'} \cap \Lambda_k = (A_T \setminus \bigcup_{l' \in H' \setminus T} A_{l'}) \cap \Lambda_k$. Then for every $l' \in H' \setminus T$ and every proper superset $T' \supsetneq T$ in $H'$:
   $$\big(E_{\ker}^{(0)}(x_0) \cap A_{l'}\big) \cap \Lambda_k = \big(E_{\ker}^{(0)}(x_0) \cap A_{T'}\big) \cap \Lambda_k = \emptyset,$$
   and a fortiori $(E_{\mathrm{pair}}^{(0)}(x_0) \cap A_{T'}) \cap \Lambda_k = (E_v^{(0)}(x_0) \cap A_{T'}) \cap \Lambda_k = \emptyset$.

## Description

Shows that restricting the even-swap subspace $V_{\mathrm{pair}}(A_T)$ (and free cone $C_0(A_T)$) at any layer point $x_0 \in A_T \cap \Lambda_k$ to the zero-support coordinates $[n] \setminus \mathrm{supp}(x_0)$ loses at most $|x_0| = k$ dimensions in total while shrinking the $\Lambda_k$-intersection of the resulting affine subflat $E_{\ker}^{(0)}(x_0) \subseteq A_T$ to the singleton $\{x_0\}$. Because any flat $l' \in H' \setminus T$ misses $x_0$ when $x_0 \in C_T^{H'}$, every deeper subflat intersection $E_{\ker}^{(0)}(x_0) \cap A_{T'}$ ($T' \supsetneq T$) is $100\%$ disjoint from $\Lambda_k$.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 2, Lemma 2.1) and verified across $1{,}172$ active Venn cells in `scripts/r31_24_swap_protrusion_check.py`.

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Minor. Every dimension and weight claim checks. One slip: $\Lambda_{k+2}\sqcup\dots\subseteq A_T\setminus\Lambda_k$ is false as a set inclusion; read $(\Lambda_{k+2}\sqcup\dots)\cap A_T$. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S2568 is listed but never invoked (attacks/round36-referee/referee-N09.md).
- 2026-10-30 N09 uses correction: S0041 gives notation; four cards are never invoked; S2760 stays as the source of the name $E_{pair}$; attacks/round36-referee/Z6-report.md.
