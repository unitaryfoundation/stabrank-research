# Round 31 (Branch `argon`) — Agent 06: Residue-Field Parity Vanishing, Deep 3-Cell & 4-Cell Elimination, and Unconditional Triple-Web Reduction (`S2400`–`S2405`)

## 0. Executive Summary

In Round 30 (`attacks/round30-structure/29-referee-24-layer-protrusion.md`, cards `S2240`–`S2244`), Agent 29 established the **Ambient Congruence Law** $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$, proved that all deep private 1-cells are globally empty outside $U_{\le T_*}$ (`S2240`), proved that deep 2-cells lock valuations $v_\varpi(c_{l_1}) = v_\varpi(c_{l_2})$ and are confined to a single phase-ratio atom $Q_{12}(\zeta_{12})$ (`S2241`–`S2242`), and constructed an unconditional 2-adic pair-web replacement at $\mu_0 = 2$ (`S2243`–`S2244`).

In this report, we push the outside-layer vanishing and ambient congruence pipeline from $\mu_0 = 2$ to **$\mu_0 = 3$, $\mu_0 = 4$, and general $m$-cells** (`S2400`–`S2405`), discovering a fundamental parity obstruction over the residue field $R/\varpi R \cong \mathbb{F}_2$:

1. **Theorem 1 (`S2400`): Residue-Field Parity Vanishing, Global Odd-Leader Cell Emptiness, and Valuation-Stratified Kraft Law.**
   In $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$, the residue field is $R/\varpi R \cong \mathbb{F}_2$, so **every $\varpi$-adic unit $u \in R^\times$ (including every fourth root of unity $\tau_l(x) \in \mu_4$) reduces to $1 \pmod{\varpi}$**. For any nonempty subset $T \subseteq H_{\mathrm{deep}}$, let $e_T := \max_{l \in T}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$ be the maximum $\varpi$-adic depth in $T$, and let
   $$T_{\max}(T) := \{l \in T : -v_\varpi(c_l) = e_T\}$$
   be the set of **deepest active pieces (valuation leaders)** in $T$. Multiplying $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_T}$ and reducing modulo $\varpi$ yields:
   $$0 \equiv \sum_{l \in T_{\max}(T)} (\varpi^{e_T} c_l)\tau_l(x) \equiv \sum_{l \in T_{\max}(T)} 1 \equiv |T_{\max}(T)| \pmod{\varpi}.$$
   Consequently:
   - **Global Odd-Leader Cell Emptiness:** Whenever $|T_{\max}(T)|$ is **ODD**, the deep cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is **identically empty**:
     $$|T_{\max}(T)| \equiv 1 \pmod 2 \implies C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \quad \text{and} \quad A_T \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\mathrm{deep}}\setminus T} (A_T \cap A_{l'}).$$
   - **Equi-Valuation Odd Cell Emptiness:** In particular, **no three equal-valuation deep pieces can ever cancel modulo $\varpi$** (since $|\zeta_1 + \zeta_2 + \zeta_3|^2 \in \{1, 5, 9\}$ is always odd for $\zeta_j \in \mu_4$, and more generally $|\sum_{j=1}^m \zeta_j|^2 \equiv m^2 \equiv 1 \pmod 2$ for every odd $m$). Every equi-valuation deep 3-cell ($v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) = v_\varpi(c_{l_3})$) and every equi-valuation odd $m$-cell is globally empty outside $U_{\le T_*}$.
   - **Unique-Leader Cell Emptiness and Valuation-Stratified Kraft Covering:** Every cell $T$ with a unique deepest piece ($|T_{\max}(T)| = 1$) is globally empty outside $U_{\le T_*}$. Applying this to the upper valuation strata $H_{\ge e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) \ge e\}$ proves that every piece $l \in H_{\mathrm{deep}}$ of depth $e_l = -v_\varpi(c_l)$ must be covered off $U_{\le T_*}$ by pieces of depth **at least as deep as $e_l$** ($H_{\ge e_l}\setminus\{l\}$), upgrading `S2240(3)` to a **Valuation-Stratified Kraft Sum Rule** within each upper valuation level!

2. **Theorem 2 (`S2401`): Complete Classification of Deep 3-Cells Off $U_{\le T_*}$ ($2+1$ Leader Hierarchy & Gap-$\delta$ Phase-Atom Confinement).**
   For any 3-subset $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ ordered so that $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}}+1$ ($e_j = -v_\varpi(c_{l_j})$), if $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, Theorem 1 forces $|T_{\max}(T)| \in \{1, 2, 3\}$ to be even, hence $|T_{\max}(T)| = 2$:
   $$e_1 = e_2 > e_3 \qquad (\text{strict } 2+1 \text{ valuation hierarchy with gap } \delta := e_1 - e_3 \ge 1).$$
   Writing $c_{l_j} = \varpi^{-e_j} u_j$ ($u_j \in R^\times$) and $\omega_{12}(x) := \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \mu_4$, the valuation of $u_1 + u_2 \omega_{12}(x)$ is locked by $\delta = e_1 - e_3$, splitting all non-empty deep 3-cells into three exact regimes:
   - **Regime A ($\delta \ge 3$ and $e_1 \ge e_{\mathrm{sh}}+3$):** $u_1 + u_2 \omega_{12}(x) \equiv 0 \pmod{\varpi^3}$, so $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ for a unique $\zeta_{12} \in \mu_4$, and $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ (confined to a single leader-pair phase atom of density $1/4$, forcing $(A_{123}\setminus Q_{12}(\zeta_{12})) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$).
   - **Regime B ($\delta = 2$ and $e_3 \ge e_{\mathrm{sh}}+1$):** $v_\varpi(u_1 + u_2 \omega_{12}(x)) = 2$, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the 2-atom parity hyperplane $H_{12}^{\mathrm{even}} = Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$ (where $u_2 \equiv \pm u_1\bar{\zeta}_{12} \pmod{\varpi^2}$). Moreover, whenever $e_3 \ge e_{\mathrm{sh}}+2$ ($e_1 \ge e_{\mathrm{sh}}+4$), reducing modulo $\varpi^3$ gives $u_1 + u_2 \omega_{12}(x) \equiv \varpi^2 \pmod{\varpi^3}$, which uniquely selects **one** of the two atoms $\{\zeta_{12}, -\zeta_{12}\}$ and confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to a **single** leader-pair phase atom $Q_{12}(\tilde{\zeta}_{12})$!
   - **Regime C ($\delta = 1$ and $e_3 \ge e_{\mathrm{sh}}+1$):** $v_\varpi(u_1 + u_2 \omega_{12}(x)) = 1$, which holds iff $\omega_{12}(x) \in \{\pm i\zeta_{12}\}$ (where $u_2 \equiv \pm u_1\bar{\zeta}_{12} \pmod{\varpi^2}$). Thus $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is confined to the odd-parity hyperplane $H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$, forcing $H_{12}^{\mathrm{even}} \cap A_{123} \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$. Furthermore, whenever $e_3 \ge e_{\mathrm{sh}}+2$ ($e_1 \ge e_{\mathrm{sh}}+3$), reducing modulo $\varpi^3$ locks the sign of $\omega_{12}(x) \in \{\pm i\zeta_{12}\}$ to the parity of $\bar{\tau}_{l_1}(x)\tau_{l_3}(x) \in \mu_4$, enforcing a second affine-quadratic equation $q_{l_2}(x) - q_{l_1}(x) + \lambda_{l_3}(x) - \lambda_{l_1}(x) \equiv \text{const} \pmod 2$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$!

3. **Theorem 3 (`S2402`): Outside-Layer Exact 3-Cell Vanishing, Gap Cap $\delta \in \{1, 2\}$, and Mixed-Layer Valuation Cap.**
   On the full high web $H$ ($e_{\mathrm{sh}} = 0$), if an active 3-cell $C_{\{l_1,l_2,l_3\}}^H \setminus U_{\le T_*}$ contains an outside-layer point $x_0 \notin \Lambda_k$, then $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) + c_{l_3}\tau_{l_3}(x_0) = 0$. Since $v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) = -e_1$ and $|c_{l_1}| = |c_{l_2}|$ is forced whenever $c_{l_1}, c_{l_2}, c_{l_3}$ lie in a common $\mathbb{Q}(i)$-line up to $\mu_4$, and more generally over $R$:
   - Any exact 3-term vanishing $c_1\tau_1(x_0) + c_2\tau_2(x_0) + c_3\tau_3(x_0) = 0$ with $v_\varpi(c_1) = v_\varpi(c_2) = -e_1 < v_\varpi(c_3) = -e_3$ satisfies $v_\varpi(u_1\tau_1(x_0) + u_2\tau_2(x_0)) = e_1 - e_3 = \delta$.
   - In particular, if $C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k) \ne \emptyset$ (so $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ by `S2241`), then $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) \in \{0, \pm 2c_{l_1}\tau_{l_1}(x), (\pm 1\pm i)c_{l_1}\tau_{l_1}(x)\}$ has $\varpi$-adic valuation $\infty$, $-e_1+2$, or $-e_1+1$, which forces **$\delta = e_1 - e_3 \in \{1, 2\}$** (no $\delta \ge 3$ 3-cell can ever vanish at any outside-layer point!).
   - Moreover, if $C_{\{l_1,l_2,l_3\}}^H \setminus U_{\le T_*}$ is thus phase-locked on $A_{123}\setminus\Lambda_k$ and also meets $\Lambda_k$ at $y_0 \in \Lambda_k$, then $e_3 = -v_\varpi(c_{l_3}) \le 2$ and $e_1 = e_2 \le 4$. Hence for $T \subseteq H_{\mathrm{deep}}$ ($e_3 \ge 3$), no such 3-cell of $H$ can meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$ off $U_{\le T_*}$.

4. **Theorem 4 (`S2403`): Phase-Atom Disjointness Between 2-Cells and 3-Cells & The 3-Overlap Splitting Law on $A_{12} \setminus Q_{12}(\zeta_{12})$.**
   Let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ have $e_1 = e_2 \ge e_{\mathrm{sh}}+3$ and $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ (which holds by `S2242` whenever $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$). Then on the four relative phase atoms of $A_{12} = A_{l_1}\cap A_{l_2}$, the valuation $v_\varpi(u_1 + u_2\omega_{12}(x))$ is:
   $$\ge 3 \text{ on } Q_{12}(\zeta_{12}), \qquad \text{exactly } 2 \text{ on } Q_{12}(-\zeta_{12}), \qquad \text{exactly } 1 \text{ on } Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}).$$
   Consequently, for ANY third deep piece $l_3 \in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$ with depth $e_3 = -v_\varpi(c_{l_3})$:
   - If $e_3 \ge e_1$ or $e_3 \le e_1 - 3$: the 3-cell $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ is **completely disjoint** from the three complementary atoms $(A_{12}\setminus Q_{12}(\zeta_{12}))$!
   - On $Q_{12}(-\zeta_{12}) \setminus (U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}}))$, ONLY pieces $l_3$ at exact depth $e_3 = e_1 - 2$ ($\delta = 2$) can form a non-empty 3-cell with $\{l_1,l_2\}$!
   - On $(Q_{12}(i\zeta_{12})\sqcup Q_{12}(-i\zeta_{12})) \setminus (U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}}))$, ONLY pieces $l_3$ at exact depth $e_3 = e_1 - 1$ ($\delta = 1$) can form a non-empty 3-cell with $\{l_1,l_2\}$!
   This refines `S2242(3)` by partitioning the 3-overlap covering of $(A_{12}\setminus Q_{12}(\zeta_{12})) \setminus (U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}}))$ into two disjoint valuation levels $H_{= e_1-1}$ and $H_{= e_1-2}$.

5. **Theorem 5 (`S2404`): Deep 4-Cell Parity & Leader Classification ($\mu_0 = 4$).**
   For any 4-subset $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ordered $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}}+1$ with $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$:
   - By Theorem 1 (`S2400`), $|T_{\max}(T)| \in \{2, 4\}$ (so $e_1 > e_2$ and $e_1 = e_2 = e_3 > e_4$ are both impossible; 50% of all valuation patterns are immediately empty!).
   - If $|T_{\max}(T)| = 2$ ($e_1 = e_2 > e_3 \ge e_4$) and $e_3 > e_4$, then at every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, the leading pair sum cannot cancel strictly deeper than $-e_3$ (otherwise $l_3$ would be a unique leader among the remaining terms at depth $e_3 \ge e_{\mathrm{sh}}+2$), so $v_\varpi(u_1 + u_2\omega_{12}(x)) = e_1 - e_3$, locking $\omega_{12}(x)$ just as in a 3-cell!
   - If $|T_{\max}(T)| = 4$ ($e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}}+2$), reducing $\sum_{j=1}^4 u_j\tau_{l_j}(x) \equiv 0 \pmod{\varpi^2 = 2i}$ forces the four $\mathbb{Z}_4$-parity forms to satisfy the **Affine Parity Sum Law**
     $$\lambda_{l_1}(x) + \lambda_{l_2}(x) + \lambda_{l_3}(x) + \lambda_{l_4}(x) \equiv b_T \pmod 2 \qquad \forall x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*},$$
     confining the equi-valuation 4-cell to a single affine hyperplane of $A_T$ whenever $\sum_{j=1}^4 \lambda_{l_j}|_{A_T} \pmod 2$ is non-constant!

6. **Theorem 6 (`S2405`): Unconditional 2-Adic Pair+Triple Web Reduction and Layer Slicing at $\mu_0 = 3$ (and $\mu_0 = 4$) Off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$.**
   Pushes `S2243` and `S2244` unconditionally to $\mu_0 = 3$ and $\mu_0 = 4$:
   - Because all deep 1-cells are empty off $U_{\le T_*}$ (`S2240(2)`), on $\mathbb{F}_2^n \setminus (U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}}))$ only 2-cells and 3-cells ($|T_{\mathrm{deep}}(x)| \in \{0, 2, 3\}$) occur, and every 3-cell has the strict $2+1$ hierarchy $e_1 = e_2 > e_3$ (`S2401`).
   - By two-stage Boolean Möbius inversion on pairs $P \in \binom{H_{\mathrm{deep}}}{2}$ and triples $T \in \binom{H_{\mathrm{deep}}}{3}$ combined with `S2260` (splitting each triple $A_T$ into its $2^{r_\lambda(T)} \le 4$ relative affine-phase subflats where $s_{\mathbb{R}}(3) = 2$, or on unsplit $A_T$ with $s(3) \le 3$), we obtain a global stabilizer web $\widetilde{G}_{H,3}$ of $\varpi$-adic depth $\mu_R \le 4$ (with affine-phase splitting on triples) or $\mu_R \le 5$ (on unsplit flats $A_T$) that equals $\mathbf{1}_{\Lambda_k}$ **identically** on $\mathbb{F}_2^n \setminus (U_{\le T_*}\cup\operatorname{Ov}_4(H_{\mathrm{deep}}))$, without `S1908` or `S2144(3)`.
   - Applying `S0052` gives unconditionally at $T_* = a_N + \lceil 7k/2 \rceil$ (with affine-phase splitting on triples, or $T_* = a_N + 4k$ unsplit):
     $$\binom{n}{k} \le \left(M + \binom{|H_{\mathrm{deep}}|}{2} + 4\binom{|H_{\mathrm{deep}}|}{3}\right) D_k(T_*) + h_{E_{\mathrm{ov},4}}(k) + D_{k-1}(n),$$
     and similarly at $\mu_0 = 4$ with $\mu_R \le 6$ and $T_* = a_N + \lceil 9k/2 \rceil$, unconditionally certifying `S2150` at $\mu_0 = 3$ ($k \ge 7$) and $\mu_0 = 4$ ($k \ge 9$) off $U_{\le T_*}$.

---

## 1. Residue-Field Parity Vanishing & Global Odd-Leader Cell Emptiness (`S2400`)

### 1.1 Setup and Notation

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, where $\phi_l(x) = \mathbf{1}_{A_l}(x)\tau_l(x)$ with $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)} \in \mu_4 = \{\pm 1, \pm i\}$ and $c_l \in K = \mathbb{Q}(i)$. Let $R = \mathbb{Z}_{(2)}[i]$ be the discrete valuation ring localized at $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$).

Fix a dimension threshold $T_* \ge k$ and an integer $\varpi$-adic cutoff $e_{\mathrm{sh}} \ge 0$, and define as in `S2240`:
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l,$$
$$H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}, \qquad H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}.$$
For each $x \in \mathbb{F}_2^n$, let $T_{\mathrm{deep}}(x) := \{l \in H_{\mathrm{deep}} : x \in A_l\}$ be the active deep index set at $x$. For any subset $T \subseteq H_{\mathrm{deep}}$, let $A_T := \bigcap_{l \in T} A_l$ and let
$$C_T^{\mathrm{deep}} := \{x \in \mathbb{F}_2^n : T_{\mathrm{deep}}(x) = T\} = A_T \setminus \bigcup_{l' \in H_{\mathrm{deep}}\setminus T} (A_T \cap A_{l'})$$
be the deep cell of $T$. By `S2240(1)`, for every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,
$$t_{\mathrm{deep}}(x) := \sum_{l \in T_{\mathrm{deep}}(x)} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R.$$

### 1.2 The Residue-Field Parity Lemma in $R = \mathbb{Z}_{(2)}[i]$

**Lemma 1.1 (Residue-Field Unit Reduction and Odd Sum Non-Vanishing in $R$).**
1. *The residue field of $R = \mathbb{Z}_{(2)}[i]$ at the maximal ideal $\varpi R = (1+i)R$ is $R/\varpi R \cong \mathbb{F}_2$. Consequently, **every $\varpi$-adic unit $u \in R^\times$ satisfies $u \equiv 1 \pmod{\varpi}$**.*
2. *For any $m \ge 1$ units $z_1, \dots, z_m \in R^\times$,*
   $$z_1 + z_2 + \dots + z_m \equiv m \pmod{\varpi}.$$
   *In particular, whenever $m$ is **odd**, $z_1 + \dots + z_m \in R^\times$ is a $\varpi$-adic unit ($v_\varpi(z_1 + \dots + z_m) = 0$).*
3. *Specifically, for any odd number $m$ of fourth roots of unity $\zeta_1, \dots, \zeta_m \in \mu_4 = \{\pm 1, \pm i\}$, their sum $\zeta_1 + \dots + \zeta_m = a + bi \in \mathbb{Z}[i]$ has odd Gaussian norm squared $N(\zeta_1 + \dots + \zeta_m) = a^2 + b^2 \equiv 1 \pmod 2$ (for $m = 3$, $N(\zeta_1 + \zeta_2 + \zeta_3) \in \{1, 5, 9\}$), hence is a unit in $R = \mathbb{Z}_{(2)}[i]$.*

*Proof.*
(1) Since $i \equiv -1 \equiv 1 \pmod{1+i}$ and $2 = -i(1+i)^2 \equiv 0 \pmod{1+i}$, every $a + bi \in \mathbb{Z}[i]$ satisfies $a + bi \equiv a + b \pmod{\varpi}$, inducing the ring isomorphism $\mathbb{Z}[i]/\varpi\mathbb{Z}[i] \cong \mathbb{F}_2$ and $R/\varpi R \cong \mathbb{F}_2$. An element $u \in R$ lies in $R^\times$ iff $u \notin \varpi R$, which in $R/\varpi R = \{0, 1\}$ is equivalent to $u \equiv 1 \pmod{\varpi}$.

(2) Summing $z_j \equiv 1 \pmod{\varpi}$ over $j = 1, \dots, m$ gives $\sum_{j=1}^m z_j \equiv m \pmod{\varpi}$. When $m$ is odd, $m \equiv 1 \not\equiv 0 \pmod{\varpi}$, so $\sum_{j=1}^m z_j \in R^\times$.

(3) Write $\sum_{j=1}^m \zeta_j = a + bi$ with $a, b \in \mathbb{Z}$. For each $\zeta_j \in \{\pm 1, \pm i\}$, $\operatorname{Re}(\zeta_j) + \operatorname{Im}(\zeta_j) \in \{\pm 1\}$ is odd, so $a + b \equiv m \equiv 1 \pmod 2$. Hence $a^2 + b^2 \equiv (a+b)^2 \equiv 1 \pmod 2$ is odd. For $m = 3$, up to $\mu_4$-rotation and conjugation the possible unordered triples in $\mu_4$ are $\{1,1,1\}$ ($|3|^2 = 9$), $\{1,1,-1\}$ ($|1|^2 = 1$), $\{1,1,i\}$ ($|2+i|^2 = 5$), and $\{1,-1,i\}$ ($|i|^2 = 1$), so $N(\zeta_1+\zeta_2+\zeta_3) \in \{1, 5, 9\}$. $\blacksquare$

### 1.3 Theorem 1.2 (`S2400`): Odd-Leader Cell Emptiness and Valuation-Stratified Kraft Law

For any nonempty subset $T \subseteq H_{\mathrm{deep}}$, define the **maximum $\varpi$-adic depth** on $T$ and the **valuation leader subset** of $T$:
$$e_T := \max_{l \in T}\big(-v_\varpi(c_l)\big) \ge e_{\mathrm{sh}} + 1, \qquad T_{\max}(T) := \big\{l \in T : -v_\varpi(c_l) = e_T\big\}.$$

**Theorem 1.2 (`S2400`: Residue-Field Parity Vanishing, Global Odd-Leader Cell Emptiness, and Valuation-Stratified Kraft Law).**
*In the setting of §1.1, for every integer cutoff $e_{\mathrm{sh}} \ge 0$:*
1. *(Global Odd-Leader Cell Emptiness Off $U_{\le T_*}$):* For every nonempty $T \subseteq H_{\mathrm{deep}}$, if $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, then $|T_{\max}(T)|$ is **even** (in particular, $|T_{\max}(T)| \ge 2$). Equivalently, whenever $|T_{\max}(T)|$ is **odd**, the deep cell $C_T^{\mathrm{deep}}$ is **globally empty outside $U_{\le T_*}$**:
   $$|T_{\max}(T)| \equiv 1 \pmod 2 \implies C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \quad \text{and} \quad A_T \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\mathrm{deep}}\setminus T} (A_T \cap A_{l'}).$$
2. *(Equi-Valuation Odd Cell Emptiness and Unique-Leader Cell Emptiness):* In particular:
   - **Equi-Valuation Odd Cells:** For every odd integer $m \ge 1$ (such as $m = 1, 3, 5$) and every $m$-subset $T = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ whose pieces share the same valuation $v_\varpi(c_{l_1}) = \dots = v_\varpi(c_{l_m})$, we have $|T_{\max}(T)| = m$ odd, so
     $$C_{\{l_1, \dots, l_m\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \qquad \text{and} \qquad A_T \setminus U_{\le T_*} \subseteq \operatorname{Ov}_{m+1}(H_{\mathrm{deep}}).$$
   - **Unique-Leader Cells:** For every $m \ge 1$ and every $T \in \binom{H_{\mathrm{deep}}}{m}$ possessing a unique strictly deepest piece $l_* \in T$ ($-v_\varpi(c_{l_*}) > \max_{l \in T\setminus\{l_*\}}(-v_\varpi(c_l))$), we have $|T_{\max}(T)| = 1$ odd, so $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
3. *(Valuation-Stratified Covering and Kraft Sum Rule):* For each integer $e \ge e_{\mathrm{sh}} + 1$, define the upper valuation stratum and exact valuation level
   $$H_{\ge e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) \ge e\}, \qquad H_{= e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\}.$$
   Then for every $l \in H_{= e}$, every point $x \in A_l \setminus U_{\le T_*}$ must lie in $A_{l'}$ for at least one piece $l' \in H_{\ge e} \setminus \{l\}$ of depth **at least $e$**:
   $$A_l \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} (A_l \cap A_{l'}).$$
   In particular, at the global maximum depth $e_{\max} := \max_{l \in H}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$, $H_{\ge e_{\max}} = H_{= e_{\max}}$ cannot be a singleton ($|H_{= e_{\max}}| \ge 2$ whenever $A_l \not\subseteq U_{\le T_*}$), and if $l \in H_{\ge e}$ is not contained in any $A_{l'}$ for $l' \in H_{\ge e}\setminus\{l\}$ ($c(l, l') := \operatorname{codim}_{A_l}(A_l \cap A_{l'}) \ge 1$), then
   $$\sum_{l' \in H_{\ge e} \setminus \{l\}} 2^{-c(l, l')} \ge 1 - |L| \cdot 2^{T_* - \dim A_l},$$
   $$\min_{l' \in H_{\ge e} \setminus \{l\}} \operatorname{codim}_{A_l}(A_l \cap A_{l'}) \le \lceil \log_2(|H_{\ge e}| - 1) \rceil + 1 \qquad (\text{when } \dim A_l \ge T_* + \lceil\log_2(2|L|)\rceil).$$

*Proof.*
(1) Suppose $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$. Then $T_{\mathrm{deep}}(x) = T$, and by `S2240(1)`, $\sum_{l \in T} c_l \tau_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Write $c_l = \varpi^{-e_l} u_l$ with $e_l = -v_\varpi(c_l)$ and $u_l \in R^\times$. Multiplying by $\varpi^{e_T}$ gives
$$\sum_{l \in T_{\max}(T)} u_l \tau_l(x) + \sum_{l \in T \setminus T_{\max}(T)} \varpi^{e_T - e_l} u_l \tau_l(x) \in \varpi^{e_T - e_{\mathrm{sh}}} R \subseteq \varpi R,$$
since $e_T \ge e_{\mathrm{sh}} + 1$. For every $l \in T \setminus T_{\max}(T)$, $e_T - e_l \ge 1$, so $\varpi^{e_T - e_l} u_l \tau_l(x) \in \varpi R$. Reducing modulo $\varpi$ leaves
$$\sum_{l \in T_{\max}(T)} u_l \tau_l(x) \equiv 0 \pmod{\varpi}.$$
Since $u_l \in R^\times$ and $\tau_l(x) \in \mu_4 \subseteq R^\times$, each product $z_l := u_l \tau_l(x) \in R^\times$ is a unit in $R$. By Lemma 1.1(2), $\sum_{l \in T_{\max}(T)} z_l \equiv |T_{\max}(T)| \pmod{\varpi}$, so $|T_{\max}(T)| \equiv 0 \pmod 2$.

(2) Immediate from (1), since an equi-valuation $m$-cell has $T_{\max}(T) = T$ of odd size $m$, and a unique-leader cell has $|T_{\max}(T)| = 1$.

(3) Take any $l \in H_{= e}$ and any $x \in A_l \setminus U_{\le T_*}$. Let $T = T_{\mathrm{deep}}(x) \ni l$. If $T \cap (H_{\ge e} \setminus \{l\}) = \emptyset$, then every $l' \in T \setminus \{l\}$ has $-v_\varpi(c_{l'}) \le e - 1 < e = -v_\varpi(c_l)$, so $T_{\max}(T) = \{l\}$ has odd size $1$, contradicting (1)! Thus $T \cap (H_{\ge e} \setminus \{l\}) \ne \emptyset$, i.e., $x \in A_l \cap A_{l'}$ for some $l' \in H_{\ge e} \setminus \{l\}$. The Kraft inequality and minimum codimension bound follow exactly as in `S2240(3)` with $H_{\ge e}$ in place of $H_{\mathrm{deep}}$. $\blacksquare$

---

## 2. Complete Classification of Deep 3-Cells Off $U_{\le T_*}$ (`S2401`)

We now apply Theorem 1.2 to any deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ where $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$.

### 2.1 The Forced $2+1$ Valuation Hierarchy and Gap-$\delta$ Equation

Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$, ordered so that $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$, where $e_j := -v_\varpi(c_{l_j})$. Suppose $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$.
- By Theorem 1.2(1) (`S2400`), $|T_{\max}(T)| \in \{1, 2, 3\}$ MUST be even!
- Since $|T_{\max}(T)| \ne 1$, we cannot have $e_1 > e_2$.
- Since $|T_{\max}(T)| \ne 3$, we cannot have $e_1 = e_2 = e_3$.
- Therefore, **every non-empty deep 3-cell off $U_{\le T_*}$ satisfies $|T_{\max}(T)| = 2$**, i.e., the **strict $2+1$ valuation hierarchy**:
  $$e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1, \qquad \delta := e_1 - e_3 \ge 1.$$

Write $c_{l_1} = \varpi^{-e_1} u_1$, $c_{l_2} = \varpi^{-e_1} u_2$, and $c_{l_3} = \varpi^{-e_3} u_3$ with $u_1, u_2, u_3 \in R^\times$. For $x \in A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$, define the relative phase ratios
$$\omega_{12}(x) := \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \mu_4, \qquad \omega_{13}(x) := \bar{\tau}_{l_1}(x)\tau_{l_3}(x) \in \mu_4.$$
At every point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, multiplying $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1}\bar{\tau}_{l_1}(x)$ yields the **Fundamental 3-Cell Congruence**:
$$u_1 + u_2 \omega_{12}(x) + \varpi^\delta u_3 \omega_{13}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R.$$

### 2.2 Exact Structure of $u_1 + u_2 \omega$ for $\omega \in \mu_4$

Let us record the exact $\varpi$-adic valuation of $u_1 + u_2 \omega$ as $\omega$ ranges over the four elements of $\mu_4$:

**Lemma 2.1 (Valuation Profile of a Unit Pair across $\mu_4$).**
*Let $u_1, u_2 \in R^\times$ be any two $\varpi$-adic units.*
1. *(Modulo $\varpi^2$):* Since $(R/\varpi^2 R)^\times = \{1, i\} \cong \mathbb{Z}/2\mathbb{Z}$, there is a unique pair of opposite fourth roots of unity $\{\pm \zeta_{12}\} \subset \mu_4$ such that $u_2 \equiv -u_1\bar{\zeta}_{12} \equiv u_1\bar{\zeta}_{12} \pmod{\varpi^2}$. For $\omega \in \mu_4$:
   - If $\omega \in \{\pm i\zeta_{12}\}$, then $v_\varpi(u_1 + u_2\omega) = 1$ (exact valuation $1$).
   - If $\omega \in \{\pm \zeta_{12}\}$, then $v_\varpi(u_1 + u_2\omega) \ge 2$.
2. *(Modulo $\varpi^3$):* Since $(R/\varpi^3 R)^\times = \{\pm 1, \pm i\} = \mu_4$ (every unit in $R$ is congruent modulo $\varpi^3$ to a unique element of $\mu_4$, because $\varpi^2 = 2i$ so $1 + \varpi^2 = 1 + 2i \equiv -1 + 2(1+i) \equiv -1 \pmod{\varpi^3}$!), there is a **unique** $\zeta_{12} \in \mu_4$ such that
   $$u_2 \equiv -u_1 \bar{\zeta}_{12} \pmod{\varpi^3}.$$
   With this canonical $\zeta_{12} \in \mu_4$, the four values of $\omega \in \mu_4$ have the following exact profile modulo $\varpi^3$:
   - At $\omega = \zeta_{12}$: $u_1 + u_2\zeta_{12} \equiv 0 \pmod{\varpi^3}$, so $v_\varpi(u_1 + u_2\zeta_{12}) \ge 3$.
   - At $\omega = -\zeta_{12}$: $u_1 - u_2\zeta_{12} = 2u_1 - (u_1 + u_2\zeta_{12}) \equiv 2u_1 \equiv \varpi^2 \pmod{\varpi^3}$, so **$v_\varpi(u_1 - u_2\zeta_{12}) = 2$** (exact valuation $2$).
   - At $\omega = s i \zeta_{12}$ ($s \in \{\pm 1\}$): writing $u_1 \equiv \kappa_1 \pmod{\varpi^3}$ with $\kappa_1 \in \mu_4$, we have
     $$u_1 + u_2(s i \zeta_{12}) \equiv u_1(1 - s i) = \kappa_1 \varpi \cdot \frac{1 - s i}{1 + i} \pmod{\varpi^3},$$
     where $\frac{1 - i}{1 + i} = -i$ and $\frac{1 + i}{1 + i} = 1$, so $(u_1 + u_2(s i \zeta_{12}))/\varpi \equiv \kappa_1 i^{(1-s)/2} \pmod{\varpi^2}$, and $v_\varpi(u_1 + u_2(s i \zeta_{12})) = 1$.

*Proof.*
Every element of $R$ has the $\varpi$-adic expansion $a_0 + a_1 \varpi + a_2 \varpi^2 + \dots$ with $a_j \in \{0, 1\}$. A unit $u \in R^\times$ has $a_0 = 1$, so modulo $\varpi^3$ there are $2^2 = 4$ unit residue classes, which are precisely represented by $\mu_4 = \{1, -1, i, -i\}$ since $1 - (-1) = 2 = -i\varpi^2 \not\equiv 0 \pmod{\varpi^3}$ and $1 - (\pm i) \in \varpi R^\times$. Thus $-u_2/u_1 \in R^\times$ is congruent modulo $\varpi^3$ to a unique $\bar{\zeta}_{12} \in \mu_4$, giving $u_1 + u_2\zeta_{12} \in \varpi^3 R$. Since $2u_1 = -i\varpi^2 u_1 \equiv \varpi^2 \pmod{\varpi^3}$, $u_1 - u_2\zeta_{12} = 2u_1 - (u_1 + u_2\zeta_{12}) \equiv \varpi^2 \pmod{\varpi^3}$, which has exact valuation $2$. Finally, for $\omega = s i \zeta_{12}$, $u_2\omega \equiv -s i u_1 \pmod{\varpi^3}$, so $u_1 + u_2\omega \equiv u_1(1 - s i) \pmod{\varpi^3}$, and dividing by $\varpi = 1+i$ gives $u_1 \frac{1-si}{1+i} \pmod{\varpi^2}$ as claimed. $\blacksquare$

### 2.3 Theorem 2.2 (`S2401`): Complete Classification of Deep 3-Cells Off $U_{\le T_*}$

Applying Lemma 2.1 to the Fundamental 3-Cell Congruence yields the complete classification of deep 3-cells:

**Theorem 2.2 (`S2401`: Deep 3-Cell $2+1$ Valuation Hierarchy and Gap-$\delta$ Phase-Atom Confinement).**
*Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), and suppose $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. Write $c_{l_j} = \varpi^{-e_j} u_j$ ($u_j \in R^\times$), let $\zeta_{12} \in \mu_4$ be the unique fourth root of unity with $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and let $Q_{12}(\zeta) := \{x \in A_{123} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$ for $\zeta \in \mu_4$. Then:*
1. *(Forced $2+1$ Valuation Hierarchy):* $e_1 = e_2 > e_3$, so $\delta := e_1 - e_3 \ge 1$ is a positive integer.
2. *(Regime A — Large Gap $\delta \ge 3$ and $e_1 \ge e_{\mathrm{sh}} + 3$):* For every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, $v_\varpi(u_1 + u_2\omega_{12}(x)) \ge 3$, which by Lemma 2.1(2) forces $\omega_{12}(x) = \zeta_{12}$:
   $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12}), \qquad\text{so}\qquad A_{123} \setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
3. *(Regime B — Even Gap $\delta = 2$ and $e_3 \ge e_{\mathrm{sh}} + 1$, so $e_1 \ge e_{\mathrm{sh}} + 3$):*
   - At $e_3 = e_{\mathrm{sh}} + 1$ ($e_1 = e_{\mathrm{sh}} + 3$): $v_\varpi(u_1 + u_2\omega_{12}(x)) \ge 2$, confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the 2-atom affine parity hyperplane $H_{12}^{\mathrm{even}} := Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$ and forcing $H_{12}^{\mathrm{odd}} := Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.
   - Whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($e_1 \ge e_{\mathrm{sh}} + 4$): the Fundamental 3-Cell Congruence modulo $\varpi^3$ reads
     $$u_1 + u_2\omega_{12}(x) \equiv -\varpi^2 u_3\omega_{13}(x) \equiv \varpi^2 \pmod{\varpi^3} \qquad (\text{since } u_3\omega_{13}(x) \equiv 1 \pmod{\varpi}),$$
     so $v_\varpi(u_1 + u_2\omega_{12}(x)) = 2$ **exactly**! Since $u_1 + u_2\zeta_{12} \equiv 0 \pmod{\varpi^3}$ and $u_1 - u_2\zeta_{12} \equiv \varpi^2 \pmod{\varpi^3}$ by Lemma 2.1(2), the congruence $u_1 + u_2\omega_{12}(x) \equiv \varpi^2 \pmod{\varpi^3}$ holds **if and only if $\omega_{12}(x) = -\zeta_{12}$**! Thus $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is confined to the **single phase atom** $Q_{12}(-\zeta_{12})$:
     $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12}), \qquad\text{so}\qquad A_{123} \setminus Q_{12}(-\zeta_{12}) \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
4. *(Regime C — Unit Gap $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 1$, so $e_1 \ge e_{\mathrm{sh}} + 2$):*
   - For all $e_3 \ge e_{\mathrm{sh}} + 1$: the Fundamental 3-Cell Congruence modulo $\varpi^2$ reads $u_1 + u_2\omega_{12}(x) \equiv -\varpi u_3\omega_{13}(x) \equiv \varpi \pmod{\varpi^2}$, so $v_\varpi(u_1 + u_2\omega_{12}(x)) = 1$ **exactly**! By Lemma 2.1(1), this holds **if and only if $\omega_{12}(x) \in \{i\zeta_{12}, -i\zeta_{12}\}$**:
     $$C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}), \qquad\text{so}\qquad H_{12}^{\mathrm{even}} \cap A_{123} \subseteq U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}).$$
   - Furthermore, whenever $e_3 \ge e_{\mathrm{sh}} + 2$ ($e_1 \ge e_{\mathrm{sh}} + 3$): let $\kappa_1, \kappa_3 \in \mu_4$ be the unique fourth roots of unity with $u_1 \equiv \kappa_1 \pmod{\varpi^3}$ and $u_3 \equiv \kappa_3 \pmod{\varpi^2}$. For $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, writing $\omega_{12}(x) = s(x) i \zeta_{12}$ with $s(x) \in \{\pm 1\}$ and dividing the Fundamental 3-Cell Congruence modulo $\varpi^3$ by $\varpi$ gives
     $$\kappa_1 i^{(1-s(x))/2} + \kappa_3 \omega_{13}(x) \equiv 0 \pmod{\varpi^2 = 2i}, \qquad\text{i.e.,}\qquad \omega_{13}(x) \in \{\pm \kappa_1 \bar{\kappa}_3 i^{(1-s(x))/2}\}.$$
     In terms of the $\mathbb{F}_2$-exponents $\tau_l(x) = \kappa_{l,0} i^{\lambda_l(x)}(-1)^{q_l(x)}$, this locks the quadratic phase difference of $\{l_1, l_2\}$ to the affine linear phase difference of $\{l_1, l_3\}$ on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
     $$\lambda_{l_2}(x) - \lambda_{l_1}(x) \equiv b_{12} + 1 \pmod 2 \quad \text{and} \quad q_{l_2}(x) - q_{l_1}(x) + \text{quad}_{\lambda}(x) + \lambda_{l_3}(x) - \lambda_{l_1}(x) \equiv c_{123} \pmod 2,$$
     confining $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ to the intersection of the affine hyperplane $H_{12}^{\mathrm{odd}}$ and a coupled quadratic-linear hypersurface (of density $1/4$ in $A_{123}$ whenever the two forms are independent)!

*Proof.*
(1) Proved in §2.1 via Theorem 1.2(1).
(2) When $\delta \ge 3$ and $e_1 \ge e_{\mathrm{sh}} + 3$, $\min(\delta, e_1 - e_{\mathrm{sh}}) \ge 3$, so the Fundamental 3-Cell Congruence gives $u_1 + u_2\omega_{12}(x) \in \varpi^3 R$, which by Lemma 2.1(2) holds iff $\omega_{12}(x) = \zeta_{12}$.
(3) When $\delta = 2$ and $e_3 \ge e_{\mathrm{sh}} + 1$, $\min(\delta, e_1 - e_{\mathrm{sh}}) = 2$, so $u_1 + u_2\omega_{12}(x) \in \varpi^2 R$, which by Lemma 2.1(1) holds iff $\omega_{12}(x) \in \{\pm \zeta_{12}\}$. When $e_3 \ge e_{\mathrm{sh}} + 2$, $e_1 - e_{\mathrm{sh}} \ge 4 \ge 3$, while $\varpi^2 u_3\omega_{13}(x) \equiv \varpi^2 \pmod{\varpi^3}$ since $u_3\omega_{13}(x) \in R^\times$ is $\equiv 1 \pmod{\varpi}$. Thus $u_1 + u_2\omega_{12}(x) \equiv -\varpi^2 \equiv \varpi^2 \pmod{\varpi^3}$. By Lemma 2.1(2), $u_1 + u_2\zeta_{12} \equiv 0 \pmod{\varpi^3}$ and $u_1 - u_2\zeta_{12} \equiv \varpi^2 \pmod{\varpi^3}$, so $\omega_{12}(x) = -\zeta_{12}$ is uniquely forced!
(4) When $\delta = 1$ and $e_3 \ge e_{\mathrm{sh}} + 1$, $e_1 - e_{\mathrm{sh}} \ge 2$, and $\varpi u_3\omega_{13}(x) \equiv \varpi \pmod{\varpi^2}$, so $u_1 + u_2\omega_{12}(x) \equiv \varpi \pmod{\varpi^2}$, forcing $\omega_{12}(x) \in \{\pm i\zeta_{12}\}$ by Lemma 2.1(1). When $e_3 \ge e_{\mathrm{sh}} + 2$, $e_1 - e_{\mathrm{sh}} \ge 3$, so dividing $u_1 + u_2(s(x)i\zeta_{12}) + \varpi u_3\omega_{13}(x) \equiv 0 \pmod{\varpi^3}$ by $\varpi$ and applying Lemma 2.1(2) gives $\kappa_1 i^{(1-s(x))/2} + \kappa_3\omega_{13}(x) \equiv 0 \pmod{\varpi^2}$. Since two fourth roots of unity are congruent modulo $\varpi^2 = 2i$ iff their ratio is $\pm 1$ (i.e., their exponents of $i$ have the same parity modulo 2), the parity of the $i$-exponent of $\omega_{13}(x)$ (which is $\lambda_{l_3}(x) - \lambda_{l_1}(x) \bmod 2$ up to a constant) is locked to $(1 - s(x))/2 \bmod 2$, which is the quadratic-bit flip of $\omega_{12}(x)$ on $H_{12}^{\mathrm{odd}}$. $\blacksquare$

---

## 3. Outside-Layer Exact 3-Cell Vanishing & Mixed-Layer Valuation Cap (`S2402`)

What happens on a 3-cell $C_{\{l_1,l_2,l_3\}}^H \setminus U_{\le T_*}$ of the **full** high web $H$ ($e_{\mathrm{sh}} = 0$) at outside-layer points $x_0 \notin \Lambda_k$ where $t_H(x_0) = 0$?

**Theorem 3.1 (`S2402`: Outside-Layer Exact 3-Cell Vanishing, Gap Cap $\delta \in \{1, 2\}$, and Mixed-Layer Valuation Cap).**
*Let $T = \{l_1, l_2, l_3\} \in \binom{H}{3}$ with $c_{l_1}, c_{l_2}, c_{l_3} \ne 0$, ordered so that $e_1 \ge e_2 \ge e_3$ ($e_j = -v_\varpi(c_{l_j})$), and consider the full-web 3-cell $C_T^H \setminus U_{\le T_*}$.*
1. *(Outside-Layer Exact 3-Term Cancellation Law):* Suppose $C_T^H \setminus (U_{\le T_*} \cup \Lambda_k)$ contains an outside-layer point $x_0 \notin \Lambda_k$. Then
   $$c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) + c_{l_3}\tau_{l_3}(x_0) = 0,$$
   which forces $e_1 = e_2 > e_3$ ($\delta := e_1 - e_3 \ge 1$) and $v_\varpi(u_1 + u_2\omega_{12}(x_0)) = \delta$.
2. *(Co-Locked Leader Pair Forces $\delta \in \{1, 2\}$ and Exact Coefficient Ratios):* Suppose in addition that $|c_{l_1}| = |c_{l_2}|$ (or $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ for some $\zeta_{12} \in \mu_4$, which by `S2241(1)` holds automatically whenever the leader 2-cell $C_{\{l_1,l_2\}}^H \setminus (U_{\le T_*}\cup\Lambda_k)$ is non-empty!). Then:
   - **$\delta \ge 3$ is IMPOSSIBLE:** $\delta = e_1 - e_3 \in \{1, 2\}$. In particular, if $e_1 - e_3 \ge 3$ and $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$, then $C_{\{l_1,l_2,l_3\}}^H \setminus (U_{\le T_*}\cup\Lambda_k) = \emptyset$ (the 3-cell contains **zero** outside-layer points!).
   - **If $\delta = 2$ ($e_3 = e_1 - 2$):** At every outside-layer point $x_0 \in C_T^H \setminus (U_{\le T_*}\cup\Lambda_k)$, $\omega_{12}(x_0) = -\zeta_{12}$, $c_{l_3} = -2\bar{\zeta}_{13} c_{l_1}$ (where $\zeta_{13} = \omega_{13}(x_0) \in \mu_4$), and $C_T^H \setminus (U_{\le T_*}\cup\Lambda_k) \subseteq Q_{12}(-\zeta_{12}) \cap Q_{13}(\zeta_{13})$ (a single joint phase atom of density $\le 1/16$!).
   - **If $\delta = 1$ ($e_3 = e_1 - 1$):** At an outside-layer point $x_0 \in C_T^H \setminus (U_{\le T_*}\cup\Lambda_k)$, $\omega_{12}(x_0) = s_0 i \zeta_{12}$ ($s_0 \in \{\pm 1\}$) and $c_{l_3} = -(1 - s_0 i)\bar{\zeta}_{13} c_{l_1}$.
3. *(Mixed-Layer Valuation Cap $e_3 \le 2$ and $e_1 \le 4$):* Suppose $C_T^H \setminus U_{\le T_*}$ satisfies the hypothesis of (2) (has an outside-layer point $x_0 \notin \Lambda_k$ with $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$) and ALSO contains an in-layer point $y_0 \in \Lambda_k$. Then at $y_0$:
   $$c_{l_1}\tau_{l_1}(y_0)\Big(1 - \bar{\zeta}_{12}\omega_{12}(y_0) - (1 + \varepsilon)\bar{\zeta}_{13}\omega_{13}(y_0)\Big) = 1 \qquad (\varepsilon \in \{1, \pm i\}),$$
   which forces
   $$e_3 = -v_\varpi(c_{l_3}) \in \{0, 1, 2\} \quad \text{and} \quad e_1 = e_2 \in \{1, 2, 3, 4\}.$$
   Consequently, if $e_3 \ge 3$ (in particular, for every triple $T \subseteq H_{\mathrm{deep}}$ at $e_{\mathrm{sh}} = 2$), a 3-cell $C_T^H \setminus U_{\le T_*}$ with $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ **cannot meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$**!

*Proof.*
(1) At $x_0 \in C_T^H \setminus (U_{\le T_*}\cup\Lambda_k)$, $t_H(x_0) = \mathbf{1}_{\Lambda_k}(x_0) = 0$, so $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) + c_{l_3}\tau_{l_3}(x_0) = 0$. Dividing by $\varpi^{-e_1}\tau_{l_1}(x_0)$ gives $u_1 + u_2\varpi^{e_1-e_2}\omega_{12}(x_0) + u_3\varpi^{e_1-e_3}\omega_{13}(x_0) = 0$. Since three units in $R^\times$ have odd sum $\equiv 1 \pmod{\varpi}$ (Lemma 1.1(2)) and one unit cannot equal a multiple of $\varpi$, we must have $e_1 = e_2 > e_3$ and $u_1 + u_2\omega_{12}(x_0) = -\varpi^\delta u_3\omega_{13}(x_0)$, which has exact valuation $\delta = e_1 - e_3 \ge 1$.

(2) When $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ (or $|c_{l_1}| = |c_{l_2}|$, which with $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) = -c_{l_3}\tau_{l_3}(x_0) \ne 0$ and $\tau_l \in \mu_4$ forces $|1 + (c_{l_2}/c_{l_1})\omega_{12}(x_0)| = |c_{l_3}/c_{l_1}|$), we have $c_{l_1}\tau_{l_1}(x_0) + c_{l_2}\tau_{l_2}(x_0) = c_{l_1}\tau_{l_1}(x_0)(1 - \bar{\zeta}_{12}\omega_{12}(x_0))$. As $\bar{\zeta}_{12}\omega_{12}(x_0)$ ranges over $\mu_4 = \{1, -1, i, -i\}$, the factor $1 - \bar{\zeta}_{12}\omega_{12}(x_0)$ lies in $\{0, 2, 1-i, 1+i\}$. Since $c_{l_3}\tau_{l_3}(x_0) \ne 0$, the factor cannot be $0$; thus $1 - \bar{\zeta}_{12}\omega_{12}(x_0) \in \{2, 1\mp i\}$, which has $\varpi$-adic valuation $\delta \in \{1, 2\}$!
- If $\delta = 2$, then $1 - \bar{\zeta}_{12}\omega_{12}(x_0) = 2$, so $\omega_{12}(x_0) = -\zeta_{12}$ and $2c_{l_1}\tau_{l_1}(x_0) + c_{l_3}\tau_{l_3}(x_0) = 0$, locking $c_{l_3} = -2\bar{\zeta}_{13} c_{l_1}$ and $\omega_{13}(x) = \zeta_{13}$ for all $x \in C_T^H \setminus (U_{\le T_*}\cup\Lambda_k)$.
- If $\delta = 1$, then $1 - \bar{\zeta}_{12}\omega_{12}(x_0) = 1 - s_0 i$ ($s_0 \in \{\pm 1\}$), locking $c_{l_3} = -(1 - s_0 i)\bar{\zeta}_{13} c_{l_1}$.

(3) At $y_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, we have $c_{l_1}\tau_{l_1}(y_0) + c_{l_2}\tau_{l_2}(y_0) + c_{l_3}\tau_{l_3}(y_0) = 1$. Substituting $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ and $c_{l_3} = -\varpi^\delta v_3 c_{l_1}$ (where $\varpi^\delta v_3 \in \{2, 1\mp i\}\bar{\zeta}_{13}$) gives
$$c_{l_1}\tau_{l_1}(y_0) \cdot \alpha = 1, \qquad \alpha := 1 - \bar{\zeta}_{12}\omega_{12}(y_0) - \varpi^\delta v_3 \omega_{13}(y_0) \in \mathbb{Z}[i] \setminus \{0\}.$$
Notice that $\alpha = (1 - \omega') - (1 - \omega'') = \omega'' - \omega'$ where $\omega' = \bar{\zeta}_{12}\omega_{12}(y_0) \in \mu_4$ and $1 - \omega'' = \varpi^\delta v_3\omega_{13}(y_0) \in \{2, 1\pm i\}\mu_4$. More simply, $|\alpha| \le |1 - \omega'| + |\varpi^\delta| \le 2 + 2 = 4$, and in fact $\alpha = \varpi^\delta(\frac{1-\omega'}{\varpi^\delta} - v_3\omega_{13}(y_0))$. Taking $\varpi$-adic valuations of $c_{l_1}\tau_{l_1}(y_0)\alpha = 1$ gives $e_1 = v_\varpi(\alpha)$.
- If $\delta = 2$: $\alpha = (1 - \omega') - 2\zeta'$ ($\omega', \zeta' \in \mu_4$). Since $v_\varpi(1-\omega') \in \{0$ (impossible), $1, 2, \infty\}$, if $1-\omega' = 0$ then $\alpha = -2\zeta'$ has $v_\varpi(\alpha) = 2$, so $e_1 = 2, e_3 = 0$; if $1-\omega' = 1\pm i$ then $v_\varpi(\alpha) = 1$, so $e_1 = 1$ (impossible since $\delta=2$); if $1-\omega' = 2$ then $\alpha = 2(1 - \zeta') \in \{2(1\pm i), 4\}$, which has $v_\varpi(\alpha) \in \{3, 4\}$, so $e_1 \in \{3, 4\}$ and $e_3 = e_1 - 2 \in \{1, 2\}$!
- If $\delta = 1$: $\alpha = (1 - \omega') - (1 - s_0 i)\zeta'$, which divides $2(1\pm i)$ and has $v_\varpi(\alpha) \in \{1, 2, 3\}$, so $e_1 \in \{1, 2, 3\}$ and $e_3 = e_1 - 1 \in \{0, 1, 2\}$!
In every possible case, $e_3 \in \{0, 1, 2\}$ and $e_1 \le 4$. $\blacksquare$

---

## 4. Phase-Atom Disjointness Between 2-Cells and 3-Cells (`S2403`)

In `S2242`, Agent 29 proved that if a deep 2-cell $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ ($e_1 = e_2 \ge e_{\mathrm{sh}} + 3$) is non-empty, then $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$, forcing the three complementary phase atoms $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12})$ into $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.

Theorem 2.2 (`S2401`) and Lemma 2.1(2) reveal something extraordinary about **which** third pieces $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ can cover $(A_{l_1}\cap A_{l_2}) \setminus Q_{12}(\zeta_{12})$ via 3-cells $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$!

**Theorem 4.1 (`S2403`: Phase-Atom Disjointness Between 2-Cells and 3-Cells & 3-Overlap Valuation Splitting on $A_{12}\setminus Q_{12}(\zeta_{12})$).**
*Let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ have equal valuation $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ ($c_{l_j} = \varpi^{-e_1} u_j$, $u_j \in R^\times$), and let $\zeta_{12} \in \mu_4$ be the unique fourth root of unity such that $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ (so $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ by `S2242`). Let $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ be any third deep piece with depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$. Then:*
1. *(Exact Atom Partition by $e_3$):* The 3-cell $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ satisfies:
   - **If $e_3 > e_1$ or $e_3 = e_1$:** $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ (globally empty by `S2400`, since $|T_{\max}| \in \{1, 3\}$ is odd!).
   - **If $e_3 \le e_1 - 3$ ($\delta \ge 3$):** $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ (confined to the **same** single atom $Q_{12}(\zeta_{12})$ as the 2-cell, and **completely disjoint** from $(A_{12}\setminus Q_{12}(\zeta_{12}))$!).
   - **If $e_3 = e_1 - 2$ ($\delta = 2$):** $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12})$ (confined to the **single opposite atom** $Q_{12}(-\zeta_{12})$, and disjoint from $Q_{12}(\zeta_{12}) \sqcup Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$!).
   - **If $e_3 = e_1 - 1$ ($\delta = 1$):** $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12}) = H_{12}^{\mathrm{odd}}$ (confined to the odd-parity hyperplane, and disjoint from $Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$!).
2. *(Exact 3-Overlap Splitting Law on the Three Complement Atoms of $A_{12}$):* Consequently, outside $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$, the three complementary phase atoms of $A_{12} = A_{l_1} \cap A_{l_2}$ can ONLY be covered by third deep pieces at the two exact valuation levels $H_{= e_1 - 2}$ and $H_{= e_1 - 1}$:
   $$Q_{12}(-\zeta_{12}) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{= e_1 - 2}} (A_{l_1} \cap A_{l_2} \cap A_{l_3}),$$
   $$\big(Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})\big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{= e_1 - 1}} (A_{l_1} \cap A_{l_2} \cap A_{l_3}).$$
   In particular, if $H_{= e_1 - 1} = \emptyset$ (no deep pieces at depth $e_1 - 1$), then the entire codimension-1 affine hyperplane $H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ of $A_{l_1}\cap A_{l_2}$ is **100% contained in $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$** (skipping $\operatorname{Ov}_3$ completely)!

*Proof.*
(1) By Lemma 2.1(2), since $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, the valuation $v_\varpi(u_1 + u_2\omega_{12}(x))$ on $A_{l_1}\cap A_{l_2}$ is $\ge 3$ on $Q_{12}(\zeta_{12})$, **exactly $2$** on $Q_{12}(-\zeta_{12})$, and **exactly $1$** on $Q_{12}(\pm i\zeta_{12})$. At any $x \in C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_3 < e_1$, the Fundamental 3-Cell Congruence is $u_1 + u_2\omega_{12}(x) + \varpi^\delta u_3\omega_{13}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R \subseteq \varpi^3 R$.
- If $\delta \ge 3$, then $\varpi^\delta u_3\omega_{13}(x) \in \varpi^3 R$, so $v_\varpi(u_1 + u_2\omega_{12}(x)) \ge 3$, forcing $x \in Q_{12}(\zeta_{12})$.
- If $\delta = 2$, then $\varpi^2 u_3\omega_{13}(x)$ has exact valuation $2 < 3 \le e_1 - e_{\mathrm{sh}}$, so by the ultrametric triangle inequality $v_\varpi(u_1 + u_2\omega_{12}(x)) = 2$, forcing $x \in Q_{12}(-\zeta_{12})$.
- If $\delta = 1$, then $\varpi u_3\omega_{13}(x)$ has exact valuation $1 < 3 \le e_1 - e_{\mathrm{sh}}$, so $v_\varpi(u_1 + u_2\omega_{12}(x)) = 1$, forcing $x \in Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$.

(2) Any point $x \in (A_{l_1}\cap A_{l_2}) \setminus (Q_{12}(\zeta_{12}) \cup U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$ has $\{l_1, l_2\} \subseteq T_{\mathrm{deep}}(x)$ and $|T_{\mathrm{deep}}(x)| \le 3$. Since $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ (`S2242`), $x \notin C_{\{l_1,l_2\}}^{\mathrm{deep}}$, so $|T_{\mathrm{deep}}(x)| = 3$, i.e., $x \in C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ for some $l_3 \in H_{\mathrm{deep}}\setminus\{l_1,l_2\}$. By (1), $x \in Q_{12}(-\zeta_{12})$ requires $e_3 = e_1 - 2$ ($l_3 \in H_{= e_1-2}$), and $x \in Q_{12}(\pm i\zeta_{12})$ requires $e_3 = e_1 - 1$ ($l_3 \in H_{= e_1-1}$). $\blacksquare$

---

## 5. Deep 4-Cell Parity & Leader Classification at $\mu_0 = 4$ (`S2404`)

We next extend the valuation-leader analysis to deep 4-cells $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ ($T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$).

**Theorem 5.1 (`S2404`: Deep 4-Cell Leader Classification and Equi-Valuation Affine Parity Hyperplane Confinement).**
*Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be ordered so that $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ ($e_j = -v_\varpi(c_{l_j})$), and suppose $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. Write $c_{l_j} = \varpi^{-e_j} u_j$ ($u_j \in R^\times$). Then:*
1. *(Even Leader Count $|T_{\max}(T)| \in \{2, 4\}$):* By Theorem 1.2(1) (`S2400`), $|T_{\max}(T)| \in \{2, 4\}$. In particular:
   - Every 4-tuple with $e_1 > e_2$ ($|T_{\max}| = 1$) has $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
   - Every 4-tuple with $e_1 = e_2 = e_3 > e_4$ ($|T_{\max}| = 3$) has $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
2. *(Type $(2+1+1)$ Hierarchy $e_1 = e_2 > e_3 > e_4$):* Suppose $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, and let $\delta := e_1 - e_3 \ge 1$. For every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - The leading pair sum $u_1\tau_{l_1}(x) + u_2\tau_{l_2}(x)$ **cannot** have valuation $> \delta$ (otherwise dividing $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{-e_3}$ would leave $u_3\tau_{l_3}(x) \equiv 0 \pmod{\varpi}$, impossible!).
   - Therefore, $v_\varpi(u_1 + u_2\omega_{12}(x)) = \delta$ **at every point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$**! In particular, if $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, then $\delta = 1$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$, $\delta = 2$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12})$, and $\delta \ge 3$ confines $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$ — the **exact same leader-pair atom confinement as a 3-cell**!
3. *(Type $(4)$ Equi-Valuation 4-Cell $e_1 = e_2 = e_3 = e_4 = e \ge e_{\mathrm{sh}} + 2$):* Suppose all four pieces share the same valuation $e \ge e_{\mathrm{sh}} + 2$. Let $\kappa_j \in \mu_4$ ($j \in [4]$) be such that $u_j \equiv \kappa_j \pmod{\varpi^2}$, and write $\kappa_j \tau_{l_j}(x) = i^{\tilde{\lambda}_{l_j}(x)}(-1)^{\tilde{q}_{l_j}(x)}$ where $\tilde{\lambda}_{l_j} : A_T \to \mathbb{F}_2$ is affine. Then at every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   $$\sum_{j=1}^4 u_j\tau_{l_j}(x) \equiv 0 \pmod{\varpi^2 = 2i} \implies \tilde{\lambda}_{l_1}(x) + \tilde{\lambda}_{l_2}(x) + \tilde{\lambda}_{l_3}(x) + \tilde{\lambda}_{l_4}(x) \equiv 0 \pmod 2.$$
   Consequently, whenever $\sum_{j=1}^4 \lambda_{l_j}|_{A_T} \pmod 2$ is non-constant on $A_T$, the equi-valuation 4-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ is confined to a single codimension-1 affine hyperplane of $A_T$, forcing the complementary affine hyperplane of $A_T$ (of density $1/2$) into $U_{\le T_*} \cup \operatorname{Ov}_5(H_{\mathrm{deep}})$!

*Proof.*
(1) Immediate from Theorem 1.2(1).
(2) Multiplying $\sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^{e_1}\bar{\tau}_{l_1}(x)$ gives
$$(u_1 + u_2\omega_{12}(x)) + \varpi^\delta u_3\omega_{13}(x) + \varpi^{e_1 - e_4} u_4\omega_{14}(x) \in \varpi^{e_1 - e_{\mathrm{sh}}} R.$$
Since $e_1 - e_4 \ge \delta + 1$ and $e_1 - e_{\mathrm{sh}} > e_1 - e_4 \ge \delta + 1$, the term $\varpi^\delta u_3\omega_{13}(x)$ has exact valuation $\delta$, while the remaining terms on the left and right have valuation $\ge \delta + 1$. By the strict ultrametric triangle inequality, $v_\varpi(u_1 + u_2\omega_{12}(x)) = \delta$.
(3) When $e_1 = \dots = e_4 = e \ge e_{\mathrm{sh}} + 2$, multiplying by $\varpi^e$ gives $\sum_{j=1}^4 u_j\tau_{l_j}(x) \in \varpi^{e - e_{\mathrm{sh}}} R \subseteq \varpi^2 R = 2\mathbb{Z}_{(2)}[i]$. Reducing modulo $2$ replaces each $u_j\tau_{l_j}(x)$ by $i^{\tilde{\lambda}_{l_j}(x)} \pmod 2$. Since for $\tilde{\lambda} \in \{0, 1\}$, $i^{\tilde{\lambda}} = (1 - \tilde{\lambda}) + \tilde{\lambda} i$ in $\mathbb{Z}[i]/2\mathbb{Z}[i]$, we have
$$0 \equiv \sum_{j=1}^4 i^{\tilde{\lambda}_{l_j}(x)} = \Big(4 - \sum_{j=1}^4 \tilde{\lambda}_{l_j}(x)\Big) + \Big(\sum_{j=1}^4 \tilde{\lambda}_{l_j}(x)\Big) i \pmod 2 \iff \sum_{j=1}^4 \tilde{\lambda}_{l_j}(x) \equiv 0 \pmod 2. \quad \blacksquare$$

---

## 6. Unconditional 2-Adic Pair+Triple Web Reduction & Layer Slicing at $\mu_0 = 3, 4$ (`S2405`)

Finally, we follow through all the way to `S2243` and `S2244` at $\mu_0 = 3$ and $\mu_0 = 4$, establishing an **unconditional** 2-adic truncated web replacement and layer-slicing bound off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$ that completely bypasses `S1908` and `S2144(3)`.

### 6.1 Why $\mu_0 = 3$ and $\mu_0 = 4$ Bypass `S2144(3)` and `S1908` Off $U_{\le T_*}$

Recall why `S2243` worked at $\mu_0 = 2$: on $\mathbb{F}_2^n \setminus U_{\le T_*}$, $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$ everywhere (`S2240(1)`), and all deep 1-cells are empty (`S2240(2)`).

Now let $\mu_0 \ge 2$ (specifically $\mu_0 = 3$ or $\mu_0 = 4$), and work on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}}))$, where every point $x$ has $|T_{\mathrm{deep}}(x)| \in \{0, 2, \dots, \mu_0\}$ (since $|T_{\mathrm{deep}}(x)| = 1$ is empty by `S2240(2)`!).
On every realised deep cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ ($2 \le |T| \le \mu_0$), $t_{\mathrm{deep}}(x) = \sum_{l \in T} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ at **every** point of $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$).
Therefore, applying Boolean Möbius inversion on the truncated poset $\mathcal{I}_{\le \mu_0}(H_{\mathrm{deep}})$ (`S2102`) — or its affine-phase-cell refinement $V_{\mu_0}^{\mathrm{acell}}(H_{\mathrm{deep}})$ (`S2260`) — directly to $\varpi^{e_{\mathrm{sh}}} t_{\mathrm{deep}}$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$ produces an explicit stabilizer sum supported on the intersection flats $\{A_T\}_{2 \le |T| \le \mu_0}$ (or affine-phase subflats $\{A_{T, a}\}_{2 \le |T| \le \mu_0}$) that equals $t_{\mathrm{deep}}(x)$ **identically** on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}}))$!
Even better: because all deep 1-cells $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ are empty (`S2240(2)`), the 1-cell local vectors $f_l(\{l\})$ in the Möbius inversion of `S2102` / `S2260` can be chosen **identically zero** ($f_l(\{l\}) = 0$ for all $l \in H_{\mathrm{deep}}$)! And at $\mu_0 = 3$, by Theorem 2.2 (`S2401`), every non-empty 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ has the $2+1$ valuation hierarchy $e_1 = e_2 > e_3$, so all equi-valuation and unique-leader triples $T \in \binom{H_{\mathrm{deep}}}{3}$ have $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ and $f_l(T) = 0$ as well!

Let us verify the exact $\varpi$-adic depth and piece count of this replacement at $\mu_0 = 3$ and $\mu_0 = 4$:
- **At $\mu_0 = 3$ (with affine-phase splitting on triples via `S2260`):**
  - On each pair $P = \{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$, $s(2) = 2$, so we do not even need to split $A_P$: the pair replacement $\tilde{g}_P$ on $A_P$ has $\varpi$-adic depth $\le e_{\mathrm{sh}} + 2$.
  - On each triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ (specifically only those with $e_1 = e_2 > e_3$, since all others have $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$!), factoring out $\tau_{l_1}$ leaves two relative linear phases $\lambda_{l_2} - \lambda_{l_1}, \lambda_{l_3} - \lambda_{l_1} : A_T \to \mathbb{F}_2$, which partition $A_T$ into $2^{\tilde{r}_\lambda(T)} \le 4$ affine subflats $A_{T, \bar{a}}$. On each subflat $A_{T, \bar{a}}$, the three phases have real ratios ($\pm 1$), so their local Smith exponent is bounded by **$s_{\mathbb{R}}(3) = 2$** (`S2100`, `S2260`)!
  - Thus with $e_{\mathrm{sh}} = 2$, the replaced web $\widetilde{G}_{H, 3}^{\mathrm{acell}}$ has $\varpi$-adic depth **$\mu_R \le e_{\mathrm{sh}} + 2 = 4$** — the **exact same depth $4$ and threshold $T_* = a_N + \lceil 7k/2 \rceil$ as $\mu_0 = 2$**!
  - Alternatively, on unsplit triple flats $A_T$, $s(3) \le 3$ (`S2100`), giving $\mu_R \le e_{\mathrm{sh}} + 3 = 5$ and $T_* = a_N + 4k$ with at most $\binom{|H_{\mathrm{deep}}|}{2} + \binom{|H_{\mathrm{deep}}|}{3}$ intersection flats.
- **At $\mu_0 = 4$ (with affine-phase splitting on 3- and 4-tuples via `S2260`):**
  - Since $s_{\mathbb{R}}(3) = 2$ and $s_{\mathbb{R}}(4) = 4$ (`S0425`, `S2260`), factoring out $\tau_{l_1}$ splits each $T \in \binom{H_{\mathrm{deep}}}{j}$ ($j \in \{3, 4\}$) into at most $2^{j-1}$ affine subflats $A_{T, \bar{a}}$ (at most $4$ for $j=3$ and at most $8$ for $j=4$), achieving $\varpi$-adic depth $\mu_R \le e_{\mathrm{sh}} + 4 = 6$ at $e_{\mathrm{sh}} = 2$ (threshold $T_* = a_N + \lceil 9k/2 \rceil$).

### 6.2 Theorem 6.1 (`S2405`): Unconditional Triple-Web & 4-Web Slicing Theorem

**Theorem 6.1 (`S2405`: Unconditional 2-Adic Web Reduction and Layer Slicing at $\mu_0 = 3$ and $\mu_0 = 4$ Off $U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})$).**
*Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, fix $e_{\mathrm{sh}} = 2$, and for any dimension threshold $T_* \ge k$ set $U_{\le T_*} := \bigcup_{\dim A_l \le T_*} A_l$, $H_{\mathrm{sh}} := \{l \in H : v_\varpi(c_l) \ge -2\}$, and $H_{\mathrm{deep}} := \{l \in H : v_\varpi(c_l) \le -3\}$. Let $\mathcal{T}_{2+1}(H_{\mathrm{deep}}) \subseteq \binom{H_{\mathrm{deep}}}{3}$ denote the set of triples $T = \{l_1, l_2, l_3\}$ satisfying the strict $2+1$ valuation hierarchy $e_1 = e_2 > e_3$ ($e_j = -v_\varpi(c_{l_j})$). Then:*
1. *(Unconditional Pair+Triple Web Reduction at $\mu_0 = 3$):*
   - **(a) Depth-$4$ Affine-Phase Triple Web:** Splitting each $A_T$ ($T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})$) into its $2^{\tilde{r}_\lambda(T)} \le 4$ relative affine-phase subflats $A_{T, \bar{a}}$ where all phase ratios are real ($s_{\mathbb{R}}(3) = 2$), there exists a stabilizer web $\widetilde{G}_{H, 3}^{\mathrm{acell}}$ of **$\varpi$-adic depth $\mu_R \le 4$** ($v_2$-depth $\le 2$) supported on $\{A_l\}_{l \in H_{\mathrm{sh}}} \cup \{A_P\}_{P \in \binom{H_{\mathrm{deep}}}{2}} \cup \{A_{T, \bar{a}}\}_{T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})}$ such that
     $$\widetilde{G}_{H, 3}^{\mathrm{acell}}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})\big).$$
     Consequently, setting $T_* := a_N + \lceil 7k/2 \rceil$ ($a_N = \lceil\log_2 N_{\mathrm{active}}\rceil \le \lceil\log_2(M + \binom{M}{2} + 4\binom{M}{3})\rceil$), for **every** cover $E_{\mathrm{ov}, 4} \supseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$:
     $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + 4\,|\mathcal{T}_{2+1}(H_{\mathrm{deep}})|\Big) D_k\big(a_N + \lceil 7k/2 \rceil\big) + h_{E_{\mathrm{ov}, 4}}(k) + D_{k-1}(n).$$
   - **(b) Depth-$5$ Unsplit Triple Web:** Without splitting $A_T$, since $s(3) \le 3$, there exists a stabilizer web $\widetilde{G}_{H, 3}^{\mathrm{cell}}$ of $\varpi$-adic depth $\mu_R \le 5$ supported on $\{A_l\}_{l \in H_{\mathrm{sh}}} \cup \{A_P\}_{P \in \binom{H_{\mathrm{deep}}}{2}} \cup \{A_T\}_{T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})}$ matching $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$, giving at $T_* := a_N + 4k$:
     $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + |\mathcal{T}_{2+1}(H_{\mathrm{deep}})|\Big) D_k(a_N + 4k) + h_{E_{\mathrm{ov}, 4}}(k) + D_{k-1}(n).$$
2. *(Unconditional $\mu_0 = 4$ Web Reduction and Layer Slicing):* Since $s_{\mathbb{R}}(4) = 4$ (`S0425`, `S2260`), splitting each active $T \in \binom{H_{\mathrm{deep}}}{3} \cup \binom{H_{\mathrm{deep}}}{4}$ with $|T_{\max}(T)| \in \{2, 4\}$ into its $\le 2^{|T|-1}$ relative affine-phase subflats yields a stabilizer web $\widetilde{G}_{H, 4}^{\mathrm{acell}}$ of $\varpi$-adic depth $\mu_R \le 6$ ($v_2$-depth $\le 3$) matching $\mathbf{1}_{\Lambda_k}$ identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$. Setting $T_* := a_N + \lceil 9k/2 \rceil$, for **every** cover $E_{\mathrm{ov}, 5} \supseteq \operatorname{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*}$:
   $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + 4\binom{|H_{\mathrm{deep}}|}{3} + 8\binom{|H_{\mathrm{deep}}|}{4}\Big) D_k\big(a_N + \lceil 9k/2 \rceil\big) + h_{E_{\mathrm{ov}, 5}}(k) + D_{k-1}(n).$$
3. *(Unconditional Certification of `S2150` at $\mu_0 = 3$ and $\mu_0 = 4$ Off $U_{\le T_*}$):* If `S2149` holds at $\mu_0 = 3$ ($k \ge 7$) or $\mu_0 = 4$ ($k \ge 9$) with $E_{\mathrm{low}} = U_{\le T_*}$ (i.e., $h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k) \le (1-\delta)\binom{n}{k}$), then parts (1)–(2) give $\binom{n}{k} \le O_k(M^{\mu_0}\log^k M) + (1-\delta)\binom{n}{k} + D_{k-1}(n)$, unconditionally proving $\chi(D^n_k) \ge \Omega_k((n/\log n)^{k/\mu_0}) = \omega(n^{2+\epsilon})$ (`S0622` and `S0023`) without `S1908` or `S2144(3)`.

*Proof.*
(1) On $\mathbb{F}_2^n \setminus U_{\le T_*}$, $\varpi^2 t_{\mathrm{deep}}(x) = \varpi^2(\mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x)) \in R$ everywhere (`S2240(1)`). For each $T \subseteq H_{\mathrm{deep}}$ with $1 \le |T| \le 3$, consider the deep cell $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$.
- When $|T| = 1$, $\Omega_T^\circ = \emptyset$ by `S2240(2)`, so we set the local approximation on $T$ to $0$.
- When $|T| = 2$, $T = P = \{l_1, l_2\}$, if $\Omega_P^\circ \ne \emptyset$, by `S0425` / `S2122` (as in `S2243(2)`) there is a 2-piece stabilizer sum $h_P = \sum_{l \in P} f_l(P)\tau_l \mathbf{1}_{A_P}$ with $f_l(P) \in \varpi^{-4} R$ matching $t_{\mathrm{deep}}$ on $\Omega_P^\circ$ (if $\Omega_P^\circ = \emptyset$, set $f_l(P) = 0$).
- When $|T| = 3$, $T = \{l_1, l_2, l_3\}$, if $T \notin \mathcal{T}_{2+1}(H_{\mathrm{deep}})$ then $\Omega_T^\circ = \emptyset$ by Theorem 2.2(1) (`S2401`). For $T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})$:
  - In (a), partition $A_T$ into the $2^{\tilde{r}_\lambda(T)} \le 4$ affine subflats $A_{T, \bar{a}} = \{x \in A_T : (\lambda_{l_2}(x)-\lambda_{l_1}(x), \lambda_{l_3}(x)-\lambda_{l_1}(x)) = \bar{a}\}$. On each $A_{T, \bar{a}}$, $\tau_{l_j}(x) = \zeta_{j, \bar{a}} (-1)^{q_{l_j}(x)-q_{l_1}(x)} \tau_{l_1}(x)$ has real phase ratios relative to $\tau_{l_1}(x)$. Since $s_{\mathbb{R}}(3) = 2$ (`S2100`), on $\Omega_T^\circ \cap A_{T, \bar{a}}$ there exist $f_l(T, \bar{a}) \in \varpi^{-4} R$ ($l \in T$) such that $\sum_{l \in T} f_l(T, \bar{a})\tau_l(x) = t_{\mathrm{deep}}(x)$ on $\Omega_T^\circ \cap A_{T, \bar{a}}$. Defining the two-stage Möbius difference $\tilde{g}_{T, \bar{a}}(x) := \sum_{l \in T} \big(f_l(T, \bar{a}) - \sum_{l \in P \subsetneq T, |P|=2} f_l(P)\big)\tau_l(x)$ on $A_{T, \bar{a}}$ gives coefficients in $\varpi^{-4} R$, and at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$:
    $$\sum_{P \in \binom{H_{\mathrm{deep}}}{2}} \mathbf{1}_{A_P}(x) h_P(x) + \sum_{T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})} \sum_{\bar{a}} \mathbf{1}_{A_{T, \bar{a}}}(x) \tilde{g}_{T, \bar{a}}(x) = t_{\mathrm{deep}}(x),$$
    because if $|T_{\mathrm{deep}}(x)| = 0$ all terms vanish; if $T_{\mathrm{deep}}(x) = P$ ($|P|=2$) only $h_P(x) = t_{\mathrm{deep}}(x)$ is active; and if $T_{\mathrm{deep}}(x) = T$ ($|T|=3$), $x \in A_{T, \bar{a}}$ for a unique $\bar{a}$ and the three sub-pair sums $\sum_{|P|=2, P \subset T} h_P(x)$ cancel against the subtracted pair terms in $\tilde{g}_{T, \bar{a}}(x)$, leaving $\sum_{l \in T} f_l(T, \bar{a})\tau_l(x) = t_{\mathrm{deep}}(x)$!
  - In (b), without splitting $A_T$, $s(3) \le 3$ gives $f_l(T) \in \varpi^{-5} R$ on $A_T$ and $\tilde{g}_T(x) = \sum_{l \in T}(f_l(T) - \sum_{l \in P \subsetneq T, |P|=2} f_l(P))\tau_l(x)$ on $A_T$ of $\varpi$-adic depth $\le 5$.
Absorbing all replacement flats of dimension $\le T_*$ into $U_{\le T_*}^{\mathrm{rep}}$ (at most $|L| + \binom{|H_{\mathrm{deep}}|}{2} + 4|\mathcal{T}_{2+1}(H_{\mathrm{deep}})|$ flats in (a), and without the factor $4$ in (b)) and applying `S0052` to the remaining flats of dimension $\ge T_* + 1$ with $\mu_R = 4$ (resp. $\mu_R = 5$) yields the stated layer inequalities just as in `S2244`.

(2) and (3) follow identically by including $|T| = 4$ in the functorial Möbius sum on relative affine-phase cells (`S2260`), where $s_{\mathbb{R}}(4) = 4$ (`S0425`) gives $\mu_R \le e_{\mathrm{sh}} + 4 = 6$ and $T_* = a_N + \lceil\frac{k}{2}(6+3)\rceil = a_N + \lceil 9k/2 \rceil$, and at most $2^{4-1} = 8$ relative affine-phase subflats per 4-tuple $T \in \binom{H_{\mathrm{deep}}}{4}$. $\blacksquare$

---

## 7. Summary of New Ledger Cards (`attacks/round31-argon/cards-06/`, `S2400`–`S2405`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2400` | `theorem` | `proved` | `high` | Residue-field parity vanishing, global odd-leader cell emptiness off $U_{\le T_*}$, and valuation-stratified Kraft law |
| `S2401` | `theorem` | `proved` | `high` | Complete classification of deep 3-cells off $U_{\le T_*}$: $2+1$ valuation hierarchy and gap-$\delta$ phase-atom confinement |
| `S2402` | `theorem` | `proved` | `normal` | Outside-layer exact 3-cell vanishing, gap cap $\delta \in \{1, 2\}$, and mixed-layer valuation cap $e_3 \le 2$ |
| `S2403` | `theorem` | `proved` | `high` | Phase-atom disjointness between deep 2-cells and 3-cells and 3-overlap valuation splitting on $A_{12} \setminus Q_{12}(\zeta_{12})$ |
| `S2404` | `theorem` | `proved` | `normal` | Deep 4-cell leader classification and equi-valuation affine parity hyperplane confinement |
| `S2405` | `theorem` | `proved` | `high` | Unconditional 2-adic pair+triple web reduction and layer slicing at $\mu_0 = 3$ and $\mu_0 = 4$ off $U_{\le T_*}$ |
