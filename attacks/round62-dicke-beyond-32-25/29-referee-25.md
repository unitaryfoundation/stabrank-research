# Round 62, Referee 29 Audit of Line 25 (`25-bounded-distance-connectivity-and-shell-pruning.md`, cards `S41360`–`S41364`)

Status: DONE. **Headline verdict: ALL FIVE core theorems and barriers STAND after repairing one false hypothesis omission in `S41363`(a.3) and three localized proof gaps (`S41360`(c.1), `S41363`(b), `S41363`(d)).** Line 25's main breakthroughs — higher-field $\mathbb F_q$-spread refutations of universal $\kappa_5 \le o(m^2)$ and $\overline{\mathcal C}_{\mathrm{cp}}(\cdot; 7) \le o(m^2)$ at exact size $m^2/4$ & $m^3/8$ (`S41360`), Grassmannian-packed staircase & bridging-free quadratic-phase tower barriers plus the `S41122` closure ceiling (`S41361`), multi-Pauli rank-$s$ code-projector R5 & multi-scale packing rigidity (`S41362`), Layer-1 exact-optimality $X$-intersection-one / $\mathbb Z_4$-phase flat-vanishing / $W_8$ $\dim V_w \le 5$ ceiling / pure-junk $\Delta_w = 4$ on $W_{16r}$ / $m^2/4$ Amplification (`S41363`), and the sharp bipartite target-coverage law & non-NORM-BASED high-$\pi^A$ connectivity dichotomy (`S41364`) — are mathematically sound once the repairs below are applied.

Our adversarial line-by-line audit uncovered:
1. **One literally false statement in `S41363`(a.3):** omitting $G \cap \mathcal Z_m = \{0\}$ (i.e. $\dim G = \dim X(G) = s$) breaks $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$ already on $W_4 = \frac{1}{2} u_4 + \frac{1}{2} v_4$ with $G = \langle X^{\mathbf 1_4}, Z^{\mathbf 1_4} \rangle \le L_{u_4}$ ($\sum = \frac{3}{2} > 1 = s$) and on $W_6$'s pair decomposition ($\sum = \frac{19}{8} > 1$).
2. **One genuine proof gap in `S41360`(c.1):** Line 25 asserted $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$ solely from $|\{L_{\alpha_w}\}| = \frac{1}{2} K$, which proves only the lower bound $D_A^* \ge \frac{1}{2} K$ (since $L_{u_Y} \cap L_0$ and $L_{v_Y} \cap L_0$ differ on generic $t_K$-good $L_0$, e.g. $\mathcal X_m, \mathcal Y_m$). **Completely repaired in §2.1** via an explicit $0$-good Lagrangian $L_0 = \{(v, M v)\}$ hitting neither $L_{u_Y}$ nor $L_{v_Y}$ for all $m^2/16$ quadruples $Y$ simultaneously.
3. **One genuine proof bug in `S41363`(b) (Fact 2 at $d = 5, s = 4$):** Line 25 conflated $Z \cap H_b$ with the phase level-set $S_b$ (assuming without proof that $Z = S_0 \sqcup S_1$ rather than $Z \subseteq S_0 \sqcup S_1$). **Completely repaired in §2.4** via $|S_0| + |S_1| \ge |Z| = 28 \implies \max(|S_0|, |S_1|) = 16 \implies$ constant ratio on a $4$-flat, contradicting (a.2) flat-vanishing ($4 > 3.5$).
4. **One missing hypothesis / proof gap in `S41363`(d) ($m^2/4$ Amplification Lemma) for $r \ge 2$:** claiming pairwise disjoint support of $(\iota_s \otimes \iota_t)(T_k)$ across $(s, t) \in [r]^2$ and $|x_A|, |x_B| \ge 3$ fails whenever any $w \in T_k$ contains $0^k \in \pi_A(A_w)$ or $0^k \in \pi_B(A_w)$ (since $\iota_s(0^k) = 0^{3kr}$ is shared by all $s \in [r]$). **Repaired in §2.4** by separating unconditional $r = 1$ from $r \ge 1$ under $0^k \notin \pi_A(A_w), \pi_B(A_w)$ (automatic for odd-canonicalized $T_k$).

Corrected replacement cards **`S41520`** (for `S41360`) and **`S41521`** (for `S41363`) are placed in `attacks/round62-dicke-beyond-32-25/cards-29/`.

---

## Card-by-Card Verdict Table

| Card | Title (short) | Verdict | Replacement / Action |
|---|---|---|---|
| `S41360` | Higher-field $\mathbb F_q$-spreads & exact-size $\kappa_5, \overline{\mathcal C}_{\mathrm{cp}}(\cdot; 7)$ barriers | **Gap** (Statement true; proof gap in (c.1) $D_A^*$ upper bound repaired) | Adopt **`cards-29/S41520`** (adds explicit $0$-good $L_0$ proof in §2.1, clarifies (a), adds `S41043` to `uses`). |
| `S41361` | Subspace-packed staircase & bridging-free tower barriers + `S41122` ceiling | **Correct** | Adopt as-is (update `S41360` $\to$ `S41520` in `uses` at merge). |
| `S41362` | Multi-Pauli code-projector R5 & multi-scale directional ball/packing rigidity | **Correct** | Adopt as-is (frontmatter clean: open `S38980` properly kept in `related:`). |
| `S41363` | Layer-1 $X$-intersection-one, $W_8 \le 5$, pure-junk $\Delta=4$, $m^2/4$ amplification | **Wrong** (salvageable: (a.3) false without $G \cap \mathcal Z_m = \{0\}$; proof bugs in (b), (d) repaired) | Adopt **`cards-29/S41521`** (adds $G \cap \mathcal Z_m = \{0\}$ in (a.3), repairs (b) $d=5,s=4$ proof in §2.4, adds $0^k$-avoidance for $r \ge 2$ in (d)). |
| `S41364` | Exact bipartite target-coverage law & non-NORM-BASED high-$\pi^A$ dichotomy | **Correct** | Adopt as-is. |

---

## 1 Inputs Read

- Protocol & brief: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/README.md`, `ledger/OBJECTS.md`, `attacks/round62-dicke-beyond-32-25/22-referee-19.md`.
- Line 25 report & all 5 proposed cards: `25-bounded-distance-connectivity-and-shell-pruning.md`, `cards-25/S41360`–`S41364`.
- Round 62 cited cards: `cards-09/S40721`, `S40727`; `cards-11/S40803`; `cards-12/S40841`; `cards-17/S41042`, `S41043`; `cards-19/S41120`, `S41122`, `S41123`, `S41125`; `cards-22/S41240`, `S41241`.
- Ledger cited cards: `S0030`, `S0301`, `S0318`, `S0319`, `S0339`, `S4485`, `S4523`, `S36660`, `S36780`, `S37385`, `S37700`, `S37940`, `S38980`, `S39906`, `S39907`.
- Private directories `writeup/dicke-proxy/` and `attacks/dicke-program/` were never accessed.

---

## 2 Adversarial Card-by-Card Audit

### 2.1 `S41360` — Higher-Field $\mathbb F_q$-Spreads & Connectivity/Common-Pauli Barriers: **Gap** (repaired) $\to$ **`S41520`**

Every claim, constant, and construction was re-derived from scratch:

1. **Part (a) (Symplectic support-intersection distance lower bound):** Verified completely.
   - For $u = \alpha \otimes \beta$, $L_u = L_\alpha \times L_\beta$, and since $0 \in \mathcal Z_A \cap L_\alpha$ we have $W_u^{(Z)} = L_\beta$, so $W_u^{(Z)} \cap L_0 = \{0\} \iff L_\beta \cap L_0 = \{0\}$, giving $M_u^{L_0} = L_\alpha \times \{0\}$.
   - By `S41042`(c), $\dim M_u^{L_0} = \dim M_w^{L_0} = |A|$, and every element of $M_u^{L_0} \cap M_w^{L_0}$ has the form $(P_A, 0)$ with $P_A \in L_\alpha$ and $(P_A, 0) \in L_w$.
   - For $\pi_X^A : M_u^{L_0} \cap M_w^{L_0} \to \mathbb F_2^A$, $\ker(\pi_X^A) = (V_\alpha^\perp \cap (\pi_A(V_w))^\perp) \times \{0\} = (V_\alpha + \pi_A(V_w))^\perp \times \{0\}$ (dim $|A| - \dim(V_\alpha + \pi_A(V_w))$) and $\mathrm{im}(\pi_X^A) \subseteq V_\alpha \cap V_w^A \subseteq V_\alpha \cap \pi_A(V_w)$. Rank–nullity gives $d_A^{L_0}(u, w) \ge \dim V_\alpha + \pi_w^A - 2\dim(V_\alpha \cap \pi_A(V_w))$.
   - *(Minor wording fix applied in `S41520`(a): since no enclosing set $T$ is introduced in (a), state "$L_\beta \cap L_0 = \{0\}$ and $W_w^{(Z)} \cap L_0 = \{0\}$" explicitly.)*

2. **Part (b) (General $\mathbb F_q$-spread rectangle and box partitions):** Verified completely.
   - For $q = 2^s \ge 2$ and $t \ge 3$, $\mathbb F_q \subsetneq \mathbb F_{q^{t-1}}$, so fixing $\omega \in \mathbb F_{q^{t-1}} \setminus \mathbb F_q$ gives $1$-dim $\mathbb F_q$-subspaces $H_u = \{(\lambda \omega u, \lambda) : \lambda \in \mathbb F_q\}$ with $H_u \cap H_{u'} = \{0\}$ for $u \ne u'$, and $1 + \lambda \omega \ne 0$ for all $\lambda \in \mathbb F_q$ makes $\{C_u = (u, 0) + H_u\}$ partition $G$.
   - Both $\mathcal R_2$ ($m^2/q^2$ rectangles) and $\mathcal R_3$ ($m^3/q^3$ boxes, $m^2/q^2$ pairwise distinct first-block sets $X$ each occurring $m/q$ times, $|X \cap X'| \le 1$) are exact partitions.

3. **Part (c) ($T_{\mathrm{spread}}^{(4)}$ and $T_{\mathrm{spread}}^{(4, 3)}$) — GENUINE PROOF GAP FOUND & REPAIRED:**
   - **Pairwise orthogonality & invariants:** Checked in full for both Layer 2 ($K = m^2/4$) and Layer 3 ($K = m^3/8$), including the Layer-3 subcase of distinct boxes sharing $(u, X)$ (where $Y \ne Y'$ are disjoint cosets of $H_u$, forcing $O_Y \cap O_{Y'} = \emptyset$). Every term has $\pi_w^A = 3$, $|I_w^A| = 4$, $\Delta_w^A = 0$, $|C| = 4$, pairwise distance $\delta = 6$ between distinct quadruples and $\delta(u_X, v_X) = 2$ within a quadruple.
   - **Exact counts:** $D_A^{(0),\mathrm{avg}} \ge c_m \cdot \frac{1}{2} K > \frac{1}{5} K$; $\mathbb E[\kappa_5], \overline{\mathcal C}_{\mathrm{cp}}(\cdot; 5) \ge c_m \cdot \frac{1}{4} K > \frac{1}{10} K = \frac{1}{40} m^2$ (and $> \frac{1}{10} K^{2/3}$ at Layer 3); $\kappa_6 \le 1$ identically by `S41123`(a.1).
   - **CRITICAL PROOF GAP IN $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$:**
     Line 25 (§1.1, line 83) writes *"The $m^2/16$ quadruples produce $2 \cdot \frac{m^2}{16} = \frac{1}{2} K$ pairwise distinct block-$A$ Lagrangians $L_{u_X}, L_{v_X}$, so $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$."* Recall from `S40727` that $D_A^*(T) := \min\{|\{M_w^{L_0} : w \in T\}| : L_0 \text{ is } t_K\text{-good for } T\}$. Because $M_{\alpha \otimes \beta}^{L_0} = L_\alpha \times (L_\beta \cap L_0)$, projecting onto block $A$ only yields the **lower bound** $D_A^*(T_{\mathrm{spread}}^{(4)}) \ge \frac{1}{2} K$. Equality requires constructing a $t_K$-good Lagrangian $L_0$ for which $L_{u_Y} \cap L_0 = L_{v_Y} \cap L_0$ holds for **every** one of the $m^2/16$ quadruples $Y$ simultaneously! (On standard $t_K$-good Lagrangians such as $L_0 = \mathcal X_m$ or $L_0 = \mathcal Y_m$, $\dim(L_{u_Y} \cap L_0) \ne \dim(L_{v_Y} \cap L_0)$ ($3$ vs $1$), yielding $|\{M_w^{L_0}\}| = K$, not $\frac{1}{2} K$; and $L_0 = \mathcal Z_m$ is not $t_K$-good.)
   - **COMPLETE REPAIR OF $D_A^*(T_{\mathrm{spread}}^{(4)}) \le \frac{1}{2} K$ (explicit $0$-good Lagrangian $L_0$):**
     Identify $\mathbb F_4 = \{0, 1, \alpha, \alpha^2\}$ with $\{0, 1, 2, 3\}$ and define the $4 \times 4$ symmetric binary matrix
     $$A := \begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} \in \mathbb F_2^{4 \times 4}, \qquad M_{(x, \mu), (x', \mu')} := A_{\mu, \mu'} \quad \big((x, \mu), (x', \mu') \in G = \mathbb F_{4^{t-1}} \times \mathbb F_4\big).$$
     Since $M = M^T$, $L_0 := \{(v, M v) : v \in \mathbb F_2^G\} \le \mathbb F_2^{2 m}$ is a valid Lagrangian. Fix **any** quadruple $Y = (x_0, \mu_0) + H_u$ in $\mathcal R_2$: as $\lambda$ varies over $\mathbb F_4$, the second coordinate $\mu = \mu_0 + \lambda$ hits each element of $\mathbb F_4$ exactly once, so writing $Y = \{y_0, y_1, y_2, y_3\}$ ordered by $\mu \in \{0, 1, 2, 3\}$, the principal submatrix $M_{Y, Y}$ equals $A$ identically! Recall that $L_{u_Y} = \{(v, z) : v \in \mathrm{Even}_Y,\, z|_Y \in \{0, \mathbf 1_Y\}\}$ and $L_{v_Y} = \{(v, z) : v \in \mathrm{Even}_Y,\, (z + v)|_Y \in \{0, \mathbf 1_Y\}\}$ (as $X^v Z^v \in L_{v_Y}$ for all $|v| = 2$ and $X^{\mathbf 1_Y}, Z^{\mathbf 1_Y} \in L_{v_Y}$). For any $v \in \mathrm{Even}_Y$ with components $(v_0, v_1, v_2, v_3)$ ($v_0 + v_1 + v_2 + v_3 = 0$):
     - $(M v)|_Y = A v = (v_0 + v_2,\, v_1,\, v_0,\, 0)^T \in \{0, \mathbf 1_Y\} \implies (v_0 + v_2, v_1, v_0, 0) = (0, 0, 0, 0) \implies v = 0$, so $L_{u_Y} \cap L_0 = \{0\}$;
     - $((M + I) v)|_Y = (A + I_4) v = (v_2,\, 0,\, v_0 + v_2,\, v_3)^T \in \{0, \mathbf 1_Y\} \implies (v_2, 0, v_0 + v_2, v_3) = (0, 0, 0, 0) \implies v = 0$, so $L_{v_Y} \cap L_0 = \{0\}$.
     Thus $\dim(W_w^{(Z)} \cap L_0) = 0 \le t_K - 1$ for every $w \in T_{\mathrm{spread}}^{(4)}$ (so $L_0$ is $0$-good, hence $t_K$-good) and $M_w^{L_0} = L_{\alpha_w} \times \{0\}$ for all $w$, yielding $|\{M_w^{L_0}\}| = \frac{1}{2} K$ and rigorously establishing $D_A^*(T_{\mathrm{spread}}^{(4)}) = \frac{1}{2} K$. *(Also independently verified computationally across all $256$ quadruples at $t = 3, m = 64$ via `run_capped.py`.)*

4. **Part (d) ($T_{\mathrm{spread}}^{(8)}$ and `S0319` hybrids):** All distances ($\delta(u_5^{(X)}, u_5^{(X')}) = 8$, $\delta(u_5^{(X)}, p_6^{(X')}) = \delta(u_5^{(X)}, \pi_2^{(X')}) = 5$ including $X' = X$, $\delta(u_5^{(X)}, v_5^{(X)}) = 4$ via $\mathrm{Even}_5 \cap (\mathrm{Even}_5)^\perp = \{0\}$), linear independence (weights $\{1, 3, 5\}$ vs $|X \cap X'| \le 1$, and all four hybrids have odd-canonicalized inputs so no $0^k$-collision occurs in the `S0319` step), pure-junk fractions ($\frac{1}{9} K$ for $W_{12r}^{\otimes 2}$ and $W_{3 \cdot 4^t}^{\otimes 2}$, $\frac{1}{36} K$ for $W_{3 \cdot 8^t}^{\otimes 2}$), and every constant ($\frac{1}{40} K, \frac{1}{20} K, \frac{m}{45}, \frac{2m}{45}, \frac{m}{30}, \frac{1}{90} K, \frac{1}{360} K$) check out exactly.
   - *(Frontmatter fix applied in `S41520`: added `S41043`, cited in the Statement, to `uses`.)*

---

### 2.2 `S41361` — Subspace-Packed Staircase & Bridging-Free Tower Barriers + `S41122` Ceiling: **Correct**

Every inequality, edge case, and Grassmannian packing count was re-derived from scratch:
- **Grassmannian intersection bound ($\star$):** Verified for $1 \le t \le d < a'$: $\binom{u_0}{t}_2 \frac{\binom{a'-t}{d-t}_2}{\binom{a'}{d}_2} < 2^{t(u_0 - t + 1) + t(d - a')} = 2^{-t(a' - d - u_0 + t - 1)}$, with $d < a'$ holding comfortably in both (a) and (b).
- **Part (a) (Subspace-Packed Staircase for $\overline{\mathcal C}_{\mathrm{cp}}$):** Checked boundary $a = 24, P = 3, m = 24$: $d + 1 \le \frac{5}{24} a < \frac{a}{4}$, $q \ge 2$, $\frac{a}{3} \le q(d+1) \le \frac{a}{2}$, $\frac{3}{4} a \le M_A \le a - 1$ (both parities of $a$ checked), $b_1 \ge 4$ even, $b_1 \le m - 1$ ($\frac{25}{72}(m+1) < \frac{m}{2}$ for all $m \ge 3$), $a' - 2d + t - 1 \ge \frac{31}{48} a - 3 > \frac{a}{2}$ (at $a = 24$: $12.5 > 12$), $N \le a^2 / 6 < 2^a$. Disjointness of $(e_i + V_{i,j}) \setminus \{e_i\} = \bigsqcup_{k=1}^d H_{i,j,k}$, linear independence of $T^*$, pairwise distance $d_A^{L_0}(w_{i,j}, w_{i',j'}) \ge 2\lceil d/2 \rceil \ge d = P + 1 > P$, and constant $\frac{2}{45} > \frac{1}{25}$ all verified cleanly.
- **Part (b) (Bridging-Free Subspace-Packed Tower for $\mathbb E[\kappa_\rho]$):** Audited with special care for any possible bridging path through $T_1$ (arbitrarily entangled!), $T_{\mathrm{rem}} \otimes \{\sigma_{j'}\}$, or other towers:
  - Parameter bounds at $a \ge 64, \rho \le \lfloor a/16 \rfloor, 2^{\rho+1} \le a/4$: $q \in [2, a/8]$, $M_A \in [\frac{3}{4} a, a - 1]$, $|T_1| + |T_{\mathrm{rem}}| + N \le \frac{5}{8} a^2 + \frac{5}{4} a + \frac{1}{4} < a^2 < 2^a$, $a' - d - u_0 + t - 1 \ge \frac{9}{16} a - 4 \ge \frac{a}{2}$ for $u_0 \le 3\rho + 2$.
  - Tower identity: $\frac{1}{2}(1 + (-1)^{y_1 + y_2 + y_1 y_2}) = \delta_{(0, 0)}(y_1, y_2)$ on $\mathbb F_2^2$, so the $r$-fold tensor product expands $|e_i\rangle$ in $2^r$ linearly independent real quadratic-phase stabilizer states $\psi_{i,j,c}$ of exact direction space $V_{i,j}$ (dim $d = 2\rho + 2$).
  - **Bridging-free check:** Because every tower term $u = \psi_{i,j,c} \otimes \sigma_j$ is a product state across $A | B$, `S41520`(a) applies against EVERY $w \in T^{(0)}(L_0)$ outside tower block $(i, j)$ (even entangled $w \in T_1$): $\pi_w^A \ge 3\rho + 3 \implies d_A^{L_0}(u, w) \ge \rho + 1$; $\pi_w^A \le 3\rho + 2 \implies \dim(V_{i,j} \cap \pi_A(V_w)) = \dim(V_{i,j} \cap U'_w) \le \frac{\rho+1}{2} \implies d_A^{L_0}(u, w) \ge \rho + 1 + \pi_w^A$; other tower blocks $(i', j') \ne (i, j) \implies d_A^{L_0}(u, w) \ge 3\rho + 3$. Hence **zero** edges in $\mathcal G_\rho(\bar T_A^{(0)}(L_0))$ leave any surviving tower block $(i, j)$, yielding $\mathbb E_{L_0}[\kappa_\rho] \ge c_m N > \frac{\epsilon}{25 \cdot 2^{\rho + 1}} |T^*|$. Completely airtight!
- **Part (c):** Verified via `S37385` + `S37700`; at $\rho \le \lfloor (\frac{8}{15} - \beta - \delta)\log_2 m \rfloor$, $2^{\rho+1} \ll a/4$ and $\frac{m^{-\beta}}{25 \cdot 2^{\rho+1}}|T^*| \ge \frac{1}{50} m^{2/3 + \delta - o(1)} \gg m^{2/3}$.
- **Part (d):** Directly verified from `S41122`(a)(3) ($|Y_i| \le |N(H_i, 0)| \le 2 r$ for $\dim H_i \ge t$, $\Lambda(\lfloor K/2 \rfloor) = \Omega(\Lambda(K))$, $\delta(x, y) \ge H_0 \implies \kappa_\rho(X) = K$ for $\rho < H_0$) and `S41122`(b)(3) ($\dim \ge 1 \implies |Y_i| \le 4 N \implies \mathcal C_{\mathrm{cp}}(X; P) \ge \frac{K}{4 N}$).
- Frontmatter is completely clean (no open conjectures in `uses:`; update `S41360` $\to$ `S41520` at adoption).

---

### 2.3 `S41362` — Multi-Pauli Code-Projector R5 & Multi-Scale Directional Ball/Packing Rigidity: **Correct**

Every step, edge case, constant, and frontmatter field was audited from scratch:
- **Frontmatter check:** Open conjecture `S38980` (`PBIL_\eta`) is properly placed in `related:`, **NOT** in `uses:`, and (c.2) states the inequality $f(c) < (1 + \eta) g$ directly without citing `S38980` in `## Statement`. All cards in `uses:` are definitions or proved/refereed theorems.
- **Part (a) (Code-projector R5 & killing expectation):**
  - Information set $I \subseteq A$ ($|I| = s$) of $V = X(G)_A$ plus one witness coordinate $p_i \in A \setminus I$ per basis vector $u_i$ gives $|D| \le 2 s \le a - 1$ with $|v_D| \ge 2$ for every $v \in V \setminus \{0\}$ (even if $p_i = p_{i'}$). Because $|(x_A)_D| \le 1 < 2 \le |v_D|$ on $W_a$, $\langle 0_D | Q(W_a \otimes \Phi) = 0$ for every $Q \in G \setminus \{I\}$, giving $\langle 0_D | \Pi_\chi(W_a \otimes \Phi) = 2^{-s} W_{A \setminus D} \otimes \Phi$.
  - For every stabilizer state $w$, every Hermitian $Q \in H_w = \{Q \in G : Q w = \pm w\}$ has eigenvalue $\mu_w(Q) \in \{\pm 1\}$ ($\mu_w \in \widehat{H_w}$), while every $Q \in G \setminus H_w$ anticommutes with some $P \in \mathrm{Stab}(w)$ and has $\langle w | Q | w \rangle = 0$; hence $\|\Pi_\chi w\|_2^2 = 2^{d_w - s}\|w\|_2^2 \mathbf 1_{\chi|_{H_w} = \mu_w}$, proving $\Pr_\chi[\Pi_\chi w = 0] = 1 - 2^{-\dim(\overline G \cap L_w)}$ exactly. Averaging the rank drop over $\chi \in \widehat G$ proves (a.3).
- **Part (b) (Uniform directional ball-size cap):** Lifting $s$ elements of $M_u^{\mathrm{even}}$ with independent $X_A$-parts to $G \le \mathrm{Stab}(u)$ gives $-I \notin G$, $|G| = 2^s$, $\dim V = s$, min weight $\ge 2$, and $\overline G \cap L_w = \overline G \cap (M_u^{L_0} \cap M_w^{L_0})$ of dimension $\ge s - d_A^{L_0}(u, w) \ge 1$ for all $w \in B_{d_A^{L_0}}(u, s - 1) \cap T^{(0)}(L_0)$. Checked edge case $G_a^{(2s)} = 0$ (vacuous since $w = u$ alone would give $1 - 2^{-s} \ge \frac{1}{2} > 0$) and integer rounding at $s \ge 2, G_a^{(2s)} \ge 1$ ($2^{1-s} \le \frac{1}{2} < 1 \implies |B| \le 2 G_a^{(2s)} - 1$).
- **Part (c.1) & (c.2):** Checked all boundary cases ($m = 12, c = 8, c = 16$), $\lfloor c'/2 \rfloor \ge \lfloor c/4 \rfloor \ge 2 s$ for $c' > c/2$, slice service ($|T_{\ge s}| > \frac{3}{8} g$ and $|T_{\mathrm{fat}}| > \frac{3}{4} g$), greedy packing (distinct picks have $d_A^{L_0} \ge s \ge 1$, hence map to distinct vertices of $\bar T_A^{(0)}(L_0)$), and exact constants $\frac{m g}{80 s K}$, $\frac{3}{20 \eta}$, $\frac{c}{40 s \eta}$.
- **Part (d) (`S41240`(b.2) upgrade):** Checked $L - s \ge \frac{3m - 12}{16} > \frac{m}{8}$ for $m \ge 16, s \le \lfloor m/16 \rfloor$; double sum $\sum G_{a_t}^{(2s)} \le s K$; Markov count mod $3$ (leaving $\ge \lceil (L - s)/3 \rceil \ge \lceil m/24 \rceil \ge 1$ stages); $G_{a_t}^{(2)} = 0$ edge case (still obeys $\max \pi_w^A \le 1$, and impossible at $K \le m g / 24$); and $K \le \frac{m g}{24} < 2 m g$ ensuring $H_K^{\mathrm{sub}} \le K^{1/2} 2^{C_0 \sqrt{\log_2(2 m g)}}$. Completely airtight.

---

### 2.4 `S41363` — Layer-1 Exact-Optimality Rigidity, $W_8 \le 5$, Pure-Junk $\Delta = 4$, & $m^2/4$ Amplification: **Wrong** (salvageable) $\to$ **`S41521`**

Our audit verified parts (a.1)–(a.2) and (c) completely, but uncovered **one false statement in (a.3)** and **two genuine proof gaps in (b) and (d)**, all cleanly repaired in replacement card **`S41521`**:

1. **Parts (a.1)–(a.2) ($X$-intersection-one & $\mathbb Z_4$-phase flat-vanishing):** Verified completely!
   - $\chi_{u, w} : L_u \cap L_w \to \{\pm 1\}$ has $\ker(\chi_{u, w}) \subseteq \mathcal Z_m$ by (a.1), giving $\dim X(L_u \cap L_w) \le 1$ (and $= 0$ if $A_u \cap A_w = \emptyset$ via $Z^z$ separating $A_u, A_w$).
   - Checked the full $\mathbb Z_4$-phase shift identity $i^{L(x+v)} = i^{L(x)} i^{L(v)} (-1)^{L(x) L(v)}$ on all $4$ pairs, verified $B_\phi(v, x) = B_w(v, x) + B_u(v, x) \pmod 2$ on $U = V_u \cap V_w$, confirmed that agreement of $B_u(v, \cdot)$ and $B_w(v, \cdot)$ on $U$ is equivalent to existence of a common $z \in \mathbb F_2^m$ with $\overline{X^v Z^z} \in L_u \cap L_w$, and verified $\dim \ker(T_B) \ge 2 f - D \implies f \le \frac{D + 1}{2}$. Completely airtight!

2. **FALSE STATEMENT IN `S41363`(a.3) (missing $G \cap \mathcal Z_m = \{0\}$):**
   - `S41363`(a.3) states: *"for every $u \in T$ and every subgroup $G \le L_u$ with $\dim X(G) = s \in [1, \min(\dim V_u, \lfloor (m-1)/2 \rfloor)]$, $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$..."*
   - **Explicit counterexamples:**
     1. At $m = 4$, $W_4 = \frac{1}{2} u_4 + \frac{1}{2} v_4$ (exact optimal odd-canonicalized, $|T| = 2$), take $u = u_4$ and $G := \langle X^{\mathbf 1_4}, Z^{\mathbf 1_4} \rangle \le L_{u_4}$. Then $\dim X(G) = s = 1 \in [1, \min(3, 1)]$, $\dim G = 2$, and $G \le L_{u_4} \cap L_{v_4}$, giving
        $$\sum_{w \in T}\big(1 - 2^{-\dim(G \cap L_w)}\big) \ = \ \frac{3}{4} + \frac{3}{4} \ = \ \frac{3}{2} \ > \ 1 \ = \ s!$$
     2. At $m = 6$, $W_6 = \pi_{\{1,2\}} + \pi_{\{3,4\}} + \pi_{\{5,6\}}$ ($|T| = 3$), take $u = \pi_{\{1,2\}}$ and $G := \langle X_1 X_2, Z_3 Z_4, Z_5 Z_6 \rangle \le L_u$. Then $\dim X(G) = s = 1$, $\dim G = 3$, and $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) = \frac{7}{8} + \frac{3}{4} + \frac{3}{4} = \frac{19}{8} > 1 = s$.
   - **Cause & fix (`S41521`(a.3)):** `S41362`(a) requires $|G| = 2^s$ AND $\dim X(G)_A = s$, i.e. $G \cap \mathcal Z_m = \{0\}$ ($\dim G = \dim X(G) = s$). Adding $G \cap \mathcal Z_m = \{0\}$ makes both $\sum_{w \in T}(1 - 2^{-\dim(G \cap L_w)}) \le s$ and $|N(G, s - 1)| \le 2$ ($s = 1$), $\le 2 s - 1$ ($s \ge 2$) exact!

3. **Part (b) ($W_8$ dimension ceiling $\le 5$) — GENUINE PROOF BUG IN FACT 2 ($d = 5, s = 4$) REPAIRED:**
   - **Fact 1 ($d \in \{4, 5\}$):** Verified completely (quadratic weight spectrum on $\mathbb F_2^5$ has min nonzero weight $8 > 6$; on $\mathbb F_2^4$ only weight $4$ is $\le 5$, occurring solely on a $2$-flat, which cannot consist of $4$ weight-$1$ points).
   - **Fact 2 ($d \in \{5, 6\}$):** Bullets $s = 0$ (two-circles + hyperplane $\{L_j = 0\}$ + (a.2) flat-vanishing), $1 \le s \le d - 2$ ($Q(3) = 4$, `S4485`), and $s \ge 5$ ($\beta(4) = 4$, `S39907`(b)) verified completely.
   - **BUG FOUND IN FACT 2 BULLET 4 ($d = 5, s = 4$):** Line 25 (§1.4, line 241) claims that on the two $4$-flats $H_0 = \{L = 0\}$ and $H_1 = \{L = 1\}$, *"the counts of points in $Z$ must sum to $28$ while each count lies in the $\mathbb F_2^4$-quadratic level-set spectrum $\{0, 4, 6, 8, 10, 12, 16\}$."* This is unjustified because $Z \cap H_b$ is only a **subset** of the level set $S_b := \{x \in H_b : \psi_j(x) \in \{1, \pm i\}\}$ (on the $4$ points of $F \setminus Z = F \cap \Lambda_1$, $1 + u(x) + v(x) = 1/h_1(x) \ne 0$ does **not** prevent $\psi_j(x)$ from still taking values in $\{1, \pm i\}$!).
   - **CLEAN REPAIR OF FACT 2 AT $d = 5, s = 4$:** Since $Z \subseteq S_0 \sqcup S_1$, we have $|S_0| + |S_1| \ge |Z| = 28$. Because each $S_b$ is the zero-set of a quadratic Boolean polynomial on the $4$-flat $H_b$, $|S_0|, |S_1| \in \{0, 4, 6, 8, 10, 12, 16\}$. Since $12 + 12 = 24 < 28$, we **must** have $\max(|S_0|, |S_1|) = 16$, meaning $S_b = H_b$ for some $b \in \{0, 1\}$. Thus $h_j / h_1$ is **constant on the entire $4$-flat $H_b \subseteq F \subseteq A_{w_1} \cap A_{w_j}$**, directly contradicting (a.2) flat-vanishing since $\dim(V_{w_1} \cap V_{w_j}) \le 6 \implies f = 4 > \frac{6 + 1}{2} = 3.5$!
   - **Case 1 ($\dim V_{w_1} = 7$) and Case 2 ($\dim V_{w_1} = 6$):** All cases ($r = 4, 3, 2, 1$ in Case 1; $r = 3, 2, 1, 0$ in Case 2) verified line-by-line! Two minor omitted trivial subcases should be noted for completeness:
     - In Case 1 ($r = 1$, $H_2 \cup H_3 \cup H_4 = O_8$): on the resulting $5$-flat $U$ where $w_1 + w_j = W_8|_U$, if $U \not\subseteq A_{w_j}$ then $w_j$ misses a $4$-flat $U' \subset U$, leaving $w_1 = W_8$ alone on a $4$-flat (impossible, $16 > 5$).
     - In Case 2 ($r = 2$, $s \in \{1, 2\}$): if $A_{w_4} \cap H_1 = \emptyset$ (i.e. $w_4|_{H_1} = 0$), then $w_1 + w_2 + w_3 = W_7$ on $O_7$ (at $s = 1$, contradicting $\beta(6) \ge Q(5) \ge 5$) or $w_1 + w_2 + w_3 = W_6$ on $O_6 \times \{00\}$ (at $s = 2$, contradicting $\beta(5) = 4$).
   With these repairs, $\max_{w \in T} \dim V_w \le 5$ on $W_8$ is **100% PROVED**.

4. **Part (c) (Pure-junk $\Delta_w = 3$ on $W_{12r}$ and $\Delta_w = 4$ on $W_{16r}$):** Verified both algebraically AND computationally via `run_capped.py` (exact error $0$, full matrix rank $6$ and $8$, support weights $\{3, 9\}$ and $\{3, 9, 15\}$, giving $I_w = \emptyset$ and $\Delta_w = 3, 4$).

5. **Part (d) ($m^2/4$ Amplification Lemma) — MISSING ZERO-VECTOR HYPOTHESIS FOR $r \ge 2$:**
   - Line 25 (§1.4, line 264) claims that $(\iota_s \otimes \iota_t)(T_k)$ are *"disjointly supported across $(s, t)$"* and *"every bottom term has $|x_A| \ge 3$ and $|x_B| \ge 3$."*
   - **Why this fails without $0^k \notin \pi_A(A_w), \pi_B(A_w)$:** Since $\iota_s : \mathbb F_2^k \hookrightarrow \mathbb F_2^{3kr}$ is linear, $\iota_s(0^k) = 0^{3kr}$ for **every** $s \in [r]$! Thus if any term $w \in T_k$ contains $0^k \in \pi_A(A_w)$ or $0^k \in \pi_B(A_w)$, the $r^2$ embedded blocks are **not** disjointly supported and do **not** satisfy $|x_A|, |x_B| \ge 3$. Worse, if $\gamma(k, k) \le k^2/4 - 3$ (not ruled out unconditionally since `S0339` is open), splitting $|e_1, e_1\rangle = (|0^k, 0^k\rangle + |e_1, e_1\rangle) - |0^k, 0^k\rangle$ produces a linearly independent $T_k$ of exact size $k^2/4$ containing $|0^k, 0^k\rangle$, whose $r \ge 2$ embedding in Line 25's construction produces $r^2$ **duplicate** copies of $|0^{3kr}, 0^{3kr}\rangle$ and **fails linear independence**!
   - **Clean fix (`S41521`(d)):**
     - At **$r = 1$** ($m = 3 k$), NO $0^k$-avoidance hypothesis is needed: there is only one bottom block $(\iota_A \otimes \iota_B)(T_k)$, and every vector in $\mathrm{im}(\iota_A)$ has Hamming weight divisible by $3$ (never $1$), so evaluating at $(e_i, e_j)$ and $(e_i, \mathbf 1_{Q_q})$ still kills every bottom term and forces linear independence, and $I_{\tilde w}^A = \emptyset$ still holds since $0 \ne 1$.
     - At **general $r \ge 1$** ($m = 3 k r$), assuming $0^k \notin \pi_A(A_w)$ and $0^k \notin \pi_B(A_w)$ for all $w \in T_k$ (which holds automatically for every odd-canonicalized $T_k$, including every optimal $T_k$ after `S41125`(d)) guarantees $|x_{A_s}| \ge 3$ and $|x_{B_t}| \ge 3$ on all bottom terms, making the $r^2$ blocks genuinely pairwise disjointly supported and the full decomposition linearly independent.

---

### 2.5 `S41364` — Exact Bipartite Target-Coverage Law & Non-NORM-BASED High-$\pi^A$ Dichotomy: **Correct**

Both parts were re-derived from scratch and verified across all edge cases:
- **Part (a):** Rank–nullity gives $r_w = \pi_w^A - k_w^A = \pi_w^B - k_w^B = \dim(V_w / (V_w^A \oplus V_w^B)) \ge 0$ and partitions $A_w = \bigsqcup_{t \in \mathbb F_2^{r_w}} (F_t^A \times F_t^B)$ into pairwise disjoint cosets of $V_w^A$ and $V_w^B$. Because the unit-vector blocks $F_t^A \cap \Lambda_1^A$ live on pairwise disjoint coordinate sets across $t \in T_+$, the differences $\{e_i + e_{i_t}\}$ are linearly independent in $V_w^A$, giving $X \le k_w^A$ (symmetrically $Y \le k_w^B$), while $M + X \le |\pi_A(A_w) \cap \Lambda_1^A| \le k_w^A + r_w + 1$. Then $\sum x_t y_t \le X Y$ gives $|S_w| = M + X + Y + \sum x_t y_t \le (k_w^A + 1)(k_w^B + 1) + r_w$. Sharpness construction verified for all $k^A, k^B, r \ge 0$ (including $0$'s), as well as the $W_a \otimes W_b$ sum corollary.
- **Part (b):** All terms with $\pi_w^A \le \tau$ form a clique in $\mathcal G_{2\tau}(\bar T_A^{(0)}(L_0))$ by `S41123`(a.1), giving $\kappa_{2\tau} \le 1 + N_{>\tau}^\pi(T)$ (valid even when $T^{(0)}(L_0) = \emptyset$). Substituting $\rho = 2\tau \ge 2$ and $\kappa_*' = 1 + \kappa_* \ge 1$ into `S41043`(a.3) yields $49152 \cdot (2\tau) = 98304\,\tau$. For $98304 K^3 < (m g)^2$, $\tau_* = \lceil \frac{(m g)^2}{98304 K^3} \rceil - 1 \ge 1$ strictly satisfies $98304\,\tau_* < \frac{(m g)^2}{K^3}$, giving the exact contrapositive (and $\Omega(m^{4/5})$ terms with $\pi_w^A = \Omega(m^{2/5})$ at layer 2, $K = m^{6/5}$, with zero use of Lemma Q / `S2303`).

---

## 3 Novelty / Duplication Check, Attempts Log, and Sharpest Next Move

- **Novelty / duplication:** Checked against `ledger/OBJECTS.md` and Wave 1–4 Round 62 cards; all 5 cards are genuinely novel (extending `S37940`, `S41122`, `S41123`, `S41125`, `S41240`, `S41241`). No OPEN cards were proposed.
- **Attempts log:** Line 25's `## Attempts` entries for `S40841`/`S40410`, `S40803`, `S37881`, `S37911`, `S37942`, `S38297`, and `S38980` are cleanly formatted per `ledger/README.md` (at adoption, cite `S41520`/`S41521` in place of `S41360`/`S41363`).
- **Temporary verification scripts:** Zero files written (checks ran inline through `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10`).
- **Sharpest next mathematical move:** With `S41520` + `S41361` sealing universal/non-exact/closure-only attacks on $\kappa_\rho$ and $\mathcal C_{\mathrm{cp}}$, the single sharpest concrete algebraic target is **Layer-1 exact-optimality dimension rigidity** (`S41521`(a)–(b)): extend the non-NORM-BASED $W_8$ ceiling ($\max \dim V_w \le 5$) to decide whether **$\max \dim V_w \le 4$ on $W_8$** (and more generally $\max \dim V_w = O(1)$ on all exact optimal odd-canonicalized decompositions of $W_m$!). By `S41521`(d), either an exact-size $k^2/4$ example with $\pi_w^A \ge 5$ breaks universal `BJ^{(4)}` at $m^2/4$, or a general Layer-1/small-drop Layer-2 algebraic ceiling $\pi_w^A = O(1)$ directly settles existential `BJ^{(c_{\mathrm{fl}})}` (`S40841`) and breaks $m^{6/5}$ and $n^{32/25}$!

---

## 4 Hand-back Summary

- Referee report: `attacks/round62-dicke-beyond-32-25/29-referee-25.md`
- Replacement cards in `attacks/round62-dicke-beyond-32-25/cards-29/` (IDs `S41520`–`S41521`; `S41522`–`S41559` free):
  1. `cards-29/S41520-higher-field-spread-decompositions-and-exact-size-kappa5-common-pauli-barriers-corrected.md` (replaces `S41360`)
  2. `cards-29/S41521-layer1-exact-optimality-X-intersection-one-W8-ceiling-pure-junk-Delta4-and-m2-over-4-amplification-corrected.md` (replaces `S41363`)
