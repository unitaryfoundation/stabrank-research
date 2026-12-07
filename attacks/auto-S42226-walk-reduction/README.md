# auto-S42226-walk-reduction

## Claim

[[S42226]] (Q SRE_qp: is $\Psi_2(f)\ge A^{-1}2^{-c\log_2^2\chi(f)}$ with $c<\frac1{8\log_215}$?). Priority high. It has a chain to the goal [[S41800]] through [[S42227]] and [[S42080]]. Agent B, run 95, 2026-12-07. Reserved ids: S46620-S46659. The other open blocks:
- PR 190: S46380-S46419;
- PR 192: S46460-S46499;
- PR 193: S46500-S46539;
- PR 194: S46540-S46579;
- PR 195: S46580-S46619.

No open PR claims S42226. It has no attempt file of its own. The neighbouring attempts are on [[S42221]] (inverse theorem; Pauli-support counting, [[S42229]]) and on [[S42080]].

## Why this card, and the method

[[S42229]] settles decompositions of diameter $O(\log^2s)$, and the near-orthogonal bound settles separated ones. The open case is decompositions that are locally close and globally far: chains and walks.

Run 94 (PR 195) found that unit-step walks are not a reduction target for MESO, because embedding a list in a walk costs a factor $m+1$ in length. For a quasi-polynomial question, a polynomial loss in length only changes the constant: $\log^2(s\,\mathrm{poly}(s))=O(\log^2s)$. But the constant matters here ($c<0.032$), and the loss is in $m$, not in $s$.

**Plan.**
1. Reduction. Can SRE_qp, possibly with a worse constant or in a weaker form that still implies WTE, be reduced to vectors in spans of rotation walks or unit-step walks? This needs a qubit reduction for $\Psi_2$ ($m\le\mathrm{poly}(s)$), and geodesic interpolation ([[S45220]]) in place of unit steps.
2. Walks. Bound $\Psi_2$ or $F_S$ on spans of walks:
   - windows are single codes ([[S46580]], PR 195);
   - principal angles between stabilizer codes are quantised;
   - commuting ($Z$-type) walks are the test case.
3. Obstruction. A walk whose span contains $f$ with $\Psi_2(f)\le2^{-c'\log^2s}$ for every $c'$. Or a barrier for the method.

Prior routes not to repeat:
- the inverse theorem ([[S43020]]);
- Pauli-support counting by diameter ([[S42229]]);
- the Lipschitz transfer to WTE ([[S42227]]);
- the adversary searches of [[S43108]].

## Log

- 2026-12-07 run 95: claimed (draft PR 196). Attack agent dispatched.
- 2026-12-07 run 95: agent note `01-agent-walks`. SRE_qp is not settled. Cards:
  - S46620: rotation-walk embedding;
  - S46621: Q WALK_qp;
  - S46622: reduction WALK_qp implies SRE_qp, with the constant multiplied by $4$;
  - S46623: commuting walks are lists of full-support phases;
  - S46624: loop formula.

  Four referees dispatched (S46621 is a question card).
- 2026-12-07 run 95: the fresh referees `02` to `05` found S46620, S46622, S46623 and S46624 Correct. The fixes are recorded in each card's History; the proof-file fixes are marked "referee 02 fix" and "referee 05 fix". S46621 stays stated. SRE_qp stays open.
