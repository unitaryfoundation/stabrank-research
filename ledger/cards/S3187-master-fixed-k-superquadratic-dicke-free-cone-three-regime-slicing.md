---
id: S3187
aliases: [S3187]
kind: theorem
title: Master fixed-k super-quadratic Dicke reduction via free-cone and three-regime slicing
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S2422, S2620, S2622, S2720, S2722, S2745, S2882, S2883, S2886, S3180, S3181, S3182, S3183, S3184, S3186]
assumes: []
concludes: []
related: [S0023, S0045, S2149]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-8]
referees: []
tags: [Dicke, round31, subcube-self-reduction, three-regime-slicing, super-quadratic, conditional-transfer]
superseded_by: S4047
statement_sha: dc987fa3a9ff1af3
---

## Statement

Fix $k \in \{3, 5, 7\}$, an arbitrary depth integer $R \ge 1$, and a constant $\delta_0 \in (0, 1/2)$. Let $\sum_{l=1}^M c_l |\psi_l\rangle = |D^n_k\rangle$ be an $M$-term stabilizer decomposition on $n$ qubits.

1. **Automatic Terminal Free-Cone Elimination via Adaptive Ratio Cascade:** Run the multi-epoch phantom-resetting free-cone subcube cascade (`S3184`) with $t = 1$ (single-subflat steps) and adaptive ratio parameter
   $$
   \alpha := \left(\frac{3 \delta_0}{M}\right)^{1/k}.
   $$
   Whenever $M \le 3\delta_0 (n / k)^{k / (R+1)}$, the cascade terminates at a step $r \le R$ on an active coordinate subcube $\mathcal{Q}_r \cong \mathbb{F}_2^{n_r}$ of dimension
   $$
   n_r \ge \alpha^r n \ge \left(\frac{3\delta_0}{M}\right)^{R/k} n \ge k
   $$
   on which all full-support pieces $F_{\mathrm{full}}(\mathcal{Q}_r)$ have been eliminated up to an affine-linear zero-sum phantom defect (`S2622`), and every surviving proper origin-containing subflat $l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)$ satisfies $s_0^{\mathcal{Q}_r}(W_l) < \alpha n_r$. Consequently, by `S3182`(3), the **entire Regime I (pure free-cone) overlap** on $\mathcal{Q}_r$ is unconditionally bounded by
   $$
   \big|\mathrm{Ov}_3^{\mathrm{cone}}\big(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)\big)\big| \le \frac{1}{3} \sum_{l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)} \binom{s_0^{\mathcal{Q}_r}(W_l)}{k} \le \frac{M}{3} \alpha^k \binom{n_r}{k} = \delta_0 \binom{n_r}{k}.
   $$
   Notice that $\binom{M}{3}$ does **not** appear in this free-cone bound: only a linear factor $M/3$ appears, yielding an $(R+1)/k$ exponent scaling rather than $(3R+1)/k$.

2. **Exact Reduction of $\chi(D^n_k)$ to Terminal Non-Free Overlap ($\mathrm{Ov}_3^{(1)} \sqcup \mathrm{Ov}_3^{(\ge 2)}$):** If at the terminal subcube $\mathcal{Q}_r \cong \mathbb{F}_2^{n_r}$ the non-free overlap volume (Regime II shifted-cone plus Regime III weight-$\ge 2$ rest) satisfies
   $$
   \big|\mathrm{Ov}_3^{(1)}\big(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)\big)\big| + \big|\mathrm{Ov}_3^{(\ge 2)}\big(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)\big)\big| \le (1 - 2\delta_0) \binom{n_r}{k},
   $$
   then at least $\delta_0 \binom{n_r}{k}$ weight-$k$ vertices of $\mathcal{Q}_r$ have proper-subflat coverage multiplicity $\le 2$ (and hence total coverage multiplicity $\le |F_{\mathrm{full}}(\mathcal{Q}_r)| + 2$). Feeding this deficit into the Hub-Elimination / Coverage Deficit Engine (`S3115` / `S2886`) forces
   $$
   M = \Omega_{k, R, \delta_0}\!\left( \left(\frac{n}{\log n}\right)^{\frac{k}{R+1}} \right).
   $$
   In particular:
   - For $R = 0$ (no subcube descent needed to control the non-free rest), this gives the degree-$k$ polynomial scaling $\chi(D^n_k) = \Omega_k((n / \log n)^k)$ ($\tilde{\Omega}(n^3)$ for $k=3$, $\tilde{\Omega}(n^5)$ for $k=5$, $\tilde{\Omega}(n^7)$ for $k=7$).
   - Even if $R = 1$ subcube descent is needed for $k \in \{5, 7\}$, this already yields **super-quadratic** bounds $\chi(D^n_5) = \Omega((n/\log n)^{5/2}) = \tilde{\Omega}(n^{2.5})$ and $\chi(D^n_7) = \Omega((n/\log n)^{7/2}) = \tilde{\Omega}(n^{3.5})$.

## Proof Sketch

Full proof in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` (`#sec-8`, Theorem 8.1). Run `S3184` with $t = 1$ and $\alpha = (3\delta_0 / M)^{1/k}$. At termination step $r \le R$, every $l \in F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r)$ has $s_0^{\mathcal{Q}_r}(W_l) < \alpha n_r$. Since $\binom{s_0}{k} \le (s_0 / n_r)^k \binom{n_r}{k} < \alpha^k \binom{n_r}{k}$ for $s_0 < \alpha n_r$, `S3182`(3) gives $|\mathrm{Ov}_3^{\mathrm{cone}}| \le \frac{M}{3} \alpha^k \binom{n_r}{k} = \delta_0 \binom{n_r}{k}$. Combining this with the Regime II + III bound $(1 - 2\delta_0)\binom{n_r}{k}$ via the exact partition $\mathrm{Ov}_3 = \mathrm{Ov}_3^{\mathrm{cone}} \sqcup \mathrm{Ov}_3^{(1)} \sqcup \mathrm{Ov}_3^{(\ge 2)}$ (`S3182`(1)) shows $|\mathrm{Ov}_3(F_{\mathrm{prop}}^{H_r}(\mathcal{Q}_r))| \le (1 - \delta_0)\binom{n_r}{k}$, leaving $\ge \delta_0 \binom{n_r}{k}$ weight-$k$ vertices of $\mathcal{Q}_r$ uncovered by $\ge 3$ proper subflats. Since $F_{\mathrm{full}}(\mathcal{Q}_r)$ is a zero-sum phantom cluster on those vertices after degree-$\le 2$ hub elimination (`S2622`), the residual weight-$k$ vertices cannot all be supported, forcing $M > 3\delta_0 (n / \Theta(\log n))^{k / (R+1)}$.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Overclaimed. Route Thm 8.1 assumes core-regularity and bounds the outside-layer shadow; the card drops both and adds termination at $r \le R$, which nothing proves. S3115 is not a card. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: carded route Thm 8.1(1),(2) with core-regularity and shadow term; "Terminates at $r \le R$" dropped as unproved; successors S4006, S4007.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: successor changes from S4007, refuted, to S4047.
