# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47860

## Referee report on S47860

Card: `ledger/cards/S47860-...-FF-is-false.md`. Proof: `attacks/auto-S46463-ladder-counterexample/README.md#02-proof-ladder`. Definitions checked against [[S46460]] ($K_r$, $H^\sigma_r$, $U_r$, defined for $0\le r<n/6$) and [[S46461]] ($\mu$, with $B'=B\ominus(A\cap B)$). Quantifiers checked against [[S46463]].

### §1 The points

- Hypotheses: $n\ge6r+6$ gives $r<n/6$, so $K_r,U_r$ are defined as in [[S46460]]; and $T=\lfloor(n-r-2)/2\rfloor\ge\lfloor(5r+4)/2\rfloor\ge7$.
- $[2t+3,2t+r+2]$ has $r$ elements, $[2t+5,2t+r+2]$ has $r-2\ge0$. The singleton $2t+1+i<2t+3$ is not in either, so $|p_{t,i}|=r+1$, $|q_{t,i}|=r-1$. Checked.
- Coordinates: least is $1$ ($t=0,i=0$), largest is $2T+r+2\le n$ because $2T\le n-r-2$. Checked.
- $p\notin K_r$ needs $r<r+1<n-r$, i.e. $n>2r+1$; $q\in K_r$ since $r-1\le r$. Checked.
- Distinctness: the least element of $p_{t,i}$ (and of $q_{t,i}$) is $2t+1+i$, and $(t,i)\mapsto2t+1+i$ is injective onto $[1,2T+2]$. For $r=2$, $q_{t,i}=\{2t+1+i\}$ and the same holds. $p\ne q$ by weight. Checked.
- Flat identity: $p_{t+1,0}=\{2t+3\}\cup[2t+5,2t+r+4]$, $p_{t+1,1}=\{2t+4\}\cup[2t+5,2t+r+4]$, so their sum is $\{2t+3,2t+4\}$. Since $r\ge2$, $\{2t+3,2t+4\}\subseteq p_{t,i}$, and $p_{t,i}\oplus\{2t+3,2t+4\}=q_{t,i}$. Checked.

### §2 The generators

- With $a=p_{t,i}$, $u=a\oplus p_{t+1,0}$, $w=a\oplus p_{t+1,1}$: $a\oplus u=p_{t+1,0}$, $a\oplus w=p_{t+1,1}$, $a\oplus u\oplus w=a\oplus\{2t+3,2t+4\}=q_{t,i}$. The four points are pairwise distinct by §1, so $u,w$ are nonzero and distinct, hence independent over $\mathbb F_2$, and the set is an affine 2-flat. Checked.
- Phases: $(0,0)\mapsto p_{t,i}$, $+$; $(1,0)\mapsto p_{t+1,0}$, $-$; $(0,1)\mapsto p_{t+1,1}$, $-$; $(1,1)\mapsto q_{t,i}$, $+$. This is $(-1)^{s_1+s_2}$, a linear phase on the flat, so $g_{t,i}$ is a stabilizer state (uniform amplitude $\frac12$ on a 2-flat, linear sign). Unit norm. Checked.
- $g_{T,i}=\frac1{\sqrt2}(|p_{T,i}\rangle+|q_{T,i}\rangle)$: two distinct points always form a 1-flat; stabilizer state. Checked.
- $V$ is spanned by $2T+2$ states; §3 shows they are independent, so $\dim V=2T+2$.

### §3 Injectivity of $P$ on $V$

- $P$ is the coordinate projection onto $\{x\notin K_r\}$, so $\ker P=H^Z_r$ and $1-P=P_{H^Z_r}$.
- The only outside points occurring in any generator are the $p$'s. $p_{s,j}$ occurs in $g_{s,j}$ (coefficient $\frac12$ for $s<T$, $\frac1{\sqrt2}$ for $s=T$) and, for $s\ge1$, in $g_{s-1,0},g_{s-1,1}$ with coefficient $-\frac12$ each; nowhere else, since the generators $g_{t,i}$ contain only $p_{t,i},p_{t+1,0},p_{t+1,1},q_{t,i}$. This gives exactly the three formulas listed (using $T\ge1$, so $g_{0,i}$ is a 4-point generator). Checked.
- Triangular solve: layer 0 gives $c_{0,\cdot}=0$, then layer $t$ gives $c_{t,\cdot}=0$ by induction. Hence $P|_V$ is injective and $V\cap H^Z_r=0$. Checked.

### §4 The near-container vector

Recomputed with $c_{t,i}=2^t$ ($t<T$), $c_{T,i}=\sqrt2\,2^{T-1}$:
- $p_{0,i}$: $\frac12$.
- $p_{t,j}$, $1\le t\le T-1$: $\frac12 2^t-\frac12(2^{t-1}+2^{t-1})=0$.
- $p_{T,j}$: $\frac1{\sqrt2}\sqrt2\,2^{T-1}-\frac12\cdot2\cdot2^{T-1}=0$.

So $\|Pv\|^2=2\cdot\frac14=\frac12$. Checked.

Inside part, exactly: the only inside points are the $q$'s, each in a single generator. Coefficient $\frac12 2^t=2^{t-1}$ at $q_{t,i}$ for $t<T$, and $c_{T,i}/\sqrt2=2^{T-1}$ at $q_{T,i}$. So $\|(1-P)v\|^2=2\sum_{t=0}^{T}4^{t-1}=\frac{4^{T+1}-1}{6}\ge2^{2T-1}$, and $\|v\|^2=\frac12+\|(1-P)v\|^2\ge2^{2T-1}$. The proof's lower bound (keeping only the top layer) is correct.

### §5 $V\cap U_r=0$

- **Amplitudes.** $|x\rangle_X=H^{\otimes n}|x\rangle$ gives $\langle z|x\rangle_X=2^{-n/2}(-1)^{x\cdot z}$. With $|x\rangle_Y=\bigotimes_j(|0\rangle+i(-1)^{x_j}|1\rangle)/\sqrt2$, $\langle z|x\rangle_Y=2^{-n/2}\prod_j(i(-1)^{x_j})^{z_j}=2^{-n/2}i^{|z|}(-1)^{x\cdot z}$. Checked. The labelling convention of the $Y$ (or $X$) eigenvectors does not matter: swapping labels maps $x\mapsto\bar x$, and $K_r$ is closed under complement. Global phases of basis vectors do not change spans.
- **Degree.** For $|x|\le r$, $(-1)^{x\cdot z}=\prod_{j\in x}(1-2z_j)$, multilinear of degree $|x|\le r$. For $|x|\ge n-r$, $x\cdot z\equiv|z|+\bar x\cdot z\pmod 2$, so $(-1)^{x\cdot z}=(-1)^{|z|}(-1)^{\bar x\cdot z}$, $|\bar x|\le r$; for $Y$, $i^{|z|}(-1)^{|z|}=(-i)^{|z|}$. So $\langle z|h\rangle=A+(-1)^{|z|}B+i^{|z|}C+(-i)^{|z|}D$ with $A,B,C,D$ complex multilinear of degree $\le r$, and on $|z|\equiv a\pmod4$ this is the fixed polynomial $G_a$ of degree $\le r$. Checked.
- **Vanishing.** $u\in V$ is supported on points of weight $r\pm1$; $h_Z$ is supported on $K_r$. For $r+2\le|z|\le n-r-1$, $z\notin K_r$ and $z$ is no $p$ or $q$, so $\langle z|h\rangle=\langle z|u\rangle-\langle z|h_Z\rangle=0$. Checked.
- **Restriction.** Setting the $r+1$ coordinates of $z_0$ to $1$ in a multilinear polynomial of degree $\le r$ leaves one of degree $\le r$ in the remaining $N=n-r-1$ variables. $Q(y)=G_a(z_0+y)$ equals $\langle z_0+y|h\rangle$ only when $|y|\equiv0\pmod4$, and only those $y$ are used. Checked.
- **Symmetrization.** The average of $\prod_{l\in S}y_l$ over $|y|=j$ is $\binom{N-|S|}{j-|S|}/\binom Nj=\binom j{|S|}/\binom N{|S|}$, a polynomial of degree $|S|$ in $j$, valid for $0\le j\le N$. Linear in $Q$, so complex coefficients are fine. $g(0)=Q(0)$ since the only $y$ of weight $0$ is $0$. Checked.
- **Counting.** For $j=4m$, $1\le m\le M=\lfloor(n-2r-2)/4\rfloor$: $|z|=r+1+4m\in[r+5,\,n-r-1]$ (upper end since $4M\le n-2r-2$), and $j\le n-2r-2<N$. So $g$ has at least $M$ distinct zeros. $n\ge6r+6$ gives $n-2r-2\ge4r+4$, $M\ge r+1>\deg g$, so $g\equiv0$ and $\langle z_0|h\rangle=0$. Checked.
- **Close.** $\langle z_0|h_Z\rangle=0$ since $z_0\notin K_r$, so $u$ vanishes at every weight-$(r+1)$ point, in particular at every $p$; these are the only outside points of $u$, so $Pu=0$ and Claim A gives $u=0$. Checked.

### §6 Conclusion

- [[S46461]]: $\mu(A,B)=\min\{\|P_{A^\perp}b\|^2:b\in B',\|b\|=1\}$, $B'=B\ominus(A\cap B)$. With $A=U_r$, $B=V$ and $V\cap U_r=0$ from §5, $B'=V$, so $b=v/\|v\|$ is admissible. This is where §5 is essential: without it $v$ need not lie in $B'$ and the bound could fail.
- $H^Z_r\subseteq U_r$ gives $U_r^\perp\subseteq(H^Z_r)^\perp=\mathrm{ran}\,P$, so $P_{U_r^\perp}=P_{U_r^\perp}P$ and $\|P_{U_r^\perp}b\|\le\|Pb\|$. Checked.
- $\mu\le\frac{1/2}{2^{2T-1}}=2^{-2T}$, and $T\ge(n-r-3)/2$ gives $2T\ge n-r-3$. Checked. The state count $2T+2\le n-r$ also follows from $2T\le n-r-2$.

### §7 Consequence for FF

- Negation of [[S46463]]: for every $\delta<0.1023$ and every admissible $k$ ($n^{1+c}\le k(n)=o(n^2/\log n)$), for infinitely many $n$ some $r\le n/30$ and some span of at most $k(n)$ stabilizer states have $\mu<2^{-\delta n}$.
- With $r=2$, $n\ge60$: $r\le n/30$, $n\ge18=6r+6$, the span has $2T+2\le n-2<n\le k(n)$ states, and $\mu\le2^{-(n-5)}$. For $\delta<0.1023$, $n-5>\delta n$ for all $n\ge6$, so $\mu<2^{-\delta n}$ for every $n\ge60$. FF fails for all large $n$, not just infinitely many. Checked.
- Card's stronger phrasing "false for every $\delta<1$ and every $k(n)\ge n$": correct, since FF only asks the bound for all large $n$, and $n-5>\delta n$ once $n>5/(1-\delta)$. Minor imprecision in the proof's §7 sentence "$<2^{-\delta n}$, for every $n$": for $\delta$ near $1$ it holds only for $n>5/(1-\delta)$ (e.g. $\delta=0.95$, $n=60$ fails). This does not affect the conclusion.
- The remark at $r=\lfloor n/30\rfloor$: needs $r\ge2$ ($n\ge60$) and $n\ge6r+6$ ($n/5+6\le n$ for $n\ge8$). Correct.

### Small case and remarks

**$T=1$ algebra.** $v=g_{0,0}+g_{0,1}+\sqrt2(g_{1,0}+g_{1,1})$. At $p_{1,j}$: $-\frac12-\frac12+1=0$; at $p_{0,i}$: $\frac12$; at $q_{0,i}$: $\frac12$; at $q_{1,i}$: $1$. $\|v\|^2=\frac12+\frac12+2=3$, ratio $\frac16\le2^{-2}$. Matches.

**$r=2$, $n=18$, $T=7$.** $p_{t,i}=\{2t+1+i,2t+3,2t+4\}$, $q_{t,i}=\{2t+1+i\}$; largest coordinate $p_{7,\cdot}\ni18=n$. 16 states, $16\le n-r$. $\|Pv\|^2=\frac12$, $\|(1-P)v\|^2=(4^8-1)/6=10922.5$, so $\|Pv\|^2/\|v\|^2=0.5/10923\approx4.58\cdot10^{-5}\le2^{-14}\approx6.10\cdot10^{-5}$, and $2T=14\ge n-r-3=13$. In §5: $N=15$, $M=\lfloor12/4\rfloor=3=r+1$, zeros of $g$ at $j=4,8,12$, i.e. $|z|=7,11,15$, and $15=n-r-1$ is exactly the top of the allowed range, so $n=6r+6$ is tight for this argument. $\deg g\le2<3$. Everything checks.

**Remarks (not affecting the verdict).**
1. Card Description (not the Statement): "Their difference $\{2t+3,2t+4\}$ lies inside the common part of layer $t-1$" is off by one. The difference of layer $t$ is $\{2t+1,2t+2\}$, which lies in the common part $[2t+1,2t+r]$ of layer $t-1$; equivalently $\{2t+3,2t+4\}$ (layer $t+1$) lies in the common part of layer $t$.
2. Proof §7, "for every $n$": see above; should read "for every $n>5/(1-\delta)$" when $\delta$ ranges up to $1$.
3. The independence of the $2T+2$ generators (from §3) is worth stating, since the card counts states; it holds.

Verdict: Correct
