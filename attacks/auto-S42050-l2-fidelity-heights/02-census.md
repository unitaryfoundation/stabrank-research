# Census of Q(zeta_8) under the code-mass bound, and the answer to S42050

Proof file for [[S42981]], using Theorem 2.1 and Corollary 2.2 of `01-rate-bound.md` ([[S42980]]).

**Notation.**
- $A=0.02298134$, $c=0.014$, and $\tau_0=A/c=1.641524$.
- $h$ is the binary entropy and $h^{-1}$ its inverse on $[0,1/2]$, extended by $h^{-1}(y)=0$ for $y\le0$.
- The *budget* of a lower bound $\mathrm{LB}$ on $r$ is $\Sigma(\mathrm{LB})=\sum_{\lambda\in\mathbb Q(\zeta_8)}h^{-1}\big(A-c\,\mathrm{LB}(\lambda)\big)$.

## 1. Why the budget decides S42050

Let $\lambda_1,\dots,\lambda_N\in\mathbb Q(\zeta_8)$ be distinct, and let $\delta_i\in[0,1/2)$ with $h(\delta_i)+c\,r(\lambda_i)<A$. Since $h$ is increasing on $[0,1/2]$, $\delta_i\le h^{-1}(A-c\,r(\lambda_i))\le h^{-1}(A-c\,\mathrm{LB}(\lambda_i))$. The case $A-c\,r\le0$ is impossible, because $h\ge0$. Summing, $\sum_i\delta_i\le\Sigma(\mathrm{LB})$. So $\Sigma(\mathrm{LB})\le1-\alpha\theta=0.80264$ answers [[S42050]] in the negative.

By the same inequality, $\Sigma(\mathrm{LB})<1-2\alpha\theta=0.60530$ contradicts item 1 of [[S42049]] at every $c'\ge c$, so no symmetric Vandermonde certificate exists for any $c'\ge0.014$. Two facts are used:
- the sum in item 1 ranges over a subset of these $\lambda$ (and over $\infty$, $0$, which contribute at most what is counted here);
- the budget decreases in $c$.

## 2. The lower bounds used

- $\mathrm{LB}=0$ for $0,\pm1,\pm i$, which gives $5h^{-1}(A)$.
- **LB1.** $\max(1,\rho^*(\lambda))$ for every other $\lambda$: nullity ([[S42052]] part 3) and Theorem 2.1.
- **LB2.** $\max\big(1,\max_{\lambda'}\rho^*(\lambda')\big)$ over the 48 images of Corollary 2.2.

**Completeness.** Since $\rho^*\ge\log_2H$, every $\lambda$ with $\mathrm{LB}<\tau_0$ has $\log_2H(\lambda)<\tau_0<\tau=1.66$. These are exactly the points enumerated by the pair search of [[S42049]], `height_count.py`, which is refereed complete; `l2_census.py` repeats that search with $\tau=1.66$. An orbit point that is not listed has $\log_2H>1.66$, so its $\rho^*>1.66>\tau_0$, and the script sets $\mathrm{LB2}=\infty$, which contributes $0$. Orbit points are found with a tolerant lookup (distance below $10^{-6}$, an error if two keys match); stabilizer values never occur in the orbit of a non-stabilizer value.

**Data recorded per $\lambda$.** For the minimizing coprime pair $(\alpha,\beta)$ (unique up to a unit; [[S42049]] proof), the script records $\mathrm{Den}=|\sigma_1\beta|^2|\sigma_3\beta|^2$ and $x_v=|\sigma_v\lambda|^2$. $\rho^*$ is found by bisection, and $h^{-1}$ is rounded up.

## 3. Output

Command: `uv run --with numpy python -u scripts/run_capped.py --gib 2 attacks/auto-S42050-l2-fidelity-heights/l2_census.py 1.66`. Peak RSS was 0.05 GiB. Output, with the list of the 132 values with $\mathrm{LB2}<1.3$ omitted:

```
tau=1.66: box B=4, 20344 lambda listed (without 0); ... 17040 lambda with an orbit point beyond the list (LB > tau)
  check T-type: max orbit rho* = 0.7178 (must be <= 1.0) OK
  check m_1=2 samples: max orbit rho* = 1.4355 (must be <= 2.0) OK
budget with max(1, log2 H) (S42049 bound, lambda in Q(zeta_8)): 3.14751
budget with the orbit L2/fidelity bound:                       0.13143   (S42050 needs > 0.80264)
without the orbit step: 2740 non-stabilizer lambda with max(1, rho*) < A/c, budget 0.55869; crude cap 5 hinv(A) + N hinv(A - c) = 2.09637; with the orbit step the crude cap is 0.60480
  non-stabilizer lambda with LB < A/c = 1.64152: 780 (old bound: 17140); with LB = 1: 36
  LB <= 1.3000:    132 values, budget 0.06676
  LB <= 1.6000:    468 values, budget 0.11595
  smallest LB above 1: [1.2697 ...]
```

## 4. Conclusions

**Proposition 4.1.**
1. $\Sigma(\mathrm{LB1})=0.5587$ and $\Sigma(\mathrm{LB2})=0.1314$. So [[S42050]] has a negative answer, by each bound on its own.
2. Only 780 values $\lambda\in\mathbb Q(\zeta_8)$ outside the five stabilizer values can have $r(\lambda)<1.6415$, against 17140 under $\max(1,\log_2H)$.
3. No symmetric Vandermonde certificate in the sense of [[S42049]] exists for any $c\ge0.014$, because $0.5587<0.6053$.

**Margins.** Even counting every one of the 780 values at rate 1, $5h^{-1}(A)+780\,h^{-1}(A-c)=0.6048<0.80264$. So part 1 does not depend on the fine values of $\rho^*$. It needs only the count, which needs only $\mathrm{LB2}\ge\tau_0$ outside the 780.

**Controls.** For the twelve $T$-type values ($r=1$) the orbit maximum of $\rho^*$ is $0.718$. For the 48 values with $m_1=2$ ([[S42053]]) it is at most $1.4355$, below $2$. The 36 values with $\mathrm{LB2}=1$ are the twelve $T$-type values and 24 values with $m_1=2$, for example $\pm\sqrt2\pm i$, $(\pm\sqrt2\pm i)/3$ and $\pm(1\pm i)(1-2^{-1/2})$, up to sign and conjugation.

None of this moves [[S41800]] or [[S41810]]. It closes one route to S41810: the route of [[S42047]] through [[S42051]] is dead for symmetric certificates.
