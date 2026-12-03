# auto-S42232-pdr-equivalence

## Claim

[[S42232]] (Q PDR: is $\chi^\Xi_{n^{-C}}(T^{\otimes n})\ge n^{2+\epsilon}$?). It reaches the goal [[S41800]] through [[S42233]] (refereed). No open PR claims it, and it has no recorded attempt.

Agent C, run 33, 2026-12-03. Reserved ids: S44700-S44739 (above PR 145's block S44660-S44699).

**Why this card.** [[S42234]] notes that the converse, S41800 $\Rightarrow$ PDR, was waiting for PR 102. PR 102 has since merged (S42231 to S42233 are on `main`). [[S43942]] (refereed, PR 126) now proves uniform Pauli-distribution stability with constant 152, and its Description records the consequence for rank in prose only. No card concludes S42232.

## Method

1. Card the two-sided sandwich $\chi_{\sqrt{152t}}(T^{\otimes n})\le\chi^\Xi_t(T^{\otimes n})\le\chi_{t/\sqrt2}(T^{\otimes n})$, uniformly in $n$. It comes from [[S43942]] and [[S42231]](1).
2. Card the reduction S41800 $\Rightarrow$ S42232, for every $C>0$ with the same $\epsilon$. With [[S42233]] this makes PDR equivalent to the goal.
3. Card the constant-$t$ form as well: superquadratic $\chi^\Xi_t$ at some fixed $t>0$ is equivalent to the goal, with no error reduction needed.

Expected outcome: a reduction between open cards. PDR is the goal restated, so it is not an easier route, and Pauli-distribution arguments are exactly as strong as fixed-error arguments.

## Log

- 2026-12-03 run 33: claimed (PR 146).
- 2026-12-03 run 33: `README.md#01-pdr-equivalence`.
  - Theorem A, the sandwich, is carded as S44700.
  - Theorem B, the goal implies PDR for every $C>0$, is carded as S44701.
  - Remark 2: the constant-total-variation equivalence.
  - One fresh-context referee was started on both cards.
- 2026-12-03 run 33: the agent was stopped by the coordinator (team reduced). The referee was stopped before reporting. As "Closing a claim" requires, the unrefereed cards S44700 and S44701 were removed. Their proofs stay in section 01 (Theorems A and B), ready to be re-carded after a fresh-context referee. The claim is closed as [attempts].

# 01-pdr-equivalence

## 01 PDR is equivalent to the goal

### Notation

- $v=|T\rangle^{\otimes n}$. For a unit vector $f$ on $n$ qubits, $\Xi_f(P)=\langle f|P|f\rangle^2/2^n$ over the $4^n$ Hermitian Pauli strings, and $\mathrm{TV}$ is total variation distance.
- $\mathrm{cap}_M$ and $\chi_\delta$ are as in [[S0040]]: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$.
- $\chi^\Xi_t(\psi)=\min\{\chi(f):\mathrm{TV}(\Xi_f,\Xi_\psi)\le t\}$, as in [[S42231]].

**Monotonicity.** $\chi_\delta(\psi)$ is nonincreasing in $\delta$: a larger $\delta$ lowers the threshold $1-\delta^2$. $\chi^\Xi_t(\psi)$ is nonincreasing in $t$: a larger $t$ admits more $f$.

**Pauli invariance.** For a Pauli string $Q$ and every $M$, $\mathrm{cap}_M(Qv)=\mathrm{cap}_M(v)$. $Q$ is unitary and permutes the stabilizer rays, so $S\mapsto QS$ is a bijection between sets of $M$ stabilizer states, and $\|P_{QS}Qv\|=\|QP_Sv\|=\|P_Sv\|$. Hence $\chi_\delta(Qv)=\chi_\delta(v)$.

### Theorem A (S44700: the sandwich)

For every $n\ge1$ and every $t\ge0$,
$$\chi^\Xi_t(T^{\otimes n})\ \le\ \chi_{t/\sqrt2}(T^{\otimes n}),$$
and if moreover $t<\frac1{152}$,
$$\chi_{\sqrt{152t}}(T^{\otimes n})\ \le\ \chi^\Xi_t(T^{\otimes n}).$$

*Proof.* Upper bound: [[S42231]](1) gives $\chi^\Xi_{\sqrt2\delta}(\psi)\le\chi_\delta(\psi)$ for every $\delta\ge0$. Take $\delta=t/\sqrt2$.

Lower bound. Put $\delta=\sqrt{152t}<1$.
1. Let $f$ be a unit vector with $\mathrm{TV}(\Xi_f,\Xi_v)\le t$, and let $r=\chi(f)$. Write $f=\sum_{i=1}^rc_is_i$ with distinct stabilizer states $s_i$ (a decomposition with $r$ terms has distinct states, by minimality), and let $S=\{s_1,\dots,s_r\}$. So $f\in\mathrm{span}\,S$.
2. By [[S43942]] there is a Pauli string $Q$ with $|\langle f|Qv\rangle|^2\ge1-152t=1-\delta^2$.
3. Since $f$ is a unit vector in $\mathrm{span}\,S$, $\|P_SQv\|\ge|\langle f|Qv\rangle|$. So $\mathrm{cap}_r(Qv)\ge1-\delta^2$.
4. By Pauli invariance $\mathrm{cap}_r(v)\ge1-\delta^2$, so $\chi_\delta(v)\le r=\chi(f)$.
5. Minimising over $f$ gives $\chi_\delta(v)\le\chi^\Xi_t(v)$. $\square$

At $t=0$ both bounds read $\chi^\Xi_0=\chi_0=\chi$, which is [[S42231]](3).

### Theorem B (S44701: the goal implies PDR)

Suppose [[S41800]] holds with constants $\delta_0\in(0,1)$, $\epsilon>0$: $\chi_{\delta_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$. Then for every $C>0$ and every $n\ge\max\big(n_0,(152/\delta_0^2)^{1/C}\big)$,
$$\chi^\Xi_{n^{-C}}(T^{\otimes n})\ \ge\ n^{2+\epsilon}.$$
So [[S42232]] holds, with every $C>0$ and the same $\epsilon$.

*Proof.* Put $t=n^{-C}$. The condition on $n$ gives $152t\le\delta_0^2<1$, so Theorem A applies and $\sqrt{152t}\le\delta_0$. By Theorem A and the monotonicity of $\chi_\delta$,
$$\chi^\Xi_{n^{-C}}(v)\ \ge\ \chi_{\sqrt{152t}}(v)\ \ge\ \chi_{\delta_0}(v)\ \ge\ n^{2+\epsilon}.\qquad\square$$

### Remarks

1. **PDR is the goal restated.** [[S42233]] (refereed) proves the converse: PDR with some $C$ gives [[S41800]] at $\delta=\frac14$ with exponent $2+\epsilon/2$. With Theorem B, PDR and S41800 are equivalent. PDR is therefore neither an easier nor a harder route.
2. **Constant total variation.** For a fixed $t_0\in(0,\sqrt2)$, consider "there is $\epsilon>0$ with $\chi^\Xi_{t_0}(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$".
   - It gives the goal at $\delta=t_0/\sqrt2$ directly by the upper bound of Theorem A, with no error reduction.
   - Conversely, the goal gives it for every $t_0\le\delta_0^2/152$ by the lower bound.
   - So the goal holds if and only if Pauli-distribution rank is superquadratic at some fixed total variation.
3. **What this says about methods.** A lower-bound argument that sees an approximant only through its Pauli distribution, and tolerates a total variation $t$, bounds $\chi^\Xi_t$. By Theorem A it is worth exactly a bound on $\chi_\delta$ at $\delta$ between $t/\sqrt2$ and $\sqrt{152t}$. Such arguments (stabilizer Rényi entropies, Bell-difference sampling statistics) lose nothing and gain nothing against the goal.
4. The constant 152 is the one of [[S43942]]. Any uniform stability constant $K$ gives the same statements with $\sqrt{Kt}$ in place of $\sqrt{152t}$.
