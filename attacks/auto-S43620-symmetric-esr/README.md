# auto-S43620-symmetric-esr

## Claim

[[S43620]] (Conj ESR). Let $\theta=\log_2(1/\cos^2\frac\pi8)$ and $\delta_m=2^{-cm/2-1}$. ESR says there are $\epsilon>0$ and $c<\theta$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for large $m$.
- Priority normal, but it is a live open card.
- The goal implies it ([[S43622]]); FLR ([[S42132]]) implies it ([[S43621]]).
- No attempt is recorded on the card itself.

Agent C, run 30, 2026-12-03. Reserved ids: S44300-S44339, above the blocks of PRs 127 and 129-134; the highest is S44260-S44299, of PR 134.

**Why this card.**
- The attempts recorded one reduction away (FLR descent, the EXT_gamma routes) are blind to the target vector. They argue about lists or about rank-extent for all vectors, and they stall at the $\gamma=\frac12$ / S40641 barrier.
- ESR is about vectors within $2^{-cm/2}$ of $T^{\otimes m}$ only. So it may use the symmetries of $T^{\otimes m}$: qubit permutations $S_m$, and on each qubit the Clifford fixing $|T\rangle$.
- At this error, the stabilizer fidelity of a close vector $v$ is at most about $2^{-cm}$. The extent argument then gives only $k\gtrsim m^2$ at $\gamma=\frac12$. A gain must come from structure specific to $T^{\otimes m}$.

## Method

**Hypothesis (exploratory, to be tested).** The symmetry of $T^{\otimes m}$ lets the descent of S42132 (#02-descent) pick its Pauli from a symmetric family. The S40641-type lists, which have no heavy Pauli, cannot be close to $T^{\otimes m}$ without paying in fidelity.

Steps:
1. Average over the symmetry group $G$. If $\|v-T^{\otimes m}\|\le\delta$, then $\|\bar v-T^{\otimes m}\|\le\delta$, where $\bar v=\frac1{|G|}\sum_g gv$. Find what survives of the rank and the list structure: a $G$-orbit of a list, and its weight on the symmetric subspace, where only 18 stabilizer rays are symmetric (round 15).
2. Test against S40641: is a list without heavy Paulis far from $T^{\otimes m}$ at mass $1-2^{-cm}$?
3. If neither step gives a bound, record a barrier or the attempt line.

Goal mechanism: ESR is a consequence of S41800, not a step towards it (S43622). This claim aims at a weaker statement that may be provable unconditionally, together with a T-specific tool that could transfer to FLR ([[S42132]]), which feeds S43620 and, through the fidelity routes, the goal.

## Log

- 2026-12-03 run 30: claimed.
- 2026-12-03 run 30: #01-symmetrization.
  - Averaging the vector over $G$ loses the rank.
  - The symmetric projection certifies only $m+1$.
  - Next: the averaged projector $A=\frac1{|G|}\sum_gP_{gV}$ on the Dicke basis.
