# Referee N35 (top old cards): S0047, S0052, S0065, S0101, S0103, S0110, S0122, S0123

Referee: N35, round 36. Date 2026-10-30. Verdicts reached before opening any referee file or any card's History. Evidence sections of the cards were read; S0103 and S0110 carry earlier fixes there, each re-derived below.

All four Wrong verdicts are narrow: one clause or one degenerate range. Every other clause stands, and section 2 lists them.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0047 | Correct | yes | Lemma 2.2 proves every clause: isolation, degree count, closure, monomial separation, cover bound. $h_U(k)$ is defined only in the pointer. |
| S0052 | Wrong | no | Proof assumes $k\ge2$; card drops it. At $k=1$, $n=13$, $T=12$, $e=13$, full-cube phases give $U=\emptyset$ and $\mathrm{cl}_1(\emptyset)=\emptyset$. Everything stands for $k\ge2$. |
| S0065 | Wrong | no | Last clause fails at $k=2$: $D^n_2$ is $\binom n2<n^{2+\epsilon'}$ basis states of dimension $0\le n^{-\epsilon}$. It holds for $k\ge3$. Lemma 2.1 and Cor 2.2 stand. |
| S0101 | Correct | yes | Nakayama over the DVR, Lemma 1.1 depth formula, and Cor 1.3 heredity and embedding all check; $L_{V_W}\cap L_B=L_W$ by independence. |
| S0103 | Wrong | no | Link $\ell(V)\le\min_B\min_X\sum\log_2\mu_B$ is false for all $M$-subsets $X$ as sealed: an explicit $n=3$, $M=3$ span has $\ell\ge1$ and sum $0$. True for nonsingular minors. |
| S0110 | Wrong | no | Clause "$\{q=c\}$ flat iff $q+c$ is a product" is false: $q=x_1x_2$ on $\mathbb F_2^2$ fails both ways; the indicator is $q+c+1$. Clause (ii) also fails at constant $\lambda=1$. |
| S0122 | Correct | yes | Normal forms $(\lvert0^n\rangle,\lvert+^k\rangle\lvert0^{n-k}\rangle)$ and the orthogonal form rederived; ray counts 6, 6, 3, 2 and the overlap criterion all check. |
| S0123 | Correct | yes | Bipartite normal form plus contraction puts Schmidt vectors in $\Sigma(V)$; $r\ge1$ contradicts independence of $B$; counting gives both directions for nonzero $V,V'$. |

## 2. Clauses that stand

**S0052.** For $k\ge2$, every clause: $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$, $M\ge N/D_k(T)$, and Lemma 4.1 with $v\ge2d'/k$. "Sharp, including odd valuations" holds in the sense of note S0052 (attained at $d'\equiv0,1$ mod $k$), not at every $d'$.

**S0065.** Lemma 2.1 for all $k$. Cor 2.2 for all $k$, with $\rho_k=\binom nkF(D^n_k)$ from S0044. Final clause for $k\ge3$ and fixed $\delta<1$, with any $\epsilon'<k\epsilon$ when $1-2/k-\epsilon>0$, and any $\epsilon'<1$ otherwise.

**S0103.** $e^{\min}(V,t)\le a_{\max}(V)\le\ell(V)=\min_{B,X}v(\det E[X,B])$; for every $B$ and every nonsingular $E[X,B]$, $\ell(V)\le\sum_{x\in X}\log_2\mu_B(x)\le M\log_2M$, so $e^{\min}(V,t)\le M\log_2M$; $a_{\max}(V)=\max_te^{\min}(V,t)$; the number of vanishing divisors is $\rho_2(V)$; $e^{\min}(V,\cdot)\equiv0$ iff $\rho_2(V)=M$.

**S0110.** (i) whole. (ii) whole when $\lambda$ is non-constant, i.e. the ratio is not a constant times a real phase. (iii) all but the "iff": $L_V/L_B\cong R/\varpi^2$, the formula for $\Sigma(V)$, the corrected "$\{q=c\}$ is a flat iff $q+c+1$ is a product of two affine functions", and the conclusion ($V$ rigid with $e^{\min}(V,\tau_1\mathbf 1_{\{q=1\}})=2$ unless $q$ or $q+1$ is a product, else $L_S=L_V$). The last sentence, $e^{\min}(V,t)\le2$ in all cases, also stands, including the case $\pm(-1)^\ell$ with $\ell$ affine that (i)-(iii) omit.

## 3. `uses` corrections

- S0047: none.
- S0052: none. Isolation (02 Lemma 2.1) reaches it through S0047's pointer, not S0047's Statement.
- S0065: add S0044, the only card that fixes $\rho_k$. No cycle: S0044 uses S0004, S0040, S0041.
- S0101: none.
- S0103: none.
- S0110: add S0120; the Statement uses "rigid" and `uses` lacks the definition. No cycle.
- S0122: none. 05 Lemma 2.1 has no card, so note S0122 reproves what is used.
- S0123: none. Fattal et al. 2004 is an external standard citation.

## 4. Notes

**S0047.**
- Lemma 2.1: greedy halving leaves at most $(|Z|-1)2^{-a}<1$ survivors.
- Lemma 2.2: $p=p_1p_2$ has degree $\le k+a\le D$, vanishes on $U$ and on $P\setminus\{y\}$, and $p(y)=1$ with $y\in O$, so $\sum_Op=1$.
- Count: $Y=(P\cup U)\cap\Lambda_k\subseteq\mathrm{cl}_k(U)$ makes restriction to $U$ injective on $E_k(U\cup Y)$, and weight-$k$ monomials separate $Y$. Cover: $h_F(k)=D_k(\dim F)$, subadditive.
- $P=\emptyset$ is trivial under any convention for $\log_20$.

**S0052.**
- For $k\ge2$: Lemma 4.1 gives valuation $\ge2/k$ per variable, then $2|R|/k+2(d'-|R|)\ge2d'/k$. The sealed $T$ bound implies the proof's, as $\lceil\log_2N\rceil-1<\log_2N$. Negative $e$, non-integer $e$ (use $\lfloor e\rfloor$) and real $T$ are harmless. High terms have $v\ge e+1$, the left side has $v=e$.
- Counterexample, $k=1$, $n=13$: $x=(i^x-1)/(i-1)$ and $1-x=(i-i^x)/(i-1)$ on one bit, so each $\delta_{e_j}$ expands in the phases $i^{\epsilon\cdot x}$, $\epsilon\in\{0,1\}^{13}$, with coefficients in $(i-1)^{-13}\mathbb Z[i]$. Sum over $j$: an exact decomposition of $\mathbf 1_{\Lambda_1}$ with all pieces of dimension $13$ and $e=13$.
- Take $T=12\ge\log_213+\tfrac12\cdot16\approx11.70$. There is no low piece, so $U=\emptyset$. $\mathrm{cl}_1(\emptyset)=\emptyset$ (take $p=1$), so $\Lambda_1\setminus U\subseteq\mathrm{cl}_1(U)$ fails. The card names no range for $k$, and neither does S0041.
- The ingredient fails too: $d'=1$, $\tau=i^y$, trivial twist, sum $1+i$, $v=1<2=2d'/k$. At $k=1$ only $v\ge d'$ holds, which is where the proof breaks. $k=0$ fails also, but $2d'/k$ already excludes it.
- "Sharp": the pointer has only an aside. Repair: $k$-blocks $(-1)^{y_1\cdots y_k}$ sum to $2^k-2$, so $m$ blocks on $d'=km$ give $v=2m$, and one extra $i^y$ gives $2m+1=\lceil2d'/k\rceil$. Not attained at every $d'$: at $k=5$, $d'=2$ the minimum is $2$, since affine $\lambda$ gives an even number of imaginary values.

**S0065.**
- Lemma 2.1: information-set projection injects $A\cap\Lambda_k$ into the radius-$k$ ball of $\mathbb F_2^d$.
- Cor 2.2: $V\subseteq L^2(\bigcup A_l)$. The route cites only "the paper's rigidity"; with $\rho_k=NF$ the uniform state on $A$ gives $|A\cap\Lambda_k|^2\le2^d\rho_k$ directly.
- Counterexample, $k=2$: the $\binom n2$ states $\delta_x$, $x\in\Lambda_2$, have dimension $0\le n^{-\epsilon}$ and span $D^n_2$ exactly, so $\binom n2<n^{2+\epsilon'}$ terms suffice for every $\epsilon'>0$. At $k=1$, $W_n$ does it with $n$ terms.
- The break: $D(d)\approx d^k$ fails for $d<1$, since $D\ge1$. For $k\ge3$, Cor 2.3 gives $M\ge(1-\delta^2)\binom nk/D(d_{\max})\ge n^{2+\epsilon'}$ for large $n$.

**S0101.**
- $L_S(V)$ is finitely generated and torsion-free over the DVR, so free of rank $M$. Images of $\Sigma(V)$ span $L_S/\varpi L_S$, and $L_S=L_B+\varpi L_S$ gives $L_S=L_B$.
- Lemma 1.1 gives $e(B',t)=e_{L_{B'}}(t)\ge e_{L_S}(t)$ for every basis, with equality for lattice-maximal $B$.
- Heredity: $s\in\Sigma(V_W)\subseteq\Sigma(V)$ lies in $L_B$ with coordinates supported on $W$. The kernel of $L_{V_W}/L_W\to L_V/L_B$ is $(L_{V_W}\cap L_B)/L_W=0$. A submodule is killed by $\varpi^{a_{\max}(V)}$.

**S0103.**
- Counterexample: $n=3$, $A=\{x_3=0\}$, $C=\{x_3=1\}$, $s_1=\mathbf 1_A$, $s_2=i^{x_1}(-1)^{x_2}\mathbf 1_A$, $s_3=\mathbf 1_C$, $B=\{s_1,s_2,s_3\}$, $M=3$.
- For $u=\alpha s_1+\beta s_2+\gamma s_3\in\Sigma(V)$, at most one of $\alpha,\beta$ is nonzero: otherwise $u$ on $A$ has non-constant modulus on $A$, or vanishes at exactly one point, and $3$ points is not a flat. So supports are $A$, $C$ or $\mathbb F_2^3$, $\rho_2(V)=2<3$, and $\ell(V)\ge1$.
- With $X\subset C$, $|X|=3$: $\mu_B\equiv1$ on $X$, sum $0$, so the sealed link says $\ell(V)\le0$. Points off all supports would give $\log_20$.
- Repair: Hadamard needs $\det E[X,B]\ne0$; every basis has such an $X$, and the end $M\log_2M$ is unaffected.
- Other links: Smith form of $E_\Sigma$ gives $a_i(V)$ and the gcd of minors; $v(z)\le2\log_2|z|$ from $N(z)\in2^{v(z)}\mathbb Z$; rank of $E_\Sigma$ mod $\varpi$ is $\rho_2(V)$.

**S0110.**
- Counterexample: $A_1=A_2=\mathbb F_2^2$, $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$, $q=x_1x_2$. $\{q=1\}=\{11\}$ is a flat but $q+1$ has three ones, so it is no product. $\{q=0\}$ has three points, not a flat, yet $q$ is a product. The proof's "$q+c=\mathbf 1_F$" should be $q+c+1$.
- The conclusion quantifies over both $c$, so it survives: some level set is a flat iff $q$ or $q+1$ is a product.
- (ii) as sealed: take $\tau_1=1$, $\tau_2=i(-1)^{x_1x_2}$, so $\lambda\equiv1\ne0$. Then $\mathbf 1_{\{q=0\}}=\tfrac12(s_1-is_2)$ and $L_V/L_B\cong R/\varpi^2$, not $R/\varpi$. The route's "(takes a value $\pm i$)" and normalisation $\tau(x_0)=1$ were dropped; lattices do not change under $s_2\mapsto is_2$, so the clause needs $\lambda$ non-constant.
- Repairs of the proof of (iii): constant modulus gives $a=irb$ with $r$ real; $\mu_4$ entries force $(a-b)/(a+b)\in\mu_4$, so $r=\pm1$. Then $i^{\pm q}$ is Clifford only for affine $q$.
- Omitted case $\pm(-1)^\ell$, $\ell$ affine non-constant: $\tau_1\mathbf 1_{\{\ell=c\}}$ are stabilizer states and generate $L_V$, so $e^{\min}\equiv0$. In the proof of (ii), "$\ell(V)$" should read the length of $L_V/L_B$; the integrality computation gives $L_V=L_B+R\varpi^{-1}(s_2-s_1)$ directly.

**S0122.**
- Frame $Cs=\lvert0^n\rangle$; $Ct$ has flat support $L$ or $a+L$, and diagonal Cliffords and CNOTs give the normal forms. Reading off common Paulis gives $\dim L=k$ in both cases.
- Non-orthogonal: values $(a+b,b,\dots,b)$ on $\mathbb F_2^k$. A third ray needs $(a+b)/b=-1$ and $k\le2$; $\pm i$ fails since imaginary values must lie on an affine set, and $a+b=0$ has support of size $2^k-1$, a non-flat for $k\ge2$.
- Orthogonal: support size $1+2^k$ is a power of two only at $k=0$.
- Criterion: non-orthogonal has overlap $2^{-k/2}$, so overlap $\le2^{-3/2}$ means $k\ge3$; orthogonal with $k\ge1$ is exactly not a Pauli pair. Rays in the $\mathbb C$-span are $\mathbb Q(i)$-rational, so the two spans agree.

**S0123.**
- If: $w=\sum_j\alpha_j\otimes\beta_j$ with $\alpha_j$ pairwise orthogonal stabilizer states; contraction with $\beta_j$ puts $\alpha_j$ in $V$, so in $B$. For $r\ge1$, $\mathrm{span}(\alpha_1,\alpha_2)$ has a third ray, a combination of two elements of $B$, against independence.
- So $r=0$, and $\Sigma(V\otimes V')$ is the set of products, of size $\dim V\dim V'$.
- Only if: $M+1$ rays in $V$ give $(M+1)M'>MM'$ distinct product rays when $V'\ne0$. Read $V,V'\ne0$: if $V'=0$ the product is trivially rigid.

## 5. Flags outside the batch

- S0041 sets no range for $k$. Any user applying S0052 at $k=1$ or the last clause of S0065 at $k\le2$ needs checking; not chased.
- `attacks/round25-exchange/01-basis-exchange.md` Prop 2.1(2) has the same unrestricted $X$ as S0103; Prop 3.1(4) correctly restricts to nonsingular minors.
- `attacks/round25-exchange/01-basis-exchange.md` Prop 5.1 repeats the $q+c$ erratum. Cards quoting S0110(ii) should read $\lambda$ as non-constant.
- S0044: reading $F(D^n_k)=\rho_k\binom nk^{-1}$ as a definition makes $\rho_k$ depend on $n$. I found no card for the constant version in "the paper's rigidity".
- Round 24, 05 Lemma 2.1 (overlap normal form) is cited by S0121, S0122 and S0142 without a card of its own.
