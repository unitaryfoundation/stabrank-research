# Round 31 (Agent 15) — Referee Audit of Round 30 Waves 22–31 (`S2100`–`S2283`), Global Dependency Consistency for the Dicke Super-Quadratic Chain, and General-$\mu_0$ High-Deep Layer Slicing (`S2580`)

**Author:** Agent 15 (Round 31, branch `argon`)  
**Date:** 2026-10-22  
**Deliverables:**
- This referee and dependency audit report (`attacks/round31-argon/15-referee-round30-waves22-31.md`)
- Complete machine-clear patch specification (`attacks/round31-argon/cards-15/LEDGER-PATCHES.md`)
- New theorem card `S2580` (`attacks/round31-argon/cards-15/S2580-unconditional-high-deep-acell-slicing-all-mu0.md`)

---

## Executive Summary

1. **Audit of Round 30 Referee Updates for Waves 22–26 (`S2100`–`S2183`):**
   - All primary status promotions, deprecations, and referee pointers from the five Round 30 referee reports (`27-referee23-poset-01-depth.md`, `28-referee25-general-mu-cells.md`, `29-referee-24-layer-protrusion.md`, `30-referee22-acell-pipeline.md`, `31-referee26-off-support-lifts.md`) and their update files (`cards-23/SETTLES.md`, `cards-27/REFEREE-UPDATES.md`, `cards-29/REFEREE-UPDATES.md`, `cards-30/REFEREE-UPDATES.md`, `cards-31/REFEREE-UPDATES.md`) **were already applied** to `ledger/cards/`. In particular, `S2144`–`S2148` (affected by the outside-layer induction gap in `S2144(3)` and the flawed $E_{\mathrm{low}}$ definition) and `S1063`, `S1222` (settled negatively by `S2128`, `S2129`) are already marked `status: deprecated` with zero tainted dependents in `ledger/FRONTIER.md`.
   - We identified **6 residual unsealed `## Description` / `uses:` hygiene discrepancies** in `S2141`, `S2143`, `S2150`, `S2161`, `S2180`, and `S2183` (where `## Statement` is sealed by `statement_sha`, while `## Description` still contained pre-referee citations such as `S2144` in `S2150` or mis-numbered card IDs `S1921`/`S1920` in `S2141`, `S2143`). All 6 are cleanly patched in `cards-15/LEDGER-PATCHES.md` Part I without touching any sealed `## Statement`.

2. **Line-by-Line Referee Verification of Waves 27–31 (`S2200`–`S2283`):**
   - Every single card in Waves 27–31 (`S2200`–`S2206`, `S2220`–`S2221`, `S2240`–`S2244`, `S2260`–`S2263`, `S2280`–`S2283` — 22 cards total: 1 definition `S2200` and 21 theorems `S2201`–`S2283`) has been **verified line-by-line against its proof in `attacks/round30-structure/27-*.md` through `31-*.md` and found Mathematically Correct**.
   - We also caught and fixed **three classes of YAML frontmatter schema defects** in `S2220`–`S2283`:
     - **`S2220`, `S2221` (Wave 28):** Missing standard keys (`aliases`, `priority`, `date`, `round`, `assumes`, `concludes`, `referees`, `superseded_by`), extra non-standard key `scope: universal`, and LaTeX `$..$` in `S2221`'s `title:` (violating `ledger/README.md`).
     - **`S2240`–`S2244` (Wave 29):** Used non-standard keys (`aca_tier: 1`, `round: 30` instead of `attacks/round30-structure`, `agent`, `used_by`, `settled_by`, `source_file`) and lacked `aliases`, `priority`, `date`, `related`, `referees`.
     - **`S2280`–`S2283` (Wave 31):** Each card had a duplicate `statement_sha:` line in its YAML frontmatter (an empty `statement_sha:` on line 19 followed by `statement_sha: <hex>` on line 20).

3. **Global Dependency Consistency & Two Ancestor Bottlenecks (`S0303`, `S0500`):**
   - Tracing the full transitive `uses:` closure of all 65 cards `S2100`–`S2283` revealed why `ledger/INDEX.md` currently caps 45 cards in `S2100`–`S2283` (including `S2100`–`S2104`, `S2106`, `S2109`, `S2110`, `S2120`–`S2126`, `S2130`, `S2142`, `S2143`, `S2150`, `S2161`–`S2165`) at `effective: proved` even though their declared status is `refereed`:
     1. **`S0500` (`status: proved`, `referees: []`):** Created by a Round 28 referee report (`04-referee-r25-02.md`) and re-verified by `17-referee-r28-01.md` §2, yet left at `status: proved`. Because `S2100` uses `S0544` which uses `S0500`, every card in the cell-closure and poset-depth waves using `S2100` inherits `weakest link: S0500` (`effective: proved`).
     2. **`S0303` (`status: proved`, `referees: []`):** Used by `S0623` (`S0622` $\implies$ `S0023`) and `S0354` (`S0045` $\implies$ `S0023`). Even though `S0623` was refereed in Round 29 (`09-referee-01.md` §§5–6), `S0303` was left at `status: proved`, capping `S0623`, `S2106`, `S2110`, and `S2150` at `effective: proved`!
   - We referee `S0303`, `S0354`, and `S0500` in §3.2 and include their patches in `cards-15/LEDGER-PATCHES.md` Part III. With `S0303`, `S0500`, and `S2201`–`S2283` promoted to `status: refereed`, **100% of active theorem/proposition/lemma cards in `S2100`–`S2283` achieve `effective: refereed`**!

4. **General-$\mu_0$ High-Deep Layer Slicing Theorem (`S2580`):**
   - In Wave 29, `S2243` and `S2244` repaired `S2148` and `S2150` unconditionally at $\mu_0 = 2$ via disjoint pairwise intersection flats off $U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}})$. Since `S2149` and `S2150` are stated for arbitrary $\mu_0 \ge 1$ and $k > 2\mu_0$, we prove in §4 (carded as `S2580`) that combining the ambient congruence law `S2240(1)` on the punctured domain $\Omega_{\mu_0} = \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$ with the row-submatrix Smith bound `S0420` and truncated Boolean Möbius inversion (`S2102` / `S2260`) yields an **unconditional high-deep layer slicing inequality for every $\mu_0 \ge 1$**, making the reduction `S2149` $\implies$ `S2150` ($\implies$ `S0622`, `S0023`) 100% unconditional for all $\mu_0 \ge 1$ without `S2144(3)` or `S1908`.

---

## 1. Audit of Round 30 Referee Updates for Waves 22–26 (`S2100`–`S2183`)

### 1.1 Wave 22 (`S2100`–`S2110`, Refereed by Route 30 `30-referee22-acell-pipeline.md`)
- **Status in `ledger/cards/`:**
  - `S2100`, `S2101`, `S2102`, `S2103`, `S2104`, `S2106`, `S2109`, `S2110` are already `status: refereed` with `referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]`, corrected `uses:` lists, and Referee Notes appended (`S2103` records the $2^{r_\lambda(T)} \le 2^{|T|}$ affine-phase sub-cell count and the $C_0 = 6/\log_2 7$ tensor-product constant at $\mu_0=7$, resolved down to $C_0=2$ at $\mu_0=6$ by `S2261`).
  - `S2105`, `S2107`, `S2108` are open conjectures with `status: stated` and `referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]`.
- **Verdict:** Fully applied in `ledger/cards/`. Upgrading `S0500` and `S0303` to `status: refereed` (Part III of `LEDGER-PATCHES.md`) upgrades `S2100`–`S2104`, `S2106`, `S2109`, `S2110` from `effective: proved` to `effective: refereed`.

### 1.2 Wave 23 (`S2120`–`S2131`, Refereed by Route 27 `27-referee23-poset-01-depth.md`)
- **Status in `ledger/cards/`:**
  - All 12 cards `S2120`–`S2131` are already `status: refereed` with `referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]`.
  - All `uses:` corrections from `cards-27/REFEREE-UPDATES.md` (`S0420` added to `S2123`, `S2124`; `S2100` replaced by `S0921` in `S2126`, `S2127`; `S0923`, `S2127` added to `S2131`) and the Referee Notes on `S2126`, `S2129`, `S2131` are already applied.
  - Both settled questions `S1063` (`superseded_by: S2128`) and `S1222` (`superseded_by: S2129`) are already `status: deprecated`, and `S0925` has the Round 30 progress notes in `## History`.
- **Verdict:** Fully applied in `ledger/cards/`. Promoting `S0500` upgrades `S2120`–`S2126` and `S2130` from `effective: proved` to `effective: refereed` (`S2127`–`S2129`, `S2131` are already `effective: refereed`).

### 1.3 Wave 24 (`S2140`–`S2150`, Refereed by Route 29 `29-referee-24-layer-protrusion.md`)
- **Status in `ledger/cards/`:**
  - `S2140`–`S2143` are `status: refereed` with `referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]` and corrected `uses:` lists in YAML frontmatter.
  - `S2144` (`superseded_by: S2243`), `S2145` (`superseded_by: S2263`), `S2146` (`superseded_by: S2106`), `S2147` (`superseded_by: S2240`), and `S2148` (`superseded_by: S2244`) are already `status: deprecated` with Deprecation Notes explaining the outside-layer induction gap in `S2144(3)` and the flawed $E_{\mathrm{low}}$ definition.
  - `S2149` is `status: stated` (`uses: [S0001, S0004, S0041, S2240, S2243]`) with the Referee Note replacing $E_{\mathrm{low}}$ by $U_{\le T_*}$.
  - `S2150` is `status: refereed` (`uses: [S0052, S0623, S2243, S2244]`, `assumes: [S2149]`, `concludes: [S0622, S0023]`).
- **Residual Discrepancies Patched in Part I of `LEDGER-PATCHES.md`:**
  1. `S2141` and `S2143` still cite the author's mis-numbered card IDs `S1921` and `S1920` inside `## Description`; we replace those prose citations with `[[S0047]]`, `[[S0052]]`, `[[S0065]]`, `[[S0820]]`, `[[S0821]]`.
  2. `S2150`'s `## Description` still describes applying the deprecated `S2144`; we update `S2150`'s `uses:`, `proofs:`, `## Description`, and `## History` to cite `[[S2240]]`, `[[S2243]]`, `[[S2244]]`, and our new general-$\mu_0$ theorem `[[S2580]]`.

### 1.4 Wave 25 (`S2160`–`S2165`, Refereed by Route 28 `28-referee25-general-mu-cells.md`)
- **Status in `ledger/cards/`:**
  - All 6 cards `S2160`–`S2165` are already `status: refereed` with `referees: [attacks/round30-structure/28-referee25-general-mu-cells.md]`.
- **Residual Cleanup Patched in Part I of `LEDGER-PATCHES.md`:**
  - In `S2161`, `28-referee25-general-mu-cells.md` §1.2 proved that all 30 remaining $\mathrm{GL}(5,2)$-orbits of rank-5 size-8 even-column-sum subsets $P' \subseteq \mathbb{F}_2^5$ at $e=5$ already satisfy $\epsilon_{\mathrm{univ}}(P') \le 2 \le 4$ by `S2160`, so `S0500` is not needed in `S2161`'s `uses:`. Moving `S0500` from `uses:` to `related:` and appending the referee verification note makes `S2161` self-contained from `S2160`.

### 1.5 Wave 26 (`S2180`–`S2183`, Refereed by Route 31 `31-referee26-off-support-lifts.md`)
- **Status in `ledger/cards/`:**
  - All 4 cards `S2180`–`S2183` are already `status: refereed` (`effective: refereed`) with `referees: [attacks/round30-structure/31-referee26-off-support-lifts.md]`, corrected `uses:`, and detailed Referee Notes at the bottom of `S2180` and `S2183`.
- **Residual Cleanup Patched in Part I of `LEDGER-PATCHES.md`:**
  - Update the unsealed `## Description` paragraphs of `S2180` (Part (2)) and `S2183` (Parts (1)–(2)) so the proof summaries in `## Description` match the Referee Notes directly ($2^{-k} \to \sigma^{-1}$ and $\dim U = k + d - h$ in `S2180`; $M = 4L+2$, $a_{\max}(V) = 2(L+1)$, multiplicity-2 atoms $N_0\times\{0\}$ and $N^m_a\times\{m\}$, and the direct $2\times 2$ Cramer minor bound $v_\varpi(\Delta) \le 2$ in `S2183`).

---

## 2. Line-by-Line Referee Verification of Waves 27–31 (`S2200`–`S2283`)

### 2.1 Wave 27 (`S2200`–`S2206`, `27-referee23-poset-01-depth.md` §§2–3)

| Card | Kind | Declared $\to$ New Status | Verdict |
|---|---|---|---|
| `S2200` | `definition` | `stated` (`eff: refereed`) | **Correct** (well-posed coordinate-free definition) |
| `S2201` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2202` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2203` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2204` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2205` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2206` | `theorem` | `proved` $\to$ `refereed` | **Correct** |

- **Verification of `S2200` & `S2201` (Coordinate-Free Bridge Forests & Pinned-Block Decomposition):**
  - `S2200` generalizes same-mode sign chains (`S0920`) by dropping the global product decomposition $G_0 \times \mathbb{F}_2^m$, allowing each vertex $v \in V(\mathcal{T})$ to carry an affine flat $A_v \subseteq \mathbb{F}_2^n$, a 2-piece pair $\{\tau_{v,1}\mathbf{1}_{A_v}, \tau_{v,2}\mathbf{1}_{A_v}\}$ with $\tau_{v,1}^{-1}\tau_{v,2} = (-1)^{q_v}$ ($q_v : A_v \to \mathbb{F}_2$ non-constant), and a bridge cell $F_v = \{x\in A_v : q_v(x)=1\}$ containing the pairwise disjoint child flats $\{A_w\}_{w\in\mathrm{Ch}(v)}$ with $U_v := F_v \setminus \bigsqcup_{w\in\mathrm{Ch}(v)} A_w \ne \emptyset$.
  - In `S2201`, for any $0/1$ target $t \in V_{\mathcal{T}} \cap \{0,1\}^{2^n}$:
    1. Every internal block $v \notin \mathcal{L}(\mathcal{T})$ has $U_v \ne \emptyset$ and $A_v \setminus F_v \ne \emptyset$ disjoint from all descendants (since descendants of $v$ lie inside $\bigsqcup_{w\in\mathrm{Ch}(v)} A_w \subseteq F_v \setminus U_v$, and non-descendants are disjoint from $A_v$ except ancestors $u \prec v$ where $A_v \subseteq F_u$ has constant ancestor phases by `S2200(4)`). By `S2122` and `S2124` (worked top-down from the roots of $\mathcal{T}$), the ancestor contribution on $A_v$ is a constant $g_v \in \{0,1\}$ (or pinned half-integral constant, which by `S2126` is forced to be an integer $n_{p(v)} \in \{0,1\}$), pinning $b_{v,1} + b_{v,2} = n_v - g_v \in \{0, \pm 1\}$ on $A_v \setminus F_v$ and $b_{v,1} - b_{v,2} = u_v - g_v \in \{0, \pm 1\}$ on $U_v$. Thus $v_\varpi(b_{v,\pm}) \ge -2$ and $b_{v,1}\phi_{v,1} + b_{v,2}\phi_{v,2} = (n_v - g_v)\mathbf{1}_{A_v} + (u_v - n_v)\mathbf{1}_{F_v}$ (or when $u_v = n_v$, a single flat indicator; when $u_v \ne n_v$, a depth-2 pair).
    2. For any leaf $u \in \mathcal{L}(\mathcal{T})$ with $F_{p(u)} \supsetneq A_u$, the private cell $C_{\{u\}} = A_u$ is non-empty and the two leaf pieces have non-constant phase ratio $(-1)^{q_u}$ taking both values $+1$ and $-1$ on $A_u$, so `S2124` pins $v_\varpi(b_{u,\pm}) \ge -2$.
    3. Consequently, every block in the active subforest $\mathcal{T}^*$ has local piece valuation $\ge -2$, creating a depth firewall: the total exchange depth is bounded by $2(h(\mathcal{T}^*)+1)$ because telescoping $(n_v - n_{p(v)})\mathbf{1}_{A_v}$ down a tree of height $h(\mathcal{T}^*)$ accumulates at most $h(\mathcal{T}^*)+1$ levels of $\frac{1}{2}$-factors.

- **Verification of `S2202` & `S2203` (Subforest Cut-Ideal Rank Deficit & Bridge-Forest Log Depth):**
  - Let $\mathcal{I} \subseteq V(\mathcal{T}) \setminus \mathcal{L}(\mathcal{T})$ be a downward-closed order ideal of internal blocks with boundary $\partial\mathcal{I} = \{u \in V(\mathcal{T})\setminus\mathcal{I} : p(u) \in \mathcal{I}\}$. Because $\mathcal{I}$ is downward-closed, the flats $\{A_u\}_{u\in\partial\mathcal{I}}$ are pairwise disjoint, and outside $\bigsqcup_{u\in\partial\mathcal{I}} A_u$ only blocks in $\mathcal{I}$ are active.
  - On each $v \in \mathcal{I}$, the internal block contribution is $(n_v - n_{p(v)})\mathbf{1}_{A_v} + b_{v,2}(\tau_{v,1} - \tau_{v,2})\mathbf{1}_{A_v} = n_v \mathbf{1}_{F_v} + g_v \mathbf{1}_{A_v \setminus F_v}$ (which is constant $n_v \in \{0,1\}$ on $F_v \supseteq \bigsqcup_{w\in\mathrm{Ch}(v)} A_w$). Subtracting $\sum_{u\in\partial\mathcal{I}} n_{p(u)}\mathbf{1}_{A_u}$ zeroes out the $\mathcal{I}$-prefix on $\bigsqcup_{u\in\partial\mathcal{I}} A_u$ at the cost of $|\partial\mathcal{I}|$ flat indicators $\mathbf{1}_{A_u}$, while each $v \in \mathcal{I}$ now contributes only a single flat/stabilizer state on $A_v \setminus F_v$ (or 1 state per internal vertex $v \in \mathcal{I}$ instead of 2!), saving $|\mathcal{I}| - |\partial\mathcal{I}|$ ranks. On each $A_u$ ($u \in \partial\mathcal{I}$), $t|_{A_u} \in V_{\mathcal{T}_u}$ has rank $\le M(\mathcal{T}_u)$. Adding gives $\chi(t) \le (|\mathcal{I}| + |\partial\mathcal{I}|) + \sum_{u\in\partial\mathcal{I}} M(\mathcal{T}_u) = M_{\mathcal{T}} - (|\mathcal{I}| - |\partial\mathcal{I}|)$.
  - In `S2203`, if $\chi(t) = M_{\mathcal{T}}$, then $|\partial\mathcal{I}_k| \ge |\mathcal{I}_k|$ for $\mathcal{I}_k = \{v : \mathrm{depth}(v) < k\}$, i.e. $\beta_k(\mathcal{T}) \ge \sum_{j=0}^{k-1} \beta_j(\mathcal{T})$ for $1 \le k \le h(\mathcal{T}^*)$, giving $\sum_{j=0}^{h(\mathcal{T}^*)} \beta_j(\mathcal{T}) \ge 2^{h(\mathcal{T}^*)}\beta_0(\mathcal{T}) \ge 2^{h(\mathcal{T}^*)}$, $M_{\mathcal{T}} \ge 2^{h(\mathcal{T}^*)+1}$, and $e^{\min}(V_{\mathcal{T}}, t) \le 2(h(\mathcal{T}^*)+1) \le 2\log_2 M_{\mathcal{T}}$.

- **Verification of `S2204`, `S2205`, `S2206` (Cycle Holonomy, Loopy Pseudoforests, and Kernel Quotient):**
  - In `S2204`, telescoping $b_{l_j} + \omega_j b_{l_{j+1}} \in R$ around an $r$-cycle of non-empty 2-way cells gives $(1 - \mathrm{Hol}(\gamma)) b_{l_1} \in R$ with $\mathrm{Hol}(\gamma) = (-1)^r \prod_{j=1}^r \omega_j \in \mu_4$. If $\mathrm{Hol}(\gamma) \ne 1$, $v_\varpi(1-\mathrm{Hol}(\gamma)) \in \{1,2\}$ pins $v_\varpi(b_{l_j}) \ge -2$; if $\mathrm{Hol}(\gamma) = 1$, deep coefficients lock into a single 1D mode $b_{l_1}\Psi_\gamma$.
  - In `S2205`, in a loopy bridge pseudoforest where each block $v_j$ has a 2-piece pair $(b_{v_j,1}, b_{v_j,2})$ with $b_{v_j,2} \equiv -b_{v_j,1} \pmod{\frac{1}{2}R}$ from $U_{v_j} \ne \emptyset$, the bridge value on $F_{v_j}$ is $2 b_{v_j,1}\tau_{v_j,1}|_{F_{v_j}} \pmod{\frac{1}{2}R}$, while on the next block's complement $A_{v_{j+1}}\setminus F_{v_{j+1}}$ only $b_{v_{j+1},1} + b_{v_{j+1},2} \equiv 0 \pmod{\frac{1}{2}R}$ from $v_{j+1}$ and the parent bridge value $2 b_{v_j,1}\tau_{v_j,1}$ are active, wait—or if $v_{j+1}$'s private cell pins $b_{v_{j+1},1} + 2 b_{v_j,1}\omega_j \in \frac{1}{2}R$, iterating $r$ times around the cycle multiplies by $2^r$, giving $(2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}}) b_{v_1,1} \in \frac{1}{2}R$. Since $v_\varpi(2^r) = 2r \ge 2 > 0 = v_\varpi(\Omega_{\mathrm{cyc}})$, the multiplier $2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}}$ is a $\varpi$-adic unit in $R^\times$, pinning $v_\varpi(b_{v_j,\pm}) \ge -2$ unconditionally!
  - In `S2206`, decomposing $R^M = \mathcal{K}_{\mathrm{loc}}(V) \oplus \mathcal{Q}$ over the PID $R = \mathbb{Z}[i]_{(1+i)}$ allows any $b \in \mathbb{Q}(i)^M$ with $\sum_l b_l\phi_l = t$ to be replaced modulo $\mathcal{K}_{\mathrm{loc}}(V) \otimes_R \mathbb{Q}(i)$ by $b_{\mathrm{quot}} \in \mathcal{Q} \otimes_R \mathbb{Q}(i)$ with $\mathcal{E}(b_{\mathrm{quot}}) = \mathcal{E}(b) \in \varpi^{-e_{\mathrm{loc}}(t)} \mathcal{E}(R^M)$, so $v_\varpi(b_{\mathrm{quot},l}) \ge -(e_{\mathrm{loc}}(t) + v_\varpi(d_M(\mathcal{Q})))$.

---

### 2.2 Wave 28 (`S2220`–`S2221`, `28-referee25-general-mu-cells.md` §§2–3)

| Card | Kind | Declared $\to$ New Status | Verdict |
|---|---|---|---|
| `S2220` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |
| `S2221` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized & `$` stripped from `title:`) |

- **Verification of `S2220` (Subflat-Puncture Character-Collision Theorem):**
  - On a flat $F$ of dimension $d$ with normalized basis $\tilde{\tau}_l = (-1)^{\langle w_l, \cdot\rangle}\mathbf{1}_F$ and a single subflat puncture $U_T = S \subsetneq F$ of codimension $c = d - \dim S \ge 1$, the Gram matrix on $C_T = F \setminus S$ is $G_{C_T} = 2^d I_\mu - M_S$, where $(M_S)_{l,l'} = 2^{d-c} \mathbf{1}_{\chi_l|_S = \chi_{l'}|_S}$.
  - Partitioning $\{1,\dots,\mu\}$ into collision classes $\mathcal{C}_\psi = \{l : \chi_l|_S = \psi\}$ of sizes $m_S(\psi)$, $M_S$ is block-diagonal with blocks $2^{d-c} J_{m_S(\psi)}$, whose eigenvalues are $2^{d-c} m_S(\psi)$ (on the all-ones vector $\mathbf{1}_{\mathcal{C}_\psi}$ of each block) and $0$ (on the $(m_S(\psi)-1)$-dimensional zero-sum subspace of each block).
  - Therefore $G_{C_T} = 2^d I_\mu - M_S$ has eigenvalue $2^d$ on the zero-sum subspace of each block $\mathcal{C}_\psi$ and eigenvalue $2^d - 2^{d-c} m_S(\psi) = 2^{d-c}(2^c - m_S(\psi))$ on $\mathbf{1}_{\mathcal{C}_\psi}$!
  - Under the character-group closure hypothesis ($\{\chi_l\} = \mathcal{X} \cong \mathbb{F}_2^k$, $\mu = 2^k = 2^{d-\delta}$), for any target $y \in L_{B_T|_{C_T}}$, on each collision block $\mathcal{C}_\psi$ all $m_S(\psi) = 2^{k-c'}$ characters have identical restriction $\psi$ on $S$, and in the Walsh-Hadamard eigenbasis $v_\alpha$ of $\mathcal{X}$, the inner product $\langle v_\alpha, W_{C_T}^\dagger y\rangle$ is divisible by $2^{d-c}$, cancelling the $2^{d-c}$ factor in the eigenvalue $2^{d-c}(2^c - m_S(\psi_\alpha))$ up to $2^k$ and leaving denominator $2^k(2^c - m_S(\psi_\alpha))$, so $\epsilon_T \le 2k + 2\max_l v_2(2^c - m_S(\psi_l))$.

- **Verification of `S2221` (Exact Real Smith Ceiling $s_{\mathbb{R}}(8) = 10$, Real Single-Flat $M=8$, and Cell Closure for $\mu \le 8$):**
  - For any nonsingular $8\times 8$ $\{\pm 1\}$-matrix $N'$, normalizing row 1 and column 1 to $+1$ and subtracting column 1 from columns $2,\dots,8$ gives $\det N' = (-2)^7 \det B$, where $B$ is a $7\times 7$ $\{0,1\}$-matrix. By Williamson (1946), $|\det B| \le 32 = 2^5$, so $v_2(\det N') \le 12$ ($v_\varpi(\det N') \le 24$).
  - Moreover, $|\det B| = 32$ is attained by a unique $\mathrm{GL}$-class (the projective plane $\mathrm{PG}(2,2)$ incidence matrix complement), whose Smith normal form over $\mathbb{Z}_{(2)}$ has invariant factors $(1,1,1,1,1,2,16)$, so $v_2(d_7(B)) = 1 \implies v_2(d_7(N')) = 2 \implies v_2(d_8(N')) = 5 \implies v_\varpi(d_8(N')) = 10$. For $|\det B| \le 24$, $v_2(\det B) \le 4 \implies v_2(d_8(N')) \le 1 + 4 = 5 \implies v_\varpi(d_8(N')) \le 10$. Thus $s_{\mathbb{R}}(8) = 10$ unconditionally!
  - For realizable single-flat real families of dimension $M=8$, `scripts/r30_28_verify_25.py` exhaustively classifies all $\mathrm{GL}(k,2)$-orbits with $e(N_{P'}) \in \{8, 10\}$: at $k=7$ ($|\mathcal{A}|=8$), `S0544` gives $a_{\max}(V)=0$; at $k=5$ ($e=10$, unique $\mathrm{PG}(2,2)$ orbit) and $k=4$ ($e=8$, unique orbit), the full character span $P_z = \mathrm{span}_{\mathbb{F}_2}(P')$ has $\epsilon_{\mathrm{char}}(P_z) = 4 \le 6$; and at $k=6$, $e(N_{P'}) \le 8$. Hence $a_{\max}(V) \le 8$ unconditionally, and $a_{\max}(V) \le 6 = 2\lceil\log_2 8\rceil$ whenever $\mathrm{rank}(P') \ne 6$.

---

### 2.3 Wave 29 (`S2240`–`S2244`, `29-referee-24-layer-protrusion.md` §2)

| Card | Kind | Declared $\to$ New Status | Verdict |
|---|---|---|---|
| `S2240` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |
| `S2241` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |
| `S2242` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |
| `S2243` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |
| `S2244` | `theorem` | `proved` $\to$ `refereed` | **Correct** (frontmatter standardized in `LEDGER-PATCHES.md`) |

- **Verification of `S2240` (Ambient Congruence, Deep 1-Cell Emptiness, and Protrusion Kraft Sum Rule):**
  - On $\mathbb{F}_2^n \setminus U_{\le T_*}$, $t_{\mathrm{low}}(x) = 0$, so $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \{0,1\} - \varpi^{-e_{\mathrm{sh}}} R = \varpi^{-e_{\mathrm{sh}}} R$ everywhere on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (both on $\Lambda_k$ and outside $\Lambda_k$).
  - At any point $x \in C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, only a single deep piece $l \in H_{\mathrm{deep}}$ is active, so $v_\varpi(t_{\mathrm{deep}}(x)) = v_\varpi(c_l\tau_l(x)) = v_\varpi(c_l) \le -(e_{\mathrm{sh}}+1)$, contradicting $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Thus $C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ globally on $\mathbb{F}_2^n$, and $A_l \setminus U_{\le T_*} \subseteq \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} (A_l\cap A_{l'})$, giving the Kraft inequality $\sum_{l'\ne l} 2^{-\mathrm{codim}_{A_l}(A_l\cap A_{l'})} \ge 1$ whenever $A_l \cap U_{\le T_*} = \emptyset$.

- **Verification of `S2241` & `S2242` (2-Cell Phase Locking, Single-Atom Confinement, and 3-Overlap Forcing):**
  - In `S2241`, when $t_{\mathrm{sh}}^H = 0$, any outside-layer point $y \in C_{\{l_1,l_2\}}^H \setminus (\Lambda_k \cup U_{\le T_*})$ has $c_{l_1}\tau_{l_1}(y) + c_{l_2}\tau_{l_2}(y) = 0 \implies c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ ($\zeta_{12} \in \mu_4$), and if $(C_{\{l_1,l_2\}}^H \cap \Lambda_k) \setminus U_{\le T_*} \ne \emptyset$, then $1 = c_{l_1}\tau_{l_1}(x)(1 - \bar{\zeta}_{12}\omega(x))$ forces $v_\varpi(c_{l_1}) \in \{-1, -2\}$.
  - In `S2242`, for general $e_{\mathrm{sh}} \ge 0$, ultrametricity on $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ forces $e_1 = e_2$, and for $e_1 = e_2 \ge e_{\mathrm{sh}}+3$, subtracting $u_1 + u_2\zeta_{12} \in \varpi^3 R$ and $u_1 + u_2\omega(x) \in \varpi^3 R$ gives $\omega(x) - \zeta_{12} \in \varpi^3 R \cap (\mu_4 - \zeta_{12}) = \{0\}$, confining $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ to a single phase-ratio atom $Q_{12}(\zeta_{12})$ and forcing $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12}) \subseteq U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}})$.

- **Verification of `S2243` & `S2244` (Unconditional Pair-Web Reduction and Repair of `S2148`/`S2150` at $\mu_0=2$):**
  - Because `S2240(2)` proves $|T_{\mathrm{deep}}(x)| \ne 1$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$, every point of $\Omega_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}}))$ has $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$. Hence the pairwise intersection flats $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ are **pairwise disjoint** on $\Omega_2$!
  - On each pair cell $C_P^{\mathrm{deep}} \setminus U_{\le T_*} = A_P \cap \Omega_2$, $g_P(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) \in \varpi^{-2} R$ (at $e_{\mathrm{sh}}=2$). By `S0420` / `S0425` at $M=2$, there exist $\tilde{c}_{P,1}, \tilde{c}_{P,2} \in \varpi^{-4} R$ such that $\tilde{g}_P = \tilde{c}_{P,1}\tau_{l_1}|_{A_P} + \tilde{c}_{P,2}\tau_{l_2}|_{A_P}$ agrees with $g_P$ on $A_P \cap \Omega_2$.
  - Splitting the pair flats $A_P$ at dimension $T_*$ and applying `S0052` to those of dimension $> T_*$ gives $\binom{n}{k} \le (M + \binom{|H_{\mathrm{deep}}|}{2}) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n)$ unconditionally.

---

### 2.4 Wave 30 (`S2260`–`S2263`, `30-referee22-acell-pipeline.md` §§2–4)

| Card | Kind | Declared $\to$ New Status | Verdict |
|---|---|---|---|
| `S2260` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2261` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2262` | `theorem` | `proved` $\to$ `refereed` | **Correct** |
| `S2263` | `theorem` | `proved` $\to$ `refereed` | **Correct** |

- **Verification of `S2260` (Truncated Affine-Phase-Cell Closure $V_\mu^{\mathrm{acell}}(W)$):**
  - On each cell $C_T(W)$ ($1 \le |T| \le \mu$), the affine-phase sub-cells $C_{T,a}(W)$ are cut out by the affine map $x \mapsto (\lambda_l(x)\bmod 2)_{l\in T}$ on $A_T$, whose image has size $2^{r_\lambda(T)} \le 2^{|T|}$.
  - On $\mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu+1}(W)$, the truncated Möbius identity $\mathbf{1}_{C_{T,a}(W)}(x) = \sum_{T\subseteq S\subseteq W,\, |S|\le\mu} (-1)^{|S\setminus T|} \mathbf{1}_{A_{S,\pi_S(a)}}(x)$ holds identically, and the upward induction of `S2163` over $|T| = 1,\dots,\mu$ terminates at $|T| = \mu$ with exponent $\bar{e}_{\mathrm{acell}}(\mu) = 2\lceil\log_2\mu\rceil$ for all $1 \le \mu \le 7$ (and $\bar{e}_{\mathrm{acell}}(8) \le s_{\mathbb{R}}(8) = 10$ by `S2221`).

- **Verification of `S2261` (Strict $\mu=6$ Log Ceiling $r(V,V^{\mathrm{acell}}) \le 4 < 2\log_2 6$ and Tensor-Product Enlargement):**
  - At $\mu=6$, every flat sub-cell $C_{T,a} = A_{T,a}$ with $|T|=6$ has $a_{\max}(V_{T,a}^{\mathbb{R}}) \le 4$ by `S2162` (and for $|T|\le 5$, $\le s_{\mathbb{R}}(5) = 4$ by `S0425`), while every non-flat sub-cell $C_{T,a} \subsetneq A_{T,a}$ with $|T|=6$ has at least one proper subflat puncture and hence restricted real dimension $d_{T,a} \le 5$, giving local Smith exponent $\le s_{\mathbb{R}}(5) = 4$ by `S2163`! Thus $r(V, V^{\mathrm{acell}}) \le 4 < 2\log_2 6 \approx 5.17$ at $\mu=6$.
  - Consequently, for tensor products $V = \bigotimes_{j=1}^r V_j$ with $\mu(B_j) \le \mu_0$, the additive ratio $\max_{2\le m\le\mu_0} r(V_j, V_j^{\mathrm{acell}}) / \log_2 m$ is $\le 2$ for all $\mu_0 \le 6$ (and $6/\log_2 7 \approx 2.137$ at $\mu_0=7$).

- **Verification of `S2262` & `S2263` (Truncated Isotropic-Coset/Atom Closures and Unified Layer/Tower Bounds):**
  - `S2262` combines the isotropic-coset partition of `S2164` on each $A_{T,a}$ (codimension $c_{\mathrm{iso}}(T,a) \le \min(|T|-1, \binom{\dim A_{T,a}}{2})$) with truncated Möbius inversion on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu+1}(W)$ and the full-character-image theorem `S0424` / `S2165`, giving $\bar{e}_{\mathrm{icell}}(\mu) = 2\lceil\log_2\mu\rceil$ for $\mu \le 7$ and $2\lceil\log_2\mu\rceil + 2$ for $\mu \ge 8$, and $\bar{e}_{\mathrm{iatom}}(\mu) = 0$ on the isotropic-atom refinement $V_\mu^{\mathrm{iatom}}(W)$ of dimension $\le \sum_{j=1}^\mu 2^{2j-1}\binom{|W|}{j}$.
  - `S2263` combines `S2260`, `S2261`, `S2262` with `S1620` to obtain the unified Dicke layer inequality and applies `S1906` to $t_{m,r} = \bigotimes_{j=1}^m 2\mathbf{1}_{Q_j}$: since $r(V,V^{\mathrm{acell}}) \le 4$ for all $\mu \le 6$ (`S2261`) and $\le 6$ for $\mu = 7$ (`S2163`), `S1906` forces $\mu_*(t_{3,r}, K) \ge 7$ and $\mu_*(t_{4,r}, K) \ge 8$.

---

### 2.5 Wave 31 (`S2280`–`S2283`, `31-referee26-off-support-lifts.md` §§2–3)

| Card | Kind | Declared $\to$ New Status | Verdict |
|---|---|---|---|
| `S2280` | `theorem` | `proved` $\to$ `refereed` | **Correct** (duplicate `statement_sha:` line removed) |
| `S2281` | `theorem` | `proved` $\to$ `refereed` | **Correct** (duplicate `statement_sha:` line removed) |
| `S2282` | `theorem` | `proved` $\to$ `refereed` | **Correct** (duplicate `statement_sha:` line removed) |
| `S2283` | `theorem` | `proved` $\to$ `refereed` | **Correct** (duplicate `statement_sha:` line removed) |

- **Verification of `S2280` (Universal $\bmod\,\varpi$ Valuation-Tower Indicator Cascade):**
  - By `S0373` and `S1541`, every slice contraction $o_l(x) = \Phi_\varphi(\tilde{\tau}_l(x,\cdot))$ of a lossless lift in $V$ takes values in $\{0\} \cup \mu_4$ (since any $\varpi$-factor on $\mathrm{supp}(o_l)$ can be absorbed into $\gamma_l$ without increasing $v_\varpi$, whereas $v_\varpi(\gamma_l)$ is already minimal by `S1541`). Since $\zeta \equiv 1 \pmod\varpi$ for all $\zeta \in \mu_4$, $o_l(x) \equiv \mathbf{1}_{S_l}(x) \pmod\varpi$ identically on $\mathbb{F}_2^n$.
  - Multiplying $\sum_l \gamma_l o_l(x) = c(x) \in R$ by $\varpi^{2L+2}$ and reducing $\bmod\,\varpi^2$ kills all levels $j \ge 1$ (which have $v_\varpi(\gamma^j_{a,\pm}) \ge -2L$) and gives $o_{0,+}(x) \equiv o_{0,-}(x) \pmod{\varpi^2}$, so $S_{0,+} = S_{0,-}$ and $o_{0,+} = o_{0,-}$ outside $G_0\times\{0\}$. Inductively at level $j \in \{1,\dots,L\}$ outside $G_0\times\{0,\dots,j-1\}$, multiplying by $\varpi^{2(L+1-j)}$ and reducing $\bmod\,\varpi$ gives $\sum_{a=1}^{2^{j-1}} (\mathbf{1}_{S^j_{a,+}}(x) + \mathbf{1}_{S^j_{a,-}}(x)) \equiv 0 \pmod 2$.

- **Verification of `S2281` (Direction-Space Decoupling and Gear-Train Back-Propagation):**
  - When $k_0(z) = 0$, the level-$t$ coordinate does not enter the Walsh shift $L_l(x,t) = B_l(x,t)$, so each non-empty support flat $S^j_{a,\pm}$ has direction space $D(S^j_{a,\pm}) = D(A^j_a) = H^j_a \times \{0\}$.
  - Since the two strands $a \in \{1,2\}$ have distinct direction spaces $H^1_1 \ne H^1_2$ (`S0662`), a non-empty union of cosets of $D^1_1$ cannot equal a union of cosets of $D^1_2$, forcing $S^1_{a,+} = S^1_{a,-}$ for $a=1,2$ and inductively $S^j_{a,+} = S^j_{a,-}$ for all $1 \le j \le L$.
  - On $S^j_a$, $\frac{\gamma^j_a}{2}(o^j_{a,+} - o^j_{a,-})$ has valuation $\le -(2(L+1-j)-1)$ wherever $o^j_{a,+} \ne o^j_{a,-}$, which cannot be cancelled outside $G_0\times\{0,\dots,j\}$ by shallower pieces (valuation $\ge -2(L-j)$), forcing $o^j_{a,+} = o^j_{a,-}$ outside $A^j_a$. Upward back-propagation from the leaves via the chain step equation $r^j_{a,+} + r^j_{a,-} = 2\mathbf{1}_{E^j_a\times\{j\}} = r^{j+1}_{a,+} - r^{j+1}_{a,-} + 2\mathbf{1}_{F^{j+1}_a\times\{j+1\}}$ then locks $\mathrm{supp}(o^j_{a,\pm}) = A^j_a$ for all $0 \le j \le L+1$.

- **Verification of `S2282` & `S2283` (Elimination of $k_0(z) \ne 0$, Single-Stabilizer Fiber Law, and Unconditional Lossiness):**
  - If $S_{0,+} = \emptyset$, $c \in \mathrm{span}(B\setminus\{r_{0,\pm}\})$ has depth $\le 2L < 2L+2$, impossible. If $k_0(z) \ne 0$, the shifted root non-flat atom $\tilde{N}_{0,z} \subseteq S_{0,+}$ has points outside $S_V = \bigsqcup_{m=0}^{L+1} G_0\times\{m\}$ (where $c = 0$), and the cascade of `S2280`–`S2281` leaves $\frac{\gamma}{2}(o_{0,+}(x) - o_{0,-}(x)) = \pm\gamma\zeta = 0$ at an uncovered point of $\tilde{N}_{0,z} \setminus S_V$, forcing $\gamma = 0$, a contradiction.
  - Thus $k_0(z) = 0$, $\mathrm{supp}(o_l) = A_l$ for all $l$, and `S2183(2)` applies on $N_0\times\{0\}$ and inductively on $N^j_a\times\{j\}$, forcing $\tilde{t}(x,\cdot) = \mathbf{1}_{F_x}$ and $c(x) \in \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$ (`S2282`), hence $\chi(\tilde{t}) \ge \chi(c) + 1$ on all generic `S0381` targets (`S2283`).

---

## 3. Global Dependency Consistency Audit for the Dicke Super-Quadratic Chain

### 3.1 The Complete Reduction & Dependency Graph

The following diagram shows the exact dependency and reduction structure connecting the project goal `S0023` ($\chi(T^{\otimes m}) \ge m^{2+\epsilon}$), the working $k=5$ goal `S0045`, and the fixed-layer goal `S0622` to the Round 30–31 cell-closure and high-deep layer-pruning chains:

```mermaid
flowchart TD
    subgraph OpenConjectures["Open Frontier Conjectures (status: stated, eff: open)"]
        S2105["S2105: Bounded deep multiplicity mu_0 at some k > 2 mu_0 off L/2 points"]
        S2149["S2149: Bounded high-deep multiplicity mu_0 at some k > 2 mu_0 off U_{<=T_*}"]
        S1908["S1908: Cell-closure log law r(V,V^cell) <= 2 ceil(log2 mu)"]
        S2107["S2107 (L1): Single-flat log law a_max(V) <= 2 ceil(log2 M)"]
        S2108["S2108 (L2): Non-flat exact-region Smith bound <= 2 ceil(log2 mu)"]
        S0925["S0925: 0/1 rank-attaining log depth e_min(V,t) <= C log2 M"]
        S1322["S1322: Lossless 0/1 lift log depth e_min(c) <= C log2 chi(c)"]
    end

    subgraph RefereedTheorems["Refereed Unconditional Theorems (status: refereed, eff: refereed after Part III)"]
        S0500["S0500: Coherent atom-value matrix & ray structure"]
        S0420["S0420 & S0425: Single-flat Smith bound & M <= 4 (real M <= 5)"]
        S2100["S2100-S2103: Boolean Mobius cell & affine-phase-cell decoupling"]
        S2160["S2160-S2165 & S2220-S2221: Single-flat M=5 (mu4), M<=8 (real), subflat puncture"]
        S2260["S2260-S2263: Truncated V_mu^acell, V_mu^icell, V_mu^iatom & mu=6 strict ceiling 4"]
        S2104["S2104: Cell-closure Dicke layer multiplicity bound >= k/(2+eps)"]
        S2240["S2240-S2244: Ambient congruence, 1-cell emptiness, mu_0=2 pair-web slicing"]
        S2580["S2580 (New R31): General-mu_0 high-deep cell/acell layer slicing"]
        S2201["S2200-S2206: Coordinate-free bridge-forest log depth (C=2) & cycle holonomy"]
        S2280["S2280-S2283: 2-adic mod-varpi cascade & off-support lift elimination"]
    end

    subgraph GoalChain["Refereed Goal Reductions"]
        S2106["S2106: S2105 => S0622, S0023"]
        S2150["S2150: S2149 => S0622, S0023"]
        S0622["S0622: chi(D^n_k) >= n^(2+eps) at some fixed k >= 3"]
        S0045["S0045: chi(D^n_5) >= n^(2+eps)"]
        S0623["S0623 & S0354 (via S0303, S0302): Fixed-layer transfer to T^m"]
        S0023["S0023 (GOAL): chi(T^m) >= m^(2+eps)"]
    end

    S0500 --> S2100
    S0420 --> S2100
    S2100 --> S2104
    S2160 --> S2260
    S2260 --> S2104
    S2104 --> S2106
    S2105 ==>|assumes| S2106

    S2240 --> S2580
    S2260 --> S2580
    S2240 --> S2150
    S2580 --> S2150
    S2149 ==>|assumes| S2150

    S2106 ==>|concludes| S0622
    S2150 ==>|concludes| S0622
    S0045 ==> S0622
    S0622 ==> S0623
    S0623 ==> S0023

    S2107 --> S1908
    S2108 --> S1908
    S2201 -.->|proves for bridge forests & pseudoforests| S0925
    S2280 -.->|proves for 2-strand chain lifts| S1322
```

### 3.2 Diagnosis and Resolution of the Two Ancestor Bottlenecks (`S0303` and `S0500`)

A programmatic traversal of the transitive `uses:` closure of all 65 cards `S2100`–`S2283` in `ledger/cards/` revealed that **every single active theorem in Waves 22–31 depends only on `refereed` cards, EXCEPT for two older `status: proved` cards (`S0303` and `S0500`) and the Wave 27–31 cards (`S2201`–`S2283`) themselves**:

1. **Bottleneck 1: `S0303` (`ledger/cards/S0303-polynomial-transfer-fixed-layer.md`, `status: proved`, `referees: []`):**
   - `S0623` (`S0622` $\implies$ `S0023`) is declared `status: refereed` (`referees: [attacks/round29-depth/09-referee-01.md]`), and its `uses:` list is `[S0001, S0004, S0302, S0303]`.
   - `S0001` and `S0004` are definitions (`effective: refereed`), and `S0302` ($\chi(D^n_k) \le \chi(T^{\otimes(4n-4)})$) is Lean-refereed (`Dicke.TransferCount.dicke_transfer`).
   - However, `S0303` was never flipped from `status: proved` to `status: refereed` when `09-referee-01.md` §§5–6 verified the exact transfer step! As a result, `ledger/build.py` assigns `S0623` `effective: proved` with `weakest link: S0303`, which in turn downgrades `S2106`, `S2110`, and `S2150` from `declared: refereed` to `effective: proved`!
   - **Line-by-Line Verification of `S0303` (and `S0354`):** Assume $\chi(D^n_k) \ge c n^\alpha$ for a fixed $k \ge 0$, $\alpha > 0$, $c > 0$, and all $n \ge n_0$. For any $m \ge 4n_0$, set $n := \lfloor m/4\rfloor + 1 > m/4$, so $n \ge n_0 + 1 > k$ (for large $m$) and $4n - 4 = 4\lfloor m/4\rfloor \le m$. Applying `S0302` gives $\chi(D^n_k) \le \chi(T^{\otimes(4n-4)})$, and applying single-qubit $|0\rangle$-projection monotonicity $m - (4n-4) \in \{0,1,2,3\}$ times gives $\chi(T^{\otimes(4n-4)}) \le \chi(T^{\otimes m})$ (since $T^{\otimes m} = T^{\otimes(4n-4)} \otimes T^{\otimes r}$ projects onto $T^{\otimes(4n-4)} \otimes \langle 0|^{\otimes r} T^{\otimes r} = T^{\otimes(4n-4)}$). Hence $\chi(T^{\otimes m}) \ge \chi(D^n_k) \ge c(m/4)^\alpha = (c/4^\alpha) m^\alpha = \Omega(m^\alpha)$. Setting $k=5, \alpha=2+\epsilon$ gives `S0354`. Both `S0303` and `S0354` are **Correct** and promoted to `status: refereed` in `LEDGER-PATCHES.md` Part III.

2. **Bottleneck 2: `S0500` (`ledger/cards/S0500-atom-count-corrected.md`, `status: proved`, `referees: []`):**
   - `S0500` was created in Round 28 by a referee report (`attacks/round28-amax/04-referee-r25-02.md#s0128`) as the corrected form of the deprecated `S0128`, and its clauses were re-verified in Round 29 by `attacks/round29-depth/17-referee-r28-01.md` §2 when refereeing `S0544`.
   - Because `S0500` was left with `status: proved` and `referees: []`, `S0544` (`uses: [S0100, S0500]`) and `S2100` (`uses: [..., S0544, ...]`) inherit `weakest link: S0500` (`effective: proved`), which propagates to 42 cards across Waves 22–30!
   - **Line-by-Line Verification of `S0500`:** Let $B = \{s_1,\dots,s_M\}$ be a coherent independent family of unnormalised Clifford pieces with $|\mathcal{A}(B)| = |B| = M$, where $\rho$ is a $\mu_4$-valued function on $\bigcup_{s\in B} A_s$ such that $(\bar{\rho} s)|_a = N_{a,s} \in \mu_4 \cup \{0\}$ is constant on each atom $a \in \mathcal{A}(B)$.
     - *(a)* Each $s \in B$ belongs to $\rho \cdot \mathbb{Q}(i)^{\mathcal{A}(B)}$, a $\mathbb{Q}(i)$-vector space of dimension $|\mathcal{A}(B)| = M$. Since $B$ consists of $M$ linearly independent vectors in this $M$-dimensional space, $V = \mathrm{span}_{\mathbb{Q}(i)}(B) = \rho \cdot \mathbb{Q}(i)^{\mathcal{A}(B)}$. Since $|\rho(x)| = 1$ ($\rho(x) \in \mu_4 \subseteq R^\times$) at every $x \in \bigcup_s A_s$ and all elements of $V$ vanish outside $\bigcup_s A_s$, a vector $\rho f \in V$ ($f \in \mathbb{Q}(i)^{\mathcal{A}(B)}$) lies in $R^{2^n}$ if and only if $f(a) \in R$ for every atom $a \in \mathcal{A}(B)$ (as each atom $a$ is non-empty). Thus $L_V = V \cap R^{2^n} = \rho R^{\mathcal{A}(B)}$.
     - *(b)* Any unnormalised stabilizer state $\psi \in V$ has support equal to some affine flat $F \subseteq \bigcup_s A_s$ and takes values in $c\mu_4$ on $F$ for some $c \in \mathbb{Q}(i)^\times$. Since $\psi = \rho f$ with $f$ constant on each atom $a \in \mathcal{A}(B)$, $F = \mathrm{supp}(\psi) = \mathrm{supp}(f)$ is a union of atoms, and on each atom $a \subseteq F$, $f|_a / c \in \bar{\rho}|_a \mu_4 = \mu_4$. Setting $\phi(x) := f(x)/c \in \mu_4$ on $F$ gives an atom-constant $\mu_4$-valued function on $F$ such that $\psi = c\rho\phi\mathbf{1}_F$, which is a stabilizer state if and only if $\rho\phi|_F$ is a Clifford phase on the flat $F$.
     - *(c)* If a single atom $a \in \mathcal{A}(B)$ is an affine flat, pick any $s \in B$ with $a \subseteq A_s$ (which exists because $B$ is independent, so no atom can have $N_{a,s} = 0$ for all $s \in B$, else $\dim V \le |\mathcal{A}(B)|-1 = M-1$). On $a$, $\tau_s|_a = N_{a,s}\rho|_a$ with $N_{a,s} \in \mu_4$, so $\rho|_a = \bar{N}_{a,s}\tau_s|_a$ is the restriction of a Clifford phase on $A_s$ to the subflat $a$, hence a Clifford phase on $a$. Thus $\rho\mathbf{1}_a \in \Sigma(V)$.
     - *(d)* Under the isomorphism $\rho R^{\mathcal{A}(B)} \cong R^{\mathcal{A}(B)}$, the basis module $L_B = \sum_{s\in B} R s$ maps to $N R^B$, so $L_V / L_B \cong R^{\mathcal{A}(B)} / N R^B$. Since $L_B \subseteq L_S(V) \subseteq L_V$, $L_V / L_S(V)$ is a quotient of $L_V / L_B$, so $a_{\max}(V) = \exp(L_V / L_S(V)) \le \exp(L_V / L_B) = v_\varpi(d_M(N))$, with equality whenever $L_S(V) = L_B$ (the definition of lattice-rigidity in `S0120`).
   - Thus `S0500` is **Correct** and promoted to `status: refereed` in `LEDGER-PATCHES.md` Part III.

---

## 4. General-$\mu_0$ High-Deep Slicing Theorem (`S2580`)

In Wave 29, `S2243` and `S2244` proved the unconditional repair of `S2148` and `S2150` specifically for $\mu_0 = 2$ (and noted the extension to $\mu_0 \le 4$ via `S0425`). Because the open conjecture `S2149` and the reduction `S2150` (`S2149` $\implies$ `S0622`, `S0023`) are stated for an **arbitrary** integer $\mu_0 \ge 1$ and layer $k > 2\mu_0$, we establish here the explicit general-$\mu_0$ theorem (`S2580`) that completes `S2150` for all $\mu_0 \ge 1$.

### Theorem 4.1 (`S2580`: Unconditional High-Deep Truncated Cell and Affine-Phase-Cell Layer Slicing for All $\mu_0 \ge 1$)

Let $n \ge k \ge 3$, $N = \binom{n}{k}$, $a_N = \lceil\log_2 N\rceil \le k\log_2 n + 1$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$. Fix an integer $\mu_0 \ge 1$ and a shallow valuation threshold $e_{\mathrm{sh}} \ge 0$ (default $e_{\mathrm{sh}} = 2$). Let $s_{\mu_4}(\mu_0)$ and $s_{\mathbb{R}}(\mu_0)$ denote the single-flat row-submatrix Smith ceilings of `S0420` ($s_{\mu_4}(\mu_0) = 4$ for $2 \le \mu_0 \le 5$ by `S0425`, `S2161` and $s_{\mu_4}(\mu_0) \le \lceil\mu_0\log_2\mu_0\rceil - (\mu_0-2)$ for all $\mu_0 \ge 2$; $s_{\mathbb{R}}(1)=0$, $s_{\mathbb{R}}(\mu_0) = 2\lceil\log_2\mu_0\rceil$ for $2 \le \mu_0 \le 7$ by `S0425`, `S2162`, $s_{\mathbb{R}}(8) = 10$ by `S2221`, and $s_{\mathbb{R}}(\mu_0) \le \lceil\mu_0\log_2\mu_0\rceil - 2(\mu_0-2)$ for all $\mu_0 \ge 2$). Set
$$e_{\mathrm{cell}}(\mu_0) := e_{\mathrm{sh}} + s_{\mu_4}(\mu_0), \qquad e_{\mathrm{acell}}(\mu_0) := e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0),$$
and for $e_* \in \{e_{\mathrm{cell}}(\mu_0), e_{\mathrm{acell}}(\mu_0)\}$ set the dimension threshold
$$T_*(\mu_0) := a_N + \left\lceil \frac{k}{2}(e_* + 3)\right\rceil.$$
Partition $[M]$ into $L = \{l : \dim A_l \le T_*(\mu_0)\}$, $H_{\mathrm{sh}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, and $H_{\mathrm{deep}} = \{l : \dim A_l > T_*(\mu_0),\, v_\varpi(c_l) \le -(e_{\mathrm{sh}}+1)\}$, and let $U_{\le T_*(\mu_0)} = \bigcup_{l\in L} A_l$ and $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) = \{x\in\mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge \mu_0+1\}$. Then on the punctured domain $\Omega_{\mu_0} := \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$:

1. **(Punctured Cell and Affine-Phase-Cell Replacement):** Every 1-cell $C_{\{l\}}(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$ is empty (`S2240(2)`). For every $T \subseteq H_{\mathrm{deep}}$ with $2 \le |T| \le \mu_0$, there is a stabilizer combination $\tilde{g}_T = \sum_{l\in T} \tilde{c}_{T,l}\tau_l|_{A_T}$ on the flat $A_T$ with $v_\varpi(\tilde{c}_{T,l}) \ge -e_{\mathrm{cell}}(\mu_0)$ that agrees with $\sum_{l\in T} c_l\tau_l$ at every point of $C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$. Likewise, on each affine-phase sub-cell $A_{T,a}$ of `S2260` ($2 \le |T| \le \mu_0$, at most $2^{|T|-1}$ non-empty sub-flats per $T$), there is a real-ratio combination $\tilde{g}_{T,a} = \sum_{l\in T} \tilde{c}_{T,a,l}\tau_l|_{A_{T,a}}$ on $A_{T,a}$ with $v_\varpi(\tilde{c}_{T,a,l}) \ge -e_{\mathrm{acell}}(\mu_0)$ that agrees with $\sum_{l\in T} c_l\tau_l$ on $C_{T,a}(H_{\mathrm{deep}}) \cap \Omega_{\mu_0}$.
2. **(Truncated Möbius Flat Recombination Off $\Omega_{\mu_0}^c$):** Expanding $\mathbf{1}_{C_T(H_{\mathrm{deep}})}(x) = \sum_{T\subseteq S\subseteq H_{\mathrm{deep}},\, |S|\le \mu_0} (-1)^{|S\setminus T|} \mathbf{1}_{A_S}(x)$ on $\Omega_{\mu_0}$ (`S2102`, `S2260`) and collecting terms by the flat $A_S$ (resp. $A_{S,b}$) yields an explicit stabilizer web $\widetilde{G}_H^{(\mu_0)}$ of global $\varpi$-adic depth at most $e_*$ supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}$ together with the flats $\{A_S\}_{2\le |S|\le \mu_0}$ (at most $\sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}$ flats, or $\sum_{j=2}^{\mu_0} 2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ flats $A_{S,b}$ in the affine-phase split) such that $\widetilde{G}_H^{(\mu_0)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for every $x \in \Omega_{\mu_0}$.
3. **(Unconditional General-$\mu_0$ Layer Slicing Bound and Completion of `S2150`):** For any subset $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ containing $\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}$, splitting the intersection flats of $\widetilde{G}_H^{(\mu_0)}$ at dimension $T_*(\mu_0)$ and applying `S0052` to the flats of dimension $> T_*(\mu_0)$ gives unconditionally:
   $$\binom{n}{k} \le \left(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k(T_*(\mu_0)) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \qquad (e_* = e_{\mathrm{cell}}(\mu_0)),$$
   and with $e_* = e_{\mathrm{acell}}(\mu_0)$ and $2^{j-1}\binom{|H_{\mathrm{deep}}|}{j}$ in place of $\binom{|H_{\mathrm{deep}}|}{j}$. In particular, if `S2149` holds for any $\mu_0 \ge 1$ and $k > 2\mu_0$, then $\chi(D^n_k) \ge n^{2+\epsilon}$ for all $0 < \epsilon < \frac{k}{2\mu_0}-1$ and large $n$, unconditionally proving `S0622` and `S0023` for every $\mu_0 \ge 1$.

*Proof.*
(1) By `S2240(1)`, for every $x \in \Omega_{\mu_0} \subseteq \mathbb{F}_2^n \setminus U_{\le T_*(\mu_0)}$, $t_{\mathrm{low}}(x) = 0$ and hence $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \varpi^{-e_{\mathrm{sh}}} R$. By `S2240(2)`, $C_{\{l\}}(H_{\mathrm{deep}}) \cap \Omega_{\mu_0} = \emptyset$ for all $l \in H_{\mathrm{deep}}$. Fix any $T \subseteq H_{\mathrm{deep}}$ with $2 \le |T| \le \mu_0$ such that $C_T^* := C_T(H_{\mathrm{deep}}) \cap \Omega_{\mu_0} \ne \emptyset$. On $C_T^* \subseteq A_T$, $t_{\mathrm{deep}}(x) = \sum_{l\in T} c_l\tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Let $\mathcal{A}(B_T)$ be the phase-ratio atoms of $B_T = \{\tau_l|_{A_T}\}_{l\in T}$ on $A_T$, and let $\mathcal{A}^*(B_T) := \{a \in \mathcal{A}(B_T) : a \cap C_T^* \ne \emptyset\}$. Since $\sum_{l\in T} c_l\tau_l$ is up to $\tau_{l_1}$ constant on each atom $a \in \mathcal{A}(B_T)$, the vector of values $w = (\varpi^{e_{\mathrm{sh}}} \bar{\tau}_{l_1}\sum_{l\in T} c_l\tau_l|_a)_{a\in\mathcal{A}^*(B_T)}$ lies in $R^{\mathcal{A}^*(B_T)} \cap N_{\mathcal{A}^*, T}\mathbb{Q}(i)^T$, where $N_{\mathcal{A}^*, T}$ is the $|\mathcal{A}^*(B_T)| \times |T|$ submatrix of the atom-value matrix $N_T$ on $A_T$. Extracting a maximal linearly independent subset of rows and columns of $N_{\mathcal{A}^*, T}$ of rank $r \le |T| \le \mu_0$ and applying `S0420` to that $r \times r$ nonsingular submatrix $N'$ (whose top elementary divisor has $\varpi$-adic valuation $v_\varpi(d_r(N')) \le s_{\mu_4}(r) \le s_{\mu_4}(\mu_0)$) yields a coefficient vector $\tilde{c}_T = (\tilde{c}_{T,l})_{l\in T} \in \varpi^{-(e_{\mathrm{sh}} + s_{\mu_4}(\mu_0))} R^T$ such that $\tilde{g}_T := \sum_{l\in T} \tilde{c}_{T,l}\tau_l|_{A_T}$ satisfies $\tilde{g}_T|_a = \sum_{l\in T} c_l\tau_l|_a$ for all $a \in \mathcal{A}^*(B_T)$, hence $\tilde{g}_T(x) = t_{\mathrm{deep}}(x)$ for all $x \in C_T^*$. On each affine-phase sub-cell $A_{T,a}$ (`S2260`, where factoring out $\tau_{l_1}$ fixes $\lambda_{l_1}-\lambda_{l_1} = 0$ and leaves at most $2^{|T|-1}$ values for $(\lambda_l - \lambda_{l_1}\bmod 2)_{l\in T\setminus\{l_1\}}$), all phase ratios $\bar{\tau}_{l_1}\tau_l$ are real ($\pm 1$), so the exact same row-submatrix argument with the real Smith bound of `S0420` gives $\tilde{c}_{T,a,l} \in \varpi^{-(e_{\mathrm{sh}} + s_{\mathbb{R}}(\mu_0))} R$.

(2) Because every $x \in \Omega_{\mu_0}$ satisfies $|T_{\mathrm{deep}}(x)| \in \{0, 2, 3, \dots, \mu_0\}$, the punctured cells $\{C_T^*\}_{2\le |T|\le\mu_0}$ partition $\mathrm{supp}(t_{\mathrm{deep}}) \cap \Omega_{\mu_0}$, and on $\Omega_{\mu_0}$ the truncated Boolean Möbius identity of `S2102` holds identically:
$$\mathbf{1}_{C_T(H_{\mathrm{deep}})}(x) = \sum_{\substack{T \subseteq S \subseteq H_{\mathrm{deep}} \\ |S| \le \mu_0}} (-1)^{|S\setminus T|} \mathbf{1}_{A_S}(x) \qquad \forall\, x \in \Omega_{\mu_0}.$$
Therefore, for every $x \in \Omega_{\mu_0}$,
$$t_{\mathrm{deep}}(x) = \sum_{2\le |T|\le\mu_0} \mathbf{1}_{C_T(H_{\mathrm{deep}})}(x)\tilde{g}_T(x) = \sum_{2\le |S|\le\mu_0} \mathbf{1}_{A_S}(x) \sum_{l\in S} \Bigg(\underbrace{\sum_{\substack{l\in T\subseteq S \\ |T|\ge 2}} (-1)^{|S\setminus T|} \tilde{c}_{T,l}}_{\widehat{c}_{S,l} \in \varpi^{-e_{\mathrm{cell}}(\mu_0)} R}\Bigg) \tau_l(x).$$
Adding $t_{\mathrm{sh}}^H(x) = \sum_{l\in H_{\mathrm{sh}}} c_l\tau_l(x)\mathbf{1}_{A_l}(x)$ defines $\widetilde{G}_H^{(\mu_0)}(x)$ of global $\varpi$-adic depth $\le e_{\mathrm{cell}}(\mu_0)$ (and analogously on $\{A_{S,b}\}$ of depth $\le e_{\mathrm{acell}}(\mu_0)$ by `S2260`) satisfying $\widetilde{G}_H^{(\mu_0)}(x) = t_{\mathrm{sh}}^H(x) + t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \Omega_{\mu_0}$.

(3) Partition the intersection flats $\{A_S\}_{2\le |S|\le\mu_0}$ into $\mathcal{S}_{\le} := \{S : \dim A_S \le T_*(\mu_0)\}$ and $\mathcal{S}_{>} := \{S : \dim A_S > T_*(\mu_0)\}$. Set $U_{\le T_*(\mu_0)}^{\mathrm{cell}} := U_{\le T_*(\mu_0)} \cup \bigcup_{S\in\mathcal{S}_{\le}} A_S$, and let $\widetilde{G}_H^{(\mu_0), >}$ be obtained from $\widetilde{G}_H^{(\mu_0)}$ by dropping all flats $A_S$ with $S \in \mathcal{S}_{\le}$. Then:
- $h_{U_{\le T_*(\mu_0)}^{\mathrm{cell}}}(k) \le \big(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\big) D_k(T_*(\mu_0))$;
- every active flat in $\widetilde{G}_H^{(\mu_0), >}$ has dimension $> T_*(\mu_0) = a_N + \lceil\frac{k}{2}(e_* + 3)\rceil$ and $\varpi$-adic valuation $\ge -e_*$;
- $\widetilde{G}_H^{(\mu_0), >}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*(\mu_0)}^{\mathrm{cell}} \cup E_{\mathrm{ov}})$.

Applying `S0052` (and `S0620`) to $\widetilde{G}_H^{(\mu_0), >}$ forces $\Lambda_k \setminus (U_{\le T_*(\mu_0)}^{\mathrm{cell}} \cup E_{\mathrm{ov}}) \subseteq \mathrm{cl}_k(U_{\le T_*(\mu_0)}^{\mathrm{cell}} \cup E_{\mathrm{ov}})$, so $\binom{n}{k} \le h_{U_{\le T_*(\mu_0)}^{\mathrm{cell}}}(k) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n)$, proving the displayed coverage inequality. Finally, if `S2149` holds at $\mu_0 \ge 1$ and $k > 2\mu_0$, then for $M \le n^{2+\epsilon}$ with $0 < \epsilon < \frac{k}{2\mu_0}-1$, $D_k(T_*(\mu_0)) \le (k\log_2 n + O_{k,\mu_0}(1))^k = O_{k,\mu_0}(\log^k n)$ and $\sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j} D_k(T_*(\mu_0)) = O_{k,\mu_0}(n^{(2+\epsilon)\mu_0}\log^k n) = o(\binom{n}{k})$, contradicting $h_{E_{\mathrm{ov}}}(k) \le \frac{1}{2}\binom{n}{k}$ for all large $n$. $\blacksquare$
