# 02 - Claim WORD: counterexample (stars) for every $\mu<1/2$

Setting: $0<\mu<1$, $K_m=G^{\otimes m}$, $K_m(u,v)=\mu^{d(u,v)}$, $\gamma=\log_2\frac1{1-\mu}$.
Claim WORD: $\lambda_{\min}(K_W)\ge(1-\mu)^{\log_2|W|}=|W|^{-\gamma}$.
Note $\gamma<1$ iff $1-\mu>1/2$ iff $\mu<1/2$; the case of interest $\mu=2^{-3/2}$ has $\gamma=0.62940$.

## 1. The route that exposed it: the first-order shadow

As $\mu\to0$, $K_W=I+\mu A_W+O(\mu^2)$ with $A_W$ the adjacency matrix of the subgraph of the
cube induced on $W$, and $(1-\mu)^{\log_2 N}=1-\mu\log_2N+O(\mu^2)$. So WORD forces
$\lambda_{\min}(A_W)\ge-\log_2|W|$, i.e. (bipartite) $\lambda_{\max}(A_W)\le\log_2|W|$, a spectral
form of edge isoperimetry. It is false: the star $K_{1,d}$ is induced in $Q_d$ on $d+1$ vertices
and $\sqrt d>\log_2(d+1)$ once $d\ge17$ (e.g. $\sqrt{25}=5>\log_2 26=4.70$). This is also why
scalar induction on coordinates could never close (Section 4). The literature agrees: for induced
subgraphs of $Q_d$ on $n\le d$ vertices, $\lambda_1\le\sqrt{n-1}$ with equality for stars
(arXiv:1605.06360, "Eigenvalues of subgraphs of the cube"), so stars beat $\log_2 n$.

## 2. The counterexample at finite $\mu$

Take $m=d$ and $W=\{0,e_1,\dots,e_d\}$, $N=d+1$. Entries: $K(0,0)=K(e_i,e_i)=1$, $K(0,e_i)=\mu$,
$K(e_i,e_j)=\mu^2$ ($i\ne j$).

**Rayleigh bound (referee check, one line).** Put $c_0=1$, $c_{e_i}=-\theta$ for all $i$. Then
$c^*K_Wc=1-2d\mu\theta+\theta^2\big(d(1-\mu^2)+d^2\mu^2\big)$ and $\|c\|^2=1+d\theta^2$.
With $\theta=1/(\mu d)$: $c^*K_Wc=1-2+1+\frac{1-\mu^2}{\mu^2 d}=\frac{1-\mu^2}{\mu^2d}$ and
$\|c\|^2=1+\frac1{\mu^2d}$, so
$$\lambda_{\min}(K_W)\le\frac{1-\mu^2}{1+\mu^2 d}.$$
For $\mu<1/2$ the right side is $\Theta(1/d)$ while $(d+1)^{-\gamma}$ with $\gamma<1$ decays slower,
so WORD fails for all large $d$.

**Exact eigenvalue.** On $\mathbf 1^\perp$ inside the leaves $K_W$ acts as $(1-\mu^2)I$. On
$\mathrm{span}\{e_0,\mathbf 1/\sqrt d\}$ it is $\begin{pmatrix}1&\mu\sqrt d\\ \mu\sqrt d& s\end{pmatrix}$ with
$s=1+(d-1)\mu^2$, determinant $s-d\mu^2=1-\mu^2$. Hence
$\lambda_{\min}(K_W)=\frac{1-\mu^2}{\lambda_+}$, $\lambda_+=\frac{1+s}2+\sqrt{\big(\frac{s-1}2\big)^2+d\mu^2}$,
and $\lambda_{\min}\sim\frac{1-\mu^2}{\mu^2 d}$. (The brief's "about $1-\mu^2$" holds only for $d\mu^2\ll1$.)

## 3. Numbers at $\mu=2^{-3/2}$ ($\mu^2=1/8$, $1-\mu=0.6464466$, $\gamma=0.629398$)

| $d$ | $N$ | exact $\lambda_{\min}$ | $N^{-\gamma}$ | ratio |
|---|---|---|---|---|
| 140 | 141 | 0.04527 | 0.04439 | 1.020 |
| 150 | 151 | 0.04251 | 0.04251 | 1.000 (borderline) |
| 160 | 161 | 0.04007 | 0.04083 | 0.981 |
| 200 | 201 | 0.03260 | 0.03556 | 0.917 |
| 255 | 256 | 0.025946 | $(1-\mu)^8=0.030497$ | 0.851 |

Cleanest certificate: $d=255$, $N=256$. Rayleigh bound $\frac{7/8}{1+255/8}=\frac7{263}=0.026616$
and $(1-\mu)^8=0.0304973$, so $\lambda_{\min}(K_W)\le0.02662<0.03050=|W|^{-\gamma}$.
Threshold: WORD fails for stars with $d\ge151$ (ratio $0.998$ there); $d\le150$ is consistent with the
reported numerics ($|W|\le24$ never reaches it).

## 4. Consequences

- (iii) $c^*K_mc\ge\|c\|_2^{2+2\gamma}/\|c\|_1^{2\gamma}$ implies WORD, so it is false for every $\mu<1/2$
  (same star vector; its checks at $m\le3$ cannot see $d\ge151$).
- The failure of scalar induction on unbalanced splits was not a technical gap: the sharp
  exponent $\gamma$ is wrong when $\gamma<1$.
- Not refuted: WORD for $\mu\ge1/2$ ($\gamma\ge1$; at $\mu=1/2$ the star gives $\sim3/d\ge1/(d+1)$).
- Not refuted: the polynomial form $\lambda_{\min}\ge A^{-1}|W|^{-C}$; stars force $C\ge1$ when $\mu<1/2$.
  Hamming balls of radius $r$ in $d\to\infty$ dimensions also give $\lambda_{\min}=\Theta_r(N^{-1})$
  (triangular Gram in the symmetric sector, off-diagonal scale $\mu\sqrt d$), so a natural repaired
  conjecture is $\lambda_{\min}(K_W)\ge c_\mu|W|^{-\max(\gamma,1)}$. Unproved, untested.
- Subcube $\times$ star products give $\lambda=(1-\mu)^k\lambda_{\rm star}(d)$, $N=2^k(d+1)$: consistent
  with exponent $\max(\gamma,1)$, no worse.

## Verdict

**COUNTEREXAMPLE** to WORD for every $\mu\in(0,1/2)$, in particular for $\mu=2^{-3/2}$:
$m=255$, $W=\{0,e_1,\dots,e_{255}\}$, $|W|=256$, $\lambda_{\min}(K_W)=0.025946$ (exact formula of
Section 2), certified by the explicit vector $c_0=1$, $c_{e_i}=-2^{3/2}/255$ with Rayleigh quotient
$7/263=0.026616<(1-\mu)^8=0.030497$. Hence (iii) is false too. WORD for $\mu\ge1/2$ and the
polynomial form (with $C\ge\max(\gamma,1)$ necessary) remain OPEN; no proof found.
