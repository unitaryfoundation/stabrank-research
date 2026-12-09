# S46463: the Friedrichs floor via three-basis uncertainty

## 01 Claim (run 128)

**Card.** [[S46463]] (Conj FF): for $r\le n/30$, every span $V_2$ of at most $k(n)$ stabilizer states, with $n^{1+c}\le k(n)=o(n^2/\log n)$, has $\mu(U_r,V_2)\ge2^{-\delta n}$ for some $\delta<0.1023$. Here $U_r=H^X_r+H^Y_r+H^Z_r$ ([[S46460]]) and $\mu$ is the squared sine of the Friedrichs angle ([[S46461]]).

**Why this card.** By [[S46464]], FF gives mixed LOWCAP ([[S46465]]): a near-symmetric span of any length, plus $k(n)$ arbitrary stabilizer states, captures $2^{-\Omega(n)}$ of $T^{\otimes n}$. That is LOWCAP ([[S44260]], live, one hop from the goal through MC [[S43380]]) on a new class of lists, of unbounded length. So the link to a live card is a weaker form of S44260, and it is already carded through S46464. The $k=1$ case is proved ([[S46462]]). For $k\ge2$ the product formula of [[S46466]] needs the later distances to $U_r+\mathrm{span}(s_{<j})$, which is not a container. That is where the earlier attempt stopped (attempts on S44260, 2026-12-07).

**Method.**
1. *Near-orthogonality of the three containers.* $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$ for $\sigma\ne\tau$, so $\|P_{H^\sigma_r}P_{H^\tau_r}\|\le|K_r|2^{-n/2}\approx2^{-0.29n}$. Hence $P_{U_r}\preceq(1-O(2^{-0.29n}))^{-1}\sum_\sigma P_{H^\sigma_r}$.
2. *One basis at a time, by the $\ell^\infty$ uncertainty principle* ([[S2303]](2)). If $g$, written in the $\sigma$-basis, is a combination of $s$ full-support $\mathbb Z_4$-quadratic phases, then $\|P_{H^\sigma_r}g\|^2\le|K_r|\,\|g\|_\infty^2\le|K_r|\mathcal B(s)2^{-n}\|g\|^2$. This is the mechanism of [[S47301]].
3. A stabilizer state whose $\sigma$-support has codimension $c$ is a combination of $2^c$ such phases ([[S37570]](c)). So for *spread* lists, those with $\sum_j2^{c_\sigma(s_j)}=o(n^2/\log n)$ in each basis, $\mu(U_r,V_2)\ge1-2^{-\Omega(n)}$, with no loss at all.
4. *Then the hybrid.* By the uncertainty relation $\ell_X+\ell_Z\ge n$, a state concentrated in one basis is spread in the other two. Combine step 3 with the product bound of [[S46466]](2) for the concentrated part, basis by basis.

**Ids reserved.** S47340-S47379.

## Log

- Run 129: the hypotheses of S46464 hold at $J=\lfloor n/240\rfloor$, $r=8J$, $n\ge300$, and $D(\frac1{30}\|\sin^2\frac\pi8)>0.10238$. Carded Theorem SF as [[S47340]] and the mixed LOWCAP corollary as [[S47341]], and sent both to a fresh referee. The binding constraint in S47341 is the rank-extent factor of S46464, $12\sqrt{k\log_2 2k}<\beta n$, not the gap. Next: lists with concentrated states (method step 4).
- Run 128: Theorem SF drafted (`02-proof-spread-floor.md`), method steps 1-3. Lists that are spread in all three bases, $w(\mathcal L)=\max_\sigma\sum_j2^{c_\sigma(s_j)}=o(n^2/\log n)$, have $\mu(U_r,V_2)\ge1-2^{-\Omega(n)}$. With [[S46464]] this gives mixed LOWCAP for spread lists. Duplicate check: the mixed-lists notes (`attacks/auto-S44260-mixed-lists/README.md`) use the frame inequality and $\ell_\sigma+\ell_\tau\ge n$, but not the $\ell^\infty$ uncertainty against combinations. Next: check the S46464 hypotheses at $r=n/30$, card SF and its corollary, referee them, then start on step 4 (lists with concentrated states).
- Run 128: claim opened. Chosen after reading Weights; MC/LOWCAP is the live line, and FF is its sharpest open subquestion.
