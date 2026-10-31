# Referee R07 (round 37)

Date 2026-10-31. Cards S3991, S3994, S3996, S4003, S4005. Each verdict was formed from the Statement, the proof pointers and the `uses` cards up to their History lines; no referee file was opened and no History of a batch card was read.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3991 | Minor | yes | All four cases and exhaustiveness check. The route's B1 cites refuted S2884; the sealed B1 is containment plus restriction, repaired in two lines. |
| S3994 | Correct | yes | Regime II slices and the double counts for $t = 1$, $2 \le t \le \mu$ and $\mathcal{A}^{(1)}_\mu$ check; Regime III follows from the meet law with $l_1, l_2$. |
| S3996 | Correct | yes | Support bound on $E_0$, count $\le M 2^{d_{\mathrm{cut}}(|T'|+1)}$, $d_{\mathrm{cut}}(m) - d_{\mathrm{cut}}(m+1)$ identity, and caps all check; the Description's proof gives $\dim E_0 \le d_{\mathrm{cut}}(|T'|) - 2$. |
| S4003 | Correct | yes | Direct computation of $\overline{\tau} g\tau$ on $\{0_J\} \times \mathbb{F}_2^{S \setminus J}$ gives $\eta(-1)^{\alpha \cdot z}$; all four cases, including factors, check. |
| S4005 | Correct | yes | Clauses (1), (2) are arithmetic on [[S3180]](2); the transfer to [[S4001]], [[S4002]] holds, with $s_0 \ge k + 2$ forced by each hypothesis. |

## Clauses that stand

Not applicable: every card is Correct or Minor with "yes".

## `uses` corrections

- S3991: none. The route's citation of [[S2884]] for B1 should stay out of `uses`, as it does (that card is refuted and not needed).
- S3994: add [[S2560]]. Regime III picks $l_j$ with $i_j \notin C_0^{\mathcal{Q}}(W_{l_j})$, which is the meet law $C_0^{\mathcal{Q}}(W_T) = \bigcap_l C_0^{\mathcal{Q}}(W_l)$ at coordinate level; [[S3992]] states it only slice-wise.
- S3996: none.
- S4003: [[S0041]] is listed but never invoked. The phase is written out in the Statement and no layer appears.
- S4005: none.

## Notes

**S3991.** Exhaustive: $s_0' \le s_1 - 1$ is B3i; else $0 \in W$ is B1; else [[S2721]](1) gives $w_{\min}^{\mathcal{Q}}(W) \ge 1$, so B2 or B3ii. Repair of B1, replacing the route's appeal to [[S2884]]: $0 \in W$ and $e_i \in \mathrm{dir}(W)$ for $i \in C_0^{\mathcal{Q}}(W)$ give $\mathcal{Q}' \subseteq W \subseteq A_{l'}$, and $\mathcal{Q}' \subseteq \mathcal{Q} \subseteq A_l$ for $l \in \mathcal{F}$. Restricting the identity to $\mathcal{Q}'$ gives $\mathbf{1}_{\Lambda_k^{s_0'}}$ since $\mathcal{Q}'$ has zeros off $C_0^{\mathcal{Q}}(W)$. B2: $i_* \notin C_0^{\mathcal{Q}}(W)$, else $0 = e_{i_*} + e_{i_*} \in W$; so $|e_{i_*} + z| = 1 + |z|$. The last display, which the route does not derive: deleting $\mathcal{F}'$ leaves at most $M - |\mathcal{F}'|$ stabilizer vectors summing to $\mathbf{1}_{\Lambda_{k-1}^{s_0'}} \ne 0$, and $\mathcal{F}' \supseteq \mathcal{F} \sqcup \{l'\}$ with $l' \notin \mathcal{F}$. B3i: [[S3180]](2), and the second line of [[S2722]](2) with $\binom{s_0'}{k} \le \binom{s_1 - 1}{k}$. B3ii: first line of [[S2722]](2) with $s_1(W) = 0$ by [[S2721]](1). I rechecked the Vandermonde step and $s_1 \le s_{\max}$ behind those lines. Edge case $\dim W = 0$ is covered: $s_0' = 0 < s_1$, so B3i applies.

**S3994.** Let $T_y = T_{\mathcal{F}}(y)$ and $y = e_{i_*} + z$ with $z$ free for $W_{T_y}$. Then $e_{i_*} = y + z \in W_{T_y}$, so every $l \in T_y$ has a weight-one point, giving $T_y \cap K^{(\ge 2)} = \emptyset$. If $T_y \subseteq K^{(0)}$ then $e_{i_*} \in \mathrm{dir}(W_{T_y})$, contradiction; so some $l_* \in K^{(1)}$. For any $T' \ni l_*$ in $T_y$: $0 \notin W_{T'}$, $e_{i_*} \in W_{T'}$, so $i_* \notin C_0^{\mathcal{Q}}(W_{T'})$, while $\mathrm{supp}(z) \subseteq C_0^{\mathcal{Q}}(W_{T_y}) \subseteq C_0^{\mathcal{Q}}(W_{T'})$. Hence $y \in \Lambda_k^{(1)}(W_{T'})$ and $T' \in \mathcal{T}_t^{(1)}(K)$. Fixing $l_*(y)$ gives at least $\binom{\mu - 1}{t - 1}$ pairs per $y$, and each slice has size exactly $B(W_{T'})$ by [[S2722]](1). The $t = 1$ term and the $\mathcal{A}^{(1)}_\mu$ term are the same argument at $T' = \{l_*\}$ and $T' = T_y$. Regime III: if $l_1 = l_2$ any $\mu$-subset through $l_1$ works; $W_{T'} \ne \emptyset$ as it contains $y$. $R_k^{\mathcal{Q}} \ge 0$ and $B \ge 0$, so the larger family $\mathcal{A}_\mu$ (not restricted to $\Lambda_k$) only weakens the bound. Spot check: $k = 2$, $s_0 = 3$, $\mu = 2$, $W_1 = \{y_3 = 1\}$, $W_2 = \{y_1 + y_3 = 1\}$: the shift regime is $\{011\}$ and the three terms are $4, 1, 1$.

**S3996.** Partition $\mathcal{A}(\mathcal{Q}) = L \sqcup F_{\mathrm{full}}^H \sqcup H_{\mathrm{prop}}$ is exhaustive since $s_0 > T_*$, so $h(y_0) = 1$. Off $\{y_0\} \cup U \cup \bigcup_{l''} W_{l''}$, a point of $E_0$ has weight $> k$ and $h = 0$. Points of $l''$ with $E_0 \cap W_{l''} \subseteq U$ are charged to $U$. Step to $M$: $d' := d_{\mathrm{cut}}(|T'| + 1) \ge T_*$ and $1 + |L(\mathcal{Q})| + |H_{\mathrm{prop}} \setminus T'| \le M$ because $|T'| \ge 1$. Then $\dim E_0 \le d' + \psi_*(r_{\mathrm{eff}} + |T'|) + \log_2 M = d_{\mathrm{cut}}(|T'|) - 2 - (\lceil \log_2 M \rceil - \log_2 M)$. Caps: [[S3995]](2) gives $s_0^{\mathcal{Q}} + d_{\mathrm{pair}}^{\mathcal{Q}} \le \dim E_0 + k$; $W_{T'}$ is proper so $s_{\max}^{\mathcal{Q}} \le d_{\mathrm{pair}}^{\mathcal{Q}} + 1$. Layer bound: second line of [[S2722]](2). If $r = 0$, $g$ is the empty sum and $r_{\mathrm{eff}} = 0$; the proof is unchanged. The support bound for $\tau_l|_{E_0}$ is [[S2620]](3) or [[S2303]](2) after parametrizing $E_0$, with constants absorbed in coefficients; if $\psi_*$ exceeds $\dim E_0$ it is trivial. The route's citation of deprecated [[S3181]] is replaced by these two cards in the Description, so nothing rests on it.

**S4003.** $\overline{\tau(y)}\,\tau(y + a) = i^{\lambda \cdot a}(-1)^{\sum_r \lambda_r a_r y_r}(-1)^{q(y + a) + q(y)}$ with $\omega$ cancelled; the Pauli adds $\varepsilon\, i^{a \cdot u}(-1)^{u \cdot a}(-1)^{u \cdot y}$. The last exponent is affine for $\deg q \le 2$, so the product is $\eta(-1)^{\alpha \cdot z}$ with $\eta \in \mu_4$. Case 3 at bit 1: $(1 - \eta)\eta = \eta + 1$ since $\eta^2 = -1$. Case 4: on $\alpha \cdot z = b$, $\eta(-1)^b = -\eta^2 = -1$. The cases are exhaustive. If $J = S$ then $\alpha$ is empty, so $\alpha = 0$.

**S4005.** (1): the quotient is $\ge \ell + k + 1 + 1/(2^c - 1) > \ell + k + 1$. (2): it is $\ge k + 1/(2^c - 1) > k$. Transfer: under (2), $s_0 \ge s_1 + (2^c - 1)k \ge 2k \ge k + 2$; under (1), $s_0 \ge s_1 + (2^c - 1)(\ell + k + 1) \ge 2k + 1$. The class is a single non-zero column class, and for [[S4002]] take $l_1 = l'$. Nothing else in those hypotheses is needed.

## Flags outside the batch

- [[S2560]] assumes $1 \le d \le n$, while [[S3180]], [[S3991]] apply its invariants at $\dim W = 0$. The proof is unchanged there.
- [[S2882]], [[S3020]] build $s \ge 1$ into the partition, while [[S3995]], [[S3996]] read it at possibly empty $F_{\mathrm{full}}^H(\mathcal{Q})$. Harmless at $r = 0$, but the setting is not stated.
- Route 45, Theorem 2.1 proof, cites refuted [[S2884]] for B1. Other users of that route step should check they need only the containment.
