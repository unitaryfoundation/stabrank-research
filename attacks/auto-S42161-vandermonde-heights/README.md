# auto-S42161-vandermonde-heights (agent A, run 4)

Card attacked: [[S42161]] (cheap $T$-synthesis of a Hamming-ball cover state), which gives $c_T>0.014$ ([[S41810]]) through [[S42164]].

Reserved ids: S42047 to S42079 (agent A).

## Claim

1. Vandermonde route. The exact ball indicator, and every function of the Hamming weight, is a sum of product states $|1\rangle^{S}\otimes P_\lambda^{\otimes S^c}$ with $P_\lambda=|0\rangle+\lambda|1\rangle$ (confluent Vandermonde). With [[S42163]] this turns cheap synthesis of the single-qubit power states $P_\lambda^{\otimes l}$ into a lower bound on $c_T$, with an explicit loss from the number of terms.
2. Height barrier. A vector made from $m$ $T$ states by Clifford gates, stabilizer ancillas and Pauli postselection has absolute Weil height at most $2^m$. So the amortised $T$-cost of $P_\lambda^{\otimes l}$ is at least $\log_2H(\lambda)$, and only finitely many $\lambda\in\mathbb Q(\zeta_8)$ are cheap (Northcott). Count them and decide whether the route can reach $0.014$.

Work, results and referee reports go in this directory.

## Results (proof file `01-vandermonde-heights.md`)

- S42047 (theorem): Vandermonde reduction. If finitely many $\lambda$ with rates $r(\lambda)$ and weights $\delta_\lambda$ satisfy $\sum\delta_\lambda>1-\alpha\theta$ and $h(\delta_\lambda)+c\,r(\lambda)<A$, then $c_T\ge c$.
- S42048 (theorem): $r(\lambda)<\infty$ only for $\lambda\in\mathbb Q(\zeta_8)$. For non-stabilizer $\lambda$, $r(\lambda)\ge\max(1,\log_2H(\lambda))$: Weil height of stabilizer outputs is at most $2^m$, and stabilizer nullity is monotone. The 12 Clifford images of $T$ have rate exactly 1.
- S42049 (barrier): every symmetric Vandermonde certificate for $c\ge0.014$ has $c<0.01736$ and uses at least 457 values with $1<r<1.6415$.
- S42050 (question Q RATES) and S42051 (reduction S42050 $\Rightarrow$ S41810).

Census (`uv run --with numpy python attacks/auto-S42161-vandermonde-heights/height_count.py 1.6415 0.014`, under a second):

```
stabilizer lambda found (without 0): 5
height-1 points without 0: 9
log2H <= 0.500: N =     57  S_height = 0.09364  S_rate = 0.05079
log2H <= 1.000: N =    329  S_height = 0.36211  S_rate = 0.25779
log2H <= 1.250: N =   1913  S_height = 1.30363  S_rate = 1.19931
log2H <= 1.625: N =  16377  S_height = 3.24704  S_rate = 3.14271
nonstabilizer lambda with H <= 2: 324; their budget at c: 0.24657; stabilizer budget 0.01122; one rate-1 lambda gives 0.000761
necessary 1-2*alpha*theta = 0.60528: ceiling c* = 0.017359 (valid if A/c* <= tau, A/c* = 1.3239)
sufficient 1-alpha*theta = 0.80264: ceiling c* = 0.016764 (valid if A/c* <= tau, A/c* = 1.3709)
```

(`S_rate` uses $\rho=0$ on stabilizer values and $\max(1,\log_2H)$ elsewhere; the full output lists every step of $1/8$.)

Verdict on S42161. The route does not answer S42161: it needs $\delta_\lambda\to0$, hence infinitely many $\lambda$, while only finitely many have bounded rate (Northcott). It bypasses S42161 through S42163 directly. Heights and nullity cap the route at $0.01736$, so they do not bar $0.014$. Reaching $0.014$ needs hundreds of $\lambda$ with amortised exact rate in $(1,1.6415)$; only 12 values with rate below 2 are known. Does not move S41800 or S41810.
