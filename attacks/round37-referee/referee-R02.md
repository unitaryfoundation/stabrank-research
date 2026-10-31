# Round 37 referee R02

Batch: S3884, S3889, S3891, S3892, S3893, S3894. Pointers: `attacks/round35-repair/W2-F-note.md` sections 2-5 (with section 1 where section 3 leans on it), `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` section 4. Each verdict was reached before any History section or referee file was read.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3884 | Correct | yes | $T_{u_j}$ lies in the parent's proper sector, so it is new at each step. A point of $\Delta_3$ lies in three proper pieces and every full piece, disjoint sets. Root excluded. |
| S3889 | Minor | yes | Block congruences, both $j_0$ cases and the closure on $\mathcal{Q}_R$ all check. Repairs: the rank-3 expansion cites refuted S0183 (use S4220's last clause), and the $j_0 \ge 1$ branch rests on Lemma 1.1, outside the listed pointers. |
| S3891 | Correct | yes | Second inequality of S3883 plus the hypothesis gives $\delta\binom nk \le (B_{\mathrm{tot}}+1)MD_k(T_*)$. Rate follows from $T_* \le k\log_2 n + O_k(1)$ and $B_{\mathrm{tot}}+1 \le 2n^{k-2-\epsilon_0}$. |
| S3892 | Correct | yes | S3887 with $s_{\mathrm{full}}^H \ge 0$ gives the undivided inequality. $M \ge 1$ gives the $|\mathcal{L}_{\mathrm{term}}|$ form, then the rate as in S3891. |
| S3893 | Correct | yes | S2880(3), $h$ subadditive, $h_S(7)=|S|$ on the layer, (SI) from S3885 on each $A_{12}$. Containment from $s_{\mathrm{deep}} \ge 2$. $1+B_1 \le M^2$ gives the rate. |
| S3894 | Correct | yes | S3883 with $B_{\mathrm{tot}}+1 \le (c+1)M^{3/2-\epsilon_0}$ gives $\delta\binom n5 \le (c+1)M^{5/2-\epsilon_0}D_5(T_*)$. Inversion gives exponent $10/(5-2\epsilon_0)$, constant uniform in $\epsilon_0$. |

## 2. Clauses that stand

Every card is Correct or Minor, so nothing to list.

## 3. `uses` corrections

- **S3884.** Listed, never invoked: S0001. Invoked, not listed: S3883, for the tree and $\Delta_3(F_u)$ only (it is in `related`). No theorem of S3883 is used, so this is notation. No cycle results.
- **S3889.** Add S4220 (rank-3 block expansion on $\mathcal{Q}_R$, branch $j_0 \ge 1$) and S4170 (part 1, the Gauss-sum valuation behind Lemma 1.1). Add S3881 if a card is wanted for the application paragraph of note section 1. All three are already in the `uses` chain through S3886, so effective status does not change. Add `attacks/round35-repair/W2-F-note.md#sec-1` to `proofs`. Listed, never invoked: S0001.
- **S3891, S3892.** Listed, not invoked by the proof of the sealed text: S2342 (only the note's remark that a normalized decomposition exists; the card assumes one) and S4090 (only the formula for $D_k$).
- **S3893.** Same remark for S2342 and S4090. S0047 is correctly listed (subadditivity is elementary; $h_S(k)=|S|$ on the layer is its monomial separation).
- **S3894.** Same remark for S2342 and S4090.

## 4. Notes

**S3884.** Base: $T_{u_1} \subseteq H_{\mathrm{deep}}$ and $F_{u_1} \subseteq A_l$ for $l \in T_{u_1}$, so $T_{u_1} \subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_1})$. No disjointness is needed at the root, and a piece with $A_l = \mathbb{F}_2^n$ in $T_{u_1}$ does no harm (even $F_{u_1} = \mathbb{F}_2^n$ is fine). Step $j \ge 2$: S3797 puts $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$ inside $H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F)$, and $F_{u_j} \subseteq F_{u_{j-1}}$ gives $F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_{j-1}}) \sqcup T_{u_j} \subseteq F_{\mathrm{full}}^{\mathrm{deep}}(F_{u_j})$. Non-root flats have dimension $> T_*$, so S3797 applies throughout. Inclusions: S3797 gives $\Delta_3(F_u) \subseteq \operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_u)) \setminus U_{\le T_*}(F_u)$ on $F_u$; adding the disjoint full sector gives $|T_{\mathrm{deep}}(x)| \ge s+3$. The second inclusion needs $\operatorname{Ov}_r$ to mean "at least $r$ pieces". That is the ledger's reading (S3766, route 37 section 4.2), though no card in `uses` states it.

**S3889, blocks.** Write $g_j = g_{\mathrm{full},\mathcal{Q}_j}^{\mathrm{deep}}$ and $\Delta g_j = \sum_{\Delta F_j} c_l\tau_l$. Phantom implies core-regular: $g_{j_0} = -g_{\mathrm{full},\mathcal{Q}_{j_0}}^{\mathrm{sh}} \in \varpi^{-e_{\mathrm{sh}}}R$. For $j > j_0$: if $j = 1$ then $\Delta g_1 = g_1$; if $j \ge 2$ then $j-1 \ge j_0$ and $j-1 \ge 1$, so $\Delta g_j = g_j - g_{j-1}$ on $\mathcal{Q}_j$ is congruent. The excluded case $j-1 = j_0 = 0$ would need $\mathcal{Q}_0$, which carries no hypothesis, and $\Delta F_1$ is defined so that it does not arise.

**S3889, $j_0 = 0$.** $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_R) = \bigsqcup_j \Delta F_j$ with $w_j = \mathcal{Q}_j$, and $\Delta\rho_j \le \Delta s_j$. S3886 applies as a black box.

**S3889, $j_0 \ge 1$.** S3886 is not a black box here: the block $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_{j_0})$ has unbounded rank. I checked the direct argument. Off $W = U_{\le T_*}(\mathcal{Q}_R) \cup \Delta_3$ every piece through $x$ is high with $\dim(A_l \cap \mathcal{Q}_R) > T_*$. The set $F_{\mathrm{full}}^H(\mathcal{Q}_{j_0})$ sums to $0$ on $\mathcal{Q}_R$. What is left of the full sector is shallow pieces in $F_{\mathrm{full}}^{H}(\mathcal{Q}_R) \setminus F_{\mathrm{full}}^{H}(\mathcal{Q}_{j_0})$ (kind (A)) and exactly $\bigsqcup_{j > j_0}\Delta F_j$. Each block expands in kind (A) pieces: for span dimension $\le 2$ by two ratio values, $v(\zeta-\zeta') \le 2$; for dimension $3$ by S4220, on rays of codimension $\le 2$, using $n_R \ge T_*+3$. Also $g_{\mathrm{full},\mathcal{Q}_R}^{\mathrm{deep}} = g_{j_0} + \sum_{j>j_0}\Delta g_j$ is congruent, so S2880 transfers to the proper web. I redid the transfer pointwise: no 1-cells; 2-cells have equal $e$, and for $e \ge e_{\mathrm{sh}}+3$ they are anti-aligned because $\tau_1+\tau_2 \in \varpi^3 R$ forces $0$ in $\mu_4$. Lemma 1.1 then gives (SI). The empty phantom $F_{\mathrm{full}}^H(\mathcal{Q}_{j_0}) = \emptyset$ passes through the same argument, so S4119's $s \ge 1$ is not needed.

**S3889, repairs.** (1) Note section 3 cites S0183, now refuted. Its false part is the list of exchange outcomes; S4220's last clause gives exactly the codimension $\le 2$ rays used. (2) $|\mathcal{Q}_R \cap \Lambda_k| = \binom{n_R}{k}$ needs $\mathcal{Q}_R = \mathbb{F}_2^S \times \{0\}$. That is the ledger's meaning of "coordinate subcube" (S2884, S3744, S3991, S4045), but S3889 does not restate it: a shifted cube with $w$ ones fixed would give $\binom{n_R}{k-w}$ on the left of (SI).

**S3891.** S3883 second inequality, then subtract $(1-\delta)\binom nk$. Rate: $a_N \le k\log_2 n + 1$, so $T_* \le k\log_2 n + O_k(1)$ and $D_k(T_*) \le (T_*+1)^k = O_k((\log n)^k)$; $\binom nk \ge (n/k)^k$. The bound $\epsilon_0 \le k-2$ is what makes $B_{\mathrm{tot}}+1 \le 2n^{k-2-\epsilon_0}$ hold at $B_{\mathrm{tot}} = 0$. I rechecked the S3883 recursion on the tree; only $\Delta_3^{\mathrm{in}} \setminus \Delta_{3,\mathrm{rem}}^{\mathrm{in}} \subseteq \bigcup_{v}(F_v \cap \Lambda_k)$ is used, not $F_v \subseteq F_u$.

**S3892.** $M - s_{\mathrm{full}}^H(F_v) \le M$ in S3887 and the hypothesis on the $h$ sum give the display. $M \ge 1$ since $\mathbf{1}_{\Lambda_k} \ne 0$, so $|\mathcal{L}_{\mathrm{lo}}| + M|\mathcal{L}_{\mathrm{reg}}| \le M|\mathcal{L}_{\mathrm{term}}|$. The range $\epsilon_0 \le k-2$ is harmless here; the proof does not need it.

**S3893.** The tree is root plus one leaf per pair. $h_{\Delta_3(H_{\mathrm{deep}})}(7) \le |\Delta_3^{\mathrm{in}}| + h_{\Delta_3^{\mathrm{out}}}(7)$; $|\Delta_3^{\mathrm{in}}| \le |\Delta_{3,\mathrm{rem}}^{\mathrm{in}}| + \sum|A_{12} \cap \Lambda_7|$; (SI) on each $A_{12}$ by S3885; $|L|, |L(A_{12})| \le M$. Containment: $l_1 \ne l_2$ lie in $F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})$, so $s_{\mathrm{deep}} \ge 2$ in the second display of S3885, then $\operatorname{Ov}_{s+3} \subseteq \operatorname{Ov}_5$. Rate: $1 + \binom M2 \le M^2$ at all $M \ge 1$, so $M^3 \ge \delta\binom n7/D_7(T_*)$, and $7/3 > 2.33$ absorbs the logarithm.

**S3894.** With $\theta = 1/(5/2-\epsilon_0) \in [2/5, 1]$: $M \ge \kappa^\theta (n/\log n)^{5\theta}$ with $\kappa = \kappa(\delta, c) > 0$ and $\kappa^\theta \ge \min(\kappa, \kappa^{2/5})$. So the implied constant really depends only on $\delta, c$, as sealed. $5\theta = 10/(5-2\epsilon_0)$. At $\epsilon_0 = 3/2$ this reduces to $B_{\mathrm{tot}} \le c$ and exponent $5$, consistent with S3883 directly.

## 5. Flags outside the batch

- `attacks/round35-repair/W2-F-note.md` sections 1 and 3 still cite S0183 (refuted); the text should read S4220. S3881 and S3886 already list S4220 in `uses`.
- The sealed text of S3891-S3894 cites S2420 (refuted) for $D_k$. Only the formula is used, and S0041 and S4090 carry it; S2420 is not in any `uses` here, so there is no taint.
- $\operatorname{Ov}_r$ is not defined on S2880, S3797 or S0041. Explicit definitions are on S2243 ($r=3$), S3766 and S3870, none of them in the `uses` of this batch's cards.
- "Coordinate subcube" means $\mathbb{F}_2^S \times \{0\}$ across the ledger, but no definition card states it.
- S2342(1) as sealed normalizes $l \in H_{\mathrm{deep}}$ only, while S2880 and the note treat all coefficients as normalized. The same argument covers every $l$.
