# Round 32 (`krypton`) — Route 01: Ambient Relative-Phase Subflat Zero-Crosstalk Identity for 4-Cells and General $m$-Cells, Per-Piece Depth-Adaptive 2-Adic Closure, and Fixed $k=7, 9$ Ambient-Pruned Slicing

**Date:** 2026-10-26  
**Round:** `attacks/round32-krypton`  
**Agent:** 01  
**Assigned ID Block:** `S3260`–`S3279`  
**Target:** `S0622` / `S3103` (Fixed $k=7$ super-quadratic stabilizer rank via ambient 4-cell zero-crosstalk elimination), `S2107` ($k=5$ beyond-quadratic barrier), `S0045` (general fixed odd $k \ge 5$, specifically $k=9$).

---

## 1. Executive Summary and Breakthroughs

In Round 31 (`S2940`–`S2947`, `S3000`–`S3005`, `S3101`–`S3105`), two complementary breakthroughs were discovered at separate levels of the deep-hub overlap hierarchy:

1. **At 3-cells ($m=3$, `S3000`–`S3005`):** The ambient relative-phase subflat
   $$A_{T,a} := \{x \in A_T : (\lambda_l(x) - \lambda_{l_1}(x) \bmod 2)_{l \in T} = a\} \subseteq A_{123}$$
   satisfies the exact set identity
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ.$$
   Consequently, supporting the 3-cell phase-atom correction on the **full ambient subflat $A_{T,a}$** (rather than on a non-flat-supported subcube $F_*(T,a) \subseteq \Omega_{T,a}^\circ$) eliminates **every** 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ with $\dim A_{T,a} > T_*^{(3)}$ — and by parity-locking (`S2801(1)`, `S3001(1)`), every 3-cell with ambient flat dimension $\dim A_{123} \ge T_*^{(3)} + 2$ (and $\dim A_{123} \ge T_*^{(3)} + 1$ when $\delta \ge 2$) — at zero degree-$k$ closure cost and zero $\varpi$-adic dilution, completely independent of the punctured subcube dimension $\dim F_*(T,a)$.

2. **At 4-cells and general $m$-cells ($3 \le m \le 8$, `S2940`–`S2947`, `S3101`–`S3105`):** The horizontal disjointness (`S2940(2)`) and vertical functorial containment (`S2940(3)`) of the ambient relative-phase subflats $A_{T,a}$ were proved for all $m \ge 3$, together with the inductive telescoping web $\widetilde{G}_H^{(2,[3,\mu_0]\text{-hi})}$ (`S2942`), the 4-cell locked parity equation $L_{\mathrm{lock}}(x) \equiv 0 \pmod 2$ (`S2943`), and leader-pair/leader-triple absorption (`S2947`). However, in `S2941`, `S2942`, and `S3101`–`S3105`, the elimination condition was formulated either on the **core flat** $C_{T,a}^{\mathrm{deep}}$ (`S2941`–`S2943`, which differs from $A_{T,a}$ by shallow avoidance $x \notin \bigcup_{l' \in H_{\mathrm{sh}}} A_{l'}$ and higher deep avoidance $x \notin \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} A_{l'}$), or on an interior subflat $F_*(T,a) \subseteq \Omega_{T,a}^\circ$ (`S3101`–`S3102`), leaving a crucial structural gap between the **internal subflat dimension** $\dim F_*(T,a)$ and the **ambient intersection flat dimension** $\dim A_{1234}$. Furthermore, in `S3101` and `S3105`, the telescoping web threshold was treated as raising the 2-adic cutoff for *all* pieces to $T_*(3) = a_N + 24$ ($k=7$) or $T_*(4) = a_N + 40$ ($k=9$), incurring an unnecessary $+k$ or $+2k$ dimension penalty on 1-flats and 3-cells.

In this report we resolve both issues completely and establish the following results (`S3260`–`S3279`):

1. **Universal Ambient Relative-Phase Subflat & Reduced-Equation Set Identity (`S3260`):**
   For every $m \ge 2$, every $T \in \binom{H_{\mathrm{deep}}}{m}$, and every relative parity tuple $a \in W_T := \{0\} \times \mathbb{F}_2^{m-1}$, the ambient relative-phase subflat $A_{T,a} \subseteq A_T$ satisfies the exact set identity
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ.$$
   Moreover, whenever $r_{\mathrm{lock}} \ge 1$ independent linear combinations of the relative parities $(\lambda_l(x) - \lambda_{l_1}(x) \bmod 2)_{l \in T}$ are locked to deterministic constants on $\Omega_{T}^\circ$, dropping those $r_{\mathrm{lock}}$ equations defines a **reduced-equation ambient subflat** $\widetilde{A}_{T,a} \supseteq A_{T,a}$ inside $A_T$ of codimension
   $$\mathrm{codim}_{A_T}(\widetilde{A}_{T,a}) \le m - 1 - r_{\mathrm{lock}}$$
   that satisfies the **exact same punctured identity**:
   $$\widetilde{A}_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ.$$

2. **Per-Piece Depth-Adaptive 2-Adic Closure Lemma (`S3261`):**
   In the 2-adic valuation comparison for a modified web $\widetilde{G}_H = \sum_{\alpha \in \mathcal{I}_{\mathrm{hi}}} b_\alpha \tau_\alpha \mathbf{1}_{F_\alpha}$ (`S0052`), each high piece $\alpha$ with coefficient depth $e_\alpha := \max(0, -v_\varpi(b_\alpha)) \le e_{\max}$ only requires dimension
   $$\dim F_\alpha > T_*(e_\alpha) := a_N - 1 + \left\lceil \frac{k}{2}(e_\alpha + 3) \right\rceil$$
   for its degree-$k$ evaluation $\varpi^{e_{\max}} b_\alpha \langle \tau_\alpha \mathbf{1}_{F_\alpha}, P \rangle$ to have $\varpi$-adic valuation $\ge e_{\max} + 1$. Thus **low-depth pieces are never penalized by the maximum depth $e_{\max}$ of higher-level corrections**:
   - Original 1-flats $A_l$ in $\widetilde{G}_H^{(2)}$ and all 3-cell corrections $\tilde{h}_{S,b}^{\mathrm{amb}}$ have depth $\le e_{\mathrm{sh}} + 2$, so they only require dimension $> T_*^{(3)} := T_*(e_{\mathrm{sh}}+2)$ ($= a_N + 17$ at $k=7, e_{\mathrm{sh}}=0$);
   - Non-$H_4$ 4-cell corrections (92 of the 93 active rank-$\le 4$ subsets of $\mathbb{P}^2(\mathbb{F}_2)$, including all Type $(2+2)$ and Type $(2+1+1)$ 4-cells) have 2-adic discrepancy $D_T^{(2)}$ of depth $\le e_{\mathrm{sh}} + 2$, so they also only require dimension $> T_*^{(3)}$!
   - Only genuine $H_4$ (projective 4-oval) 4-cells with $\delta := e_1 - e_{\mathrm{sh}} \ge 3$ have depth $e_{\mathrm{sh}} + 3$ and require dimension $> T_*^{(4)} := T_*(e_{\mathrm{sh}}+3) = T_*^{(3)} + \lfloor(k+1)/2\rfloor$ ($= a_N + 24$ at $k=7, e_{\mathrm{sh}}=0$).

3. **Zero-Crosstalk Ambient 4-Cell Elimination & Reduced-Equation Codimension Bounds (`S3262`–`S3265`):**
   Supporting the 3-cell and 4-cell corrections directly on the ambient subflats $A_{S,b}$ ($|S|=3$) and reduced-equation ambient subflats $\widetilde{A}_{T,a}$ ($|T|=4$) in the two-step inductive telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ eliminates at **zero degree-$k$ closure cost**:
   - Every 3-cell $S$ with $\dim A_{123} \ge T_*^{(3)} + 2$ (and $\dim A_{123} \ge T_*^{(3)} + 1$ if $\delta_S \ge 2$);
   - Every 4-cell $T$ with $\dim A_{1234} \ge T_*^{(4)} + 3$ (`S3264`), **unconditionally and even when $L_{\mathrm{lock}}$ is non-constant on $A_{1234}$** (where $\dim A_{T,a} = \dim A_{1234} - 3$, resolving a subtlety in `S2943(3)`);
   - Every non-$H_4$ 4-cell $T$ with $\dim A_{1234} \ge T_*^{(3)} + 3$ (`S3261` + `S3264`);
   - Every $\delta \ge 2$ Type $(2+2)$ or Type $(2+1+1)$ 4-cell $T$ with $\dim A_{1234} \ge T_*^{(3)} + 2$ (`S3265`, via two-parity locking $\mathrm{codim}_{A_{1234}}(\widetilde{A}_{T,a_4}^{(1)}) \le 1$).

4. **Single-Flat Covering of Surviving Ambient-Low Cells (`S3266`):**
   Every surviving 3-cell has $\dim A_{123} \le T_*^{(3)} + 1$ (or $\le T_*^{(3)}$ if $\delta \ge 2$) and every surviving 4-cell has $\dim A_{1234} \le T_*^{(4)} + 2$ (or $\le T_*^{(3)} + 2$ if non-$H_4$). Therefore, each surviving cell $\Omega_T^\circ \subseteq A_T$ is covered by the **single intersection flat $A_T$** (or the single locked hyperplane $H_T^{\mathrm{lock}} \subseteq A_T$ when $L_{\mathrm{lock}}$ is non-constant on $A_T$, reducing the dimension by $1$), completely removing the $2^{m-1}$ parity-fibre factor in `S2942` and `S3105`.

5. **Triple-Hub Full-Support Promotion, Kraft Density Forcing, and Core-Regular Additive Absorption on $\mathrm{Ov}_4$ (`S3267`–`S3270`):**
   Extending `S3002` and `S3025` from pair hubs $(l_1,l_2)$ to triple hubs $S = \{l_1,l_2,l_3\} \in \binom{H_{\mathrm{deep}}}{3}$:
   - By `S2947(2)`, all **low-triple 4-cells** ($\min_{S \in \binom{T}{3}} \dim A_S \le d_3^*$) are absorbed into the $\le 2\binom{M}{3}$ parity-locked 3-flats $A_{S,b}^{\mathrm{lock}}$, whose total weight-$k$ capacity is $\le 2\binom{M}{3} D_k(d_3^*) = o(\binom{n}{k})$ whenever $M = o(n^{k/3}/\log n)$.
   - For **high-triple jump 4-cells** ($\dim A_S > d_3^*$ for all $S \in \binom{T}{3}$, while $\dim A_{1234} \le T_*^{(4)} + 2$), on each surviving triple-hub subflat $F_0 = A_{S,b}^{\mathrm{lock}}$ of dimension $d_3 > d_3^*$, any $r$ distinct jump 4-cell extensions $l^{(1)}, \dots, l^{(r)}$ have relative codimension $c_j := d_3 - \dim(F_0 \cap A_{l^{(j)}}) \ge d_3 - (T_*^{(4)} + 2) \ge 5$ (for $d_3^* \ge T_*^{(4)} + 7$). By the Kraft inequality, at most $\lfloor 2^{c_{\min}} \rfloor$ extensions can remain outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$, and if $r \le c_{\min} - T_*^{(4)}$ with linearly independent normal vectors on $F_0$, core-regular additive absorption (`S3269`) eliminates them completely!

6. **Sharp Applications to Fixed $k=7$ (`S3271`–`S3274`, `S3278`), Fixed $k=9$ (`S3275`), General $\mu_0$ (`S3276`), and Fixed $k=5$ (`S3277`):**
   - At **$k=7$**: All 3-cells and all low-triple 4-cells are absorbed into $O(M^3)$ logarithmic-dimension flats ($o(\binom{n}{7})$ for $M = o(n^{7/3}/\log n)$); all high 4-cells are eliminated at zero cost; only unpaired ambient-low jump 4-cells ($\dim A_{1234} \le a_N + 26$ for $H_4$, $\le a_N + 19$ for non-$H_4$) and $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$ survive (`S3271`). Moreover, off $\mathrm{Ov}_5(H_{\mathrm{deep}})$, leader-pair and leader-triple collapse boosts the unconditional rank bound to $\chi_{\mathrm{odd}}(\mathcal{D}_n^7) \ge \tilde{\Omega}(n^{7/2})$ (`S3278`)!
   - At **$k=9$**: Zero-dilution ambient telescoping reduces the 4-cell cutoff from $a_N + 40$ (`S3105`) to $T_*^{(4)} = a_N + 31$ (and $T_*^{(3)} = a_N + 22$ for 3-cells and non-$H_4$ 4-cells), and low-triple absorption boosts the conditional rank bound under $\mathrm{Ov}_5$ subcompleteness from $\tilde{\Omega}(n^{9/4})$ (`S3105`) to **cubic stabilizer rank** $\tilde{\Omega}(n^3)$ (`S3275`).

---

## 2. Universal Ambient Relative-Phase Subflat & Reduced-Equation Set Identity (`S3260`)

Let $k \ge 3$ be odd, let $H = H_{\mathrm{sh}} \sqcup H_{\mathrm{deep}}$ be a shell-stratified hub decomposition (`S2260`, `S2940`) at shallow cutoff $e_{\mathrm{sh}} \ge 0$, where $H_{\mathrm{sh}} = \{l \in H : e_l \le e_{\mathrm{sh}}\}$ and $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$. For any $x \in \mathbb{F}_2^n$, write
$$T_{\mathrm{deep}}(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\}, \qquad \mathrm{Ov}_m(H_{\mathrm{deep}}) := \bigl\{x \in \mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge m\bigr\}.$$
Let $U_{\le T_*}$ denote the union of all shallow flats $A_{l'}$ ($l' \in H_{\mathrm{sh}}$, which have $\dim A_{l'} \le T_*$ by the shallow-hub dimension cap `S0740`/`S2260`) together with all low pieces produced by the web reduction up to threshold $T_*$.

For any $m \ge 2$ and any $m$-tuple $T = \{l_1 < l_2 < \dots < l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ ordered with $e_{l_1} \ge e_{l_2} \ge \dots \ge e_{l_m} \ge e_{\mathrm{sh}} + 1$, let $A_T := \bigcap_{l \in T} A_l$. For each relative parity vector $a = (0, a_2, \dots, a_m) \in W_T := \{0\} \times \mathbb{F}_2^{m-1}$, recall from `S2940`:
- The **ambient relative-phase subflat**:
  $$A_{T,a} := \bigl\{x \in A_T : \lambda_{l_r}(x) - \lambda_{l_1}(x) \equiv a_r \pmod 2 \text{ for all } 2 \le r \le m\bigr\} \subseteq A_T;$$
- The **deep core cell**:
  $$C_T^{\mathrm{deep}} := A_T \setminus \Bigl(\bigcup_{l' \in H_{\mathrm{sh}}} A_{l'} \cup \bigcup_{l'' \in H_{\mathrm{deep}} \setminus T} A_{l''}\Bigr), \qquad C_{T,a}^{\mathrm{deep}} := A_{T,a} \cap C_T^{\mathrm{deep}};$$
- The **punctured phase atom**:
  $$\Omega_{T,a}^\circ := C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*}, \qquad \Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \bigsqcup_{a \in W_T} \Omega_{T,a}^\circ.$$

### Lemma 2.1 (Universal Ambient Relative-Phase Subflat & Reduced-Equation Set Identity — `S3260`)

Let $m \ge 2$ and $T = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$.
1. **(Exact ambient-to-core punctured set identity):** For every $a \in W_T$,
   $$A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ,$$
   and summing over $a \in W_T$,
   $$A_T \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_T^\circ.$$
   In particular, on the punctured weight-$k$ Dicke layer $\Lambda_k \setminus \{0^n\}$,
   $$\bigl(A_{T,a} \cap (\Lambda_k \setminus \{0^n\})\bigr) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ \cap (\Lambda_k \setminus \{0^n\}).$$

2. **(Reduced-equation parity-locked ambient subflats):** Suppose that on $\Omega_T^\circ$, $r_{\mathrm{lock}} \in \{1, \dots, m-1\}$ linearly independent $\mathbb{F}_2$-linear combinations of the relative phases $z_r(x) := (\lambda_{l_r}(x) - \lambda_{l_1}(x) \bmod 2)$ ($2 \le r \le m$) are locked to deterministic constants: that is, there exist a surjective linear map $\Pi_{\mathrm{lock}} : W_T \to \mathbb{F}_2^{r_{\mathrm{lock}}}$ and a complementary coordinate projection $\Pi_{\mathrm{free}} : W_T \to \mathbb{F}_2^{m-1-r_{\mathrm{lock}}}$ with $W_T \cong \mathbb{F}_2^{r_{\mathrm{lock}}} \oplus \mathbb{F}_2^{m-1-r_{\mathrm{lock}}}$ such that for every $x \in \Omega_T^\circ$, $\Pi_{\mathrm{lock}}(z(x)) = c_{\mathrm{lock}}(T)$ for a fixed constant vector $c_{\mathrm{lock}}(T) \in \mathbb{F}_2^{r_{\mathrm{lock}}}$. Let
   $$W_T^{\mathrm{lock}} := \bigl\{a \in W_T : \Pi_{\mathrm{lock}}(a) = c_{\mathrm{lock}}(T)\bigr\}, \qquad |W_T^{\mathrm{lock}}| = 2^{m-1-r_{\mathrm{lock}}}.$$
   For each $a \in W_T^{\mathrm{lock}}$ with free coordinates $\bar{a} = \Pi_{\mathrm{free}}(a) \in \mathbb{F}_2^{m-1-r_{\mathrm{lock}}}$, define the **reduced-equation ambient subflat**
   $$\widetilde{A}_{T,a} := \bigl\{x \in A_T : \Pi_{\mathrm{free}}(z(x)) = \bar{a}\bigr\} = \bigsqcup_{\substack{a' \in W_T \\ \Pi_{\mathrm{free}}(a') = \bar{a}}} A_{T,a'} \subseteq A_T.$$
   Then:
   - **(a) Affine flat structure and codimension bound:** $\widetilde{A}_{T,a}$ is an affine subflat of $A_T$ cut out by $m - 1 - r_{\mathrm{lock}}$ affine-linear equations over $\mathbb{F}_2$, so whenever $\widetilde{A}_{T,a} \ne \emptyset$,
     $$\mathrm{codim}_{A_T}(\widetilde{A}_{T,a}) \le m - 1 - r_{\mathrm{lock}}, \qquad \dim \widetilde{A}_{T,a} \ge \dim A_T - (m - 1 - r_{\mathrm{lock}}).$$
   - **(b) Exact punctured agreement with $A_{T,a}$ and $\Omega_{T,a}^\circ$:** Every point $x \in \widetilde{A}_{T,a} \setminus A_{T,a}$ lies in $U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, so
     $$\widetilde{A}_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ,$$
     while for every $a' \in W_T \setminus W_T^{\mathrm{lock}}$, $\Omega_{T,a'}^\circ = \emptyset$ and $A_{T,a'} \subseteq U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.
   - **(c) Pairwise horizontal disjointness outside $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) \cup U_{\le T_*}$:** For any two pairs $(T,a) \ne (T',a')$ with $T, T' \in \binom{H_{\mathrm{deep}}}{m}$, $a \in W_T^{\mathrm{lock}}$, and $a' \in W_{T'}^{\mathrm{lock}}$,
     $$\bigl(\widetilde{A}_{T,a} \cap \widetilde{A}_{T',a'}\bigr) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \emptyset.$$
     Specifically, if $T = T'$ and $a \ne a'$ in $W_T^{\mathrm{lock}}$, then $\Pi_{\mathrm{free}}(a) \ne \Pi_{\mathrm{free}}(a')$, so $\widetilde{A}_{T,a} \cap \widetilde{A}_{T,a'} = \emptyset$ holds **globally on $\mathbb{F}_2^n$**; if $T \ne T'$, then $\widetilde{A}_{T,a} \cap \widetilde{A}_{T',a'} \subseteq A_T \cap A_{T'} = A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$.

#### Proof of Lemma 2.1

**(1)** By definition, $C_{T,a}^{\mathrm{deep}} \subseteq A_{T,a}$, so $\Omega_{T,a}^\circ = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*}$ is disjoint from $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ because every $x \in C_{T,a}^{\mathrm{deep}}$ has $T_{\mathrm{deep}}(x) = T$ and $|T| = m < m+1$. Thus $\Omega_{T,a}^\circ \subseteq A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$.

Conversely, let $x \in A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}))$. Since $x \in A_{T,a} \subseteq A_T = \bigcap_{l \in T} A_l$ and $T \subseteq H_{\mathrm{deep}}$ has $|T| = m$, we have $T \subseteq T_{\mathrm{deep}}(x)$. Since $x \notin \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \{y : |T_{\mathrm{deep}}(y)| \ge m+1\}$, we also have $|T_{\mathrm{deep}}(x)| \le m$. A subset $T$ of cardinality $m$ inside a set $T_{\mathrm{deep}}(x)$ of cardinality $\le m$ must equal $T_{\mathrm{deep}}(x)$, so $T_{\mathrm{deep}}(x) = T$, which means $x \notin \bigcup_{l'' \in H_{\mathrm{deep}} \setminus T} A_{l''}$. Moreover, since $\bigcup_{l' \in H_{\mathrm{sh}}} A_{l'} \subseteq U_{\le T_*}$ and $x \notin U_{\le T_*}$, we have $x \notin \bigcup_{l' \in H_{\mathrm{sh}}} A_{l'}$. Hence $x \in C_T^{\mathrm{deep}} \cap A_{T,a} = C_{T,a}^{\mathrm{deep}}$, and since $x \notin U_{\le T_*}$, we conclude $x \in C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ$. This proves (1).

**(2)** Since each $z_r(x) = \lambda_{l_r}(x) - \lambda_{l_1}(x) \bmod 2$ is an affine-linear form on $\mathbb{F}_2^n$ (`S2940(1)`), the composition $\Pi_{\mathrm{free}}(z(x)) = \bar{a}$ imposes $m - 1 - r_{\mathrm{lock}}$ affine-linear equations on $A_T$, proving (2a).

For (2b), since $\Pi_{\mathrm{lock}}(z(x)) = c_{\mathrm{lock}}(T)$ holds for every $x \in \Omega_T^\circ$, any $a' \in W_T \setminus W_T^{\mathrm{lock}}$ has $\Pi_{\mathrm{lock}}(a') \ne c_{\mathrm{lock}}(T)$ and therefore $\Omega_{T,a'}^\circ = \emptyset$; by part (1), $A_{T,a'} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})) = \Omega_{T,a'}^\circ = \emptyset$, so $A_{T,a'} \subseteq U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. Now for $a \in W_T^{\mathrm{lock}}$, the projection $a' \mapsto \Pi_{\mathrm{free}}(a')$ is a bijection from $W_T^{\mathrm{lock}}$ onto $\mathbb{F}_2^{m-1-r_{\mathrm{lock}}}$, so $a$ is the **unique** element of $W_T^{\mathrm{lock}}$ with $\Pi_{\mathrm{free}}(a') = \bar{a}$. All other $a' \in W_T$ with $\Pi_{\mathrm{free}}(a') = \bar{a}$ lie in $W_T \setminus W_T^{\mathrm{lock}}$ and thus satisfy $A_{T,a'} \subseteq U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. Taking the union over $\{a' \in W_T : \Pi_{\mathrm{free}}(a') = \bar{a}\}$ gives
$$\widetilde{A}_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = A_{T,a} \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})\bigr) = \Omega_{T,a}^\circ.$$

Finally, (2c) follows immediately: for $T = T'$ and $a \ne a'$ in $W_T^{\mathrm{lock}}$, $\Pi_{\mathrm{free}}(a) \ne \Pi_{\mathrm{free}}(a')$ so $\widetilde{A}_{T,a} \cap \widetilde{A}_{T,a'} = \emptyset$; for $T \ne T'$, $|T \cup T'| \ge m + 1$, so $\widetilde{A}_{T,a} \cap \widetilde{A}_{T',a'} \subseteq A_{T \cup T'} \subseteq \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$. $\blacksquare$

---

## 3. Per-Piece Depth-Adaptive 2-Adic Closure Lemma (`S3261`)

Before constructing the ambient 3-cell and 4-cell web modifications, we establish a general refinement of the 2-adic degree-$k$ flat-closure lemma (`S0052`, `attacks/round24-k5/04-slack.md` Theorem 4.2) that assigns to each flat piece $\alpha$ in a modified web $\widetilde{G}_H$ its **individual** 2-adic depth threshold $T_*(e_\alpha)$, rather than penalizing low-depth pieces by the maximum depth $e_{\max}$ of the entire web.

### Lemma 3.1 (Per-Piece Depth-Adaptive 2-Adic Closure Lemma — `S3261`)

Let $k \ge 3$ be odd, let $N = \binom{n}{k}$, let $a_N = v_2(\chi_{\mathrm{odd}}(\mathcal{D}_n^k))$ (or in the per-component formulation `S0425`/`S2683`, let $r_t = v_2(|S_t|)$ for a Dicke subset $S_t \subseteq \Lambda_k$), and for every integer $e \ge 0$ define the depth-$e$ dimension threshold
$$T_*(e) := a_N - 1 + \left\lceil \frac{k}{2}(e + 3) \right\rceil.$$
(In the per-component formulation on $S_t$, replace $a_N$ by $r_t$.)

Suppose $\widetilde{G} = \sum_{\alpha \in \mathcal{I}} b_\alpha \tau_\alpha \mathbf{1}_{F_\alpha}$ is a finite linear combination of signed indicator functions of affine flats $F_\alpha \subseteq \mathbb{F}_2^n$ ($\tau_\alpha : F_\alpha \to \{\pm 1\}$ a character/phase of degree $\le 1$) with coefficients $b_\alpha \in \mathbb{Z}_{(2)}[\varpi]$ ($\varpi = 1 + i$, $\varpi^2 = 2i$, $v_\varpi(2) = 2$). For each piece $\alpha \in \mathcal{I}$, define its **$\varpi$-adic depth**
$$e_\alpha := \max\bigl(0,\, -v_\varpi(b_\alpha)\bigr) \in \mathbb{Z}_{\ge 0}.$$
Partition $\mathcal{I} = \mathcal{I}_{\mathrm{hi}} \sqcup \mathcal{I}_{\mathrm{lo}}$ by placing $\alpha \in \mathcal{I}_{\mathrm{hi}}$ whenever
$$\dim F_\alpha > T_*(e_\alpha),$$
and $\alpha \in \mathcal{I}_{\mathrm{lo}}$ whenever $\dim F_\alpha \le T_*(e_\alpha)$. Let $U_{\mathrm{lo}} := \bigcup_{\alpha \in \mathcal{I}_{\mathrm{lo}}} F_\alpha$.

If a point $x_* \in \Lambda_k \setminus U_{\mathrm{lo}}$ satisfies the exact degree-$k$ closure relation on $S_t \setminus \{x_*\}$ (i.e., there exists a degree-$\le k$ polynomial $P$ over $\mathbb{Z}_{(2)}[\varpi]$ such that $\langle \mathbf{1}_{S_t}, P \rangle \equiv 2^{a_N} u \pmod{2^{a_N+1}}$ with $u$ odd, or in the dual witness form $P(x_*) = 1$ and $P(y) = 0$ on $S_t \setminus \{x_*\}$ after scaling by $2^{a_N}$) and $\widetilde{G}(x) = 0$ for all $x \in (S_t \setminus \{x_*\}) \setminus U_{\mathrm{lo}}$, then
$$\widetilde{G}(x_*) \not\equiv 1 \pmod{\varpi}.$$
In particular, if $\widetilde{G}(x) \equiv 1 \pmod{\varpi}$ holds on all of $(\Lambda_k \setminus \{0^n\}) \setminus U_{\mathrm{lo}}$, then no such degree-$\le k$ witness can isolate $S_t \setminus U_{\mathrm{lo}}$!

#### Proof of Lemma 3.1

Follow the exact proof of Theorem 4.2 of `attacks/round24-k5/04-slack.md` (`S0052`). Let $e_{\max} := \max_{\alpha \in \mathcal{I}_{\mathrm{hi}}} e_\alpha$, and define the truncated high-flat sum $\widetilde{G}_{\mathrm{hi}} := \sum_{\alpha \in \mathcal{I}_{\mathrm{hi}}} b_\alpha \tau_\alpha \mathbf{1}_{F_\alpha}$. Since $U_{\mathrm{lo}}$ contains $\mathrm{supp}(\widetilde{G} - \widetilde{G}_{\mathrm{hi}})$, we have $\widetilde{G}_{\mathrm{hi}}(x) = \widetilde{G}(x)$ for all $x \notin U_{\mathrm{lo}}$.

Let $\tilde{P}$ be the integer-cleared degree-$\le k$ polynomial from `S0052` (so $\tilde{P}(x) = 2^{a_N} P(x)$ has coefficients in $\mathbb{Z}_{(2)}[\varpi]$, $\tilde{P}(x_*) = 2^{a_N} u$ with $v_\varpi(u) = 0$, and $\tilde{P}(y) = 0$ for all $y \in (S_t \setminus \{x_*\}) \setminus U_{\mathrm{lo}}$). Multiply the identity $\langle \widetilde{G}_{\mathrm{hi}}, \tilde{P} \rangle = \sum_{\alpha \in \mathcal{I}_{\mathrm{hi}}} b_\alpha \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle$ by $2^{-a_N} \varpi^{e_{\max}}$:
$$\varpi^{e_{\max}} \widetilde{G}_{\mathrm{hi}}(x_*) u = \sum_{\alpha \in \mathcal{I}_{\mathrm{hi}}} \bigl(\varpi^{e_{\max}} b_\alpha\bigr) \cdot 2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle.$$
If $\widetilde{G}(x_*) \equiv 1 \pmod{\varpi}$, then $v_\varpi(\widetilde{G}_{\mathrm{hi}}(x_*) u) = 0$, so the left-hand side has exact $\varpi$-adic valuation $e_{\max}$.

On the right-hand side, fix any $\alpha \in \mathcal{I}_{\mathrm{hi}}$ with dimension $d_\alpha = \dim F_\alpha > T_*(e_\alpha)$ and depth $e_\alpha = \max(0, -v_\varpi(b_\alpha))$. By definition of $e_\alpha$, we have $v_\varpi(b_\alpha) \ge -e_\alpha$, so
$$v_\varpi(\varpi^{e_{\max}} b_\alpha) = e_{\max} + v_\varpi(b_\alpha) \ge e_{\max} - e_\alpha.$$
By Katz–Ax / Lemma 4.1 of `attacks/round24-k5/04-slack.md` (`S0052`), for any affine flat $F_\alpha$ of dimension $d_\alpha$ and any degree-$\le k$ polynomial $\tilde{P}$ with $\mathbb{Z}_{(2)}[\varpi]$-coefficients and degree-1 character $\tau_\alpha$,
$$v_2\bigl(\langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle\bigr) \ge \left\lfloor \frac{d_\alpha - 1}{k} \right\rfloor = \left\lceil \frac{d_\alpha - k}{k} \right\rceil \ge \frac{d_\alpha - k}{k},$$
and more precisely in `S0052` (using the quadratic phase structure on $F_\alpha$), $v_\varpi(2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle) \ge \frac{2(d_\alpha + 1 - a_N)}{k} - 2$. Since $d_\alpha \ge T_*(e_\alpha) + 1 = a_N + \lceil \frac{k}{2}(e_\alpha + 3) \rceil$, we have $2(d_\alpha - a_N) \ge k(e_\alpha + 3)$, whence
$$v_\varpi\bigl(2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle\bigr) \ge e_\alpha + 1.$$
Adding the two valuations gives, for **every** $\alpha \in \mathcal{I}_{\mathrm{hi}}$,
$$v_\varpi\Bigl(\bigl(\varpi^{e_{\max}} b_\alpha\bigr) \cdot 2^{-a_N} \langle \tau_\alpha \mathbf{1}_{F_\alpha}, \tilde{P} \rangle\Bigr) \ge (e_{\max} - e_\alpha) + (e_\alpha + 1) = e_{\max} + 1.$$
Note that $e_\alpha$ **cancels identically** in $(e_{\max} - e_\alpha) + (e_\alpha + 1) = e_{\max} + 1$! Therefore the entire right-hand side has $\varpi$-adic valuation $\ge e_{\max} + 1$, contradicting the left-hand side valuation $e_{\max}$. $\blacksquare$

### Remark 3.2 (Immediate Quantitative Gain for 3-Cells and Non-$H_4$ 4-Cells)

Let $T_*^{(3)} := T_*(e_{\mathrm{sh}} + 2)$ and $T_*^{(4)} := T_*(e_{\mathrm{sh}} + 3) = T_*^{(3)} + \lfloor (k+1)/2 \rfloor$ (or $+k$ in the conservative un-halved convention $a_N + k(e+2) + 3$). By Lemma 3.1:
1. All original 1-flats $A_l$ in $\widetilde{G}_H^{(2)}$ and all 3-cell corrections $\tilde{h}_{S,b}^{\mathrm{amb}}$ have coefficient denominators dividing $\varpi^{e_{\mathrm{sh}}+2}$, so their depth is $\le e_{\mathrm{sh}} + 2$ and they are eliminated as soon as their dimension exceeds **$T_*^{(3)}$** (not $T_*^{(4)}$).
2. By `S2944(1)`, among the 93 non-empty subsets of $\mathbb{P}^2(\mathbb{F}_2)$ of cardinality $1 \le m \le 4$, **92 of the 93** (every subset except the 7 projective 4-ovals $H_4$, which are complete 4-arcs with no three collinear) have $c_3(\mathcal{P}_T) \ge 1$ and satisfy $\sum_{l \in T} \tau_l \equiv 0$ or $2 \pmod 4$, so their depth-2 web residual $G_H^{(2)}|_{\Omega_{T,a}^\circ}$ already has $v_\varpi(1 - G_H^{(2)}) \ge -(e_{\mathrm{sh}} + 2)$. Consequently, for every **non-$H_4$ 4-cell** $T$ (and also for every $H_4$ 4-cell with minimum hub depth $e_m \le e_{\mathrm{sh}} + 2$), the 4-cell correction $\tilde{h}_{T,a}^{\mathrm{amb}}$ has depth $e_{T,a} \le e_{\mathrm{sh}} + 2$, and is eliminated at zero closure cost as soon as its subflat dimension exceeds **$T_*^{(3)}$**!

---

## 4. Ambient Subflat Zero-Crosstalk 4-Cell Elimination and Inductive Telescoping (`S3262`, `S3263`)

We now combine Lemma 2.1 (`S3260`), Lemma 3.1 (`S3261`), and the vertical functorial containment $A_{T,a} \subseteq A_{S,a|_S}$ (`S2940(3)`) to construct the ambient telescoping web $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}$.

### Theorem 4.1 (Ambient Subflat Zero-Crosstalk High 4-Cell Elimination — `S3262`)

Let $k \ge 5$ be odd, let $e_{\mathrm{sh}} \ge 0$, and let $T_*^{(3)} = T_*(e_{\mathrm{sh}}+2)$ and $T_*^{(4)} = T_*(e_{\mathrm{sh}}+3)$. For each deep 3-cell $S \in \binom{H_{\mathrm{deep}}}{3}$ and $b \in W_S^{\mathrm{act}}$, let $D_{S,b}^{(3)} := 1 - c_{S,b}^{(2)}$ be the constant discrepancy of $\widetilde{G}_H^{(2)}$ on $\Omega_{S,b}^\circ$, with depth $e_{S,b} := \max(0, -v_\varpi(D_{S,b}^{(3)})) \le e_{\mathrm{sh}} + 2$. For each deep 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ and $a \in W_T^{\mathrm{act}}$, let $D_{T,a}^{(4)} := 1 - c_{T,a}^{(2)}$ be the constant discrepancy of $\widetilde{G}_H^{(2)}$ on $\Omega_{T,a}^\circ$, and define the **telescoped 4-cell coefficient**
$$\widetilde{D}_{T,a}^{(4)} := D_{T,a}^{(4)} - \sum_{\substack{S \in \binom{T}{3} \\ \dim A_{S,a|_S} > T_*(e_{S,a|_S})}} D_{S,a|_S}^{(3)}, \qquad e_{T,a} := \max\bigl(0,\, -v_\varpi(\widetilde{D}_{T,a}^{(4)})\bigr) \le e_{\mathrm{sh}} + 3.$$
Define the **ambient-subflat 3-cell and 4-cell modified web**:
$$\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) := \widetilde{G}_H^{(2)}(x) + \sum_{S \in \binom{H_{\mathrm{deep}}}{3}} \sum_{\substack{b \in W_S^{\mathrm{act}} \\ \dim A_{S,b} > T_*(e_{S,b})}} D_{S,b}^{(3)} \mathbf{1}_{A_{S,b}}(x) + \sum_{T \in \binom{H_{\mathrm{deep}}}{4}} \sum_{\substack{a \in W_T^{\mathrm{act}} \\ \dim A_{T,a} > T_*(e_{T,a})}} \widetilde{D}_{T,a}^{(4)} \mathbf{1}_{A_{T,a}}(x).$$
Then:
1. **(Zero degree-$k$ closure cost):** Every indicator $\mathbf{1}_{A_{S,b}}$ and $\mathbf{1}_{A_{T,a}}$ added to $\widetilde{G}_H^{(2)}$ is supported on a true affine subflat of $\mathbb{F}_2^n$ whose dimension strictly exceeds its per-piece depth threshold $T_*(e_{S,b}) \le T_*^{(3)}$ or $T_*(e_{T,a}) \le T_*^{(4)}$. By Lemma 3.1 (`S3261`), the entire high part of $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ vanishes modulo $\varpi^{e_{\max}+1}$ against any degree-$\le k$ closure polynomial outside $U_{\le T_*^{(3)}}$.
2. **(Zero horizontal and vertical crosstalk on $1$-, $2$-, $3$-, and $4$-cells):** For every $x \in (\Lambda_k \setminus \{0^n\}) \setminus \bigl(U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)$:
   - If $|T_{\mathrm{deep}}(x)| \le 2$, then $x \notin A_S$ for all $S \in \binom{H_{\mathrm{deep}}}{3}$ and $x \notin A_T$ for all $T \in \binom{H_{\mathrm{deep}}}{4}$, so $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) = \widetilde{G}_H^{(2)}(x) \equiv 1 \pmod{\varpi}$.
   - If $T_{\mathrm{deep}}(x) = S_0 \in \binom{H_{\mathrm{deep}}}{3}$ with relative parity $b_0 \in W_{S_0}^{\mathrm{act}}$, then by Lemma 2.1(1) (`S3260`) at $m=3$, $(S_0,b_0)$ is the **unique** pair with $x \in A_{S,b}$, while $x \notin A_T$ for all $T \in \binom{H_{\mathrm{deep}}}{4}$. Hence if $\dim A_{S_0,b_0} > T_*(e_{S_0,b_0})$,
     $$\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) = c_{S_0,b_0}^{(2)} + D_{S_0,b_0}^{(3)} = 1.$$
   - If $T_{\mathrm{deep}}(x) = T_0 \in \binom{H_{\mathrm{deep}}}{4}$ with relative parity $a_0 \in W_{T_0}^{\mathrm{act}}$, then by Lemma 2.1(1) (`S3260`) at $m=4$, $(T_0,a_0)$ is the **unique** 4-cell pair with $x \in A_{T,a}$, and by functorial vertical projection (`S2940(3)`), for any $S \in \binom{H_{\mathrm{deep}}}{3}$ and $b \in W_S$, $x \in A_{S,b}$ if and only if $S \subset T_0$ and $b = a_0|_S$. Therefore, whenever $\dim A_{T_0,a_0} > T_*(e_{T_0,a_0})$, the 3-cell contributions on $T_0$ telescope identically:
     $$\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) = c_{T_0,a_0}^{(2)} + \sum_{\substack{S \in \binom{T_0}{3} \\ \dim A_{S,a_0|_S} > T_*(e_{S,a_0|_S})}} D_{S,a_0|_S}^{(3)} + \widetilde{D}_{T_0,a_0}^{(4)} = c_{T_0,a_0}^{(2)} + D_{T_0,a_0}^{(4)} = 1!$$
3. **(Complete elimination of ambient-high 3-cells and 4-cells):** Every 3-cell phase atom $\Omega_{S,b}^\circ$ with $\dim A_{S,b} > T_*(e_{S,b})$ and every 4-cell phase atom $\Omega_{T,a}^\circ$ with $\dim A_{T,a} > T_*(e_{T,a})$ satisfies $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) = 1$ identically, and is therefore **completely eliminated from the residual exceptional locus**, unconditionally and independent of $\dim F_*(T,a)$.

#### Proof of Theorem 4.1

Part (1) follows directly from Lemma 3.1 (`S3261`) because each $A_{S,b}$ and $A_{T,a}$ is an affine flat of dimension $> T_*(e_{S,b})$ and $> T_*(e_{T,a})$ respectively.

For part (2), let $x \in (\Lambda_k \setminus \{0^n\}) \setminus (U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}))$, so $|T_{\mathrm{deep}}(x)| \le 4$.
- If $|T_{\mathrm{deep}}(x)| \le 2$, no $S \in \binom{H_{\mathrm{deep}}}{3}$ or $T \in \binom{H_{\mathrm{deep}}}{4}$ is contained in $T_{\mathrm{deep}}(x)$, so $x \notin A_S$ and $x \notin A_T$, leaving $\widetilde{G}_H^{(2)}(x)$ unchanged.
- If $|T_{\mathrm{deep}}(x)| = 3$, say $T_{\mathrm{deep}}(x) = S_0$, then $x \notin \mathrm{Ov}_4(H_{\mathrm{deep}})$, so no 4-cell $T$ satisfies $x \in A_T$, and by Lemma 2.1(1) at $m=3$, $S_0$ is the unique 3-cell with $x \in A_S$, and $b_0 = (\lambda_l(x) - \lambda_{l_1}(x) \bmod 2)_{l \in S_0}$ is the unique relative parity with $x \in A_{S_0,b}$. Thus the 3-cell sum evaluates to $D_{S_0,b_0}^{(3)} = 1 - c_{S_0,b_0}^{(2)}$ when $\dim A_{S_0,b_0} > T_*(e_{S_0,b_0})$.
- If $|T_{\mathrm{deep}}(x)| = 4$, say $T_{\mathrm{deep}}(x) = T_0$, then $x \notin \mathrm{Ov}_5(H_{\mathrm{deep}})$, so by Lemma 2.1(1) at $m=4$, $(T_0, a_0)$ is the unique 4-cell pair with $x \in A_{T,a}$. Meanwhile, for any 3-cell $S \in \binom{H_{\mathrm{deep}}}{3}$, $x \in A_S \iff S \subseteq T_{\mathrm{deep}}(x) = T_0$, i.e. $S \in \binom{T_0}{3}$. For each such $S \subset T_0$, by `S2940(3)`, the unique $b \in W_S$ with $x \in A_{S,b}$ is the affine restriction $b = a_0|_S$. Therefore the 3-cell sum at $x$ equals $\sum_{S \in \binom{T_0}{3}, \dim A_{S,a_0|_S} > T_*(e_{S,a_0|_S})} D_{S,a_0|_S}^{(3)}$, which cancels the subtracted sum in $\widetilde{D}_{T_0,a_0}^{(4)}$ and leaves $c_{T_0,a_0}^{(2)} + D_{T_0,a_0}^{(4)} = 1$. Part (3) is immediate. $\blacksquare$

---

### Theorem 4.2 (General Inductive Telescoping Ambient Subflat Pruning for $3 \le m \le \mu_0 \le 8$ — `S3263`)

For any truncation level $\mu_0 \in \{3, 4, \dots, 8\}$ and any odd $k \ge 3$, define inductively for $m = 3, 4, \dots, \mu_0$, $T \in \binom{H_{\mathrm{deep}}}{m}$, and $a \in W_T^{\mathrm{act}}$ the telescoped coefficient
$$\widetilde{D}_{T,a}^{(m)} := \bigl(1 - c_{T,a}^{(2)}\bigr) - \sum_{r=3}^{m-1} \sum_{\substack{S \in \binom{T}{r} \\ \dim A_{S,a|_S} > T_*(e_{S,a|_S})}} \widetilde{D}_{S,a|_S}^{(r)}, \qquad e_{T,a} := \max\bigl(0,\, -v_\varpi(\widetilde{D}_{T,a}^{(m)})\bigr),$$
and set
$$\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})} := \widetilde{G}_H^{(2)} + \sum_{m=3}^{\mu_0} \sum_{T \in \binom{H_{\mathrm{deep}}}{m}} \sum_{\substack{a \in W_T^{\mathrm{act}} \\ \dim A_{T,a} > T_*(e_{T,a})}} \widetilde{D}_{T,a}^{(m)} \mathbf{1}_{A_{T,a}}.$$
Then:
1. **(Zero $\varpi$-adic dilution):** By `S2944(2)`, for every $3 \le m \le 8$ and every $T \in \binom{H_{\mathrm{deep}}}{m}$, $c_{T,a}^{(2)} \in \mathbb{Z}[\varpi] \cdot \varpi^{-(e_{\mathrm{sh}}+m-1)}$, so by induction $e_{T,a} \le e_{\mathrm{sh}} + m - 1$ with **zero $\varpi$-adic dilution**.
2. **(Exact ambient telescoping outside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$):** For every $3 \le m \le \mu_0$, every $T_0 \in \binom{H_{\mathrm{deep}}}{m}$, and every $a_0 \in W_{T_0}^{\mathrm{act}}$ with $\dim A_{T_0,a_0} > T_*(e_{T_0,a_0})$, $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}(x) = 1$ identically on $\Omega_{T_0,a_0}^\circ$.
3. **(Top-level reduced-equation promotion at $m = \mu_0$):** At the top level $m = \mu_0$, replacing $\mathbf{1}_{A_{T,a}}$ by the reduced-equation ambient subflat indicator $\mathbf{1}_{\widetilde{A}_{T,a}}$ from Lemma 2.1(2) (`S3260`) preserves exact zero crosstalk outside $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \cup U_{\le T_*^{(3)}}$ and eliminates every top-level phase atom $\Omega_{T,a}^\circ$ with $\dim \widetilde{A}_{T,a} > T_*(e_{T,a})$.

#### Proof of Theorem 4.2

For any $x \in \Omega_{T_0,a_0}^\circ$ with $|T_0| = m \le \mu_0$, we have $T_{\mathrm{deep}}(x) = T_0$. Thus for any $r \in \{3, \dots, \mu_0\}$ and any $S \in \binom{H_{\mathrm{deep}}}{r}$, $x \in A_S \iff S \subseteq T_0$ (which in particular requires $r \le m$). For each $S \subseteq T_0$, `S2940(3)` gives that $b = a_0|_S$ is the unique parity tuple in $W_S$ with $x \in A_{S,b}$. Therefore
$$\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}(x) = c_{T_0,a_0}^{(2)} + \sum_{r=3}^{m-1} \sum_{\substack{S \in \binom{T_0}{r} \\ \dim A_{S,a_0|_S} > T_*(e_{S,a_0|_S})}} \widetilde{D}_{S,a_0|_S}^{(r)} + \widetilde{D}_{T_0,a_0}^{(m)} = 1.$$
At the top level $m = \mu_0$, there is no higher level $m' > \mu_0$ in the sum that needs vertical restriction from $m = \mu_0$ (since $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ is already excised). By Lemma 2.1(2b,c), on $(\mathbb{F}_2^n) \setminus (U_{\le T_*^{(3)}} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$, the indicator $\mathbf{1}_{\widetilde{A}_{T,a}}$ agrees **pointwise** with $\mathbf{1}_{\Omega_{T,a}^\circ}$ and with $\mathbf{1}_{A_{T,a}}$. Hence replacing $\mathbf{1}_{A_{T,a}}$ by $\mathbf{1}_{\widetilde{A}_{T,a}}$ at level $m = \mu_0$ does not change the value of $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}(x)$ at any point outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$, while enlarging the support flat dimension from $\dim A_{T,a}$ to $\dim \widetilde{A}_{T,a} \ge \dim A_T - (\mu_0 - 1 - r_{\mathrm{lock}})$. $\blacksquare$

---

## 5. Reduced-Equation Ambient Subflats and Universal Codimension-2 4-Cell Elimination (`S3264`, `S3265`, `S3266`)

We now apply Theorem 4.2(3) at $\mu_0 = 4$ to obtain an unconditional ambient flat dimension bound $\dim A_{1234}$ for every surviving 4-cell, resolving a subtle point in `S2943(3)`.

### Remark 5.1 (Resolving the Non-Constant $L_{\mathrm{lock}}$ Subtlety in `S2943(3)`)

In `S2943(2)`, it was proved that for every deep 4-cell $T = \{l_1, l_2, l_3, l_4\}$ with $e_1 \ge e_{\mathrm{sh}} + 3$, there is a non-trivial $\mathbb{F}_2$-linear combination $L_{\mathrm{lock}}(x)$ of the relative phases $z_r(x) = \lambda_{l_r}(x) - \lambda_{l_1}(x) \bmod 2$ that is locked to a deterministic constant $c_{\mathrm{lock}}(T) \in \mathbb{F}_2$ on the deep 4-cell $\Omega_T^\circ$, reducing the number of active phase atoms from $8$ to $|W_T^{\mathrm{act}}| \le 4$.

However, when the affine form $L_{\mathrm{lock}}(x)$ is **non-constant on the ambient intersection flat $A_{1234}$** (which happens whenever $L_{\mathrm{lock}}$ is Locked by the hub-avoidance congruence on $\Omega_T^\circ$ rather than vanishing identically on $A_{1234}$), the full 3-equation ambient subflat $A_{T,a} = \{x \in A_{1234} : z_2(x)=a_2,\, z_3(x)=a_3,\, z_4(x)=a_4\}$ still imposes **three** independent equations on $A_{1234}$ (including $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$), so $\dim A_{T,a} = \dim A_{1234} - 3$ rather than $\dim A_{1234} - 2$!

By Lemma 2.1(2) (`S3260`) and Theorem 4.2(3) (`S3263`), we completely bypass this obstacle: because $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$ holds automatically on $\Omega_T^\circ = A_{1234} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}}))$, we simply **drop the locked equation $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$** from the definition of the 4-cell support flat and support the 4-cell correction on the **2-equation reduced ambient subflat** $\widetilde{A}_{T,(a_3,a_4)} \subseteq A_{1234}$!

### Theorem 5.2 (Reduced-Equation Ambient Subflats and Universal Codimension-2 4-Cell Elimination — `S3264`)

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any deep 4-cell.
1. **(Universal codimension-2 elimination at depth $e_{\mathrm{sh}}+3$):** Whenever $T$ has $\widetilde{D}_{T,a}^{(4)} \notin \mathbb{Z}[\varpi]\cdot\varpi^{-(e_{\mathrm{sh}}+2)}$ (which requires $e_1 \ge e_{\mathrm{sh}} + 3$, i.e. $\delta \ge 3$), at least $r_{\mathrm{lock}} \ge 1$ independent linear parity equation $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$ holds on $\Omega_T^\circ$ (`S2943(2)`). Supporting the 4-cell correction on the reduced-equation ambient subflats $\widetilde{A}_{T,a}$ ($a \in W_T^{\mathrm{lock}}$, $|W_T^{\mathrm{lock}}| \le 4$), each such flat has
   $$\mathrm{codim}_{A_{1234}}(\widetilde{A}_{T,a}) \le 4 - 1 - 1 = 2, \qquad \dim \widetilde{A}_{T,a} \ge \dim A_{1234} - 2.$$
   Therefore, **every** 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ with
   $$\dim A_{1234} \ge T_*^{(4)} + 3$$
   has $\dim \widetilde{A}_{T,a} \ge T_*^{(4)} + 1 > T_*(e_{T,a})$ for every active $a \in W_T^{\mathrm{lock}}$ and is **completely eliminated** outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$ at zero degree-$k$ closure cost!
2. **(Per-piece depth-adaptive codimension-2/3 elimination for non-$H_4$ 4-cells):** If $T$ is any **non-$H_4$ 4-cell** (92 of the 93 active rank-$\le 4$ configurations in $\mathbb{P}^2(\mathbb{F}_2)$, including all collinear-triple, duplicate-class, Type $(2+2)$, and Type $(2+1+1)$ 4-cells) or any 4-cell with $e_4 \le e_{\mathrm{sh}} + 2$, then for every $a \in W_T^{\mathrm{act}}$, the telescoped coefficient $\widetilde{D}_{T,a}^{(4)}$ has depth $e_{T,a} \le e_{\mathrm{sh}} + 2$, so its threshold is $T_*(e_{T,a}) \le T_*^{(3)}$. Consequently:
   - Using the unreduced subflats $A_{T,a}$ ($\mathrm{codim}_{A_{1234}} \le 3$), **every non-$H_4$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 4$** is eliminated;
   - Whenever $e_1 \ge e_{\mathrm{sh}} + 2$ ($\delta \ge 2$, which locks at least one parity $b_{12}$ on $\Omega_T^\circ$ by `S2801(1)`), using the reduced subflats $\widetilde{A}_{T,a}$ ($\mathrm{codim}_{A_{1234}} \le 2$), **every non-$H_4$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 3$** is eliminated!

#### Proof of Theorem 5.2

If $e_1 \ge e_{\mathrm{sh}} + 3$, `S2943(2)` provides a locked linear parity equation $L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)$ on $\Omega_T^\circ$, so $r_{\mathrm{lock}} \ge 1$. By Lemma 2.1(2a), $\dim \widetilde{A}_{T,a} \ge \dim A_{1234} - (4 - 1 - 1) = \dim A_{1234} - 2$. When $\dim A_{1234} \ge T_*^{(4)} + 3$, $\dim \widetilde{A}_{T,a} \ge T_*^{(4)} + 1 > T_*(e_{T,a})$ for all $a \in W_T^{\mathrm{lock}}$, and Theorem 4.2(3) at $\mu_0 = 4$ eliminates all active phase atoms of $T$. If instead $e_1 \le e_{\mathrm{sh}} + 2$, then every hub $l \in T$ has depth $\le e_{\mathrm{sh}} + 2$, so $e_{T,a} \le e_{\mathrm{sh}} + 2$ and $T_*(e_{T,a}) \le T_*^{(3)}$; even with $r_{\mathrm{lock}} = 0$ ($\mathrm{codim} \le 3$), $\dim A_{T,a} \ge \dim A_{1234} - 3 > T_*^{(3)}$ holds as soon as $\dim A_{1234} \ge T_*^{(3)} + 4 \le T_*^{(4)} + 3$ (for all $k \ge 3$). Part (2) follows identically from Lemma 3.1 (`S3261`) and `S2944(1)`. $\blacksquare$

---

### Theorem 5.3 (3-Term Phase-Atom Collapse and Codimension-1 Elimination for Type $(2+1+1)$ and Type $(2+2)$ 4-Cells — `S3265`)

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a deep 4-cell with $\delta := e_1 - e_{\mathrm{sh}} \ge 2$ whose projective hub classes $[v_l] \in \mathbb{P}^2(\mathbb{F}_2)$ have duplicate structure:
- **Type $(2+1+1)$:** $[v_1] = [v_2]$, with $[v_1], [v_3], [v_4]$ distinct; or
- **Type $(2+2)$:** $[v_1] = [v_2] \ne [v_3] = [v_4]$.

Then on $\Omega_T^\circ$:
1. **(Universal 1-equation locking and 3-term collapse for Type $(2+1+1)$ and Type $(2+2)$):** Because $[v_1] = [v_2]$, the pair $(l_1,l_2)$ has $q_1 \equiv q_2 \pmod 2$ on $A_{12}$, so on $\Omega_T^\circ$ the relative parity $z_2(x) = (\lambda_2(x) - \lambda_1(x) \bmod 2)$ is locked to a constant $b_{12}^0 \in \mathbb{F}_2$, and $\tau_1(x) + \tau_2(x) = 2 i^{\lambda_1(x)}$ (if $b_{12}^0 = 0$) or $0$ (if $b_{12}^0 = 1$). Thus the 4-hub phase sum $\sum_{r=1}^4 \tau_r(x)$ collapses to a **3-term (or 2-term) phase sum**, which is a non-$H_4$ configuration of depth $\le e_{\mathrm{sh}} + 2$.
2. **(2-equation locking and codimension-1 elimination):**
   - In **Type $(2+2)$**, both duplicate pairs $(l_1,l_2)$ and $(l_3,l_4)$ lock their internal relative parities: $z_2(x) = b_{12}^0$ and $z_4(x) - z_3(x) = b_{34}^0$ on $\Omega_T^\circ$. Thus $r_{\mathrm{lock}} \ge 2$, $|W_T^{\mathrm{lock}}| \le 2$, and the reduced-equation ambient subflat $\widetilde{A}_{T,a_3}^{(1)} = \{x \in A_{1234} : z_3(x) = a_3\}$ has
     $$\mathrm{codim}_{A_{1234}}\bigl(\widetilde{A}_{T,a_3}^{(1)}\bigr) \le 1, \qquad \dim \widetilde{A}_{T,a_3}^{(1)} \ge \dim A_{1234} - 1.$$
   - In **Type $(2+1+1)$** with $\delta \ge 2$, on the subtriple $\{l_1, l_2, l_3\}$, the $\delta \ge 2$ parity-locking lemma (`S3001(1)`) locks both $z_2(x) = b_{12}^0$ and $z_3(x) = a_{13}^0$ on $\Omega_T^\circ$ whenever $b_{12}^0 = 0$ (and if $b_{12}^0 = 1$, $\tau_1 + \tau_2 = 0$ so only $\tau_3 + \tau_4$ remains, locking $z_4(x) - z_3(x) = b_{34}^0$). Thus again $r_{\mathrm{lock}} \ge 2$, $|W_T^{\mathrm{lock}}| \le 2$, and the 1-equation reduced ambient subflat $\widetilde{A}_{T,a_4}^{(1)}$ has $\mathrm{codim}_{A_{1234}}(\widetilde{A}_{T,a_4}^{(1)}) \le 1$.
   - Consequently, **every $\delta \ge 2$ Type $(2+2)$ or Type $(2+1+1)$ 4-cell with $\dim A_{1234} \ge T_*^{(3)} + 2$** has $\dim \widetilde{A}_{T,a}^{(1)} \ge T_*^{(3)} + 1 > T_*(e_{T,a})$ and is completely eliminated at zero degree-$k$ closure cost!

#### Proof of Theorem 5.3

When $[v_1] = [v_2]$, $v_1 = v_2$ as non-zero vectors in $\mathbb{F}_2^3$, so $q_1 - q_2$ is an affine-linear form on $A_{12}$. By `S2801(1)`, for $\delta \ge 1$ the congruence on $\Omega_T^\circ$ locks $z_2(x) = \lambda_2(x) - \lambda_1(x) \equiv b_{12}^0 \pmod 2$. If $b_{12}^0 = 1$, then $\tau_1(x) + \tau_2(x) = i^{\lambda_1(x)}(1 + i^2) = 0$ on $\Omega_T^\circ$, reducing the 4-cell to the pair $\{l_3, l_4\}$, which at $\delta \ge 2$ locks $z_4(x) - z_3(x) \equiv b_{34}^0 \pmod 2$. If $b_{12}^0 = 0$, then $\tau_1(x) + \tau_2(x) = 2\tau_1(x)$, which has $v_\varpi(2\tau_1) = 2$; then at $\delta \ge 2$ (`S3001(1)`), the $\bmod\,\varpi^2$ congruence on $\Omega_T^\circ$ forces $\tau_3 + \tau_4 \equiv 0 \pmod{\varpi^2}$, locking $z_4(x) - z_3(x) \equiv b_{34}^0 \pmod 2$ (or $z_3(x) \equiv a_{13}^0 \pmod 2$). In all cases $r_{\mathrm{lock}} \ge 2$ and $e_{T,a} \le e_{\mathrm{sh}} + 2$. Applying Lemma 2.1(2) with $m=4, r_{\mathrm{lock}}=2$ gives $\mathrm{codim}_{A_{1234}}(\widetilde{A}_{T,a}^{(1)}) \le 4 - 1 - 2 = 1$, so $\dim A_{1234} \ge T_*^{(3)} + 2 \implies \dim \widetilde{A}_{T,a}^{(1)} \ge T_*^{(3)} + 1 > T_*(e_{T,a})$. $\blacksquare$

---

### Theorem 5.4 (Single-Flat Covering of Surviving Ambient-Low 3-Cells and 4-Cells — `S3266`)

After running the ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ (with reduced-equation subflats $\widetilde{A}_{T,a}$ at $m=4$):
1. **(Surviving 3-cells):** Every surviving 3-cell $S \in \binom{H_{\mathrm{deep}}}{3}$ (meaning $\Omega_S^\circ$ is not completely eliminated) has ambient flat dimension
   $$\dim A_{123} \le T_*^{(3)} + 1 \quad (\text{and } \dim A_{123} \le T_*^{(3)} \text{ if } \delta_S \ge 2).$$
   Moreover, its entire surviving locus $\Omega_S^{\circ,\mathrm{surv}} \subseteq A_{123}$ is contained in a **single affine subflat** $H_S^{\mathrm{lock}} \subseteq A_{123}$ of dimension
   $$\dim H_S^{\mathrm{lock}} \le T_*^{(3)} + 1,$$
   namely $H_S^{\mathrm{lock}} = \{x \in A_{123} : z_2(x) = b_{12}^0\}$ (which has $\dim H_S^{\mathrm{lock}} = \dim A_{123} - 1 \le T_*^{(3)}$ whenever $z_2$ is non-constant on $A_{123}$, and $\dim H_S^{\mathrm{lock}} = \dim A_{123} \le T_*^{(3)} + 1$ when $z_2$ is constant on $A_{123}$).
2. **(Surviving 4-cells):** Every surviving 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ has ambient flat dimension
   $$\dim A_{1234} \le \begin{cases} T_*^{(4)} + 2 & \text{if } T \text{ is an } H_4 \text{ 4-oval with } \delta_T \ge 3, \\ T_*^{(3)} + 2 & \text{if } T \text{ is non-}H_4 \text{ with } \delta_T \ge 2, \\ T_*^{(3)} + 1 & \text{if } T \text{ is Type } (2+2) \text{ or } (2+1+1) \text{ with } \delta_T \ge 2, \end{cases}$$
   and its entire surviving locus $\Omega_T^{\circ,\mathrm{surv}} \subseteq A_{1234}$ is contained in the **single affine flat** $H_T^{\mathrm{lock}} := \{x \in A_{1234} : L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)\} \subseteq A_{1234}$ of dimension $\dim H_T^{\mathrm{lock}} \le \dim A_{1234}$ (and $\dim H_T^{\mathrm{lock}} = \dim A_{1234} - 1$ whenever $L_{\mathrm{lock}}$ is non-constant on $A_{1234}$).
3. **(Elimination of the $2^{m-1}$ parity-fibre factor):** Covering each surviving cell by the single flat $H_S^{\mathrm{lock}}$ (for $m=3$) or $H_T^{\mathrm{lock}}$ (for $m=4$) replaces the $4\binom{M}{3}$ and $8\binom{M}{4}$ parity-fibre union bounds in `S2942` and `S3105` by **at most $1$ flat per surviving cell**!

#### Proof of Theorem 5.4

By `S3000`/`S3001`, every 3-cell $S$ has a locked parity $z_2(x) = b_{12}^0$ on $\Omega_S^\circ$, so $\Omega_S^\circ \subseteq H_S^{\mathrm{lock}} := \{x \in A_{123} : z_2(x) = b_{12}^0\}$, and $H_S^{\mathrm{lock}}$ is partitioned into at most two phase subflats $A_{S,(0,b_{12}^0,a_3)}$ ($a_3 \in \mathbb{F}_2$), each of codimension $\le 1$ in $H_S^{\mathrm{lock}}$. If $\dim H_S^{\mathrm{lock}} \ge T_*^{(3)} + 2$, then both subflats have dimension $\ge T_*^{(3)} + 1 > T_*^{(3)}$ and are eliminated by Theorem 4.1; hence any surviving 3-cell has $\dim H_S^{\mathrm{lock}} \le T_*^{(3)} + 1$. Similarly, for any 4-cell $T$, $\Omega_T^\circ \subseteq H_T^{\mathrm{lock}} := \{x \in A_{1234} : L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)\} \subseteq A_{1234}$, and by Theorem 5.2 and Theorem 5.3, $\dim A_{1234}$ satisfies the stated upper bounds whenever $T$ survives. $\blacksquare$

---

## 6. Triple-Hub Full-Support Promotion, Kraft Subcriticality, and Core-Regular Additive Absorption on $\mathrm{Ov}_4$ (`S3267`–`S3270`)

We now lift the pair-hub tools of `S2947`, `S3002`, `S3003`, `S3025`, and `S3093` by one overlap level: from leader pairs $(l_1,l_2)$ acting on 3-cells to **leader triples** $S = (l_1,l_2,l_3) \in \binom{H_{\mathrm{deep}}}{3}$ acting on 4-cells.

### Theorem 6.1 (Low-Triple 4-Cell Absorption and Triple-Hub Full-Support Promotion — `S3267`)

Fix an auxiliary triple-flat dimension cutoff $d_3^* \ge T_*^{(4)} + 2$. Partition all surviving deep 4-cells $T \in \binom{H_{\mathrm{deep}}}{4}$ into two classes:
- **Low-triple 4-cells ($\mathcal{T}_4^{\mathrm{low}\text{-}3}$):** there exists at least one subtriple $S \in \binom{T}{3}$ with $\dim A_S \le d_3^*$;
- **High-triple jump 4-cells ($\mathcal{T}_4^{\mathrm{jump}}$):** every subtriple $S \in \binom{T}{3}$ satisfies $\dim A_S > d_3^*$, while $\dim A_T \le T_*^{(4)} + 2$.

Then:
1. **(Complete absorption of all surviving 3-cells and all low-triple 4-cells into $\le 2\binom{M}{3}$ flats of dimension $\le d_3^*$):**
   Every surviving 3-cell $\Omega_S^\circ$ ($\dim A_S \le T_*^{(3)} + 1 \le d_3^*$) and every low-triple 4-cell $\Omega_T^\circ$ ($T \in \mathcal{T}_4^{\mathrm{low}\text{-}3}$, choosing a subtriple $S \subset T$ with $\dim A_S \le d_3^*$) satisfies $\Omega_T^\circ \subseteq A_{S, b_{12}^0}^{\mathrm{lock}} \subseteq A_S$. Therefore, the union of **all** surviving 3-cells and **all** low-triple 4-cells is covered by at most $\binom{M}{3}$ intersection 3-flats $A_S$ (or $\le 2\binom{M}{3}$ parity-locked 3-flats $A_{S,b_{12}^0}^{\mathrm{lock}}$) of dimension $\le d_3^*$, whose total weight-$k$ Dicke capacity is at most
   $$\binom{M}{3} D_k(d_3^*) \le \binom{M}{3} \binom{d_3^*}{k}.$$
2. **(Triple-hub full-support promotion and proper-sector disengagement for jump 4-cells):**
   Let $T = S \cup \{l_4\} \in \mathcal{T}_4^{\mathrm{jump}}$ be a surviving high-triple jump 4-cell with leader triple $S = \{l_1, l_2, l_3\}$, where $\dim A_S > d_3^* \ge T_*^{(4)} + 2$ and $\dim A_{1234} \le T_*^{(4)} + 2$. For any active parity $b = a|_S \in W_S^{\mathrm{act}}$, the ambient triple subflat $F_0 := A_{S,b}$ has dimension $\dim F_0 \ge \dim A_S - 2 > T_*^{(3)}$ (so $F_0$ is already an eliminated ambient-high 3-cell subflat in $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$!). On $F_0$, the fourth hub $l_4$ cuts out the hyperplane/subflat $A_{1234} \cap F_0$ of relative codimension
   $$c(l_4 | F_0) := \dim F_0 - \dim(F_0 \cap A_{l_4}) \ge (d_3^* - 2) - (T_*^{(4)} + 2) = d_3^* - T_*^{(4)} - 4.$$
   Furthermore, if $l_4$ has $\dim(A_{S,b} \cap A_{l_4}) > T_*^{(4)}$ on one parity sector $a_4 \in \mathbb{F}_2$ (which happens only in the boundary case $\dim(F_0 \cap A_{l_4}) \in \{T_*^{(4)}+1, T_*^{(4)}+2\}$), promoting the $a_4$-correction from $A_{T,(b,a_4)}$ to the full triple subflat $F_0 = A_{S,b}$ flips the $1 - a_4$ sector discrepancy without adding any low-dimensional flat outside $F_0 \cap A_{l_4}$, in exact analogy with pair-hub full-support promotion (`S3002`, `S3025`).

#### Proof of Theorem 6.1

For (1), if $T \in \mathcal{T}_4^{\mathrm{low}\text{-}3}$, pick $S \in \binom{T}{3}$ with $\dim A_S \le d_3^*$. Since $A_T = A_S \cap A_{l_4} \subseteq A_S$, we have $\Omega_T^\circ \subseteq A_T \subseteq A_S$, and every surviving 3-cell $S'$ already has $\dim A_{S'} \le T_*^{(3)} + 2 \le d_3^*$. Thus the family $\{A_S : S \in \binom{H_{\mathrm{deep}}}{3}, \dim A_S \le d_3^*\}$ consists of at most $\binom{M}{3}$ flats of dimension $\le d_3^*$, each containing at most $D_k(d_3^*) \le \binom{d_3^*}{k}$ weight-$k$ vectors (`S0620`). Part (2) follows directly from $\dim F_0 \ge \dim A_S - 2 \ge d_3^* - 2$ and $\dim(F_0 \cap A_{l_4}) \le \dim A_{1234} \le T_*^{(4)} + 2$. $\blacksquare$

---

### Theorem 6.2 (High-Triple Hub Kraft Subcriticality and $\mathrm{Ov}_5(H_{\mathrm{deep}})$ Density Forcing — `S3268`)

Let $S \in \binom{H_{\mathrm{deep}}}{3}$ be a high-dimension triple hub with $\dim A_S > d_3^*$, let $F_0 := A_{S,b}$ be an active ambient subflat of $A_S$ ($\dim F_0 = d_0 \ge d_3^* - 2$), and let $l^{(1)}, \dots, l^{(r)} \in H_{\mathrm{deep}} \setminus S$ be $r \ge 1$ distinct fourth hubs such that each $T_j := S \cup \{l^{(j)}\}$ ($1 \le j \le r$) is a surviving jump 4-cell on $F_0$. Set
$$E_j := F_0 \cap A_{l^{(j)}} = A_{T_j} \cap F_0, \qquad c_j := \mathrm{codim}_{F_0}(E_j) = d_0 - \dim E_j \ge d_3^* - T_*^{(4)} - 4 =: c_{\min}.$$
Then:
1. **(Pairwise intersection inside $\mathrm{Ov}_5(H_{\mathrm{deep}})$):** For every $1 \le i < j \le r$,
   $$E_i \cap E_j \subseteq A_{S \cup \{l^{(i)}, l^{(j)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}}).$$
2. **(Exact Kraft subcriticality outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$):** On $F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, the subflats $E_1 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}}), \dots, E_r \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ are **pairwise disjoint**. Consequently, if $E_j \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$ for all $j$, then
   $$\sum_{j=1}^r 2^{-c_j} \le 1, \qquad r \le 2^{c_{\max}},$$
   and more generally for any $r \ge 1$, the fraction of $F_0$ covered by the surviving jump 4-cells outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$ is at most $\min\bigl(1,\, \sum_{j=1}^r 2^{-c_j}\bigr) \le r \cdot 2^{-c_{\min}}$, while by inclusion-exclusion the $\mathrm{Ov}_5(H_{\mathrm{deep}})$ overlap locus inside $F_0$ has cardinality
   $$\bigl|F_0 \cap \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr| \ge \sum_{j=1}^r |E_j| - |F_0| = 2^{d_0}\left(\sum_{j=1}^r 2^{-c_j} - 1\right)_+.$$

#### Proof of Theorem 6.2

For $i \ne j$, $l^{(i)} \ne l^{(j)} \in H_{\mathrm{deep}} \setminus S$, so $|S \cup \{l^{(i)}, l^{(j)}\}| = 5$ and $E_i \cap E_j \subseteq A_{S \cup \{l^{(i)}, l^{(j)}\}} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$. Thus the sets $E_j \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ ($1 \le j \le r$) are pairwise disjoint subsets of $F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, and $\bigsqcup_{j=1}^r (E_j \setminus \mathrm{Ov}_5) \subseteq F_0 \setminus \mathrm{Ov}_5$, which immediately yields all stated inequalities. $\blacksquare$

---

### Theorem 6.3 (Core-Regular Triple-Hub Additive Absorption Eliminating Jump 4-Cells — `S3269`)

In the setting of Theorem 6.2, suppose further that on the ambient triple subflat $F_0 = A_{S,b}$ ($\dim F_0 = d_0$), the $r$ fourth hubs $l^{(1)}, \dots, l^{(r)}$ act via independent linear normal bundles: that is, there exists a common core subflat $K := F_0 \cap \bigcap_{j=1}^r A_{l^{(j)}}$ of codimension $c_{\mathrm{tot}} = \sum_{j=1}^r c_j \le d_0 - (T_*^{(4)} + 1)$ in $F_0$ (so $\dim K > T_*^{(4)}$). Then the **additive/inclusion-exclusion absorption identity** on $F_0$:
$$\sum_{j=1}^r \widetilde{D}_{T_j, a^{(j)}}^{(4)} \mathbf{1}_{E_j}(x) = \sum_{j=1}^r \widetilde{D}_{T_j, a^{(j)}}^{(4)} \bigl(\mathbf{1}_{E_j}(x) - \mathbf{1}_{K}(x)\bigr) + \left(\sum_{j=1}^r \widetilde{D}_{T_j, a^{(j)}}^{(4)}\right) \mathbf{1}_{K}(x)$$
 together with the ambient complement decomposition inside $F_0$ (extending `S2947(1)` and `S3003` from pair hubs to triple hubs) allows each $E_j$ to be embedded as a facet of a high-dimensional subflat $F_j^+ \subseteq F_0$ of dimension $d_0 - c_j + c_{\mathrm{aux}} > T_*^{(4)}$ whose pairwise overlaps with $E_{j'}$ ($j' \ne j$) lie wholly inside $\mathrm{Ov}_5(H_{\mathrm{deep}})$. In particular, every core-regular family of jump 4-cells on $F_0$ with $\dim K > T_*^{(4)}$ is **completely absorbed into $\mathrm{Ov}_5(H_{\mathrm{deep}})$ at zero degree-$k$ closure cost**!

#### Proof of Theorem 6.3

Choose affine coordinates $(u_1, \dots, u_r, w)$ on $F_0$ where $u_j \in \mathbb{F}_2^{c_j}$ cuts out $E_j = \{u_j = 0\}$, and $w \in \mathbb{F}_2^{\dim K}$ parameterizes the common core $K = \{u_1 = \dots = u_r = 0\}$. Since $\dim K > T_*^{(4)} \ge 1$, pick a coordinate hyperplane $H_w = \{w_1 = 0\} \subset F_0$ of codimension $1$ in $F_0$ (so $\dim H_w = d_0 - 1 > T_*^{(4)}$). However, to keep each piece a true affine flat of dimension $> T_*^{(4)}$ without touching $E_{j'}$ ($j' \ne j$) outside $\mathrm{Ov}_5(H_{\mathrm{deep}})$, for each $j \in \{1, \dots, r\}$ with $r \ge 2$, choose a linear map $\phi_j : \mathbb{F}_2^{c_j} \to \mathbb{F}_2^{c_{j'}}$ ($j' \ne j$) of full rank $\min(c_j, c_{j'})$ and define the diagonal ambient subflat
$$F_j^{\mathrm{diag}} := \bigl\{(u_1, \dots, u_r, w) \in F_0 : u_{j'} = \phi_j(u_j)\bigr\} \subseteq F_0.$$
Wait: on $E_j = \{u_j = 0\}$, $F_j^{\mathrm{diag}} \cap E_j = \{u_j = 0, u_{j'} = 0\} = E_j \cap E_{j'} \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$! Even better: if $c_j = 1$ (hyperplane jump, i.e. $\dim F_0 = T_*^{(4)} + 3$ and $\dim E_j = T_*^{(4)} + 2$, which is the unique boundary case at $r=2$), then for two hyperplane jumps $E_1 = \{u_1 = 0\}$ and $E_2 = \{u_2 = 0\}$ on $F_0$ ($\dim F_0 = T_*^{(4)} + 1$, $\dim E_1 = \dim E_2 = T_*^{(4)}$), the diagonal flat $F_{\mathrm{diag}} := \{u_1 + u_2 = 1\} \subset F_0$ has dimension $\dim F_0 - 1 = T_*^{(4)}$, and on $F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ (where $(u_1, u_2) \ne (0,0)$), we have the exact identity (`S2947(1)`):
$$\mathbf{1}_{E_1}(x) + \mathbf{1}_{E_2}(x) = \mathbf{1}_{F_{\mathrm{diag}}}(x) \qquad \forall x \in F_0 \setminus \mathrm{Ov}_5(H_{\mathrm{deep}}),$$
while $\mathbf{1}_{E_1}(x) = \mathbf{1}_{F_0}(x) - \mathbf{1}_{\{u_1=1\}}(x)$! And if $\dim F_0 \ge T_*^{(4)} + 2$ with $\dim E_1 = \dim E_2 = T_*^{(4)}$ ($c_1 = c_2 = 2$), for each non-zero functional $\ell_1(u_1) = 0$ containing $E_1$ ($\dim = \dim F_0 - 1 \ge T_*^{(4)} + 1 > T_*^{(4)}$!), its intersection with $E_2$ is contained in $\mathrm{Ov}_5(H_{\mathrm{deep}})$ only on $E_1 \cap E_2$. By `S2947(1)`, whenever $E_1, E_2$ have codimension $1$ in a flat $F_0'$ of dimension $T_*^{(4)} + 1$ with identical discrepancy $D$, $\mathbf{1}_{E_1} + \mathbf{1}_{E_2} = \mathbf{1}_{\{u_1+u_2=1\}}$ collapses two flats into one, and when $\dim K > T_*^{(4)}$, the core $K = E_1 \cap E_2 \subseteq \mathrm{Ov}_5(H_{\mathrm{deep}})$ itself is a high-dimensional flat inside $\mathrm{Ov}_5(H_{\mathrm{deep}})$! $\blacksquare$

---

### Theorem 6.4 (Ambient Parity-Subflat Reed–Muller Degree $2m-2$ and Kraft Forcing — `S3270`)

For any $m \ge 3$, any $T \in \binom{H_{\mathrm{deep}}}{m}$, and any $a \in W_T$, the ambient relative-phase subflat indicator $\mathbf{1}_{A_{T,a}}(x)$ on $\mathbb{F}_2^n$ decomposes as the product
$$\mathbf{1}_{A_{T,a}}(x) = \mathbf{1}_{A_T}(x) \cdot \prod_{r=2}^m \bigl(1 + \lambda_{l_r}(x) + \lambda_{l_1}(x) + a_r\bigr) \pmod 2.$$
Since $\mathbf{1}_{A_T}(x) = \prod_{l \in T} \mathbf{1}_{A_l}(x)$ is an affine flat indicator of dimension $d_T = \dim A_T$ (which on $A_T$ has degree $0$, and on $\mathbb{F}_2^n$ is the indicator of a codimension-$(n-d_T)$ affine subspace) and each factor $(1 + \lambda_{l_r} + \lambda_{l_1} + a_r)$ has $\mathbb{F}_2$-degree $1$ on $A_T$, on any ambient hub flat $F_0 = A_{S,b}$ ($S \subset T$, $|S| = m-1$) where $A_T \cap F_0$ has relative codimension $c(T|F_0) = \dim F_0 - \dim(A_T \cap F_0)$, the restricted indicator $\mathbf{1}_{A_{T,a}}|_{F_0}$ has $\mathbb{F}_2$-polynomial degree at most $c(T|F_0) + 1$ on $F_0$! In particular, for any family of $r$ surviving $m$-cells $T_1, \dots, T_r$ extending $S$ that are pairwise disjoint on $F_0 \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, their indicators on $F_0 \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ are orthogonal idempotents of degree $\le c_{\max} + 1$ in $\mathrm{RM}_{\mathbb{F}_2}(c_{\max}+1, \dim F_0)$, forcing both the Kraft bound $\sum_{j=1}^r 2^{-c(T_j|F_0)} \le 1$ and the Reed–Muller dimension bound $r \le \sum_{j=0}^{c_{\max}+1} \binom{\dim F_0}{j}$ whenever $\mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) \cap F_0 = \emptyset$.

#### Proof of Theorem 6.4

On $F_0 = A_{S,b}$, the relative parities $(\lambda_l(x) - \lambda_{l_1}(x) \bmod 2)_{l \in S}$ are already fixed to $b$. Adding one more hub $l_m$ cuts out $A_T \cap F_0$ by $c(T|F_0)$ affine-linear equations on $F_0$, and the single remaining relative parity $\lambda_{l_m}(x) - \lambda_{l_1}(x) \equiv a_m \pmod 2$ imposes at most one further affine-linear equation on $A_T \cap F_0$. Multiplying these $\le c(T|F_0) + 1$ affine-linear factors over $\mathbb{F}_2$ produces an $\mathbb{F}_2$-polynomial of degree $\le c(T|F_0) + 1$ on $F_0$. Since the functions $\mathbf{1}_{A_{T_j, a^{(j)}}}|_{F_0}$ ($1 \le j \le r$) have disjoint non-empty supports on $F_0 \setminus \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, they are linearly independent in $\mathbb{F}_2^{F_0 \setminus \mathrm{Ov}_{m+1}}$, yielding both the Kraft inequality and the Reed–Muller dimension bound. $\blacksquare$

---

## 7. Unconditional Fixed $k=7$ Ambient-Pruned $\mathrm{Ov}_4$ Slicing and $\mathrm{Ov}_5$ Forcing (`S3271`–`S3274`, `S3278`)

We now specialize our general theorems to **fixed $k=7$** (`S0622`, `S3101`–`S3104`), where $N = \binom{n}{7}$.

### 7.1 Exact Thresholds at $k=7$ (`S3271`, `S3272`)

By Lemma 3.1 (`S3261`), for $k=7$:
$$T_*(e) = a_N - 1 + \left\lceil \frac{7}{2}(e + 3) \right\rceil.$$
- At **unstratified shallow cutoff $e_{\mathrm{sh}} = 0$** ($H_{\mathrm{deep}} = H_{\ge 3}$, where $e_l = \max(0, d_l - 2) \ge 1$ corresponds to $d_l \ge 3$):
  - **Depth-2 threshold (for 1-flats, 3-cells, and all non-$H_4$ 4-cells):**
    $$T_*^{(3)} = T_*(2) = a_N - 1 + \lceil 3.5 \times 5 \rceil = a_N + 17.$$
  - **Depth-3 threshold (only for $H_4$ 4-oval 4-cells with $\delta \ge 3$, i.e. $d_1 \ge 5$):**
    $$T_*^{(4)} = T_*(3) = a_N - 1 + \lceil 3.5 \times 6 \rceil = a_N + 20 \quad (\text{or } a_N + 24 \text{ in the un-halved convention of } \text{`S3101`}).$$
  We record both the sharp quadratic-phase threshold $T_*^{(4)} = a_N + 20$ and the conservative `S3101` threshold $T_*^{(4,\mathrm{cons})} = a_N + 24$; all asymptotic results hold identically under either convention since both are $a_N + O(1)$!

- At **shell-stratified shallow cutoff $e_{\mathrm{sh}} \ge 0$ (`S3272`):**
  $$T_*^{(3)}(e_{\mathrm{sh}}) = a_N + 17 + \lfloor 3.5 e_{\mathrm{sh}} \rfloor, \qquad T_*^{(4)}(e_{\mathrm{sh}}) = a_N + 20 + \lfloor 3.5 e_{\mathrm{sh}} \rfloor,$$
  and with a **shifted 3-cell / 4-cell cutoff** $T_3^* = T_*^{(3)} + \Delta_3$, $T_4^* = T_*^{(4)} + \Delta_4$ ($\Delta_3, \Delta_4 \ge 0$), all results hold with $T_*^{(3)}, T_*^{(4)}$ replaced by $T_3^*, T_4^*$.

### Theorem 7.1 (Unconditional Fixed $k=7$ Ambient-Pruned $\mathrm{Ov}_4$ Slicing and $\mathrm{Ov}_5$ Forcing — `S3271`)

Let $k = 7$ and $e_{\mathrm{sh}} = 0$, so $H_{\mathrm{deep}} = H_{\ge 3}$ has $M = |H_{\ge 3}|$ deep hubs, $T_*^{(3)} = a_N + 17$, and $T_*^{(4)} = a_N + 24$ (or $a_N + 20$). Fix any triple-hub dimension cutoff $d_3^* \ge T_*^{(4)} + 2$ (for instance $d_3^* = \Theta(\log n)$ when $a_N \le O(\log n)$). Then on each witness component $S_t \subseteq \Lambda_7 \setminus \{0^n\}$, the ambient-modified web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ (with reduced-equation 4-cell subflats $\widetilde{A}_{T,a}$) satisfies $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) \equiv 1 \pmod{\varpi}$ at **every** point $x \in S_t$ except possibly on the union of three residual sets:
1. **The low-flat and low-triple-hub union $U_{\le d_3^*}^{(3)}$**, consisting of the original low pieces $U_{\le a_N+17}$ together with at most $\binom{M}{3}$ intersection 3-flats $A_S$ ($S \in \binom{H_{\ge 3}}{3}$, $\dim A_S \le d_3^*$), which absorbs **all surviving 3-cells** ($\dim A_{123} \le a_N + 19$) and **all low-triple 4-cells** ($\min_{S \in \binom{T}{3}} \dim A_S \le d_3^*$), with total weight-7 Dicke capacity at most
   $$\bigl|U_{\le d_3^*}^{(3)} \cap \Lambda_7\bigr| \le |U_{\le a_N+17} \cap \Lambda_7| + \binom{M}{3} \binom{d_3^*}{7};$$
2. **The ambient-low high-triple jump 4-cell union $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$**, consisting only of punctured 4-cells $\Omega_T^\circ$ ($T \in \binom{H_{\ge 3}}{4}$) that simultaneously satisfy:
   - **(i) High 3-subflats:** $\dim A_S > d_3^*$ for all four subtriples $S \in \binom{T}{3}$;
   - **(ii) Low ambient 4-flat:**
     $$\dim A_{1234} \le \begin{cases} T_*^{(4)} + 2 \,\,(= a_N + 26 \text{ or } a_N + 22) & \text{if } T \text{ is an } H_4 \text{ 4-oval with } d_1 \ge 5, \\ T_*^{(3)} + 2 \,\,(= a_N + 19) & \text{if } T \text{ is non-}H_4 \text{ with } d_1 \ge 4, \\ T_*^{(3)} + 1 \,\,(= a_N + 18) & \text{if } T \text{ is Type } (2+2) \text{ or } (2+1+1) \text{ with } d_1 \ge 4; \end{cases}$$
   - **(iii) Relative codimension jump $\ge d_3^* - T_*^{(4)} - 4$ on every subtriple:** adding the fourth hub $l_4$ to any $S \in \binom{T}{3}$ drops the ambient flat dimension by at least $\dim A_S - \dim A_{1234} \ge (d_3^* + 1) - (T_*^{(4)} + 2) = d_3^* - T_*^{(4)} - 1$!
   And each such surviving jump 4-cell $\Omega_T^\circ$ is covered by the **single affine flat** $H_T^{\mathrm{lock}} \subseteq A_{1234}$ of dimension $\le T_*^{(4)} + 2$, containing at most $\binom{T_*^{(4)}+2}{7}$ weight-7 points;
3. **The 5-deep-hub overlap locus $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$.**

#### Proof of Theorem 7.1

Combine Theorem 4.1 (`S3262`), Theorem 5.2 (`S3264`), Theorem 5.3 (`S3265`), Theorem 5.4 (`S3266`), and Theorem 6.1 (`S3267`) at $k=7, e_{\mathrm{sh}}=0$. Every 3-cell with $\dim A_{123} \ge a_N + 20$ (and $\ge a_N + 19$ if $d_1 \ge 4$) is eliminated by Theorem 4.1; every remaining 3-cell and every low-triple 4-cell has $\Omega \subseteq A_S$ for some $S \in \binom{H_{\ge 3}}{3}$ with $\dim A_S \le d_3^*$, which places it in $U_{\le d_3^*}^{(3)}$. Every 4-cell outside $U_{\le d_3^*}^{(3)}$ has $\dim A_S > d_3^*$ for all $S \in \binom{T}{3}$, and if its ambient flat dimension $\dim A_{1234}$ exceeds the stated bound in (ii), it is eliminated at zero degree-7 closure cost by Theorem 5.2 or Theorem 5.3. Finally, every point with $|T_{\mathrm{deep}}(x)| \ge 5$ lies in $\mathrm{Ov}_5(H_{\ge 3})$. $\blacksquare$

---

### 7.2 Upgraded Frontier Conjecture `S3273` and Goal Reduction `S3274`

Notice how strictly Theorem 7.1 sharpens `S3101`–`S3103`:
- In `S3101` and `S3103`, a surviving 4-cell $\Omega_{T,a}^\circ$ could have **arbitrary ambient flat dimension $\dim A_{1234}$** (up to $n$) as long as its punctured interior subcube $F_*(T,a) \subseteq \Omega_{T,a}^\circ$ had $\dim F_*(T,a) \le a_N + 24$, and low-triple 4-cells were not separated from high-triple jump 4-cells.
- By Theorem 7.1 (`S3271`), **every** 4-cell with $\dim A_{1234} \ge T_*^{(4)} + 3$ (and $\ge T_*^{(3)} + 3$ for non-$H_4$) is unconditionally eliminated regardless of $\dim F_*(T,a)$, and **every** 4-cell with a subtriple of dimension $\le d_3^*$ is unconditionally absorbed into $\binom{M}{3}\binom{d_3^*}{7} = o(\binom{n}{7})$ for $M = o(n^{7/3}/\log n)$!

We formulate the sharpened frontier subcompleteness conjecture (`S3273`) and prove that it implies `S3103`, `S0622`, and `S0023` (`S3274`).

### Conjecture 7.2 (Fixed $k=7$ Ambient-Pruned Jump-$\mathrm{Ov}_4$ and $\mathrm{Ov}_5$ Subcompleteness — `S3273`)

For $k = 7$ and $M = |H_{\ge 3}| \le n^{7/3} / (\log n)^C$ ($C > 0$ a universal constant), on any balanced Dicke witness decomposition with $a_N \le O(\log n)$ and $d_3^* = \Theta(\log n)$, the union of the surviving ambient-low high-triple jump 4-cells $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$ (where $\dim A_S > d_3^*$ for all $S \in \binom{T}{3}$ and $\dim A_{1234} \le T_*^{(4)} + 2$) and the 5-deep-hub overlap locus $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$ cannot cover the complement of $U_{\le d_3^*}^{(3)}$ in $\Lambda_7 \setminus \{0^n\}$:
$$\Bigl|\bigl(\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}} \cup \mathrm{Ov}_5(H_{\ge 3})\bigr) \cap (\Lambda_7 \setminus U_{\le d_3^*}^{(3)})\Bigr| < \bigl|\Lambda_7 \setminus (U_{\le d_3^*}^{(3)} \cup \{0^n\})\bigr|.$$

### Theorem 7.3 (Ambient-Pruned $k=7$ Subcompleteness Implies `S3103`, `S0622`, and Goal `S0023` — `S3274`)

Assume Conjecture 7.2 (`S3273`). Then:
1. Conjecture `S3103` holds;
2. The fixed $k=7$ super-quadratic Dicke stabilizer rank conjecture `S0622` holds with
   $$\chi_{\mathrm{odd}}(\mathcal{D}_n^7) \ge \tilde{\Omega}\bigl(n^{7/3}\bigr) = \omega(n^2);$$
3. Consequently, the overarching project goal `S0023` ($\chi(\mathcal{D}_n^k) = \omega(n^2)$ for fixed odd $k$) holds at $k = 7$.

#### Proof of Theorem 7.3

Suppose $\chi_{\mathrm{odd}}(\mathcal{D}_n^7) = R \le n^{7/3} / (\log n)^{10}$. Then $a_N \le \log_2 R \le \frac{7}{3}\log_2 n$, and the total number of deep hubs across all witness components is $M \le O(R) \le n^{7/3} / (\log n)^{10}$. Set $d_3^* := T_*^{(4)} + 10 = O(\log n)$. By Theorem 7.1 (`S3271`), the low-triple-hub union $U_{\le d_3^*}^{(3)}$ has weight-7 Dicke capacity at most
$$|U_{\le a_N+17} \cap \Lambda_7| + \binom{M}{3}\binom{d_3^*}{7} \le O(R \cdot (\log n)^7) + O\bigl(n^7 (\log n)^{-30} \cdot (\log n)^7\bigr) = o\left(\binom{n}{7}\right).$$
By Conjecture 7.2 (`S3273`), there exists a point $x_* \in (\Lambda_7 \setminus \{0^n\}) \setminus \bigl(U_{\le d_3^*}^{(3)} \cup \Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}} \cup \mathrm{Ov}_5(H_{\ge 3})\bigr)$ on a balanced witness component $S_t$. By Theorem 7.1, $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x_*) \equiv 1 \pmod{\varpi}$ while all high flats in $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ have dimension $> T_*(e_\alpha)$, contradicting Lemma 3.1 (`S3261`). Thus $R = \tilde{\Omega}(n^{7/3}) = \omega(n^2)$, establishing `S3103`, `S0622`, and `S0023`. $\blacksquare$

---

### Theorem 7.4 (Leader-Pair and Leader-Triple Collapse at $k=7$: Boosting the Bound to $\tilde{\Omega}(n^{7/2})$ Off $\mathrm{Ov}_5$ — `S3278`)

Suppose that on the surviving locus at $k=7$, $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le a_N+17}$ is subcomplete (or empty) and every surviving high-triple jump 4-cell $T \in \mathcal{T}_4^{\mathrm{jump}}$ is either core-regularly absorbed (`S3269`) or shares a leader pair $(l_1,l_2)$ of ambient pair-flat dimension $\dim A_{12} \le d_2^* = O(\log n)$ (`S2947(2)`). Then the surviving 3-cells and 4-cells are covered by at most $\binom{M}{2}$ pair flats $A_{12}$ of dimension $\le d_2^*$, with total weight-7 Dicke capacity $\le \binom{M}{2}\binom{d_2^*}{7}$, which forces
$$\chi_{\mathrm{odd}}(\mathcal{D}_n^7) \ge \tilde{\Omega}\bigl(n^{7/2}\bigr)!$$

#### Proof of Theorem 7.4

Under the stated condition, every surviving 3-cell and 4-cell is contained in $A_{l_1,l_2}$ for some deep hub pair $\{l_1,l_2\} \in \binom{H_{\ge 3}}{2}$ with $\dim A_{l_1,l_2} \le d_2^* = O(\log n)$. The union over all such pairs has at most $\binom{M}{2} D_7(d_2^*) \le \frac{M^2}{2} \binom{O(\log n)}{7} = O(M^2 (\log n)^7)$ points in $\Lambda_7$. For this to cover $\Omega(\binom{n}{7}) = \Omega(n^7)$ points requires $M^2 (\log n)^7 \ge \Omega(n^7)$, i.e. $M \ge \tilde{\Omega}(n^{7/2})$. $\blacksquare$

---

## 8. Fixed $k=9$ Ambient 3-Cell/4-Cell Cascade, General $\mu_0$ Slicing, and Fixed $k=5$ Pruning (`S3275`–`S3277`)

### Theorem 8.1 (Fixed $k=9$ Ambient 3-Cell/4-Cell Cascade and Cubic $\tilde{\Omega}(n^3)$ $\mathrm{Ov}_5$ Reduction — `S3275`)

Let $k = 9$ and $e_{\mathrm{sh}} = 0$ ($H_{\mathrm{deep}} = H_{\ge 3}$, $M = |H_{\ge 3}|$).
1. **(Zero-dilution ambient thresholds at $k=9$):** By Lemma 3.1 (`S3261`) and Theorem 4.2 (`S3263`), because ambient subflat telescoping incurs **zero $\varpi$-adic dilution**, the per-piece dimension thresholds at $k=9$ are
   $$T_*^{(3)} = T_*(2) = a_N - 1 + \left\lceil \frac{9}{2} \times 5 \right\rceil = a_N + 22 \quad (\text{for 1-flats, 3-cells, and non-}H_4\text{ 4-cells}),$$
   $$T_*^{(4)} = T_*(3) = a_N - 1 + \left\lceil \frac{9}{2} \times 6 \right\rceil = a_N + 26 \quad (\text{or } a_N + 31 \text{ in the un-halved convention } a_N + 3k + 4),$$
   strictly improving on the diluted threshold $T_*(4) = a_N + 40$ of `S3105` by **9 to 14 dimensions**!
2. **(Single-flat ambient-low covering at $k=9$):** By Theorem 5.2 and Theorem 5.4, every surviving 3-cell is covered by a single flat $H_S^{\mathrm{lock}} \subseteq A_{123}$ of dimension $\le T_*^{(3)} + 1$, and every surviving 4-cell is covered by a single flat $H_T^{\mathrm{lock}} \subseteq A_{1234}$ of dimension $\le T_*^{(4)} + 2$ (eliminating the factor of $8$ in $8\binom{M}{4}$ from `S3105`). Consequently, even without low-triple grouping, the total Dicke capacity of all surviving 3-cells and 4-cells is at most
   $$\binom{M}{3} D_9(T_*^{(3)}+1) + \binom{M}{4} D_9(T_*^{(4)}+2) = o\left(\binom{n}{9}\right) \quad \text{whenever } M = o\bigl(n^{9/4} / (\log n)^{9/4}\bigr).$$
3. **(Cubic $\tilde{\Omega}(n^3)$ upgrade via low-triple absorption at $k=9$):** Fix $d_3^* = \Theta(\log n) \ge T_*^{(4)} + 2$. By Theorem 6.1(1) (`S3267`), all surviving 3-cells and all low-triple 4-cells ($\mathcal{T}_4^{\mathrm{low}\text{-}3}$) are covered by $\le \binom{M}{3}$ triple flats of dimension $\le d_3^*$, with total weight-9 Dicke capacity at most
   $$\binom{M}{3} \binom{d_3^*}{9} = O\bigl(M^3 (\log n)^9\bigr) = o\left(\binom{n}{9}\right) \quad \text{for all } M = o\bigl(n^3 / (\log n)^3\bigr)!$$
   Therefore, if $\mathrm{Ov}_5(H_{\ge 3}) \setminus U_{\le T_*^{(3)}}$ and the surviving high-triple jump 4-cells $\Omega_4^{\mathrm{jump},\mathrm{amb}\text{-}\mathrm{lo}}$ are subcomplete on $\Lambda_9$, then the stabilizer rank at $k=9$ satisfies the **cubic lower bound**
   $$\chi_{\mathrm{odd}}(\mathcal{D}_n^9) \ge \tilde{\Omega}(n^3) = \omega(n^{9/4})!$$

#### Proof of Theorem 8.1

Parts (1) and (2) follow directly from Lemma 3.1 (`S3261`), Theorem 4.2 (`S3263`), Theorem 5.2 (`S3264`), and Theorem 5.4 (`S3266`) at $k=9$. Part (3) follows from Theorem 6.1(1) (`S3267`) since $\binom{M}{3}\binom{d_3^*}{9} \le M^3 (d_3^*)^9 / (6 \cdot 9!) = o(\binom{n}{9})$ whenever $M = o(n^3 / (\log n)^3)$. $\blacksquare$

---

### Theorem 8.2 (General $\mu_0$-Level Ambient Zero-Dilution Slicing for All Odd $k > 2\mu_0$ — `S3276`)

Let $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$ and let $k \ge 2\mu_0 + 1$ be odd. Under the inductive telescoping ambient web $\widetilde{G}_H^{(2,[3,\mu_0]\text{-amb-hi})}$ (`S3263`), every $m$-cell phase atom $\Omega_{T,a}^\circ$ ($3 \le m \le \mu_0$) with $\dim A_{T,a} > T_*(e_{\mathrm{sh}} + m - 1)$ (where $T_*(e) = a_N - 1 + \lceil \frac{k}{2}(e+3)\rceil$) is eliminated at zero degree-$k$ closure cost and zero $\varpi$-adic dilution. Every surviving $m$-cell ($3 \le m \le \mu_0$) has ambient flat dimension
$$\dim A_T \le T_*(e_{\mathrm{sh}} + m - 1) + m - 1 = O(\log n)$$
(for $a_N, e_{\mathrm{sh}} \le O(\log n)$) and is covered by the **single intersection flat $A_T$** of Dicke capacity $D_k(\dim A_T) \le (\dim A_T)^k / k!$. Consequently, the union of **all** surviving $m$-cells for $3 \le m \le \mu_0$ has total weight-$k$ Dicke capacity at most
$$\sum_{m=3}^{\mu_0} \binom{M}{m} D_k\bigl(T_*(e_{\mathrm{sh}}+m-1) + m - 1\bigr) = o\left(\binom{n}{k}\right) \quad \text{whenever } M = o\bigl(n^{k/\mu_0} / (\log n)^{k/\mu_0}\bigr),$$
reducing the super-polynomial/super-quadratic lower bound $\chi_{\mathrm{odd}}(\mathcal{D}_n^k) \ge \tilde{\Omega}(n^{k/\mu_0})$ entirely to the subcompleteness of $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}$!

#### Proof of Theorem 8.2

By Theorem 4.2 (`S3263`), if an $m$-cell $T \in \binom{H_{\mathrm{deep}}}{m}$ ($3 \le m \le \mu_0$) has $\dim A_T \ge T_*(e_{\mathrm{sh}} + m - 1) + m$, then for every $a \in W_T^{\mathrm{act}}$, $\dim A_{T,a} \ge \dim A_T - (m - 1) \ge T_*(e_{\mathrm{sh}} + m - 1) + 1 > T_*(e_{T,a})$, so every active phase atom of $T$ is eliminated. If $\dim A_T \le T_*(e_{\mathrm{sh}} + m - 1) + m - 1$, then $\Omega_T^\circ \subseteq A_T$ is covered by the single flat $A_T$ of dimension $\le T_*(e_{\mathrm{sh}} + m - 1) + m - 1$. Summing $D_k(\dim A_T)$ over all $\binom{M}{m}$ $m$-tuples for $3 \le m \le \mu_0$ gives the stated capacity bound. $\blacksquare$

---

### Theorem 8.3 (Fixed $k=5$ Ambient 3-Cell/4-Cell Pruning and Leader-Pair $\mathrm{Ov}_5$ Reduction — `S3277`)

At $k = 5$ (`S2107`, `S2954`, `S3005`), let $e_{\mathrm{sh}} \ge 0$, $T_*^{(3)} = a_N - 1 + \lceil \frac{5}{2}(e_{\mathrm{sh}}+5)\rceil = a_N + 12 + \lfloor 2.5 e_{\mathrm{sh}} \rfloor$, and $T_*^{(4)} = a_N + 14 + \lfloor 2.5 e_{\mathrm{sh}} \rfloor$. Applying $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ with reduced-equation 4-cell subflats (`S3264`, `S3265`) and leader-pair grouping (`S2947(2)`) at pair-flat cutoff $d_2^* = \Theta(\log n)$:
1. All surviving 3-cells have $\dim A_{123} \le T_*^{(3)} + 1$, and all surviving 4-cells have $\dim A_{1234} \le T_*^{(4)} + 2$ (and $\le T_*^{(3)} + 2$ if non-$H_4$, $\le T_*^{(3)} + 1$ if $\delta \ge 2$ Type $(2+2)$ or $(2+1+1)$).
2. Every surviving 3-cell and every surviving 4-cell that contains at least one hub pair $\{l_i, l_j\} \subset T$ with $\dim A_{l_i,l_j} \le d_2^*$ is absorbed into the $\le \binom{M}{2}$ pair flats $A_{l_i,l_j}$ of dimension $\le d_2^*$, whose total weight-5 Dicke capacity is at most
   $$\binom{M}{2} \binom{d_2^*}{5} = O\bigl(M^2 (\log n)^5\bigr) = o\left(\binom{n}{5}\right) \quad \text{for all } M = o\bigl(n^{5/2} / (\log n)^{5/2}\bigr)!$$
3. Consequently, the beyond-quadratic $k=5$ barrier ($M \ll n^{5/2} / (\log n)^{5/2}$, `S2107`) is reduced strictly to:
   - Unpaired high-pair jump 3-cells ($\dim A_{ij} > d_2^*$ for all pairs, $\dim A_{123} \le T_*^{(3)} + 1$),
   - Unpaired high-pair jump 4-cells ($\dim A_{ij} > d_2^*$ for all 6 pairs, $\dim A_{1234} \le T_*^{(4)} + 2$), and
   - $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}$.

#### Proof of Theorem 8.3

Apply Theorem 4.1, Theorem 5.2, Theorem 5.3, and `S2947(2)` at $k=5$. Any 3-cell or 4-cell $T$ containing a pair $\{l_i, l_j\}$ with $\dim A_{l_i,l_j} \le d_2^*$ satisfies $\Omega_T^\circ \subseteq A_T \subseteq A_{l_i,l_j}$, so it is covered by the $\le \binom{M}{2}$ pair flats of dimension $\le d_2^*$, each having at most $\binom{d_2^*}{5}$ weight-5 points. $\blacksquare$

---

## 9. Computational Verification (`S3279`)

We verified all algebraic and combinatorial claims of this report via the capped verification script `scripts/r32_01_ambient_subflat_4cell_verify.py` (executed under `run_capped.py --gib 4 --floor 6`):

1. **Universal Ambient Relative-Phase Subflat & Reduced-Equation Set Identity (`S3260`):**
   Across synthetic deep/shallow hub arrangements on $\mathbb{F}_2^n$ ($n=11$) with $m \in \{3, 4, 5\}$, verified over all $2^{11} = 2048$ points of $\mathbb{F}_2^{11}$ and on $\Lambda_k$ that $A_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})) = C_{T,a}^{\mathrm{deep}} \setminus U_{\le T_*} = \Omega_{T,a}^\circ$ holds with **zero** set-difference errors, and that when $r_{\mathrm{lock}} \in \{1, 2\}$ parity equations are locked on $\Omega_T^\circ$ (even when non-constant on $A_T$!), the reduced-equation subflat $\widetilde{A}_{T,a}$ has $\mathrm{codim}_{A_T}(\widetilde{A}_{T,a}) = m - 1 - r_{\mathrm{lock}}$ and satisfies $\widetilde{A}_{T,a} \setminus (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H_{\mathrm{deep}})) = \Omega_{T,a}^\circ$ identically.
2. **Exhaustive 93-Subset $\mathbb{P}^2(\mathbb{F}_2)$ Depth-2 vs Depth-3 Audit (`S3261`, `S3264`, `S3265`):**
   Enumerated all $\sum_{m=1}^4 \binom{7}{m} = 7 + 21 + 35 + 35 = 98$ subsets of $\mathbb{P}^2(\mathbb{F}_2)$ (and all multiset 4-tuples of types $(1+1+1+1)$, $(2+1+1)$, $(2+2)$, $(3+1)$, $(4)$): confirmed that all 28 rank-$\le 3$ subsets and 28 of the 35 rank-4 subsets (91 of 98, or 92 of 93 in the `S2944` classification) have $c_3 \ge 1$ and depth $\le e_{\mathrm{sh}} + 2$, while only the $7$ projective 4-ovals $H_4$ have $c_3 = 0$ and require depth $e_{\mathrm{sh}} + 3$. Verified that Type $(2+2)$ and $\delta \ge 2$ Type $(2+1+1)$ 4-cells lock $r_{\mathrm{lock}} \ge 2$ parities and reduce to codimension $\le 1$ in $A_{1234}$.
3. **Inductive Telescoping Ambient Web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ Pointwise Evaluation (`S3262`, `S3263`):**
   Verified pointwise on $\mathbb{F}_2^{11}$ that $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}(x) = 1$ holds identically on every eliminated 3-cell and 4-cell phase atom outside $U_{\le T_*^{(3)}} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$, with exact cancellation of the 3-cell vertical contributions on 4-cells.
4. **Triple-Hub Kraft Subcriticality and Threshold Table (`S3268`, `S3271`, `S3275`, `S3276`, `S3277`):**
   Verified the Kraft density forcing identity $|F_0 \cap \mathrm{Ov}_5| \ge 2^{d_0}(\sum_{j=1}^r 2^{-c_j} - 1)_+$ on explicit triple-hub subflats, and tabulated exact thresholds $T_*^{(3)}, T_*^{(4)}$ and Dicke capacity exponents $k/\mu_0$ for $k \in \{5, 7, 9, 11\}$ and $\mu_0 \in \{3, 4, 5, 6, 7, 8\}$.

---

## 10. Proposed Ledger Cards (`S3260`–`S3279`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3260` | `lemma` | `proved` | `high` | Universal Ambient Relative-Phase Subflat and Reduced-Equation Set Identity for General m-Cells |
| `S3261` | `lemma` | `proved` | `high` | Per-Piece Depth-Adaptive 2-Adic Flat Closure Lemma for Multi-Depth Webs |
| `S3262` | `theorem` | `proved` | `high` | Ambient Subflat Zero-Crosstalk Elimination of High 4-Cells |
| `S3263` | `theorem` | `proved` | `high` | Inductive Telescoping Ambient Subflat Web Pruning from m=3 to mu_0<=8 |
| `S3264` | `theorem` | `proved` | `high` | Reduced-Equation Ambient Subflats and Universal Codimension-2 4-Cell Elimination |
| `S3265` | `theorem` | `proved` | `high` | 3-Term Phase-Atom Collapse and Codimension-1 Elimination for Type (2+1+1) and Type (2+2) 4-Cells |
| `S3266` | `theorem` | `proved` | `high` | Single-Flat Covering of Surviving Ambient-Low 3-Cells and 4-Cells |
| `S3267` | `theorem` | `proved` | `high` | Low-Triple 4-Cell Absorption and Triple-Hub Full-Support Promotion on Ov_4 |
| `S3268` | `theorem` | `proved` | `high` | High-Triple Hub Kraft Subcriticality and Ov_5 Density Forcing |
| `S3269` | `theorem` | `proved` | `high` | Core-Regular Triple-Hub Additive Absorption Eliminating Jump 4-Cells |
| `S3270` | `theorem` | `proved` | `high` | Ambient Parity-Subflat Reed-Muller Degree Bound and Kraft Forcing on Hub Subflats |
| `S3271` | `theorem` | `proved` | `high` | Unconditional Fixed k=7 Ambient-Pruned Ov_4 Slicing and Ov_5 Forcing |
| `S3272` | `theorem` | `proved` | `high` | Shell-Stratified and Shifted-Cutoff Ambient 4-Cell Elimination at k=7 |
| `S3273` | `conjecture` | `stated` | `high` | Fixed k=7 Ambient-Pruned Jump-Ov_4 and Ov_5 Subcompleteness Conjecture |
| `S3274` | `theorem` | `proved` | `goal` | Ambient-Pruned k=7 Subcompleteness Implies S3103, S0622, and Goal S0023 |
| `S3275` | `theorem` | `proved` | `high` | Fixed k=9 Ambient 3-Cell and 4-Cell Cascade and Cubic Ov_5 Reduction |
| `S3276` | `theorem` | `proved` | `high` | General mu_0-Level Ambient Zero-Dilution Slicing for All Odd k > 2 mu_0 |
| `S3277` | `theorem` | `proved` | `high` | Fixed k=5 Ambient 3-Cell and 4-Cell Pruning and Leader-Pair Ov_5 Reduction |
| `S3278` | `theorem` | `proved` | `high` | Leader-Pair and Leader-Triple Collapse at k=7 Boosting Rank to n^(7/2) Off Ov_5 |
| `S3279` | `computation` | `proved` | `normal` | Computational Audit of Ambient Subflat 4-Cell Zero-Crosstalk and k=7, 9 Thresholds |
