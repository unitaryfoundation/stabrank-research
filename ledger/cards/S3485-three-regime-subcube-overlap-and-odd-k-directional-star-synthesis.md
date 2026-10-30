---
id: S3485
title: Three-regime subcube overlap decomposition and odd-k directional star reconstruction synthesis
kind: theorem
status: refuted
referees: []
priority: high
tags: [dicke-state, subcube-overlap, free-cone-cascade, z4-quadratic-phase, directional-star, synthesis]
uses: [S2724, S2725, S2740, S2741, S2742, S2820, S2821, S3040, S3041, S3042, S3043, S3044, S3181, S3182, S3184, S3187]
related: [S0045, S2149, S3480, S3481, S3483, S0001, S0004, S0041]
proofs: [attacks/round32-krypton/12-writeup-dicke-hull-codes-and-sunflowers.md, writeup/dicke_hull_codes_and_sunflowers.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2722
statement_sha: 69576713a6fc4d10
---

## Statement

Let $n > k \ge 2$, let $T \subseteq [n]$ be a set of $t = |T| \in \{1,\dots,n-k\}$ zero-pinned coordinates, let $\Lambda_k^{(0)}(W_T) := \{x \in \Lambda_k : x|_T = 0\}$ be the weight-$k$ slice of the $(n-t)$-dimensional subcube $W_T := \{x \in \mathbb{F}_2^n : x|_T = 0\} \cong \mathbb{F}_2^{n-t}$, and for any affine flat $A \subseteq \mathbb{F}_2^n$ let $A_T := A \cap W_T$ be its zero-pinned subflat with canonical 3-part partition $[n] \setminus T = C_0(A_T) \sqcup U_{\mathrm{free}}(A_T) \sqcup C_{\mathrm{rest}}(A_T)$. Then:

1. **Three-Regime Subcube Overlap Decomposition (`S2740`, `S2741`, `S2742`, `S3040`, `S3041`, `S3042`, `S3043`, `S3044`)**: Every nonempty intersection $A \cap \Lambda_k^{(0)}(W_T) = A_T \cap \Lambda_k$ decomposes into three mutually exclusive weight regimes on $C_{\mathrm{rest}}(A_T)$:
   $$
   A \cap \Lambda_k^{(0)}(W_T) = \mathcal{R}_0(A_T) \sqcup \mathcal{R}_1(A_T) \sqcup \mathcal{R}_{\ge 2}(A_T), \qquad \mathcal{R}_w(A_T) := \left\{x \in A_T \cap \Lambda_k : |x|_{C_{\mathrm{rest}}(A_T)}| = w\right\}.
   $$
   - *(Regime 0 — Pure Free Cone)*: $\mathcal{R}_0(A_T) \neq \emptyset \iff 0 \in A_{\mathrm{rest}}(A_T)$, in which case $\mathcal{R}_0(A_T) = \{0\}^{T \cup C_0(A_T)} \times \binom{U_{\mathrm{free}}(A_T)}{k} \times \{0\}^{C_{\mathrm{rest}}(A_T)}$ of size $\binom{|U_{\mathrm{free}}(A_T)|}{k}$, and $0 \in A_T$ is an origin-containing subcube witness.
   - *(Regime 1 — Shifted Free Cone)*: Every $\bar{y} \in \bar{A}(A_T)$ with unit swap-class mass $\sum_\alpha s_\alpha \bar{y}_\alpha = 1$ (supported on a singleton class $C_\alpha = \{j_\alpha\}$) contributes a shifted cone $\binom{U_{\mathrm{free}}(A_T)}{k-1} \times \{e_{j_\alpha}\}$ of size $\binom{|U_{\mathrm{free}}(A_T)|}{k-1}$ and puts $e_{j_\alpha} \in A_T \cap \Lambda_1$.
   - *(Regime $\ge 2$ — Rest Core)*: $\mathcal{R}_{\ge 2}(A_T)$ has size $\sum_{w=2}^k \binom{|U_{\mathrm{free}}(A_T)|}{k-w} M_w(A_{\mathrm{rest}}(A_T))$.
   In particular, $A \cap \Lambda_k^{(0)}(W_T)$ contains a full $\binom{r}{k}$-subcube ($r = |U_{\mathrm{free}}(A_T)| \ge k$) inside $\mathcal{R}_0(A_T)$ if and only if $0 \in A_T$ ($A_T \cap \Lambda_0 \neq \emptyset$).

2. **Multi-Epoch Phantom-Resetting Free-Cone Subcube Cascade (`S3181`, `S3182`)**: Suppose at epoch $e \ge 1$ a residual Dicke decomposition on $\mathbb{F}_2^{n_e}$ contains a stabilizer term $|\psi_{t_e}\rangle$ whose flat $A_{t_e}$ has a free cone $U_e \subseteq U_{\mathrm{free}}(A_{t_e})$ of size $r_e = |U_e| \ge k+1$ with $0 \in A_{\mathrm{rest}}(A_{t_e})$ and zero overlap from all other surviving terms on $\binom{U_e}{k}$. Restricting to the $r_e$-qubit subcube $W_{U_e} := \{x \in \mathbb{F}_2^{n_e} : x|_{[n_e] \setminus U_e} = 0\} \cong \mathbb{F}_2^{r_e}$ projects $|D_k^{n_e}\rangle$ onto $|D_k^{r_e}\rangle$ and collapses $|\psi_{t_e}\rangle$ to a single full-support product state $|\phi_e\rangle = \bigotimes_{i \in U_e} |u_i\rangle$ on $\mathbb{F}_2^{r_e}$, resetting all phantom weights outside $W_{U_e}$ to zero and reducing the residual stabilizer rank by at least $1$ per epoch.

3. **Universal $\mathbb{Z}_4$-Quadratic Reconstruction on $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ (`S2724`, `S3184`)**: Let $|\psi\rangle = 2^{-d/2}\sum_{u \in \mathbb{F}_2^d} i^{L(u) + 2Q(u)}|u\rangle$ ($L(u) = \sum_{a=1}^d \ell_a u_a \pmod 4$, $Q(u) = \sum_{1 \le a < b \le d} q_{a,b} u_a u_b \pmod 2$) be any $d$-qubit full-support stabilizer state on $\mathbb{F}_2^d$. Its amplitudes on the three lowest Hamming layers $\Lambda_0 \cup \Lambda_1 \cup \Lambda_2$ uniquely determine all parameters $(\ell_a)_{a=1}^d$ and $(q_{a,b})_{1 \le a < b \le d}$, and the entire state conforms to the closed-form identity
   $$
   \frac{\psi(u)}{\psi(0)} = \prod_{a \in \operatorname{supp}(u)} \frac{\psi(e_a)}{\psi(0)} \prod_{\substack{a,b \in \operatorname{supp}(u) \\ a < b}} \left(\frac{\psi(e_a+e_b)\,\psi(0)}{\psi(e_a)\,\psi(e_b)}\right) \qquad \forall u \in \mathbb{F}_2^d.
   $$

4. **Universal Odd-$k$ Directional Star Reconstruction on $\Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1}$ and $k=7$ 35-Way Weight-3 Pinning (`S2725`, `S3184`, `S3187`)**: Let $k \ge 3$ be odd, let $C_\alpha = \{j_1,j_2\}$ be a hull swap pair of size $2$ with even-weight shift $v_\alpha = e_{j_1} + e_{j_2} \in W^{(k)}(A)$, and let $U \subseteq [n] \setminus C_\alpha$ be a coordinate block of size $r = |U| \ge k+1$ on which $A^{(k)}$ realizes all odd weights $\Lambda_{\mathrm{odd}}(\mathbb{F}_2^r)$ paired with $x|_{C_\alpha} = (1,1)$ on $\Lambda_{\le k}$ and $x|_{C_\alpha} = (0,0)$ on $\Lambda_{k+1}$. Defining the directional difference ratio $\Delta_{v_\alpha}(u) := \psi(u + v_\alpha)/\psi(u) \in \{\pm 1\}$ on the affine subcube $\mathbb{F}_2^r$, one has
   $$
   \Delta_{v_\alpha}(u) = \Delta_{v_\alpha}(0) \prod_{a \in \operatorname{supp}(u)} \frac{\Delta_{v_\alpha}(e_a)}{\Delta_{v_\alpha}(0)} \qquad \forall u \in \mathbb{F}_2^r.
   $$
   Since $k+1$ is even, for every $(k+1)$-subset $S \in \binom{U}{k+1}$ and every partition $S = \{a_1,b_1\} \sqcup \dots \sqcup \{a_{(k+1)/2}, b_{(k+1)/2}\}$ into $(k+1)/2$ disjoint pairs,
   $$
   \Delta_{v_\alpha}(\mathbf{1}_S) = \prod_{m=1}^{(k+1)/2} \left( \Delta_{v_\alpha}(e_{a_m} + e_{b_m})\,\Delta_{v_\alpha}(0) \right).
   $$
   In particular, for $k=7$ ($k+1=8$) and any 7-element subset $S_7 \in \binom{U}{7}$, all $\binom{7}{3} = 35$ partitions $S_7 = T_3 \sqcup R_4$ ($|T_3|=3$, $|R_4|=4$) simultaneously pin $\Delta_{v_\alpha}(\mathbf{1}_{T_3}) = \Delta_{v_\alpha}(\mathbf{1}_{S_7})\,\Delta_{v_\alpha}(\mathbf{1}_{R_4})\,\Delta_{v_\alpha}(0)$ from layers $\Lambda_1$, $\Lambda_2$, and $\Lambda_8$.

## Proof

Full self-contained proofs of all four parts are given in Section 6 (Theorems 6.1 and 6.4, Proposition 6.2, and Lemma 6.3) of [`writeup/dicke_hull_codes_and_sunflowers.tex`](../../../writeup/dicke_hull_codes_and_sunflowers.tex), synthesizing `S2724`, `S2725`, `S2740`–`S2742`, `S2820`, `S2821`, `S3040`–`S3044`, `S3181`, `S3182`, `S3184`, and `S3187`.

## Notes

- Compiled in Round 32 (`krypton`) by Agent 12 as Pillar 6 (Section 6) of `writeup/dicke_hull_codes_and_sunflowers.tex`.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): pairing identity off by a factor $\Delta_v(0)$; parts 1, 3 correct

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: no successor; parts 1, 3 are S2722(1), S2740(1); part 4 is S3041; part 2 unproved.
