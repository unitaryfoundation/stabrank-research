# Round 35, W2-K note: proofs for the successors of route 45

Route: `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`. Cards in `attacks/round35-repair/cards-W2-K/`. Only what is not in the route, or differs from it, is here.

Convention: $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}$, identified with $\mathbb{F}_2^S$. For $W \subseteq \mathcal{Q}$ and $A \subseteq \mathbb{F}_2^n$ with $W = A \cap \mathcal{Q} \ne \emptyset$: $\mathrm{dir}(W) = \mathrm{dir}(A) \cap \mathbb{F}_2^S$, so $C_0^{\mathcal{Q}}(W) = S \cap C_0(A)$.

## 1. Dichotomy on a subcube (S3990) {#sec-1}

Suppose $g \not\equiv 0$. The hypothesis and $\binom{s_0}{k} \ge 1$ give $s_0 > \psi_*(r) + 1$, and $\psi_*(\rho, r_{\lambda,\mathrm{rel}}) \le \psi_*(r)$, so [[S3020]](1) applies at $F = \mathcal{Q}$:
$$2^{s_0 - \psi_*(r)} \le |\mathrm{supp}_{\mathcal{Q}}(g)| \le \binom{s_0}{k} + |L(\mathcal{Q})|2^{T_*} + \sum_{l \in F_{\mathrm{prop}}^H(\mathcal{Q})}|W_l|.$$
Here $|\mathcal{Q} \cap \Lambda_k| = \binom{s_0}{k}$ replaces the $D_k(d)$ of [[S3020]](2). So $\sum_l 2^{-c_l} > 2^{-\psi_*(r)-1}$, with $c_l := \mathrm{codim}_{\mathcal{Q}}(W_l) \ge 1$. In particular $F_{\mathrm{prop}}^H(\mathcal{Q}) \ne \emptyset$, and the largest term has $2^{-c_{l'}} > 2^{-\psi_*(r)-1}/|F_{\mathrm{prop}}^H(\mathcal{Q})|$.

If $g \equiv 0$: on $\mathcal{Q}$ the pieces of $F_{\mathrm{full}}^H(\mathcal{Q})$ sum to $0$, and pieces not meeting $\mathcal{Q}$ contribute nothing, so the rest sum to $\mathbf{1}_{\Lambda_k^{s_0}}$ with at most $M - r$ terms, each a stabilizer vector on $\mathcal{Q}$. Since $s_0 \ge k$, this is a multiple of $D^{s_0}_k$. Hence $M - r \ge \chi(D^{s_0}_k)$. Nothing here says $M = \chi(D^n_k)$.

## 2. Double counts (S3993, S3994) {#sec-2}

The route's Regime I and II arguments hold for any $U \subseteq \mathcal{Q}$, since $U$ only restricts the set being counted, and Regime I holds for $\mu \ge 1$.

Regime III, first term of the route, is not proved and is false (R18). The route's parenthetical "Wait:" argument proves the second term: for $y$ in the rest with non-free coordinates $i_1, i_2$ of $W_{T(y)}$, the meet law gives $l_1, l_2 \in T(y)$ with $i_j \notin C_0^{\mathcal{Q}}(W_{l_j})$. For a $\mu$-subset $T' \supseteq \{l_1, l_2\}$ of $T(y)$, $C_0^{\mathcal{Q}}(W_{T'}) \subseteq C_0^{\mathcal{Q}}(W_{l_j})$, so $i_1, i_2$ are non-free for $W_{T'}$ and $y \in \Lambda_k^{(\ge 2)}(W_{T'})$. If $l_1 = l_2$, any $T' \ni l_1$ will do. The route's other alternative in that sentence, "$y \in \Lambda_k^{(0)}(W_{T'}) \sqcup \Lambda_k^{(1)}(W_{T'})$", does not occur for this $T'$.

## 3. Cascade (S3998, S3999) {#sec-3}

Notation of [[S3997]].

*Exactness.* Induct on $j$: restrict the identity on $\mathcal{Q}_{j-1}$ to $\mathcal{Q}_j \subseteq \mathcal{Q}_{j-1}$, then remove $D_j$, whose sum vanishes on $\mathcal{Q}_j$. The pieces of $D_j$ are all full on $\mathcal{Q}_j$, so the indicators $\mathbf{1}_{A_l}$ are $1$ there. Removal keeps the count.

*Banking, $n_R > T_*$.* Then $n_j > T_*$ for all $j \le R$, since $n_j$ decreases, so the partition exists at every step. Each transition has $0 \in A_{T_i}$ and $S_i \subseteq C_0(A_{T_i})$, so $\mathcal{Q}_i \subseteq A_l$ for $l \in T_i$, that is $T_i \subseteq P_i$.

Disjointness (R19): let $i < i'$ and $l \in P_i$. Then $\mathcal{Q}_{i'-1} \subseteq \mathcal{Q}_i \subseteq A_l$, so $l$ is full on $\mathcal{Q}_{i'-1}$, hence not in $F_{\mathrm{prop}}^H(\mathcal{Q}_{i'-1})$, hence not in $P_{i'}$.

Fate: if $l \in P_i$ then $l$ contains every later cube. For $j \ge i$ with $l$ still in the pool, $l \in F_{\mathrm{full}}^H(\mathcal{Q}_j)$, because $n_j > T_*$; this is the step that needs the hypothesis. So either $l \in D_j$ for some $j \ge i$, or $l \in F_{\mathrm{full}}^H(\mathcal{Q}_R) \setminus D_R$. Hence $\sum_i |P_i| \le M_{\mathrm{del}} + s_{\mathrm{full}}^{\mathrm{act}}$.

The classes $L(\mathcal{Q}_R)$, $F_{\mathrm{prop}}^H(\mathcal{Q}_R)$, $F_{\mathrm{full}}^H(\mathcal{Q}_R) \setminus D_R$ are disjoint subsets of $\mathcal{M}_R^+$, which has $M - M_{\mathrm{del}}$ elements. This is the second display.

*Depletion.* $0 \in \mathcal{Q}_R$, so $0 \in W_l \iff 0 \in A_l$, and $K^{(0)} \subseteq F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_R)$. Stopping with $n_R > T_*$ means every $t$-subset fails the test, and $|S_R \cap C_0(A_{T'})| = s_0^{\mathcal{Q}_R}(W_{T'})$ by the convention above. Then [[S3993]] at $U = \emptyset$ gives clause 1, with $|K^{(0)}| \le |F_{\mathrm{prop}}^H(\mathcal{Q}_R)| \le M - tR$ from [[S3998]](2). The sum in [[S3993]] runs over subsets of $K^{(0)}$ only, which is why a subfamily costs nothing. Monotonicity of $\mathrm{Ov}^{\mathrm{cone}}$ in the family fails in general, so the subfamily form is not a formal corollary of the case $K = F_{\mathrm{prop}}^H(\mathcal{Q}_R)$.

*Adaptive law.* $M \ge \mu \ge t$ gives $\binom{\mu}{t} \le \binom{M}{t}$, so $\alpha^k \le \delta_0 < 1$. A transition has $n_i \ge \lfloor \alpha n_{i-1} \rfloor + 1 > \alpha n_{i-1}$, so $n_R \ge \alpha^R n$ whether or not $n_R > T_*$. For $\lfloor \alpha m \rfloor \ge k$ and $0 \le r < k$, $(\lfloor \alpha m \rfloor - r)/(m - r) \le (\alpha m - r)/(m - r) \le \alpha$; for $\lfloor \alpha m \rfloor < k$ the binomial is $0$. So $\binom{\lfloor \alpha m \rfloor}{k} \le \alpha^k\binom{m}{k}$, and clause 1 with $|K^{(0)}| \le M$ gives $\delta_0\binom{n_R}{k}$.

## 4. Pauli contraction (S4000, S4001, S4002) {#sec-4}

*Target.* Let $|J| \ge k+1$, $J \subseteq \mathrm{supp}(a)$, $f = \mathbf{1}_{\Lambda_k}$. For $z \in \mathbb{F}_2^{S\setminus J}$, $(gf)(0_J, z)$ is a unit times $f((0_J, z) + a)$, and $(0_J,z)+a$ is $1$ on all of $J$, so has weight $\ge k+1$, so $f$ vanishes there. Thus $\mathcal{E}_{g,J}f(z) = f(0_J, z) = \mathbf{1}_{\Lambda_k}(z)$.

*A term.* Let $\phi = \tau\mathbf{1}_W$, a scalar multiple of a stabilizer state, with stabilizer group $\mathcal{H}$, $|\mathcal{H}| = 2^{|S|}$. Recall the $X$-parts of $\mathcal{H}$ are exactly $\mathrm{dir}(W)$.

Case $a \notin \mathrm{dir}(W)$. Then $g\phi$ has support $W + a$, disjoint from $W$, so $\pm g \notin \mathcal{H}$. As $\mathcal{H}$ is a maximal abelian Pauli group without $-I$, some $h \in \mathcal{H}$ anticommutes with $g$. Then the commutant of $g$ in $\mathcal{H}$, of index 2, together with $-g$ stabilizes $(I-g)\phi \ne 0$, which is therefore a multiple of a stabilizer state. Its entries are those of $\phi$ on $W$ and of $-g\phi$ on $W + a$, all of modulus $1$, on the flat $W \sqcup (W+a)$. Fixing $x_J = 0$ gives $0$ or a stabilizer vector with unit entries on a flat with direction in $(\mathrm{dir}(W) \oplus \mathbb{F}_2 a) \cap \{x_J = 0\}$. Since $J \ne \emptyset$ and $J \subseteq \mathrm{supp}(a)$, $a$ is not in $\{x_J = 0\}$, so this direction has dimension $\le \dim W$. Take $\gamma = 1$.

Case $a \in \mathrm{dir}(W)$. Pick $h \in \mathcal{H}$ with $X$-part $a$. Then $gh = cZ^v$ with $c \in \mu_4$, and $g\phi = gh\phi = c(-1)^{v\cdot x}\phi$. So on $W$, $(I-g)\phi = (1-\theta)\phi$ with $\theta(x) := c(-1)^{v\cdot x} \in \mu_4$.
- $\theta$ constant, $\theta_0$: the factor is $1 - \theta_0 \in \{0, 2, 1-i, 1+i\}$.
- $\theta$ non-constant, values $\pm 1$: the factor is $2\mathbf{1}_{\{\theta = -1\}}$, giving $2\phi$ on an affine hyperplane of $W$.
- $\theta$ non-constant, values $\pm i$: fix $x_0 \in W$, $\theta_0 := \theta(x_0)$, $b(x) := v\cdot(x + x_0) \in \{0,1\}$. Then $1 - \theta = (1-\theta_0)\theta_0^{\,b}$ (check $b = 0, 1$ with $\theta_0^2 = -1$), and $\theta_0^{\,b}$ is a Clifford phase, $\theta_0 = \pm i$ and $b$ affine.
Restricting to $\{x_J = 0\}$ keeps the form, inside $W$. In the first bullet of this list and in the case $g\phi = \phi$, the image may be $0$.

This proves [[S4000]]. It differs from [[S2362]](1) in: $\gamma$ explicit in $\mathbb{Z}[i]$; no claim on which half of the flat survives ($g = -Z$ in R01's example survives on $H_l$, not $A_l \setminus H_l$); and the $X$-part need not lie in any code.

*Single piece.* $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l'})$: on one column class the check columns agree, so the even words are in the kernel ([[S2560]](1), also on the zero class). $|J| = k+1$ is even for odd $k$. So $\mathbf{1}_J \in \mathrm{dir}(W_{l'})$ and $\mathcal{H}_{\phi_{l'}}$ has an element with this $X$-part; a Hermitian Pauli with $X$-part $\mathbf{1}_J$ has the printed form. Apply $\mathcal{E}_{g,J}$ to the identity: the left side is $\mathbf{1}_{\Lambda_k^{s_0-k-1}}$, and the term $l'$ vanishes.

*Uniqueness in route 6.1(1).* If $\dim W_l < s_0$, the stabilizer group has non-trivial pure-$Z$ elements $\pm Z^w$, and $g$, $\pm gZ^w$ have the same $X$-part. So $g_l(a)$ is not unique, and $K_{C,l}$ is a choice of section, not a canonical subgroup. No card needs it.

*Cluster.* As in [[S2764]](2). Let $\mathcal{H}_1$ be the stabilizer group of $\phi_{l_1}$, $\pi$ the $X$-part map, $G := \pi^{-1}(\mathrm{Even}(C)) \cap \mathcal{H}_1$. Then $\pi(G) = \mathrm{Even}(C)$ because $\mathrm{Even}(C) \subseteq \mathrm{dir}(W_{l_1})$; this is the only use of the hypothesis on $C$. Since $\mathcal{H} \le \mathcal{H}_1$ has index $2^\ell$, $G \cap \mathcal{H}$ has index $\le 2^\ell$ in $G$, so $\dim \pi(G \cap \mathcal{H}) \ge |C| - 1 - \ell \ge k+1$. RREF gives a word $a$ of weight at least that dimension. The rest is [[S4000]], with $g\phi_l = \phi_l$ for $l \in K$.

## 5. Recurrence (S4004) {#sec-5}

By induction on the moves, using that a drop-out or contraction yields a decomposition in the sense of the card with at most $|I| - r$ terms. For a drop-out, restriction of a stabilizer vector to a coordinate subcube is $0$ or a stabilizer vector of the same kind, and the target restricts to $\mathbf{1}_{\Lambda_k^{|S'|}}$ because $\mathcal{Q}$ has zeros off $S'$. For a contraction, use [[S4001]](2), [[S4002]](2), with $|S'| = |S| - k - 1 \ge k$ by the definition of a move. A term may gain a factor $\gamma_l$, which is absorbed in the coefficient. At the end, the target is a non-zero multiple of $D^{n_{\mathrm{term}}}_k$, so there are at least $\chi(D^{n_{\mathrm{term}}}_k)$ terms.

The route assumes optimality only to write $M = \chi(D^n_k)$; the induction does not use it. The route's free-cone drop-out is the case $S' = C_0$ of a tuple. Its citation of "Theorem 2.1(2A)" supplies the vanishing, which here is a hypothesis of the move.

## 6. Slicing and the terminal inequality (S4006, S4007) {#sec-6}

*S4006.* At $F = \mathcal{Q}$, $e_{\mathrm{sh}} = 0$, [[S2883]](2) reads $\binom{n_{\mathcal{Q}}}{k} = |\mathcal{Q} \cap \Lambda_k| \le |L(\mathcal{Q})|D_k(T_*) + h_{\Delta_3}(k)$. Degree-$\le k$ polynomials on $X \cup Y$ embed in the product of their restrictions to $X$ and $Y$, so $h_{X \cup Y}(k) \le h_X(k) + h_Y(k)$, and $h_X(k) \le |X|$. This is the step of [[S2889]](1), run on $\mathcal{Q}$. Next $\Delta_3 \subseteq \mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q})) \setminus U_{\le T_*}(\mathcal{Q})$ by [[S2883]](2), so $\Delta_3^{\mathrm{in}} \subseteq \mathrm{Ov}_3(\mathcal{F}) \cap \Lambda_k$. The partition of [[S3993]] gives $|\Delta_3^{\mathrm{in}}| \le |\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})| + |\mathrm{Ov}_3^{\mathrm{shift}}(\mathcal{F})| + |\Delta_3^{\mathrm{in},(\ge 2)}|$.

The route cites [[S2884]](3) instead. That clause lives on $\mathcal{Q}_T$ for a non-empty $T$ with $0 \in A_T$; at $R = 0$ of a cascade there may be no such $T$ with $C_0(A_T) = [n]$, and [[S2883]](2) needs none.

*S4007.* Insert $|\mathrm{Ov}_3^{\mathrm{cone}}(\mathcal{F})| \le \delta_0\binom{n_R}{k}$ ([[S3999]](2) at $\mu = 3$, $t = 1$) and the rest hypothesis into [[S4006]]: $\binom{n_R}{k} \le |L(\mathcal{Q}_R)|D_k(T_*) + (1-\delta_0)\binom{n_R}{k}$.

Size of $\binom{n_R}{k}$: $\binom{n_R}{k} \ge (n_R - k + 1)^k/k! = n_R^k(1 - \frac{k-1}{n_R})^k/k!$, then $n_R \ge \alpha^R n$ and $\binom{n}{k} \le n^k/k!$ give $\binom{n_R}{k} \ge \alpha^{Rk}(1 - \frac{k-1}{n_R})^k\binom{n}{k}$. With $\alpha^k = 3\delta_0/M$ and $|L(\mathcal{Q}_R)| \le M$ this is the first display. This replaces the route's "$(1 - o(1))$", which needs $n_R \to \infty$. The last display uses $T_* \ge \lceil 5k/2 \rceil - 1 \ge 2k$, so $1 - \frac{k-1}{n_R} \ge \frac12$, and $\big(\delta_0(3\delta_0)^R\big)^{1/(R+1)} \ge \delta_0$.

*Which decomposition.* Core-regularity is stated in the whole decomposition, and $L(\mathcal{Q}_R)$, $F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R)$ do not change under deletion. The two readings of $g_{\mathrm{full},\mathcal{Q}_R}^{\mathrm{deep}} \in R$ also agree: on $\mathcal{Q}_j$ a deleted set has $\sum_{l \in D_j \cap H_{\mathrm{deep}}} c_l\tau_l = -\sum_{l \in D_j \setminus H_{\mathrm{deep}}} c_l\tau_l \in R$ at $e_{\mathrm{sh}} = 0$, since shallow coefficients lie in $R$. Only $a_{\mathrm{full}}(\mathcal{Q}_R)$ can be larger in $[M]$ than in the pool, and the card asks for the $[M]$ value.

## 7. Errors found in route 45 {#sec-7}

- Theorems 2.1, 5.1, 6.1: "$\chi(D^n_k) = M$" and $\chi$-recurrences with no optimality assumed. Fixed by writing $M$.
- Theorems 2.1 (B1, B2), 5.1: $F_{\mathrm{full}}^H$ on cubes of dimension $\le T_*$, where it is not defined.
- Theorem 3.1(2): the first term of Regime III (R18). The parenthetical "Wait:" in the proof shows the route noticed the case split and never closed it for that term.
- Theorem 4.1(2): the deep case of $r_{\mathrm{eff}} = 0$ (R18).
- Theorem 6.1(1): "unique" Pauli on proper pieces; section 4 above. Theorem 6.1(2): relies on [[S2362]](1) with the wrong $\varpi$.
- Theorem 8.1: $a_2$ for $a_N$; a citation of [[S3184]](3) for the deep sub-web, which that clause does not cover; "$1 - o(1)$"; and clause (3): at $r_{\mathrm{eff}} = O(\log^2 n)$, $\psi_*(r_{\mathrm{eff}} + s) = \Theta(\log n\sqrt{\log\log n})$, so the claimed $O_{k,\mu_0}((\log n)^k)$ is not justified.
- Section 0 and section 9: "verified numerically" rests on a script with no log, and neither S3183 nor Regime III's false term was tested (R19).
