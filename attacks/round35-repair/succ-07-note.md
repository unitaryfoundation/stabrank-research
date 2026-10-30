# succ-07 note: proofs for S3700-S3708 and counterexamples for S3384, S3367, S3386, S3387

Date 2026-10-30. Agent succ-07, round 35. Throughout $\varpi = 1 + i$, $R = \mathbb{Z}_{(2)}[i]$, $2 = -i\varpi^2$, $\mu_4 \subseteq R^\times$, and every element of $R^\times$ is $\equiv 1 \pmod{\varpi}$. Cards outrank this file.

## 0. Realization lemma: local data embed in genuine decompositions {#sec-0}

The review quotes local arithmetic for S3384. The sealed statements quantify over exact decompositions, so here is the embedding that makes each local datum a true counterexample.

**Lemma 0.** Let $k \ge 1$, $T_* \ge k$, $n \ge 2k + T_* + 1$. Let $(c_l, \omega_l)_{l \in S}$ be finitely many pairs with $c_l \ne 0$, $\omega_l \in \mu_4$ and $\sum_{l \in S} c_l\omega_l = 1$. Let $T$ be either $\{b\}$ with $c_b = 1$, or $\{b_1, b_2\}$ with $c_{b_1} = \varpi^{-3} + 1$, $c_{b_2} = \varpi^{-3}$. Then $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ has an exact decomposition with $H = T \sqcup S$, all other pieces being single points, a point $x_0 \in \Lambda_k$ with $T_H(x_0) = T$, $x_0 \notin U_{\le T_*}$, a point $y \in \Lambda_k$ with $T_H(y) = S$, $y \notin U_{\le T_*}$, and, for $T' := T \sqcup S$, $g_T^H \equiv -1$ and $g_{T'}^H \equiv 0$ on $A_{T'}$.

*Proof.* Put $x_0 := \mathbf{1}_{\{1,\dots,k\}}$, $y := \mathbf{1}_{\{k+1,\dots,2k\}}$, and $W := \mathrm{span}(e_j : 2k < j \le 2k + T_* + 1)$, so $x_0, y, x_0 + y \notin W$. Put $B := W \cup (x_0 + W)$ and $A'' := W \cup (y + W)$, both of dimension $T_* + 2$, so $B \cap A'' = W$. Let $\rho : B \to \{\pm 1\}$ be the affine character with $\rho = -1$ on $W$ and $\rho = 1$ on $x_0 + W$. Give the pieces of $T$ the flat $B$, with $\tau_b = \rho$, respectively $\tau_{b_1} = \rho$, $\tau_{b_2} = -\rho$; in both cases $g_T^H = \rho$ on $B$. Give the pieces of $S$ the flat $A''$ with constant phases $\omega_l$, so $g_S^H \equiv 1$ on $A''$. For each $z$ with $w_z := \mathbf{1}_{\Lambda_k}(z) - \rho(z)\mathbf{1}_B(z) - \mathbf{1}_{A''}(z) \ne 0$ add the point piece $w_z \mathbf{1}_{\{z\}}$. The sum is $\mathbf{1}_{\Lambda_k}$. Since $x_0 \in B \setminus A''$ with $\rho(x_0) = 1$, $w_{x_0} = 0$; since $y \in A'' \setminus B$, $w_y = 0$. Point pieces are low because $T_* \ge 0$, and the flats $B, A''$ are high. Finally $A_{T'} = W$, where $g_T^H = -1$ and $g_{T'}^H = -1 + 1 = 0$. $\square$

So $x_0 \in \Omega_T^\circ$, $T$ is an active cell, $T'$ is a phantom cluster on $A_{T'} = W$, and $P_T^{\in \mu_4} \equiv P_T^{\in R^\times} \equiv 1$ on $A_{T'}$, whatever $S$ is. Every $S$ below has its deep pieces $\varpi^3$-normalized.

**Instances.** In each, check $\sum c_l\omega_l = 1$ using $2 = -i\varpi^2$ and $(1 + i) = \varpi$.

| tag | what it refutes | $(c_l)$ | $(\omega_l)$ | check |
|---|---|---|---|---|
| E1 | S3384(2), gap 2, $e' = (5,5,3)$ | $\varpi^{-5}, \varpi^{-5}, \varpi^{-3} + 1$ | $-i, -i, 1$ | $-2i\varpi^{-5} = -\varpi^{-3}$ |
| E2 | S3384(2), gap 1, $e' = (4,4,3)$ | $\varpi^{-4} + \varpi^{-1}$ twice, $\varpi^{-3}$ | $1, i, -1$ | $\varpi(\varpi^{-4} + \varpi^{-1}) - \varpi^{-3} = 1$ |
| E3 | S3384(1), $e' \ge 4$, $r_1 \equiv r_2$ | $\varpi^{-e'} + 1, \varpi^{-e'}$ | $1, -1$ | $r_1 = \varpi^{e'-3}$, $r_2 = 0$ |
| E4 | S3384(1), same component | $\varpi^{-3} + 1, \varpi^{-3}$ | $1, -1$ | see below |
| E6 | hypothesis of S3701 is needed | $\varpi^{-6} + \varpi^{-3}, \varpi^{-6}, \varpi^{-3} + 1$ | $-1, 1, 1$ | gap 3, $v(c_1 - c_2) = -3 = -e_3$ |

E1 and E2 satisfy every hypothesis of the second bullet of S3384(2): $e'_1 = e'_2 > e'_3 \ge 3$, $e'_1 \ge 3$, $c_{l'_1} = c_{l'_2}$. So that bullet is false at gaps 1 and 2, and E1 is the review's example.

E3 refutes the clause "$e' \ge 4$ and $r'_1 \equiv r'_2 \pmod{\varpi}$" at every $e' \ge 4$, not only $e' = 4$: $v_\varpi(c_{l'_1} - c_{l'_2}) = 3 - e' + v_\varpi(r'_1 - r'_2)$, which is $0$ as soon as $v_\varpi(r'_1 - r'_2) = e' - 3$.

E4 refutes a further sub-clause of S3384(1) that the review did not name: "whenever $l'_1, l'_2$ lie in the same connected component of $\widehat{\Gamma}_2^{\mathrm{deep}}$". Take $e_{\mathrm{sh}} = 0$ and $T = \{b\}$. Then $e_b = 0$, so $T_{\mathrm{deep}}(y) = S$ and $y \in C_{S}^{\mathrm{deep}} \setminus U_{\le T_*}$, which makes $\{l'_1, l'_2\}$ an edge of $\widehat{\Gamma}_2^{\mathrm{deep}}$ (S2880). Yet $c_{l'_1} - c_{l'_2} = 1$ and $P_T^{\in R^\times} \equiv 1$ on $A_{T'}$. S2880(1) only gives $c_{l'_1} - c_{l'_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, which does not exclude valuation $0$.

In all instances $H = T'$, so $T'$ is flat-closed in $H$; the failures are not an artefact of a non-closed $T'$.

## 1. Proof of S3700 (two-step, equal depth) {#sec-1}

Write $c_j := c_{l'_j} = \varpi^{-e}(1 + \varpi^3 r_j)$, $\tau_j := \tau_{l'_j}(x)$, $\omega := \overline{\tau_1}\tau_2 \in \mu_4$. Then $\varpi^{e}g_S^H(x) = \tau_1\big((1 + \omega) + \varpi^3(r_1 + \omega r_2)\big)$.

- $\omega = 1$: $v_\varpi(1 + \omega) = v_\varpi(2) = 2 < 3$, so $v_\varpi(g_S^H(x)) = 2 - e$.
- $\omega = \pm i$: $v_\varpi(1 \pm i) = 1 < 3$, so $v_\varpi(g_S^H(x)) = 1 - e$.
- $\omega = -1$: $g_S^H(x) = (c_1 - c_2)\tau_1$, and $c_1 - c_2 = \varpi^{3-e}(r_1 - r_2)$.

For $e \ge 3$ the first two values are at most $-1$, so $g_S^H(x) \notin R$. On $A_{T'}$ we have $g_T^H = -g_S^H$ and $-\mu_4 = \mu_4$, $-R^\times = R^\times$. If $c_1 - c_2 \notin \mu_4$ then $g_S^H(x) \notin \mu_4$ also at $\omega = -1$. If $v_\varpi(c_1 - c_2) \ne 0$, then $g_S^H(x) \notin R^\times$ at $\omega = -1$. Finally $v_\varpi(c_1 - c_2) = 3 - e + v_\varpi(r_1 - r_2)$, so $v_\varpi(c_1 - c_2) \ne 0 \iff v_\varpi(r_1 - r_2) \ne e - 3$. $\square$

The route's proof of the three valuations is correct; only its parenthetical list of sufficient conditions was wrong. At $e = 3$ the condition reads $r_1 \equiv r_2 \pmod{\varpi}$, which is presumably what was meant. At $e = 2$ the claim fails: $\omega = 1$ gives $v_\varpi(g_S^H(x)) = 0$.

## 2. Proof of S3701 (three-step, gap at least 3) {#sec-2}

Write $e_j := e_{l'_j}$, with $e_1 = e_2 \ge e_3 + 3$ and $e_3 \ge 1$, and $\omega := \overline{\tau_1}\tau_2$. Then $g_S^H(x) = \tau_1(c_1 + \omega c_2) + c_3\tau_3$.

- $\omega \in \{1, \pm i\}$: as in Section 1, $v_\varpi(c_1 + \omega c_2) \in \{2 - e_1, 1 - e_1\}$, so it is at most $2 - e_1 \le -1 - e_3 < -e_3$. Ultrametrically $v_\varpi(g_S^H(x)) \le 2 - e_1 \le -2$.
- $\omega = -1$: $g_S^H(x) = (c_1 - c_2)\tau_1 + c_3\tau_3$. By hypothesis $v_\varpi(c_1 - c_2) \ne -e_3$, so $v_\varpi(g_S^H(x)) = \min(v_\varpi(c_1 - c_2), -e_3) \le -e_3 \le -1$.

So $g_S^H(x) \notin R$ for every $x \in A_{T'}$, and $g_T^H = -g_S^H$ gives both vanishings. $\square$

Sharpness: gap 2 fails by E1, gap 1 by E2, and the hypothesis on $c_1 - c_2$ cannot be dropped by E6. For the record, where the sealed hypothesis $c_{l'_1} = c_{l'_2}$, $e_3 \ge 3$ fails to give immunity: with $r_1 := r_{l'_1}$, $r_3 := r_{l'_3}$, at gap 2 a unit requires $\omega = 1$, $\overline{\tau_1}\tau_3 = i$ and $v_\varpi(r_1 - r_3) = e_3 - 3$; at gap 1 it requires $\omega = \pm i$, a matching $\tau_3$ and again $v_\varpi(r_1 - r_3) = e_3 - 3$. This is why the route's $r = 0$ grid saw nothing: at $r_1 = r_3$ these points give $g_S^H = 0$, and the script's $(5,5,3)$ row passes.

## 3. Proof of S3702 (Branch-A mismatch) {#sec-3}

This is clause (3) of S3384, true as sealed. Let $x \in F_*(T,a)$ with $\hat{q}_{12}(x) = 1$. By S3381(1), $v_\varpi(\Sigma_T(x)) = -e_1$, so $v_\varpi(2\Sigma_T(x)) = 2 - e_1 \le -1$. By S3380, $\overline{\tau_{l_1}(x)}g_T^H(x) = \eta_0 - 2\Sigma_T(x)$ with $\eta_0 \in \mu_4$, hence $v_\varpi(g_T^H(x)) = 2 - e_1$.

If moreover $x \in A_{T'}$ with $g_{T'}^H \equiv 0$, then $g_S^H(x) = -g_T^H(x)$ has valuation $2 - e_1$, a finite number. So the three emptiness cases follow:

- $g_S^H \equiv 0$ on $A_{T'}$: the valuation would be $+\infty$.
- $\max_{l' \in S} e_{l'} \le e_1 - 3$: every term has valuation at least $3 - e_1 > 2 - e_1$.
- $|S_{\max}|$ odd, with top depth $e_{\max}$: $\varpi^{e_{\max}}g_S^H(x) \equiv |S_{\max}| \equiv 1 \pmod{\varpi}$, since each term of the top shell is a unit times a phase, so $v_\varpi(g_S^H(x)) = -e_{\max}$, which differs from $2 - e_1$ when $e_{\max} \ne e_1 - 2$. $\square$

## 4. Proofs of S3703, S3704, S3705 (route 06 Theorem 2.1 repaired) {#sec-4}

**S3703.** Each $x_i$ with $i \in I_A$ lies in $A \cap \Lambda_k$, so $F_{I_A} := \mathrm{aff}\{x_i : i \in I_A\} \subseteq A^{(k)}$, and $F_{I_A} \subseteq F_p$ trivially. An affine combination is an odd sum, so $F_{I_A} = \iota(\mathrm{Odd}(\mathbb{F}_2^{I_A}))$, and $\tilde{\iota}$ injective gives $|F_{I_A}| = 2^{s_A - 1}$. The weight identity of S3360(1) gives weight $k + 2j(k-r)$ on combinations of $2j + 1$ petals, which is $k$ only at $j = 0$, and $k - r \ge 1$. $\square$

**S3704.** If $s_A = 0$ all terms are at least $0$ with $\dim\emptyset = -1$. If $s_A \ge 1$, S3703 gives $F_{I_A} \subseteq F_p \cap A^{(k)}$ with $\dim F_{I_A} = s_A - 1$. Since $F_p \cap A^{(k)}$ is contained in both $A \cap F_p$ and $A^{(k)}$, the chain follows. $\square$

The sealed link $\dim(A \cap F_p) \le \dim A^{(k)}$ is false: for $p \ge 3$ and $A = \{x_1, x_1 + x_2 + x_3\}$ one has $A \subseteq F_p$, so $\dim(A \cap F_p) = 1$, while $x_1 + x_2 + x_3$ has weight $k + 2(k - r) > k$, so $A^{(k)} = \{x_1\}$ has dimension $0$. Both ends of the sealed chain survive, and these are what S3362's last sentence and the callers need.

**S3705.** $\widetilde{W}_A \cap \mathbb{F}_2^{I_A}$ is a flat of $\mathbb{F}_2^{I_A}$ containing the $e_i$ ($i \in I_A$), so it contains $\mathrm{Odd}(\mathbb{F}_2^{I_A})$, a hyperplane of $\mathbb{F}_2^{I_A}$ when $s_A \ge 1$. So it equals $\mathrm{Odd}(\mathbb{F}_2^{I_A})$ or all of $\mathbb{F}_2^{I_A}$, and it is the latter iff it contains $0$, i.e. iff $\mathbf{1}_S = \tilde{\iota}(0) \in A$. $\square$

## 5. Proof of S3706 (route 06 Theorem 4.1(1) repaired) {#sec-5}

Let $x \in A_{T_0} \setminus U_{\le T_*}$ with $T_0 \subseteq H_{\mathrm{deep}}$ and $g_{T_0}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$. By S2240(1), $\sum_{l \in T_{\mathrm{deep}}(x)} c_l\tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Since $T_0 \subseteq T_{\mathrm{deep}}(x)$, subtraction gives $\sum_{l' \in T_{\mathrm{deep}}(x) \setminus T_0} c_{l'}\tau_{l'}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. If the index set were a singleton $\{l'\}$, the term would have valuation $v_\varpi(c_{l'}) \le -e_{\mathrm{sh}} - 1$, a contradiction. So $|T_{\mathrm{deep}}(x) \setminus T_0| \ne 1$. If $|T_{\mathrm{deep}}(x)| \ge |T_0| + 1$, the difference has size at least $1$, hence at least $2$. $\square$

**Why the sealed range fails.** The sealed S3367(1) takes $T_0 \subseteq H$, and the count $|T_{\mathrm{deep}}(x) \setminus T_0| \ge 2$ then no longer yields $|T_{\mathrm{deep}}(x)| \ge m_0 + 2$. Explicit failure at $m_0 = 1$, $e_{\mathrm{sh}} = 0$: let $B$ be a flat of dimension greater than $T_*$ containing a $3$-sunflower $\mathcal{X} \subseteq \Lambda_k$. Take the pieces $\mathbf{1}_B$ (call it $l_1$, $c_{l_1} = 1$), $\varpi^{-3}\mathbf{1}_B$ and $-\varpi^{-3}\mathbf{1}_B$ (phases $1$ and $-1$), plus point pieces correcting $\mathbf{1}_{\Lambda_k} - \mathbf{1}_B$ off $\Lambda_k \cap B$. With $T_0 = \{l_1\}$ the sum $g_{T_0}^{\mathrm{deep}}$ is empty, so the hypothesis of (1) holds. Every petal lies in $E^{\mathrm{deep}}(A_{T_0}, 2)$, in exactly two deep flats, so not in $\mathrm{Ov}_3(H_{\mathrm{deep}})$, against the sealed conclusion. A sunflower in $A_{T_0}$ also lies in $A_{T_0 \cap H_{\mathrm{deep}}}$, so restricting to deep hubs loses nothing.

## 6. Proofs of S3707, S3708 (route 06 Theorem 4.1(2),(3) repaired) {#sec-6}

The route derives these from S3366(2), which is `stated`: the review found that its use of S3365(2) needs $d' \ge \deg + \delta$, and that the Sinha-Lovitz branch of $\psi_*$ is not covered. The direct argument below uses the Reed-Muller branch only, so $\psi_*(m_0)$ becomes $D := 3(m_0 - 1)$. A hand computation gives $\psi_*(m) = 3(m-1)$ for all $m \le 131$, so nothing changes at $m_0 \in \{2, 3, 4\}$, the only values S3369 uses.

**S3707.** By S3703, $F_p \subseteq A_{T_0}$, and $\dim F_p = p - 1$. Let $P := \mathbf{1}_{g_{T_0}^H \ne 0}$ on $F_p$. It is non-zero, of degree $r \le D$ by S2620(1) with $\mathcal{S} = \mathbb{C} \setminus \{0\}$. From $p > T_* + D + \lceil\log_2 M\rceil + 3$ we get $p - 1 \ge r + 2$, so S3365(2) applies at $F' = F_p$, $s' = p \ge 3$, $\delta(s') = 2$. It gives a subflat $F'' \subseteq F_p$ of dimension $p - 3$ with $F'' \cap \Lambda_k = \emptyset$ and at least $2^{p - 3 - r}$ points $y$ with $g_{T_0}^H(y) \ne 0$. At such $y$, exactness reads $0 = g_{T_0}^H(y) + \sum_{l \notin T_0} c_l\tau_l(y)\mathbf{1}_{A_l}(y)$, so $y \in A_l$ for some $l \in [M] \setminus T_0$. By pigeonhole some $l^* \notin T_0$ has $|F'' \cap A_{l^*}| \ge 2^{p - 3 - r}/M$, so $\dim(F'' \cap A_{l^*}) \ge p - 3 - D - \lceil\log_2 M\rceil > T_*$. Hence $l^* \notin L$, i.e. $l^* \in H \setminus T_0$. $\square$

**S3708.** Suppose $E$ contains a $(B + 1)$-sunflower $\mathcal{X}$, and put $p := B + 1 \ge 4$. Then $p > T_* + D + \lceil\log_2 M\rceil + 3$ and $g_{T_0}^H|_{F_p} \not\equiv 0$, so S3707 gives $l^* \in H \setminus T_0$ with $\dim(F_p \cap A_{l^*}) \ge B + 1 - 3 - D - \lceil\log_2 M\rceil = \max(T_*, d) + 1 > d$. But $F_p \subseteq A_{T_0}^{(k)}$ by S3703, which contradicts the definition of $d$. So $E$ has no $(B+1)$-sunflower, and Erdos-Rado (as used in S3124(1)) gives $|E| \le k!\,B^k$. $\square$

## 7. Counterexamples for dependents {#sec-7}

**S3387, first sentence of clause (1).** Apply Lemma 0 with $T = \{b_1, b_2\}$, which lies in $H_{\mathrm{deep}}$ at $e_{\mathrm{sh}} = 0$, and $S$ from E1. Here $T$ is active, $T_{\mathrm{red}} = T$, $m = 2$, and $T' = T \sqcup S$ is a phantom superset meeting the hypotheses of S3384(2). For $l' \in S$ we have $\overline{T \cup \{l'\}}^H = T'$, and $P_T^{\in \mu_4} \equiv 1$ on $A_{T'}$, so $l' \in \mathcal{N}_{\mathrm{vis}}(T)$ as defined in S3164(3), and $A_{T'}$ contributes all its points to the support. The sealed clause says such supersets are completely excluded and contribute $0$ points.

**S3386, first sentence of clause (2) and its "Hence".** Take $k = 2$, $T_* \ge 2$, $x_1 = e_1 + e_2$, $x_2 = e_2 + e_3$, $x_3 = e_3 + e_4$, $x_4 = e_4 + e_1$, so $x_1 + x_2 + x_3 + x_4 = 0$. Let $B$ be a flat of dimension $T_* + 1$ containing these four points, $T = H = \{b\}$ with $c_b = 1$, $\tau_b \equiv 1$ on $B$, and let all other pieces be points correcting $\mathbf{1}_{\Lambda_2} - \mathbf{1}_B$. Then $x_1, \dots, x_4 \in \Omega_T^\circ$. For $E = \{x_1, x_2, x_3\}$, $F = \mathrm{aff}(E) = \{x_1, \dots, x_4\}$, $d = 2$, $P_T^{\in R^\times}|_F \equiv 1$. The point $x_4 \in F \setminus E$ avoids $U_{\le T_*}$, and $U_T^{H,\mathrm{vis}}(F) = \emptyset$, so it is not covered, and $\beta_{\mathrm{vis}}(F) = 0 < 1/4 = 1 - (|E| + 0)/2^d$. The statement needs $E = F \cap \Omega_{T,a}^\circ$. Independently, clause (2) needs $\mathcal{N}_{\mathrm{vis}}$ defined by $P_T^{\in R^\times}$, while S3164(3) and S3385 define it by $P_T^{\in \mu_4}$.
