# Referee R26

Date 2026-10-31. Batch: S1160, S1706, S1942, S1943, S2526, S2527. Each card judged from its sealed Statement and proof pointer, before reading its History. No referee file or author report was opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1160 | Minor | yes | Identity, rank comparison and small cases all check by hand. The value $\chi(W_7)=4$ rests on S0030, which is only in `related`, not in `uses`. |
| S1706 | Correct | yes | Smolensky, S1705 and S1420 plus projection monotonicity give $2^{c\sqrt m}$ for any $c<c_0/(\sqrt8C)$. Each cited card says what is claimed. |
| S1942 | Correct | yes | Lexicographic orientation partitions $U$ into at most $r\sum m_l$ flats. The symplectic example, $K$, $n$, graph, eigenvalues, $\beta$ bound, partner and columns all checked directly. |
| S1943 | Correct | yes | (a) ANF monomials are subcubes; (b) Razborov products plus $\mathbf 1_U=e_2(z)$ mod 2; (c) follows from S1941(iii), S1940(ii) and (a). |
| S2526 | Minor | yes | Both bounds hold. The proof omits monotonicity of the bound in $L_\mu$; repaired in Notes. Needs $\deg0=-\infty$ as in S1700's Description. S2300 is missing from `uses`. |
| S2527 | Minor | yes | Corollary 3.6 gives the mass bound, S1700 the degree bound. Negative right side at tiny density needs $\deg0=-\infty$. S2301 is missing from `uses`. |

## Clauses that stand

No card in this batch is Gap, Overclaimed, Wrong or Unverifiable.

## `uses` corrections

- S1160: add S0030 (it gives $\chi(W_7)=4$). Nothing listed is unused.
- S1706: none. Keep S1423 out of `uses`: it is an open question, quoted only for the pair $(\epsilon_0,c_0)$, and Smolensky is in `proofs`.
- S1942: add S0821, whose part (ii) is $\rho_2\le\chi_R$. S0820's Description quotes it, so this is bookkeeping.
- S1943: add S0821 for the same reason: (c) needs $\rho_2\le K(1+\Delta/4)$, and S1941(iii) bounds only $\chi_R$.
- S2526: add S2300, whose part (1) is the bound $\Lambda_S(v)^2\le d\|v\|^2$ used for each $v_j$.
- S2527: add S2301, whose part (3) is Corollary 3.6.

## Notes

### S1160

$\sigma_2(x)=\binom{|x|}2$ mod 2 and $\binom{2m}2\equiv m$ mod 2, so on $E$ the first term is $\mathbf 1_Q$ with $Q=\{|x|\equiv2\bmod4\}$. $R_n=\mathbf 1_Q-\mathbf 1_{\Lambda_2}$ and $\chi(\mathbf 1_Q)\le2$ give both directions by subadditivity. Route Prop 3.2 states one direction; the other is the same line, and is in the Description.
Small cases: $R_n=0$ for $n\le5$; $R_6=\delta_{1^6}$; $R_7=\mathbf 1_{\Lambda_6}=X^{\otimes7}\mathbf 1_{\Lambda_1}$, as weight 10 needs $n\ge10$. $\chi(W_7)=\lceil7/2\rceil=4$ by S0030 (Lean), so $2+4=6$. At $n=2$, $Q=\{11\}$ and the bound is true but not sharp.
Minor is literal: "relying only on cards in `uses`" fails for S0030. The mathematics needs no repair.

### S1706

$c_0\sqrt n\le\deg_{\epsilon_0}(t)\le\lceil\log_2(\chi_R/\epsilon_0)\rceil\le C\log_2(n\chi(t))+\log_2(1/\epsilon_0)+1$, using S1705 ($\epsilon_0<\frac12$) and the hypothesis. Then $\chi(t^{(n)}_{3,0})\ge2^{(c_0\sqrt n-O(1))/C}/n$.
S1420's chain gives $\chi(t^{(n)}_{3,0})\le\max_j\chi(t^{(n)}_{3,j})\le\chi(T^{\otimes8(n+2)})$. Take $n=\lfloor m/8\rfloor-2$ and project $m-8(n+2)$ qubits on $\langle0|$.
I checked Smolensky for the specific target $t_{3,0}$: pad two bits to get $t_{3,1},t_{3,2}$ at error $\le4\epsilon$ each, form $\omega^{|x|}$ over $\mathbb F_4$ at error $\le12\epsilon$, then the usual dimension count. So a fixed pair exists.
"In particular S0023" covers its exact sentence only; the approximate variant in that card is not implied, and the card does not need it.

### S1942

$O_l=\{x\in A_l:\lambda(\text{partner})>_{\rm lex}\lambda_l\}$ partitions $U$ because each $x\in U$ is on exactly two adjacent pieces with distinct labels. $\{v>c\}$ is a disjoint union of at most $r$ flats; preimages under $\phi_{l,j}$ are flats or empty.
Example: $x\wedge a=x\wedge b$ with $x\ne0$ iff $a+b\in\{0,x\}$. So $(x,x\wedge a)$ lies on exactly $A_a$ and $A_{a+x}$, with $a+x\ne0$ and $Z(x,a+x)=1$.
$a\sim b$ iff $Z(a,b)=1$ (take $x=a+b$). With $M=((-1)^{Z(a,b)})_{a,b\ne0}$: $M\mathbf 1=-\mathbf 1$ and $M^2=qI-J$, $q=2^{2m}$, so the adjacency matrix $(J-M)/2$ has eigenvalues $2^{2m-1},\pm2^{m-1}$. Maxcut $\le K(2^{2m-1}+2^{m-1})/4$ gives the sealed $\beta$ bound; $m=1$ is the triangle, $m=2$ gives $22.5\le24$.
Columns: for $x\ne0$, $\{x\wedge a:Z(x,a)=1\}$ is the image of an affine hyperplane under a linear map, so a flat. There are $K$ nonzero $x$, and $Z(0,a)=0$ excludes $x=0$. $|U|=K2^{2m-2}$ agrees with $2|U|=K2^{2m-1}$. $m=1$ checked in full by hand.

### S1943

(a) $\sum_{j\le d}\binom nj\le\sum_{j\le d}\binom djn^j=(n+1)^d$.
(b) The product is exact on the flat and wrong off it with probability $2^{-t}$; average over $\mu$ and union bound. For $\mathbf 1_U$, fix each $\tilde z_l$ with $\mu$-error $\le\epsilon/K$ separately; $e_2(\tilde z)$ has degree $\le2t$ and is exact off the union of the error sets.
Range: the sealed "$\epsilon>0$" allows $\epsilon\ge2r$, where the degree bound is negative; there the zero polynomial works, so read $\deg0=-\infty$. This range is vacuous, so I did not lower the verdict.
(c) $P(n)K<\rho_2\le K(1+\Delta/4)$ gives $\Delta=n^{\omega(1)}$, and $\Delta\le K-1$ gives $K$. $\rho_2>P(n)$ as $K\ge1$. $(n+1)^{\deg}\ge\rho_2>P(n)K$ gives the degree clause.

### S2526

First bound: S2521 applied to $f=\sum_jv_j$ (route derives $-3$, card seals $-2$, weaker). S2521 is refereed; its source S2520 is refuted and superseded, and S2521 now rests on S3814, which I did not recheck.
Second bound: $|\langle v_j,v_{j'}\rangle|=|\langle v_j,P_jP_{j'}v_{j'}\rangle|\le(2k)^{-1}\|v_j\|\|v_{j'}\|$, $\sum_{j<j'}x_jx_{j'}\le\frac{C-1}2\sum x_j^2$, $C\le k$ give $\|f\|^2\ge\frac12\sum\|v_j\|^2$. The code bases give a decomposition with $L_0:=2^{-n/2}\sum|c|\le L_b:=\sqrt{2\delta\sum d_j}$.
Repair: let $G$ be the bound of S1700. If $L_0^2\le\epsilon$ then $\delta\le\epsilon$ and $p=0$ works. Otherwise $101L_0/\epsilon>1$, $G$ increases on $[L_0,\infty)$, and $\deg_\epsilon f\le G(L_0)\le G(L_b)$.
Without $\deg0=-\infty$ the card fails: $f=\delta_0$, $n=20$, $k=C=d_1=1$, $\epsilon=\frac14$ gives $G(L_b)\approx-1.53$. S1700's Description fixes that reading, so this is not a counterexample.
"In particular": $L_\mu$ is not defined on this card; it holds both for S1700's minimum and for the given decomposition.

### S2527

$c_i=\alpha_i2^{(n-\kappa_i)/2}$ gives $L_\mu=2^{-n/2}\sum|c_i|$, so $L_\mu(f)=2^{-n/2}\Lambda_S(f)$. Corollary 3.6 (read in the PDF) gives $\Lambda_S(f)^2\le2^{12\sqrt{k\log_2(2k)}}\|f\|^2$ for an unnormalised vector, and $\|f\|^2=2^n\delta$. I rechecked S2301(3)'s estimate: $k\le8L$ by $2^k-1$; for $k>8L$ with $r=\lceil\sqrt{k/(2L)}\rceil$ the exponent is below $4\sqrt2\sqrt{kL}+1$.
Degree clause: the infimum is attained (finitely many stabilizer rays), so S1700 applies directly.
Convention: $f=\delta_0$, $n=20$, $k=1$, $L_\mu(f)=2^{-10}$, $\epsilon=\frac14$ gives right side $\approx-2.66$. With $\deg0=0$ this would be false; with S1700's $\deg0=-\infty$ it holds, as $p=0$ is an $\epsilon$-approximant. The sealed text is silent, so a user needs that reading. Route 12 does not mention it.

## Flags outside the batch

- S1700 and every card that seals its bound as $\deg_\epsilon(f)\le\dots$: the bound is negative for $L_\mu<\epsilon/(101\sqrt2)$. Only S1700's Description states $\deg0=-\infty$.
- Route 05 Prop 1.1 says "$\deg_\epsilon f=0$" in the small-mass case, which conflicts with S1700's reading.
- `attacks/round30-structure/17-exact-2-covers.md` still says "in progress", with sections F and G "(to fill)" and a reference to an absent E3, though S1942 and S1943 cite it.
