# Route 32 (round 21): mod-4 blindness counting

Pure reasoning, no computation. Labels: **Proved / Sketch / Conjecture / False**. Inputs:
- `29-sieve-of-sieves.md` Thm 2.3: if $\omega^{W}$ is a stabilizer phase on $x_0+U$, then $U$ is self-orthogonal, and then the edge graph is a matching or a subgraph of $C_4$. Only this direction is used here. The converse needs even triple intersections too (see `33` §3).
- `01-d7-exact.md` Thm 7: $D^6_2$ has a unique rank-3 decomposition, and it contains the point term $-\delta_{1^6}$.
- Route 26's cluster and junk accounting (not duplicated here).

**Terminology.** A flat is **rich** if its edge graph has a vertex of degree $\ge3$, or a path of length 2 not inside a $C_4$. Otherwise it is **poor** (edge graph a matching or a sub-$C_4$). For a 6-set $S$ put $V_S:=\mathrm{Even}(S)\times0$; then $D\vert_{V_S}=D^6_2$ on $S$ and $1_S$ is its weight-6 point.

## Plan

1. The pointwise statement that Thm 2.3 gives, i.e. what a single term cannot do.
2. Pairing counts: the natural pair families and the bound they give.
3. The local certificate on 6-sets, with an exact local constant.
4. Why no global count of this type beats a constant factor over trivial bounds (proved obstructions); tests on the known tiles.

## 1. What a single rich term cannot do (Proved)

**Lemma 1.1 (second-difference rule).** Let $s=\lambda i^{\Phi}\mathbf 1_A$ be a stabilizer state and $x,x+u,x+v,x+u+v\in A$. Then
$$\frac{s(x)\,s(x+u+v)}{s(x+u)\,s(x+v)}=\epsilon_s(u,v)\in\{\pm1\},$$
independent of $x$ and bilinear in $(u,v)$ (`03` plane test). For the target, set $\tau(x)=\omega^{W(x)}$ with $\omega=e^{i\pi/4}$. By `29` Lemma 2.1,
$$\frac{\tau(x)\tau(x+u+v)}{\tau(x+u)\tau(x+v)}=\omega^{2(n_1-n_0)}=i^{\,n_1-n_0},$$
which is $\pm i$ whenever $\lvert u\wedge v\rvert$ is odd.

**Consequence.** Take a quadruple $(x,x+u,x+v,x+u+v)$ in a rich flat with $\lvert u\wedge v\rvert$ odd, e.g. $x=ab$, $u=bc$, $v=bd$ (points $ab,ac,ad,abcd$). There a single term's phase pattern differs from any mod-8 character by a factor $\pm i$ in the second difference. This is the precise content of blindness. Note that it is a *phase* statement. A single term can still vanish at $1_S$ simply by not containing it.

## 2. Pairing counts (Proved; they only give constants)

**Natural pair family.** For a 6-set $S$ and a perfect matching $\{p_1,p_2,p_3\}$ of $S$, the plane $P=\{p_1,p_2,p_3,1_S\}$ satisfies $p_1+p_2+p_3=1_S$, and $D\vert_P=\mathbf 1_P-\delta_{1_S}$ has rank 2. There are $15\binom n6$ such planes.
- Each needs $\ge2$ terms meeting $P$, and a term containing $P$ has, by Lemma 1.1, the pattern $\lambda(1,1,1,\pm1)$ up to affine signs.
- But $P$ itself is **poor**: its edge graph is a perfect matching. So by `29` Thm 2.3 the mod-8 character *is* a stabilizer phase on it, and a common-support pair on $P$ realises $\mathbf 1_P-\delta_{1_S}$ exactly.
- So planes carry no blindness, and the count gives $N(P)\ge2$ only. Summing, $\sum_PN(P)\ge2\cdot15\binom n6$ against $\sum_PN(P)\le r\cdot15\binom n6$: $r\ge2$.

**Rich pair family.** Pairs $(p,p')$ with $p$ an edge, $p'$ of weight 6, both in a common rich flat. Blindness constrains only terms whose support contains a rich flat through both. The target difference ($1$ vs $0$) must be produced by a sum of terms. As in §3 below, **rich terms alone can produce any function** (characters are rich stabilizer states), so no pair is "unbreakable" by rich terms. A term breaks a pair by any mismatch of support or phase, and one full-support term already meets every pair. So $\#\text{pairs}/\max\text{breaks}\le1$.

## 3. The local certificate on 6-sets (Proved)

**Proposition 3.1.** For every 6-set $S$, let $\mathcal T_S$ be the set of terms meeting $V_S$. Then $\lvert\mathcal T_S\rvert\ge3$. If every trace $A_j\cap V_S$ ($j\in\mathcal T_S$) is rich, then $\lvert\mathcal T_S\rvert\ge4$.

*Proof.* The traces form a decomposition of $D^6_2$. If there are exactly 3, it is minimal, hence by Thm 7 the sieve pair plus the point $-\delta_{1_S}$. A point trace is poor. $\square$

**Proposition 3.2 (rich terms span everything; Proved).** On $V_S$ (a 5-dimensional flat) the $32$ characters $(-1)^{\lambda\cdot x}\mathbf 1_{V_S}$ are full-support stabilizer states on a rich flat, and they span all functions on $V_S$. Hence $D^6_2$ is a combination of rich terms (e.g. the sieve pair plus the 32-term Fourier expansion of $\delta_{1_S}$). **So blindness is never an absolute obstruction, only a cost.** The exact local cost $k_0(S):=$ the least number of rich-trace terms realising $D^6_2$ satisfies $4\le k_0\le34$. I did not pin it down. By Lemma 1.1 a common-support rich pair cannot do it, so $k_0\ge4$ is sharp for this argument.

## 4. Why no global count of this type gets past constants (Proved obstructions)

**(B1) Big terms meet every local configuration.** A term through the origin meets every $V_S$. More generally a term of vertex span $d$ meets $V_S$ for all $S$ with $S\cap\mathrm{span}\ne\emptyset$. So $\sum_S\lvert\mathcal T_S\rvert\le r\binom n6$, and Prop. 3.1 yields only $r\ge3$ (or $\ge4$). This is route 27's obstruction in the 6-set language.

**(B2) Poor traces are cheap to supply globally.** For the count "every 6-set needs a poor trace containing $1_S$" (the minimal-case conclusion of Prop. 3.1), what matters is how many $1_S$ one term can serve with a poor trace. A flat inside the high-weight region, e.g. $\{x:x_T=1_T\}\cap\{\lvert x\rvert\text{ even}\}$ for $\lvert T\rvert=4$, contains all $\binom{n-4}2$ weight-6 points $1_T+e_a+e_b$. Its trace on each $V_S$ ($S\supseteq T$) is the single point $1_S$, which is poor. So one term serves $\Theta(n^2)$ six-sets, and a single term can serve exponentially many with larger $T$-structures. Pairing counts then give $r\gtrsim\binom n6/\text{(exponential)}$, i.e. nothing.

**(B3) Rich terms emulate poor ones at bounded cost.** Route 26's Prop 3.2 mechanism (sieves on nested flats cancel on huge sets) and Prop. 3.2 above show that the separation at $1_S$ can be done by rich terms at cost $k_0(S)-3=O(1)$ extra terms. So even a perfect local accounting charges only $O(1)$ per 6-set. Since terms are shared across $\Theta(n^{6})$ six-sets, the global bound collapses to a constant.

**Tests on the known tiles (hand counts).**
- *$K_6$-sieve tile on $S$:* traces on $V_S$ are the rich sieve pair plus the junk correction, whose trace is the poor point $1_S$. Exactly the minimal picture of Prop. 3.1.
- *$K_6$-design (efficiency 5), junk line $\{1_{S_1},1_{S_2}\}$:* the line's trace on $V_{S_1}$ and $V_{S_2}$ is a poor point, so one term serves two 6-sets.
- *Route 4's efficiency-6 tile:* same mechanism, the correction serves several junk points.
- *6-sets that are not blocks:* traces of the sieve terms are $\mathrm{Even}(S\cap B)$, rich when $\lvert S\cap B\rvert\ge3$. The certificate of Prop. 3.1 is satisfied by $\ge4$ terms meeting $V_S$ from several blocks, i.e. non-minimally, so no poor trace is needed.

In all tests the blindness requirement is met at bounded cost per configuration and shared across configurations, consistent with (B1)–(B3).

## Summary

**Proved.**
1. **Pointwise blindness (Lemma 1.1).** On a rich quadruple ($\lvert u\wedge v\rvert$ odd) any single term's second-difference sign is $\pm1$, while the mod-8 character has $\pm i$. So a single term cannot mimic weight-mod-8 selection there.
2. **Local certificate (Prop. 3.1).** Every 6-set restriction $V_S$ is met by $\ge3$ terms. If all traces are rich, by $\ge4$ (via Thm 7). In the minimal case one trace is the poor point $1_S$.
3. **Rich terms span everything (Prop. 3.2).** Blindness is a cost, not an obstruction. The local cost is $4\le k_0\le34$ rich terms.
4. **Obstructions to any global pointwise count (§4).**
   - (B1) big terms meet all local configurations, so the counts give $r\ge O(1)$;
   - (B2) one term can supply poor traces at $\Theta(n^2)$ or more junk points $1_S$ (flats $\{x_T=1_T\}$);
   - (B3) rich terms emulate the separation at $O(1)$ extra cost.
   
   The natural matching-plane pairs are poor, so they carry no blindness at all.

**Verdict.** The pointwise mod-4-blindness count gives constants only. It **does not beat $n/2$**, let alone $\Omega(n^2)$: local blindness costs $O(1)$ per configuration, and configurations share terms massively. Route 26 reached the same verdict for junk mass, and route 27 for tight restrictions. Blindness needs to be combined with a statement that forbids *sharing*, i.e. that a single term cannot serve as the separating correction for $\omega(1)$ six-sets whose weight-6 points are far apart. (B2) shows that such a statement is false for high-weight flats. It would therefore have to exploit that those high-weight flats themselves carry junk (their other points have weight $\ne6$ and must cancel), which is again the junk-cost problem.

**Most promising next step.** Measure (B2)'s cost honestly. A flat $\{x_T=1_T\}\cap\ldots$ serving many $1_S$ also contains many points of weight $4,8,\dots$, which are zeros of $D$ and must be cancelled. Is the total cancellation cost, in rank, of serving $m$ junk points $\Omega(m)$? That is a sharper, pointwise form of route 26's Conjecture 3.4, and it is the one place where Lemma 1.1 might add a factor.
