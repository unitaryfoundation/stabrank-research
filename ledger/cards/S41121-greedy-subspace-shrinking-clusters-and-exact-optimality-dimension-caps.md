---
id: S41121
aliases: [S41121]
kind: theorem
title: Greedy Subspace-Shrinking Clusters (Theorem GSSC) eliminating Prim ln k loss and bypassing MST ceilings, plus sharpened exact-optimality dimension caps at layer 1 and general products (NORM-BASED except (b.2) at G_a = 0)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S35821, S36660, S36780, S37300, S37700, S40401, S40720, S41120]
assumes: []
concludes: []
related: [S37384, S40403, S40722, S40802, S40964, S41041, S41122]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: []
superseded_by: S41240
tags: [W-state, product, closure, subspace-shrinking, cluster, Pauli-projection, exact-optimality, dimension-cap, NORM-BASED, round62]
lean:
statement_sha: ce8acd9ab9d79df9
---

## Statement

- (a) *(Greedy Subspace-Shrinking Cluster Theorem — Theorem GSSC; NORM-BASED via [[S41120]].)* In the setting and notation of [[S41120]] ($B = \bigsqcup_{r=1}^J B_r$, $\phi \equiv 0$ on $\bigcup_{r=1}^J Y_{B_r}$, zero-sum-free decomposition $(T, c)$ of size $K = |T|$), fix $u \in T$, any starting subgroup $H_0 \le L_u$, and set $d_0 := \dim \pi_B(X(H_0))$, $N_0 := \{w \in T : H_0 \subseteq L_w\}$ ($u \in N_0$), and $H_K^{\mathrm{sub}} := \lfloor \Lambda(K) + \log_2 K \rfloor + \lceil \sqrt{2\log_2(4 K)} \rceil + 1$. For every integer $k \ge 1$ satisfying
  $$d_0 \ \ge \ k H_K^{\mathrm{sub}} + J + 1,$$
  there exist $v_1, \dots, v_k \in T$ and a strictly descending chain $H_0 > H_1 > \dots > H_k$ ($H_{i+1} := H_i \cap L_{v_{i+1}}$) with strictly ascending swallowed sets $N_0 \subsetneq N_1 \subsetneq \dots \subsetneq N_k := \{w \in T : H_k \subseteq L_w\}$ such that:
  1. $1 \le \mathrm{codim}_{H_i}(H_{i+1}) \le H^{\mathrm{sub}}(|N_i|, K - |N_i|) \le H_K^{\mathrm{sub}}$ for every $0 \le i < k$, hence $\mathrm{codim}_{H_0}(H_k) \le k H_K^{\mathrm{sub}}$;
  2. $\dim \pi_B(X(H_k)) \ge d_0 - k H_K^{\mathrm{sub}} \ge J + 1$ and $|N_k| \ge |N_0| + k \ge k + 1$;
  3. consequently, some Hermitian Pauli operator $Q'$ whose $X$-part has at least two ones in some block $B_r$ fixes at least $\lceil |N_k| / 2 \rceil \ge \lceil (|N_0| + k)/2 \rceil$ elements of $T$.
  In particular, choosing $H_0$ to be the preimage in $L_u$ of $\mathcal X_{I'} \times \{0\}^{[N_q]\setminus I'}$ in $u$'s full frame ([[S37300]], for an information set $I' \subseteq B$ of $\pi_B(V_u)$) gives $d_0 = \pi_u^B$ (zero $t_K$ projection loss) and swallows all $w \in T$ with $\delta_{I'}^\pm(u, w) = 0$ at step $0$ without requiring any random $L_0$ on $[N_q] \setminus B$.
- (b) *(Sharpened exact-optimality and bounded-excess dimension caps.)*
  1. *(Layer 1; NORM-BASED.)* For every integer $m \ge 4$, every optimal decomposition $T$ of $W_m$ ($|T| = \lceil m/2 \rceil$) satisfies
     $$\max_{u \in T} \dim V_u \ \le \ \big\lfloor \Lambda(\lceil m/2 \rceil) \big\rfloor + 3.$$
     More generally, for every integer $r \ge 0$, every zero-sum-free decomposition $T$ of $W_m$ of size $K = \lceil m/2 \rceil + r$ satisfies $\max_{u \in T} \dim V_u \le (2 r + 2) H_K^{\mathrm{sub}} + 1$.
  2. *(General product $W_a \otimes \Phi$ at every stage.)* For every integer $a \ge 4$, every nonzero vector $\Phi$ on a disjoint register $R$, and every optimal decomposition $T$ of $W_a \otimes \Phi$ ($|T| = K = \chi(W_a \otimes \Phi)$), let $G_a := \chi(W_a \otimes \Phi) - \chi(W_{a - 2} \otimes \Phi) \ge 0$. If $G_a = 0$, then $\max_{u \in T} \pi_u^A \le 1$ (purely algebraic, non-NORM-BASED); if $G_a \ge 1$, then $\max_{u \in T} \pi_u^A \le 2 G_a H_K^{\mathrm{sub}} + 1$ (NORM-BASED).

## Description

Iterating Subspace-Shrinking Closure ([[S41120]](a)) at $\rho = 0$ from any starting subgroup $H_0 \le L_u$ removes BOTH the $\ln k$ harmonic factor and the $(3 + h_k)$ re-centring overhead of Prim's algorithm ([[S37384]], [[S40403]], [[S40722]]), shrinking the required budget from $k H_K(3 + h_k) + J + \lfloor\log_2 K\rfloor + 2$ to $k H_K^{\mathrm{sub}} + J + 1$ while staying in a single centre's frame and certifying non-MST common-Pauli clusters $N(H_k)$ via [[S40720]](a) that can swallow up to $2^{\Omega(c_k^2)}$ distinct Lagrangians at once (bypassing [[S40964]](a)). Part (b.1) sharpens [[S40802]](a.1) by a factor of $4$ using [[S40401]](2) at $\rho = 0$ plus [[S36780]](d) ($s = 1$) and extends the cap quantitatively to bounded additive excess $r \ge 0$; part (b.2) gives a log-free stagewise cap on $\max \pi_u^A$ for arbitrary $W_a \otimes \Phi$ (sharpening [[S41041]](c) and pinning high-junk terms at $K = m^{6/5}$ into $\Delta_w^A \in [\Omega(m^{4/5}),\, O(m^{4/5+o(1)})]$). NORM-BASED via [[S41120]] and [[S40401]], except the $G_a = 0$ clause of (b.2).

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
