# auto-S44260-lowcap

## Claim

[[S44260]] (Conj LOWCAP: lists of $n^{2+\epsilon}$ stabilizer states capture less than $2^{-\eta n}$ of $T^{\otimes n}$). Priority high; it reaches [[S41800]] in two hops ([[S44262]], [[S43381]], both refereed). No attempts are recorded. The card was stated by agent C; this claim is by agent B, run 86, 2026-12-04. Reserved ids: S46260-S46299 (S46220-S46259 belong to PR 186, which claimed them first). No open PR claims S44260.

## Method

**Smoothing by the two-state dominance.** Put $G=|{+}\rangle\langle{+}|+|{+i}\rangle\langle{+i}|$. Its eigenvalues are $1\pm\frac1{\sqrt2}$, and $|T\rangle$ is the top eigenvector (up to phase), so
$$|T\rangle\langle T|\le\frac{G}{1+1/\sqrt2},\qquad \|P_Vv\|^2\le(2-\sqrt2)^n\sum_{x\in\{+,+i\}^n}\|P_Vx\|^2 .$$
The right side is $(2-\sqrt2)^n\,\mathrm{tr}(P_VG^{\otimes n})$, which is at most $\dim V$ times the largest value of $\langle w|\hat G^{\otimes n}|w\rangle$ over unit $w\in V$, where $\hat G=G/(1+1/\sqrt2)$. The polynomial factor $\dim V\le n^{2+\epsilon}$ does not matter at the exponential scale.

**Hypothesis.** The smoothed capture $\mathrm{tr}(P_V\hat G^{\otimes n})$, a sum of captures of the $2^n$ product stabilizer states $x\in\{+,+i\}^n$ weighted by $(2-\sqrt2)^n$, is easier to bound than $\|P_Vv\|^2$. Each $x$ is a stabilizer state, so $\|P_Vx\|^2$ is controlled by the stabilizer geometry of $V$ (overlaps $0$ or $2^{-r/2}$), with no irrational amplitudes.

**Check first.** The single state $|{+}\rangle^{\otimes n}$ gives $\langle\hat G\rangle=(\frac{3/2}{1+1/\sqrt2})^n=2^{-0.186n}$, against $F^n=2^{-0.228n}$ for $T$ itself. So the smoothed statement can hold only with $\eta<0.186$, which LOWCAP allows.

**Possible outcomes.** A proof of the smoothed bound for spans of $n^{2+\epsilon}$ states proves LOWCAP. Otherwise: a class of spans where it holds, or a barrier (a span of polynomially many stabilizer states with smoothed capture $2^{-o(n)}$ larger than its true capture).

Goal mechanism: LOWCAP $\Rightarrow$ MC (S44262) $\Rightarrow$ S41800 (S43381).

## Log

- 2026-12-04 run 86: claimed.
- 2026-12-04 run 86: the smoothing route fails (`README.md#01-agent-smoothing`, fresh-context agent, checked by agent B).
  - $\hat G=|T\rangle\langle T|+(3-2\sqrt2)\,Z|T\rangle\langle T|Z$, so smoothed capture is a weighted sum of captures by the $Z$-translates of the list. It is equivalent to LOWCAP up to constants (Sec. 3): not easier.
  - The only new handle, a termwise bound over stabilizer targets, would prove superquadratic AND (QUP$_\gamma$, S39404), via $Q(2)=2$ (S4522) and S4532 (Sec. 4-5).
  - Side result: the best one-qubit dominator is $\hat G$ (loss $2^{0.0419n}$); on two-qubit blocks the optimum is $9/(9+2\sqrt2)$, with the multi-block bound unproved.
  - No cards. Attempt lines: `ledger/attempts/S44260-2026-12-04-auto-s44260-lowcap.md`. The claim stays open for another method.
- 2026-12-04 run 87: full-support lists (`README.md#02-agent-full-support`, fresh-context agent, checked by agent B).
  - Restricting to full-support phase states buys only a factor 2 (S2322). Clifford-invariant bounds are LOWCAP proofs; full-support conditioning bounds imply superquadratic AND (S39404).
  - The Gowers $U^3$-dual route works but is capped at $\eta<0.1038$ and dominated by extent.
  - Exact capture of Hamming-ball lists: $\Pr[\mathrm{Bin}(n,1-F)\le k]$, far below $dF^n$.
  - What remains: arguments specific to $v$ (flatness, $S_n$-symmetry, the $e_4$ structure). No cards.
- 2026-12-04 run 88: weight enumerators and symmetrisation (`README.md#03-agent-enumerators`, fresh-context agent; section 3.4 checked line by line by agent B).
  - Enumerators alone give no constraint and no interpolation bound (barriers, Props. 2.2, 3.1-3.3).
  - Symmetrisation proves S46260: LOWCAP for lists of defect at most $n/240$, at any length; CAP_poly with exponent 9 on permutation-invariant spans (extends S43701). Sent to a referee (`referees.md#04-referee-s46260`).
  - Referee: Correct, with wording fixes R1-R5 (applied or noted in the card's History). S46260 is refereed. This is the PR's result.

# 01-agent-smoothing

## LOWCAP by smoothing: dominating operators for $|T\rangle\langle T|$

Target: ledger card S44260 (LOWCAP). Route: replace $|T\rangle\langle T|^{\otimes n}$ by a positive
combination of products of stabilizer projectors and bound $\sum_s\mu_s\|P_Vs\|^2$.

### 0. Prior cards checked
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

### 1. Dominance and single-state values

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

### 2. Best dominating decompositions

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

### 3. Is the smoothed statement true, equivalent, or false?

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

### 4. Attempts at a proof beyond rank-extent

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

### 5. Barrier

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

### Hand-back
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

# 02-agent-full-support

## LOWCAP restricted to full-support phase states (FS-LOWCAP)

Agent 02, run on branch auto/S44260-lowcap, 2026-12-04. Target card S44260 (LOWCAP).

### 0. Setup and notation

- $F=\cos^2(\pi/8)=\frac{2+\sqrt2}4$, $\beta=\log_2(1/F)\approx0.22845$, $\omega=e^{i\pi/4}$, $\kappa=\frac{1-F}F=3-2\sqrt2$.
- Functions $g:\mathbb F_2^n\to\mathbb C$ and states are identified by $g\mapsto|g\rangle=2^{-n/2}\sum_xg(x)|x\rangle$, so
  $\langle g|h\rangle=\mathbb E_x\bar g h$ and $\||g\rangle\|^2=\mathbb E|g|^2$. The target is $v=|f\rangle$, $f(x)=\omega^{|x|}$.
- A full-support (fs) stabilizer state is $|i^{q}\rangle$ with $q$ a $\mathbb Z_4$-quadratic form (the isometry of S44940/S4490).
- $\mathrm{cap}_V(h)=\|P_Vh\|^2$ for a unit state $h$; $\xi$ = stabilizer extent; $\xi_V=\max_{w\in V,\|w\|=1}\xi(w)$.
- FS-LOWCAP$(N)$: every span $V$ of at most $N(n)$ fs stabilizer states has $\mathrm{cap}_V(v)<2^{-\eta n}$ for large $n$.
- Gowers norm: $\|h\|_{U^3}^8=\mathbb E_{x,h_1,h_2,h_3}\prod_{\epsilon\in\{0,1\}^3}\mathcal C^{|\epsilon|}h(x+\epsilon\cdot \mathbf h)$; for a state, $\||h\rangle\|_{U^3}:=\|h\|_{U^3}$.

### 1. Prior art

Read: object index `ledger/objects/object-S0001--full-support.md` (163 cards), `object-S0040--capture.md`,
cards S0067, S39404, S39409 (title), S40648, S40649, S40650, S40888/S40889, S4481, S4527, S4528 (title),
S4580, S4547, S40160 (title), S4460, S4530 (refuted, superseded by S0067), S2322, S2305, S41670, S44940,
S4271, S4394, S4550, and the hand-back of `README.md#01-agent-smoothing`. Findings:

1. **No card states FS-LOWCAP.** The nearest cards are about full-support *spans* (S4580, S40648, S44940) with
   arbitrary targets, or about the full-support *rank* of $\omega^{|x|}$ (S4527, S4528), not its capture.
2. **Known range.** S2305 (rank-extent) applies to any stabilizer list, so FS-LOWCAP holds for lists of length
   $o(n^2/\log n)$; nothing beyond that is known for fs lists either.
3. **Exponential lengths.** S4527: $\omega^{|x|}$ is a combination of at most $3\cdot2^{n/2-1}$ ($n$ even; $2^{(n+1)/2}$ for $n$ odd) quadratic phases. So the
   "$d\le2^{cn}$" form of FS-LOWCAP is **false for every $c>\frac12$** (for large $n$ the span contains $v$); only $c<\frac12$ can hold.
4. **Implied by open cards.** S4580 ($\tau(V)\le2^{Cs^c}$, $c<\frac12$) gives, through S4547(1) ($\xi(w)\le\tau(V)$ on $V$),
   $\mathrm{cap}_V(v)\le\tau(V)F^n$, hence FS-LOWCAP at every length $N$ with $CN^c<(\beta-\eta)n$, i.e. $N=n^{1/c-o(1)}$.
   S44940 proves this on spans whose phases have at most $(c-o(1))\log_3s$ quadratic classes: so **FS-LOWCAP holds,
   unconditionally, for lists with $L$ quadratic classes whenever $3^{L-1}\log_2(2Ls)+1<(\beta-\eta)n$** (first clause of
   S44940, $\tau\le2^{1+3^{L-1}\log_2(2Ls)}$); e.g. $L=O(1)$ and $s\le2^{cn}$ with $c<\beta/3^{L-1}$, or $s=n^{O(1)}$ and
   $L\le\log_3n-O(\log_3\log n)$. LOWCAP (S44260) implies FS-LOWCAP trivially.
5. **Product dictionary.** S41670: any $R$ products from $\{|{+}\rangle,|{+i}\rangle\}^{\otimes n}$ capture $\le\min(1,RF^n)$. Section 2 computes
   the Hamming-ball case exactly; it is consistent with S41670 and is no counterexample.
6. **FID line.** S40648 (FID$_{\rm fs}$) lower-bounds the fs-fidelity of span vectors; it does not bound the capture of a
   fixed target (a unit $w$ with $\langle w|v\rangle^2=c$ says nothing about $F_{\rm fs}(w)$ versus $v$). I found no reduction
   FID$_{\rm fs}\Rightarrow$ FS-LOWCAP and do not claim one.

**Proposition 1.1 (orbit form is LOWCAP; complete).** Let $\mathcal C_n$ be the Clifford group. For every $d$:
(i) if every span $W$ of at most $2d-1$ fs stabilizer states has $\mathrm{cap}_W(Cv)<2^{-\eta n}$ for all $C\in\mathcal C_n$,
then every span of $d$ stabilizer states has $\mathrm{cap}_V(v)<2^{-\eta n}$;
(ii) conversely LOWCAP at length $d$ gives the hypothesis of (i) at length $d$.
*Proof.* (i) S2322(2): there is $U=H^{\otimes n}D_B\in\mathcal C_n$ and an fs span $W\supseteq UV$ with $\dim W\le r\le2d-1$.
Then $\mathrm{cap}_V(v)=\mathrm{cap}_{UV}(Uv)\le\mathrm{cap}_W(Uv)$. (ii) $\mathrm{cap}_W(Cv)=\mathrm{cap}_{C^\dagger W}(v)$ and $C^\dagger W$ is a stabilizer
span of the same length. $\square$

So FS-LOWCAP is LOWCAP with the target frozen to one point of its Clifford orbit. What is fs-preserving is
smaller: the *monomial* Cliffords $\mathcal M_n$ (those mapping each $|x\rangle$ to a multiple of some $|x'\rangle$; generated by
$X$, CNOT, $S$, CZ). They map fs states to fs states (a Clifford image of a stabilizer state is one, and a monomial
map keeps full support), and they map $v$ to $|\theta(x)\omega^{|Mx+a|}\rangle$, $\theta$ a $\mathbb Z_4$-quadratic phase.

**Proposition 1.2 (Clifford-invariant routes transfer; complete).** Suppose $\Phi$ is a function of subspaces with
$\Phi(CW)=\Phi(W)$ for $C\in\mathcal C_n$ and $\Phi(W)\le\Phi(W')$ for $W\subseteq W'$, and $G$ a Clifford-invariant function of
states. If $\mathrm{cap}_W(h)\le\Phi(W)G(h)$ for all states $h$ and all fs spans $W$ of dimension $\le 2d-1$, and
$\Phi\le B$ on those, then $\mathrm{cap}_V(h)\le B\,G(h)$ for every stabilizer span $V$ of dimension $d$.
*Proof.* With $U,W$ from S2322, $\mathrm{cap}_V(h)=\mathrm{cap}_{UV}(Uh)\le\mathrm{cap}_W(Uh)\le\Phi(W)G(Uh)\le B\,G(h)$. $\square$
Hence a proof of FS-LOWCAP that bounds the capture through a Clifford-invariant pair $(\Phi,G)$, uniformly over
targets, is automatically a proof of LOWCAP at half the length. Examples: $\Phi=\xi_W$, $G=F_{\rm stab}$ (the
rank-extent route); $\Phi=D(W)^2$, $G=\|\cdot\|_{U^3}^2$ (Section 3; Clifford invariance proved in Lemma 3.3).

### 2. Hamming-ball product lists: exact capture

For $S\subseteq[n]$ let $u_S=\bigotimes_{j\in S}|{+i}\rangle\otimes\bigotimes_{j\notin S}|{+}\rangle$ (fs states), and $B_k=\mathrm{span}\{u_S:|S|\le k\}$.

**Proposition 2.1 (complete).** $B_k=\mathrm{span}\{|{-}\rangle^{\otimes R}|{+}\rangle^{\otimes R^c}:|R|\le k\}$, so $\dim B_k=\sum_{j\le k}\binom nj$ and
$$\mathrm{cap}_{B_k}(v)=\Pr[\mathrm{Bin}(n,1-F)\le k]=\sum_{j=0}^k\binom nj(1-F)^jF^{n-j}.$$
*Proof.* $|{+i}\rangle=|{+}\rangle+w$ with $w=\frac{i-1}{\sqrt2}|1\rangle$. Expanding, $u_S=\sum_{S'\subseteq S}w^{\otimes S'}\otimes|{+}\rangle^{\otimes(S')^c}$; the
transition matrix from $\{w^{S'}|{+}\rangle^{(S')^c}\}_{|S'|\le k}$ to $\{u_S\}_{|S|\le k}$ is unitriangular for inclusion, so both
families span the same space. Next $|1\rangle=(|{+}\rangle-|{-}\rangle)/\sqrt2$, so $w^{\otimes S'}|{+}\rangle^{(S')^c}$ is a unitriangular
combination of $|{-}\rangle^{R}|{+}\rangle^{R^c}$, $R\subseteq S'$. The latter vectors are orthonormal, so
$\mathrm{cap}_{B_k}(v)=\sum_{|R|\le k}|\langle{-}|T\rangle|^{2|R|}|\langle{+}|T\rangle|^{2(n-|R|)}$, with $|\langle{+}|T\rangle|^2=F$, $|\langle{-}|T\rangle|^2=\frac{|1-\omega|^2}4=1-F$. $\square$

Consequences. (a) Fixed $k$: $\mathrm{cap}=(1+o(1))\binom nk\kappa^kF^n$ and $d=(1+o(1))\binom nk$, so
$\mathrm{cap}/(dF^n)\to\kappa^k$, $\kappa=3-2\sqrt2$: far below S41670's $\min(1,dF^n)$, and polynomial lists of this kind capture
$\Theta(n^kF^n)$. (b) $k=\theta n$, $\theta<1-F\approx0.1464$: $d=2^{(H(\theta)+o(1))n}$ and $\mathrm{cap}=2^{-(D(\theta\|1-F)+o(1))n}$; capture
reaches $\frac12$ only at $\theta=1-F$, $d=2^{0.6008n}$, worse than the exact span of S4527 ($2^{n/2}$). No
Hamming-ball list is a counterexample to FS-LOWCAP at any length $2^{cn}$, $c<\frac12$, with $\eta=D(H^{-1}(c)\|1-F)>0$.

(c) Block version. If $T^{\otimes b}\in L$ for a span $L$ of $r$ fs states on $b$ qubits (S4527: $b=2$, $r=3$,
$L=\mathrm{span}\{|{+}{+}\rangle,|{+i}{+i}\rangle,|{-}{-}\rangle\}$) and $u_0\in L$ is a stabilizer state with $p=|\langle u_0|T^{\otimes b}\rangle|^2$, the
truncation "at most $k$ of the $m=n/b$ blocks differ from $u_0$" is $\bigoplus_{|R|\le k}u_0^{\otimes R^c}\otimes(L\ominus u_0)^{\otimes R}$
(orthogonal sum; same triangularity argument), of dimension $\sum_{j\le k}\binom mj(r-1)^j$, and captures exactly
$\Pr[\mathrm{Bin}(m,1-p)\le k]$ with $p\le F^b$ (stabilizer fidelity is multiplicative for $T$, S4550 with $\ell=n$). For
fixed $k$ this is again $O(d\,F^n)$. So **truncated tensor-power families never beat $O(d)F^n$ at polynomial $d$**;
they are covered by the sector method (S42043, S42045) anyway.

### 3. Attempted proof via higher-order Fourier structure

#### 3.1 Reduction to a classical quartic phase

By Lucas, bit $j$ of $|x|$ is $e_{2^j}(x)\bmod2$, so $|x|\equiv e_1+2e_2+4e_4\pmod 8$ (each $e_i$ read mod 2) and
$$f(x)=\omega^{|x|}=P(x)\,(-1)^{e_4(x)},\qquad P=\omega^{e_1}i^{e_2}=\tfrac{(1+\omega)+(1-\omega)(-1)^{e_1}}2\cdot\tfrac{(1+i)+(1-i)(-1)^{e_2}}2 .$$
$P$ is unimodular and a combination of the four classical quadratic phases $(-1)^{ae_1+be_2}$.

**Proposition 3.1 (complete).** Let $u=|(-1)^{e_4}\rangle$. For every space $V$ spanned by $d$ quadratic phases there is a
space $V'$ spanned by at most $4d$ quadratic phases with $\mathrm{cap}_{V'}(u)\ge\mathrm{cap}_V(v)$, and vice versa.
*Proof.* Take $g\in V$ with $\mathbb E|g|^2=1$. Then $\langle v|g\rangle=\mathbb E\,\bar u\bar P g=\langle u|\bar Pg\rangle$, $\mathbb E|\bar Pg|^2=1$ because $|P|=1$,
and $\bar Pg\in V':=\mathrm{span}\{(-1)^{ae_1+be_2}\phi_j\}$. The converse uses $u=\bar P\cdot f$ in the same way. $\square$
So FS-LOWCAP is, up to a factor 4 in length, the statement that $n^{2+\epsilon}$ $\mathbb Z_4$-quadratic phases cannot hold
$2^{-\eta n}$ of the $L^2$ mass of the classical quartic $(-1)^{e_4}$ (the function of the Green-Tao /
Lovett-Meshulam-Samorodnitsky counterexample to the naive $U^4$ inverse conjecture). S4528 records the
rank version (fs ranks of $(-1)^{e_4}$ and $\omega^{|x|}$ agree within a factor 4).

#### 3.2 Gowers norms of the target

Standard facts used: $\|h\|_{U^{k+1}}^{2^{k+1}}=\mathbb E_a\|\Delta_ah\|_{U^k}^{2^k}$ with $\Delta_ah(x)=h(x+a)\overline{h(x)}$; $\|g\|_{U^2}^4=\sum_b|\hat g(b)|^4$,
$\hat g(b)=\mathbb E_xg(x)(-1)^{b\cdot x}$; $|\mathbb Eh|\le\|h\|_{U^3}$; $\|\cdot\|_{U^3}$ is a norm, invariant under affine bijections of
$\mathbb F_2^n$, and multiplicative over tensor products on disjoint coordinates.

(G) *A $\mathbb Z_4$-quadratic phase $\phi=i^q$ has $\Delta_{h_1}\Delta_{h_2}\Delta_{h_3}\phi\equiv1$, so $\|\phi h\|_{U^3}=\|h\|_{U^3}$.* Indeed for one
coordinate $x\oplus h=x+h-2xh$, so $i^{a(x\oplus h)-ax}=i^{ah}(-1)^{axh}$, and the part $i^{2b_{jk}x_jx_k}=(-1)^{b_{jk}x_jx_k}$ is
classical quadratic; hence $\Delta_h\phi$ is a constant times a $\pm1$ affine phase, whose second derivative is constant.

**One-coordinate values.** For $h=(h(0),h(1))=(a,b)$: $\|h\|_{U^3}^8=\frac{|a|^8+|b|^8}{16}+\frac34|ab|^4+\frac18\mathrm{Re}(a^4\bar b^4)$ (the 3-cube in
$\mathbb F_2$ collapses: $h_1=h_2=h_3=0$, or the corners split 4/4 between $x,x+1$, with the conjugation pattern
$h^4\bar h^4$-type only when $h_1=h_2=h_3=1$). For $f$: $a=1,b=\omega$ gives $\frac18+\frac34-\frac18=\frac34$. Hence
$$\|f\|_{U^3}^8=(3/4)^n,\qquad \|v\|_{U^3}^2=(3/4)^{n/4}=2^{-0.10376n},\qquad \|f\|_{U^k}=1\ (k\ge4).$$
For $k=4$: when $h_1=\dots=h_4=1$ the alternating sum of $x\oplus|\epsilon|$ over $\{0,1\}^4$ is $8x-8(1-x)=16x-8$ and
$\omega^{\pm8}=1$; otherwise it is $0$; so every cube product is $1$. Also $\|f\|_{U^2}^4=F^2+(1-F)^2$ per coordinate, but
$U^2$ is useless here: a quadratic phase of rank $r$ has $\|\cdot\|_{U^2}=2^{-r/4}$, so its $U^2$-dual norm is $\ge 2^{r/4}$.
So $U^3$ is the only Gowers norm in which $v$ is small and quadratic phases are cheap.

**Lemma 3.2 (stabilizer states have $U^3$-dual norm 1; complete).** For every normalised stabilizer state $s$ and every $h$,
$|\langle s|h\rangle|\le\|h\|_{U^3}$. In particular $F_{\rm stab}(h)\le\|h\|_{U^3}^2$.
*Proof.* As a function $s=2^{k/2}1_A\phi$ with $A$ an affine subspace of codimension $k$ and $\phi$ a $\mathbb Z_4$-quadratic
phase (Dehaene-De Moor form; the phase on $A$ extends to $\mathbb F_2^n$ by composing with an affine retraction, and
$i^{x\oplus y}=i^{x+y}(-1)^{xy}$ keeps it $\mathbb Z_4$-quadratic). Then $\langle s|h\rangle=2^{-k/2}\mathbb E_{x\in A}\bar\phi h$, and
$|\mathbb E_{x\in A}\bar\phi h|\le\|(\bar\phi h)|_A\|_{U^3(A)}=\|h|_A\|_{U^3(A)}$ by (G) on $A$. Only cubes inside $A$ contribute to
$\|h1_A\|_{U^3}^8$, so $\|h|_A\|_{U^3(A)}^8=2^{4k}\|h1_A\|_{U^3}^8$; and $1_A=2^{-k}\sum_{u\in A_0^\perp}\pm(-1)^{u\cdot x}$ with (G) and the triangle
inequality gives $\|h1_A\|_{U^3}\le\|h\|_{U^3}$. So $|\langle s|h\rangle|\le2^{-k/2}2^{k/2}\|h\|_{U^3}$. $\square$

**Lemma 3.3 ($U^3$ is the Pauli fourth moment; complete; known).** For every state $\psi=|h\rangle$,
$\sum_{P\in\{I,X,Y,Z\}^n}|\langle\psi|P|\psi\rangle|^4=2^n\|h\|_{U^3}^8$. Hence $\|C\psi\|_{U^3}=\|\psi\|_{U^3}$ for every Clifford $C$.
*Proof.* $\langle\psi|X^aZ^b|\psi\rangle=\mathbb E_x h(x)\overline{h(x+a)}(-1)^{b\cdot x}$, whose modulus is $|\widehat{\Delta_ah}(b)|$. Summing fourth
powers over $b$ gives $\|\Delta_ah\|_{U^2}^4$, and over $a$ gives $2^n\mathbb E_a\|\Delta_ah\|_{U^2}^4=2^n\|h\|_{U^3}^8$. Cliffords permute
the Paulis up to phase. $\square$ Check: $T$ has Pauli expectations $1,\frac1{\sqrt2},\frac1{\sqrt2},0$, and $\frac12(1+\frac14+\frac14)=\frac34$.
This identity is the one behind Gross-Nezami-Walter stabilizer testing; $-\log_2\|\psi\|_{U^3}^8$ is the stabilizer
2-Renyi entropy. I claim nothing new here; the point for us is the Clifford invariance.

#### 3.3 The $U^3$ route

For a unit vector $w$ put $\|w\|_{U^3*}=\sup_{h\ne0}|\langle w|h\rangle|/\|h\|_{U^3}$, and for a subspace $V$ put $D(V)=\max_{w\in V,\|w\|=1}\|w\|_{U^3*}$.

**Proposition 3.4 (complete).** For every subspace $V$ (fs or not):
(a) $\mathrm{cap}_V(v)\le\|v\|_{U^3}^2D(V)^2=(3/4)^{n/4}D(V)^2$;
(b) $D(V)^2=\sup_h\mathrm{cap}_V(h)/\|h\|_{U^3}^2$, and $D(CV)=D(V)$ for $C\in\mathcal C_n$;
(c) $\max_{w\in V}\|w\|_{U^3}^{-2}\le D(V)^2\le\xi_V$;
(d) $D(\mathrm{span}\{s\})=1$ for a stabilizer state $s$; in particular for the normalised point $2^{n/2}\delta_0$, whose fs
extent is $\Lambda_{\rm fs}^2\ge\|2^{n/2}\delta_0\|_\infty^2=2^n$ (S4271).
*Proof.* (a) $\mathrm{cap}_V(v)=\max_w|\langle w|v\rangle|^2$. (b) exchange the two suprema; Clifford invariance from Lemma 3.3.
(c) lower: take $h=w$. Upper: if $w=\sum_tc_ts_t$ then $|\langle w|h\rangle|\le\sum_t|c_t|\,\|h\|_{U^3}$ by Lemma 3.2; minimise.
(d) Lemma 3.2 gives $\le1$, $h=s$ gives $\ge1$. $\square$

**Corollary 3.5 (conditional).** If for some $\epsilon,\eta>0$ every span $V$ of at most $n^{2+\epsilon}$ fs stabilizer states has
$D(V)^2\le2^{(0.10375-\eta)n}$ for large $n$ (call this U3D), then FS-LOWCAP holds with $\eta$. By Proposition 1.2
(with $\Phi=D^2$, $G=\|\cdot\|_{U^3}^2$), U3D for fs spans of length $2d$ implies U3D for all stabilizer spans of length $d$,
hence LOWCAP itself with $\eta$.

What the route gains and loses.
- *Gain.* The AND obstruction of `README.md#01-agent-smoothing` Theorem 8 and of the fs-extent route does not touch it: a
  span containing a (padded) point indicator has $D\ge1$ from that vector only, while $\Lambda_{\rm fs}$ and $\tau$ are $\ge2^m$ there
  (Section 4). The dual $U^3$ norm sees stabilizer states of every support as cost 1, like the extent $\xi$.
- *Loss 1 (ceiling).* The route can give at most $\eta<\log_2(4/3)/4=0.10376$, against $\beta=0.22845$ for the
  extent route, because $\|v\|_{U^3}^2=2^{-0.10376n}\gg F^n$.
- *Loss 2 (dominated).* $D(V)^2\le\xi_V$, so every known bound on $D$ comes through the extent: with S2305's
  $\xi_V\le2^{12\sqrt{d\log_2(2d)}}$ the route gives LOWCAP only for $12\sqrt{d\log_2 2d}<(0.10375-\eta)n$, the $n^2/\log n$
  scale with a constant $(0.104/0.228)^2\approx0.21$ times smaller than the direct route. U3D at length $n^{2+\epsilon}$
  is implied by the extent statement $\xi_V\le2^{o(n)}$ for such spans (EXT-type, cf. S39565, S40647), and conversely it
  implies $\|w\|_{U^3}\ge2^{-(0.0519-\eta/2)n}$ for every unit $w$ of such a span, a $U^3$ form of the FID line (S40648)
  for which I have no proof either.
- *No fs advantage.* By Lemma 3.3 everything in the route is Clifford-invariant, so restricting to fs lists buys
  only the factor 2 of S2322 (Proposition 1.2).

**Lower-bound examples for $D$ (all polynomial in $\dim V$; complete).** (i) $V\ni|\omega^{|x_{[m]}|}\rangle\otimes|{+}\rangle^{\otimes n-m}$
with $\dim V\le3\cdot2^{m/2}$ (S4527): $D\ge(4/3)^{m/8}\ge(\dim V/3)^{0.104}$. (ii) $(-1)^{x_1x_2x_3}=1-2\delta_{111}$ on 3 bits lies in the
span of $1$ and the $Q(3)=4$ phases spanning a point (S4522), so in $\le5$ phases, and has
$\|\cdot\|_{U^3}^8=1-2\Pr[\det(h_1,h_2,h_3)=1]=1-2\cdot\frac{168}{512}=\frac{11}{32}$; tensor powers give $D\ge(32/11)^{t/8}=(5^t)^{0.0830}$.
I found no family with $D$ superpolynomial in $\dim V$ at $\dim V=2^{o(n)}$; I also have no argument excluding one.

#### 3.4 The coefficient problem: fs-specific conditioning numbers

The quantities that *do* depend on the fs structure are basis-dependent: the peak $K_V(x)$ (S4460), the fs extent
$\Lambda_{\rm fs,V}^2=\max_{w}\Lambda_{\rm fs}(w)^2$ (S4271, S4394), and $\tau(V)$ (S4547). They satisfy $K_V(x)\le\Lambda^2_{\rm fs,V}$ (a phase is
unimodular, so $|g(x)|\le\sum|c_j|$) and $K_V(x)\le\tau(V)$ (S4547(1)), and each bounds the capture:
$\mathrm{cap}_V(v)\le\xi_VF^n\le\min(\Lambda^2_{\rm fs,V},\tau(V))F^n$. What a conditioning hypothesis would give:

**Proposition 3.6 (complete; restating S4580/S4547 for this target).** If $\tau(V)\le2^{Cs^c}$ for all spans of $s$
fs phases (S4580 with $c<\frac12$), then FS-LOWCAP holds at every length $N(n)$ with $CN^c+\eta n\le\beta n$, i.e.
$N=((\beta-\eta)n/C)^{1/c}$, superquadratic; and by Proposition 1.1, LOWCAP at length $N/2$. The same with
$\Lambda^2_{\rm fs,V}$ in place of $\tau$. (Proof: the displayed inequality.) The point of the next theorem is that these
hypotheses are much stronger than what capture needs.

**Theorem 3.7 (fs conditioning routes imply superquadratic AND; complete).** Let $\Psi$ be any functional on spans of fs
states with $\Psi(V)\ge\max_xK_V(x)$ (e.g. $\Psi=\tau$ or $\Psi=\Lambda^2_{\rm fs,\cdot}$). If for some $\epsilon,\eta>0$ every span of at
most $n^{2+\epsilon}$ fs states has $\Psi(V)\le2^{(\beta-\eta)n}$ for large $n$ (exactly what the route $\mathrm{cap}\le\Psi F^n$ needs for
FS-LOWCAP), then $Q(m)\ge c_0\,m^{2+\epsilon}$ for all $m$, with $Q(m)$ the fs rank of $|0^m\rangle$: superquadratic AND, which is
QUP$_\gamma$ (S39404) with $\gamma=1/(2+\epsilon)$ by S39401.
*Proof.* Let $m=\lfloor(\beta-\eta)n\rfloor+1$ and suppose $Q(m)\le n^{2+\epsilon}$. Take $Q(m)$ phases on $m$ bits whose span contains
$\delta_0$ and tensor each with the constant phase on the other $n-m$ bits (still fs). The span $V$ contains $g=2^{m/2}\delta_0(x_{[m]})$,
$\mathbb E|g|^2=1$, $|g(0)|^2=2^m$, so $\Psi(V)\ge K_V(0)\ge2^m>2^{(\beta-\eta)n}$, a contradiction. So $Q(\lfloor(\beta-\eta)n\rfloor+1)>n^{2+\epsilon}$
for all large $n$; as $Q$ is nondecreasing (pad), $Q(m)\ge c_0m^{2+\epsilon}$. $\square$
Meanwhile this $V$ captures $\mathrm{cap}_V(v)\le\xi_VF^n$ with the point costing $\xi=1$: AND spans are harmless for
the capture of $v$ (Proposition 3.4(d)), but they are the worst case for every fs conditioning number. This is the
same phenomenon as S40160 (scalar certificates are capped by $Q$) and as Theorem 8 of `README.md#01-agent-smoothing`.

#### 3.5 Two further attempts (stalled)

- *Averaging identity.* With $A=(X+Y)/\sqrt2$ (a monomial Clifford: $A|x\rangle=\omega^{1-2x}|1-x\rangle$), $|T\rangle\langle T|=\frac{I+A}2$, so
  $\mathrm{cap}_V(v)=\max_{w}2^{-n}\sum_{h\in\mathbb F_2^n}\langle w|A^{h}|w\rangle$, and every $A^h$ maps fs spans to fs spans. This is the fs analogue of
  the averaged form in `01` Section 4; bounding it needs cancellation among the $2^n$ terms $\langle w|A^h|w\rangle$, and every
  bound I tried ($|\langle w|A^h|w\rangle|\le1$; Cauchy-Schwarz against the Pauli expansion
  $|T\rangle\langle T|^{\otimes n}=2^{-n}\sum_{P\in\{I,X,Y\}^n}2^{-|P|/2}P$, which needs the Pauli spectrum of $w$ to avoid $\{I,X,Y\}^n$) is
  either trivial or Clifford-uniform, hence falls under Proposition 1.2 and Section 3.3.
- *Truncation plus inverse theorem.* Write $g=2^{n/2}w$, $\mathbb E|g|^2=1$, $c=\mathrm{cap}_V(v)$. Truncating at $M$ costs
  $\mathbb E|g|1_{|g|>M}\le1/M$, so for $M=2/\sqrt c$ the 1-bounded $g_M/M$ correlates with $f$ at $\ge c/4$. But $f$ is the
  pseudorandom side ($\|f\|_{U^3}$ small), so one needs $\|g_M\|_{U^3*}$ small, and $g_M$ inherits no structure from $V$;
  a 1-bounded function can have $\|\cdot\|_{U^3*}\approx2^{n/8}$ (random signs). Stalled.

### 3. Attempted proof via higher-order Fourier structure

(to fill)

### 4. Barrier

**Two excluded proof types (complete, from Propositions 1.2, 3.4 and Theorem 3.7).** Consider proofs of FS-LOWCAP at
length $n^{2+\epsilon}$ through an inequality $\mathrm{cap}_V(h)\le\Phi(V)\,G(h)$, uniform over targets $h$ in a class containing $v$.
This does not cover every conceivable proof; it covers the two types below.
1. *$\Phi$ and $G$ Clifford-invariant* (extent $\xi_V$ with fidelity; $D(V)^2$ with $\|\cdot\|_{U^3}^2$, Lemma 3.3; any
   Pauli-spectrum functional). Then the restriction to fs lists is worth only the factor 2 of S2322: the same proof
   gives LOWCAP (Proposition 1.2). The higher-order Fourier input reduces to the stabilizer 2-Renyi entropy
   $\|v\|_{U^3}^8=(3/4)^n$, it caps the gain at $\eta<0.10376$, and the needed bound on $D(V)$ is implied by, and so far only
   provable through, the extent bound $\xi_V$ (Proposition 3.4(c)), i.e. the EXT problem.
2. *$\Phi$ fs-specific and at least the peak $\max_xK_V(x)$* ($\tau$, $\Lambda^2_{\rm fs}$, Gram/$\lambda_{\min}$ certificates). Then the
   required bound $\Phi\le2^{(\beta-\eta)n}$ on lists of length $n^{2+\epsilon}$ implies superquadratic AND, $Q(m)\ge c_0m^{2+\epsilon}$
   (Theorem 3.7), i.e. QUP$_\gamma$ (S39404), open and parked. Spans of $Q(m)$ phases containing a point are the
   obstruction, although they capture $v$ no better than one stabilizer state does.

Gowers norms other than $U^3$ give nothing: $\|v\|_{U^k}=1$ for $k\ge4$ ($f$ is a non-classical cubic phase), and $U^2$
duals of quadratic phases of rank $r$ are $\ge2^{r/4}$ (Section 3.2).

What is left open by the dichotomy: arguments that use $v$ itself in a way that is neither Clifford-uniform nor
peak-controlled. The only fs-specific features of $v$ I found are flatness ($|f|=1$), $\mathcal S_n$-symmetry and the
identity $f=P\cdot(-1)^{e_4}$ with $P$ a unimodular 4-term quadratic combination (Proposition 3.1); the averaged and
truncation attempts of Section 3.5 did not turn any of them into a bound.

### Hand-back

Verdict on FS-LOWCAP: not proved, not refuted; no card states it. It is implied by LOWCAP and by S4580 (via
S4547), and it holds unconditionally on spans with few quadratic classes (S44940; Sec. 1 item 4). Its Clifford-orbit
form is equivalent to LOWCAP. No card ids used, no ledger edits. Proved (all proofs complete):
- Prop. 1.1, 1.2 (Sec. 1): via S2322, fs lists for all Clifford images of $v$ = LOWCAP (length x2); any target-uniform
  bound with Clifford-invariant $(\Phi,G)$ proved on fs spans transfers to all stabilizer spans. The $2^{cn}$ form is
  false for $c>\frac12$ (Sec. 1 item 3, S4527).
- Prop. 2.1 (Sec. 2): $\{+,+i\}$ products with $\le k$ factors $+i$ span the $X$-basis Hamming ball; capture is exactly
  $\Pr[\mathrm{Bin}(n,1-F)\le k]\approx\binom nk\kappa^kF^n$, $\kappa=3-2\sqrt2$. Block truncations of exact local spans give
  $\Pr[\mathrm{Bin}(m,1-p)\le k]$, $p\le F^b$. Never above $O(d)F^n$ at polynomial $d$.
- Prop. 3.1 (Sec. 3.1): $f=P(-1)^{e_4}$ with $|P|=1$ a 4-term quadratic combination, so FS-LOWCAP for $v$ and for
  the classical quartic $(-1)^{e_4}$ are equivalent up to a factor 4 in length.
- Sec. 3.2: $\|f\|_{U^3}^8=(3/4)^n$, $\|f\|_{U^k}=1$ for $k\ge4$; Lemma 3.2: stabilizer states have $U^3$-dual norm 1;
  Lemma 3.3 (known, Gross-Nezami-Walter): $\|\psi\|_{U^3}^8=2^{-n}\sum_P\langle P\rangle^4$, so $U^3$ is Clifford-invariant.
- Prop. 3.4, Cor. 3.5 (Sec. 3.3): $\mathrm{cap}_V(v)\le(3/4)^{n/4}D(V)^2$, $\|w\|_{U^3}^{-2}\le D(V)^2\le\xi_V$; points have $D=1$.
- Thm. 3.7 (Sec. 3.4): if a peak-dominating fs conditioning number ($\tau$, $\Lambda^2_{\rm fs}$) is $\le2^{(\beta-\eta)n}$ on lists of
  length $n^{2+\epsilon}$, then $Q(m)\ge c_0m^{2+\epsilon}$ (superquadratic AND, S39404).
Barrier (Sec. 4): Clifford-invariant routes (extent, $U^3$-dual) get nothing from the fs restriction, and the $U^3$ route
  has ceiling $\eta<0.1038$ and is dominated by extent; fs-specific conditioning routes imply superquadratic AND.
Open: U3D ($D(V)^2\le2^{(0.104-\eta)n}$ at length $n^{2+\epsilon}$); any non-uniform use of flatness, $\mathcal S_n$-symmetry or $e_4$.
Methods:
- Hamming-ball / block truncation of $\{+,+i\}$ and S4527 spans: exact capture, no counterexample (proved)
- quartic reformulation $f=P(-1)^{e_4}$: equivalent problem, no bound (partial)
- Gowers $U^3$ dual norm: Clifford-invariant, dominated by extent, ceiling 0.1038 (barrier)
- fs conditioning ($\tau$, $\Lambda_{\rm fs}$, peak): implies superquadratic AND (barrier)
- averaging over $A^h$ and truncation plus inverse theorem: no argument (stalled)

# 03-agent-enumerators

## Agent 03: weight enumerators at an 8th root of unity (LOWCAP, S44260)

Target: Conjecture LOWCAP (S44260). Method: weight enumerators $W_w(z)=\sum_x \overline{w(x)} z^{|x|}$ evaluated at $\omega=e^{i\pi/4}$.

### 1. Prior art

Read: S44260, S43700, S43701, S43703, S42040 (deprecated, superseded by S4550; proof pointer
`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Lemma C), S41670, S42043, S43861, the object index
`ledger/objects/object-S0040--capture.md`, `attacks/auto-S42940-symmetric-capture/README.md` sections 01-03,
`attacks/round15-symmetric/README.md` (via search), and the hand-backs of 01 and 02 in this directory.
Search terms (cards): "Dicke profile", "mod 4", "mod-4", "symmetric stabilizer", "weight enumerator",
"MacWilliams", "Gleason", "Krawtchouk", "Gauss sum". Findings:

1. **Symmetric stabilizer states (round 15, S1664, S1661, S43700 at $J=0$).** For $n\ge3$ there are exactly 18
   $S_n$-invariant stabilizer rays: 8 full-support $i^{c|x|}(-1)^{d\binom{|x|}2}$, 4 on even/odd weights, 4 GHZ
   $|0^n\rangle+\lambda|1^n\rangle$ ($\lambda^4=1$), and $|0^n\rangle,|1^n\rangle$. Their amplitudes depend only on $|x|\bmod4$ in the
   interior $1\le|x|\le n-1$; they span $V_n$ with $\dim V_n=\min(n+1,6)$, and $T^{\otimes n}\in V_n$ iff $n\le5$.
   S4488 and S4495 are the "mod-4 wall" for near-symmetric terms and low-defect phases.
2. **Projection to $\mathrm{Sym}^n$ (S43701, S43700, S43703).** For a permutation-invariant $W$, $P_Wv\in W\cap\mathrm{Sym}^n$
   (Lemma 2 of the symmetric-capture README); for one orbit, $W\cap\mathrm{Sym}^n=\mathbb C\,\Pi_{\rm sym}s$, and S43701 proves
   $\mathrm{cap}\le2^{24}d^9F^n$ on single orbit spans. S43700: a stabilizer state in $\bigoplus_{j\le J}E_j$ (total spin
   $\ge n/2-J$) is a Pauli-basis GHZ block on all but $8J$ qubits ($J\le n/64$). S43703: the orbit weight
   $d\|\Pi_{\rm sym}s\|^2$ can drop below 1. **Nothing is carded for sums of several orbits or for general lists.**
3. **Code capture as a Pauli weight enumerator (S42040 description, S4550).** $\|P_Cv\|^2\le F^{n-D}$; equivalently the
   signed $\{I,X,Y\}$ weight enumerator of a rank-$r$ group is $\le(1+2^{-1/2})^r$. This is the Pauli-side enumerator;
   the Hamming-weight enumerator of the amplitudes (this file) is its symmetric-sector dual.
4. **Restricted classes already settled for LOWCAP:** block-local lists (S43861, S43901, also at mass $2^{-\eta n}$),
   few quadratic classes (S44940, see 02 Sec. 1), $\{+,+i\}$ products (S41670), sector-admissible product spans
   (S42043, S42045), single orbit spans (S43701).
5. **Weight enumerators / MacWilliams / Gleason** occur in the ledger only as Krawtchouk tooling (S2563, S2564,
   S4110, S3480, S2569) and in the code-capture cards; no card states a constraint on the Hamming-weight
   enumerators of stabilizer states, and no card uses the coherent-state (Majorana/Husimi) picture below.

Notation. $F=\cos^2\frac\pi8$, $\beta=\log_2\frac1F\approx0.22845$, $\omega=e^{i\pi/4}$, $\Pi=\Pi_{\rm sym}$, $v=|T\rangle^{\otimes n}$.
States are written $|w\rangle=\sum_xw(x)|x\rangle$ (unnormalised allowed). $D_k=\binom nk^{-1/2}\sum_{|x|=k}|x\rangle$ (Dicke),
$D^\sigma_k$ the same in the eigenbasis $\{|0_\sigma\rangle,|1_\sigma\rangle\}$ of $\sigma\in\{X,Y,Z\}$. $E_j$ = total-spin-$(\frac n2-j)$
isotypic component; the *defect* $J(w)$ is the largest $j$ with $P_{E_j}w\ne0$. $\mathrm{cap}_V(h)=\|P_Vh\|^2$.

### 2. Structure of $\mathcal W_n$

**Lemma 2.1 (dictionary; complete).** For $z\in\mathbb C$ put $v_z=\big((|0\rangle+z|1\rangle)/\sqrt{1+|z|^2}\big)^{\otimes n}$ (spin-coherent
states; $v=v_\omega$, $v_\theta=v_{e^{i\theta}}$). For every $w$, with $a_k=\sum_{|x|=k}\overline{w(x)}=\binom nk^{1/2}\langle w|D_k\rangle$ and $W_w(z)=\sum_ka_kz^k$:
(a) $\langle w|v_z\rangle=(1+|z|^2)^{-n/2}W_w(z)$, so $W_w=W_{\Pi w}$ and $\langle w|v_z\rangle=\langle\Pi w|v_z\rangle$;
(b) $Q_V(z):=\mathrm{cap}_V(v_z)=\langle v_z|P_V|v_z\rangle=\max_{w\in V}|W_w(z)|^2/(\|w\|^2(1+|z|^2)^n)$ is the Husimi function of $P_V$,
and $\int_{S^2}Q_V\,d\mu=\mathrm{tr}(P_V\Pi)/(n+1)\le\min(\dim V,n+1)/(n+1)$ ($\mu$ the normalised area);
(c) $W_w(\omega)=\sum_{r\in\mathbb Z_8}\omega^rb_r$ with $b_r=\sum_{|x|\equiv r\,(8)}\overline{w(x)}$.
*Proof.* (a) $\langle x|v_z\rangle=z^{|x|}(1+|z|^2)^{-n/2}$. (b) First form is the definition of $P_V$; the integral is the
coherent-state resolution $(n+1)\int|v_z\rangle\langle v_z|d\mu=\Pi$. (c) $\omega^8=1$. $\square$
The six stabilizer points of the sphere are $z\in\{0,\infty,\pm1,\pm i\}$; $v$ sits at $z=\omega$, midway between $+$ and $+i$.

**Proposition 2.2 (no linear constraint; the norm is the whole problem; complete).**
(a) $\mathrm{span}\{W_s:s\text{ stabilizer}\}=\mathbb C[z]_{\le n}$, since $W_{|x\rangle}=z^{|x|}$. So no linear identity, vanishing
pattern or mod-8 periodicity holds for all $W_s$; in particular none holds on $\{W_w:w\in V\}$ for every stabilizer span.
(b) $V_0=\mathrm{span}\{|1^k0^{n-k}\rangle:0\le k\le n\}$ has $\Pi V_0=\mathrm{Sym}^n\ni v$ but $\mathrm{cap}_{V_0}(v)=(n+1)2^{-n}$.
*Proof.* (b) $\Pi|1^k0^{n-k}\rangle=\binom nk^{-1/2}D_k$; the $n+1$ basis states are orthonormal with overlap $2^{-n/2}$ each. $\square$
Consequence: a bound on $\mathrm{cap}_V(v)$ that sees $V$ only through $\Pi V$ (equivalently through the set of
enumerators $\{W_w\}$, without the $\ell^2$ norms $\|w\|$) is trivial (equal to $1$) already at length $n+1$.

**Proposition 2.3 (single values: Hamming enumerator at $\omega$ = Pauli enumerator at $2^{-1/2}$; complete).**
Let $s$ be a normalised stabilizer state with signed stabilizer group $G$ (elements $\pm P$, $P$ a Hermitian Pauli string).
(a) At the four stabilizer points, $|W_s(i^j)|^2=2^n|\langle s|v_{i^j}\rangle|^2\in\{0\}\cup\{2^{n-k}:0\le k\le n\}$.
(b) $|W_s(\omega)|^2=\mathcal E_G:=\sum_{g=\pm P\in G,\ P\in\{I,X,Y\}^n}\pm2^{-\mathrm{wt}(P)/2}$, and $\mathcal E_G\le(1+2^{-1/2})^n=(2F)^n$ (S4550).
*Proof.* (a) overlap of two stabilizer states. (b) $|s\rangle\langle s|=2^{-n}\sum_{g\in G}g$ and $\langle T|P|T\rangle=1,2^{-1/2},2^{-1/2},0$ for
$P=I,X,Y,Z$; multiply by $2^n$ using (a) of Lemma 2.1. The bound is S4550 with $\ell=n$. $\square$
So $|W_s(\omega)|^2\in\mathbb Z[2^{-1/2}]$; the Hamming-weight enumerator at the 8th root and the Z-free Pauli enumerator
of S42040 are the same number. The constraint every $W_s$ satisfies is the *normed* bound $|W_s(\omega)|^2\le(2F)^n\|s\|^2$;
for spans it does not pass to combinations except through the extent (Section 3).

**Proposition 2.4 (mod-8 reduction to the third weight bit; complete).** For $r\in\mathbb Z_4$ let
$u_r=\sum_{|x|\equiv r\,(4)}(-1)^{\lfloor|x|/4\rfloor}|x\rangle$, $N_r=\|u_r\|^2=2^{n-2}+O(2^{n/2})$, $\hat u_r=u_r/\sqrt{N_r}$, and $S$ the phase gate. Then
$v=2^{-n/2}\sum_r\omega^ru_r$ and for every subspace $V$
$$\mathrm{cap}_V(v)\le\sum_{r\in\mathbb Z_4}\mathrm{cap}_V(\hat u_r),\qquad \mathrm{cap}_V(\hat u_r)\le\frac{2^n}{4N_r}\sum_{j=0}^3\mathrm{cap}_{S^{-j\otimes n}V}(v).$$
*Proof.* $\omega^{|x|}=\omega^r(-1)^{\lfloor|x|/4\rfloor}$ for $|x|\equiv r\ (4)$ gives the expansion; then
$|\langle w|v\rangle|\le2^{-n/2}\sum_r\sqrt{N_r}|\langle w|\hat u_r\rangle|$ and Cauchy-Schwarz with $\sum_rN_r=2^n$. Next
$\mathbf 1_{|x|\equiv r(4)}=\frac14\sum_ji^{-jr}i^{j|x|}$, so $\omega^ru_r=\frac{2^{n/2}}4\sum_ji^{-jr}S^{j\otimes n}v$; hence
$|\langle w|u_r\rangle|^2\le\frac{2^n}{16}\cdot4\sum_j|\langle S^{-j\otimes n}w|v\rangle|^2$; divide by $N_r\|w\|^2$. $N_r=\frac14\sum_ji^{-jr}(1+i^j)^n$. $\square$
Since $S^{-j\otimes n}V$ is a stabilizer span of the same length, **LOWCAP for $v$ is equivalent (factor $4+o(1)$ in
capture, same length) to LOWCAP for the four symmetric vectors $\hat u_r$**, which carry exactly the bit
$\lfloor|x|/4\rfloor\bmod2$ that the symmetric stabilizer states cannot see (Sec. 1 item 1). This is the symmetric-sector
form of 02 Prop. 3.1 ($f=P(-1)^{e_4}$, $e_4\equiv\lfloor|x|/4\rfloor$ by Lucas).

### 3. Capture as an extremal problem

#### 3.1 Exact form

For a list $s_1,\dots,s_d$ with Gram matrix $G$ and $\beta_i=\langle s_i|v\rangle=2^{-n/2}W_{s_i}(\omega)$ (Lemma 2.1),
$$\mathrm{cap}_V(v)=\beta^*G^+\beta,\qquad \mathrm{cap}_V(v)^{-1}=\min\{\|w\|^2:\ w\in V,\ W_w(\omega)=2^{n/2}\}.$$
(Standard: $P_Vv=\sum_i c_is_i$ with $Gc=\beta$, and the second is the dual minimum-norm form.) So in enumerator
language LOWCAP says: **every $w$ in a span of $n^{2+\epsilon}$ stabilizer states whose weight enumerator takes the value
$2^{n/2}$ at $\omega$ has $\|w\|^2\ge2^{\eta n}$.** The enumerator data $\beta$ is $d$ numbers bounded by $F^{n/2}$ each (Prop. 2.3);
all the difficulty is in $G^+$, i.e. in the norm, as Prop. 2.2(b) already shows.

#### 3.2 Interpolation from the stabilizer points carries no information

**Proposition 3.1 (complete).** Let $g_4=(|0000\rangle-|1111\rangle)/\sqrt2$ (a GHZ stabilizer state) and $s=g_4\otimes|{+}\rangle^{\otimes(n-4)}$.
Then $W_s(z)=2^{-(n-3)/2}\,(1-z^4)\,(1+z)^{n-4}$ vanishes at all four stabilizer points $z\in\{\pm1,\pm i\}$ of the
equator, while $\mathrm{cap}_{\mathbb Cs}(v)=F^{n-4}/8=(8F^4)^{-1}F^n\approx0.236\,F^n$.
*Proof.* $W_{g_4}=(1-z^4)/\sqrt2$ and $W_{|+\rangle}=(1+z)/\sqrt2$, and $W$ is multiplicative under $\otimes$. At $\omega$:
$|1-\omega^4|^2=4$, $|1+\omega|^2=4F$, so $2^{-n}|W_s(\omega)|^2=2^{-n}\cdot\frac42\cdot\frac{(4F)^{n-4}}{2^{n-4}}=F^{n-4}/8$. $\square$
So no inequality of the form $|W_w(\omega)|\le\Psi\big(\|w\|,W_w(1),W_w(i),W_w(-1),W_w(-i)\big)$ with $\Psi(\cdot,0,0,0,0)<cF^{n/2}\|w\|$
can hold, already for single stabilizer states. (By Prop. 2.4 the only values that do determine $W_w(\omega)$ are the
four odd 8th roots, i.e. the capture of $v$ and of its three $S$-images: no gain.)

#### 3.3 Analytic inequalities on the sphere

**Proposition 3.2 (what holds for every subspace; complete).** For every subspace $V$:
(i) $Q_V\le1$, $Q_V$ is monotone in $V$, and $\int Q_Vd\mu\le\dim V/(n+1)$ (Lemma 2.1(b));
(ii) $\log Q_V(z)+n\log(1+|z|^2)=\max_{w\in V,\|w\|=1}\log|W_w(z)|^2$ is subharmonic on $\mathbb C$ (a supremum of
$\log|\text{holomorphic}|^2$), so Bernstein, Markov, Remez and sub-mean-value inequalities apply to it;
(iii) the one-dimensional space $V=\mathbb Cv$ satisfies (i)-(ii) and has $Q_V(\omega)=1$.
Hence a proof of LOWCAP from (i)-(ii) must add a stabilizer-specific input. *Proof:* (iii) is immediate. $\square$

**Proposition 3.3 (no small arc on the equator; complete).** Let $V_4=\mathrm{span}\{|{+}\rangle^{\otimes n},|{+i}\rangle^{\otimes n},|{-}\rangle^{\otimes n},|{-i}\rangle^{\otimes n}\}$.
Then $Q_{V_4}(e^{i\theta})\ge\cos^{2n}(\mathrm{dist}(\theta,\frac\pi2\mathbb Z)/2)\ge F^n$ for every $\theta$, with equality in the last step only at
the odd multiples of $\pi/4$; and $Q_{V_4}(\omega)\le2F^n(1+o(1))$.
*Proof.* $|\langle{+}|v_{e^{i\phi}}\rangle_1|^2=\cos^2(\phi/2)$, and $S$-images move $\phi$ by $\pi/2$. Upper bound: $V_4$ is spanned by the
orthogonal mod-4 class indicators $\mathbf 1_r=\mathbf 1_{|x|\equiv r(4)}$ (norms $N_r$), so $\mathrm{cap}=\sum_r|\langle\mathbf 1_r|v\rangle|^2/N_r$ with
$\langle\mathbf 1_r|v\rangle=\frac{2^{-n/2}}4\sum_ji^{-jr}(1+i^j\omega)^n$. Here $(1+\omega)^n=(4F)^{n/2}e^{in\pi/8}$, $(1+\omega^7)^n=(4F)^{n/2}e^{-in\pi/8}$, and the
terms $j=1,2$ have modulus $(4(1-F))^{n/2}$. So $|\langle\mathbf 1_r|v\rangle|^2=2^{-n}\frac{(4F)^n}{16}\,2(1+\cos(\frac{r\pi}2-\frac{n\pi}4))(1+o(1))$; dividing by
$N_r=2^{n-2}(1+o(1))$ and summing over $r$ (the cosines sum to $0$) gives $2F^n(1+o(1))$. $\square$
So for four product states the equatorial Husimi function never drops below $F^n$: Remez/Markov-type arguments
("small off an arc around $\omega$, hence small at $\omega$") have no small region to start from, and any arc avoiding
the stabilizer points costs a factor $e^{\Theta(n\ell)}$ for arc length $\ell$, of the same order as $F^{-n}$. Within the
analytic picture, the stabilizer input available is the single-state bound $Q_s(z)\le F_z^n$ (S4550 for the product
$v_z$), and passing it to combinations goes through $|W_w|\le\sum|c_i||W_{s_i}|$, i.e. the extent route (S2305), capped at
the $n^2/\log n$ scale. I record this as a barrier *for this route*, not as a theorem about all proofs.

#### 3.4 Symmetrization: a proof for near-symmetric lists of any length

**Lemma 3.4 (complete).** For every subspace $V$, with $\bar V=\mathrm{span}(S_n V)$:
$\ \mathrm{cap}_V(v)\le\mathrm{cap}_{\Pi V}(v)=\mathrm{cap}_{\bar V}(v)$.
*Proof.* For $w\in V$, $\langle w|v\rangle=\langle\Pi w|v\rangle$ and $\|\Pi w\|\le\|w\|$. $\bar V$ is $S_n$-invariant, so by Lemma 2 of
`attacks/auto-S42940-symmetric-capture/README.md` $\mathrm{cap}_{\bar V}(v)=\mathrm{cap}_{\bar V\cap\mathrm{Sym}}(v)$; and $\bar V\cap\mathrm{Sym}=\Pi\bar V$ ($\Pi$ maps the
invariant $\bar V$ into $\bar V\cap\mathrm{Sym}$ and fixes it), while $\Pi\bar V=\mathrm{span}\{\Pi\pi w\}=\Pi V$. $\square$

**Theorem 3.5 (near-symmetric lists; complete).** Let $n\ge300$, let $J$ be an integer with $0\le J\le n/80$ (the defects are integers, so a real bound may be replaced by its floor), $r=8J$, and let $s_1,\dots,s_d$ ($d$ arbitrary)
be stabilizer states with defect $J(s_i)\le J$, i.e. $s_i\in\bigoplus_{j\le J}E_j$. Then for $V=\mathrm{span}\{s_i\}$
$$\mathrm{cap}_V(v)\le\frac{6(r+1)\binom nr F^n}{1-\epsilon}\le9(r+1)\tbinom nrF^n,\qquad \epsilon=6(r+1)\tbinom nr2^{-n/2}\le0.3 .$$
(Referee note R4: each Gram row has at most $4(r+1)$ off-diagonal entries, so $6(r+1)$ in $\epsilon$ is a loose but valid count.)
*Proof.* (1) By S43700(3) (hypotheses: $n\ge6$, $16J(n+1)/n\le n/2$, $J\le n/64$), $s_i=|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$
with $\sigma=\sigma_i\in\{X,Y,Z\}$ and $|[n]\setminus B|\le r$. In the $\sigma$-basis every string in its support has weight in
$K=[0,r]\cup[n-r,n]$. $\Pi$ commutes with $U^{\otimes n}$ and preserves $\sigma$-weight, so $\Pi s_i\in U_\sigma:=\mathrm{span}\{D^\sigma_k:k\in K\}$.
By Lemma 3.4, $\mathrm{cap}_V(v)\le\mathrm{cap}_U(v)$ with $U=U_X+U_Y+U_Z$.
(2) $U$ is spanned by $m\le6(r+1)$ unit vectors $e_\alpha=D^\sigma_k$. Within one $\sigma$ they are orthonormal. The three
eigenbases are mutually unbiased, so any $\sigma$-string and $\tau$-string ($\sigma\ne\tau$) overlap in modulus $2^{-n/2}$, and
$|\langle D^\sigma_k|D^\tau_l\rangle|\le\sqrt{\binom nk\binom nl}\,2^{-n/2}\le\binom nr2^{-n/2}$ for $k,l\in K$ ($r\le n/2$). By Gershgorin the Gram matrix $\Gamma$
has $\lambda_{\min}\ge1-\epsilon$. For $u=\sum c_\alpha e_\alpha$: $|\langle u|v\rangle|^2\le\|c\|^2\sum_\alpha|\langle e_\alpha|v\rangle|^2$ and $\|u\|^2\ge(1-\epsilon)\|c\|^2$.
(3) $v$ is a product, so $|\langle D^\sigma_k|v\rangle|^2=\binom nkp^{n-k}(1-p)^k$ with $p=|\langle0_\sigma|T\rangle|^2\in\{\frac12,F\}$; as $\max(p,1-p)\le F$, each
term is $\le\binom nrF^n$, and there are $\le6(r+1)$ terms.
(4) $r/n\le\frac1{10}$, so $\binom nr\le2^{H(0.1)n}\le2^{0.469n}$ and $\epsilon\le6(\frac n{10}+1)2^{-0.031n}$, which is decreasing for $n\ge300$ and
equals $0.295$ at $n=300$. $\square$

**Corollary 3.6 (LOWCAP for near-symmetric lists; complete).** If every $s_i$ has defect $\le n/240$, then for $n\ge300$
$\mathrm{cap}_V(v)\le9(\frac n{30}+1)2^{H(1/30)n}F^n\le2^{-(0.0176-o(1))n}$, *with no bound on the list length*.
($H(1/30)=0.2109<\beta=0.22845$.)

**Corollary 3.7 (CAP_poly on all permutation-invariant stabilizer spans; complete).** Let $W$ be an $S_n$-invariant
subspace spanned by stabilizer states, $D=\dim W$. Then $\mathrm{cap}_W(v)\le2^{70}D^9F^n$.
*Proof.* $n<300$: $\mathrm{cap}\le1\le F^{-299}F^n$ and $F^{-299}=2^{68.31}$. $n\ge300$: pick a spanning list of stabilizer states in $W$
and let $J$ be the largest defect among them, attained by $s_1$. $P_{E_J}$ lies in the group algebra, so $0\ne P_{E_J}s_1\in W$
and $W\supseteq$ a copy of the Specht module $S_J$: $D\ge f_J\ge\binom nJ/(n+1)$, and $D\ge\frac12\binom nJ$ when $J\le n/64$
(Lemma 3 of the README). *Case $J>n/80$:* with $j_0=\lceil n/80\rceil$, $\binom nJ\ge\binom n{j_0}\ge(n/j_0)^{j_0}\ge80^{n/80}\ge2^{0.079n}$
($(n/j)^j$ increases for $j<n/e$), so $D^9F^n\ge2^{0.482n}(n+1)^{-9}>1\ge\mathrm{cap}$ for $n\ge300$. *Case $J\le n/80$:* Theorem 3.5 gives $\mathrm{cap}\le9(r+1)\binom nrF^n$. If $J=0$ this
is $9F^n$. If $J\ge1$: $\binom n{8J}\le(en/8J)^{8J}\le(n/J)^{8J}\le\binom nJ^8\le(2D)^8$ (as in S43701) and $r+1\le\frac n{10}+1\le\frac n2\le D$,
so $\mathrm{cap}\le9\cdot2^8D^9F^n$. $\square$
This extends S43701 (one orbit, same exponent 9) to sums of orbits; the new step is (2) of Theorem 3.5, which
handles symmetric parts living in the Dicke families of three different Pauli bases at once.

#### 3.5 Limits of symmetrization

**Proposition 3.8 (complete).** Let $s_k=|{+}\rangle^{\otimes(n-k)}|{-}\rangle^{\otimes k}$ (an $X$-basis string; defect $\min(k,n-k)$).
(a) $\mathrm{cap}_{\mathbb Cs_k}(v)=F^{n-k}(1-F)^k$ but $\mathrm{cap}_{\Pi\mathbb Cs_k}(v)=\binom nkF^{n-k}(1-F)^k$: Lemma 3.4 loses exactly $\binom nk$, and at
$k=\lfloor(1-F)n\rfloor\approx0.146n$ the symmetrised bound is $\Theta(n^{-1/2})$ for **one** stabilizer state.
(b) For $V=\mathrm{span}\{s_0,\dots,s_n\}$, $\Pi V=\mathrm{Sym}^n$, so the bound is $1$, while $\mathrm{cap}_V(v)=F^n\sum_k\kappa^k\le1.21F^n$, $\kappa=\frac{1-F}F$.
*Proof.* $\Pi s_k=\binom nk^{-1/2}D^X_k$ and $|\langle D^X_k|v\rangle|^2=\binom nkF^{n-k}(1-F)^k$; the $s_k$ are orthonormal. $\square$
So the symmetric route is exact on permutation-invariant spans (Cor. 3.7) and on lists of defect $\le n/240$
(Cor. 3.6), and useless for single states of defect $\gtrsim0.146n$. A typical stabilizer state has defect close to $n/2$.

### 4. Where it fails

1. **Enumerator values carry no constraint without norms** (Prop. 2.2): the $W_s$ span all of $\mathbb C[z]_{\le n}$ and
   $n+1$ basis states have $\Pi V=\mathrm{Sym}^n\ni v$. With norms, capture is $\beta^*G^+\beta$ (Sec. 3.1): the enumerator
   vector $\beta$ is harmless ($|\beta_i|\le F^{n/2}$, Prop. 2.3) and the whole problem is the Gram matrix, as before.
   The one $\omega$-specific identity, Prop. 2.4, is an equivalence (LOWCAP for $v$ $\iff$ LOWCAP for the four
   third-weight-bit vectors $\hat u_r$), not a bound; it is the symmetric form of 02 Prop. 3.1.
2. **Interpolation from the stabilizer points fails for one state** (Prop. 3.1, $g_4\otimes|{+}\rangle^{\otimes n-4}$): the four
   even 8th-root values vanish, the capture is $0.236F^n$.
3. **Analytic inequalities** (Bernstein, Markov, Remez, sub-mean-value for the Husimi function $Q_V$) hold for every
   subspace including $\mathbb Cv$ (Prop. 3.2); on the equator four product states already keep $Q_V\ge F^n$
   everywhere (Prop. 3.3), so there is no small region to propagate from. The available stabilizer input, the
   single-state bound $Q_s(z)\le F_z^n$, is uniform over the Clifford orbit of $v$, so its use for spans falls under the
   Clifford-invariant case of 02 Sec. 4 (extent, $n^2/\log n$ scale).
4. **Symmetrization works exactly where terms are near-symmetric**: Thm. 3.5 / Cor. 3.6 (LOWCAP for lists of any
   length whose terms have defect $\le n/240$) and Cor. 3.7 (CAP_poly, exponent 9, for every permutation-invariant
   stabilizer span). It fails per state at defect about $0.146n$ (Prop. 3.8). A general list has terms of defect near
   $n/2$, and then the only quantity that matters is the symmetric efficiency $\|\Pi w\|^2/\|w\|^2$ of span vectors
   aligned with $v$; bounding it is LOWCAP restated. I found no reduction of it to a stated open card.

Open directions that stay inside the method:
- *Young subgroups.* Lemma 3.4 holds for $\Pi_Y$, $Y=S_{B_1}\times\dots\times S_{B_m}$, and $v$ is $Y$-invariant. A blockwise
  analogue of S43700 (a stabilizer state of small defect on every block is GHZ-like on most of each block) would
  extend Thm. 3.5 to lists that are near-symmetric on each block of one partition, with a Gram over at most
  $(6(r+1))^m$ product Dicke vectors; a different class from S43861 (block products) and S44940. Not attempted.
- *Mixed lists.* Whether a list mixing near-symmetric terms with $o(n)$ high-defect terms obeys LOWCAP: Lemma 3.4
  gives nothing once the high-defect terms' symmetric parts reach $v$ (Prop. 3.8(a)).

### Hand-back

Verdict: LOWCAP not proved, not refuted. No ledger edits, no ids used. Proved (all proofs complete):
- Lemma 2.1 (Sec. 2): $\langle w|v_z\rangle=(1+|z|^2)^{-n/2}W_w(z)$ (spin-coherent / Husimi picture); capture of $v$ = Husimi
  function of $P_V$ at $z=\omega$; only $\Pi w$ enters the numerator.
- Prop. 2.2: stabilizer enumerators span $\mathbb C[z]_{\le n}$ (no linear/mod-8 constraint); $n+1$ basis states have $\Pi V\ni v$
  but capture $(n+1)2^{-n}$.
- Prop. 2.3: $|W_s(\omega)|^2$ = signed Z-free Pauli enumerator of the stabilizer group at $2^{-1/2}$, $\le(2F)^n$ (S4550).
- Prop. 2.4: LOWCAP for $v$ $\iff$ LOWCAP for the four symmetric vectors $u_r=\mathbf 1_{|x|\equiv r(4)}(-1)^{\lfloor|x|/4\rfloor}$
  (factor $4+o(1)$, same length); symmetric form of 02 Prop. 3.1.
- Props. 3.1-3.3 (Sec. 3.2-3.3): $g_4\otimes|{+}\rangle^{n-4}$ has $W$ zero at $\pm1,\pm i$ and capture $0.236F^n$; on the
  equator, four product states keep $Q_V\ge F^n$ everywhere, and $Q_{V_4}(\omega)=2F^n(1+o(1))$.
- Lemma 3.4 + Thm. 3.5 + Cor. 3.6 (Sec. 3.4): $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}=\mathrm{cap}_{\mathrm{span}(S_nV)}$; via S43700 and a Gram bound
  over Dicke states in the three mutually unbiased Pauli bases, **LOWCAP (η = 0.017) holds for lists of any
  length whose terms have total-spin defect at most n/240** ($n\ge300$).
- Cor. 3.7: CAP_poly with exponent 9, $\mathrm{cap}\le2^{70}D^9F^n$, for every permutation-invariant stabilizer span
  (sums of orbits). This extends S43701, which covers one orbit; not found in the ledger search of Sec. 1.
Barriers (complete examples): enumerator values without norms are useless (Prop. 2.2); interpolation from the
  stabilizer points fails (Prop. 3.1); analytic inequalities hold for $\mathbb Cv$ and have no small region (Props. 3.2-3.3);
  symmetrization loses $\binom nk$ per state of defect k and gives $\Theta(n^{-1/2})$ at defect $0.146n$ (Prop. 3.8).
Open: general lists (high-defect terms); Young-subgroup version (needs a blockwise S43700); mixed lists.
Methods:
- Husimi/enumerator dictionary and mod-8 class sums: equivalence only, no bound (partial)
- interpolation from the four stabilizer points / Remez on the circle: GHZ and product examples (barrier)
- symmetrization plus S43700 plus a three-basis Dicke Gram bound: LOWCAP for defect at most n/240, CAP_poly on permutation-invariant spans (proved)
- symmetrization for general lists: loses binom(n,k) per state (barrier)
