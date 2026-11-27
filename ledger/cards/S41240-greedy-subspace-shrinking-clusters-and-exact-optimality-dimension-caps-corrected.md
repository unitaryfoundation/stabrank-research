---
id: S41240
aliases: [S41240]
kind: theorem
title: Greedy Subspace-Shrinking Clusters (Theorem GSSC) and sharpened exact-optimality dimension caps (corrects S41121 frame-relative delta_I' notation; NORM-BASED except (b.2) at G_a = 0)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S35821, S36660, S36780, S37300, S37700, S40401, S40407, S40720, S41120]
assumes: []
concludes: []
related: [S37384, S40403, S40722, S40802, S40964, S41041, S41121, S41122]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md, attacks/round62-dicke-beyond-32-25/22-referee-19.md]
referees: []
superseded_by:
tags: [W-state, product, closure, subspace-shrinking, cluster, Pauli-projection, exact-optimality, dimension-cap, NORM-BASED, round62]
lean:
statement_sha: dba38a12e948eb42
---

## Statement

- (a) *(Greedy Subspace-Shrinking Cluster Theorem — Theorem GSSC; NORM-BASED via [[S41120]].)* In the setting and notation of [[S41120]] ($B = \bigsqcup_{r=1}^J B_r \subseteq [N_q]$, $\phi \equiv 0$ on $\bigcup_{r=1}^J Y_{B_r}$, zero-sum-free decomposition $(T, c)$ of size $K = |T|$ with all $c_w \ne 0$, and $\pi_u^B := \dim \pi_B(V_u)$), fix $u \in T$, any starting subgroup $H_0 \le L_u$, and set $d_0 := \dim \pi_B(X(H_0))$, $N_0 := \{w \in T : H_0 \subseteq L_w\}$ ($u \in N_0$), and $H_K^{\mathrm{sub}} := \lfloor \Lambda(K) + \log_2 K \rfloor + \lceil \sqrt{2\log_2(4 K)} \rceil + 1$. For every integer $k \ge 1$ satisfying
  $$d_0 \ \ge \ k H_K^{\mathrm{sub}} + J + 1,$$
  there exist $v_1, \dots, v_k \in T$ and a strictly descending chain $H_0 > H_1 > \dots > H_k$ ($H_{i+1} := H_i \cap L_{v_{i+1}}$) with strictly ascending swallowed sets $N_0 \subsetneq N_1 \subsetneq \dots \subsetneq N_k := \{w \in T : H_k \subseteq L_w\}$ such that:
  1. $1 \le \mathrm{codim}_{H_i}(H_{i+1}) \le H^{\mathrm{sub}}(|N_i|, K - |N_i|) \le H_K^{\mathrm{sub}}$ for every $0 \le i < k$, hence $\mathrm{codim}_{H_0}(H_k) \le k H_K^{\mathrm{sub}}$;
  2. $\dim \pi_B(X(H_k)) \ge d_0 - k H_K^{\mathrm{sub}} \ge J + 1$ and $|N_k| \ge |N_0| + k \ge k + 1$;
  3. consequently, some Hermitian Pauli operator $Q'$ whose $X$-part has at least two ones in some block $B_r$ fixes at least $\lceil |N_k| / 2 \rceil \ge \lceil (|N_0| + k)/2 \rceil$ elements of $T$.
  In particular, fixing an information set $I' \subseteq B$ of $\pi_B(V_u)$, a Lemma F full-frame Clifford $g = I_{I'} \otimes g_c$ on $c = [N_q] \setminus I'$ making $g u$ full-support ([[S37300]]), and the diagonal Clifford $D_{g u}$ with $D_{g u}^{-1} g u \propto |+\rangle^{\otimes N_q}$, choosing $H_0 := (D_{g u}^{-1} g)^{-1}(\mathcal X_{I'} \times \{0\}^c) \le L_u$ gives $d_0 = \pi_u^B$ (zero $t_K$ projection loss) and swallows at step $0$ all $w \in T$ with frame-relative directional codimension $\delta_{I'}^\pm(w) := \mathrm{codim}_{H_0}(H_0 \cap L_w) = 0$ ([[S40407]]) without requiring any random $L_0$ on $[N_q] \setminus B$.
- (b) *(Sharpened exact-optimality and bounded-excess dimension caps.)*
  1. *(Layer 1; NORM-BASED.)* For every integer $m \ge 4$, every optimal decomposition $T$ of $W_m$ ($|T| = \lceil m/2 \rceil$) satisfies
     $$\max_{u \in T} \dim V_u \ \le \ \big\lfloor \Lambda(\lceil m/2 \rceil) \big\rfloor + 3.$$
     More generally, for every integer $r \ge 0$, every zero-sum-free decomposition $T$ of $W_m$ of size $K = \lceil m/2 \rceil + r$ satisfies $\max_{u \in T} \dim V_u \le (2 r + 2) H_K^{\mathrm{sub}} + 1$.
  2. *(General product $W_a \otimes \Phi$ at every stage.)* For every integer $a \ge 4$, every nonzero vector $\Phi$ on a disjoint register $R$, and every optimal decomposition $T$ of $W_a \otimes \Phi$ ($|T| = K = \chi(W_a \otimes \Phi)$), let $G_a := \chi(W_a \otimes \Phi) - \chi(W_{a - 2} \otimes \Phi) \ge 0$. If $G_a = 0$, then $\max_{u \in T} \pi_u^A \le 1$ (purely algebraic, non-NORM-BASED); if $G_a \ge 1$, then $\max_{u \in T} \pi_u^A \le 2 G_a H_K^{\mathrm{sub}} + 1$ (NORM-BASED).

## Description

Corrected replacement for [[S41121]] (`22-referee-19.md` §2.2). All mathematical theorems and proofs of [[S41121]] — Theorem GSSC removing Prim's $\ln k$ harmonic factor and $(3 + h_k)$ re-centring overhead, the 4x sharpened layer-1 exact-optimality cap $\lfloor \Lambda(\lceil m/2 \rceil) \rfloor + 3$, the bounded-excess cap $(2 r + 2) H_K^{\mathrm{sub}} + 1$, and the log-free stagewise product cap $2 G_a H_K^{\mathrm{sub}} + 1$ (plus the purely algebraic $G_a = 0 \implies \max \pi_u^A \le 1$ clause) — are independently verified and completely airtight.

Repairs one Statement precision issue in the directional specialization at the end of part (a): [[S41121]](a) used the symbol $\delta_{I'}^\pm(u, w)$ without defining it in [[S41121]] or any card in its `uses`. Moreover, for entangled $u$ (e.g., $u = |\mathrm{Bell}\rangle_{1,2}$ with $I' = \{1\}, c = \{2\}$), the preimage $H_0 = (D_{gu}^{-1} g)^{-1}(\mathcal X_{I'} \times \{0\}^c) \le L_u$ depends on the choice of Lemma F Clifford $g_c$ ($g_c = H_2$ yields $H_0 = \langle X_1 X_2 \rangle$, whereas $g_c = H_2 S_2$ yields $H_0 = \langle Y_1 Y_2 \rangle$). The replacement states the choice of $(g, D_{gu})$ explicitly, defines $\delta_{I'}^\pm(w) := \mathrm{codim}_{H_0}(H_0 \cap L_w)$ inline, and adds [[S40407]] to `uses`. NORM-BASED via [[S41120]] and [[S40401]], except the $G_a = 0$ clause of (b.2).

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.2 (Theorem 1.2).
- `attacks/round62-dicke-beyond-32-25/22-referee-19.md`, Section 2.2.

## History

- 2026-11-25 created in round 62 by referee 22 as corrected replacement for [[S41121]].
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
