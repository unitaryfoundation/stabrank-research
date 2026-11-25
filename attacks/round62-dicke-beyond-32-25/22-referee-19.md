# Round 62, Referee 22 Audit of Line 19 (`19-non-mst-common-pauli-and-exact-pruning.md`, cards `S41120`–`S41125`)

Status: DONE. **Headline verdict: ALL SIX main theorems and barriers STAND.** Line 19's core breakthroughs — Subspace-Shrinking Closure (`S41120`, via the completely valid post-face-restriction CNOT rotation), Greedy Subspace-Shrinking Clusters & exact-optimality dimension caps (`S41121`), the devastating 100% non-NORM-BASED realizable disjoint-cycles & unit-step ($\Lambda \equiv 1$) single-Pauli barrier (`S41122`), non-NORM-BASED common-Pauli covering rigidity (`S41123`), the spread/box calibrations and near-optimal zero-junk spread barrier (`S41124`), and the exact-optimal chain / $W_{18r} \otimes W_{18r}$ $\Delta^A = 4$ / odd-parity canonicalization barriers (`S41125`) — are all mathematically true.

Our adversarial re-derivation uncovered **one genuine proof gap** (in `S41124`(a)(2): Line 19 applied a nonexistent Clifford mapping *orthogonal* $\delta = 4$ stabilizer states to non-orthogonal states $|0^{2m}\rangle, |+^4 0^{2m-4}\rangle$ and only checked $w'_1 \in \mathrm{span}\{w_1, w_2\}$ instead of arbitrary 2-term rewrites $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$ — **we close this gap completely in §2.5 below**), **one undefined/frame-dependent notation bug** (in `S41121`(a)'s directional specialization: $\delta_{I'}^\pm(u, w)$ is undefined in `uses` and depends on the chosen Lemma F Clifford $g_c$), and **one minor frontmatter `uses` omission** (`S40841` cited in `S41125`(c.2) Statement but missing from `uses`). Corrected replacement cards **`S41240`** (for `S41121`) and **`S41241`** (for `S41124`) are placed in `cards-22/`.

---

## Card-by-Card Verdict Table

| Card | Title (short) | Verdict | Replacement / Action |
|---|---|---|---|
| `S41120` | Theorem SSC & TSSC (Subspace-Shrinking Closure) | **Correct** | Adopt as-is. CNOT-after-face-restriction proof is 100% airtight. |
| `S41121` | Theorem GSSC & exact-optimality dimension caps | **Correct with fixes** | Adopt **`cards-22/S41240`** (defines frame-relative $\delta_{I'}^\pm(w)$ inline, adds `S40407` to `uses`). |
| `S41122` | Realizable non-MST & unit-step ($\Lambda \equiv 1$) barrier | **Correct** | Adopt as-is (see §2.3 for explicit $q_k \ge c(r)$ subcase check). |
| `S41123` | Non-NORM-BASED common-Pauli covering rigidity | **Correct** | Adopt as-is. |
| `S41124` | Spread/box calibration of `S41043` & spread barrier | **Gap** (Statement true; proof of (a.2) broken & repaired) | Adopt **`cards-22/S41241`** (repaired proof of (a.2) in §2.5, inline definitions, quantifiers). |
| `S41125` | Exact-optimal chain, $W_{18r}^{\otimes 2}$ $\Delta^A=4$, odd-parity | **Correct with fixes** | Adopt `S41125` adding `S40841` to frontmatter `uses` (statement & proof 100% airtight). |

---

## 1 Inputs Read

- Protocol & brief: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/OBJECTS.md`.
- Line 19 report & all 6 proposed cards: `19-non-mst-common-pauli-and-exact-pruning.md`, `cards-19/S41120`–`S41125`.
- Round 62 cited cards: `cards-01/S40400`, `S40401`, `S40406`, `S40407`; `cards-06/S40603`; `cards-09/S40720`, `S40721`, `S40724`, `S40727`; `cards-11/S40802`, `S40803`; `cards-12/S40840`, `S40841`; `cards-15/S40964`; `cards-17/S41040`, `S41041`, `S41042`, `S41043`.
- Ledger cited cards: `S0030`, `S0301`, `S0314`, `S0318`, `S0319`, `S35500`, `S35820`, `S35821`, `S36330`, `S36660`, `S36780`, `S36820`, `S37300`, `S37385`, `S37700`, `S37883`, `S37940`, `S38680`.
- Private directories `writeup/dicke-proxy/` and `attacks/dicke-program/` were never accessed.

---

## 2 Adversarial Card-by-Card Audit

### 2.1 `S41120` — Subspace-Shrinking Closure (Theorem SSC & TSSC): **Correct**

Every step was re-derived from scratch with particular focus on the CNOT face reduction and all boundary cases:

1. **Step 1 (Frame reduction to $L_u = \mathcal X_{N_q}$):**
   - For an information set $I' \subseteq B$ of $\pi_B(V_u)$, $\pi_{I'}|_{\pi_B(V_u)} : \pi_B(V_u) \xrightarrow{\sim} \mathbb F_2^{I'}$ is a linear isomorphism. Since $H \le L_u \implies X(H) \le X(L_u) = V_u$, we get $d_0 := \dim \pi_{I'}(X(H)) = \dim \pi_B(X(H))$ identically. Under either hypothesis (1) or (2), $d_0 \ge J + 1$, so by pigeonhole some $I'_r$ has $|I'_r| \ge 2$ and $Y^* := \bigcup_{r=1}^J Y_{I'_r} \subseteq Y$ is nonempty.
   - Lemma F (`S37300`) applies $g = I_{I'} \otimes g_c$ on $c = [N_q] \setminus I'$, which acts fibrewise on each $\{x_{I'}\} \times \mathbb F_2^c$, hence preserves vanishing on $Y^*$ (in both directions, required when undoing the transform for TSSC (b.1)!), zero-sum freeness, $\pi_{I'}(X(H))$, and all symplectic Lagrangian intersections.
   - Next, $D_{gu}^{-1}$ is a diagonal Clifford ($Z, S, CZ$ gates) mapping $gu \mapsto \lambda_0 |+\rangle^{\otimes N_q}$; multiplying every $|x\rangle$ by a phase preserves vanishing on $Y^*$, zero-sum freeness, ALL Pauli $X$-parts ($D X^v Z^z D^{-1} = \pm X^v Z^{z + M v}$), and Lagrangian intersections. After renaming, $L_u = \mathcal X_{N_q}$ and $H = \{X^v : v \in E\}$ with $E = X(H)$ and $\dim \pi_{I'}(E) = d_0$.

2. **Step 2 (Coset Fourier bound & pure-algebraic part (c)):**
   - Because $H$ consists solely of pure-$X$ Paulis $X^v$ ($v \in E$) with $X^{v_1} X^{v_2} = X^{v_1 + v_2}$ (no phase cocycle!), for every $w \in S$ the map $\varepsilon_w : E_w \to \{\pm 1\}$ defined by $X^v w = \varepsilon_w(v) w$ is an exact group homomorphism, giving $w(x + v) = \varepsilon_w(v) w(x)$ for all $v \in E_w$.
   - At $R = 0$, $E_w = E$, so $|\mathrm{supp}(\widehat{F_x})| \le |S|$. For general $R \ge 0$, $\mathrm{codim}_E(\ker \varepsilon_w) \le R + 1$, so $|\mathrm{supp}(\widehat{F_x})| \le |S| \cdot 2^{R + 1}$.
   - Edge case check: if some $I'_r = \emptyset$, removing empty blocks shrinks $J$ to $J' \le J$, only strengthening `S40400`'s lower bound $2^{\max(d_0 - J', 0)} \ge 2^{d_0 - J}$. Contradiction against zero-sum freeness holds in both cases, immediately proving (c) as well (zero dependence on Lemma Q / `S2303`).

3. **Step 3 (CNOT face reduction — CRITICAL AUDIT):**
   - **Why CNOT does NOT break Hamming-weight vanishing on $Y_{B'}$:** The CNOT unitary $U_A$ is applied **ONLY AFTER** restricting to a fixed codimension-$2$ face $W = \{x \in \mathbb F_2^{N_q} : x_a = x_b = 1\} \subseteq Y_{I'_r}$ ($a \ne b \in I'_r$), where the identity $f_U|_W \equiv 0$ holds **IDENTICALLY ON ALL $2^D$ POINTS** of $W \cong \mathbb F_2^D$ ($D = N_q - 2$). Applying any invertible unitary $U_A$ on $\mathbb C^{2^D}$ preserves $0$ identically and pulls back $U_A(f_S|_W) \equiv 0 \iff f_S|_W \equiv 0$, with no need to preserve Hamming weight!
   - **Check $D_E \ge 1$ and $R_W = \emptyset$:** If $F_W \ne \emptyset$, pick $w \in F_W$; then $\dim H \ge \mathrm{codim}_H(H \cap L_w) \ge R_2 \ge 108$, so $D_E = \dim(E \cap V_W) \ge \dim H - 2 \ge 106 \ge 1$. If $D_E = D$ ($R_W = \emptyset$), `S40406` and `S40603` explicitly allow $|R| = 0$ and remain valid.
   - **Check near side:** For $w \in S$ and $v \in E_w \cap E_W$, $v_a = v_b = 0$, so $X^v$ acts as $I$ on $\{a, b\}$ and commutes with $\langle 1_a 1_b |$, yielding $X_{[N_q]\setminus\{a,b\}}^v (w|_W) = \varepsilon_w(v)(w|_W)$. Conjugating by $U_A$ ($U_A X^v U_A^{-1} = X^{A v}$) makes $h_w = U_A(w|_W)$ invariant under $L_w^{\mathrm{inv}} \times \{0\}$ where $\mathrm{codim}_{\mathbb F_2^{D_E}}(L_w^{\mathrm{inv}}) \le R_1 + 1 =: \tau$. Since $u \in S$, $|S| = r + 1 \ge 1$.
   - **Check far side & $\delta_{E'}^\pm(g_w) \ge \mathrm{codim}_H(H \cap L_w) - 4$:** We independently re-proved `S40603`(a) for $|\varphi\rangle = |1_a 1_b\rangle$ ($L_\varphi = \mathcal Z_{\{a,b\}}$ of dim $2$): $L_{w|_W} = \{P \in \mathbb F_2^{2D} : \exists Q \in \mathcal Z_{\{a,b\}}, (P, Q) \in L_w\}$. Crucially, because $H_W = \{X^v : v \in E_W\}$ consists of pure-$X$ Paulis with $v_a = v_b = 0$, $H_W$ genuinely lies in $\mathbb F_2^{2D} \times \{0\}_{\{a,b\}}$, so the kernel of $M_w := L_w \cap (H_W \times \mathcal Z_{\{a,b\}}) \to \mathcal Z_{\{a,b\}}$ is $L_w \cap H_W$, giving $\dim(L_{w|_W} \cap H_W) \le \dim M_w \le \dim(L_w \cap H_W) + 2$. Since $L_w \cap H_W \subseteq L_w \cap H$,
     $$\delta_{E'}^\pm(g_w) = \dim H_W - \dim(L_{w|_W} \cap H_W) \ge (\dim H - \alpha_W) - \dim(L_w \cap H) - 2 = \mathrm{codim}_H(H \cap L_w) - \alpha_W - 2 \ge R_2 - 4.$$
   - **Check `S40406` threshold:** $G = R_2 - R_1 - 5 \ge \lfloor \Lambda(|F|) + \log_2 |S| \rfloor + \lceil \sqrt{2 \log_2(4|F|)} \rceil - 3 > \Lambda(|F|) - 4 + \log_2 |S| + \lceil \sqrt{2\log_2(4|F|)} \rceil \ge \Lambda(N') - 4 + \log_2 |S| + \lceil \sqrt{2\log_2(4 N')} \rceil$ and $G > 100 \ge 1$ (since $\Lambda(1) \approx 107.38 > 106$). Every hypothesis of `S40406` matches identically.

4. **Step 4 (Deduction of (a) and (b), including the $\Delta = \log_2 K$ test in (b.3)):**
   - Both integer gap conversions ($> H^{\mathrm{sub}} \iff \ge H^{\mathrm{sub}} + 1$) match Step 3's $+2$ exactly.
   - Edge-case test of (b.3) at $m_* = 1$, huge $K$, $\Delta = \log_2 K$: Since $\max_{x \ge 1} \frac{2 \log_2 x}{x} = \frac{2}{e \ln 2} < 1.07$, $\log_2(2 K) \le 2^{1.07 \sqrt{\log_2(2 K)}} \le m_*^{1/2} 2^{1.07 \sqrt{\log_2(2 K)}}$ for all $m_* \ge 1$, so $H_*^{\mathrm{sub}}(m_*) \le m_*^{1/2} 2^{(C/2)\sqrt{\log_2(2 K)}}$ holds uniformly in $K$ and $m_* \ge 1$, yielding $m_* \ge \Delta^2 2^{-C\sqrt{\log_2(2 K)}}$.
   - In (b.4), $m_* \ge 1 \implies \rho + d_{m_*} \ge 1$, so Step 2's general-$R$ branch applies cleanly even when hypothesis (1) held at $\rho = 0$.

---

### 2.2 `S41121` — Theorem GSSC & Exact-Optimality Dimension Caps: **Correct with fixes** $\to$ **`S41240`**

- **Part (a) (GSSC induction):** Re-derived cleanly. At every $0 \le i < k$, $d_i \ge (k - i) H_K^{\mathrm{sub}} + J + 1 \ge H_K^{\mathrm{sub}} + J + 1 > J + \lfloor \log_2 |N_i| \rfloor + 1$ (as $\Lambda(K) > 106$), so `S41120`(a) at $\rho = 0$ finds $v_{i+1} \in T \setminus N_i$ with $1 \le \mathrm{codim}_{H_i}(H_i \cap L_{v_{i+1}}) \le H_K^{\mathrm{sub}}$; linearity of $\pi_B \circ X$ gives $d_i - d_{i+1} \le H_K^{\mathrm{sub}}$, and $v_{i+1} \in N_{i+1} \setminus N_i$ gives $|N_{i+1}| \ge |N_i| + 1$. At $i = k$, lifting $H_k \le L_u$ to $G_k \le \mathrm{Stab}(u)$ and applying `S40720`(a) gives the Pauli $Q'$ fixing $\ge \lceil |N_k|/2 \rceil$ terms.
- **Defect found in directional specialization of `S41121`(a):** The closing sentence writes "swallows all $w \in T$ with $\delta_{I'}^\pm(u, w) = 0$ at step $0$", where $\delta_{I'}^\pm(u, w)$ is **not defined** in `S41121` or any card in its `uses`. Moreover, for entangled $u$, the preimage $H_0 = (D_{gu}^{-1} g)^{-1}(\mathcal X_{I'} \times \{0\}^c) \le L_u$ **depends on the choice of Lemma F Clifford $g_c$**: e.g., on $u = |\mathrm{Bell}\rangle_{1,2}$ with $I' = \{1\}, c = \{2\}$, taking $g_c = H_2$ gives $D_{gu} = CZ_{1,2}$ and $H_0 = \langle X_1 X_2 \rangle$, whereas taking $g_c = H_2 S_2$ gives $D_{gu} = S_1 CZ_{1,2}$ and $H_0 = \langle Y_1 Y_2 \rangle$! Both yield $d_0 = \pi_u^B = 1$, and once the full frame $(g, D_{gu})$ is fixed, $\delta_{I'}^\pm(w) := \mathrm{codim}_{H_0}(H_0 \cap L_w)$ matches `S40407`. Replacement card **`cards-22/S41240`** makes this explicit and adds `S40407` to `uses`.
- **Part (b) (exact-optimality & bounded-excess caps):**
  - (b.1) Layer-1 cap $\lfloor \Lambda(\lceil m/2 \rceil) \rfloor + 3$: Verified via `S40401`(2) at $\rho = 0, n = 1$ (handling $|B(u, 0)| \ge 2$ separately) + `S36780`(d) at $s = 1$ + R5 (`S37700` Lemma D0(iv)) + `S0030`. Bounded-excess cap $(2r + 2) H_K^{\mathrm{sub}} + 1$: verified via part (a) at $k = 2 r + 2$, yielding $\ge \lceil (2r + 3)/2 \rceil = r + 2$ fixed terms vs $\chi(W_{m-2}) = \lceil m/2 \rceil - 1$.
  - (b.2) Stagewise product cap: At $G_a = 0$, $\pi_u^A \ge 2$ gives $Q \in \mathrm{Stab}(u)$ with $|X(Q)_A| \ge 2$ (every $2$-dim subspace of $\mathbb F_2^A$ has a vector of weight $\ge 2$), contradicting $G_a = 0$ via R5 (100% purely algebraic). At $G_a \ge 1$, part (a) at $k = 2 G_a$ fixes $\ge G_a + 1$ terms, contradicting the definition of $G_a$.

---

### 2.3 `S41122` — Realizable Non-MST Common-Pauli & Unit-Step ($\Lambda \equiv 1$) Barrier: **Correct**

Every probabilistic count, group action, and edge case was audited line by line:

1. **Base cycle $C_0$ and cyclic Clifford $S_{\mathrm{cyc}}$:** Direct verification (and independent Python check at $r = 4, b = 3$) confirms $S_{\mathrm{cyc}}(v_k) = v_{(k+1) \bmod 2r}$ for all $k \in \mathbb Z_{2r}$ and $\delta(v_i, v_j) = \mathrm{dist}_{\mathrm{cyc}}(i, j) \cdot b$.
2. **Events $\mathcal E_1, \mathcal E_2, \mathcal E_3$:**
   - $\mathcal E_1$: At most $K + \binom{K}{2} = \frac{K(K+1)}{2} < K^2$ ($K \ge 2$) bad events, each of probability $\le 2^{-\binom{t}{2}} < \frac{1}{4 K^2}$ by `S40603`(b.2) (since $s := t - 1 \ge 1 \implies \binom{t}{2} = \frac{s(s+1)}{2} > \frac{s^2}{2} \ge \log_2(4 K^2)$), so $\Pr[\mathcal E_1^c] < \frac{1}{4}$.
   - $\mathcal E_2$ (**triple-cycle Pauli union bound**): For any fixed $Q \in \mathbb F_2^{2N} \setminus \{0\}$, $U_a^{-1}(Q)$ is uniform on $\mathbb F_2^{2N} \setminus \{0\}$ by transitivity of $\mathrm{Sp}_{2N}(\mathbb F_2)$, and $|\bigcup_{v \in C_0} (L_v \setminus \{0\})| \le 2 r (2^N - 1)$, so $p_Q \le \frac{2 r}{2^N + 1} < 2 r \cdot 2^{-N}$ independently across $a \in [m]$. Summing over $4^N - 1$ nonzero Paulis and $\binom{m}{3} < m^3/6$ triples gives
     $$\Pr[\mathcal E_2^c] < 4^N \cdot \frac{m^3}{6} \cdot (2 r \cdot 2^{-N})^3 = \frac{K^3}{6} 2^{-N} \le \frac{1}{6} 2^{-N/4} < \frac{1}{4}$$
     whenever $K \le 2^{N/4}$! Note that even if a Pauli stabilizes all $2 r$ vertices of a cycle (as happens for $U_a(\mathcal Z_{E_{\mathrm{rem}}})$ in (a)), hitting at most $2$ cycles caps $|\{w \in X : Q w = \pm w\}| \le 4 r$ for every $Q \in \mathcal P_N \setminus \{\pm I\}$ simultaneously.
   - $\mathcal E_3$: By `S41042`(a), $(3/5)^{m - 1} < 2^{-\frac{4}{3} \log_2(8 K)} < \frac{1}{8 K}$ for $m \ge \lceil 2\log_2(8 K) \rceil + 1$, giving $\Pr[\mathcal E_3^c] < \frac{1}{8}$.
3. **Arithmetic & edge cases in (a):**
   - $K = 2 r m$ is even, so $\lfloor K/2 \rfloor = K/2$; from `S36660`, $H_0 > \Lambda(K/2) > 105 \sqrt{K} > 16 \sqrt{K}$, hence $N \ge 2 H_0 \implies K < (N/32)^2 < 2^{N/4}$ for all $N \ge 100$.
   - $2(t - 1) < 10 + \log_2 K < \Lambda(1) + \log_2 K < H(1) \le H_0$, so $N - t + 1 > \frac{3}{2} H_0 > H_0$ and $\delta(x, y) \ge H_0$ for all $x \ne y \in X$.
   - **Clarification of an implicit subcase in the proof of (a)(2):** After conjugating $x \mapsto v_0$ and $C_a \mapsto C_0$ (so $H \le \mathcal Z_N$), $c(k) = \mathrm{codim}_H(H \cap L_{v_k}) = \dim \pi_{E_1 \cup \dots \cup E_k}(H)$ satisfies $c(0) = 0$, $0 \le c(k+1) - c(k) \le H_0$, and $c(r) \ge \dim H - (H_0 - 1)$. In the $\rho \le \dim H - t$ branch, when $q_k := \rho + d_k \le \dim H - t$ (so $M - k \ge K - 2 r \ge \lfloor K/2 \rfloor$ and $H(M - k) \ge H_0$), if $q_k < c(r)$ then taking the largest $j$ with $c(j) \le q_k$ gives $q_{k+1} \le c(j + 1) \le q_k + H_0$; if $q_k \ge c(r)$, then $w^*$ from $\mathcal E_3$ sits at $\dim H \le c(r) + H_0 - 1 \le q_k + H_0 - 1 < q_k + H_0$, so $q_{k+1} \le \dim H < q_k + H_0$ still holds!
   - *(Minor note: in the parenthetical gloss "$N^{4/3} \le K \le N^2 2^{-C_0\sqrt{\log_2(2 N)}}$", $N \ge 2 H_0$ is nonempty once $N$ is large enough, around $N \gtrsim 500$, for suitable absolute $C_0 > 0$; this does not affect the formal statement, which explicitly assumes $N \ge 2 H_0$.)*
4. **Arithmetic & edge cases in (b) ($\Lambda \equiv 1$):** At $N = 32$, $\lfloor 2^{32/4} / 64 \rfloor = 4 \ge 3$ and $t - 1 \le \lceil \sqrt{36} \rceil = 6 < 32$; for all $N \ge 32$, $t - 1 \le \lceil \sqrt{4 + N} \rceil < N$, so all $K$ Lagrangians are pairwise distinct. With $b = 1$ ($E_{\mathrm{rem}} = \emptyset$), $c(k)$ increases by $0$ or $1$ from $0$ to $\dim H$, hitting every integer in $\{\rho + 1, \dots, \dim H\}$ identically. 100% non-NORM-BASED and completely airtight.

---

### 2.4 `S41123` — Non-NORM-BASED Common-Pauli Covering Rigidity: **Correct**

Re-derived every part and edge case:
- **(a.1):** $(Z_B^z, 0) \in L_u \iff z \cdot x_B$ is constant on $A_u \iff z \in (\pi_B(V_u))^\perp$, so $(\pi_B(V_u) + \pi_B(V_w))^\perp \times \{0\} \subseteq M_u^{L_0} \cap M_w^{L_0}$. For $u, w \in T^{(0)}(L_0)$, $\dim M_u^{L_0} = \dim M_w^{L_0} = |B|$ (`S41042`(c)), yielding $d_B^{L_0}(u, w) \le \dim(\pi_B(V_u) + \pi_B(V_w)) \le \pi_u^B + \pi_w^B$.
- **(a.2):** Spanning-tree intersection bound (`S40720`(b.2)) + `S41042`(b) gives $\mathcal C_{\mathrm{cp}}(T^{(0)}(L_0); 2 M) \le \mathcal C(\bar T_B^{(0)}(L_0), 2 M) \le \frac{1}{M}\sum_{s=0}^{M-1}\kappa_s(\bar T_B^{(0)}(L_0))$; taking $\mathbb E_{L_0}$ proves the inequality, and `S40964`(b) directly gives $\mathcal C_{\mathrm{cp}}(T; N - 2) = 1$ vs $\ge K/10$ MST sets.
- **(b.1):** $\mathbb E[X] > \frac{2}{5}|T_0| \implies \Pr[X \ge \frac{1}{6}|T_0|] > \frac{7}{25} = 0.28 > 0.25 \ge \Pr[Y > 4 \mathbb E[Y]]$ (valid even when $R = \emptyset$, since `S41042`(a) covers $n = 0$); pigeonhole + `S40720`(b.2) gives $\ge \lceil |N_{i^*}|/2 \rceil \ge \frac{|T_0|}{48 \overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P)}$ fixed terms.
- **(b.2):** $c \ge 6 \implies P_c = \lfloor c/2 \rfloor - 2 \ge 1$; slice service yields $|T_{\mathrm{fat}}| \ge 2 g - K > (1 - \eta) g \ge \frac{3}{4} g > \frac{1}{2} g$ with $s_w^C \ge \lfloor c/2 \rfloor + 1 \implies \pi_w^C \ge \lfloor c/2 \rfloor = P_c + 2$; (b.1) + R5 yields $f(c) - f(c - 2) \ge \frac{g}{96 \overline{\mathcal C}_{\mathrm{cp}}}$.
- **(b.3):** Checked small boundary cases ($\ell = 2, m = 10$ gives $3 \ge 2.5$ stages; $\ell = 2, m = 11$ gives $3 \ge 2.75$ stages; in general $\ge \frac{\ell}{2}(\lfloor m/4 \rfloor + 1) > \frac{\ell m}{8}$ stages), checked `S35500`(a) with unequal $a_j \ge m_0$: $0.7^r m_0^r \le 0.49 \prod_{j=1}^r a_j$ forces $|T_{\mathrm{full}}| > 0.02 g = \frac{1}{50} g$ with $\pi_w^B \ge P_i + r + 1$; $P_i \ge \lfloor 0.3 r m_0 \rfloor \ge 0.2 r m_0 \ge \frac{\ell m}{20}$; telescoping gives $\overline{\mathcal C}_{\mathrm{cp}} > \frac{\ell m}{19200}$.
- **(b.4):** $m \ge 8 \implies L = \lfloor m/4 \rfloor \ge m/8$, every $a_i = m - 2 i > m/2$, $a_{L-1} - 2 \ge m/2 > 0$; $\frac{a_i g}{2 K_i} > \frac{m g}{4 K} \ge 6 \implies P_{a_i} = \lceil \frac{a_i g}{2 K_i} \rceil - 3 > \frac{m g}{4 K} - 3 \ge \frac{m g}{8 K} \ge 3$; telescoping gives $\overline{\mathcal C}_{\mathrm{cp}}^{(0),\mathrm{avg}}(T; P_a) \ge \frac{m g}{768 K}$. Completely airtight.

---

### 2.5 `S41124` — Spread & Box Calibration of `S41043` and Near-Optimal Spread Barrier: **Gap** (Statement true; proof of (a.2) repaired) $\to$ **`S41241`**

- **Parts (a.1), (a.3), (b.1)–(b.3), (c), (d):** All verified cleanly!
  - Pair distance $\delta(\pi_{\{p,q\}}, \pi_{\{p',q'\}}) = 2$ for distinct pairs: exact.
  - Exact Lagrangian transversality $\Pr_{L_0}[L_{\beta_w} \cap L_0 = \{0\}] = \frac{\prod_{j=1}^m 2^j}{\prod_{j=1}^m (2^j + 1)} = c_m > \frac{2}{5}$: exact equality.
  - Explicit $1$-good $L_0 = \bigotimes_{k=1}^{m/2} \langle Y_{2k-1}, X_{2k} \rangle$ for $T_{\mathrm{pair}}$: verified $L_0 \cap L_{\beta_j} = \{0\}$ for all $j$ simultaneously.
  - `S0319`: every term has $\pi_w^A \in \{0, 2\}$ (since CNOT embedding preserves $\dim V$), so `S41123`(a.1) gives $\kappa_4 \le 1$.
  - `S37940`(b) and `S37883` ($n \ge 7$): $K^{2/3} = m^2/4$ distinct block-$A$ pairs each appearing $m/2$ times gives $\frac{2}{5} K^{2/3} < D_A^{(0),\mathrm{avg}} \le K^{2/3}$, $D_A^* \ge K^{2/3}$, and $\kappa_2 \le 1$.
  - Part (c) edge-case check on "$a \ge 16$": Although the hypothesis says $m \ge 16$ and $a \in [\lceil m/2 \rceil, m]$, the condition $\epsilon \gamma(a, m) \ge 2(a + 1)$ with $\epsilon \le \frac{1}{4}$ and $\gamma(a, m) \le \frac{a + 1}{2} \lceil m/2 \rceil$ (`S0318`) forces $\frac{1}{8} \lceil m/2 \rceil \ge 2 \implies \lceil m/2 \rceil \ge 16 \implies m \ge 31$ and $a \ge 16$ automatically! All remaining inequalities ($b_1 \le \lfloor a/2 \rfloor$, $q \ge 2$, $q b_1 > a/2$, support disjointness of the $q + 2$ blocks, $16/85 > 1/6$, $32/425 > 1/15$) and part (d) check out cleanly.

- **CRITICAL PROOF GAP FOUND IN `S41124`(a)(2):**
  Line 19's proof of 2-term exchange rigidity of $T_{\mathrm{spread}}^{(2)}$ (lines 249) has **two separate errors**:
  1. *Nonexistent Clifford:* It claims to apply a Clifford mapping $w_1 \mapsto |0^{2m}\rangle$ and $w_2 \mapsto |+^4 0^{2m-4}\rangle$. Because $w_1, w_2 \in T_{\mathrm{spread}}^{(2)}$ have **disjoint supports**, they are **orthogonal** ($\langle w_1 | w_2 \rangle = 0$), whereas $\langle 0^{2m} | +^4 0^{2m-4} \rangle = 1/4 \ne 0$; no unitary maps $(w_1, w_2)$ to $(|0^{2m}\rangle, |+^4 0^{2m-4}\rangle)$.
  2. *Wrong scope of rewrite:* Showing that $\mathrm{span}\{w_1, w_2\}$ contains no third stabilizer state does **not** prove that $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$ has no nontrivial solution, because $w'_1, w'_2$ need not lie in $\mathrm{span}\{w_1, w_2\}$ (e.g., $|00\rangle + |11\rangle = |++\rangle + |--\rangle$).

- **COMPLETE REPAIRED PROOF OF `S41124`(a)(2) / `S41241`(a)(2):**
  Let $w_1, w_2$ be any two orthogonal stabilizer states on $n$ qubits with $\delta(w_1, w_2) = 4$ (here $n = 2m \ge 16$ and $\langle w_1 | w_2 \rangle = 0$), let $c_1, c_2 \in \mathbb C \setminus \{0\}$, and suppose $c_1 w_1 + c_2 w_2 = c'_1 w'_1 + c'_2 w'_2$ for stabilizer states $w'_1, w'_2$ and scalars $c'_1, c'_2 \in \mathbb C$.
  - *Step 1 (True Clifford normal form):* Apply a Clifford $U_1$ sending $w_1 \mapsto \alpha_1 |0^n\rangle$ ($L_{U_1 w_1} = \mathcal Z_n$). Since $\delta(U_1 w_1, U_1 w_2) = 4$, $\dim V_{U_1 w_2} = n - \dim(L_{U_1 w_2} \cap \mathcal Z_n) = 4$, so $A_{U_1 w_2} = a + V$ with $\dim V = 4$. Orthogonality gives $0 \notin a + V$, so $a \notin V$; thus $a$ and a basis of $V$ are $5$ linearly independent vectors in $\mathbb F_2^n$. A CNOT/SWAP Clifford $U_2 : |x\rangle \mapsto |A x\rangle$ fixes $|0^n\rangle$ and maps $U_1 w_2 \mapsto |1\rangle \otimes |\psi_4\rangle \otimes |0^{n-5}\rangle$ with $|\psi_4\rangle$ full-support on $4$ qubits. Applying $I_{\{1\}} \otimes D_{\psi_4}^{-1} \otimes I_{\{6,\dots,n\}}$ (which fixes $|0^n\rangle$ up to scalar) and rescaling yields
    $$v := |0, 0^4, 0^{n-5}\rangle + \lambda |1, +^4, 0^{n-5}\rangle = c'_1 \widetilde w_1 + c'_2 \widetilde w_2 \qquad (\lambda \ne 0),$$
    where $\widetilde w_j$ are stabilizer states.
  - *Step 2 (Degree-$\le 2$ lemma on $\mathbb F_2^4$):* We claim that if $F \subseteq \mathbb F_2^4$ is an affine flat of dimension $d \ge 3$ and $h_1, h_2 : F \to \mathbb C$ are nonzero scalar multiples of full-support stabilizer states on $F$, then $|\mathrm{supp}(h_1 + h_2)| \ne 1$. Indeed, if $\mathrm{supp}(h_1 + h_2) = \{x_0\}$, pick $x_1 \in F \setminus \{x_0\}$ (exists as $|F| \ge 8 > 1$); then $h_1(x_1) = -h_2(x_1)$ forces equal moduli on $F$, so $g(x) := -h_1(x)/h_2(x) = i^{L(x)} (-1)^{Q(x)}$ ($L$ affine, $\deg Q \le 2$) is a $\mathbb Z_4$-quadratic phase on $F$ with $g(x) = 1$ on $F \setminus \{x_0\}$ and $g(x_0) \ne 1$. Since $|\{x \in F : L(x) = 1\}| \in \{0, 2^{d-1}, 2^d\}$ and $2^{d-1} \ge 4 > 1$, we must have $L \equiv 0$, so $Q = \mathbf 1_{\{x_0\}}$ has Boolean degree $d \ge 3$, contradicting $\deg Q \le 2$.
    Consequently, for (possibly zero) scalar multiples of stabilizer states $f_1, f_2$ on $\mathbb F_2^4$:
    - *(i)* if $f_1 + f_2 = |0^4\rangle$, then $\max(\dim A(f_1), \dim A(f_2)) \le 2$ (if $A(f_1) = A(f_2) = F$, the claim forces $\dim F \le 2$; if $A(f_1) \ne A(f_2)$ and both are nonzero, $A(f_1) \triangle A(f_2) = \{0^4\}$ forces $\{|A(f_1)|, |A(f_2)|\} = \{1, 2\}$, so $\dim \le 1$);
    - *(ii)* $\alpha |a\rangle + f_2 = \beta |+^4\rangle$ ($\alpha, \beta \ne 0$) is impossible (since $|\mathrm{supp}(\beta|+^4\rangle - \alpha|a\rangle)| \ge 15$ forces $A(f_2) = \mathbb F_2^4$, contradicting the claim on $f_2 - \beta |+^4\rangle = -\alpha |a\rangle$).
  - *Step 3 (5-qubit slice analysis):* Contract qubits $\{6, \dots, n\}$ with $\langle 0^{n-5} |$ and set $u_j := c'_j \langle 0^{n-5} | \widetilde w_j$, $u_{j, b} := \langle b_1 | u_j$ ($b \in \{0, 1\}$, $j \in \{1, 2\}$). Then $u_{1, 0} + u_{2, 0} = |0^4\rangle$ and $u_{1, 1} + u_{2, 1} = \lambda |+^4\rangle$.
    - If $u_{2, 0} = 0$, then $u_{1, 0} = |0^4\rangle$. If $u_{1, 1} = 0$, then $u_1 = |0, 0^4\rangle$ and $u_2 = \lambda |1, +^4\rangle$. If $u_{1, 1} \ne 0$, then $|A(u_{1,1})| = |A(u_{1,0})| = 1$ (stabilizer slices have equal support size), so $u_{1, 1} = \alpha |a\rangle$, contradicting *(ii)*. Symmetrically if $u_{1, 0} = 0$.
    - If $u_{2, 1} = 0$, then $u_{1, 1} = \lambda |+^4\rangle$. If $u_{1, 0} = 0$, then $u_1 = \lambda |1, +^4\rangle$ and $u_2 = |0, 0^4\rangle$. If $u_{1, 0} \ne 0$, then $|A(u_{1,0})| = |A(u_{1,1})| = 16$, so $\dim A(u_{1,0}) = 4 > 2$, contradicting *(i)*. Symmetrically if $u_{1, 1} = 0$.
    - If all four slices $u_{j, b}$ are nonzero, then *(i)* gives $\dim A(u_{j, 0}) \le 2$, hence $|A(u_{j, 1})| = |A(u_{j, 0})| \le 4$ for $j = 1, 2$, so $|\mathrm{supp}(u_{1, 1} + u_{2, 1})| \le 4 + 4 = 8 < 16 = |\mathrm{supp}(\lambda |+^4\rangle)|$, contradiction.
  - *Step 4 (Eliminating off-slice support on $\{6, \dots, n\}$):* From Step 3, WLOG $c'_1 \langle 0^{n-5} | \widetilde w_1 = |0, 0^4\rangle$ (support size $1$) and $c'_2 \langle 0^{n-5} | \widetilde w_2 = \lambda |1, +^4\rangle$ (support size $16$). For every $y \in \mathbb F_2^{n-5} \setminus \{0\}$, $c'_1 \langle y | \widetilde w_1 + c'_2 \langle y | \widetilde w_2 = \langle y | v = 0$; since every nonempty slice of $\widetilde w_1$ has support size $1$ while every nonempty slice of $\widetilde w_2$ has support size $16 \ne 1$, both slices must vanish identically. Thus $c'_1 \widetilde w_1 = |0, 0^4, 0^{n-5}\rangle$ and $c'_2 \widetilde w_2 = \lambda |1, +^4, 0^{n-5}\rangle$, i.e., $\{c'_1 w'_1, c'_2 w'_2\} = \{c_1 w_1, c_2 w_2\}$. $\square$

- **Minor statement polish applied in `cards-22/S41241`:** Defined $\Delta_w^A, C(\cdot)$ inline; changed "if $\gamma(m, m) = m^2/4$ at $m = 2^r$" to "for infinitely many $m = 2^r$ ($r \ge 3$)" (required for the $C_D |T|^{1-\alpha}$ clause); aligned (b.3) with `S37883`'s $n \ge 7$; added `S37700` to `uses` for $\gamma$ slice monotonicity.

---

### 2.6 `S41125` — Exact-Optimal Chain Barrier, Exact-Size `BJ^{(4)}` Saturation, and Odd-Parity Canonicalization: **Correct with fixes**

All four parts were re-derived algebraically AND independently sanity-checked via a temporary Python script run through `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10` (deleted afterward):
- **(a) $T_{\mathrm{chain}}(m)$:** Verified exact telescoping sum $= W_m$, stabilizer states with linear phase $(-1)^{(r-1) x_1}$, exact count $\lceil m/2 \rceil = \chi(W_m)$, $\Delta_w \le 1$, $\dim V_w \le 2$, and exact average $|C(V_w)|$ formulas ($\frac{m}{2} + 2 - \frac{2}{m}$ for even $m$, $\frac{m^2 + 2m - 3}{2(m+1)}$ for odd $m$) both algebraically and computationally for $4 \le m \le 14$.
- **(b) $T_{\mathrm{chain}}(a) \otimes T_{\mathrm{chain}}(m)$:** Linear independence, exact size $\lceil a/2 \rceil \lceil m/2 \rceil$, $\Delta_w^A, \Delta_w^B \le 1$, and simultaneous linear averages $> \frac{a-1}{2}, \frac{m-1}{2}$ verified.
- **(c.1) $W_{6r}$ and $W_{10r}$ exact optima:** Verified all three gadgets at $r = 1$ (and disjoint-copy additivity for $r \ge 1$) both by hand and computationally.
- **(c.2) $W_{18r} \otimes W_{18r}$ at exact size $m^2/4$:** Verified the `S0319` block step, the CNOT embedding $\iota(T_{\mathrm{opt}}^{(5)}(W_6))$ on $18$ qubits (weights in $\{3, 9, 15\}$, $I^A = \emptyset$, $\Delta^A = 4$ on $2 r$ terms, exact sum $= J_{6r}^{(3)}$), total size $2(6r)^2 + 9 r^2 = 81 r^2 = m^2/4$, counts $6 r^2 = \frac{2}{27} K$ and $4 r^2 = \frac{4}{81} K$, linear independence via evaluation at $(e_i, e_j)$ and $(e_i, \mathbf 1_{Q_q})$ (where $|x_A| = 1 < 3$ kills $T_{\mathrm{bot}}$), and exact saturation of `S40841`'s floor ($\frac{a g}{16 |T|} - \frac{1}{8} = 0$, max $\Delta_w^A = 4$).
- **(d) Odd-parity canonicalization:** Verified via `S38680`(3) on $\Pi_{\mathrm{odd}}^A = \frac{1}{2}(I - Z_A)$, including the $a = 1$ boundary case ($\pi_{w'}^A = 0 = a - 1$).
- **Minor frontmatter fix:** Statement (c.2) explicitly cites `[[S40841]]`, so add `S40841` to `S41125`'s `uses` at adoption (currently only in `related`).

---

## 3 Duplication Check, Attempts Log, and Next Move

- **Novelty / duplication:** Checked against `ledger/OBJECTS.md` and all Wave 1–3 cards; all six cards are genuinely novel, strictly strengthening or calibrating `S40401`, `S40407`, `S40724`, `S40802`, `S40840`, `S40841`, `S40964`, `S41041`, `S41042`, `S41043`. No OPEN cards were proposed (correctly: all surviving open fronts already exist in the ledger).
- **Attempts log:** Line 19's `## Attempts` entries for `S40803`, `S40841`/`S40410`, `S37881`, `S37911`, `S37942`, `S38297`, and `S38980` are accurately formatted and faithfully reflect the proved results.
- **Sharpest next mathematical move:** With `S41122` sealing EVERY closure-only single-Pauli descent (even non-MST and even at $\Lambda \equiv 1$!) and `S41124`–`S41125` sealing universal `SC(\eta)`, universal $D_A^{(0),\mathrm{avg}}$, and universal `BJ^{(c_{\mathrm{fl}} < 4)}`, the two cleanest unblocked attacks are:
  1. **Bounded-distance connectivity (`S41043`(a.3) / `S41123`(a.1)):** Unlike $D_A^{(0),\mathrm{avg}}$ and `SC(\eta)`, $\kappa_2(\bar T_A^{(0)}(L_0)) \le 1$ (resp. $\kappa_4 \le 1$ on `S0319`) holds **universally** across pair, spread, box, and `S0319`! Proving even $\mathbb E_{L_0}[\kappa_\rho(\bar T_A^{(0)}(L_0))] \le O(m^{2/3})$ at $\rho = O(1)$ (or showing optimal $W_a \otimes W_m$ decompositions have few terms with $\pi_w^A \ge m^{\epsilon}$, since any bounded-$\pi^A$ subset automatically has $d_A^{L_0} \le 2 \max \pi_w^A$ by `S41123`(a.1)!) immediately yields **non-NORM-BASED** $\gamma(m, m) = \Omega(m^{4/3})$!
  2. **Existential exact-optimality pruning in the high-$\Delta$ shell ($c_{\mathrm{fl}} \ge 5$, or $\Delta_w^A \gg 4$):** Use exact optimality + multi-term (beyond 2-term!) algebraic rewriting or `S41121`(b.2)'s sharp shell cap $\pi_w^A \le 2 G_a H_K^{\mathrm{sub}} + 1$ to show some optimal decomposition of $W_a \otimes W_m$ avoids $N_{\mathrm{junk}}^{(5)} \gg |T|^{1-\delta}$ (yielding layer 2 beyond $m^{6/5}$ and layer 3 beyond $n^{32/25}$ via `S40841`).

---

## 4 Hand-back Summary

- Referee report: `attacks/round62-dicke-beyond-32-25/22-referee-19.md`
- Replacement cards in `attacks/round62-dicke-beyond-32-25/cards-22/` (IDs `S41240`–`S41241`; `S41242`–`S41279` free):
  1. `cards-22/S41240-greedy-subspace-shrinking-clusters-and-exact-optimality-dimension-caps-corrected.md` (replaces `S41121`)
  2. `cards-22/S41241-spread-and-box-calibration-of-S41043-and-near-optimal-directional-diversity-barrier-corrected.md` (replaces `S41124`)
