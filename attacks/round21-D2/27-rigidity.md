# Route 27 (round 21): rigidity propagation

Pure reasoning, no computation. Labels: **Proved / Sketch / Conjecture / False**. Notation as in `01-d7-exact.md`: $D=D^n_2=\sum_{j\le r}c_js_j$ with supports $A_j\subseteq V_n$ (Fact 0). For a flat $R$ let $N(R)=\#\{j:A_j\cap R\ne\emptyset\}$; $R$ is **tight** if $N(R)=\chi(D\vert_R)$.

## Plan

1. Exact slack accounting for the natural restriction families.
2. Which restrictions can be tight at all, and a census on the known optimal constructions.
3. What tightness plus local rigidity gives, and a proof that it does not force locality.
4. Where it breaks: the common-subspace barrier (route 24) and the reduction back to $W\otimes W$.

## 1. Slack accounting (all Proved)

**(G1).** If $R$ is tight, the terms meeting $R$ restrict to a *minimal* decomposition of $D\vert_R$. Otherwise the restricted decomposition is non-minimal and carries no invariant, since any term can be split into proportional pieces (`01` Part 8, §26).

**Stars.** $R_v=\{x_v=1\}$ carries $W_{n-1}$, so $N(R_v)\ge\lceil\tfrac{n-1}2\rceil$. Let $d_j=\#\{v:A_j\not\subseteq\{x_v=0\}\}$ be the *vertex span* of term $j$. Then
$$\sum_v\big(N(R_v)-\lceil\tfrac{n-1}2\rceil\big)=\sum_jd_j-n\lceil\tfrac{n-1}2\rceil\le rn-n\lceil\tfrac{n-1}2\rceil .$$
So all stars are tight iff $\sum_jd_j=n\lceil\tfrac{n-1}2\rceil$, and the linear bound $r\ge\lceil\tfrac{n-1}2\rceil$ is exactly the statement that the total star slack is $\ge0$.

**Coordinate-zero restrictions.** $R_S=\{x_i=0\ \forall i\notin S\}$ carries $D^{\lvert S\rvert}_2$, and $N(R_S)\ge\#\{j:0\in A_j\}$ for every $S$. So if $z$ terms contain the origin, $R_S$ can be tight only when $\chi(D^{\lvert S\rvert}_2)\ge z$.

**Split restrictions.** $R_{A,B}=\{\lvert x_A\rvert,\lvert x_B\rvert\text{ odd}\}$ carries $W_A\otimes W_B$ and avoids $0$, and $N(R_{A,B})\le r$. Tightness here is exactly the $\gamma(a,b)$ question.

## 2. Census on the known optimal constructions (Proved, hand counts)

| construction | terms per tile | star $R_v$: $N(R_v)$ vs $\lceil\frac{n-1}2\rceil$ | $R_S$ (through $0$) |
|---|---|---|---|
| $K_5$-sieve Steiner tiling ($\mathrm{eff}\ 5$) | $2$, both through $0$ | $2\cdot\frac{n-1}4=\frac{n-1}2$: **tight at every star** | all $r$ terms meet it: never tight |
| $K_6$-sieve tiling ($\mathrm{eff}\ 5$) | $3$ (pair + junk point) | $3\cdot\frac{n-1}5$: slack $\frac{n-1}{10}$ per star | never tight |
| tile16 ($\mathrm{eff}\ 16/3$) | $3$ | slack $\Theta(n)$ per star | never tight |
| route 4's 30-edge rank-5 tile ($\mathrm{eff}\ 6$) | $5$ | slack $\Theta(n)$ per star | never tight |
| $D^6_2$ (sieve $-\delta_{1^6}$) | global | $N(R_v)=3=\chi(W_5)$: tight at every star | $N(R_S)\ge2$ |

**Observation (Proved).** In every sieve tiling, the tight restrictions are at most the stars, and at the stars the local picture is the blocked optimal decomposition of $W_{n-1}$. For $K_5$ tiles each tile restricts to the full-support F-pair of a $W_4$, which is `03` Lemma 2.2 type F. The origin lies in every sieve support, so *no* restriction through $0$ (all the sub-Dicke restrictions $R_S$) is ever tight. The better tiles (efficiency $>5$) are not even star-tight. **Hence optimal-looking decompositions are rigid only at the $W$-level, never at the $D$-level.**

## 3. What star rigidity gives, and why it does not force locality

**Proposition 3.1 (Proved; locality would suffice).** If every term has vertex span $d_j\le d$, then $r\ge n(n-1)/d(d-1)$. A term with vertex span $d$ covers at most $\binom d2$ edges. So *any* theorem of the form "optimal decompositions have bounded vertex span" gives $\chi(D^n_2)=\Omega(n^2)$ (coverage, as in route 6 §4).

**Proposition 3.2 (Proved; tightness does not force locality).** Star-tightness at every vertex, together with rigid local pictures at every star, is compatible with terms of maximal vertex span. Example: $D^6_2=\tfrac12\mathbf 1_{V_6}-\tfrac12(-1)^{e_2}\mathbf 1_{V_6}-\delta_{1^6}$.
- Every star $R_v$ is tight ($N=3=\chi(W_5)$), and the local picture is the rigid sieve-type $W_5$ decomposition of `01` Theorem 8.
- Yet two terms have $d_j=6=n$.
- By `01` Theorem 7 this is the *only* optimal decomposition of $D^6_2$, so the phenomenon is forced there, not an artefact.

The same happens at $n=5$ (the unique sieve pair has $d_j=5$).

**Proposition 3.3 (Proved; tight stars give only the linear bound).** If all stars are tight, then $\sum_jd_j=n\lceil\frac{n-1}2\rceil$. This bounds $r$ from below only through $d_j\le n$, i.e. $r\ge\lceil\frac{n-1}2\rceil$. Local rigidity at a star (every term's trace is one of the minimal $W_{n-1}$ pieces) constrains $d_j$ only if one also knows that a term cannot have small traces at many stars. Proposition 3.2 shows that it can.

**Conjecture 3.4 (bounded star traces).** In a minimal decomposition of $W_m$, every term's trace contains at most $4$ points of $W_m$. This is true for $m\le5$ by the complete lists (`03` Lemma 2.2, `01` Theorem 8). Even with Conjecture 3.4, a term meeting every star in $\le4$ points has up to $2n$ edges. Coverage then gives only $r\gtrsim n/4$, again linear.

## 4. Where rigidity propagation breaks

**Break 1: the tight restrictions are the wrong ones (Proved).**
- The quadratic content of $D^n_2$ lives in the restrictions through $0$ (the sub-Dickes $R_S$) and in the split restrictions $R_{A,B}$.
- Restrictions through $0$ are never tight as soon as many terms contain the origin, and every sieve tile consists of such terms (§1, §2). This is exactly **route 24's barrier**: supports sharing a common linear subspace $L$ make every restriction meeting $L$ non-tight, so (G1) gives no information there.
- The restrictions that can be tight (stars, $\{x_v=1,x_w=0\}$, and split $R_{A,B}$) avoid $0$, and their total rank is only $\Theta(n^2)$ against a budget of $\sum_jd_j\le rn$.

**Break 2: averaging gives tightness only at slack-free scale (Proved).** If $r\le(\tfrac12+\epsilon)n$, the total star slack is $\le\epsilon n^2+O(n)$. That is compatible with *every* star having slack $\approx\epsilon n$. For $\epsilon>0$ fixed, no star need be tight, and (G1) says nothing. So the averaging idea cannot even improve the linear constant: tightness is forced only at $\epsilon\approx0$, where the linear bound is already sharp.

**Break 3: the split restrictions reduce to $W\otimes W$ (Proved).** Averaging $N(R_{A,B})\le r$ over balanced partitions gives $r\ge\chi(W_{n/2}\otimes W_{n/2})$, the known reduction. Tightness at $R_{A,B}$ would require understanding minimal decompositions of $W_a\otimes W_b$. Rigidity of those is known only for $\gamma(3,4)$ (`03` Thm 4.1, a rank-3 phenomenon), and route 3's Proposition 6.2 barrier applies to any factor-generic multiplicativity.

**What would rescue it (Conjecture/Sketch).** A statement forcing *locality*: every optimal decomposition of $D^n_2$ can be modified, at no cost in $r$, so that each term has vertex span $O(1)$. Together with Proposition 3.1 this gives $\Omega(n^2)$. Proposition 3.2 shows that locality fails literally for $n\le6$ (the unique optimal decompositions are global). So any locality statement must be asymptotic or "up to modification". It must also defeat route 24's common-subspace configurations, where global terms share a subspace and cancel on it. I see no mechanism in (G1) for that.

## Summary

**Proved.**
1. Exact star-slack identity $\sum_v(N(R_v)-\lceil\frac{n-1}2\rceil)=\sum_jd_j-n\lceil\frac{n-1}2\rceil$. Restrictions through the origin are never tight once many terms contain $0$.
2. Census: the $K_5$-sieve tiling is tight at every star and nowhere else. $K_6$ tiles, tile16 and the efficiency-6 tile are not even star-tight. No sieve tiling is tight at any sub-Dicke restriction.
3. Locality ($d_j\le d$) would give $r\ge n(n-1)/d(d-1)$. But tightness plus local rigidity does not force locality: $D^6_2$'s unique optimal decomposition is star-tight everywhere with global terms (Prop. 3.2).
4. Averaging forces tightness only when $r=\lceil\frac{n-1}2\rceil+o(1)$. So rigidity propagation cannot improve even the linear constant $\tfrac12$.

**Conjecture.** 3.4: bounded star traces in minimal $W_m$ decompositions (true for $m\le5$). Even this yields only linear bounds.

**Where it breaks, exactly.** The only restrictions that can be tight avoid the origin, and those carry total rank $\Theta(n^2)$ against a budget of $rn$. The quadratic information sits in restrictions through $0$ (killed by route 24's common-subspace barrier) or in $W\otimes W$ splits (the known crux).

**Next step, if any.** Prove a locality-up-to-modification theorem for optimal decompositions, e.g. that terms through $0$ can be replaced by sieve tiles on bounded flats without increasing $r$. That is a new idea, not a consequence of (G1)–(G3).
