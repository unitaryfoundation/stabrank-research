# Round 62, Referee 18 Report: Independent Audit of Line 14 (`S40920`–`S40927`)

**Referee:** Referee 18 (Round 62, assigned ID block `S41080`–`S41119`)  
**Target:** `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` and `cards-14/S40920`–`S40927`  
**Status:** DONE.

## Headline Verdict: **ALL FOUR MAJOR CLAIMS STAND.**

After complete independent re-derivation from scratch and adversarial edge-case testing across all 8 proposed cards (`S40920`–`S40927`), **6 are Correct** and **2 are Correct with fixes** (0 **Gap**, 0 **Wrong**):
1. **Unconditional Mod-$r$ Vector-Valued Point-Rank (`S40920`) is 100% AIRTIGHT.** All three clauses — elementary $M \ge (\chi(\Psi)-r)+\lceil d/2\rceil$, `S37384`-driven $r+M \ge d^{4/3} 2^{-C\sqrt{\log_2(2d)}}$, and the `S39720`+`S4394`(A) dimension-gap/small-$r$ quadratic bound — hold verbatim across all edge cases ($d \in \{0,1,2,3\}$, $n_R = 0$, $r = 0$, non-integer $D_r$, $t_0 \ge w$, duplicates, zero coefficients).
2. **Pure-$R$ Frame Averaging, Full-Support-Preserving Schmidt Expansion, and Average-Schmidt-Rank Shell-$E_\infty$ (`S40921` → `S40922`) are 100% SOUND.** Line 14's audit catch on Referee 11 §3(1)'s non-stabilizer contraction is genuine, and the exact fix (pure-$R$ `S39720` + commuting logical-$\bar X$ orthonormal basis of $\mathcal C_t^R$ preserving $\mathrm{supp}(|\lambda_b\rangle_F) = \pi_F(\mathrm{supp}\,t)$ identically + $\bar S^{-3/5}$ Shell-$E_\infty$) checks out completely.
3. **Multi-Block Robust Shell-$E_\infty$ (`S40923` → `S40924`) is a GENUINE MAJOR BREAKTHROUGH — shattering $m^2$ up to $m^{4-\delta}/\log m$ for product towers and up to $m^{8/3-o(1)}$ (and $m^{28/9-o(1)} > m^3$ when fed refereed Wave 1 `S40447` — recorded in new card `S41082`!) on a SINGLE bipartite cut.** `S40923` is 100% airtight for all $J \ge 1, m \ge 16J, g \ge \max(4, J^2 m^{-J/(J+1)})$. In `S40924`, two Statement boundary bugs (large-$\delta$ negative $t$ in (b); $\theta = 1$ wording) and two proof slips (a sign error in (a.2)'s exponent difference and an over-compressed $w > d$ line in (c)) were caught and repaired in **`S41080`**.
4. **Barriers, Calibrated `Conj MVPR(\alpha)`, and General Entangled Reduction (`S40925`–`S40927`) stand at their core — with ONE genuine Statement defect in `S40925`(c) caught and repaired in `S41081`.** Putting all remaining terms at $\dim P_t = a - 1$ with no bridge term above $D^*$ **violates** `S40689` at the last term $d_{(q)} \le D^*$ in the exact layer-2 regime cited ($K = m^{6/5}, D^* \approx \frac12 m^{4/5}$); adding **one bridge term** at $D^* + 1$ completely repairs `S40925`(c) for all $a \ge 4, K \ge a, 0 \le D^* \le a - 2$. `S40926` passes a full adversarial restatement check, and `S40927` is 100% exact.

---

## 0 Inputs Checked & Protocol Compliance

- Read `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/OBJECTS.md`, `ledger/objects/object-S0039.md`, `ledger/objects/object-S39400.md`, Line 14's full report `14-entangled-shell-E-infinity.md`, and all 8 proposed cards `cards-14/S40920`–`S40927`.
- Read all cited Round 62 & Referee files: `11-referee-08.md`, `04-referee-02.md` (verdicts), `cards-08/S40680`, `S40681`, `S40682`, `S40683`, `S40689`, `cards-03/S40484`, `cards-02/S40447`, `cards-04/S40522`, `cards-11/S40800`, `S40803`.
- Read all cited ledger cards: `S0001`, `S0004`, `S0023`, `S0030`, `S0040`, `S0314`, `S0622`, `S2300`, `S2306`, `S2321`, `S3796`, `S4271`, `S4394`, `S33590`, `S33862`, `S36660`, `S36780`, `S36820`, `S37381`, `S37382`, `S37383`, `S37384`, `S37385`, `S38018`, `S38296`, `S39561`, `S39720`, `S39784`.
- Confirmed zero ledger duplication across `ledger/OBJECTS.md` and `ledger/objects/`.
- Ran two ephemeral capped Python verification commands (`uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 -- python -c ...`; zero scratch files created).
- Privacy & edit rules strictly obeyed: never read `writeup/dicke-proxy/` or `attacks/dicke-program/`; never edited `ledger/` or Line 14's files.

---

## 1 Card-by-Card Verdict Table

| Card | Claim | Verdict | Defects / Fixes | Cards in `cards-18/` |
|---|---|---|---|---|
| `S40920` | Unconditional Mod-$r$ Vector-Valued Point-Rank: (a) linear, (b) `S37384` $d^{4/3-o(1)}$, (c) gap & small-$r$ quadratic | **Correct** | 100% airtight across all edge cases ($d \in \{0,1,2,3\}$, $n_R = 0$, $r = 0$, $t_0 \ge w$, non-integer $D_r$, zero coefficients, duplicates). | — |
| `S40921` | Pure-$R$ `S39720`, full-support-preserving Schmidt expansion, low-Schmidt middle-shell point-rank | **Correct** | Statement & core proofs 100% sound (genuinely repairs Referee 11 §3(1)). Harmless proof-only typo on report line 162: extra $2^{\rho/2}$ inside the middle sum for $|\lambda_b\rangle_F$ (should be $\sum_a \langle\hat\mu_b|\mu_a\rangle|\tilde\lambda_a\rangle_F$, which has unit norm). | — |
| `S40922` | Average-Schmidt-Rank Shell-$E_\infty$ ($\bar S^{-3/5}$ and split $(s_{\mathrm{low}}, s_{\mathrm{tot}})$ bounds) | **Correct** | Statement 100% sound (including $m=1$, $R=\emptyset$, $D_{\max} \le -1$, $g < 4$, $K' \le K$). Harmless proof-only slip on report line 192: $(2c_0)^{-5/4} = 2^{-5/4}c_0^{-5/4}$ gives $a > 2^{24}\log_2(2a) \implies a > 2^{28}, g > 2^{26}, \Delta > 1.4 \times 10^7$ (not $2^{26}\log_2(2a), a > 2^{31}, \Delta > 10^8$); all downstream bounds still pass with $>10^5$ margin. | — |
| `S40923` | Multi-Block Robust Shell-$E_\infty$ for $\chi^{(g)}(W_m^{\otimes J})$ and $\bar S^{-\frac{3J}{3J+2}}$ | **Correct** | Statement 100% airtight for all $J \ge 1, m \ge 16J, g \ge \max(4, J^2 m^{-\frac{J}{J+1}})$. Tiny proof-only notes: line 243 gives $138.4 < 140$ under the loose $51.2$ prefactor (the actual prefactor $2^{10+8/J}/5 > 204.8$ gives $553.6 > 140$, and even $138$ keeps line 245 at $0.047 < 0.1$); line 253's $w - d$ is for (a) while in (b) $w - d^{(b)} \ge \frac34 m - 1 > 0$. | — |
| `S40924` | Multi-block Shell-$E_\infty$ breaks $m^2$ (single-cut $m^{8/3}$, product $m^{4-\delta}$, `E-AND_A`) | **Correct with fixes** | **Statement bug (b):** $t = \lceil 1 + \frac{\ln(4\theta/\delta)}{\ln(10/7)} \rceil \le 0$ when $\delta > \frac{40}{7}\theta$ (e.g. $\theta=0.1,\delta=1 \implies t=-1$); fix to $t = \max(1, \lceil\dots\rceil)$. **Wording (a.2),(b),(c):** clarify $J = \lfloor m^\theta\rfloor$ for $\theta \in (0,1)$, $J = \lfloor m/16\rfloor$ for $\theta = 1$. **Proof slips:** line 287 sign error ($-\frac{4(1+2\theta)}{9(3J+2)} < 0$, not $+\frac{4(1-\theta)}{9(3J+2)}$; absorbed by raising $C$ by $7$); line 299 $w > d$ follows from $w - d \ge \frac34 m - 1 > 0$, not the lower bound on $w$. | `S41080` *(replaces `S40924`)*; `S41082` *(bonus $m^{28/9}$ via `S40447`)* |
| `S40925` | Continuous-norm barrier, $\mathbb R^3$ code-merging obstruction, non-implication of `S40689` | **Correct with fixes** | Clauses (a)–(b) sound (explicitly state unnormalized $W_{4r+2}$ and normalized $\hat\Psi_\varepsilon$). **Statement bug (c):** placing no term between $D^*$ and $a-1$ **violates** `S40689` at $d_{(q)} \le D^*$ in the exact layer-2 regime ($K = m^{6/5}, D^* \approx \frac12 m^{4/5}$); also $m$ is undefined and $D^* \le a-2, K \ge a$ omitted. Fixed by adding **one bridge term** at $D^* + 1$ and explicit ranges. | `S41081` *(replaces `S40925`)* |
| `S40926` | OPEN: `Conj MVPR(\alpha)` ($\alpha > 4/3$) | **Correct** | Passes full adversarial restatement check (target-independent, non-vacuous, non-circular, calibrated against all constructions/barriers, no ledger duplicate). | — |
| `S40927` | Reduction: `MVPR(\alpha)` $\implies$ general entangled Dicke & $W$-tower | **Correct** | Statement & all threshold checks ($\alpha > \frac43, \frac{32}{21}, \frac{20}{11}, 2$, and $k \ge 4 \ge 3$ for all $\alpha > 2$) 100% sound. Tiny proof-only notes: line 354 omitted exponent $1+\frac{1}{2\alpha}$ on $\frac12$ before raising to $\frac{2\alpha}{2\alpha+1}$ (canceled back to exact $\frac12$); line 356's $\frac{ag}{4K} > a^{1/2}$ holds immediately if $c_1 \le \frac14$ (or $> \frac12 a^{1/2} > 200$ at $c_1 \le \frac12$, still giving $D_{\max} \ge \frac{ag}{5K}$). | — |

---

## 2 Detailed Technical Audit & Independent Re-Derivations

### 2.1 Card `S40920` (Theorem 1.1: Unconditional Mod-$r$ Vector-Valued Point-Rank Bounds) — **Correct**

1. **Clause (a) (Elementary, non-NORM-BASED):**
   - Verified $\dim \pi_F(\mathrm{supp}\,v) = w - \dim(L_v \cap (\mathcal Z_F \times \{0\}))$ via $(\pi_F(V_v))^\perp = \{z_F : (z_F, 0) \in V_v^\perp = Z_v\} = L_v \cap (\mathcal Z_F \times \{0\})$. Under $\Pi_P = \frac{I-P}{2}$ with $\Pi_P v \ne 0$, either $Pv = -v$ (unchanged) or $L_{v'} = \mathrm{span}\{L_P\} \oplus (L_v \cap L_P^\perp)$, raising $\dim(L_{v'} \cap Z_0)$ by at most $1$ and hence dropping $\dim \pi_F(\mathrm{supp})$ by at most $1$.
   - Strong induction on $d \ge 0$ verified across all edge cases:
     - $d = 0$ (including $n_R = 0, r = 0$): tight at $|0^w\rangle$ ($M = 1 = 1 + 0$).
     - $d = 1, w = 1$ (and $d = 2, w = 2$, where $E_\infty(2) = 2$ via $|++\rangle - X^{\otimes 2}CZ|++\rangle = 2|00\rangle$): tight ($M = 2 = 1 + \lceil 2/2 \rceil$).
     - For $d \ge 1$, $X(G_{t_1}) = V_{t_1}$ ensures a signed Hermitian $P = \sigma (X_F^u Z_F^z) \otimes Q_R \in G_{t_1}$ with $u \ne 0^w$, mapping $\delta_{0^w} \otimes \Psi \mapsto \frac12(\delta_{0^w}\otimes\Psi - \delta_u \otimes (\sigma Q_R \Psi))$ and killing $t_1$ (even if $c_{t_1} = 0$ or duplicates exist). Restricting to a linear hyperplane $H \le \mathbb F_2^w$ missing $u$ (e.g. $\{x_i = 0\}$ for $u_i = 1$) satisfies $\pi_F(A \cap \pi_F^{-1}(H)) = \pi_F(A) \cap H$, dropping surviving $\dim_F$ by at most $1$ more (so $\ge \max(d-2, 0)$). **100% airtight.**

2. **Clause (b) (`S37384` $d^{4/3 - o(1)}$ bound, NORM-BASED):**
   - Verified every hypothesis of `S37382`/`S37383`/`S37384`:
     - Block $B = F_i$ ($w_i = w - i \ge \frac34 d + 1 \ge 4$ for all $d \ge 4$ and $0 \le i < t_{\mathrm{steps}} = \lfloor d/4 \rfloor$).
     - Target $\phi_i = \delta_{0^{w_i}} \otimes \Psi$ vanishes for all $x_{F_i} \ne 0^{w_i}$, a fortiori whenever $|x_{F_i}| \ge 2$ (exact hypothesis of `S37382`, which does not require a $W$-state target!).
     - Minimum-cardinality spanning subset $\widetilde T^{(i)} \subseteq T^{(i)}$ is linearly independent, hence has all $c_v^{(i)} \ne 0$, no proportional duplicates, and zero-sum-freeness.
     - Since $|\widetilde T^{(i)} \cap S_{\mathrm{mid}}^{(i)}| \le r < \chi(\Psi)$, evaluating at $x = 0^{w_i}$ guarantees $\widetilde T^{(i)} \cap S_F^{(i)} \ne \emptyset$. Every $u \in \widetilde T^{(i)} \cap S_F^{(i)}$ has $\pi_u \ge d_i = d - 2i \ge \lceil d/2 \rceil + 1 > \lceil d/2 \rceil \ge 2k H^*_k(2 + \ln k) + k + 1$.
     - Monotonicity of $\Lambda$ gives $H_k(\widetilde T^{(i)}) \le H^*_k$; `S37384` (or a single $Q \in G_u$ when $k = 0$) gives a Hermitian Pauli $Q$ on $F_i \cup R$ with $X_{F_i}(Q) \ne 0^{w_i}$ fixing $u$ and $\ge k$ further distinct elements of $\widetilde T^{(i)}$. Applying $\Pi_Q$ + hyperplane restriction drops $|T^{(i)}|$ by $\ge k+1$ and $d_i$ by $\le 2$ while keeping $|S_{\mathrm{mid}}^{(i+1)}| \le r$.
   - Arithmetic checked: $K \ge 1 + \lfloor d/4 \rfloor (k+1) > \lfloor d/4 \rfloor(k+1)$, $k + 1 < K$, $H^*_{k+1} \le 2\Lambda(K)$ (since $\Lambda(K) > 32 + \log_2 K$), maximality of $k$ gives $\frac{d}{2} < 4(k+1)\Lambda(K)(3+\ln K)$, $\lfloor d/4 \rfloor \ge d/7$ for all $d \ge 4$, hence $K \ge d^2 / (56\Lambda(K)(3+\ln K))$, giving $K \ge d^{4/3} 2^{-C\sqrt{\log_2(2d)}}$ for all $d \ge 1$ (with $d \in \{1,2,3\}$ absorbed by $C \ge 2$). **100% airtight.**

3. **Clause (c) (Dimension-gap & small-$r$ quadratic bound, NORM-BASED):**
   - Verified $U_B = H_R D_B$ acts unitarily on each $x$-fiber $\{x\} \times \mathbb F_2^{n_R}$ independently, so $\pi_F(\mathrm{supp}\,U_B s_j) = \pi_F(\mathrm{supp}\,s_j)$ identically and $U_B(\delta_{0^w} \otimes \Psi) = \delta_{0^w} \otimes \Psi'$ with $\chi(\Psi') = \chi(\Psi) > r$ (including $n_R = 0$).
   - Strict Markov bound $\Pr[c(U_B t) \ge t_0 + 1] < 2^{-(\lfloor \log_2 M \rfloor + 1)} < 1/M$ yields $B$ with $c(t') \le t_0 = w - d + \lfloor \log_2 M \rfloor + 1$ for all $t \in S_F$. Checked $t_0 \ge w$: `S4394`(A) still applies trivially (every $w$-qubit stabilizer state has codimension $\le w \le t_0$, and the resulting RHS is $< 1 \le 1 + \sum 2^{d_j}$).
   - At $y_0$ with $H'(0^w, y_0) \ne 0$, $h(x) = H'(x, y_0) \not\equiv 0$ is a combination of $1 \le s \le M$ $w$-qubit stabilizer slices of codimension $\le t_0$; `S4394`(A) with $\|h\|_\infty^2 \le 2^{-w} \Lambda_{\mathrm{fs}}(|h\rangle)^2$ gives $|\mathrm{supp}(h)| \ge 2^{w - t_0 - 4\sqrt{M\log_2(2M)}}$, compared against $\mathrm{supp}(h) \subseteq \{0^w\} \cup \bigcup_{j=1}^r \pi_F(\mathrm{supp}\,s_j)$.
   - Clauses (c.1) and (c.2) checked for all $r \ge 0$ and real $D_r \ge 1$: $\lfloor \log_2 M \rfloor + 1 \le \log_2(2M) \le \sqrt{M\log_2(2M)}$ for all integers $M \ge 1$; in (c.2), $D_r \ge 1$ automatically forces $x_{i^*} \ge x_{i^*-1} + 2 \ge 1$, both $i^* = 1$ ($r' = 0$) and $i^* \ge 2$ ($r' \ge 1, \max d_s = x_{i^*-1}$) give $5\sqrt{M'\log_2(2M')} \ge D_r$, and the doubling-log step holds for every real $D_r \ge 1$. **100% airtight.**

---

### 2.2 Card `S40921` (Theorem 1.2: Pure-$R$ Frame Averaging & Support-Preserving Schmidt Expansion) — **Correct**

1. **Clause (a):** Re-derived $U_{B_{RR}} = I_F \otimes H_R D_{B_{RR}}$ from scratch: $X_F^{a_F} Z_F^{z_F} \otimes X_R^{a_R} Z_R^{z_R} \in G_s$ becomes $Z$-type iff $a_F = 0$ and $z_R + B_{RR} a_R = 0$. Using $(X_s \cap (\{0\} \times \mathbb F_2^{n_R}))^\perp = Z_s + (\mathbb F_2^w \times \{0\})$ gives $\dim(X_s \cap \mathbb F_2^R) = n_R - c(s) + e$; `S2321` gives $\mathbb E_{B_{RR}}[2^{c(U_{B_{RR}} s)}] = 2^e + (2^{n_R - c(s) + e} - 1) 2^{c(s) - n_R} = 2^{e+1} - 2^{c(s) - n_R} < 2^{e+1}$ (also exact at $n_R = 0$). Pure-$R$ unitarity preserves $\pi_F(\mathrm{supp}\,s)$, $\mathrm{SR}_{F|R}(s)$, and $\mathrm{col}(H)$ identically. **100% sound.**
2. **Clause (b):** Verified every phase, sign, and commutation relation:
   - $v \mapsto \chi_v \in \mathrm{Hom}(L_0, \{\pm 1\})$ is well-defined independent of the lift $P_v \in G_t$ (since $\chi_v(g)$ is the unique eigenvalue of $g \in G_0$ on $t(a_0 + v, \cdot) \ne 0$) and $\mathbb F_2$-linear (via $P_v P_w \in G_t$).
   - Dual generators $g_1, \dots, g_{k_1} \in G_0$ make $|\mu_a\rangle_R = Q_R(u_a)|\psi_0\rangle_R$ orthonormal, giving a genuine Schmidt decomposition across cosets $a_0 + u_a + W_0$ of equal $\ell_2$-weight, so $k_1 = \rho$.
   - The inductive logical-$X$ operators $\bar X_j = \alpha_j Q_R(u_j) \prod_{\ell < j, [Q_R(u_j), \bar X_\ell] \ne 0} g_\ell$ ($\alpha_j \in \{1, i\}$ Hermitian) pairwise commute, commute with $G_{\mathcal C}$ ($|G_{\mathcal C}| = 2^{n_R - \rho}$), satisfy $g_i \bar X_j = (-1)^{\delta_{ij}} \bar X_j g_i$ (proving independence mod $\pm G_{\mathcal C}$, so $\langle G_{\mathcal C}, (-1)^{b_1}\bar X_1, \dots, (-1)^{b_\rho}\bar X_\rho \rangle$ is a valid stabilizer group of order $2^{n_R}$ not containing $-I$), and satisfy $\bar X^a |\mu_0\rangle_R = \eta_a |\mu_a\rangle_R$ ($|\eta_a| = 1$).
   - Hence $|\langle \hat\mu_b | \mu_a \rangle| = 2^{-\rho/2}$ for all $a, b \in \mathbb F_2^\rho$.
   - *Harmless proof-only typo on report line 162:* line 162 writes $|\lambda_b\rangle_F := 2^{\rho/2}(\langle \hat\mu_b |_R t) = \sum_a (2^{\rho/2}\langle\hat\mu_b|\mu_a\rangle)|\tilde\lambda_a\rangle_F$; the $2^{\rho/2}$ cancels the $2^{-\rho/2}$ in $t = 2^{-\rho/2}\sum_a |\tilde\lambda_a\rangle_F \otimes |\mu_a\rangle_R$, so the exact middle expression is $\sum_a \langle\hat\mu_b|\mu_a\rangle|\tilde\lambda_a\rangle_F$ (unit norm, every coefficient has modulus $2^{-\rho/2} > 0$, exact support $\bigsqcup_a (a_0 + u_a + W_0) = P_t$). Statement (b) is **100% exact.**
3. **Clauses (c)–(d):** Verified $\mathrm{rank}(H) \le R_{\mathrm{mid}} + 1$, $|0^w\rangle_F \in \mathrm{col}(H) = \mathrm{col}(H')$, choosing a basis of $k+1 \le R_{\mathrm{mid}}+1$ $y$-columns of $H'$, and taking for each $t \in S_F$ the smaller of the $k+1$ $y$-slices (codim $\le t_0$) and the $\mathrm{SR}_{F|R}(t)$ states $|\lambda_{t,b}\rangle_F$ from (b) (codim $\le w - d \le t_0$). In (d), checked $d = 1, 2$ directly and $2^{d/2 - 1} \cdot 128\log_2(2d) / d^2 \ge 48 > 1$ for all $d \ge 3$ analytically and numerically. **100% sound.**

---

### 2.3 Card `S40922` (Theorem 1.3: Average-Schmidt-Rank Shell-$E_\infty$) — **Correct**

- Verified reduction from general $T$ to $T' = (\Pi_{O_A} \otimes I_R) T$ with $K' = |T'| \le K$: every step using $K$ as an upper bound on $|T'|$ ($D_{\max}$, weight-$1$ sum $\le K' \frac{ag}{4K} \le \frac{ag}{4}$, union bound $< K' \frac{1}{2K} \le \frac12$, $|S_F| \le K' \le K$, and $\sum_{t \in T'} \mathrm{SR}_{A|R}(t) \le \bar S K$) goes through cleanly. Also verified edge cases $R = \emptyset$, $g < 4$, $D_{\max} \le -1$, $m = 1$.
- **Harmless proof-only slip on report line 192:** Comparing $g > (2 c_0)^{-5/4} (s_1^2 s_2)^{1/4} a^{3/4} (\log_2(2a))^{1/4}$ against $g < c_0^5 a^2 / (s_1^2 s_2 \log_2(2a))$ uses $(2 c_0)^{-5/4} = 2^{-5/4} c_0^{-5/4}$ (not $2^{+5/4} c_0^{-5/4}$), giving $a > \frac12 c_0^{-5} s_1^2 s_2 \log_2(2a) \ge 2^{24}\log_2(2a) \implies a > 2^{28}$, $g > 2^{26} \ge 4$ (matching `S40680`). Line 195's constant $\frac{1}{25\sqrt 2 c_0^{5/2}} = 163.84 > 160$ is exact ($s_1$ cancels identically), giving $D_{\max}/L > 1.4 \times 10^7$, $\Delta \ge \frac{ag^2}{26 s_1 K^2} > 10^7$, and $4\log_2(2a)/\Delta < 10^{-5} \ll \frac{1}{100}$. All remaining steps ($d \ge \frac{ag^2}{27 s_1 K^2}$, $23328 < 32^5$, clauses (a)–(b) with $\frac{1}{32}\cdot 2^{-4/5} > \frac{1}{64}$) are **100% exact.**

---

### 2.4 Card `S40923` (Theorem 1.4: Multi-Block Robust Shell-$E_\infty$) — **Correct**

Re-derived every step from scratch across all boundary parameters ($J = 1$, $J = \lfloor m/16 \rfloor$, $g = 4$, $g = J^2 m^{-\frac{J}{J+1}}$, $g \ge m/2$, $g \gg (Jm)^2$, $\bar S \gg 1$):
- **Threshold check:** Verified $m \ge 16J, g \ge m/2 \implies g \ge \max(4, J^2 m^{-\frac{J}{J+1}})$ across $J = 1$, $2 \le J \le \sqrt m$, and $\sqrt m < J \le m/16$ ($m^{1/(J+1)} \le e^{2/e} < 2.1$).
- **AM–GM weight-$1$ counting:** Block filtration $V^{(r)} = \ker(\pi_{C_1 \cup \cdots \cup C_r}|_V)$ with complements $W_r$ makes $\pi_{C_r}|_{W_r}$ injective while $w_{r+1}, \dots, w_J$ vanish on $C_r$, yielding $|P \cap \Lambda_1^{(J)}| \le \prod_{r=1}^J (d_r + 1) \le (\frac{\dim P}{J} + 1)^J$.
- **Step 1:** $g \le K < c_0 \cdots$ gives $4 \le g \le K < 2^{-30} (Jm)^2 / (\bar S^3 \log_2(2Jm))$, forcing $(Jm)^2 / \log_2(2Jm) > 2^{32}$, hence $Jm > 2^{18}$ (since $(2^{18})^2 / 19 = \frac{16}{19}\cdot 2^{32} < 2^{32}$) and $m > 2^{11} = 2048$.
- **Step 2:** Convexity bound $1 - 4^{-1/J} \ge \frac{3}{4J}$ gives $D_{\max} \le Jm - \frac34 m - J$. Substituting the contradiction hypothesis into $\mathcal M = \frac{Jm g^{1+1/J}}{5 \cdot 4^{1/J} \bar S K^{1+1/J}}$ gives positive $\bar S$-exponent $+\frac{1}{3J+2} > 0$, exact prefactor $\frac{2^{10} \cdot 2^{8/J}}{5} > 204.8$ (and loose prefactor $\frac{2^{10}}{20} = 51.2$), yielding:
  1. from $g \ge J^2 m^{-\frac{J}{J+1}}$: $(Jm)^J g^{J+1} \ge J^{3J+2} \implies \mathcal M > 51.2 \cdot 19^{1/3} J > 136 J$ (also confirming $Jm(g/(4K))^{1/J} \ge 5\mathcal M > 680 J > J + 1$, so $D_{\max} > 0$ non-circularly);
  2. from $g \ge 4$: *tiny proof-only slip on line 243* — under the loose prefactor $51.2$, $51.2 \cdot 2^{18/5} \cdot 4^{1/3} / 19^{2/3} \approx 138.41$ (not $> 140$), whereas with the actual prefactor $2^{10+8/J}/5 > 204.8$ it is $> 553.6 > 140$, and even $138$ keeps line 245's error at $\frac{6}{5\cdot 136} + \frac{6}{5\cdot 136} + \frac{4}{138} \approx 0.0466 < 0.1$!
  Thus $d \ge \frac{9}{10}\mathcal M \ge \frac{Jm g^{1+1/J}}{23 \bar S K^{1+1/J}} > 100$.
- **Step 3:** Pigeonhole shell $I_{r^*}$, averaging over $\Lambda_1^{(J)}$, random $w$-flat $F \subseteq \Gamma_{x_*}$ with $w = J(m-2) - D_0 - \lceil\log_2(2K)\rceil \ge \frac58 m$, $D_0$-canceling Grassmann bound $\dim(P_t \cap F) \ge \Delta - J + 1 - \lceil\log_2(2K)\rceil$, and $w - d \ge \frac34 m$ in (a) (and $w - d^{(b)} \ge \frac34 m - 1 > 0$ in (b)) all check. Final contradiction $K^{3 + 2/J} \ge \frac{(Jm)^2 g^{2+2/J}}{16928 \bar S^3 \log_2(2Jm)}$ against $2^{30} > 16928$ is **100% airtight.**

---

### 2.5 Card `S40924` (Theorem 1.5) → Replacement `S41080` — **Correct with fixes**

1. **Clause (a.1):** $W_m^{\otimes 4}$ across $(AB)\mid(CD)$: $J = 2$, $g = \gamma(m, m) \ge \max(\lceil m/2 \rceil, m^{6/5} 2^{-C_1\sqrt{\log_2(2m)}})$, exponent $\frac12 + \frac34\cdot\frac65 = \frac75$, $m < 32$ absorbed in $C$. Exact.
2. **Clause (a.2) — Proof sign error & $\theta = 1$ wording:**
   - Main inequality $|T| \ge \bar S^{-\frac{3J}{3J+2}} J^{\frac{10J+4}{9J+6}} m^{\frac{14J+8}{9J+6}} 2^{-C\sqrt{\log_2(2Jm)}}$ for $1 + 3\log_2 m \le J \le m/16$ is exact (feeding `S38296` into `S40923`(a)).
   - **Proof sign error (report line 287):** Line 287 claims $\frac{10J+4}{9J+6}\theta + \frac{14J+8}{9J+6} = \frac{14+10\theta}{9} + \frac{4(1-\theta)}{9(3J+2)} \ge \frac{14+10\theta}{9}$. The exact identity is
     $$\frac{10J+4}{9J+6}\theta + \frac{14J+8}{9J+6} - \frac{14+10\theta}{9} = -\frac{4(1+2\theta)}{9(3J+2)} < 0!$$
     Fortunately, since $J \ge 1 + 3\log_2 m$ and $\theta \le 1$, the extra factor is $m^{-\frac{4(1+2\theta)}{9(3J+2)}} \ge 2^{-\frac{12\log_2 m}{27 \cdot 3\log_2 m}} = 2^{-4/27}$, and the floor factor $(J/m^\theta)^{\frac{10J+4}{9J+6}} \ge (1/32)^{10/9} > 2^{-6}$, so raising the absolute constant $C$ by $7$ makes **both** inequalities hold with the same $C$.
   - **Boundary wording:** "$J = \lfloor m^\theta \rfloor$ ($\theta \in (0, 1]$, or $J = \lfloor m/16 \rfloor$ at $\theta = 1$)" is tightened in `S41080` to "$J = \lfloor m^\theta \rfloor$ when $\theta \in (0, 1)$ and $J = \lfloor m/16 \rfloor$ when $\theta = 1$".
3. **Clause (b) — Genuine Statement bug at large $\delta$:**
   - The induction on $t \ge 1$ with uniform constant $2^{-50}$ (via $2^{-10}(2^{-50})^{\alpha_J} \ge 2^{-50}$ for $\alpha_J \le \frac45$) and superblock-product variant are 100% sound.
   - **Statement bug:** Setting $t := \lceil 1 + \frac{\ln(4\theta/\delta)}{\ln(10/7)} \rceil$ for arbitrary $\delta > 0$ yields $t \le 0$ whenever $\delta > \frac{40}{7}\theta$ (e.g. $\theta = 0.1, \delta = 1 \implies t = -1$; $\theta = 0.5, \delta = 3 \implies t = 0$), making $W_m^{\otimes(tJ)}$ undefined!
   - **Repair in `S41080`(b):** Set $t := \max\!\big(1,\, \lceil 1 + \frac{\ln(4\theta/\delta)}{\ln(10/7)} \rceil\big)$. When $t = 1$ (so $\delta \ge 4\theta$), $2\theta \le \delta/2$, and base `S40681`(c) with $(4/5)^{J-1} \le \delta/2$ already gives exponent $2 - (4/5)^{J-1} \ge 2 + 2\theta - \delta$.
4. **Clause (c) — Proof slip on $w > d$:**
   - Every exponent ($\beta_{A,J} = \frac{A(J+1)}{A(J+1)+J}$), threshold ($g \ge \max(4, J^A m^{-\frac{J}{J+1}})$), and `S40682`(a) base check ($g_1 \ge c'_A m^{A - 1/4} \gg 16^{-A} m^{A - 3/4} \ge J^A m^{-\frac{J}{J+1}}$ for all $J \in [J_0(A), m/16]$) is 100% exact.
   - **Proof slip (report line 299):** Line 299 writes $w \ge \frac34 m - J - A\log_2(2Jm) - 1 > d$, which is false when $d \gg m$ (e.g. $J = m/16, g = 4$); the true reason $w > d$ is the direct subtraction $w - d = Jm - J - (D_0 + \Delta) - 1 \ge \frac34 m - 1 > 0$.

---

### 2.6 Card `S40925` (Proposition 1.6) → Replacement `S41081` — **Correct with fixes**

1. **Clause (a):** $\chi(W_{4r+2}) = 2r + 1 \le \chi(\Psi_\varepsilon) + 1 \implies \chi(\Psi_\varepsilon) \ge 2r$ for all $\varepsilon > 0$; $\mathrm{dist}_2 = \varepsilon\sqrt{4r+2}$ (using unnormalized indicator $W_{4r+2} = \sum_{|x|=1} |x\rangle$, made explicit in `S41081`), and normalized $\hat\Psi_\varepsilon$ has $\chi_{\varepsilon'}(\hat\Psi_\varepsilon) = 1 \le r$. Exact.
2. **Clause (b):** Verified uniform $\ell_2$-mass $\|v(x+u,\cdot)\|_2 = \|v(x,\cdot)\|_2$ on cosets of $U_a = X_F(H_{\mathcal C_a})$, Cauchy–Schwarz giving $\|\Pi_{\mathcal S_{\mathrm{small}}} P_{\mathcal C_a}\|_{\mathrm{op}} \le \sqrt r \, 2^{(B - d_{\mathrm{eff}})/2}$, and the $\mathbb R^3$ cancellation $\cot\theta(1,0,0) - \csc\theta(\cos\theta,0,-\sin\theta) - (0,0,1) = 0$. Exact.
3. **Clause (c) — Genuine Statement defect caught & repaired in `S41081`:**
   - **Counterexample to literal `S40925`(c):** `S40925`(c) claims that placing only $q = \lceil D^*/\sqrt{32K\log_2(2a)} \rceil$ terms below $D^*$ and ALL remaining terms at $\dim P_t = a - 1$ satisfies `S40689`. However, `S40689` requires $d_{(r+1)} - d_{(r)} \le \sqrt{32(K-r)\log_2(2a)} + 2\log_2(2K) + 2$ for **every** $r$ with $d_{(r)} \le D^*$ — including the **last** index $r = q$ below $D^*$! Whenever $(a-1) - D^* > \sqrt{32(K-q)\log_2(2a)} + 2\log_2(2K) + 2$ (e.g. in the exact layer-2 regime $a = m = 10^6, K = m^{6/5}, D^* = \lfloor \frac12 m^{4/5} \rfloor = 31{,}547$, where $(a-1) - D^* = 968{,}452 \gg 103{,}085$), the jump from $d_{(q)} \le D^*$ to $d_{(q+1)} = a - 1$ **violates `S40689`**! Additionally, `S40925`(c) uses undefined $m$ and omits $a \ge 4, K \ge a, 0 \le D^* \le a - 2$.
   - **Exact repair in `S41081`(c):** For every $a \ge 4, K \ge a$, and integer $0 \le D^* \le a - 2$, set $S := \sqrt{32K\log_2(2a)} > 19.5$, $s := \lfloor S \rfloor \ge 19$, and $q := \lceil (D^* + 1)/s \rceil$. Put $d_{(j)} := (j-1)s$ ($1 \le j \le q$), add **one bridge term** $d_{(q+1)} := D^* + 1$ ($\le a - 1$), and set $d_{(j)} := a - 1$ ($q + 2 \le j \le K$). Then:
     - $q < \frac{K}{18} + 1 < \frac{K}{2}$ (so $q + 1 \le K$ and $K - q > K/2$);
     - $d_{(q)} = (q-1)s \le D^* < D^* + 1 = d_{(q+1)}$, so the indices with $d_{(r)} \le D^*$ are precisely $1 \le r \le q$, each with $d_{(r+1)} - d_{(r)} \le s \le S$;
     - for every $1 \le r \le q$, $S - \sqrt{32(K-r)\log_2(2a)} < \frac{q S}{(1 + 1/\sqrt 2)K} < \frac{20/19 + \sqrt{24}}{1 + 1/\sqrt 2} < 3.5 < 8 \le 2\log_2(2K) + 2$, so every gap for $d_{(r)} \le D^*$ satisfies `S40689`, while $r \ge q + 1$ has $d_{(r)} > D^*$ and is unconstrained!

---

### 2.7 Cards `S40926` (`Conj MVPR(\alpha)`) and `S40927` (Theorem 2.1) — Both **Correct**

- **`S40926` adversarial restatement check:** Non-vacuous (for every $w \ge d \ge 2, r \ge 0$, decompositions exist); non-circular (no mention of $W_m$ or Dicke states; subquadratic $\alpha \in (4/3, 2]$ beats $n^{32/25}$ and $n^{4/3}$ without implying `S0622`/`S0023`); consistent with all known constructions (`S4532` gives $7^{\lceil d/6 \rceil}$ at $r = 0$, all $W_m \otimes W_m$ constructions have $K \ge d^2$) and with `S40925`(a) (since the hypothesis is exact $\chi(\Psi) \ge 2r + 1$); no ledger duplicate. **Correct.**
- **`S40927` verification:**
  - Clause (a): All exponents ($\frac{\alpha}{2\alpha+1}$, $\frac{C}{2\alpha+1}$, $a^{1/\alpha}$, $(\log_2(2a))^{C/\alpha}$) and $\chi(\Psi) \ge \frac34 g \ge 2r + 1$ (for $g > 16$) are exact. *Tiny proof notes:* report line 354 dropped the exponent $1 + \frac{1}{2\alpha}$ on $\frac12$ before raising to $\frac{2\alpha}{2\alpha+1}$ (still arriving at the exact right $\frac12 c_1^{-(2\alpha+1)}$ after raising); line 356's $\frac{ag}{4K} > a^{1/2}$ holds immediately if $c_1 \le \frac14$ (and even at $c_1 \le \frac12$ gives $> \frac12 a^{1/2} > 200$, still yielding $D_{\max} \ge \frac{ag}{5K}$).
  - Clause (b): Induction for $W_m^{\otimes k}$, transfer to $D^n_k$ ($n \ge k$, including $n = k$ directly via `S3796` without `S0314`), and $\alpha > 2 \implies$ `S0622`/`S0023` all verified. Notably, for EVERY $\alpha > 2$ and $\epsilon \in (0, \alpha - 2)$, $\frac{\alpha - 1}{\alpha - 2} > (1 + \frac{1}{2\alpha})^2$ forces $k = \lceil 1 + \dots \rceil \ge 4 \ge 3$ automatically (matching `S0622`'s $k \ge 3$ requirement!), and $\epsilon' = \epsilon/2$ absorbs the log factor $(\log_2(2m))^{C_k}$ in both `S0622` and `S38018`.
  - Clause (c): $\frac{\alpha}{2\alpha+1}(1 + \frac{12}{5}) = \frac{17\alpha}{5(2\alpha+1)}$, with exact thresholds $\alpha > \frac{32}{21}$ (beats $n^{32/25}$), $\alpha > \frac{20}{11}$ (beats $n^{4/3}$ at layer 3), and $\frac{34}{25}$ at $\alpha = 2$. **100% sound.**

---

### 2.8 Bonus Synergy Card `S41082`: Single-Cut $W$-Tower Breaks $m^3$ up to $m^{28/9 - o(1)}$

Combining refereed Wave 1 **`S40447`(a)** ($\chi(W_m^{\otimes J}) \ge (Jm)^{4/3} 2^{-C_0\sqrt{\log_2(2Jm)}}$ for $m \ge 3, J \ge 4\log_2 m + 70$; verified **Correct** in `04-referee-02.md`) with **`S40923`(a)** directly upgrades `S40924`(a.2) from $m^{8/3 - o(1)}$ to **$m^{28/9 - o(1)} > m^{3.11}$** on a single half-cut!
- *Proof:* For $m \ge 16$ and $4\log_2 m + 70 \le J \le m/16$, $g := \chi(W_m^{\otimes J}) \ge \chi(W_m) \ge m/2 \ge \max(4, J^2 m^{-\frac{J}{J+1}})$ and $g \ge (Jm)^{4/3} 2^{-C_0\sqrt{\log_2(2Jm)}}$. Plugging into `S40923`(a) gives $(Jm)$-exponent $\frac{2J}{3J+2} + \frac43 \cdot \frac{2J+2}{3J+2} = \frac{14J+8}{9J+6}$ and subexponential factor $\ge 2^{-(C_0+11)\sqrt{\log_2(2Jm)}}$. For $J = \lfloor m^\theta \rfloor$ ($\theta \in (0,1)$) or $J = \lfloor m/16 \rfloor$ ($\theta = 1$) with $m \ge m_0(\theta)$, $(1+\theta)(\frac{14J+8}{9J+6} - \frac{14}{9}) = -\frac{4(1+\theta)}{9(3J+2)} \ge -\frac{2}{27\log_2 m}$ and $(J/m^\theta)^{\frac{14J+8}{9J+6}} \ge 32^{-14/9} > 2^{-8}$, so $C := C_0 + 19$ gives $|T| \ge \bar S^{-1} m^{\frac{14(1+\theta)}{9}} 2^{-C\sqrt{\log_2(2Jm)}}$, crossing $m^2$ for $\theta > \frac27$ (down from $\frac25$), crossing $m^3$ for $\theta > \frac{13}{14}$, and reaching $\bar S^{-1} m^{28/9 - o(1)}$ at $J = \lfloor m/16 \rfloor$. Recorded in **`cards-18/S41082-...md`**.

---

## 3 Sharpest Wave-4 Move Unlocked

`S40920`, `S40923`, `S40925`, and `S40927` crystallize a single razor-sharp Wave-4 assault on general entangled Dicke bounds above $n^{32/25}$ and $n^{4/3}$:
1. **Bypass the continuous-norm barrier `S40925`(a) via Approximate-Rank `MVPR_\delta(\alpha)`:** `S40925`(a) ONLY blocks $\ell_2$-approximation proofs from the *exact* hypothesis $\chi(\Psi) \ge 2r+1$ (because $\Psi_\varepsilon$ has $\chi_{\varepsilon'}(\hat\Psi_\varepsilon) = 1$). Inside the Shell-$E_\infty$ reduction `S40927` for $W_a \otimes \Phi$, $\Psi = \Phi - \sum_{t \in X_u} c_t \langle e_u |_A t$ differs from $\Phi$ by only $\le g/4$ stabilizer states on $R$; whenever $\Phi = W_m$ (or $W_m^{\otimes k}$) has large **approximate** stabilizer rank $\chi_\delta(\Phi) \gg r + |X_u|$, the hypothesis $\chi_\delta(\Psi) > r$ holds **automatically**, completely bypassing `S40925`(a) and reopening $\ell_2$-norm / Frobenius / extent / `S2300` clustering for `MVPR_\delta(\alpha)`!
2. **In parallel for exact `MVPR(\alpha)` (`S40926`) above $4/3$:** Upgrade `S40920`(c) from a **single** $y_0$-slice of $H' = U_{B_{RR}} H$ (which throws away $\chi(\Psi) \ge 2r+1$ down to $1$) to a **matrix-valued / multi-slice** support-uncertainty law on $H'(x, y)$ (exploiting that $\mathrm{col}(H'|_{(\{0^w\} \cup \bigcup_{j=1}^r P_{s_j}) \times \mathbb F_2^{n_R}})$ has rank/stabilizer-rank $\ge r+1$ at $x = 0^w$ while vanishing modulo $S_{\mathrm{mid}}$ off $0^w$), and pair any $\alpha > \frac43$ with `S40923`'s multi-block engine to lift the general-entangled $W$-tower fixed point directly from $(Jm)^{4/3}$ to $(Jm)^\alpha$!

---

## 4 Replacement & New Cards Created (`cards-18/`)

All IDs within assigned block `S41080`–`S41119` (`S41083`–`S41119` unused):
1. `attacks/round62-dicke-beyond-32-25/cards-18/S41080-multi-block-shell-E-infinity-breaks-m-squared-for-single-cut-and-product-W-towers-corrected.md` (replaces `S40924`)
2. `attacks/round62-dicke-beyond-32-25/cards-18/S41081-continuous-norm-and-code-merging-barriers-for-mod-r-point-rank-corrected.md` (replaces `S40925`)
3. `attacks/round62-dicke-beyond-32-25/cards-18/S41082-single-cut-W-tower-breaks-m-cubed-via-S40447-and-multi-block-shell-E-infinity.md` (new bonus theorem combining refereed `S40447` + `S40923`)
