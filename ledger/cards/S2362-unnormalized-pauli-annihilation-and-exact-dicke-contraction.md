---
id: S2362
kind: theorem
title: "Unnormalized Pauli Annihilation and Exact Dicke Contraction"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0100, S0348, S0420, S0422]
assumes: []
concludes: []
related: [S0425, S0543, S0712, S0713, S0745, S1120, S1124, S2360, S2363, S2364, S0023]
proofs: [attacks/round31-argon/04-telescoping-block-elimination-dicke.md]
referees: []
tags: [dicke-states, stabilizer-rank, pauli-annihilation, 2-adic, support-dimension]
superseded_by: S3781
statement_sha: 59d237b72de11f89
---

## Statement

Let $R = \mathbb{Z}[\zeta_8]$, $\varpi = 1 - \zeta_8$, and let $\sum_{l=1}^r c_l \phi_l = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ be an exact stabilizer decomposition of the unnormalized Dicke state (`S0100`), where each $\phi_l = \tau_l \mathbf{1}_{A_l}$ is a unit-entry stabilizer state supported on an affine flat $A_l = x_l + V_l \subseteq \mathbb{F}_2^n$ (`S0041`, `S0420`). Let $g = \epsilon i^{a\cdot u} X^a Z^u \in \mathcal{P}_n$ ($\epsilon \in \{\pm 1\}$, $a, u \in \mathbb{F}_2^n$) be any signed Pauli operator of order $2$. Then:

1. **(Unnormalized Pauli Action Preserves $2$-adic Depth and Support Dimension).** For every unit-entry stabilizer state $\phi_l = \tau_l \mathbf{1}_{A_l}$, the unnormalized image $(I - g)\phi_l$ equals $\gamma_l \tilde{\phi}_l$, where $\tilde{\phi}_l = \tilde{\tau}_l \mathbf{1}_{\tilde{A}_l}$ is a single unit-entry stabilizer state and $\gamma_l \in \{0, 1, \varpi, 2\} \subseteq R$ (up to a unit in $R^\times$). Specifically:
   - **Case 1 ($a \notin V_l$):** $A_l$ and $A_l + a$ are disjoint affine translates of $V_l$, and $(I - g)\phi_l = \tilde{\tau}_l \mathbf{1}_{\tilde{A}_l}$ with $\gamma_l = 1 \in R^\times$ and $\tilde{A}_l = A_l \sqcup (A_l + a) = x_l + (V_l \oplus \mathbb{F}_2 a)$ of dimension $\dim V_l + 1$. Moreover, for any nonempty subset $J \subseteq \operatorname{supp}(a)$ on which we restrict to a coordinate fiber $F_J = \{x \in \mathbb{F}_2^n : x|_J = y_J\}$, the intersected flat $\tilde{A}_l \cap F_J$ has dimension $\dim((V_l \oplus \mathbb{F}_2 a) \cap \{x|_J = 0\}) \le \dim V_l = \dim A_l$.
   - **Case 2 ($a \in V_l$):** $A_l + a = A_l$, and for all $x \in A_l$ the ratio $\frac{(g\phi_l)(x)}{\phi_l(x)} = i^\delta (-1)^{w_l \cdot x}$ for a fixed $\delta \in \mathbb{Z}/4\mathbb{Z}$ and $w_l \in \mathbb{F}_2^n$:
     - **(2a)** If $w_l \notin V_l^\perp$, then $H_l := \{x \in A_l : (-1)^{w_l \cdot x} = +1\}$ is an affine hyperplane of $A_l$, and $(I-g)\phi_l = \gamma_l \tilde{\tau}_l \mathbf{1}_{\tilde{A}_l}$ with either $\gamma_l = 2$, $\tilde{A}_l = A_l \setminus H_l$ ($\dim \tilde{A}_l = \dim A_l - 1$, when $\delta \equiv 0 \pmod 2$) or $\gamma_l = \varpi$, $\tilde{A}_l = A_l$ (when $\delta \equiv 1 \pmod 2$).
     - **(2b)** If $w_l \in V_l^\perp$, then $g\phi_l = \zeta_4^{\delta'}\phi_l$ is constant on $A_l$, so $(I-g)\phi_l = (1 - \zeta_4^{\delta'})\phi_l$ has $\gamma_l \in \{0, \varpi, 2\}$ and $\tilde{A}_l = A_l$.
   In all cases, multiplication by $I - g$ (followed by coordinate restriction when $a \ne 0$) never increases the $2$-adic denominator valuation $e_l = -\min(0, v_\varpi(c_l\gamma_l)) \le -\min(0, v_\varpi(c_l))$ and never increases the support flat dimension $\dim \tilde{A}_l \le \dim A_l$.

2. **($X$-Weight Lower Bound from Support Dimension).** Suppose $r \ge 1$ unit-entry stabilizer states $\phi_{l_1}, \dots, \phi_{l_r}$ lie in an $[n, n-\ell]$ stabilizer code $\mathcal{C}$ of dimension $d = 2^\ell$ with stabilizer group $H_{\mathcal{C}}$. Let $V_X(\mathcal{C}) := \{a \in \mathbb{F}_2^n : \exists u \in \mathbb{F}_2^n,\ \pm i^{a\cdot u}X^a Z^u \in H_{\mathcal{C}}\}$ be the $X$-projection of $H_{\mathcal{C}}$. Then for every $i \in \{1, \dots, r\}$,
   $$\dim V_X(\mathcal{C}) \ge \dim A_{l_i} - \ell.$$
   In particular, there exists a stabilizer generator $g = \epsilon i^{a\cdot u}X^a Z^u \in H_{\mathcal{C}}$ whose $X$-support weight satisfies $\operatorname{wt}(a) \ge \max_{1 \le i \le r} \dim A_{l_i} - \ell$.

3. **(Exact $(k+1)$-Qubit Dicke Contraction).** Suppose $g = \epsilon i^{a\cdot u}X^a Z^u \in H_{\mathcal{C}}$ has $X$-weight $\operatorname{wt}(a) \ge k + 1$, and let $J \subseteq \operatorname{supp}(a)$ be any subset of size $|J| = k + 1$. Then for every $x \in \mathbb{F}_2^{n-(k+1)}$ on the remaining coordinates $\bar{J} = [n] \setminus J$, the binary vector $(0_J, x) + a$ has weight $\operatorname{wt}((0_J, x) + a) \ge \operatorname{wt}(a|_J) = k + 1 > k$, so $(\mathbf{1}_{\Lambda_k})((0_J, x) + a) = 0$. Consequently, the unnormalized post-measurement contraction $\langle 0_J | (I - g)$ acts on the Dicke target as the exact identity:
   $$\langle 0_J | (I - g)\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \langle 0_J | \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^{n-k-1})},$$
   while simultaneously annihilating all $r$ stabilizer pieces $\phi_{l_1}, \dots, \phi_{l_r} \in \mathcal{C}$ via $(I - g)\phi_{l_i} = 0$, without introducing any $2$-adic denominator or increasing the support dimension of any surviving piece $\phi_l \notin \mathcal{C}$.

## Proof

1. Write $g = \epsilon i^{a\cdot u}X^a Z^u$. For $\phi_l = \tau_l \mathbf{1}_{A_l}$ with $\tau_l(x) = \zeta_8^{q_l(x)}$ (`S0041`), $(X^a Z^u \phi_l)(x) = (-1)^{u\cdot(x+a)}\tau_l(x+a)\mathbf{1}_{A_l+a}(x)$.
   If $a \notin V_l$, then $A_l \cap (A_l + a) = \emptyset$, and $\tilde{A}_l := A_l \sqcup (A_l + a) = x_l + (V_l \oplus \mathbb{F}_2 a)$ is an affine flat of dimension $\dim V_l + 1$. Setting $h(x) = 0$ on $A_l$ and $h(x) = 1$ on $A_l + a$ gives a well-defined affine-linear form on $\tilde{A}_l$. Since $q_l(x+a) - q_l(x) \pmod 8$ is an affine-linear form taking values in $2\mathbb{Z}/8\mathbb{Z}$ on $A_l$ (`S0041`), the function $\tilde{\tau}_l(x)$ agreeing with $\tau_l(x)$ on $A_l$ and with $-\epsilon i^{a\cdot u}(-1)^{u\cdot(x+a)}\tau_l(x+a)$ on $A_l + a$ is a valid $\mathbb{Z}_8$-quadratic phase on $\tilde{A}_l$, so $(I-g)\phi_l = \tilde{\tau}_l \mathbf{1}_{\tilde{A}_l}$ with $\gamma_l = 1$. For any $\emptyset \ne J \subseteq \operatorname{supp}(a)$, $a|_J \ne 0$, so either $a|_J \notin V_l|_J$ (in which case $\dim((V_l \oplus \mathbb{F}_2 a) \cap \{x|_J = 0\}) = \dim(V_l \cap \{x|_J = 0\}) \le \dim V_l$) or $a|_J \in V_l|_J$ (in which case $V_l|_J \ne \{0\}$ and $\dim((V_l \oplus \mathbb{F}_2 a) \cap \{x|_J = 0\}) \le (\dim V_l + 1) - 1 = \dim V_l$).
   If $a \in V_l$, then $A_l + a = A_l$, and on $A_l$ we have $(g\phi_l)(x) = i^\delta (-1)^{w_l \cdot x}\tau_l(x)$ for some $\delta \in \mathbb{Z}/4\mathbb{Z}$ and $w_l \in \mathbb{F}_2^n$. Thus $((I-g)\phi_l)(x) = (1 - i^\delta (-1)^{w_l\cdot x})\tau_l(x)\mathbf{1}_{A_l}(x)$. When $w_l \notin V_l^\perp$, $(-1)^{w_l\cdot x}$ splits $A_l$ into two affine half-flats $H_l^+$ and $H_l^-$. If $\delta \equiv 0 \pmod 2$, then $1 - i^\delta(-1)^{w_l\cdot x}$ vanishes on one half-flat and equals $2$ on the other, giving $\gamma_l = 2$ and $\dim \tilde{A}_l = \dim A_l - 1$. If $\delta \equiv 1 \pmod 2$, then $1 \mp i(-1)^{w_l\cdot x} = (1 \mp i) i^{\pm(1 - (-1)^{w_l\cdot x})/2}$, which up to a unit in $R^\times$ equals $\varpi = 1 - \zeta_8$ times a valid $\mathbb{Z}_8$-quadratic phase on $A_l$, giving $\gamma_l = \varpi$ and $\tilde{A}_l = A_l$. When $w_l \in V_l^\perp$, $1 - i^\delta(-1)^{w_l\cdot x}$ is constant on $A_l$ and equals $0, \varpi u,$ or $2$ for $u \in R^\times$.

2. Let $H_Z(\mathcal{C}) := H_{\mathcal{C}} \cap \{\pm Z^u : u \in \mathbb{F}_2^n\}$ be the pure-$Z$ subgroup of $H_{\mathcal{C}}$. Then $|H_{\mathcal{C}}| = 2^{n-\ell}$ and $|V_X(\mathcal{C})| = [H_{\mathcal{C}} : H_Z(\mathcal{C})] = 2^{n-\ell}/|H_Z(\mathcal{C})|$. Since every $\phi_{l_i} = \tau_{l_i}\mathbf{1}_{A_{l_i}} \in \mathcal{C}$ is fixed by $H_Z(\mathcal{C})$, every $\pm Z^u \in H_Z(\mathcal{C})$ must be constant on $A_{l_i} = x_{l_i} + V_{l_i}$, which forces $u \in V_{l_i}^\perp$. Hence $|H_Z(\mathcal{C})| \le |V_{l_i}^\perp| = 2^{n - \dim A_{l_i}}$, so $\dim V_X(\mathcal{C}) = (n-\ell) - \dim H_Z(\mathcal{C}) \ge \dim A_{l_i} - \ell$. Since any binary linear code of dimension $m = \dim V_X(\mathcal{C})$ contains a codeword of weight at least $m$, there exists $a \in V_X(\mathcal{C})$ with $\operatorname{wt}(a) \ge \dim A_{l_i} - \ell$.

3. For any $x \in \mathbb{F}_2^{n-(k+1)}$, the computational basis bra $\langle 0_J, x |$ satisfies $\langle 0_J, x | X^a Z^u = \pm \langle (0_J, x) + a |$. Since $J \subseteq \operatorname{supp}(a)$ has size $|J| = k + 1$, the vector $(0_J, x) + a$ equals $1_J$ on the coordinates in $J$, so $\operatorname{wt}((0_J, x) + a) = k + 1 + \operatorname{wt}(x + a|_{\bar{J}}) \ge k + 1 > k$. Because $\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)}$ vanishes on all strings of Hamming weight $> k$, we have $\langle 0_J, x | g \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = 0$ for all $x \in \mathbb{F}_2^{n-(k+1)}$, and therefore $\langle 0_J | (I - g)\mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \langle 0_J | \mathbf{1}_{\Lambda_k(\mathbb{F}_2^n)} = \mathbf{1}_{\Lambda_k(\mathbb{F}_2^{n-k-1})}$.

## Notes

- Part (1) resolves why naive projector application $Q_g = \frac{1}{2}(I-g)$ degrades $2$-adic valuation by $v_\varpi(2) = 4$ (`S0420`), whereas the unnormalized operator $I - g$ never degrades $2$-adic valuation (`S0348`) and never increases support flat dimension upon restricting at least one coordinate in $\operatorname{supp}(a)$.
- Part (3) yields an exact structural win on $\mathbf{1}_{\Lambda_k}$ whenever $r \ge 2$ stabilizer pieces of high support dimension $\dim A_{l_i} \ge \ell + k + 1$ merge into an $[n, n-\ell]$ stabilizer code $\mathcal{C}$: a single contraction $\langle 0_J | (I - g)$ eliminates all $r$ pieces at the cost of $k+1$ qubits (`S0023`), beating one-by-one coordinate zeroing whenever $r \ge k + 2$.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R01.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R01.md`): Wrong. Over $\mathbb Z[\zeta_8]$, $\gamma=1+i$ (for $g=Y$) has valuation 2, not an associate of $\varpi$; $g=-Z$ gives support $H_l$, not $A_l\setminus H_l$. Parts 2, 3 hold. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: re-sealed route Theorem 3.1 over $\mathbb Z[\zeta_8]$, where $1+i$ has valuation 2; S3781 is the theorem over the ring of S0100, S3782 re-cards parts 2, 3; Evidence in attacks/round35-repair/referee-R01.md.
