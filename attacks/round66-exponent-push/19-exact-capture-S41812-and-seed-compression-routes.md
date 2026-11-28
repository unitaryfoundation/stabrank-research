# Round 66 — Wave 2, Line 19: Attacking Exact Subadditive Capture (`S41673` / `S41812`) and Catalytic / Alternative-Magic-Seed Reductions Beyond `S41807`

**Date:** 2026-11-27  
**Target:**  
1. Attack Question `SA_T` (`S41673`) and its exact-exponent reduction `S41812` ($c_T \ge 0.2284$): test the first open case $(n, \dim W) = (5, 2)$, determine whether a weak or exact-only version of `S41812` exists using `S41570` / `S41809`, and push `SA_T` analytically as far as possible.  
2. Analyze alternative magic seeds ($|CCZ\rangle$, $|CS\rangle$, $|C^{d-1}Z\rangle$, $|F\rangle$, $|T_k\rangle$), multi-copy and catalytic conversion rates (including Gidney–Fowler catalysis and reverse rates $|T\rangle^{\otimes N} \to |CCZ\rangle^{\otimes m}, |CS\rangle^{\otimes m}$), and non-postselected / stabilizer-rank identities to determine whether any seed-compression route can beat `S41809` (`0.0133874`) or the `0.018828` partial-swap wall.

**Reproducible verification script:** [`verify_line19_certificates.py`](verify_line19_certificates.py) (exact `int` / `Fraction` arithmetic + exact circuit and Choi-normal-form checks; ran cleanly via `scripts/run_capped.py --gib 1 --floor 10`, peak RSS `0.05 GiB`, exit 0).

---

## Executive Summary & Verdict Table

### High-Level Verdict
1. **On `S41673` (`SA_T`) and `S41812` (Part I):**
   - **MAJOR POSITIVE PROGRESS ON `SA_T` (NO COUNTEREXAMPLE AT $\dim W = 2$ OR $n \le 6$):** We prove **unconditionally and purely analytically** that `SA_T` holds for **ALL 2-dimensional stabilizer spans on ALL $n \ge 1$ qubits** (**Theorem 1.2**: $\mathrm{cap}_W(T^{\otimes n}) < 2 F^n$ strictly for every $n \ge 1$ and every $\dim W = 2$), via a brand-new 15-line self-contained proof of the **Exact Second-Largest Stabilizer Fidelity of $|T\rangle^{\otimes n}$** (**Theorem 1.1**: $|\langle s, T^{\otimes n}\rangle|^2 \le \frac{1}{2} F^{n-2} = (12 - 8\sqrt 2) F^n$ for every $s \notin \{|+\rangle, |{+i}\rangle\}^{\otimes n}$). As an immediate corollary, **`SA_T` (`S41673`) is completely settled for both $n = 5$ (the first open case posed in `S41673`) AND $n = 6$** (**Corollary 1.3**), pushing the new first open case to $(n, \dim W) = (7, 3)$ (where $3 F^7 \approx 0.99023 < 1$). Independently, an exhaustive sweep over all $2,423,520$ five-qubit stabilizer states confirms $\max_{\dim W = 2} \mathrm{cap}_W(T^{\otimes 5}) = \frac{16}{8 + \sqrt 2} F^5 \approx 0.77000 < 0.90612 = 2 F^5$.
   - **STRUCTURAL OBSTRUCTION TO "EXACT-ONLY" `S41812`:** **Theorem 1.4** proves that *no* exact-only capture bound exists: ANY nontrivial bound $\mathrm{cap}_W(T^{\otimes m}) \le (\dim W) 2^{-\alpha m}$ ($\alpha > 0$, even $\alpha < 0.01339$) is 100% equivalent to fixed-error exponential approximate rank $\chi_\delta(T^{\otimes m}) \ge (1 - \delta^2) 2^{\alpha m}$, immediately solving both `S41800` and `S41583`. Conversely, exact exponential rank `S41809` ($c_T \ge 0.0133874$) controls only doubly-exponential near-misses (`S41579`), plane intersections (`S41660`), and magic-support sparsity (`S41663`).

2. **On Alternative Magic Seeds, Catalysis & Non-Postselected Reductions (Part II):**
   - **NEW +40.6% RECORD EXPONENTS FOR $|CCZ\rangle$, $|CS\rangle$, $|C^{d-1}Z\rangle$, AND *EVERY* NON-STABILIZER STATE (CONDITIONAL ONLY ON `S41801` & `S41567`, JUST LIKE `S41809`):** Preparing the unweighted partial-swap witness $U_\sigma$ directly from $|CCZ\rangle^{\otimes k}$ ($\tau_{CCZ} = 1$, zero mod-8/triply-evenness constraint, exact Poisson optimal code $C_0 = \mathbb F_2$) proves the exact-rational certificates (**Theorem 2.1**, verified by `verify_line19_certificates.py`):
     $$c_{CCZ} = c_{\mathrm{Toffoli}} \;\ge\; \frac{720}{19121} \;>\; \mathbf{0.0376549}, \qquad c_{CS} \;\ge\; \frac{360}{19121} \;>\; \mathbf{0.0188274}, \qquad c_{C^{d-1}Z} \;\ge\; \frac{720}{19121}\;\; (d \ge 3),$$
     and via `S0305`–`S0307` raises the **universal lower bound for EVERY non-stabilizer $d$-qubit state $|\psi\rangle$** (including the face state $|F\rangle$, higher Clifford-hierarchy states $|T_k\rangle$, $W_d$, and $D^d_k$) by **+40.6%** from $0.0044625$ to
     $$c_\psi \;\ge\; \frac{120}{19121} \;>\; \mathbf{0.0062758} \qquad (\forall\text{ non-stabilizer }\psi \in (\mathbb C^2)^{\otimes d},\ d \ge 1).$$
   - **SHARP NEGATIVE ON BEATING `S41809` / `0.018828` FOR $c_T$ VIA SEEDS OR CATALYSIS:**
     - **Nullity + Rényi-2 Catalysis Barrier (Theorem 2.2):** Stabilizer nullity $\nu$ is additive and monotone under arbitrary postselected Clifford maps, so **no catalyst $|\kappa\rangle$ of any size or entanglement** can break $N \ge \nu(V)$ (in particular, $T_{\mathrm{post}}^{\mathrm{cat}}(|CCZ\rangle^{\otimes m}) \ge 3m$, $T_{\mathrm{post}}^{\mathrm{cat}}(|CS\rangle^{\otimes m}) \ge 2m$, and $T_{\mathrm{post}}^{\mathrm{cat}}(V_h) \ge 2k$). Moreover, at nullity equality, the core non-stabilizer parts must be **unitarily Clifford-equivalent**, forcing equality of all additive stabilizer Rényi entropies $M_\alpha$ ($2^{-M_2}$ equals $\frac{3}{4}$ for $|T\rangle$, $\frac{7}{16}$ for $|CS\rangle$, $\frac{11}{32}$ for $|CCZ\rangle$, $\frac{2}{3}$ for $|F\rangle$). This strictly forbids $2m |T\rangle \to m |CS\rangle$, $3m |T\rangle \to m |CCZ\rangle$, $|CS\rangle \to 2|T\rangle$, $|CCZ\rangle \to 3|T\rangle$, $3|CS\rangle \to 2|CCZ\rangle$, and $3|F\rangle \to |CCZ\rangle$ even with postselection and arbitrary catalysts!
     - **Exact Plotkin–Tensor-Rank Barrier for $|CS\rangle^{\otimes m}$ (Theorem 2.3):** Every $Z$-checked / phase-polynomial circuit preparing $|CS\rangle^{\otimes m}$ from signed $|T\rangle / |T^\dagger\rangle$ states requires **$N \ge 3m$** (zero multi-copy compression below the single-copy cost $3$).
     - **Why seeds cannot push $c_T$ past `0.01339` / `0.01883` (Theorem 2.4):** Going via $|CCZ\rangle^{\otimes k}$ incurs $\tau \ge 3$ even at the impossible nullity floor $\gamma_{CCZ \leftarrow T} = 3$, capping $c_T \le 0.0376557/3 = 0.0125519 < 0.0133874$. Any single-shot or catalytic chain $|T\rangle^{\otimes N} \otimes |\kappa\rangle \to |\Phi\rangle^{\otimes M} \otimes |\kappa\rangle \to V_h$ composes to a single catalytic map $|T\rangle^{\otimes N} \otimes |\kappa\rangle \to V_h$, remaining trapped under $\tau \ge 2$ (`0.018828`). Exact rank upper bounds (`S0006`) strictly *weaken* lower bounds on $c_T$; only subexponential (or $\gamma < 0.03766(1 - \tau/2)$) multi-term linear combinations can bypass $\tau \ge 2$. Finally, exhaustive Choi-normal-form search proves the exact single-copy face-state costs $F_{\mathrm{post}}(|CCZ\rangle) = 6$ (matching `S0305` tightly) and $F_{\mathrm{post}}(|CS\rangle) \ge 5$.

### Summary Table of Main Results

| Result | Status | Exact Bound / Statement | Dependencies |
|---|---|---|---|
| **Theorem 1.1** (Second-largest stabilizer fidelity of $T^{\otimes n}$) | **PROVED** | $\forall s \notin \{|+\rangle, |{+i}\rangle\}^{\otimes n}$: $|\langle s, T^{\otimes n}\rangle|^2 \le \frac{1}{2} F^{n-2} = (12-8\sqrt 2)F^n$ ($n \ge 2$), unique up to $S_n \ltimes C^h$ | Self-contained (also re-proves `S4550`) |
| **Theorem 1.2** (`SA_T` for all $\dim W = 2$, all $n \ge 1$) | **PROVED** | $\forall n \ge 1,\ \forall \dim W = 2$: $\mathrm{cap}_W(T^{\otimes n}) < 2 F^n$ strictly | Theorem 1.1 (self-contained) |
| **Corollary 1.3** (`SA_T` for all $W$ at $n \le 6$) | **PROVED** | `S41673` holds for all $n \le 6$ (settles $(5,2)$ and $n=6$); new first open case $(7,3)$ | Theorem 1.2 |
| **Theorem 1.4** (Exact-to-approximate collapse of capture) | **PROVED** | $\mathrm{cap}_W(T^{\otimes m}) \le f(\dim W) \iff |\langle v, T^{\otimes m}\rangle|^2 \le f(\chi(v)) \iff \chi_\delta(T^{\otimes m}) \ge \min\{r: f(r)\ge 1-\delta^2\}$ | `S41671` (NORM-BASED) |
| **Theorem 2.1** (Direct $|CCZ\rangle^{\otimes k}$ witness & universal all-states lift) | **PROVED** | $c_{CCZ} = c_{\mathrm{Toffoli}} \ge \frac{720}{19121} > 0.0376549$; $c_{CS} \ge \frac{360}{19121} > 0.0188274$; $c_\psi \ge \frac{120}{19121} > 0.0062758$ ($\forall$ non-stab $\psi$) | `S41801`, `S41567`, `S0305`, `S0307` |
| **Theorem 2.2** (Choi normal form & Nullity-Equality + $M_\alpha$ catalysis barrier) | **PROVED** | $M(\Phi\otimes\kappa) = \lambda(\Psi\otimes\kappa)$ forces $\nu(\Phi)\ge\nu(\Psi)$, and at equality $M_\alpha(\Phi)=M_\alpha(\Psi)$ $\forall\alpha>0$; rules out $2m|T\rangle\to m|CS\rangle$, $3m|T\rangle\to m|CCZ\rangle$, $|CS\rangle\to 2|T\rangle$, etc. | Self-contained |
| **Theorem 2.3** (Plotkin–tensor-rank barrier for $Z$-checked $|CS\rangle^{\otimes m}$) | **PROVED** | Every $Z$-checked phase-polynomial circuit $|T\rangle^{\otimes N} \to |CS\rangle^{\otimes m}$ requires $N \ge 3m$ | Self-contained |
| **Theorem 2.4** (Seed-route barriers & exact face-state costs) | **PROVED** | $F_{\mathrm{post}}(|CCZ\rangle) = 6$, $F_{\mathrm{post}}(|CS\rangle) \ge 5$; seed/catalytic routes via $V_h$ stay $\le 0.018828$; $|CCZ\rangle^{\otimes k}$ route gives $c_T \le 0.01255$; upper bounds on $\chi(T^{\otimes k})$ cannot boost lower bounds on $c_T$ | Theorem 2.2 + `verify_line19_certificates.py` |

---

## Part I: Attacking Exact Subadditive Capture (`S41673` / `S41812`)

Throughout Part I, $\zeta = e^{i\pi/4}$, $|T\rangle = \frac{|0\rangle + \zeta|1\rangle}{\sqrt 2}$, $\rho = 2^{-1/2}$, $F = \cos^2(\pi/8) = \frac{2+\sqrt 2}{4} = \frac{1+\rho}{2} \approx 0.85355339$, $\xi = 1/F = 4 - 2\sqrt 2$, $\kappa = \frac{1-\rho}{1+\rho} = 3 - 2\sqrt 2$, and
$$\theta \;:=\; \frac{1}{2 F^2} \;=\; \frac{1}{2}\xi^2 \;=\; 12 - 8\sqrt 2 \;\approx\; 0.68629150.$$
Recall that the single-qubit Clifford $C = \frac{X + Y}{\sqrt 2}$ satisfies $C|T\rangle = |T\rangle$ (exact, no phase), swaps $|+\rangle \leftrightarrow |{+i}\rangle$ up to phase ($C|+\rangle = e^{-i\pi/4}|{+i}\rangle$), and acts by conjugation as $X \leftrightarrow Y$, $Z \mapsto -Z$. Thus $S_n \ltimes \{C^h : h \in \mathbb F_2^n\}$ acts transitively on $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$ while fixing $|T\rangle^{\otimes n}$ identically.

For an $n$-qubit stabilizer state $|s\rangle$, let $G(s) \subset \mathcal P_n$ be its signed abelian Pauli stabilizer group ($|G(s)| = 2^n$, every element of the form $\epsilon P$ with $\epsilon \in \{\pm 1\}$ and $P \in \{I, X, Y, Z\}^{\otimes n}$, containing no $-I^{\otimes n}$), so that $|s\rangle\langle s| = 2^{-n}\sum_{\epsilon P \in G(s)} \epsilon P$. Write $f(s) := |\langle s, T^{\otimes n}\rangle|^2$.

---

### 1.1 Exact Second-Largest Stabilizer Fidelity of $|T\rangle^{\otimes n}$

#### Theorem 1.1 (Exact Top-Two Stabilizer Fidelities of $|T\rangle^{\otimes n}$, All $n \ge 1$)
For every integer $n \ge 1$ and every $n$-qubit stabilizer state $|s\rangle$:
1. $f(s) \le F^n$, with equality **if and only if** $|s\rangle \in \{|+\rangle, |{+i}\rangle\}^{\otimes n}$ (up to global phase; $2^n$ states).
2. If $|s\rangle \notin \{|+\rangle, |{+i}\rangle\}^{\otimes n}$:
   - For $n = 1$, $f(s) \le \frac{1}{2} = \frac{1}{2F} F = (2 - \sqrt 2) F < \theta F$.
   - For every $n \ge 2$,
     $$\boxed{\;f(s) \;\le\; \frac{1}{2} F^{n-2} \;=\; \theta\, F^n \;=\; (12 - 8\sqrt 2)\, F^n,\;}$$
     with equality **if and only if** $|s\rangle$ is (up to global phase, qubit permutation, and $C^h$-symmetry) $\hat\sigma_0 \otimes |+\rangle^{\otimes (n-2)}$, where $\hat\sigma_0 = \frac{|00\rangle + i|11\rangle}{\sqrt 2}$ (with $C_1 \hat\sigma_0 \propto \hat\sigma_1 = \frac{|01\rangle + |10\rangle}{\sqrt 2}$; total count $2 \binom{n}{2} 2^{n-2} = n(n-1) 2^{n-2}$ states).

**Proof.**
We first derive the exact Pauli-trace identity for $f(s)$. On one qubit,
$$|T\rangle\langle T| = \frac{1}{2}\begin{pmatrix} 1 & \bar\zeta \\ \zeta & 1 \end{pmatrix} = \frac{1}{2}\bigl(I + \rho X + \rho Y\bigr).$$
Taking the $n$-fold tensor product and using $\mathrm{Tr}(P Q) = 2^n \delta_{P, Q}$ for $P, Q \in \{I, X, Y, Z\}^{\otimes n}$ gives
$$f(s) = \mathrm{Tr}\bigl(|s\rangle\langle s| (|T\rangle\langle T|)^{\otimes n}\bigr) = 2^{-n} \sum_{\substack{\epsilon P \in G(s) \\ P \in \{I, X, Y\}^{\otimes n}}} \epsilon \, \rho^{|P|}, \tag{1}$$
where $|P|$ denotes the Pauli weight (number of non-identity tensor factors in $P$).

We prove (1) and (2) jointly by induction on $n \ge 1$.

*Base case $n = 1$.* The six 1-qubit stabilizer states have fidelities $F$ ($|+\rangle, |{+i}\rangle$), $\frac{1}{2} = (2-\sqrt 2)F < \theta F$ ($|0\rangle, |1\rangle$), and $1 - F = (3 - 2\sqrt 2)F < \theta F$ ($|-\rangle, |{-i}\rangle$), since $2 - \sqrt 2 \approx 0.5858 < 0.6863 \approx 12 - 8\sqrt 2$. Thus both claims hold at $n = 1$ (with the stronger bound $f(s) \le \theta F$ for every $s \notin \{|+\rangle, |{+i}\rangle\}$).

*Inductive step ($n \ge 2$).* Assume both (1) and the bound $f(s') \le \theta F^{n-1}$ for every $s' \notin \{|+\rangle, |{+i}\rangle\}^{\otimes (n-1)}$ hold at $n - 1 \ge 1$. Fix an $n$-qubit stabilizer state $|s\rangle$ and set $S := \{\epsilon P \in G(s) : P \in \{I, X, Y\}^{\otimes n}\}$. Call qubit $j \in [n]$ *mixed-$XY$* if $S$ contains an element with $X$ at position $j$ and an element with $Y$ at position $j$.

*Case 1: No qubit is mixed-$XY$ in $S$.*  
For every $j \in [n]$, choose $P_j \in \{X_j, Y_j\}$ so that every element of $S$ has $j$-th factor in $\{I, P_j\}$. Then the unsigned part $\overline S$ of $S$ is the intersection of the unsigned group $\overline{G(s)}$ with the abelian group $A = \langle P_1, \dots, P_n \rangle \cong \mathbb F_2^n$, so $\overline S \le A$ is a subgroup of codimension $c := n - \dim_{\mathbb F_2} \overline S \ge 0$.
- *Subcase 1a ($c = 0$, i.e., $|\overline S| = 2^n$).* Then $G(s) = S = \langle \epsilon_1 P_1, \dots, \epsilon_n P_n \rangle$ for signs $\epsilon_j \in \{\pm 1\}$, so $|s\rangle$ is a product state in $\{|\pm\rangle, |\pm i\rangle\}^{\otimes n}$. If all $\epsilon_j = +1$, then $|s\rangle \in \{|+\rangle, |{+i}\rangle\}^{\otimes n}$ and $f(s) = F^n$. Otherwise at least one $\epsilon_j = -1$, so $f(s) \le (1 - F) F^{n-1} = \kappa F^n < \theta F^n$ strictly.
- *Subcase 1b ($c \ge 1$).* Identifying $A \cong \mathbb F_2^n$ and applying the triangle inequality in (1) followed by Poisson summation over $\overline S \le \mathbb F_2^n$ gives
  $$f(s) \le 2^{-n} \sum_{x \in \overline S} \rho^{|x|} = 2^{-n} \cdot \frac{|\overline S|}{2^n} \sum_{y \in \overline S^\perp} (1 + \rho)^{n - |y|} (1 - \rho)^{|y|} = F^n \cdot 2^{-c} \sum_{y \in \overline S^\perp} \kappa^{|y|}.$$
  Since $\dim_{\mathbb F_2} \overline S^\perp = c$, choosing $c$ pivot coordinates $J \subseteq [n]$ on which $\overline S^\perp \to \mathbb F_2^J$ is bijective gives $|y| \ge |\pi_J(y)|$ for every $y \in \overline S^\perp$, and since $\kappa \in (0, 1)$, $\sum_{y \in \overline S^\perp} \kappa^{|y|} \le (1 + \kappa)^c$. Hence
  $$f(s) \le \left(\frac{1 + \kappa}{2}\right)^c F^n = \left(\frac{1}{2 F}\right)^c F^n \le \frac{1}{2 F} F^n < \theta F^n \qquad (\text{strictly}).$$

*Case 2: Some qubit (WLOG qubit $1$) is mixed-$XY$ in $S$.*  
Consider the group homomorphism $\pi_1: G(s) \to \{I, X, Y, Z\}$ extracting the unsigned Pauli on qubit $1$. Since both $X$ and $Y$ lie in $\mathrm{im}(\pi_1)$, $\pi_1$ is surjective, partitioning $G(s) = G_I \sqcup G_X \sqcup G_Y \sqcup G_Z$ into four cosets of size $2^{n-2}$ each. Notice that neither $\pm X_1 \otimes I^{\otimes (n-1)}$ nor $\pm Y_1 \otimes I^{\otimes (n-1)}$ can lie in $G(s)$, since each anticommutes with every element of $G_Y$ or $G_X$, respectively.

Because elements of $G_I \cup G_X$ commute on all $n$ qubits and commute on qubit $1$, dropping the qubit-$1$ factor defines an injective group homomorphism $\phi_X: G_I \cup G_X \to \mathcal P_{n-1}$ ($\epsilon(I_1 \otimes Q) \mapsto \epsilon Q$, $\epsilon(X_1 \otimes Q) \mapsto \epsilon Q$) whose image $H_X$ is an abelian signed Pauli group of order $2^{n-1}$ containing no $-I^{\otimes(n-1)}$ (as $-I^{\otimes n}, -X_1 \otimes I^{\otimes(n-1)} \notin G(s)$). Flipping the sign on the nontrivial coset $G_X$ defines a second valid $(n-1)$-qubit stabilizer group $H_X'$. Repeating the identical construction on $G_I \cup G_Y$ produces valid $(n-1)$-qubit stabilizer groups $H_Y$ and $H_Y'$. Let $s_X, s_X', s_Y, s_Y'$ be the corresponding $(n-1)$-qubit stabilizer states.

For each coset $E \in \{G_I, G_X, G_Y\}$, define
$$\Sigma(E) := 2^{-(n-1)} \sum_{\substack{\epsilon(P_1 \otimes Q) \in E \\ Q \in \{I, X, Y\}^{\otimes (n-1)}}} \epsilon \, \rho^{|Q|}.$$
By (1) on $n - 1$ qubits, writing $a = \Sigma(G_I)$, $b = \Sigma(G_X)$, $c = \Sigma(G_Y)$, we have
$$f(s_X) = a + b, \qquad f(s_X') = a - b, \qquad f(s_Y) = a + c, \qquad f(s_Y') = a - c \qquad (\text{all } \ge 0).$$
Meanwhile, in (1) on $n$ qubits, elements of $G_Z$ have $Z$ on qubit $1$ and drop out, elements of $G_I$ have $I_1$, and elements of $G_X, G_Y$ acquire an extra factor $\rho$ from qubit $1$. Therefore,
$$f(s) = \frac{1}{2}\bigl(a + \rho b + \rho c\bigr) = \frac{1 + 2\rho}{8}\bigl(f(s_X) + f(s_Y)\bigr) - \frac{2\rho - 1}{8}\bigl(f(s_X') + f(s_Y')\bigr), \tag{2}$$
which holds identically since $2\cdot\frac{1+2\rho}{8} - 2\cdot\frac{2\rho - 1}{8} = \frac{1}{2}$ and $\frac{1+2\rho}{8} + \frac{2\rho - 1}{8} = \frac{\rho}{2}$.

- *Subcase 2a: At least one of $s_X, s_Y$ does not lie in $\{|+\rangle, |{+i}\rangle\}^{\otimes (n-1)}$.*  
  By the inductive hypothesis, $f(s_X) + f(s_Y) \le (1 + \theta) F^{n-1}$. Using $2\rho - 1 = \sqrt 2 - 1 > 0$, $f(s_X'), f(s_Y') \ge 0$, and the exact identity $\frac{1 + \sqrt 2}{8 F} = \frac{1 + \sqrt 2}{2(2 + \sqrt 2)} = \frac{1}{2\sqrt 2}$, equation (2) yields
  $$f(s) \le \frac{1 + \sqrt 2}{8}(1 + \theta) F^{n-1} = \frac{1 + \theta}{2\sqrt 2}\, F^n < \theta F^n,$$
  where the strict inequality $\frac{1 + \theta}{2\sqrt 2} < \theta$ is equivalent to $1 < (2\sqrt 2 - 1)(12 - 8\sqrt 2) = 32\sqrt 2 - 44 \iff 45 < 32\sqrt 2 \iff 2025 < 2048$.
- *Subcase 2b: Both $s_X$ and $s_Y$ lie in $\{|+\rangle, |{+i}\rangle\}^{\otimes (n-1)}$.*  
  Then $H_X = \langle +P_2, \dots, +P_n \rangle$ and $H_Y = \langle +Q_2, \dots, +Q_n \rangle$ with $P_j, Q_j \in \{X_j, Y_j\}$. Observe that $H_X \ne H_Y$ (if $\overline{H_X} = \overline{H_Y}$, then some $X_1 \otimes Q \in G_X$ and $\pm Y_1 \otimes Q \in G_Y$ would anticommute, contradicting commutativity of $G(s)$). Since $\phi_X(G_I) = \phi_Y(G_I) \subseteq H_X \cap H_Y$ has order $2^{n-2}$, we have $|H_X \cap H_Y| = 2^{n-2}$. Letting $T = \{j \in \{2, \dots, n\} : P_j \ne Q_j\}$, an element $\prod_{j=2}^n P_j^{u_j} \in H_X$ lies in $H_Y$ iff $u_j = 0$ for all $j \in T$, so $|H_X \cap H_Y| = 2^{n - 1 - |T|}$, forcing $|T| = 1$. Let $T = \{j_0\}$. Then $H_X'$ and $H_Y'$ flip the sign of $+P_{j_0}$ and $+Q_{j_0}$, respectively, so $f(s_X') = f(s_Y') = (1 - F) F^{n-2}$. Substituting into (2) gives
  $$f(s) = \frac{1+\sqrt 2}{4} F^{n-1} - \frac{\sqrt 2 - 1}{4}(1 - F) F^{n-2} = \frac{2\sqrt 2 F - (\sqrt 2 - 1)}{4} F^{n-2} = \frac{1}{2} F^{n-2} = \theta F^n,$$
  and $G(s) = \langle +X_1 P_{j_0},\, +Y_1 Q_{j_0},\, (+P_j)_{j \ne 1, j_0} \rangle$. The two choices $(P_{j_0}, Q_{j_0}) = (Y_{j_0}, X_{j_0})$ and $(X_{j_0}, Y_{j_0})$ yield $\hat\sigma_0 = \frac{|00\rangle + i|11\rangle}{\sqrt 2}$ (stabilizers $+XY, +YX, +ZZ$) and $\hat\sigma_1 = \frac{|01\rangle + |10\rangle}{\sqrt 2}$ (stabilizers $+XX, +YY, -ZZ$), respectively, tensored with $\{|+\rangle, |{+i}\rangle\}^{\otimes (n-2)}$. Counting choices of $\{1, j_0\}$, $\{\hat\sigma_0, \hat\sigma_1\}$, and the remaining $n - 2$ factors gives $2\binom{n}{2} 2^{n-2} = n(n-1) 2^{n-2}$ equality states. $\blacksquare$

*(Sanity check: on $n = 2, 3, 4, 5$, the formula $n(n-1) 2^{n-2}$ predicts $2, 12, 48, 160$ top-2 states of fidelity ratio $\theta \approx 0.686292$, matching our exhaustive enumeration of all $60, 1080, 36720, 2423520$ stabilizer states to the exact integer.)*

---

### 1.2 Complete Proof of `SA_T` for All 2-Dimensional Spans (All $n \ge 1$) and All $W$ at $n \le 6$

#### Theorem 1.2 (Universal Subadditive Capture for Every Pair of Stabilizer States, All $n \ge 1$)
For **every** integer $n \ge 1$ and **every** 2-dimensional stabilizer span $W = \mathrm{span}(s_1, s_2) \subseteq (\mathbb C^2)^{\otimes n}$ (for arbitrary, possibly entangled, linearly independent stabilizer states $s_1, s_2$),
$$\boxed{\;\mathrm{cap}_W(T^{\otimes n}) \;\le\; \max\!\left(\frac{2}{1 + 2^{-n/2}},\; \frac{121}{4} - 20\sqrt 2\right) F^n \;<\; 2 F^n.\;}$$
In particular, $\mathrm{cap}_W(T^{\otimes n}) < 2 F^n$ strictly for every $n \ge 1$ and every 2-dimensional stabilizer span $W$.

**Proof.**
Let $b_i = \langle s_i, T^{\otimes n}\rangle$, $f_i = |b_i|^2$, and $\gamma = \langle s_1, s_2\rangle$. Because $s_1, s_2$ are linearly independent $n$-qubit stabilizer states, either $\gamma = 0$ or $|\gamma| = 2^{-d/2}$ for an integer $d = n - \mathrm{rank}(G(s_1) \cap G(s_2)) \in \{1, \dots, n\}$. We exhaust all five cases.

- **Case 0 ($\gamma = 0$).** Then $\mathrm{cap}_W(T^{\otimes n}) = f_1 + f_2$. Every two states in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$ have overlap modulus $\ge 2^{-n/2} > 0$, so $s_1$ and $s_2$ cannot both lie in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$. By Theorem 1.1, $\mathrm{cap}_W(T^{\otimes n}) \le (1 + \theta) F^n < 1.6863\, F^n < 2 F^n$.

- **Case 1 ($d = 1$, i.e., $|\gamma| = 2^{-1/2}$).** Then $G_0 := G(s_1) \cap G(s_2)$ has rank $n - 1$, defining a 2-dimensional stabilizer code space $\mathcal C_0$ containing $s_1$ and $s_2$. Since $\dim \mathcal C_0 = 2 = \dim W$, we have $W = \mathcal C_0$, which admits an orthonormal basis $\{e_1, e_2\}$ of stabilizer states (extending $G_0$ by any $P \in G(s_1) \setminus G_0$ with signs $\pm 1$). Applying Case 0 to $\{e_1, e_2\}$ gives $\mathrm{cap}_W(T^{\otimes n}) \le (1 + \theta) F^n < 2 F^n$.

- **Case 2 ($d \ge 2$ and at least one of $s_1, s_2$ lies in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$).**  
  WLOG $s_1 \in \{|+\rangle, |{+i}\rangle\}^{\otimes n}$. Applying a Clifford symmetry $C^h$ (which fixes $|T\rangle^{\otimes n}$ and preserves stabilizer states and capture), we may assume $s_1 = |+\rangle^{\otimes n}$. Apply the unitary $H^{\otimes n}$ to all states:
  - $H^{\otimes n} s_1 = |0^n\rangle$;
  - $H|T\rangle = \frac{1+\zeta}{2}|0\rangle + \frac{1-\zeta}{2}|1\rangle = e^{i\pi/8}\bigl(\cos\frac{\pi}{8}|0\rangle - i\sin\frac{\pi}{8}|1\rangle\bigr) = e^{i\pi/8}\sqrt F\bigl(|0\rangle - i r|1\rangle\bigr)$, where $r := \tan(\pi/8) = \sqrt 2 - 1 \in (0, 1)$ satisfies $1 + r = \sqrt 2$. Thus
    $$H^{\otimes n}|T\rangle^{\otimes n} = e^{i n \pi/8} F^{n/2} \sum_{x \in \mathbb F_2^n} (-i r)^{|x|} |x\rangle.$$
  - Since $|\langle 0^n | H^{\otimes n} s_2 \rangle| = |\gamma| = 2^{-d/2} > 0$, the Dehaene–De Moor normal form implies that $H^{\otimes n} s_2$ is supported on a $d$-dimensional affine subspace containing $0^n$, hence a $d$-dimensional **linear** subspace $V \le \mathbb F_2^n$, with uniform modulus $2^{-d/2}$:
    $$H^{\otimes n} s_2 = 2^{-d/2} \sum_{x \in V} \epsilon(x) |x\rangle, \qquad |\epsilon(x)| = 1\;\;\forall x \in V.$$
  Orthogonalizing $H^{\otimes n} s_2$ against $|0^n\rangle$ yields the orthonormal basis $\{|0^n\rangle, |s_2^\perp\rangle\}$ of $H^{\otimes n} W$, where
  $$|s_2^\perp\rangle = \frac{H^{\otimes n} s_2 - \langle 0^n | H^{\otimes n} s_2\rangle |0^n\rangle}{\sqrt{1 - 2^{-d}}} = \frac{2^{-d/2}}{\sqrt{1 - 2^{-d}}} \sum_{x \in V \setminus \{0\}} \epsilon(x) |x\rangle.$$
  Choose $d$ pivot coordinates $J \subseteq [n]$ ($|J| = d$) such that the projection $\pi_J: V \to \mathbb F_2^J$ is a bijection. Then $|x| \ge |\pi_J(x)|$ for every $x \in V$, and since $0 < r < 1$,
  $$\left|\sum_{x \in V \setminus \{0\}} \overline{\epsilon(x)} (-i r)^{|x|}\right| \le \sum_{x \in V \setminus \{0\}} r^{|x|} \le \sum_{y \in \mathbb F_2^d \setminus \{0\}} r^{|y|} = (1 + r)^d - 1 = 2^{d/2} - 1.$$
  Therefore,
  $$\mathrm{cap}_W(T^{\otimes n}) = |\langle 0^n | H^{\otimes n} T^{\otimes n}\rangle|^2 + |\langle s_2^\perp | H^{\otimes n} T^{\otimes n}\rangle|^2 \le F^n \left(1 + \frac{(2^{d/2} - 1)^2}{2^d - 1}\right) = \frac{2 F^n}{1 + 2^{-d/2}} \le \frac{2 F^n}{1 + 2^{-n/2}} < 2 F^n.$$
  *(Remark: this bound is attained with exact equality by $\{|+\rangle^{\otimes n}, |{+i}\rangle^{\otimes d} \otimes |+\rangle^{\otimes (n-d)}\}$ and does not even use that $\epsilon(x)$ is quadratic!)*

- **Case 3 ($d \ge 4$ and neither $s_1$ nor $s_2$ lies in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$).**  
  By Theorem 1.1, $f_1, f_2 \le \theta F^n$. By the exact 2-state capture formula and Cauchy–Schwarz,
  $$\mathrm{cap}_W(T^{\otimes n}) = \frac{f_1 + f_2 - 2\mathrm{Re}(\bar b_1 \gamma b_2)}{1 - 2^{-d}} \le \frac{2\theta(1 + 2^{-d/2})}{1 - 2^{-d}} F^n = \frac{2\theta}{1 - 2^{-d/2}} F^n \le \frac{8\theta}{3} F^n < 2 F^n,$$
  since $\frac{8}{3}(12 - 8\sqrt 2) < 2 \iff 45 < 32\sqrt 2 \iff 2025 < 2048$.

- **Case 4 ($d = 2$ and neither $s_1$ nor $s_2$ lies in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$).**  
  Let $G_0 = G(s_1) \cap G(s_2)$ (rank $n - 2$) and let $\mathcal C_0$ be its 4-dimensional stabilizer code space. Choose a Clifford unitary $U \in \mathrm{Cl}_n$ mapping $G_0 \mapsto \langle +Z_3, \dots, +Z_n \rangle$ and $s_1 \mapsto |00\rangle |0^{n-2}\rangle$. Then $U s_2 = |\tilde s_2\rangle |0^{n-2}\rangle$ where $|\tilde s_2\rangle$ is a 2-qubit stabilizer state with $|\langle 00 | \tilde s_2\rangle| = 1/2$, hence full support on $\mathbb F_2^2$. Applying diagonal 2-qubit Cliffords ($Z, S, \mathrm{CZ}$, which all fix $|00\rangle$) sends $|\tilde s_2\rangle \mapsto |++\rangle$, so WLOG $U s_1 = |00\rangle|0^{n-2}\rangle$ and $U s_2 = |++\rangle|0^{n-2}\rangle$.

  Then $W$ has orthonormal basis $\{s_1, e_2\}$ with $U e_2 = \frac{1}{\sqrt 3}(|01\rangle + |10\rangle + |11\rangle)|0^{n-2}\rangle$. Define the three stabilizer states $a_1, a_2, a_3 \in \mathcal C_0$ by
  $$U a_1 = \frac{|01\rangle + |10\rangle}{\sqrt 2}|0^{n-2}\rangle, \qquad U a_2 = \frac{|01\rangle + |11\rangle}{\sqrt 2}|0^{n-2}\rangle, \qquad U a_3 = \frac{|10\rangle + |11\rangle}{\sqrt 2}|0^{n-2}\rangle.$$
  In the 3-dimensional subspace $\mathrm{span}(|01\rangle, |10\rangle, |11\rangle)$, direct matrix arithmetic gives
  $$\sum_{j=1}^3 |U a_j\rangle\langle U a_j| = \frac{1}{2}\begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix} = \frac{1}{2}(I_3 - |U e_2\rangle\langle U e_2|) + 2|U e_2\rangle\langle U e_2| \succeq 2|U e_2\rangle\langle U e_2|,$$
  whence the PSD operator bound
  $$P_W = |s_1\rangle\langle s_1| + |e_2\rangle\langle e_2| \;\preceq\; |s_1\rangle\langle s_1| + \frac{1}{2}\sum_{j=1}^3 |a_j\rangle\langle a_j|. \tag{3}$$
  Notice also that $|\langle a_i, a_j\rangle| = \frac{1}{2}$ for all $1 \le i < j \le 3$. Let $M$ be the number of states among $\{a_1, a_2, a_3\}$ that lie in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$.
  - *Subcase 4a ($M \ge 2$).* Say $a_1, a_2 \in \{|+\rangle, |{+i}\rangle\}^{\otimes n}$. Because $|\langle a_1, a_2\rangle| = 2^{-2/2}$, the product states $a_1, a_2$ differ on **exactly two** qubits (WLOG qubits $1, 2$) and agree on qubits $3, \dots, n$ (equal to some $|u\rangle \in \{|+\rangle, |{+i}\rangle\}^{\otimes(n-2)}$). An element of $G(a_1) \cap G(a_2)$ must be $I$ on qubits $1, 2$ and lie in $G(u)$ on qubits $3, \dots, n$, so $G(a_1) \cap G(a_2) = I_{12} \otimes G(u)$ has order $2^{n-2}$. Since $G_0 \subseteq G(a_1) \cap G(a_2)$ also has order $2^{n-2}$, we get $G_0 = I_{12} \otimes G(u)$ and $\mathcal C_0 = (\mathbb C^2)^{\otimes 2} \otimes |u\rangle$. Because $W \subseteq \mathcal C_0$,
    $$\mathrm{cap}_W(T^{\otimes n}) \le \mathrm{cap}_{\mathcal C_0}(T^{\otimes n}) = F^{n-2} = 2\theta F^n < 1.3726\, F^n < 2 F^n.$$
  - *Subcase 4b ($M \le 1$).* Taking the expectation of (3) on $|T\rangle^{\otimes n}$ and applying Theorem 1.1 to $s_1$ and the $\ge 2$ states among $\{a_1, a_2, a_3\}$ outside $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$ yields
    $$\mathrm{cap}_W(T^{\otimes n}) \le \theta F^n + \frac{1}{2}(1 + 2\theta) F^n = \left(\frac{1}{2} + 2\theta\right) F^n < 1.8726\, F^n < 2 F^n,$$
    since $\frac{1}{2} + 2(12 - 8\sqrt 2) < 2 \iff 45 < 32\sqrt 2 \iff 2025 < 2048$.

- **Case 5 ($d = 3$ and neither $s_1$ nor $s_2$ lies in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$).**  
  Let $G_0 = G(s_1) \cap G(s_2)$ (rank $n - 3$, code space $\mathcal C_0$ of dimension $8$). Exactly as in Case 4, choose $U \in \mathrm{Cl}_n$ mapping $\mathcal C_0 \to (\mathbb C^2)^{\otimes 3} \otimes |0^{n-3}\rangle$ with $U s_1 = |000\rangle|0^{n-3}\rangle$ and $U s_2 = |+++\rangle|0^{n-3}\rangle$ (using diagonal 3-qubit Cliffords $Z, S, \mathrm{CZ}$ to clear the phases of $U s_2$ on $\mathbb F_2^3$ while fixing $|000\rangle$). Then $W$ has orthonormal basis $\{s_1, e_2\}$ with $U e_2 = \frac{1}{\sqrt 7}\sum_{x \in \mathbb F_2^3 \setminus \{0\}} |x\rangle |0^{n-3}\rangle$.

  For each of the 7 nonzero vectors $a \in \mathbb F_2^3 \setminus \{0\}$, define the affine-plane stabilizer state $|h_a\rangle := \frac{1}{2}\sum_{x \in \mathbb F_2^3:\, a\cdot x = 1} |x\rangle$ (orthogonal to $|000\rangle$) and put $|\phi_a\rangle := U^\dagger(|h_a\rangle|0^{n-3}\rangle) \in \mathcal C_0$. Every $x \in \mathbb F_2^3 \setminus \{0\}$ satisfies $a \cdot x = 1$ for exactly $4$ choices of $a$, and every distinct pair $x \ne y \in \mathbb F_2^3 \setminus \{0\}$ satisfies $a \cdot x = a \cdot y = 1$ for exactly $2$ choices of $a$. Hence on $\mathbb C^{\mathbb F_2^3 \setminus \{0\}}$,
  $$\sum_{a \in \mathbb F_2^3 \setminus \{0\}} |h_a\rangle\langle h_a| = \frac{1}{2} I_7 + \frac{1}{2} J_7 = \frac{1}{2}(I_7 - |U e_2\rangle\langle U e_2|) + 4|U e_2\rangle\langle U e_2| \succeq 4|U e_2\rangle\langle U e_2|,$$
  giving the PSD operator bound
  $$P_W = |s_1\rangle\langle s_1| + |e_2\rangle\langle e_2| \;\preceq\; |s_1\rangle\langle s_1| + \frac{1}{4}\sum_{a \in \mathbb F_2^3 \setminus \{0\}} |\phi_a\rangle\langle \phi_a|. \tag{4}$$
  Moreover, for any distinct $a, a' \in \mathbb F_2^3 \setminus \{0\}$, the linear system $a \cdot x = 1, a' \cdot x = 1$ has $2$ solutions, so $|\langle \phi_a, \phi_{a'}\rangle| = \frac{2}{4} = \frac{1}{2}$. Let $M$ be the number of states among $\{|\phi_a\rangle : a \ne 0\}$ lying in $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$.
  - *Subcase 5a ($M \ge 2$).* Say $\phi_1, \phi_2 \in \{|+\rangle, |{+i}\rangle\}^{\otimes n}$. Because $|\langle \phi_1, \phi_2\rangle| = 2^{-2/2}$, they differ on exactly two qubits (WLOG $1, 2$) and agree on qubits $3, \dots, n$ (equal to $|u\rangle \in \{|+\rangle, |{+i}\rangle\}^{\otimes(n-2)}$, WLOG $|+\rangle^{\otimes(n-2)}$ by $C^h$-symmetry on $\{3, \dots, n\}$; note $n \ge d = 3$ so $n - 2 \ge 1$). Then $G_0 \subseteq G(\phi_1) \cap G(\phi_2) = I_{12} \otimes \langle +X_3, \dots, +X_n \rangle$. Since $|G_0| = 2^{n-3}$ and $|G(u)| = 2^{n-2}$, we have $G_0 = I_{12} \otimes G_0'$ where $G_0' = \{+X^w : w \cdot v = 0\}$ is an index-2 subgroup defined by a unique nonzero $v \in \mathbb F_2^{n-2} \setminus \{0\}$. Its stabilized subspace is $\mathcal C_0' = \mathrm{span}\bigl(|+\rangle^{\otimes(n-2)},\, Z^v |+\rangle^{\otimes(n-2)}\bigr)$ (orthonormal basis since $|v| \ge 1$). Therefore $\mathcal C_0 = (\mathbb C^2)^{\otimes 2} \otimes \mathcal C_0'$, and since $W \subseteq \mathcal C_0$,
    $$\mathrm{cap}_W(T^{\otimes n}) \le \mathrm{cap}_{\mathcal C_0}(T^{\otimes n}) = F^{n-2} + (1 - F)^{|v|} F^{n-2-|v|} \le F^{n-2} + (1 - F) F^{n-3} = F^{n-3} = \frac{1}{F^3} F^n < 2 F^n,$$
    since $F^3 > 1/2 \iff (2 + \sqrt 2)^3 = 20 + 14\sqrt 2 > 32 \iff 7\sqrt 2 > 6 \iff 98 > 36$.
  - *Subcase 5b ($M \le 1$).* Taking the expectation of (4) on $|T\rangle^{\otimes n}$ and applying Theorem 1.1 to $s_1$ and the $\ge 6$ states among $\{|\phi_a\rangle\}$ outside $\{|+\rangle, |{+i}\rangle\}^{\otimes n}$ yields
    $$\mathrm{cap}_W(T^{\otimes n}) \le \theta F^n + \frac{1}{4}(1 + 6\theta) F^n = \left(\frac{1}{4} + \frac{5}{2}\theta\right) F^n = \left(\frac{121}{4} - 20\sqrt 2\right) F^n < 1.9658\, F^n < 2 F^n,$$
    since $\frac{121}{4} - 20\sqrt 2 < 2 \iff 113 < 80\sqrt 2 \iff 12769 < 12800$. $\blacksquare$

#### Corollary 1.3 (Complete Settlement of `SA_T` / `S41673` for $n = 5$ and $n = 6$)
Question `SA_T` (`S41673`) holds for **every** stabilizer span $W \subseteq (\mathbb C^2)^{\otimes n}$ whenever $n \le 6$:
$$\mathrm{cap}_W(T^{\otimes n}) \;\le\; F^n \, \dim W \qquad \forall\, 1 \le n \le 6,\;\forall\text{ stabilizer spans } W.$$
The **new first open case** of `S41673` is $(n, \dim W) = (7, 3)$, where $3 F^7 = \frac{1014 + 717\sqrt 2}{2048} \approx 0.990230 < 1$.

**Proof.**
For $\dim W = 1$, this is Theorem 1.1(1) (`S4550`); for $\dim W = 2$, this is Theorem 1.2. For $\dim W \ge 3$ and $n \le 6$, we have $\mathrm{cap}_W(T^{\otimes n}) \le 1 < 3 F^6 \le 3 F^n \le (\dim W) F^n$, since $(2+\sqrt 2)^6 = 792 + 560\sqrt 2$ gives $3 F^6 = \frac{297 + 210\sqrt 2}{512} > 1 \iff 210\sqrt 2 > 215 \iff 88200 > 46225$. At $n = 7$, $3 F^7 = \frac{1014 + 717\sqrt 2}{2048} < 1 \iff 717\sqrt 2 < 1034 \iff 1028178 < 1069156$. $\blacksquare$

*(Independent computational confirmation & $(7,3)$ exploration: An exhaustive sweep over all $2,423,520$ stabilizer states on $n = 5$ qubits independently confirmed zero superadditive pairs and found exact maximum $\max_{\dim W = 2}\mathrm{cap}_W(T^{\otimes 5}) = \frac{16}{8+\sqrt 2} F^5 \approx 0.769998 = 0.849779 \cdot (2 F^5)$, attained by antipodal product states $\{|+\rangle^{\otimes 5}, |{+i}\rangle^{\otimes 5}\}$; every pair not both in $\{|+\rangle, |{+i}\rangle\}^{\otimes 5}$ achieved at most $0.74394 \cdot (2 F^5)$, and the highest anti-aligned pair achieved only $0.70311 \cdot (2 F^5)$. At the new first open case $(n, \dim W) = (7, 3)$, 50,000 random triples from a 306-state pool of high-fidelity product, cat, $\mathrm{RM}$-phase, and random sparse-graph stabilizer states yielded maximum capture $0.706821 = 0.713795 \cdot (3 F^7)$, attained by three product states in $\{|+\rangle, |{+i}\rangle\}^{\otimes 7}$ at pairwise Hamming distances $(5, 5, 4)$.)*

---

### 1.3 Structural Barrier: Exact-to-Approximate Collapse of `S41673` / `S41812`

Could one prove a *weaker* or *exact-only* version of `S41673` / `S41812` — for example, proving $\mathrm{cap}_W(T^{\otimes m}) \le (\dim W) 2^{-\alpha m}$ for some $\alpha \in (0.014, 0.2284)$ by combining exact exponential rank (`S41570` / `S41809`) with spectral or algebraic methods? The following theorem shows that any such bound is **strictly equivalent to fixed-error exponential approximate rank** (simultaneously solving `S41800` and `S41583`).

#### Theorem 1.4 (Exact-to-Approximate Collapse of All Capture Bounds — NORM-BASED)
Let $m \ge 1$ and let $f: \mathbb N \to (0, \infty)$ be any nondecreasing function. The following three statements are equivalent:
1. $\mathrm{cap}_W(T^{\otimes m}) \le f(\dim W)$ for every stabilizer span $W \subseteq (\mathbb C^2)^{\otimes m}$.
2. $|\langle v, T^{\otimes m}\rangle|^2 \le f(\chi(v))$ for every unit vector $v \in (\mathbb C^2)^{\otimes m}$.
3. $\chi_\delta(T^{\otimes m}) \ge \min\{r \in \mathbb N : f(r) \ge 1 - \delta^2\}$ for every $\delta \in (0, 1)$.

In particular, there is **no exact-only capture bound** of the form $\mathrm{cap}_W(T^{\otimes m}) \le (\dim W) 2^{-\alpha m}$ for any $\alpha > 0$: proving such a bound for *any* $\alpha > 0$ (even $\alpha < 0.01339$) immediately implies $\chi_\delta(T^{\otimes m}) \ge (1 - \delta^2) 2^{\alpha m}$ for all fixed $\delta \in (0, 1)$, settling both `S41800` and `S41583` (`TE`).

**Proof.**
$(1) \Rightarrow (2)$: Let $v \in (\mathbb C^2)^{\otimes m}$ be a unit vector with $r = \chi(v)$, and let $W$ be the span of a minimal exact stabilizer decomposition of $v$. Then $\dim W \le r$ and $v \in W$, so $|\langle v, T^{\otimes m}\rangle|^2 \le \|P_W T^{\otimes m}\|^2 = \mathrm{cap}_W(T^{\otimes m}) \le f(\dim W) \le f(r)$.  
$(2) \Rightarrow (3)$: Let $g$ be a vector of stabilizer rank $r = \chi_\delta(T^{\otimes m})$ with $\|g - T^{\otimes m}\| \le \delta < 1$. Its span $W$ satisfies $\|P_W T^{\otimes m}\|^2 = 1 - \mathrm{dist}(T^{\otimes m}, W)^2 \ge 1 - \delta^2 > 0$. The unit vector $v = P_W T^{\otimes m} / \|P_W T^{\otimes m}\| \in W$ has $\chi(v) \le r$ and $|\langle v, T^{\otimes m}\rangle|^2 = \|P_W T^{\otimes m}\|^2 \ge 1 - \delta^2$, so $f(r) \ge 1 - \delta^2$.  
$(3) \Rightarrow (1)$: Given any stabilizer span $W$ of dimension $r$ with $c = \mathrm{cap}_W(T^{\otimes m}) > 0$, if $c > f(r)$ then pick $\delta \in (0, 1)$ with $f(r) < 1 - \delta^2 < c$. Since $P_W T^{\otimes m} \in W$ has rank $\le r$ and $\|P_W T^{\otimes m} - T^{\otimes m}\|^2 = 1 - c < \delta^2$, we obtain $\chi_\delta(T^{\otimes m}) \le r$ while $\min\{r' : f(r') \ge 1 - \delta^2\} > r$, contradicting (3). $\blacksquare$

**What exact `S41809` ($c_T \ge 0.0133874$) *does* and *does not* imply for capture:**  
- *What it implies:* Combining `S41809` with `S41579`, `S41660`, and `S41663` (N5) yields: (i) if $\dim W = r < 2^{0.0133874 m}$, then $1 - \mathrm{cap}_W(T^{\otimes m}) \ge 2^{-2m(r+1)}$; (ii) if $W$ meets the plane $P_m = \mathrm{span}(T^{\otimes m}, (ZT)^{\otimes m})$ off the two cat axes $\sigma_0, \sigma_1$, then $\dim W \ge \frac{1}{2} 2^{0.0133874 m}$; (iii) every vector $g = \sum_S e_S T_S \in W$ with $e_\emptyset \ne 0$ has magic-basis support size $|\{S \ne \emptyset : e_S \ne 0\}| \ge \frac{2^{0.0133874 m}}{2 \dim W}$ and intersects every subspace $L \le \mathbb F_2^m$ of codimension $< 0.0133874 m - \log_2(\dim W)$.  
- *Why it stops short of `S41673` / `S41812`:* Restricting `S41673` only to spans $W \ni T^{\otimes m}$ ($\mathrm{cap}_W = 1$) collapses tautologically to $\chi(T^{\otimes m}) \ge 2^{\alpha m}$. Any capture bound away from $\mathrm{cap}_W = 1$ requires robustness of lower bounds under $\ell_2$-perturbations — which is broken both by postselection in `S41804`–`S41805` (exponentially small postselection amplitude) and by the lack of a known robust gap for the Euclidean spectral point `S41801` (`S41575` / `Conj RG`).

---

## Part II: Alternative Magic Seeds, Catalytic Conversions, and Non-Postselected Barriers

Let $|\mathrm{CCZ}\rangle = 2^{-3/2}\sum_{x \in \mathbb F_2^3} (-1)^{x_1 x_2 x_3} |x\rangle$, $|\mathrm{Toffoli}\rangle = (I \otimes I \otimes H)|\mathrm{CCZ}\rangle$, $|\mathrm{CS}\rangle = \frac{1}{2}(|00\rangle + |01\rangle + |10\rangle + i|11\rangle)$, $|C^{d-1}Z\rangle = 2^{-d/2}\sum_{x \in \mathbb F_2^d}(-1)^{x_1\cdots x_d}|x\rangle$ ($d \ge 3$), $|F\rangle = \frac{(1+\sqrt 3)|0\rangle + (1+i)|1\rangle}{\sqrt{6+2\sqrt 3}}$ (`S3611`), and $|T_k\rangle = \frac{|0\rangle + e^{i\pi/2^k}|1\rangle}{\sqrt 2}$ ($k \ge 2$, with $|T_2\rangle = |T\rangle$). For any nonzero $|\Phi\rangle$, $c_\Phi = \lim_{m\to\infty} m^{-1}\log_2 \chi(|\Phi\rangle^{\otimes m}) = \inf_{m \ge 1} m^{-1}\log_2 \chi(|\Phi\rangle^{\otimes m})$ (`S0300`).

For two multiqubit states $|\Phi\rangle$ and $|\Psi\rangle$, define the **postselected Clifford conversion cost** $\Phi_{\mathrm{post}}(|\Psi\rangle)$ as the least $N \ge 0$ such that there exists a postselected Clifford map $M$ (composition of Clifford unitaries, tensoring with stabilizer ancillas, and Pauli projective postselections) with $M|\Phi\rangle^{\otimes N} = \lambda |\Psi\rangle$ ($\lambda \ne 0$), and the **catalytic postselected cost** $\Phi_{\mathrm{post}}^{\mathrm{cat}}(|\Psi\rangle)$ as the least $N \ge 0$ such that there exists *some* nonzero multiqubit catalyst state $|\kappa\rangle$ (of arbitrary qubit count and entanglement) and a postselected Clifford map $M$ with $M(|\Phi\rangle^{\otimes N} \otimes |\kappa\rangle) = \lambda (|\Psi\rangle \otimes |\kappa\rangle)$ ($\lambda \ne 0$). We write $T_{\mathrm{post}} := |T\rangle_{\mathrm{post}}$ and $F_{\mathrm{post}} := |F\rangle_{\mathrm{post}}$.

---

### 2.1 Direct $|CCZ\rangle^{\otimes k}$ Witness & +40.6% Record Exponents for $c_{CCZ}, c_{CS}, c_{C^{d-1}Z}$ and All Non-Stabilizer States

#### Theorem 2.1 (Direct $|CCZ\rangle^{\otimes k}$ Partial-Swap Exponent and Universal All-States Lift)
Conditional only on the compatible planar Euclidean spectral point `S41801` and the tripartite BFG normal form `S41567` (the identical external inputs as `S41809`):
1. For every $u \in (0, 1)$, setting $v = \sqrt{1 - u^2}$, $\lambda(u) = \frac{2(1 - v)}{u + v}$, and $I_0(u) = 1 - \log_2\bigl(1 + 2^{-\lambda(u)}\bigr)$, whenever $0 < R' < I_0(u)$ and $0 < \frac{v}{1 + u - R'} < 1$:
   $$c_{CCZ} = c_{\mathrm{Toffoli}} \;\ge\; \frac{(1 - u)\, R'}{1 + u - R'}.$$
   Optimizing over $u \in (0, 1)$ achieves the exact binary-swap Poisson supremum $c_{CCZ} \ge 0.037655657\ldots$ (at $u^* \approx 0.656890$).
2. **Explicit Exact-Rational Certificates (for every integer $m \ge 1$):**
   $$\boxed{\;c_{CCZ} = c_{\mathrm{Toffoli}} \;\ge\; \frac{720}{19121} \;=\; 0.037654934\ldots \;>\; 0.0376549,\;}$$
   $$\boxed{\;c_{CS} \;\ge\; \frac{1}{2}\, c_{CCZ} \;\ge\; \frac{360}{19121} \;=\; 0.018827467\ldots \;>\; 0.0188274,\;}$$
   $$\boxed{\;c_{C^{d-1}Z} \;\ge\; c_{CCZ} \;\ge\; \frac{720}{19121} \qquad (\forall\, d \ge 3),\;}$$
   and for **every** non-stabilizer $d$-qubit state $|\psi\rangle \in (\mathbb C^2)^{\otimes d}$ ($d \ge 1$, including $|F\rangle$, $|T_k\rangle$, $|W_d\rangle$, $|D^d_j\rangle$):
   $$\boxed{\;c_\psi \;\ge\; \frac{1}{6}\, c_{CCZ} \;\ge\; \frac{120}{19121} \;=\; 0.006275822\ldots \;>\; 0.0062758.\;}$$
   Each of these improves the best prior lower bound derived from `S41809` ($2 c_T^{(\mathrm{S41809})} = 0.0267748$ for $c_{CCZ}$, $c_T^{(\mathrm{S41809})} = 0.0133874$ for $c_{CS}$, and $c_T^{(\mathrm{S41809})}/3 = 0.0044625$ for general $c_\psi$) by **$+40.6\%$**.

**Proof.**
*Part 1 (Direct preparation of $U_\sigma$ from $|CCZ\rangle^{\otimes k}$).* Fix $u \in (0, 1)$ and $0 < R' < I_0(u) = 1 - \log_2(1 + 2^{-\lambda(u)})$. For any integer $k \ge 1$, set $r = \lfloor k R' \rfloor$ and choose a uniformly random linear map $G: \mathbb F_2^r \to \mathbb F_2^k$ (independent uniform basis images). For each nonzero $a \in \mathbb F_2^r \setminus \{0\}$, $G(a)$ is uniform on $\mathbb F_2^k$, so
$$\mathbb E_G\left[\sum_{a \ne 0} 2^{-\lambda(u) |G(a)|}\right] = (2^r - 1)\left(\frac{1 + 2^{-\lambda(u)}}{2}\right)^k = (2^r - 1)\, 2^{-k I_0(u)} < 2^{-k(I_0(u) - R')} < 1.$$
Hence there exists a deterministic linear map $G$ whose image $H = \mathrm{im}(G) \le \mathbb F_2^k$ satisfies $E_k := \sum_{0 \ne h \in H} 2^{-\lambda(u)|h|} < 2^{-k(I_0(u) - R')} < 1$; since any nonzero kernel vector of $G$ would contribute $2^0 = 1$, $G$ is injective and $\dim H = r$.

By `S41802` (with $b_i = 1$ for all $i \in [k]$), every character projector $\Pi_\sigma = 2^{-r}\sum_{h \in H}\sigma(h) S_h$ satisfies $F_{S_4}(\Pi_\sigma) \ge (1 - E_k) F_{S_4}(I) > 0$, hence $\mathcal S_\sigma \ne \emptyset$ for all $\sigma \in \widehat H$; by pigeonhole on $\sum_\sigma |\mathcal S_\sigma| = 2^{2k}$, pick $\sigma \in \widehat H$ with $1 \le |\mathcal S_\sigma| \le 2^{2k - r}$.

Now prepare $U_\sigma = \sum_{v \in \mathcal S_\sigma} |B_v\rangle_{AB}|v\rangle_C$ (with **trivial phases $t_v \equiv 1$**, no triply-evenness required!) directly from $|CCZ\rangle^{\otimes k}$ by a single postselected Clifford circuit:
1. Start with $|CCZ\rangle^{\otimes k} = 2^{-3k/2}\sum_{x, y, z \in \mathbb F_2^k} (-1)^{\sum_{j=1}^k z_j x_j y_j} |x\rangle_A |y\rangle_B |z\rangle_{\mathrm{ctrl}}$.
2. Fix a basis $u^{(1)}, \dots, u^{(k - r)}$ of $H^\perp \le \mathbb F_2^k$ and project onto the $+1$ eigenspace of the commuting Pauli operators $I_A \otimes I_B \otimes Z^{u^{(t)}}$ ($t = 1, \dots, k - r$). This restricts the sum identically to $z \in H$.
3. Extend $\sigma: H \to \{\pm 1\}$ to a vector $s \in \mathbb F_2^k$ with $\sigma(z) = (-1)^{s \cdot z}$ for all $z \in H$, and postselect each control qubit $j \in [k]$ onto the $X$-eigenstate $\langle (-1)^{s_j}|_X = (\langle 0| + (-1)^{s_j}\langle 1|)/\sqrt 2$. By character orthogonality on $H$,
   $$\sum_{z \in H} (-1)^{s \cdot z + \sum_{j=1}^k z_j x_j y_j} = |H| \cdot \mathbf 1_{(x, y) \in \mathcal S_\sigma},$$
   leaving (up to nonzero scalar $2^{-2k}|H|$) the exact state $\sum_{v \in \mathcal S_\sigma} |v\rangle_{AB}$.
4. Copy $v = (x, y)$ by transversal CNOT into $|0\rangle^{\otimes 2k}_C$ and apply the single-pair Bell Clifford $U_{\mathrm{Bell}} = \mathrm{CNOT}_{A\to B}(H_A \otimes I_B)\mathrm{SWAP}_{AB}$ on each of the $k$ pairs in $AB$, producing $U_\sigma = \sum_{v \in \mathcal S_\sigma} |B_v\rangle_{AB}|v\rangle_C$.
5. Apply `S41805` linear hashing ($2k \to \ell = 2k - r + 1$) to obtain $V_h$ from $|CCZ\rangle^{\otimes k}$, so $\chi(V_h) \le \chi(|CCZ\rangle^{\otimes k})$.

Applying `S41806` (BFG tripartite stabilizer cap and two-copy transport with $\eta > 0$) gives
$$\log_2 \chi(|CCZ\rangle^{\otimes k}) \;\ge\; \frac{2k(1 - D_\eta)/\eta + W_4\log_2(1 - E_k)/(2\eta) - 2wk - (1 - w)\ell}{1 + w} - \log_2(2k + 1).$$
Fixing any $n \ge 1$ and letting $k \to \infty$ through multiples of $n$, submultiplicativity of $\chi(|CCZ\rangle^{\otimes k})$ (`S0300`) gives $n^{-1}\log_2\chi(|CCZ\rangle^{\otimes n}) \ge k^{-1}\log_2\chi(|CCZ\rangle^{\otimes k})$. Taking $k \to \infty$ at fixed $\eta > 0$ (since $E_k < 2^{-k(I_0(u)-R')} \to 0$), then sending $\eta \downarrow 0$, and optimizing $t = \frac{\sqrt{1-w^2}}{1+w} \in (0, 1)$ exactly as in `S41807` (with $K_0 = 1$, $T_0 = 1$, $\tau = 1$) yields $c_{CCZ} \ge \frac{(1 - u) R'}{1 + u - R'}$. Since $|\mathrm{Toffoli}\rangle = (I \otimes I \otimes H)|\mathrm{CCZ}\rangle$, $c_{\mathrm{Toffoli}} = c_{CCZ}$.

*Part 2 (Exact-rational certificate).* Choose the Pythagorean triple
$$u = \frac{48}{73}, \qquad v = \frac{55}{73} \qquad (48^2 + 55^2 = 5329 = 73^2), \qquad \lambda = \frac{2(73 - 55)}{48 + 55} = \frac{36}{103},$$
together with $q_0 = \frac{15697}{20000}$ and $R' = \frac{144}{877}$ ($1 - R' = \frac{733}{877}$). Two finite integer inequalities (verified exactly in `verify_line19_certificates.py`) certify $R' < I_0(u)$:
1. $2^{36} \cdot 15697^{103} > 20000^{103}$, which gives $2^{-\lambda} = 2^{-36/103} < \frac{15697}{20000} = q_0$;
2. $35697^{877} < 2^{733} \cdot 20000^{877}$, which gives $\log_2(1 + q_0) = \log_2\frac{35697}{20000} < \frac{733}{877}$, whence $I_0(u) = 1 - \log_2(1 + 2^{-\lambda}) > 1 - \log_2(1 + q_0) > 1 - \frac{733}{877} = \frac{144}{877} = R'$.

The optimizer is interior: $t_* = \frac{v}{1 + u - R'} = \frac{55/73}{121/73 - 144/877} = \frac{9647}{19121} \in (0, 1)$, and
$$c_{CCZ} \;\ge\; \frac{(1 - 48/73)(144/877)}{1 + 48/73 - 144/877} \;=\; \frac{3600}{95605} \;=\; \frac{720}{19121} \;>\; 0.0376549.$$

*Part 3 ($c_{CS} \ge \frac{1}{2} c_{CCZ}$ via exact 2-$|CS\rangle$ unitary synthesis of $|CCZ\rangle$).* Start from $|+\rangle_a|+\rangle_b|+\rangle_c = 2^{-3/2}\sum_{a,b,c \in \mathbb F_2}|a, b, c\rangle$, apply $CS^\dagger_{c, b}$, then $\mathrm{CNOT}_{a \to c}$, then $CS_{c, b}$, then $\mathrm{CNOT}_{a \to c}$. Using the integer identity $(a \oplus c) - c = a - 2ac$, the resulting phase on $|a, b, c\rangle$ is
$$i^{(a \oplus c)b - c b} = i^{(a - 2ac)b} = i^{ab} (-1)^{abc}.$$
Applying $H_c$ maps $2^{-1/2}\sum_{c=0}^1 (-1)^{c(z + ab)} = \sqrt 2\,\delta_{z, ab}$, leaving $\frac{1}{2}\sum_{a,b \in \mathbb F_2} i^{ab} |a, b, ab\rangle$. Since $z = ab$, applying the single-qubit Clifford $S^\dagger_z$ cancels $i^{ab}$ identically, leaving $|\mathrm{Toffoli}\rangle = (I \otimes I \otimes H)|\mathrm{CCZ}\rangle$; one final $H_z$ yields $|\mathrm{CCZ}\rangle$. Because $CS$ and $CS^\dagger = (I \otimes Z) CS$ are teleported by Clifford + Pauli postselection consuming one copy of $|CS\rangle$ each, we obtain $\chi(|CCZ\rangle^{\otimes m}) \le \chi(|CS\rangle^{\otimes 2m})$ for all $m \ge 1$, hence $c_{CS} \ge \frac{1}{2} c_{CCZ} \ge \frac{360}{19121}$.

*Part 4 ($c_{C^{d-1}Z}$ and universal all-states lift).* Postselecting the last $d - 3$ qubits of $|C^{d-1}Z\rangle$ onto $\langle 1|^{\otimes(d-3)}$ yields $|CCZ\rangle$, so $c_{C^{d-1}Z} \ge c_{CCZ} \ge \frac{720}{19121}$. Finally, for any non-stabilizer state $|\phi\rangle \in (\mathbb C^2)^{\otimes d}$ ($d \ge 1$), `S0307` (Lemma 3) supplies a postselected Clifford map $|\phi\rangle \mapsto |\psi\rangle$ to a non-stabilizer single-qubit state $|\psi\rangle$, and `S0305` (machine-checked in Lean) gives $\chi(|CCZ\rangle^{\otimes k}) \le \chi(|\psi\rangle^{\otimes 6k}) \le \chi(|\phi\rangle^{\otimes 6k})$ for all $k \ge 1$. Taking $k^{-1}\log_2$ and $k \to \infty$ gives $c_\phi \ge \frac{1}{6} c_{CCZ} \ge \frac{120}{19121} > 0.0062758$. $\blacksquare$

*(Remark: For completeness, one copy of $|CS\rangle$ plus a single catalyst $|T\rangle$ also produces $|T^\dagger\rangle \otimes |T\rangle$ unitarily via $\mathrm{CNOT}_{1\to 2}\mathrm{CZ}_{1,2}\mathrm{CS}_{1,2}(|+\rangle_1 \otimes |T\rangle_2) = \mathrm{C}(X Z S)_{1\to 2}(|+\rangle_1 \otimes |T\rangle_2) = |T^\dagger\rangle_1 \otimes |T\rangle_2$ (since $X Z S|T\rangle = \bar\zeta |T\rangle$, verified to $7.85 \times 10^{-17}$), proving $\chi(|T\rangle^{\otimes (m+1)}) \le 2\chi(|CS\rangle^{\otimes m})$ and $c_{CS} \ge c_T$. Our direct bound $c_{CS} \ge 0.0188274$ beats this catalytic transfer from `S41809` by $+40.6\%$.)*

---

### 2.2 Choi-State Normal Form & Nullity-Equality Rigidity via Stabilizer Rényi Entropy $M_\alpha$ (Universal Catalysis Barrier)

Recall the **stabilizer nullity** $\nu(|\psi\rangle) := n - \log_2 |G(|\psi\rangle)| \in \{0, 1, \dots, n\}$ for any nonzero $|\psi\rangle \in (\mathbb C^2)^{\otimes n}$, and the **stabilizer Rényi-$\alpha$ entropy** (Leone–Oliviero–Hamma 2022) for any unit vector $|\psi\rangle \in (\mathbb C^2)^{\otimes n}$ and real $\alpha > 0, \alpha \ne 1$:
$$M_\alpha(|\psi\rangle) \;:=\; \frac{1}{1 - \alpha} \log_2\!\left(\frac{1}{2^n} \sum_{P \in \{I, X, Y, Z\}^{\otimes n}} |\langle \psi | P | \psi \rangle|^{2\alpha}\right).$$
Let us record three elementary, exact properties of $\nu$ and $M_\alpha$:
- **Exact additivity:** For any nonzero $|\psi\rangle \in (\mathbb C^2)^{\otimes n_1}$ and $|\phi\rangle \in (\mathbb C^2)^{\otimes n_2}$, $P_1 \otimes P_2$ stabilizes $|\psi\rangle \otimes |\phi\rangle$ iff $P_1|\psi\rangle = \pm|\psi\rangle$ and $P_2|\phi\rangle = \pm|\phi\rangle$ (with matching signs), so $|G(\psi \otimes \phi)| = |G(\psi)|\cdot|G(\phi)|$ and $\nu(\psi \otimes \phi) = \nu(\psi) + \nu(\phi)$. Similarly, $|\langle \psi \otimes \phi | P_1 \otimes P_2 | \psi \otimes \phi\rangle|^{2\alpha} = |\langle \psi|P_1|\psi\rangle|^{2\alpha} |\langle \phi|P_2|\phi\rangle|^{2\alpha}$ factors the sum identically, so $M_\alpha(\psi \otimes \phi) = M_\alpha(\psi) + M_\alpha(\phi)$ for **all** states (including arbitrarily entangled catalysts!).
- **Clifford & stabilizer-ancilla invariance:** Both $\nu$ and $M_\alpha$ are invariant under Clifford unitaries (which permute $\{I,X,Y,Z\}^{\otimes n}$ up to signs) and under tensoring with $|0\rangle$ (since $|\langle 0|P|0\rangle|^{2\alpha}$ equals $1$ on $I, Z$ and $0$ on $X, Y$, contributing $2/2 = 1$).
- **Monotonicity of $\nu$:** $\nu(M|\Phi\rangle) \le \nu(|\Phi\rangle)$ for every postselected Clifford map $M$ with $M|\Phi\rangle \ne 0$ (tensoring with $|0\rangle$ and Clifford unitaries preserve $\nu$; projective Pauli measurement $\frac{I+P}{2}$ either leaves $G$ unchanged, adds $P$ to $G$ decreasing $\nu$ by $1$, or replaces one anticommuting generator by $P$ leaving $|G|$ unchanged; discarding a measured $|0\rangle$ qubit preserves $\nu$).

#### Theorem 2.2 (Choi-State Normal Form and Nullity-Equality Rigidity Under Arbitrary Catalysis)
Let $M: (\mathbb C^2)^{\otimes n} \to (\mathbb C^2)^{\otimes k}$ be any postselected Clifford map such that $|\Psi\rangle := M|\Phi\rangle \ne 0$.
1. **(Choi-State Normal Form for Maximal-Nullity Targets.)** Suppose $\nu(|\Psi\rangle) = k$ (i.e., $G(|\Psi\rangle) = \{I\}$). Then $n \ge k$, and up to a nonzero scalar,
   $$M \;=\; \lambda \, U_{\mathrm{dec}}\, \Pi_{\mathcal H},$$
   where $\mathcal H \le \mathcal P_n$ is a rank-$(n - k)$ signed abelian Pauli stabilizer group (containing no $-I$), $\Pi_{\mathcal H} = 2^{-(n-k)}\sum_{P \in \mathcal H} P$ is the orthogonal projector onto its $2^k$-dimensional code space $\mathcal C_{\mathcal H}$, and $U_{\mathrm{dec}}: \mathcal C_{\mathcal H} \xrightarrow{\sim} (\mathbb C^2)^{\otimes k}$ is a unitary Clifford decoder. Equivalently, $\Pi_{\mathcal H}|\Phi\rangle$ is unitarily Clifford-equivalent to $|\Psi\rangle \otimes |0\rangle^{\otimes (n-k)}$.
2. **(Nullity-Equality Rigidity & $M_\alpha$ Catalysis Obstruction.)** For arbitrary nonzero $|\Phi\rangle, |\Psi\rangle$ with $|\Psi\rangle = M|\Phi\rangle$:
   - $\nu(|\Psi\rangle) \le \nu(|\Phi\rangle)$.
   - If $\nu(|\Psi\rangle) = \nu(|\Phi\rangle) = \nu_0$, then the core non-stabilizer factors $|\Phi_0\rangle, |\Psi_0\rangle \in (\mathbb C^2)^{\otimes \nu_0}$ (obtained by Clifford-factoring out $n - \nu_0$ and $k - \nu_0$ stabilizer $|0\rangle$'s) are **unitarily Clifford-equivalent**: $|\Psi_0\rangle = U_C |\Phi_0\rangle$ for some $U_C \in \mathrm{Cl}_{\nu_0}$.
   - Consequently, if there exists **any** catalytic postselected Clifford conversion $|\Phi\rangle^{\otimes m} \otimes |\kappa\rangle \xrightarrow{\text{Clifford+post}} |\Psi\rangle^{\otimes m'} \otimes |\kappa\rangle$ (for an **arbitrary** nonzero catalyst $|\kappa\rangle$ of arbitrary qubit count and entanglement), then
     $$m\,\nu(|\Phi\rangle) \;\ge\; m'\,\nu(|\Psi\rangle), \qquad\text{and}\qquad m\,\nu(|\Phi\rangle) = m'\,\nu(|\Psi\rangle) \implies m\,M_\alpha(|\Phi\rangle) = m'\,M_\alpha(|\Psi\rangle)\;\;\forall\, \alpha > 0.$$

**Proof.**
*Part 1.* Let $|S_M\rangle = (I_n \otimes M)\sum_{w \in \mathbb F_2^n}|w\rangle_{\mathrm{in}}|w\rangle_{\mathrm{in}'}$ be the nonzero $(n+k)$-qubit Choi stabilizer state of $M$, with signed stabilizer group $\mathcal G$ of rank $n + k$. Consider the unsigned projections $\pi_{\mathrm{in}}: \mathcal G \to \overline{\mathcal P}_n$ and $\pi_{\mathrm{out}}: \mathcal G \to \overline{\mathcal P}_k$. Every $I_{\mathrm{in}} \otimes P_{\mathrm{out}} \in \ker(\pi_{\mathrm{in}})$ stabilizes $|\Psi\rangle = M|\Phi\rangle$ (upon contracting the input leg with $\langle \Phi^*|$); since $G(|\Psi\rangle) = \{I\}$, we have $\ker(\pi_{\mathrm{in}}) = \{I\}$, so $\mathrm{rank}(\mathrm{im}\,\pi_{\mathrm{in}}) = n + k \le 2n$, giving $n \ge k$.

Let $\mathcal H := \ker(\pi_{\mathrm{out}}) = \{P_{\mathrm{in}} \otimes I_{\mathrm{out}} \in \mathcal G\}$, viewed as a signed abelian subgroup of $\mathcal P_n$ (containing no $-I$ since $-I \notin \mathcal G$). By rank-nullity on $\pi_{\mathrm{out}}$, $\mathrm{rank}(\mathcal H) \ge (n + k) - 2k = n - k$. On the other hand, commutativity of $\mathcal G$ implies that every element of $\mathcal H$ commutes with every element of $\mathrm{im}(\pi_{\mathrm{in}})$, so $\overline{\mathcal H} \subseteq \mathrm{im}(\pi_{\mathrm{in}})^\perp$, whose rank is $2n - (n + k) = n - k$. Thus $\mathrm{rank}(\mathcal H) = n - k$, $\overline{\mathcal H} = \mathrm{im}(\pi_{\mathrm{in}})^\perp$, and $\pi_{\mathrm{out}}: \mathcal G \to \overline{\mathcal P}_k$ is surjective. Because $P \otimes I \in \mathcal G \iff M P^T = M$ (and taking complex conjugates on the real/symmetric Pauli basis adjusts only the fixed signs of $Y$ factors, yielding the conjugate stabilizer group $\mathcal H^*$), $M$ factors through $\Pi_{\mathcal H^*}$ and intertwines the full $k$-qubit logical Pauli group $(\mathcal H^*)^\perp / \mathcal H^* \cong \overline{\mathcal P}_k$ isomorphically with $\overline{\mathcal P}_k$. By Schur's lemma on the irreducible representation of $\mathcal P_k$, $M = \lambda\, U_{\mathrm{dec}}\, \Pi_{\mathcal H^*}$ for a unitary Clifford decoder $U_{\mathrm{dec}}: \mathcal C_{\mathcal H^*} \xrightarrow{\sim} (\mathbb C^2)^{\otimes k}$. (Relabeling $\mathcal H^*$ as $\mathcal H$ gives the statement.)

*Part 2.* Factor out maximal stabilizer states by Clifford unitaries: $U_1|\Phi\rangle = |\Phi_0\rangle \otimes |0\rangle^{\otimes (n - \nu(\Phi))}$ and $U_2|\Psi\rangle = |\Psi_0\rangle \otimes |0\rangle^{\otimes (k - \nu(\Psi))}$, where $\nu(|\Phi_0\rangle) = \nu(|\Phi\rangle)$ and $\nu(|\Psi_0\rangle) = \nu(|\Psi\rangle)$. Composing $M$ with $U_1^\dagger$, $U_2$, and $\langle 0|^{\otimes (k - \nu(\Psi))}$ induces a postselected Clifford map $M_0: (\mathbb C^2)^{\otimes \nu(\Phi)} \to (\mathbb C^2)^{\otimes \nu(\Psi)}$ sending $|\Phi_0\rangle \mapsto \lambda|\Psi_0\rangle$ ($\lambda \ne 0$). When $\nu(|\Phi\rangle) = \nu(|\Psi\rangle) = \nu_0$, Part 1 applies to $M_0$ with $n = k = \nu_0$: $\mathcal H$ has rank $\nu_0 - \nu_0 = 0$, so $\Pi_{\mathcal H} = I$ and $M_0 = \lambda U_{\mathrm{dec}}$ with $U_{\mathrm{dec}} \in \mathrm{Cl}_{\nu_0}$, proving $|\Psi_0\rangle = U_{\mathrm{dec}}|\Phi_0\rangle$.

For the catalytic claim, apply $\nu$ to $M(|\Phi\rangle^{\otimes m} \otimes |\kappa\rangle) = \lambda(|\Psi\rangle^{\otimes m'} \otimes |\kappa\rangle)$: additivity gives $m'\nu(\Psi) + \nu(\kappa) \le m\nu(\Phi) + \nu(\kappa)$, hence $m'\nu(\Psi) \le m\nu(\Phi)$. At equality, the core parts of $|\Phi\rangle^{\otimes m} \otimes |\kappa\rangle$ and $|\Psi\rangle^{\otimes m'} \otimes |\kappa\rangle$ are unitarily Clifford-equivalent, so their $M_\alpha$ values agree for all $\alpha > 0$:
$$m M_\alpha(|\Phi\rangle) + M_\alpha(|\kappa\rangle) = m' M_\alpha(|\Psi\rangle) + M_\alpha(|\kappa\rangle) \implies m M_\alpha(|\Phi\rangle) = m' M_\alpha(|\Psi\rangle). \qquad \blacksquare$$

#### Corollary 2.2 (Exact $M_2$ Table and Impossibility of Nullity-Tight Catalytic Conversions)
Direct evaluation of Pauli expectation values (verified to $10^{-14}$ in `verify_line19_certificates.py`) gives the exact rational values of $2^{-M_2(|\psi\rangle)} = 2^{-n}\sum_P |\langle \psi|P|\psi\rangle|^4$:

| Magic Seed $|\psi\rangle$ | Qubits $n$ | Nullity $\nu$ | Exact $2^{-M_2(|\psi\rangle)}$ | Exact $M_2(|\psi\rangle)$ |
|---|---:|---:|---:|---:|
| $|T\rangle$ | 1 | 1 | $3/4$ | $\log_2(4/3) \approx 0.415037$ |
| $|F\rangle$ | 1 | 1 | $2/3$ | $\log_2(3/2) \approx 0.584963$ |
| $|CS\rangle$ | 2 | 2 | $7/16$ | $\log_2(16/7) \approx 1.192645$ |
| $|CCZ\rangle$ | 3 | 3 | $11/32$ | $\log_2(32/11) \approx 1.540568$ |

By Theorem 2.2(2), **for every integer $m \ge 1$ and every arbitrary catalyst $|\kappa\rangle$**:
1. $T_{\mathrm{post}}^{\mathrm{cat}}(|CS\rangle^{\otimes m}) \ge 2m + 1$ (since $(3/4)^2 = 9/16 \ne 7/16$).
2. $T_{\mathrm{post}}^{\mathrm{cat}}(|CCZ\rangle^{\otimes m}) \ge 3m + 1$ (since $(3/4)^3 = 27/64 \ne 11/32$).
3. No catalytic postselected Clifford conversion achieves $|CS\rangle^{\otimes m} \to |T\rangle^{\otimes 2m}$, $|CCZ\rangle^{\otimes m} \to |T\rangle^{\otimes 3m}$, $|CS\rangle^{\otimes 3m} \to |CCZ\rangle^{\otimes 2m}$ ($(7/16)^3 \ne (11/32)^2$), $|F\rangle^{\otimes 2m} \to |CS\rangle^{\otimes m}$ ($(2/3)^2 = 4/9 \ne 7/16$), or $|F\rangle^{\otimes 3m} \to |CCZ\rangle^{\otimes m}$ ($(2/3)^3 = 8/27 \ne 11/32$).
4. **Catalysis immunity of the partial-swap barrier:** Because $\nu(V_h) = 2k$ (Line 09 Thm 2.2 / Line 04 Thm 1), **no catalytic postselected Clifford preparation** $|T\rangle^{\otimes N} \otimes |\kappa\rangle \to V_h \otimes |\kappa\rangle$ can achieve $N < 2k$, and achieving $N = 2k$ catalytically is impossible unless $M_\alpha(|\Psi_\sigma\rangle) = 2k\,M_\alpha(|T\rangle)$ for all $\alpha > 0$.

---

### 2.3 Exact Plotkin–Tensor-Rank Barrier for $Z$-Checked $|T\rangle^{\otimes N} \to |CS\rangle^{\otimes m}$

Can $|CS\rangle^{\otimes m}$ be prepared asymptotically from fewer than $3m$ copies of $|T\rangle$ via $Z$-checked phase polynomials (beating single-copy $T_{\mathrm{post}}(|CS\rangle) = 3$)? We prove a sharp, self-contained negative.

#### Theorem 2.3 (Exact $N \ge 3m$ Barrier for All $Z$-Checked / Phase-Polynomial Preparations of $|CS\rangle^{\otimes m}$)
Suppose a $Z$-checked / phase-polynomial circuit starts from $N$ signed $T$-states $\bigotimes_{j=1}^N |T^{s_j}\rangle$ ($s_j \in \{+1, -1\}$, arbitrary $|+\rangle$ ancillas, arbitrary $Z$-checks, CNOT decoding, and arbitrary diagonal Cliffords $Z, S, \mathrm{CZ}$) and prepares $|CS\rangle^{\otimes m}$ on $2m$ qubits (up to global phase). That is, there exist affine-linear forms $\ell_j(x) = a^{(j)} \cdot x \oplus c_j$ on $x \in \mathbb F_2^{2m}$, a linear form $L$, and a quadratic form $Q$ such that
$$\sum_{j=1}^N s_j \ell_j(x) + 2 L(x) + 4 Q(x) \;\equiv\; 2 \sum_{r=1}^m x_{2r-1} x_{2r} \pmod 8 \qquad \forall\, x \in \mathbb F_2^{2m}. \tag{5}$$
Then
$$\boxed{\;N \;\ge\; 3 m,\;}$$
matching the single-copy preparation $T_{\mathrm{post}}(|CS\rangle) = 3$ with **zero multi-copy savings**.

**Proof.**
Flipping $c_j = 1$ replaces $\ell_j(x) \mapsto 1 - \ell_j(x)$, which merely negates $s_j \mapsto -s_j$ up to a constant global phase; thus WLOG $c_j = 0$, $\ell_j(x) = a^{(j)} \cdot x \pmod 2$. For any integer $k = |\mathrm{supp}(a^{(j)}) \cap \mathrm{supp}(x)| \ge 0$, the binomial expansion of $(1 - 2)^k = (-1)^k$ gives
$$k \bmod 2 = \frac{1 - (-1)^k}{2} = \sum_{t=1}^k (-1)^{t-1} 2^{t-1} \binom{k}{t} \;\equiv\; \binom{k}{1} - 2\binom{k}{2} + 4\binom{k}{3} \pmod 8.$$
Hence, as a multilinear polynomial over $\mathbb Z / 8\mathbb Z$,
$$\ell_j(x) \;\equiv\; \sum_{p=1}^{2m} a^{(j)}_p x_p - 2 \sum_{1 \le p < q \le 2m} a^{(j)}_p a^{(j)}_q x_p x_q + 4 \sum_{1 \le p < q < r \le 2m} a^{(j)}_p a^{(j)}_q a^{(j)}_r x_p x_q x_r \pmod 8.$$
Since multilinear representations of functions $\mathbb F_2^{2m} \to \mathbb Z / 8\mathbb Z$ are unique, equating coefficients in (5) at degree $1 \pmod 2$, degree $2 \pmod 4$, and degree $3 \pmod 8$ (using $s_j \equiv 1 \pmod 2$) yields three exact $\mathbb F_2$ identities:
$$\sum_{j=1}^N a^{(j)}_p = 0, \qquad \sum_{j=1}^N a^{(j)}_p a^{(j)}_q = (J_{2m})_{p,q}\;\;(p < q), \qquad \sum_{j=1}^N a^{(j)}_p a^{(j)}_q a^{(j)}_r = 0\;\;(p < q < r),$$
where $J_{2m} = \bigoplus_{r=1}^m \begin{pmatrix}0&1\\1&0\end{pmatrix}$ is the standard symplectic matrix.

Define the symmetric $\mathbb F_2$ 3-tensor $T_{p, q, r} := \sum_{j=1}^N a^{(j)}_p a^{(j)}_q a^{(j)}_r \pmod 2$. Because $(a^{(j)}_p)^2 = a^{(j)}_p$ in $\mathbb F_2$, we have $T_{p,p,p} = 0$, $T_{p,p,q} = T_{p,q,p} = T_{q,p,p} = (J_{2m})_{p,q}$ for $p \ne q$, and $T_{p,q,r} = 0$ for distinct $p,q,r$. For any $u = (\alpha_1, \beta_1, \dots, \alpha_m, \beta_m) \in \mathbb F_2^{2m}$, contract the third index of $T$ with $u$ to form the $2m \times 2m$ matrix $T(u)_{p,q} := \sum_{r=1}^{2m} T_{p,q,r} u_r$:
- Diagonal: $T(u)_{p,p} = (J_{2m} u)_p$.
- Off-diagonal ($p \ne q$): $T(u)_{p,q} = (J_{2m})_{p,q}(u_p + u_q)$.

Thus $T(u)$ is block-diagonal with $r$-th $2 \times 2$ block $\begin{pmatrix}\beta_r & \alpha_r + \beta_r \\ \alpha_r + \beta_r & \alpha_r\end{pmatrix}$, whose $\mathbb F_2$-determinant is $\alpha_r \beta_r + (\alpha_r + \beta_r)^2 = \alpha_r + \beta_r + \alpha_r \beta_r = \alpha_r \vee \beta_r$. Consequently,
$$\mathrm{rank}_{\mathbb F_2}\bigl(T(u)\bigr) \;=\; 2 \cdot \mathrm{wt}_4(u), \qquad \mathrm{wt}_4(u) := \#\bigl\{r \in [m] : (\alpha_r, \beta_r) \ne (0, 0)\bigr\}.$$
On the other hand, $T(u) = \sum_{j=1}^N (a^{(j)} \cdot u)\, a^{(j)} (a^{(j)})^T$ is a sum of $\mathrm{wt}(Au)$ rank-$1$ matrices over $\mathbb F_2$ (where $A \in \mathbb F_2^{N \times 2m}$ has rows $a^{(j)}$), so by subadditivity of matrix rank,
$$\mathrm{wt}(A u) \;\ge\; \mathrm{rank}_{\mathbb F_2}(T(u)) \;=\; 2 \cdot \mathrm{wt}_4(u) \qquad \forall\, u \in \mathbb F_2^{2m}.$$
Averaging over uniformly random $u \in \mathbb F_2^{2m}$ (every row $a^{(j)}$ satisfies $\Pr_u[a^{(j)} \cdot u = 1] \le \frac{1}{2}$, while $\Pr[(\alpha_r, \beta_r) \ne (0, 0)] = \frac{3}{4}$):
$$\frac{N}{2} \;\ge\; \mathbb E_u[\mathrm{wt}(A u)] \;\ge\; \mathbb E_u[2 \cdot \mathrm{wt}_4(u)] \;=\; 2 \cdot \frac{3}{4} m \;=\; \frac{3}{2} m \implies N \;\ge\; 3 m. \qquad \blacksquare$$

*(Remark on deterministic vs. general postselected conversions: For deterministic adaptive Clifford synthesis of $|CS\rangle^{\otimes m}$ from $|T\rangle^{\otimes N}$, stabilizer extent monotonicity (noting $F_{\mathrm{stab}}(|CS\rangle) = 5/8$, verified over all 60 2-qubit stabilizer states) gives a near-3 floor $\log_2(8/5)/\log_2(4 - 2\sqrt 2) \approx 2.9682 m$ (conditional on multiplicativity of $\xi(|CS\rangle^{\otimes m})$, BBCCGH 2019), and for $|CCZ\rangle^{\otimes m}$ gives $\log_2(16/9)/\log_2(4 - 2\sqrt 2) \approx 3.6336 m$. For general non-diagonal postselected Clifford synthesis $|T\rangle^{\otimes N} \to |CS\rangle^{\otimes m}$ or $|CCZ\rangle^{\otimes m}$, determining whether the asymptotic postselected rates $\lim_{m\to\infty} T_{\mathrm{post}}(|CS\rangle^{\otimes m})/m \in [2, 3]$ and $\lim_{m\to\infty} T_{\mathrm{post}}(|CCZ\rangle^{\otimes m})/m \in [3, 4]$ are strictly below $3$ and $4$ remains open, though Theorem 2.4 below proves that neither can beat `0.0133874` via $|CCZ\rangle^{\otimes k}$ or `0.018828` via $V_h$.)*

---

### 2.4 Complete Magic-Seed Conversion Atlas, Exact Face-State Costs, and Non-Postselected Barriers

#### Theorem 2.4 (Complete Conversion Atlas, Exact Face-State Costs, and Seed/Rank Barriers for $c_T$)
1. **Exact Two-Sided Exponent Relations:**
   $$2 c_T \;\le\; c_{CCZ} = c_{\mathrm{Toffoli}} \;\le\; 4 c_T, \qquad \max\!\left(c_T,\; \frac{1}{2} c_{CCZ}\right) \;\le\; c_{CS} \;\le\; \min\!\left(3 c_T,\; \frac{3}{2} c_{CCZ}\right),$$
   $$c_{CCZ} \;\le\; c_{C^{d-1}Z} \;\le\; (d - 2) c_{CCZ} \;\le\; 4(d - 2) c_T \quad (\forall\, d \ge 3),$$
   $$\frac{1}{6} c_{CCZ} \;\le\; c_F \;\le\; \min\!\left(4 c_T,\; \frac{3}{8}\right), \qquad \max\!\left(\frac{1}{6} c_{CCZ},\; 2^{-(k-2)} c_T\right) \;\le\; c_{T_k} \;\le\; 4 c_T \quad (\forall\, k \ge 3).$$
2. **Exact Single-Copy Face-State Conversion Costs:**
   $$F_{\mathrm{post}}(|CCZ\rangle) \;=\; 6 \qquad\text{and}\qquad F_{\mathrm{post}}(|CS\rangle) \;\ge\; 5.$$
3. **Impossibility of Beating `S41809` / `0.018828` for $c_T$ via Single-Shot or Catalytic Seed Chains:**
   - Any postselected or catalytic reduction $|T\rangle^{\otimes N} \otimes |\kappa\rangle \to |\Phi\rangle^{\otimes M} \otimes |\kappa\rangle \to V_h$ composes to a single catalytic postselected Clifford map $|T\rangle^{\otimes N} \otimes |\kappa\rangle \to V_h$, hence obeys $N \ge \nu(V_h) = 2k$ (Theorem 2.2) and cannot surpass the binary partial-swap Poisson ceiling `0.0188278` (Line 09 Thm 3.2).
   - In particular, converting Theorem 2.1's direct $|CCZ\rangle^{\otimes k}$ bound ($c_{CCZ} \ge 0.0376556$) back to $c_T$ via *any* postselected or catalytic $|T\rangle^{\otimes N} \to |CCZ\rangle^{\otimes k}$ conversion gives at most $c_T \ge c_{CCZ} / 3 \le 0.0125519 < 0.0133874$ (strictly below `S41809`), because $N \ge 3k$ ($\tau \ge 3$) whereas `S41804` already achieves $\tau \approx 2.57 < 3$ directly from $|T\rangle$.
   - By `S3614` (and the identical Galois obstruction $\zeta_{2^{k+1}} \notin \mathbb Q(\zeta_8)$ for $k \ge 3$), no single postselected Clifford map converts $|T\rangle^{\otimes N}$ into $|F\rangle^{\otimes m}$ or $|T_k\rangle^{\otimes m}$ ($k \ge 3$).
4. **Why Exact Stabilizer-Rank Upper Bounds (`S0006`) Cannot Boost Lower Bounds on $c_T$, and the Exact Multi-Term Linear-Combination Threshold:**
   - Suppose $\chi(|T\rangle^{\otimes N}) \ge 2^{c_{\mathrm{low}} N - o(N)}$ and $\chi(|T\rangle^{\otimes a}) \le 2^{c_{\mathrm{up}} a + o(a)}$ with $c_{\mathrm{up}} \ge c_T \ge c_{\mathrm{low}}$. Dividing by submultiplicativity $\chi(|T\rangle^{\otimes (N - a)}) \ge \chi(|T\rangle^{\otimes N}) / \chi(|T\rangle^{\otimes a})$ at $a = \theta N$ ($\theta \in [0, 1)$) gives the lower exponent $\frac{c_{\mathrm{low}} - \theta c_{\mathrm{up}}}{1 - \theta} \le c_{\mathrm{low}}$, which is strictly worse whenever $\theta > 0$ and $c_{\mathrm{up}} > c_{\mathrm{low}}$.
   - Conversely, writing a partial-swap witness $V_h$ (with spectral exponent $\beta \le 0.0376557$ per pair) as an $M$-term linear combination $V_h = \sum_{j=1}^M M_j |T\rangle^{\otimes \tau k}$ with $M = 2^{\gamma k}$ yields $c_T \ge \frac{\beta - \gamma}{\tau}$, which beats the single-shot ceiling `0.0188278` ($\beta/2$) if and only if $\tau < 2$ and $\gamma < \beta(1 - \tau/2) < 0.0376557$.

**Proof.**
*Part 1.*
- $2 c_T \le c_{CCZ}$ is `S0305` (Gidney–Fowler catalysis); $c_{CCZ} \le 4 c_T$ follows from Gidney's 4-$T$ preparation of $|CCZ\rangle$: on $|T\rangle |T^\dagger\rangle |T^\dagger\rangle |T\rangle$, a single $Z^{\otimes 4}$ parity check restricts to $(c, a\oplus c, b\oplus c, a\oplus b\oplus c)$, giving phase $\omega^{c - (a\oplus c) - (b\oplus c) + (a\oplus b\oplus c)} = (-i)^{ab}(-1)^{abc}$; applying $H_c$ yields $\sum_{a,b} (-i)^{ab} |a, b, ab\rangle$, and $S$ on the third qubit yields $|\mathrm{Toffoli}\rangle = (I\otimes I\otimes H)|\mathrm{CCZ}\rangle$.
- $c_{CS} \ge c_T$ and $c_{CS} \ge \frac{1}{2} c_{CCZ}$ were proved in Section 2.1; $c_{CS} \le 3 c_T$ follows from the 3-$T$ parity check $Z_1 Z_2 Z_3$ on $|T\rangle|T\rangle|T^\dagger\rangle$ (since $a + b - (a\oplus b) = 2ab \implies \omega^{a+b-(a\oplus b)} = i^{ab}$); combining with $2 c_T \le c_{CCZ}$ gives $c_{CS} \le 3 c_T \le \frac{3}{2} c_{CCZ}$.
- For $d \ge 3$, $|C^{d-1}Z\rangle$ is synthesized from $d - 2$ copies of $|CCZ\rangle$ by a temporary-AND ladder ($a_1 = x_1 x_2, \dots, a_{d-3} = a_{d-4} x_{d-2}$, apply $CCZ(a_{d-3}, x_{d-1}, x_d)$, uncompute $a_{d-3}, \dots, a_1$ by $X$-measurement + Clifford CZ fixup, zero extra $|CCZ\rangle$'s), giving $c_{C^{d-1}Z} \le (d - 2) c_{CCZ} \le 4(d - 2) c_T$; postselecting $d - 3$ controls onto $|1\rangle$ gives $c_{C^{d-1}Z} \ge c_{CCZ}$.
- For $|F\rangle$: $c_F \ge \frac{1}{6} c_{CCZ}$ is Theorem 2.1, $c_F \le 4 c_T$ is `S0304`, and $c_F \le 3/8$ is `S3612` / `S4315`.
- For $|T_k\rangle$ ($k \ge 3$): projecting $|T_k\rangle^{\otimes 2^{k-2}}$ onto $x_1 = \dots = x_{2^{k-2}}$ via $Z_1 Z_j$ checks and uncomputing via CNOTs gives $|T\rangle \otimes |0\rangle^{\otimes(2^{k-2}-1)}$, so $c_{T_k} \ge 2^{-(k-2)} c_T$ (at $k = 3$, $\frac{1}{2} c_T \ge 0.0066937 > 0.0062758$; for all $k \ge 4$, Theorem 2.1's $\frac{1}{6} c_{CCZ} > 0.0062758$ strictly dominates $2^{-(k-2)} c_T$).

*Part 2 (Exact single-copy face-state costs).*  
Since $\nu(|CS\rangle) = 2$ and $\nu(|CCZ\rangle) = 3$, Theorem 2.2(1) reduces every postselected Clifford map $|F\rangle^{\otimes n} \to |\Psi\rangle$ ($|\Psi\rangle \in \{|CS\rangle, |CCZ\rangle\}$) to a rank-$(n - \nu(\Psi))$ signed abelian Pauli subgroup $\mathcal H \le \mathcal P_n$ such that $\Pi_{\mathcal H}|F\rangle^{\otimes n}$ is unitarily Clifford-equivalent to $|\Psi\rangle \otimes |0\rangle^{\otimes (n - \nu(\Psi))}$. Because $2^{-M_2}$ and $|G|$ are exact Clifford invariants taking values $(7/16, 2^{n-2})$ on $|CS\rangle \otimes |0^{n-2}\rangle$ and $(11/32, 2^{n-3})$ on $|CCZ\rangle \otimes |0^{n-3}\rangle$:
- $n = 2$ ($|CS\rangle$) and $n = 3$ ($|CCZ\rangle$) are already excluded by Corollary 2.2(3).
- $n = 3 \to |CS\rangle$ (all 126 signed rank-1 Pauli projectors) and $n = 4 \to |CCZ\rangle$ (all 510 signed rank-1 Pauli projectors) are checked exhaustively in `verify_line19_certificates.py`, yielding $\min |2^{-M_2} - \text{target}| \ge 0.006944$ and $0.007712$, respectively.
- $n = 4 \to |CS\rangle$ and $n = 5 \to |CCZ\rangle$: the Clifford symmetry group $S_n \times \langle (SH)^{\otimes n}\rangle$ fixes $|F\rangle^{\otimes n}$ up to global phase (with $SH$ cycling $X \to Z \to Y \to X$). Every rank-2 subgroup $\mathcal H = \langle g_1 P_1, g_2 P_2 \rangle$ can be moved so $P_1$ lies in one of the $12$ ($n = 4$) or $19$ ($n = 5$) canonical $S_n \times \mathbb Z_3$ orbits, while $P_2$ runs over all commuting non-identity Paulis and $g_1, g_2 \in \{\pm 1\}$. Exhaustive checking in `verify_line19_certificates.py` (6,044 projections for $n = 4$ and 38,756 for $n = 5$) verifies $\min |2^{-M_2} - 7/16| \ge 0.006944$ (among all $|G| = 4$ states for $n = 4$) and $\min |2^{-M_2} - 11/32| \ge 0.002433$ (among all $|G| = 4$ states for $n = 5$). Combined with `S0305`'s 6-copy upper bound, $F_{\mathrm{post}}(|CCZ\rangle) = 6$ and $F_{\mathrm{post}}(|CS\rangle) \ge 5$.

*Parts 3 & 4.* Direct algebraic consequences of Theorem 2.2, `S3614`, submultiplicativity of $\chi$, and the formula $\chi(V_h) \le M \chi(|T\rangle^{\otimes \tau k})$. $\blacksquare$

---

## Section 3: Ledger `## Attempts` Lines and Strategic Recommendations

### Suggested `## Attempts` Lines (per `ledger/README.md` format)

For **`S41673`** (`Question SA_T`):
- `2026-11-27 attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md **partial**: proved exact second-largest stabilizer fidelity of T^n (<= (1/2) F^{n-2} = (12 - 8 sqrt 2) F^n for all s not in {+,+i}^n, self-contained Pauli induction) and used it with X-basis projection plus d=2,3 PSD stabilizer decompositions to prove SA_T unconditionally for ALL 2-dimensional stabilizer spans on ALL n >= 1 qubits (strictly < 2 F^n); this settles the first open case (5,2) and all of n <= 6, pushing the first open case to (n, dim W) = (7, 3) (3 F^7 ~ 0.99023; 50k sampled triples peak at 0.7138 * 3 F^7).`

For **`S41810`** (`c_T >= 0.014`):
- `2026-11-27 attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md **barrier**: analyzed exact-only S41812 capture bounds and alternative-magic-seed / catalytic reductions (|CCZ>, |CS>, |C^{d-1}Z>, |F>, |T_k>); proved no exact-only capture bound exists (any cap_W(T^m) <= dim W * 2^{-alpha m} is equivalent to fixed-error exponential chi_delta >= (1-delta^2) 2^{alpha m}, solving S41800), proved catalysis-immune nullity + stabilizer Renyi entropy M_alpha rigidity (forbidding 2m|T> -> m|CS>, 3m|T> -> m|CCZ>, and tau < 2 for V_h even with arbitrary catalysts), proved N >= 3m for all Z-checked |T>^N -> |CS>^m via Plotkin/tensor-rank, and showed direct |CCZ>^k partial-swap prep yields new +40.6% records c_CCZ >= 720/19121 (> 0.0376549), c_CS >= 360/19121 (> 0.0188274), and universal c_psi >= 120/19121 (> 0.0062758) for all non-stabilizer states, yet cannot transfer back to beat 0.0133874 for c_T.`

### Strategic Takeaways & Referee Priorities
1. **Do NOT invest further effort in exact-only `S41812` capture routes or single-shot/catalytic seed-compression routes (`|CCZ>`, `|CS>`, `|F>`) for pushing $c_T$ past `0.014` or `0.0188`:** both are now sealed by Theorems 1.4, 2.2, 2.3, and 2.4.
2. **Highest-value new results ready for refereeing and carding:**
   - **Theorem 1.1 + Theorem 1.2 + Corollary 1.3** (self-contained proof of second-largest stabilizer fidelity of $T^{\otimes n}$, `SA_T` for all $\dim W = 2$, and full settlement of `S41673` for $n \le 6$ — zero external dependencies!).
   - **Theorem 2.1** (exact-rational `+40.6%` records $c_{CCZ} \ge \frac{720}{19121}$, $c_{CS} \ge \frac{360}{19121}$, and universal all-states bound $c_\psi \ge \frac{120}{19121}$, with 5-digit denominator certificate in `verify_line19_certificates.py`).
   - **Theorem 2.2 + Theorem 2.3** (Choi-state normal form, universal $M_\alpha$ catalysis rigidity barrier, and Plotkin–tensor-rank $N \ge 3m$ barrier for $Z$-checked $|CS\rangle^{\otimes m}$).
3. **Clean open follow-ups exposed by Line 19:**
   - Extending the `SA_T` proof to $(n, \dim W) = (7, 3)$ (or general $\dim W = 3$ via an $R = 3$ stabilizer-gram/PSD classification).
   - Determining whether non-diagonal postselection can beat $T_{\mathrm{post}}(|CS\rangle^{\otimes m}) < 3m$ or $T_{\mathrm{post}}(|CCZ\rangle^{\otimes m}) < 4m$ (of independent quantum-compiling interest, though barred from beating `0.01339` / `0.01883` for $c_T$ via $V_h$).
   - Pushing $c_T$ past `0.014` and `0.020+` strictly requires the active non-seed tracks of Wave 2: Lines 11–12 (overlapping/triorthogonal codes), Line 14 ($\mathrm{poly}(k)$-term linear combinations with $\gamma < 0.03766(1-\tau/2)$), and Lines 15–18 (Khoruzhii shifted crossing / direct 3-party / non-Euclidean spectral points).
