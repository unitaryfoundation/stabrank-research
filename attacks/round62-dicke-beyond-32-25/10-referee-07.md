# Round 62, Referee 10: Adversarial Review of Line 07 (`07-beyond-sqrt-k-and-tau.md`, cards `S40640`–`S40650`)

**Status:** DONE (2026-11-25). **Headline verdict: EVERY MAIN MATHEMATICAL CLAIM STANDS.** The headline breakthrough — breaking Sinha–Lovitz's factor-$2$ barrier at the 3-cluster level down to $4^{1/3} = 2^{2/3} \approx 1.587$ per state via the quadratic-phase Pauli average lemma (`S40644`) and exact 3-cluster symplectic-quadratic elimination (`S40645`) — is **genuinely true and verified algebraically and numerically**. Every PROVED claim in `07-beyond-sqrt-k-and-tau.md` was re-derived from scratch and stress-tested against edge cases, signs, normalizations, and quantifiers. **9 cards are Correct (`S40640`–`S40644`, `S40647`–`S40650`)** and **2 cards are Correct with fixes (`S40645`, `S40646`)**, each requiring clean statement-level repairs supplied as replacement cards **`S40760`** and **`S40761`** in `cards-10/` (`S40762`–`S40799` unused).

---

## 0 Inputs read

- Brief & template: `attacks/round62-dicke-beyond-32-25/00-brief.md`, `ledger/TEMPLATE.md`, `ledger/OBJECTS.md`.
- Line 07 report & all 11 proposed cards: `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, `attacks/round62-dicke-beyond-32-25/cards-07/S40640`–`S40650`.
- All cited ledger cards (read in full): `S0001`, `S0023`, `S0067`, `S2300`, `S2301`, `S2303`, `S2305`, `S2306`, `S3505`, `S4270`, `S4271`, `S4391`, `S4394`, `S4456`, `S4460`, `S4461`, `S4462`, `S4532`, `S4540`, `S4541`, `S4544`, `S4545`, `S4547`, `S4580`, `S39264`, `S39400`, `S39401`, `S39404`, `S39481`, `S39483`, `S39564`, `S39565`, `S39566`, `S39690`, `S39692`, `S39980`.
- Overlap/context checks: `attacks/round62-dicke-beyond-32-25/cards-03/S40482-...md`, `attacks/round60-skeleton-uncertainty/10-referee-05.md` (lines 1–120).
- Privacy & cleanliness: `writeup/dicke-proxy/` and `attacks/dicke-program/` were never accessed; `ledger/` and Line 07 files were never edited. One tiny finite sanity-check script (testing `S40644`, `S40645`, `S40640`, `S40646(a)`, and Gowers $U^3$ on $n \le 5$) was run via `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10` and deleted immediately afterward.

---

## 1 Card-by-card verdict table

| Card | Kind | Verdict | Summary of audit & required action |
|---|---|---|---|
| `S40640` | theorem | **Correct** | Bent two-arm chain, exact spectrum $\{2^{-dL}, 2-2^{-dL}, 1^{s-2}\}$, phase & stabilizer basis upper bounds, $\tau \le s+1$, and Gershgorin optimality all verified. (Minor: `S3505`, `S4460` in `uses` are unused; $s=64$ in (4) is vacuous since $(16/64,1/4]=\emptyset$, harmless.) |
| `S40641` | theorem | **Correct** | Compressed chain deterministic $\lambda_{\min} < 2^{-(s-1)}$, plateau-length + 3-plateau union bounds ($\le 4n+1$), sequential symmetric rank growth + `S3505` + Gershgorin linear independence all verified. |
| `S40642` | theorem | **Correct** | Strong SDP duality (Slater), rank-1 restriction $=\xi_{\mathrm{fs}}(V)$, Loewner Cauchy–Schwarz $\tau_{\mathrm{sdp}} \le s\xi_{\mathrm{fs}}(V)$, $\tau_{\mathrm{sdp}} \le \tau$, and both explicit/exponential $\dim V=1$ non-rounding examples verified. |
| `S40643` | theorem | **Correct** | Local orthonormal phase basis lemma, active-block reduction, and orthogonal recursion verified (add $t=0$ empty-list base case $W(\emptyset)=\{0\}$ when all strings share $\ell$ at block $j$). |
| `S40644` | lemma | **Correct** | Dickson normal form (handles both Arf invariants via linear shift), Clifford code projector $2^{-r} U \Pi_{\mathcal M}$, full-support Walsh basis, and quotient clause (4) all verified. (Minor proof-text typo in report line 192: extraneous $+Q(0)$ in second factor of $\widetilde T$.) |
| `S40645` | theorem | **Correct with fixes** | Core 3-cluster identity and factor $4+O(2^{-r/2})$ are **TRUE**, but Statement has 3 concrete bugs: (i) literal $V_0=\{(g_1,g_2):g_1g_2\in\pm H_3\}$ already forces $[g_1,g_2]=0$ ($V_0^{\mathrm{lit}}=V_1$), breaking $\ker\Phi\cong V_0$; must be $\overline{g_1}+\overline{g_2}\in\overline{H_3}$ ($g_1g_2\in\{\pm1,\pm i\}H_3$); (ii) Clause (3) omits the $b'$ hypothesis for $\Lambda_{\mathrm{fs}}$; (iii) Clause (4) cites $\Lambda_{\mathrm{fs}}$ right after two examples containing $|0^n\rangle$ (not full-support!). **Replaced by `S40760`.** |
| `S40646` | theorem | **Correct with fixes** | Symplectic counting $m \le 2d$ and code-valued floor $2^{\lceil m/2\rceil}$ are **TRUE**, but Statement has 3 edge-case flaws: (i) `(b)(2)` is false at $W=(\mathbb C^2)^{\otimes n}$ (no $s_0$ with $(I-P_W)s_0\ne 0$); needs $\dim W < 2^n$; (ii) `(b)(1)` requires unit normalization $\delta_0=|0^n\rangle$ ($\|\delta_0\|=1$), unstated in card; (iii) `(a)` should state pairwise non-proportional phases (collision prob $< 2^{-19}$). **Replaced by `S40761`.** |
| `S40647` | theorem | **Correct** | Reduction `S4580` $\Rightarrow$ `S39565` verified ($c>0$ forced by $\tau\ge\dim V$; `S2306(1)` + `S4547(1)` give $\log_2\mathcal S_{\mathrm{opt}}(k)\le(2^c C)k^c$). Clean `assumes`/`concludes`. |
| `S40648` | conjecture | **Correct** | OPEN `FID^{\mathrm{fs}}_\gamma` passes full adversarial restatement & duplication checks (distinct from Round 51 `S9092` general-$F_S$ fidelity; Gowers $U^3$ numbers verified). Suggest adding `S39980` to `related`. |
| `S40649` | theorem | **Correct** | Reduction `S40648` $\Rightarrow$ `{S0023 (exact), S39404}` verified with exact constants via `S2306(1)`, `S2305`, and `S39401`. Clean `assumes`/`concludes`. |
| `S40650` | theorem | **Correct** | Reduction `S4580` $\Rightarrow$ `S40648` verified via Cauchy–Schwarz on optimal superspace phase basis ($F_{\mathrm{fs}}\ge 1/\tau(V)$). Clean `assumes`/`concludes`. |

---

## 2 Detailed adversarial audit per card

### 2.1 `S40644` (Quadratic-phase Pauli average lemma) — **Correct**

**Re-derivation & edge cases:**
- Since $K$ is an abelian group of Hermitian signed Paulis ($g^2 = I$) with $-I \notin K$, $K \cong \mathbb F_2^k$ is elementary abelian ($k=0$ works with $D=2^n$, $r=0$, $U = (-1)^{Q(I)} I \in \mathrm{Cliff}_n$, $\Pi_{\mathcal M} = I$).
- Conjugating $K$ by $C \in \mathrm{Cliff}_n$ to $\{+Z^a \otimes I_{n-k}\}$ diagonalizes $T$ with entries $\widehat{(-1)^Q}(z) = \mathbb E_{a \in \mathbb F_2^k}(-1)^{Q(a) + a \cdot z}$.
- **Arf invariant check:** Any function $Q : \mathbb F_2^k \to \mathbb F_2$ with alternating polar form $B_Q$ of rank $2r$ admits $M \in \mathrm{GL}(k, 2)$ bringing $B_Q(My, My')$ to $\sum_{j=1}^r(y_{2j-1}y'_{2j} + y_{2j}y'_{2j-1})$. Then $Q(My) + Q(0) + \sum_{j=1}^r y_{2j-1}y_{2j}$ has zero polar form and vanishes at $0$, hence is linear $\ell \cdot y$. Thus both Arf invariants $0$ and $1$ are absorbed into $\ell \cdot y$ (since $y_1^2 + y_1 y_2 + y_2^2 = y_1 y_2 + y_1 + y_2$ over $\mathbb F_2$).
- Direct 4-case evaluation confirms $\mathbb E_{y_1, y_2}(-1)^{y_1 y_2 + \tilde z_1 y_1 + \tilde z_2 y_2} = \frac12(-1)^{\tilde z_1 \tilde z_2}$, yielding $\widehat{(-1)^Q}(z) = (-1)^{c_0} 2^{-r} \mathbf 1[\tilde z_{2r+1}=\dots=\tilde z_k=0](-1)^{\sum_{j=1}^r \tilde z_{2j-1}\tilde z_{2j}}$ with $\tilde z = M^T z + \ell$. Because $\tilde z$ is affine in $z$, the exponent is a degree-$\le 2$ binary polynomial in $z$, so $D_Q$ is a real diagonal Clifford involution (generated by $-I, Z, \mathrm{CZ}$) commuting with the affine-flat code projector $\Pi_0$. Hence $T = 2^{-r} U \Pi_{\mathcal M}$ with $U \in \mathrm{Cliff}_n$ (in fact Hermitian involutory), $[U, \Pi_{\mathcal M}] = 0$, and $\dim \mathcal M = 2^{2r} D$.
- Clause (2) follows immediately from `S2300(1)`: $\Lambda_S(Tv) \le \sqrt{2^{2r} D} \|Tv\| = \sqrt{2^{2r} D} \cdot 2^{-r} \|\Pi_{\mathcal M} v\| = \sqrt D \|\Pi_{\mathcal M} v\|$.
- Clause (3): For full-support $\phi_0 \in \mathcal C(K)$ and $D_0 = \mathrm{diag}(\phi_0)$, $D_0^\dagger K D_0$ stabilizes $|+^n\rangle$ and therefore equals $\{+X^u : u \in U_K\}$ ($\dim U_K = k$). Since $X^u H^{\otimes n}|w\rangle = (-1)^{u \cdot w} H^{\otimes n}|w\rangle$, the orthonormal full-support phase basis $\{D_0 H^{\otimes n}|w\rangle : w \in \mathbb F_2^n\}$ diagonalizes $T$ with eigenvalues $\widehat{(-1)^Q}(w|_{U_K}) \in \{0, \pm 2^{-r}\}$, nonzero on a preimage of size $2^{2r} |U_K^\perp| = 2^{2r} D$. Cauchy–Schwarz gives $\Lambda_{\mathrm{fs}}(Tv) \le 2^{-r}\sqrt{2^{2r} D} \|\Pi_{\mathcal M} v\| \le \sqrt D \|v\|$.
- **Minor proof-text typo in Clause (4) (report line 192):** Since $B_Q(V, N) = 0$, $Q(\bar x + z) = Q(\bar x) + (Q(z) + Q(0))$, so
  $$\widetilde T = \Big(\mathbb E_{z \in N}(-1)^{Q(z) + Q(0)}\Big)\,\mathbb E_{\bar x \in V/N}\big[(-1)^{Q(\bar x)}\pi(\bar x)\big],$$
  **without** an extra $+Q(0)$ in the second expectation (report line 192 erroneously writes $(-1)^{Q(\bar x)+Q(0)}$, which flips the global sign when $Q|_N \equiv 1$). The Statement of `S40644` itself is unaffected and 100% correct.
- **Finite check:** Verified on $n=4, k=4$ for $r \in \{0, 1, 2\}$: $\|T\|_{\mathrm{op}} = 2^{-r}$, $2^{2r} T^2 = \Pi_{\mathcal M}$ idempotent of rank $2^{2r}$, diagonal in Hadamard basis to $10^{-17}$.

---

### 2.2 `S40645` (Exact 3-cluster symplectic elimination) — **Correct with fixes (replaced by `S40760`)**

**Three concrete statement-level bugs caught:**
1. **Broken definition of $V_0$ (`g_1 g_2 \in \pm H_3`):** For Hermitian signed Paulis $g_1, g_2$, $(g_1 g_2)^\dagger = g_2 g_1 = (-1)^{\langle \overline{g_1}, \overline{g_2}\rangle_s} g_1 g_2$. Whenever $g_1$ and $g_2$ anticommute, $g_1 g_2$ is **anti-Hermitian** and lies in $\pm i H_3$, **never** in $\pm H_3$! Thus the literal set $\{(g_1, g_2) \in H_1 \times H_2 : g_1 g_2 \in \pm H_3\}$ is ALREADY equal to $V_1$ (for instance on $|+^n\rangle, |0^n\rangle, |+i\rangle^{\otimes n}$, it has size $2^{n-1}$ rather than $2^n$, refuting the proof's claim $\ker\Phi \cong V_0$).
   - **Exact repair (in `S40760`):** Define $V_0 := \{(g_1, g_2) \in H_1 \times H_2 : \overline{g_1} + \overline{g_2} \in \overline{H_3}\} = \{(g_1, g_2) \in H_1 \times H_2 : g_1 g_2 \in \{\pm 1, \pm i\} H_3\}$, and $V_1 := \{(g_1, g_2) \in V_0 : [g_1, g_2] = 0\} = \{(g_1, g_2) \in H_1 \times H_2 : g_1 g_2 \in \pm H_3\}$.
2. **Ambiguous $\Lambda_{\mathrm{fs}}$ hypothesis in Clause (3):** The card states "and analogously for $\Lambda_{\mathrm{fs}}(|v\rangle)^2$ when each $\mathcal C_j$ contains a full-support phase" without introducing the post-projection bound $b'$ (because $Q_{g_1} Q_{g_2}$ can raise support codimension by up to $+2$, multiplying the `S4271` extent bound by $2^2 = 4$, giving branching factor $16$ vs $64$, not $4$ vs $64$). Confirmed rigorously: applying any single Pauli projector $Q_g$ to a stabilizer state $|\psi\rangle$ maps $G_\psi$ to $\langle -g, C_{G_\psi}(g)\rangle$, where $[G' : C_{G_\psi}(g)] = 2$ forces $|G' \cap \mathcal Z_n| \le 2 |G_\psi \cap \mathcal Z_n|$, so codimension grows by at most $1$ per projector and at most $2$ under $Q_{g_1} Q_{g_2}$.
3. **Non-full-support examples cited for $\Lambda_{\mathrm{fs}}$ in Clause (4):** Both explicit triples in Clause (4) ($|+^n\rangle, |0^n\rangle, |+i\rangle^{\otimes n}$ and $|+^n\rangle, |0^n\rangle, |\psi_A\rangle$) contain $|0^n\rangle$, which is **not** full-support ($\Lambda_{\mathrm{fs}}(|0^n\rangle)^2 = 2^n$, so Clause (3)'s $\Lambda_{\mathrm{fs}}$ bound does not apply to them!).
   - **Explicit full-support triple supplied in `S40760(4)`:** On $n = 2m \ge 8$ qubits, take $|+^{2m}\rangle$, $|+i\rangle^{\otimes 2m}$, and $(S_1\mathrm{CZ}_{12}|++\rangle)^{\otimes m}$. On each 2-qubit block their symmetric binary forms are $M_1 = 0$, $M_2 = I_2$, $M_3 = \bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$, whose pairwise differences $I_2$, $\bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$, $\bigl(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\bigr)$ all have determinant $1$ over $\mathbb F_2$. Hence $D_1 = D_2 = D_3 = 1$, $a_{12} = a_{13} = a_{23} = 0$, all three states are full-support, and Clause (1) gives $\widetilde D_j \le 2$ and $r \ge \lfloor(n-1)/2\rfloor = m - 1 \ge 3$, achieving $\Lambda_{\mathrm{fs}}$-branching factor $16(1 + \varepsilon_r)(1 + 2^{-r/2}) \approx 30.94 < 64$ already at $n = 8$!

**Full verification of the corrected proof:**
- With $V_0 = \ker\Phi$, isotropy of $\overline{H_1}, \overline{H_2}, \overline{H_3}$ gives $\langle \overline{g_1}, \overline{g'_2}\rangle_s + \langle \overline{g_2}, \overline{g'_1}\rangle_s = \langle \overline{g_1}+\overline{g_2}, \overline{g'_1}+\overline{g'_2}\rangle_s = 0$, so $(g_1, g_2) \mapsto \langle \overline{g_1}, \overline{g_2}\rangle_s$ is $\mathbb F_2$-linear on $V_0$ and $[V_0 : V_1] \le 2$.
- On $V_1$, $g_1 g_2$ is Hermitian with image in $\overline{H_3}$, so $g_1 g_2 = (-1)^{Q(x)} h_3(x)$ uniquely; $(g_1 g'_1)(g_2 g'_2) = (-1)^{\langle \overline{g'_1}, \overline{g_2}\rangle_s + Q(x) + Q(y)} h_3(x) h_3(y)$ proves $\pi_3$ is a homomorphism and $Q$ is a quadratic form with $Q(0) = 0$ and alternating polar form $B_Q(x, y) = \langle \overline{g'_1}, \overline{g_2}\rangle_s$.
- Both $(V_1, Q, \pi_1, \pi_2, \pi_3)$ and $B_Q$ are $S_3$-symmetric across $\{1, 2, 3\}$, $\ker(\pi_j|_{V_1}) \subseteq \mathrm{rad}(B_Q)$ (exact dimension $a_{kl}$), $\widetilde D_j \le 2 D_1 D_2 D_3 2^{a_{kl}}$, and $2r \ge n - 2\log_2(D_1 D_2 D_3) - \min_j \log_2 D_j - (a_{12}+a_{13}+a_{23}) - 2$. When $D_j = 1, a_{ij} = 0$, parity of $2r$ forces $r \ge \lfloor(n-1)/2\rfloor$ for all $n$.
- On $S_-$, $Q_{g_1} Q_{g_2} = \frac14(I - g_1 - g_2 - h_3)$ annihilates $\mathcal C_1, \mathcal C_2, \mathcal C_3$ and is either $0$ (iff $g_1=I$, $g_2=I$, or $h_3=I$) or a codimension-2 code projector. Averaging against $\mathbf 1_{S_-} = \frac{1 - (-1)^Q}{2}$ yields the exact operator identity.
- Clause (3)'s Jensen + Cauchy–Schwarz algebra cancels $S = \frac{1}{2\mu_1}\sum p_j^2$ identically against $(1 + \varepsilon_r - S) \ge 0$, and `S40644(4)` applies cleanly to each $T_j$ (since $\ker(\pi_j|_{V_1}) \subseteq \mathrm{rad}(B_Q)$). At $n = 8$ ($r = 3$), $\varepsilon_3 = 3/7$ and $4(1 + 3/7)(1 + 2^{-3/2}) \approx 7.735 < 8$.
- **Finite check:** Verified to $< 3 \times 10^{-16}$ on X/Z/Y ($n = 3, 4, 5$, also directly confirming $|V_0^{\mathrm{pf}}| = 2|V_0^{\mathrm{lit}}|$), graph state ($n = 4$), and nontrivial codes $D = (2,2,2)$ ($n = 4$).

---

### 2.3 `S40646` (Multi-cluster codimension barrier) — **Correct with fixes (replaced by `S40761`)**

**Re-derivation:**
- `(a)`: $\mathcal K \perp \phi \iff \mathbb E_{g \in G_{\mathcal K}} \langle \phi | g | \phi \rangle = 0$; restricting the $\{\pm 1\}$-valued character $\langle \phi | \cdot | \phi \rangle$ to the subgroup $G_{\mathcal K} \cap (\pm G_\phi)$ shows this holds iff $\exists g \in G_{\mathcal K} \setminus \{I\}$ with $g\phi = -\phi$. For $g = \theta X^a Z^b$ with $a \ne 0$, decomposing $c_j = B_{jj} + 2 d_j \pmod 4$ makes $Ba$ uniform on $\mathbb F_2^n$ (`S2321`) and $(-1)^{d \cdot a}$ an independent uniform sign, giving $\Pr[g\phi = -\phi] \le 2^{-(n+1)}$ (checked exactly $= 1/16$ over all $512$ phases at $n = 3$). Counting ordered isotropic bases + signs and dividing by $|\mathrm{GL}(d, 2)| > \frac14 2^{d^2}$ (since $\prod_{j=1}^\infty(1 - 2^{-j}) > \frac{147}{512} > \frac14$) gives strictly fewer than $2^{2dn+2}$ codimension-$d$ codes. The $2dn$ terms cancel in the union bound for $m = 2d+1$:
  $$\binom{s}{2d+1} 2^{2dn+2} (2^{d-n-1})^{2d+1} < 2^{(2d+1)(\log_2 s + d - 1) + 2 - n} < 2^{-(2d+2)}$$
  since $(2d+1)(\log_2 s + d - 1) + 2 + (2d+2) = (2d+1)(\log_2 s + d) + 3 \le (2d_{\max}+1)(\log_2 s + d_{\max}) + 3 < n$. Summing over $1 \le d \le d_{\max}$ gives $< \frac{1}{12}$. Adding the ray-collision probability $\le \binom{s}{2} 2^{-2n} < 2^{-19}$ ensures the $s$ phases of $\Phi$ are pairwise non-proportional.
- `(b)(1)`: With unit normalization $\delta_0 = |0^n\rangle$, $|U'_\alpha| = |G'_\alpha|/2^{t_\alpha} \ge 2^{d_* - t_\alpha}$, `S39483(a)` gives $\|\Pi_{\mathcal C'_\alpha}\delta_0\|^2 \le 2^{t_\alpha - d_*}$, and Cauchy–Schwarz on $\|u\|^2 = \sum \lambda_\alpha \langle \Pi_{\mathcal C'_\alpha}\delta_0, M_\alpha \delta_0\rangle$ yields `(b)(1)`.
- `(b)(2)`: Re-derived the 2-design proof of `S39690` for arbitrary proper subspaces $W \subsetneq (\mathbb C^2)^{\otimes n}$ ($d_W = 2^n - \dim W \ge 1$, $R = 2^{n-d_*}$): $\mathbb E[X_\alpha] \ge R_\alpha / \sqrt{M(R+1)}$, trace bound $\sum |\lambda_\alpha| R_\alpha \ge d_W$, and Cauchy–Schwarz against $Y = \|(I - P_W)s\|^2$ ($\mathbb E Y = d_W / M > 0$) yield $d_W/(R+1) = 2^{d_*}(1 - \dim W / 2^n)/(1 + 2^{d_* - n})$.

**Three edge-case fixes made in `S40761`:**
1. Added $\dim W < 2^n$ ($W \subsetneq (\mathbb C^2)^{\otimes n}$) to `(b)`: without it, at $W = (\mathbb C^2)^{\otimes n}$ the identity $I - P_W = 0$ holds vacuously (empty sum) while `(b)(2)`'s conclusion ("some $s_0$ with $(I - P_W)s_0 \ne 0$") is **false**.
2. Explicitly specified unit normalization $\delta_0 = |0^n\rangle$ ($\|\delta_0\| = 1$) in `(b)(1)` (resolving ambiguity against the report's unnormalized indicator $\delta_0 = \mathbf 1[x=0]$ of $L^2$ norm $2^{-n/2}$ in Section 1.3).
3. Added pairwise non-proportionality of $\Phi$ in `(a)`.

---

### 2.4 `S40640` (Bent two-arm chain) — **Correct**

- Re-derived $\widehat{\theta_0}(a) = 2^{-d/2}(-1)^{q(a)}$, $1 = 2^{-dL/2}\psi_L + u$ with $\|u\|_2^2 = 1 - 2^{-dL}$, orthonormality of $\{B_{k,a}\}$ and of $\{1\} \cup \{e_{k,b}\}$, cross-arm overlap $2^{-d(k+l)/2} \le 2^{-d}$, alternating rank $d(k+l) \ge 2d$, and exact spectrum $\{2^{-dL}, 2 - 2^{-dL}, 1^{s-2}\}$ (also checked numerically at $(d,L)=(2,1),(2,2)$).
- Re-derived Lemma 0.1, the characterization $\|P_{C_{d,L}}\chi\|_2^2 = 2^{-d(m-1)}$ forcing $\chi = \chi_b^{(1)}$ and $a \in A_{d,1}$ with $\mu/\nu = \pm 1$, and the two-circle / $c\mu_4$-square contradiction forcing every phase in $V_{d,L}$ into $A_{d,L}(x) \cup A_{d,L}(y)$.
- Re-derived the proper-flat fibre argument for stabilizer states ($D_{y_1} \cup D_{y_2} = (\mathbb F_2^d)^L \implies D^0$ hyperplane $\implies f \in A_{d,1}(x) + A_{d,1}(y)$) and the oblique+orthogonal projection $P_{A_{d,1}(x)^\perp} \Pi_x$ bound $\lambda_{\min}(G(S)) \le \frac{s}{2}\frac{1 - 2^{-dL}}{1 - 2^{-d(L-1)}} 2^{-d(L-1)} < \frac{2}{3} s \, 2^{-d(L-1)} < s \, 2^{-d(L-1)}$ for $L \ge 2$.
- Checked Clause (4) arithmetic for $s \ge 64, \mu \in (16/s, 1/4]$: $L \ge 2 \implies L > \frac{2}{3}(L+1)$ gives $s' > \frac23 s$ and $L > \frac{\mu s}{16}$, yielding $\lambda^* \le \frac{s}{2} 2^{-\frac{\mu s}{16}\log_2(1/\mu)}$. (At $s=64$ the interval $(1/4, 1/4]$ is empty, so Clause (4) is vacuously true there and non-vacuous for $s \ge 65$.)

---

### 2.5 `S40641` (Compressed chain on $\mathbb F_2^n$) — **Correct**

- Checked $\mathbb Z_4$-quadratic lift $[v \cdot x] \equiv \sum v_r x_r - 2\sum_{r<t} v_r v_t x_r x_t \pmod 4$, deterministic identity $1 - \beta\sum_{k=1}^L \alpha^{k-1} B_k = \alpha^L \psi_L$, and $\lambda_{\min} \le \frac{2^{-L}}{2 - 2^{-L}} < 2^{-(s-1)}$ for $L \ge 2$.
- Checked plateau counting carefully (including the subtle $+1$ at jump time $j_r$: a post-jump plateau $\{j_r, \dots, j_{r+1}-1\}$ of length $> m$, i.e. $\ge m+1$, still requires $m$ consecutive zeros $\ell_{j_r+1}\cdot a = \dots = \ell_{j_r+m}\cdot a = 0$!). Sequential conditioning on $H_a$ yields $\Pr[w_{r_1}=w_{r_2}=w_{r_3}=b \mid I] \le 2^{-3(n-1)}$ (in fact $0$ unless parities match $b\cdot a$). With $n \ge 9\log_2(2L)+14$, $\log_2(4L) \le (n-5)/9 < n/3 - 1$, so $m = n + \lceil\log_2(4L)\rceil < \frac43 n$ and $3m+1 \le 4n+1$.
- Checked rank growth of symmetric $A_t = A_{t-1} + \ell_{j+t}\ell_{j+t}^T$: symmetry gives $\mathrm{col}(A_{t-1}) = (\ker A_{t-1})^\perp$, so $\ell_{j+t} \notin \mathrm{col}(A_{t-1})$ yields $v \in \ker(A_{t-1})$ with $A_t v = \ell_{j+t}$ and $A_{t-1} w = A_t(w - (\ell_{j+t}\cdot w)v) \in \mathrm{col}(A_t)$, guaranteeing $\mathrm{rk}(A_t) = \mathrm{rk}(A_{t-1}) + 1$. Verified symmetric matrix $M = \sum_{r=j+1}^k \ell_r\ell_r^T$ matches `S3505` (both diagonal and off-diagonal), $(2x+3)^2 \le 16\cdot 2^x$ for $x \ge 2$, union bound $< \frac14 + \frac14 + \frac18 = \frac58 < 1$, and Gershgorin linear independence of $(1, B_1, \dots, B_L)$.

---

### 2.6 `S40642` (SDP relaxation $\tau_{\mathrm{sdp}}$) — **Correct**

- Strong duality verified via Slater's condition (primal: $w = 2$ on Fourier basis $+ \epsilon > 0$ elsewhere; dual: $Y = \frac12 I$). Atomic norm duality for $\Lambda_{\mathrm{fs}}$ matches the rank-$\le 1$ restriction of the dual SDP exactly.
- Operator Cauchy–Schwarz $|e_i\rangle\langle e_i| \preceq \Lambda_{\mathrm{fs}}(e_i)\sum |c_{i,\alpha}||\psi_{i,\alpha}\rangle\langle\psi_{i,\alpha}|$ gives $\tau_{\mathrm{sdp}}(V) \le \sum \xi_{\mathrm{fs}}(e_i) \le s\xi_{\mathrm{fs}}(V)$, and $P_V \preceq P_W = \Phi_P G(P)^{-1} \Phi_P^* \preceq \lambda^{-1}\Phi_P\Phi_P^*$ gives $\tau_{\mathrm{sdp}}(V) \le \tau(V)$. Applying `S4394(A)` gives $\tau_{\mathrm{sdp}}(V) \le s\, 2^{4\sqrt{s\log_2(2s)}}$ on every $s$-phase span (note $\dim V \le s$).
- Non-rounding at $\dim V = 1$: $\tau(\mathbb C v) \ge \mathrm{fs}(v)$ (since $\lambda_{\min}(G(P)) \le 1$), while $\|v_n\|^2 = 1 + 3\cdot 2^{-n} > 1$, $\Lambda_{\mathrm{fs}}(v_n) \le 2 \implies \tau_{\mathrm{sdp}}(\mathbb C v_n) < 4$, and $\mathrm{fs}(v_n) \ge \mathrm{fs}(|0^n\rangle) - 1$. Measure-zero union of proper phase-spanned subspaces on the hemisphere $\{\mathrm{Re}\langle +^n|\psi\rangle \ge 0\}$ gives $\mathrm{fs}(|\psi\rangle) = 2^n$, hence $\tau(\mathbb C w_n) \ge 2^n - 1$ for all $n \ge 1$.

---

### 2.7 `S40643` (Block-product superspace conditioning) — **Correct**

- Verified the local orthonormal phase basis lemma ($D_\ell^\dagger H D_\ell = \{+X^u : u \in U\}$, character basis on $U^\perp$, multiplied back by $\ell$), pairwise overlap $\le 2^{-1/2}$ of non-proportional full-support phases via `S3505`, active-block bound $|J| \le N_0$, the inequality $a(\lfloor(1 - 1/A)t\rfloor) \le a(t) - 1$ (since $a(t) \ge 1$ for all $t \ge 2, A \ge 2$), Pascal identity for $g(a, k) = \sum_{i=0}^a \binom{k}{i} c^i \le (1 + ck)^a$, and $m \le A\ln s$.
- Minor proof note: Step 2 should explicitly include the base case $t = 0$ ($W(\emptyset) = \{0\}, P(\emptyset) = \emptyset$) for the case when all strings in $L$ share the same letter $\ell$ at block $j$ so $L_{\ne\ell} = \emptyset$. Statement is 100% valid (and recovers `S4545` verbatim at $D_{\mathrm{loc}} = 2, A = 4$).

---

### 2.8 `S40647`–`S40650` (DAG reductions & `FID^{\mathrm{fs}}_\gamma`) — **Correct**

- **`S40647` (`S4580` $\Rightarrow$ `S39565`):** Verified $c > 0$ from $\tau(V) \ge \dim V = s$ on orthonormal character spans, `S2306(1)` ($r \le 2k - 1 < 2k$), Clifford invariance of $\xi$, and `S4547(1)`. Clean `assumes: [S4580]`, `concludes: [S39565]`, neither in `uses`.
- **`S40648` (OPEN `FID^{\mathrm{fs}}_\gamma`):** Full adversarial restatement & duplication check passed:
  - Non-vacuous ($\gamma = \frac12 + o(1)$ proved by `S4394(A)` + duality $F_{\mathrm{fs}} \ge \Lambda_{\mathrm{fs}}^{-2}$).
  - Calibrated against all known constructions (`S4532` powers: $s^{-2.137}$; `S4541`/`S40640`: $(s+1)^{-1}$; `S4545`/`S40643`: $2^{-O(\log^2 s)}$; `S4456`: $(s-1)^{-1}$).
  - Strictly distinct from existing ledger cards (searched `ledger/OBJECTS.md` and `ledger/cards/`): Round 51's un-adopted `S9092` (`FID_\gamma`) uses general stabilizer fidelity $F_S$, which does **not** imply `S39404` (since $F_S(|0^n\rangle) = 1$). `S39980` already uses the notation $F_{\mathrm{fs}}$ in the ledger and can be added to `related`.
  - Not equivalent to `S0023` or `S39404` (uniform over all $s$-phase sums; neither single-target conjecture is known to imply it).
  - Verified Gowers $U^3$ calibration: $\|2^{n/2}\delta_0\|_{U^3}^8 = 2^{-4n}(2^{n/2})^8 = 1$ with $F_{\mathrm{fs}} = 2^{-n}$; $\|T\|_{U^3}^8 = (14 - 2)/16 = 3/4$ (confirmed both by hand and numerically), so $\|T^{\otimes n}\|_{U^3} = (3/4)^{n/8} \approx 2^{-0.05188 n}$ vs $F_{\mathrm{fs}}(T^{\otimes n}) = ((2+\sqrt2)/4)^n \approx 2^{-0.2284 n}$.
- **`S40649` (`S40648` $\Rightarrow$ `{S0023, S39404}`):** Verified Clause (1) via `S2306(1)`, Clifford invariance and multiplicativity of $F_S$ on $T^{\otimes n}$ (`S2305`), $F_S \ge F_{\mathrm{fs}}$, and $(4 - 2\sqrt2)^{-1} = \frac{2+\sqrt2}{4}$ (accurately restricted to exact `S0023`, since $F_{\mathrm{fs}}$ on $P_V|T^{\otimes n}\rangle$ does not directly transfer to $F_S(|T^{\otimes n}\rangle)$). Verified Clause (2) via $F_{\mathrm{fs}}(|0^\ell\rangle) = 2^{-\ell} \implies A(s) \le Cs^\gamma$ and `S39401(i)` $\implies \mathrm{def}_D(g) < A(s) + 1 \le (C+1)s^\gamma$. Clean `assumes`/`concludes`.
- **`S40650` (`S4580` $\Rightarrow$ `S40648`):** Verified $c > 0$ and $F_{\mathrm{fs}}(|v\rangle) \ge 1/\tau(V) \ge 2^{-C s^c}$ by Cauchy–Schwarz on an optimal superspace phase basis (attained because $\mathrm{Stab}_n^{\mathrm{fs}}$ has finitely many rays). Clean `assumes`/`concludes`.

---

## 3 Replacement cards created in `cards-10/`

Assigned ID block: `S40760`–`S40799` (`S40762`–`S40799` unused).
1. `attacks/round62-dicke-beyond-32-25/cards-10/S40760-exact-3-cluster-symplectic-elimination-breaking-factor-two.md` — clean replacement for `S40645` (fixes $V_0 = \{(g_1, g_2) : \overline{g_1} + \overline{g_2} \in \overline{H_3}\}$, explicit $b'$ in Clause (3), and explicit full-support general-position triple $(|+^{2m}\rangle, |+i\rangle^{\otimes 2m}, (S_1\mathrm{CZ}_{12}|++\rangle)^{\otimes m})$ in Clause (4)).
2. `attacks/round62-dicke-beyond-32-25/cards-10/S40761-multi-cluster-codimension-barrier-symplectic-limit-sqrt-two-floor.md` — clean replacement for `S40646` (adds $\dim W < 2^n$ in `(b)(2)`, unit normalization $\delta_0 = |0^n\rangle$ in `(b)(1)`, and pairwise non-proportionality of $\Phi$ in `(a)`).

---

## 4 Sharpest next mathematical move

With `S40761` (`S40646`) sealing the last code-valued elimination door at $\gamma = 1/2$ (even for multi-cluster elimination) and `S40640`–`S40642` closing pairwise-overlap, list-level heavy-Pauli, and $\tau_{\mathrm{sdp}}$ black-box rounding leaf tests, the **single sharpest next move** is a direct **non-triangle-inequality / spectral attack on `FID^{\mathrm{fs}}_\gamma` (`S40648`)**: given a unit vector $f = \sum_{j=1}^s c_j \phi_j$ on $\mathbb F_2^n$ with tiny $F_{\mathrm{fs}}(f) = \delta$, exploit the fact that the $s$-phase Gram/frame matrix $G(\Phi)$ satisfies $1 = c^* G c$ while $\|G c\|_\infty \le \sqrt{\delta}$ (so every coordinate of $Gc$ is $\le \sqrt{\delta}$ simultaneously!) — or equivalently, investigate whether the *dual* of `S40642` (or higher-moment / non-code quadratic-phase averages like `S40644`'s $T = 2^{-r} U \Pi_{\mathcal M}$, which are **not** code projectors when $U \ne I$ and therefore sit outside `S40761(b)`!) can certify $F_{\mathrm{fs}}(f) \ge 2^{-C s^\gamma}$ without paying an $\ell_1$-norm triangle inequality.
