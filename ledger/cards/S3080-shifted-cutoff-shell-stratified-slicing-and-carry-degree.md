---
id: S3080
title: "Unified Shifted-Cutoff Shell-Stratified Layer Slicing and Binary Carry-Degree Threshold Law"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, shifted-cutoff, shell-stratified-slicing, lucas-theorem, carry-degree]
uses: [S0001, S0041, S0047, S0164, S2142, S2260, S2420, S2422, S2643, S2669, S2670, S2671]
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove unified shifted-cutoff shell-stratified layer slicing for general k >= 2 and e_cut >= 0, together with the binary carry-degree threshold law deg_{F_2}(P_{T, e_cut+2}) <= e_cut + 4."}
superseded_by: S3922
statement_sha: 9508f0e449bac7a0
---

## Statement

Let $n \ge k \ge 2$, let $\ket{D_k^n} = \sum_{x \in \Lambda_k} c_l \tau_l(x)\ket{x}$ be an exact stabilizer decomposition into $r$ Pauli-frame-aligned pieces $L = \{1, \dots, r\}$ over the Gaussian Dyadic ring $R = \mathbb{Z}[1/2, i]$ with uniformizer $\varpi = 1+i$, and fix an integer cutoff exponent $e_{\mathrm{cut}} \ge 0$. Set $e_{\mathrm{sh}} := e_{\mathrm{cut}} + 1$, define the shifted coefficients and piece indicators
$$\tilde{c}_l := \varpi^{e_{\mathrm{cut}}} c_l, \qquad g_l(x) := \tilde{c}_l \tau_l(x), \qquad \kappa_l(x) := g_l(x)\overline{g_l(x)} = 2^{e_{\mathrm{cut}}} |c_l|^2 \mathbf{1}_{A_l}(x),$$
and define the shifted-cutoff low-shell hull parameter and shifted-cutoff defect locus
$$T_*(e_{\mathrm{cut}}) := \max_{l \in L} \dim_{\mathbb{F}_2} \operatorname{span}_{\mathbb{F}_2}\!\left\{ v_{l'} - v_l : l' \in L \text{ with } A_l \cap A_{l'} \ne \varnothing \text{ and } e_{\mathrm{diff}}(l, l') \le e_{\mathrm{cut}} + 1 \right\},$$
$$\mathcal{E}_{e_{\mathrm{cut}}+2} := \bigcup_{\substack{\{l_1, l_2\} \subset L \\ e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{cut}} + 2}} (A_{l_1} \cap A_{l_2}).$$
Then:

1. **Shifted Pointwise Identity Away From $\mathcal{E}_{e_{\mathrm{cut}}+2}$:** For every $x \in \mathbb{F}_2^n \setminus \mathcal{E}_{e_{\mathrm{cut}}+2}$,
   $$2^{e_{\mathrm{cut}}} \mathbf{1}_{\Lambda_k}(x) \equiv \sum_{l \in L} \kappa_l(x) + \sum_{\substack{\{l_1, l_2\} \subset L \\ e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} + 1}} 2\operatorname{Re}\!\big(g_{l_1}(x)\overline{g_{l_2}(x)}\big) \pmod{\varpi^{e_{\mathrm{cut}}+2} R}.$$
2. **Shifted Cross-Term $\mathbb{F}_2$-Degree Bound:** If every piece satisfies $\tilde{c}_l \in R$ on $\mathbb{F}_2^n \setminus \mathcal{E}_{e_{\mathrm{cut}}+2}$ (after valid component shifts $c_l \mapsto c_l + d_l$ with $\sum_l d_l \tau_l \equiv 0$), then the $\mathbb{F}_2$-polynomial $P_{T, e_{\mathrm{cut}}+2}(x) \in \mathbb{F}_2[x_1, \dots, x_n]$ representing the binary bit $b_{e_{\mathrm{cut}}}(S_{\le e_{\mathrm{cut}}+1}(x))$ of the truncated expansion has algebraic degree
   $$\deg_{\mathbb{F}_2}\!\big(P_{T, e_{\mathrm{cut}}+2}\big) \le 2^{e_{\mathrm{cut}}} \cdot 2 + e_{\mathrm{cut}} + 2 = e_{\mathrm{cut}} + 4 \quad \text{for } e_{\mathrm{cut}} \in \{0, 1, 2\},$$
   and in general $\deg_{\mathbb{F}_2}(P_{T, e_{\mathrm{cut}}+2}) \le \max_{0 \le j \le e_{\mathrm{cut}}} 2^{e_{\mathrm{cut}}-j}(j+4)$. In particular:
   - For $e_{\mathrm{cut}} = 0$, $\deg_{\mathbb{F}_2}(P_{T, 2}) \le 4 < 5$ (eliminating the top-degree obstruction at $k = 5$);
   - For $e_{\mathrm{cut}} = 1$, $\deg_{\mathbb{F}_2}(P_{T, 3}) \le 5 < 6$;
   - For $e_{\mathrm{cut}} = 2$, $\deg_{\mathbb{F}_2}(P_{T, 4}) \le 6 < 7$ (eliminating the top-degree obstruction at $k = 7$).
3. **General Shifted-Cutoff Layer-Slicing Bound:** If $\deg_{\mathbb{F}_2}(P_{T, e_{\mathrm{cut}}+2}) \le k - 1$ (or more generally on any subspace where each piece restriction has $\mathbb{F}_2$-degree at most $k-1$ and support hull dimension at most $T_*(e_{\mathrm{cut}})$), there exists a collection $\mathcal{H}$ of affine subspaces of $\mathbb{F}_2^n$ covering $\mathcal{E}_{e_{\mathrm{cut}}+2}$ with Layer-$k$ subspace-slicing cost $h_{\mathcal{E}_{e_{\mathrm{cut}}+2}}(k) := \sum_{H \in \mathcal{H}} D_k(\dim H)$ such that
   $$\binom{n}{k} \le |L| \cdot D_k\big(T_*(e_{\mathrm{cut}})\big) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}}(k), \qquad D_k(d) := \sum_{j=0}^{k-1} \binom{d}{j}.$$

## Proof Sketch

Multiply the pointwise norm identity $\mathbf{1}_{\Lambda_k}(x) = |\sum_l c_l\tau_l(x)|^2$ (`S0041`) by $2^{e_{\mathrm{cut}}} = (-i)^{e_{\mathrm{cut}}}\varpi^{2e_{\mathrm{cut}}}$. Every pair $\{l_1, l_2\}$ with $x \notin \mathcal{E}_{e_{\mathrm{cut}}+2}$ has $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{cut}} + 1$, so $2\operatorname{Re}(g_{l_1}\overline{g_{l_2}}) \in \varpi^{2e_{\mathrm{cut}} + 2 - e_{\mathrm{diff}}(l_1, l_2)} R \subset \varpi^{e_{\mathrm{cut}}+1} R$ while pairs with $e_{\mathrm{diff}} \ge e_{\mathrm{cut}} + 2$ are supported inside $\mathcal{E}_{e_{\mathrm{cut}}+2}$. When $\tilde{c}_l \in R$, each pair cross-term at shifted excess $e_{\mathrm{diff}} - e_{\mathrm{cut}} \le 1$ is supported on a subspace of dimension at most $T_*(e_{\mathrm{cut}})$ inside $A_l$ and has integer valuation at least $2^{e_{\mathrm{cut}}-j}$, so by Lucas' theorem (`S2142`) its contribution to bit $b_{e_{\mathrm{cut}}}$ has $\mathbb{F}_2$-degree at most $2^{e_{\mathrm{cut}}-j}(j+4)$. Adding Rank-1 affine-flat indicators covering $\mathcal{E}_{e_{\mathrm{cut}}+2}$ and applying the Karpovsky--Milman subspace layer bound (`S2260`, `S2669`) yields the stated inequality.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3080).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R14.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R14.md`): Wrong. "$2^{e_{\mathrm{cut}}}2+e_{\mathrm{cut}}+2=e_{\mathrm{cut}}+4$" false at 1, 2; S2668(2) only $e\le2$; clause 3 not the route's and fails at $k=5$, $n=10$ ($252\le221$) unless vacuous. Clause 1 true. |
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong; clause 1 true and unused, carry degree false or unproved and unused, clause 3 is CE-A; web and inequality restated at a dimension cutoff in S3921, S3922.
