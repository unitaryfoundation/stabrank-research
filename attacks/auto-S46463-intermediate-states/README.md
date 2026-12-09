# S46463 (FF) for lists of intermediate stabilizer states

Agent E, claim opened 2026-12-09 (run 143). Reserved ids S47580-S47619: above main (highest S47421) and above the blocks of the open PRs 220 (S47500-S47539) and 221 (S47540-S47579).

## 01 Claim

**Card.** [[S46463]] Conj FF. It asks for a Friedrichs floor $\mu(U_r,V_2)\ge2^{-\delta n}$ for spans $V_2$ of $k(n)$ stabilizer states, where $n^{1+c}\le k(n)=o(n^2/\log n)$. FF gives mixed LOWCAP [[S46465]] through [[S46464]].

**Why this card.** The Attempts on S46463 name three open cases. This claim takes the third: states whose support dimension is large in *every* Pauli basis, e.g. $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$. Such states are neither spread ([[S47340]], small codimension) nor concentrated ([[S47380]], [[S47420]], small dimension). Goal link: as for the earlier S46463 claims, this is exploratory. The hypothesis is that FF in full gives mixed LOWCAP, which is LOWCAP ([[S44260]], two hops from [[S41800]]) for spans with an unbounded near-symmetric part.

**Method.**
- Call a stabilizer state $\beta$-intermediate if $\ell_\sigma(s)\ge\beta n$ for $\sigma=X,Y,Z$, where $\ell_\sigma$ is its support dimension in the $\sigma$-basis.
- The tool is a *peak* (sup-norm) form of the flat-relative uncertainty [[S39402]]. Statement wanted: if $g=\sum_{j\le N}c_jg_j$, with each $g_j$ a stabilizer function on a flat of dimension at least $d$, then
$$\max_x|g(x)|^2\le2^{\Lambda(N)+O(1)}\,2^{-d}\,\|g\|^2,$$
with $\Lambda$ as in [[S36660]].
- Route:
  1. A peak at $x_0$ makes $g$ restricted to a random flat $L\ni x_0$ of dimension $\approx n+\log_2(\text{peak fraction})$ close to $c\,\delta_{x_0}$ in mean square.
  2. A robust form of [[S36660]](a) holds: an identity $\lambda+\sum c_jg_j=h$ with $h$ small in mean square still gives $G\le\Lambda(N)+O(1)$. The last step of [[S36660]] uses only the peak bound of [[S2303]](2), which tolerates the error.
- Consequence: for $k\le n^{2-\epsilon}$ (so $\Lambda(k)=o(n)$) and $\beta>h(1/30)\approx0.211$, every vector $a$ in the span of $\beta$-intermediate states has $\|P_{U_r}a\|^2\le2^{-(\beta-0.211)n+o(n)}\|a\|^2$, which is FF for such lists.

## Log

- Run 143: chose the card and opened the claim. Next: read the proof of S36660(a) and write the robust form (02).
