# Round 62, Line 02: Direct $D^n_k$ Closure, Support-Rank PG$_2$/PG$_k$, and Multi-Block $W$-Tower Bounds

**Status: DONE.**
- **FOUR HIGH-PRIORITY OPEN LEDGER QUESTIONS SETTLED (PROVED, NORM-BASED via [[S36820]]/[[S2303]]):**
  1. **[[S35347]] (PG$_2$) & [[S35268]] (PG$_2$ support form):** $S_2(K) \le K^{5/3}\,2^{O(\sqrt{\log_2(2K)})}$ ($\beta_2 \le \frac53 < 2$, matching the $\frac65$ exponent of $D^n_2$ on **every** arbitrarily weighted graph; card [[S40442]]).
  2. **[[S35227]] (DL$_2$):** every nonzero weight-$2$ vector on $m$ active vertices with $\ge m^{2-\eta}$ edges ($\eta < \frac13$) has $\chi(g) \ge c\,m^{1+\epsilon}$ for every $\epsilon < \frac{1-3\eta}{5}$ (card [[S40442]]).
  3. **[[S34739]] (PG($\beta < 3$)):** $N(K) = N_3(K) \le S_3(2K) \le K^{75/32}\,2^{O(\sqrt{\log_2(2K)})}$ ($\beta_3 \le \frac{75}{32} = 2.34375 < 3$, matching $\chi(D^n_3) \ge n^{32/25-o(1)}$ on **every** arbitrarily weighted $3$-uniform hypergraph; card [[S40443]]).
- **GENERAL-$k$ SUPPORT RANK & TOP-LAYER EQUIVALENCE:** For every fixed $k \ge 2$ with $e_k = \frac43 - \frac13(\frac25)^{k-1}$, $\max\{S_k(K), T_k(K), N_k(K), N_k^+(K)\} \le K^{k/e_k}\,2^{O_k(\sqrt{\log_2(2K)})}$ (**PROVED, NORM-BASED**, [[S40443]]); and unconditionally (non-NORM-BASED) $S_k(K) \le T_k(K) \le \frac{k^k}{k!} S_k(K)$ for all $k \ge 1$ ([[S40440]], settling the $k \ge 4$ comparison left open in [[S35341]]).
- **MULTI-BLOCK CLOSURE & $W$-TOWER / GROWING-LAYER DICKE BREAKTHROUGH (PROVED, NORM-BASED):** Multi-block closure on $Y_{\rm all} = \bigcup_{j=1}^r Y_{B_j}$ ([[S40445]]) yields $\chi(\Psi \otimes W_m^{\otimes \ell}) \ge g + \frac{\ell^2 m^2}{800 D_{\ell,m}(K)}$ when $K < 2g$ ([[S40446]], doubling the $\ell$-exponent over [[S38296]], shrinking the TG$''$ open window [[S38297]] to $[m^{4/3+4\theta/3-o(1)}, m^{2+\epsilon})$, and **refuting the stagnating profile barrier [[S38471]]**), and proves
  $$\chi(W_m^{\otimes J}) \ge (Jm)^{4/3}\,2^{-C_0\sqrt{\log_2(2Jm)}} \quad (m \ge 3,\ J \ge 4\log_2 m + 70),$$
  $$\chi(D^n_k) \ge n^{4/3}\,2^{-C_1\sqrt{\log_2(2n)}} \quad (4\log_2 n + 70 \le k \le n - 4\log_2 n - 70)$$
  ([[S40447]], crossing $m^2$ at height $J = \sqrt{m}$ instead of $J = m$, and giving $\chi(W_3^{\otimes J}) \ge J^{4/3-o(1)}$ and $\chi(D^n_{\lfloor n/2 \rfloor}) \ge n^{4/3-o(1)}$).
- **ADDITIONAL PROVED RESULTS:** Higher-weight closure on $Y_B^{(r)}$ & low-degree R5 move ([[S40444]], NORM-BASED); cross-block R5 move on $W_a \otimes W_b$ ([[S40448]], non-NORM-BASED); elementary non-NORM-BASED RMS / $(k-1)$-moment slice multiplicity for $W_m^{\otimes k}$ strengthening [[S37973]](d) ([[S40449]]); total-qubit certificate ceiling $O(n_0^{4/3})$ for multi-block / direct-$D^n_k$ R5 descents ([[S40450]], showing [[S40447]] saturates the global Round-56 ceiling); and minimal zero-sum connectivity / dimension stability ([[S40451]], NORM-BASED).
- **UNCONDITIONAL FIXED-LAYER EXPONENTS ($6/5$ at $k=2$, $32/25$ at $k=3$, $e_k < 4/3$ at fixed $k$):** Not raised unconditionally; exact obstructions isolated in Section 2.
- **IDs used:** S40440–S40451 (12 proposed cards in `cards-02/`; S40452–S40479 unused). Pure mathematical reasoning (no scripts).

---

## 0 Inputs read

- Brief and protocol: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/README.md`, `scripts/README-MEMORY.md`.
- Dossiers: `ledger/dossiers/dossier-S0338.md`, `ledger/dossiers/dossier-S35211.md`, `ledger/dossiers/dossier-S35347.md`, `ledger/dossiers/dossier-S37976.md`.
- Object indexes: `ledger/OBJECTS.md`, `ledger/objects/object-S35340.md`.
- Cards: `S0311`, `S0314`, `S3796`, `S33171`, `S33375`, `S34739`, `S35212`, `S35227`, `S35228`, `S35261`, `S35268`, `S35269`, `S35341`, `S35342`, `S35352`, `S35353`, `S35354`, `S35356`, `S35470`, `S35500`, `S35501`, `S35502`, `S35540`, `S35820`, `S35821`, `S35901`, `S35902`, `S36551`, `S36660`, `S36780`, `S36820`, `S37300`, `S37381`, `S37382`, `S37383`, `S37384`, `S37385`, `S37700`, `S37742`, `S37745`, `S37820`, `S37853`, `S37880`, `S37973`, `S37977`, `S38018`, `S38290`, `S38296`, `S38297`, `S38299`, `S38471`.
- Proof files: `attacks/round56-milestone/04-many-centres.md` (full).

---

## 1 Claims

### 1.0 Conventions and elementary bounds on $\Lambda$

Notation follows [[S35340]], [[S36780]], [[S37381]], [[S37382]]. For $x \in \mathbb F_2^n$, $|x|$ denotes Hamming weight and $\mathrm{supp}(x) = \{i \in [n] : x_i = 1\}$. For a stabilizer state $u$ on $N_q$ qubits, $A_u = a_u + V_u \subseteq \mathbb F_2^{N_q}$ is its computational-basis support, $d_u = \dim V_u$, $L_u \subseteq \mathbb F_2^{2N_q}$ its stabilizer Lagrangian modulo phases, $\mathrm{Stab}(u)$ the group of Hermitian Pauli operators $Q$ with $Qu = u$, and $\delta(u, w) = N_q - \dim(L_u \cap L_w)$ ([[S36780]]). For a coordinate set $B \subseteq [N_q]$, $\pi_u^B = \dim \pi_B(V_u)$ and $Y_B^{(r)} = \{x \in \mathbb F_2^{N_q} : |x_B| \ge r\}$ ($Y_B := Y_B^{(2)}$). For a finite set $N$ of stabilizer states, $G_N(u) = \{Q \in \mathrm{Stab}(u) : Qw = w\ \forall w \in N\}$ and $\mathrm{cd}_u(N) = \mathrm{rank}\,\mathrm{Stab}(u) - \mathrm{rank}\,G_N(u)$ ([[S37381]]). A decomposition $(T, c)$ of $\phi = \sum_{w \in T} c_w w$ is *zero-sum free* if $c_w \ne 0$ for all $w \in T$ and no nonempty subset $N \subseteq T$ satisfies $\sum_{w \in N} c_w w = 0$ (every optimal decomposition is automatically zero-sum free with pairwise non-proportional terms). For $s \ge 1$, $h(s) = h_s = \sum_{i=1}^s \frac{1}{i} \le 1 + \ln s$, $h(0) = 0$.

**Elementary $\Lambda$-bound (PROVED).** With $\Lambda(N) = 8 + \log_2 N + 12\sqrt{s_N \log_2(2s_N)}$, $s_N = N\,2^{1+\sqrt{2\log_2(16N)}}$ of [[S36660]]/[[S36820]]:
1. For every real $x \ge 1$, $\ln x = 2 \ln \sqrt{x} \le \frac{2}{e}\sqrt{x}$ (since $y \mapsto y/e - \ln y$ is minimized at $y = e$ with value $0$), so $\log_2 x \le \frac{2}{e\ln 2}\sqrt{x} < 1.1\sqrt{x}$, hence $x \le 2^{1.1\sqrt{x}}$, and $x^{2k} \le 2^{2.2 k \sqrt{x}} < 2^{3k\sqrt{x}}$.
2. Put $t = \log_2(2N) \ge 1$ ($N \ge 1$). Then $\log_2(16N) = t + 3 \le 4t$, so $\sqrt{2\log_2(16N)} \le \sqrt{8t} < 3\sqrt{t}$, $s_N \le N\,2^{1+3\sqrt{t}}$, and $\log_2(2s_N) = t + 1 + \sqrt{2\log_2(16N)} \le 5t \le 5\cdot 2^{1.1\sqrt{t}}$. Hence $\sqrt{s_N \log_2(2s_N)} \le \sqrt{10}\,N^{1/2}\,2^{2.05\sqrt{t}}$, and $8 + \log_2 N = 7 + t \le 8t \le 8 N^{1/2}\,2^{2.05\sqrt{t}}$. Thus for all $N \ge 1$:
   $$\Lambda(N) \le (8 + 12\sqrt{10})\,N^{1/2}\,2^{2.05\sqrt{\log_2(2N)}} < 46\,N^{1/2}\,2^{2.05\sqrt{\log_2(2N)}}. \tag{1}$$
   Also $\Lambda(N) \ge 8 + \log_2 N$ and $\Lambda(N) \ge 12\sqrt{2N\cdot 2} = 24\sqrt{N}$ for all $N \ge 1$, and $\Lambda$ is strictly increasing in $N$.
3. Put $D_0(K) := 2(\Lambda(K) + \log_2 K + 1)(2 + \ln K) + 2$. Since $\Lambda(K) \ge 8 + \log_2 K > \log_2 K + 1$ and $2 + \ln K \le 3\log_2(2K) \le 3\cdot 2^{1.1\sqrt{\log_2(2K)}}$, for all $K \ge 1$:
   $$D_0(K) \le 4\Lambda(K)\cdot 3\cdot 2^{1.1\sqrt{\log_2(2K)}} + 2 \le 13\Lambda(K)\,2^{1.1\sqrt{\log_2(2K)}} < 600\,K^{1/2}\,2^{3.15\sqrt{\log_2(2K)}}. \tag{2}$$

---

### 1.1 Top-layer equivalence $T_k(K) \le \frac{k^k}{k!} S_k(K)$ (PROVED; card S40440)

**Lemma 1.1.** *For every integer $k \ge 1$ and every integer $K \ge 1$, with $S_k(K)$ and $T_k(K)$ as in [[S35340]]:*
$$S_k(K) \le T_k(K) \le \frac{k^k}{k!}\,S_k(K).$$

*Proof.* The lower bound $S_k(K) \le T_k(K)$ is immediate from $\Lambda_k \subseteq \Lambda_{\le k}$. For the upper bound, let $h \in \mathbb C^{2^n}$ be supported on $\Lambda_{\le k}$ with $\chi(h) \le K$, and let $H = \{\mathrm{supp}(x) : x \in \mathrm{supp}(h) \cap \Lambda_k\}$. If $|H| = 0$ there is nothing to prove; assume $|H| \ge 1$. Color each coordinate $i \in [n]$ independently and uniformly in $\{1, \dots, k\}$, yielding a partition $[n] = B_1 \sqcup \dots \sqcup B_k$. For any fixed $k$-element set $e \in H$, the probability that $|e \cap B_r| = 1$ for all $r = 1, \dots, k$ is $k!/k^k$. By linearity of expectation, there exists a partition $[n] = B_1 \sqcup \dots \sqcup B_k$ for which $H' := \{e \in H : |e \cap B_r| = 1\ \forall r \in [k]\}$ satisfies $|H'| \ge \frac{k!}{k^k} |H| \ge 1$ (in particular every $B_r$ is nonempty).

Apply the commuting product of Pauli projectors
$$P := \prod_{r=1}^k \frac{1}{2}(I - Z^{B_r})$$
to $h$, setting $g := P h$. Each Pauli projector maps every stabilizer state to a scalar multiple of a stabilizer state or $0$, so $\chi(g) \le \chi(h) \le K$. On any computational basis vector $|x\rangle$ with $|x| \le k$, we have $P|x\rangle = |x\rangle$ if and only if $|x_{B_r}|$ is odd for every $r \in [k]$, and $P|x\rangle = 0$ otherwise. Since $0$ is even, every odd nonnegative integer is at least $1$, so $|x_{B_r}|$ odd for all $r \in [k]$ forces $|x| = \sum_{r=1}^k |x_{B_r}| \ge k$. Combined with $|x| \le k$, this holds if and only if $|x| = k$ and $|x_{B_r}| = 1$ for every $r \in [k]$. Therefore $g$ is supported purely on $\Lambda_k$, with $\mathrm{supp}(g) = \{x \in \Lambda_k : \mathrm{supp}(x) \in H'\}$, so $|\mathrm{supp}(g)| = |H'| \ge \frac{k!}{k^k}|H|$. By definition of $S_k(K)$, $|H'| \le S_k(K)$, hence $|H| \le \frac{k^k}{k!} S_k(K)$. Taking the supremum over all $n$ and $h$ yields $T_k(K) \le \frac{k^k}{k!} S_k(K)$. $\square$

*Remark.* This settles the comparison between $T_k(K)$ and $S_k(K)$ for $k \ge 4$ left open in [[S35341]] (where the mod-4 sieve only resolved $k \le 3$). Combined with [[S35341]], it gives $N_k^+(K) \le T_k(2K) \le \frac{k^k}{k!} S_k(2K)$ for all $k \ge 1$.

---

### 1.2 $k$-partite degree bucketing of arbitrary weight-$k$ vectors (PROVED; card S40441)

**Lemma 1.2.** *Let $k \ge 2$ and let $g \in \mathbb C^{2^n}$ be nonzero and supported on $\Lambda_k$, with support $k$-uniform hypergraph $H = \{\mathrm{supp}(x) : g(x) \ne 0\}$ of size $M = |H| \ge 1$. Set $L = \lfloor \log_2 M \rfloor$. Then there exist pairwise disjoint coordinate sets $B_1, \dots, B_k \subseteq [n]$ and a nonzero vector $g'$ on $U = B_1 \sqcup \dots \sqcup B_k$ supported on $H' = \{e \in H : |e \cap B_r| = 1\ \forall r \in [k]\}$ such that:*
1. $\chi(g') \le \chi(g)$;
2. $M' := |H'| \ge \frac{k!}{k^k (L + k)^k}\,M$, *and for $k = 2$, $M' \ge \frac{M}{(L + 2)(L + 1)}$;*
3. $\Delta_{B_1} := \max_{v \in B_1} \deg_{H'}(v) \le (2k)^{\frac{k-1}{k}}\,M^{\frac{k-1}{k}}$.

*Proof.* Every active vertex $v \in V(H) = \bigcup_{e \in H} e$ has $1 \le \deg_H(v) \le M$. Partition $V(H)$ into dyadic degree buckets
$$V_a := \{v \in V(H) : 2^a \le \deg_H(v) < 2^{a+1}\}, \qquad a = 0, 1, \dots, L.$$
Classify each edge $e \in H$ by the nondecreasing $k$-tuple $(a_1, \dots, a_k)$ ($0 \le a_1 \le \dots \le a_k \le L$) of bucket indices of its $k$ vertices. The number of such $k$-tuples is $\binom{L + k}{k} \le (L + k)^k$ (and for $k = 2$, exactly $\frac{(L+2)(L+1)}{2}$). By pigeonhole, some sorted tuple $(a_1, \dots, a_k)$ contains a subset $E_1 \subseteq H$ of size
$$M_1 := |E_1| \ge \frac{M}{\binom{L+k}{k}} \ge \frac{M}{(L+k)^k}.$$

Now construct pairwise disjoint sets $B_1, \dots, B_k$ with $B_r \subseteq V_{a_r}$: for each distinct bucket index $a$ occurring with multiplicity $m_a \ge 1$ in $(a_1, \dots, a_k)$, color every vertex $v \in V_a$ independently and uniformly at random with a color in $R_a := \{r \in [k] : a_r = a\}$ (of size $m_a$), and let $B_r$ be the set of vertices receiving color $r$. The sets $B_1, \dots, B_k$ are pairwise disjoint and $B_r \subseteq V_{a_r}$. For any fixed edge $e \in E_1$, $e$ has exactly $m_a$ distinct vertices in $V_a$ for each distinct $a$ in $(a_1, \dots, a_k)$, so the probability that $|e \cap B_r| = 1$ for all $r \in [k]$ is
$$p := \prod_a \frac{m_a!}{m_a^{m_a}}.$$
Since $\sum_a m_a = k$, the multinomial expansion $1 = \left(\sum_a \frac{m_a}{k}\right)^k \ge \frac{k!}{\prod_a m_a!} \prod_a \left(\frac{m_a}{k}\right)^{m_a} = \frac{k!}{k^k} \cdot \frac{1}{p}$ gives $p \ge \frac{k!}{k^k}$. (For $k = 2$: if $a_1 < a_2$ then $p = 1$, and if $a_1 = a_2$ then $p = \frac12$, so $p M_1 \ge \frac12 \cdot \frac{2M}{(L+2)(L+1)} = \frac{M}{(L+2)(L+1)}$.) By linearity of expectation, some choice of $B_1, \dots, B_k$ yields $M' = |H'| \ge p M_1 \ge \frac{k!}{k^k (L+k)^k} M$ (and $\ge \frac{M}{(L+2)(L+1)}$ for $k = 2$). Note $M' \ge 1$.

Set $U = B_1 \sqcup \dots \sqcup B_k$ and define
$$g' := \left(\prod_{r=1}^k \frac{1}{2}(I - Z^{B_r})\right) \langle 0^{[n] \setminus U}|_{[n]\setminus U}\, g.$$
Contraction with $\langle 0|$ ([[S0373]]) and Pauli projections send every stabilizer state to a scalar multiple of a stabilizer state or $0$, so $\chi(g') \le \chi(g)$. Since $g$ is supported on $\Lambda_k$, $\langle 0^{[n]\setminus U}| g$ is supported on $\{x \in \mathbb F_2^U : \mathrm{supp}(x) \in H,\ \mathrm{supp}(x) \subseteq U\}$, and as in Lemma 1.1 the product $\prod_{r=1}^k \frac12(I - Z^{B_r})$ keeps exactly those weight-$k$ strings with $|x_{B_r}| = 1$ for every $r \in [k]$, i.e. $\mathrm{supp}(x) \in H'$ (with the same nonzero amplitudes as $g$). Thus (1) and (2) hold.

For (3), let $v \in B_1 \subseteq V_{a_1}$. First, $\deg_{H'}(v) \le \deg_H(v) < 2^{a_1 + 1}$. Second, every edge in $H'$ containing $v$ chooses one vertex from each of $B_2, \dots, B_k$, so $\deg_{H'}(v) \le \prod_{r=2}^k |B_r|$. For each $r \in \{2, \dots, k\}$, every $w \in B_r \subseteq V_{a_r}$ satisfies $\deg_H(w) \ge 2^{a_r} \ge 2^{a_1}$ (since $a_1 \le a_r$). By the handshaking identity $\sum_{w \in V(H)} \deg_H(w) = kM$, we get
$$|B_r|\,2^{a_1} \le \sum_{w \in B_r} \deg_H(w) \le kM \implies |B_r| \le \frac{kM}{2^{a_1}}.$$
Therefore
$$\deg_{H'}(v) \le \min\!\left(2^{a_1 + 1},\ \left(\frac{kM}{2^{a_1}}\right)^{k-1}\right) \le \left(2^{a_1 + 1}\right)^{\frac{k-1}{k}} \left(\left(\frac{kM}{2^{a_1}}\right)^{k-1}\right)^{\frac{1}{k}} = (2k)^{\frac{k-1}{k}}\,M^{\frac{k-1}{k}}. \qquad \square$$

---

### 1.3 Support-rank theorems: PG$_2$, DL$_2$, PG($\beta < 3$), and general $k$ (PROVED, NORM-BASED; cards S40442, S40443)

**Theorem 1.3 (Layer-2 support rank: $S_2(K) \le K^{5/3+o(1)}$; settles [[S35347]], [[S35268]], [[S35227]]; PROVED, NORM-BASED; card S40442).**
*There exist absolute constants $C_2, C'_2 > 0$ such that:*
1. *For every $n \ge 1$ and every nonzero $g \in \mathbb C^{2^n}$ supported on $\Lambda_2$ with $M = |\mathrm{supp}\,g| \ge 1$:*
   $$\chi(g) \ge M^{3/5}\,2^{-C_2 \sqrt{\log_2(2M)}}.$$
2. *For every $K \ge 1$,*
   $$\max\{S_2(K),\, T_2(K),\, N_2(K),\, N_2^+(K)\} \le K^{5/3}\,2^{C'_2 \sqrt{\log_2(2K)}}.$$
3. *Consequently: (i) [[S35347]] (PG$_2$) and [[S35268]] hold for every $\beta > \frac53$; (ii) [[S35227]] (DL$_2$) holds for every $\eta \in (0, \frac13)$ and every $\epsilon \in (0, \frac{1-3\eta}{5})$.*

**Theorem 1.4 (Layer-$k$ support rank: $S_k(K) \le K^{k/e_k + o(1)}$; settles [[S34739]]; PROVED, NORM-BASED; card S40443).**
*Let $e_1 = 1$ and $e_k = \frac25(2 + e_{k-1}) = \frac43 - \frac13(\frac25)^{k-1}$ for $k \ge 2$. For every integer $k \ge 2$ there exist constants $C_k, C'_k > 0$ (depending only on $k$) such that:*
1. *For every $n \ge 1$ and every nonzero $g \in \mathbb C^{2^n}$ supported on $\Lambda_k$ with $M = |\mathrm{supp}\,g| \ge 1$:*
   $$\chi(g) \ge M^{e_k / k}\,2^{-C_k \sqrt{\log_2(2M)}}.$$
2. *For every $K \ge 1$,*
   $$\max\{S_k(K),\, T_k(K),\, N_k(K),\, N_k^+(K)\} \le K^{k / e_k}\,2^{C'_k \sqrt{\log_2(2K)}}.$$
3. *At $k = 3$ ($e_3 = \frac{32}{25}$, $3/e_3 = \frac{75}{32} = 2.34375 < 3$): $N(K) = N_3(K) \le K^{75/32}\,2^{C'_3\sqrt{\log_2(2K)}}$, settling [[S34739]] (PG($\beta < 3$)) for every $\beta > \frac{75}{32}$.*

*Proof of Theorems 1.3 and 1.4 (by induction on $k \ge 1$).*
We prove by induction on $k \ge 1$ that there exist constants $c_k \in (0, 1]$ and $D_k \ge 0$ (with $c_1 = \frac12$, $D_1 = 0$) such that every nonzero $g \in \mathbb C^{2^n}$ supported on $\Lambda_k$ with $M = |\mathrm{supp}\,g| \ge 1$ satisfies
$$\chi(g) \ge c_k\,M^{\alpha_k}\,2^{-D_k \sqrt{\log_2(2M)}}, \qquad \alpha_k := \frac{e_k}{k}. \tag{3}$$
(Note that $c_k \ge 2^{-C_k \sqrt{\log_2(2M)}}$ once $C_k = D_k + \log_2(1/c_k)$, since $\sqrt{\log_2(2M)} \ge 1$ for all $M \ge 1$; this immediately gives part (1) of both theorems.)

*Base case $k = 1$.* Restricting the inactive qubits to $|0\rangle$ ([[S0373]]) and applying [[S0311]] at $k = 1$ (equivalently [[S33171]] with $\zeta = 0$) gives $\chi(g) \ge \lceil M/2 \rceil \ge \frac12 M = \frac12 M^{1}\,2^{0}$, so (3) holds with $c_1 = \frac12$, $D_1 = 0$, $\alpha_1 = e_1 = 1$.

*Inductive step ($k - 1 \to k$, $k \ge 2$).* Assume (3) holds for $k - 1$ with $(c_{k-1}, D_{k-1}, \alpha_{k-1})$; note $\alpha_{k-1} = \frac{e_{k-1}}{k-1} \in (0, 1]$ since $1 \le e_{k-1} < \frac43$ and $k - 1 \ge 1$. Let $g \in \mathbb C^{2^n}$ be nonzero and supported on $\Lambda_k$ with $H = \mathrm{supp}(g)$, $M = |H| \ge 1$, and $K = \chi(g) \ge 1$.

If $K \ge M$, then since $e_k < \frac43 < 2 \le k$ we have $\alpha_k < 1$, so $K \ge M \ge M^{\alpha_k}$, and (3) holds trivially for any $c_k \le 1, D_k \ge 0$. Assume therefore $1 \le K < M$, so $\log_2(2K) \le \log_2(2M)$.

Apply Lemma 1.2 ([[S40441]]) to $g$: we obtain disjoint blocks $B_1, \dots, B_k$ and a nonzero vector $g'$ on $U = B_1 \sqcup \dots \sqcup B_k$ supported on $H' \subseteq B_1 \times \dots \times B_k$ with $\chi(g') \le K$,
$$M' := |H'| \ge \frac{k!}{k^k (L + k)^k}\,M \qquad (L = \lfloor \log_2 M \rfloor), \tag{4}$$
and
$$1 \le \Delta := \max_{v \in B_1} \deg_{H'}(v) \le (2k)^{\frac{k-1}{k}}\,M^{\frac{k-1}{k}}. \tag{5}$$

Define
$$E := c_{k-1}\,\Delta^{\alpha_{k-1} - 1}\,2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}.$$
For every integer $d \in [1, \Delta]$, since $\alpha_{k-1} - 1 \le 0$ and $\sqrt{\log_2(2d)} \le \sqrt{\log_2(2\Delta)}$, we have
$$c_{k-1}\,d^{\alpha_{k-1}}\,2^{-D_{k-1}\sqrt{\log_2(2d)}} = d \cdot c_{k-1}\,d^{\alpha_{k-1} - 1}\,2^{-D_{k-1}\sqrt{\log_2(2d)}} \ge d \cdot E. \tag{6}$$

Define the parameter
$$\pi := \frac{E M'}{2 K} - 1, \qquad H^*_s := \lfloor \Lambda(K) + \log_2 s \rfloor + 1 \quad (s \ge 1),$$
and let $s \ge 0$ be the largest integer satisfying $2 s H^*_s (2 + \ln s) + s + 1 \le \pi$ ($s = 0$ if $\pi < 4 H^*_1 + 2$). Let $D_0(K) = 2(\Lambda(K) + \log_2 K + 1)(2 + \ln K) + 2$ as in (2).

**Case 1: $s = 0$.** Then $\pi < 4 H^*_1 + 2 \le 4(\Lambda(K) + 1) + 2 \le D_0(K)$ (equality at $K = 1$, strict for $K \ge 2$). Thus $\frac{E M'}{2K} = \pi + 1 < D_0(K) + 1 \le 2 D_0(K)$, giving
$$4 K D_0(K) > E M' = c_{k-1}\,M'\,\Delta^{\alpha_{k-1} - 1}\,2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}.$$
Since $\alpha_{k-1} - 1 \le 0$, plugging in (4) and (5) gives
$$4 K D_0(K) > c_{k-1}\,\frac{k!}{k^k (L + k)^k}\,(2k)^{\frac{k-1}{k}(\alpha_{k-1} - 1)}\,M^{1 + \frac{k-1}{k}(\alpha_{k-1} - 1)}\,2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}.$$
Note $1 + \frac{k-1}{k}(\alpha_{k-1} - 1) = \frac{1 + (k-1)\alpha_{k-1}}{k} = \frac{1 + e_{k-1}}{k}$. Using (2) with $\log_2(2K) \le \log_2(2M)$, $\log_2(2\Delta) \le \log_2(4kM) \le \log_2(2M) + \log_2(2k)$ (so $\sqrt{\log_2(2\Delta)} \le \sqrt{\log_2(2M)} + \sqrt{\log_2(2k)}$), and $(L + k)^k \le (k+1)^k (\log_2(2M))^k \le (k+1)^k 2^{2k \sqrt{\log_2(2M)}}$, we obtain
$$K^{3/2} \ge \tilde c_k\,M^{\frac{1 + e_{k-1}}{k}}\,2^{-\tilde D_k \sqrt{\log_2(2M)}}$$
for explicit constants $\tilde c_k, \tilde D_k > 0$ depending only on $k$. Raising to the $2/3$ power gives exponent $\frac{2(1 + e_{k-1})}{3k}$. Since $e_{k-1} \ge 1$,
$$\frac{2}{3}(1 + e_{k-1}) - \frac{2}{5}(2 + e_{k-1}) = \frac{4 e_{k-1} - 2}{15} \ge \frac{2}{15} > 0,$$
so $M^{\frac{2(1+e_{k-1})}{3k}} \ge M^{\frac{e_k}{k}}$, establishing (3) in Case 1.

**Case 2: $s \ge 1$.** We run an R5 descent on block $B_1$ starting from $g'_0 = g'$, $H'_0 = H'$, $B_1^{(0)} = B_1$, for $t := \lfloor M' / (4\Delta) \rfloor + 1 > \frac{M'}{4\Delta}$ stages $j = 0, 1, \dots, t - 1$. At stage $j$, we maintain $g'_j$ supported on $H'_j \subseteq B_1^{(j)} \times B_2 \times \dots \times B_k$ with $|H'_j| \ge M' - 2j\Delta$ and $K_j := \chi(g'_j) \le K$. For every $j \le t - 1 = \lfloor M'/(4\Delta) \rfloor$,
$$|H'_j| \ge M' - 2\left\lfloor \frac{M'}{4\Delta} \right\rfloor \Delta \ge \frac{M'}{2} > 0,$$
so $g'_j \ne 0$. Let $T_j$ be an optimal decomposition of $g'_j$ ($|T_j| = K_j \le K$); by optimality $(T_j, c^{(j)})$ is zero-sum free with nonzero coefficients. Since every $x \in \mathrm{supp}(g'_j)$ has $|x_{B_1^{(j)}}| = 1$, $g'_j$ vanishes on $Y_{B_1^{(j)}} = \{x : |x_{B_1^{(j)}}| \ge 2\}$.

*Slice reach on $B_1^{(j)}$.* For each $v \in B_1^{(j)}$ with $d_v := \deg_{H'_j}(v) \ge 1$, the contraction $\langle e_v|_{B_1^{(j)}} g'_j$ is a nonzero vector on $B_2 \sqcup \dots \sqcup B_k$ supported on $\Lambda_{k-1}$ with support size $d_v \le \Delta$. By the inductive hypothesis (3) at $k - 1$ and (6),
$$\chi(\langle e_v|_{B_1^{(j)}} g'_j) \ge c_{k-1}\,d_v^{\alpha_{k-1}}\,2^{-D_{k-1}\sqrt{\log_2(2d_v)}} \ge d_v\,E.$$
The nonzero vectors among $\{\langle e_v|_{B_1^{(j)}} u : u \in T_j\}$ span $\langle e_v|_{B_1^{(j)}} g'_j$, and $\langle e_v|_{B_1^{(j)}} u \ne 0$ requires $e_v \in \pi_{B_1^{(j)}}(A_u)$. Since the vectors $\{e_v : v \in B_1^{(j)}\}$ are affinely independent, the $\pi_u$-dimensional flat $\pi_{B_1^{(j)}}(A_u)$ ($\pi_u := \dim \pi_{B_1^{(j)}}(V_u)$) contains at most $\pi_u + 1$ of them. Summing over $v \in B_1^{(j)}$:
$$\sum_{u \in T_j} (\pi_u + 1) \ge \sum_{v \in B_1^{(j)},\, d_v \ge 1} \chi(\langle e_v|_{B_1^{(j)}} g'_j) \ge E \sum_{v \in B_1^{(j)}} d_v = E\,|H'_j| \ge \frac{E M'}{2}.$$
Hence some $u_j \in T_j$ satisfies $\pi_{u_j} \ge \frac{E M'}{2 K_j} - 1 \ge \frac{E M'}{2 K} - 1 = \pi$.

*Cluster Pauli & R5 move.* Since $K_j \le K$ and $\Lambda$ is increasing, $H^*_s$ dominates $H_s$ computed in $T_j$. By definition of $s \ge 1$, $\pi_{u_j} \ge \pi \ge 2 s H^*_s (2 + \ln s) + s + 1 \ge s H_s(2 + 2h_s) + s + 1$. Theorem CC ([[S37384]]) therefore yields a Hermitian Pauli operator $Q$ whose $X$-part $v = X(Q)$ has $|v \cap B_1^{(j)}| \ge 2$, fixing $u_j$ and at least $s$ further elements of $T_j$ (so $|T_{j, Q, +1}| \ge s + 1$). Note that this forces $s + 1 \le |T_j| \le K$, so $s \le K - 1$.

Pick two distinct coordinates $v_1, v_2 \in \mathrm{supp}(v) \cap B_1^{(j)}$ and apply $\langle 00|_{v_1 v_2} \frac{1}{2}(I - Q)$ to $g'_j$. For every $x$ with $x_{v_1} = x_{v_2} = 0$, the shifted string $x + v$ satisfies $(x + v)_{v_1} = (x + v)_{v_2} = 1$, so $|(x + v)_{B_1^{(j)}}| \ge 2$, hence $x + v \in Y_{B_1^{(j)}}$ and $g'_j(x + v) = 0$. Thus $\langle 00|_{v_1 v_2}(Q g'_j) = 0$, and
$$\langle 00|_{v_1 v_2}\,\frac{1}{2}(I - Q)\,g'_j = \frac{1}{2}\langle 00|_{v_1 v_2}\,g'_j =: \frac{1}{2}\,g'_{j+1}.$$
Here $g'_{j+1}$ lives on $B_1^{(j+1)} \sqcup B_2 \sqcup \dots \sqcup B_k$ with $B_1^{(j+1)} = B_1^{(j)} \setminus \{v_1, v_2\}$ and is supported on $H'_{j+1} = H'_j - \{v_1, v_2\}$, removing at most $\deg_{H'_j}(v_1) + \deg_{H'_j}(v_2) \le 2\Delta$ edges: $|H'_{j+1}| \ge |H'_j| - 2\Delta \ge M' - 2(j+1)\Delta$. Meanwhile $\frac12(I - Q)$ kills all $|T_{j, Q, +1}| \ge s + 1$ terms fixed by $Q$, and maps the remaining $K_j - |T_{j, Q, +1}|$ terms (followed by $\langle 00|_{v_1 v_2}$) to scalar multiples of stabilizer states or $0$. Therefore
$$K_j \ge (s + 1) + K_{j+1}.$$

*Telescoping and solving.* Summing over $j = 0, \dots, t - 1$ (using $K_t \ge 0$):
$$K \ge K_0 - K_t \ge t(s + 1) > \frac{M'}{4\Delta}(s + 1). \tag{7}$$
Since $s$ is maximal and $1 \le s \le K - 1$, $s + 1 \le K$ violates the condition, so
$$\pi < 2(s + 1) H^*_{s+1}(2 + \ln(s + 1)) + (s + 1) + 1 \le (s + 1)\big[2(\Lambda(K) + \log_2 K + 1)(2 + \ln K) + 2\big] = (s + 1) D_0(K),$$
where we used $(s+1) + 1 \le 2(s+1)$ for $s \ge 1$. Since $s \ge 1$ implies $\pi \ge 4 H^*_1 + 2 \ge 38$, we have $\frac{E M'}{2K} = \pi + 1 < 2(s + 1) D_0(K)$, i.e.
$$s + 1 > \frac{E M'}{4 K D_0(K)}.$$
Substituting into (7):
$$16 K^2 D_0(K) > (M')^2 E \Delta^{-1} = c_{k-1}\,(M')^2\,\Delta^{\alpha_{k-1} - 2}\,2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}.$$
Since $\alpha_{k-1} - 2 < 0$, substituting (4) and (5) gives
$$16 K^2 D_0(K) > c_{k-1} \left(\frac{k!}{k^k (L + k)^k}\right)^2 (2k)^{\frac{k-1}{k}(\alpha_{k-1} - 2)}\,M^{2 + \frac{k-1}{k}(\alpha_{k-1} - 2)}\,2^{-D_{k-1}\sqrt{\log_2(2\Delta)}}.$$
Check the exponent of $M$:
$$2 + \frac{k-1}{k}(\alpha_{k-1} - 2) = \frac{2k + (k-1)\alpha_{k-1} - 2k + 2}{k} = \frac{2 + e_{k-1}}{k}.$$
Using (2) (with $\log_2(2K) \le \log_2(2M)$), $(L + k)^{2k} \le (k+1)^{2k} 2^{3k\sqrt{\log_2(2M)}}$, and $\sqrt{\log_2(2\Delta)} \le \sqrt{\log_2(2M)} + \sqrt{\log_2(2k)}$:
$$K^{5/2} \ge \hat c_k\,M^{\frac{2 + e_{k-1}}{k}}\,2^{-\hat D_k \sqrt{\log_2(2M)}}.$$
Raising to the $2/5$ power gives
$$K \ge \hat c_k^{2/5}\,M^{\frac{2(2 + e_{k-1})}{5k}}\,2^{-\frac{2}{5}\hat D_k \sqrt{\log_2(2M)}} = \hat c_k^{2/5}\,M^{\frac{e_k}{k}}\,2^{-\frac{2}{5}\hat D_k \sqrt{\log_2(2M)}},$$
completing the induction for (3) and proving part (1) of Theorems 1.3 and 1.4.

*Part (2) (upper bounds on $S_k, T_k, N_k, N_k^+$).* Let $g$ be nonzero on $\Lambda_k$ with $\chi(g) \le K$ and $M = |\mathrm{supp}\,g| \ge 1$. By [[S35342]], $M \le (k+1)K(K+1)\cdots(K+k-1) \le (k+1)!(2K)^k$, so $\log_2(2M) \le a_k \log_2(2K)$ for a constant $a_k$ depending only on $k$. Part (1) gives $M^{e_k/k} \le K\,2^{C_k \sqrt{a_k \log_2(2K)}}$, hence $S_k(K) \le K^{k/e_k}\,2^{\frac{k}{e_k} C_k \sqrt{a_k}\sqrt{\log_2(2K)}}$. By [[S35341]] and Lemma 1.1 ([[S40440]]):
$$N_k(K) \le S_k(2K), \qquad T_k(K) \le \frac{k^k}{k!} S_k(K), \qquad N_k^+(K) \le T_k(2K) \le \frac{k^k}{k!} S_k(2K).$$
Absorbing the $k$-dependent constant factors into $2^{C'_k \sqrt{\log_2(2K)}}$ (since $\sqrt{\log_2(2K)} \ge 1$) proves part (2) of both theorems.

*Part (3) (settling [[S35347]], [[S35268]], [[S35227]], [[S34739]]).*
- For any $\beta > \frac53$, $2^{C'_2 \sqrt{\log_2(2K)}} = O_\beta(K^{\beta - 5/3})$, so $S_2(K), N_2(K) \le C_\beta K^\beta$, answering [[S35347]] and [[S35268]] affirmatively.
- For [[S35227]] (DL$_2$): given $\eta \in (0, \frac13)$ and $\epsilon \in (0, \frac{1-3\eta}{5})$, any nonzero $g$ on $\Lambda_2$ with $m$ active vertices and $M = |\mathrm{supp}\,g| \ge m^{2-\eta}$ satisfies
  $$\chi(g) \ge M^{3/5}\,2^{-C_2 \sqrt{\log_2(2M)}} \ge m^{\frac{3}{5}(2-\eta)}\,2^{-C_2 \sqrt{\log_2(2m^2)}} = m^{1 + \frac{1-3\eta}{5}}\,2^{-O(\sqrt{\log m})} \ge c\,m^{1+\epsilon}$$
  for all $m \ge 1$ and an explicit $c = c(\eta, \epsilon) > 0$ (since $x \mapsto m^{\frac{1-3\eta}{5}-\epsilon} 2^{-C_2\sqrt{\log_2(2m^2)}}$ is positive on $m \ge 1$ and tends to $+\infty$). This answers [[S35227]] affirmatively (and also matches [[S35228]]).
- At $k = 3$: $e_3 = \frac25(2 + \frac65) = \frac{32}{25}$, so $3/e_3 = \frac{75}{32} = 2.34375 < 3$, and for any $\beta > \frac{75}{32}$, $N(K) = N_3(K) \le C_\beta K^\beta$, answering [[S34739]] affirmatively. $\square$

*Sanity checks.* (i) At $k = 2$, $D^n_2$ has $M = \binom{n}{2} = \Theta(n^2)$, giving $\chi(D^n_2) \ge n^{6/5 - o(1)}$, recovering [[S37385]] directly for arbitrary weights. (ii) At $k = 3$, $D^n_3$ has $M = \binom{n}{3} = \Theta(n^3)$, giving $\chi(D^n_3) \ge n^{32/25 - o(1)}$, recovering [[S37820]] directly for arbitrary weights and graphs. (iii) [[S35269]](a) applied to $S_2(K) \le K^{5/3+o(1)}$ would give $N(K) \le K^{8/3+o(1)}$, and [[S35222]] would give $S_3(K) \le K^{5/2+o(1)}$; Theorem 1.4 strictly improves both to $K^{75/32+o(1)}$.

---

### 1.4 Higher-weight closure on $Y_B^{(r)}$ and low-degree R5 move (PROVED, NORM-BASED; card S40444)

We also record the direct higher-weight generalization of [[S37300]] / [[S37382]] / [[S37383]] / [[S37384]] to $Y_B^{(r)} = \{x \in \mathbb F_2^{N_q} : |x_B| \ge r\}$ ($r \ge 2$), which operates directly on $D^n_k$ or any weight-$k$ hypergraph without passing to a $k$-partite subgraph.

**Theorem 1.5 (PROVED, NORM-BASED; card S40444).** *Let $r \ge 2$ be an integer, $B \subseteq [N_q]$ a coordinate set, and $Y_B^{(r)} = \{x \in \mathbb F_2^{N_q} : |x_B| \ge r\}$. Let $\phi : \mathbb F_2^{N_q} \to \mathbb C$ vanish on $Y_B^{(r)}$, and let $(T, c)$ be a zero-sum free decomposition of $\phi$ with $K = |T|$ terms and nonzero coefficients. Put $\pi_w = \dim \pi_B(V_w)$ and $H_n^{(r)} := \lfloor \Lambda(K) + \log_2 n \rfloor + 2r - 3$ ($\Lambda$ of [[S36660]]).*
*(a) (Frame change on $Y_B^{(r)}$.) For any $u \in T$ and information set $B' \subseteq B$ of $\pi_B(V_u)$, the Clifford $g \in \mathcal C_{[N_q]\setminus B'}$ of [[S37300]](a) makes $gu$ full-dimensional, preserves $\delta$, $\dim \pi_{B'}(V_w)$, $\mathrm{cd}_u(N)$, nonzero coefficients and zero-sum freeness, and maps $\phi$ to $g\phi$ vanishing on $Y_{B'}^{(r)}$.*
*(b) (Additive closure on $Y_B^{(r)}$.) Let $u \in T$, $\rho \ge 0$ an integer, $N = B(u, \rho)$, $n = |N|$. If $\mathrm{cd}_u(N) \le \pi_u - r$, then some $v \in T$ has $\rho < \delta(u, v) \le \rho + H_n^{(r)}$.*
*(c) (Prim clusters on $Y_B^{(r)}$.) Let $u \in T$ and $s \ge 1$ be an integer with $\pi_u \ge P_s^{(r)} + \Gamma_s^{(r)} = s H_s^{(r)}(2 + 2h_s) + s + r - 1$, where $P_s^{(r)} = s H_s^{(r)} h_s + s + r - 1$ and $\Gamma_s^{(r)} = s H_s^{(r)}(2 + h_s)$. Then there exists $S_s \subseteq T$ containing $u$ with $|S_s| = s + 1$ and $\mathrm{MST}_\delta(S_s) \le \Gamma_s^{(r)}$. Consequently $U := \pi_B(X(G_{S_s}(u))) \le \mathbb F_2^B$ has*
$$\dim U \ge \pi_u - \Gamma_s^{(r)} - s \ge P_s^{(r)} - s = s H_s^{(r)} h_s + r - 1 \ge r,$$
*and in particular some Hermitian Pauli $Q \in G_{S_s}(u)$ fixes $S_s$ and satisfies $|X(Q) \cap B| \ge r$.*
*(d) (Low-degree R5 move on arbitrary weight-$k$ hypergraphs.) Let $g \in \mathbb C^{2^n}$ be supported on $\Lambda_k$ ($k \ge 1$) with support hypergraph $H$, $B = [n]$, $r = k + 1$, and let $T$ be an optimal decomposition of $g$. If $u \in T$ and $s \ge 1$ satisfy the hypothesis of (c) (so $D_U := \dim X(G_{S_s}(u)) \ge d_u - \Gamma_s^{(k+1)} - s \ge k + 1$), let $I \subseteq [n]$ be any information set of $U = X(G_{S_s}(u))$ ($|I| = D_U$) and let $S \subseteq I$ consist of the $k + 1$ vertices of $I$ of smallest degree in $H$. Then there exists $Q \in G_{S_s}(u)$ with $S \subseteq \mathrm{supp}(X(Q))$, giving*
$$\chi(g) \ge (s + 1) + \chi(g|_{x_S = 0}), \qquad |H| - |H - S| \le \sum_{i \in S} \deg_H(i) \le \frac{k(k+1)}{D_U}\,|H|.$$
*Moreover, choosing $s$ maximal subject to $P_s^{(k+1)} + \Gamma_s^{(k+1)} \le d_u$ automatically yields $D_U \ge \frac{1}{4} d_u$.*

*Proof.*
(a) Since $B' \subseteq B$, $Y_{B'}^{(r)} \subseteq Y_B^{(r)}$. Membership in $Y_{B'}^{(r)}$ depends only on $x_{B'}$, so $Y_{B'}^{(r)}$ is a union of fibres $\{x_{B'}\} \times \mathbb F_2^{[N_q]\setminus B'}$, on each of which $\phi$ vanishes. Since $g = I_{B'} \otimes g_{[N_q]\setminus B'}$ acts linearly on each fibre separately, $g\phi$ vanishes on $Y_{B'}^{(r)}$. The remaining properties are verbatim [[S37300]](a),(b).

(b) Apply (a) and rename $gT, gu, g\phi, B'$ as $T, u, \phi, B$, so $A_u = \mathbb F_2^{N_q}$, $|B| = \pi_u$, and $\phi = 0$ on $Y_B^{(r)}$. As in [[S37382]], $e_w(u) = 0$, $\delta(u, w) \le \sigma_w(u) \le \delta(u, w) + 1$, and $J := \bigcap_{w \in N} I_w(u) = X(G_N(u))$ has codimension $\mathrm{cd}_u(N)$ in $\mathbb F_2^{N_q}$. Suppose no $v \in T$ has $\rho < \delta(u, v) \le \rho + H_n^{(r)}$; put $F = T \setminus N$, $g_w = (w/u)\mathbf 1_{A_w}$, $f = \sum_{w \in N} c_w g_w$. On $Y_B^{(r)}$, $f + \sum_{w \in F} c_w g_w = \phi/u = 0$. For any $R \subseteq B$ with $|R| = r$, let $W_R = \{x \in \mathbb F_2^{N_q} : x_i = 1\ \forall i \in R\} \subseteq Y_B^{(r)}$, of dimension $D = N_q - r$. If no $w \in F$ meets $W_R$, then $f \equiv 0$ on $W_R$ immediately. Otherwise $1 \le N_{\rm far} \le K - 1$ (so $K \ge 2$). Each of the $n$ near summands $c_w g_w|_{W_R}$ is invariant under $I_w(u) \cap V_{W_R}$ of codimension $\le \sigma_w(u) \le \rho + 1 =: \tau$ in $V_{W_R}$. Each far piece $g_w|_{W_R}$ lives on $A_w \cap W_R$, of codimension $\le r$ in $A_w$, so by [[S35820]](a) its invariance dimension is at most
$$\iota_w(u) + r = N_q - \sigma_w(u) + r \le N_q - (\rho + H_n^{(r)} + 1) + r = (N_q - r) - (\rho + 1) - (H_n^{(r)} - 2r) = D - \tau - G$$
with $G := H_n^{(r)} - 2r = \lfloor \Lambda(K) + \log_2 n \rfloor - 3$. Since $\Lambda(K) \ge 8$ and $n \ge 1$, $G \ge 5 \ge 1$; and $G > \Lambda(K) + \log_2 n - 4 > \Lambda(N_{\rm far}) - 4 + \log_2 n$. Lemma Q ([[S36820]]) gives $f \equiv 0$ on $W_R$. Since $Y_B^{(r)} = \bigcup_{|R|=r} W_R$, $f \equiv 0$ on $Y_B^{(r)}$.

Now $f$ is $J$-invariant, and $U := \pi_B(J) \le \mathbb F_2^B$ has $\dim U \ge |B| - \mathrm{cd}_u(N) = \pi_u - \mathrm{cd}_u(N) \ge r$. Let $I' \subseteq B$ be an information set of $U$ ($|I'| = \dim U \ge r$), so $\pi_{I'}(U) = \mathbb F_2^{I'}$. For every $x \in \mathbb F_2^{N_q}$, there exists $v \in J$ with $\pi_{I'}(x + v) = \mathbf 1_{I'}$, hence $|(x + v)_B| \ge |I'| \ge r$, so $x + v \in Y_B^{(r)}$ and $f(x) = f(x + v) = 0$. Thus $f \equiv 0$ on $\mathbb F_2^{N_q}$, so $\sum_{w \in N} c_w w = uf = 0$ with $u \in N$, contradicting zero-sum freeness.

(c) Identical to the proofs of [[S37383]] (Lemma K) and [[S37384]] (Theorem CC) with $H = H_s^{(r)}$, $P_s^{(r)} = s H h_s + s + r - 1$, $\Gamma_s^{(r)} = s H (2 + h_s)$, and budget margin $r$ instead of $2$: in Lemma K(i), $\mathrm{cd}_x(N) \le \mathrm{MST}_\delta(D) + n - 1 \le s H h_s + s - 1 = P_s^{(r)} - r \le \pi_x - r$, enabling (b). At the end of Prim, $|S_s| = s + 1$ with $\mathrm{MST}_\delta(S_s) \le \Gamma_s^{(r)}$, so Lemma P ([[S37381]]) gives $\mathrm{cd}_u(S_s) \le \Gamma_s^{(r)} + s$. Hence
$$\dim \pi_B(X(G_{S_s}(u))) \ge \pi_u - \mathrm{cd}_u(S_s) \ge \pi_u - \Gamma_s^{(r)} - s \ge P_s^{(r)} - s = s H_s^{(r)} h_s + r - 1 \ge r$$
(as $s \ge 1$ and $H_s^{(r)} \ge 9$). Any $r$-dimensional subspace of $\mathbb F_2^B$ has an information set of size $r$ and hence contains a vector of weight $\ge r$, giving $Q \in G_{S_s}(u)$ with $|X(Q) \cap B| \ge r$.

(d) Since $\pi_I(U) = \mathbb F_2^I$ and $S \subseteq I$ ($|S| = k + 1 \le D_U$), there is $v \in U = X(G_{S_s}(u))$ with $v_I = \mathbf 1_S$, hence $S \subseteq \mathrm{supp}(v)$, and a Hermitian Pauli $Q \in G_{S_s}(u)$ with $X(Q) = v$. Apply $\langle 0^S|_S \frac12(I - Q)$ to $g$: for any $x$ with $x_S = 0^S$, $(x + v)_i = 1$ for all $i \in S$, so $|x + v| \ge |S| = k + 1$ and $g(x + v) = 0$. Thus $\langle 0^S|_S (Q g) = 0$, leaving $\frac12 g|_{x_S = 0}$ while killing all $s + 1$ terms of $S_s$, so $\chi(g) \ge (s + 1) + \chi(g|_{x_S = 0})$. Since $S$ consists of the $k + 1$ smallest-degree vertices in $I$, the average of $\deg_H$ over $S$ is at most its average over $I$:
$$\sum_{i \in S} \deg_H(i) \le \frac{k + 1}{|I|} \sum_{i \in I} \deg_H(i) \le \frac{k + 1}{D_U} \sum_{i \in [n]} \deg_H(i) = \frac{k(k+1)}{D_U}\,|H|.$$
Finally, for $s \ge 1$ and $H = H_s^{(k+1)} \ge 9$, $\frac{\Gamma_s^{(k+1)} + s}{P_s^{(k+1)} + \Gamma_s^{(k+1)}} = \frac{sH(2+h_s) + s}{sH(2+2h_s) + s + k} \le \frac{3H + 1}{4H + 1} < \frac{3}{4}$ (checking $s = 1$: $\frac{3H+1}{4H+1+k} < \frac34$; for $s \ge 2$, $h_s \ge \frac32$, so $\frac{2+h_s+1/H}{2+2h_s} \le \frac{3.5+1/9}{5} < \frac34$). Since $P_s^{(k+1)} + \Gamma_s^{(k+1)} \le d_u$, we get $D_U \ge d_u - \frac34 d_u = \frac14 d_u$. $\square$

*Remark on direct $D^n_k$ descent via Theorem 1.5.* On $D^n_k$ directly, combining [[S35500]](c) ($d_u \gtrsim_k (n^k/K)^{1/(k-1)}$) with Theorem 1.5(c),(d) gives $\Omega_k(n)$ stages and $K \gtrsim_k n \cdot d_u / \Lambda(K)$, yielding $\chi(D^n_k) \ge n^{\frac{4k-2}{3k-1} - o(1)}$ ($\frac65$ at $k = 2$, $\frac54$ at $k = 3$, $\to \frac43$ as $k \to \infty$); on arbitrary $k$-uniform hypergraphs without degree bucketing, the low-degree bound (d) yields $\Omega_k(d_u)$ stages and $S_k(K) \le K^{\frac{3k+1}{4}+o(1)}$ ($\frac74$ at $k = 2$, $\frac52$ at $k = 3$). Degree bucketing (Theorem 1.4) strictly sharpens this at every finite $k$.

---

### 1.5 Multi-block additive closure and Prim clusters on $\bigcup_{j=1}^r Y_{B_j}$ (PROVED, NORM-BASED; card S40445)

**Theorem 1.6 (Multi-block closure & Prim clusters; PROVED, NORM-BASED; card S40445).**
*Let $B = B_1 \sqcup \dots \sqcup B_r \subseteq [N_q]$ ($r \ge 1$) be pairwise disjoint coordinate blocks, $Y_{\rm all} = \bigcup_{j=1}^r Y_{B_j}$ where $Y_{B_j} = \{x \in \mathbb F_2^{N_q} : |x_{B_j}| \ge 2\}$, $\phi : \mathbb F_2^{N_q} \to \mathbb C$ vanishing on $Y_{\rm all}$, and $(T, c)$ a zero-sum free decomposition of $\phi$ with $K = |T|$ terms and nonzero coefficients. Put $\pi_w^B = \dim \pi_B(V_w)$ and $H_n = \lfloor \Lambda(K) + \log_2 n \rfloor + 1$ ($\Lambda$ of [[S36660]], independent of $r$).*
*(a) (Multi-block Theorem AC.) Let $u \in T$, $\rho \ge 0$ an integer, $N = B(u, \rho)$, $n = |N|$. If $\mathrm{cd}_u(N) \le \pi_u^B - (r + 1)$, then some $v \in T$ satisfies $\rho < \delta(u, v) \le \rho + H_n$.*
*(b) (Multi-block Theorem CC.) Let $u \in T$ and $s \ge 1$ be an integer with*
$$\pi_u^B \ge s H_s (2 + 2h_s) + s + r \qquad \big(\text{implied by }\pi_u^B \ge 2 s H_s (2 + \ln s) + s + r\big).$$
*Then there exists a Hermitian Pauli operator $Q$ fixing $u$ and at least $s$ further elements of $T$ such that $|X(Q) \cap B_{j^*}| \ge 2$ for some block $j^* \in \{1, \dots, r\}$.*

*Proof.*
(a) Pick an information set $I \subseteq B$ of $\pi_B(V_u)$ ($|I| = \pi_u^B$, $\pi_I(V_u) = \mathbb F_2^I$), and write $I_j = I \cap B_j$ so $I = I_1 \sqcup \dots \sqcup I_r$. Apply Frame Change [[S37300]](a) with $B' = I$ (a Clifford unitary $g = I_I \otimes g_{[N_q]\setminus I}$): then $A_{gu} = \mathbb F_2^{N_q}$, and $\delta$, $\mathrm{cd}_u(N)$, nonzero coefficients and zero-sum freeness are preserved. Let $Y^* := \bigcup_{j=1}^r Y_{I_j}$. Since $I_j \subseteq B_j$, $Y^* \subseteq Y_{\rm all}$, and membership in $Y^*$ depends only on $x_I$, so $Y^*$ is a union of fibres $\{x_I\} \times \mathbb F_2^{[N_q]\setminus I}$ on which $\phi$ vanishes; hence $g\phi$ vanishes on $Y^*$. Rename $gT, gu, g\phi$ as $T, u, \phi$.

As in [[S37382]], $e_w(u) = 0$, $\delta(u, w) \le \sigma_w(u) \le \delta(u, w) + 1$, and $J := \bigcap_{w \in N} I_w(u) = X(G_N(u))$ has codimension $\mathrm{cd}_u(N)$ in $\mathbb F_2^{N_q}$. Suppose no $v \in T$ has $\rho < \delta(u, v) \le \rho + H_n$; set $F = T \setminus N$, $g_w = (w/u)\mathbf 1_{A_w}$, $f = \sum_{w \in N} c_w g_w$. On $Y^*$, $f + \sum_{w \in F} c_w g_w = 0$. Crucially, every point of $Y^*$ lies in a **codimension-$2$** face $W_{a, b} = \{x \in \mathbb F_2^{N_q} : x_a = x_b = 1\}$ for some $j \in [r]$ and distinct $a, b \in I_j$ (note that blocks with $|I_j| \le 1$ have $Y_{I_j} = \emptyset$). Applying Lemma Q ([[S36820]]) on each such codimension-$2$ face $W_{a, b}$ verbatim as in [[S37382]] ($D = N_q - 2$, $\tau = \rho + 1$, $G = H_n - 4 > \Lambda(K - 1) - 4 + \log_2 n$, far invariance $\le N_q - \sigma_w(u) + 2 \le D - \tau - G$) gives $f \equiv 0$ on $W_{a, b}$, hence $f \equiv 0$ on $Y^*$.

For the extension step, let $U := \pi_I(J) \le \mathbb F_2^I$. Then
$$\dim U = \dim J - \dim(J \cap \ker \pi_I) \ge (N_q - \mathrm{cd}_u(N)) - (N_q - |I|) = \pi_u^B - \mathrm{cd}_u(N) \ge r + 1.$$
Let $I' \subseteq I$ be an information set of $U$ ($|I'| = \dim U \ge r + 1$). For every $x \in \mathbb F_2^{N_q}$, since $\pi_{I'}(U) = \mathbb F_2^{I'}$, there exists $v \in J$ such that $(x + v)_i = 1$ for all $i \in I'$. Since $I' \subseteq I_1 \sqcup \dots \sqcup I_r$ has size $\ge r + 1$, by pigeonhole there exists $j \in [r]$ with $|I' \cap I_j| \ge 2$, hence $|(x + v)_{I_j}| \ge 2$, so $x + v \in Y_{I_j} \subseteq Y^*$. By $J$-invariance of $f$, $f(x) = f(x + v) = 0$. Hence $f \equiv 0$ on $\mathbb F_2^{N_q}$, so $\sum_{w \in N} c_w w = uf = 0$, contradicting zero-sum freeness.

(b) Because $\pi_w^B = \dim \pi_B(V_w)$ is $1$-Lipschitz in $\delta$ ([[S36780]](b)), Lemma K ([[S37383]]) and Prim's algorithm in Theorem CC ([[S37384]]) go through verbatim with $H = H_s$, $P_s := s H h_s + s + r$, $\Gamma_s := s H(2 + h_s)$, and budget margin $r + 1$ in place of $2$ (in Lemma K(i), $\mathrm{cd}_x(N) \le s H h_s + s - 1 = P_s - (r + 1) \le \pi_x^B - (r + 1)$, enabling (a)). Prim constructs $S_s \subseteq T$ of size $s + 1$ containing $u$ with $\mathrm{MST}_\delta(S_s) \le \Gamma_s$. By Lemma P ([[S37381]]), $\mathrm{cd}_u(S_s) \le \Gamma_s + s$, so
$$\dim \pi_B(X(G_{S_s}(u))) \ge \pi_u^B - \mathrm{cd}_u(S_s) \ge (P_s + \Gamma_s) - (\Gamma_s + s) = s H_s h_s + r \ge r + 1$$
(since $s \ge 1$ and $H_s \ge 9$). Hence $\pi_B(X(G_{S_s}(u)))$ contains a vector $v_B \in \mathbb F_2^B$ of Hamming weight $\ge r + 1$. By pigeonhole over the $r$ blocks $B_1, \dots, B_r$, some block $B_{j^*}$ has $|v_B \cap B_{j^*}| \ge 2$. Lifting $v_B$ to $Q \in G_{S_s}(u)$ yields the desired Hermitian Pauli fixing $S_s$. $\square$

---

### 1.6 Multi-block summed descent and $W$-tower / growing-layer Dicke bounds (PROVED, NORM-BASED; cards S40446, S40447)

**Lemma 1.7 (Multi-block projection reach for $\Psi \otimes \bigotimes_{j=1}^r W_{a_j}$; PROVED).**
*Let $\Psi \ne 0$ be a vector on a qubit set $R$, $B = B_1 \sqcup \dots \sqcup B_r$ ($r \ge 1$) disjoint blocks of sizes $a_1, \dots, a_r \ge 1$ disjoint from $R$, and $T$ a finite set of stabilizer states with $\Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r} \in \operatorname{span} T$. Then*
$$\left(\prod_{j=1}^r a_j\right) \chi(\Psi) \le \sum_{u \in T} \left(\frac{\pi_u^B + r}{r}\right)^r, \qquad \pi_u^B := \dim \pi_B(V_u).$$

*Proof.* For each tuple $\iota = (i_1, \dots, i_r) \in B_1 \times \dots \times B_r$, contracting $B_1, \dots, B_r$ with $\langle e_{i_1}, \dots, e_{i_r}|_B$ sends $\Psi \otimes \bigotimes_{j=1}^r W_{a_j}$ to $\Psi$ and sends each $u \in T$ to a scalar multiple of a stabilizer state on $R$, which is $0$ unless $(e_{i_1}, \dots, e_{i_r}) \in \pi_B(A_u)$. Thus at least $\chi(\Psi)$ terms $u \in T$ satisfy $(e_{i_1}, \dots, e_{i_r}) \in \pi_B(A_u)$. Summing over all $\prod_{j=1}^r a_j$ tuples gives $(\prod_{j=1}^r a_j) \chi(\Psi) \le \sum_{u \in T} P_r(\pi_B(A_u))$, where $P_r(\pi_B(A_u))$ counts tuples $(i_1, \dots, i_r)$ with $(e_{i_1}, \dots, e_{i_r}) \in \pi_B(A_u)$. Applying [[S35500]](a) to the $\pi_u^B$-dimensional affine subspace $\pi_B(A_u) \subseteq \mathbb F_2^B$ yields $P_r(\pi_B(A_u)) \le ((\pi_u^B + r)/r)^r$. $\square$

**Theorem 1.8 (Multi-block summed descent; PROVED, NORM-BASED; card S40446).**
*Let $\Lambda$ be as in [[S36660]], and for integers $\ell \ge 2$, $m \ge 3$ put*
$$D_{\ell, m}(N) := 2\big(\Lambda(N) + \log_2(\ell m + 1) + 1\big)\big(2 + \ln(\ell m + 1)\big) + 2.$$
*Let $\Psi \ne 0$ be a vector on a finite qubit set $R$, $g = \chi(\Psi)$, and $K = \chi(\Psi \otimes W_m^{\otimes \ell})$.*
*(a) If $K < 2g$, then*
$$K \ge g + \frac{\ell^2 m^2}{800\,D_{\ell, m}(K)}.$$
*(b) Consequently, $\chi(\Psi \otimes W_m^{\otimes \ell}) \ge 2\chi(\Psi)$ whenever $\chi(\Psi) \le (\ell m)^{4/3}\,2^{-15\sqrt{\log_2(2\ell m)}}$.*

*Proof.*
(a) Assume $K < 2g$. Set $m_0 := \max(3, \lceil m/2 \rceil)$ and $r_{\rm stop} := \max(1, \lceil \ell/2 \rceil - 1)$. Maintain a state $\phi = \Psi \otimes W_{a_1} \otimes \dots \otimes W_{a_r}$ whose active block sizes satisfy $m_0 \le a_j \le m$ for all $j \in [r]$, starting with $r = \ell$ and $a_1 = \dots = a_\ell = m$, and stopping as soon as $r = r_{\rm stop}$. Note that every active state before stopping has $r \ge \max(2, \lceil \ell/2 \rceil) \ge \ell/2$, and $\chi(\phi) \le K$ (each step below does not increase rank).

At an active state $\phi$ with $r \ge 2$ blocks $B = B_1 \sqcup \dots \sqcup B_r$ of sizes $a_j \ge m_0$, let $T$ be an optimal decomposition of $\phi$ ($K' = |T| = \chi(\phi) \le K < 2g$). By Lemma 1.7,
$$m_0^r\,g \le \left(\prod_{j=1}^r a_j\right) g \le K'\left(\frac{\pi_{\max}^B + r}{r}\right)^r < 2g\left(\frac{\pi_{\max}^B + r}{r}\right)^r,$$
where $\pi_{\max}^B = \max_{u \in T} \pi_u^B$. Taking $r$-th roots and using $r \ge 2$:
$$\frac{\pi_{\max}^B + r}{r} > m_0\,2^{-1/r} \ge \frac{m_0}{\sqrt{2}} \implies \Delta_r := \pi_{\max}^B - r > r\left(\frac{m_0}{\sqrt{2}} - 2\right).$$
Since $m_0 \ge 3$ and $\frac{1}{\sqrt{2}} - \frac{2}{3} > \frac{1}{25}$ (check: $\frac{2}{3} + \frac{1}{25} = \frac{53}{75}$ and $\frac{53^2}{75^2} = \frac{2809}{5625} < \frac{1}{2}$), we have $\frac{m_0}{\sqrt{2}} - 2 > \frac{m_0}{25}$, hence
$$\Delta_r > \frac{r m_0}{25} \ge \frac{\ell m}{100}.$$
In particular $\Delta_r > 0$, and since $\pi_{\max}^B$ and $r$ are integers, $\pi_{\max}^B \ge r + 1$.

Pick $u \in T$ with $\pi_u^B = \pi_{\max}^B$. Let $H^*_s = \lfloor \Lambda(K) + \log_2 s \rfloor + 1$ ($s \ge 1$), and let $s \ge 0$ be the largest integer with $2 s H^*_s (2 + \ln s) + s \le \Delta_r$ ($s = 0$ if none).
- If $s \ge 1$: $\pi_u^B = \Delta_r + r \ge 2 s H^*_s (2 + \ln s) + s + r$. Since $\phi$ vanishes on $Y_{\rm all} = \bigcup_{j=1}^r Y_{B_j}$ and $K' \le K$, Theorem 1.6(b) ([[S40445]]) yields a Hermitian Pauli $Q$ fixing $u$ and at least $s$ further elements of $T$ with $|X(Q) \cap B_{j^*}| \ge 2$ for some $j^* \in [r]$.
- If $s = 0$: since $\dim \pi_B(X(\mathrm{Stab}(u))) = \dim \pi_B(V_u) = \pi_u^B \ge r + 1$, there exists $Q \in \mathrm{Stab}(u)$ (fixing $u$, i.e. $s + 1 = 1$ term) with $|X(Q) \cap B| \ge r + 1$, hence $|X(Q) \cap B_{j^*}| \ge 2$ for some $j^* \in [r]$.

In both cases, applying the R5 move ([[S35821]] verbatim on block $B_{j^*}$) yields
$$\chi(\phi) \ge (s + 1) + \chi\big(\Psi \otimes W_{a_{j^*} - 2} \otimes \bigotimes_{j \ne j^*} W_{a_j}\big).$$
We lower-bound $s + 1$: since $s \le \Delta_r \le \ell m$, $s + 1 \le \ell m + 1$. If $s = 0$, then $\Delta_r < 4 H^*_1 + 1 \le D_{\ell, m}(K)$, so $s + 1 = 1 > \Delta_r / D_{\ell, m}(K)$. If $s \ge 1$, then by maximality of $s$,
$$\Delta_r < 2(s + 1) H^*_{s+1}(2 + \ln(s + 1)) + (s + 1) \le (s + 1)\,D_{\ell, m}(K),$$
so again $s + 1 > \frac{\Delta_r}{D_{\ell, m}(K)} > \frac{\ell m}{100\,D_{\ell, m}(K)}$.

Update $a_{j^*} \leftarrow a_{j^*} - 2$. If the new $a_{j^*} < m_0$ (note $a_{j^*}^{\rm new} = a_{j^*}^{\rm old} - 2 \ge 3 - 2 = 1$, so $W_{a_{j^*}}$ is nonzero), contract block $B_{j^*}$ with $\langle e_1|_{B_{j^*}}$ (sending $W_{a_{j^*}}$ to $1$ without increasing $\chi$) and remove block $j^*$ ($r \leftarrow r - 1$).

Before the process stops at $r = r_{\rm stop}$, it removes exactly $\ell - r_{\rm stop} = \min(\ell - 1, \lfloor \ell/2 \rfloor + 1) \ge \ell/2$ blocks (verified directly for $\ell = 2, 3, 4$ and all $\ell \ge 5$). Each removed block started at $m$ and dropped strictly below $m_0$ in steps of $2$, requiring $\mu(m) = \lfloor (m - m_0)/2 \rfloor + 1$ R5 moves: $\mu(3) = 1 \ge \frac34$, $\mu(4) = 1 = \frac44$, and for $m \ge 5$, $\mu(m) = \lfloor \lfloor m/2 \rfloor / 2 \rfloor + 1 = \lfloor m/4 \rfloor + 1 > \frac m4$. Thus at least $t \ge \frac{\ell}{2} \cdot \frac{m}{4} = \frac{\ell m}{8}$ R5 moves occur. At termination, contracting the remaining $r_{\rm stop}$ blocks with $\langle e_1|$ maps $\phi_{\rm end}$ to $\Psi$, so $\chi(\phi_{\rm end}) \ge \chi(\Psi) = g$. Telescoping gives
$$K \ge g + t \cdot \frac{\ell m}{100\,D_{\ell, m}(K)} \ge g + \frac{\ell^2 m^2}{800\,D_{\ell, m}(K)}.$$

(b) Suppose $g \le (\ell m)^{4/3}\,2^{-15\sqrt{T}}$ where $T := \log_2(2\ell m) \ge \log_2(12) > 3.5$, and suppose for contradiction $K < 2g$. Then $K < 2(\ell m)^{4/3}$, so $\log_2(2K) \le 2 + \frac43 T \le 2T$ (since $T > 3$). By (1),
$$\Lambda(K) \le 46 K^{1/2}\,2^{2.05\sqrt{2T}} < 46 K^{1/2}\,2^{2.9\sqrt{T}}.$$
Also $\log_2(\ell m + 1) + 1 \le T + 1 \le 2T \le 2\cdot 2^{1.1\sqrt{T}}$ and $2 + \ln(\ell m + 1) \le 2 + T \le 2T \le 2\cdot 2^{1.1\sqrt{T}}$, giving
$$D_{\ell, m}(K) \le 2\big(48 K^{1/2}\,2^{2.9\sqrt{T}}\big)\big(2\cdot 2^{1.1\sqrt{T}}\big) + 2 \le 200 K^{1/2}\,2^{4\sqrt{T}}.$$
By (a), using $K - g < g$ and $K^{1/2} < \sqrt{2}\,g^{1/2}$:
$$g > K - g \ge \frac{\ell^2 m^2}{800 \cdot 200\sqrt{2}\,g^{1/2}\,2^{4\sqrt{T}}} \implies g^{3/2} > \frac{\ell^2 m^2}{2.3 \times 10^5\,2^{4\sqrt{T}}}.$$
Raising to the $2/3$ power (note $(2.3 \times 10^5)^{2/3} < 2^{12}$ and $\sqrt{T} > 1.8$):
$$g > (\ell m)^{4/3}\,2^{-12 - \frac{8}{3}\sqrt{T}} > (\ell m)^{4/3}\,2^{-15\sqrt{T}},$$
contradiction. Hence $K \ge 2g$. $\square$

*Refutation of the stagnating profile barrier [[S38471]].* For any $0 < \kappa < \frac12$, the profile $r^*_j(m) = \lceil m^{4/3+\kappa} \rceil + j \lceil m^{4/3-\kappa/2} \rceil$ of [[S38471]] satisfies $r^*_{j+\ell}(m) \le (1 + 2\ell m^{-3\kappa/2}) r^*_j(m) < 2 r^*_j(m)$ for $j \ge 2$ and $\ell = \lceil m^\theta \rceil$ whenever $\theta < \frac{3}{2}\kappa$, while staying at $r^*_j(m) \le 3 m^{4/3+\kappa}$. Theorem 1.8(b) forces $\chi(W_m^{\otimes (j+\ell)}) \ge 2\chi(W_m^{\otimes j})$ whenever $\chi(W_m^{\otimes j}) \le m^{\frac43(1+\theta) - o(1)}$, which **strictly exceeds $3 m^{4/3+\kappa}$** as soon as $\theta > \frac{3}{4}\kappa$. Thus Theorem 1.8 goes genuinely beyond all single-block and cross-height relations modelled by [[S38471]].

**Theorem 1.9 (Multi-block $W$-tower and growing-layer Dicke bounds; PROVED, NORM-BASED; card S40447).**
*There exist absolute constants $C_0, C'_0, C_1 > 0$ such that:*
*(a) For every integer $m \ge 3$ and every integer $J \ge 4\log_2 m + 70$:*
$$\chi(W_m^{\otimes J}) \ge (Jm)^{4/3}\,2^{-C_0\sqrt{\log_2(2Jm)}}.$$
*In particular: (i) $\chi(W_3^{\otimes J}) \ge J^{4/3}\,2^{-C'_0\sqrt{\log_2(2J)}}$ for all $J \ge 1$; (ii) for every $\delta > 0$ and $J = \lceil m^{1/2+\delta} \rceil$, $\chi(W_m^{\otimes J}) \ge m^{2 + \frac43\delta - o(1)}$.*
*(b) For every $n \ge 1$ and every integer $k$ with $4\log_2 n + 70 \le k \le n - (4\log_2 n + 70)$ (in particular $k = \lfloor n/2 \rfloor$):*
$$\chi(D^n_k) \ge n^{4/3}\,2^{-C_1\sqrt{\log_2(2n)}}.$$

*Proof.*
(a) Let $K = \chi(W_m^{\otimes J})$. If $K > (Jm)^{4/3}$ we are done; assume $K \le (Jm)^{4/3}$. Put $m_0 := \max(3, \lceil m/2 \rceil) \ge m/2$ and run the exact same multi-block R5 descent as in Theorem 1.8 (with $\Psi = 1$, no $R$ register), starting at $r = J$ blocks of size $m$ and stopping at $r = \lceil J/2 \rceil - 1$. Every active state before stopping has $r \ge \lceil J/2 \rceil \ge 35$ blocks $B_1, \dots, B_r$ of sizes $a_j \ge m_0$, and $K' = \chi(W_{a_1} \otimes \dots \otimes W_{a_r}) \le K \le (Jm)^{4/3}$.

By [[S35500]](a),(b) on $W_{a_1} \otimes \dots \otimes W_{a_r}$ (fixing $r - 1$ blocks to weight-one patterns leaves $W_{a_r}$ of rank $\lceil a_r/2 \rceil \ge m_0/2$):
$$m_0^{r-1} \cdot \frac{m_0}{2} \le \left(\prod_{j=1}^{r-1} a_j\right) \lceil a_r / 2 \rceil \le K' \left(\frac{d_{\max} + r - 1}{r - 1}\right)^{r-1} \le K \left(\frac{d_{\max} + r - 1}{r - 1}\right)^{r-1}.$$
We verify $\frac{2K}{m_0} \le (4/3)^{r-1}$: since $r - 1 \ge \frac{J}{2} - 1$ and $\log_2(4/3) > 0.415$, $(r - 1)\log_2(4/3) > 0.2075(J - 2)$. Meanwhile $\frac{2K}{m_0} \le \frac{4(Jm)^{4/3}}{m} = 4 J^{4/3} m^{1/3}$, so $\log_2(2K/m_0) \le 2 + \frac43\log_2 J + \frac13\log_2 m$. For all real $J \ge 1$, the function $\frac12 J - 7\log_2 J$ attains its minimum at $J_* = \frac{14}{\ln 2} \approx 20.2$ with value $> -21$, so $7\log_2 J \le \frac12 J + 21$. Since $J \ge 4\log_2 m + 70 > 4\log_2 m + 66$,
$$J = \frac12 J + \frac12 J \ge (33 + 2\log_2 m) + (7\log_2 J - 21) = 12 + 7\log_2 J + 2\log_2 m,$$
hence $0.2075(J - 2) > \frac15(J - 2) \ge 2 + \frac75\log_2 J + \frac25\log_2 m > 2 + \frac43\log_2 J + \frac13\log_2 m \ge \log_2(2K/m_0)$. Therefore $(m_0/(2K))^{\frac{1}{r-1}} \ge \frac34$, and
$$d_{\max} \ge (r - 1)\left(\frac34 m_0 - 1\right) \implies \Delta_r := d_{\max} - r \ge (r - 1)\left(\frac34 m_0 - 2\right) - 1.$$
Since $m_0 \ge 3$, $\frac34 m_0 - 2 \ge \frac{1}{12} m_0$. With $r \ge 35$, $(r - 1)\frac{m_0}{12} \ge \frac{34 \cdot 3}{12} = 8.5$, so subtracting $1$ leaves
$$\Delta_r \ge \frac{7.5}{8.5} \cdot \frac{(r - 1) m_0}{12} > \frac{1}{14} \cdot \frac{17}{35} J \cdot \frac{m}{2} > \frac{J m}{60}$$
and $\Delta_r \ge 7.5 \ge 1$ (so $d_{\max} \ge r + 1$). Applying Theorem 1.6(b) (or $Q \in \mathrm{Stab}(u)$ when $s = 0$) identically to Theorem 1.8 removes at least $s + 1 > \frac{\Delta_r}{D_{J, m}(K)} > \frac{J m}{60\,D_{J, m}(K)}$ terms per R5 move. Over the $t \ge (\lfloor J/2 \rfloor + 1)\mu(m) > \frac{Jm}{8}$ R5 moves before stopping:
$$K \ge t \cdot \frac{Jm}{60\,D_{J, m}(K)} > \frac{(Jm)^2}{480\,D_{J, m}(K)}.$$
With $T = \log_2(2Jm) \ge \log_2(420) > 8$ and $K \le (Jm)^{4/3}$, we have $D_{J, m}(K) \le 200 K^{1/2}\,2^{4\sqrt{T}}$ exactly as in Theorem 1.8(b), giving
$$K^{3/2} > \frac{(Jm)^2}{9.6 \times 10^4\,2^{4\sqrt{T}}} \implies K > (Jm)^{4/3}\,2^{-12 - \frac{8}{3}\sqrt{T}} \ge (Jm)^{4/3}\,2^{-15\sqrt{\log_2(2Jm)}}$$
(so $C_0 = 15$ suffices). For $m = 3$, small $J < 4\log_2 3 + 70 < 77$ are absorbed into $C'_0$ since $\chi(W_3^{\otimes J}) \ge 1$. For $J = \lceil m^{1/2+\delta} \rceil$, $J \ge 4\log_2 m + 70$ for all large $m$, giving $(Jm)^{4/3-o(1)} = m^{2+\frac43\delta-o(1)}$.

(b) Note that $4\log_2 n + 70 \le n/2$ requires $n \ge 202$ (at $n = 200$, $8\log_2(200) + 140 > 201$). By particle-hole symmetry $X^{\otimes n} D^n_k = D^n_{n-k}$ (Clifford, preserves $\chi$), assume without loss of generality $4\log_2 n + 70 \le k \le n/2$.
- *Case $4\log_2 n + 70 \le k \le n/3$:* Set $m = \lfloor n/k \rfloor \ge 3$ and $J = k$. Then $km \ge n - k \ge \frac23 n$ and $J = k \ge 4\log_2 n + 70 \ge 4\log_2 m + 70$. By [[S0314]] (restricting $n - km$ qubits to $|0\rangle$) and [[S3796]] ($\chi(D^{km}_k) \ge \chi(W_m^{\otimes k})$), part (a) yields
  $$\chi(D^n_k) \ge \chi(W_m^{\otimes k}) \ge \left(\frac23 n\right)^{4/3}\,2^{-C_0\sqrt{\log_2(2n)}}.$$
- *Case $n/3 < k \le n/2$:* If $202 \le n < 500$, then $\chi(D^n_k) \ge 1 \ge n^{4/3}\,2^{-12} \ge n^{4/3}\,2^{-5\sqrt{\log_2(2n)}}$ (since $500^{4/3} < 4000 < 2^{12}$ and $\sqrt{\log_2(404)} > 2.9$). If $n \ge 500$, set $k' := \lfloor n/4 \rfloor \le k$ and restrict $k - k'$ qubits to $|1\rangle$ ([[S0314]]), obtaining $\chi(D^n_k) \ge \chi(D^{n'}_{k'})$ with $n' = n - k + k' \ge \frac12 n + k' \ge 3k'$ and $n' \ge \frac34 n - 1 \ge \frac23 n$. Moreover $k' \ge 125 > 4\log_2(500) + 70$ and $k' - (4\log_2 n + 70)$ is increasing for $n \ge 500$, so $k' \ge 4\log_2 n' + 70$. Applying the first case to $D^{n'}_{k'}$ gives $\chi(D^n_k) \ge (\frac49 n)^{4/3}\,2^{-C_0\sqrt{\log_2(2n)}}$. Absorbing $(\frac49)^{4/3}$ into $C_1 := C_0 + 5$ yields (b) for all $n \ge 1$. $\square$

---

### 1.7 Cross-block R5 move on $W_a \otimes W_b$ (PROVED; card S40448)

**Lemma 1.10 (PROVED; card S40448).** *Let $a, b \ge 1$ and let $T$ be a finite set of stabilizer states on blocks $A, B$ ($|A| = a$, $|B| = b$) with $W_a \otimes W_b \in \operatorname{span} T$. Let $Q$ be a Hermitian Pauli operator with $X$-part $v = (v_A, v_B)$ and $\lambda \in \{\pm 1\}$. If $|v_A| = 1$ and $|v_B| = 1$, then $|T| \ge |T_{Q,\lambda}| + \gamma(a - 1, b - 1)$ (with $\gamma(0, \cdot) = \gamma(\cdot, 0) = 0$). Combined with [[S35821]], every Hermitian Pauli $Q$ with $|X(Q)| \ge 2$ satisfies*
$$|T| \ge |T_{Q,\lambda}| + \min\{\gamma(a-2, b),\ \gamma(a, b-2),\ \gamma(a-1, b-1)\}$$
*(taking $\gamma(x, y) = 0$ whenever $x \le 0$ or $y \le 0$).*

*Proof.* If $a = 1$ or $b = 1$, then $\gamma(a-1, b-1) = 0$ and the bound $|T| \ge |T_{Q,\lambda}|$ is trivial. Assume $a, b \ge 2$, and write $v_A = e_i$ ($i \in A$), $v_B = e_j$ ($j \in B$). Apply the operator
$$M := \frac{1}{2}(I - Z^{A \setminus \{i\}})\,\langle 0|_i \langle 0|_j\,\frac{1}{2}(I - \lambda Q)$$
to $W_a \otimes W_b$. Note $A \setminus \{i\}$ is nonempty. For every $x = (x_A, x_B)$ with $x_i = 0$, $x_j = 0$, and $|x_{A \setminus \{i\}}|$ odd, we have $|x_A| = |x_{A \setminus \{i\}}| \ge 1$, so $(x + v)_A = x_A + e_i$ has weight $|x_A| + 1 \ge 2$, hence $W_a((x + v)_A) = 0$. Therefore $M(Q(W_a \otimes W_b)) = 0$ identically. On the other hand, every weight-$1$ string on $A \setminus \{i\}$ has odd weight, so $M(W_a \otimes W_b) = \frac{1}{2} W_{a-1} \otimes W_{b-1}$. Meanwhile $\frac12(I - \lambda Q)$ kills every $t \in T_{Q,\lambda}$, and $M$ maps every remaining $t \in T \setminus T_{Q,\lambda}$ to a scalar multiple of a stabilizer state on $(A \setminus \{i\}) \sqcup (B \setminus \{j\})$ or to $0$. Hence $|T| - |T_{Q,\lambda}| \ge \chi(W_{a-1} \otimes W_{b-1}) = \gamma(a - 1, b - 1)$. The second clause combines this with [[S35821]] (cases $|v_A| \ge 2$ and $|v_B| \ge 2$). $\square$

---

### 1.8 Elementary RMS and $(k-1)$-moment slice multiplicity for $W_m^{\otimes k}$ (PROVED, non-NORM-BASED; card S40449)

**Proposition 1.11 (PROVED; card S40449).** *Let $k \ge 2$, $m \ge 1$, and $T$ be a finite set of stabilizer states on blocks $B_1, \dots, B_k$ of $m$ qubits each with $W_m^{\otimes k} \in \operatorname{span} T$ and $K = |T|$. For $t \in T$ and $j \in [k]$ let $J_t^{(j)} = \{i \in B_j : \langle e_i|_{B_j} t \ne 0\}$.*
*(a) For every $j^* \in [k]$,*
$$m^{k-1}\lceil m/2 \rceil \le \sum_{t \in T} \prod_{j \ne j^*} |J_t^{(j)}| \le \prod_{j \ne j^*} \left(\sum_{t \in T} |J_t^{(j)}|^{k-1}\right)^{\frac{1}{k-1}}.$$
*Consequently, in at least two blocks $j \in [k]$,*
$$\left(\frac{1}{K}\sum_{t \in T} |J_t^{(j)}|^{k-1}\right)^{\frac{1}{k-1}} \ge \left(\frac{m^{k-1}\lceil m/2 \rceil}{K}\right)^{\frac{1}{k-1}}.$$
*(b) At $k = 3$: if $\chi(W_m^{\otimes 3}) \le m^{2+\epsilon}$, then every optimal decomposition of $W_m^{\otimes 3}$ has root-mean-square slice multiplicity $\big(\frac{1}{K}\sum_{t \in T} |J_t^{(j)}|^2\big)^{1/2} \ge \frac{1}{\sqrt{2}}\,m^{\frac{1-\epsilon}{2}}$ in at least two of the three blocks (non-NORM-BASED). Conversely, if some decomposition $T$ of $W_m^{\otimes 3}$ satisfies $\frac{1}{|T|}\sum_{t \in T} |J_t^{(j)}|^2 \le m^{1-\eta}$ in at least two blocks, then $|T| \ge \frac{1}{2}\,m^{2+\eta}$.*

*Proof.*
(a) Fix $j^* \in [k]$. For each tuple $(i_j)_{j \ne j^*} \in \prod_{j \ne j^*} B_j$, contracting $\bigotimes_{j \ne j^*} \langle e_{i_j}|_{B_j}$ maps $W_m^{\otimes k}$ to $W_m$ on $B_{j^*}$, which has stabilizer rank $\lceil m/2 \rceil$ ([[S0030]]). A term $t \in T$ survives this contraction only if $i_j \in J_t^{(j)}$ for every $j \ne j^*$ (since $\langle e_{i_j}|_{B_j} t = 0$ implies $\bigotimes_{j \ne j^*} \langle e_{i_j}|_{B_j} t = 0$). Summing over all $m^{k-1}$ tuples gives the first inequality, and generalized Hölder's inequality with $k - 1$ equal exponents $k - 1$ gives the second. Put $M_j := (\frac{1}{K}\sum_{t \in T} |J_t^{(j)}|^{k-1})^{\frac{1}{k-1}}$ and $R := \frac{m^{k-1}\lceil m/2\rceil}{K}$; the inequality reads $\prod_{j \ne j^*} M_j \ge R$ for every $j^* \in [k]$. If at most one index $j$ satisfied $M_j \ge R^{\frac{1}{k-1}}$, taking $j^*$ to be that index (or arbitrary if none) would yield $\prod_{j \ne j^*} M_j < R$, contradiction. Thus at least two blocks satisfy $M_j \ge R^{\frac{1}{k-1}}$.

(b) Specialize (a) to $k = 3$ using $\lceil m/2 \rceil \ge m/2$. For the converse, if two blocks $j_1 \ne j_2$ have $M_{j_1}^2 \le m^{1-\eta}$ and $M_{j_2}^2 \le m^{1-\eta}$, taking $j^*$ to be the third block gives $m^{1-\eta} \ge M_{j_1} M_{j_2} \ge \frac{m^3}{2K}$, i.e. $K \ge \frac12 m^{2+\eta}$. $\square$

*Comparison with [[S37973]]/[[S37976]].* [[S37973]](d) (NORM-BASED via [[S37385]]) forces mean $|J_t^{(j)}| \ge m^{1/5-\epsilon-o(1)}$ when $K \le m^{2+\epsilon}$; Proposition 1.11(b) is completely elementary and non-NORM-BASED and forces RMS $|J_t^{(j)}| \ge \frac{1}{\sqrt{2}} m^{(1-\epsilon)/2}$ (exponent $\frac12$ instead of $\frac15$). It does not settle [[S37976]] (NS($\eta$)), because a minority of $m^{1+\alpha}$ terms with $|J_t| = m$ can supply $\sum |J_t|^2 = m^{3+\alpha}$ while keeping $\frac{1}{K}\sum |J_t| = O(m^\alpha) \ll m^{1/5}$ when $K = m^2$ and $\alpha < \frac15$.

---

### 1.9 Total-qubit certificate ceiling for multi-block & direct-$D^n_k$ R5 descents (PROVED; card S40450)

**Proposition 1.12 (Total-qubit certificate ceiling; PROVED; card S40450).**
*(a) Let $\phi_0, \phi_1, \dots, \phi_s$ be vectors on $n_0 > n_1 > \dots > n_s \ge 0$ qubits with $n_{i+1} \le n_i - 2$, $K_i = \chi(\phi_i)$, and $K_i \ge G_i + K_{i+1}$ for integers $G_i \ge 0$ ($0 \le i < s$). Suppose $G_i < \frac{n_i}{4 F(K_i)} + 1$ for every $i$ with $G_i \ge 1$, where $F(N) \ge a N^\lambda$ for all $N \ge 1$ ($a > 0$, $0 \le \lambda \le 1$). Then*
$$\sum_{i=0}^{s-1} G_i \le \max\!\left((1 + \lambda) n_0,\ \left(\frac{(1 + \lambda) n_0^2}{4a}\right)^{\frac{1}{1+\lambda}}\right).$$
*In particular, if each $G_i = |S_{k_i}|$ is certified by Theorem CC ([[S37384]], Theorem 1.5(c), or Theorem 1.6(b)) with threshold $\Lambda$ of [[S36820]] ($a = 24$, $\lambda = \frac12$), then $\sum_i G_i \le \max(\frac32 n_0, \frac{1}{16} n_0^{4/3})$.*
*(b) If Lemma Q held with threshold $F(N) = N^{\lambda+o(1)}$ ($0 \le \lambda \le \frac12$), the $k$-partite support-rank induction of Theorem 1.4 would yield $S_k(K) \le K^{k/e_k(\lambda) + o(1)}$ with $e_1(\lambda) = 1$, $e_k(\lambda) = \frac{2 + e_{k-1}(\lambda)}{2 + \lambda} \uparrow \frac{2}{1+\lambda}$; even at $\lambda = 0$ this gives $\beta_k = \frac{k}{2 - 2^{1-k}} > \frac{k}{2}$ for every $k \ge 2$ (e.g. $\beta_2 = \frac43$, $\beta_3 = \frac{12}{7} > \frac32$), never crossing [[S35211]] or [[S35352]].*

*Proof.*
(a) Drop any index $i$ with $G_i = 0$ (re-indexing the remaining stages still satisfies $n_{i+1} \le n_i - 2$, $K_i \ge G_i + K_{i+1}$, and the number of remaining stages is $s' \le n_0/2$). Set $S_i = \sum_{j=i}^{s'-1} G_j$ ($S_{s'} = 0$); since $K_{s'} \ge 0$, induction gives $K_i \ge S_i \ge 1$, so $F(K_i) \ge a S_i^\lambda$. By convexity of $x \mapsto x^{1+\lambda}$:
$$S_i^{1+\lambda} - S_{i+1}^{1+\lambda} \le (1 + \lambda) S_i^\lambda G_i < (1 + \lambda) S_i^\lambda \left(\frac{n_0}{4 a S_i^\lambda} + 1\right) \le \frac{(1 + \lambda) n_0}{4a} + (1 + \lambda) S_0^\lambda.$$
Summing over $s' \le n_0/2$ stages gives $S_0^{1+\lambda} < \frac{(1+\lambda) n_0^2}{8a} + \frac{(1+\lambda) n_0}{2} S_0^\lambda$. If $S_0 \ge (1+\lambda) n_0$, the second term is $\le \frac12 S_0^{1+\lambda}$, leaving $S_0^{1+\lambda} < \frac{(1+\lambda) n_0^2}{4a}$. For Theorem CC ([[S37384]], [[S40444]], or [[S40445]]) at $k' = G_i - 1 \ge 1$, the hypothesis requires $n_i \ge \pi_i \ge k' H_{k'}(2 + 2h_{k'}) + k' + 1 > 4 k' \Lambda(K_i)$ (since $h_{k'} \ge 1$ and $H_{k'} > \Lambda(K_i)$), so $G_i < \frac{n_i}{4\Lambda(K_i)} + 1$; plugging in $a = 24, \lambda = \frac12$ gives $(\frac{3/2}{96})^{2/3} = \frac{1}{16}$.

(b) Replacing $D_0(K) = K^{1/2+o(1)}$ by $K^{\lambda+o(1)}$ in Case 2 of Theorem 1.4 gives $K^{2+\lambda+o(1)} \ge M^{(2 + e_{k-1}(\lambda))/k}$, i.e. $e_k(\lambda) = \frac{2 + e_{k-1}(\lambda)}{2+\lambda}$ (and Case 1 gives $\frac{1 + e_{k-1}(\lambda)}{1+\lambda} > e_k(\lambda)$ since $e_{k-1}(\lambda) \ge 1$). Solving at $\lambda = 0$ gives $e_k(0) = 2 - 2^{1-k} < 2$, so $\frac{k}{e_k(0)} = \frac{k}{2 - 2^{1-k}} > \frac{k}{2}$. $\square$

*Reading.* Theorem 1.9 ([[S40447]]) achieves $\chi(W_m^{\otimes J}) \ge (Jm)^{4/3 - o(1)}$ and $\chi(D^n_k) \ge n^{4/3 - o(1)}$, **saturating** the global $n_0^{4/3}$ certificate ceiling of all Round-56 single-Pauli R5 descents.

---

### 1.10 Minimal zero-sum connectivity and dimension stability (PROVED, NORM-BASED; card S40451)

In attacking [[S33375]] (product decompositions of $W_m \otimes W_m$ via weight-1 slice contractions $\langle e_j|_B$), we encountered minimal zero-sums on individual slices. The following theorem characterizes their $\delta$-geometry completely.

**Proposition 1.13 (PROVED, NORM-BASED; card S40451).** *Let $(Z, c)$ be a minimal zero-sum of $L = |Z| \ge 2$ stabilizer states on $N_q$ qubits (i.e. $\sum_{w \in Z} c_w w = 0$, all $c_w \ne 0$, and no proper nonempty subset of $Z$ sums to $0$). Put $H^{(0)}_L := \lfloor \Lambda(L) + \log_2 L \rfloor - 3$ ($\Lambda$ of [[S36660]]).*
*(a) For every $u \in Z$ and every integer $\rho \ge 0$ with $N = B(u, \rho) \subsetneq Z$, some $v \in Z$ satisfies $\rho < \delta(u, v) \le \rho + H^{(0)}_L$.*
*(b) Every connected component $C$ of the graph $\mathcal G_t$ ($\delta \le t$) on $Z$ with $C \subsetneq Z$ satisfies $|C| \ge \lfloor t / H^{(0)}_L \rfloor + 1$; hence $\mathcal G_{(L-1)H^{(0)}_L}$ is connected on $Z$, and $\mathrm{MST}_\delta(Z) \le L\,H^{(0)}_L\,h(L - 1)$.*
*(c) Consequently, for all $u, w \in Z$, $|d_u - d_w| \le \delta(u, w) \le L\,H^{(0)}_L\,h(L - 1)$.*

*Proof.*
(a) Apply a Clifford unitary sending $u$ to a full-support state ($A_u = \mathbb F_2^{N_q}$; [[S37300]](a) with $B' = \emptyset$); this preserves $\delta$ and minimal zero-sums. Suppose $N = B(u, \rho) \subsetneq Z$ ($1 \le n = |N| \le L - 1$) and no $v \in Z$ has $\rho < \delta(u, v) \le \rho + H^{(0)}_L$. Set $F = Z \setminus N$ ($1 \le |F| \le L - 1$). Dividing $\sum_{w \in Z} c_w w = 0$ by $u$ gives $f + \sum_{w \in F} c_w g_w = 0$ on **all** of $W = \mathbb F_2^{N_q}$ ($D = N_q$). Each of the $n$ near summands is invariant under $I_w(u)$ of codimension $\sigma_w(u) \le \delta(u, w) + 1 \le \rho + 1 =: \tau$, and each far piece has invariance dimension $\iota_w(u) = N_q - \sigma_w(u) \le N_q - (\rho + H^{(0)}_L + 1) = D - \tau - H^{(0)}_L$. Since $H^{(0)}_L \ge 5 \ge 1$ and $H^{(0)}_L > \Lambda(L) + \log_2 L - 4 > \Lambda(|F|) - 4 + \log_2 n$, Lemma Q ([[S36820]]) on $W = \mathbb F_2^{N_q}$ gives $f \equiv 0$, so $\sum_{w \in N} c_w w = uf = 0$, contradicting minimality of $Z$ (as $\emptyset \ne N \subsetneq Z$).

(b) Put $H = H^{(0)}_L$, let $C \subsetneq Z$ be a component of $\mathcal G_t$, pick $x \in C$, and set $J_0 = \lfloor t / H \rfloor$. For each $j = 0, \dots, J_0 - 1$, $B(x, jH) \subseteq C \subsetneq Z$, so (a) gives $v_j \in Z$ with $jH < \delta(x, v_j) \le (j + 1)H \le t$, hence $v_j \in C$. Thus $|C| \ge J_0 + 1$. For $t = (L - 1)H$, any proper component would have size $\ge L = |Z|$, impossible, so $\mathcal G_{(L-1)H}$ is connected on $Z$. By Kruskal's identity, $\mathrm{MST}_\delta(Z) = \sum_{s=0}^{(L-1)H - 1} (\kappa_s - 1)$ where $\kappa_s$ is the number of $\mathcal G_s$-components of $Z$. Whenever $\kappa_s \ge 2$, every component is proper and has size $\ge \lfloor s / H \rfloor + 1$, so $\kappa_s \le L / (\lfloor s/H \rfloor + 1)$. Hence
$$\mathrm{MST}_\delta(Z) \le \sum_{j=0}^{L-2} H \frac{L}{j+1} = L H h(L - 1).$$

(c) For all $u, w \in Z$, the path in a minimum spanning tree of $Z$ and [[S36780]](a),(b) give $|d_u - d_w| \le \delta(u, w) \le \mathrm{MST}_\delta(Z) \le L H^{(0)}_L h(L - 1)$. $\square$

---

## 2 Obstruction

Our results cleanly separate what the Round-56 frame-change + additive-closure + Prim toolkit **does** prove from where it **provably hits concrete barriers**:

1. **Why fixed layers $k = 2, 3$ stall at $6/5$ and $32/25$ (and $S_2, S_3$ at $5/3$ and $75/32$):**
   In the tight regime $K = \gamma(m, m) = m^{6/5}$ (or $\chi(D^n_2) = n^{6/5}$), block reach [[S35500]] only forces average $\pi_u^A \approx m^{4/5}$ (and $\pi_u^B \approx m^{4/5}$). Every known single-stage constraint (block reach, junk budget [[S35502]], Schmidt-rank Kraft gaps [[S35902]], two-block closure on $Y_A \cup Y_B$ + cross-block R5 [[S40448]]) is consistent with all $K = m^{6/5}$ terms having $\pi_u^A, \pi_u^B, d_u = \Theta(m^{4/5})$, arranged in $m$ clusters of size $m^{1/5}$ separated by $\delta = \Theta(m^{4/5})$ with intra-cluster step lengths $\delta = \Theta(\Lambda(K)) = \Theta(m^{3/5})$. Raising $\chi(D^n_2)$ above $n^{6/5}$ (which would immediately lift $\chi(D^n_3)$ above $n^{32/25}$ via [[S37700]]) requires EITHER:
   - **(Route A: Lowering $\Lambda$)** improving the Lemma Q / Sinha–Lovitz threshold $\Lambda(K) = K^{1/2+o(1)}$ to $K^{\lambda+o(1)}$ with $\lambda < \frac12$ (giving $D^n_2 \ge n^{3/(2+\lambda)-o(1)}$ and $S_2(K) \le K^{(4+2\lambda)/3+o(1)}$, up to $n^{3/2}$ and $K^{4/3}$ at $\lambda = 0$; this is Line 03's target via [[S39404]] / [[S39565]]); OR
   - **(Route B: Beating single-cluster R5 at layer 2)** forcing either $\max_u d_u \gg m^2/K$ or moves killing $\gg d_u / \Lambda(K)$ terms per 2 coordinates. Even for **product decompositions** $W_m \otimes W_m = \sum c_u \alpha_u \otimes \beta_u$ ([[S33375]] at $j = 0$), our attempt to pass to a light slice $\langle e_j|_B$ (of size $|T_j| = O(m)$ and threshold $\Lambda(m) = m^{1/2} \ll m^{3/5}$) broke cleanly on an explicit obstruction: (i) terms of $d(\alpha_u) = m^{4/5}$ can cancel in 3-term minimal zero-sums $\alpha_u - \alpha_{v_1} - \alpha_{v_2} = 0$ on every weight-1 slice $\langle e_j|_B$ while differing on $Y_B$ by a high-rank $CZ$-twist on $B$ (since every $CZ$ gate fixes all weight-1 basis vectors $e_j$), and (ii) a low-$d(\alpha)$ sum of $m$ terms ($\sum_{i=1}^m |e_i\rangle \otimes \mathbf 1_{\mathbb F_2^m}$) already agrees with $W_m \otimes W_m$ on all of $\Lambda_1^A \times \Lambda_1^B$.

2. **Why $n^{4/3}$ is a hard ceiling for all certified R5 descents, and why [[S35211]] / [[S35352]] / [[S0622]] / [[S0023]] remain beyond this engine:**
   Proposition 1.12 ([[S40450]]) proves that **every** certified multi-block or direct-$D^n_k$ R5 descent using Theorem CC on $n_0$ qubits is capped at $O(n_0^{4/3})$ under $\Lambda(K) = K^{1/2+o(1)}$, and Theorem 1.9 ([[S40447]]) already saturates that ceiling ($n_0^{4/3-o(1)}$). Even with a hypothetical polylogarithmic Lemma Q ($\lambda = 0$), the total-qubit ceiling is $O(n_0^2)$, the support-rank induction gives $\beta_k = \frac{k}{2 - 2^{1-k}} > \frac{k}{2}$ (never crossing [[S35211]]'s $\beta_3 < \frac32$ or [[S35352]]'s $\beta_k < \frac k2$), and the $W$-tower bound reaches $(Jm)^2 = m^{2+2\theta}$, which at $\theta < \frac\epsilon 2$ gives $m^{2+\epsilon}$ only at the razor's edge $\lambda = 0$.

3. **Smallest open statements (restatement-checked against existing frontier):**
   Rather than duplicating existing open cards, our obstructions point cleanly to four already-carded, non-vacuous, barrier-checked frontier targets:
   - **[[S33375]] at $j = 0$ (or super-$6/5$ for product decompositions):** Even beating $m^{6/5}$ for $W_m \otimes W_m = \sum_{u=1}^K c_u \alpha_u \otimes \beta_u$ tests whether two-sided cancellation on $Y_A$ and $Y_B$ can defeat slice-level $CZ$-twisted zero-sums without lowering $\Lambda$. (Consistent with all barriers; defeated by no spread construction since spread products [[S37940]] have size $m^2/4$.)
   - **[[S35211]] (PG below $3/2$) and [[S35352]] (PG$_k$ below $k/2$):** Now reduced to closing the gap from $\beta_3 \le \frac{75}{32} = 2.34375$ to $\beta_3 < \frac32$ (or $\beta_k \le \frac{k}{e_k} \approx \frac34 k$ to $\beta_k < \frac k2$). By [[S40450]](b), this provably requires a mechanism outside single-Pauli Theorem CC R5 descents.
   - **[[S38297]] (TG$''$):** Open window now halved in exponent-gap to $[m^{4/3+4\theta/3-o(1)}, m^{2+\epsilon})$ ($\theta < \epsilon/2$); crossing $m^2$ at $\theta < \frac12$ requires breaking the $n_0^{4/3}$ total-qubit ceiling [[S40450]].
   - **[[S37976]] (NS($\eta$)):** Even with our elementary RMS bound $\ge m^{(1-\epsilon)/2}$ ([[S40449]]), ruling out wide terms at $K \le m^2$ remains open because $\Lambda(m^2) > m$ silences closure.

---

## 3 Attempts

Exact `## Attempts` lines (per `ledger/README.md`) for existing open cards attacked without settling (note: **[[S35347]]**, **[[S35268]]**, **[[S35227]]**, and **[[S34739]]** are **SETTLED / PROVED** by [[S40442]] and [[S40443]]):

- **[[S35211]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: k-partite degree bucketing plus Theorem CC (S37384) proves N(K) <= K^(75/32 + o(1)) ([[S40443]], settling [[S34739]]), while [[S40450]] shows single-Pauli R5 support-rank induction stays at beta_3 >= 12/7 > 3/2 even with a polylogarithmic Lemma Q threshold.`
- **[[S35352]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: k-partite degree bucketing plus Theorem CC proves S_k(K) <= K^(k/e_k + o(1)) with k/e_k -> (3/4)k ([[S40443]]), while [[S40450]] caps the induction at k/(2 - 2^(1-k)) > k/2 even at lambda = 0.`
- **[[S0338]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: proves the full weight-2 support law S_2(K) <= K^(5/3+o(1)) ([[S40442]]) and cross-block R5 move ([[S40448]]), but direct D^n_2 / two-block W_m x W_m closure remains stalled at n^(6/5) (d_u = Theta(n^(4/5))) and globally capped at n^(4/3) by [[S40450]].`
- **[[S33375]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **stalled**: slice-level Theorem CC on light slices <e_j|_B of product decompositions of W_m x W_m (trying to lower Lambda(K) to Lambda(m)) breaks because CZ-twisted terms on Y_B can cancel in small minimal zero-sums on every weight-1 slice (constrained in dimension by [[S40451]]), while a low-d(alpha) sub-sum already agrees with W_m x W_m on Lambda_1^A x Lambda_1^B.`
- **[[S37976]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: pair-slice Cauchy-Schwarz ([[S40449]]) proves non-NORM-BASED RMS slice multiplicity >= m^((1-eps)/2)/sqrt(2) in at least two blocks when chi(W_m^(x3)) <= m^(2+eps), but does not prevent a sparse set of wide terms carrying the second moment while keeping mean multiplicity <= m^(1/5 - eta).`
- **[[S38297]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: multi-block closure on union_j Y_(B_j) ([[S40445]], [[S40446]]) proves doubling up to (ell m)^(4/3 - o(1)), shrinking the open window from [m^(4/3+2theta/3-o(1)), m^(2+eps)) to [m^(4/3+4theta/3-o(1)), m^(2+eps)) and refuting [[S38471]], but hits the total-qubit ceiling [[S40450]] before closing theta < eps/2.`
- **[[S38299]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **partial**: multi-block summed descent ([[S40446]]) raises the multi-step growth threshold over ell = ceil(m^theta) blocks to m^(4/3 + 4theta/3 - o(1)), while single-step gains remain capped by [[S37853]] and total-qubit descents by [[S40450]].`
- **[[S35354]]:**
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md **stalled**: although its target PG_2 ([[S35347]]) is now proved directly via [[S40442]], the proof does not yield low-activity normal forms for general weight-2 vectors of large vertex cover, where heavy junk points can make low-dimension terms active on Omega(K) cover vertices.`

---

## 4 Hand-back

Proposed cards written to `attacks/round62-dicke-beyond-32-25/cards-02/` (all `status: proved`, IDs S40440–S40451):

1. `cards-02/S40440-top-layer-equivalence-Tk-le-kk-over-kfact-Sk.md` — $S_k(K) \le T_k(K) \le \frac{k^k}{k!} S_k(K)$ for all $k \ge 1$ (non-NORM-BASED; resolves $k \ge 4$ gap of [[S35341]]).
2. `cards-02/S40441-k-partite-degree-bucketing-of-weight-k-vectors.md` — $k$-partite dyadic degree bucketing with $\Delta_{B_1} \le (2k)^{(k-1)/k} M^{(k-1)/k}$ (non-NORM-BASED).
3. `cards-02/S40442-support-rank-layer-two-five-thirds-settles-PG2-DL2.md` — $\chi(g) \ge M^{3/5-o(1)}$ on $\Lambda_2$, $S_2(K), T_2(K), N_2(K), N_2^+(K) \le K^{5/3+o(1)}$ (**NORM-BASED**; **settles [[S35347]], [[S35268]], [[S35227]]**).
4. `cards-02/S40443-support-rank-every-layer-k-over-ek-settles-PG-below-3.md` — $\chi(g) \ge M^{e_k/k - o(1)}$ on $\Lambda_k$, $S_k, T_k, N_k, N_k^+ \le K^{k/e_k+o(1)}$, $N(K) \le K^{75/32+o(1)}$ (**NORM-BASED**; **settles [[S34739]]**).
5. `cards-02/S40444-higher-weight-closure-and-low-degree-R5-on-Y-r.md` — Frame change, Theorem AC, Prim clusters on $Y_B^{(r)}$ ($r \ge 2$), and low-degree information-set R5 move (**NORM-BASED**).
6. `cards-02/S40445-multi-block-additive-closure-and-Prim-clusters.md` — Multi-block Theorem AC & Theorem CC on $\bigcup_{j=1}^r Y_{B_j}$ with budget $\pi_u^B - (r+1)$ and $r$-independent annulus width $H_n$ (**NORM-BASED**).
7. `cards-02/S40446-multi-block-summed-descent-ell-m-to-four-thirds.md` — $\chi(\Psi \otimes W_m^{\otimes \ell}) \ge g + \frac{\ell^2 m^2}{800 D_{\ell,m}(K)}$ when $K < 2g$, doubling threshold $(\ell m)^{4/3-o(1)}$ (**NORM-BASED**; improves [[S38296]] by $\ell^{2/3}$, refutes [[S38471]]).
8. `cards-02/S40447-multi-block-W-tower-Jm-to-four-thirds-and-growing-Dicke.md` — $\chi(W_m^{\otimes J}) \ge (Jm)^{4/3-o(1)}$ ($m \ge 3$, $J \ge 4\log_2 m + 70$), $\chi(W_3^{\otimes J}) \ge J^{4/3-o(1)}$, and $\chi(D^n_k) \ge n^{4/3-o(1)}$ for $4\log_2 n + 70 \le k \le n - 4\log_2 n - 70$ (**NORM-BASED**).
9. `cards-02/S40448-cross-block-R5-move-on-W-products.md` — Cross-block R5 move $|T| \ge |T_{Q,\lambda}| + \gamma(a-1, b-1)$ when $|v_A| = |v_B| = 1$ (non-NORM-BASED).
10. `cards-02/S40449-elementary-RMS-slice-multiplicity-and-higher-moments-W-powers.md` — Non-NORM-BASED $(k-1)$-moment and RMS slice multiplicity $\ge m^{(1-\epsilon)/2}/\sqrt{2}$ for $W_m^{\otimes k}$ (non-NORM-BASED).
11. `cards-02/S40450-total-qubit-certificate-ceiling-for-R5-descents.md` — Total-qubit certificate ceiling $O(n_0^{4/3})$ for multi-block / direct-$D^n_k$ R5 descents and $k$-partite support-rank ceiling $\beta_k > k/2$ even at $\lambda = 0$ (non-NORM-BASED).
12. `cards-02/S40451-minimal-zero-sum-connectivity-and-dimension-stability.md` — Minimal zero-sums are $\delta$-connected with $\mathrm{MST}_\delta(Z) \le L H^{(0)}_L h(L-1)$ and $|d_u - d_w| \le L H^{(0)}_L h(L-1)$ (**NORM-BASED**).

**Coordinator actions on adoption:** update `status: proved`, `proofs`, `Evidence`, and `History` on settled cards **[[S35347]]**, **[[S35268]]**, **[[S35227]]**, and **[[S34739]]** (all pointing to `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` via [[S40442]]/[[S40443]]), and append the `## Attempts` lines from Section 3 to [[S35211]], [[S35352]], [[S0338]], [[S33375]], [[S37976]], [[S38297]], [[S38299]], [[S35354]].
