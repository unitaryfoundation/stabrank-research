# Round 62, Referee 16: Adversarial Audit of Line 13 (`13-noncode-clifford-elimination-and-fid.md`, cards `S40880–S40889`)

**Status:** DONE (2026-11-25). **Headline verdict: ALL core mathematical breakthroughs of Line 13 STAND — including the classification of rank-$\ge 2$ stabilizer-preserving maps (`S40880`), the exact $(2d-1)$-cluster $\sqrt{2}$ hierarchy (`S40882`–`S40883`), the diagonal 3-design / moment barrier (`S40885`), the Pauli-energy equivalence and `FID^{\mathrm{lin}}_\gamma` reduction (`S40886(2)–(3)`, `S40888`, `S40889`), and the landmark $n$-independent sub-exponential superspace healing bound $\tau_{\mathrm{stab}}(V) \le 4 \cdot 2^{6 s^{2/3}\log_2(2s)}$ (`S40887`).**

However, our adversarial re-derivation caught **two statement-level bugs** (with explicit counterexamples!) requiring corrected replacement cards (`S41000` replacing `S40881`, `S41001` replacing `S40886`), **one genuine proof gap in the greedy-loop condition of `S40887(2)`** (fully repaired below with zero change to the Statement or constants!), and several smaller proof/description fixes:

- **`S40881` $\to$ Wrong** (repaired by **`cards-16/S41000`**): Clause (b)(1) omits the hypothesis $d_* \in [0, n]$; without $d_* \le n$, taking $W = \mathbb{C}|\psi\rangle$ non-orthogonal to all stabilizer states makes the hypothesis hold vacuously for $d_* > n$, breaking $R_\alpha = 1 \le 2^{n - d_*}$ and yielding an explicit counterexample at $n = 15, d_* = n + 10$ ($< 0.787\cdot 2^{15}$ vs $> 0.988\cdot 2^{15}$).
- **`S40886` $\to$ Wrong** (repaired by **`cards-16/S41001`**): Clause (1) states the false formula $|\langle \psi_L(x), n \rangle|^2 = \frac{1}{2(1 - 2^{-L})} > \frac{1}{2}$ (dropped cross term $\langle \psi_L(x), u(y) \rangle$). The exact value is $\frac{1 - 2^{-L}}{2} \in [\frac{1}{4}, \frac{1}{2})$ (at $L = 1$, $n = \sigma$ has half-support so even $F_{\mathrm{fs}}(n) > \frac{1}{2}$ is false: $F_{\mathrm{fs}}(n) = \frac{1}{2}$, $|\langle \psi_1(x), n \rangle|^2 = \frac{1}{4}$). The barrier conclusion ($\ge \frac{1}{4}$ vs $< 2^{-s/2}$) stands intact.
- **`S40887` $\to$ Gap (CLOSED in this report; Statement stands 100% PROVED):** In Part (2) line 364, placing `K + H_j != H` outside the `or` drops $P_K|s_j\rangle \notin \mathcal{C}$ whenever $H_j^- \ne \emptyset$ yet $H_j + K = H$ with $K \cap H_j^- = \emptyset$ (explicit counterexample: $H = \langle Z_1, Z_2 \rangle$, $|s_j\rangle = |1+\rangle$, $K = \langle Z_2 \rangle$). Gating `K + H_j != H` solely on the $H_j^- = \emptyset$ branch completely closes the proof with the exact same $\dim K \le s\, r_0(h)$ bound. Also fixed two arithmetic slips in lines 349 and 380 ($r = 6$ at $s = 28$, and tightening $2.5 \to 1.883$ so the analytic coefficient sum is $5.675 < 6$ instead of the report's $6.008 > 6$).

---

## 0 Inputs read & verification hygiene

- Read in full: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/OBJECTS.md`, `ledger/objects/object-S0001--sinha-lovitz.md`, `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, ALL 10 cards in `cards-13/` (`S40880`–`S40889`).
- Read all cited Round 62 & ledger cards: `cards-07/S40640`, `S40641`, `S40644`, `S40648`, `S40649`, `cards-10/S40760`, `S40761`, and ledger `S0001`, `S2300`, `S2301`, `S2303`, `S2305`, `S2321`, `S2322`, `S3505`, `S4271`, `S4391`, `S4462`, `S4532`, `S4541`, `S4547`, `S4552`, `S4580`, `S39561`, `S39690`, `S39784`.
- Privacy & cleanliness: Never read `writeup/dicke-proxy/` or `attacks/dicke-program/`; never edited `ledger/` or Line 13's files. Two small finite verification scripts (checking `S40883(2)` on $n_0=4$, `S40886(2)` with nonzero diagonal $S$-gates, `S40885` for $n \le 3, t \le 5$, `S40887` recurrence for $s \le 5000$, `S40886(1)` for $L \le 4$, and `S40881(b)(1)` counterexample for $n \le 20$) were run via `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10` and immediately deleted afterward.

---

## 1 Card-by-card verdict table

| Card | Title (abbreviated) | Status | Verdict | Replacement / Action |
|---|---|---|---|---|
| `S40880` | Rigidity of stabilizer-preserving linear maps of rank $\ge 2$ | proved | **Correct with fixes** | Statement holds under standard $\mathrm{Cliff}_m = N_{U(2^m)}(\mathcal{P}_m)$ (note $c \in \mathbb{C}\setminus\{0\}$ if finite $\mathrm{Cliff}_m$); add 1-line deduction at Step 4 $m_j = 6$ ($|\beta_k(\ell)| = 0$ when $m_k \in \{1, 2\}$). |
| `S40881` | Universal non-code multi-cluster elimination barrier | proved | **Wrong** | **Replaced by `cards-16/S41000`.** Explicit counterexample to (b)(1) when $d_* > n$; fixed by adding $d_* \in [0, n]$ in (b) and $n \ge 3$ at $m = 4$ in (c). |
| `S40882` | Multilinear non-abelian quadratic-phase Pauli average lemma | proved | **Correct with fixes** | Statement stands (note $\mathcal{M} = \{0\}$ when $T = 0$ in Clause 3); fix typo in report line 152 ($T^\dagger = \mathbb{E}_x[(-1)^{Q(x)}\pi_t(x)\cdots\pi_1(x)]$, omitting $+R_P(x)$). |
| `S40883` | Exact $(2d - 1)$-cluster symplectic-Choi elimination hierarchy | proved | **Correct with fixes** | Statement stands (Clause 2 numerically verified to machine precision on $n_0=4$); add 2-line verification in Clause 3 proof that $\det Q_k = 1 \implies V_0 \cong \mathbb{F}_2^n$ and $A_c^T Q_k + Q_k A_c$ is absorbed into fixed $C_0$, and note Clause 1 applies once $r_{\min} \ge L_d + 1$ ($n \ge 2(\binom{d}{2}+1)8^{d-2}$). |
| `S40884` | Code-dimension amplification $D^{2d-1}$ bottleneck (`S4391`/`S4552`) | proved | **Correct** | Card clean. (Report line 221 has typo "$a_{23} = 0$", already corrected in report line 226 and in card `S40884.md`.) |
| `S40885` | Exact diagonal 3-design & constant-moment fidelity barrier | proved | **Correct** | All 3 clauses and closed-form $\mathcal{M}_{2t}^{\mathrm{fs}}(1)$ verified analytically and numerically; note trivial $A = C = \emptyset$ subcase in $t=3$. |
| `S40886` | Gram barrier, Pauli-energy equivalence, and $F_{\mathrm{lin}}$ link | proved | **Wrong** | **Replaced by `cards-16/S41001`.** Clause (1) states false formula $\frac{1}{2(1-2^{-L})} > \frac{1}{2}$ (true value: $\frac{1 - 2^{-L}}{2} \in [\frac{1}{4}, \frac{1}{2})$); specify integer $R \ge 1$ in (3)(a). Clauses (2) and (3)(b) are 100% solid. |
| `S40887` | Constructive sub-exponential superspace healing for $\tau_{\mathrm{stab}}(V)$ | proved | **Gap** *(closed here)* | **Statement stands 100% PROVED** once the Part (2) greedy-loop condition bug (line 364) and arithmetic slips (lines 349, 380) are patched as in §2.8 below (attach `16-referee-13.md` to `proofs`/`referees` at adoption). |
| `S40888` | OPEN Conjecture `FID^{\mathrm{lin}}_\gamma` | stated | **Correct with fixes** | Statement clean, non-vacuous, non-circular, survives all known constructions; fix Description line 32 "$> \frac{1}{2}$" $\to$ "$\frac{1-2^{-L}}{2} \ge \frac{1}{4}$" (for `S4541`) and "$\frac{1-2^{-dL}}{2} \ge \frac{3}{8}$" (for `S40640`). |
| `S40889` | Reduction `S40888` $\Rightarrow$ `{S40648, S39784}` | proved | **Correct** | Proof 100% rigorous; update `uses: S40886` $\to$ `S41001` at adoption. |

**Novelty / duplication check:** Checked `ledger/OBJECTS.md`, `ledger/objects/object-S0001--sinha-lovitz.md`, and `ledger/cards/`. None of `S40880`–`S40889` duplicate existing ledger cards.

---

## 2 Detailed card-by-card audit

### 2.1 `S40880` — Rigidity of stabilizer-preserving linear maps of rank $\ge 2$ (**Correct with fixes**)

Re-derived all 6 steps from scratch, testing $n=1, m=1$; $n=2, m=1$; rank-1 degenerate maps; complex phases; and $M = e^{i\theta} I_n$:
- **Steps 1–2 (Square–circle lemma & ray partition):** Completely airtight. For linearly independent $u = M|x\rangle, v = M|y\rangle$, the four superpositions $u + \omega v$ ($\omega \in \mu_4$) force $0^m \notin \mathrm{supp}(|\tilde s\rangle)$ (since $\{|z-a|=R\} \cap (\{0\} \cup \{|z|=R\})$ has $\le 3 < 4$ points), hence $|\mathrm{supp}| = 1 + 2^d = 2^r \implies d = 0$, giving $u \perp v$, $\|u\| = \|v\|$, and relative phase $\in \mu_4$.
- **Step 3 (Affine $S_k$):** Completely airtight. The 128 $\mathbb{Z}_4$-quadratic phases on a 2-flat are exactly those with $\prod_F \phi_1 \in \{\pm 1\}$; the Parseval + parallelogram elimination of $m_j \in \{1,2,3,4\}$ when $w \notin S$ checks out in every case.
- **Step 4 ($\theta|_{S_k}$ is $\mathbb{Z}_4$-quadratic):**
  - The identity $[v \cdot x \bmod 2] \equiv \sum v_r x_r - 2\sum_{r<t} v_r v_t x_r x_t = w(2 - w) \pmod 4$ (with $w = \sum v_r x_r$) holds for all $w \in \mathbb{Z}$, so $D_0 = \mathrm{diag}((-i)^{\tilde\ell(x)})$ is indeed a diagonal Clifford unitary.
  - **Minor proof fix (line 66, $m_j = 6$ case):** At $m_j = 6$, we only know $m_k \le 8 - 6 = 2$ (not $m_k = 0$), so $|\beta_k(\ell)|$ is not a priori $0$. However, for any $\ell$ with $\beta_j(\ell) \ne 0$, $36 + |\beta_k(\ell)|^2 = |\beta_j(\ell)|^2 \le m_j^2 = 36$ immediately forces $|\beta_k(\ell)| = 0$ and $|\beta_j(\ell)|^2 = 36$ anyway, contradicting $\sum_\ell |\beta_j(\ell)|^2 = 48$. Adding this one line makes Step 4 completely airtight.
- **Steps 5–6 (Parallel cosets, global quadraticity, $M = c W \Pi_{\mathcal{K}}$):** Completely airtight (including the 4-coset 3-flat test via $|s_\pm\rangle = 2^{-3/2}\sum_{t \in F_0}(|t\rangle \pm |t \oplus u\rangle)$ and explicit stabilizer code $\mathcal{K}_0 = \mathcal{C}(\langle \{(-1)^{w\cdot x_0}Z^w : w \in (U\oplus V)^\perp\}, \{X^u : u \in U\}\rangle)$).
- **Global-phase convention note:** Step 2 chooses $C \in \mathrm{Cliff}_m$ making $CM|x_1\rangle = c_0|0^m\rangle$ with $c_0 > 0$, which assumes the standard convention $\mathrm{Cliff}_m = N_{U(2^m)}(\mathcal{P}_m)$ containing $U(1) \cdot I_m$. Under the finite-group convention $\langle H, S, \mathrm{CNOT}\rangle$, $M = e^{i\theta} I_n$ requires $c \in \mathbb{C}\setminus\{0\}$ (or absorbing $e^{i\theta}$ into $W$). Worth flagging explicitly, while the Statement stands under standard $\mathrm{Cliff}_m$.

---

### 2.2 `S40881` — Universal non-code multi-cluster elimination barrier (**Wrong $\to$ replaced by `cards-16/S41000`**)

- **Clause (a) (Frobenius–extent law $\|A\|_F^2 \le (n^2 + 4n) D_{\mathrm{abs}}$):** 100% PROVED and sharp up to constants. Atomic-norm duality $\|A^\dagger|u\rangle\|_2 \le \sqrt{D_{\mathrm{abs}} F_S(|u\rangle)}$, $\mathrm{Beta}(1, M-1)$ tail $(1-t)^{M-1} \le e^{-(M-1)t}$, $|\mathrm{Stab}_n| < 2^{(n^2+3n+4)/2}$, $t_0 \in (0, 1)$ for $n \ge 6$, and $2^n \le n^2 + 4n$ for $1 \le n \le 5$ all check exactly.
- **Clause (b)(1) — EXPLICIT COUNTEREXAMPLE WHEN $d_* > n$:**
  - In `S40881(b)`, $d_*$ is NOT restricted to $d_* \le n$; the proof uses $R_\alpha = 1 \le R = 2^{n - d_*}$ for rank-$1$ stabilizer-preserving operators $M_\alpha$, which **fails whenever $d_* > n$**.
  - **Counterexample:** Let $n = 15$. By Clause (a) ($\mathbb{E}_u[F_S(|u\rangle)] \le (n^2 + 4n)/2^n = 285/32768 < 0.0087$) and since $\bigcup_{\sigma \in \mathrm{Stab}_{15}} \sigma^\perp$ has Haar measure $0$, choose a unit vector $|\psi\rangle \in (\mathbb{C}^2)^{\otimes 15}$ with $F_S(|\psi\rangle) < 0.0087$ and $\langle \sigma | \psi \rangle \ne 0$ for all $\sigma \in \mathrm{Stab}_{15}$. Set $W := \mathbb{C}|\psi\rangle \subsetneq (\mathbb{C}^2)^{\otimes 15}$ and $A := P_W = |\psi\rangle\langle\psi|$ ($\delta = 2^{-15/2} < 1$). Because $W^\perp$ contains **no** stabilizer state (hence no stabilizer code $\mathcal{K} \perp W$), the hypothesis "every stabilizer code $\mathcal{K} \perp W$ has codimension at least $d_*$" holds **vacuously** for $d_* = n + 10 = 25$. Using the stabilizer 1-design identity, write
    $$I - P_W = \frac{2^n}{|\mathrm{Stab}_n|} \sum_{\sigma \in \mathrm{Stab}_n} M_\sigma, \qquad M_\sigma := |\sigma\rangle\langle\sigma|(I - P_W).$$
    Each $M_\sigma$ is rank $1$ with range $\mathbb{C}|\sigma\rangle$, hence stabilizer-preserving with $M_\sigma|_W = 0$. Yet for every $|s\rangle \in \mathrm{Stab}_{15}$,
    $$2^{-15/2} S(s) \le 2^{15/2} \mathbb{E}_\sigma |\langle \sigma | 0^{15} \rangle| + \sqrt{F_S(|\psi\rangle)} < 0.7934 + 0.0933 = 0.8867 \implies S(s)^2 < 0.7862 \cdot 2^{15}$$
    (exact 1-design computation gives $(2^{15/2}\mathbb{E}_\sigma|\langle\sigma|0^{15}\rangle|)^2 = 0.629343$, and analytically $2^{n/2}\mathbb{E}_\sigma|\langle\sigma|0^n\rangle| \le 1 - \frac{1}{2}\Pr[\langle\sigma|0^n\rangle = 0] \le \frac{53}{60} < 0.884$ for all $n \ge 2$), whereas the RHS of `S40881(b)(1)` at $d_* = 25$ is $\frac{(1 - 2^{-15/2})^2}{1 + 2^{10}} 2^{25} > 0.988 \cdot 2^{15}$ — contradiction!
  - **Exact repair (`cards-16/S41000`):** Requiring $d_* \in [0, n]$ guarantees $R = 2^{n - d_*} \ge 1$, so rank-$1$ terms obey $R_\alpha = 1 \le R$ and every step of (b)(1) (including the residual-normalized bound) and (b)(2) holds verbatim. In Clause (c), applying (b)(1) at $m = 4$ ($d_* = 3$) requires $n \ge 3$.

---

### 2.3 `S40882` — Multilinear non-abelian quadratic-phase Pauli average lemma (**Correct with fixes**)

Re-derived every Pauli commutation sign, $T^\dagger T$, $T T^\dagger$, Choi postselection, and extent bound:
- $\Psi(x, z) + \Psi(z, x) = B_{R_P}(x, z)$, $P(x)^\dagger P(x + z) = (-1)^{\sum_{a<b}\langle\overline{\pi_b(x)},\overline{\pi_a(z)}\rangle_s} P(z)$, $P(z)P(z') = (-1)^{\sum_{a<b}\langle\overline{\pi_b(z)},\overline{\pi_a(z')}\rangle_s} P(z+z')$, and $P(z)^\dagger = (-1)^{R_P(z)} P(z)$ all verify cleanly.
- On $K_R = \{z : \Psi(V, z) = 0\}$, $\Psi(z, z) = R_P(z) = 0$ makes $h(z) = (-1)^{Q(z)+Q(0)}P(z)$ an abelian Hermitian Pauli homomorphism, giving $T^\dagger T = 0$ or $2^{-s}\Pi_{\mathcal{M}}$ with $\dim\mathcal{M} \le 2^s D_{\mathrm{eff}}$.
- **Minor proof fix (line 152):** The report writes $T^\dagger = \mathbb{E}_{x\in V}[(-1)^{Q(x) + R_P(x)}\pi_t(x)\cdots\pi_1(x)]$, mixing the two adjoint forms (that expression actually equals $T$!). The true adjoint is $T^\dagger = \mathbb{E}_{x\in V}[(-1)^{Q(x)}\pi_t(x)\cdots\pi_1(x)]$ (without $+ R_P(x)$), whose bilinear form is $\Psi_{T^\dagger}(x, z) = B_Q(x, z) + \sum_{a<b}\langle\overline{\pi_a(x)},\overline{\pi_b(z)}\rangle_s = \Psi(z, x) = \Psi^T(x, z)$, still of rank $s$, yielding $T T^\dagger = 2^{-s}\Pi_{\mathcal{M}'}$ with $\dim\mathcal{M}' = \dim\mathcal{M}$.
- Choi state verification: Since $H_a$ is abelian, $\ell_a(x) = (B_a x)\cdot(C_a x) \bmod 2$ is $\mathbb{F}_2$-linear and $\theta_a(x) = i^{\ell_a(x)}(-1)^{q_a(x)}$ is a $\mathbb{Z}_4$-quadratic phase on $V$; thus $|\Phi\rangle$ is a normalized $(2n + k)$-qubit stabilizer state and $(\mathbb{I}_{2n}\otimes\langle +_V|)|\Phi\rangle = |\Psi_T\rangle$, giving $T|s\rangle = 2^{n/2}(\langle\overline{s}|\otimes\mathbb{I}_n)|\Psi_T\rangle \in \mathbb{C}\cdot\mathrm{Stab}_n$, so `S40880` (and rank-$1$ directly) makes $W = 2^{s/2} T : \mathcal{M} \to \mathcal{M}'$ a Clifford isometry. (Trivial wording note: in Clause 3, set $\mathcal{M} = \{0\}$ if $T = 0$.)

---

### 2.4 `S40883` — Exact $(2d - 1)$-cluster symplectic-Choi elimination hierarchy (**Correct with fixes**)

- **Clause (1):** Re-derived every step: $\mathbb{F}_2$-linearity of chain commutations on $V_0$ ($[V_0:V_1] \le 2^{d-1}$), prefix identity $(-1)^k P_{\{1,\dots,k\}}(x)\mathbf{1}_S(x) = -h_{d+k-1}(x)\mathbf{1}_S(x)$, formal linear independence of $R_I$ modulo $\sum_{i=1}^{b-1} R_{ib} = 0$ for every non-prefix $I \subseteq [d]$ (so $\mathrm{rank}(B_{R_I}) \ge 2 r_{\min}$), `S40644(4)` + `S40882` error bounds on all $(2^d - 1)2^{L_d} - m < 2^{d + L_d}$ terms, and Jensen + Cauchy–Schwarz. Completely airtight!
- **Clause (2) (Explicit $n_0 = 4$ five-state family):** Independently verified by exact $16 \times 16$ matrix computation! All 5 matrices $B_1, \dots, B_5$ are symmetric zero-diagonal; $|V_0| = |V_1| = 16$; all 5 projections $\pi_1, \dots, \pi_5$ are bijective ($\widetilde{D}_j = 1$); both non-prefix phase-free images $P_{\{1,3\}}, P_{\{2,3\}}$ have size 16 ($D_{\mathrm{eff}} = 1$); polar ranks of all 7 nonzero combinations of $(Q_2, Q_3, R_{13})$ are $(4, 4, 4, 2, 4, 4, 4) \ge 2$ ($r_{\min} = 1$, hence $r_{\min} \ge t$ on $t$-fold tensor powers, valid for $t \ge 4 = L_3 + 1$); every $Q_{g_1}Q_{g_2}Q_{g_3}$ ($x \in S$) annihilates all 5 states. Taking $\eta = 2^{-t/4}$ gives branching factor $8 + O(2^{-t/4})$, i.e. $8^{1/5} + o(1) \approx 1.5157$ per state.
- **Clause (3) (All $d \ge 2$ reaching $\sqrt{2}$):** Re-derived the entire symplectic induction, alternating/symmetric rank tails ($< 4 \cdot 2^{-\binom{u}{2}}$ and $< 4 \cdot 2^{-\binom{u+1}{2}}$), disjoint-image greedy selection ($3 \times \frac{1}{4} < 1$), congruence block $S_{12} + S_{12}^T \sim \mathrm{Unif}(\mathrm{Alt}_t)$, and union bound ($< \frac{3}{16} < 1$). Three small proof clarifications:
  1. Explicitly note that $\det Q_k = 1 \implies \mathrm{im}(u_{k-1}) \cap \mathrm{im}(v_k) = \{0\}$, which inductively forces $x_1 = \dots = x_k$ for every tuple in $V_0$, proving $V_0 \cong \mathbb{F}_2^n$ (not larger).
  2. In $\sum_{i=1}^{k-2} c_i B_{R_{ik}} = (A_c^T Q_k + Q_k A_c) + (W^T S_k + S_k W)$, explicitly note that the $S_k$-independent alternating matrix $A_c^T Q_k + Q_k A_c$ is fixed once $Q_k$ is chosen and is absorbed into the fixed offset $C_0$ before drawing $S_k$.
  3. Structural existence holds for all even $n \ge 2(d + 3) 8^{d - 2}$ (with $r_d = \lfloor n / (2\cdot 8^{d-2}) \rfloor \ge d + 3$); applying Clause (1)'s elimination identity requires $r_{\min} \ge L_d + 1 = \binom{d}{2} + 1$, i.e. $n \ge 2(\binom{d}{2} + 1) 8^{d - 2}$, which is absorbed by the fixed-$d$ asymptotic $2^d + O_d(2^{-c_d n})$ in the Statement.

---

### 2.5 `S40884` — Code-dimension amplification $D^{2d - 1}$ bottleneck (**Correct**)

All three clauses verified:
- Clause (1): $\dim V_0 \ge n - \sum_{j=1}^m \log_2 D_j$ (equality whenever $\Phi$ is surjective, i.e. generic codes), giving sharp worst-case $\widetilde{D}_j \ge 2^{n - \dim V_0} = \prod_{i=1}^m D_i \approx D^{2d - 1}$ and `S4391` DP constant $C_{\mathrm{DP}}(d) = \sqrt{2 \alpha_d (\log_2 \gamma_d)/(2d - 1)} = 2\sqrt{2d} = \sqrt{d}\,C_{\mathrm{DP}}(1)$.
- Clause (2): Shrinking per-cluster budget $\kappa_j \le \frac{J - j}{(2d - 1)\beta}$ while paying $d$ bits of mass gives $\sum_{s=0}^{\lfloor J/d \rfloor} \frac{J - ds}{4\beta L} = \frac{J^2}{8 d \beta L} + O(J/(\beta L))$, worsening `S4552` from $\beta/8$ to $\beta/(8d)$.
- Clause (3): Direct check on $|0^m\rangle|+^m\rangle, |1^m\rangle|0^m\rangle, |0^m\rangle|+i\rangle^{\otimes m}$ gives $a_{12} = a_{13} = a_{23} = m$, sum $\frac{3}{2}n > n$, and pairwise overlaps $\in \{0, 2^{-m/2}\}$. (Report line 221 has a typo saying "$a_{23} = 0$, sum $= n$", which is already correct in report line 226 and card `S40884.md`.)

---

### 2.6 `S40885` — Exact diagonal 3-design & constant-moment barrier (**Correct**)

- **Clause (1):** Averaging independently over $d_j, B_{jj}, B_{jk}$ enforces $\frac{1 + (-1)^{S_j}}{2}\frac{1 + i^{S_j}}{2} = \mathbf{1}[S_j \equiv 0 \pmod 4]$ and (C3). For $t \le 3$, $|S_j| \le 3$ forces integer column-sum equality; the case analysis for $t = 1, 2, 3$ is airtight (noting the trivial subcase $A = C = \emptyset, B \ne \emptyset$ where $a(B)$ is constant and forces two $y_r = 0$). Inclusion–exclusion formulas for $\mathcal{M}_2^{\mathrm{fs}}, \mathcal{M}_4^{\mathrm{fs}}, \mathcal{M}_6^{\mathrm{fs}}$ verified on both $f = 1$ and $f = 2^{n/2}\delta_0$.
- **Clause (2):** 3-flat break verified; exact closed-form $\mathcal{M}_{2t}^{\mathrm{fs}}(1)$ derived via `S3505` and $|\ker B|^m$ decomposition over $k$-subspaces, AND verified numerically to machine precision for all $n \in \{1, 2, 3\}, t \in \{1, 2, 3, 4, 5\}$ ($2^{4n}\mathcal{M}_8^{\mathrm{fs}}(1) \to 1 + 7 + 14 + 8 = 30$). The upper bound $4 t \, 2^{\binom{t-1}{2} - nt}$ checks via $\prod_{l \ge 1}(1 - 2^{-l})^{-1} < 3.47 < 4$ and $km - \binom{k+1}{2} \le \binom{m}{2}$.
- **Clause (3):** Direct comparison with $\mathcal{M}_{2t}^{\mathrm{fs}}(f) \le \delta^{t-1} 2^{-n}$ yields the exact threshold $n \ge \frac{t - 2}{2} + C s^\gamma + \frac{\log_2(4t)}{t - 1}$.

---

### 2.7 `S40886`, `S40888`, `S40889` — Gram barrier, Pauli-energy equivalence, `FID^{\mathrm{lin}}_\gamma` (**`S40886` Wrong $\to$ `cards-16/S41001`; `S40888` Correct with fixes; `S40889` Correct**)

- **`S40886(1)` — EXPLICIT FORMULA ERROR:**
  On `S4541` ($u(x) = 1 - \gamma_L \psi_L(x) \in A_L(x)$, $\gamma_L = \langle \psi_L, 1 \rangle$, $|\gamma_L|^2 = 2^{-L}$, $\|u(x) - u(y)\|_2^2 = 2 \cdot 2^{-L}(1 - 2^{-L})$):
  - The inside-span bounds $|\langle B_1(x), n \rangle|^2 = \frac{2^{-L-2}}{1 - 2^{-L}} < 2^{-s/2}$ and $|\langle \sigma, n \rangle|^2 = \frac{2^{-L}}{1 - 2^{-L}} \le 2^{1 - s/2}$ are **exact**.
  - However, $\langle \psi_L(x), u(x) \rangle = 0$ (since $u \in A_L \perp \psi_L$) and $\langle \psi_L(x), -u(y) \rangle = -\gamma_L (1 - 2^{-L})$ (equivalently $u(x) - u(y) = \gamma_L(\psi_L(y) - \psi_L(x))$ with $\langle \psi_L(x), \psi_L(y) \rangle = 2^{-L}$), giving
    $$|\langle \psi_L(x), n \rangle|^2 = \frac{2^{-L}(1 - 2^{-L})^2}{2 \cdot 2^{-L}(1 - 2^{-L})} = \frac{1 - 2^{-L}}{2} \in \Big[\frac{1}{4}, \frac{1}{2}\Big),$$
    **NOT** $\frac{1}{2(1 - 2^{-L})} > \frac{1}{2}$! (Numerically confirmed for $L = 1, 2, 3, 4$: $0.25, 0.375, 0.4375, 0.46875$.) At $L = 1$, $n = \sigma$ has support codimension $1$, so even $F_{\mathrm{fs}}(n) > \frac{1}{2}$ fails ($F_{\mathrm{fs}}(n) = \frac{1}{2}$). Fixed in replacement card **`cards-16/S41001`** (which also specifies integer $R \ge 1$ in Clause (3)(a)).
- **`S40886(2)` (Pauli-energy equivalence):** 100% PROVED, including all $\mathbb{Z}_4$-quadratic diagonal $S$-gate terms ($B_{jj} = 1$)! Key identity verified both algebraically ($x_j - (x_j \oplus a_j) = -a_j + 2 a_j x_j \implies i^{B_{jj}(x_j - (x_j \oplus a_j))} = (-i)^{B_{jj} a_j}(-1)^{B_{jj} a_j x_j}$, so $\psi_{B,0}(x)\overline{\psi_{B,0}(x \oplus a)} = \eta_{B, a}(-1)^{(Ba)\cdot x}$ for ALL $B \in \mathrm{Sym}_n(\mathbb{F}_2)$) and numerically on random $n=2,3$ states with nonzero diagonal $B$.
- **`S40886(3)(a)–(b)` ($F_{\mathrm{lin}}$ link to `S39784` and unconditional $2^{-12\sqrt{s\log_2(2s)}}$ bound):** 100% PROVED! Every case of the Pauli projection rank-$\le 2$ shift ($a \notin W$: $e r^T + r e^T + c e e^T$; $a \in W, \eta \in \{\pm 1\}$: codim $+1$, rank $0$; $a \in W, \eta \in \{\pm i\}$: $r r^T$, rank $\le 1$), the coset-character eigenbasis of $D_\sigma^\dagger H_{\mathcal{C}} D_\sigma \le G_{|A\rangle}$, and the `S4271` recursion + Cauchy–Schwarz exponent ($8\sqrt{2} < 12$ and $7\sqrt{2}\sqrt{s L_s} + 1 < 12\sqrt{s L_s}$) all verify cleanly.
- **`S40888` (`FID^{\mathrm{lin}}_\gamma`, OPEN):** Adversarial restatement check passes completely! Non-vacuous (proved at $\gamma = \frac{1}{2} + o(1)$ by `S41001(3)(b)`), survives `S4541` ($F_{\mathrm{lin}} \ge \frac{1-2^{-L}}{2} \ge \frac{1}{4}$), `S40640` ($\ge \frac{1-2^{-dL}}{2} \ge \frac{3}{8}$), `S40641` ($= 1$), and `S4532` powers ($s^{-\log_7 64}$), and is strictly stronger than both `S40648` and `S39784` (reducing to `S39784` at $f = 1$ or any single phase $f = \psi^*$). Only fix needed: correct Description line 32 "$> \frac{1}{2}$" $\to$ "$\ge \frac{1}{4}$" / "$\ge \frac{3}{8}$".
- **`S40889` (Reduction `S40888` $\Rightarrow$ `{S40648, S39784}`):** 100% PROVED! (Update `uses: S40886` $\to$ `S41001` at adoption.)

---

### 2.8 `S40887` — Constructive sub-exponential superspace healing for $\tau_{\mathrm{stab}}(V)$ (**Gap — CLOSED below; Statement 100% PROVED**)

- **Basic properties & Ambient-code invariance lemma:** Verified! (Note: if $\mathcal{A} \cap \mathcal{S}_l = \{0\}$, i.e. $g_l \in \langle L, g_1, \dots, g_{l-1}\rangle$, then $S_l = \emptyset$ and $W(S_l) = \{0\}$; otherwise $-I \notin \langle L, g_1, \dots, g_{l-1}, -g_l \rangle$ so $\mathcal{A} \cap \mathcal{S}_l$ is a genuine stabilizer code.)
- **Part (1) (Exact orthogonal telescoping, $\tau_{\mathrm{stab}}(V) \le 2 \cdot 2^{2\sqrt{2}\sqrt{s\log_2(2s)\log_2 n}}$ for $n \ge 2$):** 100% AIRTIGHT across all cases ($t = 0, 1$; $x_t \le 1$; $x_t > t/2$; $1 < x_t \le t/2$ terminal and non-terminal), including the convexity bound $\sum M^{|I_a|-1} \le M^{t-1}$ and the `S4391`-style difference bound $\Phi(t) - \Phi(t-q) \ge \log_2 n + \frac{1}{2t} > \log_2 n + \log_2\frac{1}{1 - (2t)^{-2}}$.
- **Part (2) (Dimension-free greedy telescoping, $\tau_{\mathrm{stab}}(V) \le 4 \cdot 2^{6 s^{2/3}\log_2(2s)}$ for all $n \ge 1, s \ge 2$):**
  - **Symplectic overlap-tracking lemma (lines 353–356):** 100% PROVED! Checked $C_H(G_u) = H \cap (\pm G_u)$ (Lagrangian duality), $c(H, G_{u'}) \ge c(H, G_u) - 1$ under single Pauli projection, $c(H, H') \ge c(H, G_{u'}) - \log_2 D'$, and $P_{\mathcal{C}} P_{\mathcal{C}'} P_{\mathcal{C}} = 2^{-c(H, H')} \mathbb{E}_{g \in \langle H, C_{H'}(H) \rangle}[g]$ (which is $0$ whenever $-I \in \langle H, C_{H'}(H) \rangle$, giving $\|P_{\mathcal{C}} P_{\mathcal{C}'}\|_{\mathrm{op}}^2 \le 2^{-c(H, H')}$ unconditionally).
  - **GENUINE PROOF GAP CAUGHT (line 364, greedy loop condition):**
    Line 364 specifies the loop condition as:
    *"while there exists $j \in S \setminus I$ with $K \cap H_j^- = \emptyset$ **and $K + H_j \ne H$** such that either $H_j^- \ne \emptyset$ or $\mathrm{codim}_H(H_j + K) < r_0(h)$."*
    **Counterexample to the unpatched loop:** Take $H = \langle Z_1, Z_2 \rangle$ ($\mathcal{C} = \mathbb{C}|00\rangle$), $|s_j\rangle = |1+\rangle$ (so $H_j = \{I, Z_1\}$, $H_j^- = \{Z_1\} \ne \emptyset$), and suppose an earlier iteration sets $K = \{I, Z_2\}$. Then $K \cap H_j^- = \emptyset$ and $K + H_j = H$, so the unpatched loop terminates without touching $j$. Yet $P_K|s_j\rangle = \frac{1}{\sqrt{2}}|10\rangle \notin \mathcal{C}$ (in fact $P_{\mathcal{C}}|s_j\rangle = 0$!), AND $j \notin J_2$ (as $H_j^- \ne \emptyset$ and $\mathrm{codim}_H(H_j + K) = 0$), so $P_K|s_j\rangle$ is dropped and $\mathrm{span}(S) \not\subseteq W(S)$!
    **Complete repair (zero change to bounds):** Replace the greedy loop condition by:
    > *While there exists $j \in S \setminus I$ with $K \cap H_j^- = \emptyset$ such that **either** $H_j^- \ne \emptyset$, **or** ($H_j^- = \emptyset$ and $0 < \mathrm{codim}_H(H_j + K) < r_0(h)$): if $H_j^- \ne \emptyset$, adjoin one $g \in H_j^-$ to $K$; otherwise, adjoin representatives of a basis of $H / (H_j + K)$ (at most $r_0(h) - 1$ elements) to $K$.*
    Check:
    1. Each $j \in S \setminus I$ still triggers **at most once** (permanently establishing $K \cap H_j^- \ne \emptyset$ in Branch 1, or $H_j + K = H$ in Branch 2), so $m = \dim K \le (t - q)(r_0(h) - 1) \le s\, r_0(h)$ is **unchanged**.
    2. Upon termination, every $j \in S \setminus I$ falls into one of three exhaustive cases:
       - $K \cap H_j^- \ne \emptyset \implies P_K|s_j\rangle = 0$;
       - $H_j^- = \emptyset$ and $H_j + K = H \implies H_j \le G_{s_j}$, so $P_{\mathcal{C}}|s_j\rangle = \mathbb{E}_{g\in K}\mathbb{E}_{h \in H_j}[gh|s_j\rangle] = \mathbb{E}_{g\in K}[g|s_j\rangle] = P_K|s_j\rangle \in \mathcal{C}$;
       - $H_j^- = \emptyset$ and $\mathrm{codim}_H(H_j + K) \ge r_0(h)$ ($j \in J_2$) $\implies \|P_K|s_j\rangle\|^2 = |K \cap H_j|/|K| > 0$, $G_{u_j} = \langle K, C_{G_{s_j}}(K)\rangle$ (verified by order count $|\langle K, C_{G_{s_j}}(K)\rangle| = 2^n$), and the modular law gives $\overline{C_H(G_{u_j})} = \overline{K} + (\overline{H}\cap\overline{C_{G_{s_j}}(K)}) = \overline{K} + \overline{H_j}$, whence $c(H, G_{u_j}) = \mathrm{codim}_H(H_j + K) \ge r_0(h)$.
    3. Gram conditioning $\|P_{\mathcal{C}} w_2\| \le \frac{1}{2 d_{\max}}\|w_2\|$ and $\lambda_{\min}(G(P(S))) \ge \lambda_h \ge \frac{1}{4}$ follow verbatim!
  - **Two minor arithmetic fixes in lines 349 & 380:**
    1. At $s = 28$, $r = \lceil (28^2/4)^{1/3} \rceil = \lceil 196^{1/3} \rceil = 6$ (not $7$), and $B_0 = 24 \log_2(56) \approx 139.38$ (not $\ge 160$). All induction inequalities ($F_0 < 3 B_0$, $\log_2(2 s r_0) \le \frac{s}{2} r_0$, $F_h < 3s F_{h-1}$) hold with huge margin for $s \ge 28, B_0 \ge 139$.
    2. In line 380, the report's crude sum $2.52 + 1.41 + \frac{4}{9} + \frac{4.9}{3} = 6.0078 > 6$ slightly overshoots $6$. Tightening $\frac{\log_2(12 s \log_2(2s))}{\log_2(2s)} = 1 + \frac{\log_2 6 + \log_2 u}{u}$ (strictly decreasing on $u = \log_2(2s) \ge \log_2(56)$) to its exact maximum $\le 1.883$ at $s = 28$ gives $d_{\max}\log_2(3 B_0) < 1.59 \cdot 1.883 \, s^{1/3}\log_2(2s) < 3 s^{1/3}\log_2(2s)$, yielding total coefficient
       $$2.52 + 1.41 + \frac{4}{9} + \frac{3.9}{3} = 5.6744 < 6 \qquad (\forall s \ge 28).$$
       (Independently verified by computing the exact recurrence for $s \in [28, 5000]$: maximum ratio is $4.4413$ at $s = 35$.)

---

## 3 Replacement cards created & sharpest next mathematical move

**Replacement cards written in `attacks/round62-dicke-beyond-32-25/cards-16/` (IDs from `S41000–S41039`):**
1. `attacks/round62-dicke-beyond-32-25/cards-16/S41000-universal-noncode-multi-cluster-elimination-barrier-frobenius-extent-and-sqrt-two-floor.md` (replaces `S40881`).
2. `attacks/round62-dicke-beyond-32-25/cards-16/S41001-gram-matrix-barrier-pauli-energy-equivalence-and-linear-shift-fidelity-for-FID-fs.md` (replaces `S40886`).

**Single sharpest next mathematical move:**
Attack the **Pauli-energy graph formulation** of `S40888` (`FID^{\mathrm{lin}}_\gamma`) / `S40648` (`FID^{\mathrm{fs}}_\gamma`) established by `S41001(2)` — specifically, for $f = \sum_{j=1}^s c_j \phi_j$ ($\|f\|_2 = 1$), lower-bound $\max_{1 \le j \le s} \mathbb{E}_a[|\langle f | X^a Z^{B_j a} | f \rangle|^2]$ (or $\max_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \mathbb{E}_a[E_f(a, B a)]$) by exploiting the **additive/symplectic structure of the Pauli energy distribution $E_f(a, b)$** across the $s$ Lagrangian graphs $\{(a, B_j a)\}$ (which bypasses both the $2^{\Theta(n^2)}$ uniform-moment dilution barrier `S40885` and the inside-span Gram barrier `S41001(1)`), and in parallel test whether the greedy-subgroup symplectic-codimension engine of `S40887(2)` can be upgraded from $s^{2/3}\log s$ to $O(\sqrt{s}\log s)$ independently of $n$ (or ported to full-support $\tau(V)$ by replacing sequential Pauli projections with a bounded-codimension simultaneous projection!).
