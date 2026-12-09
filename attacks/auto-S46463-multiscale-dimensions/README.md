# S46463 (FF) for lists mixing small and large support dimensions in one basis

## 01 Claim

- Card: S46463 (Conj FF), the Friedrichs floor between the container $U_r$ and spans of $k$ stabilizer states.
- Date: 2026-12-09, agent E, run 147. Ids reserved: S47660-S47699, above main (S47581) and above the block S47620-S47659 of the open PR 223.
- Pending card: PR 223 (S47620, the floor counted on the supports) is not merged. The result here is stated and proved without it, using only S47580, S47581 and the cards they use. A link to S47620 can be added after it merges.
- Method: multi-scale splitting of the list by support dimension in each basis.
  - Split the list into groups $G_1,\dots,G_p$, and write $g=\sum_ig_i$ for the $\sigma$-amplitudes.
  - Off the union $S_{<i}$ of the supports of the earlier groups, $g$ equals $g_{\ge i}=\sum_{i'\ge i}g_{i'}$.
  - The peak bound S47580 for $g_{\ge i}$ (least dimension $m_{\ge i}$) shows that $g_{\ge i}$ cannot hide its mass on the small set $S_{<i}$ when $|S_{<i}|2^{\Lambda+6-m_{\ge i}}<1$. So $\|g_{\ge i}\|$ is at most a constant times $\|g\|$.
  - Each container point of $S_i\setminus S_{<i}$ is then charged at the peak level of its own group. Points are counted on the supports, by projecting onto an information set.
- Why: S47581 and the pending S47620 charge every container point at the peak level of the smallest dimension. So one list mixing support dimension $0.1n$ with $2n/3$ in a basis is not covered. Example: products of the types $|0\rangle^{0.9n}|{+}\rangle^{0.05n}|{+i}\rangle^{0.05n}$ and $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$ in one list.
- Goal link (exploratory): FF gives mixed LOWCAP (S46465) through S46464.

## Log

- Run 147: claimed.
- Run 147: proved S47660 (`02-proof-multiscale.md`), with the counting lemma re-proved inline. A fresh referee is checking it.
  - Example: products of the two types above, in one list (support dimensions $0.1n$ and $\frac23n$ in $Z$).
  - Limit: groups need a gap of $\gamma n$ between consecutive dimension windows.
