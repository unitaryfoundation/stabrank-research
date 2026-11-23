# 74. PG below 3/2 reaches the goal; polynomial uncertainty is out of reach (coordinator, 2026-11-22)

Two short observations made while choosing the next round. Pure reasoning, no computation.

## 1. PG$(\beta)$ with $\beta<\frac32$ implies S0023 (card S35212)

Let $N(K)$ be as in S34739 and suppose $N(K)\le C_0K^\beta$ for all $K\ge1$, with $\beta<\frac32$ (S35211).

**Step 1 (S34740, refereed).** For every $n\ge3$, $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$. Reason, for the record: an optimal decomposition $\delta_{n,3}=\sum_{s\in T}c_ss$ with $|T|=\chi(D^n_3)$ is itself a combination of $|T|$ stabilizer states that vanishes on $E_n$ and is nonzero on all $\binom n3$ weight-3 points, so $\binom n3\le N(|T|)\le C_0|T|^\beta$.

**Step 2.** $\binom n3\ge n^3/12$ for $n\ge6$, so $\chi(D^n_3)\ge(12C_0)^{-1/\beta}n^{3/\beta}$, and $\frac3\beta>2$ because $\beta<\frac32$. Fix $\epsilon$ with $0<\epsilon<\frac3\beta-2$. Then $(12C_0)^{-1/\beta}n^{3/\beta}\ge n^{2+\epsilon}$ as soon as $n^{3/\beta-2-\epsilon}\ge(12C_0)^{1/\beta}$, which holds for all large $n$. So S0622 holds with $k=3$ and every $\epsilon<\frac3\beta-2$.

**Step 3 (S0623, refereed).** S0622 with $(k,\epsilon)=(3,\epsilon)$ gives $\chi(T^{\otimes m})=\Omega(m^{2+\epsilon})$, hence $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon$ and all large $m$: the exact form of S0023. $\square$

So round 52's polynomial group lemma has a two-step chain to the goal, not only to $\chi(T^{\otimes M})=\Omega(M^2)$ (S34221, S34556). It was missing from FRONTIER because S34739 asks for $\beta<3$ and S34740 concludes only the superlinear S33281.

What is known about $N(K)$: $N(K)\ge20K$ (six-set blocks, S34739 description), and an $M$-construction with $\chi_M(n)\le C_1n^a$ gives $N(K)\ge cK^{3/a}$; the cubic records ($c^*_3\le\frac1{15}$, S34761) give only $\beta\ge1$. The proved upper bound is $N(K)\le72\cdot2^KK^{3K}$ (S34730). So $\beta<\frac32$ is consistent with every construction known.

## 2. Polynomial uncertainty S34255 would give an exponential full-support rank of a point

S34255 asks whether every nonzero $f=\sum_{j\le k}c_j\phi_j$ on $\mathbb F_2^D$, $\phi_j=i^{L_j}(-1)^{q_j}$, vanishes on at most a $1-k^{-C}$ fraction. Take $f=\delta_0$ written with $k=Q(D)$ phases (S4522, the full-support rank of a point). It vanishes on a $1-2^{-D}$ fraction, so a yes with constant $C$ forces $2^{-D}\ge Q(D)^{-C}$, i.e. $Q(D)\ge2^{D/C}$.

The best known lower bound is $Q(n)=\Omega(n^2/\log n)$ (S2303), and the best known form of the uncertainty is S2303(2): $1-\theta^*_k\ge2^{-12\sqrt{k\log_2(2k)}}$. The upper bound $Q(2m)\le2^m$ comes from $\delta_{11}=\frac12(1-(-1)^{x_1x_2})$ on $\mathbb F_2^2$ tensored $m$ times. So S34255 is at least as hard as an exponential lower bound on $Q$, far beyond what is known. A PG proof cannot go through generic $k$-term uncertainty on flats (S34253(a), with its $2^{-3(k-1)}$, or S2303). It has to use that the combination vanishes on the specific set $E_n$.

Remark: restricted to a flat contained in every support, stabilizer states are such phases, so S2303(2) applies there. For $k$ above about 130 it beats the factor $2^{-3(k-1)}$ of S34253(a). Whether that improves the constants of S34730 is not checked.
