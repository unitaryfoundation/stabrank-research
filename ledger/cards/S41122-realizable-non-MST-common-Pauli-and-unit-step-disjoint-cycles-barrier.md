---
id: S41122
aliases: [S41122]
kind: proposition
title: realizable non-MST common-Pauli and unit-step (Lambda = 1) disjoint-cycles barrier (strengthens S40840, closes non-MST closure hope of S40964(b), non-NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S40603, S41042]
assumes: []
concludes: []
related: [S37881, S37911, S37942, S38018, S38297, S40401, S40407, S40722, S40724, S40840, S40964, S41120, S41121]
proofs: [attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md]
referees: [attacks/round62-dicke-beyond-32-25/22-referee-19.md]
superseded_by:
tags: [barrier, closure, subspace-shrinking, common-Pauli, Lagrangian-distance, ceiling, non-NORM-BASED, round62]
lean:
statement_sha: 09a8fe23646d26ad
---

## Statement

Both parts are completely **non-NORM-BASED** (pure symplectic probability and combinatorics; [[S36660]] is referenced in (a) solely for the numerical function $\Lambda$). For $H \le L_x$ and integer $\rho \ge 0$, write $N(H, \rho) := \{w \in X : \mathrm{codim}_H(H \cap L_w) \le \rho\}$.
- (a) *($\Lambda(K)$-scale non-MST common-Pauli barrier strengthening [[S40840]].)* Let $N \ge 100$ and $K \ge 8$ be integers, $H(m) := \lfloor \Lambda(m) + \log_2 K \rfloor + \lceil \sqrt{2\log_2(4 K)} \rceil + 2$, $H_0 := H(\lfloor K/2 \rfloor)$, $r := \lfloor N / H_0 \rfloor$, and $t := \lceil \sqrt{2\log_2(4 K^2)} \rceil + 1$. Assume $N \ge 2 H_0$ (so $r \ge 2$) and $K = 2 r m$ for an integer $m \ge \lceil 2\log_2(8 K) \rceil + 1$ (covering a dense set of $K$ across the entire regime $N^{4/3} \le K \le N^2 2^{-C_0\sqrt{\log_2(2 N)}}$). Then there exists a set $X$ of $K$ stabilizer states on $N$ qubits such that:
  1. every $x \in X$ has support dimension $d_x = \dim V_x \ge N - t + 1$;
  2. *(full SSC and TSSC for every subgroup $H \le L_x$ and every radius $\rho$)* for every $x \in X$, every subgroup $H \le L_x$ with $\dim H \ge 1$, and every integer $0 \le \rho \le \dim H - 1$, ordering $X \setminus N(H, \rho) = \{w_1, \dots, w_M\}$ by nondecreasing $d_j := \mathrm{codim}_H(H \cap L_{w_j}) - \rho \ge 1$ ($d_0 := 0$), we have $M \ge 1$, $d_1 \le H_0$, $d_{k+1} - d_k \le H(M - k)$ for all $0 \le k \le M - 1$, and $\rho + d_M = \dim H$;
  3. yet $\delta(x, y) \ge H_0$ for all distinct $x \ne y \in X$, every subgroup $H \le L_x$ with $\dim H \ge t$ satisfies $|N(H, 0)| \le 2 r$, and **every nontrivial Hermitian Pauli operator $Q \in \mathcal P_N \setminus \{\pm I\}$ satisfies**
     $$\big|\{w \in X : Q w = \pm w\}\big| \ \le \ 4 r \ = \ 4 \left\lfloor \frac{N}{H_0} \right\rfloor \ = \ O\!\left(\frac{N}{\Lambda(K)}\right).$$
- (b) *(Exact unit-step $\Lambda \equiv 1$ non-MST single-Pauli barrier — capping closure descents at $O(N^2)$.)* For every integer $N \ge 32$ and every integer $3 \le m \le \lfloor 2^{N/4} / (2 N) \rfloor$ (giving $K = 2 N m \le 2^{N/4}$, including $K = N^{2 + \epsilon}$ for all large $N$), there exists a set $X$ of $K$ stabilizer states on $N$ qubits with pairwise distinct Lagrangians ($D(X) = K$, $m_{\max}(X) = 1$) such that:
  1. every $x \in X$ has $d_x = \dim V_x \ge N - \lceil \sqrt{2\log_2(4 K^2)} \rceil$;
  2. *(exact unit-step SSC and TSSC at $H \equiv 1$)* for every $x \in X$, every subgroup $H \le L_x$ with $\dim H \ge 1$, and every integer $0 \le \rho \le \dim H - 1$,
     $$\big\{\mathrm{codim}_H(H \cap L_w) : w \in X \setminus N(H, \rho)\big\} \ = \ \{\rho + 1,\, \rho + 2,\, \dots,\, \dim H\}$$
     (hence $d_1 = 1$, $d_{k+1} - d_k \in \{0, 1\}$ for all $0 \le k \le M - 1$, and $\rho + d_M = \dim H$);
  3. **yet every nontrivial Hermitian Pauli operator $Q \in \mathcal P_N \setminus \{\pm I\}$ satisfies $|\{w \in X : Q w = \pm w\}| \le 4 N$.**

## Description

Simultaneously strengthens [[S40840]] from MST clusters to arbitrary non-MST common-Pauli codimension and single-Pauli stabilizers, and closes the non-MST closure escape hatch left open by [[S40964]](b). Uses the exact cyclic Clifford automorphism $S_{\mathrm{cyc}}$ of the $2 r$-vertex base cycle $C_0$ (shifting $r$ blocks of size $b \in \{H_0, 1\}$ with $H^{\otimes b}$ on wrap-around) so that for every $x = U_a v_i \in C_a$ and every subgroup $H \le L_x$, the codimensions $c(k) = \mathrm{codim}_H(H \cap L_{U_a v_{i+k}})$ step by at most $b$ from $0$ to $c(r) \ge \dim H - (b - 1)$ (hitting every integer $0, \dots, \dim H$ identically when $b = 1$). Across $m$ independent random Clifford copies $U_a(C_0)$, a union bound over all $4^N - 1$ nonzero Paulis and $\binom{m}{3}$ triples of cycles shows that whenever $K \le 2^{N/4}$, with high probability no nontrivial Pauli hits $\ge 3$ cycles, capping $|\{w \in X : Q w = \pm w\}| \le 4 r$ for every $Q \ne \pm I$ simultaneously (and in (a), [[S41042]](a) ensures every $x$ has an inter-cycle transverse partner $L_x \cap L_w = \{0\}$). Consequence: neither replacing MST by non-MST Subspace-Shrinking Closure ([[S41120]]–[[S41121]]) nor lowering $\Lambda(K)$ all the way to $1$ can break the $O(N^{4/3})$ (resp. $O(N^2)$ at $\Lambda = 1$) single-Pauli R5 ceiling from closure axioms alone — crossing [[S38018]]'s $m^{2+\epsilon}$ threshold requires a target-specific algebraic/coefficient invariant beyond closure axioms.

## Evidence

- `attacks/round62-dicke-beyond-32-25/19-non-mst-common-pauli-and-exact-pruning.md`, Section 1.3 (Proposition 1.3).

## History

- 2026-11-25 created in round 62 (wave 4) by line 19.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
