# Referee report: S46984 (reduction SEP$_2$ implies E$_2$)

Referee: fresh, independent context, 2026-12-07. Checked: the Statement of S46984, its Description, and Corollary 4.1 in `attacks/auto-S44741-certificate-height/01-agent-height.md` (section 4), against S46982 (Statement taken as given, as instructed), S41570, S0040, S46983 and S44741. No computation was needed.

## Summary

The Statement is a correct, short consequence of S46982(2), S41570 and the definition of $\chi_\delta$ in S0040. Its hypothesis is word for word S46983 answered yes, and its conclusion implies S44741 with the same $\epsilon$. The remarks below concern only the wording of the Description. The card is correct only if S46982(2) is, and S46982 is still unrefereed.

## Item-by-item checks

1. **The hypothesis matches S46983.** S46983 asks whether there is $\epsilon>0$ such that, for all large $m$, every complex span $W$ of at most $m^{2+\epsilon}$ stabilizer states on $m$ qubits (scaled to $\{0,\pm1,\pm i\}$-valued functions) has $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$. S46984 assumes exactly this, with the same quantifiers ($\exists\epsilon$, then all large $m$, then every $W$), the same threshold and the same $\mathrm{sep}$. The only difference is the parenthetical about scaling, and it changes nothing (item 5). OK.

2. **$T^{\otimes m}\notin W$.** S41570 states $c_T>0$: there is $c>0$ with $\chi(T^{\otimes n})\ge2^{cn}$ for every $n\ge1$. For large $m$, $2^{cm}>m^{2+\epsilon}$. If $T^{\otimes m}$ were in a span of at most $m^{2+\epsilon}$ stabilizer states, we would have $\chi(T^{\otimes m})\le m^{2+\epsilon}$, a contradiction. So $T^{\otimes m}\notin W$ (equivalently $\tau\notin W$), which is the hypothesis of S46982(2). S41570 is refereed. OK.

3. **Arithmetic.** From $\mathrm{sep}(W)\ge2^{-m^2/2+2m}$ we get $\mathrm{sep}(W)^2\ge2^{-m^2+4m}$. Multiplying by $2^{-7m/2-2}$ gives $2^{-m^2+4m-7m/2-2}=2^{-m^2+m/2-2}$. This is $>2^{-m^2}$ iff $m/2-2>0$, iff $m\ge5$, and the inequality is strict. OK. (The scale is consistent: S46982(2) bounds the distance from the unit vector $T^{\otimes m}=2^{-m/2}\tau$, and Theorem 3.2 of the agent file includes the factor $2^{-m/2}$.)

4. **Conclusion and the definition of $\chi_\delta$.** S0040 defines $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, where $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer states. For a unit vector $\psi$, $\|P_S\psi\|^2=1-\mathrm{dist}(\psi,\mathrm{span}\,S)^2$. So $\mathrm{cap}_M(\psi)\ge1-\delta^2$ iff some $S$ of size $M$ has $\mathrm{dist}(\psi,\mathrm{span}\,S)\le\delta$ (the maximum is over a finite set, so it is attained). Take $\delta=2^{-m^2}$ and any integer $M\le m^{2+\epsilon}$. Then every such span lies at distance $>\delta$ by items 2 and 3, so $\mathrm{cap}_M<1-\delta^2$ and $\chi_\delta(T^{\otimes m})>m^{2+\epsilon}$. This is stronger than S44741, which asks for $\ge m^{2+\epsilon}$ with some $\epsilon>0$ for large $m$, and the same $\epsilon$ works. OK.

5. **Scaling.** Up to a global phase, a stabilizer state is $2^{-k/2}\sum_{x\in A}i^{l(x)}(-1)^{q(x)}|x\rangle$ with $A$ affine of dimension $k$. Multiplying it by $2^{k/2}$ and removing the global phase gives a $\{0,\pm1,\pm i\}$-valued function. Nonzero rescaling of generators does not change their span, and $\mathrm{sep}(W)$ and $\mathrm{dist}(\cdot,W)$ depend only on the subspace $W$. So S46982 applies to $W$ as it appears in S46984. OK.

6. **No overclaim.** The Statement is exactly Corollary 4.1 of the agent file: a fixed $\epsilon$ in, the same $\epsilon$ out, for all large $m$. The proof uses nothing beyond what is listed: `uses` [S0040, S41570, S46982], `assumes` [S46983], `concludes` [S44741]. The Description claims nothing about the truth of SEP$_2$. OK.

## Issues

Minor (Description only, the Statement is unaffected):

- (a) The Description says "$\chi_\delta(\psi)\le M$ exactly when some span of $M$ stabilizer states is within distance $\delta$". Read literally, S0040 takes sets of exactly $M$ states. The equivalence with "at most $M$" needs the remark that $\mathrm{cap}_M$ is nondecreasing in $M$ (adding states only enlarges the span), or the reading of S0040 used in item 4. This is harmless.
- (b) The proof says "$T^{\otimes m}\notin W$" for every relevant $W$ but does not state the quantifier "every span of at most $m^{2+\epsilon}$ stabilizer states" explicitly. The agent file does ("Let $W$ be a span of..."). This is cosmetic.
- (c) Dependencies. The card inherits the status of S41570, which rests on Liu–Zhou and the inputs checked under S41565. That dependency is natural: any proof of E$_2$ implies the exact bound $\chi(T^{\otimes m})>m^{2+\epsilon}$, so some superquadratic exact lower bound must enter somewhere. The card also inherits S46982(2), the Banaszczyk transference step, which is refereed separately and was taken as given here.

No serious issues.

Verdict: Correct with minor remarks
