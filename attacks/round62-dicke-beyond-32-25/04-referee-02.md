# Round 62, Referee 04: Independent Audit of Line 02 (`02-direct-dicke-pg-and-layer2.md`, Cards S40440–S40451)

**Status: DONE.**
**Headline verdict: ALL CORE MATHEMATICAL CLAIMS STAND.** Across the 12 proposed cards (`S40440`–`S40451`), **6 are Correct** and **6 are Correct with fixes** (0 **Gap**, 0 **Wrong**). Every single proof was re-derived from scratch and stress-tested against edge cases, boundary parameters, quantifier mismatches, and known obstructions; every numerical inequality was also independently verified across boundary regimes via a capped Python sanity script (deleted/ephemeral, no files left behind).

In particular:
1. **Four high-priority open ledger questions are genuinely SETTLED (PROVED, NORM-BASED via [[S36820]]/[[S2303]]):**
   - **[[S35347]] (PG$_2$)** and **[[S35268]] (PG$_2$ support form)**: $S_2(K), N_2(K) \le K^{5/3}\,2^{O(\sqrt{\log_2(2K)})}$ ([[S40442]]).
   - **[[S35227]] (DL$_2$)**: $\chi(g) \ge c\,m^{1+\epsilon}$ for every $\eta \in (0, \frac13)$, $\epsilon \in (0, \frac{1-3\eta}{5})$ ([[S40442]]).
   - **[[S34739]] (PG($\beta < 3$), primary question)**: $N(K) = N_3(K) \le K^{75/32}\,2^{O(\sqrt{\log_2(2K)})}$ ($\frac{75}{32} = 2.34375 < 3$; [[S40443]]). *(Coordinator note: the trailing secondary clause "In particular, is $N(K) \le C_0 K^{3/2}$?" in [[S34739]]'s Statement remains open and is tracked separately in [[S35211]].)*
2. **The multi-block closure engine ([[S40445]] $\to$ [[S40446]] $\to$ [[S40447]]) is 100% SOUND**, yielding $\chi(W_m^{\otimes J}) \ge (Jm)^{4/3-o(1)}$ ($m \ge 3$, $J \ge 4\log_2 m + 70$), $\chi(W_3^{\otimes J}) \ge J^{4/3-o(1)}$, and $\chi(D^n_k) \ge n^{4/3-o(1)}$ for $4\log_2 n + 70 \le k \le n - 4\log_2 n - 70$.
3. **Six clean replacement cards (`S40520`–`S40525`)** are supplied in `cards-04/` fixing all Statement/metadata/terminology issues—most importantly replacing the inaccurate phrase **"refuting [[S38471]]"** in [[S40446]]'s title/Description (and Line 02's `## Attempts` line for [[S38297]]) with **"excluding the stagnating profile of [[S38471]] / bypassing barrier [[S38471]]"** (since [[S38471]] is a *proved* arithmetic theorem about axioms (P2)–(P8) and cannot be refuted), tightening exact support equality in [[S40441]], and fixing Statement notation and upper-bound vs true-$\beta_k$ conflation in [[S40450]].

---

## 0 Inputs read

- Brief & protocol: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `scripts/run_capped.py`.
- Target report & all 12 cards: `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, `attacks/round62-dicke-beyond-32-25/cards-02/S40440–S40451`.
- Indexes & proof dependencies: `ledger/OBJECTS.md`, `ledger/objects/object-S35340.md`, `attacks/round56-milestone/04-many-centres.md`.
- Cited & related ledger cards: `S0001`, `S0004`, `S0030`, `S0301`, `S0311`, `S0314`, `S0373`, `S3796`, `S33171`, `S34739`, `S35225`, `S35227`, `S35228`, `S35268`, `S35269`, `S35340`, `S35341`, `S35342`, `S35347`, `S35500`, `S35820`, `S35821`, `S35865`, `S36660`, `S36780`, `S36820`, `S37300`, `S37381`, `S37382`, `S37383`, `S37384`, `S37820`, `S37853`, `S37880`, `S37973`, `S37976`, `S38131`, `S38296`, `S38297`, `S38471`.

---

## 1 Card-by-card verdict table

| Proposed card | Topic | Verdict | Replacement (`cards-04/`) | Summary of findings / fixes |
|---|---|---|---|---|
| **S40440** | $S_k(K) \le T_k(K) \le \frac{k^k}{k!} S_k(K)$ | **Correct** | — | Airtight diagonal Pauli-projector proof; zero cancellation for arbitrary complex weights; resolves $k \ge 4$ gap of [[S35341]]. |
| **S40441** | $k$-partite degree bucketing | **Correct with fixes** | **S40520** | Proof airtight, but Statement says "supported on $H'$" (ambiguous with $\subseteq$) instead of **exact support hypergraph** $\{\mathrm{supp}\,x : g'(x) \ne 0\} = H'$ (needed by [[S40442]]/[[S40443]]), and omits explicit nonemptiness of $B_1,\dots,B_k$. |
| **S40442** | $S_2(K) \le K^{5/3+o(1)}$; settles [[S35347]], [[S35268]], [[S35227]] | **Correct** | — | Proof airtight (using exact support equality of [[S40441]]/[[S40520]]); all edge cases ($K \ge M$, $K = 1$, $t = 1$, $g = 0$) checked; genuinely settles all three open cards. |
| **S40443** | $S_k(K) \le K^{k/e_k+o(1)}$, $N(K) \le K^{75/32+o(1)}$; settles [[S34739]] | **Correct** | — | Proof airtight by induction on $k \ge 1$; exponent $75/32 < 3$ exact; settles primary question of [[S34739]] (note secondary $3/2$ clause stays in [[S35211]]). |
| **S40444** | Higher-weight closure & low-degree R5 on $Y_B^{(r)}$ | **Correct with fixes** | **S40521** | Proof airtight ($G = H_n^{(r)} - 2r$, $k \ge 1$ essential for $D_U \ge d_u/4$). Fixes: define $B(u,\rho)$ and $h_s$ inline (Template compliance), and note $D_U \ge d_u/4$ holds for *every* $s \ge 1$ satisfying (c), not only maximal $s$. |
| **S40445** | Multi-block closure & Prim clusters on $\bigcup_{j=1}^r Y_{B_j}$ | **Correct with fixes** | **S40522** | Proof airtight: $r$-dim avoidance obstruction handled sharply by margin $r+1$, empty/size-$1$ blocks $I_j$ handled cleanly, $H_n$ genuinely $r$-independent. Fix: define $B(u,\rho)$ and $h_s$ inline. |
| **S40446** | Multi-block summed descent $(\ell m)^{4/3-o(1)}$ | **Correct with fixes** | **S40523** | **Statement and proof 100% correct** (all $m \ge 3$, $\ell \ge 2$). **Metadata fix required:** title & Description falsely say "refuting [[S38471]]"; [[S38471]] is a proved arithmetic theorem about (P2)–(P8)—this theorem *bypasses* [[S38471]] and *excludes* its profile $r^*$. |
| **S40447** | $\chi(W_m^{\otimes J}) \ge (Jm)^{4/3-o(1)}$, $\chi(W_3^{\otimes J}) \ge J^{4/3-o(1)}$, $\chi(D^n_k) \ge n^{4/3-o(1)}$ | **Correct** | — | Proof and all explicit ranges ($J \ge 4\log_2 m + 70$, $n \ge 202$, $n \ge 500$, $C_0 = 15$, $C_1 = 20$) verified analytically and numerically; consistent with [[S38018]]. |
| **S40448** | Cross-block R5 move on $W_a \otimes W_b$ | **Correct** | — | Proof airtight for all $a, b \ge 1$; verified at $a = b = 2$ ($W_2 \otimes W_2$ tight equality). Novel. |
| **S40449** | Elementary RMS / $(k-1)$-moment slice multiplicity for $W_m^{\otimes k}$ | **Correct** | — | Non-NORM-BASED Hölder/Cauchy–Schwarz proof airtight for all $k \ge 2$, $m \ge 1$; tight on product decompositions. Novel. |
| **S40450** | Total-qubit certificate ceiling $O(n_0^{4/3})$ & $\lambda = 0$ support ceiling | **Correct with fixes** | **S40524** | Core inequality (a) and algebra (b) correct. Fixes: (a) replace undefined $|S_{k_i}|$ with explicit $G_i \in \{0,1\}$ or $G_i = k_i+1$ certified by [[S37384]]/[[S40521]]/[[S40522]], add [[S37384]], [[S35340]], [[S40443]] to `uses`; (b) make $F$ monotonicity/$F \ge 8$ explicit and distinguish upper-bound exponent $k/e_k(0)$ from true $\beta_k$; clarify scope vs [[S37880]] and non-Prim moves. |
| **S40451** | Minimal zero-sum connectivity & dimension stability | **Correct with fixes** | **S40525** | Proof airtight (checked $L = 2$, proportional terms with nonzero weighted sum, Kruskal with $\delta = 0$, consistency with [[S2303]]). Fixes: define $B(u,\rho)$ in $Z$ inline and write weighted sub-sums $\sum_{w \in N} c_w w = 0$. |

No OPEN cards were proposed in `cards-02/`. Novelty check against `ledger/OBJECTS.md`, `ledger/objects/object-S35340.md`, and `ledger/cards/` confirms none of the 12 cards duplicate existing ledger cards.

---

## 2 Detailed adversarial verification

### 2.0 Section 1.0: Elementary $\Lambda$-bounds
With $\Lambda(N) = 8 + \log_2 N + 12\sqrt{s_N \log_2(2s_N)}$, $s_N = N\,2^{1+\sqrt{2\log_2(16N)}}$ ($N \ge 1$), and $t = \log_2(2N) \ge 1$:
- $\ln x = 2\ln\sqrt{x} \le \frac{2}{e}\sqrt{x} \implies \log_2 x \le \frac{2}{e\ln 2}\sqrt{x} \approx 1.0615\sqrt{x} < 1.1\sqrt{x}$ for all $x \ge 1$, so $x \le 2^{1.1\sqrt{x}}$ and $x^{2k} \le 2^{2.2k\sqrt{x}} < 2^{3k\sqrt{x}}$.
- $\log_2(16N) = t+3 \le 4t \implies \sqrt{2\log_2(16N)} \le \sqrt{8t} < 3\sqrt{t}$, and $\log_2(2s_N) = t+1+\sqrt{2\log_2(16N)} \le 5t \le 5\cdot 2^{1.1\sqrt{t}}$. Hence $\sqrt{s_N\log_2(2s_N)} \le \sqrt{10} N^{1/2} 2^{2.05\sqrt{t}}$ and $8 + \log_2 N = 7 + t \le 8t \le 8 N^{1/2} 2^{2.05\sqrt{t}}$. Since $8 + 12\sqrt{10} \approx 45.947 < 46$, Eq. (1) holds for all $N \ge 1$.
- Lower bounds: $s_N \ge N\cdot 2^{1+\sqrt{8}} > 2N$ and $\log_2(2s_N) > 4 > 2$, so $\Lambda(N) > 24\sqrt{N}$ and $\Lambda(N) > 8 + \log_2 N$ for all $N \ge 1$, strictly increasing.
- For $D_0(K) = 2(\Lambda(K)+\log_2 K+1)(2+\ln K)+2$: $\Lambda(K)+\log_2 K+1 < 2\Lambda(K)$ and $2+\ln K = (2-\ln 2) + (\ln 2)t \le 2t < 3\cdot 2^{1.1\sqrt{t}}$; since $\Lambda(K)2^{1.1\sqrt{t}} \ge 48 > 2$, $D_0(K) < 13\Lambda(K)2^{1.1\sqrt{t}} < 600 K^{1/2} 2^{3.15\sqrt{t}}$ ($13\times 46 = 598 < 600$). **Verified.**

### 2.1 Card S40440 (Lemma 1.1): Top-layer equivalence $S_k(K) \le T_k(K) \le \frac{k^k}{k!} S_k(K)$
- **Cancellation / complex weights check:** The operator $P = \prod_{r=1}^k \frac12(I - Z^{B_r})$ is **diagonal** in the computational basis: $P|x\rangle = |x\rangle$ if $|x_{B_r}|$ is odd for every $r \in [k]$ and $P|x\rangle = 0$ otherwise. Thus $(Ph)(x) \in \{0, h(x)\}$ pointwise; no two basis amplitudes ever combine, so arbitrary complex weights cause zero cancellation.
- **Weight preservation check for $k \ge 4$:** If $|x| \le k$ and $|x_{B_r}|$ is odd for every $r \in [k]$, then $|x_{B_r}| \ge 1$ for every $r$ (since $0$ is even), forcing $k \le \sum_{r=1}^k |x_{B_r}| = |x| \le k$, hence $|x| = k$ and $|x_{B_r}| = 1$ for all $r$. Conversely, every $x \in \Lambda_k$ with $\mathrm{supp}(x) \in H'$ survives $P$. Because $P$ is a product of $k$ Pauli projectors, $\chi(Ph) \le \chi(h) \le K$.
- **Edge cases:** $n < k$ or $|H| = 0$ is trivial; $k = 1$ gives $T_1(K) = S_1(K)$; when $|H| \ge 1$, linearity of expectation gives a partition with $|H'| \ge \frac{k!}{k^k}|H| \ge 1$ (so every $B_r \ne \emptyset$ and $Ph \ne 0$).
- **Verdict: Correct.**

### 2.2 Card S40441 (Lemma 1.2): $k$-partite degree bucketing $\to$ Replacement S40520
- **Dyadic partition:** Every $v \in V(H)$ satisfies $1 \le \deg_H(v) \le M$, so $a = \lfloor\log_2 \deg_H(v)\rfloor \in \{0, \dots, L\}$ ($L = \lfloor \log_2 M \rfloor$) partitions $V(H)$ into $V_0, \dots, V_L$. Even at $M = 1$, $L = 0$, $V(H) = V_0$, $\binom{k}{k} = 1$.
- **Multinomial bound:** Distinct bucket indices in the chosen sorted $k$-tuple $(a_1 \le \dots \le a_k)$ have multiplicities $m_a \ge 1$ with $\sum_a m_a = k$. Disjointness of $B_1, \dots, B_k$ holds both across distinct buckets ($V_{a_r} \cap V_{a_s} = \emptyset$) and within a repeated bucket (each $v \in V_a$ receives one color in $R_a$). Every $e \in E_1$ is rainbow with probability $p = \prod_a (m_a!/m_a^{m_a})$. By the multinomial expansion $1 = (\sum_a m_a/k)^k \ge \frac{k!}{\prod_a m_a!}\prod_a (m_a/k)^{m_a} = \frac{k!}{k^k p}$, we have $p \ge \frac{k!}{k^k}$. At $k = 2$: $\binom{L+2}{2} = \frac{(L+2)(L+1)}{2}$ and $p \ge \frac12$, giving $|H'| \ge \frac{M}{(L+2)(L+1)}$.
- **Exact support & non-cancellation:** Because $B_r \subseteq V_{a_r}$, every $e \in H$ with $|e \cap B_r| = 1$ for all $r$ automatically belongs to $E_1$, so $H' = \{e \in H : |e \cap B_r| = 1\ \forall r\} = \{e \in E_1 : |e \cap B_r| = 1\ \forall r\}$. Contracting $[n] \setminus U$ to $|0\rangle$ ([[S0373]](1)) and applying the diagonal projector $\prod_{r=1}^k \frac12(I - Z^{B_r})$ preserves $\chi$, keeps exact support hypergraph $\{\mathrm{supp}\,x : g'(x) \ne 0\} = H'$ with identical nonzero amplitudes, and guarantees $|H'| \ge 1$ so $g' \ne 0$ and every $B_r \ne \emptyset$.
- **Degree bound (iii):** For $v \in B_1 \subseteq V_{a_1}$, $\deg_{H'}(v) \le \deg_H(v) < 2^{a_1+1}$, and for each $r \ge 2$, $|B_r|\,2^{a_1} \le \sum_{w \in B_r} \deg_H(w) \le kM$ (handshaking, using $a_r \ge a_1$), so $\deg_{H'}(v) \le \prod_{r=2}^k |B_r| \le (kM/2^{a_1})^{k-1}$. The weighted geometric mean with exponents $\frac{k-1}{k}$ and $\frac1k$ cancels $2^{a_1}$ exactly and gives $(2k)^{\frac{k-1}{k}} M^{\frac{k-1}{k}}$.
- **Statement fix (`S40520`):** Line 23 of `S40441` writes "supported on $H'$" (which in standard usage and [[S35340]] means $\subseteq$), whereas [[S40442]] and [[S40443]] strictly require exact support equality $\{\mathrm{supp}\,x : g'(x) \ne 0\} = H'$. `S40520` states exact support equality and nonemptiness of $B_1, \dots, B_k$ explicitly.
- **Verdict: Correct with fixes (`S40520`).**

### 2.3 Cards S40442 & S40443 (Theorems 1.3 & 1.4): Support-rank theorems settling [[S35347]], [[S35268]], [[S35227]], [[S34739]]
- **Base case $k = 1$:** Contracting inactive coordinates to $|0\rangle$ ([[S0373]]) and applying [[S0311]] at $k = 1$ (equivalently [[S33171]] with $\zeta = 0$) gives $\chi(g) \ge \lceil M/2 \rceil \ge \frac12 M$, so $(c_1, D_1, \alpha_1) = (\frac12, 0, 1)$.
- **Inductive step $k - 1 \to k$ ($k \ge 2$):**
  - Check $\alpha_{k-1} = e_{k-1}/(k-1) \le 1$: at $k = 2$, $\alpha_1 = 1$; for $k \ge 3$, $e_{k-1} < \frac43 < 2 \le k - 1$, so $\alpha_{k-1} < 1$. Thus $\alpha_{k-1} - 1 \le 0$ and $\alpha_{k-1} - 2 \le -1 < 0$ always, validating both (6) and the substitution of the upper bound on $\Delta$.
  - Trivial branch $K \ge M$: since $e_k < \frac43 < 2 \le k$, $\alpha_k < 1$ so $K \ge M \ge M^{\alpha_k}$. Assume $1 \le K < M$ (so $\log_2(2K) \le \log_2(2M)$).
  - **Case 1 ($s = 0$):** Verified $4H^*_1 + 2 \le 4(\Lambda(K)+1)+2 \le D_0(K)$ even at $K = 1$ (where $D_0(1) = 4\Lambda(1) + 6$!). Hence $4KD_0(K) > EM'$, giving $M$-exponent $1 + \frac{k-1}{k}(\alpha_{k-1} - 1) = \frac{1+e_{k-1}}{k}$ and $K^{3/2} \gtrsim_k M^{(1+e_{k-1})/k} 2^{-O_k(\sqrt{\log M})}$. Raising to $2/3$ beats $\frac{e_k}{k}$ by $\frac{4e_{k-1}-2}{15k} \ge \frac{2}{15k} > 0$.
  - **Case 2 ($s \ge 1$):**
    - Stage count $t = \lfloor M'/(4\Delta) \rfloor + 1 > \frac{M'}{4\Delta} > 0$ (even if $M' < 4\Delta$, $t = 1$ runs stage $j = 0$ cleanly). For every $j \le t - 1$, $|H'_j| \ge M' - 2j\Delta \ge M'/2 > 0$, so $g'_j \ne 0$ and optimal decomposition $T_j$ is zero-sum free with nonzero coefficients and $1 \le K_j \le K$.
    - Slice reach on $B_1^{(j)}$: because $H'_j$ is the *exact* support hypergraph of $g'_j$, each slice $\langle e_v|_{B_1^{(j)}} g'_j$ ($d_v = \deg_{H'_j}(v) \ge 1$) has exact support size $d_v \le \Delta$ on $\Lambda_{k-1}$, so rank $\ge d_v E$. Standard basis vectors $\{e_v\}$ are linearly (hence affinely) independent over $\mathbb F_2$, so $\pi_{B_1^{(j)}}(A_u)$ contains at most $\pi_u + 1$ of them. Summing gives $\max_{u \in T_j} \pi_u \ge \frac{EM'}{2K} - 1 = \pi$.
    - Theorem CC ([[S37384]]) applies at stage $j$: $g'_j$ vanishes on $Y_{B_1^{(j)}}$, $H_s(K_j) \le H^*_s(K)$, and $\pi \ge 2sH^*_s(2+\ln s) + s + 1 \ge sH_s(2+2h_s) + s + 1$, giving a Hermitian Pauli $Q$ with $|X(Q) \cap B_1^{(j)}| \ge 2$ fixing $\ge s + 1$ distinct elements of $T_j$ (which forces $s + 1 \le K_j \le K$, so $K \ge 2$ and $s \le K - 1$, AND $|B_1^{(j)}| \ge 2$ automatically!).
    - R5 move: for distinct $v_1, v_2 \in \mathrm{supp}(X(Q)) \cap B_1^{(j)}$ and any $x$ with $x_{v_1} = x_{v_2} = 0$, $|(x + X(Q))_{B_1^{(j)}}| \ge 2 \implies g'_j(x + X(Q)) = 0$ regardless of Pauli phases, so $\langle 00|_{v_1v_2}\frac12(I-Q)g'_j = \frac12 g'_{j+1}$ with $|H'_{j+1}| \ge |H'_j| - 2\Delta$ and $K_j \ge (s+1) + K_{j+1}$.
    - Telescoping and maximality of $s \le K - 1$: $\pi < (s+1)D_0(K)$, and since $s \ge 1 \implies \pi \ge 4H^*_1 + 2 > 130 > 1$, $\frac{EM'}{2K} = \pi + 1 < 2(s+1)D_0(K)$, giving $16 K^2 D_0(K) > (M')^2 E \Delta^{-1}$. The exponent of $M$ is $2 + \frac{k-1}{k}(\alpha_{k-1} - 2) = \frac{2+e_{k-1}}{k}$; raising $K^{5/2} \gtrsim_k M^{(2+e_{k-1})/k} 2^{-O_k(\sqrt{\log M})}$ to the $2/5$ power gives exact exponent $\frac{2(2+e_{k-1})}{5k} = \frac{e_k}{k}$!
    - All constants depend only on $k$, never on $n$ or $M$.
- **Part (2) & ledger settlements check:**
  - [[S35342]] gives $M \le (k+1)! K^k \implies \log_2(2M) = O_k(\log_2(2K))$, inverting (a) to $S_k(K) \le K^{k/e_k} 2^{O_k(\sqrt{\log_2(2K)})}$; [[S35341]] (at $k = 2$) and [[S40440]] (general $k$) give the same bound for $T_k, N_k, N_k^+$.
  - **[[S35347]] & [[S35268]]:** For any fixed $\beta \in (\frac53, 2)$, $2^{C'_2\sqrt{\log_2(2K)}} = O_\beta(K^{\beta - 5/3})$, yielding $S_2(K), N_2(K) \le C_\beta K^\beta$ for all $K \ge 1$. **100% settled.**
  - **[[S35227]] (DL$_2$):** Checked both $g = 0$ ($m = 0$, trivial) and $g \ne 0$ ($m \ge 2$, $M \le \binom{m}{2} < m^2$). For any $\eta \in (0, \frac13)$ and $\epsilon \in (0, \frac{1-3\eta}{5})$, $M \ge m^{2-\eta} \implies \chi(g) \ge m^{\frac35(2-\eta)} 2^{-C_2\sqrt{\log_2(2m^2)}} \ge c\,m^{1+\epsilon}$ for all $m \ge 1$. Matches [[S35227]]'s existential quantifiers exactly. **100% settled.**
  - **[[S34739]] (PG($\beta < 3$)):** $N(K) = N_3(K)$ ([[S35340]]); $N(0) = 0$; at $k = 3$, $e_3 = \frac{32}{25}$, $3/e_3 = \frac{75}{32} = 2.34375 < 3$, so for any fixed $\beta \in (\frac{75}{32}, 3)$, $N(K) \le C_\beta K^\beta$ for all $K \ge 0$. **Primary question 100% settled** (coordinator should note the trailing "In particular, is $N(K) \le C_0 K^{3/2}$?" remains open in [[S35211]]).
- **Verdict on S40442 and S40443: Both Correct.**

### 2.4 Card S40444 (Theorem 1.5): Higher-weight closure on $Y_B^{(r)}$ $\to$ Replacement S40521
- **(a) Frame change:** $Y_{B'}^{(r)} \subseteq Y_B^{(r)}$ is a union of fibres $\{x_{B'}\} \times \mathbb F_2^{[N_q]\setminus B'}$, preserved by $g = I_{B'} \otimes g_{[N_q]\setminus B'}$ of [[S37300]](a).
- **(b) Additive closure:** Edge case $K = 1$: $\pi_u \ge r \implies Y_{B'}^{(r)} \ne \emptyset$ and $F = \emptyset$, forcing $c_u = 0$, impossible. General $K \ge 2$: on each codimension-$r$ face $W_R = \{x_i = 1\ \forall i \in R\}$ ($|R| = r$, $D = N_q - r$), [[S35820]](a) gives far invariance $\le N_q - \sigma_w(u) + r \le (N_q - r) - (\rho + 1) - (H_n^{(r)} - 2r) = D - \tau - G$ with $G = H_n^{(r)} - 2r = \lfloor\Lambda(K)+\log_2 n\rfloor - 3 \ge 5$ and $G > \Lambda(N_{\rm far}) - 4 + \log_2 n$. (If $D - \tau - G < 0$, no far piece can meet $W_R$ since invariance dimension $\ge 0$.) Thus [[S36820]] kills $f$ on every $W_R$, hence on $Y_B^{(r)}$. Extension: $\dim \pi_B(J) \ge \pi_u - \mathrm{cd}_u(N) \ge r$ gives an information set $I'$ of size $\ge r$, so every coset $x + J$ contains $x + v$ with $(x+v)_{I'} = \mathbf 1_{I'}$, hence in $Y_B^{(r)}$.
- **(c) Prim clusters:** Re-checked every inequality of Lemma K and Prim in `attacks/round56-milestone/04-many-centres.md` §1.5 with budget margin $r$: $\mathrm{cd}_x(N) \le s H_s^{(r)} h_s + s - 1 = P_s^{(r)} - r \le \pi_x - r$, and at the end of Prim, $\dim U \ge \pi_u - \Gamma_s^{(r)} - s \ge P_s^{(r)} - s = s H_s^{(r)} h_s + r - 1 \ge r$.
- **(d) Low-degree R5 & $D_U \ge \frac14 d_u$:** Choosing $S \subseteq I$ of size $k + 1$ with smallest degrees gives $\sum_{i \in S} \deg_H(i) \le \frac{k+1}{D_U}\sum_{i \in [n]} \deg_H(i) = \frac{k(k+1)}{D_U}|H|$. For $D_U \ge \frac14 d_u$: checking $4(\Gamma_s^{(k+1)} + s) < 3(P_s^{(k+1)} + \Gamma_s^{(k+1)})$ reduces to $s H (2h_s - 2) - s + 3k > 0$: at $s = 1$, $3k - 1 \ge 2 > 0$ (here $k \ge 1$ is essential!); for $s \ge 2$, $2h_s - 2 \ge 1$ and $H \ge 9$, so $s(H - 1) + 3k > 0$. Notice this holds for **every** $s \ge 1$ satisfying (c), not only maximal $s$.
- **Fixes (`S40521`):** Define $B(u,\rho)$ and $h_s$ inline; clarify quantifier in (d). **Verdict: Correct with fixes (`S40521`).**

### 2.5 Card S40445 (Theorem 1.6): Multi-block closure & Prim clusters on $\bigcup_{j=1}^r Y_{B_j}$ $\to$ Replacement S40522
We tested all three potential killer failure modes flagged in the brief/instructions:
1. **Empty or size-$1$ blocks $I_j = I \cap B_j$:** For an information set $I = I_1 \sqcup \dots \sqcup I_r \subseteq B$ of $\pi_B(V_u)$ ($|I| = \pi_u^B$), blocks with $|I_j| \le 1$ simply have $Y_{I_j} = \emptyset$. Nevertheless, $Y^* = \bigcup_{j=1}^r Y_{I_j} \subseteq Y_{\rm all}$ is a union of fibres $\{x_I\} \times \mathbb F_2^{[N_q]\setminus I}$, so $g = I_I \otimes g_{[N_q]\setminus I}$ of [[S37300]](a) preserves vanishing on $Y^*$. Moreover, the hypothesis $\mathrm{cd}_u(N) \le \pi_u^B - (r+1)$ forces $|I| = \pi_u^B \ge r+1$, so by pigeonhole at least one $I_j$ has size $\ge 2$ and $Y^* \ne \emptyset$.
2. **$r$-independence of $H_n$:** Every point of $Y^*$ lies in a **codimension-$2$** face $W_{a,b} = \{x_a = x_b = 1\}$ with $a \ne b$ in a *single* block $I_j$. Lemma Q ([[S36820]]) is applied deterministically to one codimension-$2$ face $W_{a,b}$ at a time (no union bound over faces or over $r$), so $D = N_q - 2$, codimension loss is $2$, and $H_n = \lfloor\Lambda(K)+\log_2 n\rfloor + 1$ has **zero dependence on $r$**.
3. **The $r$-dimensional avoidance obstruction:** A subspace $U \le \mathbb F_2^I$ of dimension $r$ can indeed avoid $Y^*$ completely (e.g., picking one unit vector from each of $r$ blocks). Line 02 handles this **sharply** via the margin $r + 1$: $\dim \pi_I(J) \ge |I| - \mathrm{cd}_u(N) \ge r + 1$, so an information set $I' \subseteq I$ of $\pi_I(J)$ has size $\ge r + 1$. For every $x \in \mathbb F_2^{N_q}$, there is $v \in J$ with $(x + v)_{I'} = \mathbf 1_{I'}$; by pigeonhole over $I' = \bigsqcup_{j=1}^r (I' \cap I_j)$, some $j$ has $|I' \cap I_j| \ge 2$ (necessarily $|I_j| \ge 2$), putting $x + v \in Y_{I_j} \subseteq Y^*$, whence $f(x) = f(x+v) = 0$.
4. **Prim clusters (b):** $\pi_w^B = \dim \pi_B(V_w)$ is $1$-Lipschitz in $\delta$ by [[S36780]](b) applied to $I = B$. Lemma K and Prim run verbatim with $P_s = s H_s h_s + s + r$, $\Gamma_s = s H_s (2 + h_s)$, giving $\dim \pi_B(X(G_{S_s}(u))) \ge P_s - s = s H_s h_s + r \ge r + 1$, hence a vector in $\pi_B(X(G_{S_s}(u)))$ of weight $\ge r + 1$, hence weight $\ge 2$ in some block $B_{j^*}$.
- **Fixes (`S40522`):** Define $B(u,\rho)$ and $h_s$ inline. **Verdict: Correct with fixes (`S40522`).**

### 2.6 Card S40446 (Lemma 1.7 & Theorem 1.8): Multi-block summed descent $\to$ Replacement S40523
- **Lemma 1.7:** Contracting $\langle e_{i_1}, \dots, e_{i_r}|_B$ sends $\Psi \otimes \bigotimes W_{a_j}$ to a nonzero multiple of $\Psi$ (rank $\chi(\Psi)$) and keeps only terms with $(e_{i_1}, \dots, e_{i_r}) \in \pi_B(A_u)$; summing over $\prod a_j$ tuples and applying [[S35500]](a) to the $\pi_u^B$-dimensional flat $\pi_B(A_u) \subseteq \mathbb F_2^B$ yields $(\prod a_j)\chi(\Psi) \le \sum_{u \in T} ((\pi_u^B + r)/r)^r$. Valid even at $\pi_u^B = 0$.
- **Theorem 1.8(a) boundary stress-tests:**
  - Verified $m = 3$ (the sharp boundary: at $m = 2$, $W_2$ is stabilizer and $2/\sqrt{2} - 2 < 0$, whereas at $m = 3$, $m_0 = 3$, $3/\sqrt{2} - 2 > 3/25$ since $(53/75)^2 = 2809/5625 < 1/2$).
  - Verified $\ell = 2, 3, 4$ and all $\ell \ge 5$: $r_{\rm stop} = \max(1, \lceil\ell/2\rceil - 1)$ ensures every active state has $r \ge \max(2, \lceil\ell/2\rceil) \ge \ell/2$ and removed block count $\ell - r_{\rm stop} = \min(\ell - 1, \lfloor\ell/2\rfloor + 1) \ge \ell/2$.
  - Verified every removed block takes $\mu(m) = \lfloor(m - m_0)/2\rfloor + 1 \ge m/4$ moves ($\mu(3) = 1 \ge 3/4$, $\mu(4) = 1 = 4/4$, $\mu(m) = \lfloor m/4 \rfloor + 1 > m/4$ for $m \ge 5$), and right before removal $a_{j^*}^{\rm new} = a_{j^*}^{\rm old} - 2 \ge 3 - 2 = 1$, so $W_{a_{j^*}^{\rm new}} \ne 0$ and $\langle e_1|_{B_{j^*}}$ preserves nonzeroness and does not increase $\chi$.
  - Verified $s = 0$ fallback: $\Delta_r > \ell m / 100 > 0 \implies \pi_u^B \ge r + 1$; since $X(\mathrm{Stab}(u)) = V_u$, $\dim \pi_B(X(\mathrm{Stab}(u))) \ge r + 1$ directly yields $Q \in \mathrm{Stab}(u)$ fixing $u$ ($1 = s + 1$ term) with $|X(Q) \cap B_{j^*}| \ge 2$, and $1 > \Delta_r / D_{\ell,m}(K)$ since $\Delta_r < 4H^*_1 + 1 < D_{\ell,m}(K)$.
  - Verified $s \ge 1$ bound: $s \le \Delta_r \le \ell m \implies s + 1 \le \ell m + 1$, so maximality of $s$ gives $\Delta_r < (s + 1) D_{\ell,m}(K)$. R5 on $\Psi \otimes \bigotimes W_{a_j}$ along block $B_{j^*}$ follows [[S35821]] verbatim; telescoping gives $K \ge g + \frac{\ell^2 m^2}{800 D_{\ell,m}(K)}$.
- **Theorem 1.8(b):** All explicit constants checked analytically and numerically for $\ell \ge 2$, $m \ge 3$ ($T = \log_2(2\ell m) \ge \log_2 12 > 3.58$, $2.05\sqrt{2} < 2.9$, $D_{\ell,m}(K) \le 200 K^{1/2} 2^{4\sqrt{T}}$, $(160000\sqrt{2})^{2/3} < (2.3\times 10^5)^{2/3} < 2^{12}$, $12 + \frac83\sqrt{T} < 15\sqrt{T}$).
- **Critical metadata/terminology fix (`S40523`):** [[S38471]] is a *proved arithmetic theorem* asserting that $r^*_j(m)$ satisfies axioms (P2)–(P8). Theorem 1.8(b) proves a new multi-block inequality outside (P2)–(P8) that $r^*_j(m)$ violates for $\ell = \lceil m^\theta \rceil$, $\frac34\kappa < \theta < \frac32\kappa$ (arithmetic verified!). This **excludes $r^*$ as a model for $\chi(W_m^{\otimes j})$ and bypasses barrier [[S38471]]**; it does **NOT** refute [[S38471]]. `S40523` keeps the exact Statement of `S40446` and corrects the title and Description.
- **Verdict: Correct with fixes (`S40523`).**

### 2.7 Card S40447 (Theorem 1.9): $W$-tower $(Jm)^{4/3-o(1)}$, $W_3^{\otimes J}$, and growing-layer Dicke $D^n_k$
- **Part (a):** For $m \ge 3$ and $J \ge 4\log_2 m + 70$ (so $J \ge 77$, $r \ge \lceil J/2 \rceil \ge 39 \ge 35$):
  - [[S35500]](a),(b) on $W_{a_1} \otimes \dots \otimes W_{a_r}$ (all qubits lie in $B$, so $\pi_u^B = d_u$) gives $m_0^r / 2 \le K((d_{\max}+r-1)/(r-1))^{r-1}$.
  - Threshold check: $f(J) = \frac12 J - 7\log_2 J$ has global minimum at $J_* = 14/\ln 2 \approx 20.20$ with value $\approx -20.25 > -21$, so $J \ge 4\log_2 m + 70 > 4\log_2 m + 66 \implies \frac15(J-2) > 2 + \frac75\log_2 J + \frac25\log_2 m > \log_2(2K/m_0)$ for $K \le (Jm)^{4/3}$, and $(r-1)\log_2(4/3) > 0.2075(J-2) > \frac15(J-2)$, giving $(m_0/(2K))^{1/(r-1)} \ge \frac34$.
  - Hence $\Delta_r = d_{\max} - r \ge (r-1)(\frac34 m_0 - 2) - 1 \ge (r-1)\frac{m_0}{12} - 1 \ge \frac{7.5}{8.5}\frac{(r-1)m_0}{12} > \frac{Jm}{60}$ and $\Delta_r \ge 7.5 \ge 1$.
  - Over $t \ge (\lfloor J/2 \rfloor + 1)\mu(m) > Jm/8$ moves, $K > (Jm)^2/(480 D_{J,m}(K))$, giving $K > (Jm)^{4/3} 2^{-15\sqrt{\log_2(2Jm)}}$ ($C_0 = 15$, verified numerically across $m \in [3, 10^6]$).
  - Corollaries: $W_3^{\otimes J}$ for $1 \le J \le 76$ absorbed into $C'_0 = 22$; $J = \lceil m^{1/2+\delta} \rceil$ gives $m^{2 + \frac43\delta - o(1)}$ (note $\eta = \frac12 + \delta > \frac{\epsilon}{2} = \frac23\delta$, consistent with the height lemma [[S38018]]!).
- **Part (b):** Checked $4\log_2 n + 70 \le n/2 \iff n \ge 202$. For $k \le n/3$, $m = \lfloor n/k \rfloor \ge 3$ and [[S0314]] + [[S3796]] apply directly. For $n/3 < k \le n/2$: $202 \le n < 500$ is absorbed into $C_1 = C_0 + 5 = 20$ (note $D^n_{\lfloor n/2 \rfloor}$ also satisfies the bound trivially for $1 \le n \le 201$ with $C_1 = 20$); for $n \ge 500$, $k' = \lfloor n/4 \rfloor$ satisfies $k' \ge 4\log_2 n + 70$ and $n' = n - k + k' \ge \max(3k', \frac23 n)$, reducing cleanly to the first case via [[S0314]].
- **Verdict: Correct.**

### 2.8 Card S40448 (Lemma 1.10): Cross-block R5 move on $W_a \otimes W_b$
- Re-derived $M = \frac12(I - Z^{A\setminus\{i\}})\langle 0|_i \langle 0|_j \frac12(I - \lambda Q)$ for $a, b \ge 2$, $v_A = e_i$, $v_B = e_j$: if $x_i = x_j = 0$ and $|x_{A\setminus\{i\}}|$ is odd ($\ge 1$), then $|(x + v)_A| = |x_{A\setminus\{i\}}| + 1 \ge 2$, killing $Q(W_a \otimes W_b)$ identically while keeping $\frac12 W_{a-1} \otimes W_{b-1}$ (since weight $1$ is odd). Kills $T_{Q,\lambda}$ and maps all other terms to stabilizer states or $0$.
- Edge cases: $a = 1$ or $b = 1$ gives $\gamma(a-1,b-1) = 0$, trivial; at $a = b = 2$, $W_2 \otimes W_2$ is a stabilizer state with even $X$-weights in $A$ and $B$, so $|T_{Q,\lambda}| = 0$ and $|T| = 1 = 0 + \gamma(1,1)$ holds tightly. Combined with [[S35821]], covers all Hermitian Paulis with $|X(Q)| \ge 2$.
- **Verdict: Correct.**

### 2.9 Card S40449 (Proposition 1.11): Elementary RMS and $(k-1)$-moment slice multiplicity
- For fixed $j^* \in [k]$ and each $(i_j)_{j \ne j^*} \in \prod_{j \ne j^*} B_j$, contracting $\bigotimes_{j \ne j^*} \langle e_{i_j}|_{B_j}$ sends $W_m^{\otimes k}$ to $W_m$ of rank $\lceil m/2 \rceil$ ([[S0030]], all $m \ge 1$) and annihilates $t \in T$ unless $i_j \in J_t^{(j)}$ for every $j \ne j^*$. Summing and applying generalized Hölder with $k - 1 \ge 1$ equal exponents yields $\prod_{j \ne j^*} M_j \ge R$ for every $j^* \in [k]$, forcing $M_j \ge R^{1/(k-1)}$ in at least two blocks (otherwise omitting the sole exception gives $\prod_{j \ne j^*} M_j < R$). Part (b) specializes directly to $k = 3$. Non-NORM-BASED; tight on product decompositions.
- **Verdict: Correct.**

### 2.10 Card S40450 (Proposition 1.12): Total-qubit certificate ceiling $\to$ Replacement S40524
- **(a) General convexity bound:** Dropping $G_i = 0$ leaves $s' \le n_0/2$ stages with $K_{i_j} \ge S_j \ge 1$; convexity of $x^{1+\lambda}$ ($\lambda \in [0, 1]$) gives $S_0^{1+\lambda} < \frac{(1+\lambda)n_0^2}{8a} + \frac{(1+\lambda)n_0}{2} S_0^\lambda$, yielding the stated max bound. For Theorem CC ([[S37384]], [[S40444]]/[[S40521]], [[S40445]]/[[S40522]]) at $k_i \ge 1$: $n_i \ge \pi_i \ge k_i H(2+2h_{k_i}) + k_i + 1 > 4 k_i \Lambda(K_i)$, so $G_i = k_i + 1 < \frac{n_i}{4\Lambda(K_i)} + 1$; at $G_i = 1$, $1 < \frac{n_i}{4\Lambda(K_i)} + 1$ holds trivially. With $a = 24, \lambda = \frac12$: $(\frac{3/2}{96})^{2/3} = \frac{1}{16}$.
- **(b) Hypothetical $F(N) = N^{\lambda+o(1)}$ support-rank induction:** Verified $e_k(\lambda) = \frac{2+e_{k-1}(\lambda)}{2+\lambda}$ dominates Case 1 ($\frac{1+e_{k-1}}{1+\lambda} - \frac{2+e_{k-1}}{2+\lambda} = \frac{e_{k-1}-\lambda}{(1+\lambda)(2+\lambda)} > 0$), $\alpha_{k-1}(\lambda) = e_{k-1}(\lambda)/(k-1) \le 1$ holds even at $\lambda = 0$ (since $e_{k-1}(0) < 2$), and $e_k(0) = 2 - 2^{1-k} \implies \frac{k}{e_k(0)} > \frac{k}{2}$ for every $k \ge 2$.
- **Scope check vs [[S37880]] (sign-refined Lemma P) & non-Prim moves:** Even if Lemma P ([[S37381]]) is replaced by sign-refined Lemma P ([[S37880]]) inside Prim clusters, Prim's tree-weight bound $\Gamma_k = kH_k(2+h_k) \ge 3k\Lambda(K_i)$ already caps $k < \frac{n_i}{3\Lambda(K_i)}$ (and $G_i$ by $\frac{25}{57}k < \frac{n_i}{4\Lambda(K_i)}$), so Prim + [[S37880]] remains capped at $O(n_0^{4/3})$. However, [[S40450]] does **not** cap non-Prim mechanisms finding $k \gg n_i/\Lambda(K_i)$ terms of $\mathrm{MST}_\delta \le n_i - 6$ paired with [[S37880]], nor multi-Pauli / non-R5 descents.
- **Statement fixes (`S40524`):** (1) Replace undefined $|S_{k_i}|$ in (a) with explicit $G_i = 1$ or $G_i = k_i + 1$ certified by [[S37384]]/[[S40521]](c)/[[S40522]](b) and add [[S37384]], [[S35340]], [[S40443]] to `uses`; (2) in (b), state $F$ nondecreasing with $F \ge 8$ and write upper-bound exponent $k/e_k(0)$ instead of conflating it with equality for the true $\beta_k$ of [[S35340]].
- **Verdict: Correct with fixes (`S40524`).**

### 2.11 Card S40451 (Proposition 1.13): Minimal zero-sum connectivity $\to$ Replacement S40525
- **(a) Closure on $\mathbb F_2^{N_q}$:** Frame change [[S37300]](a) with $B' = \emptyset$ makes $A_u = \mathbb F_2^{N_q}$. With $N = B(u, \rho) \subsetneq Z$, $1 \le n = |N| \le L - 1$ and $1 \le |F| \le L - 1$, far pieces have invariance dimension $N_q - \sigma_w(u) \le N_q - (\rho + 1) - H^{(0)}_L = D - \tau - G$ with $G = H^{(0)}_L = \lfloor\Lambda(L)+\log_2 L\rfloor - 3 \ge 7 > \Lambda(|F|) - 4 + \log_2 n$. Lemma Q ([[S36820]]) on $W = \mathbb F_2^{N_q}$ forces $\sum_{w \in N} c_w w = 0$, contradicting minimality.
- **Edge cases checked:** (i) $L = 2$: the two states are proportional, so $\delta(u, w) = 0$, $B(u, \rho) = Z$ for all $\rho \ge 0$, (a) holds vacuously, and $\mathrm{MST}_\delta(Z) = 0$. (ii) Proportional states inside a minimal zero-sum of size $L \ge 3$ (e.g. $|0\rangle + (-i)(i|0\rangle) + 2|1\rangle - 2\sqrt{2}|+\rangle = 0$): [[S36820]] does not require distinct/non-proportional pieces, and in (b) the $v_j$ lie in disjoint positive distance annuli $(jH, (j+1)H]$ from $x$ so they are strictly distinct from $x$ and each other. (iii) Kruskal's identity $\mathrm{MST}_\delta(Z) = \sum_{s=0}^{(L-1)H-1}(\kappa_s - 1)$ holds verbatim even with weight-$0$ edges. (iv) Consistency with [[S2303]]: at $u = |0^n\rangle$ vs $L - 1$ full-support states, (a) at $\rho = 0$ forces $n \le H^{(0)}_L = L^{1/2+o(1)}$.
- **Fixes (`S40525`):** Define $B(u,\rho) = \{w \in Z : \delta(u,w) \le \rho\}$ inline and write weighted sub-sums $\sum_{w \in N} c_w w = 0$. **Verdict: Correct with fixes (`S40525`).**

---

## 3 Coordinator adoption checklist

1. **Adopt 6 unmodified cards from `cards-02/`** (with `referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]` and `status: refereed`):
   - `cards-02/S40440-top-layer-equivalence-Tk-le-kk-over-kfact-Sk.md`
   - `cards-02/S40442-support-rank-layer-two-five-thirds-settles-PG2-DL2.md` *(re-point `S40441` $\to$ `S40520` in `uses` if adopting `S40520`)*
   - `cards-02/S40443-support-rank-every-layer-k-over-ek-settles-PG-below-3.md` *(re-point `S40441` $\to$ `S40520` in `uses`)*
   - `cards-02/S40447-multi-block-W-tower-Jm-to-four-thirds-and-growing-Dicke.md` *(re-point `S40445` $\to$ `S40522` in `uses`)*
   - `cards-02/S40448-cross-block-R5-move-on-W-products.md`
   - `cards-02/S40449-elementary-RMS-slice-multiplicity-and-higher-moments-W-powers.md`
2. **Adopt 6 corrected replacement cards from `cards-04/`** (superseding `S40441`, `S40444`, `S40445`, `S40446`, `S40450`, `S40451`):
   - `cards-04/S40520-k-partite-degree-bucketing-exact-support-corrected.md`
   - `cards-04/S40521-higher-weight-closure-and-low-degree-R5-on-Y-r-corrected.md`
   - `cards-04/S40522-multi-block-additive-closure-and-Prim-clusters-corrected.md`
   - `cards-04/S40523-multi-block-summed-descent-ell-m-to-four-thirds-corrected.md`
   - `cards-04/S40524-total-qubit-certificate-ceiling-for-R5-descents-corrected.md`
   - `cards-04/S40525-minimal-zero-sum-connectivity-and-dimension-stability-corrected.md`
3. **Mark settled open cards:**
   - **[[S35347]]**, **[[S35268]]**, **[[S35227]]**: update `status: proved` (or `refereed`) via [[S40442]].
   - **[[S34739]]**: update `status: proved` (or `refereed`) for its primary question ($\exists \beta < 3$) via [[S40443]], noting in `Evidence`/`History` that the trailing "$N(K) \le C_0 K^{3/2}$?" clause stays open in [[S35211]].
   - **Do NOT mark [[S38471]] as refuted**—it remains a true theorem, now bypassed by [[S40523]] ([[S40446]]).
4. **Attempts lines:** Append Line 02's Section 3 lines to `S35211`, `S35352`, `S0338`, `S33375`, `S37976`, `S38297`, `S38299`, `S35354`, **with one edit on `S38297`**: replace `and refuting [[S38471]]` with `and excluding the stagnating profile of [[S38471]]`.

---

## 4 Sharpest next mathematical move

With [[S40447]] saturating the global $n_0^{4/3}$ Prim/Theorem-CC certificate ceiling ([[S40524]]/[[S40450]]) and [[S40442]]/[[S40443]] closing all fixed-layer support-rank problems up to that ceiling, **no further reshuffling of Theorem CC / Prim R5 descents can push past $n^{4/3}$ or reach [[S35211]]/[[S0622]]/[[S0023]]**. The sharpest mathematical move is to **attack the two escape hatches left open by [[S40524]]**:
1. **Lowering $\Lambda(K)$ below $K^{1/2}$** (via [[S39404]] / [[S39565]] / leverage / Gram-orthogonality, which immediately lifts *all* of [[S40442]], [[S40443]], [[S40446]], [[S40447]] simultaneously); OR
2. **Non-Prim dense-cluster certification with sign-refined Lemma P ([[S37880]])**: proving that at fixed layer 2 ($K = m^{6/5}$) or in the $W$-tower window ($K \le m^{2+\epsilon}$), some cluster of size $k \gg n_0/\Lambda(K)$ has $\mathrm{MST}_\delta \le \pi_u - 6$ (bypassing Prim's $O(k \Lambda(K))$ tree-weight cost).
