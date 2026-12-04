# LOWCAP by smoothing: dominating operators for $|T\rangle\langle T|$

Target: ledger card S44260 (LOWCAP). Route: replace $|T\rangle\langle T|^{\otimes n}$ by a positive
combination of products of stabilizer projectors and bound $\sum_s\mu_s\|P_Vs\|^2$.

## 0. Prior cards checked
- Capture index `ledger/objects/object-S0040--capture.md` read. Closest cards: S43500 (sector lemma: capture
  in $\{+,+i\}$ dictionary coordinates), S41670 (product dictionary $\{+,+i\}$ is subadditive), S42043/S42044
  (sector certificates; SA for non-stabilizer letters fails), S4550 (code mass), S2305/S2301 (rank-extent).
- A search of `ledger/cards` for "dominat", "smooth", "Loewner" found no card that bounds $|T\rangle\langle T|$
  by stabilizer projectors. The nearest object is S40642 (SDP $P_V\preceq\sum w_\psi|\psi\rangle\langle\psi|$,
  a different quantity). Section 4 uses the point-rank cards S39404 (QUP$_\gamma$), S39784 (E-AND$_A$), S4522, S4532,
S40484, S4460, S40160 (from `ledger/objects/object-S0001--full-support.md`).

Notation. $F=\cos^2(\pi/8)=\frac{2+\sqrt2}4$, $\beta=\log_2(1/F)\approx0.2284$, $v=|T\rangle^{\otimes n}$,
$A=(X+Y)/\sqrt2$ (so $A|T\rangle=|T\rangle$, $A\,Z|T\rangle=-Z|T\rangle$), $\kappa=3-2\sqrt2\approx0.1716$,
$\sigma=\frac{3(2-\sqrt2)}2=\frac{3}{4F}\approx0.87868$ ($\log_2\sigma\approx-0.18653$),
$\mathrm{cap}_V(\psi)=\|P_V\psi\|^2$, $Z_S=\prod_{j\in S}Z_j$.

## 1. Dominance and single-state values

**Lemma 1 (three forms of the smoothing operator).** Let $G=|{+}\rangle\langle{+}|+|{+i}\rangle\langle{+i}|$ and
$\hat G=G/(1+1/\sqrt2)=(2-\sqrt2)G$. Then
(a) $G=I+\frac{X+Y}2=I+\frac{A}{\sqrt2}$, eigenvalues $1\pm1/\sqrt2$, top eigenvector $|T\rangle$, so $|T\rangle\langle T|\preceq\hat G$;
(b) $\hat G=|T\rangle\langle T|+\kappa\,Z|T\rangle\langle T|Z$, hence
$\hat G^{\otimes n}=\sum_{S\subseteq[n]}\kappa^{|S|}\,Z_S\,vv^*Z_S$;
(c) $\hat G=F^{-1}\rho$ with $\rho=\frac12(|{+}\rangle\langle{+}|+|{+i}\rangle\langle{+i}|)$ a density matrix, so
$\mathrm{tr}(P_V\hat G^{\otimes n})=F^{-n}\,\mathbb E_{x}\|P_Vx\|^2$, $x$ uniform on $\{|{+}\rangle,|{+i}\rangle\}^{\otimes n}$.

*Proof.* (a) $|{+}\rangle\langle{+}|=\frac{I+X}2$, $|{+i}\rangle\langle{+i}|=\frac{I+Y}2$; $A$ has eigenvalues $\pm1$ and
$|T\rangle\langle T|=\frac{I+A}2$. (b) $Z|T\rangle=|T^\perp\rangle$ is the $-1$ eigenvector of $A$; $\hat G$ has eigenvalue
$(2-\sqrt2)(1+1/\sqrt2)=1$ on $|T\rangle$ and $(2-\sqrt2)(1-1/\sqrt2)=3-2\sqrt2=\kappa$ on $Z|T\rangle$. Tensor and expand.
(c) $F(2-\sqrt2)=\frac{(2+\sqrt2)(2-\sqrt2)}4=\frac12$. $\square$ (complete)

So the smoothed value has two exact readings:
$$\mathrm{sm}(V):=\mathrm{tr}(P_V\hat G^{\otimes n})=\sum_{S}\kappa^{|S|}\,\mathrm{cap}_{Z_SV}(v)=F^{-n}\,\mathbb E_x\|P_Vx\|^2 .\qquad(1)$$
The first is a weighted average of the capture of $v$ by the Pauli translates $Z_SV$ (the same list, multiplied
by $Z_S$); the second is the average capture of a random product stabilizer state of the $\{+,+i\}$ dictionary.
Note also $\sum_S\kappa^{|S|}=(1+\kappa)^n=F^{-n}$ ($1+\kappa=4-2\sqrt2=1/F$).

**Single-state values.** For $V=\mathrm{span}\{|{+}\rangle^{\otimes n}\}$: $|\langle{+}|{+}\rangle|^2=1$, $|\langle{+}|{+i}\rangle|^2=\frac12$,
so $\mathbb E_x\|P_Vx\|^2=(3/4)^n$ and $\mathrm{sm}(V)=(\frac{3}{4F})^n=\sigma^n=2^{-0.18653n}$, against the true
capture $F^n=2^{-0.22845n}$. Loss $(\sigma/F)^n=(1.02945)^n=2^{0.04192n}$.
For $V\ni v$: $\mathrm{sm}(V)\ge\langle v|\hat G^{\otimes n}|v\rangle=1$ and $\mathrm{sm}(V)\le\dim V\cdot\|\hat G\|^n=\dim V$, so the
loss is between $1$ and $d$: no exponential loss (but such $V$ have $d\ge\chi(T^{\otimes n})$ anyway).

## 2. Best dominating decompositions

For a block size $b$ let $\mathcal K_b$ be the cone of positive combinations of $b$-qubit stabilizer projectors and
$$\lambda_b=\min\{\max_{s}\langle s|M|s\rangle:\ M\in\mathcal K_b,\ M\succeq|T\rangle\langle T|^{\otimes b}\},$$
max over $b$-qubit stabilizer states $s$. Always $\lambda_b\ge F^b$ (take $s$ optimal for $T^{\otimes b}$).

**Proposition 2 (one qubit).** $\lambda_1=\sigma=\frac{3(2-\sqrt2)}2$, attained only by $M=\hat G$ and its image
under the Clifford $A$ (which is $\hat G$ again).
*Proof.* Write $M=aI+b\cdot\vec\sigma$. $M\in\mathcal K_1$ iff $a\ge\|b\|_1$ (the six projectors are $\frac{I\pm P}2$).
$M\succeq|T\rangle\langle T|=\frac12(I+t\cdot\vec\sigma)$, $t=(\frac1{\sqrt2},\frac1{\sqrt2},0)$, iff $a-\frac12\ge\|b-\frac t2\|_2$.
The objective is $\max_s\langle s|M|s\rangle=a+\|b\|_\infty$. All three are convex and invariant under $b_x\leftrightarrow b_y$
and $b_z\mapsto-b_z$, so an optimum has $b=(c,c,0)$. Then $a\ge2c$ and $a\ge1-\sqrt2c$ for $c\le\frac1{2\sqrt2}$
($a\ge\sqrt2c$ above, where the objective is $\ge3c>1$). For $c\le\frac1{2+\sqrt2}$ the objective $1-(\sqrt2-1)c$
decreases, above it $3c$ increases: optimum $c=\frac1{2+\sqrt2}$, $a=2c=2-\sqrt2$, value $3c=\sigma$, i.e. $M=\hat G$. $\square$
Without the cone constraint $M=|T\rangle\langle T|$ would give $F$: the whole loss is the price of the cone.

**Proposition 3 (the product loss is the loss over all stabilizer states).** For every $n$-qubit stabilizer state $s$,
$\langle s|\hat G^{\otimes n}|s\rangle\le\sigma^n$, equivalently $\mathbb E_x|\langle s|x\rangle|^2\le(3/4)^n$; equality at $|{+}\rangle^{\otimes n}$.
*Proof.* $\rho=p|T\rangle\langle T|+q\frac I2$ with $p=\frac1{\sqrt2}$, $q=1-\frac1{\sqrt2}$ (both give $\frac12(I+\frac A{\sqrt2})$). So
$\langle s|\rho^{\otimes n}|s\rangle=\sum_{B\subseteq[n]}p^{|B|}(q/2)^{n-|B|}\langle T^{\otimes B}|\rho^s_B|T^{\otimes B}\rangle$, with $\rho^s_B$
the reduced state of $s$ on $B$. For a stabilizer state, $\rho^s_B=2^{\ell-|B|}P_H$ with $H$ the subgroup of the
stabilizer group supported in $B$, $|H|=2^\ell$, $\ell\le|B|$. By the code-mass theorem S4550,
$\|P_HT^{\otimes B}\|^2\le F^\ell$, so the term is $\le F^{|B|}(2F)^{\ell-|B|}\le F^{|B|}$ ($2F>1$). Summing,
$\langle s|\rho^{\otimes n}|s\rangle\le(pF+q/2)^n=(\frac{\sqrt2+1}4+\frac{2-\sqrt2}4)^n=(3/4)^n$; multiply by $F^{-n}$. $\square$ (complete)

So with one-qubit blocks the least exponential loss for $V$ a single stabilizer state is exactly
$(\sigma/F)^n=2^{0.0419n}$.

**Proposition 4 (two-qubit blocks do better).** $\lambda_2=\frac{9}{9+2\sqrt2}\approx0.76088<\sigma^2\approx0.77209$, attained by
$$M_2=\frac{5+\sqrt2(A_1+A_2)+4A_1A_2}{9+2\sqrt2}=\frac{2\sum_{x\in\{+,+i\}^2}|x\rangle\langle x|+6\,(|s_0\rangle\langle s_0|+|\Psi^+\rangle\langle\Psi^+|)}{9+2\sqrt2},$$
$s_0=\frac{|00\rangle+i|11\rangle}{\sqrt2}$ (stabilizers $XY,YX,ZZ$), $\Psi^+=\frac{|01\rangle+|10\rangle}{\sqrt2}$ (stabilizers $XX,YY,-ZZ$).
Per qubit $\lambda_2^{1/2}=0.87229$ against $\sigma=0.87868$ and $F=0.85355$: loss $2^{0.0313}$ per qubit instead of $2^{0.0419}$.
*Proof of the value.* Upper bound: $\sum_x|x\rangle\langle x|=(I+\frac{A_1}{\sqrt2})(I+\frac{A_2}{\sqrt2})$ and
$|s_0\rangle\langle s_0|+|\Psi^+\rangle\langle\Psi^+|=\frac14(2+XX+XY+YX+YY)=\frac12(1+A_1A_2)$, which gives the two forms.
In the $\{T,ZT\}^2$ basis $M_2$ has eigenvalues $1$ on $TT$, $\frac1{9+2\sqrt2}$ twice, $\frac{9-2\sqrt2}{9+2\sqrt2}$, so
$M_2\succeq|TT\rangle\langle TT|$. For a stabilizer state $s'$ with $u=\langle A_1\rangle,v=\langle A_2\rangle,w=\langle A_1A_2\rangle$: products have
$u,v\in\{0,\pm\frac1{\sqrt2}\}$, $w=uv$; entangled ones have $u=v=0$, $w\in\{0,\pm\frac12,\pm1\}$ (at most two of
$XX,XY,YX,YY$ commute in one group). So $\langle s'|M_2|s'\rangle\le\frac{\max(5+2+2,\ 5+4)}{9+2\sqrt2}=\frac9{9+2\sqrt2}$.

*Proof of optimality.* $A$ is a Hermitian Clifford ($AXA=Y$, $AYA=X$, $AZA=-Z$) fixing $|T\rangle$. Averaging a
feasible $M$ over conjugation by $\{I,A_1\}\times\{I,A_2\}$ and the qubit swap keeps it in $\mathcal K_2$, keeps
$M\succeq|TT\rangle\langle TT|$ and does not raise $\max_{s'}\langle s'|M|s'\rangle$. The average lies in
$\mathrm{span}\{I,A_1,A_2,A_1A_2\}$ (per qubit, $I,A$ are even and $Z,(X-Y)/\sqrt2$ odd under conjugation by $A$).
So WLOG $M=\alpha(1+x(A_1+A_2)+yA_1A_2)$. The twirl of a stabilizer projector is $\frac14(1+uA_1+vA_2+wA_1A_2)$, so
$M\in\mathcal K_2$ iff $(x,y)\in C:=\mathrm{conv}\{(\frac{u+v}2,w)\}=\mathrm{conv}\{(\pm\frac1{\sqrt2},\frac12),(0,\pm1)\}$ (the other points
$(\pm\frac1{2\sqrt2},0),(0,\pm\frac12),(0,0)$ are inside). Dominance needs $\alpha(1+2x+y)\ge1$, and the objective is
$\alpha(1+h)$ with $h=\max_{(p,q)\in C}(2xp+yq)=\max(\sqrt2|x|+\frac y2,|y|)$. So $\lambda_2=\min_{C}\frac{1+h(x,y)}{1+2x+y}$.
Negative $x$ or $y$ only lower the denominator, so take $x,y\ge0$. Where $y\le2\sqrt2x$ the ratio
$\frac{1+\sqrt2x+y/2}{1+2x+y}$ decreases in $x$ and in $y$ (numerator derivatives $\sqrt2-2+(\sqrt2-1)y<0$ and
$-\frac12-(\sqrt2-1)x<0$), so the optimum is on the upper edge $y=1-x/\sqrt2$ of $C$, where it is
$\frac{1.5+1.0607x}{2+1.2929x}$, increasing in $x$; the smallest admissible $x$ is where $y=2\sqrt2x$, i.e. $x=\frac{\sqrt2}5$,
$y=\frac45$. Where $y\ge2\sqrt2x$ the ratio $\frac{1+y}{1+2x+y}$ decreases in $x$ and increases in $y$, so again the
optimum is at $(\frac{\sqrt2}5,\frac45)$. Value $\frac{9/5}{1+2\sqrt2/5+4/5}=\frac9{9+2\sqrt2}$. $\square$ (complete for $b=2$)

Remarks. (i) Proposition 4 is about two-qubit states only. Whether
$\max_s\langle s|M_2^{\otimes m}|s\rangle=\lambda_2^m$ over all $2m$-qubit stabilizer states (the analogue of Proposition 3) is
**open**: the code-mass proof does not apply, because $M_2=\frac{(9-2\sqrt2)+(2\sqrt2-8)(\Pi_1+\Pi_2)+16\Pi_1\Pi_2}{9+2\sqrt2}$
($\Pi_j=|T\rangle\langle T|_j$) has a negative coefficient. Spot checks at $m=2$ (products, $s_0\otimes s_0$, Bell pairs across
blocks) give at most $\lambda_2^2$.
(ii) $\lambda_{b'}\le\lambda_b^{b'/b}$ for $b\mid b'$ would follow from the multiplicativity asked in (i). Whether
$\lambda_b^{1/b}\to F$ (asymptotically lossless smoothing) is **open**. A dual certificate: if a distribution $\nu$
on stabilizer states has $\mathbb E_\nu|\langle s'|s\rangle|^2\ge c\,|\langle s|T^{\otimes b}\rangle|^2$ for all stabilizer $s$, then
$\lambda_b\ge c$. With $\nu$ uniform on $\{+,+i\}^b$ this gives $c=F^b\min_sR(s)$, $R(s)=\frac{\langle s|\hat G^{\otimes b}|s\rangle}{|\langle s|T^{\otimes b}\rangle|^2}$,
and $R(s_0)=1+\kappa^2=1.0294<(\sigma/F)^2=1.0598$: this is why the product dominator is not optimal at $b=2$.
(iii) None of this changes Section 3: the per-state loss matters only for termwise arguments (Section 4).

## 3. Is the smoothed statement true, equivalent, or false?

Answer: **(b), equivalent to LOWCAP up to constants**, and for a trivial reason, formula (1).

**Theorem 5 (smoothing is a Pauli average of capture).** For every subspace $V$ of dimension $d$, with
$c(V)=\max_{S\subseteq[n]}\mathrm{cap}_{Z_SV}(v)$,
$$\mathrm{cap}_V(v)\ \le\ \mathrm{sm}(V)\ \le\ \sum_{k=0}^n\kappa^k\min\Big(\binom nk c(V),\ d\Big).$$
*Proof.* Left: the $S=\emptyset$ term of (1). Right: the vectors $Z_Sv$, $S\subseteq[n]$, are an orthonormal basis
($\langle T|Z|T\rangle=0$), so $\sum_{|S|=k}\|P_VZ_Sv\|^2\le\sum_S\|P_VZ_Sv\|^2=\mathrm{tr}P_V=d$; also each term is $\le c(V)$. $\square$ (complete)

**Corollary 5a (equivalence).** (i) If for some $\epsilon,\eta>0$ every list of $\le n^{2+\epsilon}$ stabilizer states has
$\mathrm{sm}(V)<2^{-\eta n}$ (large $n$), LOWCAP (S44260) holds with the same $\epsilon,\eta$.
(ii) If LOWCAP holds with $\epsilon,\eta$, then every such list has $\mathrm{sm}(V)<2^{-\eta'n}$ for large $n$, for every
$\eta'<\min(\eta-H(\theta),\ \theta\log_2(1/\kappa))$ and any $\theta\in(0,\frac12)$ with $H(\theta)<\eta$ ($H$ binary entropy,
$\log_2(1/\kappa)=2.543$). E.g. $H(\theta)=\eta/2$ gives $\eta'\approx\min(\eta/2,\,2.5\,\theta)$.
*Proof.* (i) from the left inequality. (ii) $Z_S$ maps the list to a list of stabilizer states of the same length,
so $c(V)<2^{-\eta n}$. Split the sum at $k=\theta n$: the low part is $\le(n+1)2^{(H(\theta)-\eta)n}$, the high part
$\le d\,\kappa^{\theta n}/(1-\kappa)$ with $d\le n^{2+\epsilon}$. $\square$ (complete)

The same holds for any block dominator that is diagonal in the $\{T,ZT\}^{\otimes b}$ basis with eigenvalue $1$ on
$T^{\otimes b}$ and the other eigenvalues $<1$, e.g. $M_2$ (the weight of $Z_S$ is $\le(\frac{9-2\sqrt2}{9+2\sqrt2})^{|S|/2}$, since a block with
one flip has weight $\frac1{9+2\sqrt2}$ and with two flips $0.5218$).

**Consequences for the counterexample hunt (task 2(c)).** By Theorem 5, $\mathrm{sm}(V)\ge2^{-\delta n}$ forces $c(V)\ge2^{-(\delta+H(\theta))n}/(2(n+1))$ for any $\theta\le\frac12$
with $d\kappa^{\theta n}/(1-\kappa)\le\frac12 2^{-\delta n}$. So a smoothed counterexample is a LOWCAP counterexample (for a
Pauli translate of the list) and vice versa; the smoothed statement cannot be false while LOWCAP is true.
On a fixed $V$ the ratio $\mathrm{sm}(V)/\mathrm{cap}_V(v)$ is unbounded, e.g. $V=\mathrm{span}\{|{-}\rangle^{\otimes k}|{+}\rangle^{\otimes n-k}\}$ has
capture $(1-F)^kF^{n-k}$ and $\mathrm{sm}=(\frac{2-\sqrt2}2)^k\sigma^{n-k}$, ratio $2^k(\sigma/F)^{n-k}$, but this only moves mass
between Pauli translates. The candidates in the brief (spans containing many $\{+,+i\}^n$ states, codes, Hamming-ball
spans) therefore reduce to LOWCAP for their $Z$-translates, and no new counterexample candidate can come from
smoothing. (Spans of $\{+,+i\}$ products are not a counterexample family: their $Z$-translates are spans of products
with letters $\{+,+i\}$ off $S$ and $\{-,-i\}$ on $S$; whether S42043's sector certificates cover all of these I did
not check, so I make no claim beyond Theorem 5 for them.)

## 4. Attempts at a proof beyond rank-extent

By Section 3 the smoothed bound is LOWCAP. What smoothing can add is a different way to bound it: by (1),
$\mathrm{sm}(V)=F^{-n}\mathbb E_x\|P_Vx\|^2$ with $x$ a random *stabilizer* product state, so only stabilizer-stabilizer
overlaps ($0$ or $2^{-r}$) enter. The three natural ways to use this, and what each gives:

**Proposition 6 (extent transfer; complete).** $\mathrm{sm}(V)\le d\,\max_{w\in V,\|w\|=1}\xi(w)\,\sigma^n\le d\,\mathcal S(d)\,\sigma^n$, with
$\xi$ the stabilizer extent and $\mathcal S(d)=2^{12\sqrt{d\log_2(2d)}}$ the bound of S2301/S2305.
*Proof.* $\mathrm{tr}(P_V\hat G^{\otimes n})\le d\max_{w}\langle w|\hat G^{\otimes n}|w\rangle$. Write $w=\sum_tc_tt$ with $\|c\|_1^2=\xi(w)$; then
$\|\hat G^{\otimes n/2}w\|\le\sum_t|c_t|\,\|\hat G^{\otimes n/2}t\|\le\sqrt{\xi(w)}\,\sigma^{n/2}$ by Proposition 3. $\square$
Outcome: LOWCAP for $12\sqrt{d\log_2 2d}+\log_2d<(0.1865-\eta)n$, *worse* than the direct S2305 route
($\mathrm{cap}\le\mathcal S(d)F^n$, constant $0.2284$). Same $n^2/\log n$ scale, smaller constant.

**Frame transfer (complete, one line).** If $V$ has a stabilizer basis $s_1..s_d$ with Gram $\lambda_{\min}\ge\lambda$, then
$\|P_Vx\|^2\le\lambda^{-1}\sum_i|\langle s_i|x\rangle|^2$, so $\mathrm{sm}(V)\le d\sigma^n/\lambda$, again worse than the direct $dF^n/\lambda$.

Both lose exactly the per-state factor $(\sigma/F)^n$ of Section 2 (or $(\lambda_2^{1/2}/F)^n$ with $M_2$, if Remark (i)
holds). Smoothing can only win if the capture of a *stabilizer* target by a stabilizer span obeys a law that the
capture of $v$ is not known to obey. The natural such law is termwise:

**Definition.** $K_n(N)=\sup\|P_Vx\|^2/\max_i|\langle s_i|x\rangle|^2$ over $n$-qubit stabilizer states $x$ and lists
$s_1..s_N$ of stabilizer states with span $V$ (ratio $0$ if all overlaps vanish; then $P_Vx=0$, since
$\|P_Vx\|^2=\langle x|P_Vx\rangle$ and $P_Vx\in\mathrm{span}\{s_i\}$). $K_n$ is nondecreasing in $N$ and in $n$ (pad with $|0\rangle$).

**Proposition 7 (termwise transfer; complete).** $\mathrm{cap}_V(v)\le\mathrm{sm}(V)\le K_n(d)\,d\,\sigma^n$. Hence if
$\log_2K_n(N(n))+\log_2N(n)<(0.18653-\eta)n$ for large $n$, LOWCAP holds for lists of length $N(n)$.
*Proof.* $\mathbb E_x\|P_Vx\|^2\le K_n(d)\,\mathbb E_x\max_i|\langle s_i|x\rangle|^2\le K_n(d)\sum_i\mathbb E_x|\langle s_i|x\rangle|^2\le K_n(d)\,d\,(3/4)^n$
by Proposition 3; multiply by $F^{-n}$. $\square$
So a *polynomial* termwise law $K_n(N)\le AN^C$ would give LOWCAP for all lists of length $2^{cn}$,
$c<0.1865/(C+1)$, far beyond $n^{2+\epsilon}$. This is where the route meets the point-rank problem:

**Theorem 8 (termwise laws are point-rank lower bounds; complete).** Let $Q(m)$ be the full-support stabilizer
rank of $|0^m\rangle$ (S39404, the AND / point case). Then $K_n(Q(m))\ge2^m$ for $m\le n$. In particular:
(a) $K_n(2^k)\ge4^k$ for $2k\le n$, from the identity $|00\rangle=\mathrm{CZ}|{+}{+}\rangle+|{-}{-}\rangle$ ($Q(2)=2$) and tensor powers;
(b) $K_n(N)\ge N^{6/\log_27}=N^{2.137}$ along $N=7^{m/6}$, by $Q(m)\le7^{m/6}$ (S4532), so any polynomial law has $C\ge2.137$;
(c) if the termwise route of Proposition 7 proves LOWCAP at length $N(n)=n^{2+\epsilon}$, then
$Q(m)>((m-1)/0.18653)^{2+\epsilon}$ for all large $m$, i.e. superquadratic AND, Conjecture QUP$_\gamma$ (S39404) with
$\gamma=1/(2+\epsilon)$. Best known lower bound: $Q(m)\ge E_\infty(m)\ge m^2/(32\log_2(2m))$ (S40484), only quadratic.
*Proof.* Write $|0^m\rangle=\sum_{i\le Q}c_is_i$ with $s_i$ full-support stabilizer states on $m$ qubits, so
$|\langle0^m|s_i\rangle|^2=2^{-m}$; pad by $|0^{n-m}\rangle$. The span contains $x=|0^n\rangle$, so the ratio is $2^m$.
(a): $\mathrm{CZ}|{+}{+}\rangle=\frac12(|00\rangle+|01\rangle+|10\rangle-|11\rangle)$, $|{-}{-}\rangle=\frac12(|00\rangle-|01\rangle-|10\rangle+|11\rangle)$, both full support;
the $k$-fold tensor power puts $|0^{2k}\rangle$ in the span of $2^k$ states each of overlap $4^{-k}$.
(c): take $m=\lceil0.18653n\rceil$. If $Q(m)\le N(n)$, then $\log_2K_n(N(n))\ge m\ge0.18653n$, contradicting the
hypothesis. So $Q(\lceil0.18653n\rceil)>n^{2+\epsilon}$ for all large $n$. $\square$
The conclusion of (c) is the E-AND / QUP line (S39404, S39784), open and parked; the route is therefore at least
as hard as superquadratic AND, and it uses the stabilizer structure of $x$ only through a law that AND governs.
Relation to existing cards: $Q(2)=2$ is S4522; for $x$ a point and full-support lists the ratio in $K$ is
$2^n\|P_V|0^n\rangle\|^2=\mathbf 1^TG^{-1}\mathbf 1$, the peak kernel of S4460 ($G$ the normalised Gram matrix), and the question "peak $\le s^2$" was refuted (S4530, now
S0067), consistent with (b); and S40160 already shows that scalar certificates on any target are capped by $Q(n)$.
Theorem 8 is the same phenomenon seen from the $T$ side: termwise smoothing is such a certificate.

**The averaged form (stalled).** Theorem 8 kills only termwise laws. The average itself has a clean reading:
$x_a=S^a|{+}\rangle^{\otimes n}$ ($S$ the phase gate, $a\in\{0,1\}^n$), so by (1)
$$\mathrm{LOWCAP}\iff\ \mathbb E_{a\in\{0,1\}^n}\,\mathrm{cap}_{S^{-a}V}\big(|{+}\rangle^{\otimes n}\big)<F^n2^{-\eta n}\ \text{ for every list of }\le n^{2+\epsilon}\text{ stabilizer states}$$
(up to the constants of Corollary 5a): a stabilizer span can be well aligned with $|{+}\rangle^{\otimes n}$ for only a
$2^{-(\beta+\eta)n}$ share of its $2^n$ diagonal translates $S^aV$. The AND lists of Theorem 8 are consistent with
this (they align for one $a$; a single state aligns on average $(3/4)^n$ by Proposition 3). I found no argument
that controls the average without controlling each translate; every inequality I tried (Cauchy-Schwarz over the
list, Gram/frame bounds, extent, the code-mass induction of Proposition 3 applied to $P_V$ instead of a stabilizer
projector) is termwise or reduces to the frame or extent bound above. The code-mass induction fails for $P_V$ at
the first step: the partial expectation of $P_V$ in $|T\rangle$ on one qubit is not a combination of projectors onto
spans of $\le d$ stabilizer states of the remaining qubits with controlled weights.

## 5. Barrier

Where the route fails, precisely.
1. As a statement, smoothing loses nothing and gains nothing: Theorem 5 / Corollary 5a show
   $\mathrm{sm}$-LOWCAP $\iff$ LOWCAP (constants change, the list length does not). So task 2 has answer (b), and no
   smoothed counterexample can exist unless LOWCAP itself fails for a $Z$-translate.
2. As a method, the only new handle is that targets become stabilizer states. Bounding their capture term by term
   is governed by the AND problem: **any termwise law strong enough to give LOWCAP at length $n^{2+\epsilon}$ implies
   superquadratic AND, $Q(m)>(5.36(m-1))^{2+\epsilon}$** (Theorem 8(c)), and every termwise law has exponent $\ge2.137$
   (Theorem 8(b)). Non-termwise use of the average was not found.
3. The per-state price of smoothing is $(\sigma/F)^n=2^{0.0419n}$ with one-qubit blocks (optimal, Propositions 2-3)
   and $2^{0.0313n}$ with the two-qubit block $M_2$ on two-qubit states (optimal for $b=2$, Proposition 4); it is this
   price that makes the extent and frame transfers (Proposition 6) strictly weaker than the direct routes.

## Hand-back
Proved (all proofs complete unless marked, ids proposed none; no ledger edits):
- Lemma 1 (Sec. 1): $\hat G=|T\rangle\langle T|+\kappa Z|T\rangle\langle T|Z$, $\kappa=3-2\sqrt2$, and $\hat G=F^{-1}\rho$, $\rho=\frac12(P_++P_{+i})$; so
  $\mathrm{sm}(V)=\sum_S\kappa^{|S|}\mathrm{cap}_{Z_SV}(v)=F^{-n}\mathbb E_x\|P_Vx\|^2$. Single state $|+\rangle^{\otimes n}$: $\sigma^n=2^{-0.1865n}$ vs $F^n$.
- Prop. 2-3 (Sec. 2): $\hat G$ is the unique optimal one-qubit dominator in the stabilizer cone; over all $n$-qubit
  stabilizer states $\max\langle s|\hat G^{\otimes n}|s\rangle=\sigma^n$ (via code mass S4550). Least loss $(\sigma/F)^n=2^{0.0419n}$.
  For $V\ni v$ the loss is in $[1,d]$.
- Prop. 4 (Sec. 2): two-qubit blocks: $\lambda_2=9/(9+2\sqrt2)<\sigma^2$, explicit $M_2$ (Bell states $s_0,\Psi^+$ plus
  $\{+,+i\}^2$), exact optimum for two-qubit states; per-qubit loss $2^{0.0313}$.
- Thm. 5 + Cor. 5a (Sec. 3): $\mathrm{cap}_V\le\mathrm{sm}(V)\le\sum_k\kappa^k\min(\binom nkc(V),d)$; smoothed LOWCAP $\iff$ LOWCAP
  (answer (b)); no smoothed counterexample can exist without a LOWCAP counterexample for a $Z$-translate.
- Prop. 6, 7 (Sec. 4): extent/frame transfers give the $n^2/\log n$ scale with a worse constant; termwise law
  $K_n(N)$ for stabilizer targets gives $\mathrm{cap}\le K_n(d)\,d\,\sigma^n$ (polynomial $K$ would give exponential lists).
Barrier (Sec. 4 Thm. 8, Sec. 5; complete): $K_n(Q(m))\ge2^m$, so $K(2^k)\ge4^k$, every polynomial termwise law has
  exponent $\ge2.137$ (S4532), and a termwise proof of LOWCAP at $n^{2+\epsilon}$ implies superquadratic AND
  $Q(m)>(5.36(m-1))^{2+\epsilon}$ = QUP$_\gamma$ (S39404), open; known $Q(m)\gtrsim m^2/\log m$ only.
Open: multiplicativity of $\max_s\langle s|M_2^{\otimes m}|s\rangle$ (Rem. (i)); whether $\lambda_b^{1/b}\to F$; a non-termwise
  bound on $\mathbb E_a\mathrm{cap}_{S^aV}(|+\rangle^{\otimes n})$ (Sec. 4, averaged form).
Methods (for the attempts file):
- one-qubit dominator LP: optimum $\hat G$, loss $2^{0.0419n}$ (proved)
- two-qubit twirled LP: $\lambda_2=9/(9+2\sqrt2)$, multi-block unproved (partial)
- Pauli expansion of $\hat G^{\otimes n}$: smoothed LOWCAP equivalent to LOWCAP (proved)
- smoothing + extent / Gram frame: same $n^2/\log n$ scale, worse constant (barrier)
- smoothing + termwise stabilizer-target capture law: implies superquadratic AND (barrier)
- averaged S-translate form, code-mass induction on $P_V$: no argument found (stalled)
