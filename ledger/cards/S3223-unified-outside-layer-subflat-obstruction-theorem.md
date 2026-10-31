---
id: S3223
kind: theorem
title: "Unified multi-pronged outside-layer subflat obstruction theorem across free-cone, swap-coset, and hull-pivot branches"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S2620, S2740, S2743, S2744, S2760, S2761, S2762, S2763, S2781, S2824, S2825, S2882, S4042, S3888]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4144]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, outside-layer-protrusion, free-cone, even-swap-coset, pivot-pinning, referee-synthesis]
superseded_by: S4144
statement_sha: 1b2658d8026dd4d6
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 2$ fixed), and let $T \subseteq H$ be any non-empty high-flat tuple ($|T| = m \ge 1$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$. Let $\psi(m) := \min\big(3(m-1),\; \lceil 12\sqrt{m\log_2(2m)}\rceil\big)$ (`S2620`, `S2781`, `S2882`). Then across all structural regimes of $A_T = \bigcap_{l \in T} A_l$ in the 3-part decomposition `S2560`/`S2562`:

1. **(Hull Pivot-Pinned Outside-Layer Subflat — Universal Regime, `S2824`, `S2825`):**
   Whenever $d^{(k)}(A_T) \ge k + 1 + 3(m-1)$, $A_T^{(k)}$ contains a codimension-$(k+1)$ pivot-pinned affine subflat $F_{I_+}(A_T^{(k)}) \subseteq \Lambda_{k+2} \cup \Lambda_{k+4} \cup \dots \subseteq A_T^{(k)} \setminus \Lambda_k$ of dimension $d^{(k)}(A_T) - k - 1$ on which $P_T^{\ne 0}$ is non-zero of degree $\le 3(m-1)$, forcing a piece $l' \in H \setminus T$ with $\dim(A_{T \cup \{l'\}} \cap A_T^{(k)}) \ge d^{(k)}(A_T) - k - 3m + 1 - \lceil\log_2 M\rceil$ whenever $d^{(k)}(A_T) > T_* + k + 3m - 1 + \lceil\log_2 M\rceil$.
2. **(Zero-Support Even-Swap Outside-Layer Subflat — Swap-Heavy Regime $s_{\max}(A_T)$, `S2760`–`S2763`):**
   For any column class $C_v(A_T)$ of size $s = |C_v(A_T)| \ge k + 2 + 3(m-1)$ and any $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the zero-support even-swap subflat $E_{\mathrm{pair}}^{(0)}(x_0) = x_0 + \mathrm{Even}(C_v(A_T) \setminus \mathrm{supp}(x_0)) \subseteq A_T$ has dimension $\ge s - 1 - k$ and satisfies $E_{\mathrm{pair}}^{(0)}(x_0) \cap \Lambda_k = \{x_0\}$, forcing a piece $l' \in H \setminus T$ that intersects $E_{\mathrm{pair}}^{(0)}(x_0)$ with codimension $c' \le 3(m-1) + \lceil\log_2 M\rceil + 1$ and splits $C_v(A_T)$ into at most $c' + 1$ column classes of $A_{T \cup \{l'\}}$.
3. **(Free-Cone Coordinate Subcube & Lower-Shell Pinning — Free-Cone Regime $s_0(A_T)$ when $0 \in A_T$, `S2740`, `S2743`, `S2744`, `S2884`):**
   When $0 \in A_T$ and $s_0 = |C_0(A_T)| \ge k$, restricting to $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$ promotes $\mathrm{cl}_{\mathrm{fc}}(T) \supseteq T$ to full support on $\mathcal{Q}_T$ with target $\mathbf{1}_{\Lambda_k^{s_0}}$, while the lower Hamming shells $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2(\mathcal{Q}_T) \subseteq \mathcal{Q}_T \setminus \Lambda_k^{s_0}$ ($k \ge 3$) lie $100\%$ outside $\Lambda_k$ and uniquely reconstruct every $\mathbb{Z}_4$-quadratic phase on $\mathcal{Q}_T$ (`S2740`), forcing either $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$ or a proper subflat $l' \in H \setminus \mathrm{cl}_{\mathrm{fc}}(T)$ with $s_0(A_{T \cup \{l'\}}) \ge s_0(A_T) - \psi(|\mathrm{cl}_{\mathrm{fc}}^H(T)|) - \lceil\log_2 M\rceil - 1$.

## Proof

Part (1) combines `S2824` and `S2825` with the sharpened relative-phase degree bound $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3(m-1)$ of `S2620`/`S2781`. Part (2) combines `S2760`, `S2761`, and `S2762` with `S2620` on $E_{\mathrm{pair}}^{(0)}(x_0)$. Part (3) combines `S2740`, `S2743`, `S2744`, `S2882`, and `S2884` on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$. $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N10.md`, under this card.

## History

- 2026-10-30 attacks/round35-repair/W3-B-report.md: clause (3) uses S2884(1) only, now S4042; the forcing step is S2882(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N10.md`): Wrong. Clauses 2 and 3 drop the $|L|2^{T_*}$ term: with all other pieces points, $H=T$ and the forced $l'$ does not exist. Clause 1 holds. |
- 2026-10-30 attacks/round36-referee/Z7-report.md: clauses 2, 3 drop the term $|L|2^{T_*}$ (attacks/round36-referee/referee-N10.md); clause 1 and the facts on the flats are S4144.
