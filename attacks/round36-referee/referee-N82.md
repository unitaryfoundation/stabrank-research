# Round 36 referee, batch N82

Cards: S3863, S3864, S3872. Proof pointer: `attacks/round35-repair/W2-E-note.md`, sections 2 and 5, with each card's Description. Verdicts were reached before reading any History of these cards.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3863 | Minor | yes | Proof complete: $F\subseteq C_T^H\setminus U_{\le T_*}$, S2621(1), S4090(1), S3860 persistence. Only slip: $\mathrm{Ov}_{m+1}(H)$ is defined neither in the setting nor in `uses`; S3766's $\ge r$ count is the reading needed. |
| S3864 | Correct | yes | Each regime gives $D=0$, $2$ or $2(m-1)$ from the cited cards; $B=\emptyset$ feeds S3863; $d_0^*(0,k)=4,6,8$ and $d_0^*(2,k)=10,14,18$ recomputed by hand. |
| S3872 | Correct | yes | S2240(1) and S3871 give the congruence, ultrametricity gives $e_3=e_{12}(\zeta)$, two points give $v_\varpi(w-w')\ge e_3-e_{\mathrm{sh}}$, and $w^2$ records the parity. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and all clauses hold.

## 3. `uses` corrections

- **S3863:** add S3766, the only carded definition of $\mathrm{Ov}_r(H)$. No cycle: S3766 uses S2621, S3760. All four listed cards are invoked.
- **S3864:** none. All eleven listed cards are invoked. S3767 could be replaced by S3764 at $m=2$, but the note does invoke it.
- **S3872:** none. S2240(1), S3870, S3871 are all invoked, and nothing else is.

## 4. Notes

**S3863.**
- For $x\in F\subseteq A_T$, $x$ lies in the $m$ flats of $T$, so $x\in U_T^H$ iff $x\in\mathrm{Ov}_{m+1}(H)$. Hence $F\cap U_T^H=F\cap\mathrm{Ov}_{m+1}(H)=\emptyset$ and $F\subseteq C_T^H\setminus U_{\le T_*}$.
- S2621(1) gives $P_T^{\ne0}=\mathbf 1_{\Lambda_k}$ on $F$, so $2^{d-D}\le|F\cap\Lambda_k|\le D_k(d)$.
- If $d<D$ the conclusion is trivial, since $d_0^*(D,k)\ge D$. If $d\ge D$, persistence in S3860 gives $d<d_0^*(D,k)$. I rechecked persistence: $D_k(d+1)=D_k(d)+D_{k-1}(d)\le2D_k(d)$.
- $k>n$ is harmless: $\Lambda_k=\emptyset$, so $F\cap\Lambda_k=\emptyset$ and the hypothesis fails. Otherwise S4090(1) applies as stated.
- The slip: the sealed text uses $\mathrm{Ov}_{m+1}(H)$, but S3760, S2621, S3860, S4090 do not define it. The note's own sentence ("in $m+1$ high flats") and S3766 fix the meaning. Under an exact-count reading the proof would not go through.

**S3864.**
- $B=\emptyset$ gives both hypotheses of S3863, since $F\subseteq A_T$.
- Part 3: S3764 gives $\deg\le2(m-1)$ on $F$, and $P_T^{\ne0}(x_0)=1$. S2620(3) on the flat $F$ gives $|\mathrm{supp}|\ge2^{d-2(m-1)}$.
- Part 1: no zero on $F$ in each regime. $m=1$: S2621(3). $e_j\le1$ for $j\ge2$: S3765. $m=2$, $e_1\ge3$: S3768, with $a=b_{12}$ forced by $\Omega_{T,a}^\circ\ne\emptyset$, so $F_*(T,a)=F_*(T)$. $m=3$: S3770; I checked that $0$, $2-e_1$, $2-e_3$ are pairwise distinct when $e_1\ge3$ and $e_3\ne2$.
- Part 2: $m=2$: S3767 with S2620(3). $m=3$: S3772; I checked the three depth patterns of $\Theta$ on $\{\hat q_{1j_*}=0\}$ and the degree-2 Reed-Muller bound at $x_0$.
- Numbers, by hand: $D_3(3)=8=2^3$, $D_3(4)=15<16$; $D_5(5)=32$, $D_5(6)=63<64$; $D_7(7)=128$, $D_7(8)=255<256$; $D_3(9)=130>128$, $D_3(10)=176<256$; $D_5(13)=2380>2048$, $D_5(14)=3473<4096$; $D_7(17)=41226>32768$, $D_7(18)=63004<65536$.
- The hypotheses use the same labelling as S3760, so there is no ordering gap with S3765, S3770, S3772.

**S3872.**
- Clause 1: at $x\in S$, $T_{\mathrm{deep}}(x)=T$ and $x\notin U_{\le T_*}$. S2240(1) gives $c_{l_1}\tau_{l_1}+c_{l_2}\tau_{l_2}+c_{l_3}\tau_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$. S3871 gives the congruence after multiplying by $\overline{\tau_{l_1}(x)}$. $l_3$ deep means $e_3>e_{\mathrm{sh}}$, so $\hat c_{12}(\zeta)$ has valuation exactly $-e_3$; in particular it is nonzero.
- Clauses 2, 3: $(w(x)-w(x'))c_{l_3}\in\varpi^{-e_{\mathrm{sh}}}R$. For distinct $w,w'\in\mu_4$, $v_\varpi(w-w')$ is $1$ at ratio $\pm i$ and $2$ at ratio $-1$.
- Parity: $w^2=(\bar\kappa_{l_1}\kappa_{l_3})^2(-1)^{\lambda_{l_1}\oplus\lambda_{l_3}}$ from the form of $\tau_l$ in S3870. So the ratio is $\pm1$ iff the parities agree.
- The ordering $e_1>e_3$ is not assumed and need not be: clause 1 with S3871 forces it, and $S=\emptyset$ otherwise.
- Sharpness, which is not sealed, recomputed. First sum: $\frac12-\frac i2+\frac{1+i}2i^y=\mathbf 1_{\{y=0\}}$. Second: $\varpi^{-3}(-1+i)+\frac12(-1)^y=\mathbf 1_{\{y=0\}}$.
- Completion: take $y=x_1$ on $\mathbb F_2^n$ and make every point where $\mathbf 1_{\Lambda_k}\ne\mathbf 1_{\{x_1=0\}}$ a point piece. In-layer points with $x_1=0$ and off-layer points with $x_1=1$ stay in $S$, so both $y$-values occur.

## 5. Flags outside the batch

- S3863's Description and W2-E-note section 2 cite S2420(1); S2420 is refuted, and the same clause is S4090(1). Text only.
- S3766 carries the only definition of $\mathrm{Ov}_r(H)$ inside a lemma Statement, and it is unrefereed. S3760 would be its natural home.
- S3870 says "$\lambda_l$ affine" without saying $\mathbb F_2$-valued; S3872(2) needs S3760's reading ("read as $0,1$ in the exponent").
