# Referee N76

Batch: S3958, S3959, S3961, S3962, S3964, S3965, S3967. Proof pointers: route 43 (`attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md`), sections 1, 2, 4, 5, and `attacks/round35-repair/W2-I-note.md#sec-4`. Each verdict was reached from the Statement, `uses` and pointer only, without opening any History or referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3958 | Correct | yes | Route Lemma 1.1(1) proves both inclusions and the size; two completions differ by $e_i + e_{i_0}$, and $\mathrm{Even}(C_w)$ moves $i_0$ to any $j \notin S$. Uniqueness: classes are disjoint and $\mathrm{Ext}(S) \ne \emptyset$. |
| S3959 | Minor | yes | Double count and the $|V|$ bound are right. The route's product identity for the last link is false, off by $k/(k - r_1)$; the true ratio $\prod_{t < r_1} (k - t)/(n - t) \le 1$ needs only $n \ge k$. |
| S3961 | Correct | yes | Injection by $\mathrm{proj}_P$ gives the slice bounds and $m_0$; incidence count weights slices $k' - 1$, $k'$ by $1$, $k'$, and S3958 bounds each fibre. Also holds at $k' = 1$. |
| S3962 | Correct | yes | Linear combination is an identity; summing lower slices gives the display. At $k' = 1$ the empty sum needs $\mathbf{1}_{0 \in \widetilde{A}} = 0$, supplied by parity (S2820(2), stated in the route). |
| S3964 | Correct | yes | All chains follow from $\Omega_T^{(k)} \subseteq A_T \cap \Lambda_k \subseteq A_l \cap \Lambda_k$ and monotonicity of $\mathrm{dir}$, $V_{\mathrm{var}}$, $F_1$; singleton classes need the $V_{\mathrm{var}}$ inclusion; last link is S2821(1). |
| S3965 | Correct | yes | Items 1-4 checked: $\sum_w r_w = k - r_1(B)$; S3964 and S2821(1) give the chain into $E^{(0)}_{\ker}$; $u$ even and disjoint from $\mathrm{supp}(x_0)$ gives item 3; $x_0 \notin A_{l'}$ gives item 4. |
| S3967 | Correct | yes | Direct substitution of the S3966 cap into S3962 and S3959, the second with $A = F_*(T)$, its own layer hull. The S3966 proof (W2-I section 4) and recursion also checked: sound. |

## 2. Clauses that stand

Not applicable: every card is Correct or Minor, and every clause of every sealed Statement holds.

## 3. `uses` corrections

- S3958: none.
- S3959: none.
- S3961: none.
- S3962: none. S2820 is really invoked, for $A \cap \Lambda_k \cong \widetilde{A} \cap \Lambda_{k'}$ and the parity at $k' = 1$.
- S3964: none. S2621 supplies only the setting; S2821 is needed for the last link, which the route's proof does not cite but its Theorem 4.1(1) statement relies on.
- S3965: none.
- S3967: S3964 is listed but not invoked in any step; it supplies notation only, and already reaches the card through S3966. Harmless, may be dropped.

## 4. Notes

**S3958.** Checked $\mathrm{dir}(\widetilde{A}) \cong \mathrm{dir}(A^{(k)})$, since directions are supported on $V$, so $e_i + e_{i_0} \in \mathrm{dir}(\widetilde{A})$ is the swap relation. For $j \in C_w \setminus S$ the sum $\mathbf{1}_{S \sqcup \{i_0\}} + e_j + e_{i_0}$ has weight $k'$ because $i_0, j \notin S$. Case $k' = 1$: $S = \emptyset$, fine. $V \ne \emptyset$ because $r_1 < k$.

**S3959.** The first equality needs $A \cap \Lambda_k \cong \widetilde{A} \cap \Lambda_{k'}$: lifts of weight-$k'$ points have weight $k$ and lie in $A^{(k)} \subseteq A$. The bound $|V| \le k'(d + 1)$ holds: $V \subseteq \bigcup_r (\mathrm{supp}(x_r) \setminus F_1)$ over $d + 1$ affinely independent layer points. Route slip: it writes $\frac{k}{k - r_1} \binom{n - r_1}{k' - 1} / \binom{n}{k - 1} = \prod_{t < r_1} \frac{k - 1 - t}{n - t}$. Check at $k = 3$, $n = 4$, $r_1 = 1$: the left side is $3/4$, the right side $1/2$. Repair: the left side is $\prod_{t < r_1} \frac{k - t}{n - t} \le 1$, as the card's Description says. Sharpness: the 7 weight-3 Hamming words give $|A \cap \Lambda_3| = 7 = \frac{1}{3} \binom{7}{2}$.

**S3961.** Checked on the even-weight flat of $\mathbb{F}_2^n$ with $k = 2$, $P = [n - 1]$: $m_0 = 0$, $m_1 = n - 1$, $m_2 = \binom{n - 1}{2}$, and $m_1 + 2 m_2 = (n - 1)^2 = \sum_{S \in \binom{P}{1}} |\mathrm{Ext}(S)|$. The $m_w$ bound is claimed only up to $w = k' - 1$, which is what the injection is used for.

**S3962.** $\frac{k' - 1}{k'} m_{k' - 1} + \frac{1}{k'}(m_{k' - 1} + k' m_{k'}) = m_{k' - 1} + m_{k'}$, then S3961 twice. Lower slices: for $k' \ge 2$, $\sum_{w \le k' - 2} m_w \le D_{k' - 2}(d) - \mathbf{1}_{0 \in \widetilde{A}}$ by the $m_0$ bound. For $k' = 1$, $m_0 + m_1 \le s_{\max}$ directly, and $0 \notin \widetilde{A}$ since weights in $\widetilde{A}$ are $\equiv k' \pmod 2$. The Fano hull ($k = 3$, $d = 3$, $s_{\max} = 1$, count 7) gives equality with $D_2(3) = 7$. The false further link is not in the sealed text.

**S3964.** A hull swap class of a flat lies in $V_{\mathrm{var}}$ of that flat, so a singleton class of $F_*(T)$ still sits in a class of $A_T^{(k)}$; this is why the $V_{\mathrm{var}}$ chain matters, and it holds because $V_{\mathrm{var}}$ is the union of direction supports. Convention: $s_{\max}(F_*(T))$ means the largest hull swap class, and an empty family has maximum 0 (route section 1). At a single point this is 0, not the S2560 value 1. Read in the S2560 sense on the left and the hull sense on the right, the first link would read $1 \le 0$; the sealed text says "hull swap class" just before, so the hull reading is the one meant.

**S3965.** Item 1: $x_0 \in B$ contains $F_1(B)$ and avoids $F_0(B)$, so $|\mathrm{supp}(x_0) \cap V_{\mathrm{var}}(B)| = k - r_1(B)$; also holds for $B = F_*(T)$, its own layer hull. Item 2: a class of $A_T^{(k)}$ lies in $C_0(A_T)$ or one $C_v(A_T)$, so its even part off $\mathrm{supp}(x_0)$ lies in $V^{(0)}_{\ker}$. Item 3 needs evenness of $u$, not S2761 alone: $u \ne 0$ has weight at least 2, so $|y| \ge k + 2$. Item 4 is immediate from item 3 and $x_0 \in C_T^H$.

**S3967.** Checked S3966 too, since it carries the card. $\bar{d}$ is defined by recursion, so no closed-form mismatch arises; (4.1) of W2-I also agrees with the recursion and $\bar{d}(\mu_0 + 1) = T_*$. Count: $P_T^{\ne 0}|_{E_0}$ is nonzero at $x_0$, degree at most $3(m - 1)$ on the subflat $E_0$; off-layer support points lie in $U_{\le T_*}$ or in $A_{T \cup \{l'\}}$, and $\bar{d}(m + 1) \ge T_*$, $|L| + |H \setminus T| \le M - 1$ give $2^{d_0 - 3(m - 1)} \le M 2^{\bar{d}(m + 1)}$. Hence $s_{\max}(B) \le \bar{d}(m) + k - r_1(B)$. Item 1 uses only the first displays of S3962 and S3959. Sanity: $n = 3$, $k = 2$, even flat plus $-\mathbf{1}_{\{0\}}$, $T_* = 1$, $\mu_0 = 1$: count $3 \le 7$.

## 5. Flags outside the batch

- S3966 (`proved`, not in this batch): proof in W2-I section 4 read in full for S3967; no fault found.
- S2821: the Statement leaves $s_{\max}^{(k)}(A)$ undefined at $r_1 = k$ (empty maximum); only route 43 section 1 sets it to 0, while S2560's $s_{\max}$ of a point is 1.
