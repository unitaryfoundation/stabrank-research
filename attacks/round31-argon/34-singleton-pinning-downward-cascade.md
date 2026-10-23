# Round 31 Wave 3 (Branch `argon`) — Agent 34: Zero-Support Singleton Pinning Downward Cascade, Deeper-Subflat Phantom-Vacuum Degree Drop, and Chained Layer-Hull Swap Pruning at Fixed $k \in \{3, 5, 7\}$

**Agent:** 34 (`S2960`–`S2979`, used: `S2960`–`S2965`)  
**Date:** 2026-10-22  
**Status:** Complete. All six cards (`S2960`–`S2965`) are proved and computationally verified via `scripts/r31_34_singleton_pinning_cascade_check.py` (capped at 4 GiB, peak RSS 0.04 GiB, exit 0). Proposed cards are in `attacks/round31-argon/cards-34/`.

---

## 0. Executive Summary of Main Results

This report chains together four Wave 2 advances:
- **Zero-Support Singleton Pinning & Column-Class Refinement on Even-Swap Cosets** (`S2760`–`S2763`, Route 24);
- **Valuation-Free Relative-Phase Degree $\le 3(|T|-1)$ & Zero-Sum Phantom Cluster Cancellation** (`S2620`–`S2622`, Route 17);
- **Point-Anchored Hybrid Sinha–Lovitz / Reed–Muller Punctured-Cell Obstruction** (`S2780`–`S2784`, Route 25);
- **Dicke Layer-Hull Compression $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$, Universal Free-Cone Vanishing, Distance-$\ge 4$ Quotient Codes, and Cell-Hull Codimension-$\ge 2$ Puncture Immunity** (`S2820`–`S2821`, Route 27; `S2801`, Route 26; `S2842`, Route 28).

At any active in-layer cell point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the upward zero-support kernel subflat
$$E_0 := E_{\ker}^{(0)}(x_0) = x_0 + \mathbb{F}_2^{C_0(A_T) \setminus \mathrm{supp}(x_0)} \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Even}\!\big(C_v(A_T) \setminus \mathrm{supp}(x_0)\big) \subseteq A_T$$
has dimension $d_0 := \dim E_0 \ge s_0(A_T) + d_{\mathrm{pair}}(A_T) - k$ and satisfies `S2761(2)–(3)`:
1. **Singleton Pinning at Level $T$:** $E_0 \cap \Lambda_k = E_0 \cap \Lambda_{\le k} = \{x_0\}$;
2. **Total $\Lambda_k$-Emptiness on All Deeper Subflats ($T' \supsetneq T$):** For every external piece $l' \in H \setminus T$ and every proper superset $T' \supsetneq T$ in $H$, the deeper subflat $E_{T'} := E_0 \cap A_{T'}$ satisfies
   $$E_{T'} \cap \Lambda_k = \emptyset \qquad \forall T' \supsetneq T.$$

We establish five structural theorems (`S2960`–`S2964`, verified in `S2965`) tracing the consequences of $E_0 \cap \Lambda_k = \{x_0\}$ and $E_{T'} \cap \Lambda_k = \emptyset$ ($\forall T' \supsetneq T$):

1. **Zero-Support Kernel Refinement Law and Monotone Column-Class Growth on $E_{\ker}^{(0)}(x_0)$ (§1, Theorem 1.1, `S2960`).**
   - Extending `S2760` from $E_{\mathrm{pair}}(x_0)$ to the full upward zero-support kernel subflat $E_0 = E_{\ker}^{(0)}(x_0)$, we note the exact identity
     $$d_{\ker}(A_T) := s_0(A_T) + d_{\mathrm{pair}}(A_T) = n - |\mathcal{V}_{\mathrm{nz}}(A_T)|,$$
     where $|\mathcal{V}_{\mathrm{nz}}(A_T)|$ is the number of distinct non-zero column equivalence classes of $A_T$.
   - For any proper superset $T' \supsetneq T$ in $H$, let $A_{T'}$ partition $C_0^{(0)}(x_0) = C_{0,0}^{(0)} \sqcup C_{0,1}^{(0)} \sqcup \dots \sqcup C_{0, r_0^{(0)}}^{(0)}$ (with $C_{0,0}^{(0)} = C_0(A_{T'}) \setminus \mathrm{supp}(x_0)$ and $r_0^{(0)} \ge 0$ newly constrained non-zero column classes) and partition each $C_v^{(0)}(x_0)$ ($v \in \mathcal{V}_{\mathrm{nz}}(A_T)$) into $r_v^{(0)} \ge 1$ non-empty column classes. Whenever $E_0 \cap A_{T'} \ne \emptyset$, its relative codimension $c_{E_0}(A_{T'}) := \mathrm{codim}_{E_0}(E_0 \cap A_{T'})$ satisfies the **Codimension–Column-Class Sandwich**:
     $$1 \le c_{E_0}(A_{T'}) \le d_{\ker}^{(0)}(x_0; A_T) - d_{\ker}^{(0)}(x_0; A_{T'}) = r_0^{(0)} + \sum_{v : |C_v^{(0)}(x_0)| \ge 1} \big(r_v^{(0)} - 1\big) \le |\mathcal{V}_{\mathrm{nz}}(A_{T'})| - |\mathcal{V}_{\mathrm{nz}}(A_T)| = d_{\ker}(A_T) - d_{\ker}(A_{T'}).$$
   - Every external flat $l' \in H \setminus T$ that neither constrains $C_0^{(0)}(x_0)$ ($r_0^{(0)} = 0$) nor splits any $C_v^{(0)}(x_0)$ ($r_v^{(0)} = 1$ for all $v \ne 0$) is **100% disjoint from $E_{\ker}^{(0)}(x_0)$** ($E_0 \cap A_{l'} = \emptyset$). Every flat $l' \in H \setminus T$ meeting $E_0$ in codimension $c_{E_0}(A_{l'}) \ge 1$ strictly increases the number of non-zero column classes by at least $c_{E_0}(A_{l'}) \ge 1$.

2. **Deeper-Subflat Zero-$\Lambda_k$-Obstruction Reed–Muller / Sinha–Lovitz Law and Phantom-Vacuum Degree Drop Inside $E_{\ker}^{(0)}(x_0)$ (§2, Theorem 2.1, `S2961`).**
   - At level $T$ on $E_0$, $g_T^H(x_0) = 1 \ne 0$ forces $P_{T, E_0}^{\ne 0} \not\equiv 0$ with $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - b^*(T, E_0)}$ (`S2620`, `S2781`, `S2782`), while $|E_0 \cap \Lambda_k| = 1$ replaces $D_k(d_0)$ by $1$.
   - At **every** deeper level $T' \supsetneq T$ on $E_{T'} = E_0 \cap A_{T'}$, since $E_{T'} \cap \Lambda_k = \emptyset$, the target $\mathbf{1}_{\Lambda_k}$ is **identically zero** on $E_{T'}$, so $g_{T'}^H(y) = 0$ on $100\%$ of the pure cell $(E_{T'} \cap C_{T'}^H) \setminus U_{\le T_*}$! Thus $\mathrm{supp}(P_{T', E_{T'}}^{\ne 0}) \subseteq (E_{T'} \cap U_{\le T_*}) \cup \bigcup_{l'' \in \mathrm{Ref}_H(A_{T'}, x_0)} (E_{T'} \cap A_{l''})$ has **ZERO $\Lambda_k$ points** (not even $+1$).
   - **Phantom-Vacuum Cancellation & Degree Drop When $g_{T'}^H|_{E_{T'}} \equiv 0$:** Whenever a deeper subflat $E_{T'}$ ($T' \supsetneq T$) satisfies $g_{T'}^H|_{E_{T'}} \equiv 0$:
     - **(a) Complementary Cluster Locking:** $g_{T' \setminus T}^H(y) = -g_T^H(y)$ for all $y \in E_{T'}$, forcing $\rho(g_T^H|_{E_{T'}}) \le \min(|T|, |T' \setminus T|)$ and $g_{T' \setminus T}^H(y) \ne 0$ at every $y \in E_{T'} \cap \mathrm{supp}(P_{T, E_0}^{\ne 0})$. If $|T' \setminus T| = 1$ ($T' = T \cup \{l'\}$), $g_T^H(y) = -c_{l'}\tau_{l'}(y) \ne 0$ is nowhere zero on $E_0 \cap A_{l'}$.
     - **(b) Vacuum Degree Drop on All Supersets $T'' \supsetneq T'$:** By `S2622(3)`, the phantom cluster $T'$ cancels identically across all of $E_{T'}$, so for **every** superset $T'' \supsetneq T'$ ($E_{T''} = E_0 \cap A_{T''} \subseteq E_{T'}$),
       $$g_{T''}^H|_{E_{T''}} = g_{T'' \setminus T'}^H|_{E_{T''}},$$
       reducing the effective cluster size from $|T''|$ to $|T'' \setminus T'| = |T''| - |T'| \le |T''| - (|T| + 1)$ and the hybrid uncertainty exponent from $b^*(|T''|)$ to $b^*(|T''| - |T'|)$! In particular, for every 1-step extension $T'' = T' \cup \{l''\}$ ($|T'' \setminus T'| = 1$), $g_{T''}^H(y) = c_{l''}\tau_{l''}(y) \ne 0$ everywhere on $E_{T''}$, so $(E_{T''} \cap C_{T''}^H) \setminus U_{\le T_*} = \emptyset$ and $E_{T''} \setminus U_{\le T_*}$ is $100\%$ covered by $\bigcup_{l''' \in \mathrm{Ref}_H(A_{T''}, x_0)} (E_{T''} \cap A_{l'''})$ with exponent $b^*(1) = 0$!

3. **Unconditional Arbitrary-$\mu_0$ Hybrid Downward-Induction Swap and Kernel Pruning Sharpening `S2763` (§3, Theorem 3.1, `S2962`).**
   - Replacing `S2142`/`S2422`'s $3m$ by the hybrid exponent $b^*(m) = 0$ ($m=1$), $2$ ($m=2$), $\min(3(m-1), 12\sqrt{m\log_2(2m)})$ ($m \ge 3$) from `S2620` and `S2782`–`S2783` removes the $\mu_0 \le 6$ barrier completely and sharpens `S2763` to
     $$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big),$$
     saving $7, 10, 13, 16, 25$ dimensions at $\mu_0 = 2, 3, 4, 5, 8$ and reducing the asymptotic degree overhead from $\frac{3}{2}\mu_0(\mu_0+1)$ to $O(\mu_0^{3/2}\sqrt{\log \mu_0})$.
   - On every active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$:
     $$\dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - 1, \qquad s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k,$$
     and $A_T$ has at least $|\mathcal{V}_{\mathrm{nz}}(A_T)| \ge n - d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - k + 1$ distinct non-zero column equivalence classes.

4. **Point-Anchored Hyperplane Slicing and $k$-Independent Unpunctured Subflat Obstruction Inside $E_{\ker}^{(0)}(x_0)$ (§4, Theorem 4.1, `S2963`).**
   - Because **every** affine subflat $F_0 \subseteq E_{\ker}^{(0)}(x_0)$ containing $x_0$ satisfies $F_0 \cap \Lambda_k = \{x_0\}$ ($|F_0 \cap \Lambda_k| = 1$ instead of $D_k(\dim F_0)$), applying `S2483`, `S2780`, and `S2782` inside $E_0 = E_{\ker}^{(0)}(x_0)$ drops the unpunctured subflat threshold from $d_{\mathrm{SL-RM}}(T, k)$ to the **$k$-independent threshold**:
     $$d_{\mathrm{SL-RM}}^{(0)}(T) := \lfloor b^*(T, E_0) \rfloor + 1 \le \lfloor b^*(|T|) \rfloor + 1 \qquad \big(1 \text{ at } |T|=1,\; 3 \text{ at } |T|=2,\; 7 \text{ at } |T|=3\big).$$
   - Consequently, whenever $\dim E_{\ker}^{(0)}(x_0) \ge T_* + \lceil b^*(T, E_0) \rceil + k_0 + \lceil \log_2(2|L|+1) \rceil + 2$, the low-codimension kernel-refining punctures $S_{\mathrm{low}}^{(0)}(T, c_*)$ have functional cut rank $r_{\mathrm{low}}^{(0)}(T, c_*) \ge k_0 + 1$ on $E_0$, and any $s$ functionally independent codimension-1 punctures $l'_1, \dots, l'_s$ of $E_0$ intersect in a single non-empty zero-support subflat $E_0 \cap A_{T \cup \{l'_1, \dots, l'_s\}} \subseteq (E_0 \cap \mathrm{Ov}_{|T|+s}(H)) \setminus \Lambda_k$ of exact dimension $\dim E_0 - s$ with $|\mathcal{V}_{\mathrm{nz}}(A_{T \cup \{l'_1, \dots, l'_s\}})| \ge |\mathcal{V}_{\mathrm{nz}}(A_T)| + s$.

5. **Chained Layer-Hull and Cell-Hull Free-Cone Elimination and Swap-Capped Capacity Bounds for All $\mu_0$ (§5, Theorem 5.1, `S2964`).**
   - Chaining `S2962` with `S2820`–`S2821` (Layer-Hull Two-Part Decomposition) and `S2801`/`S2842` (Cell-Hull Codimension-$\ge 2$ Puncture Law on $F_*(T) = \mathrm{aff}(\Omega_T^\circ)$):
     - The hull swap subspace embeds into the ambient kernel: $V_{\mathrm{pair}}(A_T^{(k)}) \subseteq V_{\ker}(A_T) \cap \mathrm{dir}(A_T^{(k)})$ and $E_{\mathrm{pair}}^{(0)}(x_0; A_T^{(k)}) \subseteq E_{\ker}^{(0)}(x_0; A_T) \cap A_T^{(k)}$, so
       $$d_{\mathrm{pair}}^{(k)}(A_T) \le s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}^{(k)}(A_T) \le \max\big(s_0(A_T), s_{\max}(A_T)\big) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k.$$
     - Because $s_0(A_T^{(k)}) = 0$ identically (`S2820`), the origin-containing free-cone term $\binom{d_{\mathrm{cut}}(|T|)+k-1}{k}\mathbf{1}_{0 \in A_T}$ in `S2763(3)` **vanishes unconditionally** (even if $0 \in A_T$!), yielding for all $\mu_0 \ge 1$ and fixed $k \in \{3, 5, 7\}$:
       $$\big|A_T \cap \Lambda_k\big| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A_T)\big),$$
       $$\big|\Omega_T^\circ\big| = \big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le \left(1 + \left(\frac{k - 1 - r_1^*}{2} + \frac{1}{k - r_1^*}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1^*}\!\big(d_*(T)\big),$$
       where $d_*(T) = \dim F_*(T) \le d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1 + d_{\mathrm{code}}^{(k)}(A_T)$ and every external puncture meeting $F_*(T)$ has relative codimension $\ge 2$ in $F_*(T)$.

---

## 1. Zero-Support Kernel Refinement Law and Monotone Column-Class Growth on $E_{\ker}^{(0)}(x_0)$ (`S2960`) {#sec-1}

Recall from `S2560` that for any non-empty affine flat $A_T = \bigcap_{l \in T} A_l = \{x \in \mathbb{F}_2^n : M_T x = b_T\}$, the coordinate set $[n]$ partitions into the free coordinate class $C_0(A_T) = \{i \in [n] : M_T e_i = 0\}$ ($s_0(A_T) = |C_0(A_T)|$) and the non-zero column equivalence classes $\{C_v(A_T)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)}$ ($s_v(A_T) = |C_v(A_T)| \ge 1$). Since $\sum_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} s_v(A_T) = n - s_0(A_T)$ and $d_{\mathrm{pair}}(A_T) = \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} (s_v(A_T) - 1) = (n - s_0(A_T)) - |\mathcal{V}_{\mathrm{nz}}(A_T)|$, the ambient kernel subspace
$$V_{\ker}(A_T) := \mathbb{F}_2^{C_0(A_T)} \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Even}\!\big(C_v(A_T)\big) \subseteq \mathrm{dir}(A_T)$$
has dimension equal to $n$ minus the number of non-zero column classes of $A_T$:
$$d_{\ker}(A_T) := \dim V_{\ker}(A_T) = s_0(A_T) + d_{\mathrm{pair}}(A_T) = n - |\mathcal{V}_{\mathrm{nz}}(A_T)|.$$

We now extend the column-class refinement law `S2760` from a single even-swap coset $x_0 + \mathrm{Even}(C)$ to the **full upward zero-support kernel subflat** $E_{\ker}^{(0)}(x_0) = x_0 + V_{\ker}^{(0)}(x_0; A_T) \subseteq A_T$ (`S2761`).

### Theorem 1.1 (`S2960`: Zero-Support Kernel Refinement Law, Non-Refining Flat Disjointness, and Monotone Column-Class Growth on $E_{\ker}^{(0)}(x_0)$) {#thm-11}

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be a non-empty intersection flat, let $x_0 \in A_T \cap \Lambda_k$, and let
$$C_0^{(0)}(x_0) := C_0(A_T) \setminus \mathrm{supp}(x_0), \qquad C_v^{(0)}(x_0) := C_v(A_T) \setminus \mathrm{supp}(x_0) \quad \big(v \in \mathcal{V}_{\mathrm{nz}}(A_T)\big),$$
$$V_{\ker}^{(0)}(x_0; A_T) := \mathbb{F}_2^{C_0^{(0)}(x_0)} \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Even}\!\big(C_v^{(0)}(x_0)\big), \qquad E_0 := E_{\ker}^{(0)}(x_0) = x_0 + V_{\ker}^{(0)}(x_0; A_T) \subseteq A_T$$
be the upward zero-support kernel subflat of dimension $d_0 := d_{\ker}^{(0)}(x_0; A_T) \ge d_{\ker}(A_T) - k$ (`S2761`). Let $A' = \{x \in \mathbb{F}_2^n : M' x = b'\}$ ($M' \in \mathbb{F}_2^{c' \times n}$) be any affine flat (or deeper intersection flat $A_{T'} = A_T \cap \bigcap_{l' \in T' \setminus T} A_{l'}$). Let $M'$ partition $C_0^{(0)}(x_0)$ into
$$C_0^{(0)}(x_0) = C_{0,0}^{(0)} \sqcup C_{0,1}^{(0)} \sqcup \dots \sqcup C_{0, r_0^{(0)}}^{(0)},$$
where $C_{0,0}^{(0)} := C_0^{(0)}(x_0) \cap C_0(A') = C_0(A_T \cap A') \setminus \mathrm{supp}(x_0)$ is the zero-column subset and $C_{0,1}^{(0)}, \dots, C_{0, r_0^{(0)}}^{(0)}$ ($r_0^{(0)} \ge 0$) are the non-empty column classes of $M'$ on $C_0^{(0)}(x_0)$ with pairwise distinct non-zero column vectors $u_1, \dots, u_{r_0^{(0)}} \in \mathbb{F}_2^{c'} \setminus \{0\}$. Similarly, for each $v \in \mathcal{V}_{\mathrm{nz}}(A_T)$ with $C_v^{(0)}(x_0) \ne \emptyset$, let $M'$ partition
$$C_v^{(0)}(x_0) = C_{v, 1}^{(0)} \sqcup \dots \sqcup C_{v, r_v^{(0)}}^{(0)} \qquad \big(r_v^{(0)} \ge 1\big)$$
into non-empty column equivalence classes with pairwise distinct column vectors $w_{v,1}, \dots, w_{v, r_v^{(0)}} \in \mathbb{F}_2^{c'}$. Then:

1. **(Exact Block-Parity Rank Formula for Relative Codimension on $E_{\ker}^{(0)}(x_0)$):**
   Whenever $E_0 \cap A' \ne \emptyset$ (pick $y_0 \in E_0 \cap A'$), $E_0 \cap A' = y_0 + (V_{\ker}^{(0)}(x_0; A_T) \cap \mathrm{dir}(A'))$ is an affine subflat of $E_0$ containing $y_0 + V_{\ker}^{(0)}(x_0; A_T \cap A')$, and its relative codimension $c_{E_0}(A') := \mathrm{codim}_{E_0}(E_0 \cap A') = d_0 - \dim(E_0 \cap A')$ is given exactly by
   $$c_{E_0}(A') = \mathrm{rank}_{\mathbb{F}_2}\!\left(\big\{u_a : 1 \le a \le r_0^{(0)}\big\} \cup \bigcup_{v \in \mathcal{V}_{\mathrm{nz}}(A_T) : |C_v^{(0)}(x_0)| \ge 2} \big\{w_{v, a} + w_{v, r_v^{(0)}} : 1 \le a \le r_v^{(0)} - 1\big\}\right),$$
   with quotient dimension $\dim(E_0 \cap A') - d_{\ker}^{(0)}(x_0; A_T \cap A') = \big(r_0^{(0)} + \sum_{v : |C_v^{(0)}| \ge 1} (r_v^{(0)} - 1)\big) - c_{E_0}(A') \ge 0$.

2. **(Codimension–Column-Class Sandwich and Monotone Column-Class Growth):**
   Whenever $x_0 \notin A'$ and $E_0 \cap A' \ne \emptyset$ (in particular, for any $l' \in H \setminus T$ or proper superset $T' \supsetneq T$ in $H$ when $x_0 \in C_T^H \cap \Lambda_k$), we have $1 \le c_{E_0}(A')$ and
   $$1 \le c_{E_0}(A') \le d_{\ker}^{(0)}(x_0; A_T) - d_{\ker}^{(0)}(x_0; A_T \cap A') = r_0^{(0)} + \sum_{v : |C_v^{(0)}(x_0)| \ge 1} \big(r_v^{(0)} - 1\big) \le d_{\ker}(A_T) - d_{\ker}(A_T \cap A') = |\mathcal{V}_{\mathrm{nz}}(A_T \cap A')| - |\mathcal{V}_{\mathrm{nz}}(A_T)|.$$
   Thus every unit of codimension drop of $E_0 \cap A'$ inside $E_0$ forces at least one new non-zero column equivalence class in $A_T \cap A'$.

3. **(Complete Disjointness of Non-Refining External Flats from $E_{\ker}^{(0)}(x_0)$):**
   For any family $H \subseteq [M]$ with $T \subseteq H$ and $x_0 \in C_T^H \cap \Lambda_k$, define the **kernel-refining subset** of $H \setminus T$ at $x_0$:
   $$\mathrm{Ref}_H(A_T, x_0) := \Big\{l' \in H \setminus T : C_0^{(0)}(x_0) \not\subseteq C_0(A_{l'}) \text{ or } \exists v \in \mathcal{V}_{\mathrm{nz}}(A_T) \text{ such that } A_{l'} \text{ splits } C_v^{(0)}(x_0)\Big\}$$
   $$\subseteq \mathrm{Ref}_H(A_T) := \Big\{l' \in H \setminus T : |\mathcal{V}_{\mathrm{nz}}(A_{T \cup \{l'\}})| \ge |\mathcal{V}_{\mathrm{nz}}(A_T)| + 1\Big\}.$$
   Then every non-refining flat $l' \in (H \setminus T) \setminus \mathrm{Ref}_H(A_T, x_0)$ is **100% disjoint from $E_{\ker}^{(0)}(x_0)$**:
   $$E_{\ker}^{(0)}(x_0) \cap A_{l'} = \emptyset \qquad \forall l' \in (H \setminus T) \setminus \mathrm{Ref}_H(A_T, x_0).$$

*Proof.*
**(1)** Let $\pi_0 : \mathbb{F}_2^{C_0^{(0)}(x_0)} \to \mathbb{F}_2^{r_0^{(0)}}$ be the surjective block-parity homomorphism $\pi_0(z)_a := \sum_{i \in C_{0,a}^{(0)}} z_i \pmod 2$ ($1 \le a \le r_0^{(0)}$), whose kernel is $\ker \pi_0 = \mathbb{F}_2^{C_{0,0}^{(0)}} \oplus \bigoplus_{a=1}^{r_0^{(0)}} \mathrm{Even}(C_{0,a}^{(0)})$ of dimension $|C_0^{(0)}(x_0)| - r_0^{(0)}$. Similarly, for each $v \in \mathcal{V}_{\mathrm{nz}}(A_T)$ with $|C_v^{(0)}(x_0)| \ge 1$, let $\pi_v : \mathrm{Even}(C_v^{(0)}(x_0)) \to \mathrm{Even}([r_v^{(0)}]) \cong \mathbb{F}_2^{r_v^{(0)} - 1}$ be the surjective block-parity map $\pi_v(z)_a := \sum_{i \in C_{v,a}^{(0)}} z_i \pmod 2$ from `S2760(1)`, whose kernel is $\ker \pi_v = \bigoplus_{a=1}^{r_v^{(0)}} \mathrm{Even}(C_{v,a}^{(0)})$ of dimension $(|C_v^{(0)}(x_0)| - 1) - (r_v^{(0)} - 1)$.
Taking the direct sum $\Pi := \pi_0 \oplus \bigoplus_{v} \pi_v : V_{\ker}^{(0)}(x_0; A_T) \to \mathbb{F}_2^{r_0^{(0)}} \oplus \bigoplus_{v} \mathrm{Even}([r_v^{(0)}])$ gives a surjective linear map whose kernel is precisely
$$\ker \Pi = \mathbb{F}_2^{C_{0,0}^{(0)}} \oplus \bigoplus_{a=1}^{r_0^{(0)}} \mathrm{Even}\!\big(C_{0,a}^{(0)}\big) \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \bigoplus_{a=1}^{r_v^{(0)}} \mathrm{Even}\!\big(C_{v,a}^{(0)}\big) = V_{\ker}^{(0)}(x_0; A_T \cap A'),$$
of dimension $d_{\ker}^{(0)}(x_0; A_T \cap A') = d_0 - \big(r_0^{(0)} + \sum_{v : |C_v^{(0)}| \ge 1} (r_v^{(0)} - 1)\big)$.
For any $z = (z^{(0)}, (z^{(v)})_v) \in V_{\ker}^{(0)}(x_0; A_T)$, we have
$$M' z = \sum_{a=1}^{r_0^{(0)}} \pi_0(z^{(0)})_a u_a + \sum_{v : |C_v^{(0)}| \ge 2} \sum_{a=1}^{r_v^{(0)} - 1} \pi_v(z^{(v)})_a \big(w_{v,a} + w_{v, r_v^{(0)}}\big).$$
Since $\Pi$ is surjective, $V_{\ker}^{(0)}(x_0; A_T) \cap \ker M' = \Pi^{-1}(\ker L_{M'})$, where $L_{M'}$ is the linear map sending the unit basis vectors of $\mathbb{F}_2^{r_0^{(0)}} \oplus \bigoplus_v \mathrm{Even}([r_v^{(0)}])$ to $\{u_a\}_{a=1}^{r_0^{(0)}} \cup \bigcup_v \{w_{v,a} + w_{v, r_v^{(0)}}\}_{a=1}^{r_v^{(0)}-1}$. By rank-nullity, $c_{E_0}(A') = \dim V_{\ker}^{(0)}(x_0; A_T) - \dim(V_{\ker}^{(0)}(x_0; A_T) \cap \ker M') = \mathrm{rank}_{\mathbb{F}_2}(L_{M'})$, proving the exact rank formula and the quotient dimension identity.

**(2)** Since $x_0 \in E_0 \setminus A'$, we cannot have $E_0 \subseteq A'$, so whenever $E_0 \cap A' \ne \emptyset$ we have $c_{E_0}(A') \ge 1$. By (1), $c_{E_0}(A') \le \dim(\mathrm{im}\,\Pi) = r_0^{(0)} + \sum_{v : |C_v^{(0)}| \ge 1} (r_v^{(0)} - 1) = d_{\ker}^{(0)}(x_0; A_T) - d_{\ker}^{(0)}(x_0; A_T \cap A')$. On the full coordinate sets $C_0(A_T)$ and $C_v(A_T)$, $M'$ creates $r_0 \ge r_0^{(0)}$ new non-zero column classes inside $C_0(A_T)$ and splits each $C_v(A_T)$ into $r_v \ge r_v^{(0)}$ non-zero column classes, so $|\mathcal{V}_{\mathrm{nz}}(A_T \cap A')| - |\mathcal{V}_{\mathrm{nz}}(A_T)| = r_0 + \sum_{v \ne 0}(r_v - 1) \ge r_0^{(0)} + \sum_{v : |C_v^{(0)}| \ge 1}(r_v^{(0)} - 1) \ge c_{E_0}(A') \ge 1$.

**(3)** For $l' \in (H \setminus T) \setminus \mathrm{Ref}_H(A_T, x_0)$, we have $r_0^{(0)} = 0$ and $r_v^{(0)} = 1$ for all $v \in \mathcal{V}_{\mathrm{nz}}(A_T)$ with $C_v^{(0)}(x_0) \ne \emptyset$. By (1), the generating set of $L_{M'}$ is empty, so $V_{\ker}^{(0)}(x_0; A_T) \subseteq \mathrm{dir}(A_{l'})$. Since $x_0 \in C_T^H$ implies $x_0 \notin A_{l'}$, the coset $E_0 = x_0 + V_{\ker}^{(0)}(x_0; A_T)$ is parallel to $\mathrm{dir}(A_{l'})$ and misses $A_{l'}$, hence $E_0 \cap A_{l'} = \emptyset$. $\blacksquare$

---

## 2. Deeper-Subflat Zero-$\Lambda_k$-Obstruction Reed–Muller / Sinha–Lovitz Law and Phantom-Vacuum Degree Drop Inside $E_{\ker}^{(0)}(x_0)$ (`S2961`) {#sec-2}

We now chain `S2761(2)–(3)` and Theorem 1.1 (`S2960`) with the unconditional relative-phase degree bound $\deg_{\mathbb{F}_2} \le 3(|T|-1)$ (`S2620`, `S2781`), the full-web outside-layer zero equation (`S2621`), zero-sum phantom cluster cancellation (`S2622(3)`), and the hybrid uncertainty exponent $b^*(T)$ (`S2782`) on **all deeper subflats** $E_{T'} := E_{\ker}^{(0)}(x_0) \cap A_{T'}$ ($T' \supsetneq T$).

### Theorem 2.1 (`S2961`: Deeper-Subflat Zero-$\Lambda_k$-Obstruction Reed–Muller / Sinha–Lovitz Law and Phantom-Vacuum Degree Drop Inside $E_{\ker}^{(0)}(x_0)$) {#thm-21}

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix $T_* \ge 0$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. For any non-empty subset $S \subseteq H$ and any non-empty affine subflat $F \subseteq A_S$, let $\rho_S(F) := \dim_{\mathbb{C}} \mathrm{span}\{\tau_l|_F : l \in S\} \le |S|$ and define the local hybrid uncertainty exponent (`S2620`, `S2781`, `S2782`):
$$b^*(S, F) := \begin{cases}
0 & \text{if } |S| = 1, \\
2 & \text{if } |S| = 2, \\
\min\Big(2\big(\rho_S(F) - 1\big) + r_{\lambda,\mathrm{rel}}(S, F),\; 12\sqrt{\rho_S(F)\log_2\big(2\rho_S(F)\big)}\Big) \le b^*(|S|) := \min\Big(3(|S| - 1),\; 12\sqrt{|S|\log_2(2|S|)}\Big) & \text{if } |S| \ge 3.
\end{cases}$$
Suppose $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ is an active in-layer cell point, and let $E_0 := E_{\ker}^{(0)}(x_0) \subseteq A_T$ have dimension $d_0 := \dim E_0$ (all statements below hold verbatim with $E_0 = E_{\mathrm{pair}}^{(0)}(x_0)$ and $\mathrm{Ref}_H(A_T, x_0)$ replaced by $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(A_T))$). Then:

1. **(Base-Level Forced Non-Vanishing and Singleton-Overhead Refining Kraft Law on $E_0$):**
   On $E_0$, $g_T^H(x_0) = 1 \ne 0$ and $E_0 \cap \Lambda_k = \{x_0\}$ (`S2761(2)`), so $P_{T, E_0}^{\ne 0}(y) := \mathbf{1}_{g_T^H(y) \ne 0}$ is non-zero at $x_0$, vanishes on $(E_0 \cap C_T^H) \setminus (U_{\le T_*} \cup \{x_0\})$, and has support contained in $\{x_0\} \cup (E_0 \cap U_{\le T_*}) \cup \bigcup_{l' \in \mathrm{Ref}_H(A_T, x_0)} (E_0 \cap A_{l'})$. Consequently:
   $$2^{d_0 - b^*(T, E_0)} \le \big|\mathrm{supp}\big(P_{T, E_0}^{\ne 0}\big)\big| \le 1 + |L| \cdot 2^{\min(d_0, T_*)} + \sum_{\substack{l' \in \mathrm{Ref}_H(A_T, x_0) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{d_0 - c_{E_0}(A_{l'})},$$
   $$\sum_{\substack{l' \in \mathrm{Ref}_H(A_T, x_0) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{-c_{E_0}(A_{l'})} \ge 2^{-b^*(T, E_0)} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}} \ge 2^{-b^*(|T|)} - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}}.$$

2. **(Deeper-Subflat Total $\Lambda_k$-Emptiness and Zero-In-Layer-Overhead Kraft Law for All $T' \supsetneq T$):**
   For **every** proper superset $T' \supsetneq T$ in $H$ with $E_{T'} := E_0 \cap A_{T'} \ne \emptyset$ ($d_{T'} := \dim E_{T'}$), `S2761(3)` gives $E_{T'} \cap \Lambda_k = \emptyset$. Therefore, $\mathbf{1}_{\Lambda_k}(y) = 0$ at **every** point $y \in E_{T'}$, so on the pure cell $(E_{T'} \cap C_{T'}^H) \setminus U_{\le T_*}$ the active sum vanishes identically:
   $$g_{T'}^H(y) = \sum_{l \in T'} c_l \tau_l(y) = 0 \qquad \forall y \in (E_{T'} \cap C_{T'}^H) \setminus U_{\le T_*}.$$
   Consequently, the support of $P_{T', E_{T'}}^{\ne 0}(y) := \mathbf{1}_{g_{T'}^H(y) \ne 0}$ on $E_{T'}$ has **zero $\Lambda_k$ contribution** (not even $+1$):
   $$\mathrm{supp}\big(P_{T', E_{T'}}^{\ne 0}\big) \subseteq (E_{T'} \cap U_{\le T_*}) \cup \bigcup_{l'' \in \mathrm{Ref}_H(A_{T'}, x_0)} (E_{T'} \cap A_{l''}),$$
   and whenever $g_{T'}^H|_{E_{T'}} \not\equiv 0$ on $E_{T'}$:
   $$2^{d_{T'} - b^*(T', E_{T'})} \le \big|\mathrm{supp}\big(P_{T', E_{T'}}^{\ne 0}\big)\big| \le |E_{T'} \cap U_{\le T_*}| + \sum_{\substack{l'' \in \mathrm{Ref}_H(A_{T'}, x_0) \\ E_{T'} \cap A_{l''} \ne \emptyset}} 2^{d_{T'} - c_{E_{T'}}(A_{l''})},$$
   $$\sum_{\substack{l'' \in \mathrm{Ref}_H(A_{T'}, x_0) \\ E_{T'} \cap A_{l''} \ne \emptyset}} 2^{-c_{E_{T'}}(A_{l''})} \ge 2^{-b^*(T', E_{T'})} - |L| \cdot 2^{\min(d_{T'}, T_*) - d_{T'}} \ge 2^{-b^*(|T'|)} - |L| \cdot 2^{\min(d_{T'}, T_*) - d_{T'}}.$$

3. **(Phantom-Vacuum Cancellation and Relative-Degree Drop When $g_{T'}^H|_{E_{T'}} \equiv 0$):**
   Suppose $T' \supsetneq T$ satisfies $g_{T'}^H|_{E_{T'}} \equiv 0$ identically on $E_{T'} = E_0 \cap A_{T'} \ne \emptyset$. Then:
   - **(a) Complementary Cluster Locking on $E_{T'}$:** At every point $y \in E_{T'}$,
     $$g_{T' \setminus T}^H(y) = \sum_{l \in T' \setminus T} c_l \tau_l(y) = -\sum_{l \in T} c_l \tau_l(y) = -g_T^H(y),$$
     so $\rho(g_T^H|_{E_{T'}}) \le \min(\rho_T(E_{T'}), \rho_{T' \setminus T}(E_{T'})) \le \min(|T|, |T' \setminus T|)$, and at every point $y \in E_{T'} \cap \mathrm{supp}(P_{T, E_0}^{\ne 0})$, $g_{T' \setminus T}^H(y) \ne 0$. In particular, if $|T' \setminus T| = 1$ ($T' = T \cup \{l'\}$), then $g_T^H(y) = -c_{l'}\tau_{l'}(y) \ne 0$ is nowhere zero on $E_0 \cap A_{l'}$ ($E_0 \cap A_{l'} \subseteq \mathrm{supp}(P_{T, E_0}^{\ne 0})$).
   - **(b) Vacuum Degree Drop on All Supersets $T'' \supsetneq T'$:** For **every** proper superset $T'' \supsetneq T'$ in $H$ with $E_{T''} := E_0 \cap A_{T''} \ne \emptyset$, since $E_{T''} \subseteq E_{T'}$ and $g_{T'}^H|_{E_{T'}} \equiv 0$, the cluster $T'$ cancels identically on $E_{T''}$ (`S2622(3)`):
     $$g_{T''}^H(y) = g_{T'}^H(y) + g_{T'' \setminus T'}^H(y) = g_{T'' \setminus T'}^H(y) \qquad \forall y \in E_{T''}.$$
     Hence $P_{T'', E_{T''}}^{\ne 0} = P_{T'' \setminus T', E_{T''}}^{\ne 0}$ is governed by the difference cluster $T'' \setminus T'$ of size $|T''| - |T'| \le |T''| - |T| - 1$, with reduced hybrid exponent $b^*(T'' \setminus T', E_{T''}) \le b^*(|T''| - |T'|) < b^*(|T''|)$. Whenever $g_{T''}^H|_{E_{T''}} \not\equiv 0$,
     $$\sum_{\substack{l''' \in \mathrm{Ref}_H(A_{T''}, x_0) \\ E_{T''} \cap A_{l'''} \ne \emptyset}} 2^{-c_{E_{T''}}(A_{l'''})} \ge 2^{-b^*(T'' \setminus T', E_{T''})} - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}} \ge 2^{-b^*(|T''| - |T'|)} - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}}.$$
     In particular, for every 1-step extension $T'' = T' \cup \{l''\}$ ($|T'' \setminus T'| = 1$), $g_{T''}^H(y) = c_{l''}\tau_{l''}(y) \ne 0$ for **all** $y \in E_{T''}$ ($b^*(1) = 0$), so $(E_{T''} \cap C_{T''}^H) \setminus U_{\le T_*} = \emptyset$ and $\sum_{l''' \in \mathrm{Ref}_H(A_{T''}, x_0)} 2^{-c_{E_{T''}}(A_{l'''})} \ge 1 - |L| \cdot 2^{\min(d_{T''}, T_*) - d_{T''}}$.

*Proof.*
**(1)** By `S2621(1)`, $g_T^H(x_0) = \mathbf{1}_{\Lambda_k}(x_0) = 1 \ne 0$, and for every $y \in (E_0 \cap C_T^H) \setminus (U_{\le T_*} \cup \{x_0\})$, `S2761(2)` gives $y \notin \Lambda_k$, so $g_T^H(y) = \mathbf{1}_{\Lambda_k}(y) = 0$. By Theorem 1.1(3) (`S2960`), $E_0 \cap A_{l'} = \emptyset$ for all $l' \in (H \setminus T) \setminus \mathrm{Ref}_H(A_T, x_0)$, so $E_0 \setminus C_T^H = \bigcup_{l' \in \mathrm{Ref}_H(A_T, x_0)} (E_0 \cap A_{l'})$. For $|T| = 1$, $P_{T, E_0}^{\ne 0} \equiv 1$ has support $2^{d_0} = 2^{d_0 - b^*(1)}$; for $|T| = 2$, either $P_{T, E_0}^{\ne 0} \equiv 1$ or $g_T^H|_{E_0}$ takes both $1$ and $0$ on $E_0$, so `S2781(3)` gives $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - 2} = 2^{d_0 - b^*(2)}$; for $|T| \ge 3$, `S2620(3)` gives $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - (2(\rho_T(E_0)-1) + r_{\lambda,\mathrm{rel}}(T, E_0))}$ and `S2303(2)` / `S2545(3)` gives $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - 12\sqrt{\rho_T(E_0)\log_2(2\rho_T(E_0))}}$, proving $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - b^*(T, E_0)}$ and the Kraft inequality.

**(2)** For any $T' \supsetneq T$, `S2761(3)` gives $E_{T'} \cap \Lambda_k = \emptyset$. Hence for every $y \in (E_{T'} \cap C_{T'}^H) \setminus U_{\le T_*}$, the active set in $[M]$ is $T'$ and $y \notin \Lambda_k$, so $g_{T'}^H(y) = \mathbf{1}_{\Lambda_k}(y) = 0$. Moreover, since $x_0 \in C_T^H \subseteq \mathbb{F}_2^n \setminus \bigcup_{l'' \in H \setminus T'} A_{l''}$, Theorem 1.1(3) (`S2960`) applied to $A_{T'}$ shows that any $l'' \in (H \setminus T') \setminus \mathrm{Ref}_H(A_{T'}, x_0)$ satisfies $E_{\ker}^{(0)}(x_0; A_{T'}) \cap A_{l''} = \emptyset$ and in fact $V_{\ker}^{(0)}(x_0; A_T) \cap \mathrm{dir}(A_{T'}) \subseteq \mathrm{dir}(A_{l''})$ whenever $l'' \notin \mathrm{Ref}_H(A_{T'}, x_0)$. Thus $\mathrm{supp}(P_{T', E_{T'}}^{\ne 0}) \subseteq (E_{T'} \cap U_{\le T_*}) \cup \bigcup_{l'' \in \mathrm{Ref}_H(A_{T'}, x_0)} (E_{T'} \cap A_{l''})$. Whenever $g_{T'}^H|_{E_{T'}} \not\equiv 0$, applying the same support lower bound on the affine flat $E_{T'} \cong \mathbb{F}_2^{d_{T'}}$ (note that for $|T'| = 2$, either $P_{T', E_{T'}}^{\ne 0} \equiv 1$ or $g_{T'}^H|_{E_{T'}}$ takes both $0$ and a non-zero value on $E_{T'}$, so `S2781(3)` gives $|\mathrm{supp}(P_{T', E_{T'}}^{\ne 0})| \ge 2^{d_{T'} - 2}$) yields the stated inequalities.

**(3)** If $g_{T'}^H|_{E_{T'}} \equiv 0$, then $g_T^H(y) + g_{T' \setminus T}^H(y) = g_{T'}^H(y) = 0$ for all $y \in E_{T'}$, giving (a). For (b), any $T'' \supsetneq T'$ has $E_{T''} \subseteq E_{T'}$, so $g_{T''}^H(y) = g_{T'}^H(y) + g_{T'' \setminus T'}^H(y) = g_{T'' \setminus T'}^H(y)$ for all $y \in E_{T''}$. Applying (2) to $g_{T''}^H|_{E_{T''}} = g_{T'' \setminus T'}^H|_{E_{T''}}$ replaces the phase set $T''$ by $T'' \setminus T'$ of size $|T''| - |T'|$. When $|T'' \setminus T'| = 1$ ($T'' = T' \cup \{l''\}$), $|g_{T''}^H(y)| = |c_{l''}\tau_{l''}(y)| = |c_{l''}| > 0$ for all $y \in E_{T''}$, so $P_{T'', E_{T''}}^{\ne 0} \equiv 1$ on $E_{T''}$, forcing $(E_{T''} \cap C_{T''}^H) \setminus U_{\le T_*} = \emptyset$ and covering $E_{T''} \setminus U_{\le T_*}$ by $\bigcup_{l''' \in \mathrm{Ref}_H(A_{T''}, x_0)} (E_{T''} \cap A_{l'''})$. $\blacksquare$

---

## 3. Unconditional Arbitrary-$\mu_0$ Hybrid Downward-Induction Swap and Kernel Pruning Sharpening `S2763` (`S2962`) {#sec-3}

We now combine Theorems 1.1 and 2.1 (`S2960`, `S2961`) with `S2622(2)` and `S2783(2)` to obtain an unconditional sharpening of `S2763` for **all** $\mu_0 \ge 1$ (eliminating the $\mu_0 \le 6$ barrier and replacing $\sum_{j=m}^{\mu_0} 3j = \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m)$ by $\sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil$).

### Theorem 3.1 (`S2962`: Unconditional Arbitrary-$\mu_0$ Hybrid Downward-Induction Swap/Kernel Pruning and Minimum Non-Zero Column-Class Count) {#thm-31}

In the setting of Theorem 2.1 (`S2961`), fix **any** integer $\mu_0 \ge 1$ and define recursively from $m = \mu_0 + 1$ down to $m = 1$:
$$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(\mu_0 + 1) := T_*, \qquad d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) := d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m + 1) + \lceil b^*(m) \rceil + \lceil \log_2 M \rceil + 1 \quad (1 \le m \le \mu_0),$$
so that explicitly
$$d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) = T_* + \sum_{j=m}^{\mu_0} \lceil b^*(j) \rceil + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big),$$
where $\lceil b^*(1) \rceil = 0$, $\lceil b^*(2) \rceil = 2$, $\lceil b^*(j) \rceil = \min(3(j-1), \lceil 12\sqrt{j\log_2(2j)} \rceil)$ for $j \ge 3$, and $\sum_{j=1}^{\mu_0} \lceil b^*(j) \rceil = 0, 2, 8, 17, 29, 83$ for $\mu_0 = 1, 2, 3, 4, 5, 8$ (compared to $3, 9, 18, 30, 45, 108$ in `S2763`, and $O(\mu_0^{3/2}\sqrt{\log \mu_0})$ asymptotically).
Let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed active subset with $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, and suppose every proper flat-closed superset $T' \supsetneq T$ meeting $E_{\ker}^{(0)}(x_0) \setminus U_{\le T_*}$ satisfies $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$ (which holds unconditionally whenever:
- **(i)** $\dim A_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$ by `S2783(2)` / `S2622(2)` on the ambient web $H$ or $H_{\mathrm{deep}}$, OR
- **(ii)** directly inside $E_0 = E_{\ker}^{(0)}(x_0)$ by downward induction from $m = \mu_0$ to $|T| + 1$ via Theorem 2.1(2)–(3) (`S2961`) whenever $E_0 \setminus U_{\le T_*}$ avoids $\mathrm{Ov}_{\mu_0+1}(H)$ and every active $T' \supsetneq T$ on $E_0 \setminus U_{\le T_*}$ has $g_{T'}^H|_{E_{T'}} \not\equiv 0$ or $P_{T', E_{T'}}^{\mathrm{bad}} \not\equiv 0$, with zero $2^{d - b^*(m) - 1} > D_k(d)$ side conditions!).
Then:

1. **(Pointwise Zero-Support Kernel and Swap-Dimension Cap Without Binomial Threshold):**
   At every active in-layer point $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, the upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0) \subseteq A_T$ and zero-support even-swap subflat $E_{\mathrm{pair}}^{(0)}(x_0) \subseteq A_T$ satisfy
   $$\dim E_{\mathrm{pair}}^{(0)}(x_0) \le \dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1) + \lceil b^*(T, E_0) \rceil + \lceil \log_2 M \rceil \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - 1 < d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|),$$
   requiring **zero** $d \ge d^+_{\mathrm{SL-RM}}(|T|, k)$ side condition on $E_{\ker}^{(0)}(x_0)$.

2. **(Unconditional Cap on $s_0(A_T)$, $d_{\mathrm{pair}}(A_T)$, $s_{\max}(A_T)$, and Minimum Non-Zero Column-Class Count $|\mathcal{V}_{\mathrm{nz}}(A_T)|$):**
   Whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, the intersection flat $A_T$ satisfies
   $$d_{\ker}(A_T) = s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k,$$
   and the number of distinct non-zero column equivalence classes of $A_T$ satisfies
   $$|\mathcal{V}_{\mathrm{nz}}(A_T)| = n - d_{\ker}(A_T) \ge n - d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - k + 1.$$

*Proof.*
**(1)** Let $E_0 := E_{\ker}^{(0)}(x_0)$ and $d_0 := \dim E_0$. By Theorem 2.1(1) (`S2961`), $P_{T, E_0}^{\ne 0}(x_0) = 1 \ne 0$, $|\mathrm{supp}(P_{T, E_0}^{\ne 0})| \ge 2^{d_0 - b^*(T, E_0)}$, and every point $y \in \mathrm{supp}(P_{T, E_0}^{\ne 0})$ belongs either to $\{x_0\}$, to $E_0 \cap U_{\le T_*}$, or to $(E_0 \cap A_{l'}) \setminus U_{\le T_*}$ for some $l' \in \mathrm{Ref}_H(A_T, x_0)$. For each $l' \in \mathrm{Ref}_H(A_T, x_0)$ with $(E_0 \cap A_{l'}) \setminus U_{\le T_*} \ne \emptyset$, its flat-closure $T'_{l'} := \overline{T \cup \{l'\}}^H \supsetneq T$ is a proper flat-closed superset of $T$ meeting $E_0 \setminus U_{\le T_*}$ with $E_0 \cap A_{l'} = E_0 \cap A_{T'_{l'}}$, which by hypothesis has dimension $\le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$. Since $T_* \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1)$ and $1 + |L| + |\mathrm{Ref}_H(A_T, x_0)| \le 1 + |L| + (M - |L| - |T|) \le M$ (as $|T| \ge 1$), we obtain
$$2^{d_0 - \lceil b^*(T, E_0) \rceil} \le 2^{d_0 - b^*(T, E_0)} \le \big|\mathrm{supp}\big(P_{T, E_0}^{\ne 0}\big)\big| \le 1 + |L| \cdot 2^{T_*} + |\mathrm{Ref}_H(A_T, x_0)| \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)} \le M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1)} \le 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|+1) + \lceil \log_2 M \rceil}.$$
Taking base-2 logarithms gives $d_0 \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T| + 1) + \lceil b^*(T, E_0) \rceil + \lceil \log_2 M \rceil \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - 1$.
For the self-contained downward-induction case (ii), at any level $m = |T'| \in [|T| + 1, \mu_0]$ on $E_{T'} = E_0 \cap A_{T'}$, `S2961(2)` (or `S2620(1)` applied to $P_{T', E_{T'}}^{\mathrm{bad}}$) gives $2^{\dim E_{T'} - \lceil b^*(m) \rceil} \le (|L| + |\mathrm{Ref}_H(A_{T'}, x_0)|) 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1)} < M \cdot 2^{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m+1)}$ with **zero $\Lambda_k$ term** because $E_{T'} \cap \Lambda_k = \emptyset$, immediately giving $\dim E_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m) - 1 < d_{\mathrm{cut}}^{\mathrm{SL-RM}}(m)$ without any $D_k$ side condition.

**(2)** By `S2761(1)` and (1), $s_0(A_T) + d_{\mathrm{pair}}(A_T) - k \le \dim E_{\ker}^{(0)}(x_0) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - 1$, so $d_{\ker}(A_T) = s_0(A_T) + d_{\mathrm{pair}}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1$. Since $s_{\max}(A_T) - 1 \le d_{\mathrm{pair}}(A_T) \le d_{\ker}(A_T)$, we have $s_{\max}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k$, and $|\mathcal{V}_{\mathrm{nz}}(A_T)| = n - d_{\ker}(A_T) \ge n - d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) - k + 1$. $\blacksquare$

---

## 4. Point-Anchored Hyperplane Elimination and $k$-Independent Unpunctured Subflat Obstruction Inside $E_{\ker}^{(0)}(x_0)$ (`S2963`) {#sec-4}

In Route 25 (`S2780`, `S2782`), point-anchored Grassmannian slicing and hyperplane elimination on the full flat $A_T$ at $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ required working above the $k$-dependent binomial threshold $d_{\mathrm{SL-RM}}(T, k) = \min\{d_0 : 2^{d_0 - b^*(T)} > D_k(d_0)\}$ ($16$ at $k=3, |T|=3$; $21$ at $k=5, |T|=3$; $26$ at $k=7, |T|=3$), because an arbitrary subflat $W \subseteq A_T$ through $x_0$ can intersect $\Lambda_k$ in up to $D_k(\dim W)$ points.

Inside $E_0 = E_{\ker}^{(0)}(x_0)$, however, **every** affine subflat $F_0 \subseteq E_0$ containing $x_0$ satisfies
$$F_0 \cap \Lambda_k = \{x_0\} \qquad \big(|F_0 \cap \Lambda_k| = 1\big)!$$
Consequently, replacing $D_k(d_0)$ by $1$ collapses the unpunctured subflat threshold inside $E_0$ to the **$k$-independent constant** $\lfloor b^*(T, E_0) \rfloor + 1$ ($1$ at $|T|=1$, $3$ at $|T|=2$, $7$ at $|T|=3$ for **all** $k \ge 1$)!

### Theorem 4.1 (`S2963`: Point-Anchored Hyperplane Elimination, $k$-Independent Unpunctured Subflat Obstruction, and Multi-Split Intersection Forcing Inside $E_{\ker}^{(0)}(x_0)$) {#thm-41}

In the setting of Theorem 2.1 (`S2961`), let $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, let $E_0 := E_{\ker}^{(0)}(x_0) \subseteq A_T$ have dimension $d_0 = \dim E_0$, and define the **$k$-independent zero-support thresholds**:
$$d_{\mathrm{SL-RM}}^{(0)}(T) := \lfloor b^*(T, E_0) \rfloor + 1 \le \lfloor b^*(|T|) \rfloor + 1, \qquad d^{+,(0)}_{\mathrm{SL-RM}}(T) := \lfloor b^*(T, E_0) \rfloor + 2 \le \lfloor b^*(|T|) \rfloor + 2$$
(at $|T| = 1, 2, 3, 4$: $d_{\mathrm{SL-RM}}^{(0)} = 1, 3, 7, 10$ and $d^{+,(0)}_{\mathrm{SL-RM}} = 2, 4, 8, 11$ for **every** $k \ge 1$). Partition the active kernel-refining punctures $\{l' \in \mathrm{Ref}_H(A_T, x_0) : B_{l'}^{(0)} := E_0 \cap A_{l'} \ne \emptyset\} = S_{\mathrm{low}}^{(0)} \sqcup S_{\mathrm{high}}^{(0)}$, and let
$$F_0 := \bigcap_{l' \in S_{\mathrm{low}}^{(0)}} H_{l'}^{(0)}(x_0) \subseteq E_0 \qquad \Big(x_0 \in F_0,\quad r_{\mathrm{low}}^{(0)} := \mathrm{codim}_{E_0}(F_0) \le |S_{\mathrm{low}}^{(0)}|,\quad d'_0 := \dim F_0 = d_0 - r_{\mathrm{low}}^{(0)}\Big)$$
be a point-anchored hyperplane slice (`S2483`) inside $E_0$ avoiding $\bigcup_{l' \in S_{\mathrm{low}}^{(0)}} B_{l'}^{(0)}$. Then:

1. **($k$-Independent Unpunctured Subflat Impossibility and Point-Anchored Grassmannian Kraft Bound on $F_0$):**
   Every affine subflat $W \subseteq E_0$ containing $x_0$ satisfies $W \cap \Lambda_k = \{x_0\}$. Consequently, **no** affine subflat $W \subseteq E_0 \cap (C_T^H \setminus U_{\le T_*})$ of dimension $\dim W \ge d_{\mathrm{SL-RM}}^{(0)}(T) = \lfloor b^*(T, E_0) \rfloor + 1$ can contain $x_0$. Whenever $d'_0 = \dim F_0 \ge d^{+,(0)}_{\mathrm{SL-RM}}(T) = \lfloor b^*(T, E_0) \rfloor + 2$:
   $$\sum_{l' \in S_{\mathrm{high}}^{(0)} \cup L : B_{l'}^{(0)} \cap F_0 \ne \emptyset} 2^{-\mathrm{codim}_{F_0}(B_{l'}^{(0)} \cap F_0)} \ge \frac{\big|F_0 \cap \big(\bigcup_{l' \in S_{\mathrm{high}}^{(0)}} B_{l'}^{(0)} \cup U_{\le T_*}\big)\big|}{|F_0|} \ge 2^{-b^*(T, E_0)} - 2^{-d'_0} \ge 2^{-b^*(T, E_0) - 1}.$$

2. **(Forced Low-Codimension Kernel-Refining Cut Rank $r_{\mathrm{low}}^{(0)}(T, c_*) \ge k_0 + 1$):**
   For any integer $k_0 \ge 0$ and codimension cutoff $c_* := \lceil b^*(T, E_0) \rceil + k_0 + \lceil \log_2(2|\mathrm{Ref}_H(A_T, x_0)| + 1) \rceil + 1$ with $S_{\mathrm{low}}^{(0)}(T, c_*) := \{l' \in \mathrm{Ref}_H(A_T, x_0) : 1 \le c_{E_0}(A_{l'}) \le c_*\}$, if
   $$\dim E_{\ker}^{(0)}(x_0) \ge T_* + \lceil b^*(T, E_0) \rceil + k_0 + \lceil \log_2(2|L| + 1) \rceil + 2,$$
   then every point-anchored slice $F_0 = \bigcap_{l' \in S_{\mathrm{low}}^{(0)}(T, c_*)} H_{l'}^{(0)}(x_0) \subseteq E_0$ satisfies
   $$|S_{\mathrm{low}}^{(0)}(T, c_*)| \ge r_{\mathrm{low}}^{(0)}(T, c_*) = \mathrm{codim}_{E_0}(F_0) \ge k_0 + 1,$$
   producing $k_0 + 1$ kernel-refining flats $l'_1, \dots, l'_{k_0+1} \in S_{\mathrm{low}}^{(0)}(T, c_*)$ with linearly independent normal covectors on $E_0$, each satisfying $1 \le c_{E_0}(A_{l'_i}) \le |\mathcal{V}_{\mathrm{nz}}(A_{T \cup \{l'_i\}})| - |\mathcal{V}_{\mathrm{nz}}(A_T)|$.

3. **(Simultaneous Multi-Split Intersection Forcing by Codimension-1 Punctures of $E_0$):**
   Let $S_1^{(0)}(T) := \{l' \in \mathrm{Ref}_H(A_T, x_0) : c_{E_0}(A_{l'}) = 1\}$ be the codimension-1 punctures of $E_0$ (by Theorem 1.1(1) and `S2760(3)`, each $l' \in S_1^{(0)}(T)$ either splits a single class $C_v^{(0)}(x_0)$ into two subclasses or constrains $C_0^{(0)}(x_0)$ by a single non-zero column vector), and let $s_1^{(0)}(T) := \dim_{\mathbb{F}_2}\mathrm{span}\{d\alpha_{l'} : l' \in S_1^{(0)}(T)\}$ be their functional rank on $E_0$. Then for any $1 \le s \le s_1^{(0)}(T)$ and any $l'_1, \dots, l'_s \in S_1^{(0)}(T)$ with linearly independent differentials on $E_0$, the simultaneous intersection
   $$E_0 \cap A_{T \cup \{l'_1, \dots, l'_s\}} = \bigcap_{i=1}^s \big(E_0 \cap A_{l'_i}\big) \subseteq \big(E_0 \cap \mathrm{Ov}_{|T|+s}(H)\big) \setminus \Lambda_k$$
   is a **non-empty affine subflat of $E_0$ of exact dimension $d_0 - s$** that is **$100\%$ disjoint from $\Lambda_k$** and satisfies
   $$\big|\mathcal{V}_{\mathrm{nz}}\big(A_{T \cup \{l'_1, \dots, l'_s\}}\big)\big| \ge |\mathcal{V}_{\mathrm{nz}}(A_T)| + s.$$

*Proof.*
**(1)** For any affine subflat $W \subseteq E_0$ with $x_0 \in W$, `S2761(2)` gives $x_0 \in W \cap \Lambda_k \subseteq E_0 \cap \Lambda_k = \{x_0\}$, so $|W \cap \Lambda_k| = 1$. If $W \subseteq E_0 \cap (C_T^H \setminus U_{\le T_*})$, then $\mathrm{supp}(P_{T, W}^{\ne 0}) = W \cap \Lambda_k = \{x_0\}$ has size $1$, while Theorem 2.1(1) (`S2961`) gives $|\mathrm{supp}(P_{T, W}^{\ne 0})| \ge 2^{\dim W - b^*(T, W)} \ge 2^{\dim W - b^*(T, E_0)}$. Thus $2^{\dim W - b^*(T, E_0)} \le 1$, so $\dim W \le \lfloor b^*(T, E_0) \rfloor = d_{\mathrm{SL-RM}}^{(0)}(T) - 1$.
On the slice $F_0 \subseteq E_0$ through $x_0$, $F_0 \cap B_{l'}^{(0)} = \emptyset$ for all $l' \in S_{\mathrm{low}}^{(0)}$ and $|F_0 \cap \Lambda_k| = 1$, so $\mathrm{supp}(P_{T, F_0}^{\ne 0}) \subseteq \{x_0\} \cup \big(F_0 \cap (\bigcup_{l' \in S_{\mathrm{high}}^{(0)}} B_{l'}^{(0)} \cup U_{\le T_*})\big)$. Whenever $d'_0 = \dim F_0 \ge \lfloor b^*(T, E_0) \rfloor + 2$, we have $2^{-d'_0} \le 2^{-b^*(T, E_0) - 1}$, so
$$\frac{\big|F_0 \cap \big(\bigcup_{l' \in S_{\mathrm{high}}^{(0)}} B_{l'}^{(0)} \cup U_{\le T_*}\big)\big|}{|F_0|} \ge 2^{-b^*(T, E_0)} - 2^{-d'_0} \ge 2^{-b^*(T, E_0) - 1}.$$

**(2)** If $r_{\mathrm{low}}^{(0)}(T, c_*) \le k_0$, then $d'_0 = d_0 - r_{\mathrm{low}}^{(0)}(T, c_*) \ge d_0 - k_0 \ge T_* + \lceil b^*(T, E_0) \rceil + 2 \ge \lfloor b^*(T, E_0) \rfloor + 2$. By `S2483(3)`, every $l' \in S_{\mathrm{high}}^{(0)}(T, c_*)$ meeting $F_0$ has $\mathrm{codim}_{F_0}(B_{l'}^{(0)} \cap F_0) \ge (c_* + 1) - k_0 = \lceil b^*(T, E_0) \rceil + \lceil \log_2(2|\mathrm{Ref}_H(A_T, x_0)| + 1) \rceil + 2$, and every $m \in L$ meeting $F_0$ has $\mathrm{codim}_{F_0}(F_0 \cap A_m) \ge d'_0 - T_* \ge \lceil b^*(T, E_0) \rceil + \lceil \log_2(2|L| + 1) \rceil + 2$. Summing $2^{-\mathrm{codim}_{F_0}}$ over $S_{\mathrm{high}}^{(0)}(T, c_*) \cup L$ gives strictly less than $2^{-b^*(T, E_0) - 1}$, contradicting (1).

**(3)** Each $l'_i \in S_1^{(0)}(T)$ defines an affine hyperplane $E_0 \cap A_{l'_i} = \{y \in E_0 : \alpha_{l'_i}(y) = 1\}$ ($\alpha_{l'_i}(x_0) = 0$) of $E_0$. Since $d\alpha_{l'_1}, \dots, d\alpha_{l'_s}$ are linearly independent on $\mathrm{dir}(E_0)$, the system $\alpha_{l'_1}(y) = \dots = \alpha_{l'_s}(y) = 1$ defines a non-empty affine subflat $E_{T'} = E_0 \cap A_{T'}$ ($T' = T \cup \{l'_1, \dots, l'_s\}$) of exact codimension $s$ in $E_0$ ($\dim E_{T'} = d_0 - s$). By `S2761(3)`, $E_{T'} \cap \Lambda_k = \emptyset$, and by Theorem 1.1(2) (`S2960`), $|\mathcal{V}_{\mathrm{nz}}(A_{T'})| - |\mathcal{V}_{\mathrm{nz}}(A_T)| \ge c_{E_0}(A_{T'}) = s$. $\blacksquare$

---

## 5. Chained Layer-Hull and Cell-Hull Free-Cone Elimination and Swap-Capped Capacity Bounds for All $\mu_0$ (`S2964`) {#sec-5}

Finally, we chain Theorem 3.1 (`S2962`) with Agent 27's layer-hull two-part decomposition and distance-$\ge 4$ quotient code (`S2820`, `S2821`) and Agent 26/28's cell-hull codimension-$\ge 2$ puncture immunity (`S2801`, `S2842`).

In `S2763(3)`, plugging $s_0(A_T) \le d_{\mathrm{cut}}(|T|) + k - 1$ and $s_{\max}(A_T) \le d_{\mathrm{cut}}(|T|) + k$ into the ambient flat bound `S2562(1)` left both the origin-containing free-cone term $\binom{d_{\mathrm{cut}}(|T|)+k-1}{k}\mathbf{1}_{0 \in A_T}$ and the ambient dimension factor $D_{k-1}(\dim A_T)$. Passing to the **$k$-layer hull** $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$ and the **cell layer hull** $F_*(T) := \mathrm{aff}((C_T^H \setminus U_{\le T_*}) \cap \Lambda_k) \subseteq A_T^{(k)}$ simultaneously:
1. Embeds the hull swap subspace $V_{\mathrm{pair}}(A_T^{(k)})$ into the ambient kernel $V_{\ker}(A_T) = \mathbb{F}_2^{C_0(A_T)} \oplus V_{\mathrm{pair}}(A_T)$, so $d_{\mathrm{pair}}^{(k)}(A_T) \le d_{\ker}(A_T)$ and $s_{\max}^{(k)}(A_T) \le \max(s_0(A_T), s_{\max}(A_T)) \le d_{\ker}(A_T) + 1$;
2. **Eliminates the $\binom{s_0}{k}\mathbf{1}_{0 \in A_T}$ term unconditionally** (even when $0 \in A_T$!) because $s_0(A_T^{(k)}) = s_0(F_*(T)) = 0$ (`S2820`);
3. Replaces $\dim A_T$ inside $D_{k-1}(\cdot)$ by $d^{(k)}(A_T) = \dim A_T^{(k)}$ (for $|A_T \cap \Lambda_k|$) and by $d_*(T) = \dim F_*(T)$ (for $|\Omega_T^\circ|$), where every active puncture on $F_*(T)$ has relative codimension $\ge 2$ (`S2801`, `S2842`).

### Theorem 5.1 (`S2964`: Chained Layer-Hull and Cell-Hull Free-Cone Elimination and Swap-Capped Capacity Bounds for All $\mu_0$) {#thm-51}

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be an intersection flat with $A_T \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A_T^{(k)} := \mathrm{aff}(A_T \cap \Lambda_k) \subseteq A_T$ be its $k$-layer hull of dimension $d^{(k)}(A_T) = d_{\mathrm{pair}}^{(k)}(A_T) + d_{\mathrm{code}}^{(k)}(A_T)$ with core size $r_1 := |F_1(A_T^{(k)})| \in [0, k]$ (`S2820`, `S2821`), and when $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, let $F_*(T) := \mathrm{aff}(\Omega_T^\circ) \subseteq A_T^{(k)}$ be the cell layer hull of dimension $d_*(T) := \dim F_*(T) = d_{\mathrm{pair}}(F_*(T)) + d_{\mathrm{code}}(F_*(T)) \le d^{(k)}(A_T)$ with core size $r_1^* := |F_1(F_*(T))| \in [r_1, k]$. Then:

1. **(Exact Embedding of Hull Swap Subspaces into the Ambient Kernel $V_{\ker}(A_T)$):**
   Every hull swap class $C_w(A_T^{(k)})$ ($w \in \mathcal{V}_{\mathrm{nz}}(A_T^{(k)})$) is contained either in the ambient free cone $C_0(A_T)$ or in a single non-zero column class $C_v(A_T)$ of $A_T$, and every cell-hull swap class $C_u(F_*(T))$ is contained in a single hull swap class $C_w(A_T^{(k)})$. Consequently, $\mathrm{Even}(C_w(A_T^{(k)})) \subseteq V_{\ker}(A_T) \cap \mathrm{dir}(A_T^{(k)})$, yielding the exact subspace inclusions:
   $$V_{\mathrm{pair}}\!\big(F_*(T)\big) \subseteq V_{\mathrm{pair}}\!\big(A_T^{(k)}\big) \subseteq V_{\ker}(A_T) \cap \mathrm{dir}\!\big(A_T^{(k)}\big),$$
   $$E_{\mathrm{pair}}^{(0)}\!\big(x_0; F_*(T)\big) \subseteq E_{\mathrm{pair}}^{(0)}\!\big(x_0; A_T^{(k)}\big) \subseteq E_{\ker}^{(0)}(x_0; A_T) \cap A_T^{(k)} \qquad \big(\forall x_0 \in \Omega_T^\circ\big),$$
   and the universal dimension and multiplicity inequalities:
   $$d_{\mathrm{pair}}\!\big(F_*(T)\big) \le d_{\mathrm{pair}}^{(k)}(A_T) \le s_0(A_T) + d_{\mathrm{pair}}(A_T) = d_{\ker}(A_T),$$
   $$s_{\max}\!\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le \max\big(s_0(A_T),\; s_{\max}(A_T)\big) \le d_{\ker}(A_T) + 1.$$

2. **(Unconditional Elimination of the Free-Cone Term and Swap-Capped Layer / Cell Bounds for All $\mu_0$):**
   Under the hypotheses of Theorem 3.1 (`S2962`), for every flat-closed active cell $T \subseteq H$ ($1 \le |T| \le \mu_0$) with $\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$:
   - **(a) Hull Swap & Dimension Decomposition:**
     $$d_{\mathrm{pair}}\!\big(F_*(T)\big) \le d_{\mathrm{pair}}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1, \qquad s_{\max}\!\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k,$$
     $$d_*(T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1 + d_{\mathrm{code}}\!\big(F_*(T)\big), \qquad d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1 + d_{\mathrm{code}}^{(k)}(A_T).$$
   - **(b) Free-Cone-Free Bounds on $|A_T \cap \Lambda_k|$ and $|\Omega_T^\circ|$ (Valid Even When $0 \in A_T$):**
     Because $s_0(A_T^{(k)}) = s_0(F_*(T)) = 0$ (`S2820`), the $\binom{s_0}{k}\mathbf{1}_{0 \in A_T}$ term of `S2763(3)` vanishes identically on both $A_T^{(k)}$ and $F_*(T)$, yielding:
     $$\big|A_T \cap \Lambda_k\big| \le \left(1 + \left(\frac{k - 1 - r_1}{2} + \frac{1}{k - r_1}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A_T)\big) \le \left(1 + c_k\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k-1}\!\big(d^{(k)}(A_T)\big),$$
     $$\big|\Omega_T^\circ\big| \le \left(1 + \left(\frac{k - 1 - r_1^*}{2} + \frac{1}{k - r_1^*}\right)\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k - 1 - r_1^*}\!\big(d_*(T)\big) \le \left(1 + c_k\big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k\big)\right) D_{k-1}\!\big(d_*(T)\big),$$
     where $c_k = \frac{k-1}{2} + \frac{1}{k}$ ($c_3 = \frac{4}{3}$, $c_5 = \frac{11}{5}$, $c_7 = \frac{22}{7}$), while every external piece $l' \in [M] \setminus T$ meeting $F_*(T)$ has $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$ (`S2801`, `S2842`).
   - **(c) Distance-$\ge 4$ Quotient Code Polynomial Bound at $k = 3$:**
     At $k = 3$ with $r_1 = 0$, combining `S2821(2)–(3)` with (a) gives
     $$\big|A_T \cap \Lambda_3\big| \le \big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3\big) \binom{d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3}{2} + \big(d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + 3\big)^3 \min\!\left(\big(d_{\mathrm{code}}^{(3)}(A_T) + 1\big)^2,\; D_2\big(d_{\mathrm{code}}^{(3)}(A_T)\big) + \frac{1}{3}\binom{d_{\mathrm{code}}^{(3)}(A_T)}{2}\right),$$
     and the identical bound holds for $|\Omega_T^\circ|$ with $d_{\mathrm{code}}(F_*(T))$ in place of $d_{\mathrm{code}}^{(3)}(A_T)$. In particular, whenever $d^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|)$ (e.g. under `S2783(2)` or `S2825(2)`), we have $|\Omega_T^\circ| \le |A_T \cap \Lambda_k| = O_{k, \mu_0}((\log n)^k)$ for all fixed $k \in \{3, 5, 7\}$ and all $\mu_0 \ge 1$.

*Proof.*
**(1)** By `S2821(1)`, for any two coordinates $i, j \in C_w(A_T^{(k)})$, we have $e_i + e_j \in \mathrm{dir}(A_T^{(k)}) \subseteq \mathrm{dir}(A_T)$, so $i$ and $j$ belong to the same column class of $A_T$ (either $C_0(A_T)$ or some $C_v(A_T)$ with $v \ne 0$). If $C_w(A_T^{(k)}) \subseteq C_0(A_T)$, then $\mathrm{Even}(C_w(A_T^{(k)})) \subseteq \mathbb{F}_2^{C_0(A_T)}$, and if $C_w(A_T^{(k)}) \subseteq C_v(A_T)$, then $\mathrm{Even}(C_w(A_T^{(k)})) \subseteq \mathrm{Even}(C_v(A_T))$. Since the hull swap classes $C_w(A_T^{(k)})$ are pairwise disjoint subsets of $[n]$, their direct sum $V_{\mathrm{pair}}(A_T^{(k)}) = \bigoplus_w \mathrm{Even}(C_w(A_T^{(k)}))$ lies inside $\mathbb{F}_2^{C_0(A_T)} \oplus \bigoplus_{v \ne 0} \mathrm{Even}(C_v(A_T)) = V_{\ker}(A_T)$ as well as inside $\mathrm{dir}(A_T^{(k)})$. The same argument applied to $F_*(T) \subseteq A_T^{(k)}$ gives $V_{\mathrm{pair}}(F_*(T)) \subseteq V_{\mathrm{pair}}(A_T^{(k)})$, and restricting to $[n] \setminus \mathrm{supp}(x_0)$ gives the zero-support subflat inclusions. Taking dimensions gives $d_{\mathrm{pair}}(F_*(T)) \le d_{\mathrm{pair}}^{(k)}(A_T) \le d_{\ker}(A_T)$, and since every $C_w(A_T^{(k)})$ lies in $C_0(A_T)$ (of size $s_0(A_T) \le d_{\ker}(A_T)$) or in some $C_v(A_T)$ (of size $s_v(A_T) \le d_{\mathrm{pair}}(A_T) + 1 \le d_{\ker}(A_T) + 1$), we have $s_{\max}^{(k)}(A_T) \le \max(s_0(A_T), s_{\max}(A_T)) \le d_{\ker}(A_T) + 1$.

**(2)** By Theorem 3.1(2) (`S2962`), $d_{\ker}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k - 1$. Combining this with (1) and `S2821(1)` gives (a). Substituting $s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k$ (resp. $s_{\max}(F_*(T)) \le d_{\mathrm{cut}}^{\mathrm{SL-RM}}(|T|) + k$) into `S2821(3)` applied to $A_T^{(k)}$ (resp. to $F_*(T)$, which is itself the $k$-layer hull of $F_*(T)$ since $F_*(T) = \mathrm{aff}(\Omega_T^\circ)$ with $\Omega_T^\circ \subseteq F_*(T) \cap \Lambda_k$) yields (b) and (c), while `S2842(2)` (and `S2801(1)`) gives $\mathrm{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$ for every external flat $A_{l'}$ ($l' \in [M] \setminus T$) meeting $F_*(T)$. $\blacksquare$

---

## 6. Capped Computational Verification (`S2965`) {#sec-6}

We verified Theorems 1.1–5.1 (`S2960`–`S2964`) across random affine flats, zero-support kernel subflats, phantom clusters, and layer hulls for $k \in \{3, 5, 7\}$ using `scripts/r31_34_singleton_pinning_cascade_check.py`:

```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_34_singleton_pinning_cascade_check.py
```

Output:
```text
Max array shape: (2048, 11) uint8 (< 1 MiB)
[PASS] S2960 Kernel Refinement Law verified across 1200 intersections and 1200 non-refining flats.
[PASS] S2961 Deeper-Subflat Zero-Lambda_k & Phantom-Vacuum Degree Drop verified on (n=10, k=3), 285 instances.
[PASS] S2961 Deeper-Subflat Zero-Lambda_k & Phantom-Vacuum Degree Drop verified on (n=10, k=5), 79 instances.
  [Cutoff mu0=2] sum_{j=1}^{mu0} ceil(b*(j)) = 2 vs old 3j sum = 9 (saved 7 dims)
  [Cutoff mu0=3] sum_{j=1}^{mu0} ceil(b*(j)) = 8 vs old 3j sum = 18 (saved 10 dims)
  [Cutoff mu0=4] sum_{j=1}^{mu0} ceil(b*(j)) = 17 vs old 3j sum = 30 (saved 13 dims)
  [Cutoff mu0=5] sum_{j=1}^{mu0} ceil(b*(j)) = 29 vs old 3j sum = 45 (saved 16 dims)
  [Cutoff mu0=8] sum_{j=1}^{mu0} ceil(b*(j)) = 83 vs old 3j sum = 108 (saved 25 dims)
[PASS] S2962 & S2963 Hybrid Cutoffs and k-Independent Subflat Thresholds verified.
[PASS] S2964 Hull Swap Embedding & Free-Cone-Free Bound verified on (n=9, k=3), 300 flats.
[PASS] S2964 Hull Swap Embedding & Free-Cone-Free Bound verified on (n=10, k=3), 300 flats.
[PASS] S2964 Hull Swap Embedding & Free-Cone-Free Bound verified on (n=11, k=5), 300 flats.
[PASS] S2964 Hull Swap Embedding & Free-Cone-Free Bound verified on (n=11, k=7), 300 flats.
[run_capped] done, peak RSS 0.04 GiB, exit 0
```

---

## 7. Summary of Proposed Cards (`attacks/round31-argon/cards-34/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2960` | `theorem` | `proved` | `high` | Zero-support kernel refinement law, non-refining flat disjointness, and monotone column-class growth |
| `S2961` | `theorem` | `proved` | `high` | Deeper-subflat zero-Lambda_k-obstruction Reed-Muller law and phantom-vacuum degree drop inside E_ker^(0)(x_0) |
| `S2962` | `theorem` | `proved` | `high` | Unconditional arbitrary-mu0 hybrid downward-induction swap and kernel pruning sharpening S2763 |
| `S2963` | `theorem` | `proved` | `high` | Point-anchored hyperplane slicing and k-independent unpunctured subflat obstruction inside E_ker^(0)(x_0) |
| `S2964` | `theorem` | `proved` | `high` | Chained layer-hull and cell-hull free-cone elimination and swap-capped capacity bounds for all mu0 |
| `S2965` | `computation` | `proved` | `normal` | Capped numerical verification of zero-support kernel refinement, phantom-vacuum degree drop, and hull swap embedding |
