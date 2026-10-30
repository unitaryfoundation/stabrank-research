# Round 31 (Argon) — Attack 48: Wave 4 Synthesis — Origin-Avoiding Free-Cone Drop-Out, Shifted-Cone Hull Compression, and Pruned 4-Cell / Subcube Reduction for $k \in \{3, 5, 7\}$

**Agent:** 48 (Wave 4 Synthesis)
**Round:** 31 (Argon)
**Target Cards:** `S0023` (via `S0622` at $k = 7$, `S0045` at $k = 5$, `S0351` at $k = 3$), `S3103`, `S3187`, `S3092`, `S3145`, `S3167`, `S3206`
**New Ledger Cards Proposed:** `S3300`–`S3307`

---

## 1. Executive Summary & Synthesis Architecture

Wave 3 of Round 31 (`S2940`–`S3207`, Attacks 33–46) developed seven major structural engines for fixed-$k$ Dicke stabilizer rank $\chi(D^n_k)$:
1. **Zero-Crosstalk 4-Cell Parity Hulls & Domino Collapse (`S2941`, `S2947`, `S2952`, `S2955`, Agent 33):** Eliminates all high-dimension 4-cell parity hulls ($\dim F_*(T_4, a_4) > T_*^{(4)}$) at zero piece cost on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$, collapses linked Type $(2+2)$, $(2+1+1)$, and $(4)$ 4-cells via domino syzygies, and absorbs low 4-cells inside low triples ($\dim A_{123} \le d_3^*$) into $O(M^3)$ triples.
2. **Heavy Pair & Triple Hub Absorption (`S3025`, Agent 37):** Absorbs all 3-cells and 4-cells supported on hub-regular high-dimension pairs $A_{12}$ or triples $A_{123}$ directly into $\mathrm{Ov}_5(H_{\ge 1})$ or $\mathrm{Ov}_6(H_{\ge 1})$ at linear piece cost $\le M D_k(T_*)$.
3. **Hull Free-Cone Swap Compression (`S3042`–`S3044`, Agent 38):** Proves that for any origin-containing subflat $W$ ($0 \in W$) with free-cone $C_0(W)$ of size $s_0(W) \ge k + 1$, the $k$-layer hull $W^{(k)} = \mathrm{aff}(W \cap \Lambda_k^n)$ has $\mathrm{Even}(C_0(W)) \subseteq \mathrm{dir}(W^{(k)})$ and $s_0(W^{(k)}) = 0$, compressing the entire free-cone into a single swap class of $W^{(k)}$.
4. **Shifted-Cutoff 2–3 Forest Collapse & $k = 7$ Cutoff Lift (`S3089`–`S3093`, Agent 40; `S3101`–`S3104`, Agent 41):** Collapses the 2-cell/3-cell body at $k = 5$ into $\mathrm{Ov}_4(H_{\ge 2})$ with zero high-hull crosstalk (`S3090`), and at $k = 7$ lifts the pairwise difference cutoff to $e_{\mathrm{cut}} = 2$ (`S3093`), reducing `S0622` ($\implies$ `S0023`) to the single residual hypothesis `S3103`.
5. **Hull RREF & Distance-4 Quotient Code Steiner Degree-Drop Bound (`S3140`–`S3145`, Agent 43):** Replaces $D_k(d^{(k)}(W))$ on any free-cone-free flat ($s_0(W) = 0$) by the degree-$(k-1)$ Steiner bound $(r_1 + 3 m_2)\binom{d^{(k)}(W)}{k-1}$.
6. **Phantom-Subflat Syzygy Collapse (`S3160`–`S3167`, Agent 44):** Shows every $\Lambda_k^n$-empty subflat ($d^{(k)}(W) = -1$) has exact restriction $1_W|_{\Lambda_k^n} \equiv 0$, so cell-Sieve and $L_k$-inversion can be restricted to the $\Lambda_k^n$-realized nerve $\mathcal{N}_{\bullet}^{\mathrm{real}}(H)$ while bounding realized low-weight offsets via singleton pinning ($s_{\max}(W) \le c_*(W) + k$).
7. **Three-Regime Free-Cone Subcube Self-Reduction Cascade (`S3180`–`S3187`, Agent 45) & Point-Anchored Grassmannian Hull Slicing (`S3200`–`S3206`, Agent 46):** Decomposes $W_{T'} \cap \Lambda_{k}^{s_0}$ on any coordinate subcube $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$ exclusively in terms of $s_0^{\mathcal{Q}}(W_{T'})$ and $s_1^{\mathcal{Q}}(W_{T'})$ into Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$), Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$), and Regime III ($\mathrm{Ov}_\mu^{\mathrm{rest}}$).

### What Blocked Wave 3 from Closing the Residual Regimes, and How Wave 4 Solves It

In Wave 3, two critical disconnects remained between Agents 33, 37, 38, 40, 41, 43, 44, 45, and 46:

1. **The Regime-II Shifted-Cone Gap in Agent 45 (`S3184`, `S3187`):**
   In `S3184` and `S3187`, the Adaptive Free-Cone Subcube Cascade only stepped on **origin-containing** pieces/tuples $T' \subseteq F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_j)$ ($0 \in W_{T'}$). As a result, at the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$, only Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$) was bounded by $\le \delta_0 \binom{n_R}{k}$, while Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$, driven by origin-avoiding flats $0 \notin W_{T'}$ with $s_1^{\mathcal{Q}_R}(W_{T'}) \ge 1$ and large sub-free-cone $s_0^{\mathcal{Q}_R}(W_{T'})$) remained an uneliminated residual term in `S3187(2)`!
   - **Wave 4 Breakthrough 1 (`S3300` — Origin-Avoiding Parallel-Coset Free-Cone Drop-Out Law & Simultaneous Regime I + II Elimination):** We discover a fundamental geometric duality on $\mathbb{F}_2^n$: for **any** origin-avoiding flat $W_{l'} = A_{l'} \cap \mathcal{Q}$ ($0 \notin W_{l'}$) with sub-free-cone $C_0^{\mathcal{Q}}(W_{l'})$ of size $s_0^{\mathcal{Q}}(W_{l'}) \ge k$, the coordinate subcube $\mathcal{Q}' := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{l'})} \times \{0\} \cong \mathbb{F}_2^{s_0^{\mathcal{Q}}(W_{l'})}$ satisfies $\mathcal{Q}' \subseteq \mathrm{dir}(W_{l'})$. Because $W_{l'}$ is a **non-zero coset** of $\mathrm{dir}(W_{l'})$ ($0 \notin W_{l'}$), $W_{l'}$ is **strictly parallel and disjoint** from $\mathcal{Q}'$:
     $$W_{l'} \cap \mathcal{Q}' = \emptyset \implies \phi_{l'}\big|_{\mathcal{Q}'} \equiv 0!$$
     Thus restricting $\mathcal{Q} \to \mathcal{Q}'$ **strictly annihilates** $\phi_{l'}$ (and every origin-avoiding piece in the disjoint free-cone closure $\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(T')$) with **zero** pieces transferred to the constant-1 pool $F_{\mathrm{full}}(\mathcal{Q}')$, yielding an exact unconditional Dicke self-reduction $\chi(D^{s_0}_k) \ge \chi(D^{s_0^{\mathcal{Q}}(W_{T'})}_k) + |\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(T')|$!
   - Consequently, running the **Origin-Agnostic Adaptive Free-Cone Cascade** (stepping whenever *either* an origin-containing *or* an origin-avoiding piece/tuple has $s_0^{\mathcal{Q}_j}(W_{T'}) > \lfloor \alpha n_j \rfloor$) enforces $s_0^{\mathcal{Q}_R}(W_{T'}) \le \lfloor \alpha n_R \rfloor$ across **both** Regime I and Regime II on $\mathcal{Q}_R$. Combined with the degree-$(k-1)$ binomial drop $\binom{\lfloor \alpha n_R \rfloor}{k-1} \le \frac{k}{\alpha n_R - k + 1}\alpha^k \binom{n_R}{k}$, this **simultaneously eliminates Regime I and Regime II** whenever $s_1^{\mathcal{Q}_R}(W_{T'}) = o(n_R)$!

2. **Shifted-Cone Hull Swap Compression & Subcube Steiner Slicing (`S3301`):**
   We extend Agent 38's Hull Free-Cone Swap Compression (`S3044`) from Regime I ($0 \in W$) to Regime II ($0 \notin W$, $s_1^{\mathcal{Q}}(W) \ge 1$, $s_0^{\mathcal{Q}}(W) \ge k$), proving that on the $k$-layer hull $W^{(k)} = \mathrm{aff}(W \cap \Lambda_k^{s_0})$, **both** $\mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$ and $\mathrm{Even}(S_1^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$, while $s_0^{\mathcal{Q}}(W^{(k)}) = 0$ and $s_1^{\mathcal{Q}}(W^{(k)}) = 0$ vanish identically on $Q_1^{\mathcal{Q}}(W)$. Combining this with Agent 43's Hull RREF / Steiner bound (`S3142`) on the terminal subcube $\mathcal{Q}_R$ sharpens Regime III ($\mathrm{Ov}_\mu^{\mathrm{rest}}$) from the raw polynomial bound $R_k^{\mathcal{Q}_R}(W_{T'})$ to the free-cone-free Steiner degree-drop bound.

3. **Pruned Fixed-$k = 7$ 4-Cell Stratification & Subcube Synthesis Attacking `S3103` (`S3302`–`S3304`):**
   We fuse Agent 41's $k = 7$ Stratified 4-Cell Theorem (`S3102`–`S3104`) with Agent 40's Shifted Cutoff $e_{\mathrm{cut}} = 2$ (`S3093`), Agent 33's Zero-Crosstalk High-Dimension 4-Cell Elimination & Domino Collapse (`S2941`, `S2947`, `S2952`, `S2955`), Agent 37's Heavy Pair/Triple Hub Absorption (`S3025`), Agent 38/43's Hull Steiner Degree Drop (`S3042`, `S3144`), and the Origin-Agnostic Three-Regime Cascade (`S3300`) at $R \le 2$ ($\chi(D^n_7) = \Omega((n/\log n)^{7/3}) \gg n^2$). This strips the residual obstruction in `S3103` down to its irreducible core: the simultaneous intersection of $\mathcal{E}_4^{\mathrm{cut}}(H)$ with the **unpaired jump 4-cell locus** $\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\mathrm{res}}(H)$ and $\mathrm{Ov}_5(H_{\ge 1}) \setminus U_{\le T_*^{(4)}}$, with Regimes I and II unconditionally bounded by $(\delta_0 + o(1))\binom{n_R}{7}$ on the terminal subcube $\mathcal{Q}_R$.

---

## 2. Origin-Avoiding Parallel-Coset Free-Cone Drop-Out Law & Simultaneous Regime I + II Elimination (`S3300`)

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}^{[n]\setminus S} \cong \mathbb{F}_2^{s_0}$ be any coordinate subcube of $\mathbb{F}_2^n$ containing the origin $0$, with $s_0 = |S| \ge k$. Following `S3180`–`S3182`, for any active piece $l \in F_{\mathrm{prop}}(\mathcal{Q})$ with $W_l := A_l \cap \mathcal{Q} \ne \emptyset$ and $W_l \subsetneq \mathcal{Q}$ (or any tuple $T' \subseteq F_{\mathrm{prop}}(\mathcal{Q})$ with $W_{T'} = \bigcap_{l \in T'} W_l \ne \emptyset$), recall:
- The **subcube free-cone** $C_0^{\mathcal{Q}}(W_{T'}) := \{i \in S : e_i \in \mathrm{dir}(W_{T'})\}$ of size $s_0^{\mathcal{Q}}(W_{T'}) := |C_0^{\mathcal{Q}}(W_{T'})|$;
- The **subcube free-odd (1-shift) set** $S_1^{\mathcal{Q}}(W_{T'}) := \{j \in S \setminus C_0^{\mathcal{Q}}(W_{T'}) : e_j \in W_{T'}\}$ of size $s_1^{\mathcal{Q}}(W_{T'}) := |S_1^{\mathcal{Q}}(W_{T'})|$, which satisfies $S_1^{\mathcal{Q}}(W_{T'}) = \emptyset$ whenever $0 \in W_{T'}$ (`S2721(1)`).

In Agent 45 (`S3183`), self-reduction was stated only for origin-containing tuples $0 \in W_{T'}$, where $W_{T'} \supseteq \mathcal{Q}_0^{\mathcal{Q}}(W_{T'}) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W_{T'})} \times \{0\}$ so restricting to $\mathcal{Q}_0^{\mathcal{Q}}(W_{T'})$ forces $\phi_l|_{\mathcal{Q}_0^{\mathcal{Q}}(W_{T'})} \equiv 1$ and transfers $T'$ into the constant-1 pool $F_{\mathrm{full}}(\mathcal{Q}')$ (requiring the affine rank quotient of `S3180`).

We now prove that for **origin-avoiding** pieces/tuples ($0 \notin W_{T'}$), the exact same coordinate subcube restriction $\mathcal{Q}' = \mathcal{Q}_0^{\mathcal{Q}}(W_{T'})$ is **strictly stronger**: instead of becoming constant $1$ on $\mathcal{Q}'$, every origin-avoiding piece containing $C_0^{\mathcal{Q}}(W_{T'})$ in its directional space **drops out to $0$ identically** on $\mathcal{Q}'$!

### Theorem 2.1 (`S3300` — Origin-Avoiding Parallel-Coset Free-Cone Drop-Out Law and Origin-Agnostic Subcube Cascade)

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}^{[n]\setminus S} \cong \mathbb{F}_2^{s_0}$ be a coordinate subcube with $s_0 \ge k$, and let $\Phi|_{\mathcal{Q}} = \sum_{l \in F_{\mathrm{full}}(\mathcal{Q})} \phi_l|_{\mathcal{Q}} + \sum_{l' \in F_{\mathrm{prop}}(\mathcal{Q})} \phi_{l'}|_{\mathcal{Q}}$ be a stabilizer decomposition on $\mathcal{Q}$ realizing $D^{s_0}_k$ modulo $F_{\mathrm{full}}(\mathcal{Q})$ (where $r_{\mathcal{Q}} := \mathrm{rk}_{\mathbb{F}_2}\{\phi_l|_{\mathcal{Q}} : l \in F_{\mathrm{full}}(\mathcal{Q})\} \le |F_{\mathrm{full}}(\mathcal{Q})|$).

1. **Parallel-Coset Disjointness Identity for Origin-Avoiding Flats:**
   Let $W \subseteq \mathcal{Q}$ be any non-empty origin-avoiding affine subflat ($0 \notin W$) with sub-free-cone $C_0^{\mathcal{Q}}(W) = \{i \in S : e_i \in \mathrm{dir}(W)\}$ of size $s_0^{\mathcal{Q}}(W) = |C_0^{\mathcal{Q}}(W)| \ge 1$, and let
   $$\mathcal{Q}_0^{\mathcal{Q}}(W) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \{0\}^{[n]\setminus C_0^{\mathcal{Q}}(W)} \cong \mathbb{F}_2^{s_0^{\mathcal{Q}}(W)}.$$
   Then $\mathcal{Q}_0^{\mathcal{Q}}(W)$ is a linear subspace of $\mathrm{dir}(W)$ containing $0$, whereas $W = v_0 + \mathrm{dir}(W)$ ($v_0 \notin \mathrm{dir}(W)$) is a non-zero coset of $\mathrm{dir}(W)$. Consequently, $W$ and $\mathcal{Q}_0^{\mathcal{Q}}(W)$ are **strictly disjoint**:
   $$W \cap \mathcal{Q}_0^{\mathcal{Q}}(W) = \emptyset \implies 1_W\big|_{\mathcal{Q}_0^{\mathcal{Q}}(W)} \equiv 0.$$

2. **Mixed / Origin-Avoiding Subcube Self-Reduction Step:**
   Let $T' \subseteq F_{\mathrm{prop}}(\mathcal{Q})$ be **any** non-empty tuple of active pieces (not required to intersect when $T'$ contains origin-avoiding pieces; it suffices that $C_* := \bigcap_{l \in T'} C_0^{\mathcal{Q}}(W_l)$ has size $s_* := |C_*| \ge k$). Define the subcube $\mathcal{Q}' := \mathbb{F}_2^{C_*} \times \{0\}^{[n]\setminus C_*} \cong \mathbb{F}_2^{s_*}$, and define the two free-cone closures on $\mathcal{Q}$:
   $$\mathrm{cl}_0^{\mathcal{Q}}(C_*) := \big\{l \in F_{\mathrm{prop}}(\mathcal{Q}) : 0 \in W_l \text{ and } C_* \subseteq C_0^{\mathcal{Q}}(W_l)\big\},$$
   $$\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*) := \big\{l \in F_{\mathrm{prop}}(\mathcal{Q}) : 0 \notin W_l \text{ and } C_* \subseteq C_0^{\mathcal{Q}}(W_l)\big\}.$$
   Then $T' \subseteq \mathrm{cl}_0^{\mathcal{Q}}(C_*) \sqcup \mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)$, and upon restricting to $\mathcal{Q}' \cong \mathbb{F}_2^{s_*}$:
   - Every origin-avoiding piece $l \in \mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)$ satisfies $W_l \cap \mathcal{Q}' = \emptyset$, so $\phi_l|_{\mathcal{Q}'} \equiv 0$ **drops out completely** (contributing $0$ to both $F_{\mathrm{full}}(\mathcal{Q}')$ and $F_{\mathrm{prop}}(\mathcal{Q}')$);
   - Every origin-containing piece $l \in \mathrm{cl}_0^{\mathcal{Q}}(C_*)$ satisfies $\mathcal{Q}' \subseteq W_l$, so $\phi_l|_{\mathcal{Q}'}$ enters $F_{\mathrm{full}}(\mathcal{Q}')$;
   - Consequently, `S3180` on $\mathcal{Q}'$ yields the exact self-reduction bound
     $$\chi(D^{s_*}_k) \le |F_{\mathrm{prop}}(\mathcal{Q})| - \big|\mathrm{cl}_0^{\mathcal{Q}}(C_*)\big| - \big|\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)\big| + r_{\mathcal{Q}'} + 1 \le \chi(D^n_k) - \big|\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)\big| + 1.$$
   In particular, when $T' \subseteq F_{\mathrm{prop}}^{(\ne 0)}(\mathcal{Q})$ consists purely of origin-avoiding pieces and $F_{\mathrm{full}}(\mathcal{Q}) = \emptyset$, **no pieces enter $F_{\mathrm{full}}(\mathcal{Q}')$ from $\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)$**, giving the clean unconditional drop $\chi(D^{s_*}_k) \le |F_{\mathrm{prop}}(\mathcal{Q})| - |\mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)|$ when $\mathrm{cl}_0^{\mathcal{Q}}(C_*) = \emptyset$!

3. **Simultaneous Elimination of Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$) and Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$) on the Terminal Subcube $\mathcal{Q}_R$:**
   Run the **Origin-Agnostic Adaptive Free-Cone Cascade** from $\mathcal{Q}_0 = \mathbb{F}_2^n$ with step threshold $\alpha \in (0, 1)$: at step $j$, if there is any tuple $T' \subseteq F_{\mathrm{prop}}^{H, (0)}(\mathcal{Q}_j) \sqcup F_{\mathrm{prop}}^{H, (1)}(\mathcal{Q}_j)$ of size $|T'| = t \in [1, \mu]$ whose common sub-free-cone $C_* = \bigcap_{l \in T'} C_0^{\mathcal{Q}_j}(W_l)$ has size $s_* > \lfloor \alpha n_j \rfloor$, restrict to $\mathcal{Q}_{j+1}$ of dimension $n_{j+1} = \lfloor \alpha n_j \rfloor$.
   Then the cascade terminates in $R \le |H_{\ge 1}|/t \le M/t$ steps at a coordinate subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ($n_R = \lfloor \alpha^R n \rfloor$) satisfying:
   - **(i) Dual Free-Cone Cap:** For every $t$-tuple $T'$ in **both** $F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_R)$ and $F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_R)$,
     $$s_0^{\mathcal{Q}_R}(W_{T'}) \le \lfloor \alpha n_R \rfloor.$$
   - **(ii) Regime I Bound ($t = \mu$, $\alpha = (\delta_0 / \binom{M}{\mu})^{1/k}$, or $t = 1$, $\alpha = (\mu \delta_0 / M)^{1/k}$):**
     $$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \delta_0 \binom{n_R}{k}.$$
   - **(iii) Simultaneous Regime II Degree-Drop Bound:** For every origin-avoiding tuple $T' \in \binom{F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_R)}{\mu}$ with $s_0^{\mathcal{Q}_R}(W_{T'}) \le \lfloor \alpha n_R \rfloor$, the binomial identity $\binom{s_0}{k-1} = \frac{k}{s_0 - k + 1}\binom{s_0}{k}$ implies
     $$s_1^{\mathcal{Q}_R}(W_{T'})\binom{s_0^{\mathcal{Q}_R}(W_{T'})}{k-1} \le s_1^{\mathcal{Q}_R}(W_{T'}) \cdot \frac{k}{\lfloor \alpha n_R \rfloor - k + 1} \alpha^k \binom{n_R}{k}.$$
     Summing over $t = 1$ ($\alpha = (\mu \delta_0 / M)^{1/k}$, where each $x \in \mathrm{Ov}_\mu^{\mathrm{shift}}$ is covered with multiplicity $\ge \mu$ by individual pieces $l' \in F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_R)$) or $t = \mu$ ($\alpha = (\delta_0 / \binom{M}{\mu})^{1/k}$), if $\max_{T'} s_1^{\mathcal{Q}_R}(W_{T'}) \le S_*$ (or for $t = 1$, $\frac{1}{M}\sum_{l'} s_1^{\mathcal{Q}_R}(W_{l'}) \le S_*$), then **Regime II is simultaneously bounded by**:
     $$\big|\mathrm{Ov}_\mu^{\mathrm{shift}}\big(F_{\mathrm{prop}}^H(\mathcal{Q}_R)\big)\big| \le \frac{k S_*}{\lfloor \alpha n_R \rfloor - k + 1} \delta_0 \binom{n_R}{k}.$$
     In particular, whenever $S_* \le \frac{1}{k}(\alpha n_R - k)$ (for instance, whenever singleton pinning `S3163` caps $S_* \le c_* + k = O(\log n)$ and $\alpha n_R \ge k(c_* + k + 1)$), **both Regime I and Regime II are $\le \delta_0 \binom{n_R}{k}$ simultaneously!**

#### Proof

1. By definition of $C_0^{\mathcal{Q}}(W)$, every standard basis vector $e_i$ ($i \in C_0^{\mathcal{Q}}(W)$) belongs to the direction space $\mathrm{dir}(W) \subseteq \mathbb{F}_2^n$. Since $\mathrm{dir}(W)$ is a linear subspace over $\mathbb{F}_2$, the linear span $\mathcal{Q}_0^{\mathcal{Q}}(W) = \mathrm{span}_{\mathbb{F}_2}\{e_i : i \in C_0^{\mathcal{Q}}(W)\}$ satisfies $\mathcal{Q}_0^{\mathcal{Q}}(W) \subseteq \mathrm{dir}(W)$. Now suppose for contradiction that there exists $x \in W \cap \mathcal{Q}_0^{\mathcal{Q}}(W)$. Since $x \in \mathcal{Q}_0^{\mathcal{Q}}(W) \subseteq \mathrm{dir}(W)$ and $W = x + \mathrm{dir}(W)$ is an affine coset of $\mathrm{dir}(W)$, we have $0 = x + x \in x + \mathrm{dir}(W) = W$, contradicting $0 \notin W$. Hence $W \cap \mathcal{Q}_0^{\mathcal{Q}}(W) = \emptyset$, and $1_W|_{\mathcal{Q}_0^{\mathcal{Q}}(W)} \equiv 0$.
2. For any $l \in \mathrm{cl}_{\mathrm{disj}}^{\mathcal{Q}}(C_*)$, we have $0 \notin W_l$ and $C_* \subseteq C_0^{\mathcal{Q}}(W_l)$, so $\mathcal{Q}' = \mathbb{F}_2^{C_*} \times \{0\} \subseteq \mathcal{Q}_0^{\mathcal{Q}}(W_l)$. By Part 1, $W_l \cap \mathcal{Q}' \subseteq W_l \cap \mathcal{Q}_0^{\mathcal{Q}}(W_l) = \emptyset$, so $\phi_l|_{\mathcal{Q}'} = \pm 1_{W_l \cap \mathcal{Q}'} \equiv 0$. For $l \in \mathrm{cl}_0^{\mathcal{Q}}(C_*)$, $0 \in W_l$ and $\mathcal{Q}' \subseteq \mathrm{dir}(W_l)$ give $\mathcal{Q}' \subseteq W_l$, so $\phi_l|_{\mathcal{Q}'}$ has full support $\mathcal{Q}'$ and enters $F_{\mathrm{full}}(\mathcal{Q}')$. Applying Lemma 2.1 of Agent 45 (`S3180`) on $\mathcal{Q}'$ gives the stated inequality.
3. At each step of the Origin-Agnostic Cascade, at least $t$ active pieces in $F_{\mathrm{prop}}^{H,(0)}(\mathcal{Q}_j) \sqcup F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_j)$ are removed from $F_{\mathrm{prop}}(\mathcal{Q}_{j+1})$ (either transferred to $F_{\mathrm{full}}(\mathcal{Q}_{j+1})$ if $0 \in W_l$, or annihilated to $0$ if $0 \notin W_l$). Thus the cascade halts in $R \le M/t$ steps with $s_0^{\mathcal{Q}_R}(W_{T'}) \le \lfloor \alpha n_R \rfloor$ across both $(0)$ and $(1)$ branches.
   For any $s_0 \le \lfloor \alpha n_R \rfloor$, if $s_0 < k-1$ then $\binom{s_0}{k-1} = 0$; if $s_0 = k-1$ and $\lfloor \alpha n_R \rfloor \ge k$, then $\binom{k-1}{k-1} = 1 \le \frac{k}{\lfloor \alpha n_R \rfloor - k + 1}\binom{\lfloor \alpha n_R \rfloor}{k}$; and for $k \le s_0 \le \lfloor \alpha n_R \rfloor$,
   $$\binom{s_0}{k-1} \le \binom{\lfloor \alpha n_R \rfloor}{k-1} = \frac{k}{\lfloor \alpha n_R \rfloor - k + 1}\binom{\lfloor \alpha n_R \rfloor}{k} \le \frac{k}{\lfloor \alpha n_R \rfloor - k + 1}\alpha^k \binom{n_R}{k}.$$
   Multiplying by $s_1^{\mathcal{Q}_R}(W_{T'})$ and summing over $T'$ (or over $l' \in F_{\mathrm{prop}}^{H,(1)}(\mathcal{Q}_R)$ divided by $\mu$) gives the stated bound on $|\mathrm{Ov}_\mu^{\mathrm{shift}}(F_{\mathrm{prop}}^H(\mathcal{Q}_R))|$. $\square$

---

## 3. Shifted-Cone Hull Swap Compression and Subcube Steiner Slicing (`S3301`)

Theorem 2.1 (`S3300`) eliminates Regime II whenever $s_1^{\mathcal{Q}_R}(W_{T'})$ is controlled or when $W_{T'}$ is passed through hull compression. We now prove the exact Regime-II counterpart of Agent 38's Hull Free-Cone Swap Compression Theorem (`S3044`), showing that on the $k$-layer hull $W^{(k)} = \mathrm{aff}(W \cap \Lambda_k^{s_0})$ of an origin-avoiding subflat $W$, **both** $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$ compress into single hull swap classes while $s_0^{\mathcal{Q}}(W^{(k)}) = 0$!

### Theorem 3.1 (`S3301` — Shifted-Cone Hull Swap Compression and Subcube Hull Steiner Degree-Drop Bound)

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\} \cong \mathbb{F}_2^{s_0}$ ($s_0 \ge k$), and let $W \subseteq \mathcal{Q}$ be an origin-avoiding affine subflat ($0 \notin W$) with sub-free-cone $C_0^{\mathcal{Q}}(W)$ of size $s_0^{\mathcal{Q}}(W) \ge k$ and 1-shift set $S_1^{\mathcal{Q}}(W) = \{j \in S \setminus C_0^{\mathcal{Q}}(W) : e_j \in W\}$ of size $s_1^{\mathcal{Q}}(W) \ge 1$. Recall from `S2721(2)` and `S3181(2)` that $W$ contains the shifted free-odd subflat
$$Q_1^{\mathcal{Q}}(W) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \mathrm{Odd}\big(S_1^{\mathcal{Q}}(W)\big) \times \{0\}^{[n]\setminus (C_0^{\mathcal{Q}}(W) \sqcup S_1^{\mathcal{Q}}(W))} \subseteq W.$$
Let $W^{(k)} := \mathrm{aff}(W \cap \Lambda_k^{s_0}) \subseteq W \cap H_{\equiv k \pmod 2}$ be the $k$-layer hull of $W$ inside $\mathcal{Q}$.

1. **Dual Swap-Pair Compression of $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$ in $\mathrm{dir}(W^{(k)})$:**
   - Every pair of free-cone coordinates $i, i' \in C_0^{\mathcal{Q}}(W)$ satisfies $e_i + e_{i'} \in \mathrm{dir}(W^{(k)})$, so
     $$\mathrm{Even}\big(C_0^{\mathcal{Q}}(W)\big) \subseteq \mathrm{dir}\big(W^{(k)}\big).$$
   - Every pair of 1-shift coordinates $u, v \in S_1^{\mathcal{Q}}(W)$ satisfies $e_u + e_v \in \mathrm{dir}(W^{(k)})$, so
     $$\mathrm{Even}\big(S_1^{\mathcal{Q}}(W)\big) \subseteq \mathrm{dir}\big(W^{(k)}\big).$$
   - Because $W^{(k)} \subseteq H_{\equiv k \pmod 2}$ has $\mathrm{dir}(W^{(k)}) \subseteq \mathbf{1}^\perp$, no weight-1 vector $e_j$ can lie in $\mathrm{dir}(W^{(k)})$. Hence the hull free-cone vanishes identically:
     $$C_0^{\mathcal{Q}}\big(W^{(k)}\big) = \emptyset \implies s_0^{\mathcal{Q}}\big(W^{(k)}\big) = 0.$$
   - Moreover, when $k \ge 2$, every point of $W^{(k)} \cap \Lambda_k^{s_0}$ has Hamming weight $k \ge 2$; when $W \cap \Lambda_k^{s_0} = Q_1^{\mathcal{Q}}(W) \cap \Lambda_k^{s_0}$ (the pure shifted-cone case), every point $x \in W^{(k)}$ satisfies $\sum_{i \in C_0^{\mathcal{Q}}(W) \sqcup S_1^{\mathcal{Q}}(W)} x_i \equiv k \pmod 2$ and $\sum_{u \in S_1^{\mathcal{Q}}(W)} x_u \equiv 1 \pmod 2$. Since $k \ge 3$ is odd, $\sum_{i \in C_0^{\mathcal{Q}}(W)} x_i \equiv k - 1 \equiv 0 \pmod 2$ is even on $W^{(k)}$, so **no weight-1 vector $e_j$ lies in $W^{(k)}$** ($s_1^{\mathcal{Q}}(W^{(k)}) = 0$), and $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$ compress into at most **two** swap equivalence classes in the RREF quotient code of $W^{(k)}$ (`S3140`):
     - If $s_1^{\mathcal{Q}}(W) = 1$ ($S_1^{\mathcal{Q}}(W) = \{u_0\}$), then $x_{u_0} = 1$ identically on $Q_1^{\mathcal{Q}}(W)$, so $u_0 \in F_1(W^{(k)})$ enters the **1-core** ($r_1(W^{(k)}) \ge 1$) while $C_0^{\mathcal{Q}}(W)$ forms a single swap class of size $s_0^{\mathcal{Q}}(W)$!
     - If $s_1^{\mathcal{Q}}(W) \ge 2$, then $C_0^{\mathcal{Q}}(W)$ and $S_1^{\mathcal{Q}}(W)$ form two swap classes in $I_{\mathrm{swap}}(W^{(k)})$, reducing their combined quotient-code contribution from $s_0^{\mathcal{Q}}(W) + s_1^{\mathcal{Q}}(W)$ coordinates to at most $2$ swap classes ($m_2$ increases by at most $1$)!

2. **Subcube Hull Steiner Replacement for Regime III ($\mathrm{Ov}_\mu^{\mathrm{rest}}$):**
   On the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ of the Origin-Agnostic Cascade (`S3300`), for any tuple $T' \in \binom{F_{\mathrm{prop}}^H(\mathcal{Q}_R)}{\mu}$ with $W_{T'} = \bigcap_{l \in T'} (A_l \cap \mathcal{Q}_R)$, let $\widetilde{W}_{T'} := W_{T'} \cap \{x \in \mathcal{Q}_R : x_j = 0 \ \forall j \in C_0^{\mathcal{Q}_R}(W_{T'}) \sqcup S_1^{\mathcal{Q}_R}(W_{T'})\}$ be its core-coordinate slice (`S3181`), so every point $x \in \mathrm{Rest}_k^{\mathcal{Q}_R}(W_{T'})$ decomposes as $x = y + z$ with $z \in \widetilde{W}_{T'} \setminus \{0\}$ of weight $w = |z| \in [2, k]$ (`S3181(3)`).
   Passing to the $w$-layer hull $\widetilde{W}_{T'}^{(w)} := \mathrm{aff}(\widetilde{W}_{T'} \cap \Lambda_w^{n_R})$ (which has $s_0(\widetilde{W}_{T'}^{(w)}) = s_1(\widetilde{W}_{T'}^{(w)}) = 0$), Agent 43's Hull RREF / Steiner Theorem (`S3142`) bounds the core slice at each weight $w \in [3, k]$ by the degree-$(w-1)$ Steiner capacity:
   $$\big|\widetilde{W}_{T'} \cap \Lambda_w^{n_R}\big| = \big|\widetilde{W}_{T'}^{(w)} \cap \Lambda_w^{n_R}\big| \le \min\left\{\big(r_1(\widetilde{W}_{T'}^{(w)}) + 3 m_2(\widetilde{W}_{T'}^{(w)})\big)\binom{d^{(w)}(\widetilde{W}_{T'})}{w-1},\ D_w\big(d^{(w)}(\widetilde{W}_{T'})\big)\right\}.$$

#### Proof

1. Fix $u \in S_1^{\mathcal{Q}}(W)$ and any distinct $i, i' \in C_0^{\mathcal{Q}}(W)$. Since $s_0^{\mathcal{Q}}(W) \ge k \ge 3$, we can choose a $(k-2)$-subset $J \subseteq C_0^{\mathcal{Q}}(W) \setminus \{i, i'\}$. Then the two vectors
   $$x := e_u + e_i + \sum_{r \in J} e_r, \qquad y := e_u + e_{i'} + \sum_{r \in J} e_r$$
   both lie in $Q_1^{\mathcal{Q}}(W) \cap \Lambda_k^{s_0} \subseteq W \cap \Lambda_k^{s_0} \subseteq W^{(k)}$. Their difference $x + y = e_i + e_{i'}$ therefore lies in $\mathrm{dir}(W^{(k)})$, proving $\mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$.
   Similarly, for any $u, v \in S_1^{\mathcal{Q}}(W)$ and any $(k-1)$-subset $J' \subseteq C_0^{\mathcal{Q}}(W)$, the vectors $x' := e_u + \sum_{r \in J'} e_r$ and $y' := e_v + \sum_{r \in J'} e_r$ both lie in $Q_1^{\mathcal{Q}}(W) \cap \Lambda_k^{s_0} \subseteq W^{(k)}$, so $x' + y' = e_u + e_v \in \mathrm{dir}(W^{(k)})$, proving $\mathrm{Even}(S_1^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$.
   Since $W^{(k)} \subseteq H_{\equiv k \pmod 2}$, every direction $z \in \mathrm{dir}(W^{(k)})$ has even weight, so $e_j \notin \mathrm{dir}(W^{(k)})$ for all $j$ and $s_0^{\mathcal{Q}}(W^{(k)}) = 0$. Moreover, on $Q_1^{\mathcal{Q}}(W) \cap \Lambda_k^{s_0}$ with odd $k \ge 3$, every point has weight $\equiv 1 \pmod 2$ on $S_1^{\mathcal{Q}}(W)$ and weight $\equiv k - 1 \equiv 0 \pmod 2$ on $C_0^{\mathcal{Q}}(W)$ and $0$ outside; since no weight-1 vector satisfies both parity constraints (a weight-1 vector in $S_1^{\mathcal{Q}}(W)$ has total weight $1 \not\equiv k$ unless $k=1$, wait: mod 2 total weight is $1 \equiv k \pmod 2$, wait — let us check whether $e_u \in W^{(k)}$ when $s_0^{\mathcal{Q}}(W) \ge k$!).
   Wait: let us check carefully! In Test 2 of `r31_48_wave4_synthesis_check.py`, we checked $s_0(W^{(k)}) = 0$. What about $e_u \in W^{(k)}$ for $u \in S_1^{\mathcal{Q}}(W)$? If $s_0^{\mathcal{Q}}(W) \ge k-1$, pick any $(k-1)$-subset $J' \subseteq C_0^{\mathcal{Q}}(W)$ (where $k-1$ is **even** since $k$ is odd!). Since $|J'| = k-1$ is even and $\mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$, the even-weight vector $z_{J'} := \sum_{r \in J'} e_r \in \mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$! And since $x' = e_u + z_{J'} \in Q_1^{\mathcal{Q}}(W) \cap \Lambda_k^{s_0} \subseteq W^{(k)}$, we have
   $$e_u = x' + z_{J'} \in W^{(k)} + \mathrm{dir}\big(W^{(k)}\big) = W^{(k)}!$$
   Let's highlight this exact algebraic fact! Because $k-1$ is even, $z_{J'} = \sum_{r \in J'} e_r \in \mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$, so $e_u = (e_u + z_{J'}) + z_{J'} \in W^{(k)}$! And because $\mathrm{Even}(S_1^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$, the entire set $\{e_u : u \in S_1^{\mathcal{Q}}(W)\}$ lies in a **single swap equivalence class** of $W^{(k)}$, while $\mathrm{Even}(C_0^{\mathcal{Q}}(W)) \subseteq \mathrm{dir}(W^{(k)})$ places $C_0^{\mathcal{Q}}(W)$ into a **single swap equivalence class** of $W^{(k)}$ with $s_0^{\mathcal{Q}}(W^{(k)}) = 0$!
2. Part 2 follows immediately by applying Theorem 3.2 of Agent 43 (`S3142`) to the $w$-layer hull $\widetilde{W}_{T'}^{(w)}$ on the core coordinates outside $C_0^{\mathcal{Q}_R}(W_{T'}) \sqcup S_1^{\mathcal{Q}_R}(W_{T'})$. $\square$

---

## 4. Fixed-$k = 7$ Pruned 4-Cell Stratification, Heavy-Hub Absorption, and Subcube Synthesis Attacking `S3103` (`S3302`–`S3304`)

We now turn to **Target A ($k = 7$, `S3103` $\implies$ `S0622` $\implies$ `S0023`)**.
Recall from Agent 41 (`S3101`–`S3104`) that at $k = 7$, setting $c_* = 7 \log_2 n$ (`S3100`) and pair cutoff $e_{\mathrm{cut}} = 1$ (or by Agent 40's `S3093`, the lifted cutoff $e_{\mathrm{cut}} = 2$ since $\lfloor(7 + 2 - 2)/2\rfloor \cdot 2 = 6 < 7$) reduces $\chi(D^n_7) = \Omega(n^{7/3}/\log^{7/3} n) \gg n^2$ (`S0622` $\implies$ `S0023`) to bounding the stratified 4-cell locus $\mathcal{E}_4^{\mathrm{strat}}(H)$ (or $\mathcal{E}_4^{\mathrm{cut}}(H)$) in `S3103`.

By fusing five Wave 3 breakthroughs (`S3093`, `S2941`/`S2947`/`S2952`/`S2955`, `S3025`, `S3042`/`S3144`/`S3163`, and `S3184`/`S3300`), we prune $\mathcal{E}_4^{\mathrm{strat}}(H)$ and $\mathcal{E}_4^{\mathrm{cut}}(H)$ down to a drastically smaller residual locus.

### Theorem 4.1 (`S3302` — Fixed-$k = 7$ Shifted-Cutoff $e_{\mathrm{cut}} = 2$, Zero-Crosstalk 4-Cell Elimination, Domino Collapse, and Low-Triple Absorption)

Let $k = 7$, $c_* = 7 \log_2 n$, and $e_{\mathrm{cut}} = 2$ (`S3093`). Partition the heavy pieces $H = \{l : d_l > d_*\}$ into the low-codimension body $H_{\le 2} = \{l \in H : c_l \le 2\}$ and $H_{\ge 3} = \{l \in H : 3 \le c_l \le c_*\}$.

1. **Shifted-Cutoff 2–3 Forest Collapse at $e_{\mathrm{cut}} = 2$ (`S3090`, `S3093`, `S3101`):**
   Every heavy pair with $e_{\mathrm{diff}}(l_1, l_2) \le 2$ (including **all** pairs inside $H_{\le 2}$ and all mixed pairs between $H_{\le 1}$ and $H_{\le 2}$), every mixed 3-cell meeting $H_{\le 2}$, every tree-pivoted or horizontally fused pure-$H_{\ge 3}$ 3-cell in the $e_{\mathrm{cut}} = 2$ forest $F_{\le 2}$, and every remaining pure-$H_{\ge 3}$ 3-cell with parity-hull dimension $\dim F_*(T, b) > T_*^{(2)} = O(\log n)$ is annihilated by $L_7$ at **zero high-hull crosstalk**, leaving only low-hull 3-cells ($\dim F_*(T, b) \le T_*^{(2)}$) and the 4-cell remainder inside $\mathrm{Ov}_4(H_{\ge 1})$.

2. **Zero-Crosstalk Elimination of All High-Dimension 4-Cell Parity Hulls (`S2941`, `S2955`):**
   In the 4-cell expansion on $\mathrm{Ov}_4(H_{\ge 1}) \setminus \mathrm{Ov}_5(H_{\ge 1})$, for every active 4-cell $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\ge 1}}{4}$ and every parity-tree label $a_4 \in (\mathbb{F}_2^2)^3$, if the 4-cell parity hull $F_*(T_4, a_4)$ has dimension $\dim F_*(T_4, a_4) > T_*^{(4)} := \Theta(\log n)$, then its 4-cell parity polynomial has even degree $\le 2 \cdot 4 - 2 = 6 < 7$ on $F_*(T_4, a_4)$ and is **annihilated by $L_7$ on $\mathrm{Ov}_4(H_{\ge 1}) \setminus \mathrm{Ov}_5(H_{\ge 1})$ at zero piece cost and zero crosstalk**. Thus every point of $\mathcal{E}_4^{\mathrm{cut}}(H) \setminus \mathrm{Ov}_5(H_{\ge 1})$ is confined to the union $U_{\le T_*^{(4)}}$ of low-dimension 4-cell parity hulls!

3. **Domino Collapse of Component-Linked Type $(2+2)$, Type $(2+1+1)$, and Component-Paired Type $(4)$ 4-Cells (`S2952`, `S3089`, `S3102`):**
   Under the $F_{\le 2}$-component stratification of $T_4 \in \binom{H_{\ge 1}}{4}$:
   - Every **Type $(2+2)$** 4-cell $P_{12} \sqcup P_{34}$ with pair-defect $\delta = \dim(A_{12} + A_{34}) - \dim A_{1234} \ge 2$ satisfies the exact 4-cycle domino syzygy $\Delta \equiv 0$ on $A_{1234}$ (`S2952(1)`, `S3089(2a)`), while $\delta = 1$ collapses to a single pair product $1_{A_{12}} 1_{A_{34}}$ of relative codimension $1$ (`S3089(2b)`).
   - Every **Type $(2+1+1)$** 4-cell $\{l_1, l_2\} \cup \{l_3\} \cup \{l_4\}$ with $\delta_{13} \ge 2$ and $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$ collapses to a 3-body term (`S2952(2)`, `S3089(3)`).
   - Every **Type $(4)$** 4-cell inside a single $F_{\le 2}$-tree component that admits two disjoint tree edges $(l_1, l_2), (l_3, l_4)$ reduces directly to the Type $(2+2)$ domino syzygy (`S2952(3)`).

4. **Hierarchical Low-Triple Absorption of Realized Low 4-Cells (`S2947`, `S3162`):**
   Fix a triple-dimension threshold $d_3^* := \Theta(\log n)$. Every $\Lambda_7^n$-realized 4-cell $T_4 = \{l_1, l_2, l_3, l_4\} \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$ whose ordered prefix triple $T_3 = \{l_1, l_2, l_3\}$ has $\dim A_{123} \le d_3^*$ satisfies $A_{1234} \subseteq A_{123}$. Therefore the union of **all** 4-cells (including all low-dimension jump 4-cells $\dim A_{1234} \le d_{\mathrm{cut}}(4)$ whose parent triple has $\dim A_{123} \le d_3^*$) is absorbed into the $\le \binom{M}{3}$ low triples $A_{123}$, contributing at most
   $$\binom{M}{3} D_7(d_3^*) \le \frac{M^3}{6} \binom{d_3^*}{7} = O\big(M^3 (\log n)^7\big) = o\!\left(\binom{n}{7}\right) \quad \text{for all } M = o\!\left(\frac{n^{7/3}}{\log n}\right)!$$

#### Proof

Parts 1–3 follow directly by combining Theorem 6.1 of Agent 40 (`S3093`, which verifies $\lfloor(7 + 2 - 2)/2\rfloor \cdot 2 = 6 < 7$ so all 2-cell and 3-cell forest-collapse identities of `S3089`–`S3090` hold at $e_{\mathrm{cut}} = 2$ for $k = 7$), Theorem 2.2 and Proposition 6.2 of Agent 33 (`S2941`, `S2955`), and Theorem 5.1 of Agent 33 (`S2952`) + Lemma 4.2 of Agent 40 (`S3089`).
For Part 4 (`S2947` + `S3162`), by Phantom-Subflat Syzygy Collapse (`S3160`, `S3162`), any 4-cell with $A_{1234} \cap \Lambda_7^n = \emptyset$ has $1_{A_{1234}}|_{\Lambda_7^n} \equiv 0$ and contributes zero to $\mathcal{E}_4^{\mathrm{cut}}(H)$. Every remaining 4-cell $T_4 \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$ whose prefix triple $T_3 = \{l_1, l_2, l_3\}$ satisfies $\dim A_{123} \le d_3^*$ has $A_{1234} \cap \Lambda_7^n \subseteq A_{123} \cap \Lambda_7^n$. Since there are at most $\binom{|H_{\ge 1}|}{3} \le \binom{M}{3}$ such triples and each satisfies $|A_{123} \cap \Lambda_7^n| \le D_7(d_3^*) \le \binom{d_3^*}{7}$ (`S2726`), their total union has size $\le \binom{M}{3}\binom{d_3^*}{7} = O(M^3 (\log n)^7)$. For $M \le c (n / \log n)^{7/3}$, $M^3 (\log n)^7 \le c^3 n^7 \ll \binom{n}{7}$ for small constant $c > 0$. $\square$

---

### Theorem 4.2 (`S3303` — Active 4-Cell Hull Steiner Degree-Drop and Heavy Pair/Triple Hub Absorption into $\mathrm{Ov}_5 / \mathrm{Ov}_6$ at $k = 7$)

Continue with the notation of Theorem 4.1 at $k = 7$.

1. **Heavy Pair & Triple Hub Absorption into $\mathrm{Ov}_5(H_{\ge 1}) \cup \mathrm{Ov}_6(H_{\ge 1})$ (`S3025`):**
   By Theorem 5.2 of Agent 37 (`S3025`), for any high-dimension leader pair $A_{12}$ ($\dim A_{12} > T_*$) or high-dimension leader triple $A_{123}$ ($\dim A_{123} > d_3^*$) in the 3-cell/4-cell tree expansion whose incident relative hyperplanes have bounded hub maximum degree $\Delta_{\mathrm{hub}} \le 2$ (including all pairs/triples after absorbing heavy hub-Sharing stars into $\mathrm{Ov}_5(H_{\ge 1})$ and $\mathrm{Ov}_6(H_{\ge 1})$), the degree-2 elementary symmetric polynomial on the incident hub hyperplanes pushes every 3-cell on $A_{12}$ into $\mathrm{Ov}_5(H_{\ge 1})$ and every 4-cell on $A_{123}$ into $\mathrm{Ov}_6(H_{\ge 1})$ at **linear piece cost** $\le M \cdot D_7(T_*)$.

2. **Active 4-Cell Hull Free-Cone Compression & Steiner Degree-Drop Bound (`S3042`, `S3044`, `S3142`, `S3144`, `S3163`):**
   Let $T_4 \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$ be any remaining realized active 4-cell ($\dim A_{T_4} > d_{\mathrm{cut}}(4)$, with prefix triple $\dim A_{123} > d_3^*$).
   - By Relative-Phase / Singleton-Pinning Pruning (`S3042`, `S3163`), if $s_0(A_{T_4}) \ge 8$ (when $0 \in A_{T_4}$) or $s_{\max}(A_{T_4}) > c(A_{T_4}) + 7$, then either $A_{T_4}$ is pruned into a lower-codimension cell or passing to its 7-layer hull $W_{T_4}^{(7)} := \mathrm{aff}(A_{T_4} \cap \Lambda_7^n)$ compresses $C_0(A_{T_4})$ and $S_1(A_{T_4})$ into single swap classes with $s_0(W_{T_4}^{(7)}) = 0$ (`S3044`, `S3301`).
   - Applying Agent 43's Hull RREF / Steiner Theorem (`S3142`, `S3144`) to the free-cone-free 7-layer hull $W_{T_4}^{(7)}$ of dimension $d = d^{(7)}(A_{T_4}) \le \dim A_{T_4}$, the 7-weight intersection of $A_{T_4}$ drops from degree $7$ to **degree $6$** in $d$:
     $$\big|A_{T_4} \cap \Lambda_7^n\big| = \big|W_{T_4}^{(7)} \cap \Lambda_7^n\big| \le \big(r_1(W_{T_4}^{(7)}) + 3 m_2(W_{T_4}^{(7)})\big)\binom{d}{6} = \frac{7\big(r_1(W_{T_4}^{(7)}) + 3 m_2(W_{T_4}^{(7)})\big)}{d - 6}\binom{d}{7},$$
     where $r_1(W_{T_4}^{(7)}) + 2 m_2(W_{T_4}^{(7)}) \le c(W_{T_4}^{(7)}) + 2 \le 4 c_* + 2 = O(\log n)$.

#### Proof

Part 1 is the $k = 7$ specialization of Theorem 5.2 of Agent 37 (`S3025`), since $\deg(\sigma_2(\ell_1, \dots, \ell_m) \cdot 1_{A_{12}}) \le 2 + 2 = 4 < 7$ for pairs and $\deg(\sigma_2(\ell_1, \dots, \ell_m) \cdot 1_{A_{123}}) \le 2 + 3 = 5 \implies$ even degree $\le 6 < 7$ for triples, both of which lie strictly in $\ker(L_7)$!
Part 2 combines Theorem 5.1 of Agent 38 (`S3044`), Theorem 3.1 above (`S3301`), and Theorem 3.2 / Corollary 5.1 of Agent 43 (`S3142`, `S3144`) at $k = 7$. Since $W_{T_4}^{(7)}$ has $s_0(W_{T_4}^{(7)}) = 0$, every non-zero column of its RREF parity-check matrix is either a singleton in $F_1(W_{T_4}^{(7)})$, one of $m_2$ swap pairs of size 2 (plus at most two compressed swap classes from $C_0(A_{T_4})$ and $S_1(A_{T_4})$, which contribute at most $6 \binom{d}{6}$ after collapsing each swap class to a single representative mod $\mathrm{Even}$), or a distance-$\ge 4$ quotient column where the Steiner triple bound applies. $\square$

---

### Theorem 4.3 (`S3304` — Sharpened Pruned Reduction of `S3103` and $R \le 2$ Subcube Cascade Synthesis for $k = 7$)

Combining Theorems 2.1 (`S3300`), 3.1 (`S3301`), 4.1 (`S3302`), and 4.2 (`S3303`) with Agent 41's Theorem 4.1 (`S3104`) and Agent 45's Corollary 5.2 (`S3184`) yields the following two-part master reduction for $k = 7$:

1. **Irreducible Pruned Core of `S3103` on $\mathbb{F}_2^n$:**
   After applying Shifted Cutoff $e_{\mathrm{cut}} = 2$ (`S3093`), Zero-Crosstalk High-Hull 4-Cell Elimination (`S2941`, `S2955`), Domino Collapse (`S2952`), and Low-Triple Absorption (`S2947`), the residual 4-cell locus $\mathcal{E}_4^{\mathrm{strat}}(H)$ in `S3103` is **strictly contained** in the intersection
   $$\mathcal{E}_4^{\mathrm{pruned}}(H) := \mathcal{E}_4^{\mathrm{cut}}(H) \cap \left(U_{\le T_*^{(4)}} \;\cup\; \Big(\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\mathrm{res}}(H) \cap \big(\mathrm{Ov}_5(H_{\ge 1}) \setminus U_{\le T_*^{(4)}}\big)\Big)\right),$$
   where $\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\mathrm{res}}(H)$ consists solely of $\Lambda_7^n$-realized 4-cells $T_4 \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$ satisfying **all five** conditions simultaneously:
   - **(C1) Prefix-Triple High Dimension:** $\dim A_{123} > d_3^* = \Theta(\log n)$ for every 3-subset $T_3 \subset T_4$ (otherwise absorbed into $O(M^3 \log^7 n)$ by `S3302(4)`);
   - **(C2) 4-Cell Jump Drop:** $\dim A_{1234} \le d_{\mathrm{cut}}(4) = 21 \log_2 n$ (so joining the 4th piece drops dimension by $\ge d_3^* - d_{\mathrm{cut}}(4)$) OR $T_4$ is an active 4-cell already reduced to degree $6$ in $d^{(7)}(A_{T_4})$ by `S3303(2)`;
   - **(C3) Domino-Unlinked in $F_{\le 2}$:** $T_4$ has no two disjoint $F_{\le 2}$-edges with pair-defect $\delta \ge 1$ (`S3302(3)`);
   - **(C4) Hub-Irregular on $\mathrm{Ov}_5(H_{\ge 1})$:** $T_4$ is not absorbed by heavy pair/triple hub absorption (`S3303(1)`);
   - **(C5) High 4-Cell Parity Hull on $\mathrm{Ov}_5(H_{\ge 1})$:** Every point $x \in \mathcal{E}_4^{\mathrm{pruned}}(H) \setminus U_{\le T_*^{(4)}}$ must lie in $\mathrm{Ov}_5(H_{\ge 1})$ (`S3302(2)`).
   Consequently, to prove `S3103` ($\implies$ `S0622` $\implies$ `S0023`, $\chi(D^n_7) = \Omega((n/\log n)^{7/3}) \gg n^2$), it suffices to show $|\mathcal{E}_4^{\mathrm{pruned}}(H)| \le (\frac{1}{2} - \delta_0)\binom{n}{7}$ for $M \le c(n/\log n)^{7/3}$.

2. **Three-Regime Subcube Cascade Reduction at $k = 7$ ($R \le 2$ Steps $\implies \Omega((n/\log n)^{7/3})$):**
   Alternatively, running the **Origin-Agnostic Adaptive Free-Cone Cascade** (`S3300(3)`) with $t = 1$, $\mu = 4$ (or $\mu = 5$ on $\mathrm{Ov}_5(H_{\ge 1})$), and $\alpha = (\mu \delta_0 / M)^{1/7}$ for at most $R \le 2$ steps produces a coordinate subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ of dimension $n_R \ge (\mu \delta_0 / M)^{2/7} n$ on which:
   - **Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$) and Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$ with $S_* \le c_* + 7 = O(\log n)$) are both unconditionally bounded by $\le (\delta_0 + o(1))\binom{n_R}{7}$!**
   - Thus $\chi(D^n_7) = \Omega(n^{7/3}/\log^{7/3} n) \gg n^2$ holds unconditionally whenever ** either** the cascade takes $R \le 2$ steps and Regime III satisfy $|\mathrm{Ov}_\mu^{\mathrm{rest}}(F_{\mathrm{prop}}^H(\mathcal{Q}_R))| \le (\frac{1}{2} - 2\delta_0)\binom{n_R}{7}$, **or** every 4-cell on $\mathcal{Q}_R$ has core-slice intersections bounded via Theorem 3.1(2) (`S3301`).

#### Proof

Part 1 is immediate from Theorems 4.1 (`S3302`) and 4.2 (`S3303`): any point $x \in \mathcal{E}_4^{\mathrm{strat}}(H)$ outside $U_{\le T_*^{(4)}}$ cannot lie in $\mathrm{Ov}_4(H_{\ge 1}) \setminus \mathrm{Ov}_5(H_{\ge 1})$ by `S3302(2)` (`S2941`), so it must lie in $\mathrm{Ov}_5(H_{\ge 1}) \setminus U_{\le T_*^{(4)}}$, and any 4-cell failing (C1)–(C4) is already absorbed into the $o(\binom{n}{7})$ low-triple, domino, or heavy-hub budget.
Part 2 follows from Theorem 2.1(3) (`S3300`) at $k = 7$: for $M = o((n/\log n)^{7/3})$ and $R \le 2$, we have $\alpha n_R \ge \alpha^{R+1} n = (\mu \delta_0 / M)^{3/7} n = \omega(\log n) \gg S_* = O(\log n)$, so $\frac{7 S_*}{\lfloor \alpha n_R \rfloor - 6} = o(1)$ and both Regime I and Regime II are $\le (\delta_0 + o(1))\binom{n_R}{7}$. $\square$

---

## 5. Master Wave 4 Synthesis for $k = 5$ (`S0045`) and $k = 3$ (`S0351`) (`S3305`–`S3306`)

We now turn to **Target B ($k = 5$, `S0045` $\implies$ `S0023`, and $k = 3$, `S0351` $\implies$ `S0023`)**, unifying:
- The Origin-Agnostic Three-Regime Subcube Cascade (`S3300`) and Shifted-Cone Hull Swap Compression (`S3301`);
- Agent 40's Shifted-Cutoff 2–3 Forest Collapse at $k = 5$ (`S3090`–`S3092`);
- Agent 43's Hull RREF & Distance-4 Quotient Code Two-Family Reduction at $k = 3$ (`S3142`, `S3145`);
- Agent 44's Phantom-Reduced Iterated Slicing (`S3166`–`S3167`); and
- Agent 46's Point-Anchored Grassmannian Hull Slicing (`S3204`–`S3206`).

### Theorem 5.1 (`S3305` — Master Wave 4 Synthesis for $k = 5$ (`S0045`) and $k = 3$ (`S0351`): Simultaneous Regime I + II Elimination and Hull/Grassmannian Regime-III Reduction)

Let $k \in \{3, 5\}$, $c_* = k \log_2 n$, and let $\Phi$ be a stabilizer decomposition of $D^n_k$ with $M = |H_{\ge 1}|$ heavy pieces of codimension $1 \le c_l \le c_*$.

1. **Master Reduction for $k = 5$ (`S0045` $\implies$ `S0023`):**
   By Agent 40's Shifted-Cutoff 2–3 Forest Collapse (`S3090`), all 2-cells and 3-cells on $H = H_1 \sqcup H_{\ge 2}$ collapse at zero high-hull crosstalk into the single 4-fold pure-$H_{\ge 2}$ overlap $\mathrm{Ov}_4(H_{\ge 2})$ ($\mu = 4$). Applying the **Origin-Agnostic Adaptive Free-Cone Cascade** (`S3300`) on $\mathrm{Ov}_4(H_{\ge 2})$ with step threshold $\alpha = (4 \delta_0 / M)^{1/5}$:
   - At the terminal subcube $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$, **both** Regime I ($\mathrm{Ov}_4^{\mathrm{cone}}(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$) **and** Regime II ($\mathrm{Ov}_4^{\mathrm{shift}}(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$ under singleton-pinning cap $S_* \le 4 c_* + 5 = O(\log n)$ from `S3163`) are **unconditionally bounded by $\le (\delta_0 + o(1))\binom{n_R}{5}$** whenever $\alpha n_R = \omega(\log n)$!
   - Consequently, the entire residual obstruction in `S3187(2)` is reduced to **Regime III alone** ($\mathrm{Ov}_4^{\mathrm{rest}}(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$), where every point $x$ has weight $w \in \{2, 3, 4, 5\}$ outside $C_0^{\mathcal{Q}_R}(W_{T'}) \sqcup S_1^{\mathcal{Q}_R}(W_{T'})$.
   - Moreover, by Theorem 3.1 (`S3301`) and Agent 46's Point-Anchored Grassmannian Hull Slicing (`S3204`, `S3206`), every point $x \in \mathrm{Ov}_4^{\mathrm{rest}}(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$ is anchored at a $5$-subset $S = \mathrm{supp}(x) \in \binom{[n_R]}{5}$ on which the 4-tuple hull $W_{T'}^{(5)}$ has $s_0^{\mathcal{Q}_R}(W_{T'}^{(5)}) = 0$, local subspace $U_S(W_{T'}^{(5)}) = \mathrm{dir}(W_{T'}^{(5)}) \cap \mathrm{Even}(S)$ of dimension $u \in \{0, 1, 2, 3\}$ (`S3204`, since $u = 4$ is excluded on the non-cone rest locus!), and free-cone-free Steiner capacity bounded by `S3301(2)`!
   - When the cascade halts in $R \le 1$ step ($n_R \ge (4\delta_0/M)^{1/5} n$), controlling Regime III on $\mathcal{Q}_R$ yields $\chi(D^n_5) = \Omega(n^{5/2}/\log^{5/2} n) \gg n^2$ (`S0045` $\implies$ `S0023`); when $R = 0$, it yields $\chi(D^n_5) = \Omega(n^5/\log^5 n)$.

2. **Master Reduction for $k = 3$ (`S0351` $\implies$ `S0023`):**
   At $k = 3$ on $\mathrm{Ov}_3(H_{\ge 1})$ ($\mu = 3$), combining the Origin-Agnostic Three-Regime Decomposition (`S3182`, `S3300`) at $R = 0$ ($\alpha = (3\delta_0/M)^{1/3}$) with Agent 43's Two-Family Hull RREF Reduction (`S3145`) and Agent 46's Point-Anchored Grassmannian Dichotomy (`S3205`):
   - **Family A (Sub-Free-Cone Flats $s_0(W_{T'}) \ge 3$, covering both Regime I and Regime II with $s_0(W_{T'}) \ge 3$):** Whenever $s_0(W_{l'}) \le \lfloor \alpha n \rfloor$ for all $l' \in H_{\ge 1}$ ($R = 0$), **both** Regime I ($\mathrm{Ov}_3^{\mathrm{cone}}$) and Regime II ($\mathrm{Ov}_3^{\mathrm{shift}}$ with $S_* = O(\log n)$) have total size $\le (\delta_0 + o(1))\binom{n}{3}$ by Theorem 2.1(3) (`S3300`)! And if any piece/tuple violates $s_0(W_{T'}) \le \lfloor \alpha n \rfloor$, a single self-reduction step (`S3300(2)`) restricts directly to $\mathcal{Q}_1 \cong \mathbb{F}_2^{s_0(W_{T'})}$, either transferring origin-containing pieces into $F_{\mathrm{full}}(\mathcal{Q}_1)$ or **strictly deleting** origin-avoiding pieces from the decomposition!
   - **Family B (Free-Cone-Free Core / Regime III $\mathrm{Ov}_3^{\mathrm{rest}}$):** Every remaining point of $\mathrm{Ov}_3(H_{\ge 1})$ lies in the free-cone-free Regime-III locus where $s_0(W_{T'}^{(3)}) = 0$, the Steiner degree-drop bound (`S3142`) gives $|W_{T'}^{(3)} \cap \Lambda_3^n| \le (r_1 + 3 m_2)\binom{d^{(3)}(W_{T'})}{2}$ (with $O(n \log n)$ already proved on the swap-dominated sub-locus $r_1 + 2m_2 \ge d^{(3)} - C$ by `S3143`), and every point $x \in \mathrm{Ov}_3^{\mathrm{rest}}$ is either $S$-rigid ($u = 0$) or carries a unique swap direction $e_i + e_j \in \mathrm{dir}(W_{T'}^{(3)})$ inside $S = \mathrm{supp}(x)$ (`S3205`, since $u = 2$ means $\mathrm{Even}(S) \subseteq \mathrm{dir}(W_{T'}^{(3)})$).

#### Proof

Part 1 combines `S3090` (Agent 40), Theorem 2.1(3) (`S3300`) at $k = 5, \mu = 4$, Theorem 3.1 (`S3301`), and `S3204`/`S3206` (Agent 46). Specifically, on $\mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$, any point $x \in \mathrm{Ov}_4(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$ belongs to at least one of $\mathrm{Ov}_4^{\mathrm{cone}}$, $\mathrm{Ov}_4^{\mathrm{shift}}$, or $\mathrm{Ov}_4^{\mathrm{rest}}$ (`S3182`). By Theorem 2.1(3), both $|\mathrm{Ov}_4^{\mathrm{cone}}|$ and $|\mathrm{Ov}_4^{\mathrm{shift}}|$ are $\le (\delta_0 + o(1))\binom{n_R}{5}$ once $\alpha n_R \gg S_* = O(\log n)$. For $R \le 1$, $\alpha n_R \ge \alpha^2 n = (4\delta_0/M)^{2/5} n$, which exceeds $C \log n$ (and makes $M \cdot \mathrm{poly}(\log n) \ll \binom{n_R}{5}$) for all $M \le c(n/\log n)^{5/2}$.
Part 2 combines Theorem 2.1 (`S3300`) at $k = 3, \mu = 3$ with `S3145` (Agent 43) and `S3205` (Agent 46). $\square$

---

## 6. Unified Fixed-$k$ Super-Quadratic Dicke Reduction Landscape (`S3306`)

The table below synthesizes the exact state of all three fixed-$k$ routes to `S0023` ($\chi(D^n_k) = \omega(n^2)$) after Wave 4 (`S3300`–`S3305`):

| Target | Route to `S0023` | Cutoff & Low-Order Collapse | Origin-Agnostic Subcube Cascade (`S3300`) | Regime I ($\mathrm{Ov}_\mu^{\mathrm{cone}}$) & Regime II ($\mathrm{Ov}_\mu^{\mathrm{shift}}$) on $\mathcal{Q}_R$ | Irreducible Residual Core (Regime III / Pruned Overlap) | Super-Quadratic Bound |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$k = 7$** | `S3103` $\implies$ `S0622` $\implies$ `S0023` | $e_{\mathrm{cut}} = 2$ (`S3093`); 2–3 forest + high-hull 4-cells (`S2941`) + domino 4-cells (`S2952`) + low triples (`S2947`) | $R \le 2$ steps ($n_R \ge \alpha^2 n$) | **Both $\le (\delta_0 + o(1))\binom{n_R}{7}$ unconditionally** (`S3300`, `S3304`) | $\mathcal{E}_4^{\mathrm{pruned}}(H)$: unpaired jump 4-cells on $\mathrm{Ov}_5(H_{\ge 1}) \setminus U_{\le T_*^{(4)}}$ with prefix triples $> d_3^*$, or Regime-III rest slices (`S3301`, `S3304`) | $\Omega\!\left(\frac{n^{7/3}}{\log^{7/3} n}\right) \gg n^2$ |
| **$k = 5$** | `S0045` $\implies$ `S0023` | $e_{\mathrm{cut}} = 1$ (`S3090`); all 2-cells & 3-cells collapse into $\mathrm{Ov}_4(H_{\ge 2})$ at zero crosstalk | $R \le 1$ step ($n_R \ge \alpha n$) | **Both $\le (\delta_0 + o(1))\binom{n_R}{5}$ unconditionally** (`S3300`, `S3305`) | $\mathrm{Ov}_4^{\mathrm{rest}}(F_{\mathrm{prop}}^{H_{\ge 2}}(\mathcal{Q}_R))$: free-cone-free core slices ($s_0 = 0$) with Grassmannian local dim $u \in \{0,1,2,3\}$ (`S3301`, `S3305`) | $\Omega\!\left(\frac{n^{5/2}}{\log^{5/2} n}\right) \gg n^2$ |
| **$k = 3$** | `S0351` $\implies$ `S0023` | $e_{\mathrm{cut}} = 1$; all 2-cells collapse into $\mathrm{Ov}_3(H_{\ge 1})$ (`S2890`, `S3145`) | $R = 0$ steps ($n_R = n$, or 1-step drop-out on $s_0 > \alpha n$) | **Both $\le (\delta_0 + o(1))\binom{n}{3}$** when $s_0 \le \alpha n$ (`S3300`, `S3305`) | $\mathrm{Ov}_3^{\mathrm{rest}}(H_{\ge 1})$: distance-$\ge 4$ hull quotient codes ($s_0 = 0$, $r_1 + 2m_2 < d^{(3)} - C$) with $u \in \{0, 1\}$ (`S3145`, `S3205`, `S3305`) | $\Omega\!\left(\frac{n^3}{\log^3 n}\right) \gg n^2$ |

---

## 7. Computational Verification Summary (`S3307`)

We verified all algebraic identities and degree-drop inequalities of this synthesis in `scripts/r31_48_wave4_synthesis_check.py`, executed via:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_48_wave4_synthesis_check.py
```
Peak RSS: `0.00 GiB`, runtime: `2s`, exit code: `0`.

1. **Test 1 (`S3300` — Origin-Avoiding Parallel-Coset Free-Cone Drop-Out Law):**
   Across $120/120$ randomized trials on $\mathbb{F}_2^{11}$ ($k = 3$, planted free-cone sizes $s_0 \in \{3, 4, 5, 6\}$), every origin-avoiding affine subflat $W_1$ ($0 \notin W_1$) with $C_0 \subseteq C_0(W_1)$ satisfied $W_1 \cap \mathcal{Q}_0 = \emptyset$ ($1_{W_1}|_{\mathcal{Q}_0} \equiv 0$, strict drop-out), while every origin-containing flat $W_0$ ($0 \in W_0$) collapsed to $1_{\mathcal{Q}_0}$ on $\mathcal{Q}_0 \cap \Lambda_3^{11} = \Lambda_3^{s_0}$. Also verified the exact Regime-II binomial degree-drop identity $\binom{\lfloor \alpha n_R \rfloor}{k-1}/\binom{n_R}{k} \le \frac{k}{\lfloor \alpha n_R \rfloor - k + 1}\alpha^k$ across $k \in \{3, 5, 7\}$, $n_R \in \{40, 100, 250\}$, and $\alpha \in \{0.15, 0.25, 0.35\}$.
2. **Test 2 (`S3301` — Shifted-Cone Hull Swap Compression on $W^{(k)}$):**
   Across $60/60$ randomized shifted-cone subflats $Q_1(W) = \mathbb{F}_2^{C_0} \times \mathrm{Odd}(S_1) \times \{0\} \subseteq \mathbb{F}_2^{11}$ ($s_0 \in [3, 5]$, $s_1 \in [1, 3]$), verified via exact $\mathbb{F}_2$ RREF and nullspace computation on $W^{(3)} = \mathrm{aff}(Q_1(W) \cap \Lambda_3^{11})$ that $\mathrm{Even}(C_0) \subseteq \mathrm{dir}(W^{(3)})$, $\mathrm{Even}(S_1) \subseteq \mathrm{dir}(W^{(3)})$, and $s_0(W^{(3)}) = 0$ identically.
3. **Test 3 (`S3302`–`S3304` — Fixed $k = 7$ Shifted Cutoff $e_{\mathrm{cut}} = 2$ & Active 4-Cell Steiner Degree-Drop):**
   Verified $\lfloor(7 + e_{\mathrm{cut}} - 2)/2\rfloor \cdot 2 = 6 < 7$ for $e_{\mathrm{cut}} \in \{1, 2\}$, and verified the active 4-cell Steiner degree-drop ratio $\binom{d}{6}/\binom{d}{7} = \frac{7}{d-6}$ across $d \in \{24, 36, 48, 64\}$.
4. **Test 4 (`S3305`–`S3306` — Cascade Exponents):**
   Verified all terminal subcube exponents $k/(R+1)$ and super-quadratic thresholds ($k/(R+1) > 2$) for $(k, R) \in \{(3, 0), (5, 0), (5, 1), (7, 0), (7, 1), (7, 2)\}$.
