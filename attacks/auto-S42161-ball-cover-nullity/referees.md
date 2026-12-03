# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## 02 Referee: S43230, S43231, S43232

Fresh-context referee of the three cards proposed in `01` (README section "# 01-ball-cover-nullity").

### Inputs checked

Read in full: the three cards, README section "# 01-ball-cover-nullity", and the Statements of [[S42089]], [[S42163]], [[S42164]], [[S42161]], [[S42084]], [[S42085]], [[S42047]], [[S42052]], [[S41822]]; the S42084 dossier for how [[S42086]], [[S42262]] reach the goal (only via [[S42087]], [[S42263]] into [[S42084]]). Refereed inputs taken as given; below I only check that they are applied within their hypotheses.

Constants used throughout: $\theta=0.42895$, $\alpha=0.46010$, $\alpha\theta=42895\cdot46010/10^{10}=0.197359895$ exactly, $1-\alpha\theta=0.802640105$, $3\alpha\theta=0.592079685$, $A_0=0.02298134$.

### S43230 (Lemmas 1-4, Proposition 5, Corollary 6)

**Lemma 1.** $(\mu X^aZ^b\psi)(x)=\mu(-1)^{b\cdot(x\oplus a)}\psi(x\oplus a)$, so $|\psi(x)|=|\psi(x\oplus a)|$ and $U\oplus a=U$. $X^aZ^bX^{a'}Z^{b'}=\pm X^{a\oplus a'}Z^{b\oplus b'}$, so $P\mapsto a$ is a homomorphism $G(\psi)\to\mathbb F_2^K$ with image $A$ and kernel $G_Z$; $|G|=|A||G_Z|$. Correct.

**Lemma 2.** $\mu(-1)^{b\cdot x}=1$ on $U$; comparing $x=c$ and $x=c\oplus e_i$ (both in $B(c,t)$ as $t\ge1$) gives $b_i=0$, then $\mu=1$. Correct.

**Lemma 3.** $U$ is $A$-invariant and contains $c\oplus B(0,t)$, so $U\supseteq c\oplus(B(0,t)+A)$. The quotient $\mathbb F_2^K/A$ has dimension $K-\dim A=\nu$ (Lemma 2), the images of the $e_i$ span it, and distinct subsets of size $\le t$ of a set of $\nu$ vectors with independent images have distinct images; so $|\pi(B(0,t))|\ge V(\nu,t)$. Correct. **Defect (README only):** the Lemma 3 statement omits $t\ge1$, which it needs through Lemma 2 (for $t=0$, $\psi=|0^K\rangle$ has $\nu=0$, $|U|=1<2^K$). The card's (1) has $t\ge1$.

**Lemma 4.** $V(m+1,t)=V(m,t)+V(m,t-1)\le2V(m,t)$ gives monotonicity. For $m\ge t\ge j\ge1$, $\binom m{j-1}/\binom mj=j/(m-j+1)$ is increasing in $j$, at most $q_m=t/(m-t+1)$; termwise $V(m,t-1)\le q_mV(m,t)$. For $m\ge3t-1$: $m-t+1\ge2t$, $q_m\le1/2$, ratio $\le3/4$. Range: $3t-1\ge t$ for $t\ge1$, so $m\ge t$ holds wherever the $3/4$ bound is used. Correct.

**Proposition 5.** $L\ge0$ because $|U|\ge|B(c,t)|=V(K,t)$, so $3t-1<K-L\le K$ and $m_0=\max(\nu,3t-1)\le K$. Chain: $|U|\ge g(\nu)$ (Lemma 3) $\ge g(m_0)$ (monotone) $\ge(4/3)^{K-m_0}g(K)$ (each step $m\ge m_0\ge3t-1$), $g(K)=V(K,t)$. Hence $K-m_0\le L$; $m_0=3t-1$ would contradict the hypothesis, so $\nu=m_0\ge K-L$. Correct.

**Corollary 6, recomputed.**
- $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor>\alpha(\theta K-1)-1$, so $0\le\alpha\theta-\lambda<(1+\alpha)/K=1.4601/K$. For $K\ge274$: $1.4601/274=0.005329$, $\lambda>0.192031>0.192$. (The threshold is exactly the least even $K$ with $1.4601/K\le\alpha\theta-0.192=0.005360$, i.e. $K\ge272.4$.)
- $h'(\xi)=\log_2\frac{1-\xi}\xi$ is decreasing; $\log_2(0.81/0.19)=\log_2 4.263158=2.09192<2.093$. MVT on $[\lambda,\alpha\theta]\subset[0.19,1/2]$: $K(h(\alpha\theta)-h(\lambda))<1.4601\cdot2.093=3.0560<3.06$.
- MacWilliams–Sloane Ch. 10, Lemma 7: $\binom n{\lambda n}\ge(8n\lambda(1-\lambda))^{-1/2}2^{nh(\lambda)}$ for integer $\lambda n$, $0<\lambda<1$; here $\lambda K=t_K$ is an integer. $8K\lambda(1-\lambda)\le2K$; $V(K,t_K)\ge\binom K{t_K}$. Correct.
- $\log_2(|U|/V)\le\beta K-Kh(\lambda)+\frac12\log_2(2K)<3.56+\frac12\log_2K$. $\log_2(4/3)=0.4150375$; $3.56/0.4150375=8.578\le8.6$; $0.5/0.4150375=1.2047\le1.21$. Correct.
- $3t_K-1<3\alpha\theta K=0.59208K\le0.5921K$; at $K=274$: $0.4079\cdot274=111.8>8.6+1.21\cdot8.098=18.4$, and the difference is increasing in $K$. Also $t_{274}=\lfloor0.4601\cdot117\rfloor=53\ge1$. So Prop 5 applies with $c=0$, and $\nu\ge K-8.6-1.21\log_2K\ge K-1.21\log_2K-9$.
- Last sentence: $\nu\le n$ by [[S42089]](1). Correct.

Cosmetic: README writes $\alpha\theta=0.197360\ldots$; the exact value is $0.197359895$ ([[S42163]] writes $0.19735\ldots$). Evenness of $K$ is not used (harmless, matches [[S42163]]).

**Card vs proof.** Statement (1) = Lemma 3 (with $t\ge1$), (2) = Prop 5, (3) = Cor 6. Match. Description and Reading accurate ("exceeds the ball volume by $O(\sqrt K)$": $2^{3.06}\sqrt{2K}$, yes). **Title overstatement:** "nu >= K - log_(4/3)(|supp| / V(K,t))" drops the hypothesis $3t-1<K-L$, without which it is false (e.g. $\psi=|+\rangle^{\otimes K}$, $t=K/2$: $\nu=0$ but $K-L\approx K-2.4$). Add the condition (e.g. "when 3t-1 < K-L").

### S43231 (Proposition 7)

**Z-part.** $\mu(-1)^{b\cdot x}=1$ on $L_d$. For $i\ne j$ ($K\ge2$) an $x\in L_d$ with $x_i=1,x_j=0$ exists iff $1\le d\le K-1$; the transposed point $x'$ is in $L_d$ and $b\cdot x-b\cdot x'=b_i-b_j$, so $b$ is constant. $b=1^K$ gives $(-1)^{|x|}=(-1)^d$, fixed by $\mu=(-1)^d$; $b=0$ forces $\mu=1$. So $G_Z=\{I,(-1)^dZ^{\otimes K}\}$, $|G_Z|=2$. Correct.

**X-part.** $|x\oplus a|=d+|a|-2|x\wedge a|$. For $0<|a|<K$ the overlap ranges over $[\max(0,d+|a|-K),\min(d,|a|)]$, both ends attained on $L_d$; they differ since $\min(d,|a|)\ge1>0$ and $\min(d,|a|)>d+|a|-K\iff\max(d,|a|)<K$. So some $x\in L_d$ is sent off $L_d$ and $a\notin A$ (Lemma 1 needs $U\oplus a=U$). $a=1^K$: $L_d\oplus1^K=L_{K-d}$, equal to $L_d$ iff $2d=K$, and then $X^{\otimes K}D^K_{K/2}=D^K_{K/2}$, so $1^K\in A$. Thus $|A|=1$ or $2$, $|G|=2$ or $4$, $\nu=K-1$ or $K-2$. Correct.

**Edge cases.** $d=1$: $x=e_i$ works. $d=K-1$: $x=1^K\oplus e_j$ works. $2d=K$, including $K=2,d=1$: $D^2_1=|01\rangle+|10\rangle$ is a stabilizer state, $\nu=0=K-2$, consistent. For $K=2,d=1$, $|a|=1$: overlap values $1$ and $0$, differ. All correct.

**Card vs proof.** Statement matches Proposition 7; Description matches. Reading: every $d\in(0.0141K,0.19935K]$ has $1\le d\le K-1$ for large $K$, so $T_{\rm post}(D^K_d)\ge K-2$ and $\tau_{\mathrm{Dicke}_2}\ge1$ when $T_{\rm post}$ counts single circuits; the card correctly conditions on that reading of [[S41822]](3) and leaves its "poly($K$)-term decomposition" variant uncovered. No overstatement.

### S43232 (Theorem 8)

**(a).** A single-output $\psi_K$ of [[S42161]] meets exactly the hypotheses of Cor 6 (nonzero on $|x|\le t_K$, support $\le2^{\beta K}$, $K$ even and large), so $\tau K+o(K)\ge n_K\ge K-O(\log K)$ and $\tau\ge1$; then $A_0/\tau\le A_0$. Correct.

**(b).** By S43231, $T_{\rm post}(D^K_d)\ge K-2$ for each $d$ in the window, so the limsup of the max is $\ge1$ and $0.02298384/\tau_{\mathrm{Dicke}_2}\le0.02298384$. Correct, under the stated reading of $T_{\rm post}$.

**(c).** Hypotheses of [[S42047]]: $\Lambda$ finite, $c>0$, $\delta_\lambda\in[0,1/2)$, $\sum\delta_\lambda>1-\alpha\theta$, $h(\delta_\lambda)+c\,r(\lambda)<A_0$ for all $\lambda\in\Lambda$. Since $c>0$ and $r\ge0$, $h(\delta_\lambda)<A_0$; $c\le0$ is excluded by hypothesis (and would make $c<A_0$ trivial anyway). If $r(\lambda)=\infty$ the inequality $h+c\,r<A_0$ is false for $c>0$, so every $\lambda\in\Lambda$ has finite rate. Recomputed $h(0.0025)=0.0025\cdot8.643856+0.9975\cdot0.0036112=0.0216096+0.0036022=0.0252118>0.0252>A_0$; $h$ increasing on $[0,1/2)$, so $\delta_\lambda<0.0025$. The at most five values $\{0,\pm1,\pm i\}$ carry $<0.0125<0.802640=1-\alpha\theta<\sum_\Lambda\delta_\lambda$, so $\Lambda$ has another element $\lambda$; $r(\lambda)<\infty$ gives $\lambda\in\mathbb Q(\zeta_8)$ ([[S42052]](2)) and then $r(\lambda)\ge1$ ([[S42052]](3)); $c\le c\,r(\lambda)<A_0-h(\delta_\lambda)\le A_0$. Strict. Correct.

**(d).** [[S42084]] with $(\tau,\varepsilon)$ requires $\tau>0$, $\varepsilon\ge0$ and $A_0-\varepsilon>0.014\tau>0$, so in fact $0\le\varepsilon<A_0<0.3$ always (the "$\varepsilon\ge A_0$" remark is vacuous, harmless). Applying [[S42089]](3) with $\psi=\phi_{K,t_K}$, $w=t_K$: summands are outputs on $\le n_K\le\tau K+o(K)$ copies, supported in $B(K,t_K)$ by hypothesis, $R=2^{o(K)}$, top-layer density $2^{-\varepsilon K-o(K)}$, $\varepsilon<0.3$, and the $t_K$, $\rho=\alpha\theta$ of [[S42089]] are those of [[S42163]]. All hypotheses hold. Check of the numerics of [[S42089]](3): $1/\log_2(1/0.802640105)=1/0.3171749=3.152835$. Ratio $f(\varepsilon)=(A_0-\varepsilon)/(0.80264-3.152835\varepsilon)$: denominator positive for $\varepsilon<0.2546$; $f'$ has the sign of $3.152835A_0-0.80264=0.072456-0.80264<0$. So $f(\varepsilon)\le f(0)=0.02298134/0.80264=0.0286322<0.02864$, and $(A_0-\varepsilon)/\tau\le f(\varepsilon)$ since $A_0-\varepsilon>0$, $\tau\ge$ denominator $>0$. Correct.

**(e).** $0.02298134/0.07=0.3283049$. Through [[S42164]], $A_0/\tau\ge0.07\iff\tau\le0.3283\ldots$. At such $\tau$, Cor 6 rules out a single output for every large $K$ (pointwise in $K$, since $0.3283K+o(K)<K-1.21\log_2K-9$). If all summands lie in the ball, $\psi_K$ is ball-supported and nonzero on all of $L_{t_K}$, so [[S42089]](3) applies with $\varepsilon=0$ and gives $\tau\ge0.80264$. Correct. Wording: [[S42089]](3) is asymptotic, so the second clause holds for all but finitely many $K$ (apply it along any infinite subsequence where all summands are in the ball, as its referee read it); "each $\psi_K$" should be read as "each $\psi_K$ for $K$ large", which is how [[S42161]] quantifies anyway.

### Overstatement check

1. **S43230 title** drops the hypothesis $3t-1<K-L$ of (2); the bare inequality is false (counterexample above). Fix the title, e.g. "nu >= K - log_(4/3)(|supp|/V(K,t)) when 3t-1 < K - log_(4/3)(...)".
2. **S43232 title and Reading, README Theorem 8(e): "cancel(ling) outside it".** For [[S42084]] cancellation outside the ball is forced (the sum $\phi$ is ball-supported). For [[S42161]] it is not: $\psi_K$ may have support outside the ball up to $2^{\beta K}$, so a summand leaving the ball may simply contribute support there. What (e) proves, and what the card's Statement (e) correctly says, is only: at least two summands, and some summand not supported in the ball. Replace "cancelling sums" / "leave the ball and cancel outside it" by "sums with at least two summands, some leaving the ball (and, for S42084, cancelling outside it)".
3. **README Lemma 3** lacks $t\ge1$ (needed; the card has it).
4. Cosmetic: $\alpha\theta=0.197360\ldots$ should read $0.19735989\ldots$ (or $\approx0.197360$).
5. Titles "gives c_T at most 0.0287" are to be read as "certifies at most"; the Statement words this correctly ("the bound ... is at most"). Acceptable.

The Reading of S43232 on [[S42086]], [[S42262]] is accurate: their only routes to $c_T$ are [[S42087]], [[S42263]] into [[S42084]], then [[S42085]], so (d) and the $\tau\le A_0/0.07$ bound apply (for [[S42084]] also $\tau\le(A_0-\varepsilon)/0.07$). The claim "(so [[S42782]] cannot help there)" follows from (c), which uses only $r\ge1$, independent of any rate values.

No error in any Statement; all constants recomputed and confirmed.

### Verdicts

- S43230: Correct with minor fixes (title must carry the hypothesis $3t-1<K-L$; README Lemma 3 must state $t\ge1$; cosmetic $\alpha\theta$ digits).
- S43231: Correct.
- S43232: Correct with minor fixes (title and Reading, and README 8(e): "cancelling"/"cancel outside it" is forced only for S42084, not for S42161; optionally say "for all large K" in (e)).
