# auto-S42120: rank-extent through the robustness of stabilizer-span projectors

Agent B, run 27, started 2026-12-02. Reserved ids: S43460 to S43499 (PR 112 holds up to S43459).
Branch `auto/S42120-span-robustness`, cut from `main`.

## Card

S42120: is $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$ at most $Ak^C$?
Known: $\frac5{12}k^{1.263}\le\mathcal S_{\rm opt}(k)\le2^{12\sqrt{k\log_2(2k)}}$ (S42214, S2301).
A yes gives the goal S41800 through the refereed S42121 (and S42221 through S42224).

## Why this card

It is the highest-priority open card with a one-hop refereed chain to S41800 that no open pull
request claims (checked 2026-12-02 against PRs 88 to 112). The earlier round
`attacks/auto-S42120-rank-extent-adversary/` worked the adversary side; the upper-bound
attempts recorded on S39565 are all recursions over decompositions that stop at
$\gamma=\frac12$. This round tries a convex (semidefinite) form instead of a recursion.

## Method

For a subspace $W$ let
$$\kappa(W)=\min\Big\{\textstyle\sum_j\lambda_j:\ \lambda_j\ge0,\ \sum_j\lambda_j|t_j\rangle\langle t_j|\succeq P_W,\ t_j\ \text{stabilizer states}\Big\},$$
which is $\dim W$ times $1+R_g(P_W/\dim W)$, the generalised robustness of magic of the normalised
projector. By SDP duality $\kappa(W)=\sup\{\mathrm{tr}(P_WY):Y\succeq0,\ \langle t|Y|t\rangle\le1\ \forall t\}$.

Planned steps.
1. Sandwich (elementary, to be written and refereed): for $W$ spanned by $k$ stabilizer states,
   $\mathcal S_W\le\kappa(W)\le k\,\mathcal S_W$, where $\mathcal S_W=\sup_{v\in W}\xi(v)/\|v\|^2$.
   Lower: rank-one $Y$. Upper: $P_W=\sum_iv_iv_i^\dagger$ over an orthonormal basis, and
   $vv^\dagger\preceq(\sum_j|a_j|)\sum_j|a_j|\,t_jt_j^\dagger$ for $v=\sum_ja_jt_j$ (Cauchy-Schwarz), so
   $\kappa(\mathrm{span}\,v)=\xi(v)$. Hence S42120 holds iff $\kappa(W)\le\mathrm{poly}(k)$ on such spans.
2. Novelty check against the SDP cards near S41162 and S40642 (the "full SDP" for extent, and
   $\tau_{\rm sdp}$ in the full-support dictionary) and the superspace number $\tau_{\rm stab}$ of S40887.
3. Use what the convex form allows and recursions do not: twirl the dual $Y$ over the Clifford
   stabilizer of $W$; split $W$ along a Pauli and use convexity of $R_g$; compute $\kappa$ for the
   known hard spans (S42214 seed and its tensor powers, the compressed chain S42820, the growth
   gadget S41605) by SDP at small $n$.
4. Either a bound $\kappa(W)\le\mathrm{poly}(k)$ on a class of spans, or the obstruction stated as a card.

## Log

- 2026-12-02 run 27: claimed. Method and sandwich sketch written.
- 2026-12-02 run 28: `01-split.md`.
  - The sandwich is S40642(2), so it is not new and will not be carded.
  - New: the angle lemma $P_{A+B}\preceq(P_A+P_B)/(1-c)$ makes a recursion for $\kappa$ pay only for Friedrichs angles.
  - Balanced splits with loss $2^{Ck^\gamma}$ (SPLIT$_\gamma$) give $\log\mathcal S_{\rm opt}(k)=O(k^\gamma)$, hence S39565 for $\gamma<\frac12$.
  - Next: test SPLIT on the known hard spans (S41605 gadget, S40641 chain), then card the question and the reduction.
- 2026-12-02 run 29:
  - Added a leaf case ($\tau_{\rm stab}\le2^{Ck^\gamma}$) to SPLIT.
  - Checked that the known hard spans satisfy SPLIT with polynomial loss (01, Section 3).
  - Carded the question S43460 (SPLIT) and the reduction S43461 (SPLIT $\Rightarrow$ S39565). One referee is running.
