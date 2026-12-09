# S46465 (mixed LOWCAP) for lists with large or well-separated support dimensions

## 01 Claim

- Card: S46465 (Q mixed LOWCAP): does $V_1+V_2$ capture at most $2^{-\eta n}$ of $T^n$, where $V_1$ is spanned by stabilizer states of defect at most $n/240$ and $V_2$ by $k=o(n^2/\log n)$ arbitrary stabilizer states?
- Date: 2026-12-09, agent E, run 151. Ids reserved: S47740-S47779, above main (S47701's block S47700-S47739); no other PR is open.
- Why: [[S46464]] (refereed) bounds $\mathrm{cap}_{V_1+V_2}$ by $(\mathrm{cap}_{U_r}+\mathcal S(k)F^n)/\mu(U_r,V_2)$. The floors now on main give $\mu(U_r,V_2)\ge\frac12$ for several classes of lists:
  - [[S47701]] (b): every support dimension at least $\beta n$, $\beta>h(1/30)$, up to $k=o(n^2/\log n)$;
  - [[S47620]] and [[S47660]]: windows of support dimensions, but only up to $k\le n^{2-\epsilon}$, because they use $\Lambda$ of [[S36660]].
- Method:
  1. Transfer $\Lambda_P$ of [[S47701]] into [[S47620]] and [[S47660]]. Their proofs use $\Lambda$ only through the peak bound [[S47580]]. With $\Lambda_P$, the gaps between dimension windows need only be $o(n)$, not $\gamma n$, and $k$ reaches $o(n^2/\log n)$.
  2. Insert these floors into [[S46464]] at $r=8J\le n/30$. This answers S46465 positively, with a uniform $\eta$, for every $V_2$ whose support profile in each basis is covered by such windows.
- Goal link (exploratory): mixed LOWCAP is a special case of LOWCAP [[S44260]], which has one chain to S41800. The open part of S46465 is the dense support profile (see the Log).

## Log

- Run 151: claimed.
- Run 151: proved S47740 (`02-proof-separated-mixed-lowcap.md`).
  - (a) S47620 and S47660 hold with $\Lambda_P$.
  - (b) A floor $1-\theta$ for $(\gamma,r)$-separated lists, with $\theta=(n+1)k2^{\Lambda_P(k)+9-\gamma n}/(1-2\epsilon_0)$. Consecutive windows need gaps of only $\Lambda_P(k)+\log_2k+8=o(n)$.
  - (c) Mixed LOWCAP with $\eta=\frac1{10}$ when $V_2$ is spanned by such a list of $k=o(n^2/\log n)$ states.

  A fresh referee is checking it.
