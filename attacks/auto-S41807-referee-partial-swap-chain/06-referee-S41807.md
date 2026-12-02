# Referee report: S41807

Referee: fresh-context subagent (Agent B round, 2026-12-02). I did not write any card of the round-65 chain.

## Card and statement

S41807, "Exact T-rank exponent from the weighted enumerator of a divisible code". Hypotheses:
- $C\subseteq\mathbb F_2^L$ is linear with every weight divisible by $8$, and $b_i\ge1$.
- $K=\sum b_i$, $T_0=2K+L$, $\tau=T_0/K$, $v=\sqrt{1-u^2}$, $\lambda=2(1-v)/(u+v)$.
- $I=-\log_2\mathbb E_{x\in C}2^{-\lambda\sum_ib_ix_i}$, $0<I'<I$, $R=I'/K$, and $0<v/(1+u-R)<1$.

Conclusion: $c_T\ge\frac{(1-u)R}{\tau(1+u-R)}$, with $c_T$ as in S0300.

## What I read

- The card, and the cards in `uses`: S0300 (definition of $c_T$, existence of the limit by Fekete), S41803 (random outer code), S41804 (preparation), S41805 (hashing), S41806 (cap and finite-size inequality; refereed separately in `05-referee-S41806.md`, Correct). Also S41802 and S41801 for the definitions of $E$, $\lambda$ and prices.
- `attacks/round65-exponent/exponent-proof.md` in full. The cited section is lines 111-134.

## Step-by-step check

### Step 1. Code and dimension for each $m$

$I$ equals $I_0$ of S41803 with $C_0=C$ and the same $\lambda$. By S41803, for every large $m$ there is $H\le C^m$ with $\dim H=r=\lfloor mI'\rfloor$. Its error is $E_m=\sum_{0\ne h}2^{-\lambda d_b^{(m)}(h)}<2^{-m(I-I')}$. Here $d_b^{(m)}(h)$ counts elementary swapped pairs, which is the $d(h)$ of S41806. So $E_m<1$ and $E_m\to0$. Since $H\le C^m$, every control word has weight divisible by $8$, which is the hypothesis of S41804 and hence of S41805 and S41806. The dimension is consistent: $I_0\le\dim C$ (the $x=0$ term), so $r\le m\dim C$.

### Step 2. Finite-size bound

S41806 with $k=mK$, $\ell=2mK-r+1$, any $0<w<1$, $0<\eta<1$ gives
$\log_2\chi(T^{\otimes mT_0})\ge\frac{2mK(1-D_\eta)/\eta+W_4\log_2(1-E_m)/(2\eta)-2wmK-(1-w)(2mK-r+1)}{1+w}-\log_2(2mK+1)$.
This is a direct substitution, with $m(2K+L)=mT_0$.

### Step 3. First limit, $m\to\infty$ at fixed $u,w,\eta$

Along $n=mT_0$, $\frac1n\log_2\chi(T^{\otimes n})\to c_T$ (S0300: the limit exists). On the right, after dividing by $mT_0$:
- $\log_2(1-E_m)/m\to0$, since $E_m\to0$ and $\eta$ is fixed;
- $\log_2(2mK+1)/m\to0$ and $(1-w)/m\to0$;
- $r/m\to I'$.

The limit is
$\frac{2K(1-D_\eta)/\eta-2wK-(1-w)(2K-I')}{(1+w)T_0}=\frac{2(1-D_\eta)/\eta-2+(1-w)R}{(1+w)\tau}$.
I checked: $-2wK-2(1-w)K=-2K$, then divide by $K$. So $c_T\ge$ this for every $w,\eta\in(0,1)$. The inequality holds for all large $m$, so passing to the limit is legitimate.

### Step 4. Second limit, $\eta\downarrow0$

Put $a=uw+vz$. Then $D_\eta=\sqrt{1-2\eta a+\eta^2}=1-\eta a+O(\eta^2)$, so $(1-D_\eta)/\eta\to a$. Since $c_T$ is bounded below for each $\eta$, it is bounded below by the limit:
$c_T\ge\frac{R(1-w)-2(1-uw-vz)}{\tau(1+w)}$,
which matches line 125 of the note. The order of the limits is harmless, because each step is a lower bound on the fixed number $c_T$.

### Step 5. Change of variable and optimization over $w$

Let $t=z/(1+w)=\sqrt{(1-w)/(1+w)}$. This is a decreasing bijection from $w\in(0,1)$ onto $t\in(0,1)$. It gives $1+w=2/(1+t^2)$, $1-w=2t^2/(1+t^2)$, $w=(1-t^2)/(1+t^2)$ and $z=2t/(1+t^2)$. Term by term, after dividing the numerator by $1+w$:
- $R(1-w)/(1+w)=Rt^2$;
- $-2/(1+w)=-(1+t^2)$;
- $2uw/(1+w)=u(1-t^2)$;
- $2vz/(1+w)=2vt$.

The sum is $u-1+2vt-(1+u-R)t^2$, as claimed. The hypothesis $v/(1+u-R)>0$ with $v>0$ forces $1+u-R>0$, so the quadratic is concave. Its vertex $t^*=v/(1+u-R)$ lies in $(0,1)$ by hypothesis, so it is an admissible $w$. The value at the vertex is $u-1+\frac{v^2}{1+u-R}=\frac{(u-1)(1+u-R)+1-u^2}{1+u-R}=\frac{(1-u)R}{1+u-R}$. Dividing by $\tau$ gives the Statement. Verified.

### Step 6. Definition of $c_T$

S0300 defines $c_T=\lim_m m^{-1}\log_2\chi(T^{\otimes m})$ and states that it exists and equals the infimum, since $\chi$ is submultiplicative (Fekete). Using the subsequence $n=mT_0$ is therefore valid. The note's extra remark (lines 121-122) that $\log_2\chi(T^{\otimes n})/n\ge\log_2\chi(T^{\otimes mT_0})/(mT_0)$ for $m$ a multiple of $n$ also holds, by submultiplicativity. It is needed only for the "every $n$" form in S41809, not for this card.

## Issues

1. (minor) The note's step "Fix $n$ and let $m\to\infty$ through multiples of $n$" mixes the bound for each fixed $n$ (used in S41809) into the proof of a statement about $c_T$. For this card, taking the limit along $mT_0$ (Step 3) is enough.
2. (minor) The card's Description writes "$r=\lfloor mI'\rfloor$" for $m$ blocks, but S41803 supplies $H$ only for sufficiently large $m$. Only large $m$ are used, so this is harmless.
3. (minor) The Statement does not define the expectation over the code $C=\{0\}$. That case has $I=0$, so no $I'$ exists and the statement is vacuous.
4. The result depends on S41806, refereed Correct in `05-referee-S41806.md`, and on S41801-S41805 taken as given. In particular it rests on the OAI26 Euclidean-price theorem (S41801). I checked that every use stays within the statements of those cards: grouped weights in $E$, the divisibility hypothesis of S41804, the sector size and $\ell$ in S41805, and a three-party spectral point $F$ in S41805.

## Verdict

Verdict: Correct
