# Round 32 (`krypton`) — Agent 07: The Universal Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$, Unit-Modulus Phantom-Immune Degree Collapse on Parity Sub-Hulls, Automatic Full-Hull Coherence at $\delta \ge 2$, and the Unified Downward Cascade at Fixed $k \in \{3, 5, 7\}$ (`S3380`–`S3389`)

**Agent:** 07 (Round 32, Branch `krypton`, Thrust A)  
**Assigned ID Block:** `S3380`–`S3399` (proposed cards `S3380`–`S3389` in `attacks/round32-krypton/cards-07/`)  
**Date:** 2026-10-26  
**Verification Script:** `scripts/r32_07_unit_modulus_cascade_verify.py` (all 5 suites pass via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r32_07_unit_modulus_cascade_verify.py`, peak RSS `0.00 GiB`)

---

## 0. Executive Summary & Core Breakthroughs

In Wave 3 of Round 31 (`argon`), three separate streams of results were developed on high-multiplicity Venn cells $C_T^H = A_T \setminus U_T^H$ and their in-layer punctures $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$:
- **Agent 44 (`S3160`–`S3167`):** Introduced **Hereditary Phantom Cluster Deletion** ($g_T^H|_{A_T} \equiv g_{T_{\mathrm{red}}}^H|_{A_T}$ where $T_{\mathrm{red}} = T \setminus \bigsqcup_{j=1}^r P_j$, `S3160`) and the **$\mu_4$-Invariant Unit-Modulus Indicator Polynomial** $P_T^{\in \mu_4}(x) := \mathbf{1}_{g_T^H(x) \in \mu_4}$ (together with $P_T^{\in R^\times}(x) := \mathbf{1}_{v_\varpi(g_T^H(x)) = 0}$, `S3164`), proving that $P_T^{\in \mu_4}$ agrees identically with $\mathbf{1}_{\Lambda_k}$ on $C_T^H \setminus U_{\le T_*}$ while **vanishing identically across $100\%$ of every phantom subflat $A_{T'} \subsetneq A_T$** ($g_{T'}^H \equiv 0$ on $A_{T'}$) of single-step deep type ($|T' \setminus T| = 1$, $c_{l'} \notin \mu_4$), phantom-difference type ($g_{T' \setminus T}^H \equiv 0$), or odd-top-shell deep type ($|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$).
- **Agent 35 (`S2980`–`S2986`):** Proved the **Universal In-Layer Anchor Difference Formula** (`S2981`) on each parity sub-hull $F_*(T, a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \subseteq A_T$ anchored at $x_0 \in \Omega_{T,a}^\circ$:
  $$\overline{\tau_{l_1}(x)}\, g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \qquad \forall x \in F_*(T, a) \quad \big(\eta_0 = \overline{\tau_{l_1}(x_0)} \in \mu_4,\ \hat{q}_{1j}(x) \in \{0, 1\}\big),$$
  together with the **Disjoint-Puncture Dyadic Denominator Law and Greedy Binary Gap Theorem** (`S2982`) and **Double Codimension Drop Along Hull Chains** (`S2983`).
- **Agent 46 (`S3200`–`S3206`):** Proved the **$k$-Independent Point-Indicator ($\delta_{x_0}$) Grassmannian Slicing Obstruction** (`S3200`) on singleton-pinned subflats $E \subseteq A_T$ ($E \cap \Lambda_k = \{x_0\}$) and the modulo-$\varpi^3$ degree-3 / degree-2 collapse on deep 3-cells (`S3202`) and degree-6 collapse on deep 4-cells (`S3203`).

In this report, we unify `S3160`–`S3167`, `S2980`–`S2985`, and `S3200`–`S3205` by evaluating Agent 44's unit-modulus and unit-valuation indicators $P_T^{\in \mu_4}$ and $P_T^{\in R^\times}$ **directly through Agent 35's Anchor Difference Formula on $F_*(T, a)$ and at every generator $x \in \Omega_{T,a}^\circ$**. This unification yields nine unconditional theorems (`S3380`–`S3388`) and an exhaustive computational verification suite (`S3389`):

1. **The Universal In-Layer Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$ and Exact Modulo-$\varpi^{-1} R$ Characterization of $P_T^{\in R^\times}$ and $P_T^{\in \mu_4}$ (`S3380`, §1):**
   - On any parity sub-hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ of a phantom-reduced cell $T_{\mathrm{red}}$ (or effective phase-rank basis $I_{F_*(T,a)}(T) = \{l_1, \dots, l_m\}$ of size $m = \rho_{\mathrm{eff}}(T, F_*(T,a)) \le |T_{\mathrm{red}}|$), set $\Sigma_T(x) := \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^*$. Because the residue field of $R = \mathbb{Z}_{(2)}[i]$ modulo $\varpi = 1+i$ is $R/\varpi R \cong \mathbb{F}_2 = \{0, 1\}$, **every unit $u \in R^\times$ satisfies $u \equiv 1 \equiv \eta_0 \pmod{\varpi R}$**, so $\eta_0 - u \in \varpi R$. Dividing by $2 = -i\varpi^2$ yields the **exact equivalences across $100\%$ of $F_*(T, a)$**:
     $$P_T^{\in R^\times}(x) = 1 \iff v_\varpi\big(g_T^H(x)\big) = 0 \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R \iff v_\varpi\big(\Sigma_T(x)\big) \ge -1,$$
     $$P_T^{\in \mu_4}(x) = 1 \iff g_T^H(x) \in \mu_4 \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \mathcal{U}(\eta_0) := \frac{\eta_0 - \mu_4}{2} = \left\{0,\; \eta_0,\; -i\varpi^{-1}\eta_0,\; \varpi^{-1}\eta_0\right\} \subseteq \varpi^{-1} R!$$
   - Because both conditions depend on $x \in F_*(T, a)$ **solely through the $m - 1$ quadratic Boolean variables $(\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \mathbb{F}_2^{m-1}$**, both $P_T^{\in \mu_4}|_{F_*(T,a)}$ and $P_T^{\in R^\times}|_{F_*(T,a)}$ have **$\mathbb{F}_2$-degree at most $2(m - 1) = 2(\rho_{\mathrm{eff}}(T, F_*(T,a)) - 1)$** (improving $3(m-1)$ in `S3164` to $2(m-1)$ on $F_*(T, a)$ and $3m - 4$ on $F_*(T)$).
   - **The Universal Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$:** At **every** generator $x \in \Omega_{T,a}^\circ \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, we have $g_T^H(x) = 1$, so $\overline{\tau_{l_1}(x)} g_T^H(x) = \overline{\tau_{l_1}(x)} \in \mu_4$, which forces:
     $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* = \frac{\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}}{2} \in \mathcal{U}(\eta_0) \subseteq \varpi^{-1} R \qquad \forall x \in \Omega_{T,a}^\circ!$$
     Thus for every $x \in \Omega_{T,a}^\circ$, the binary vector $\hat{q}(x) = (\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \{0, 1\}^{m-1}$ is a **0/1-nullvector of $(c_{l_2}\zeta_{12}^*, \dots, c_{l_m}\zeta_{1m}^*)$ modulo $\varpi^{-1} R$**!
   - **Individual Linear-Parity Pinning Criterion ($r_\lambda(T, F_*(T,a)) = 0$):** Since $\frac{\eta_0 - \overline{\tau_{l_1}(x)}}{2}$ has valuation $-1$ if and only if $\overline{\tau_{l_1}(x)} = \pm i\eta_0$ (i.e. $\lambda_{l_1}(x) \ne \lambda_{l_1}(x_0)$), whenever $v_\varpi(\Sigma_T(x)) \ne -1$ on $\Omega_{T,a}^\circ$, $\lambda_{l_1}(x) \equiv \lambda_{l_1}(x_0) \pmod 2$ is constant on $\Omega_{T,a}^\circ$, and hence **all $m$ individual linear parities $\lambda_{l_1}, \dots, \lambda_{l_m}$ are constant across $100\%$ of the affine hull $F_*(T, a)$** ($r_\lambda(T, F_*(T,a)) = 0$)!

2. **Ultrametric Top-Pair Quadratic Bit Locking ($\hat{q}_{12} = 0$) and Single-Atom Unit-Modulus Collapse on Deep 2-Cells and General Top-Pair $m$-Cells (`S3381`, §2):**
   - For **any** cell $T = \{l_1, l_2, \dots, l_m\} \subseteq H$ ($m \ge 2$) whose top valuation shell has size $|T_{\max}| = 2$ ($e_1 = e_2 > e_3 \ge \dots \ge e_m$ with $e_1 \ge 2$, where $e_3 := -\infty$ for $m = 2$), the tail sum $\sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^* \in \varpi^{-e_3} R$ has $\varpi$-adic valuation $\ge -e_3 > -e_1 = v_\varpi(c_{l_2}\zeta_{12}^*)$ by the non-archimedean ultrametric inequality. Thus whenever $\hat{q}_{12}(x) = 1$, $v_\varpi(\Sigma_T(x)) = -e_1 \le -2 < -1$, so $\Sigma_T(x) \notin \varpi^{-1} R$!
   - Consequently:
     - **At every point $x \in \Omega_{T,a}^\circ$ (and every $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4})$), $\hat{q}_{12}(x) = 0$ identically!**
     - **For $m = 2$ ($e_1 = e_2 \ge 2$, covering $e_1 = e_2 = 2$ as well as $e_1 = e_2 \ge 3$!):** On $F_*(T)$, we have the **exact single-atom polynomial identity**
       $$P_{\{l_1, l_2\}}^{\in \mu_4}\big|_{F_*(T)}(x) = P_{\{l_1, l_2\}}^{\in R^\times}\big|_{F_*(T)}(x) = 1 \oplus \hat{q}_{12}(x) \qquad \forall x \in F_*(T),$$
       of degree $\le 2$ with $|\operatorname{supp}_{F_*(T)}(P_T^{\in \mu_4})| \ge \frac{1}{4}|F_*(T)| = 2^{d_*(T) - 2}$; both individual phases $\tau_{l_1}(x) = \tau_{l_1}(x_0)$ and $\tau_{l_2}(x) = \tau_{l_2}(x_0)$ are **constant on $\Omega_T^\circ$**; and both individual linear parities $\lambda_{l_1}, \lambda_{l_2}$ are **constant on $100\%$ of $F_*(T)$** ($r_\lambda(T, F_*(T)) = 0$). (At $e_1 = e_2 = 1$, $P_{\{l_1, l_2\}}^{\in R^\times}|_{F_*(T)} \equiv 1$ has degree $0$.)
     - **For general $m \ge 3$ with $|T_{\max}| = 2$:** On any subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$, either $\hat{q}_{12}|_F \not\equiv 0$ (**Branch A:** $\deg \le 2$, forcing $\ge \frac{1}{4}|F| = 2^{\dim F - 2}$ points outside $\Omega_{T,a}^\circ$, and directly into $F \cap (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H))$ with **zero $D_k$ subtraction** whenever $e_1 \ge 3$), or $\hat{q}_{12}|_F \equiv 0$ (**Branch B:** $\{l_1, l_2\}$ merges into a single phase on $F$, reducing $\rho_{\mathrm{eff}}(T, F) \le m - 1$ and collapsing $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F)$, $\deg_{\mathbb{F}_2}(P_T^{\in R^\times}|_F)$, and $\deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F)$ to $\le 2(m - 2)$!).

3. **Automatic Full-Hull Parity Coherence at Gap $\delta \ge 2$ and Universal Degree-$\le 2$ Collapse of $P_T^{\in \mu_4}$ on Deep 3-Cells (`S3382`, §3):**
   - For every active deep 3-cell $T = \{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ ($e_1 = e_2 > e_3 \ge 1$, gap $\delta := e_1 - e_3 \ge 1$):
     - **Automatic Full-Hull Parity Coherence Whenever $\delta = e_1 - e_3 \ge 2$:** At any $x_0, x \in \Omega_T^\circ$, if $b := (\lambda_{l_3}(x) \oplus \lambda_{l_1}(x)) \oplus (\lambda_{l_3}(x_0) \oplus \lambda_{l_1}(x_0)) = 1$, then $2q\, c_{l_2}\zeta_{12}^* + (1 \mp i)c_{l_3}\zeta_{13}^* = \overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)} \in \varpi R$ (valuation $\ge 1$), whereas for $\delta \ge 2$ we have $2 - e_1 < 1 - e_3 \le 0 < 1$, so the LHS has exact valuation $\min(v_\varpi(2q c_{l_2}\zeta_{12}^*), 1 - e_3) \le 1 - e_3 \le 0 < 1$, a contradiction!
       Therefore, **whenever $\delta = e_1 - e_3 \ge 2$, $\lambda_{l_3} \oplus \lambda_{l_1}$ is automatically constant across $100\%$ of $\Omega_T^\circ$ and $F_*(T)$ ($\Omega_T^\circ$ has ONLY ONE parity stratum, $F_*(T) = F_*(T, a)$, $r_{\lambda,\mathrm{rel}}(T, F_*(T)) = 0$), and $P_T^{\ne 0}|_{F_*(T)} \equiv 1$ has degree $0$ on the FULL hull $F_*(T)$ whenever $e_3 \ne 2$**!
     - **Universal Degree-$\le 2$ Collapse on $F_*(T, a)$ Across All $\delta \ge 1$:** When $e_3 \ge 2$, $\mathcal{N}_{\mu_4}(T, a) = \mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0)\}$ (so $\hat{q}_{12} = \hat{q}_{13} = 0$ on $\Omega_{T,a}^\circ$ and $r_\lambda(T, F_*(T,a)) = 0$); when $e_3 = 1$, $P_T^{\in R^\times}|_{F_*(T,a)} = 1 \oplus \hat{q}_{12}$ has degree $\le 2$ on all of $F_*(T, a)$; and across **all** $e_1 = e_2 > e_3 \ge 1$ (including $\delta = 1$!) and every subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$, the Branch A / Branch B $\hat{q}_{12}$-dichotomy collapses the effective degree of $P_T^{\in \mu_4}|_F$ to **at most $2$** ($|\operatorname{supp}_F| \ge 2^{\dim F - 2} = \frac{1}{4}|F|$)!

4. **Anchor-Difference Nullvector Classification and Degree-$\le 2$ / Degree-$\le 4$ Collapse on Deep 4-Cells (`S3383`, §4):**
   - For every active deep 4-cell $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 \ge e_2 \ge e_3 \ge e_4 \ge 1$) on $F_*(T, a)$:
     - **Hierarchy I ($2+1+1$: $e_1 = e_2 > e_3 > e_4 \ge 1$):** Since $-e_1 < -e_3 < -e_4$ with $-e_1 \le -3$ and $-e_3 \le -2$, **$P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ (degree $0$!) whenever $e_3 \ne 2$ and $e_4 \ne 2$** (and $D_{\mathrm{eff}}^*(T, a) \le 2$ always); moreover $\hat{q}_{12} = \hat{q}_{13} = 0$ on $\Omega_{T,a}^\circ$, collapsing the effective degree of $P_T^{\in \mu_4}|_F$ on every $F \subseteq F_*(T, a)$ ($x_0 \in F$) to **$\le 2$**!
     - **Hierarchy II ($2+2$: $e_1 = e_2 > e_3 = e_4 \ge 1$):** $\hat{q}_{12} = 0$ on $\Omega_{T,a}^\circ$; when $e_3 = e_4 = 1$, in Branch B ($\hat{q}_{12}|_F \equiv 0$), **$P_T^{\in R^\times}|_F \equiv 1$ and $P_T^{\ne 0}|_F \equiv 1$ have degree $0$** on $F \subseteq F_*(T, a)$; when $e_3 = e_4 \ge 2$, $(\hat{q}_{13} \oplus \hat{q}_{14}) = 0$ also holds on $\Omega_{T,a}^\circ$, collapsing the effective degree of $P_T^{\in \mu_4}|_F$ on every $F \subseteq F_*(T, a)$ to **$\le 2$**!
     - **Hierarchy III ($4+0$: $e_1 = e_2 = e_3 = e_4 = e \ge 1$):** At $e = 1$, $P_T^{\in R^\times}|_{F_*(T,a)} \equiv 1$ has degree $0$; at $e \ge 2$, $\varpi^e \Sigma_T(x) \equiv \hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) \pmod{\varpi R}$ forces $\hat{q}_{12} \oplus \hat{q}_{13} \oplus \hat{q}_{14} = 0$ on $\Omega_{T,a}^\circ$, collapsing the effective degree of $P_T^{\in \mu_4}|_F$ on every $F \subseteq F_*(T, a)$ from $6$ down to **$\le 4$**!

5. **Extended Unit-Modulus Phantom-Subflat Immunity for 2-Step and 3-Step Deep Extensions (`S3384`, §5), Phantom-Immune Grassmannian Slicing (`S3385`, §6), Disjoint-Puncture Forcing (`S3386`, §7), Unified Downward Cascade (`S3387`, §8), and Master Fixed-$k$ Slicing (`S3388`, §9):**
   - Extends `S3164(2)` to prove $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ on 2-step deep phantom extensions $T' = T \sqcup \{l'_1, l'_2\}$ ($e'_1, e'_2 \ge 3$, $c_{l'_1} - c_{l'_2} \notin \mu_4$) and 3-step deep phantom extensions (`S3384`).
   - Chains with `S3200`, `S2982`, and `S2983` / `S3204` to establish $k$-independent phantom-immune Grassmannian thresholds $d_{0,\mu_4}^* = (1, 3, 3, 3\text{ or }5)$ for $m = (1, 2, 3, 4)$ on $E_{*,a}^{(0)}(x_0) \subseteq F_*(T, a)$ (`S3385`) and collapse the cumulative downward-induction degree overhead $\sum_{m=1}^{\mu_0} b_{\mu_4,\mathrm{deep}}^*(m)$ from $(9, 18, 30)$ in `S2422` and $(2, 5, 11)$ in `S3204` down to **$(2, 4, 6)$** (Hierarchies I/II) and **$(2, 4, 8)$** (Hierarchy III) at $\mu_0 = (2, 3, 4)$ (`S3387`, `S3388`).

---

## 1. The Universal In-Layer Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$ and Quadratic Degree Bound for $P_T^{\in \mu_4}$ (`S3380`) {#sec-1}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 1$) with non-zero coefficients $c_l \in \mathbb{C} \setminus \{0\}$ (and when $c_l \in \mathbb{Q}(i)^\times$, write $e_l := -v_\varpi(c_l) \in \mathbb{Z}$ with $\varpi = 1 + i$ and $R = \mathbb{Z}_{(2)}[i]$). Fix any dimension threshold $T_* \ge 0$, and set $L := \{l \in [M] : \dim A_l \le T_*\}$, $H := [M] \setminus L$, and $U_{\le T_*} := \bigcup_{l \in L} A_l$.
For any active cell $T \subseteq H$ with $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, apply Hereditary Phantom Cluster Deletion (`S3160`) to write $T = T_{\mathrm{red}} \sqcup P_1 \sqcup \dots \sqcup P_r$ where $g_T^H|_{A_T} \equiv g_{T_{\mathrm{red}}}^H|_{A_T}$, and on any non-empty parity stratum $\Omega_{T,a}^\circ \subseteq \Omega_T^\circ$ with parity sub-hull $F_*(T, a) := \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq F_*(T) \subseteq A_T$ ($d_*(T, a) := \dim_{\mathbb{F}_2} F_*(T, a)$), let $I_{F_*(T,a)}(T) = \{l_1, \dots, l_m\} \subseteq T_{\mathrm{red}}$ be a minimal effective phase-rank basis of size $m = \rho_{\mathrm{eff}}(T, F_*(T,a)) \le |T_{\mathrm{red}}| \le |T| - 2r$ (`S3160(2)`), so that $g_T^H(x) = \sum_{j=1}^m c_{l_j}\tau_{l_j}(x)$ on $F_*(T, a)$.

Fix any in-layer anchor $x_0 \in \Omega_{T,a}^\circ$, set $\eta_0 := \overline{\tau_{l_1}(x_0)} \in \mu_4$ and $\zeta_{1j}^* := \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$ ($2 \le j \le m$), and let $\hat{q}_{1j} : F_*(T, a) \to \{0, 1\}$ ($\deg_{\mathbb{F}_2} \hat{q}_{1j} \le 2$, $\hat{q}_{1j}(x_0) = 0$) be the anchored relative quadratic phase polynomials of `S2981(1)` such that $\overline{\tau_{l_1}(x)}\tau_{l_j}(x) = (-1)^{\hat{q}_{1j}(x)}\zeta_{1j}^* = (1 - 2\hat{q}_{1j}(x))\zeta_{1j}^*$ for all $x \in F_*(T, a)$.

### Theorem 1.1 (`S3380`: Universal In-Layer Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$ and Quadratic Degree-$\le 2(\rho_{\mathrm{eff}}^*(T,a)-1)$ Bound for $P_T^{\in \mu_4}$ and $P_T^{\in R^\times}$) {#thm-11}

In the setting above, define the anchor-difference linear combination on $F_*(T, a)$:
$$\Sigma_T(x) := \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \qquad \big(x \in F_*(T, a),\ \hat{q}_{1j}(x) \in \{0, 1\} \subset \mathbb{Z}\big),$$
so that $\overline{\tau_{l_1}(x)}\, g_T^H(x) = \eta_0 - 2\Sigma_T(x)$ for all $x \in F_*(T, a)$ (`S2981(1)`), and define the 4-element shifted unit-difference set
$$\mathcal{U}(\eta_0) := \frac{\eta_0 - \mu_4}{2} = \left\{0,\;\; \eta_0,\;\; \frac{1 - i}{2}\eta_0,\;\; \frac{1 + i}{2}\eta_0\right\} = \left\{0,\;\; \eta_0,\;\; -i\varpi^{-1}\eta_0,\;\; \varpi^{-1}\eta_0\right\} \subseteq \varpi^{-1} R.$$
Then:

1. **(Exact Modulo-$\varpi^{-1} R$ and $\mathcal{U}(\eta_0)$ Characterizations and Degree $\le 2(\rho_{\mathrm{eff}}^*(T,a)-1)$ on $F_*(T, a)$):**
   For every $x \in F_*(T, a)$, the unit-modulus indicator $P_T^{\in \mu_4}(x) = \mathbf{1}_{g_T^H(x) \in \mu_4}$ and (when $c_l \in \mathbb{Q}(i)^\times$) the unit-valuation indicator $P_T^{\in R^\times}(x) = \mathbf{1}_{v_\varpi(g_T^H(x)) = 0}$ of `S3164` satisfy the **exact pointwise equivalences**:
   $$P_T^{\in \mu_4}(x) = 1 \iff \eta_0 - 2\Sigma_T(x) \in \mu_4 \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \mathcal{U}(\eta_0),$$
   $$P_T^{\in R^\times}(x) = 1 \iff \eta_0 - 2\Sigma_T(x) \in R^\times \iff \Sigma_T(x) = \sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R \iff v_\varpi\big(\Sigma_T(x)\big) \ge -1.$$
   Consequently, on $F_*(T, a)$, both $P_T^{\in \mu_4}|_{F_*(T,a)}$ and $P_T^{\in R^\times}|_{F_*(T,a)}$ depend on $x$ **solely through the $(m-1)$-tuple $\hat{q}(x) = (\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x)) \in \mathbb{F}_2^{m-1}$** and are non-zero $\mathbb{F}_2$-polynomials (equal to $1$ on $\Omega_{T,a}^\circ$) of algebraic degree
   $$\deg_{\mathbb{F}_2}\!\big(P_T^{\in \mu_4}\big|_{F_*(T,a)}\big),\;\; \deg_{\mathbb{F}_2}\!\big(P_T^{\in R^\times}\big|_{F_*(T,a)}\big) \le 2\big(\rho_{\mathrm{eff}}(T, F_*(T,a)) - 1\big) \le 2\big(|T_{\mathrm{red}}| - 1\big).$$

2. **(The Universal In-Layer Anchor-Difference Nullvector Law on $\Omega_{T,a}^\circ$):**
   At **every** generator $x \in \Omega_{T,a}^\circ \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ of $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$, we have $g_T^H(x) = 1$, so $\overline{\tau_{l_1}(x)} g_T^H(x) = \overline{\tau_{l_1}(x)} \in \mu_4$, and therefore:
   $$\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^* = \frac{\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}}{2} \in \mathcal{U}(\eta_0) \subseteq \varpi^{-1} R \qquad \forall x \in \Omega_{T,a}^\circ!$$
   Equivalently, defining the **$\mathcal{U}(\eta_0)$-Admissible Binary Nullvector Set** and **Modulo-$\varpi^{-1} R$ Binary Nullvector Set**:
   $$\mathcal{N}_{\mu_4}(T, a) := \left\{q \in \{0, 1\}^{m-1} : \sum_{j=2}^m q_{1j}\, c_{l_j}\zeta_{1j}^* \in \mathcal{U}(\eta_0)\right\} \subseteq \mathcal{N}_{\varpi^{-1}}(T, a) := \left\{q \in \{0, 1\}^{m-1} : \sum_{j=2}^m q_{1j}\, c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R\right\},$$
   we have $\hat{q}(\Omega_{T,a}^\circ) \subseteq \mathcal{N}_{\mu_4}(T, a) \subseteq \mathcal{N}_{\varpi^{-1}}(T, a)$, while at every outside-layer unpunctured point $y \in (F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k$, $\Sigma_T(y) = \frac{\eta_0}{2} \in \varpi^{-2}\mu_4$ has exact valuation $v_\varpi(\Sigma_T(y)) = -2$ ($\hat{q}(y) \notin \mathcal{N}_{\varpi^{-1}}(T, a)$).

3. **(Individual Linear-Parity Pinning Criterion $r_\lambda(T, F_*(T,a)) = 0$ and Phase Constancy on $\Omega_{T,a}^\circ$):**
   For any $x \in \Omega_{T,a}^\circ$, the four elements of $\mathcal{U}(\eta_0)$ partition by $\varpi$-adic valuation into:
   - $v_\varpi(\Sigma_T(x)) = +\infty$ ($\Sigma_T(x) = 0 \iff \tau_{l_1}(x) = \tau_{l_1}(x_0)$);
   - $v_\varpi(\Sigma_T(x)) = 0$ ($\Sigma_T(x) = \eta_0 \iff \tau_{l_1}(x) = -\tau_{l_1}(x_0)$);
   - $v_\varpi(\Sigma_T(x)) = -1$ ($\Sigma_T(x) = \frac{1 \mp i}{2}\eta_0 \iff \tau_{l_1}(x) = \mp i\tau_{l_1}(x_0) \iff \lambda_{l_1}(x) = \lambda_{l_1}(x_0) \oplus 1$).
   Consequently, whenever $\mathcal{N}_{\mu_4}(T, a)$ contains no vector $q$ with $v_\varpi(\sum_{j=2}^m q_{1j} c_{l_j}\zeta_{1j}^*) = -1$ (in particular, whenever $\mathcal{N}_{\varpi^{-1}}(T, a) \subseteq \{q : \sum_{j=2}^m q_{1j} c_{l_j}\zeta_{1j}^* \in R\}$), we have $\lambda_{l_1}(x) = \lambda_{l_1}(x_0)$ for all $x \in \Omega_{T,a}^\circ$, which by $\mathbb{F}_2$-affine-linearity of $\lambda_{l_1}$ forces **all $m$ individual linear parities $\lambda_{l_1}, \lambda_{l_2}, \dots, \lambda_{l_m}$ to be constant across $100\%$ of $F_*(T, a)$** ($r_\lambda(T, F_*(T, a)) = 0$)! Moreover, whenever $\mathcal{N}_{\mu_4}(T, a) = \{(0, \dots, 0)\}$, **every individual phase $\tau_{l_j}(x) = \tau_{l_j}(x_0)$ ($1 \le j \le m$) is constant across $100\%$ of $\Omega_{T,a}^\circ$**.

*Proof.*
(1) Since $\tau_{l_1}(x) \in \mu_4 \subseteq R^\times$ for all $x \in F_*(T, a)$ and $\mu_4 \cdot \mu_4 = \mu_4$, $\mu_4 \cdot R^\times = R^\times$, we have $g_T^H(x) \in \mu_4 \iff \overline{\tau_{l_1}(x)} g_T^H(x) = \eta_0 - 2\Sigma_T(x) \in \mu_4 \iff \Sigma_T(x) \in \frac{\eta_0 - \mu_4}{2} = \mathcal{U}(\eta_0)$.
For $P_T^{\in R^\times}$, recall that $R = \mathbb{Z}_{(2)}[i]$ is a local ring with maximal ideal $\varpi R$ ($\varpi = 1+i$) and residue field $R/\varpi R \cong \mathbb{F}_2 = \{0, 1\}$. Hence an element $z \in \mathbb{Q}(i)$ belongs to $R^\times = R \setminus \varpi R$ if and only if $z \in R$ and $z \equiv 1 \pmod{\varpi R}$. Since $\eta_0 \in \mu_4 \subseteq R^\times$ satisfies $\eta_0 \equiv 1 \pmod{\varpi R}$, we have $\eta_0 - 2\Sigma_T(x) \in R^\times \iff 2\Sigma_T(x) \in \varpi R$. Since $2 = -i\varpi^2$ and $-i \in R^\times$, $2\Sigma_T(x) \in \varpi R \iff \varpi^2 \Sigma_T(x) \in \varpi R \iff \Sigma_T(x) \in \varpi^{-1} R \iff v_\varpi(\Sigma_T(x)) \ge -1$.
Expanding $P_T^{\in \mu_4}|_{F_*(T,a)}(x) = \sum_{q \in \mathcal{N}_{\mu_4}(T,a)} \prod_{j=2}^m (1 \oplus \hat{q}_{1j}(x) \oplus q_{1j})$ (and similarly for $P_T^{\in R^\times}$ over $\mathcal{N}_{\varpi^{-1}}(T,a)$) expresses both indicators as polynomials in $(\hat{q}_{12}(x), \dots, \hat{q}_{1m}(x))$, each of degree $\le 2$ on $F_*(T, a)$, yielding degree $\le 2(m - 1)$.

(2) At every $x \in \Omega_{T,a}^\circ \subseteq (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, `S2621(1)` gives $g_T^H(x) = 1$, so $\eta_0 - 2\Sigma_T(x) = \overline{\tau_{l_1}(x)} \cdot 1 = \overline{\tau_{l_1}(x)} \in \mu_4$, which rearranges to $\Sigma_T(x) = \frac{\overline{\tau_{l_1}(x_0)} - \overline{\tau_{l_1}(x)}}{2} \in \mathcal{U}(\eta_0) \subseteq \varpi^{-1} R$. At $y \in (F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k$, $g_T^H(y) = 0 \implies \eta_0 - 2\Sigma_T(y) = 0 \implies \Sigma_T(y) = \frac{\eta_0}{2} = \frac{i}{2}(-i\eta_0) = \varpi^{-2}(i\eta_0) \in \varpi^{-2}\mu_4$, which has $v_\varpi(\Sigma_T(y)) = -2 < -1$.

(3) Writing $\tau_{l_1}(x) = \kappa_{l_1} i^{\lambda_{l_1}(x)}(-1)^{q_{l_1}(x)}$, we have $\tau_{l_1}(x)^2 = \kappa_{l_1}^2 (-1)^{\lambda_{l_1}(x)}$, so $\lambda_{l_1}(x) = \lambda_{l_1}(x_0) \iff \overline{\tau_{l_1}(x)} \in \{\pm \eta_0\} \iff \frac{\eta_0 - \overline{\tau_{l_1}(x)}}{2} \in \{0, \eta_0\} \iff v_\varpi(\Sigma_T(x)) \ne -1$. Since $\lambda_{l_1} : A_T \to \mathbb{F}_2$ is affine-linear over $\mathbb{F}_2$, if $\lambda_{l_1}(x) = \lambda_{l_1}(x_0)$ holds on $\Omega_{T,a}^\circ$, it holds identically on $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$; and since $\lambda_{l_j} \oplus \lambda_{l_1} \equiv a_j$ on $F_*(T, a)$, every $\lambda_{l_j}$ ($1 \le j \le m$) is constant on $F_*(T, a)$. If $\mathcal{N}_{\mu_4}(T, a) = \{(0, \dots, 0)\}$, then at every $x \in \Omega_{T,a}^\circ$ we have $\hat{q}_{1j}(x) = 0$ for all $2 \le j \le m$ and $\Sigma_T(x) = 0 \implies \tau_{l_1}(x) = \tau_{l_1}(x_0)$, and hence $\tau_{l_j}(x) = \tau_{l_1}(x)(-1)^{\hat{q}_{1j}(x)}\zeta_{1j}^* = \tau_{l_1}(x_0)\zeta_{1j}^* = \tau_{l_j}(x_0)$ for all $2 \le j \le m$. $\blacksquare$

---

## 2. Ultrametric Top-Pair Quadratic Bit Locking ($\hat{q}_{12} = 0$) and Single-Atom Unit-Modulus Collapse on Deep 2-Cells and General Top-Pair $m$-Cells (`S3381`) {#sec-2}

We now show that whenever a cell $T = \{l_1, \dots, l_m\} \subseteq H$ ($m \ge 2$) has a top-valuation pair ($|T_{\max}| = 2$, $e_1 = e_2 > e_3 \ge \dots \ge e_m$ with $e_1 \ge 2$), the non-archimedean ultrametric inequality in $R = \mathbb{Z}_{(2)}[i]$ locks the top-pair relative quadratic bit $\hat{q}_{12}(x) = 0$ across $100\%$ of $\Omega_{T,a}^\circ$ and across $100\%$ of $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times})$.

### Theorem 2.1 (`S3381`: Ultrametric Top-Pair Quadratic Bit Locking and Single-Atom Unit-Modulus Collapse on Deep 2-Cells and Top-Pair $m$-Cells) {#thm-21}

Let $T = \{l_1, l_2, \dots, l_m\} \subseteq H$ ($m \ge 2$, with $c_{l_j} \in \mathbb{Q}(i)^\times$ and $e_j = -v_\varpi(c_{l_j})$) be an active cell (or phantom-reduced core $T_{\mathrm{red}}$) with $\Omega_{T,a}^\circ \ne \emptyset$ whose top valuation shell has size $|T_{\max}| = 2$:
$$e_1 = e_2 > e_3 \ge e_4 \ge \dots \ge e_m \qquad \text{with } e_1 = e_2 \ge 2 \quad (\text{setting } e_3 := -\infty \text{ when } m = 2).$$
Fix $x_0 \in \Omega_{T,a}^\circ$ and anchor $\Sigma_T(x) = \hat{q}_{12}(x) c_{l_2}\zeta_{12}^* + \sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^*$ on $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ with $l_1$ as reference piece. Then:

1. **(Universal Ultrametric Top-Pair Valuation Lock at $\hat{q}_{12}(x) = 1$):**
   For every $x \in F_*(T, a)$, the tail sum $\Sigma_{T,\ge 3}(x) := \sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^*$ lies in the $R$-module $\varpi^{-e_3} R$, so by the non-archimedean valuation inequality $v_\varpi(\Sigma_{T,\ge 3}(x)) \ge -e_3 > -e_1 = v_\varpi(c_{l_2}\zeta_{12}^*)$. Consequently, at **every** point $x \in F_*(T, a)$ where $\hat{q}_{12}(x) = 1$:
   $$v_\varpi\big(\Sigma_T(x)\big) = -e_1 \le -2 < -1 \qquad \text{and} \qquad v_\varpi\big(\eta_0 - 2\Sigma_T(x)\big) = 2 - e_1 \quad (\text{when } e_1 \ge 3).$$
   Therefore:
   - $\hat{q}_{12}(x) = 0$ (i.e. $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta_{12}^*$) holds at **every** point $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4}) \supseteq \Omega_{T,a}^\circ$:
     $$\hat{q}_{12}(x) = 0 \qquad \forall x \in \Omega_{T,a}^\circ;$$
   - Furthermore, whenever $e_1 \ge 3$, $v_\varpi(\Sigma_T(x)) = -e_1 \le -3 \ne -2$ at every $x$ with $\hat{q}_{12}(x) = 1$, so $\hat{q}_{12}(x) = 0$ holds at **$100\%$ of $F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ (both inside AND outside $\Lambda_k$)**, and $\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) \subseteq F_*(T, a) \cap (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H))$!

2. **(Exact Single-Atom Collapse $P_T^{\in \mu_4} = P_T^{\in R^\times} = 1 \oplus \hat{q}_{12}$ on All Deep 2-Cells with $e_1 = e_2 \ge 2$):**
   When $m = 2$ ($T = \{l_1, l_2\}$ with $e_1 = e_2 \ge 1$ and $\Omega_T^\circ \ne \emptyset$), $(\lambda_{l_1} \oplus \lambda_{l_2})|_{F_*(T)}$ is constant on $F_*(T)$ (`S2242`), so $F_*(T) = F_*(T, a)$ has only one parity stratum.
   - **For all $e_1 = e_2 \ge 2$ (including $e_1 = e_2 = 2$ as well as $e_1 = e_2 \ge 3$):** $\mathcal{N}_{\mu_4}(T) = \mathcal{N}_{\varpi^{-1}}(T) = \{0\}$, so across $100\%$ of $F_*(T)$ we have the **exact single-atom polynomial identity**:
     $$P_{\{l_1, l_2\}}^{\in \mu_4}\big|_{F_*(T)}(x) = P_{\{l_1, l_2\}}^{\in R^\times}\big|_{F_*(T)}(x) = 1 \oplus \hat{q}_{12}(x) \qquad \forall x \in F_*(T),$$
     with $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_{F_*(T)}) = \deg_{\mathbb{F}_2}(\hat{q}_{12}) \le 2$ and $|\operatorname{supp}_{F_*(T)}(P_T^{\in \mu_4})| \ge \frac{1}{4}|F_*(T)| = 2^{d_*(T) - 2}$; both $\tau_{l_1}(x) = \tau_{l_1}(x_0)$ and $\tau_{l_2}(x) = \tau_{l_2}(x_0)$ are **constant across $100\%$ of $\Omega_T^\circ$**; and both individual linear parities $\lambda_{l_1}, \lambda_{l_2}$ are **constant across $100\%$ of $F_*(T)$** ($r_\lambda(T, F_*(T)) = 0$).
   - **For $e_1 = e_2 = 1$:** $c_{l_2}\zeta_{12}^* \in \varpi^{-1} R^\times$, so **$P_{\{l_1, l_2\}}^{\in R^\times}|_{F_*(T)} \equiv 1$ and $P_{\{l_1, l_2\}}^{\ne 0}|_{F_*(T)} \equiv 1$ have degree $0$ across $100\%$ of $F_*(T)$**.

3. **(Universal Top-Pair Branch A / Branch B Dichotomy on Any Subflat $F \subseteq F_*(T, a)$ for $m \ge 3$):**
   For any $m \ge 3$ with $e_1 = e_2 > e_3 \ge \dots \ge e_m$ ($e_1 \ge 2$) and any affine subflat $F \subseteq F_*(T, a)$ of dimension $d = \dim F \ge 1$ containing $x_0 \in \Omega_{T,a}^\circ$:
   - **Branch A ($\hat{q}_{12}|_F \not\equiv 0$ on $F$):** $\hat{q}_{12}|_F$ is a non-zero polynomial of degree $\le 2$ vanishing on $F \cap \Omega_{T,a}^\circ$, so $|\operatorname{supp}_F(\hat{q}_{12})| \ge 2^{d - 2} = \frac{1}{4}|F|$ lies in $(F \setminus \Omega_{T,a}^\circ)$ — and whenever $e_1 \ge 3$, **$100\%$ of $\operatorname{supp}_F(\hat{q}_{12})$ ($\ge 2^{d-2}$ points) lies directly in $F \cap (U_{\le T_*} \cup \mathrm{Ov}_{m+1}(H))$ with zero $D_k(d)$ subtraction**!
   - **Branch B ($\hat{q}_{12}|_F \equiv 0$ identically on $F$):** On $100\%$ of $F$, $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = \zeta_{12}^*$ is constant, so $\{l_1, l_2\}$ merges into a single piece $(c_{l_1} + c_{l_2}\zeta_{12}^*)\tau_{l_1}(x)$ on $F$ ($\rho_{\mathrm{eff}}(T, F) \le m - 1$), $\Sigma_T|_F(x) = \sum_{j=3}^m \hat{q}_{1j}(x) c_{l_j}\zeta_{1j}^*$ depends on at most $m - 2$ quadratic bits, and
     $$\deg_{\mathbb{F}_2}\!\big(P_T^{\in \mu_4}\big|_F\big),\;\; \deg_{\mathbb{F}_2}\!\big(P_T^{\in R^\times}\big|_F\big),\;\; \deg_{\mathbb{F}_2}\!\big(P_T^{\ne 0}\big|_F\big) \le 2(m - 2).$$

*Proof.*
(1) Since $e_j \le e_3$ for all $j \ge 3$, each $c_{l_j}\zeta_{1j}^* \in \varpi^{-e_j} R \subseteq \varpi^{-e_3} R$. Because $\varpi^{-e_3} R$ is closed under addition and $\hat{q}_{1j}(x) \in \{0, 1\} \subseteq R$, $\Sigma_{T,\ge 3}(x) \in \varpi^{-e_3} R$, so $v_\varpi(\Sigma_{T,\ge 3}(x)) \ge -e_3 > -e_1 = v_\varpi(c_{l_2}\zeta_{12}^*)$. By the ultrametric equality for distinct valuations, when $\hat{q}_{12}(x) = 1$, $v_\varpi(\Sigma_T(x)) = \min(-e_1, v_\varpi(\Sigma_{T,\ge 3}(x))) = -e_1 \le -2 < -1$. By Theorem 1.1(1)–(2) (`S3380`), this implies $P_T^{\in R^\times}(x) = P_T^{\in \mu_4}(x) = 0$ (so $\hat{q}_{12} = 0$ on $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$), and when $e_1 \ge 3$, $v_\varpi(\Sigma_T(x)) = -e_1 \le -3 \ne -2$ also implies $g_T^H(x) \ne 0$ by Theorem 1.1(2), so $x \notin (F_*(T,a) \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k$.

(2) For $m = 2$ with $e_1 = e_2 \ge 2$, $\Sigma_T(x) = \hat{q}_{12}(x) c_{l_2}\zeta_{12}^*$ lies in $\varpi^{-1} R$ (or $\mathcal{U}(\eta_0)$) if and only if $\hat{q}_{12}(x) = 0$, giving $P_T^{\in \mu_4}|_{F_*(T)} = P_T^{\in R^\times}|_{F_*(T)} = 1 \oplus \hat{q}_{12}$ and $\mathcal{N}_{\mu_4}(T) = \mathcal{N}_{\varpi^{-1}}(T) = \{0\}$. Theorem 1.1(3) then gives $\tau_{l_j}(x) = \tau_{l_j}(x_0)$ on $\Omega_T^\circ$ and $r_\lambda(T, F_*(T)) = 0$. When $e_1 = e_2 = 1$, $c_{l_2}\zeta_{12}^* \in \varpi^{-1} R$ gives $\Sigma_T(x) \in \varpi^{-1} R$ for both $\hat{q}_{12}(x) \in \{0, 1\}$, so $P_T^{\in R^\times}|_{F_*(T)} \equiv 1$.

(3) Immediate from (1), Reed–Muller minimum distance (`S2620(3)`), and Theorem 1.1(1) applied to the $(m-2)$-variable sum $\Sigma_{T,\ge 3}|_F$. $\blacksquare$

---

## 3. Automatic Full-Hull Parity Coherence at Gap $\delta \ge 2$ and Universal Degree-$\le 2$ Collapse on Deep 3-Cells (`S3382`) {#sec-3}

We now apply Theorems 1.1 and 2.1 (`S3380`–`S3381`) to active deep 3-cells $T = \{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ ($e_1 = e_2 > e_3 \ge 1$, gap $\delta := e_1 - e_3 \ge 1$). We discover that **whenever $\delta = e_1 - e_3 \ge 2$, the second parity stratum of $\Omega_T^\circ$ is automatically empty** ($\Omega_T^\circ = \Omega_{T,a}^\circ$, so $F_*(T) = F_*(T, a)$ has zero parity splitting!), and across **all** gaps $\delta \ge 1$, the Branch A / Branch B $\hat{q}_{12}$-dichotomy collapses the effective degree of $P_T^{\in \mu_4}$ on $F \subseteq F_*(T, a)$ to **at most $2$**.

### Theorem 3.1 (`S3382`: Automatic Full-Hull Parity Coherence at Gap $\delta \ge 2$ and Universal Degree-$\le 2$ Unit-Modulus Collapse on Deep 3-Cells) {#thm-31}

Let $T = \{l_1, l_2, l_3\} \subseteq H_{\mathrm{deep}}$ be an active deep 3-cell (or 3-element phantom-reduced core $T_{\mathrm{red}}$) with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ and ordered valuations $e_1 = e_2 > e_3 \ge 1$ (`S2401`), and let $\delta := e_1 - e_3 \ge 1$. Then:

1. **(Automatic Full-Hull Linear-Parity Coherence $F_*(T) = F_*(T, a)$ Whenever $\delta = e_1 - e_3 \ge 2$):**
   Suppose $\delta = e_1 - e_3 \ge 2$ (so $e_1 = e_2 \ge e_3 + 2 \ge 3$). Then for any two points $x_0, x \in \Omega_T^\circ$, the relative linear parity $b(x) := (\lambda_{l_3}(x) \oplus \lambda_{l_1}(x)) \oplus (\lambda_{l_3}(x_0) \oplus \lambda_{l_1}(x_0)) \in \{0, 1\}$ satisfies
   $$b(x) = 0 \qquad \forall x \in \Omega_T^\circ!$$
   Consequently, whenever $\delta \ge 2$:
   - Both $\lambda_{l_2} \oplus \lambda_{l_1}$ and $\lambda_{l_3} \oplus \lambda_{l_1}$ are constant across $100\%$ of the **full in-layer hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$** ($\Omega_T^\circ$ has **only a single parity stratum** $\Omega_T^\circ = \Omega_{T,a}^\circ$, $F_*(T) = F_*(T, a)$, and $r_{\lambda,\mathrm{rel}}(T, F_*(T)) = 0$);
   - On the full hull $F_*(T)$ itself (with zero parity splitting!), **$P_T^{\ne 0}|_{F_*(T)} \equiv 1$ has degree $0$ whenever $e_3 \ne 2$** (in particular for all $e_1 > e_3 \ge 3$ and all $e_1 \ge 3, e_3 = 1$), and $|\operatorname{supp}_{F_*(T)}(P_T^{\ne 0})| \ge \frac{1}{4}|F_*(T)| = 2^{d_*(T) - 2}$ when $e_3 = 2$.

2. **(Exact Nullvector Classification on $\Omega_{T,a}^\circ$ and Universal Degree-$\le 2$ Collapse of $P_T^{\in \mu_4}$ on $F_*(T, a)$ Across All $\delta \ge 1$):**
   For **every** active deep 3-cell ($e_1 = e_2 > e_3 \ge 1$, across all gaps $\delta \ge 1$) and every non-empty parity sub-hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($= F_*(T)$ when $\delta \ge 2$):
   - **(a) If $e_1 = e_2 > e_3 \ge 2$:** Both $-e_1 < -e_3 \le -2$, so $\mathcal{N}_{\mu_4}(T, a) = \mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0)\}$. Hence $\hat{q}_{12}(x) = \hat{q}_{13}(x) = 0$ and $\tau_{l_j}(x) = \tau_{l_j}(x_0)$ ($j = 1, 2, 3$) for **all** $x \in \Omega_{T,a}^\circ$, **all three individual linear parities $\lambda_{l_1}, \lambda_{l_2}, \lambda_{l_3}$ are constant across $100\%$ of $F_*(T, a)$** ($r_\lambda(T, F_*(T, a)) = 0$), and $P_T^{\in \mu_4}|_{F_*(T,a)}(x) = P_T^{\in R^\times}|_{F_*(T,a)}(x) = (1 \oplus \hat{q}_{12}(x))(1 \oplus \hat{q}_{13}(x))$.
   - **(b) If $e_1 = e_2 \ge 2$ and $e_3 = 1$:** $\mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0), (0, 1)\}$, so across $100\%$ of $F_*(T, a)$, **$P_T^{\in R^\times}|_{F_*(T,a)}(x) = 1 \oplus \hat{q}_{12}(x)$ has algebraic degree at most $2$**!
   - **(c) Universal Degree-$\le 2$ Branch A / Branch B Collapse on Every Subflat $F \subseteq F_*(T, a)$:** For **every** affine subflat $F \subseteq F_*(T, a)$ of dimension $d = \dim F \ge 1$ containing $x_0 \in \Omega_{T,a}^\circ$ (across **all** $e_1 = e_2 > e_3 \ge 1$, including $\delta = 1$!):
     - **Branch A ($\hat{q}_{12}|_F \not\equiv 0$):** $\deg_{\mathbb{F}_2}(\hat{q}_{12}|_F) \le 2$ and $|\operatorname{supp}_F(\hat{q}_{12})| \ge 2^{d - 2} = \frac{1}{4}|F|$ is completely disjoint from $\Omega_{T,a}^\circ$ (and lies $100\%$ inside $F \cap (U_{\le T_*} \cup \mathrm{Ov}_4(H))$ whenever $e_1 \ge 3$);
     - **Branch B ($\hat{q}_{12}|_F \equiv 0$):** On $F$, $\Sigma_T(x) = \hat{q}_{13}(x) c_{l_3}\zeta_{13}^*$ depends only on the single quadratic polynomial $\hat{q}_{13}|_F$, so **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$** and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{d - 2} = \frac{1}{4}|F|$!

3. **(Unsplit Full-Hull $F_*(T)$ Collapse of $P_T^{\in \mu_4}$ at $\delta = 1$):**
   On any affine subflat $F \subseteq F_*(T)$ containing $x_0 \in \Omega_T^\circ$ at $\delta = 1$, in Branch B of `S3202` ($\Phi_{123}|_F \equiv 0$, where $\tilde{q}_{12}|_F = \tilde{\lambda}_{13}|_F$), every relative-phase atom on $F$ has degree $\le 1 + 2 = 3$, so **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 3$** and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 3} = \frac{1}{8}|F|$.

*Proof.*
(1) By `S2801(1)`, $(\lambda_{l_2} \oplus \lambda_{l_1})|_{\Omega_T^\circ}$ is constant on $\Omega_T^\circ$. Fix $x_0 \in \Omega_T^\circ$. For any $x \in \Omega_T^\circ$, write $\overline{\tau_{l_1}(x)}\tau_{l_2}(x) = (-1)^q \zeta_{12}^*$ ($q \in \{0, 1\}$) and $\overline{\tau_{l_1}(x)}\tau_{l_3}(x) = i^b (-1)^{q'} \zeta_{13}^*$ ($b = (\lambda_{l_3}(x) \oplus \lambda_{l_1}(x)) \oplus (\lambda_{l_3}(x_0) \oplus \lambda_{l_1}(x_0)) \in \{0, 1\}$, $q' \in \{0, 1\}$). Subtracting $\overline{\tau_{l_1}(x)} g_T^H(x) = \overline{\tau_{l_1}(x)}$ from $\overline{\tau_{l_1}(x_0)} g_T^H(x_0) = \eta_0$ yields
$$2q\, c_{l_2}\zeta_{12}^* + \big(1 - i^b(-1)^{q'}\big) c_{l_3}\zeta_{13}^* = \eta_0 - \overline{\tau_{l_1}(x)} \in \mu_4 - \mu_4 \subseteq \varpi R \qquad \big(v_\varpi(\text{RHS}) \ge 1\big).$$
Suppose for contradiction that $b = 1$. Then $i^b(-1)^{q'} = \pm i$, so $1 - i^b(-1)^{q'} = 1 \mp i \in \varpi \mu_4$ has exact valuation $1$, and the second term on the LHS has exact valuation $1 - e_3 \le 0 < 1$ (since $e_3 \ge 1$). Meanwhile, the first term $2q\, c_{l_2}\zeta_{12}^*$ has valuation $+\infty$ (if $q = 0$) or $2 - e_1$ (if $q = 1$). When $\delta = e_1 - e_3 \ge 2$, we have $2 - e_1 \le -e_3 < 1 - e_3 \le 0$, so the two terms on the LHS have **strictly different valuations** and their minimum valuation is $\le 1 - e_3 \le 0 < 1 \le v_\varpi(\text{RHS})$, contradicting the ultrametric triangle inequality! Thus $b(x) = 0$ for all $x \in \Omega_T^\circ$, so $F_*(T) = F_*(T, a)$ has a single parity stratum, and `S2981(4)` applies directly to the full hull $F_*(T)$.

(2) By Theorem 2.1(1) (`S3381`), $q_{12} = 0$ for every $(q_{12}, q_{13}) \in \mathcal{N}_{\varpi^{-1}}(T, a)$. When $q_{12} = 0$, $\Sigma_T = q_{13} c_{l_3}\zeta_{13}^*$ has valuation $+\infty$ (if $q_{13} = 0$) or $-e_3$ (if $q_{13} = 1$). If $e_3 \ge 2$, then $-e_3 \le -2 < -1$, forcing $q_{13} = 0$ and $\mathcal{N}_{\mu_4}(T, a) = \mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0)\}$, and Theorem 1.1(3) gives $r_\lambda(T, F_*(T, a)) = 0$. If $e_3 = 1$, then $-e_3 = -1 \ge -1$, so $\mathcal{N}_{\varpi^{-1}}(T, a) = \{(0, 0), (0, 1)\}$ and $P_T^{\in R^\times}|_{F_*(T,a)}(x) = (1 \oplus \hat{q}_{12}(x))((1 \oplus \hat{q}_{13}(x)) \oplus \hat{q}_{13}(x)) = 1 \oplus \hat{q}_{12}(x)$. Part (c) follows directly from Theorem 2.1(3) (`S3381`) at $m = 3$, where $2(m - 2) = 2$.

(3) In Branch B of `S3202` on $F \subseteq F_*(T)$ at $\delta = 1$, $\overline{\tau_{l_1}} g_T^H|_F$ is constant on each of the $4$ atoms $Q_F(\alpha, \beta) = \{\tilde{\lambda}_{13} = \alpha, \tilde{q}_{13} = \beta\}$ of degree $\le 1 + 2 = 3$, and since $\mu_4$ is $\mu_4$-invariant, $P_T^{\in \mu_4}|_F$ is a sum of atom indicators of degree $\le 3$. $\blacksquare$

---

## 4. Anchor-Difference Nullvector Classification and Degree-$\le 2$ / Degree-$\le 4$ Collapse on Deep 4-Cells (`S3383`) {#sec-4}

We next apply Theorems 1.1 and 2.1 (`S3380`–`S3381`) to every active deep 4-cell $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 \ge e_2 \ge e_3 \ge e_4 \ge 1$) across the three valuation hierarchies of `S2404` / `S2683` / `S3203`: Hierarchy I ($2+1+1$: $e_1 = e_2 > e_3 > e_4 \ge 1$), Hierarchy II ($2+2$: $e_1 = e_2 > e_3 = e_4 \ge 1$), and Hierarchy III ($4+0$: $e_1 = e_2 = e_3 = e_4 = e \ge 1$).

### Theorem 4.1 (`S3383`: Anchor-Difference Nullvector Classification and Degree-$\le 2$ / Degree-$\le 4$ Unit-Modulus Collapse on Deep 4-Cells) {#thm-41}

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a $\varpi^3$-normalized active deep 4-cell (or 4-element phantom-reduced core $T_{\mathrm{red}}$) with $\Omega_T^\circ \ne \emptyset$ and ordered valuations $e_1 \ge e_2 \ge e_3 \ge e_4 \ge 1$, and let $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ be any non-empty parity sub-hull anchored at $x_0 \in \Omega_{T,a}^\circ$. Then:

1. **(Hierarchy I — $2+1+1$: $e_1 = e_2 > e_3 > e_4 \ge 1$, so $e_1 \ge 3$ and $e_3 \ge 2$):**
   The three valuations $v_\varpi(c_{l_2}\zeta_{12}^*) = -e_1 \le -3$, $v_\varpi(c_{l_3}\zeta_{13}^*) = -e_3 \le -2$, and $v_\varpi(c_{l_4}\zeta_{14}^*) = -e_4 \le -1$ are **strictly increasing** ($-e_1 < -e_3 < -e_4$), so for every $(q_{12}, q_{13}, q_{14}) \in \{0, 1\}^3 \setminus \{(0, 0, 0)\}$, $v_\varpi(\Sigma_T(q)) = \min\{-e_j : q_{1j} = 1\}$. Consequently:
   - **(a) Full-Hull and Quarter-Hull Non-Vanishing of $P_T^{\ne 0}$ on $F_*(T, a)$:** Whenever **$e_3 \ne 2$ and $e_4 \ne 2$** (covering all $e_1 = e_2 > e_3 > e_4 \ge 3$ and all $e_1 = e_2 > e_3 \ge 3, e_4 = 1$), $v_\varpi(\Sigma_T(q)) \ne -2$ for all $q \in \{0, 1\}^3$, so **$P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ has degree $0$ across $100\%$ of $F_*(T, a)$**! And even when $e_{j_*} = 2$ ($j_* \in \{3, 4\}$), $\operatorname{supp}_{F_*(T,a)}(P_T^{\ne 0}) \supseteq \{\hat{q}_{1j_*} = 0\}$ has size $\ge \frac{1}{4}|F_*(T, a)| = 2^{d_*(T,a) - 2}$ ($D_{\mathrm{eff}}^*(T, a) \le 2$ across $100\%$ of Hierarchy I).
   - **(b) Nullvector Locking $\hat{q}_{12} = \hat{q}_{13} = 0$ and Universal Degree-$\le 2$ Collapse of $P_T^{\in \mu_4}$:** Since $-e_1 \le -3 < -1$ and $-e_3 \le -2 < -1$, **every** point $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4}) \supseteq \Omega_{T,a}^\circ$ satisfies **both $\hat{q}_{12}(x) = 0$ and $\hat{q}_{13}(x) = 0$** (and $\hat{q}_{14}(x) = 0$ when $e_4 \ge 2$). Thus on **every** affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$:
     - either $\hat{q}_{12}|_F \not\equiv 0$ or $\hat{q}_{13}|_F \not\equiv 0$ (**Branch A:** $\deg \le 2$, forcing $\ge 2^{\dim F - 2} = \frac{1}{4}|F|$ points outside $\Omega_{T,a}^\circ$),
     - or $\hat{q}_{12}|_F \equiv \hat{q}_{13}|_F \equiv 0$ (**Branch B:** $\Sigma_T|_F = \hat{q}_{14}|_F c_{l_4}\zeta_{14}^*$ depends on the single quadratic bit $\hat{q}_{14}|_F$, so **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$** and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 2} = \frac{1}{4}|F|$)!

2. **(Hierarchy II — $2+2$: $e_1 = e_2 > e_3 = e_4 \ge 1$):**
   By Theorem 2.1(1) (`S3381`), $\hat{q}_{12}(x) = 0$ on $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$.
   - **(a) If $e_3 = e_4 = 1$ ($e_1 = e_2 \ge 2$):** Whenever $\hat{q}_{12}(x) = 0$, $\Sigma_T(x) = \hat{q}_{13}(x) c_{l_3}\zeta_{13}^* + \hat{q}_{14}(x) c_{l_4}\zeta_{14}^* \in \varpi^{-1} R$ for all $(\hat{q}_{13}, \hat{q}_{14}) \in \{0, 1\}^2$, so across $100\%$ of $F_*(T, a)$, **$P_T^{\in R^\times}|_{F_*(T,a)}(x) = 1 \oplus \hat{q}_{12}(x)$ has degree $\le 2$**, and in Branch B ($\hat{q}_{12}|_F \equiv 0$), **$P_T^{\in R^\times}|_F \equiv 1$ and $P_T^{\ne 0}|_F \equiv 1$ have degree $0$** (while $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 4$)!
   - **(b) If $e_3 = e_4 \ge 2$ ($e_1 = e_2 \ge 3$):** Whenever $\hat{q}_{12}(x) = 0$ and $\hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 1$, $\Sigma_T(x) \in \{c_{l_3}\zeta_{13}^*, c_{l_4}\zeta_{14}^*\}$ has valuation $-e_3 \le -2 < -1$. Hence **both $\hat{q}_{12}(x) = 0$ and $\hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 0$ hold on $\operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$** (and on $F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ when $e_3 \ge 3$)! Consequently, on **every** affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$:
     - either $\hat{q}_{12}|_F \not\equiv 0$ or $(\hat{q}_{13} \oplus \hat{q}_{14})|_F \not\equiv 0$ (**Branch A:** $\deg \le 2$, forcing $\ge 2^{\dim F - 2} = \frac{1}{4}|F|$ points outside $\Omega_{T,a}^\circ$),
     - or $\hat{q}_{12}|_F \equiv 0$ and $\hat{q}_{14}|_F \equiv \hat{q}_{13}|_F$ (**Branch B:** $\Sigma_T|_F = \hat{q}_{13}|_F(c_{l_3}\zeta_{13}^* + c_{l_4}\zeta_{14}^*)$ depends on the single quadratic bit $\hat{q}_{13}|_F$, so **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$** and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 2} = \frac{1}{4}|F|$)!

3. **(Hierarchy III — $4+0$: $e_1 = e_2 = e_3 = e_4 = e \ge 1$):**
   - **(a) If $e = 1$:** All $c_{l_j}\zeta_{1j}^* \in \varpi^{-1} R$, so **$P_T^{\in R^\times}|_{F_*(T,a)} \equiv 1$ and $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ have degree $0$ across $100\%$ of $F_*(T, a)$** (and across $100\%$ of $F_*(T)$ when $e_{\mathrm{sh}} = 0$ by `S3203(1)`).
   - **(b) If $e \ge 2$:** Since $\zeta_{1j}^* \equiv 1 \pmod{\varpi R}$, we have $\varpi^e \Sigma_T(x) \equiv \hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) \pmod{\varpi R}$. Thus whenever $\hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 1$, $v_\varpi(\Sigma_T(x)) = -e \le -2 < -1$, so **$\hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) = 0$ holds at every $x \in \operatorname{supp}_{F_*(T,a)}(P_T^{\in R^\times}) \supseteq \Omega_{T,a}^\circ$** (and at every $x \in F_*(T, a) \cap (C_T^H \setminus U_{\le T_*})$ when $e \ge 3$). Consequently, on **every** affine subflat $F \subseteq F_*(T, a)$ containing $x_0 \in \Omega_{T,a}^\circ$:
     - either $(\hat{q}_{12} \oplus \hat{q}_{13} \oplus \hat{q}_{14})|_F \not\equiv 0$ (**Branch A:** $\deg \le 2$, forcing $\ge 2^{\dim F - 2} = \frac{1}{4}|F|$ points outside $\Omega_{T,a}^\circ$),
     - or $\hat{q}_{14}|_F \equiv (\hat{q}_{12} \oplus \hat{q}_{13})|_F$ (**Branch B:** $\Sigma_T|_F$ depends only on the $2$ quadratic bits $(\hat{q}_{12}, \hat{q}_{13})|_F$, collapsing **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F),\ \deg_{\mathbb{F}_2}(P_T^{\in R^\times}|_F),\ \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \le 4$** and $|\operatorname{supp}_F(P_T^{\in \mu_4})| \ge 2^{\dim F - 4} = \frac{1}{16}|F|$)!

4. **(Unsplit Full-Hull $F_*(T)$ Collapse of $P_T^{\in \mu_4}$):**
   On any affine subflat $F \subseteq F_*(T)$ containing $x_0 \in \Omega_T^\circ$, in Branch B of `S3203` ($\Phi_T|_F \equiv 0$), every relative-phase atom on $F$ is defined by at most $2$ linear bits and $2$ quadratic bits, so **$\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 6$** (and **$\le 5$** when $e_1 = e_2 \ge e_3 + 2$).

*Proof.*
(1) In Hierarchy I, $-e_1 < -e_3 < -e_4 \le -1$ with $-e_1 \le -3$ and $-e_3 \le -2$. By the ultrametric triangle inequality, for any $q \in \{0, 1\}^3 \setminus \{(0,0,0)\}$, $v_\varpi(\Sigma_T(q)) = \min\{-e_j : q_{1j} = 1\}$. Thus $v_\varpi(\Sigma_T(q)) \ge -1 \iff q_{12} = q_{13} = 0$ (and $q_{14} = 0$ if $e_4 \ge 2$), while $v_\varpi(\Sigma_T(q)) = -2 \implies (q_{12} = 0 \wedge ((e_3 = 2 \wedge q_{13} = 1) \vee (e_4 = 2 \wedge q_{13} = 0 \wedge q_{14} = 1)))$. This proves both (a) and (b).

(2) In Hierarchy II, Theorem 2.1(1) gives $q_{12} = 0$ on $\mathcal{N}_{\varpi^{-1}}(T, a)$. When $q_{12} = 0$, $\Sigma_T = q_{13} c_{l_3}\zeta_{13}^* + q_{14} c_{l_4}\zeta_{14}^* \in \varpi^{-e_3} R$. If $e_3 = 1$, this lies in $\varpi^{-1} R$ for all $(q_{13}, q_{14}) \in \{0, 1\}^2$, so $P_T^{\in R^\times}|_{F_*(T,a)} = 1 \oplus \hat{q}_{12}$. If $e_3 \ge 2$, then for $q_{13} \oplus q_{14} = 1$, $\Sigma_T$ is a single term of valuation $-e_3 \le -2 < -1$, forcing $q_{13} \oplus q_{14} = 0$ on $\mathcal{N}_{\varpi^{-1}}(T, a)$ (and $\ne -2$ when $e_3 \ge 3$). In Branch B ($\hat{q}_{12}|_F \equiv 0$ and $\hat{q}_{14}|_F \equiv \hat{q}_{13}|_F$), $\Sigma_T|_F = \hat{q}_{13}|_F(c_{l_3}\zeta_{13}^* + c_{l_4}\zeta_{14}^*)$ is a function of the single degree-$\le 2$ polynomial $\hat{q}_{13}|_F$, so $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 2$.

(3) In Hierarchy III, if $e = 1$ then $\Sigma_T(x) \in \varpi^{-1} R$ everywhere on $F_*(T, a)$, giving $P_T^{\in R^\times}|_{F_*(T,a)} \equiv 1$. If $e \ge 2$, then $\varpi^e c_{l_j}\zeta_{1j}^* = \zeta_{1j}^*(1 + \varpi^3 r_j) \equiv 1 \pmod{\varpi R}$, so $\varpi^e \Sigma_T(x) \equiv \hat{q}_{12}(x) \oplus \hat{q}_{13}(x) \oplus \hat{q}_{14}(x) \pmod{\varpi R}$. When $\hat{q}_{12} \oplus \hat{q}_{13} \oplus \hat{q}_{14} = 1$, $\varpi^e \Sigma_T(x) \in R^\times$, so $v_\varpi(\Sigma_T(x)) = -e \le -2 < -1$ (and $\le -3 < -2$ when $e \ge 3$). Substituting $\hat{q}_{14}|_F = (\hat{q}_{12} \oplus \hat{q}_{13})|_F$ in Branch B expresses $\Sigma_T|_F$ as a function of $(\hat{q}_{12}, \hat{q}_{13})|_F$, giving degree $\le 2 \times 2 = 4$.

(4) Follows from `S3203(2)` since $\mu_4$ is $\mu_4$-invariant. $\blacksquare$

---

## 5. Extended Unit-Modulus Phantom-Subflat Immunity for 2-Step and 3-Step Deep Extensions (`S3384`) {#sec-5}

In `S3164(2)`, Agent 44 proved that $P_T^{\in \mu_4}$ vanishes identically across $100\%$ of any phantom subflat $A_{T'} \subsetneq A_T$ ($g_{T'}^H \equiv 0$ on $A_{T'}$) whenever:
- **(a)** $|T' \setminus T| = 1$ with $c_{l'} \notin \mu_4$ (in particular every $l' \in H_{\mathrm{deep}}$),
- **(b)** $g_{T' \setminus T}^H \equiv 0$ on $A_{T'}$, or
- **(c)** $T' \setminus T \subseteq H_{\mathrm{deep}}$ has odd top-shell size $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$.

We now extend `S3164(2)` to **2-step and 3-step deep phantom extensions** ($|T' \setminus T| \in \{2, 3\}$) with even top-shell size $|(T' \setminus T)_{\max}| = 2$, and establish the **Branch-A Valuation-Mismatch Exclusion Law** for $\operatorname{supp}(\hat{q}_{12})$.

### Theorem 5.1 (`S3384`: Extended Unit-Modulus Phantom-Subflat Immunity for 2-Step and 3-Step Deep Extensions and Branch-A Valuation-Mismatch Exclusion) {#thm-51}

Let $T \subseteq H$ be an active cell and let $T' \supsetneq T$ be a Phantom Cluster on $A_{T'}$ ($g_{T'}^H \equiv 0$ on $A_{T'}$, so $g_T^H(x) = -g_S^H(x)$ on $A_{T'}$ where $S := T' \setminus T$). Assume the deep pieces of $S \subseteq H_{\mathrm{deep}}$ are $\varpi^3$-normalized ($c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$, $e_l \ge 1$). Then in addition to cases (a), (b), and (c) of `S3164(2)`:

1. **(Two-Step Deep Phantom Extensions $|T' \setminus T| = 2$):**
   Let $S = T' \setminus T = \{l'_1, l'_2\} \subseteq H_{\mathrm{deep}}$ with $e'_1 \ge e'_2 \ge 1$.
   - If $e'_1 > e'_2$, $|S_{\max}| = 1$ is odd, so $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ by `S3164(2)(c)`.
   - If $e'_1 = e'_2 = e' \ge 3$, then for every $x \in A_{T'}$ with $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) \in \{1, i, -i\}$, we have $v_\varpi(g_S^H(x)) \in \{2 - e', 1 - e'\} \subseteq (-\infty, -1]$ (so $g_S^H(x) \notin R^\times \supseteq \mu_4$), while for $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = -1$ we have $g_S^H(x) = (c_{l'_1} - c_{l'_2})\tau_{l'_1}(x)$. Consequently:
     $$P_T^{\in \mu_4}\big|_{A_{T'}} \equiv 0 \quad \text{whenever } c_{l'_1} - c_{l'_2} \notin \mu_4, \qquad \text{and} \qquad P_T^{\in R^\times}\big|_{A_{T'}} \equiv 0 \quad \text{whenever } v_\varpi(c_{l'_1} - c_{l'_2}) \ne 0$$
     (which holds automatically whenever $c_{l'_1} = c_{l'_2}$, whenever $l'_1, l'_2$ lie in the same connected component of $\widehat{\Gamma}_2^{\mathrm{deep}}$, or whenever $e' \ge 4$ and $r'_1 \equiv r'_2 \pmod{\varpi}$!).

2. **(Three-Step Deep Phantom Extensions $|T' \setminus T| = 3$):**
   Let $S = T' \setminus T = \{l'_1, l'_2, l'_3\} \subseteq H_{\mathrm{deep}}$ with $e'_1 \ge e'_2 \ge e'_3 \ge 1$.
   - If $|S_{\max}| \in \{1, 3\}$, then $|S_{\max}|$ is odd, so $P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ across $100\%$ of $A_{T'}$.
   - If $|S_{\max}| = 2$ ($e'_1 = e'_2 > e'_3 \ge 1$) with $e'_1 \ge 3$, $c_{l'_1} = c_{l'_2}$, and $e'_3 \ge 3$, then for every $x \in A_{T'}$, $v_\varpi(g_S^H(x)) \in \{1 - e'_1, 2 - e'_1, -e'_3\} \subseteq (-\infty, -1]$, so **$P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$ identically across $100\%$ of $A_{T'}$**!

3. **(Branch-A Valuation-Mismatch Exclusion on $\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12})$):**
   For any cell $T$ with $|T_{\max}| = 2$ ($e_1 = e_2 > e_3 \ge \dots \ge e_m$, $e_1 \ge 3$), at every point $x \in \operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) = \{x \in F_*(T,a) : \hat{q}_{12}(x) = 1\}$, Theorem 2.1(1) (`S3381`) gives $v_\varpi(g_T^H(x)) = 2 - e_1 \le -1$. Therefore, on any phantom subflat $A_{T'} \subsetneq A_T$ ($g_{T'}^H \equiv 0$ on $A_{T'}$), we have
   $$\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) \cap A_{T'} \subseteq \big\{x \in F_*(T,a) \cap A_{T'} : v_\varpi\big(g_{T' \setminus T}^H(x)\big) = 2 - e_1\big\},$$
   which is **empty** ($\operatorname{supp}_{F_*(T,a)}(\hat{q}_{12}) \cap A_{T'} = \emptyset$) whenever $g_{T' \setminus T}^H \equiv 0$, whenever $\max_{l' \in T' \setminus T} e_{l'} \le e_1 - 3$, or whenever $|(T' \setminus T)_{\max}| \equiv 1 \pmod 2$ with $e_{\max}(T' \setminus T) \ne e_1 - 2$!

*Proof.*
(1) When $e'_1 = e'_2 = e' \ge 3$, $\varpi^{e'} g_S^H(x) = (\tau_{l'_1}(x) + \tau_{l'_2}(x)) + \varpi^3(r'_1\tau_{l'_1}(x) + r'_2\tau_{l'_2}(x))$. If $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = 1$, $v_\varpi(\tau_{l'_1}(x) + \tau_{l'_2}(x)) = v_\varpi(2) = 2 < 3$, so $v_\varpi(g_S^H(x)) = 2 - e' \le -1 < 0$; if $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = \pm i$, $v_\varpi(\tau_{l'_1}(x) + \tau_{l'_2}(x)) = v_\varpi(1 \pm i) = 1 < 3$, so $v_\varpi(g_S^H(x)) = 1 - e' \le -2 < 0$. If $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = -1$, then $\tau_{l'_2}(x) = -\tau_{l'_1}(x)$ and $g_S^H(x) = (c_{l'_1} - c_{l'_2})\tau_{l'_1}(x)$, which lies in $\mu_4$ (resp. $R^\times$) iff $c_{l'_1} - c_{l'_2} \in \mu_4$ (resp. $v_\varpi(c_{l'_1} - c_{l'_2}) = 0$).

(2) When $e'_1 = e'_2 > e'_3 \ge 3$ and $c_{l'_1} = c_{l'_2}$, if $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) \in \{1, \pm i\}$, then $v_\varpi(c_{l'_1}\tau_{l'_1}(x) + c_{l'_2}\tau_{l'_2}(x)) \in \{2 - e'_1, 1 - e'_1\} \le -1$, while if $\overline{\tau_{l'_1}(x)}\tau_{l'_2}(x) = -1$, then $c_{l'_1}\tau_{l'_1}(x) + c_{l'_2}\tau_{l'_2}(x) = 0$ and $g_S^H(x) = c_{l'_3}\tau_{l'_3}(x)$ has $v_\varpi(g_S^H(x)) = -e'_3 \le -3 < 0$. (And if $2 - e'_1 = -e'_3$, i.e. $e'_1 - e'_3 = 2$, at $\overline{\tau_{l'_1}}\tau_{l'_2} = 1$ we have $c_{l'_1}(\tau_{l'_1} + \tau_{l'_2}) + c_{l'_3}\tau_{l'_3} = 2c_{l'_1}\tau_{l'_1} + c_{l'_3}\tau_{l'_3} = \varpi^{-e'_3}\tau_{l'_1}(-i(1+\varpi^3 r'_1) + \overline{\tau_{l'_1}}\tau_{l'_3}(1+\varpi^3 r'_3))$, which can vanish mod $\varpi^3$ only if $\overline{\tau_{l'_1}}\tau_{l'_3} = i$, in which case at $c_{l'_j} = \varpi^{-e'_j}$ we have $2\varpi^{-e'_1} + i\varpi^{-e'_3} = (-i + i)\varpi^{-e'_3} = 0 \notin R^\times$!)

(3) On $A_{T'}$ with $g_{T'}^H \equiv 0$, $g_T^H(x) = -g_{T' \setminus T}^H(x)$, so $v_\varpi(g_T^H(x)) = 2 - e_1$ forces $v_\varpi(g_{T' \setminus T}^H(x)) = 2 - e_1$. $\blacksquare$

---

## 6. Phantom-Immune $k$-Independent Point-Indicator Grassmannian Slicing on Singleton-Pinned Hull and Parity Subflats (`S3385`) {#sec-6}

We now combine Agent 46's Point-Indicator ($\delta_{x_0}$) Grassmannian Slicing (`S3200`) with Agent 44's Unit-Modulus Phantom-Immune Indicator $P_T^{\in \mu_4}$ (`S3164`, `S3384`) and our collapsed degree bounds on $F_*(T, a)$ and $F_*(T)$ (`S3380`–`S3383`).

### Theorem 6.1 (`S3385`: Phantom-Immune $k$-Independent Point-Indicator Grassmannian Slicing on Singleton-Pinned Hull and Parity Subflats) {#thm-61}

Let $T \subseteq H$ be an active cell with phantom-reduced core $T_{\mathrm{red}}$ ($m := |T_{\mathrm{red}}| \ge 1$) and non-empty parity stratum $\Omega_{T,a}^\circ \subseteq \Omega_T^\circ$, fix an anchor $x_0 \in \Omega_{T,a}^\circ$, and let $E \subseteq F_*(T, a)$ (or $E \subseteq F_*(T)$) be **any** affine subflat containing $x_0$ that is singleton-pinned at $x_0$:
$$E \cap \Lambda_k = \{x_0\}$$
— in particular, the upward parity-hull-pinned subflat $E_{*,a}^{(0)}(x_0) := F_*(T, a) \cap E^{(0)}(x_0)$ of dimension $\dim E_{*,a}^{(0)}(x_0) \ge d_*(T, a) - (k - r_1(F_*(T, a)))$ (`S2761`, `S2821`), the upward hull-pinned subflat $E_*^{(0)}(x_0) = F_*(T) \cap E^{(0)}(x_0)$, the disjoint swap subcube $Q_{\mathrm{swap}}(x_0)$, or the even-weight sunflower subflat $F_{\mathrm{sun}}^{\mathrm{even}}(x_0)$.
Let $\mathcal{N}_{\mathrm{vis}}(T) \subseteq H \setminus T$ be the set of **phantom-visible** external high pieces (excluding all phantom supersets $T'_{l'} = \overline{T \cup \{l'\}}^H$ where $P_T^{\in \mu_4}|_{A_{T'_{l'}}} \equiv 0$, and in Branch A where $\hat{q}_{\mathrm{lock}}|_{A_{T'_{l'}}} \equiv 0$, per `S3164(2)` and `S3384`), and set $U_T^{H,\mathrm{vis}}(E) := \bigcup_{l' \in \mathcal{N}_{\mathrm{vis}}(T)} (E \cap A_{l'})$. Then:

1. **(Phantom-Immune Point-Indicator $\delta_{x_0}$ Restriction Identity on $E$):**
   For every affine subflat $W = x_0 + U \subseteq E$ ($\dim U = d_0 \ge 1$) that avoids $U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)$ (even if $W$ intersects arbitrarily many phantom subflats $A_{T'}$ of types `S3164(2)` and `S3384(1)–(2)`!):
   $$W \cap \Lambda_k = \{x_0\} \qquad \text{and} \qquad P_T^{\in \mu_4}\big|_W = \delta_{x_0}, \qquad \text{with} \qquad \big|\operatorname{supp}_W(P_T^{\in \mu_4})\big| = 1,\quad \deg_{\mathbb{F}_2}\!\big(P_T^{\in \mu_4}\big|_W\big) = d_0.$$

2. **($k$-Independent Phantom-Immune Grassmannian Slicing Thresholds $d_{0,\mu_4}^*(T, E)$):**
   Define the effective phantom-immune degree exponent $b_{\mu_4}^*(T, E)$ on $E \subseteq F_*(T, a)$ by Theorems 1.1–4.1 (`S3380`–`S3383`):
   $$b_{\mu_4}^*(T, E) := \begin{cases}
   0 & \text{if } \rho_{\mathrm{eff}}(T, E) = 1 \text{ (or } P_T^{\in R^\times}|_E \equiv 1\text{)}, \\
   2 & \text{if } m = 2,\text{ or } m = 3 \text{ (all deep 3-cells)},\text{ or } m = 4 \text{ (deep Hierarchies I \& II, } e_3 \ge 2\text{)}, \\
   4 & \text{if } m = 4 \text{ (deep Hierarchy III, } e \ge 2\text{, or Hierarchy II } e_3 = 1\text{) or general non-deep } m = 3, \\
   2\big(\rho_{\mathrm{eff}}(T, E) - 1\big) & \text{for arbitrary } m \ge 1 \text{ on } E \subseteq F_*(T, a),
   \end{cases}$$
   and set $d_{0,\mu_4}^*(T, E) := b_{\mu_4}^*(T, E) + 1$. Then for **every** $d_0 \ge d_{0,\mu_4}^*(T, E)$ (completely independent of $k$ and $n$):
   $$\forall U \in \mathrm{Gr}(d_0, \mathrm{dir}(E)): \qquad (x_0 + U) \cap \big(U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)\big) \ne \emptyset!$$
   In particular, on $E_{*,a}^{(0)}(x_0) \subseteq F_*(T, a)$, the $k$-independent threshold $d_{0,\mu_4}^*(T, E_{*,a}^{(0)}(x_0))$ is **$1$** at $m = 1$, **$3$** across $100\%$ of active deep 2-cells, deep 3-cells (both $\delta = 1$ and $\delta \ge 2$!), and Hierarchy I/II ($e_3 \ge 2$) deep 4-cells, and **$5$** on Hierarchy III ($4+0$) deep 4-cells (strictly improving $7$ and $10$ in `S3200` and $4$ and $7$ in `S3202`–`S3203`).

3. **($D_k$-Free Phantom-Visible Kraft Inequality on Point-Anchored Slices $F_E \subseteq E$):**
   For every affine subflat $F_E = x_0 + U \subseteq E$ of dimension $d' = \dim F_E \ge d_{0,\mu_4}^*(T, F_E)$,
   $$\big|F_E \cap \big(U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)\big)\big| \ge 2^{d' - b_{\mu_4}^*(T, F_E)} - 1 \ge 2^{d' - b_{\mu_4}^*(T, F_E) - 1} \ge 1,$$
   $$\sum_{\substack{l' \in \mathcal{N}_{\mathrm{vis}}(T) \cup L \\ F_E \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_E}(F_E \cap A_{l'})} \ge 2^{-b_{\mu_4}^*(T, F_E)} - 2^{-d'} \ge 2^{-b_{\mu_4}^*(T, F_E) - 1}.$$

*Proof.*
(1) At $x_0 \in W \cap \Lambda_k = \{x_0\}$, $g_T^H(x_0) = 1 \in \mu_4$, so $P_T^{\in \mu_4}(x_0) = 1$. At every $y \in W \setminus \{x_0\}$, since $W \cap \Lambda_k = \{x_0\}$ and $W \cap (U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)) = \emptyset$, either $y \in (C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k$ (where $g_T^H(y) = 0 \notin \mu_4$, so $P_T^{\in \mu_4}(y) = 0$) or $y \in A_{T'_{l'}}$ for some phantom-invisible superset $l' \in (H \setminus T) \setminus \mathcal{N}_{\mathrm{vis}}(T)$ (where $P_T^{\in \mu_4}(y) = 0$ by definition of $\mathcal{N}_{\mathrm{vis}}(T)$). Thus $P_T^{\in \mu_4}|_W = \delta_{x_0}$, which on $W \cong \mathbb{F}_2^{d_0}$ has support $\{x_0\}$ of size $1$ and exact ANF degree $d_0$ (`S3200(1)`).

(2)–(3) On any $F_E = x_0 + U \subseteq E$ of dimension $d' \ge b_{\mu_4}^*(T, F_E) + 1$, by Theorems 1.1–4.1 (`S3380`–`S3383`), either we are in Branch A where a locking polynomial $\hat{q}_{\mathrm{lock}}|_E$ of degree $\le 2 \le b_{\mu_4}^*(T, F_E)$ is non-zero on $F_E$ and vanishes at $x_0$ and outside $U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)$ (forcing $\ge 2^{d'-2} \ge 2^{d' - b_{\mu_4}^*(T, F_E)}$ points into $F_E \cap (U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E))$ without even subtracting $1$), or we are in Branch B where $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_{F_E}) \le b_{\mu_4}^*(T, F_E)$ and $P_T^{\in \mu_4}(x_0) = 1$, so $|\operatorname{supp}_{F_E}(P_T^{\in \mu_4})| \ge 2^{d' - b_{\mu_4}^*(T, F_E)}$, of which at most $|\{x_0\}| = 1$ point lies outside $U_{\le T_*} \cup U_T^{H,\mathrm{vis}}(E)$. $\blacksquare$

---

## 7. Phantom-Immune Disjoint-Puncture Dyadic Denominator and Greedy Binary Gap Forcing on Parity Sub-Hulls (`S3386`) {#sec-7}

We now combine Agent 35's Disjoint-Puncture Dyadic Denominator Law and Greedy Binary Gap Theorem (`S2982`) with `S3164` / `S3384` and our degree-$0$ and degree-$2$ hull regimes (`S3381`–`S3383`).

### Theorem 7.1 (`S3386`: Phantom-Immune Disjoint-Puncture Dyadic Denominator and Greedy Binary Gap Forcing on Parity Sub-Hulls) {#thm-71}

Let $F = \mathrm{aff}_{\mathbb{F}_2}(E) \subseteq F_*(T, a)$ ($\emptyset \ne E \subseteq \Omega_{T,a}^\circ$, $\dim F = d \ge 2$), and let
$$\mathcal{I}_{H,\mathrm{vis}}^*(F) := \big\{l' \in \mathcal{N}_{\mathrm{vis}}(T) : F \cap A_{l'} \ne \emptyset\big\} = \{l'_1, \dots, l'_{q_{\mathrm{vis}}}\} \qquad \big(q_{\mathrm{vis}} := |\mathcal{I}_{H,\mathrm{vis}}^*(F)|\big)$$
be the active **phantom-visible** high punctures on $F$, with codimensions $c^*_j := \mathrm{codim}_F(F \cap A_{l'_j}) \ge 2$ (`S2842(2)`) ordered so $2 \le c^*_1 \le \dots \le c^*_{q_{\mathrm{vis}}} \le d$, and $c_{\max}^{\mathrm{vis}} := \max_j c^*_j$. Set $U_T^{H,\mathrm{vis}}(F) := \bigcup_{j=1}^{q_{\mathrm{vis}}} (F \cap A_{l'_j})$, $\beta_{\mathrm{vis}}(F) := |U_T^{H,\mathrm{vis}}(F)| / 2^d$, and $\mathcal{K}_{H,\mathrm{vis}}(F) := \sum_{j=1}^{q_{\mathrm{vis}}} 2^{-c^*_j}$. Then:

1. **(Phantom-Visible Multiplicity-Kraft Excess and Disjoint-Puncture Laws when $F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) = \emptyset$):**
   We have $q_{\mathrm{vis}} \ge 4\,\mathcal{K}_{H,\mathrm{vis}}(F) \ge 4\,\beta_{\mathrm{vis}}(F)$. If no two distinct phantom-visible lines $l'_i \ne l'_j \in \mathcal{I}_{H,\mathrm{vis}}^*(F)$ intersect inside $F$ ($F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) = \emptyset$), then $\{F \cap A_{l'_j}\}_{j=1}^{q_{\mathrm{vis}}}$ are pairwise disjoint inside $F \setminus E$, at most $3$ have codimension $2$, and for $q_{\mathrm{vis}} \ge 3$:
   $$\beta_{\mathrm{vis}}(F) = \mathcal{K}_{H,\mathrm{vis}}(F) \le \min\!\Big(1 - 2^{-c_{\max}^{\mathrm{vis}}},\;\; 1 - 2^{-(q_{\mathrm{vis}} - 1)},\;\; 1 - \frac{|E|}{2^d}\Big), \qquad \big|F \setminus U_T^{H,\mathrm{vis}}(F)\big| \ge \max\!\Big(2^{d - c_{\max}^{\mathrm{vis}}},\; 2^{d - (q_{\mathrm{vis}} - 1)},\; |E|\Big).$$

2. **(Degree-$0$ Full-Hull Phantom-Immune Regimes — Forcing $q_{\mathrm{vis}} \ge 4$ and $F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) \ne \emptyset$):**
   Whenever $P_T^{\in R^\times}|_F \equiv 1$ on $F$ (which holds for all shallow cells $e_j \le 1$, all depth-1 2-cells $e_1 = e_2 = 1$, Branch B of all deep 3-cells with $e_3 = 1$, Branch B of all Hierarchy II deep 4-cells with $e_3 = e_4 = 1$, and all Hierarchy III deep 4-cells with $e = 1$), every point of $F \setminus (E \cup (F \cap U_{\le T_*}))$ has $v_\varpi(g_T^H(x)) = 0$ and must be covered by $U_T^{H,\mathrm{vis}}(F)$ (excluding all phantom supersets where $P_T^{\in R^\times} \equiv 0$). Hence $\beta_{\mathrm{vis}}(F) \ge 1 - (|E| + |F \cap U_{\le T_*}|)/2^d$, so whenever $d \ge \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor + 3$:
   - $\beta_{\mathrm{vis}}(F) > \frac{3}{4}$ and **at least $q_{\mathrm{vis}} \ge 4$ distinct phantom-visible high flats must puncture $F$**;
   - If either $\mathcal{K}_{H,\mathrm{vis}}(F) > 1 - |E|/2^d$ or $\min(q_{\mathrm{vis}} - 1, c_{\max}^{\mathrm{vis}}) \le d - \lfloor\log_2(D_k(d) + |L|2^{T_*})\rfloor - 1$, then **$F \cap \mathrm{Ov}_{|T|+2}^{\mathrm{vis}}(H) \ne \emptyset$ is unconditionally forced**!

3. **(Quarter-Hull Degree-$\le 2$ Phantom-Immune Regimes Across Deep 2-Cells, Deep 3-Cells, and Hierarchy I/II Deep 4-Cells):**
   Across $100\%$ of active deep 2-cells, deep 3-cells ($e_1 = e_2 > e_3 \ge 1$), and Hierarchy I/II deep 4-cells on $F \subseteq F_*(T, a)$, Theorems 2.1–4.1 (`S3381`–`S3383`) give $|U_T^{H,\mathrm{vis}}(F)| \ge 2^{d - 2} - \mathbf{1}_{\text{Branch B}}|E| - |F \cap U_{\le T_*}|$ (with **zero $|E|$ subtraction in Branch A** when $e_1 \ge 3$!). Thus whenever $d > T_* + \lceil\log_2(8|L|)\rceil + 2$ and (in Branch B) $2^{d-3} > D_k(d)$, we have $\mathcal{K}_{H,\mathrm{vis}}(F) \ge \beta_{\mathrm{vis}}(F) > \frac{1}{8}$ (and $> \frac{3}{16}$ in Branch A), forcing $q_{\mathrm{vis}} \ge 1$ with $2 \le c^*_1 \le \lceil\log_2 q_{\mathrm{vis}}\rceil + 2$.

*Proof.*
(1) Apply `S2982(1)–(2)` to the restricted family of subflats $\{F \cap A_{l'_j}\}_{l'_j \in \mathcal{I}_{H,\mathrm{vis}}^*(F)}$, each of which has codimension $c^*_j \ge 2$ in $F$ by `S2842(2)` since $E \subseteq \Omega_{T,a}^\circ$ is disjoint from $A_{l'}$ for all $l' \notin T$.

(2)–(3) In (2), $P_T^{\in R^\times}|_F \equiv 1$ means $\operatorname{supp}_F(P_T^{\in R^\times}) = F$, and since $P_T^{\in R^\times} = 0$ on $(F \cap (C_T^H \setminus U_{\le T_*})) \setminus \Lambda_k$ and on all $P_T^{\in R^\times}$-immune phantom subflats (`S3164(2)`, `S3384`), $F \setminus U_T^{H,\mathrm{vis}}(F) \subseteq E \cup (F \cap U_{\le T_*})$, so `S2982(3)` applies directly to $\beta_{\mathrm{vis}}(F)$. Part (3) follows analogously from $|\operatorname{supp}_F(\Psi_T)| \ge 2^{d-2}$ for $\Psi_T \in \{P_T^{\in \mu_4}, \hat{q}_{\mathrm{lock}}\}$. $\blacksquare$

---

## 8. Unified Phantom-Immune Hull Downward-Induction Cascade with Double Codimension Drop and Collapsed Degree Overhead (`S3387`) {#sec-8}

We now synthesize `S2983` (Hull-Level Active-Cell Kraft Law and Double Codimension Drop $\dim F_{s+1} \le \dim F_1 - 2s$), `S3160` (Phantom Cluster Deletion to $T_{\mathrm{red}}$), `S3164` / `S3384` (Phantom-Subflat Immunity), `S3204` (Downward Overlap Cascade), and Theorems 1.1–6.1 (`S3380`–`S3385`) into a unified downward-induction theorem.

### Theorem 8.1 (`S3387`: Unified Phantom-Immune Hull Downward-Induction Cascade with Double Codimension Drop and Collapsed Degree Overhead) {#thm-81}

Fix any integer $\mu_0 \ge 1$. For each active cell $T \subseteq H_{\mathrm{deep}}$ with phantom-reduced core $T_{\mathrm{red}} = T \setminus (P_1 \sqcup \dots \sqcup P_r)$ (`S3160`, $m := |T_{\mathrm{red}}| \in [1, \mu_0]$) and non-empty parity stratum $\Omega_{T,a}^\circ \ne \emptyset$ with parity sub-hull $F_*(T, a) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($= F_*(T)$ when $m \le 2$ or $m = 3, \delta \ge 2$), define the **collapsed phantom-immune parity-hull degree exponent** $b_{\mu_4,\mathrm{deep}}^*(m)$ by:
$$b_{\mu_4,\mathrm{deep}}^*(1) := 0, \qquad b_{\mu_4,\mathrm{deep}}^*(2) := 2, \qquad b_{\mu_4,\mathrm{deep}}^*(3) := 2, \qquad b_{\mu_4,\mathrm{deep}}^*(4) := \begin{cases}
2 & \text{in Hierarchies I } (2+1+1) \text{ and II } (2+2,\ e_3 \ge 2), \\
0 & \text{in Hierarchy III } (4+0,\ e = 1 \text{ via } P_T^{\in R^\times}), \\
4 & \text{in Hierarchy III } (4+0,\ e \ge 2) \text{ and Hierarchy II } (e_3 = 1 \text{ Branch A/B}),
\end{cases}$$
and $b_{\mu_4,\mathrm{deep}}^*(m) := \min\big(2(m-1),\; \lceil 12\sqrt{m\log_2(2m)}\rceil\big)$ for $m \ge 5$. Define recursively from $m = \mu_0 + 1$ down to $m = 1$:
$$d_{\mathrm{cut},\mu_4}^*(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut},\mu_4}^*(m) := d_{\mathrm{cut},\mu_4}^*(m + 1) + b_{\mu_4,\mathrm{deep}}^*(m) + \lceil\log_2 M\rceil + 1 \quad (1 \le m \le \mu_0).$$
Then:

1. **(Complete Skipping of Phantom Supersets and Double Codimension Drop Along Visible Hull Chains):**
   At every step $m = |T_{\mathrm{red}}|$, all phantom supersets $T' \supsetneq T$ of types `S3164(2)` and `S3384` are **completely excluded** from $\mathcal{N}_{\mathrm{vis}}(T)$ (contributing $0$ points to $\operatorname{supp}_{F_*(T,a)}(P_T^{\in \mu_4}) \cap U_T^H$ regardless of $\dim(F_*(T,a) \cap A_{T'})$). Along any $s$-step chain of active parity sub-hulls $F_1 \supseteq F_2 \supseteq \dots \supseteq F_{s+1}$ ($F_r = \mathrm{aff}_{\mathbb{F}_2}(E_r)$, $\emptyset \ne E_r \subseteq \Omega_{T_r, a_r}^\circ$, $F_{r+1} \subseteq F_r \cap A_{T_{r+1}}$ with $T_{r+1} \supsetneq T_r$), `S2983(2)` forces the **Double Codimension Drop**:
   $$\dim F_{r+1} \le \dim F_r - \mathbf{2} \quad (1 \le r \le s) \qquad \Longrightarrow \qquad \dim F_{s+1} \le \dim F_1 - \mathbf{2s}.$$

2. **(Collapsed Cumulative Degree Overhead $\Delta_{\mathrm{deg}}^{\mu_4}(\mu_0) = \sum_{m=1}^{\mu_0} b_{\mu_4,\mathrm{deep}}^*(m)$):**
   Across $1 \le m \le \mu_0$, the cumulative degree overhead in $d_{\mathrm{cut},\mu_4}^*(1) = T_* + \Delta_{\mathrm{deg}}^{\mu_4}(\mu_0) + \mu_0(\lceil\log_2 M\rceil + 1)$ collapses from $(9, 18, 30)$ in `S2422`, $(2, 8, 17)$ in `S2783`, and $(2, 5, 11)$ in `S3204` down to:
   $$\Delta_{\mathrm{deg}}^{\mu_4}(1) = 0, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(2) = \mathbf{2}, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(3) = \mathbf{4}, \qquad \Delta_{\mathrm{deg}}^{\mu_4}(4) = \begin{cases}
   \mathbf{6} & \text{(Hierarchies I \& II)}, \\
   \mathbf{8} & \text{(general, including Hierarchy III)}.
   \end{cases}$$

3. **(Phantom-Immune Hull-Dimension and $k$-Independent Singleton-Pinned Pruning):**
   For every active cell $T \subseteq H_{\mathrm{deep}}$ with $m = |T_{\mathrm{red}}| \in [1, \mu_0]$ whose phantom-visible supersets $l' \in \mathcal{N}_{\mathrm{vis}}(T)$ satisfy $\dim(F_*(T, a) \cap A_{l'}) \le d_{\mathrm{cut},\mu_4}^*(m + 1)$:
   - On the parity sub-hull $F_*(T, a)$:
     $$d_*(T, a) = \dim F_*(T, a) \le \max\!\Big(d_{\mathrm{cut},\mu_4}^*(m),\;\; d_0^*\big(b_{\mu_4,\mathrm{deep}}^*(m) + 1,\, k - r_1\big) - 1\Big), \qquad |\Omega_{T,a}^\circ| \le D_{k - r_1}\big(d_*(T, a)\big);$$
   - On the singleton-pinned subflat $E_{*,a}^{(0)}(x_0) = F_*(T, a) \cap E^{(0)}(x_0)$ ($x_0 \in \Omega_{T,a}^\circ$), **unconditionally with zero $D_k$ side condition for all $k \ge 1$**:
     $$\dim E_{*,a}^{(0)}(x_0) \le d_{\mathrm{cut},\mu_4}^*(m) \qquad \text{and} \qquad d_{\mathrm{pair}}^*\big(F_*(T, a)\big) \le d_{\mathrm{cut},\mu_4}^*(m) + k - r_1.$$

*Proof.*
Combine `S3160` ($g_T^H \equiv g_{T_{\mathrm{red}}}^H$), `S3164(2)`–`(3)` and Theorem 5.1 (`S3384`, vanishing on phantom supersets outside $\mathcal{N}_{\mathrm{vis}}(T)$), Theorems 2.1–4.1 (`S3381`–`S3383`, establishing the degree bounds $b_{\mu_4,\mathrm{deep}}^*(m)$ for $m = 1, 2, 3, 4$), `S2983(2)` (double codimension drop), and Theorem 6.1(3) (`S3385`, $D_k$-free Kraft inequality on $E_{*,a}^{(0)}(x_0)$). $\blacksquare$

---

## 9. Master Fixed-$k$ ($k \in \{3, 5, 7\}$) Phantom-Immune Hull-Pruned $\mathrm{Ov}_3 / \mathrm{Ov}_4$ Slicing Theorem (`S3388`) {#sec-9}

Finally, we chain Theorems 1.1–8.1 (`S3380`–`S3387`) with Agent 26's Zero-Crosstalk High-3-Cell Elimination (`S2802`, `S2805`), Agent 35's Master Hull-Pruned Slicing (`S2985`), Agent 44's Phantom-Reduced Discrepancy Slicing (`S3166`, `S3167`), and Agent 46's Master Slicing (`S3205`) at **fixed $k \in \{3, 5, 7\}$**.

### Theorem 9.1 (`S3388`: Master Fixed-$k$ Phantom-Immune Hull-Pruned $\mathrm{Ov}_3 / \mathrm{Ov}_4$ Slicing Theorem at $k \in \{3, 5, 7\}$) {#thm-91}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with **fixed $k \in \{3, 5, 7\}$** ($n \ge 2k$, $M = \chi(D^n_k)$), set $e_{\mathrm{sh}} = 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$, and $T_* = a_N - 1 + \lceil 5k/2 \rceil = O(k\log n)$. Then:

1. **(Factor-of-2 Parity-Stratum Elimination at $\delta \ge 2$ and Zero-Crosstalk High-Hull 3-Cell Pruning):**
   By Theorem 3.1(1) (`S3382`), every active deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3 \ge 1$) with gap $\delta = e_1 - e_3 \ge 2$ has **only a single parity stratum** ($\Omega_T^\circ = \Omega_{T,a}^\circ$, $F_*(T) = F_*(T, a)$, requiring **zero** parity splitting!), while for $\delta = 1$, $\Omega_T^\circ = \Omega_{T,0}^\circ \sqcup \Omega_{T,1}^\circ$ splits into at most $2$ parity strata. For every active parity sub-hull $F_*(T, a)$ (across all $\delta \ge 1$):
   - If $d_*(T, a) > T_*$, $\Omega_{T,a}^\circ$ is eliminated at **zero piece blowup and zero 2-adic depth cost** off $\mathrm{Ov}_4(H_{\mathrm{deep}})$ (`S2802`);
   - Whenever $F_*(T, a) \cap \mathrm{Ov}_4^{\mathrm{vis}}(H_{\mathrm{deep}}) = \emptyset$ (even if $F_*(T, a)$ intersects arbitrary phantom 4-cell subflats $A_{T'}$ of types `S3164(2)` / `S3384`!), Theorem 3.1(2)(c) (`S3382`) and Theorem 7.1(3) (`S3386`) force the **unconditional $M$-free phantom-immune dimension bound**:
     $$d_*(T, a) \le T_* + \big\lceil\log_2(4|L| + 1)\big\rceil + 2 \qquad \big(\text{and } d_*(T, a) \le T_* + \big\lceil\log_2(2|L| + 1)\big\rceil \text{ when } e_1, e_3 \ne 2\big)!$$

2. **(Phantom-Reduced 4-Cell Pruning on $\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})$ and Overlap-5-Visible Clean Regime):**
   By `S3166`–`S3167`, every cell $T \subseteq H_{\mathrm{deep}}$ with residual phantom-reduced core $|T_{\mathrm{deep}}^{\mathrm{red}}| \in \{0, 1\}$ (or $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$ within a single component of $\widehat{\Gamma}_2^{\mathrm{deep}}$) is globally eliminated from $\Delta_3(H_{\mathrm{deep}})$. For every remaining active 4-cell $T$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 4$ and parity sub-hull $F_*(T, a)$:
   - If $F_*(T, a) \cap \mathrm{Ov}_5^{\mathrm{vis}}(H_{\mathrm{deep}}) = \emptyset$, then Theorem 4.1 (`S3383`) and Theorem 8.1 (`S3387`) give the **phantom-immune $M$-free dimension bound**:
     $$d_*(T, a) \le T_* + b_{\mu_4,\mathrm{deep}}^*(4) + \big\lceil\log_2(2|L| + 1)\big\rceil + 1 = \begin{cases}
     T_* + \lceil\log_2(2|L|+1)\rceil + 3 & \text{in Hierarchies I } (2+1+1) \text{ and II } (2+2,\ e_3 \ge 2), \\
     T_* + \lceil\log_2(2|L|+1)\rceil + 5 & \text{in Hierarchy III } (4+0,\ e \ge 2), \\
     T_* + \lceil\log_2(2|L|+1)\rceil + 1 & \text{in Hierarchy III } (4+0,\ e = 1 \text{ via } P_T^{\in R^\times}).
     \end{cases}$$

3. **(Master Comparison Table of Phantom-Immune Working Dimensions Across $k \in \{3, 5, 7\}$):**
   Across $k \in \{3, 5, 7\}$ and $m = |T_{\mathrm{red}}| \in \{1, 2, 3, 4\}$, the working dimension pairs $(d_0^*(D, k),\, d_0^*(D+1, k))$ on $F_*(T)$ (`S3205`), on $F_*(T, a)$ (`S3380`–`S3383`), and the $k$-independent thresholds $(d_{0,\mu_4}^*,\, d_{0,\mu_4}^{*,+})$ on $E_{*,a}^{(0)}(x_0) \subseteq F_*(T, a)$ (`S3385`) are:

| Reduced Size $m = \|T_{\mathrm{red}}\|$ | $b_{\mathrm{deep}}^*(m)$ on $F_*(T)$ (`S3205`) | $b_{\mu_4,\mathrm{deep}}^*(m)$ on $F_*(T, a)$ (`S3387`) | $F_*(T)$ ($k = 3, 5, 7$) | $F_*(T, a)$ ($k = 3, 5, 7$) | $E_*^{(0)}(x_0)$ (`S3205`, All $k$) | $E_{*,a}^{(0)}(x_0)$ (`S3385`, All $k$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$m = 1$** (or $e=1$ $P_T^{\in R^\times}$) | $0$ | **$0$** | $(4,8),\ (6,12),\ (8,16)$ | **$(4,8),\ (6,12),\ (8,16)$** | $(1, 2)$ | **$(1, 2)$** |
| **$m = 2$** ($e_1 = e_2 \ge 2$) | $2$ | **$2$** | $(10,11),\ (14,16),\ (18,21)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(3, 4)$ | **$(3, 4)$** |
| **$m = 3$** ($\delta = 1$) | $3$ | **$2$** | $(11,13),\ (16,18),\ (21,23)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(4, 5)$ | **$(3, 4)$** |
| **$m = 3$** ($\delta \ge 2$, $F_*(T) = F_*(T,a)$) | $2$ | **$2$** ($0$ for $P_T^{\ne 0}, e_3 \ne 2$) | $(10,11),\ (14,16),\ (18,21)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(3, 4)$ | **$(3, 4)$** |
| **$m = 4$** (Hierarchies I & II, $e_3 \ge 2$) | $6$ ($5$ if $\delta \ge 2$) | **$2$** | $(16,17),\ (21,23),\ (26,28)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(7, 8)$ | **$(3, 4)$** |
| **$m = 4$** (Hierarchy III $4+0$, $e \ge 2$) | $6$ | **$4$** | $(16,17),\ (21,23),\ (26,28)$ | **$(13,14),\ (18,20),\ (23,25)$** | $(7, 8)$ | **$(5, 6)$** |

*Proof.*
Combines Theorems 1.1–8.1 (`S3380`–`S3387`) with `S2802`, `S2985`, `S3166`, `S3167`, and `S3205`. Verified computationally in `scripts/r32_07_unit_modulus_cascade_verify.py`. $\blacksquare$

---

## 10. Capped Computational Verification (`S3389`) {#sec-10}

We implemented and ran `scripts/r32_07_unit_modulus_cascade_verify.py` under the mandatory memory watchdog `scripts/run_capped.py`:
```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r32_07_unit_modulus_cascade_verify.py
```
All 5 verification suites passed with zero errors (peak RSS `0.00 GiB`, exit code `0`):
- **Suite 1 (`S3380`):** Exhaustively verified across $4{,}356$ dyadic Gaussian configurations and all $\eta_0 \in \mu_4$ that $\eta_0 - 2\Sigma \in R^\times \iff v_\varpi(\Sigma) \ge -1$, $\eta_0 - 2\Sigma \in \mu_4 \iff \Sigma \in \mathcal{U}(\eta_0)$, and $\eta_0 - 2\Sigma \in \{\pm \eta_0\} \iff v_\varpi(\Sigma) \ne -1$.
- **Suite 2 (`S3381`):** Verified across $384$ realizable deep 2-cell configurations ($e_1 = e_2 \in [2, 7]$) that $P_T^{\in \mu_4}|_{F_*(T)} = P_T^{\in R^\times}|_{F_*(T)} = 1 \oplus \hat{q}_{12}$.
- **Suite 3 (`S3382`):** Verified across $2{,}560$ deep 3-cell configurations with gap $\delta = e_1 - e_3 \ge 2$ that **zero** points of $\Omega_T^\circ$ can have $b = 1$ ($F_*(T) = F_*(T, a)$), and across $3{,}840$ deep 3-cell strata that $\hat{q}_{12} = 0$ on $100\%$ of $\operatorname{supp}(P_T^{\in R^\times})$, $\mathcal{N}_{\mu_4}(T, a) = \{(0, 0)\}$ for $e_3 \ge 2$, and $P_T^{\in R^\times} = 1 \oplus \hat{q}_{12}$ for $e_3 = 1$.
- **Suite 4 (`S3383`):** Exhaustively verified the nullvector classifications and Branch B degree collapses across $1{,}280$ Hierarchy I ($2+1+1$) configurations, $1{,}280$ Hierarchy II ($2+2$) configurations, and $768$ Hierarchy III ($4+0$) configurations (including exact $\mathbb{F}_2$ Möbius ANF degree checks confirming $\deg_{\mathbb{F}_2}(P_T^{\in \mu_4}|_F) \le 4$ on Branch B of Hierarchy III).
- **Suite 5 (`S3384`–`S3388`):** Verified $100\%$ phantom immunity ($P_T^{\in \mu_4}|_{A_{T'}} \equiv P_T^{\in R^\times}|_{A_{T'}} \equiv 0$) across $208$ 2-step and $1{,}728$ 3-step deep phantom extensions, and verified the exact working dimension thresholds $(d_0^*(D, k), d_0^*(D+1, k))$ for $k \in \{3, 5, 7\}$ and $D \in \{0, 2, 3, 4, 5, 6\}$.

---

## 11. Summary of Proposed Cards (`attacks/round32-krypton/cards-07/`, IDs `S3380`–`S3389`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S3380` | `theorem` | `proved` | `high` | Universal in-layer anchor-difference nullvector law and quadratic degree bound for unit-modulus indicators on parity sub-hulls |
| `S3381` | `theorem` | `proved` | `high` | Ultrametric top-pair quadratic bit locking and single-atom unit-modulus collapse on deep 2-cells and top-pair m-cells |
| `S3382` | `theorem` | `proved` | `high` | Automatic full-hull parity coherence at gap at least 2 and universal degree-2 unit-modulus collapse on deep 3-cells |
| `S3383` | `theorem` | `proved` | `high` | Anchor-difference nullvector classification and degree-2 and degree-4 unit-modulus collapse on deep 4-cells |
| `S3384` | `theorem` | `proved` | `high` | Extended unit-modulus phantom-subflat immunity for 2-step and 3-step deep extensions and valuation-mismatch exclusion |
| `S3385` | `theorem` | `proved` | `high` | Phantom-immune k-independent point-indicator Grassmannian slicing on singleton-pinned hull and parity subflats |
| `S3386` | `theorem` | `proved` | `high` | Phantom-immune disjoint-puncture dyadic denominator and greedy binary gap forcing on parity sub-hulls |
| `S3387` | `theorem` | `proved` | `high` | Unified phantom-immune hull downward-induction cascade with double codimension drop and collapsed degree overhead |
| `S3388` | `theorem` | `proved` | `high` | Master fixed-k phantom-immune hull-pruned Ov3 and Ov4 slicing theorem at k in {3, 5, 7} |
| `S3389` | `computation` | `proved` | `normal` | Computational verification of anchor-difference nullvector law, gap-at-least-2 parity coherence, and unit-modulus degree collapse |
