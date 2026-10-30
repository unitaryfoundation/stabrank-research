---
id: S3480
title: Canonical three-part flat decomposition, G_sym coset enumerator, and Krawtchouk spectral rigidity synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, affine-flat, canonical-decomposition, krawtchouk-polynomials, parseval-identity, subflat-dichotomy, synthesis]
uses: [S1640, S2560, S2561, S2562, S2563, S2564, S2566, S2720, S2721, S2722, S2723, S3180]
related: [S0045, S2149, S3481, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2560
statement_sha: b3dd787ff00cf4fc
---

## Statement

Let $A = a_0 + V \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d(A) = \dim V \ge 1$, let $V^\perp \subseteq \mathbb{F}_2^n$ be the orthogonal code of $V$, and for each $k \in \{0,1,\dots,n\}$ let $M_k(A) := |A \cap \Lambda_k|$ denote the weight-$k$ slice intersection size. Then:

1. **Canonical 3-Part Coordinate Factorization (`S2560`, `S3180`)**: The ambient coordinates partition canonically into
   $$
   [n] = C_0(A) \sqcup U_{\mathrm{free}}(A) \sqcup C_{\mathrm{rest}}(A),
   $$
   where $C_0(A) = \{i \in [n] : x_i = 0 \;\forall x \in A\}$, $U_{\mathrm{free}}(A) = \{i \in [n] : e_i \in V\}$, and $C_{\mathrm{rest}}(A) = [n] \setminus (C_0(A) \cup U_{\mathrm{free}}(A))$, inducing the direct-product decomposition
   $$
   A = \{0\}^{C_0(A)} \times \mathbb{F}_2^{U_{\mathrm{free}}(A)} \times A_{\mathrm{rest}}, \qquad V = \{0\}^{C_0(A)} \oplus \mathbb{F}_2^{U_{\mathrm{free}}(A)} \oplus V_{\mathrm{rest}},
   $$
   where $V_{\mathrm{rest}} \subseteq \mathbb{F}_2^{C_{\mathrm{rest}}(A)}$ contains no weight-1 vectors and no all-zero coordinate columns on $A_{\mathrm{rest}}$. Partitioning $C_{\mathrm{rest}}(A) = \bigsqcup_{\alpha=1}^{q(A)} C_\alpha(A)$ into maximal identical-column swap classes of sizes $s_\alpha = |C_\alpha(A)| \ge 1$ defines an injective quotient projection $\pi_A: A_{\mathrm{rest}} \xrightarrow{\sim} \bar{A} \subseteq \mathbb{F}_2^{q(A)}$ onto a simple reduced flat $\bar{A} = \bar{a}_0 + \bar{V}$ of dimension $d_{\mathrm{rest}}(A) = d(A) - r(A)$, where $r(A) = |U_{\mathrm{free}}(A)|$.

2. **Symmetrized Direction-Coset Subgroup and Decoupled Split Bound (`S1640`, `S2561`, `S2720`, `S2723`)**: Defining $B_\alpha := \mathbf{1}_{C_\alpha(A)} \in \mathbb{F}_2^n$, the space $G_{\mathrm{sym}}(A) := \operatorname{span}_{\mathbb{F}_2}(e_i : i \in U_{\mathrm{free}}(A)) \oplus \operatorname{span}_{\mathbb{F}_2}(B_\alpha : 1 \le \alpha \le q(A)) \cong \mathbb{F}_2^{r(A)+q(A)}$ is an $\mathbb{F}_2$-linear subspace containing $A \cup V$, with exact two-variable coset weight generating function
   $$
   \sum_{z \in G_{\mathrm{sym}}(A)} t^{\mathbf{1}_{z \in A}} u^{|z|} = (1+u)^{r(A)} \left[ \prod_{\alpha=1}^{q(A)} (1+u^{s_\alpha}) + (t-1)\sum_{\bar{x} \in \bar{A}} \prod_{\alpha=1}^{q(A)} u^{s_\alpha \bar{x}_\alpha} \right].
   $$
   Every swap class $C_\alpha(A)$ with $s_\alpha \ge 2$ satisfies $B_\alpha \in V^\perp$ and $\langle a_0, B_\alpha \rangle = 0$. Furthermore, $M_k(A)$ obeys the decoupled free-subcube and swap-class split bound
   $$
   M_k(A) = \sum_{j=0}^k \binom{r(A)}{j} M_{k-j}(A_{\mathrm{rest}}) \le \max_{\substack{r + d_{\mathrm{rest}} = d(A) \\ q \ge d_{\mathrm{rest}},\, s_1,\dots,s_q \ge 1 \\ r + \sum_{\alpha=1}^q s_\alpha \le n}} \sum_{j=0}^k \binom{r}{j} M_{k-j}^{\mathrm{swap}}(s_1,\dots,s_q),
   $$
   where $M_m^{\mathrm{swap}}(s_1,\dots,s_q) = \max_{\dim \bar{A} = d_{\mathrm{rest}}} |\{\bar{x} \in \bar{A} : \sum_{\alpha=1}^q s_\alpha \bar{x}_\alpha = m\}|$.

3. **Centralized Krawtchouk Coset Identity, Parseval Second Moment, and 1-Fan-Out Spectral Rigidity (`S2562`, `S2563`, `S2564`, `S2566`)**: With $V^\perp_{\pm} = \{u \in V^\perp : (-1)^{\langle a_0, u \rangle} = \pm 1\}$ and Krawtchouk polynomials $K_k(w;n)$,
   $$
   M_k(A) = 2^{d(A)-n}\left(\sum_{u \in V^\perp_+} K_k(|u|;n) - \sum_{u \in V^\perp_-} K_k(|u|;n)\right), \qquad \sum_{z \in \mathbb{F}_2^n / V} M_k(z+V)^2 = 2^{d(A)-n}\sum_{u \in V^\perp} K_k(|u|;n)^2.
   $$
   Whenever $1 \le k \le r_0 := n - \operatorname{codim}(A) < n$, equality $M_k(A) = \binom{r_0}{k}$ holds if and only if $a_0 \in \Lambda_0 \cup \Lambda_n$ and $V = \operatorname{span}(e_i : i \in U)$ for an $r_0$-subset $U \subseteq [n]$.

4. **Codimension-$c$ Origin-Containing vs. Origin-Avoiding Subflat Dichotomy (`S2721`, `S2722`)**: For any subflat $A' = a_0' + V' \subseteq A$ of relative codimension $c = d(A) - d(A') \ge 0$, every $u \in (V')^\perp$ satisfies $\operatorname{wt}(A' \cap \operatorname{supp}(u)) \equiv \langle a_0', u \rangle \pmod 2$. If $0 \in A'$, then $A' = V'$ is linear, $M_0(A') = 1$, and $(V')^\perp_- = \emptyset$; if $0 \notin A'$, then $M_0(A') = 0$, $|(V')^\perp_+| = |(V')^\perp_-| = 2^{n-d(A)+c-1}$, and there is a weight-minimal odd witness $u_* \in (V')^\perp_-$ of weight $1 \le |u_*| \le d(A') + 1$ enforcing $|x \cap \operatorname{supp}(u_*)| \equiv 1 \pmod 2$ for all $x \in A'$.

## Proof

Full self-contained proofs of all four parts are given in Section 2 (Definitions 2.1 and 2.3, Propositions 2.2, 2.4, and 2.8, Theorems 2.5 and 2.6, and Corollary 2.7) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing the proofs of `S2560`–`S2564`, `S2566`, `S2720`–`S2723`, and `S3180`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 1 (Section 2) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): $B_\alpha\in V^\perp$ fails for odd swap classes; rigidity "iff" false ($A=\mathrm{span}(e_1+e_2,e_3+e_4)$, $k=2$)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: no successor; true clauses are S2560, S2720, S2722 and the S2564 proof; coset Parseval true but unused.
