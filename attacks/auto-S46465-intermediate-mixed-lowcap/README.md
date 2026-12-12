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
- Run 151: proved S47740 (`README.md#02-proof-separated-mixed-lowcap`).
  - (a) S47620 and S47660 hold with $\Lambda_P$.
  - (b) A floor $1-\theta$ for $(\gamma,r)$-separated lists, with $\theta=(n+1)k2^{\Lambda_P(k)+9-\gamma n}/(1-2\epsilon_0)$. Consecutive windows need gaps of only $\Lambda_P(k)+\log_2k+8=o(n)$.
  - (c) Mixed LOWCAP with $\eta=\frac1{10}$ when $V_2$ is spanned by such a list of $k=o(n^2/\log n)$ states.

  A fresh referee is checking it.
- Referee (`referees.md#03-referee-s47740`): Correct with minor fixes, Statement untouched. Fixes applied ($0.10237$ for $D$; title margin $\beta>h(1/30)$; the $288k'\le n^3$ note). I checked for overlap with the other mixed LOWCAP cards (S46462, S47341, S47381, S47421): none implies S47740. S47740 is refereed, and the attempts file is written.

# 02-proof-separated-mixed-lowcap

### Proof of S47740: mixed LOWCAP for lists with separated support dimensions (run 151)

Notation as in [[S46460]] ($F=\cos^2(\pi/8)$, $t_n$, $\mathrm{cap}$, $K_r$, $U_r$, $\epsilon_0=|K_r|2^{-n/2}$), $\mu$ as in [[S46461]], $\mathcal S(k)$ as in [[S46464]], $\Lambda_P(N)=8+144\sqrt{N\log_2(288N)}$ as in [[S47701]], $\ell_\sigma$ and $V(\ell,r)=\sum_{i\le\min(r,\ell)}\binom\ell i$ as in [[S47620]], $h$ the binary entropy.

**Definition.** Let $r\ge0$ and $\gamma>0$. A list $s_1,\dots,s_k$ ($k\ge1$) of stabilizer states on $n$ qubits is *$(\gamma,r)$-separated* if for each $\sigma\in\{X,Y,Z\}$ there are integers $m_1\le L_1<m_2\le L_2<\dots<m_p\le L_p$ ($p=p_\sigma$) such that:
- every $\ell_\sigma(s_j)$ lies in some $[m_i,L_i]$;
- $m_{i+1}\ge L_i+\Lambda_P(k)+\log_2k+8$ for $i<p$;
- for each $i$, either (A) $L_i\ge2r$ and $L_ih(r/L_i)\le m_i-\gamma n$, or (B) $m_i\ge\log_2|K_r|+\gamma n$.

**Part (a): $\Lambda_P$ in [[S47620]] and [[S47660]].** Both proofs use $\Lambda$ only through the peak bound [[S47580]]:
- in [[S47620]], in the step "By S47580 with $N=k$ and $d=m_\sigma$";
- in [[S47660]], in Step 1 (peaks of the tails, after padding to $k$ terms), which Steps 2-3 then use.

[[S47701]](a) is the same statement with $\Lambda_P$ in place of $\Lambda$ and $\le$ in place of $<$. Every later step of those proofs uses only $\le$. So both theorems hold with $\Lambda(k)$ replaced by $\Lambda_P(k)$, in $\theta_W$, in $\tau^\sigma_i$ and in $\theta_M$. $\square$

**Part (b): the floor for separated lists.** Let the list be $(\gamma,r)$-separated, $0\le r<n/6$, $\epsilon_0<\frac12$. In each basis, let the groups of [[S47660]] be $G_i=\{j:\ell_\sigma(s_j)\in[m_i,L_i]\}$. The windows are disjoint, so this is a partition once empty groups are dropped. Dropping only widens the gaps, so all conditions still hold; at most $\min(k,n+1)$ groups remain. Write $\Lambda=\Lambda_P(k)$.
- The least dimension of the groups from $i$ on is $m_{\ge i}\ge m_i$.
- $|S_{G_{<i}}|\le\sum_{j\in G_{<i}}2^{\ell_\sigma(s_j)}\le k2^{L_{i-1}}$. Hence $\tau_i\le k2^{L_{i-1}+\Lambda+6-m_i}\le\frac14$ for $i\ge2$, and $\tau_1=0$.
- Case (A): $V(\ell,r)\le V(L_i,r)\le2^{L_ih(r/L_i)}$ for $\ell\le L_i$ and $L_i\ge2r$. So $\rho_i\le2k2^{L_ih(r/L_i)}$, and the term $\rho_i2^{\Lambda+6-m_{\ge i}}$ is at most $2k2^{\Lambda+6-\gamma n}$.
- Case (B): $\rho_i\le|K_r|$, so the term is at most $|K_r|2^{\Lambda+6-m_i}\le2^{\Lambda+6-\gamma n}$.
- Summing over three bases and at most $n+1$ groups, each term divided by $1-\tau_i\ge\frac34$:
$$\theta_M\le\frac{3(n+1)\cdot\frac43\cdot2k\,2^{\Lambda_P(k)+6-\gamma n}}{1-2\epsilon_0}=\frac{(n+1)k\,2^{\Lambda_P(k)+9-\gamma n}}{1-2\epsilon_0}.$$
- By (a) applied to [[S47660]], if this is below 1 then $\mu(U_r,V)\ge1-\theta_M$. $\square$

**Part (c): mixed LOWCAP.** Fix $\gamma>0$ and $k(n)=o(n^2/\log n)$, and let $r_n=8\lfloor n/240\rfloor$.
- *Inputs to [[S46464]].* Take $J=\lfloor n/240\rfloor$. Every stabilizer state of defect at most $n/240$ has defect at most $J$, and $J\le n/64$, $r_n=8J\le n/30$, $\rho=r_n/n\le\frac1{30}<1-F=\sin^2(\pi/8)=0.1464\ldots$.
- *Container capture.* $|K_{r_n}|\le2^{h(1/30)n+1}$ with $h(1/30)=0.2108\ldots$, so $\epsilon_0\le2^{1-0.289n}\le\frac18$ for $n\ge16$. Since $D(\cdot\|q)$ decreases on $[0,q]$, $D(\rho\|1-F)\ge D(\frac1{30}\|0.1464)=0.10237\ldots$ (as recorded in [[S46460]]).
- *Floor.* Let $V_2$ be spanned by a $(\gamma,r_n)$-separated list of $k'\le k(n)$ states. Since $k'=o(n^2/\log n)$, $\Lambda_P(k')\le8+144\sqrt{k'\cdot3\log_2n}=o(n)$ for large $n$ (using $288k'\le n^3$, which holds for large $n$). By (b), $\theta_M\le2^{-\gamma n+o(n)}\le\frac12$ for $n\ge n_0(\gamma,k)$, so $\mu(U_{r_n},V_2)\ge\frac12$.
- *Rank-extent term.* $\mathcal S(k')F^n=2^{12\sqrt{k'\log_2(2k')}-\beta n}$, with $\beta=\log_2(1/F)=0.2284\ldots$ and $\sqrt{k'\log_2(2k')}=o(n)$.
- *Conclusion.* By [[S46464]],
$$\mathrm{cap}_{V_1+V_2}\le\frac{2^4\cdot2^{-0.1023n}+2\cdot2^{-0.2284n+o(n)}}{1/2}\le2^{-n/10}\quad\text{for large }n .$$
- So S46465 has a positive answer, with $\eta=\frac1{10}$, whenever $V_2$ is spanned by a $(\gamma,r_n)$-separated list. The threshold $n_0$ depends on $\gamma$ and $k(\cdot)$; $\eta$ does not. $\square$

**Examples (each at $r=r_n\le n/30$).**
1. All support dimensions at least $\beta' n$ in every basis, $\beta'>h(1/30)$: one window $[\beta'n,n]$ of type (B) with $\gamma<\beta'-h(1/30)$. This is the case of [[S47701]](b).
2. Products of the types $(a_Z,a_X,a_Y)=(0.9n,0.05n,0.05n)$ and $(\frac n3,\frac n3,\frac n3)$, as in [[S47660]]. In $Z$, take the windows $[0.1n,0.1n]$ (type (A): $0.1nh(\frac13)\le0.0919n\le0.1n-0.008n$, since $h(r/L)$ increases in $r$) and $[\frac23n,n]$ (type (B)). In $X$ and $Y$, take one window of type (B).
3. More generally, any profile whose dimensions in each basis avoid a bounded number of bands of width $\omega(\Lambda_P(k)+\log k)$, placed so that the windows between the bands satisfy (A) or (B).

**What is not covered.** Profiles in which the dimensions fill a band densely, with no empty band of width about $\Lambda_P(k)+\log_2k$ where a window must end, and support dimensions below $2r$ (these fit neither (A) nor (B), since $\log_2|K_r|\ge2r$ for $r\le n/30$).

NORM-BASED (through [[S2303]](2), via [[S47701]]).
