# Round 37 referee batch R24

Cards: S0352, S0353, S0355, S0356, S0358, S0359. All six are reduction cards. Verdicts were written before any History section or referee file was opened. `attacks/dicke-program/` was not opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0352 | Correct | yes | $\chi(D^n_k)\ge c^*_k\binom nk$ by definition (S0301, S0309); Note 1 Cor 2 item 1 (S0303) with $\alpha=k$ gives $\Omega(m^k)$; $k\ge3$ gives the $\epsilon<1$ clause. Note 1 gadget and adders rechecked. |
| S0353 | Correct | yes | Contrapositive of S0313(1): $c^*_k\le c^*_jc^*_{k-j}$, re-derived from the tensor identity for hypergraph products, forces $c^*_j>0$. |
| S0355 | Correct | yes | S0337 plus bipartite restriction (S0320) plus limit (S0309). The private step S0337 is reproved below in six lines from the Pauli projection and two coordinate restrictions. |
| S0356 | Correct | yes | $c^{**}\ge1/4$ by definition, $c^*\ge c^{**}/4$ by Note 6 Thm 4, $c^*_2=2c^*$ by S0301. Direct check along $n=2m$ gives $1/8$. |
| S0358 | Correct | yes | Hypothesis bounds $e_H(T)\le e\le2\log_2M$ for $\mathbf 1_{\Lambda_5}$, the case $e=0$ being trivial; S0357 log form applies. True implication; its hypothesis is false by S0383. |
| S0359 | Correct | yes | Hypothesis gives (E$^\ast_f$) through S0151, then S4211 log clause; also direct from S4170(4) at one decomposition. True implication; its hypothesis is false by S0665. |

## 2. Clauses that stand

No card in this batch is below Minor. Every clause of all six stands.

## 3. `uses` corrections

- S0352, S0353, S0355, S0356, S0358: none. Every listed card is invoked and nothing is missing.
- S0359: none in `uses`. The Description still says "the log clause of S0155", but `uses` already carries S4211; see flags.

## 4. Notes

**S0352.** Step checked: $c^*_k\le\chi(D^n_k)/\binom nk$ for $n\ge k$ is the infimum in S0301, so $\chi(D^n_k)\ge c^*_k(n/k)^k$. Note 1 rechecked: the exponent identity $t-(t\oplus b)-(t\oplus a)+(t\oplus a\oplus b)=-2ab+4abt$; the output of the full adder $(a\oplus c,b\oplus c,a\oplus b\oplus c,\mathrm{MAJ})$ and of the half adder; the count $n-h(n)$ at $n=2,3,4$; erasure; $n=\lfloor m/4\rfloor$ with monotonicity. For $\epsilon<1$, $Cm^3\ge m^{2+\epsilon}$ for large $m$, the threshold depending on $\epsilon$. The card concludes only the exact half of S0023, and says so.

**S0353.** For $1\le j<k$: if $H_1,H_2$ are $j$- and $(k-j)$-uniform on disjoint vertices, $\mathbf 1_{E(H_1*H_2)}=\mathbf 1_{E(H_1)}\otimes\mathbf 1_{E(H_2)}$, so $\chi/|E|$ is submultiplicative and the infima of S0309 give $c^*_k\le c^*_jc^*_{k-j}$. Hence $c^*_k>0$ forces $c^*_j>0$. The second sentence is $k=3$, $j=2$.

**S0355.** Proof of the step taken from S0337, public and self-contained. Let $T$ be optimal for $\psi_{a,b}$ with drop $d$ under $\Pi=(1+\epsilon Q_{u,v})/2$, $u$ the $X$-part, and $p\ne q$ in $\mathrm{supp}\,u_L$. The nonzero $\Pi s$ are stabilizer states and $\Pi\psi_{a,b}$ lies in their span, so $\chi(\Pi\psi_{a,b})\le|T|-d$. At $x$ with $x_p=x_q=0$, $Q\psi_{a,b}(x)$ is a phase times $\psi_{a,b}(x+u)$, whose left weight is $\ge2$, so it vanishes. So restricting $\Pi\psi_{a,b}$ to $x_p=x_q=0$ gives $\frac12\psi_{a-2,b}$. Thus $\gamma(a,b)\ge\gamma(a-2,b)+d$, with $\gamma(0,b):=0$; symmetrically on the right. Put $g(a,b)=\frac c2ab-\frac{ca_0}2(a+b)$. If $\min(a,b)<a_0$ then $g\le0$. For $a,b\ge a_0$, separability gives the recursion with $d\ge cb$ or $d\ge ca$, and $g(a,b)-g(a-2,b)=cb-ca_0$; at $a=2$ use $\gamma(2,b)\ge cb\ge g(2,b)$. Induction on $a+b$ gives $\gamma\ge g$ for all $a,b\ge1$. Then $\chi(D^{2m}_2)\ge\gamma(m,m)$ (Note 6 Prop 3, checked: $\Pi^-_{Z_A}\Pi^-_{Z_B}$ keeps $|x_A|,|x_B|$ odd) and $(\frac c2m^2-ca_0m)/(m(2m-1))\to c/4$, so $c^*_2\ge c/4$.

**S0356.** $\chi(D^{2m}_2)\ge\gamma(m,m)\ge m^2/4$ and $\binom{2m}2=m(2m-1)$ give $c^*_2\ge1/8$ directly, consistent with $c^*_2\le3/16$. Note 6 Thm 4, lower half, checked. The hypothesis, if true, gives $c^{**}=1/4$ by the pairing bound, which is not in the Statement.

**S0358.** Take a rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ with $M\le N$ terms and depth $e$. If $e\ge1$ the hypothesis gives $e\le2\log_2M$; if $e=0$ this is trivial. $e_H(T)\le e$ at every threshold, which is the log hypothesis of S0357. Rechecked through S4170(4): $b_l\in\mathbb Q(i)$ by S4170(2), $T=a_N-1+\lceil\frac52(e+3)\rceil=O(\log n)$, $M\ge N/D_5(\lfloor T\rfloor)$. For $\epsilon<3$, $(n/\log n)^5\gg n^{2+\epsilon}$. Pointer matches: route 04 Conj 3.9a and the sentence after it, route 10 Prop 10.7b. The hypothesis is false if S0383 (proved, unrefereed) stands: $L=3$ gives $M=7$, $e=6>2\log_27$. So the reduction is a true vacuous implication and offers no route.

**S0359.** Route of the card: for a totally deep exchange-stable $t^\ast=\sum_Wb_ls_l$, S0151 gives depth $=e^{\min}(t^\ast)$ and rank-attainment gives $|W|=\chi(t^\ast)$, so (E$^\ast_f$) holds with $f(m)=C\log_2m+C$; S4211's log clause finishes. $C\ge0$ is forced by any stabilizer $t$ ($0\le C$), so $f$ is nondecreasing. Direct check avoiding webs: a basis $B$ attaining $e^{\min}(\mathbf 1_{\Lambda_5})$ is a rank-attaining decomposition of depth $e\le C(1+\log_2N)$, and S4170(4) gives $M\ge N/D_5(\lfloor T\rfloor)$, $T=O(\log n)$. If "integral" means $\mathbb Z[i]$ while $t^\ast$ is only $R$-integral, an odd scalar repairs it, and the direct proof does not meet the point. At $t=0$ the hypothesis has no value; reading it either way only strengthens the hypothesis or excludes $t=0$, and neither affects the conclusion. The hypothesis is false by S0665 (refereed), so the implication is vacuous.

## 5. Flags outside the batch

- S0355 Description: "S0337 is from a private note and unrefereed" is stale; S0337 is `refereed`, and the proof above is public.
- S0359 Description cites the log clause of refuted S0155; it should read S4211, as `uses` already does.
- S0309 Description: "lower bound by averaging ... random $s$-subset" is not the proof in Note 6d and is not a valid argument as written; the inequality is the infimum itself.
- S0358 and S0359 have `assumes` on refuted cards S0171 and S0157: FRONTIER weights should show no live chain through them.
- Route 03 Remark 3.8 and Prop 4.1(3) cite Prop 10.7b, whose hypothesis quantifies over every rank-attaining decomposition, while $e^{\min}$ supplies one; S4170(4) closes this, and S4211 records it.
