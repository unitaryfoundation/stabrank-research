# Claim S46463: the Friedrichs floor for lists with concentrated states

## 01 Claim (run 130)

**Card.** [[S46463]] (Conj FF): for $r\le n/30$, every span $V_2$ of $k=o(n^2/\log n)$ stabilizer states has Friedrichs gap $\mu(U_r,V_2)\ge2^{-\delta n}$ against $U_r=H^X_r+H^Y_r+H^Z_r$ ([[S46460]], [[S46461]]), for some $\delta<0.1023$. Through [[S46464]] it gives mixed LOWCAP ([[S46465]]): near-symmetric spans of any length plus $k$ arbitrary terms. That is LOWCAP ([[S44260]], live) on a class of lists of unbounded length.

**Why this card.** The previous claim on it (PR 216, not merged) proves FF for lists that are *spread* in all three Pauli bases: weight $\sum_j2^{c_\sigma(s_j)}=o(n^2/\log n)$ in each basis, with $c_\sigma$ the support codimension. Its attempt line names the open case: states concentrated in some basis. This claim takes that case. PR 216's cards are unmerged, so nothing here cites them. The one step reused, the per-basis $\ell^\infty$ bound from [[S2303]](2) and the phase expansion of [[S36820]], is rewritten here.

**Method.**
1. *Three-ball reformulation.* The containers are nearly orthogonal: $\|P_{H^\sigma_r}P_{H^\tau_r}\|\le\epsilon=|K_r|2^{-n/2}$. So $\Sigma(g)=\sum_\sigma\|P_{H^\sigma_r}g\|^2$ satisfies $(1-2\epsilon)\|P_{U_r}g\|^2\le\Sigma(g)\le(1+2\epsilon)\|P_{U_r}g\|^2$. Hence FF is equivalent, up to $O(\epsilon)=2^{-0.29n}$, to an uncertainty principle for three mutually unbiased bases restricted to Hamming balls: $\Sigma(g)\le1-2^{-\delta n}$ on $V_2\ominus(U_r\cap V_2)$.
2. *One-basis-concentrated lists.* Suppose every term has small $Z$-support, with $\sum_j\ell_Z(s_j)\le\delta n$ and $\sum_j2^{\ell_Z(s_j)}=o(n^2/\log n)$. Uncertainty gives $c_X,c_Y\le\ell_Z$. So the $X$ and $Y$ terms of $\Sigma$ are $2^{-\Omega(n)}$ by the $\ell^\infty$ bound, and the $Z$ term is at most $1-2^{-\delta n}$ by the Cauchy–Binet floor of [[S46466]](2). Then $U_r\cap V_2=H^Z_r\cap V_2$, and $\mu\ge2^{-\delta n}-2^{-0.28n}$. Unlike [[S46466]](3), this allows any near-symmetric $V_1$, not only $V_1\subseteq H^Z_r$.
3. *Mixing.* Lists that combine spread terms with terms concentrated in different bases. Plan: run the product formula [[S46466]](1) over the sublists, with each sublist's floor coming from step 2 or from the spread bound. The difficulty is that $U_r+\mathrm{span}(\text{earlier terms})$ is no longer a container. Use step 1 to replace it by a near-direct sum.

**Ids reserved.** S47380-S47419.

## Log

- Run 131: duplicate check. The lower half of Lemma A is the frame inequality in the proof of [[S46460]] (Lemma 1.1 of the mixed-lists notes). The upper half and the two-sided three-ball form are new, so Lemma A is carded as part 1 of [[S47380]], not alone. Theorem C is [[S47380]](2) and Corollary D is [[S47381]], valid from $n\ge300$ (the margin $2\theta+2\epsilon_0\le2^{-\delta n-1}$ needs only $n\ge22$). Both sent to a fresh referee.
- Run 130: draft `02-proof-one-basis-concentrated.md`, covering method steps 1-2.
  - *Lemma A (three-ball form).* $(1-2\epsilon)\|P_{U_r}g\|^2\le\sum_\sigma\|P_{H^\sigma_r}g\|^2\le(1+2\epsilon)\|P_{U_r}g\|^2$.
  - *Theorem C.* Lists with $\sum_j\ell_Z(s_j)\le\delta n$ and $w=\sum_j2^{\ell_Z(s_j)}$ small have $U_r\cap V_2=H^Z_r\cap V_2$ and $\mu\ge2^{-\delta n}-2\theta-2\epsilon$.
  - *Corollary D.* Mixed LOWCAP for such tails with any near-symmetric $V_1$, extending [[S46466]](3), which needed $V_1\subseteq H^Z_r$.

  Next run: duplicate check of Lemma A against the frame inequality of [[S46460]]. Then card C and D, and possibly A. Then step 3 (mixing).
- Run 130: claim opened. Wrote steps 1-3 of the method.
