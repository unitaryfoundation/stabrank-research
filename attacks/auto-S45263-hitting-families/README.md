# auto-S45263: extent of zero sets of hitting families

Agent B, run 84, 2026-12-04. Claim on [[S45263]] (Q HIT). Ids reserved: S46100–S46139.

**Why this card.** The cards S45100, S45301 and S44101 are held by open pull requests (181, 180, 182), and the owner's rule excludes BWX variants. HIT is concrete and joins the live card [[S42120]] (polynomial rank-extent) in both directions.
- *Yes:* by [[S45262]], a yes makes rank-extent polynomial on laminar subcube lists, a special case of S42120.
- *No:* $1_Z=1-\sum_i1_{T_i}$ has stabilizer rank at most $c+1$. So a family with $\xi$ superpolynomial in $c$ refutes S42120, and with it every chain through S42120. (Hypothesis on the link: none needed, since this is the definition of $\mathcal S_{\rm opt}$.)

**What is known** (dossier):
- product fidelity at least $1/(64c^4)$ ([[S45265]]);
- polynomial extent for a bounded number of multiplicities ([[S45267]]);
- the Möbius bound over the intersection semilattice ([[S45266]]).
None reaches polynomial extent in general.

**Method.**
1. *Subcube extent.* $\xi_{\rm sub}(Z)=\min\big(\sum_k|\alpha_k|\sqrt{|Q_k|}\big)^2/|Z|$ over signed decompositions $1_Z=\sum_k\alpha_k1_{Q_k}$ into subcube indicators. It is an LP over the $3^n$ subcubes, and $\xi\le\xi_{\rm sub}$. Compute it for small $n$ and search for the worst families with $c$ tiles. This gives data on growth only: a large $\xi_{\rm sub}$ does not give a large $\xi$.
2. *Proof attempt.* Look for a signed recursion that keeps the tiles disjoint, guided by the LP optima and their dual witnesses.

## Log

- run 84: claim opened.
