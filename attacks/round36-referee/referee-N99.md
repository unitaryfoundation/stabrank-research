# Referee N99: S3998, S3999, S4000, S4001, S4002

Round 36, batch N99. Each verdict was reached from the sealed Statement and the proof pointers (`attacks/round35-repair/W2-K-note.md` sections 3, 4; route 45 Theorems 5.1, 6.1) before reading the card's History or any referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3998 | Correct | yes | Clause 1 is induction on restriction. Clause 2: $n_R > T_*$ forces $n_j > T_*$ for all $j$, so every $P_i$-piece stays in $F_{\mathrm{full}}^H$ until deleted; disjointness and the injection into deleted plus active pieces check. |
| S3999 | Correct | yes | The stopping test reads $s_0^{\mathcal{Q}_R}(W_{T'}) = |S_R \cap C_0(A_{T'})|$; the double count at $U = \emptyset$ runs over $K^{(0)}$ only; $n_i > \alpha n_{i-1}$ and $\binom{\lfloor \alpha m \rfloor}{k} \le \alpha^k\binom{m}{k}$ check. |
| S4000 | Correct | yes | All cases of (2) re-derived: $a \notin \mathrm{dir}(W)$ gives a stabilizer vector on $W \sqcup (W+a)$, and $a$ leaves $\{x_J = 0\}$, so $\dim \tilde W \le \dim W$; $a \in \mathrm{dir}(W)$ splits by $\theta \in \mu_4$. |
| S4001 | Correct | yes | $\mathbf{1}_J \in \mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l'})$ for $k$ odd, also on the zero class; a Hermitian Pauli has the printed form; [[S4000]] then gives (2), and $s_0 - k - 1 \ge k$ gives a non-zero target for (3). |
| S4002 | Correct | yes | $\mathcal{H} \le \mathcal{H}_1$ of index $2^\ell$, so the $X$-parts inside $\mathcal{H}$ have dimension $\ge |C| - 1 - \ell \ge k + 1$; RREF gives weight $\ge k + 1$; every $l \in K$ is annihilated. |

## 2. Clauses that stand

Not needed: all five cards are Correct.

## 3. `uses` corrections

- S3998: none. S2882 supplies only the partition. The step $C_0(A_{T_i}) \subseteq C_0(A_l)$ is $\mathrm{dir}(A_{T_i}) \subseteq \mathrm{dir}(A_l)$, and [[S2560]] is already reached through S3997.
- S3999: none. All four are invoked. The refuted S3182 cited in the route's proof is replaced by S3993 in the card and note.
- S4000: none. "Stabilizer state" reaches S0001 through S0041.
- S4001: none.
- S4002: none. S4001 supplies the setting; its clauses are not otherwise invoked.

## 4. Notes

**S3998.** Clause 1: pieces of $D_j$ have $\mathbf{1}_{A_l} = 1$ on $\mathcal{Q}_j$, so removing them keeps the identity; pool sizes telescope, with $D_j \subseteq \mathcal{M}_j$. If $n_j < k$ both sides are $0$. Clause 2: $l \in P_i$ lies in $F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})$, which is disjoint from $D_{i-1}$, so $l \in \mathcal{M}_i$. For $j \ge i$ with $l$ still pooled, $\mathcal{Q}_j \subseteq A_l$ and $n_j > T_*$ put $l$ in $F_{\mathrm{full}}^H(\mathcal{Q}_j)$, hence either in some $D_j$ or in $F_{\mathrm{full}}^H(\mathcal{Q}_R) \setminus D_R$. For $i < i'$, $l \in P_i$ is full on $\mathcal{Q}_{i'-1}$, so $l \notin P_{i'}$. The three classes on $\mathcal{Q}_R$ are disjoint in $\mathcal{M}_R^+$. $R = 0$ is trivial. Every step shrinks the cube, so a cascade terminates.

**S3999.** I checked the Regime I count directly rather than trusting S3993: for $y \in \mathrm{Ov}_\mu^{\mathrm{cone}}$, $\mathrm{supp}\,y \subseteq C_0^{\mathcal{Q}}(W_{T(y)})$ gives $0 \in W_{T(y)}$, so $T(y) \subseteq K^{(0)}$. Each $t$-subset $T' \subseteq T(y)$ has $y \in \Lambda_k^{(0)}(W_{T'})$, because $C_0$ grows when the index set shrinks. This covers any $K \subseteq F_{\mathrm{prop}}^H(\mathcal{Q}_R)$. Hypotheses: $n_R > T_* \ge k \ge 2$ gives the setting of S3992, and $1 \le t \le \mu$. Clause 2: $M \ge \mu \ge t$ gives $\alpha^k \le \delta_0 < 1$. For $\lfloor \alpha m \rfloor \ge k$, $\lfloor \alpha m \rfloor - r \le \alpha m - r \le \alpha(m - r)$. The transition bound never uses $n_R > T_*$, so the closing sentence holds.

**S4000.** (1) checked, including $k = 0$ and $J = S$. Facts behind (2), rechecked: $g^2 = I$ under the sealed action. $X$-parts of $\mathcal{H}$ are exactly $\mathrm{dir}(W)$, since for $d \in \mathrm{dir}(W)$, $\tau(x+d)\overline{\tau(x)} = c(-1)^{B(x,d)}$ with $c \in \mu_4$. Case $a \notin \mathrm{dir}(W)$: $\langle C_{\mathcal{H}}(g), -g\rangle$ has order $2^{|S|}$, omits $-I$, and fixes $(I-g)\phi \ne 0$. Case $a \in \mathrm{dir}(W)$: $\theta = c(-1)^{v\cdot x}$; constant gives $1 - \theta_0 \in \{0, 2, 1 \mp i\}$, values $\pm 1$ give $2\mathbf{1}_{\{\theta = -1\}}$, values $\pm i$ give $(1-\theta_0)\theta_0^{\,b}$, with both values of $b$ checked. $i^{\pm b}$ with $b$ affine is a Clifford phase, via $x + y - 2xy$. Hand test: $g = Y$ on one qubit, $\phi = \mathbf{1}$ gives $\mathcal{E}\phi = 1 + i$.

**S4001.** (2) is linear in the identity: [[S4000]](1) on the target with $a = \mathbf{1}_J$, (3) on $l'$, (2) on the rest. "Column class" here includes $C_0$; the proof handles it. If $s_0 - k - 1 < k$ the target is $0$ and (2) is still true; (3) has the hypothesis that excludes this. The hypothesis $s_0 \ge k + 2$ is more than the proof uses, which is harmless. (3) is for $|I|$, not $\chi(D^{s_0}_k)$, as the proof gives.

**S4002.** $\mathcal{H} \le \mathcal{H}_1$ since $\mathcal{H}$ fixes $\phi_{l_1}$, and $\ell \ge 0$ follows. $G/(G \cap \mathcal{H})$ embeds in $\mathcal{H}_1/\mathcal{H}$ and surjects onto $\pi(G)/\pi(G \cap \mathcal{H})$, so the code loses at most $\ell$ dimensions. Elements of $\mathcal{H}$ are Hermitian, so have the printed form. $J \subseteq \mathrm{supp}(a) \subseteq C$ with $|J| = k + 1$ meets the hypothesis of [[S4000]](1). "Non-zero" in the class is not needed by the proof.

## 5. Flags outside the batch

- S3993 is only `proved`, and S3999 rests on it. Its Regime I bound at $U = \emptyset$ passed my direct check; the rest of S3993 was not reviewed.
- The route pointers `45-...#sec-5` and `#thm-61` still cite S3182(2) and S2362(1). The cards rest on the note instead, so these pointers are context only.
