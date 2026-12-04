# auto-S45540-doubling

Agent D, run 33, opened 2026-12-03. Reserved ids S45780-S45819, above PR 174's block S45740-S45779 (PR 173 holds S45700-S45739).

## Card and method

- **Card.** S45540 (Conj NW): there are $\gamma<1/2$ and, for every $K$, a constant $C_K$ with $N_w(n)\le C_K^w2^{\gamma wn}$ for $w\le Kn$. Here $N_w(n)$ counts the 3-balanced $w$-sets, that is, the codewords of weight $w$ in $\mathrm{RM}(3,n)^\perp$.
- **Method (refutation, then the corrected form).**
  - Doubling: if $S$ is 2-balanced and $S\cap(S+t)=\emptyset$, then $S\cup(S+t)$ is 3-balanced, because $D_tf$ has degree $\le2$ for every cubic $f$.
  - A Fourier count shows there are about $2^{nw-\binom n{\le2}}/w!$ 2-balanced $w$-sets once $w\ge5n+5$.
  - So $N_{2w}(n)\ge2^{(1/2)(1-1/K)\cdot2wn-o(wn)}$ at $2w=Kn$. Since NW fixes $\gamma$ before $K$, it is false.
  - The moment reduction S45544 needs $\gamma<1/2$ only at the one $K=3/\epsilon^2$ fixed by $\epsilon$. A corrected conjecture with $\gamma_K<1/2$ for each $K$ still implies RCF1 (S45543).
- **Then.** Upper bounds for the corrected form: is $\gamma_K=1/2-\Theta(1/K)$?

## Log

- Run 33: claim opened. README first.
- Run 33: proofs in sections 01 and 02. Cards S45780 (doubling count, proved), S45781 (NW is false, proved), S45782 (NW_K, stated), S45783 (NW_K implies RCF1, proved).
- Run 33: referee 03 (`referees.md#03-referee-s45780-s45781-s45783`): Correct on all three, with four minor fixes outside the Statements, all applied. S45780, S45781 and S45783 refereed. S45540 set `refuted`.
- Open after this round: NW_K itself, that is, an upper bound $N_w(n)\le C_K^w2^{\gamma_Kwn}$ with $\gamma_K<1/2$ at $w\le Kn$. Reserved ids S45784-S45819 unused, released.

# 01-doubling

## 01 Doubling: many 3-balanced sets of linear size, and NW is false

**Notation.**
- $\mathrm{ev}_r(x)\in\mathbb F_2^{D_r}$ is the vector of the monomials $x_A$, $|A|\le r$, at $x\in\mathbb F_2^n$, with $D_r=\binom n{\le r}$. So $D_2=1+n+\binom n2$.
- A set $S\subseteq\mathbb F_2^n$ is *$r$-balanced* if $\sum_{x\in S}\mathrm{ev}_r(x)=0$, that is, $\sum_{x\in S}f(x)=0$ for every $f$ of degree $\le r$.
- $N_w(n)$ counts the 3-balanced $w$-sets, as in S45540, and $N^{(2)}_w(n)$ counts the 2-balanced $w$-sets.
- $B(f)=\sum_{x\in\mathbb F_2^n}(-1)^{f(x)}$, and $T_m$ is the number of $m$-tuples $(x_1,\dots,x_m)\in(\mathbb F_2^n)^m$ with $\sum_j\mathrm{ev}_2(x_j)=0$.

**Lemma A (tuples).**
- (i) $T_m=2^{-D_2}\sum_{f\in\mathrm{RM}(2,n)}B(f)^m$.
- (ii) If $m$ is even, then $T_m\ge2^{1+nm-D_2}$.
- (iii) If $m\ge5n+3$, then $T_m\le3\cdot2^{nm-D_2}$.

*Proof.*
- (i) The monomials of degree $\le2$ are a basis of $\mathrm{RM}(2,n)$, so $c\mapsto f_c=c\cdot\mathrm{ev}_2$ is a bijection $\mathbb F_2^{D_2}\to\mathrm{RM}(2,n)$. Then $1[\sum_j\mathrm{ev}_2(x_j)=0]=2^{-D_2}\sum_c(-1)^{c\cdot\sum_j\mathrm{ev}_2(x_j)}=2^{-D_2}\sum_f\prod_j(-1)^{f(x_j)}$. Sum over all tuples.
- (ii) For even $m$ every term is $\ge0$. The two constants $f=0,1$ give $2\cdot2^{nm}$.
- (iii) Write $\beta_f(x,y)=f(x+y)+f(x)+f(y)+f(0)$, an alternating bilinear form, of rank $2h$.
  - By Dickson's theorem, $|B(f)|\in\{0,2^{n-h}\}$. If $h=0$, then $f$ is affine, and $B(f)=0$ unless $f$ is constant.
  - $\beta_f$ fixes the quadratic part of $f$, so at most $2^{n+1}$ functions $f$ share one form.
  - A matrix of rank $r$ is $UV^{\mathsf T}$ with $U,V\in\mathbb F_2^{n\times r}$, so there are at most $2^{2nr}$ of them.
  - Hence at most $2^{n+1+4hn}$ functions $f$ have rank $2h$.
  - For $m\ge5n+3$ the ratio $2^{4n-m}$ is at most $1/2$, and
    $$\sum_{f\ \text{nonconstant}}|B(f)|^m\le\sum_{h\ge1}2^{n+1+4hn}2^{(n-h)m}=2^{nm}\,2^{n+1}\sum_{h\ge1}2^{h(4n-m)}\le2^{nm}\,2^{5n+2-m}\le2^{nm-1}.$$
  - With the constants, $|T_m|\le2^{-D_2}(2+\tfrac12)2^{nm}$. $\square$

**Lemma B (2-balanced sets).** Let $w$ be even with $5n+5\le w\le2^{n/2-1}$. Then $N^{(2)}_w(n)\ge2^{nw-D_2}/w!$.

*Proof.*
- If $x_i=x_j$ for some $i<j$, the tuple is balanced exactly when it is balanced with entries $i$ and $j$ removed. So $2^nT_{w-2}$ balanced tuples have $x_i=x_j$.
- By (iii), with $w-2\ge5n+3$, this count is at most $3\cdot2^{nw-n-D_2}$.
- By (ii) and $\binom w2\le w^2/2\le2^{n}/8$, the balanced tuples with distinct entries number at least
  $$2^{nw-D_2}\bigl(2-\tfrac32w^2\,2^{-n}\bigr)\ \ge\ 2^{nw-D_2}.$$
- Each such tuple lists a 2-balanced $w$-set, and each set arises from exactly $w!$ tuples. $\square$

**Lemma C (doubling).** Let $S$ be 2-balanced, and $t\notin S+S=\{x+y:x,y\in S\}$. Then $S\cap(S+t)=\emptyset$, and $S\cup(S+t)$ is 3-balanced.

*Proof.*
- If $x+t=y$ with $x,y\in S$, then $t=x+y\in S+S$. So the union is disjoint.
- For $f$ of degree $\le3$, $\sum_{z\in S\cup(S+t)}f(z)=\sum_{x\in S}D_tf(x)$ with $D_tf(x)=f(x+t)+f(x)$.
- Here $D_tf$ has degree $\le2$: for a monomial, $\prod_{i\in A}(x_i+t_i)-\prod_{i\in A}x_i$ has degree $<|A|$. So the sum is $0$. $\square$

**Theorem 1.** Let $w$ be even with $5n+5\le w\le2^{n/2-1}$. Then
$$N_{2w}(n)\ \ge\ \frac{2^{\,nw-n(n-1)/2-2}}{w!\cdot2w\cdot2^{w}}.$$

*Proof.*
- **Pairs.** Take a 2-balanced $w$-set $S$ (Lemma B) and $t\notin S+S$. Since $|S+S|\le w^2\le2^{n-2}$, there are at least $2^{n-1}$ choices of $t$. So there are at least $N^{(2)}_w(n)\,2^{n-1}$ pairs $(S,t)$.
- **Images.** By Lemma C, each pair gives the 3-balanced $2w$-set $T=S\cup(S+t)$.
- **Fibres.** Let $G_T=\{u:T+u=T\}$, a subgroup. Then $t\in G_T$, and $T$ is a union of cosets of $G_T$, so $|G_T|\le|T|=2w$. Given $t$, the pairs $\{x,x+t\}$ partition $T$, and $S$ holds exactly one point of each pair. So $S$ has at most $2^w$ choices, and each $T$ comes from at most $2w\cdot2^w$ pairs.
- **Count.** $N_{2w}(n)\ge N^{(2)}_w(n)\,2^{n-1}/(2w\,2^w)\ge2^{nw-D_2+n-1}/(w!\,2w\,2^w)$. Use $-D_2+n-1=-n(n-1)/2-2$. $\square$

**Corollary 2 (NW is false).** For every $\gamma<1/2$, every integer $K\ge12$ with $K>1/(1-2\gamma)$, and every $C\ge1$, every large $n$ has an even $W\le Kn$ with $N_W(n)>C^W2^{\gamma Wn}$. So S45540 fails: its $\gamma$ is chosen before $K$, and no single $\gamma<1/2$ serves every $K$.

*Proof.*
- **Choice of $W$.** For large $n$ put $w=2\lfloor Kn/4\rfloor$ and $W=2w$. Then $Kn-4\le W\le Kn$, $w\ge6n-2\ge5n+5$ (for $n\ge7$) and $w\le2^{n/2-1}$, so Theorem 1 applies.
- **Lower bound.** With $\log_2w!\le w\log_2w$ and $w+\log_2(2w)+2\le W$, Theorem 1 gives
  $$\log_2N_W(n)\ \ge\ \tfrac12nW-\tfrac12n^2-W\log_2W.$$
- **Comparison.** Divide by $Wn$. The left side is at least $\tfrac12-\tfrac{n}{2W}-\tfrac{\log_2W}{n}$, which tends to $\tfrac12-\tfrac1{2K}$, since $n/W\le n/(Kn-4)$. The bound $W\log_2C+\gamma Wn$ divided by $Wn$ tends to $\gamma$.
- Since $\tfrac12-\tfrac1{2K}>\gamma$, the count exceeds $C^W2^{\gamma Wn}$ for all large $n$. $\square$

**Remarks.**
- **What survives.** Corollary 2 says only that $\gamma$ must depend on $K$. For each fixed integer $K\ge12$ it gives $\gamma_K\ge\tfrac12-\tfrac1{2K}$. It does not touch the weaker form, in which every $K$ has its own $\gamma_K<1/2$.
- **The weaker form suffices for RCF1.** The reduction S45544 uses NW at the one value $K=3/\epsilon^2$ fixed by $\epsilon$ (section 02).
- **The threshold $1/2$.** Exponent $1/2$ per point is what pairs $\{x,x+t\}$ with free $x$ cost. Doubling pays only for 2-balancing the $w$ base points, $D_2\approx n^2/2$ bits, which is the $1/(2K)$ loss.
- **Not checked.** Whether $\gamma_K=\tfrac12-\Theta(1/K)$. That would need an upper bound on $N_w(n)$ at $w\le Kn$, the open part of NW.

# 02-nwk-implies-rcf1

## 02 The corrected form NW_K still implies RCF1

**NW_K** (card S45782). For every $K\ge1$ there are $\gamma_K<1/2$ and $C_K\ge1$ with $N_w(n)\le C_K^w2^{\gamma_Kwn}$ for all $n\ge1$ and all $1\le w\le Kn$.

NW (S45540) is the case where $\gamma_K$ does not depend on $K$, so NW implies NW_K. By Corollary 2, any admissible $\gamma_K$ is at least $\tfrac12-\tfrac1{2K}$ for integer $K\ge12$.

**Theorem 3.** NW_K implies RCF1 (S45543).

*Proof.* Run the proof of S45544 (`attacks/auto-S45540-dual-reed-muller-low-weight/README.md#01-reduction`) unchanged, with one $K$ per $\epsilon$. Its Steps 0–2 and the encoding in Step 3 do not use NW. NW enters in two places, each at the single value $K=3/\epsilon^2$.
- **End of Step 3.** For $d>\epsilon n$ and $2t\le Kd$, every even $w\le2t$ has $w\le Kd$. So NW_K at dimension $d$ gives $N_w(d)\le C_K^w2^{\gamma_Kwd}$. The $w$-th term $N_w(d)(2t)^{w/2}2^{-dw/2}$ is then at most $q^w$ with $q=C_K\sqrt{2t}\,2^{-(1/2-\gamma_K)d}$.
- **Step 4.** With $t=\lceil n/\epsilon\rceil$, $K=3/\epsilon^2$ and $d>\epsilon n$, we get $q\le C_K\sqrt{3n/\epsilon}\,2^{-(1/2-\gamma_K)\epsilon n}$. This is at most $1/2$ for large $n$, because $\gamma_K<1/2$ and $C_K$ are constants once $\epsilon$ is fixed.
- The rest of Step 4 (Markov, union bound over $2^{n^2/2+O(n)}$ stabilizer states, Step 1 for $d\le\epsilon n$) is unchanged and gives $F(u_p)\le2^{-(1-2\epsilon)n}$ with probability $1-2^{-3n^2/2+O(n\log n)}$. $\square$

**Remark.** NW_K at the weights $w\le Kn$ with $K=3/\epsilon^2$ costs nothing against Corollary 2, which forces only $\gamma_K\ge\tfrac12-\tfrac{\epsilon^2}6$. The route to RCF1 stays open, but its bridge must be NW_K, not NW.
