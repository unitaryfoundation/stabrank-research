# Y13 note: flags on S2281, S2282, Example K3, proofs of S4290-S4295

Date 2026-10-31. Round 36, second step, group Y13. Read, not run. Notation of [[S2280]], [[S2282]] and `attacks/round36-referee/referee-N72.md` Section 4. $v=v_\varpi$, $\Delta_j=(j-1)\oplus j\ne0$. Pieces as in [[S0562]]; with all signs $+1$: $B^k_a=\mathbf 1_{F^k_a\times k}+\mathbf 1_{T^{k+1}_a\times(k+1)}$, $u'^k_a=(-1)^{q^k_a}\mathbf 1_{T^k_a\times k}$. Levels in binary, $\ell=\ell_1\ell_0$, as in route 31 ($r=\lceil\log_2(L+1)\rceil$).

## 1. The flag on S2281(2) holds

Example K of `referee-N72.md` (chain with $L=3$, $m=6$, $w=0$, $\varphi=(1,1)$, $k=1$). I rechecked each entry.

- Slice $0$: on level $0$, $\frac7{16}-\frac9{16}(-1)^{q_0}+\frac18\mathbf 1_{Z_0}=\mathbf 1_{N_0}$. On level $1$: $(\frac18+\frac18(-1)^{x_3}-\frac14\mathbf 1_{x_3=0})\mathbf 1_{F^0_a}=0$. On level $2$: $(-\frac14-\frac14(-1)^{x_4}+\frac12\mathbf 1_{x_4=0})\mathbf 1_{F^1_a}=0$. On level $3$: $\frac12(1+(-1)^{x_5})\mathbf 1_{T^3_a}=\mathbf 1_{H^3_a}$.
- Slice $1$: root as in slice $0$. On level $0$: $-\frac18(-1)^{x_3}+\frac14\mathbf 1_{x_3=0}=\frac18$ on $F^0_a$. On level $3$: $\frac14(1+(-1)^{x_4})\mathbf 1_{F^1_a}+\frac12(-1)^{x_5}\mathbf 1_{F^2_a}=\mathbf 1_{H^3_a}$. Levels $1,2$ are empty.

So $b_1=b_0=c$, $\tilde t=c\otimes\delta_0$. At $z=1$: $o_{u^0}$ is non-zero on $G_0\times0$, $\delta=2$, $\mathrm{supp}(b_1)\subseteq S_V$, and $o_{B^0_a}=0$. The sealed conclusion "$z\in U_l$ for all $l$" of [[S2281]](2) fails. **S2281 is Wrong as sealed.** Its proof says a collapsed strand has no piece on level $L$; here $\Delta_1=\Delta_3=01$ and the collapses at $j=1,3$ return the strand to level $3$.

[[S2281]](1): the flag on Lemma 2.3 is right as a gap. The route applies Lemma 2.3(1), one coset per strand, to a xor of two cosets per strand. Section 3 gives the complete list; it has a third pattern (C). I have no lift realising (C), so I record (1) as a Gap, not as false.

## 2. Example K3: S2282(2) is false

The flag gives no counterexample to [[S2282]](2), so I looked for one. Take the chain of Example K2: $L=3$, $m=6$, $n=8$, $q_0=x_0x_1+x_2$, $F^0_1=\{x_0=x_2=0\}$, $F^0_2=\{x_0=1,x_2=x_1\}$, all $e^k_a=1$, $T^1_a=F^0_a$, $q^1_a=x_3$, $T^2_a=F^1_a$, $q^2_a=x_4$, $T^3_a=F^2_a+w$, $q^3_a=x_5$, $w=\mathbf e_2$. It is legal and non-degenerate: $T^3_1,T^3_2$ differ in $x_0$, $\mathbf e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$, and $m=L+3$. Note $(F^0_1+w)\sqcup(F^0_2+w)=N_0$: $q_0=1$ on both, and the size is $2^5$.

Let $Xf(x,\ell)=f(x,\ell\oplus01)$, $Ef(x,\ell)=f(x+w,\ell\oplus01)$, $k=1$, $\varphi=(1,1)$, $s'_l(\cdot,0)=r_l$, and, for $a=1,2$:

| piece $l$ | $x_l$ | $v(x_l)$ | $s'_l(\cdot,1)$ |
|---|---|---|---|
| $u^0$ | $-\frac1{16}$ | $-8$ | $Xu^0=\mathbf 1_{\ell=01}$ |
| $u'^0$ | $-\frac{17}{16}$ | $-8$ | $-Xu'^0=-(-1)^{q_0}\mathbf 1_{\ell=01}$ |
| $B^0_a$ | $\frac98$ | $-6$ | $EB^0_a=\mathbf 1_{(F^0_a+w)\times\{00,01\}}$ |
| $u'^1_a$ | $\frac18$ | $-6$ | $Eu'^1_a=(-1)^{x_3}\mathbf 1_{(F^0_a+w)\times00}$ |
| $B^1_a$ | $-\frac14$ | $-4$ | $(-1)^{\ell_1}EB^1_a=\mathbf 1_{(F^1_a+w)\times00}-\mathbf 1_{(F^1_a+w)\times11}$ |
| $u'^2_a$ | $-\frac14$ | $-4$ | $-Eu'^2_a=-(-1)^{x_4}\mathbf 1_{(F^1_a+w)\times11}$ |
| $B^2_a$ | $\frac12$ | $-2$ | $0$ |
| $u'^3_a$ | $\frac12$ | $-2$ | $u'^3_a$ |

Each $s'_l$ is $r_l\otimes\delta_0$ or a controlled Pauli applied to $r_l\otimes(1,1)$, so it is a stabilizer state with entries in $\{0\}\cup\mu_4$ and slice $0$ equal to $r_l$.

Slice $0$. Level $00$: $-\frac1{16}-\frac{17}{16}(-1)^{q_0}+\frac98\mathbf 1_{Z_0}=\mathbf 1_{N_0}$. Level $01$: $(\frac98+\frac18(-1)^{x_3}-\frac14\mathbf 1_{x_3=0})\mathbf 1_{F^0_a}=\mathbf 1_{F^0_a}$. Level $10$: $0$, as in Example K. Level $11$: $\frac12(1+(-1)^{x_5})\mathbf 1_{T^3_a}=\mathbf 1_{H^3_a}$. So $c=\mathbf 1_{N_0\times0}+\mathbf 1_{Z_0\times1}+\mathbf 1_{Z_3\times3}$, a $0/1$ vector of depth $8=2L+2$ by [[S1541]](1), with $\gamma=x_{u^0}-x_{u'^0}=1$.

Slice $1$. Level $01$: root $-\frac1{16}+\frac{17}{16}(-1)^{q_0}$ is $1$ on $Z_0$ and $-\frac98$ on $N_0$; the $B^0_a$ add $\frac98$ on $N_0$; total $\mathbf 1_{Z_0}$. Level $00$: on $F^0_a+w$, $\frac98+\frac18(-1)^{x_3}-\frac14\mathbf 1_{x_3=0}=1$; total $\mathbf 1_{N_0}$. Level $10$: no piece. Level $11$: $\frac14(1+(-1)^{x_4})\mathbf 1_{F^1_a+w}+\frac12(-1)^{x_5}\mathbf 1_{T^3_a}=\mathbf 1_{H^3_a}$, since $(F^1_a+w)\cap\{x_4=0\}=F^2_a+w=T^3_a$. So $b_1=c=b_0$.

Hence $W^{-1}(\sum_lx_ls'_l)=c\otimes\delta_0\in\{0,1\}^{2^{n+1}}$, a lift in $V$ by [[S1680]](1). Regime (a): $\gamma\ne0$, $\mathrm{supp}(b_z)=\mathrm{supp}(c)\subseteq S_V$. Regime (b): $\delta=2$, $B_1(0)=\{0\}\not\ni1$. But $o_{u^0}$ at $z=1$ lives on level $01$: $k_0(1)=01\ne0$. **[[S2282]](2) is false.** This is the case $k_*=1$, $\tilde N_{0,z}=(T^1_1\sqcup T^1_2)\times\{1\}$ that route 31 line 217 dismisses by a parity which holds only at the leaf (flag of `referee-N80.md`).

Cross-check with [[S2280]](3): $\tilde Z_{0,1}=N_0\times01$ is the xor at $j=1$; $\tilde Z_{1,1}=\bigsqcup_a(F^1_a+w)\times00$ at $j=2$; $\tilde Z_{2,1}=\bigsqcup_a(F^2_a+w)\times11$ at $j=3$, where strand $a$ collapses. Strand levels: $01\to00\to11\to11$.

Consequence for the referee's "stands" list: the root-pair clause of S3729 rested on [[S2282]](2), so it falls too. In K3, $\mathrm{supp}(\tilde s_{u^0})\not\subseteq A_{u^0}\times\mathbb F_2$. Only root non-vanishing survives.

## 3. S4290: the level trichotomy (what stands of S2281(1))

Setting of [[S2280]], $z$ and $1\le j\le L$ fixed, $o_l=s'_l(\cdot,z)$, $D_a=D^j_a=\mathrm{dir}(T^j_a)$, $d=\dim D_a=m-1-j$, $s_a=\mathbf 1_{\mathrm{supp}(o_{B^{j-1}_a})}\oplus\mathbf 1_{\mathrm{supp}(o_{u'^j_a})}$. Assume $\mathbf 1_E=s_1\oplus s_2$ with $E$ inside one level $\mathbb F_2^m\times\{\kappa\}$, possibly empty.

Two facts. (F1) By [[S1680]](2) each slice is $0$ or a Pauli image of $r_l$. So $\mathrm{supp}(o_{u'^j_a})$ is empty or one coset of $D_a$ on one level, and $\mathrm{supp}(o_{B^{j-1}_a})$ is empty or one coset of $D_a$ on each of two levels $p$, $p\oplus\Delta_j$. (F2) $D_1\ne D_2$, because $G_j$ is not a flat and two parallel cosets would form one ([[S0662]]).

Fix $k\ne\kappa$. Then $s_1|_k=s_2|_k=:g_k$ is invariant under $D_1$ and $D_2$, so under $D_1+D_2$, and $\dim(D_1+D_2)\ge d+1$. If $g_k\ne0$, then $|\mathrm{supp}\,g_k|\ge2^{d+1}$. But $s_a|_k$ is a xor of at most two cosets of size $2^d$. So $\dim(D_1+D_2)=d+1$, $\mathrm{supp}\,g_k$ is one coset $Q$ of $D_1+D_2$, and for each $a$ both $o_{B^{j-1}_a}$ and $o_{u'^j_a}$ have a coset on level $k$, the two cosets of $D_a$ in $Q$. On the second level $k'=k\oplus\Delta_j$ of $o_{B^{j-1}_a}$ the slice $u'^j_a$ is absent, so $s_a|_{k'}$ is a single coset. It cannot be $g_{k'}$ for $k'\ne\kappa$, by size, so $k'=\kappa$. This is **(C)**, and then $k=\kappa\oplus\Delta_j$.

If $g_k=0$ for all $k\ne\kappa$, each $s_a$ lives on level $\kappa$. If $o_{B^{j-1}_a}\ne0$, one of its levels is $\ne\kappa$; there $u'^j_a$ must equal its coset; its other level then carries a non-zero part of $s_a$, so it is $\kappa$. This is **(A)**. If $o_{B^{j-1}_a}=0$ then $s_a=\mathbf 1_{\mathrm{supp}(o_{u'^j_a})}$ lives on level $\kappa$. This is **(B)**, with $u'^j_a$ possibly zero. (C) has $g_{\kappa\oplus\Delta_j}\ne0$, so the two cases exclude each other.

If $E=\emptyset$ then $s_1=s_2$. In (C), $s_a|_\kappa$ would be a coset of $D_1$ and of $D_2$. In the other case each $s_a$ is empty or one coset on level $\kappa$, and equality again forces empty. (A) has $s_a\ne0$, so both strands are in (B) with $o_{u'^j_a}=0$: all four slices vanish. $\square$

Not carried over from sealed (1): the exclusion of (C); $\mathrm{supp}(o_{u'^j_a})=\tilde F^{j-1}_{a,z}\times\{k_{j-1}\}$ as a non-empty coset in (B); and the residual claims after "When $j<L$". In a strand overlap $\tilde T^j_1\cap\tilde T^j_2$ four terms have valuation $v_j$, and the ratio $o_{u'^j_a}/o_{B^{j-1}_a}$ may be constant after a $Z$ twist, so "$\tilde F^j$ is a hyperplane" needs a proof the route does not give. No card needs these: under (S) the sign laws of Section 5 hold directly.

## 4. S4291(1): root non-vanishing (S2282(1))

Route 31 uses Lemma 2.3(1) here too; the last paragraph of Section 3 replaces it. Suppose $o_{u^0}=0$ or $o_{u'^0}=0$ at $z$. The Level-$0$ Lock [[S2280]](2) gives both zero. Induct on $j$: if all pieces of levels $<j$ vanish at $z$, reducing $\varpi^{-v_j}b_z$ mod $\varpi$ gives $s_1\oplus s_2=0$ ([[S2280]](3) with empty left side; levels $>j$ have valuation $\ge v_j+2$, and $-v_j\ge1$), so Section 3 with $E=\emptyset$ kills level $j$. So $b_z=0$. But $b_z\equiv c$ mod $2\mathbb Z[i]$ ([[S1680]](2)), and $c\not\equiv0$: by [[S1541]](3), $v(x_{B^{L-1}_a})=-\delta<0$ with $x_{B^{L-1}_a}=\frac12e^L_a(h^L_a+n^L_a)$, so $h^L_a,n^L_a$ are not both in $2\mathbb Z[i]$. Contradiction. $\square$

## 5. S4291(2),(3): sign laws and fibres under (S)

(S) means $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l$, $z$. Valuations ([[S1541]](3), recursions there): $v(x_{B^{j-1}_a})=v(x_{u'^j_a})=v_j$; for $1\le j\le L-1$, $x_{B^{j-1}_a}-x_{u'^j_a}=e^j_an^j_a$ is integral and $x_{B^{j-1}_a}+x_{u'^j_a}=e^j_ah^j_a-x_{B^j_a}$ has valuation $v_{j+1}<0$; $v_j\le-3$. At the root, $P=x_{u^0}+x_{u'^0}$ has $v(P)=v_1$ because $c=P+x_{B^0_a}$ on $F^0_a$ is integral, $x_{u^0}-x_{u'^0}=\gamma$, so $v(x_{u^0})=v(x_{u'^0})=v_1-2=v_0\le-3$.

Fix $z$, $1\le j\le L-1$, $x\in T^j_a\times\{j\}$, and put $\rho=o_{u'^j_a}(x)/o_{B^{j-1}_a}(x)\in\mu_4$. Then $x_{B^{j-1}_a}+\rho x_{u'^j_a}$ is integral for $\rho=-1$, has valuation $v_j+2$ for $\rho=1$, and valuation $v_j+1<0$ for $\rho=\pm i$, since $=(1+\rho)x_{u'^j_a}+e^j_an^j_a$. On $N^j_a\times\{j\}$ only these two pieces cover $x$ and $b_z(x)$ is integral, so $\rho=-1$. On $H^j_a\times\{j\}$ the third piece $B^j_a$ adds a term of valuation $v_j+2<0$, so the two-piece sum must have that same valuation: $\rho=1$. The root is identical, with $u^0,u'^0,P,\gamma$ and third piece $B^0_a$ on $F^0_a$. This is S4291(2), and it needs no [[S2281]].

On $N_0\times0$ it gives $b_z(x)=\gamma s'_{u^0}(x,z)$ for all $z$. Walsh inversion at fixed $x$, with $\varphi$ of full support, gives $\tilde t(x,\cdot)=(\gamma/\sigma_{u^0})\tilde s_{u^0}(x,\cdot)$. A slice of a stabilizer state has flat support, so $F_x$ is a flat or empty. By (S), $|s'_{u^0}(x,z)|=1$, so Parseval on $\mathbb F_2^k$ gives $|F_x|=|\gamma|^2$. Hence $\gamma=0$ or $|\gamma|^2=2^f$ with $f=\dim F_x\le k$, and $\gamma\in\mathbb Z[i]$ gives $\gamma\in\mu_4\varpi^f$. The same holds on $N^j_a\times\{j\}$ with $e^j_an^j_a$ and $B^{j-1}_a$. $\square$

The list $\{0,\dots,k\}$ is sharper than the $\{0,\dots,2k\}$ of [[S2282]](3), and [[S1320]] is not needed.

## 6. S4292-S4295

**S4292.** (S) says $s'_l(x,z)=0$ for $x\notin A_l$ and all $z$; [[S3727]] gives the cylinder. For $x\in A_l$, $\sigma_lr_l(x)=\sum_y\varphi(y)\tilde s_l(x,y)\ne0$ gives a non-empty fibre. $\square$

**S4293.** $\gamma=c(x)=\sum_y\varphi(y)\tilde t(x,y)=\sum_{y\in F_x}\varphi(y)$ holds with no hypothesis. Under (S), $|F_x|=|\gamma|^2$ is in Section 5. If $|F_x|=1$ then $\gamma\in\mu_4$; if $\gamma\in\mu_4$ then $|F_x|=1$. If $\varphi=\mathbf 1_k$ then $\gamma=|F_x|=\gamma^2$, so $\gamma\ne0$ gives $\gamma=1$. $\square$

**S4294.** The proof of S3731 in `attacks/round35-repair/succ-14-note.md` Section 6, with the sign laws taken from S4291(2) (which also give $+$ on $Z_0$ and on $H^j_a$) and the cylinder from S4292. I rechecked it: at $x\in F^0_a\times0$, $\tilde t(x,y)=P\hat s_{u^0}(x,y)+x_{B^0_a}\hat s_{B^0_a}(x,y)$ with $v(P)=v(x_{B^0_a})<0$ and $v(\sigma_l)\ge0$, so a $y$ in exactly one fibre gives a non-integral value. Likewise on $H^j_a\times j$ with $P=x_{B^{j-1}_a}+x_{u'^j_a}$, and on $T^L_a\times L$ directly. Pieces are linked along $u^0,u'^0,B^0_a,u'^1_a,B^1_a,\dots$ on both strands. [[S3728]](i) gives constant fibre size for each piece; (S) gives $\dim U_l=k$, so [[S3728]](ii) gives $v(\sigma_l)=d$ and $|\sigma_l|^2=2^d$. $\square$

**S4295.** The proof of S3732 in the same section. $\gamma\in\mu_4$ gives $|F_x|=1$ (S4293) and $F_x=F_{u^0}(x)$ (S4291(3)), so $d=0$ (S4294), $|\sigma_l|=1$, and $\sigma_l\in\mathbb Z[i]$ gives $\sigma_l\in\mu_4$. Then $\tilde r_l=\sigma_l^{-1}\tilde s_l$ meet the hypotheses of [[S1542]]. $\square$

## 7. Not claimed

- Nothing here derives (S) from regime (a) or (b); Examples K, K2 and K3 show it does not follow. All of S4291(2),(3) and S4292-S4295 are conditional on (S).
- Whether pattern (C) occurs in a lift is open. Whether [[S2281]](2) and [[S2282]](2) hold at $L\le2$ is open: both examples need the equal offsets $\Delta_1=\Delta_3$.
- [[S3733]] at $\varphi=\mathbf 1_k$ without (S) is open: Example K2 uses a functional with zero-sum flats, and I have no counterexample at $\mathbf 1_k$.
