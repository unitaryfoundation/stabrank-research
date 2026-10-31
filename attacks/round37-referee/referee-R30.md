# Referee batch R30 (round 37)

Cards: S3960, S3963, S3968, S3974, S3975, S3990. Each verdict was written before reading the card's History or any referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3960 | Correct | yes | Route 43 Lemma 1.1(3) minus "even". Slice argument checked: non-empty slices have $k-j \in \{0, s_0\}$ in the second case; both occur, so $s_0 \le k$ and $x_i = x_{i'}$ on the hull. |
| S3963 | Correct | yes | $r_1 = 0$ is S3962 at $k' = k$ with the indicator dropped; $r_1 \ge 1$ is S2820(3), second term non-negative. $r_1 = k$ forces $d = 0$, value 1. |
| S3968 | Correct | yes | W2-I section 5 proves the step. Recursion and base match the sealed definition, $\bar d^{\mathrm{hull}}(m+1) \ge T_*$, count $\le M 2^{\bar d^{\mathrm{hull}}(m+1)}$ gives $d \le \bar d^{\mathrm{hull}}(m) - 1$. |
| S3974 | Correct | yes | Greedy deletion terminates because $T$ is finite and each cluster is non-empty; every subset of $T$ has $A_P \supseteq A_T \ne \emptyset$. $r = 0$ and $T_{\mathrm{red}} = \emptyset$ are legal. |
| S3975 | Correct | yes | All three clauses follow from S2621(1) with $\tau_l \in \mu_4$. The last sentence of (3) holds by S3971(3): $\hat c / c_{l_*} \in \mu_4$ whatever $l_*$ S3972 picks. |
| S3990 | Correct | yes | W2-K section 1 proves both branches from S3020(1). Hypothesis gives $s_0 > \psi_*(r) + 1$, so S3020(1) applies; (A) counts $M - r$ surviving terms. |

## 2. Clauses that stand

No card in this batch is below Minor, so nothing to list.

## 3. `uses` corrections

- S3960: none. S2560, S2820, S2821 are vocabulary only, and all three are invoked.
- S3963: optional add S2821, which defines $s_{\max}^{(k)}$. It is reachable through S3962, S3961, so the chain is not broken.
- S3968: none.
- S3974: S3971 is listed but not needed. Only non-emptiness of a cluster is used for termination; $|P_j| \ge 2$ is not in the sealed text. Harmless.
- S3975: none. S3971 is needed for the last sentence of clause (3).
- S3990: none. Route 45's citations of S2882 and S2884 are not needed once W2-K section 1 is used.

## 4. Notes

**S3960.** Setting: $V_{\mathrm{var}}$ is the set of coordinates non-constant on $A \cap \Lambda_k$, and hull swap classes partition it (S2821).
- Contained or disjoint: $i \in C_0$, $j \notin C_0$, $e_i + e_j \in \mathrm{dir}(A^{(k)}) \subseteq \mathrm{dir}(A)$ would give $e_j \in \mathrm{dir}(A)$.
- $C_0 \subseteq V_{\mathrm{var}}$: $A \cap \Lambda_k$ is invariant under permutations of $C_0$, so one varying coordinate gives all.
- First case: needs $s_0 \ge 2$, automatic from $1 \le s_0 - 1$. For distinct $i, i'$ take $R$ of size $k-j-1 \le s_0 - 2$ in $C_0 \setminus \{i, i'\}$; a class meeting $C_0$ lies in $C_0$, so $C_0$ is exactly one class.
- Second case: $j$ with empty slice or $k-j > s_0$ contributes nothing. Remaining slices have $k-j \in \{0, s_0\}$, and both occur or $C_0$ would be constant. So $j = k - s_0 \ge 0$. The functional $x_i + x_{i'}$ vanishes on the hull, so $e_i + e_{i'} \notin \mathrm{dir}(A^{(k)})$. Includes $s_0 = 1$.
- Last sentence is read inside the "If": it is the contrapositive of $s_0 \le k$ in the second case. Outside the "If" it has no meaning (at $C_0 \subseteq F_0$ no $j$ need exist).
- The route assumes $r_1 < k$ and the card drops it. Harmless: $r_1 = k$ gives $V_{\mathrm{var}} = \emptyset$, so the "If" fails and the first sentence is vacuous. Likewise $\dim A = 0$, outside S2560's range $d \ge 1$, is vacuous.

**S3963.** Rechecked S3961 and S3962 at $k' = k$: $m_{k-1} + m_k = \frac{k-1}{k} m_{k-1} + \frac1k (m_{k-1} + k m_k)$. Such a $P$ exists since $\widetilde A$ is a $d$-flat. If $r_1 = 0$ then $d \ge 1$. Tests: $k = 3$, $A$ the Hamming $[7,4]$ code: $d = 3$, $s_{\max} = 1$, bound $7$, tight. $A = \mathbb{F}_2^n$, $k = 2$: $d = n - 1$, $s_{\max} = n$, and $n + (n-1)^2/2 \ge \binom n2$. The $r_1 \ge 1$ route does not pass through S3962, which is the point of the card. The convention $s_{\max} := 1$ at $r_1 = k$ is cosmetic, since $\binom{0}{k-1} = 0$.

**S3968.** Closed form agrees: with $a = \mu_0 - m$, $b = \mu_0 + m$ one has $a(b-1) - (a-1)b = 2m$, so W2-I (4.1) holds, and adding $(\mu_0 - m + 1)(k+1)$ gives the sealed recursion. The sealed text has only the recursion, so no closed form can disagree.
- $Q(x_0) = 1$ for $x_0 \in \Omega_T^{(k)}$, from the S3964 setting, so $Q \ne 0$; degree $\le 3(m-1)$ by S2621(1) restricted to the hull.
- Case $d \le k + r$: at least one step of the recursion occurs since $m \le \mu_0$, so $\bar d^{\mathrm{hull}}(m) \ge k + 3(m-1)$.
- Case $d \ge k + 1 + r$: $y \in F_{I_+}$ with $g(y) \ne 0$, $y \notin U_{\le T_*}$, is off the layer, so $y \notin C_T^H$ by S2621(1), so $y \in A_{l'}$ for some $l' \in H \setminus T$, and $T \cup \{l'\}$ meets the hypothesis set.
- Then $|A_T \cap \Lambda_k| \le D_{k - r_1}(d) \le D_k(\bar d^{\mathrm{hull}}(|T|))$ by S2820(3). The card claims one step only, as it says.

**S3974.** The sealed text claims existence of some decomposition. Not uniqueness, and nothing about the route's local clusters. Definition 1.1(3) of route 44 matches the sealed wording.

**S3975.** (1): $\rho = 0$ gives $g_T^H \equiv 0$ (S3973), against $g = 1$ on in-layer cell points. (2): S3972 with $|I| = 1$, $|\tau_{l_*}| = 1$. (3): $\mu_4$ is a group, so $\hat c \tau_{l_*}(x) \notin \mu_4 \ni 1$; with (2) the punctured cell is empty, and "that is" is the definition $C_T^H = A_T \setminus U_T^H$. Singleton: $T_{\mathrm{red}} = \{l_*\}$ on $A_T$ gives $g = c_{l_*} \tau_{l_*}$ by S3971(3), so $\rho = 1$. Any other pair has ratio $\hat c / c_{l_*} = \tau_{l_*} / \tau_{l'} \in \mu_4$. Coefficients non-zero by the S2621 setting.

**S3990.** Partition of $\mathcal{A}(\mathcal{Q})$ into $L$, full, prop is exact since $s_0 > T_*$.
- (B): $\binom{s_0}{k} \ge 1$ with the hypothesis gives $s_0 - \psi_*(r) - 1 > 0$, and $\psi_*(\rho, r_{\lambda,\mathrm{rel}}) \le \psi_*(r)$ since $\rho \le r$, $r_{\lambda,\mathrm{rel}} \le \rho - 1$. So $2^{s_0 - \psi_*(r)} \le |\mathrm{supp}\, g| \le \binom{s_0}{k} + |L| 2^{T_*} + \sum_{\mathrm{prop}} |W_l|$. Off the layer and off every other $W_l$, $g = 0$. Dividing gives $\sum 2^{-c_l} > 2^{-\psi_*(r)-1}$, so prop is non-empty and $c_{l'} < \psi_*(r) + 1 + \log_2 |F_{\mathrm{prop}}^H|$.
- (A): the surviving terms are at most $M - r$ stabilizer vectors on $\mathcal{Q}$, and the restricted layer is $\Lambda_k^{s_0}$ with $s_0 \ge k$. Zero coefficients do no harm: pieces are counted, not coefficients.
- Test: the example in the Description ($n = s_0 = 14$, $k = T_* = 2$, $M = 93$, $r = 2$, $\psi_*(2) = 3$): $1024 > 91 + 364$, branch (A), $93 \ge \chi(D^{14}_2) + 2$ true.
- Exactly one: (A) and (B) are separated by $g \equiv 0$.

## 5. Flags outside the batch

- Route 43, proof of Lemma 1.1(2): the displayed identity is wrong. The ratio with the factor $k/(k - r_1)$ is $\prod_{t < r_1} \frac{k-t}{n-t}$, not $\prod_{t < r_1} \frac{k-1-t}{n-t}$. The inequality survives since $k \le n$. Check that no successor of S3140 quotes the identity.
- S3020: the Description invokes S2545(3) and `uses` does not list S2545. S2303 may carry it; not chased. S3990 rests on S3020(1) through that bound.
