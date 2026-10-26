# Round 31 (Agent 15) — Ledger Patches Specification for `S2100`–`S2283` and Bottleneck Ancestors

This file provides exact, machine-clear patch instructions for the coordinator to apply to `ledger/cards/` before running `python3 ledger/build.py`. **No sealed `## Statement` block is modified in any existing card**, so every existing `statement_sha` remains valid.

---

## Summary Table of Card Statuses and Actions

| Wave / Group | Card IDs | Current Status in `ledger/cards/` | Action in This Patch Set |
|---|---|---|---|
| **Wave 22** (Route 22) | `S2100`–`S2104`, `S2106`, `S2109`, `S2110` | `refereed` (`eff: proved` via `S0500`/`S0303`) | Already patched in R30; `eff` becomes `refereed` once `S0500` & `S0303` are promoted (Part III) |
| **Wave 22** (Open Conjs) | `S2105`, `S2107`, `S2108` | `stated` (`eff: open`) | Already patched in R30; no change needed |
| **Wave 23** (Route 23) | `S2120`–`S2131` (`S1063`, `S1222` `deprecated`) | `refereed` (`S2127`–`S2129`, `S2131` `eff: refereed`; others `eff: proved` via `S0500`) | Already patched in R30; `eff` becomes `refereed` once `S0500` is promoted (Part III) |
| **Wave 24** (Route 24) | `S2140`–`S2143`, `S2150` (`S2144`–`S2148` `deprecated`; `S2149` `stated`) | `S2140`–`S2143`, `S2150` `refereed`; `S2144`–`S2148` `deprecated` | Clean up unsealed `## Description` citations in `S2141`, `S2143`, `S2150` and add `S2580` to `S2150` (Part I) |
| **Wave 25** (Route 25) | `S2160`–`S2165` | `refereed` (`S2160` `eff: refereed`; `S2161`–`S2165` `eff: proved` via `S0500`) | Append R30/R31 referee note on $e=5$ self-containment to `S2161` (Part I) |
| **Wave 26** (Route 26) | `S2180`–`S2183` | `refereed` (`eff: refereed`) | Sync unsealed `## Description` proof paragraphs in `S2180`, `S2183` with their Referee Notes (Part I) |
| **Wave 27** (Route 27) | `S2200` (def), `S2201`–`S2206` (thms) | `S2200` `stated`; `S2201`–`S2206` `proved` | Add `referees:` to `S2200`; promote `S2201`–`S2206` to `status: refereed` + `### Referee Verification (Round 31)` (Part II.A) |
| **Wave 28** (Route 28) | `S2220`–`S2221` | `proved` (missing standard YAML keys; `$` in `S2221` title) | Standardize YAML frontmatter, strip `$` from `S2221` title, promote `S2220`–`S2221` to `status: refereed` (Part II.B) |
| **Wave 29** (Route 29) | `S2240`–`S2244` | `proved` (non-standard YAML keys `aca_tier`, `round: 30`, etc.) | Standardize YAML frontmatter, promote `S2240`–`S2244` to `status: refereed` + `### Referee Verification (Round 31)` (Part II.C) |
| **Wave 30** (Route 30) | `S2260`–`S2263` | `proved` | Promote `S2260`–`S2263` to `status: refereed` + `### Referee Verification (Round 31)` (Part II.D) |
| **Wave 31** (Route 31) | `S2280`–`S2283` | `proved` (duplicate `statement_sha:` line in YAML) | Remove duplicate `statement_sha:`, promote `S2280`–`S2283` to `status: refereed` + `### Referee Verification (Round 31)` (Part II.E) |
| **Bottleneck Ancestors** | `S0303`, `S0354`, `S0500` | `proved` (`referees: []`) | Promote `S0303`, `S0354`, `S0500` to `status: refereed` so all 45 dependent cards upgrade from `eff: proved` to `eff: refereed` (Part III) |
| **New Round 31 Card** | `S2580` | New card in `attacks/round31-argon/cards-15/` | Copy `S2580-unconditional-high-deep-acell-slicing-all-mu0.md` to `ledger/cards/` and set `status: refereed` |

---

## Part I: Residual Hygiene Patches on Waves 24–26 (`S2141`, `S2143`, `S2150`, `S2161`, `S2180`, `S2183`)

All Round 30 status/deprecation updates from `cards-23/SETTLES.md`, `cards-27/REFEREE-UPDATES.md`, `cards-29/REFEREE-UPDATES.md`, `cards-30/REFEREE-UPDATES.md`, and `cards-31/REFEREE-UPDATES.md` are **already present** in `ledger/cards/`. Only the following 6 unsealed `## Description` / frontmatter cleanups remain:

### 1. `ledger/cards/S2141-degree-and-shadow-rigidity-of-layer-sections.md`
- **Why:** YAML `uses:` was already corrected to `[S0047, S0052, S0065, S0820, S0821, S2140]`, but `## Description` still contains the author's mis-numbered card IDs (`S1921`, `S1901`, `S1920`).
- **Target (`## Description`, lines 37–39):**
```markdown
## Description

Combines `S2140` with the 2-adic shadow and closure machinery:
- Part (1) uses $\mathbf{1}_{A \cap \Lambda_k}(y) = \mathbf{1}_{E_2(b) = k - r_1 - 2r_0}$, which is a symmetric elementary polynomial in $r_2$ variables and has $\mathbb{F}_2$-degree $\le 2^{\lceil \log_2(k - r_1 - 2r_0 + 1) \rceil} - 1 \le 2^{\lceil \log_2(k+1) \rceil} - 1$.
- Part (2) applies `S1921` (`S0047` + `S1901`) on $\mathbb{F}_2^{\dim A}$ after restricting the decomposition to $A$: on $A$, the target $\mathbf{1}_{A \cap \Lambda_k}$ has degree $d \le \deg_{\mathbb{F}_2}(\mathbf{1}_{A\cap \Lambda_k}) \le k$, so any representation of $\varpi$-adic depth $\mu_R$ has $\dim(A \cap \Lambda_k) \le D_d^{\mathrm{flat}}(a_{N_A} + \lceil \frac{d}{2}(\mu_R + 3)\rceil)$.
- Part (3) applies the mod-$\varpi^3$ shadow degree bound `S1920` (`S0621`): a stabilizer state on $A$ reduces mod $\varpi^3$ to an $\mathbb{F}_2$-polynomial of degree $\le 2$, so if $\deg_{\mathbb{F}_2}(\mathbf{1}_{A\cap\Lambda_k}) \ge 3$ then $e_{\mathrm{rel}}(\mathbf{1}_{A\cap\Lambda_k}) = 0$ and $\chi_R(\mathbf{1}_{A\cap\Lambda_k}) = \infty$.
```
- **Replacement:**
```markdown
## Description

Combines [[S2140]] with the 2-adic shadow and closure machinery:
- Part (1) uses $\mathbf{1}_{A \cap \Lambda_k}(y) = \mathbf{1}_{E_2(b) = k - r_1 - 2r_0}$, which is a symmetric elementary polynomial in $r_2$ variables and has $\mathbb{F}_2$-degree $\le 2^{\lceil \log_2(k - r_1 - 2r_0 + 1) \rceil} - 1 \le 2^{\lceil \log_2(k+1) \rceil} - 1$.
- Part (2) applies [[S0047]], [[S0052]], and [[S0065]] on $\mathbb{F}_2^{\dim A}$ after restricting the decomposition to $A$: on $A$, the target $\mathbf{1}_{A \cap \Lambda_k}$ has degree $d \le \deg_{\mathbb{F}_2}(\mathbf{1}_{A\cap \Lambda_k}) \le k$, so any representation of $\varpi$-adic depth $\mu_R$ has $|A \cap \Lambda_k| \le D_d(a_{N_A} + \lceil \frac{d}{2}(\mu_R + 3)\rceil)$.
- Part (3) applies the mod-$\varpi^3$ shadow degree bound [[S0820]] and [[S0821]]: a stabilizer state on $A$ reduces mod $\varpi^3$ to an $\mathbb{F}_2$-polynomial of degree $\le 2$, so if $\deg_{\mathbb{F}_2}(\mathbf{1}_{A\cap\Lambda_k}) \ge 3$ then $e_{\mathrm{rel}}(\mathbf{1}_{A\cap\Lambda_k}) = 0$ and $\chi_R(\mathbf{1}_{A\cap\Lambda_k}) = \infty$.
```

### 2. `ledger/cards/S2143-single-cell-closure-flat-cell-cap-and-slicing-barrier.md`
- **Why:** Replace the mis-numbered citation `S1921` in `## Description` with `[[S0047]]`, `[[S0052]]`, `[[S0065]]`.
- **Target (`## Description`, lines 37–39):**
```markdown
- Part (1) applies `S2142` to obtain $\deg_{\mathbb{F}_2}(P_{T,\eta}) \le d_T \le k$ and then applies the degree-$d_T$ 2-adic closure lemma (`S0047` / `S1921`) inside $A_T$ after absorbing the boundary flats $\{A_T \cap A_l\}_{l \notin T}$ into $U_T$.
```
- **Replacement:**
```markdown
- Part (1) applies [[S2142]] to obtain $\deg_{\mathbb{F}_2}(P_{T,\eta}) \le d_T \le k$ and then applies the degree-$d_T$ 2-adic closure lemma ([[S0047]], [[S0052]], [[S0065]]) inside $A_T$ after absorbing the boundary flats $\{A_T \cap A_l\}_{l \notin T}$ into $U_T$.
```

### 3. `ledger/cards/S2150-S2149-implies-S0622-and-goal.md`
- **Why:** `S2150`'s `## Description` still describes applying the deprecated `S2144`. Update `uses:`, `proofs:`, `## Description`, and `## History` so `S2150` cites the repaired pair-slicing cards `S2240`, `S2243`, `S2244` (for $\mu_0=2$) and the new general-$\mu_0$ card `S2580` (for all $\mu_0 \ge 1$).
- **Target (lines 10–41):**
```markdown
uses: [S0052, S0623, S2243, S2244]
assumes: [S2149]
concludes: [S0622, S0023]
related: [S0045, S2145, S2146, S2148, S2240, S2243, S2244]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-52]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
superseded_by:
tags: [Dicke, 2-adic, cell-closure, super-quadratic, reduction, round30]
lean:
statement_sha: e022be4903e06704
---

## Statement

Assume `S2149` holds for some integer $\mu_0 \ge 1$ and layer $k > 2\mu_0$. Then for every $0 < \epsilon < \frac{k}{2\mu_0} - 1$ and all sufficiently large $n$,
$$\chi(D^n_k) > n^{2+\epsilon}.$$
Consequently, `S0622` holds at layer $k$, and by `S0623` the super-quadratic stabilizer rank goal `S0023` holds with $\chi(T^{\otimes m}) = \Omega(m^{2+\epsilon})$.

## Description

Applies `S2144` (the Master Layer Cell-Pruning Theorem) to a hypothetical decomposition of $\mathbf{1}_{\Lambda_k}$ with $M \le n^{2+\epsilon}$ pieces under `S2149`: the main cell sum is bounded by
$$\left(\sum_{j=1}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k(T_*) \le \mu_0 M^{\mu_0} (k \log_2 n + O_k(1))^k = O_k(n^{(2+\epsilon)\mu_0} (\log n)^k) = o\!\left(\binom{n}{k}\right)$$
since $(2+\epsilon)\mu_0 < k$, while $h_{E_{\mathrm{low}}}(k) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \le (\frac{1}{2} + o(1))\binom{n}{k} < \binom{n}{k}$, yielding a contradiction for large $n$.

## Evidence

`attacks/round30-structure/24-layer-cell-pruning.md` §5, Theorem 5.2.

## History

- 2026-10-14 created in round 30 by route 24.
- 2026-10-14 refereed in round 30 by route 29 (`attacks/round30-structure/29-referee-24-layer-protrusion.md`).
```
- **Replacement:**
```markdown
uses: [S0052, S0623, S2240, S2243, S2244, S2580]
assumes: [S2149]
concludes: [S0622, S0023]
related: [S0045, S2106, S2145, S2146, S2148, S2260, S2263]
proofs: [attacks/round30-structure/24-layer-cell-pruning.md#thm-52, attacks/round30-structure/29-referee-24-layer-protrusion.md#26-theorem-25-s2244-unconditional-repair-of-s2148-and-s2150-at-mu_02-and-mu_0le-4, attacks/round31-argon/15-referee-round30-waves22-31.md#4-general-mu_0-high-deep-slicing-theorem-s2580]
referees: [attacks/round30-structure/29-referee-24-layer-protrusion.md, attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, cell-closure, super-quadratic, reduction, round30]
lean:
statement_sha: e022be4903e06704
---

## Statement

Assume `S2149` holds for some integer $\mu_0 \ge 1$ and layer $k > 2\mu_0$. Then for every $0 < \epsilon < \frac{k}{2\mu_0} - 1$ and all sufficiently large $n$,
$$\chi(D^n_k) > n^{2+\epsilon}.$$
Consequently, `S0622` holds at layer $k$, and by `S0623` the super-quadratic stabilizer rank goal `S0023` holds with $\chi(T^{\otimes m}) = \Omega(m^{2+\epsilon})$.

## Description

Applies the unconditional high-deep pair-web slicing reduction [[S2243]], [[S2244]] (at $\mu_0 = 2$) and its general-$\mu_0$ extension [[S2580]] (for arbitrary $\mu_0 \ge 1$, replacing the deprecated `S2144`) to a hypothetical decomposition of $\mathbf{1}_{\Lambda_k}$ with $M \le n^{2+\epsilon}$ pieces under [[S2149]] (with $E_{\mathrm{low}} \subseteq U_{\le T_*}$ absorbed into the low-flat union $U_{\le T_*}$): on the punctured domain $\Omega_{\mu_0} = \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}))$, [[S2240]] and the row-submatrix Smith bound [[S0420]] + truncated Möbius inversion [[S2102]]/[[S2260]] replace $t_{\mathrm{deep}}$ by flat-supported pieces of bounded $\varpi$-adic depth $e_*(\mu_0) = e_{\mathrm{sh}} + s_{\mu_4}(\mu_0)$, and [[S0052]] gives
$$\binom{n}{k} \le \left(|L| + \sum_{j=2}^{\mu_0} \binom{|H_{\mathrm{deep}}|}{j}\right) D_k(T_*(\mu_0)) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n).$$
For $M \le n^{2+\epsilon}$ with $(2+\epsilon)\mu_0 < k$, the first term is $\le \mu_0 M^{\mu_0} (k\log_2 n + O_{k,\mu_0}(1))^k = O_{k,\mu_0}(n^{(2+\epsilon)\mu_0}(\log n)^k) = o(\binom{n}{k})$, while $h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n) \le (\frac{1}{2} + o(1))\binom{n}{k} < \binom{n}{k}$, yielding a contradiction for all large $n$. Transfer via [[S0623]] then gives [[S0023]].

## Evidence

`attacks/round30-structure/24-layer-cell-pruning.md` §5, Theorem 5.2; `attacks/round30-structure/29-referee-24-layer-protrusion.md` §2.6 (Theorem 2.5); `attacks/round31-argon/15-referee-round30-waves22-31.md` §4 (Theorem 4.1, [[S2580]]).

## History

- 2026-10-14 created in round 30 by route 24.
- 2026-10-14 refereed in round 30 by route 29 (`attacks/round30-structure/29-referee-24-layer-protrusion.md`): repaired by replacing the deprecated `S2144` with [[S2243]] and [[S2244]].
- 2026-10-22 updated in round 31 by agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md`): Description updated to cite [[S2240]], [[S2243]], [[S2244]], and [[S2580]] (general $\mu_0 \ge 1$).
```

### 4. `ledger/cards/S2161-mu4-single-flat-M-5-and-cell-closure-mu-5.md`
- **Why:** In `S2161`, `uses:` contains `S0500`, and `28-referee25-general-mu-cells.md` §1.2 proved that at $e=5$ all 30 remaining $\mathrm{GL}(5,2)$-orbits already satisfy $\epsilon_{\mathrm{univ}}(P') \le 2 \le 4$ by universal sub-ray pruning (`S2160`), so `S0500` is not even needed! Removing `S0500` from `S2161`'s `uses:` (moving it to `related:`) and appending the referee verification note makes `S2161` self-contained from `S2160`.
- **Target (`uses:` and `related:` in YAML, lines 10–13, and end of file):**
```markdown
uses: [S0100, S0420, S0500, S0710, S0741, S2100, S2101, S2160]
assumes: []
concludes: []
related: [S0131, S0425, S1908, S2107]
```
- **Replacement (lines 10–13):**
```markdown
uses: [S0100, S0420, S0710, S0741, S2100, S2101, S2160]
assumes: []
concludes: []
related: [S0131, S0425, S0500, S1908, S2107, S2220, S2221]
```
- **Append before `## History` in `S2161`:**
```markdown
### Referee Verification Note (Round 30 Route 28 / Round 31 Agent 15)
Independent verification in `attacks/round30-structure/28-referee25-general-mu-cells.md` §1.2 (`scripts/r30_28_verify_25.py`) confirmed that for all 30 remaining $\mathrm{GL}(5,2)$-orbits of rank-5 size-8 even-column-sum subsets $P' \subseteq \mathbb{F}_2^5$ at $e=5$, every $\mu_4$ lift has $\epsilon_{\mathrm{univ}}(P') \le 2 \le 4$ directly via [[S2160]] (with $3\times 3$ support-3 sub-patterns realizing $\epsilon = 2$), so the $e=5$ elimination does not require [[S0500]].
```

### 5. `ledger/cards/S2180-affine-linear-walsh-slice-coupling-law.md`
- **Why:** While the Referee Note at the bottom of `S2180` already documents the two minor clarifications in Part (2) ($2^{-k} \to \sigma^{-1}$ and $\dim U = k + d - h$), updating the unsealed `## Description` paragraph for (2) makes the proof summary match the Referee Note directly.
- **Target (`## Description`, line 40):**
```markdown
(2) Under $\tilde{\tau}_l(x,z) = \tau_l(x)\psi_l(z)(-1)^{\langle B_l x, z\rangle}\mathbf{1}_{A_l}(x)\mathbf{1}_{W_l}(z)$, for fixed $x \in A_l$ the $z$-slice is $\tau_l(x)\psi_l(z)(-1)^{\langle B_l x, z\rangle}\mathbf{1}_{W_l}(z)$, which is a stabilizer state on $\mathbb{F}_2^k$ twisted by the linear character $(-1)^{\langle B_l x, z\rangle}$. By `S0373`, $\Phi_\varphi(\psi_l(-1)^{\langle u,\cdot\rangle}\mathbf{1}_{W_l})$ is non-zero exclusively on a single affine coset $u \in u_l + U_l^\perp$, where it is a single stabilizer state on $U_l^\perp$. Pulling back under the affine-linear map $x \mapsto B_l x$ on $A_l$ yields an affine subflat $\tilde{A}_l = \{x \in A_l : B_l x \in u_l + U_l^\perp\}$ and a Clifford phase $\tau'_l$ on $\tilde{A}_l$.
```
- **Replacement:**
```markdown
(2) Under $\tilde{\tau}_l(x,z) = \tau_l(x)\psi_l(z)(-1)^{\langle B_l x, z\rangle}\mathbf{1}_{A_l}(x)\mathbf{1}_{W_l}(z)$, for fixed $x \in A_l$ the $z$-slice is $\tau_l(x)\psi_l(z)(-1)^{\langle B_l x, z\rangle}\mathbf{1}_{W_l}(z)$, which is a stabilizer state on $\mathbb{F}_2^k$ twisted by the linear character $(-1)^{\langle B_l x, z\rangle}$. Note that in the Walsh inversion identity of (2), the denominator is $\sigma = \Phi_\varphi(\mathbf{1}_{\mathbb{F}_2^k}) = \sum_{z\in S_\varphi}\varphi(z)$ from (1) (equal to $2^k$ when $\varphi = \mathbf{1}_{\mathbb{F}_2^k}$), and $\dim U = \dim\ker\Pi_{S_\varphi\cap W_l} = k - (h - d) = k + d - h$. By [[S0373]], $\Phi_\varphi(\psi_l(-1)^{\langle u,\cdot\rangle}\mathbf{1}_{W_l})$ is non-zero exclusively on a single affine coset $u \in u_l + U_l^\perp$, where it is a single stabilizer state on $U_l^\perp$. Pulling back under the affine-linear map $x \mapsto B_l x$ on $A_l$ yields an affine subflat $\tilde{A}_l = \{x \in A_l : B_l x \in u_l + U_l^\perp\}$ and a Clifford phase $\tau'_l$ on $\tilde{A}_l$.
```

### 6. `ledger/cards/S2183-norm-nonincreasing-block-twist-and-deep-atom-obstruction.md`
- **Why:** Sync the unsealed `## Description` paragraphs (1) and (2) with the Referee Note already at the bottom of `S2183` ($M = 4L+2$, $a_{\max}(V) = 2(L+1)$, multiplicity-2 atoms $N_0\times\{0\}$ and $N^m_a\times\{m\}$, and the direct $2\times 2$ Cramer minor bound $v_\varpi(\Delta) \le 2$).
- **Target (`## Description`, lines 39–41):**
```markdown
(1) Under norm-nonincreasing per-slice contraction $|o_l(x)| \le 1$, any deep piece with $v_\varpi(\gamma_l) < 0$ contributes $0$ outside $\mathrm{supp}(o_l)$. On any atom of $V$ where only one piece is supported (or at the deepest level of the chain), $c(x) = \sum_{l} \gamma_l o_l(x)$ cannot reach valuation $0$ unless at least two pieces overlap with non-vanishing $o_l(x)$, which shrinks the effective support of the chain and triggers the unit-support / rank-loss mechanism of `S0921` and `S1683`.

(2) On the deep non-flat atom $N_0 \times \{0\} \subseteq G_0 \times \{0\}$, only the two root pieces $\mathbf{1}_{G_0\times\{0\}}$ and $(-1)^{q_0}\mathbf{1}_{G_0\times\{0\}}$ are active in $V$ (provided all deeper pieces vanish on $G_0\times\{0\}$ and maintain support inside their respective levels). Thus on $N_0 \times \{0\}$, $\tilde{t}(x,z) = (\gamma_1 \hat{\tau}_1(z) + \gamma_2 \hat{\tau}_2(z)) + \sum_{l > 2 : (x,z) \in \mathrm{supp}(\tilde{\tau}_l)} \gamma_l \tilde{\tau}_l(x,z)$. If no deeper piece leaks onto $N_0\times\{0\}$, then $\tilde{t}(x,z) = \gamma_1\hat{\tau}_1(z) + \gamma_2\hat{\tau}_2(z) \in \{0,1\}$ for all $z$, which by the rank-2 classification (`S0110` / `S0425`) has $\varpi$-adic depth at most $2$, forcing $v_\varpi(\gamma_1), v_\varpi(\gamma_2) \ge -2$ and hence $v_\varpi(\gamma) \ge 0$, contradicting $e^{\min}(V,c) = 2L+2 \ge 4$.
```
- **Replacement:**
```markdown
(1) For a non-degenerate two-strand chain of length $L \ge 1$ (`S0662`, `S0663`: $M = 4L+2$ pieces and $a_{\max}(V) = 2(L+1)$), under $\mathrm{supp}(o_l) \subseteq A_l$ and norm-nonincreasing per-slice contraction $|o_l(x)| \le 1$, on the multiplicity-2 atom $N_0 \times \{0\}$ (where only the two root pieces are active and have opposite signs $+1, -1$) the triangle inequality gives $|\gamma| = |-\frac{\gamma}{2}(1 - (-1))| \le \frac{|\gamma|}{2}(|o_{0,+}(x)| + |o_{0,-}(x)|) \le |\gamma|$, forcing $|o_{0,\pm}(x)| = 1$ (`S0144`), and inductively $|o^m_{a,\pm}(x)| = 1$ on every multiplicity-2 atom $N^m_a \times \{m\}$ ($1 \le m \le L$). On the flat spine atoms $F_0\times\{0\}$ and $F^m_a\times\{m\}$ (where the two active pieces sum to $0$ in $c$), `S0144` forces $o_{0,+}(x) = -o_{0,-}(x)$, and on the leaves $E_{L+1,b}\times\{L+1\}$ (where a single piece $r_{L+1,b}$ is active) $|c(x)| = |\gamma_{L+1,b}||o_{L+1,b}(x)| \le 1$ for all $L \ge 1$ (no $L \ge k$ hypothesis is needed).

(2) On the deep non-flat atom $N_0 \times \{0\} \subseteq G_0 \times \{0\}$, when $\mathrm{supp}(o_l) \subseteq A_l$ for all $l > 2$, only the two root pieces are active, so $\tilde{t}(x,z) = \frac{\gamma}{2}(\hat{\tau}_1(z) - \hat{\tau}_2(z)) \in \{0,1\}$ for all $z \in \mathbb{F}_2^k$. If $\hat{\tau}_1$ and $\hat{\tau}_2$ are linearly dependent, $\tilde{t}(x,\cdot)$ is a scalar multiple of a single stabilizer state; if they are linearly independent, any two rows $z_1, z_2$ with non-zero $2\times 2$ determinant $\Delta \in (\mu_4\cup\{0\})\cdot(\mu_4\cup\{0\}) - (\mu_4\cup\{0\})\cdot(\mu_4\cup\{0\})$ satisfy $v_\varpi(\Delta) \le 2$, so Cramer's rule directly gives $v_\varpi(\gamma/2) \ge -v_\varpi(\Delta) \ge -2 \implies v_\varpi(\gamma) \ge 0$, and hence $\tilde{t}(x,\cdot) = \mathbf{1}_{F_x}$ is a single stabilizer indicator on $\mathbb{F}_2^k$, forcing $c(x) = \Phi_\varphi(\mathbf{1}_{F_x}) \in \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$.
```

---

## Part II: Round 31 Referee Promotion & Frontmatter Standardization for Waves 27–31 (`S2200`–`S2283`)

### II.A Wave 27 (`S2200`–`S2206`, Route 27 `27-referee23-poset-01-depth.md`)

#### 1. `ledger/cards/S2200-coordinate-free-bridge-forests.md`
- **Frontmatter patch:** Replace `referees: []` with `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]` (`status: stated` remains, as `kind: definition` cards have effective status `refereed` automatically in `build.py`).
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Audited in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1: well-posed coordinate-free definition extending [[S0920]] to general flat posets in $\mathbb{F}_2^n$ with arbitrary $\mu_4$-valued Clifford phases and arbitrary child branching.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1): well-posed definition.
```

#### 2. `ledger/cards/S2201-pinned-block-forest-decomposition.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. By tree acyclicity and child-disjointness (`S2200`(2)-(3)), each internal block $v \in V(\mathcal{T})\setminus\mathcal{L}(\mathcal{T})$ has $U_v := F_v \setminus \bigsqcup_{w\in\mathrm{Ch}(v)} A_w \ne \emptyset$ and $A_v \setminus F_v \ne \emptyset$ disjoint from all descendants, so [[S2122]] and [[S2124]] pin $v_\varpi(b_{v,\pm}) \ge -2$ and lock $b_{v,1} + b_{v,2} = 0$, $b_{v,2} = \frac{1}{2}(n_v - g_v) \in \{0, \pm 1, \pm i, \frac{\pm 1 \pm i}{2}\}$.
2. For each leaf $u \in \mathcal{L}(\mathcal{T})$ with $F_{p(u)} \supsetneq A_u$, the private cell $C_{\{u\}}$ has size $|A_u| \ge 2^{\dim A_u}$ and any non-constant Clifford phase ratio $\tau_{u,1}^{-1}\tau_{u,2}$ takes at least two distinct values in $\mu_4$ on $A_u$, so [[S2124]] pins $v_\varpi(b_{u,\pm}) \ge -2$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

#### 3. `ledger/cards/S2202-subforest-cut-ideal-rank-deficit.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. For any downward-closed order ideal $\mathcal{I} \subseteq V(\mathcal{T}) \setminus \mathcal{L}(\mathcal{T})$ with boundary $\partial\mathcal{I}$, the flat $A_u$ ($u\in\partial\mathcal{I}$) is disjoint from all $A_{u'}$ ($u'\in\partial\mathcal{I}\setminus\{u\}$) and meets $\mathcal{I}$ only inside $F_{p(u)} \supsetneq A_u$.
2. Partitioning $\mathbb{F}_2^n$ into $X_{\mathrm{out}} := \mathbb{F}_2^n \setminus \bigsqcup_{u\in\partial\mathcal{I}} A_u$ and $\{A_u\}_{u\in\partial\mathcal{I}}$: on $X_{\mathrm{out}}$, $t$ equals $t_{\mathcal{I}} - \sum_{u\in\partial\mathcal{I}} n_{p(u)}\mathbf{1}_{A_u}$, which is represented on all of $\mathbb{F}_2^n$ by $|\mathcal{I}| + |\partial\mathcal{I}|$ stabilizer states via [[S2201]]; on each $A_u$, $t|_{A_u}$ is a $0/1$ vector in $V_{\mathcal{T}_u}$ of stabilizer rank $\le M(\mathcal{T}_u)$. Summing over $u \in \partial\mathcal{I}$ yields $\chi(t) \le M_{\mathcal{T}} - (|\mathcal{I}| - |\partial\mathcal{I}|)$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

#### 4. `ledger/cards/S2203-coordinate-free-bridge-forest-log-depth.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. Applying [[S2202]] to the truncated-depth order ideal $\mathcal{I}_k = \{v \in V(\mathcal{T}) : \mathrm{depth}(v) < k\}$ ($1 \le k \le h(\mathcal{T}^*)$) forces $|\partial\mathcal{I}_k| \ge |\mathcal{I}_k|$ whenever $\chi(t) = M_{\mathcal{T}}$. Since $\partial\mathcal{I}_k = \{u \in V(\mathcal{T}) : \mathrm{depth}(u) = k\}$, $\beta_k(\mathcal{T}) \ge \sum_{j=0}^{k-1} \beta_j(\mathcal{T})$, which inductively gives $\sum_{j=0}^{h(\mathcal{T}^*)} \beta_j(\mathcal{T}) \ge 2^{h(\mathcal{T}^*)} \beta_0(\mathcal{T}) \ge 2^{h(\mathcal{T}^*)}$ and $M_{\mathcal{T}} \ge 2^{h(\mathcal{T}^*)+1}$.
2. By the depth firewall of [[S2201]](2), $t$ is a sum of depth-$\le 2$ pinned blocks, so $e^{\min}(V_{\mathcal{T}}, t)$ on the active subforest $\mathcal{T}^*$ is bounded by $2(h(\mathcal{T}^*)+1) \le 2\log_2 M_{\mathcal{T}^*} + 2$ (and $\le 2\log_2 M_{\mathcal{T}}$ when $\mathcal{T}^* = \mathcal{T}$). This establishes [[S0925]] unconditionally for all coordinate-free bridge forests.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

#### 5. `ledger/cards/S2204-two-way-cell-cycle-holonomy.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. Along any cycle $\gamma = (l_1, \dots, l_r)$ of non-empty 2-way cells $C_{e_j}$ ($e_j = \{l_j, l_{j+1}\}$), picking $x_j \in C_{e_j}$ gives $t(x_j) = b_{l_j}\tau_{l_j}(x_j) + b_{l_{j+1}}\tau_{l_{j+1}}(x_j) \in \{0,1\}$, so $b_{l_j} + \omega_j b_{l_{j+1}} = \tau_{l_j}(x_j)^{-1} t(x_j) \in R$ with $\omega_j = \tau_{l_j}(x_j)^{-1}\tau_{l_{j+1}}(x_j) \in \mu_4$.
2. Telescoping around the $r$-cycle yields $(1 - \mathrm{Hol}(\gamma)) b_{l_1} \in R$ where $\mathrm{Hol}(\gamma) = (-1)^r \prod_{j=1}^r \omega_j \in \mu_4$. Since $v_\varpi(1 - \zeta) \in \{1, 2\}$ for $\zeta \in \mu_4 \setminus \{1\}$, non-trivial holonomy pins $v_\varpi(b_{l_j}) \ge -2$ for all $j$, while trivial holonomy ($\mathrm{Hol}(\gamma)=1$) fused with $v_\varpi(b_{l_j}) \le -3$ forces $\tau_{l_{j+1}}|_{C_{e_j}} = \omega_j \tau_{l_j}|_{C_{e_j}}$ by [[S2122]](1) and $b_{l_{j+1}} = -\omega_j^{-1} b_{l_j} + r_j$ ($r_j\in R$), collapsing the deep part of $\sum_{j=1}^r b_{l_j}\phi_{l_j}$ on $\bigsqcup_{j=1}^r C_{e_j}$ to a single 1-dimensional deep mode $b_{l_1}\Psi_\gamma$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

#### 6. `ledger/cards/S2205-loopy-bridge-pseudoforest-self-pinning.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. For a root cycle $v_1 \to v_2 \to \dots \to v_r \to v_1$ ($r \ge 1$) of half-bridge blocks, each block $v_j$ has $b_{v_j,2} = -b_{v_j,1} + \delta_j$ ($\delta_j \in \frac{1}{2}R$) from its private cell $U_{v_j} \ne \emptyset$ and $2 b_{v_j,1}\tau_{v_j,1}|_{F_{v_j}} \equiv g_{v_j} \pmod{\frac{1}{2}R}$ on the bridge cell $F_{v_j} = A_{v_{j+1}} \cap \{q_{v_j}=1\}$.
2. Substituting $g_{v_j}$ into the next block's equation on $A_{v_{j+1}}\setminus F_{v_{j+1}}$ gives $b_{v_{j+1},1}\tau_{v_{j+1},1}(y_{j+1}) + b_{v_j,1}\tau_{v_j,1}(y_{j+1}) \in \frac{1}{2}R$, hence $b_{v_{j+1},1} \equiv -\omega_j^{-1} b_{v_j,1} \pmod{\frac{1}{2}R}$ with $\omega_j \in \mu_4$ and $2 b_{v_{j+1},1} \equiv -\omega_j^{-1} b_{v_j,1} \pmod{\frac{1}{2}R}$ on the cycle step. Iterating around all $r$ steps yields $(2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}}) b_{v_1,1} \in \frac{1}{2}R$; since $v_\varpi(2^r) = 2r \ge 2 > 0 = v_\varpi(\Omega_{\mathrm{cyc}})$, $2^r + (-1)^{r-1}\Omega_{\mathrm{cyc}} \in R^\times$ is a $\varpi$-adic unit, unconditionally pinning $v_\varpi(b_{v_j,\pm}) \ge -2$ and reducing every loopy bridge pseudoforest to [[S2201]]–[[S2203]].
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

#### 7. `ledger/cards/S2206-hypergraph-kernel-quotient-and-holonomy.md`
- **Frontmatter patch:** Set `status: refereed`, `priority: high`, and `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1:
1. By [[S2120]], the evaluation map $\mathcal{E} : R^M \to \bigoplus_{T : C_T\ne\emptyset} L_{B_T|_{C_T}}$ has kernel $\mathcal{K}_{\mathrm{loc}}(V) = \bigcap_{T : C_T\ne\emptyset} \ker(\pi_T)$, and $t(x) \in \{0,1\} \subseteq R$ on $C_T$ means $\pi_T(b) \in \varpi^{-e_{\mathrm{loc}}(t)} R^{|T|}$. For any $R$-module complement $R^M = \mathcal{K}_{\mathrm{loc}}(V) \oplus \mathcal{Q}$ (existing since $R/\mathcal{K}_{\mathrm{loc}}(V)$ is torsion-free over the PID $R$), $\mathcal{E}|_{\mathcal{Q}}$ is injective with top elementary divisor $d_M(\mathcal{Q})$, so decomposing $b = b_{\mathrm{ker}} + b_{\mathrm{quot}}$ with $\mathcal{E}(b_{\mathrm{ker}}) = 0$ gives $t = \sum_l b_{\mathrm{quot},l}\phi_l$ and $v_\varpi(b_{\mathrm{quot},l}) \ge -(e_{\mathrm{loc}}(t) + v_\varpi(d_M(\mathcal{Q})))$.
2. Under corank-1 overlap ($r_T \ge |T|-1$ on all active cells), every cell with $r_T = |T|$ pins its pieces to $-e_{\mathrm{loc}}(t)$ by [[S2124]], while every corank-1 cell has a 1D local kernel $z_T \in R^{|T|}$ giving a 2-variable linear relation between any two pieces after pinning the remaining $|T|-2$, reducing the quotient graph to [[S2204]].
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.1). Status set to refereed.
```

---

### II.B Wave 28 (`S2220`–`S2221`, Route 28 `28-referee25-general-mu-cells.md`)

#### 8. `ledger/cards/S2220-subflat-puncture-character-collision-theorem.md`
- **Frontmatter patch (lines 1–12):** Standardize YAML frontmatter (remove non-standard `scope: universal`, add `aliases`, `priority`, `date`, `round`, `assumes`, `concludes`, `referees`, `superseded_by`, `lean`, and set `status: refereed`):
```markdown
---
id: S2220
aliases: [S2220]
kind: theorem
title: Subflat-Puncture Character-Collision Theorem for Thin-Cell Gram Inversion
status: refereed
priority: high
date: 2026-10-15
round: attacks/round30-structure
uses: [S0100, S0423, S0424, S0710, S2100, S2101, S2164, S2165]
assumes: []
concludes: []
related: [S1908, S2108, S2221, S2260, S2262]
proofs: [attacks/round30-structure/28-referee25-general-mu-cells.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [cell-closure, thin-cells, gram-matrix, character-collision, subflat-puncture, S2108, round30]
lean:
statement_sha: b60f204e23cc3cf3
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.2:
1. By [[S2165]](1), after phase normalization the punctured Gram matrix on $C_T = F \setminus U_T$ is $G_{C_T} = 2^d I_\mu - G_{U_T}$ because distinct $\mathbb{F}_2$-linear characters are orthogonal on $F$. When $U_T = S$ is a single subflat of codimension $c \ge 1$ ($|S| = 2^{d-c}$), $M_S = W_S^\dagger W_S$ has entries $(M_S)_{l,l'} = 2^{d-c} \delta_{\chi_l|_S, \chi_{l'}|_S}$, which is block-diagonal with all-ones blocks $2^{d-c} J_{m_S(\psi)}$ on the collision classes $\mathcal{C}_\psi = \{l : \chi_l|_S = \psi\}$.
2. Under the rank-$k$ character-group closure hypothesis ($|\{\chi_l\}| = \mu = 2^k$, a subgroup $\mathcal{X} \cong \mathbb{F}_2^k$), the collision multiplicities are uniform ($m_S(\psi) \in \{0, m\}$ with $m = |\mathcal{X} \cap S^\perp|$) and the Walsh-Hadamard vectors $v_\alpha = (\alpha(\chi_l))_l$ diagonalize $G_S$ with eigenvalues $2^{k-c} m_S(\psi_\alpha)$. Crucially, in the Woodbury mode expansion $G_{C_T}^{-1} W_{C_T}^\dagger y = 2^{-\delta} \sum_\alpha \frac{2^{-k}\langle v_\alpha, W_{C_T}^\dagger y\rangle}{2^c - 2^{k-c}m_S(\psi_\alpha)} v_\alpha$, when $m_S(\psi_\alpha) = m > 0$, all $m = 2^{k-c'}$ rows in each collision class are identical on $S$ and hence on $C_T$ along that mode, factoring out $2^{k-c'}$ from $\langle v_\alpha, W_{C_T}^\dagger y\rangle$ and yielding the exact denominator $2^c - m_S(\psi_\alpha)$ and ceiling $\epsilon_T \le 2k + 2\max_l v_2(2^c - m_S(\psi_l))$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.2); frontmatter standardized. Status set to refereed.
```

#### 9. `ledger/cards/S2221-real-single-flat-M8-and-cell-closure-mu8.md`
- **Frontmatter patch (lines 1–12):** Strip `$..$` from `title:` (per `ledger/README.md`), remove `scope: universal`, add standard YAML keys, and set `status: refereed`:
```markdown
---
id: S2221
aliases: [S2221]
kind: theorem
title: Exact Real Smith Ceiling s_R(8) = 10, Real Single-Flat Bound for M = 8, and Cell-Closure Bound for mu <= 8
status: refereed
priority: high
date: 2026-10-15
round: attacks/round30-structure
uses: [S0100, S0420, S0425, S0544, S0710, S0741, S2100, S2101, S2103, S2109, S2160, S2162, S2163]
assumes: []
concludes: []
related: [S0131, S1908, S2107, S2220, S2260, S2261, S2263]
proofs: [attacks/round30-structure/28-referee25-general-mu-cells.md, scripts/r30_28_verify_25.py]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [single-flat, cell-closure, real-phases, M8, mu8, S0131, S1908, S2107, round30]
lean:
statement_sha: eda64c22e3edec89
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.2:
1. By row/column normalization of an $8\times 8$ $\{\pm 1\}$-matrix $N'$ and pulling out the factor $2$ from columns $2,\dots,8$ after subtracting column $1$, $|\det N'| = 2^7 |\det B|$ where $B$ is a $7\times 7$ $\{0,1\}$-matrix. By Williamson's theorem, the maximum determinant of a $7\times 7$ $\{0,1\}$-matrix is $32 = 2^5$, so $v_2(\det N') \le 7 + 5 = 12$ and [[S0420]] gives $v_\varpi(d_8(N')) \le 2(12 - 6) = 12$; furthermore, $v_2(\det B) = 5$ occurs only for the unique Williamson incidence matrix of $\mathrm{PG}(2,2)$ ($\det B = \pm 32$, $\det N' = \pm 2^{12}$), whose $7\times 7$ minor GCD is $4$ ($v_2(d_7(B)) \ge 1 \implies v_2(d_7(N')) \ge 2 \implies v_\varpi(d_7(N')) \ge 4$), sharpening the real Smith ceiling at $M=8$ to $s_{\mathbb{R}}(8) = 24 - (5\cdot 2 + 4) = 10$.
2. For a realizable real single-flat family of dimension $M=8$, if $e(N_{P'}) \ge 8$ on a size-8 pattern $P' \subseteq P_z$, then $\det B \in \{\pm 16, \pm 32\}$, forcing $P'$ to be an affinely independent simplex ($k=7$, so all atoms on $A$ have equal size and hence are flats, giving $a_{\max}(V)=0$ by [[S0544]]) or to have rank $k \in \{4,5,6\}$. At $k=5$ ($e=10$, $\det B = \pm 32$, 1 $\mathrm{GL}(5,2)$-orbit) and $k=4$ ($e=8$, 1 $\mathrm{GL}(4,2)$-orbit), `scripts/r30_28_verify_25.py` confirms that the full character span $P_z = \mathrm{span}_{\mathbb{F}_2}(P')$ has $\epsilon_{\mathrm{char}}(P_z) = 4 \le 6$, while at $k=6$ ($e=8$), $e \le 8$, establishing $a_{\max}(V) \le 6 = 2\lceil\log_2 8\rceil$ whenever $\mathrm{rank}(P') \ne 6$ (and $a_{\max}(V) \le 8$ unconditionally).
3. Combining (1)–(2) with [[S2101]] and [[S2163]] proves $r(V, V^{\mathrm{cell}}) \le 6 = 2\lceil\log_2\mu\rceil$ for all real bases of multiplicity $\mu \le 8$ (under $s_T \le 6$ on flat cells of dimension $8$, and $\le 8$ unconditionally) and $r(V, V^{\mathrm{acell}}) \le 2\lceil\log_2\mu\rceil$ for all $\mu_4$ bases of multiplicity $\mu \le 8$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.2); frontmatter standardized and `$` stripped from title. Status set to refereed.
```

---

### II.C Wave 29 (`S2240`–`S2244`, Route 29 `29-referee-24-layer-protrusion.md`)

#### 10. `ledger/cards/S2240-ambient_congruence_and_deep_1cell_emptiness.md`
- **Frontmatter patch (lines 1–16):** Replace non-standard YAML frontmatter with standard `ledger/README.md` keys and set `status: refereed`:
```markdown
---
id: S2240
aliases: [S2240]
kind: theorem
title: Ambient Congruence Law, Global Deep 1-Cell Emptiness Off U_{<=T_*}, and Protrusion Kraft Sum Rule
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0041, S0052, S2140]
assumes: []
concludes: []
related: [S2147, S2149, S2150, S2241, S2242, S2243, S2244, S2580]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, layer, protrusion, deep-cells, kraft-inequality, round30]
lean:
statement_sha: ad9c3dbcc72c2a3a
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3:
1. For any $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, every low flat $A_l$ ($l\in L$) misses $x$, so $t_{\mathrm{low}}(x) = 0$ and $t_{\mathrm{deep}}(x) = \mathbf{1}_{\Lambda_k}(x) - t_{\mathrm{sh}}^H(x) \in \{0,1\} - \varpi^{-e_{\mathrm{sh}}} R = \varpi^{-e_{\mathrm{sh}}} R$.
2. If $x \in C_{\{l\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ for some $l \in H_{\mathrm{deep}}$, then $t_{\mathrm{deep}}(x) = c_l\tau_l(x)$ has $v_\varpi(t_{\mathrm{deep}}(x)) = v_\varpi(c_l) \le -(e_{\mathrm{sh}}+1)$ since $\tau_l(x) \in \mu_4 \subseteq R^\times$, contradicting $t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Hence $C_{\{l\}}^{\mathrm{deep}} \subseteq U_{\le T_*}$ globally on $\mathbb{F}_2^n$.
3. By (2), every $l \in H_{\mathrm{deep}}$ has $A_l \setminus U_{\le T_*} \subseteq \bigcup_{l'\in H_{\mathrm{deep}}\setminus\{l\}} (A_l\cap A_{l'})$; when $U_{\le T_*}\cap A_l = \emptyset$, $A_l$ is covered by the proper subflats $\{A_l\cap A_{l'}\}_{l'\ne l}$, so $\sum_{l'\ne l} 2^{-\mathrm{codim}_{A_l}(A_l\cap A_{l'})} \ge 1$ and the minimum codimension is at most $\lfloor\log_2(|H_{\mathrm{deep}}|-1)\rfloor$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3); frontmatter standardized. Status set to refereed.
```

#### 11. `ledger/cards/S2241-outside_layer_2cell_phase_locking_and_colevel_dichotomy.md`
- **Frontmatter patch (lines 1–16):** Standardize YAML frontmatter and set `status: refereed`:
```markdown
---
id: S2241
aliases: [S2241]
kind: theorem
title: Outside-Layer 2-Cell Phase-Ratio Locking, Mixed-Layer Valuation Cap, and Deep 2-Cell Layer Confinement
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0041, S0047, S2140, S2240]
assumes: []
concludes: []
related: [S2122, S2242, S2243, S2244]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, layer, two-cell, phase-locking, round30]
lean:
statement_sha: e022be4903e06704
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3:
1. Under $t_{\mathrm{sh}}^H = 0$, $t_H(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \notin U_{\le T_*}$. Thus at any outside-layer point $y \in C_{\{l_1,l_2\}}^H \setminus (\Lambda_k \cup U_{\le T_*})$, $c_{l_1}\tau_{l_1}(y) + c_{l_2}\tau_{l_2}(y) = 0$, which forces $c_{l_2} = -\bar{\zeta}_{12} c_{l_1}$ with $\zeta_{12} = \bar{\tau}_{l_1}(y)\tau_{l_2}(y) \in \mu_4$ constant on $C_{\{l_1,l_2\}}^H \setminus (\Lambda_k \cup U_{\le T_*})$.
2. If in addition there exists $x \in (C_{\{l_1,l_2\}}^H \cap \Lambda_k) \setminus U_{\le T_*}$, then $1 = c_{l_1}\tau_{l_1}(x)(1 - \bar{\zeta}_{12}\omega(x))$ with $\omega(x) = \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \mu_4 \setminus \{\zeta_{12}\}$; since $1 - \bar{\zeta}_{12}\omega(x) \in \{2, \pm 1 \pm i\}$ has $\varpi$-adic valuation $2$ or $1$, $v_\varpi(c_{l_1}) = v_\varpi(c_{l_2}) \in \{-2, -1\}$.
3. Contrapositively, if $v_\varpi(c_{l_1}) \le -3$ or $v_\varpi(c_{l_2}) \le -3$, then $C_{\{l_1,l_2\}}^H \setminus U_{\le T_*}$ cannot meet both $\Lambda_k$ and $\mathbb{F}_2^n \setminus \Lambda_k$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3); frontmatter standardized. Status set to refereed.
```

#### 12. `ledger/cards/S2242-deep_2cell_single_atom_confinement_and_3overlap_forcing.md`
- **Frontmatter patch (lines 1–16):** Standardize YAML frontmatter and set `status: refereed`:
```markdown
---
id: S2242
aliases: [S2242]
kind: theorem
title: Deep 2-Cell Co-Level Locking, Single-Atom Confinement, and 3-Overlap Hyperplane/Quadric Forcing
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0041, S2240, S2241]
assumes: []
concludes: []
related: [S2122, S2243, S2244]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, deep-cells, atom-confinement, overlap-forcing, round30]
lean:
statement_sha: 1bc694a4483a71a7
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3:
1. By [[S2240]](1), $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}$. Since $e_1, e_2 \ge e_{\mathrm{sh}}+1$, ultrametricity forces $e_1 = e_2$ whenever the punctured 2-cell is non-empty.
2. When $e_1 = e_2 \ge e_{\mathrm{sh}}+3$, multiplying by $\varpi^{e_1}\bar{\tau}_{l_1}$ at $x_0, x \in C_{\{l_1,l_2\}}^{\mathrm{deep}}\setminus U_{\le T_*}$ gives $u_1 + u_2\zeta_{12} \in \varpi^3 R$ and $u_1 + u_2\omega(x) \in \varpi^3 R$, hence $u_2(\omega(x)-\zeta_{12}) \in \varpi^3 R$. Since $u_2 \in R^\times$ and any non-zero difference of two elements of $\mu_4$ has $\varpi$-adic valuation $1$ or $2 < 3$, $\omega(x) = \zeta_{12}$ on the entire punctured 2-cell.
3. Because 1-cells are empty off $U_{\le T_*}$ by [[S2240]](2), every point of $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12})$ outside $U_{\le T_*}$ must lie in $\mathrm{Ov}_3(H_{\mathrm{deep}})$, forcing the odd-parity affine hyperplane $H_{12}^{\mathrm{odd}}$ (when $\lambda_{l_1}\not\equiv\lambda_{l_2}\pmod 2$) or the mismatched quadric level set (when $\lambda_{l_1}\equiv\lambda_{l_2}\pmod 2$ and $q_{l_1}-q_{l_2}$ is non-constant) into $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3); frontmatter standardized. Status set to refereed.
```

#### 13. `ledger/cards/S2243-unconditional_2adic_pair_web_reduction_mu2.md`
- **Frontmatter patch (lines 1–16):** Standardize YAML frontmatter and set `status: refereed`:
```markdown
---
id: S2243
aliases: [S2243]
kind: theorem
title: Unconditional Exact 2-Adic Pair-Web Reduction at mu_0 = 2 Off U_{<=T_*} U Ov_3(H_deep)
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0041, S0420, S0425, S2122, S2240]
assumes: []
concludes: []
related: [S2144, S2148, S2149, S2150, S2241, S2242, S2244, S2580]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, pair-web, cell-pruning, unconditional, round30]
lean:
statement_sha: 6b65e6d745f0eb99
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3:
1. By [[S2240]](2), $|T_{\mathrm{deep}}(x)| \ne 1$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$, so on $\Omega_2 := \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}}))$ every point has $|T_{\mathrm{deep}}(x)| \in \{0, 2\}$. Consequently, the pairwise intersection flats $\{A_{l_1}\cap A_{l_2}\}_{\{l_1,l_2\}\in\binom{H_{\mathrm{deep}}}{2}}$ are pairwise disjoint on $\Omega_2$ and their indicators partition $\mathrm{supp}(t_{\mathrm{deep}}) \cap \Omega_2$ with no cell-boundary correction required.
2. On each pair cell $C_P^{\mathrm{deep}}\setminus U_{\le T_*} = A_P \cap \Omega_2$ ($P = \{l_1,l_2\}$), $g_P(x) = c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) \in \varpi^{-2} R$ by [[S2240]](1) at $e_{\mathrm{sh}}=2$. By the row-submatrix Smith bound [[S0420]] / [[S0425]] at $M=2$ (where $2\times 2$ minors in $\mu_4$ have $\varpi$-adic valuation $\le 2$, so scaling by $\varpi^{-2}$ gives valuation $\ge -4$), there exist $\tilde{c}_{P,1}, \tilde{c}_{P,2} \in \varpi^{-4} R$ such that $\tilde{g}_P = \tilde{c}_{P,1}\tau_{l_1}|_{A_P} + \tilde{c}_{P,2}\tau_{l_2}|_{A_P}$ agrees identically with $g_P$ on $A_P \cap \Omega_2$ (note: $\tilde{c}_{P,0} = 0$ suffices directly).
3. Summing over $H_{\mathrm{sh}}$ and $P \in \binom{H_{\mathrm{deep}}}{2}$ yields a web $\widetilde{G}_H$ of $\varpi$-adic depth $\le 4$ supported on true affine flats that equals $\mathbf{1}_{\Lambda_k}(x)$ at every $x \in \Omega_2$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3); frontmatter standardized. Status set to refereed.
```

#### 14. `ledger/cards/S2244-unconditional_repair_s2148_s2150_pair_slicing.md`
- **Frontmatter patch (lines 1–16):** Standardize YAML frontmatter and set `status: refereed`:
```markdown
---
id: S2244
aliases: [S2244]
kind: theorem
title: Unconditional Repair of S2148 and S2150 via Pair-Web Slicing at mu_0 = 2
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0041, S0052, S0425, S2240, S2243]
assumes: []
concludes: []
related: [S2144, S2148, S2149, S2150, S2580]
proofs: [attacks/round30-structure/29-referee-24-layer-protrusion.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [Dicke, 2-adic, pair-slicing, super-quadratic, S2149, S2150, round30]
lean:
statement_sha: 3440dc39bf966052
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3:
1. Partitioning the pair flats $\{A_P\}_{P\in\binom{H_{\mathrm{deep}}}{2}}$ of $\widetilde{G}_H$ ([[S2243]]) into $\dim A_P \le T_*$ and $\dim A_P > T_*$, absorbing the $\le T_*$ pair flats into $U_{\le T_*}^{\mathrm{pair}}$ adds at most $\binom{|H_{\mathrm{deep}}|}{2} D_k(T_*)$ layer points, while every remaining piece in $\widetilde{G}_H^{>T_*}$ has $\dim A > T_*$ and $\varpi$-adic depth $\le 4$.
2. Applying [[S0052]] (and its general-$k$ form [[S0620]]) to $\widetilde{G}_H^{>T_*}$ off $U_{\le T_*}^{\mathrm{pair}} \cup E_{\mathrm{ov}}$ eliminates all flats of dimension $> T_* = a_N + \lceil 7k/2\rceil$ and yields $\binom{n}{k} \le (M + \binom{|H_{\mathrm{deep}}|}{2}) D_k(T_*) + h_{E_{\mathrm{ov}}}(k) + D_{k-1}(n)$ unconditionally.
3. Referee clarification on $a_N$: in [[S0052]] and [[S0620]], the isolating-product degree is $a_N = \lceil\log_2\binom{n}{k}\rceil \le k\log_2 n + 1$ (or when restricted to the union of active flats, $\le \lceil\log_2((M+\binom{M}{2})2^n)\rceil$); for fixed $k$ and $M = \Omega(n)$ (by the Peleg–Shpilka–Volk linear lower bound), $a_N \le k\log_2 n + 1 = O_k(\log M)$, so at $k=5$ one has $T_* = O(\log n) = O(\log M)$ and $D_5(T_*) = O(\log^5 n) = O(\log^5 M)$, giving $(M+\binom{M}{2})D_5(T_*) = O(n^{4+2\epsilon}\log^5 n) = o(\binom{n}{5})$ for $M \le n^{2+\epsilon}$ ($\epsilon < 1/2$). For general $\mu_0 \ge 1$, see [[S2580]].
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.3); frontmatter standardized. Status set to refereed.
```

---

### II.D Wave 30 (`S2260`–`S2263`, Route 30 `30-referee22-acell-pipeline.md`)

#### 15. `ledger/cards/S2260-truncated-affine-phase-cell-closure-and-deep-web-pruning.md`
- **Frontmatter patch:** Set `status: refereed`, `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`, and add `S2221, S2580` to `related:`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4:
1. On any cell $C_T(W)$ ($1 \le |T| \le \mu$), the affine-phase sub-cells $C_{T,a}(W) = \{x\in C_T(W) : (\lambda_l(x)\bmod 2)_{l\in T} = a\}$ are indexed by the image of the affine map $x \mapsto (\lambda_l(x)\bmod 2)_{l\in T}$ on $A_T$, which has size $2^{r_\lambda(T)} \le 2^{|T|}$ (and $\le 2^{|T|-1}$ after factoring out $\tau_{l_1}$).
2. Because $x \notin A_l$ for all $l \in W \setminus T$ whenever $x \in C_T(W)$ and $|T_W(x)| \le \mu$ outside $\mathrm{Ov}_{\mu+1}(W)$, the truncated Möbius identity $\mathbf{1}_{C_{T,a}(W)}(x) = \sum_{T\subseteq S\subseteq W,\, |S|\le\mu} (-1)^{|S\setminus T|} \mathbf{1}_{A_{S,\pi_S(a)}}(x)$ holds identically on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu+1}(W)$, and the upward induction of [[S2163]] over $|T| = 1,\dots,\mu$ terminates at $|T| = \mu$ with exponent $\bar{e}_{\mathrm{acell}}(\mu) \le s_{\mathbb{R}}(\mu) = 2\lceil\log_2\mu\rceil$ for all $1 \le \mu \le 7$ (and $s_{\mathbb{R}}(8) = 10$ at $\mu=8$ by [[S2221]]).
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4). Status set to refereed.
```

#### 16. `ledger/cards/S2261-strict-mu6-log-ceiling-and-tensor-product-enlargement.md`
- **Frontmatter patch:** Set `status: refereed`, `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`, and add `S2221` to `related:`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4:
1. By [[S0425]] ($s_{\mathbb{R}}(m) \le 4$ for $m \le 5$) and [[S2162]] (for every realizable real single-flat family of dimension $M=6$, $a_{\max}(V^{\mathbb{R}}) \le 4$ because all rank-6 patterns have flat atoms by [[S0544]] and all rank-$\le 5$ patterns have $\epsilon_{\mathrm{char}}(P_z) \le 4$), every flat cell $C_{T,a} = A_{T,a}$ with $|T|=6$ has $a_{\max}(V_{T,a}^{\mathbb{R}}) \le 4$ and every non-flat cell $C_{T,a} \subsetneq A_{T,a}$ with $|T|=6$ has at least one proper subflat puncture, so its restricted real dimension is $d_{T,a} \le 5$ and its local Smith exponent is $\le s_{\mathbb{R}}(5) = 4$ by [[S2163]]. Thus $r(V, V^{\mathrm{acell}}) \le 4 < 2\log_2 6$ at $\mu = 6$.
2. Applying [[S1901]] and [[S1903]] to tensor products $V = \bigotimes_{j=1}^r V_j$ with $\mu(B_j) \le \mu_0$ gives $r(V, \bigotimes_j V_j^{\mathrm{acell}}) \le \sum_j r(V_j, V_j^{\mathrm{acell}}) \le C_0(\mu_0)\log_2\mu(B)$ with $C_0(\mu_0) = 2$ for all $\mu_0 \le 6$ (since $4 < 2\log_2 6$ at $\mu_j = 6$) and $C_0(7) = 6/\log_2 7 \approx 2.137$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4). Status set to refereed.
```

#### 17. `ledger/cards/S2262-truncated-isotropic-coset-and-atom-closures.md`
- **Frontmatter patch:** Set `status: refereed`, `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`, and add `S2220, S2221` to `related:`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4:
1. On each affine-phase sub-cell $A_{T,a}$, polarizing the quadratic differences $q_l - q_{l_1}$ yields a subspace $\mathcal{B}_{T,a}$ of dimension $d_B(T,a) \le \min(|T|-1, \binom{\dim A_{T,a}}{2})$ and a maximal isotropic subspace $W_{T,a} \subseteq A_{T,a}$ of codimension $c_{\mathrm{iso}}(T,a) \le d_B(T,a)$ on whose cosets every $q_l - q_{l_1}$ is affine-linear (`S2164`). Since the cosets $\{F_{\alpha,b}\}$ of $W_{T,a}$ partition $A_{T,a}$, the truncated Möbius identity on $\mathbb{F}_2^n \setminus \mathrm{Ov}_{\mu+1}(W)$ distributes over the coset partition and reduces every local family on $F_{\alpha,b}$ to full-character-image real characters, where [[S0424]] and [[S2165]] bound the exponent by $\bar{e}_{\mathrm{icell}}(\mu) = 2\lceil\log_2\mu\rceil$ for $\mu \le 7$ and $2\lceil\log_2\mu\rceil + 2$ for $\mu \ge 8$.
2. Splitting further along the $\le 2^{|T|-1}$ linear character level sets on each $F_{\alpha,b}$ makes all phase ratios constant on each atom $E_{\alpha,b,u}$, giving relative exponent $0$ at dimension $\le \sum_{j=1}^\mu 2^{2j-1}\binom{|W|}{j}$; alternatively, replacing each quadratic difference by $\frac{1}{2}((1 + (-1)^{\Delta q_l}) + (1 - (-1)^{\Delta q_l}))$ gives the functorial $4^\mu$-sized half-sum closure $V_\mu^{\mathrm{hsum}}(W)$ of [[S1902]] at exponent $2\mu$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4). Status set to refereed.
```

#### 18. `ledger/cards/S2263-unified-acell-layer-and-tower-multiplicity-bounds.md`
- **Frontmatter patch:** Set `status: refereed`, `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`, and add `S2221, S2580` to `related:`.
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4:
1. Combining [[S2260]] and [[S2262]] with [[S1620]] gives the unified layer inequality $((n-k+1)/(k(\log_2 n + (\bar{e}_\star(\mu)+5)/2)))^k \le M + |H_\mu| + \dim V_\mu^\star(W)$, removing the $(n+1)^{2\mu}$ Dickson factor of [[S1643]].
2. Under [[S1906]] on $t_{m,r} = \bigotimes_{j=1}^m 2\mathbf{1}_{Q_j}$, if a basis $B$ of size $M \le r^C$ has multiplicity $\mu$, then $V^{\mathrm{acell}}$ has dimension $\le \mu 2^\mu M^{\mu+1}$ and represents $\varpi^{r(V,V^{\mathrm{acell}})} t_{m,r}$ over $R$, so [[S1906]] forces $(cr)^{m - \lfloor r(V,V^{\mathrm{acell}})/2\rfloor} \le \mu 2^\mu r^{C(\mu+1)}$. For large $r$, this requires $\lfloor r(V,V^{\mathrm{acell}})/2\rfloor \ge m$; since [[S2261]] proves $r(V,V^{\mathrm{acell}}) \le 4$ for all $\mu \le 6$ and [[S2163]] proves $r(V,V^{\mathrm{acell}}) \le 6$ for $\mu = 7$, $m=3$ forces $\mu \ge 7$ and $m=4$ forces $\mu \ge 8$ (and $\mu \ge 9$ whenever the real flat cells of dimension $8$ satisfy $s_T \le 6$ by [[S2221]]).
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.4). Status set to refereed.
```

---

### II.E Wave 31 (`S2280`–`S2283`, Route 31 `31-referee26-off-support-lifts.md`)

**Important YAML Fix on all four cards `S2280`–`S2283`:** Each card currently has two `statement_sha:` lines in its frontmatter (an empty `statement_sha:` on line 19 followed by `statement_sha: <hex>` on line 20). Remove the duplicate empty line 19 in all four cards!

#### 19. `ledger/cards/S2280-universal-mod-varpi-valuation-tower-cascade.md`
- **Frontmatter patch (lines 1–21):** Remove duplicate `statement_sha:`, set `status: refereed`, and set `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`:
```markdown
---
id: S2280
aliases: [S2280]
kind: theorem
title: 2-adic valuation-tower mod-varpi indicator cascade for lifts of deep two-strand chain vectors
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S2180]
assumes: []
concludes: []
related: [S1322, S1330, S1546, S1681, S1682, S1683, S1684, S2181, S2182, S2183, S2281, S2282, S2283]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md, scripts/r30_31_verify_26.py]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [chain, contraction, lift, 0/1-target, walsh-slice, 2-adic-cascade, round30]
lean:
statement_sha: b63560b27858fa18
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5:
1. By [[S0373]], for any stabilizer functional $\Phi_\varphi$ and any $x \in \mathbb{F}_2^n$, $o_l(x) = \Phi_\varphi(\tilde{\tau}_l(x,\cdot))$ is either $0$ or of the form $\zeta_l(x)\varpi^{s_l(x)}$ with $\zeta_l(x) \in \mu_4$ and $s_l(x) \in \mathbb{Z}_{\ge 0}$. By [[S1541]], $s_l(x) = 0$ on $\mathrm{supp}(o_l)$ for every lossless lift in $V$, and $\zeta \equiv 1 \pmod\varpi$ for every $\zeta \in \mu_4$, yielding the universal identity $o_l(x) \equiv \mathbf{1}_{\mathrm{supp}(o_l)}(x) \pmod\varpi$.
2. Multiplying $\sum_l \gamma_l o_l(x) = c(x) \in R$ by $\varpi^{2L+2}$ and reducing modulo $\varpi^2$: since $\gamma_0 = -\gamma_1 = \gamma/2$ has $v_\varpi(\gamma_0) = -(2L+2)$ while all pieces at level $j \ge 1$ have $v_\varpi(\gamma^j_{a,\pm}) \ge -2L$, all level-$\ge 1$ terms vanish modulo $\varpi^2$, leaving $u_0(o_{0,+}(x) - o_{0,-}(x)) \equiv 0 \pmod{\varpi^2}$, so $\mathbf{1}_{S_{0,+}}(x) = \mathbf{1}_{S_{0,-}}(x)$ on $\mathbb{F}_2^n$.
3. Inductively at level $j \in \{1,\dots,L\}$: once $o_{j',+} - o_{j',-}$ is supported on $G_0\times\{j'\}$ for all $j' < j$, multiplying $\sum_l \gamma_l o_l(x) = c(x)$ by $\varpi^{2(L+1-j)}$ on $\mathbb{F}_2^n \setminus (G_0 \times \{0,\dots,j-1\})$ kills all terms at levels $> j$ modulo $\varpi$, while all terms at levels $< j$ vanish outside $G_0\times\{0,\dots,j-1\}$, collapsing the equation modulo $\varpi$ to $\sum_{a=1}^{2^{j-1}} (\mathbf{1}_{S^j_{a,+}}(x) + \mathbf{1}_{S^j_{a,-}}(x)) \equiv 0 \pmod 2$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5); duplicate `statement_sha:` line removed. Status set to refereed.
```

#### 20. `ledger/cards/S2281-direction-space-decoupling-and-support-back-propagation.md`
- **Frontmatter patch (lines 1–21):** Remove duplicate `statement_sha:`, set `status: refereed`, and set `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`:
```markdown
---
id: S2281
aliases: [S2281]
kind: theorem
title: direction-space decoupling and gear-train support back-propagation for two-strand chain lifts
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S2180, S2280]
assumes: []
concludes: []
related: [S1322, S1330, S1546, S2183, S2282, S2283]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [chain, contraction, lift, direction-space, support-locking, round30]
lean:
statement_sha: 19c1bd0cf488b471
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5:
1. By [[S2180]], each support flat $S_l = \mathrm{supp}(o_l) = \{x\in\mathbb{F}_2^n : L_l(x) \in u_l + U_l^\perp\}$ has direction space $D(S_l) = D(A_l)$ whenever $k_0(z) = 0$ (since $L_l(x,t) = \ell_l(x) \bmod 2$ depends only on the block coordinate $x \in G_0$ and not on the level coordinate $t$).
2. At level $j=1$, the two strands have distinct direction spaces $D^1_1 = H_1 \times \{0\} \ne H_2 \times \{0\} = D^1_2$ (`S0662`). If $S^1_{a,+} \ne S^1_{a,-}$ for both $a=1,2$, the symmetric differences $S^1_{a,+}\triangle S^1_{a,-}$ are unions of cosets of $D^1_a$, which cannot be equal because $D^1_1 \ne D^1_2$; thus $S^1_{a,+} = S^1_{a,-}$ for $a=1,2$, and inductively $S^j_{a,+} = S^j_{a,-}$ for all $1 \le j \le L$ and $a \in \{1,2\}$.
3.On $S^j_a$, $\frac{\gamma^j_a}{2}(o^j_{a,+}(x) - o^j_{a,-}(x))$ takes values in $\{0, -\gamma^j_a\mu_4, -\frac{\gamma^j_a}{\varpi}\mu_4\}$ of valuation $\le -(2(L+1-j)-1)$, which cannot be cancelled outside $G_0\times\{0,\dots,j\}$ by shallower pieces (valuation $\ge -2(L-j)$). Hence $o^j_{a,+} = o^j_{a,-}$ outside $A^j_a$. Finally, the chain step equation $r^j_{a,+} + r^j_{a,-} = 2\mathbf{1}_{E^j_a\times\{j\}} = r^{j+1}_{a,+} - r^{j+1}_{a,-} + 2\mathbf{1}_{F^{j+1}_a\times\{j+1\}}$ forces $\mathrm{supp}(o^j_{a,\pm}) = A^j_a$ at every level $0 \le j \le L+1$ by upward back-propagation from the leaves.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5); duplicate `statement_sha:` line removed. Status set to refereed.
```

#### 21. `ledger/cards/S2282-elimination-of-root-level-shifts-and-deep-atom-fiber-law.md`
- **Frontmatter patch (lines 1–21):** Remove duplicate `statement_sha:`, set `status: refereed`, and set `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`:
```markdown
---
id: S2282
aliases: [S2282]
kind: theorem
title: elimination of root level shifts and unconditional single-stabilizer fiber law on deep chain atoms
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0662, S0663, S1320, S1540, S1541, S1680, S2180, S2183, S2280, S2281]
assumes: []
concludes: []
related: [S1322, S1330, S1546, S2283]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [chain, contraction, lift, level-shift, deep-atom, fiber-law, round30]
lean:
statement_sha: debfbd467df008f3
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5:
1. If $S_{0,+} = S_{0,-} = \emptyset$, then $o_{0,\pm} \equiv 0$, so $c \in \mathrm{span}(B\setminus\{r_{0,\pm}\})$ has exchange depth $\le 2L$ by [[S0663]], contradicting $e^{\min}(V,c) = 2L+2$. Thus $S_{0,+} = S_{0,-}$ is a non-empty flat of dimension $\dim G_0$.
2. If $k_0(z) \ne 0$, the shifted root non-flat atom $\tilde{N}_{0,z} \subseteq S_{0,+}$ has cardinality $\frac{1}{2}(2^{d_0} - 2^{d_0-1}) = 2^{d_0-2}$ (for a bent root quadratic $q_0$ of rank $2r = d_0 \ge 2$). Each deeper piece at level $j \ge 1$ has support flat of dimension $d_0 - j$, and when $k_0(z) \ne 0$ the level-0 projection of the level-1 supports lies inside a proper subflat of $G_0$ (specifically $H_a$ of codimension $1$), which meets $\tilde{N}_{0,z}$ in at most $\frac{1}{2}|H_a| = 2^{d_0-2}$ points only if $H_a \subseteq \tilde{N}_{0,z}$—impossible because $\tilde{N}_{0,z}$ is non-flat and contains no codimension-1 flat $H_a$ when $d_0 \ge 4$ (and on the level-$t$ slices outside $S_V = \bigsqcup_{m=0}^{L+1} G_0\times\{m\}$ where $c(x,t) = 0$, the valuation cascade of [[S2280]]–[[S2281]] applies verbatim to $\tilde{N}_{0,z} \setminus S_V \ne \emptyset$). At any point $(x,t) \in \tilde{N}_{0,z} \setminus S_V$ not covered by deeper supports, $0 = c(x,t) = \frac{\gamma}{2}(o_{0,+}(x,t) - o_{0,-}(x,t))$ with $o_{0,+}(x,t) = -o_{0,-}(x,t) \in \mu_4$, forcing $\gamma = 0$, a contradiction.
3. Hence $k_0(z) = 0$, so [[S2281]] gives $\mathrm{supp}(o_l) = A_l$ for all $l$, and [[S2183]](2) applies on $N_0\times\{0\}$ and inductively on every $N^j_a\times\{j\}$, forcing $\tilde{t}(x,\cdot) = \mathbf{1}_{F_x}$ and $c(x) \in \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$.
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5); duplicate `statement_sha:` line removed. Status set to refereed.
```

#### 22. `ledger/cards/S2283-unconditional-lossiness-of-deep-two-strand-lifts.md`
- **Frontmatter patch (lines 1–21):** Remove duplicate `statement_sha:`, set `status: refereed`, and set `referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]`:
```markdown
---
id: S2283
aliases: [S2283]
kind: theorem
title: unconditional lossiness of k-ancilla lifts of deep two-strand chain targets with non-single-stabilizer complement atoms
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0381, S0662, S0663, S0921, S1320, S1540, S1541, S1680, S2180, S2183, S2280, S2281, S2282]
assumes: []
concludes: []
related: [S1322, S1330, S1546, S1681, S1683, S1684]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md, scripts/r30_31_verify_26.py]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by:
tags: [chain, contraction, lift, lossiness, S1322, S1546, round30]
lean:
statement_sha: 5c00201f3775c1d8
---
```
- **Append before `## History`:**
```markdown
### Referee Verification (Round 31)
Verified Correct in `attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5:
1. Immediate consequence of [[S2282]](3): any lossless $k$-ancilla lift $\tilde{t} \in V \otimes \mathbb{Q}(i)^{2^k}$ must satisfy $c|_{N_0\times\{0\}} = \gamma \in \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$ and $c|_{N^j_a\times\{j\}} = n^j_a \in \{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$, so whenever any atom value lies outside $\{0\} \cup \mu_4\varpi^{\{0,\dots,2k\}}$ (which holds for all generic [[S0381]] full-depth targets, where $V$ is the unique rank-attaining span of $c$), $\chi(\tilde{t}) \ge \chi(c) + 1 = M + 1$.
2. When $\gamma, n^j_a \in \mu_4$, the rescaled target in $V$ is unit-supported on its atoms and thus has $\chi(c) \le M - 1$ by [[S0921]] / [[S1683]].
```
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §2.5); duplicate `statement_sha:` line removed. Status set to refereed.
```

---

## Part III: Two Bottleneck Ancestor Promotions (`S0303`, `S0354`, `S0500`) That Upgrade the Entire Wave 22–31 Subgraph to `effective: refereed`

As documented in `attacks/round31-argon/15-referee-round30-waves22-31.md` §3, `ledger/INDEX.md` currently shows `effective: proved` on 45 cards in `S2100`–`S2283` solely because two older ancestor cards (`S0303` and `S0500`) have `status: proved` (`referees: []`). Both proofs were already verified in earlier referee reports and re-verified line-by-line in Round 31:

### 1. `ledger/cards/S0303-polynomial-transfer-fixed-layer.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round29-depth/09-referee-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §5, §6) and round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §3.2): for $m \ge 4$, setting $n = \lfloor m/4\rfloor + 1 > m/4$ gives $4n - 4 \le m$, and applying the Lean-verified transfer [[S0302]] ($\chi(D^n_k) \le \chi(T^{\otimes(4n-4)})$) together with one-qubit $\langle 0|$ projection monotonicity $\chi(T^{\otimes(4n-4)}) \le \chi(T^{\otimes m})$ yields $\chi(T^{\otimes m}) \ge \chi(D^n_k) = \Omega((m/4)^\alpha) = \Omega(m^\alpha)$. Status set to refereed.
```

### 2. `ledger/cards/S0354-exact-D5-superquadratic-implies-goal.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round29-depth/09-referee-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §3.2): special case $k=5$, $\alpha=2+\epsilon$ of [[S0303]] and [[S0623]]. Status set to refereed.
```

### 3. `ledger/cards/S0500-atom-count-corrected.md`
- **Frontmatter patch:** Set `status: refereed` and `referees: [attacks/round29-depth/17-referee-r28-01.md, attacks/round31-argon/15-referee-round30-waves22-31.md]`.
- **Append to `## History`:**
```markdown
- 2026-10-22 refereed Correct by round 29 route 17 (`attacks/round29-depth/17-referee-r28-01.md` §2) and round 31 agent 15 (`attacks/round31-argon/15-referee-round30-waves22-31.md` §3.2): (a) $M$ linearly independent pieces inside the $M$-dimensional space $\rho\cdot\mathbb{Q}(i)^{\mathcal{A}}$ span $\rho\cdot\mathbb{Q}(i)^{\mathcal{A}}$, and since $|\rho(x)| = 1$ on $\bigcup_s A_s$, $L_V = V \cap R^{2^n} = \rho R^{\mathcal{A}}$; (b) any stabilizer state in $V$ has flat support $F$ (a union of atoms) and takes values in $c\mu_4$ on $F$, so it is $c\rho\phi\mathbf{1}_F$ with $\phi$ atom-constant and $\mu_4$-valued such that $\rho\phi|_F$ is a Clifford phase; (c) on a single atom $a \subseteq A_s$ that is a flat, $\rho|_a$ is a $\mu_4$-multiple of $\tau_s|_a$, which is a Clifford phase on the flat $a$; (d) $L_B = \rho N R^B \subseteq \rho R^{\mathcal{A}} = L_V$, so $L_V/L_B \cong R^{\mathcal{A}}/N R^B$ and $a_{\max}(V) = \exp(L_V/L_S(V)) \le \exp(L_V/L_B) = v_\varpi(d_M(N))$, with equality when $L_S(V) = L_B$ (lattice-rigidity [[S0120]]). Status set to refereed.
```
