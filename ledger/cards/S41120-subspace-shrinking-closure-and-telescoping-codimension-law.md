---
id: S41120
aliases: [S41120]
kind: theorem
title: Subspace-Shrinking Closure (Theorem SSC) and Top-Down Telescoping Codimension Law (TSSC) for arbitrary subgroups H <= L_u via CNOT face reduction and Block-Directional Lemma Q (NORM-BASED in (a)-(b), pure algebra in (c))
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36330, S36660, S36780, S36820, S37300, S40400, S40406, S40603]
assumes: []
concludes: []
related: [S37382, S37745, S40401, S40407, S40722, S40724, S40964, S41121, S41122]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/22-referee-19.md]
superseded_by:
tags: [W-state, product, closure, subspace-shrinking, directional, common-Pauli, telescoping, NORM-BASED, round62]
lean:
statement_sha: 0ed37f4676f6a7e2
---

## Statement

Let $B_1, \dots, B_J$ be pairwise disjoint finite coordinate sets ($J \ge 1$), $B = \bigsqcup_{r=1}^J B_r \subseteq [N_q]$, $Y_{B_r} = \{x \in \mathbb F_2^{N_q} : |x_{B_r}| \ge 2\}$, $Y = \bigcup_{r=1}^J Y_{B_r}$, $\phi : \mathbb F_2^{N_q} \to \mathbb C$ with $\phi \equiv 0$ on $Y$, and $(T, c)$ a zero-sum-free decomposition of $\phi$ into $K = |T|$ stabilizer states with all $c_w \ne 0$. Use the notation of [[S36780]] ($L_w, V_u$) and [[S36660]] ($\Lambda$), and for any subspace $H \le \mathbb F_2^{2 N_q}$ let $X(H) \le \mathbb F_2^{N_q}$ denote the subspace of $X$-parts of elements of $H$. Let $u \in T$, let $H \le L_u$ be any subgroup of $L_u$, and let $\rho \ge 0$ be an integer. Set
$$N(H, \rho) := \big\{w \in T : \mathrm{codim}_H(H \cap L_w) \le \rho\big\}, \qquad n := |N(H, \rho)| \ge 1,$$
$$H^{\mathrm{sub}}(n, m) := \lfloor \Lambda(m) + \log_2 n \rfloor + \lceil \sqrt{2\log_2(4 m)} \rceil + 1 \quad (m \ge 1),$$
$$H_*^{\mathrm{sub}}(m) := \lfloor \Lambda(m) + \log_2 K \rfloor + \lceil \sqrt{2\log_2(4 m)} \rceil + 1 \quad (m \ge 1).$$
Assume that either (1) $\rho = 0$ and $\dim \pi_B(X(H)) \ge J + \lfloor \log_2 n \rfloor + 1$, or (2) $\rho \ge 0$ and $\rho \le \dim \pi_B(X(H)) - J - \lfloor \log_2 n \rfloor - 2$. Then:
- (a) *(Subspace-Shrinking Closure — Theorem SSC; NORM-BASED.)* $N(H, \rho) \subsetneq T$ (so $K - n \ge 1$), and there exists $v \in T \setminus N(H, \rho)$ satisfying
  $$\rho \ < \ \mathrm{codim}_H(H \cap L_v) \ \le \ \rho + H^{\mathrm{sub}}(n, K - n).$$
- (b) *(Top-Down Telescoping Subspace-Shrinking Closure — TSSC; NORM-BASED.)* Let $I' \subseteq B$ be any information set of $\pi_B(V_u)$ ($I'_r := I' \cap B_r$), and order $T \setminus N(H, \rho) = \{w_1, \dots, w_M\}$ ($M = K - n \ge 1$) by nondecreasing $d_j := \mathrm{codim}_H(H \cap L_{w_j}) - \rho \ge 1$ ($d_0 := 0$). There exists a closing index $m_* \in \{1, \dots, M\}$ such that:
  1. $\sum_{w \in N(H, \rho) \cup \{w_1, \dots, w_{m_*}\}} c_w w \equiv 0$ on $\bigcup_{r=1}^J Y_{I'_r}$;
  2. $d_{k+1} - d_k \le H_*^{\mathrm{sub}}(m_* - k)$ for every $k \in \{0, 1, \dots, m_* - 1\}$;
  3. in particular $d_1 \le H_*^{\mathrm{sub}}(m_*)$ (so if no $w \in T \setminus N(H, \rho)$ has $\mathrm{codim}_H(H \cap L_w) \le \rho + \Delta$ for $\Delta \ge 1$, then $m_* \ge \Delta^2 2^{-C\sqrt{\log_2(2 K)}}$ for an absolute constant $C > 0$);
  4. $\rho + d_{m_*} \ge \dim \pi_B(X(H)) - J - \lfloor \log_2(n + m_*) \rfloor - 1 \ge \dim \pi_B(X(H)) - J - \lfloor \log_2 K \rfloor - 1$.
- (c) *(Pure-algebraic $N = T$ corollary; non-NORM-BASED.)* If $\phi \not\equiv 0$ vanishes on $Y$, then every zero-sum-free decomposition $(T, c)$ of $\phi$ of size $K = |T|$ satisfies
  $$\dim \pi_B\!\left(X\!\left(\bigcap_{w \in T} L_w\right)\right) \ \le \ J + \lfloor \log_2 K \rfloor.$$

## Description

Unifies full-space sign-free closure ([[S40401]]), directional closure ([[S40407]]), and telescoping-cutoff closure ([[S40724]]) into a single non-MST closure engine operating on arbitrary subgroups $H \le L_u$. The key observation is that in $u$'s full frame (after Lemma F [[S37300]] on $[N_q] \setminus I'$ and diagonal Clifford $D_{gu}^{-1}$ sending $L_u \mapsto \mathcal X_{N_q}$ and $H \mapsto \{X^v : v \in E\}$), every $w \in N(H, 0)$ is a single linear character on every coset of $E = X(H)$ — invariance codimension $\tau = 1$ independent of $\mathrm{codim}_{L_u}(H)$ — and every $w \in N(H, \rho)$ has invariance codimension $\le \rho + 1$ along $E_W := E \cap V_W$ on any codimension-2 face $W = \{x_a = x_b = 1\}$. Applying a CNOT Clifford unitary $U_A$ on $W$ rotates $E_W$ onto a coordinate block $E'$ of $W$; [[S40603]](a) applied to the 2-qubit contraction $\langle 1_a 1_b |$ yields $\delta_{E'}^\pm(U_A(w|_W)) \ge \mathrm{codim}_H(H \cap L_w) - 4$, so Block-Directional Lemma Q ([[S40406]]) kills all locally-linear-along-$E$ far terms with zero dependence on $\mathrm{codim}_{V_W}(E_W)$. Extension from $Y_{I'}$ to $\mathbb F_2^{N_q}$ uses [[S40400]] on cosets of $E$ via $\dim \pi_{I'}(E) = \dim \pi_B(X(H))$, requiring no bound on $\mathrm{codim}_{L_u}(H)$ outside $B$. Parts (a)–(b) are NORM-BASED via [[S40406]] ([[S36820]], [[S2303]](2)); part (c) is purely algebraic.

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
