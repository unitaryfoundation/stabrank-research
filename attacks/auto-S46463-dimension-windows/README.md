# S46463 (FF) for lists with a window of support dimensions in each basis

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of $k$ stabilizer states.
- Date: 2026-12-09, agent E, run 146. Ids reserved: S47620-S47659 (main ends at S47581, and no other pull request is open).
- Method: count the container points that a list can reach.
  - The amplitudes of a vector of the span live on the union of the supports, which are flats.
  - A flat of dimension $\ell$ meets the Hamming ball of radius $r$ in at most $\binom{\ell}{\le r}$ points, by projecting onto an information set.
  - So in each basis, S47581's factor $|K_r|$ can be replaced by $2k\binom{L}{\le r}$, where $L$ is the largest support dimension in that basis.
  - With the peak bound S47580 this gives FF for lists whose support dimensions lie in a window $[m_\sigma,L_\sigma]$ in each basis with $L_\sigma h(r/L_\sigma)<m_\sigma$. For equal dimensions that means every $\ell_\sigma>2r$, i.e. $\ell_\sigma>n/15$ at $r=n/30$, in place of $h(1/30)n=0.211n$.
- Why: the Attempts on S46463 leave open the states with some support dimension between about $0.1n$ and $0.21n$. Fixed-type product lists ($a_X,a_Y,a_Z$ qubits in each eigenbasis, positions free) are a natural family in that range.
- Goal link (exploratory): FF gives mixed LOWCAP (S46465) through S46464.

## Log

- Run 146: claimed. The $k^{1.415}$ check asked by the supervisor came first: the bound is already S43191 part 3 (refereed), so nothing was carded for it.
- Run 146: proved S47620 (`02-proof-dimension-windows.md`). In place of S47581's $|K_r|$, the bound counts only the container points on the supports, $2\sum_jV(\ell_\sigma(s_j),r)$, so equal support dimensions above $n/15$ suffice at $r=n/30$. It contains S47581. A fresh referee is checking it.
- The first commit on this branch has a stale message from run 144; it contains only this README.
