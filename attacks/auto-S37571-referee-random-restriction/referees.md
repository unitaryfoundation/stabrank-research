# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s37571

## Referee report: S37571

Overall verdict: Correct

Independent referee of the Statement of S37571 (pure reasoning, no code). Read: the card; `attacks/round55-beyond-linear/06-referee-01.md` §1.6; `attacks/round55-beyond-linear/09-referee-UC.md` §1.1, §1.2, §1.4 (the moment form is the paragraph "Strengthening" at the end of §1.4); `attacks/round56-milestone/10-referee-foundations.md` §1.2. Every step below was re-derived.

Conventions: $[k]:=2^k-1$; $\binom ab_2$ the Gaussian binomial; $E=\{V_X\cap R=0\}$. Since $R\le V_P$, $V_X\cap R=M\cap R$, so the event of 06 ("$M\cap R=0$") and of the card ("$V_X\cap R=0$") coincide.

### Part (i)

Verdict: **Correct.**

For a fixed $v\ne0$ in $V_W$ ($n\ge1$), $GL(V_W)$ is transitive on nonzero vectors and preserves the uniform law on $\mathrm{Gr}(x,V_W)$, so double counting pairs $(v,V_X)$ with $v\in V_X$ gives $\Pr[v\in V_X]=[x]/[n]$. For $0\le x\le n$, $[x]/[n]\le2^{x-n}$ is equivalent to $2^n(2^x-1)\le2^x(2^n-1)$, i.e. $2^x\le2^n$. Union bound over the $2^{\dim R}-1$ nonzero vectors of $R$:
$\Pr[E^c]\le(2^{\dim R}-1)2^{x-n}<2^{\dim R+x-n}$.

Edge cases: $R=0$ (in particular $V_P=0$, or $n=0$): $\Pr[E^c]=0$. $x=0$: $V_X=0$, $\Pr[E^c]=0$. $x=n$: $\Pr[E^c]=\mathbf 1[R\ne0]\le2^{\dim R}$. $\beta=0$: $R=V_P$, the bound reads $2^{\dim V_P+x-n}$, the standard bound. All fine.

### Part (ii)

Verdict: **Correct.** Fix $r\ge1$; write $p=\dim V_P$.

*Witness.* On $E\cap\{\rho\ge r\}$ choose $L\le\mathrm{rad}(\beta|_M)$ with $\dim L=r$. Then $L\le M\le V_X$; $L\cap R\le V_X\cap R=0$; $\beta(L,M)=0$, hence $\beta(L,L)=0$ (including the diagonal $\beta(l,l)=0$) and $M\le L^\perp:=\{w\in V_P:\beta(w,L)=0\}$. With $\mathcal L$ the deterministic set of $r$-subspaces $L\le V_P$ with $\beta(L,L)=0$ and $L\cap R=0$, the first moment gives
$\Pr[E,\rho\ge r]\le\sum_{L\in\mathcal L}\Pr[L\le V_X\text{ and }M\le L^\perp]$.

*Count of $\mathcal L$.* The map $l\mapsto\beta(l,\cdot)\in V_P^*$ is linear with kernel $R$ (symmetry makes left and right radicals equal), so it is injective on any subspace meeting $R$ trivially. For an ordered basis $(l_1,\dots,l_r)$ of some $L\in\mathcal L$, each prefix spans a subspace of $L$, hence meets $R$ trivially, so $\{l_1,\dots,l_{i-1}\}^\perp$ has codimension exactly $i-1$ in $V_P$ and $l_i$ lies in it. Counting the tree of prefixes: at most $\prod_{i=1}^r2^{p-i+1}=2^{rp-\binom r2}$ ordered bases. Only $\beta(l_i,l_s)=0$ for $s<i$ is used, never $\beta(l_i,l_i)=0$, so the diagonal of $\beta$ does not matter: for an alternating form it is automatic, for a non-alternating form dropping it only over-counts. Each $L$ has $|GL_r(\mathbb F_2)|=\prod_{i=0}^{r-1}(2^r-2^i)=2^{r^2}\prod_{j=1}^r(1-2^{-j})$ ordered bases, and $\prod_{j=1}^r(1-2^{-j})\ge\prod_{j\ge1}(1-2^{-j})=0.288788\ldots$, whose reciprocal is $3.46275\ldots<3.47$. Hence $|\mathcal L|\le3.47\cdot2^{rp-\binom r2-r^2}$. (06 writes $0.288$ and $3.5$, giving its constant $4$; also valid.)

*$\Pr[L\le V_X]$.* Double counting pairs $(L,V_X)$: $\Pr[L\le V_X]=\binom{n-r}{x-r}_2/\binom nx_2=\binom xr_2/\binom nr_2=\prod_{i=0}^{r-1}[x-i]/[n-i]$ (zero if $x<r$; the two forms used by 06/09 and by 10 agree). Each factor is $\le2^{x-n}$ by the inequality of Part (i) with $(x-i,n-i)$. So $\Pr[L\le V_X]\le2^{-r(n-x)}$.

*Conditional law of $M/L$.* Given $L\le V_X$, $V_X$ is uniform among $x$-spaces containing $L$, i.e. $V_X/L$ is uniform on $\mathrm{Gr}(x-r,V_W/L)$, and since $L\le V_P\cap V_X$, $M/L=(V_P/L)\cap(V_X/L)$. Let $H$ be the stabilizer of $V_P/L$ in $GL(V_W/L)$. For $h\in H$, $(V_P/L)\cap h(V_X/L)=h\big((V_P/L)\cap(V_X/L)\big)$ and $h(V_X/L)$ has the same law as $V_X/L$; so the law of $M/L$ is invariant under the image of $H$ in $GL(V_P/L)$, which is all of $GL(V_P/L)$ (extend a basis of $V_P/L$ to $V_W/L$). As $GL(V_P/L)$ is transitive on $\mathrm{Gr}(\mu,V_P/L)$, conditionally on $\dim M/L=\mu$ the space $M/L$ is uniform there. Correct.

*The bound $2^{-r\mu}$.* $L$ isotropic gives $L\le L^\perp$; injectivity on $L$ gives $\mathrm{codim}_{V_P}L^\perp=r$. Since $L\le M$, $M\le L^\perp$ iff $M/L\le L^\perp/L$, a subspace of codimension $r$ in $V_P/L$ (dimension $a=p-r\ge r$, because $L\le L^\perp$ forces $p-r\ge r$). A uniform $\mu$-space lies in it with probability $\binom{a-r}{\mu}_2/\binom a\mu_2=\prod_{i<\mu}[a-r-i]/[a-i]\le2^{-r\mu}$ (zero if $\mu>a-r$).

*Lower bound on $\mu$.* In $V_W/L$ (dimension $n-r$): $\mu\ge(p-r)+(x-r)-(n-r)=p+x-n-r$, and $\mu\ge0$; so $\mu\ge\mu_0:=\max(0,p+x-n-r)$ and the conditional probability is $\le\max_{\mu\ge\mu_0}2^{-r\mu}=2^{-r\mu_0}$.

*Total.* $\Pr[E,\rho\ge r]\le3.47\cdot2^{-\binom r2}\cdot2^{r(p+x-n-r)-r\mu_0}$. If $p+x-n-r\ge0$ the last exponent is $0$; if it is negative, $\mu_0=0$ and the factor is $<1$ and is dropped. Either way the bound is $3.47\cdot2^{-r(r-1)/2}$.

*Edge cases.* $r=1$: the bound is $3.47>1$, trivial. $r=2$: $1.735>1$, trivial. $x=0$: $M=0$, $\rho=0$, probability $0$. $x=n$: $M=V_P$, $\mathrm{rad}(\beta|_M)=R$; $E$ forces $R=0$, then $\rho=0$; probability $0$. $V_P=0$ or $\beta=0$: on $E$ (for $\beta=0$, $E=\{V_X\cap V_P=0\}$) $M=0$, so $\rho=0$; consistently $\mathcal L=\emptyset$. Degenerate $\beta$ enters only through $L\cap R=0$ and is handled.

*Hand check (mine).* $n=3$, $V_P=V_W$, $\beta$ the dot product (non-alternating, nondegenerate), $x=2$, $r=1$. Isotropic lines: $\langle v\rangle$ with $|v|$ even, i.e. $\langle110\rangle,\langle101\rangle,\langle011\rangle$. For each, $\Pr[L\le V_X]=[2]/[3]=3/7$, and $M=V_X$ of dimension $2$ must equal $L^\perp$; given $L\le V_X$, $M/L=V_X/L$ is a uniform line in $V_W/L$ (dimension $2$), $\mu=1$, and it equals the line $L^\perp/L$ with probability $[1]/[2]=1/3$. Sum $=3\cdot\frac37\cdot\frac13=\frac37$. Direct: $\rho\ge1$ iff $\beta|_{V_X}$ is degenerate iff $V_X=v^\perp$ with $v\in V_X$, i.e. $|v|$ even; $3$ of the $7$ planes. Exact, $\le3.47$.

### Part (iii)

Verdict: **Correct.**

$\rho\le\dim V_P$ is a bounded integer and $2^\rho=1+\sum_{q=1}^{\rho}2^{q-1}$ (geometric sum), so
$\mathbb E[2^\rho\mathbf 1_E]=\Pr[E]+\sum_{q\ge1}2^{q-1}\Pr[E,\rho\ge q]\le1+\sum_{q\ge1}2^{q-1}\min\big(1,3.47\cdot2^{-\binom q2}\big)$,
using $\Pr[E]\le1$, $\Pr[E,\rho\ge q]\le1$ and Part (ii) for every $q\ge1$ (the sum is finite in fact). For $q\ge3$ the term is $3.47\cdot2^{(q-1)-\binom q2}=3.47\cdot2^{-(q-1)(q-2)/2}$. Computed:
- $q=1$: $1$; $q=2$: $2\cdot\min(1,1.735)=2$;
- $q=3$: $3.47/2=1.735$; $q=4$: $3.47/8=0.43375$; $q=5$: $3.47/64=0.0542188$;
- $q=6$: $3.47/1024=0.0033887$; $q=7$: $3.47/2^{15}=0.0001059$; $q=8$: $3.47/2^{21}=0.0000017$; the rest is $<10^{-7}$.

Total: $1+1+2+1.735+0.43375+0.0542188+0.0033887+0.0001059+0.0000017+\ldots=6.22647\ldots<6.3$. The card's figure is right (09 wrote the cruder $<7$, 10 the same $6.3$; with 06's constant $4$ the sum is $<6.6$, also as 10 says).

### Slips in the proof files

None that affect the Statement. 06 states (ii) with constant $4$ (internally $3.5$ from $0.288$), which is weaker than the card's $3.47$; 09 and 10 both give $0.2887$ and $3.47$, which I confirm ($1/0.288788=3.4628$). 10 writes $\Pr[L\le V_X]=\binom xr_2/\binom nr_2$ while 06/09 write $\binom{n-r}{x-r}_2/\binom nx_2$; these are equal (double counting), both equal to $\prod_{i<r}[x-i]/[n-i]$. 09's moment sum "$<7$" is cruder than the card but not wrong. The card's description of $\mu_0$ matches all three files.

### Summary

All three parts are proved as stated, for every symmetric bilinear form (alternating or not, degenerate or not) and every $0\le x\le n$. (i) is a union bound with $[x]/[n]\le2^{x-n}$. (ii) is a first-moment bound over totally isotropic $r$-spaces meeting $R$ trivially: the count $3.47\cdot2^{r\dim V_P-\binom r2-r^2}$ uses only the off-diagonal conditions (so the diagonal of $\beta$ is irrelevant), $\Pr[L\le V_X]\le2^{-r(n-x)}$, the conditional law of $M/L$ is $GL(V_P/L)$-invariant hence uniform given its dimension, and $2^{-r\mu_0}$ with $\mu_0=\max(0,\dim V_P+x-n-r)$ exactly cancels the leftover factor (or leaves a factor $<1$ when the lower bound is negative). (iii) follows from (ii) by the geometric-sum identity; the sum is $6.2265\ldots<6.3$. Edge cases $r=1$, $x=0$, $x=n$, $V_P=0$, $\beta=0$ checked. A hand check on $\mathbb F_2^3$ with the dot product ($x=2$, $r=1$) gives equality in the first-moment sum ($3/7$). Overall: **Correct**.
