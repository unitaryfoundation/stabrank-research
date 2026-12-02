# S42128: the S41000 barrier with the explicit $m=4$ floors

Agent C, 2026-12-02. NORM-BASED.

## Why a successor

The referee of S41000 (`03-referee-S41000.md`) found (a), (b)(1), (b)(2) and the first sentence of
(c) proved exactly as stated, and the "In particular" sentence of (c) false as written. Its
$(1-o(1))$ factors need $\delta=o(1)$, which the Statement never assumes, and "cost $<4$ is
impossible" fails. Counterexample (checked here): $W$ spanned by four phases of S40761(a), so
$d_*=2$; $A=I-2^{-n}(I-P_W)$, so $\|A\|_F^2=\dim W+(1-2^{-n})^2(2^n-\dim W)<2^n$ and $\delta<1$;
$M_\sigma=|\sigma\rangle\langle\sigma|(I-P_W)$ and $\lambda_\sigma=1/|\mathrm{Stab}_n|$. Each $M_\sigma$ is
stabilizer-preserving and vanishes on $W$, and $\sum_\sigma|\sigma\rangle\langle\sigma|=(|\mathrm{Stab}_n|/2^n)I$ gives
$\sum_\sigma\lambda_\sigma M_\sigma=2^{-n}(I-P_W)=I-A$. The cost is
$\max_s(\sum_\sigma\lambda_\sigma|\langle\sigma|(I-P_W)|s\rangle|)^2\le1<4$.

S42128 keeps (a), (b) and the first sentence of (c) word for word and replaces the false sentence
with the two instances of (b)(1) it was meant to summarise.

## Proof

1. (a), (b)(1), (b)(2): `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`,
   Section 1.2 (Theorem 2), with the hypothesis $d_*\in[0,n]$ as in
   `attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2. The statements are verbatim
   those of S41000, whose referee confirmed each step.
2. (c), first sentence: the same sources. A stabilizer code $\mathcal K$ with group $G$ is
   orthogonal to a stabilizer state $\phi_i$ exactly when some $g\in G$ has $g\phi_i=-\phi_i$. Such a
   $g$ lies in $\pm H_i$, and pairwise general position ($\overline{H_i}\cap\overline{H_j}=\{0\}$) makes the
   elements chosen for different $i$ distinct and nonidentity. If $\mathcal K$ has codimension $d$,
   $|G|=2^d$, so $m\le2^d-1$ and $d\ge\lceil\log_2(m+1)\rceil$.
3. (c), the two floors. (i) Pairwise general position with $m=4$: by step 2, $d_*=3$, and
   $n\ge3$ gives $d_*\le n$; $W$ has dimension at most $4<2^n$, so it is proper. (b)(1) gives
   cost $\ge\frac{(1-\delta)^2}{1+2^{3-n}}\cdot8$. (ii) Four phases of S40761(a) with $d_{\max}\ge2$: by
   S40761(a), every code orthogonal to them has codimension at least $\lceil4/2\rceil=2$, so
   $d_*=2$; $d_*\le n$ and $W$ is proper because S40761(a) forces $n>(2d_{\max}+1)(\log_2s+d_{\max})+4\ge4$.
   (b)(1) gives cost $\ge\frac{(1-\delta)^2}{1+2^{2-n}}\cdot4$. (iii) Along a family with $\delta\to0$
   and $n\to\infty$, the factors tend to $1$, so the costs are at least $(1-o(1))8$ and $(1-o(1))4$.
   $\square$
