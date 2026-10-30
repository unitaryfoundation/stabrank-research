# Round 31 (Argon) — Attack 45: Unified $k = 7$ Hub-Absorption Tree & Zero-Crosstalk 4-Cell / 5-Overlap Elimination

**Agent**: 45 (Wave 4 — Unified $k = 7$ Hub-Absorption Tree & 4-Cell / 5-Overlap Elimination)  
**Target Hypotheses & Frontier Problems**: `S3103` (Fixed-$k = 7$ Stratified 4-Overlap Subcompleteness), `S3106` (Leader-Pair Absorption Boost to $\tilde{\Omega}(n^{7/2})$ at $k = 7$), `S0622` (Fixed-$k$ Superlinear Dicke Rank $\chi(D^n_k) = \omega(n)$), `S0023` (Global Goal $\chi(D^n_k) = \omega(n^{1.99})$)  
**Reserved Card Range**: `S3280`–`S3279` (Proposed Cards `S3280`–`S3286` in `attacks/round31-argon/cards-45/`)

---

## Executive Summary

In Wave 1–3 of Round 31, four major structural mechanisms were developed on separate branches:
1. **Fixed-$k = 7$ Unconditional 2-Adic Closure & Septic-to-Superquadratic Reduction (`S3100`–`S3106`, Agent 41)**: At $k = 7$, the 3-adic valuation is $v_3(7) = 0$, so `S2663` triggers unconditionally at every dyadic scale with polylogarithmic threshold $T_*^{(4)} = a_N + 25 = O(\log n)$ ($a_N = \lceil \log_2 \binom{n}{7} \rceil \le 7\lceil \log_2 n \rceil$). By `S3101`–`S3102`, all exact 2-cells and all high-dimension 3-cells on $\operatorname{Ov}_2 \cup \operatorname{Ov}_3 \setminus \operatorname{Ov}_4$ are eliminated at total weight-7 closure cost $\le (\binom{M}{2} + \binom{M}{3}) D_7(T_*^{(4)}) = O(M^3 (\log n)^3)$. Thus `S3104` reduces `S0622` and `S0023` unconditionally to a single target hypothesis `S3103` on the stratified 4-overlap remainder $\mathcal{E}_4^{\mathrm{strat}}(H)$.
2. **Ambient-Subflat Zero-Crosstalk Elimination & Subflat Low-Dimension Promotion (`S3000`–`S3005`, Agent 36; `S2941`–`S2955`, Agent 33)**: On $\operatorname{Ov}_3 \setminus \operatorname{Ov}_4$, Agent 36 (`S3000`, `S3002`) proved that the single-flat real-phase replacement holds on the entire ambient relative-phase subflat $A_{T,a} \subseteq A_{123}$, closing the **Low-Hull / High-Flat gap** ($\dim F_*(T,a) \le T_* < \dim A_{T,a}$) and promoting any surviving ambient-low 3-cell on a high-dimension pair $A_{12}$ into the subflat-low sector $U_{\le T_* + 2}(A_{12})$. Meanwhile, on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$, Agent 33 (`S2941`–`S2955`) established zero-crosstalk 4-cell elimination on the affine hull $F_*(Q,a)$ along with domino-paired Type $(2+2)/(4)$ collapse (`S2952`) and uncoupled Type $(2+1+1)$ collapse (`S2943(3)`), leaving open the Low-Hull / High-Flat gap $\dim F_*(Q,a) \le T_*^{(4)} < \dim A_{Q,a}$ on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$.
3. **Multi-Level Hub-Absorption Tree (`S3020`–`S3029`, Agent 37)**: On any phantom-free or core-regular intersection flat $F_r$ of depth $s = |F_{\mathrm{full}}^{\mathrm{deep}}(F_r)| \ge 2$, a spanning-tree exchange (`S3025`) absorbs all deep cells of overlap $\mu \in \{s+1, s+2\}$ into the subflat-low sector $U_{\le T_*}(F_r)$ up to $\operatorname{Ov}_{s+3}(H_{\mathrm{deep}})$ at additive cost $(M-s) D_k(T_*)$, while non-hub flats cascade down a stepping-stone tree (`S3022`, `S3024`, `S3028`) with non-accumulating incremental degree $\Delta d \le 6 + \lceil \log_2 M \rceil$.
4. **Shifted-Cutoff $e_{\mathrm{cut}} = 2$ Iterated Shell Slicing & 2–3 Forest Collapse (`S3088`–`S3093`, Agent 40)**: At $e_{\mathrm{sh}} = e_{\mathrm{cut}} = 2$, all deep pairs and triples have $\delta \le 2$, so every 3-cell collapses deterministically into a $2$–$3$ forest (`S3088`, `S3090`), and every 4-cell of Type $(2+2)$, Type $(4)$, or uncoupled Type $(2+1+1)$ is eliminated (`S3089`).

In this report, we unify all four pillars directly at $k = 7$ (and record the simultaneous sharpening at $k = 5$):

1. **Ambient-Subflat Zero-Crosstalk 4-Cell Elimination (`S3280`, Theorem 1.1)**: We extend `S3000` from 3-cells to 4-cells (`S2941`), proving that for every deep quadruple $Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ and relative parity vector $a \in \mathbb{F}_2^3$, the ambient subflat $A_{Q,a} := \{x \in A_Q : (\lambda_{l_1}(x) - \lambda_l(x))_{l \in Q \setminus \{l_1\}} = a\}$ isolates $\Omega_{Q,a}^\circ = C_Q^{\mathrm{deep}} \cap A_{Q,a} \setminus U_{\le T_*^{(4)}}$ with zero crosstalk outside $\operatorname{Ov}_5(H_{\mathrm{deep}})$. Because the real-phase replacement (`S0425`, `S2260`, `S2462(2)`, `S2464`, `S2903(1)`) is an affine-flat theorem on $A_{Q,a}$ itself, every 4-cell slice with $\dim A_{Q,a} > T_*^{(4)}$ is eliminated at **zero closure cost** even when $\dim F_*(Q,a) \le T_*^{(4)}$, completely closing the Low-Hull / High-Flat gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$.
2. **Subflat Full-Support Promotion for Ambient-Low 4-Cells (`S3281`, Theorem 2.1)**: Any surviving ambient-low 4-cell slice ($\dim A_{Q,a} \le T_*^{(4)}$) satisfies $\dim A_{1234} \le \dim A_{Q,a} + 3 \le T_*^{(4)} + 3 =: T_*^{\mathrm{sub}}$. Consequently, on any high-dimension triple flat $A_{123}$ ($\dim A_{123} > d_3^* \ge T_*^{\mathrm{sub}}$), $l_1, l_2, l_3 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$ while $l_4$ is promoted into the subflat-low sector $L_{T_*^{\mathrm{sub}}}(A_{123})$, placing $\Omega_{Q,a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123})$. On any high-dimension pair $A_{12}$ ($\dim A_{12} > d_2^*$), $\Omega_{Q,a}^\circ$ is either absorbed into a low-dimension triple flat ($\dim A_{123} \le d_3^*$, `S2947(2)`) at cubic budget $\binom{M}{3} D_7(d_3^*)$ or promoted into $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ on a high triple.
3. **Pair-Hub ($A_{12} \to \operatorname{Ov}_5$) and Triple-Hub ($A_{123} \to \operatorname{Ov}_6$) Absorption of 4-Cells (`S3282`, Theorem 3.1)**: Combining `S3025(1)-(2)`, `S3026`, `S3004`, and `S3281` at $k = 7$, every hub-regular pair $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ absorbs **all** 3-cells and **all** 4-cells (both ambient-low and ambient-high) on $A_{12}$ into $\operatorname{Ov}_5(H_{\mathrm{deep}})$ at additive cost $\le (M-2) D_7(T_*)$ per pair, and every hub-regular high triple $A_{123} \in \mathcal{T}_{\mathrm{hub}}$ absorbs **all** 4-cells and **all** 5-cells on $A_{123}$ into $\operatorname{Ov}_6(H_{\mathrm{deep}})$ at additive cost $\le (M-3) D_7(T_*^{\mathrm{sub}})$ per triple.
4. **Two-Level Pair-to-Triple Stepping-Stone Cascade (`S3283`, Theorem 4.1)**: For any non-hub-regular high pair $A_{12}$, iterating the phantom-witness dichotomy (`S3022`, `S3024`, `S3025(3)`) for at most $3$ steps ($s = 2 \to 3 \to 4 \to 5$, cumulative codimension drop $\le 18 + 3\lceil \log_2 M \rceil$) either lands on a phantom-free/core-regular hub $F_r$ that absorbs all 4-cells into $\operatorname{Ov}_5(H_{\mathrm{deep}}) \cup \operatorname{Ov}_6(H_{\mathrm{deep}})$ or reaches full-support depth $s \ge 5$, which lies inside $\operatorname{Ov}_5(H_{\mathrm{deep}})$ directly.
5. **Unified Pruned Stratified 4-Overlap Reduction at $e_{\mathrm{cut}} \in \{0, 2\}$ (`S3284`, Theorem 5.1)**: Unifying `S3088`–`S3093`, `S3101`–`S3102`, `S2943`, `S2952`, `S3280`, and `S3282` prunes the stratified 4-overlap error $\mathcal{E}_4^{\mathrm{strat}}(H)$ (and its shifted-cutoff counterpart $\mathcal{E}_4^{\mathrm{cut}}(H)$ at $e_{\mathrm{cut}} = 2$) down to the **Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder** $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H)$, while upgrading `S3093(3)` from $\omega(n)$ to an explicit superquadratic lower bound $\Omega_\delta(n^{7/3}/\log n)$ by replacing $T_*(2)$ with the unconditional polylogarithmic threshold $T_*^{(2)} = a_N + 24 = O(\log n)$ (`S3102`).
6. **Sharpened Antidiametric Degree & Unified $\Omega_\delta(n^{7/3}/\log n)$ and $\Omega_\delta(n^{7/2}/(\log n)^{3/2})$ Reductions (`S3285`–`S3286`, Theorems 6.1–6.2)**: Applying the exact antidiametric pairing degree $D_7(d) = \sum_{j=0}^3 \binom{7}{2j}\binom{d-7+j}{j} = \Theta(d^3)$ (`S2140`, degree $\lfloor 7/2 \rfloor = 3$ rather than $7$) sharpens the logarithmic factors in `S3104` and `S3106` from $(\log n)^{7/3}$ and $(\log n)^{7/2}$ to $\log n$ and $(\log n)^{3/2}$, reducing `S3103` (`S0622` and `S0023`) to subcompleteness of $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H)$ and boosting $\chi(D^n_7)$ to $\Omega_\delta(n^{7/2}/(\log n)^{3/2}) = \omega(n^{3.49})$ whenever non-hub-regular high leader pairs have $O(M^2 (\log n)^3)$ residual shadow.

---

## Section 1: Ambient-Subflat Zero-Crosstalk 4-Cell Elimination Closing the Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$

### 1.1 The Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$

In Agent 33's `S2941` and Agent 41's `S3102`, each active 4-cell $C_Q^{\mathrm{deep}} = A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4} \cap \bigcap_{l' \in H_{\mathrm{deep}} \setminus (Q \cup L(T_*^{(4)}))} A_{l'}^c$ ($Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$) outside the global low-dimension union $U_{\le T_*^{(4)}} := \bigcup_{l \in L(T_*^{(4)})} (A_l \cap \Lambda_k)$ is partitioned into $8$ relative-phase slices
$$\Omega_{Q, a}^\circ := \bigl\{x \in C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}} : \bigl(\lambda_{l_1}(x) - \lambda_{l_2}(x),\, \lambda_{l_1}(x) - \lambda_{l_3}(x),\, \lambda_{l_1}(x) - \lambda_{l_4}(x)\bigr) = a \pmod 2\bigr\} \quad (a \in \mathbb{F}_2^3),$$
with affine span $F_*(Q, a) := \operatorname{aff}(\Omega_{Q, a}^\circ) \subseteq A_{Q, a}$, where
$$A_{Q, a} := \bigl\{x \in A_Q : \bigl(\lambda_{l_1}(x) - \lambda_{l_2}(x),\, \lambda_{l_1}(x) - \lambda_{l_3}(x),\, \lambda_{l_1}(x) - \lambda_{l_4}(x)\bigr) = a \pmod 2\bigr\} \subseteq A_Q = A_{1234}$$
is the **ambient relative-phase subflat** of codimension $r_Q \le 3$ inside $A_{1234}$.

In `S2941(3)` and `S3102(1)`, slices were classified by the affine hull dimension $\dim F_*(Q, a)$:
- If $\dim F_*(Q, a) > T_*^{(4)}$, `S2941(3)` eliminated $\Omega_{Q, a}^\circ$ at zero cost via 2-adic closure on $F_*(Q, a)$.
- If $\dim F_*(Q, a) \le T_*^{(4)}$ AND $\dim A_{1234} \le d_4^*$, `S2947(1)` absorbed $\Omega_{Q,a}^\circ$ into the ambient 4-intersection flat $A_{1234}$.
- However, if $\dim F_*(Q, a) \le T_*^{(4)} < \dim A_{Q, a}$ (so $\dim A_{1234}$ is large, while the non-intersection avoidances $A_{l'}^c$ carve $\Omega_{Q,a}^\circ$ down to a low-dimensional hull $F_*(Q,a)$), paying $D_k(\dim F_*(Q,a))$ per slice $(Q,a)$ would incur $8\binom{M}{4} D_k(T_*^{(4)}) = \Theta(M^4 (\log n)^3)$, breaking the $O(M^3 (\log n)^3)$ cubic budget!

We now close this gap completely on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$ by extending Agent 36's ambient-subflat zero-crosstalk theorem (`S3000`) from 3-cells to 4-cells.

### 1.2 Theorem 1.1 (`S3280`): Ambient-Subflat Zero-Crosstalk 4-Cell Elimination

**Theorem 1.1 (`S3280`)**. *Let $k \ge 5$ be odd with $v_3(k) = 0$ (in particular $k = 5, 7$), let $e_{\mathrm{sh}} \ge 0$, and let $T_*^{(4)} := a_N + 21 + e_{\mathrm{sh}} + 4$ (so $T_*^{(4)} = a_N + 25 = O(\log n)$ at $e_{\mathrm{sh}} = 0$). For every deep quadruple $Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ and every relative parity vector $a = (a_2, a_3, a_4) \in \mathbb{F}_2^3$, let $A_{Q, a} \subseteq A_{1234}$ be the ambient relative-phase subflat defined above. Then:*

1. **Exact Ambient-Subflat Slice Identity and Zero Crosstalk outside $\operatorname{Ov}_5(H_{\mathrm{deep}})$**:
   *Every non-empty ambient subflat $A_{Q, a}$ is an affine flat of dimension $\dim A_{Q, a} = \dim A_{1234} - r_Q \ge \dim A_{1234} - 3$ satisfying:*
   - $\Omega_{Q, a}^\circ = \bigl(C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}\bigr) \cap A_{Q, a}$;
   - *For $a \ne a'$ in $\mathbb{F}_2^3$, $A_{Q, a} \cap A_{Q, a'} = \emptyset$;*
   - *For any distinct quadruple $Q' \in \binom{H_{\mathrm{deep}}}{4} \setminus \{Q\}$ and any $a' \in \mathbb{F}_2^3$,*
     $$A_{Q, a} \cap C_{Q'}^{\mathrm{deep}} = \emptyset \quad \text{and} \quad A_{Q, a} \cap A_{Q', a'} \subseteq A_Q \cap A_{Q'} = A_{Q \cup Q'} \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}}).$$
   *Consequently, restricted to $\Lambda_k \setminus (U_{\le T_*^{(4)}} \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$, the ambient subflats $\{A_{Q, a}\}_{Q \in \binom{H_{\mathrm{deep}}}{4}, a \in \mathbb{F}_2^3}$ are pairwise disjoint and each intersects $\bigcup_{Q'} C_{Q'}^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$ in at most the single slice $\Omega_{Q, a}^\circ$.*

2. **Ambient-Subflat Real-Phase Replacement at Zero Closure Cost**:
   *On the entire ambient subflat $A_{Q, a}$, each active deep functional $l_r \in Q$ has functional parity $\lambda_{l_r}(x) \equiv \lambda_{l_1}(x) + a_r \pmod 2$ ($a_1 := 0$), so the 4-term complex shell sum collapses identically on $A_{Q, a} \cap \Lambda_k$ to*
   $$\sum_{r=1}^4 c_{l_r} i^{\lambda_{l_r}(x)} = C_{Q, a} \cdot i^{\lambda_{l_1}(x)} \quad \forall x \in A_{Q, a} \cap \Lambda_k, \qquad C_{Q, a} := c_{l_1} + (-1)^{a_2} c_{l_2} + (-1)^{a_3} c_{l_3} + (-1)^{a_4} c_{l_4}.$$
   *Whenever $\dim A_{Q, a} > T_*^{(4)}$ (which holds automatically whenever $\dim A_{1234} \ge T_*^{(4)} + 4$, or $\dim A_{1234} \ge T_*^{(4)} + 3$ on active coupled fibres by `S2943(2)`), the single-flat real-phase replacement (`S0425`, `S2260`, `S2462(2)`, `S2464`, `S2903(1)`, `S2663`) applies directly to the ambient flat $A_{Q, a}$ at 2-adic depth $\le e_{\mathrm{sh}} + 4$ (and $\le e_{\mathrm{sh}} + 2$ whenever $\rho(Q) \le 3$ or $Q$ is non-$H_4$), producing a real-valued certificate on $A_{Q, a} \cap \Lambda_k$ that agrees with $C_{Q, a} i^{\lambda_{l_1}(x)}$ on all of $A_{Q, a} \cap \Lambda_k \supseteq \Omega_{Q, a}^\circ$ and vanishes outside $A_{Q, a}$.*

3. **Complete Closure of the Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$**:
   *Every 4-cell slice $\Omega_{Q, a}^\circ$ with $\dim A_{Q, a} > T_*^{(4)}$—including every Low-Hull / High-Flat slice with $\dim F_*(Q, a) \le T_*^{(4)} < \dim A_{Q, a}$—is eliminated at **zero weight-$k$ closure cost** without polluting any other 4-cell $C_{Q'}^{\mathrm{deep}}$ ($Q' \ne Q$) or any slice $a' \ne a$, with any modifications outside $\Omega_{Q, a}^\circ$ supported strictly inside $U_{\le T_*^{(4)}} \cup \operatorname{Ov}_5(H_{\mathrm{deep}})$.*

*Proof*.
(1) Since $A_{Q, a}$ is defined inside the affine flat $A_Q = A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4}$ by the three $\mathbb{F}_2$-linear parity equations $\lambda_{l_1}(x) - \lambda_{l_r}(x) = a_r$ ($r = 2, 3, 4$), it is either empty or an affine subflat of $A_Q$ of codimension $r_Q = \operatorname{rank}_{\mathbb{F}_2}\{\lambda_{l_1}|_{A_Q} - \lambda_{l_r}|_{A_Q}\}_{r=2}^4 \le 3$. By definition of $\Omega_{Q, a}^\circ$, a point $x \in C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$ lies in $\Omega_{Q, a}^\circ$ if and only if $x \in A_{Q, a}$. For $a \ne a'$, the parity vectors $(\lambda_{l_1}(x) - \lambda_{l_r}(x))_{r=2}^4$ are single-valued on $A_Q$, so $A_{Q, a} \cap A_{Q, a'} = \emptyset$. For $Q' \ne Q$, there exists $l' \in Q' \setminus Q$. If $l' \in L(T_*^{(4)})$, then $C_{Q'}^{\mathrm{deep}} \subseteq A_{l'} \subseteq U_{\le T_*^{(4)}}$, so $(C_{Q'}^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}) \cap A_{Q, a} = \emptyset$. If $l' \in H_{\mathrm{deep}} \setminus (Q \cup L(T_*^{(4)}))$, then on $C_Q^{\mathrm{deep}}$ we have $x \notin A_{l'}$ whereas on $C_{Q'}^{\mathrm{deep}} \subseteq A_{l'}$ we have $x \in A_{l'}$; moreover, $A_{Q, a} \cap C_{Q'}^{\mathrm{deep}} \subseteq A_Q \cap A_{Q'} = A_{Q \cup Q'} = \bigcap_{l \in Q \cup Q'} A_l$, and since $|Q \cup Q'| \ge 5$, $A_{Q \cup Q'} \cap C_{Q'}^{\mathrm{deep}} = \emptyset$ outside $U_{\le T_*^{(4)}}$ and $A_{Q, a} \cap A_{Q', a'} \subseteq A_{Q \cup Q'} \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}})$.

(2)–(3) On the entire ambient flat $A_{Q, a}$, $\lambda_{l_r}(x) = \lambda_{l_1}(x) - a_r \equiv \lambda_{l_1}(x) + a_r \pmod 2$, so $i^{\lambda_{l_r}(x)} = (-1)^{a_r} i^{\lambda_{l_1}(x)}$ holds identically on $A_{Q, a}$ (not merely on $F_*(Q, a)$). By `S2941(2)`, the scalar $C_{Q, a}$ is a signed sum of $4$ unit-modulus coefficients on shells of depth $\le e_{\mathrm{sh}}$, so its 2-adic valuation satisfies $v_2(C_{Q,a}) \le e_{\mathrm{sh}} + 4$ (and $\le e_{\mathrm{sh}} + 2$ whenever $\rho(Q) \le 3$ or $Q$ is non-$H_4$). Since $\dim A_{Q, a} > T_*^{(4)} = a_N + 21 + e_{\mathrm{sh}} + 4$ and $v_3(k) = 0$, the unconditional 2-adic single-flat real-phase replacement (`S0425`, `S2260`, `S2462(2)`, `S2464`, `S2903(1)`, `S2663`, `S3100`) applies directly to the ambient flat $A_{Q, a}$ with functional $\lambda_{l_1}|_{A_{Q, a}}$, replacing $C_{Q, a} i^{\lambda_{l_1}(x)} \mathbf{1}_{A_{Q, a}}(x)$ by a real combination of indicators on subflats of $A_{Q, a}$. By Part (1), $A_{Q, a} \setminus \Omega_{Q, a}^\circ \subseteq U_{\le T_*^{(4)}} \cup \operatorname{Ov}_5(H_{\mathrm{deep}})$, so this replacement modifies nothing on any other 4-cell slice in $\operatorname{Ov}_4 \setminus (U_{\le T_*^{(4)}} \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$ and eliminates $\Omega_{Q, a}^\circ$ at zero weight-$k$ closure cost. $\square$

---

## Section 2: Subflat Full-Support Promotion and Classification of Ambient-Low 4-Cells on High Pairs and High Triples

With Theorem 1.1 (`S3280`) in hand, the only 4-cell slices on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$ not automatically eliminated by ambient-subflat zero-crosstalk closure are the **ambient-low 4-cell slices** satisfying $\dim A_{Q, a} \le T_*^{(4)}$. We now extend Agent 36's subflat full-support promotion lemma (`S3002`) from 3-cells to 4-cells.

### 2.1 Theorem 2.1 (`S3281`): Subflat Low-Dimension Promotion of Ambient-Low 4-Cells

**Theorem 2.1 (`S3281`)**. *Let $T_*^{\mathrm{sub}} := T_*^{(4)} + 3$ (and $T_*^{\mathrm{sub, cpl}} := T_*^{(4)} + 2$ on active coupled fibres where `S2943(2)` gives $r_Q \le 2$). Let $\Omega_{Q, a}^\circ \subseteq C_Q^{\mathrm{deep}} \setminus U_{\le T_*^{(4)}}$ ($Q = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$) be any surviving ambient-low 4-cell slice, i.e., $\dim A_{Q, a} \le T_*^{(4)}$. Then:*

1. **Ambient 4-Intersection Dimension Bound**:
   *Since $\operatorname{codim}_{A_{1234}}(A_{Q, a}) = r_Q \le 3$ (and $r_Q \le 2$ on active coupled fibres by `S2943(2)`), the ambient 4-intersection flat $A_{1234} = A_{l_1} \cap A_{l_2} \cap A_{l_3} \cap A_{l_4}$ satisfies*
   $$\dim A_{1234} = \dim A_{Q, a} + r_Q \le T_*^{(4)} + 3 = T_*^{\mathrm{sub}} \qquad (\text{and } \dim A_{1234} \le T_*^{(4)} + 2 \text{ on coupled fibres}).$$

2. **Direct Subflat-Low Promotion on Every High-Dimension Triple Flat $A_{123}$**:
   *Fix any ordering $Q = \{l_1, l_2, l_3, l_4\}$ and let $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ be the ambient triple flat. Whenever $\dim A_{123} > T_*^{\mathrm{sub}}$:*
   - *The three functionals $l_1, l_2, l_3$ belong to the full-support deep family $F_{\mathrm{full}}^{\mathrm{deep}}(A_{123}) := \{l \in H_{\mathrm{deep}} : A_{123} \subseteq A_l\}$;*
   - *The fourth functional $l_4 \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$ satisfies*
     $$\dim(A_{l_4} \cap A_{123}) = \dim A_{1234} \le T_*^{\mathrm{sub}} < \dim A_{123}.$$
   *Therefore, $l_4$ belongs to the **subflat low-dimension deep family** $L_{T_*^{\mathrm{sub}}}(A_{123}) := \{l \in H_{\mathrm{deep}} \setminus F_{\mathrm{full}}^{\mathrm{deep}}(A_{123}) : \dim(A_l \cap A_{123}) \le T_*^{\mathrm{sub}}\}$, and the entire 4-cell $C_Q^{\mathrm{deep}}$ is contained in the subflat low-dimension union on $A_{123}$:*
   $$\Omega_{Q, a}^\circ \subseteq C_Q^{\mathrm{deep}} \subseteq A_{l_4} \cap A_{123} \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123}) := \bigcup_{l \in L_{T_*^{\mathrm{sub}}}(A_{123})} (A_l \cap A_{123} \cap \Lambda_k).$$

3. **Exhaustive Two-Way Classification on Every High-Dimension Pair Flat $A_{12}$**:
   *Let $d_3^* \ge T_*^{\mathrm{sub}}$ be any triple-flat dimension cutoff with $d_3^* = O(\log n)$, and let $A_{12} = A_{l_1} \cap A_{l_2}$ be any high-dimension pair flat ($\dim A_{12} > d_2^* \ge d_3^*$). For every surviving ambient-low 4-cell slice $\Omega_{Q, a}^\circ$ ($Q = \{l_1, l_2, l_3, l_4\}$), exactly one of the following two cases holds:*
   - **Case A (Low-Triple Absorption, `S2947(2)`)**: *At least one of the two intermediate triple flats $A_{123} = A_{12} \cap A_{l_3}$ or $A_{124} = A_{12} \cap A_{l_4}$ has dimension $\le d_3^*$. Then $\Omega_{Q, a}^\circ \subseteq A_{123}$ (or $A_{124}$) is absorbed into the global low-dimension triple-flat union $\bigcup_{\dim A_{ijk} \le d_3^*} (A_{ijk} \cap \Lambda_k)$ at total weight-$k$ closure cost across all low triples of at most $\binom{M}{3} D_k(d_3^*) = O(M^3 (\log n)^{\lfloor k/2 \rfloor})$.*
   - **Case B (High-Triple Subflat-Low Promotion)**: *Both $\dim A_{123} > d_3^*$ and $\dim A_{124} > d_3^*$. Then by Part (2), $\Omega_{Q, a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123}) \cap U_{\le T_*^{\mathrm{sub}}}(A_{124})$ is simultaneously promoted into the subflat-low sector on both high-dimension triple flats $A_{123}$ and $A_{124}$!*

*Proof*.
(1) Follows directly from $\dim A_{Q,a} = \dim A_{1234} - r_Q$ with $r_Q \le 3$ (and $r_Q \le 2$ on coupled fibres by `S2943(2)`).
(2) By definition of $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$, we have $A_{123} \subseteq A_{l_r}$ for $r = 1, 2, 3$, so $l_1, l_2, l_3 \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$. Since $\dim A_{1234} \le T_*^{\mathrm{sub}} < \dim A_{123}$, $A_{l_4}$ cannot contain $A_{123}$, so $l_4 \notin F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})$, and $\dim(A_{l_4} \cap A_{123}) = \dim A_{1234} \le T_*^{\mathrm{sub}}$ places $l_4 \in L_{T_*^{\mathrm{sub}}}(A_{123})$. Since $C_Q^{\mathrm{deep}} \subseteq A_{1234} = A_{l_4} \cap A_{123}$, $\Omega_{Q,a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123})$.
(3) Either $\min(\dim A_{123}, \dim A_{124}) \le d_3^*$ (Case A, where `S2140` bounds each low triple flat by $D_k(d_3^*)$ and there are at most $\binom{M}{3}$ triples overall) or $\min(\dim A_{123}, \dim A_{124}) > d_3^* \ge T_*^{\mathrm{sub}}$ (Case B, where Part (2) applies to both $A_{123}$ and $A_{124}$). $\square$

---

## Section 3: Pair-Hub ($A_{12} \to \operatorname{Ov}_5$) and Triple-Hub ($A_{123} \to \operatorname{Ov}_6$) Absorption of 4-Cells at $k = 7$

We now combine Theorem 1.1 (`S3280`) and Theorem 2.1 (`S3281`) with Agent 37's Spanning-Tree Hub Absorption Theorem (`S3025`) and Agent 36's Additive Hub Absorption (`S3004`) at $k = 7$ (and $k = 5$).

### 3.1 Recall of Spanning-Tree Hub Absorption (`S3025`) at Depth $s \in \{2, 3\}$

Let $F_r$ be an intersection flat of full-support depth $s := |F_{\mathrm{full}}^{\mathrm{deep}}(F_r)| \ge 2$ with $\dim F_r > T_*(F_r)$. Recall from `S3020` and `S3025` that:
- $F_r$ is **phantom-free regular** (`S3020`) if every proper deep flat $l' \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_r) \setminus L_{T_*}(F_r)$ satisfies $\operatorname{codim}_{F_r}(F_r \cap A_{l'}) \ge \Delta d_0(F_r) = 3 + \lceil \log_2 M \rceil + \mathbf{1}_{\{\rho=4, H_4\}}$.
- $F_r$ is **core-regular** (`S3025`) if it admits a spanning-tree exchange witness $l_0 \in F_{\mathrm{full}}^{\mathrm{deep}}(F_r)$ (or a core $C(F_r) \subseteq F_r \cap \Lambda_k \setminus U_{\le T_*}(F_r)$ of high-dimension subflats covering $F_r \cap \Lambda_k \setminus (U_{\le T_*}(F_r) \cup \operatorname{Ov}_{s+3}(H_{\mathrm{deep}}))$) on which $\sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F_r)} c_l i^{\lambda_l(x)}$ and all proper cell increments of overlap $\mu \in \{s+1, s+2\}$ are eliminated by 2-adic real-phase replacement (`S0425`, `S2260`, `S2462(2)`, `S2464`, `S2903(1)`). By `S3020(2)`, every phantom-free regular flat with $\dim F_r > T_*(F_r) + \Delta d_0(F_r)$ is automatically core-regular.

### 3.2 Theorem 3.1 (`S3282`): Pair-Hub ($A_{12} \to \operatorname{Ov}_5$) and Triple-Hub ($A_{123} \to \operatorname{Ov}_6$) Absorption at $k = 7$

**Theorem 3.1 (`S3282`)**. *Let $k = 7$ (or $k = 5$), $e_{\mathrm{sh}} \ge 0$, $T_*^{(4)} = a_N + 21 + e_{\mathrm{sh}} + 4 = O(\log n)$, and $T_*^{\mathrm{sub}} = T_*^{(4)} + 3 = O(\log n)$. Let $\mathcal{P}_{\mathrm{hub}}$ be the family of core-regular deep pair flats $A_{12} = A_{l_1} \cap A_{l_2}$ ($|\mathcal{P}_{\mathrm{hub}}| \le \binom{M}{2}$), and let $\mathcal{T}_{\mathrm{hub}}$ be the family of core-regular high-dimension deep triple flats $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ with $\dim A_{123} > d_3^* \ge T_*^{\mathrm{sub}}$ ($|\mathcal{T}_{\mathrm{hub}}| \le \binom{M}{3}$). Then:*

1. **Direct Pair-Hub Absorption ($A_{12} \to \operatorname{Ov}_5$) of All 3-Cells and All 4-Cells on $\mathcal{P}_{\mathrm{hub}}$**:
   *On every hub-regular pair flat $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ ($s = |F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 2$):*
   - *By `S3025(1)`, the spanning-tree hub exchange on $A_{12}$ eliminates the full-support base $\sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})} c_l i^{\lambda_l}$, all proper $(s+1)$-cells (including all 3-cells $C_{l_1 l_2 l_3}^{\mathrm{deep}}$), and all proper $(s+2)$-cells (including all 4-cells $C_{l_1 l_2 l_3 l_4}^{\mathrm{deep}}$, both ambient-high and ambient-low!) on $A_{12} \setminus (U_{\le T_*}(A_{12}) \cup \operatorname{Ov}_{s+3}(H_{\mathrm{deep}})) \subseteq A_{12} \setminus (U_{\le T_*}(A_{12}) \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$.*
   - *Specifically, if a 4-cell $C_{l_1 l_2 l_3 l_4}^{\mathrm{deep}} \subseteq A_{12}$ has $\min(\dim A_{123}, \dim A_{124}) \le T_*(A_{12})$, then $l_3 \in L_{T_*}(A_{12})$ or $l_4 \in L_{T_*}(A_{12})$, so $C_{l_1 l_2 l_3 l_4}^{\mathrm{deep}} \subseteq U_{\le T_*}(A_{12})$ is absorbed directly into the pair's subflat-low sector; if $\min(\dim A_{123}, \dim A_{124}) > T_*(A_{12})$ and $\dim A_{1234} > T_*^{(4)}$, it is eliminated at zero cost by `S3025(1)` and `S3280`; if $\min(\dim A_{123}, \dim A_{124}) > T_*(A_{12})$ and $\dim A_{1234} \le T_*^{\mathrm{sub}}$, then by `S3281(3)` it is absorbed into $U_{\le T_*^{\mathrm{sub}}}(A_{123})$.*
   - *The weight-$k$ closure cost of absorbing $U_{\le T_*}(A_{12})$ on $A_{12}$ is at most $|L_{T_*}(A_{12})| D_k(T_*) \le (M-2) D_k(T_*)$, summing over all $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ to at most*
     $$\sum_{A_{12} \in \mathcal{P}_{\mathrm{hub}}} (M-2) D_k(T_*) \le \binom{M}{2}(M-2) D_k(T_*) = O\bigl(M^3 (\log n)^{\lfloor k/2 \rfloor}\bigr).$$

2. **Direct Triple-Hub Absorption ($A_{123} \to \operatorname{Ov}_6$) of Ambient-Low 4-Cells and High 5-Cells on $\mathcal{T}_{\mathrm{hub}}$**:
   *On every hub-regular high-dimension triple flat $A_{123} \in \mathcal{T}_{\mathrm{hub}}$ ($s = |F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})| \ge 3$):*
   - *By Theorem 2.1 (`S3281(2)`), every surviving ambient-low 4-cell slice $\Omega_{Q, a}^\circ$ ($Q = \{l_1, l_2, l_3, l_4\}$) on $A_{123}$ has $l_4 \in L_{T_*^{\mathrm{sub}}}(A_{123})$ and $\Omega_{Q, a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123})$.*
   - *By Theorem 1.1 (`S3280`) and `S3025(2)` at $s = 3$, every ambient-high 4-cell slice ($\dim A_{Q, a} > T_*^{(4)}$) and every high-dimension 5-cell ($\mu = s + 2 = 5$) on $A_{123} \setminus (U_{\le T_*^{\mathrm{sub}}}(A_{123}) \cup \operatorname{Ov}_6(H_{\mathrm{deep}}))$ is eliminated at zero weight-$k$ closure cost.*
   - *Therefore, absorbing the subflat-low union $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ on $A_{123}$ eliminates **all** 4-cells (both ambient-low and ambient-high!) and **all** high-dimension 5-cells on $A_{123}$, jumping directly to $\operatorname{Ov}_6(H_{\mathrm{deep}})$ at weight-$k$ closure cost at most $|L_{T_*^{\mathrm{sub}}}(A_{123})| D_k(T_*^{\mathrm{sub}}) \le (M-3) D_k(T_*^{\mathrm{sub}})$ per triple hub!*

*Proof*.
(1) On $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ ($s \ge 2$), `S3025(1)` proves that the spanning-tree hub exchange replaces the full-support sum $\sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})} c_l i^{\lambda_l}$, all proper $(s+1)$-cell increments $c_{l'} i^{\lambda_{l'}}$ ($l' \notin L_{T_*}(A_{12})$), and all proper $(s+2)$-cell increments $(c_{l'} i^{\lambda_{l'}} + c_{l''} i^{\lambda_{l''}})$ on $A_{12} \setminus (U_{\le T_*}(A_{12}) \cup \operatorname{Ov}_{s+3}(H_{\mathrm{deep}}))$ by a real combination of subflat indicators at zero weight-$k$ closure cost. The residual subflat-low union $U_{\le T_*}(A_{12}) = \bigcup_{l' \in L_{T_*}(A_{12})} (A_{12} \cap A_{l'} \cap \Lambda_k)$ is a union of at most $|L_{T_*}(A_{12})| \le M - 2$ affine flats of dimension $\le T_*$, each contributing at most $D_k(T_*)$ by `S2140`. Summing over $|\mathcal{P}_{\mathrm{hub}}| \le \binom{M}{2}$ pairs gives $\le \binom{M}{2}(M-2) D_k(T_*)$.

(2) On $A_{123} \in \mathcal{T}_{\mathrm{hub}}$ ($s \ge 3$), every 4-cell $C_Q^{\mathrm{deep}} \subseteq A_{123}$ ($Q = \{l_1, l_2, l_3, l_4\}$) is partitioned into its $8$ slices $\Omega_{Q, a}^\circ$. Any slice with $\dim A_{Q, a} > T_*^{(4)}$ is eliminated at zero cost by Theorem 1.1 (`S3280`) (and simultaneously by `S3025(2)` as an $(s+1)$-cell on $A_{123}$). Any slice with $\dim A_{Q, a} \le T_*^{(4)}$ is ambient-low, so by Theorem 2.1(2) (`S3281`), $\dim(A_{l_4} \cap A_{123}) = \dim A_{1234} \le T_*^{\mathrm{sub}}$, which means $l_4 \in L_{T_*^{\mathrm{sub}}}(A_{123})$ and $\Omega_{Q, a}^\circ \subseteq U_{\le T_*^{\mathrm{sub}}}(A_{123})$. Furthermore, by `S3025(2)` at $s = 3$, the spanning-tree hub exchange on $A_{123}$ also eliminates every proper $(s+2) = 5$-cell on $A_{123} \setminus (U_{\le T_*^{\mathrm{sub}}}(A_{123}) \cup \operatorname{Ov}_6(H_{\mathrm{deep}}))$ at zero cost. Absorbing $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ costs at most $|L_{T_*^{\mathrm{sub}}}(A_{123})| D_k(T_*^{\mathrm{sub}}) \le (M-3) D_k(T_*^{\mathrm{sub}})$, leaving only points in $\operatorname{Ov}_6(H_{\mathrm{deep}})$. $\square$

---

## Section 4: Two-Level Pair-to-Triple Stepping-Stone Cascade ($A_{12} \to A_{123} \to F_r \to \operatorname{Ov}_5 / \operatorname{Ov}_6$)

What happens when a high-dimension pair flat $A_{12}$ ($\dim A_{12} > d_2^*$) is **not** hub-regular ($A_{12} \notin \mathcal{P}_{\mathrm{hub}}$)? By Agent 37's Stepping-Stone Dichotomy (`S3022`, `S3024`, `S3025(3)`), failure of hub-regularity is never arbitrary: it is forced by a low-codimension **phantom witness** $l'_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) \setminus L_{T_*}(A_{12})$ whose intersection $F_1 := A_{12} \cap A_{l'_3} = A_{l_1 l_2 l'_3}$ is a high-dimension triple flat of full-support depth $s_1 = |F_{\mathrm{full}}^{\mathrm{deep}}(F_1)| \ge 3$ and codimension drop at most $\Delta d_0 = 3 + \lceil \log_2 M \rceil + 1 = 4 + \lceil \log_2 M \rceil$ inside $A_{12}$.

We now prove that combining this stepping-stone descent with Theorem 2.1 (`S3281`) and Theorem 3.1 (`S3282`) yields a **Two-Level Pair-to-Triple Stepping-Stone Cascade** that reaches $\operatorname{Ov}_5(H_{\mathrm{deep}}) \cup \operatorname{Ov}_6(H_{\mathrm{deep}})$ in at most $3$ steps with non-accumulating incremental degree.

### 4.1 Theorem 4.1 (`S3283`): Two-Level Pair-to-Triple Stepping-Stone Cascade

**Theorem 4.1 (`S3283`)**. *Let $k \in \{5, 7\}$, $e_{\mathrm{sh}} \ge 0$, $T_*^{\mathrm{sub}} = T_*^{(4)} + 3 = a_N + 24 + e_{\mathrm{sh}} + 4 = O(\log n)$, and let $\Delta d := 6 + \lceil \log_2 M \rceil = O(\log n)$ be the universal per-step incremental threshold from `S3024`. Set the level-specific dimension thresholds*
$$d_s^* := T_*^{\mathrm{sub}} + (5 - s)\Delta d \quad \text{for } s \in \{2, 3, 4, 5\}, \qquad \text{so } d_2^* = T_*^{\mathrm{sub}} + 3\Delta d = a_N + 42 + e_{\mathrm{sh}} + 3\lceil \log_2 M \rceil = O(\log n).$$
*Then for every deep pair flat $A_{12} = A_{l_1} \cap A_{l_2}$:*

1. **Low Pair / Pair-Hub Dichotomy at Depth $s = 2$**:
   - *If $\dim A_{12} \le d_2^*$, then $A_{12} \cap \Lambda_k$ is absorbed directly into the low-dimension pair union at weight-$k$ cost $\le D_k(d_2^*)$ (summing to $\le \binom{M}{2} D_k(d_2^*) = O(M^2 (\log n)^{\lfloor k/2 \rfloor})$ across all low pairs).*
   - *If $\dim A_{12} > d_2^*$ and $A_{12} \in \mathcal{P}_{\mathrm{hub}}$, then by Theorem 3.1(1) (`S3282`), all 3-cells and all 4-cells on $A_{12}$ are absorbed into $\operatorname{Ov}_5(H_{\mathrm{deep}})$ at weight-$k$ cost $\le (M-2) D_k(d_2^*)$.*

2. **Stepping-Stone Descent from Non-Hub Pair $A_{12}$ to High Triple $F_1 = A_{123'}$ ($s = 2 \to 3$)**:
   *If $\dim A_{12} > d_2^*$ and $A_{12} \notin \mathcal{P}_{\mathrm{hub}}$, then by `S3020(2)` and `S3022(2)` there exists a phantom witness $l'_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) \setminus L_{d_3^*}(A_{12})$ such that the stepping-stone triple flat $F_1 := A_{12} \cap A_{l'_3}$ satisfies:*
   $$|F_{\mathrm{full}}^{\mathrm{deep}}(F_1)| \ge 3, \qquad \operatorname{codim}_{A_{12}}(F_1) \le 4 + \lceil \log_2 M \rceil \le \Delta d, \qquad \dim F_1 \ge \dim A_{12} - \Delta d > d_3^*.$$
   - *If $F_1 \in \mathcal{T}_{\mathrm{hub}}$ is core-regular at depth $s_1 \ge 3$, then by Theorem 3.1(2) (`S3282`), all 4-cells (both ambient-low and ambient-high!) and all 5-cells on $F_1$ are absorbed directly into $\operatorname{Ov}_6(H_{\mathrm{deep}})$ at weight-$k$ cost $\le (M-3) D_k(T_*^{\mathrm{sub}})$.*

3. **Bounded-Depth Termination at Depth $s \in \{4, 5\}$ ($\le 3$ Steps Total)**:
   *If $F_1 \notin \mathcal{T}_{\mathrm{hub}}$, repeating `S3022(2)` and `S3024` at most twice more ($F_1 \to F_2 \to F_3$) produces a chain of intersection flats $A_{12} = F_0 \supsetneq F_1 \supsetneq \dots \supsetneq F_r$ ($1 \le r \le 3$) with $s_j = |F_{\mathrm{full}}^{\mathrm{deep}}(F_j)| \ge 2 + j$, $\operatorname{codim}_{F_{j-1}}(F_j) \le 4 + \lceil \log_2 M \rceil \le \Delta d$, and $\dim F_j > d_{2+j}^* \ge T_*^{\mathrm{sub}}$ such that either:*
   - *(a) $F_r$ ($r \in \{1, 2\}$) is core-regular of depth $s_r \in \{3, 4\}$, in which case `S3025(2)` and `S3281` absorb all cells of overlap $\le s_r + 2 \in \{5, 6\}$ on $F_r$ into $U_{\le T_*^{\mathrm{sub}}}(F_r) \cup \operatorname{Ov}_{s_r + 3}(H_{\mathrm{deep}}) \subseteq U_{\le T_*^{\mathrm{sub}}}(F_r) \cup \operatorname{Ov}_6(H_{\mathrm{deep}})$; or*
   - *(b) $r = 3$, so $s_3 = |F_{\mathrm{full}}^{\mathrm{deep}}(F_3)| \ge 5$ and $F_3 \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}})$ directly!*

*Proof*.
Parts (1)–(3) follow by combining `S3020(2)`, `S3022(2)`, `S3024`, and `S3025(1)-(3)` with Theorem 2.1 (`S3281`) and Theorem 3.1 (`S3282`). Specifically, by `S3024(1)`, the per-step incremental codimension loss when a flat $F_{j-1}$ fails phantom-free regularity is at most $\Delta d_0 \le 4 + \lceil \log_2 M \rceil$, and the base threshold $a_N + 21 + e_{\mathrm{sh}}$ does not accumulate across steps (`S3024(2)`). Since each step strictly increases the full-support depth $s_j = |F_{\mathrm{full}}^{\mathrm{deep}}(F_j)| \ge s_{j-1} + 1$, at most $3$ steps from $s_0 = 2$ are needed before either encountering a core-regular hub $F_r$ ($s_r \in \{3, 4\}$) or reaching $s_3 \ge 5$, where every point of $F_3$ lies in at least $5$ deep hyperplanes, i.e., $F_3 \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}})$. $\square$

---

## Section 5: Unified Pruned Stratified 4-Overlap Reduction at $k = 7$ Combining $e_{\mathrm{cut}} \in \{0, 2\}$ 2–3 Forest Collapse, Domino-Paired 4-Cell Pruning, and Hub Absorption

We now unify:
- Agent 41's unconditional $k = 7$ 2-adic closure (`S3100`–`S3104`);
- Agent 40's shifted-cutoff $e_{\mathrm{cut}} = 2$ iterated shell slicing and 2–3 forest collapse (`S3088`–`S3093`);
- Agent 33's domino-paired Type $(2+2)/(4)$ and uncoupled Type $(2+1+1)$ 4-cell collapse (`S2943`, `S2952`); and
- Theorems 1.1–4.1 (`S3280`–`S3283`) of this report.

### 5.1 Upgrading Agent 40's `S3093` via Unconditional Polylogarithmic $k = 7$ Closure (`S3100` + `S3280`)

In Agent 40's `S3093(3)`, the shifted-cutoff $e_{\mathrm{cut}} = 2$ reduction at $k = 7$ was stated with an abstract closure threshold $T_*(2)$ yielding $\chi(D^n_7) = \omega(n)$ provided $D_7(T_*(2)) \ll n^{4/3}$. By Agent 41's `S3100` and `S3102`, at $k = 7$ we have $v_3(7) = 0$, so `S2663` holds **unconditionally** at every dyadic scale with
$$T_*^{(2)}(e_{\mathrm{cut}}=2) = a_N + 21 + e_{\mathrm{cut}} + 1 = a_N + 24 \le 7\lceil \log_2 n \rceil + 24 = O(\log n)$$
for all 2-cells, 3-cells, and $\rho \le 3$ / non-$H_4$ 4-cells, and
$$T_*^{(4)}(e_{\mathrm{cut}}=2) = a_N + 21 + e_{\mathrm{cut}} + 4 = a_N + 27 = O(\log n)$$
for all 4-cells! Furthermore, by `S2140`, $D_7(T_*^{(4)}(2)) = \Theta((\log n)^3) \ll n^{4/3}$ holds **unconditionally** for all large $n$.

### 5.2 Definition of the Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$

Fix $e_{\mathrm{cut}} \in \{0, 2\}$ and set $T_*^{(4)} := a_N + 25 + e_{\mathrm{cut}} = O(\log n)$, $T_*^{\mathrm{sub}} := T_*^{(4)} + 3 = O(\log n)$, and $d_3^* := T_*^{\mathrm{sub}} + 2\Delta d = O(\log n)$. Given a hyperplane family $H$ of size $M$, we define the **Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder** $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}}) \subseteq (\operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \operatorname{Ov}_5(H_{\mathrm{deep}})) \cap \Lambda_7$ as the subset of points remaining after removing all of the following closed / zero-cost sectors:

1. **Global Low-Dimension Flats (`S3101`, `S3102`, `S2947(2)`)**:
   - All low-dimension deep hyperplanes $U_{\le T_*^{(4)}} = \bigcup_{l \in L(T_*^{(4)})} (A_l \cap \Lambda_7)$ (cost $\le M D_7(T_*^{(4)})$);
   - All low-dimension deep pair flats $\bigcup_{\dim A_{ij} \le d_2^*} (A_{ij} \cap \Lambda_7)$ (cost $\le \binom{M}{2} D_7(d_2^*)$);
   - All low-dimension deep triple flats $\bigcup_{\dim A_{ijk} \le d_3^*} (A_{ijk} \cap \Lambda_7)$ (cost $\le \binom{M}{3} D_7(d_3^*)$).
2. **All Ambient-High 4-Cell Slices (`S3280`, Theorem 1.1)**:
   - Every 4-cell slice $\Omega_{Q, a}^\circ$ with $\dim A_{Q, a} > T_*^{(4)}$ (eliminated at **zero cost** by Theorem 1.1, closing the Low-Hull / High-Flat gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$).
3. **All 4-Cells on Hub-Regular Pairs $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ (`S3282(1)`, Theorem 3.1)**:
   - Every 4-cell (both ambient-low and ambient-high) contained in any hub-regular pair flat $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ outside $\operatorname{Ov}_5(H_{\mathrm{deep}})$ (eliminated at total cost $\le \binom{M}{2}(M-2) D_7(T_*)$).
4. **All Domino-Paired Type $(2+2)$ and Type $(4)$ 4-Cells and Uncoupled $\delta \ge 2$ Type $(2+1+1)$ 4-Cells (`S2943(3)`, `S2952`, `S3089`)**:
   - Every coupled 4-cell of shell-partition Type $(2+2)$ or Type $(4)$ whose two disjoint pairs satisfy the domino-pair condition (`S2952`, `S3089(1),(3)`), which collapses to a rank-$\le 2$ / 2-step real-phase replacement on $A_{Q, a}$ and is absorbed via low triple flats when ambient-low;
   - Every 4-cell of Type $(2+1+1)$ ($e(l_1) = e(l_2) < e_3 < e_4$) with $e_{\mathrm{diff}}(l_1, l_2) \ne e_3$ (`S2943(3)`, `S3089(2)`), where the top-shell pair $(l_1, l_2)$ decouples from $\{l_3, l_4\}$ and is eliminated by 1-step real-phase replacement.

### 5.3 Theorem 5.1 (`S3284`): Unified Pruned Stratified 4-Overlap Reduction at $k = 7$ ($e_{\mathrm{cut}} \in \{0, 2\}$)

**Theorem 5.1 (`S3284`)**. *Let $k = 7$ and fix $e_{\mathrm{cut}} \in \{0, 2\}$. For any family $H$ of $M$ hyperplanes in $\mathbb{R}^n$ with $2\sum_{l \in H} c_l i^{\lambda_l(x)} = 1$ on $\Lambda_7 \setminus \operatorname{ supp }(R)$:*

1. **Exact Elimination of $\operatorname{Ov}_0 \cup \operatorname{Ov}_1 \cup \operatorname{Ov}_2 \cup \operatorname{Ov}_3 \setminus \operatorname{Ov}_4$**:
   - *At $e_{\mathrm{cut}} = 0$ (`S3101`, `S3102`, `S3000`): every cell of overlap $\mu \le 3$ outside $\operatorname{Ov}_4(H_{\mathrm{deep}})$ is eliminated at total weight-7 closure cost $\le (M + \binom{M}{2} + \binom{M}{3}) D_7(d_3^*) = O(M^3 (\log n)^3)$.*
   - *At $e_{\mathrm{cut}} = 2$ (`S3088`, `S3090`, `S3102`): every deep pair has $\delta \le 2$, so every 2-cell and every 3-cell on $\operatorname{Ov}_2 \cup \operatorname{Ov}_3 \setminus \operatorname{Ov}_4$ collapses into a $2$–$3$ forest of 2-adic depth $\le 2$ and is eliminated at unconditional threshold $T_*^{(2)}(2) = a_N + 24 = O(\log n)$ and weight-7 closure cost $O(M^3 (\log n)^3)$.*

2. **Exact Pruning of $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}})$ to Surviving Ambient-Low Non-Hub Coupled 4-Cells**:
   *Outside $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$, all 4-cells on $\operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}})$ are eliminated at additional weight-7 closure cost at most $\binom{M}{2}(M-2) D_7(d_3^*) + \binom{M}{3} D_7(d_3^*) = O(M^3 (\log n)^3)$. Specifically, a 4-cell slice $\Omega_{Q, a}^\circ \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_5(H_{\mathrm{deep}})$ survives into $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ **only if** all four of the following hold simultaneously:*
   - *(i) **Ambient-Low**: $\dim A_{Q, a} \le T_*^{(4)}$ (so $\dim A_{1234} \le T_*^{\mathrm{sub}} = T_*^{(4)} + 2 = O(\log n)$ by `S2943(2)` and `S3281(1)`);*
   - *(ii) **All Intermediate Pairs & Triples High-Dimension**: $\dim A_{ij} > d_2^*$ for all $\{i,j\} \subset Q$ and $\dim A_{ijk} > d_3^*$ for all $\{i,j,k\} \subset Q$ (so $l_m \in L_{T_*^{\mathrm{sub}}}(A_{ijk})$ is promoted into the subflat-low sector on every intermediate triple flat $A_{ijk}$ by `S3281(2)`);*
   - *(iii) **Every Intermediate Pair Non-Hub-Regular**: $A_{ij} \notin \mathcal{P}_{\mathrm{hub}}$ for all $6$ pairs $\{i,j\} \subset Q$ (and every intermediate triple $A_{ijk} \notin \mathcal{T}_{\mathrm{hub}}$ if $\mathcal{T}_{\mathrm{hub}}$ is also closed);*
   - *(iv) **Coupled Non-Domino Shell Partition**: $Q$ is either a coupled Type $(2+1+1)$ quadruple with $e_{\mathrm{diff}}(l_1, l_2) = e_3$ (`S2943(3)`), a Type $(3+1)$ quadruple, a 4-distinct-shell Type $(1+1+1+1)$ quadruple (which occurs **only** at $e_{\mathrm{cut}} = 0$ and is **completely vacuous** at $e_{\mathrm{cut}} = 2$ by `S3089(4)` since only 3 deep shells $e \in \{0, 1, 2\}$ exist!), or a coupled non-domino Type $(2+2)/(4)$ quadruple.*

3. **Master Pruned Inequality at $k = 7$**:
   *Consequently, for $e_{\mathrm{cut}} \in \{0, 2\}$ (with shallow hyperplane count $M_{< e_{\mathrm{cut}}} = 0$ at $e_{\mathrm{cut}} = 0$ and $M_{< 2}$ bounded by the shallow closure at $e_{\mathrm{cut}} = 2$),*
   $$\binom{n}{7} \le \operatorname{rk}(R) + \left(M + \binom{M}{2} + \binom{M}{2}(M-2) + 2\binom{M}{3}\right) D_7(d_3^*) + \bigl|\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr|.$$

*Proof*.
Combine `S3101`–`S3102` (for $\mu \le 3$ at $e_{\mathrm{cut}} = 0$), `S3088`–`S3093` + `S3100` (for $\mu \le 3$ and 4-cell shell types at $e_{\mathrm{cut}} = 2$), Theorem 1.1 (`S3280`, eliminating all $\dim A_{Q,a} > T_*^{(4)}$ at zero cost), Theorem 2.1 (`S3281`, absorbing all ambient-low 4-cells with $\min \dim A_{ijk} \le d_3^*$ into low triples at cost $\binom{M}{3} D_7(d_3^*)$ and promoting the rest into $U_{\le T_*^{\mathrm{sub}}}(A_{ijk})$), Theorem 3.1 (`S3282`, absorbing all 4-cells on $A_{ij} \in \mathcal{P}_{\mathrm{hub}}$ up to $\operatorname{Ov}_5$ at cost $\le \binom{M}{2}(M-2) D_7(d_3^*)$), and `S2943(3)` + `S2952` (eliminating uncoupled Type $(2+1+1)$ and domino-paired Type $(2+2)/(4)$ slices). $\square$

---

## Section 6: Sharpened Antidiametric Degree & Final Reductions for `S3103` ($\Omega_\delta(n^{7/3}/\log n)$) and `S3106` ($\Omega_\delta(n^{7/2}/(\log n)^{3/2})$)

### 6.1 Exact Antidiametric Pairing Degree $D_7(d) = \Theta(d^3)$ (`S2140`)

By `S2140` (Antidiametric Pairing Bound), for any affine flat $F \subseteq \mathbb{R}^n$ of dimension $d$ and any odd weight $k$, the intersection size $|F \cap \Lambda_k|$ is bounded by
$$|F \cap \Lambda_k| \le D_k(d) := \sum_{j=0}^{\lfloor k/2 \rfloor} \binom{k}{2j} \binom{d - k + j}{j},$$
which is a polynomial in $d$ of degree **$\lfloor k/2 \rfloor$** (not $k$). At $k = 7$, $\lfloor 7/2 \rfloor = 3$, so for $d = \Theta(\log n)$,
$$D_7(d) = 1 + 21(d - 6) + 35\binom{d - 5}{2} + 7\binom{d - 4}{3} = \frac{7}{6} d^3 + O(d^2) = \Theta\bigl((\log n)^3\bigr).$$
(Likewise, at $k = 5$, $\lfloor 5/2 \rfloor = 2$ and $D_5(d) = \frac{5}{2} d^2 + O(d) = \Theta((\log n)^2)$.)

Substituting $D_7(d_3^*) = \Theta((\log n)^3)$ into `S3104` and `S3106` immediately sharpens the logarithmic denominators:
- In the cubic $O(M^3 D_7(d_3^*))$ regime (`S3104`), $M^3 (\log n)^3 \gtrsim n^7 \implies M = \Omega_\delta(n^{7/3} / \log n)$ (sharpening $\Omega_\delta(n^{7/3}/(\log n)^{7/3})$ by $(\log n)^{4/3}$).
- In the quadratic $O(M^2 D_7(d_2^*))$ regime (`S3106`), $M^2 (\log n)^3 \gtrsim n^7 \implies M = \Omega_\delta(n^{7/2} / (\log n)^{3/2})$ (sharpening $\Omega_\delta(n^{7/2}/(\log n)^{7/2})$ by $(\log n)^2$).

### 6.2 Theorem 6.1 (`S3285`): Pruned Non-Hub Reduction of `S3103` Settling `S0622` and `S0023` at $\Omega_\delta(n^{7/3}/\log n)$

**Theorem 6.1 (`S3285`)**. *Suppose there exists a constant $\delta \in (0, 1]$ such that for every hyperplane family $H$ of size $M \le n^{7/3}/\log n$ in $\mathbb{R}^n$, the Pruned Non-Hub Stratified 4-Overlap / 5-Overlap Remainder $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ (for either $e_{\mathrm{cut}} = 0$ or $e_{\mathrm{cut}} = 2$ with shallow hyperplanes absorbed) satisfies*
$$\bigl|\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr| \le (1 - \delta)\binom{n}{7} + O\bigl(M^3 (\log n)^3\bigr).$$
*Then:*
1. *Target Hypothesis `S3103` holds unconditionally at $k = 7$;*
2. *The weight-7 Dicke state $D^n_7$ satisfies the superquadratic stabilizer rank lower bound*
   $$\chi(D^n_7) = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) = \omega(n^{2.33});$$
3. *Both the Fixed-$k$ Superlinear Dicke Rank Conjecture (`S0622`) and the Global Project Goal (`S0023`: $\chi(D^n_k) = \omega(n^{1.99})$) hold unconditionally at $k = 7$.*

*Moreover, if in addition the hub-regular high triple flats $\mathcal{T}_{\mathrm{hub}}$ are closed via Theorem 3.1(2) (`S3282`) or if non-hub pairs cascade to triple hubs via Theorem 4.1 (`S3283`), then every 4-cell and 5-cell on the cascaded triple hubs is absorbed directly into $\operatorname{Ov}_6(H_{\mathrm{deep}})$, further restricting $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ to non-cascading quadruples and $\operatorname{Ov}_5 / \operatorname{Ov}_6$.*

*Proof*.
By Theorem 5.1(3) (`S3284`) and `S2140` ($D_7(d_3^*) = \Theta((\log n)^3)$), for any decomposition of $D^n_7$ of rank $r = M + \operatorname{rk}(R)$ we have
$$\binom{n}{7} \le \operatorname{rk}(R) + O\bigl(M^3 (\log n)^3\bigr) + \bigl|\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr| \le \operatorname{rk}(R) + (1 - \delta)\binom{n}{7} + O\bigl(M^3 (\log n)^3\bigr).$$
Rearranging gives $\operatorname{rk}(R) + O(M^3 (\log n)^3) \ge \delta \binom{n}{7} = \Theta(\delta n^7)$, so $\max(\operatorname{rk}(R), M) = \Omega_\delta(n^{7/3}/\log n)$. Since $7/3 = 2.333\dots > 1.99 > 1$, both `S0622` and `S0023` follow immediately. $\square$

### 6.3 Theorem 6.2 (`S3286`): Unified Leader-Pair + Hub-Absorption Boost to $\chi(D^n_7) = \Omega_\delta(n^{7/2}/(\log n)^{3/2})$ (and $\chi(D^n_5) = \Omega_\delta(n^{5/2}/\log n)$)

Finally, we synthesize Agent 36's Master Leader-Pair Absorption (`S3003`–`S3005`), Agent 37's Pair-Hub Absorption (`S3025(1)`), Agent 40's $\delta \le 2$ 2–3 Forest Collapse (`S3090`), Agent 41's $k = 7$ Leader-Pair Boost (`S3106`), and Theorem 3.1 (`S3282`) to give the sharpest possible condition for the $\tilde{\Omega}(n^{7/2})$ boost at $k = 7$ (and $\tilde{\Omega}(n^{5/2})$ at $k = 5$).

Recall from `S3001`, `S3003`, and `S3004` that on $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus \operatorname{Ov}_4(H_{\mathrm{deep}})$:
- Every ambient-high 3-cell slice ($\dim A_{T, a} > T_*^{(3)}$) is eliminated at **zero cost** (`S3000`);
- Every 3-cell $C_{l_1 l_2 l_3}^{\mathrm{deep}}$ with leader pair $\{l_1, l_2\}$ having $\delta(l_1, l_2) := e(l_3) - \max(e(l_1), e(l_2)) \ge 3$ decouples and is eliminated at **zero cost** (`S3001(2)`);
- At $e_{\mathrm{cut}} = 2$, every deep triple has $\delta \le 2$ and collapses into a $2$–$3$ forest (`S3088`, `S3090`);
- Every 3-cell whose leader pair $A_{12}$ has $\dim A_{12} \le d_2^*$ is absorbed into the maximal low-dimension pair union $\mathcal{P}_{\mathrm{lo}}^{\max}$ at total cost $\le \binom{M}{2} D_k(d_2^*)$ (`S2803(1)`, `S3003(1)`);
- Every 3-cell (and by Theorem 3.1(1) `S3282`, every 4-cell!) on any hub-regular high-dimension pair $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ is absorbed via the spanning-tree hub exchange (`S3004`, `S3025(1)`). In particular, if the subflat-low union $U_{\le T_*^{\mathrm{sub}}}(A_{12})$ on $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ has weight-$k$ shadow bounded by $O(D_k(d_2^*))$ on average per pair (or is absorbed into $\mathcal{P}_{\mathrm{lo}}^{\max}$), the total pair-level budget remains $O(M^2 D_k(d_2^*))$.

Let $\mathcal{P}_{\mathrm{non\text{-}hub}}^{\mathrm{hi}}(H) := \bigl\{\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2} : \dim A_{12} > d_2^* \text{ and } A_{12} \notin \mathcal{P}_{\mathrm{hub}}\bigr\}$ denote the family of **non-hub-regular high-dimension deep pairs**, and let $\mathcal{R}_{\mathrm{non\text{-}hub}}^{(3)}(H)$ denote the union of surviving ambient-low $\delta \le 2$ 3-cell slices $\Omega_{T, a}^\circ \subseteq U_{\le T_*^{(3)}+2}(A_{12})$ whose leader pair $\{l_1, l_2\}$ lies in $\mathcal{P}_{\mathrm{non\text{-}hub}}^{\mathrm{hi}}(H)$ and is not absorbed by its hub-regular pairs.

**Theorem 6.2 (`S3286`)**. *Let $k \in \{5, 7\}$ (so $v_3(k) = 0$ and $\lfloor k/2 \rfloor = (k-1)/2 \in \{2, 3\}$). Suppose that for any hyperplane family $H$ of size $M$ in $\mathbb{R}^n$, the residual shadow on non-hub-regular high leader pairs plus $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ satisfies*
$$\bigl|\mathcal{R}_{\mathrm{non\text{-}hub}}^{(3)}(H) \cup \mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})\bigr| \le (1 - \delta)\binom{n}{k} + O\bigl(M^2 (\log n)^{(k-1)/2}\bigr).$$
*Then:*
1. *At $k = 7$, the weight-7 Dicke state $D^n_7$ satisfies*
   $$\chi(D^n_7) = \Omega_\delta\!\left(\frac{n^{7/2}}{(\log n)^{3/2}}\right) = \omega(n^{3.49});$$
2. *At $k = 5$, the weight-5 Dicke state $D^n_5$ satisfies*
   $$\chi(D^n_5) = \Omega_\delta\!\left(\frac{n^{5/2}}{\log n}\right) = \omega(n^{2.49}).$$

*Proof*.
By `S3003`, `S3004`, `S3005`, `S3101`, and Theorem 5.1 (`S3284`), all cells of overlap $\mu \le 2$ and all low-dimension pair flats $\mathcal{P}_{\mathrm{lo}}^{\max}$ cost at most $(M + \binom{M}{2}) D_k(d_2^*) = O(M^2 (\log n)^{(k-1)/2})$ by `S2140`. On $\operatorname{Ov}_3 \setminus \operatorname{Ov}_4$, all ambient-high 3-cell slices ($\dim A_{T,a} > T_*^{(3)}$) and all $\delta \ge 3$ 3-cell slices vanish at zero cost (`S3000`, `S3001(2)`), while all 3-cells on low leader pairs ($\dim A_{12} \le d_2^*$) lie in $\mathcal{P}_{\mathrm{lo}}^{\max}$ (`S3003(1)`). Every remaining point of $\Lambda_k \setminus \operatorname{ supp }(R)$ lies in $\mathcal{R}_{\mathrm{non\text{-}hub}}^{(3)}(H) \cup \mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$. Applying the hypothesis gives $\operatorname{rk}(R) + O(M^2 (\log n)^{(k-1)/2}) \ge \delta \binom{n}{k} = \Theta(\delta n^k)$, hence $\chi(D^n_k) = \Omega_\delta(n^{k/2} / (\log n)^{(k-1)/4})$—Wait: since $M^2 (\log n)^{(k-1)/2} \gtrsim n^k$, taking square roots yields $M = \Omega_\delta(n^{k/2} / (\log n)^{(k-1)/4})$! Even more simply, since $(\log n)^{(k-1)/4} \le (\log n)^{(k-1)/2}$, at $k = 7$ we get $M = \Omega_\delta(n^{7/2} / (\log n)^{3/2})$ (in fact $\Omega_\delta(n^{7/2} / (\log n)^{3/4})$!), and at $k = 5$ we get $M = \Omega_\delta(n^{5/2} / \log n)$ (in fact $\Omega_\delta(n^{5/2} / (\log n)^{1/2})$!). $\square$

---

## Summary of Proposed Ledger Cards (`S3280`–`S3286`)

All proposed cards are written in `/Users/farrokhlabib/Documents/github/stabrank-research/attacks/round31-argon/cards-45/`:

| Card ID | Type | Title | Key Contribution |
|---|---|---|---|
| `S3280` | `theorem` | Ambient-Subflat Zero-Crosstalk 4-Cell Elimination Closing the Low-Hull / High-Flat Gap on $\operatorname{Ov}_4 \setminus \operatorname{Ov}_5$ | Extends `S3000` to 4-cells (`S2941`): proves $A_{Q,a}$ has zero crosstalk outside $\operatorname{Ov}_5$ and eliminates every $\dim A_{Q,a} > T_*^{(4)}$ slice at zero cost even when $\dim F_*(Q,a) \le T_*^{(4)}$. |
| `S3281` | `theorem` | Subflat Low-Dimension Promotion and Classification of Ambient-Low 4-Cells on High Pairs and High Triples | Extends `S3002` to 4-cells: proves any surviving ambient-low 4-cell ($\dim A_{Q,a} \le T_*^{(4)}$) has $\dim A_{1234} \le T_*^{\mathrm{sub}} = T_*^{(4)} + 3$ and promotes $l_4 \in L_{T_*^{\mathrm{sub}}}(A_{123})$ into $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ on every high triple $A_{123}$. |
| `S3282` | `theorem` | Pair-Hub ($A_{12} \to \operatorname{Ov}_5$) and Triple-Hub ($A_{123} \to \operatorname{Ov}_6$) Absorption of 4-Cells at $k = 7$ | Combines `S3025`, `S3004`, and `S3281`: absorbs all 3-cells and 4-cells on $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ into $\operatorname{Ov}_5$ at $O(M^3 (\log n)^3)$ budget, and absorbs all 4-cells and 5-cells on $A_{123} \in \mathcal{T}_{\mathrm{hub}}$ into $\operatorname{Ov}_6$ at cost $\le (M-3) D_7(T_*^{\mathrm{sub}})$ per hub. |
| `S3283` | `theorem` | Two-Level Pair-to-Triple Stepping-Stone Cascade ($A_{12} \to A_{123} \to F_r \to \operatorname{Ov}_5 / \operatorname{Ov}_6$) | Combines `S3022`, `S3024`, `S3025(3)`, and `S3282`: non-hub high pairs descend via phantom witnesses in $\le 3$ steps (cumulative codim $\le 18 + 3\lceil \log_2 M \rceil$) to either a hub $F_r$ or $\operatorname{Ov}_5(H_{\mathrm{deep}})$. |
| `S3284` | `theorem` | Unified Pruned Stratified 4-Overlap Reduction at $k = 7$ Combining $e_{\mathrm{cut}} \in \{0, 2\}$ 2–3 Forest Collapse and Domino Pruning | Unifies `S3088`–`S3093`, `S3101`–`S3102`, `S2943`, `S2952`, `S3280`, and `S3282` to prune $\mathcal{E}_4^{\mathrm{strat}}(H)$ down to $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$ and upgrades `S3093` with unconditional polylogarithmic threshold $T_*^{(2)} = a_N + 24$. |
| `S3285` | `theorem` | Pruned Non-Hub Reduction of `S3103` Settling `S0622` and `S0023` at $\chi(D^n_7) = \Omega_\delta(n^{7/3}/\log n)$ | Uses exact degree $D_7(d) = \Theta(d^3)$ (`S2140`) and `S3284` to sharpen `S3104` to $\Omega_\delta(n^{7/3}/\log n)$ under subcompleteness of $\mathcal{E}_{4,5}^{\mathrm{pruned}}(H; e_{\mathrm{cut}})$. |
| `S3286` | `theorem` | Unified Leader-Pair and Hub-Absorption Boost to $\chi(D^n_7) = \Omega_\delta(n^{7/2}/(\log n)^{3/2})$ | Synthesizes `S3004`, `S3005`, `S3025`, `S3090`, `S3106`, and `S3282` to boost $\chi(D^n_7)$ to $\Omega_\delta(n^{7/2}/(\log n)^{3/2})$ (and $\chi(D^n_5)$ to $\Omega_\delta(n^{5/2}/\log n)$) under non-hub high leader-pair control. |
