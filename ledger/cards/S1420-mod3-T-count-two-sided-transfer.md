---
id: S1420
aliases: [S1420]
kind: theorem
title: MOD_3 indicator two-sided transfer - chi(T^(floor(n/3)))/6 <= max_j chi(t_(3,j)) <= chi(t^(n+2)_(3,0)) <= chi(T^(8(n+2)))
status: refereed
priority: high
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0302, S0305, S1340]
related: [S1341, S1342, S1346, S0303, S0306, S0307, S0308]
proofs: [attacks/round29-depth/41-mod3-target.md]
referees: [attacks/round29-depth/43-referee-41.md]
superseded_by:
tags: [targets, T-count, transfer, MOD3, round29]
lean:
statement_sha: 3ee6eb8b84344b5b
---

## Statement

For all $n\ge1$, $q\ge2$, $0\le j<q$: $\chi(t^{(n)}_{q,j})\le\chi(T^{\otimes4(q-1)n})$, $\chi(t^{(n)}_{3,j})\le\chi(T^{\otimes(4(n-h(n))+8\lceil\log_2(n+1)\rceil)})$, $\chi(\mathbf 1_{\{|x|\ge\theta\}})\le\chi(T^{\otimes(4(n-h(n))+4\lceil\log_2(n+1)\rceil)})$ for every $\theta$, and
$$\tfrac16\,\chi(T^{\otimes\lfloor n/3\rfloor})\le\max_{j<3}\chi(t^{(n)}_{3,j})\le\chi(t^{(n+2)}_{3,0})\le\chi(T^{\otimes8(n+2)}).$$
Hence $\chi(t^{(n)}_{3,0})=\Omega(n^\alpha)$ if and only if $\chi(T^{\otimes m})=\Omega(m^\alpha)$, with the same $\alpha$.

## Description

Makes the Sketch [[S1342]] rigorous and adds the converse. Upper bounds: a one-hot mod-$q$ counter on $q$ ancillas starting at $|1,0^{q-1}\rangle$; for each data qubit the cyclic shift controlled by $x_i$ is $q-1$ controlled SWAPs, each $\mathrm{CNOT}\,\mathrm{Tof}\,\mathrm{CNOT}$; no garbage; postselect the counter on $e_j$. Each Toffoli is the four-$T$ postselected gadget of [[S0302]], so projection monotonicity gives $\chi(t_{q,j})\le\chi(T^{\otimes4(q-1)n})$. The $4(n-h(n))+O(\log n)$ variants run the carry-save weight circuit of S0302 first and feed the $L=\lceil\log_2(n+1)\rceil$ weight bits to the counter with shifts $(-1)^t$ (since $2^t\equiv(-1)^t$ mod $3$), or to a carry-chain comparator, erasing garbage by $\langle+|$. Lower bound: $(|0\rangle+\zeta|1\rangle)^{\otimes n}=t_{3,0}+\zeta t_{3,1}+\zeta^2t_{3,2}$ ($\zeta=e^{2\pi i/3}$, a non-stabilizer qubit: $ab(a^4-b^4)=\zeta(1-\zeta)\ne0$) and $\chi(\psi^{\otimes n})\ge\frac12\chi(T^{\otimes\lfloor n/3\rfloor})$, which is the lower half of [[S0307]] at $d=1$ ([[S0306]]) and follows in two lines from [[S0305]] (refereed, Lean): with $m'=\lfloor n/3\rfloor$, $\chi(T^{\otimes(2k+1)})\le2\chi(\psi^{\otimes6k})$ at $m'=2k+1$ ($6k\le n$), and $\chi(T^{\otimes2k})\le\chi(T^{\otimes(2k+1)})$ at $m'=2k$ ($6k\le n$), plus projection monotonicity in the number of copies ($\langle0|T\rangle=\langle0|\psi\rangle=1$). Middle: postselecting two extra qubits of $t^{(n+2)}_{3,0}$ on $00,10,11$. The exponent statement uses monotonicity of $\chi(T^{\otimes m})$ in $m$ (projection monotonicity, S0302 Note 0). The classical reversible parts are checked exhaustively for $n\le13$ (`scripts/r29_41_counter.py`). Every dependency is refereed: the upper bounds rest on S0302, the converse on S0305 (both kernel-checked); S0306/S0307 (`proved`) are not needed.

## Evidence

`attacks/round29-depth/41-mod3-target.md` Section 1 (Lemma 1.1, Theorem 1.2, Corollary 1.3); `uv run --with numpy python scripts/r29_41_counter.py 10`.

## History

- 2026-10-10 created in round 29 by route 41.
- 2026-10-10 refereed Correct after fixes by round 29 route 43 (`attacks/round29-depth/43-referee-41.md` section S1420): Lemma 1.1, the counter, the weight-bit counter and the comparator re-derived, `r29_41_counter.py 13` re-run (all checks passed); the factor $1/6$ checked; the converse re-derived from S0305 directly. `uses`: S0303, S0307 replaced by S0305 (frontmatter only; Statement unchanged). Status set to refereed.
