# Route 03: heterogeneous patterns at $n=7,8,9$, and a reduction theorem

Pure math, no computation (brief `00-brief.md`). Conventions of `README.md`: a pattern is realised at size $n$ if $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ with stabilizer maps $F_j$ and savings $d_j=n-m_j\ge1$. Its weight is $W=\sum_jw(d_j)$ with $w(d)=3^{-d/4}$, and it is *winning* (beats QPG) iff $W<1$. I write patterns either by savings $d\{\dots\}$ or by input sizes $m\{\dots\}$.

Weights: $w(1..9)=0.7598,\ 0.5774,\ 0.4387,\ 0.3333,\ 0.2533,\ 0.1925,\ 0.1462,\ 0.1111,\ 0.0844$. Note that $w(2)=3^{-1/2}$ and $3w(6)=3^{-1/2}$ exactly.

Plan: (1) turn the complement bound into a structural *descent*; (2) redo $n=6$; (3) enumerate $n=7$; (4) $n=8,9$; (5) a general theorem on which patterns can win; (6) cat inputs; (7) the most plausible survivor and how one might build it.

## 2026-09-19, entry 1: the Descent Lemma (Proved)

**Lemma D (descent).** Suppose $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ with $n\ge3$, and let term $j_0$ be fixed by a non-exceptional signed Pauli $\sigma Q$. In the sense of Lemma 3.2, $Q\ne Z^{\otimes n}$ and $Q$ is not full weight with exactly one $X/Y$ site. This holds automatically if the term is fixed by a 2-dimensional group (Theorem 3.3), in particular if $m_{j_0}\le n-2$. Then there are stabilizer maps $G_j$ with
$$T^{\otimes(n-2)}=\sum_{j\ne j_0}G_j\big(T^{\otimes m_j}\big).$$
So the pattern with term $j_0$ deleted and every saving lowered by $2$ is realised at $n-2$, with the **same inputs**.

*Proof.* $\Pi_{-\sigma Q}$ kills term $j_0$, so $\Pi_{-\sigma Q}T^{\otimes n}=\sum_{j\ne j_0}\Pi_{-\sigma Q}F_j(T^{\otimes m_j})$. The proof of Lemma 3.2 (with Lemma R of route 20 and the $XX$-contraction 3.1) gives, for every non-exceptional $\sigma Q$, a stabilizer map $H$ and a Clifford $C$ with $H\,\Pi_{-\sigma Q}T^{\otimes n}=c\,C\,T^{\otimes(n-2)}$, $c\ne0$. The three cases are: weight $\le n-1$, where $H=\bra\Phi_{jk}V_k$ (Lemma R); at least two $X/Y$ sites, where $H=\bra{00}_{jk}$ and $C=e^{i\sigma\pi Q_r/4}$ up to local $K$; and $Z^A$, where $H$ is the cat gluing. Pauli projectors are stabilizer maps, and compositions of stabilizer maps are stabilizer maps (the Choi state of a composition is a contraction of stabilizer Choi states). Put $G_j=c^{-1}C^\dagger H\Pi_{-\sigma Q}F_j$. $\square$

Cor 3.4 is the rank shadow of this: $\sum_{j\ne j_0}\chi(m_j)\ge\chi(n-2)$. The structural form can be iterated, and it transports unit counts ($\nu$) and every other invariant of the input multiset.

**Lemma D1 (weight-1 descent, Proved).** If term $j_0$ is fixed by a weight-1 signed Pauli, the remaining terms realise $T^{\otimes(n-1)}$ (with the same inputs). *Proof.* $\Pi T^{\otimes n}=\ket p\otimes T^{\otimes(n-1)}$; contract with $\bra p$. $\square$

**Units.** A stabilizer map from 1 qubit has image $E(T)=a+\omega\mu Pa$ or a ray. These are exactly the units of round 13, so a term with $m_j\le1$ is a unit.

**Corollary E ($\nu(T^{\otimes2})=2$ and $\nu(T^{\otimes4})=3$ by hand, Proved).**
- $n=2$. $T^{\otimes2}=v_0+\omega v_1$ with $v_0=\ket{00}+i\ket{11}$ and $v_1=\ket{01}+\ket{10}$. By the Galois span lemma 2.1, any 2-term decomposition spans $W=\mathrm{span}(v_0,v_1)$. A vector $\alpha v_0+\beta v_1$ with $\alpha\beta\ne0$ has amplitudes $(\alpha,\beta,\beta,i\alpha)$ on full support $\mathbb F_2^2$. The stabilizer test requires $f(11)f(00)=\pm f(01)f(10)$, i.e. $i=\pm(\beta/\alpha)^2$ with $\beta/\alpha\in\{\pm1,\pm i\}$, which is impossible. So the optimal decomposition is unique, $\{v_0,v_1\}$. And $v_1\not\propto Pv_0$ for every Pauli $P$: the relative phase of the two support points of $Pv_0$ is $\pm i$, while for $v_1$ it is $1$. So $T^{\otimes2}$ is not one unit.
- $n=4$. $T^{\otimes4}=u_1+u_2$ (units, $m=1\le2$) descends by Lemma D to $T^{\otimes2}=$ one unit, which is false. With $\nu(T^{\otimes4})\le\chi(3)=3$ this gives $\nu(T^{\otimes4})=3$, re-proving round 13's computer result by hand.
- In general $\nu(n)\ge\nu(n-2)+1$ (hand). This gives $\nu(6)\ge4$; the computer value $\nu(6)\ge5$ is stronger.

## 2026-09-19, entry 2: $n=6$ redone. Three of the four survivors die (Proved)

- $d\{4,5,5\}=m\{2,1,1\}$: delete the $m=2$ term. Lemma D gives $T^{\otimes4}=$ two units, contradicting $\nu(4)=3$. **Killed.**
- $d\{3,5,5\}=m\{3,1,1\}$: delete the $m=3$ term ($3\le n-2$). This gives $T^{\otimes4}=$ two units. **Killed.**
- $d\{4,4,5\}=m\{2,2,1\}$: delete one $m=2$ term. This gives $T^{\otimes4}=F(T^{\otimes2})+$ unit. Delete $F(T^{\otimes2})$ again ($2\le4-2$): $T^{\otimes2}=$ one unit, which is false. **Killed.**
- $d\{4,5,6,6\}=m\{2,1,0,0\}$: the descendants are
  - $T^{\otimes4}=$ unit $+2$ rays (delete $m=2$);
  - $T^{\otimes4}=F(T^{\otimes2})+2$ rays (delete the unit);
  - $T^{\otimes4}=F(T^{\otimes2})+$ unit $+$ ray (delete a ray).

  All pass counting, $\nu$ and Lemma D. The first is a rank-4 (optimal) decomposition of $T^{\otimes4}$ with a non-degenerate pair whose coefficient ratio is an **odd** power of $\omega$. **Still open.** Reduction (Proved): the pair's agreement group $G$ ($\dim3$) contains no weight-1 element, and every element of it must lie in the rank-2 classes of round 10: $ZZ$, $-XX$ (and $K$-images), $\pm X^{\otimes4}$, $Z^{\otimes4}$. Example of such a $G$: $\langle Z_1Z_2,Z_3Z_4,X^{\otimes4}\rangle$. So no hand kill yet. **It is decided by a lookup in the 449 optimal decompositions of $T^{\otimes4}$**: is there a Pauli-related pair of terms with odd-$\omega$ coefficient ratio? Supp-2 pairs like $\ket{0000}-\ket{1111}$, $\ket{0011}+\ket{1100}$ do occur, but by the amplitude pattern their ratio is $i$, which is even.

So at $n=6$ the only survivor is $d\{4,5,6,6\}$ ($\alpha\approx0.385$).

## 2026-09-19, entry 3: Reduction Theorem. Winning patterns reduce to irreducible ones with all savings $\ge4$ (Proved)

**Observation (winning descent).** Delete term $j$ by Lemma D. The descendant at $n-2$ has weight $\sqrt3\,(W-w_j)$. So it is **again winning** iff $W-w_j<3^{-1/2}=0.5774$. If $W<1$ and $d_j\le3$, then $w_j\ge0.4387$ and $W-w_j<0.5613$, so the descendant is winning. Every descendant saving is still $\ge1$, since a term of weight $\ge1$ would contradict $\sqrt3(W-w_j)<1$.

**The $d=1$ terms.** Let $F(T^{\otimes(n-1)})$ be a term of a winning pattern. The rest has weight $<1-w(1)=0.2402$.
- If the term has $\ge2$ independent stabilizers, or one non-exceptional stabilizer, then Lemma D applies. The descendant has weight $<\sqrt3\cdot0.2402=0.416$, so it is winning.
- **Exceptional check $\pm Z^{\otimes n}$.** Then $\Pi_{\mp Z^{\otimes n}}T^{\otimes n}\in\{\mathrm{cat}_n,\omega D_n\}$ is the image of the rest, so $\mathrm{cat}_n$ (or $D_n$) $=\sum_{i}G_i(T^{\otimes m_i})$. Glue: $\bra{\mathrm{cat}_2}(T\otimes\mathrm{cat}_n)=T^{\otimes(n-1)}$, and $\bra{\mathrm{cat}_2}(T\otimes D_n)=\bar\omega T^{\otimes(n-1)}$. I checked the second by hand: on $y$ with $\lvert y\rvert$ odd the amplitude is $i^{(\lvert y\rvert-1)/2}=\bar\omega\omega^{\lvert y\rvert}$, and with $\lvert y\rvert$ even it is $-i\omega\,i^{\lvert y\rvert/2}=\bar\omega\omega^{\lvert y\rvert}$. So $T^{\otimes(n-1)}=\sum_iH_i(T^{\otimes(m_i+1)})$ with savings $d_i-2$ and weight $<0.416$. Winning.
- **Exceptional check full weight with one $X$ site** (up to the local $K$). Peel the $X$ site with $\bra\pm$ (Lemma 2.2) to get $\mathrm{cat}_{n-1}$ or $D_{n-1}$ as an image of the rest. Then glue to get $T^{\otimes(n-2)}=\sum_iH_i(T^{\otimes(m_i+1)})$, with savings $d_i-3$ and weight $<3^{3/4}\cdot0.2402=0.548$. Winning.

Call a winning realised pattern **irreducible** if none of these reductions yields a winning pattern.

**Theorem 1 (Reduction, Proved modulo Lemma R / Lemma 3.2).** If some winning pattern is realised at some $n$, then some **irreducible** winning pattern is realised at some $n'\le n$. Every irreducible winning pattern satisfies:
1. no $d=1$ terms, and all $d_j\ge4$;
2. $W-w_j\ge3^{-1/2}$ for every $j$, i.e. $W\ge0.5774+w_{\max}$;
3. at least 3 terms. **Two-term recursions never beat QPG.**

Moreover, at a size $n$ where no winning pattern is realised at $n-2$ (or $n-1$), every winning pattern is irreducible.

*Proof.* Each reduction lowers $n$ and keeps "winning and realised", so iterating stops, and it stops at an irreducible pattern. Property 1 comes from the $d=1$ analysis and the observation above. For $d_j\ge4$ with $d_j\le n$, Lemma D applies ($m_j\le n-2$), so irreducibility forces $\sqrt3(W-w_j)\ge1$. Property 3: the rest after removing $w_{\max}\le1/3$ has weight $\ge0.577>1/3$, so it has at least 2 terms. $\square$

This turns the README heuristic ("savings $\ge4$") into a theorem, and adds the rigidity condition 2: **an irreducible winning pattern stays above QPG ($W'\ge1$) after deleting any one term.** Examples:
- QPG itself, $\{4,4,4\}$: $W=1$, deleting one term leaves $2/3\ge0.577$. Consistent.
- Every family "$\{e\}\cup\{6,6,6\}$": deleting $e$ leaves exactly $3w(6)=3^{-1/2}$, and the descendant is exactly QPG's $T^{\otimes5}=3$ units. These sit **on the boundary** of condition 2.

**Consequence for enumeration.** Winning patterns at $n$ are either irreducible, or they are (a winning survivor at $n-2$) plus one extra term.

The $n=6$ table checks out against this. $\{2,4\}$, $\{3,4,6\}$, $\{3,5,6\}$, $\{2,6,6\}$, $\{3,5,5\}$ and $\{1,6\}$ are reducible and die because $n\le5$ has no winning survivor. $\{4,5,5\}$ is reducible in the weight sense too ($W-w(4)=0.506<0.577$), and its descendant $m\{1,1\}$ at $n=4$ has weight $0.877$ with $\nu$ killing it. Likewise $\{4,4,5\}$ ($W-w(4)=0.587$) is irreducible in weight but dies by entry 2. The survivor $\{4,5,6,6\}$ is irreducible ($W-w(4)=0.636$).

## 2026-09-19, entry 4: $n=7$, the complete hand enumeration (Proved, except where marked)

Data used:
- $\chi(7)\ge7$;
- ranks of the inputs $\chi(m)$ for $m=6..0$: $6,6,4,3,2,2,1$;
- $\nu(5)=3$ and $\nu(7)=6$ (the latter is a computer result, marked [c]);
- $c_7=6$.

The case analysis runs by the smallest saving.

- **$d=1$ ($m=6$).** The rest has weight $<0.240$, so it is $m\{1\}$, $m\{0\}$ or empty, with rank $\le2<c_7=6$. The complement bound of Cor 3.4 kills it (this uses no exceptional analysis). **Dead.**
- **$d=2$ ($m=5$).** Deleting it, the rest has weight $<0.423$ and must realise $T^{\otimes5}$, so it needs rank $\ge6$. The possible rests are $m\{3\},\{2\},\{2,0\},\{1,1\},\{1,0\},\{0,0\},\dots$, and every one has rank $\le4$. **Dead.**
- **$d=3$ ($m=4$).** The rest has weight $<0.561$ and needs rank $\ge6$. The best rests are $\{3,1\}$ and $\{1,1,0\}$, both rank 5. **Dead.** Theorem 1 also gives this: the descendant would be winning at $n=5$.
- **All $m\le3$ ($d\ge4$).** Write $a,b,c,e$ for the number of terms with $m=3,2,1,0$ (weights $.333,.253,.192,.146$; ranks $3,2,2,1$).
  - Lemma D on the largest-rank term: $R-r_{\max}\ge\chi(5)=6$.
  - $a\le2$ because of the weight.
  - $a=2$: the rest has weight $<1/3$, so $R\le8<3+6$. **Dead.**
  - $a=1$: we need $2b+2c+e\ge6$ within weight $<0.667$. Only $c=3$ and $(b,c)=(1,2)$ work.
  - $a=0$: we need $R\ge8$. All-unit patterns ($b=0$) with at most 5 units die by $\nu(7)=6$ [c]; by hand only $\ge4$ units are excluded.

**Survivor table at $n=7$** (all pass counting with admissible $\chi(7)$, Lemma D on every term, $\nu$, and Theorem A):

| name | $m$-pattern | $d$-pattern | $W$ | $\alpha$ (hand) | rank sum | needs |
|---|---|---|---|---|---|---|
| A1 | $\{3,1,1,1\}$ | $\{4,6,6,6\}$ | $0.909$ | $0.371$ | $9$ | $T^{\otimes7}=F(T^{\otimes3})+3$ units; deleting $F$ gives QPG's $T^{\otimes5}=3$ units exactly |
| A2 | $\{3,2,1,1\}$ | $\{4,5,6,6\}$ | $0.970$ | $0.39$ | $9$ | descendants $T^{\otimes5}=F(T^{\otimes2})+2$ units (tight, rank 6) |
| B1 | $\{2,1,1,1\}$ | $\{5,6,6,6\}$ | $0.829$ | $0.349$ | $8$ | $\chi(7)\le8$; deleting $F$ gives QPG's $T^{\otimes5}$ exactly |
| B2 | $\{2,1,1,1,0\}$ | $\{5,6,6,6,7\}$ | $0.975$ | | $9$ | a weakening of B1 |
| B3 | $\{2,2,1,1\}$ | $\{5,5,6,6\}$ | $0.890$ | | $8$ | $\chi(7)\le8$ |
| B4 | $\{2,1,1,0,0\}$ | $\{5,6,6,7,7\}$ | $0.929$ | | $8$ | $\chi(7)\le8$ |
| B5 | $\{1,1,0,0,0,0\}$ | $\{6,6,7,7,7,7\}$ | $0.968$ | | $8$ | $\chi(7)\le8$ with 2 non-degenerate pairs (route 20 open item (i)) |
| B6 | $\{2,2,2,1\}$ | $\{5,5,5,6\}$ | $0.951$ | | $8$ | $\chi(7)\le8$ |
| B7 | $\{2,2,1,0,0\}$ | $\{5,5,6,7,7\}$ | $0.990$ | | $8$ | $\chi(7)\le8$ |

Remarks (Proved):
- **Every survivor with rank sum 8 contains a non-degenerate Pauli pair**, so by Theorem A it is a *tight* rank-8 decomposition of $T^{\otimes7}$. One computation, "$\chi(T^{\otimes7})\ge9$", kills B1–B7 at once (and B2 as well, since it is only a weakening).
- A1 and A2 are compatible with the known $\chi(7)\le9$.
- In A1 and B1 **no term has a weight-1 stabilizer**. Otherwise Lemma D1 followed by Lemma D would give $T^{\otimes4}=$ two units (for A1, delete a unit and then $F(T^{\otimes3})$; for B1, delete a unit and then $F(T^{\otimes2})$). So all agreement groups have minimum weight $\ge2$.
- Every $n=7$ survivor is irreducible, as it must be (there are no winning survivors at $n=5$).
- In A1 and B1, $W-w_{\max}=3^{-1/2}$ exactly: they lie on the boundary of condition 2 in Theorem 1.

($\alpha$ for A1: with $x=\lambda^{-2}$, solve $x^2+3x^3=1$, giving $x\approx0.598$ and $\alpha\approx0.371$. For B1: $\lambda^{-5}+3\lambda^{-6}=1$, giving $\lambda\approx1.274$ and $\alpha\approx0.349$.)

## 2026-09-19, entry 5: $n=8$ and $n=9$ via Theorem 1

**Named open questions** used below:
- **Q1**: $T^{\otimes4}=$ (odd pair) $+2$ rays. This is the $n=6$ survivor.
- **Q2**: $T^{\otimes4}=F(T^{\otimes3})+$ unit. Here the $F$-term must have a single, exceptional check: $\pm Z^{\otimes4}$ or $ZZZX$-type. Otherwise Lemma D gives $T^{\otimes2}=$ unit.

Known facts at $n=4$ (Proved, entries 1–2):
- $m\{1,1\}$ is dead ($\nu$);
- $m\{2,1\}$ is dead (Lemma D, then $\nu(2)=2$);
- $m\{3,0\}$ is dead (the $d=1$ complement has rank $1<c_4=2$);
- $m\{0,0,0\}$ is dead (rank $3<4$);
- $m\{2,2\}$ and $m\{3,2\}$ are realised ($T^{\otimes2}\otimes$ the $v_0,v_1$ split);
- $m\{1,1,1\}$ is realised ($\nu(4)=3$).

### $n=8$

Data: $\chi(8)\ge7$, ranks of $m=7..0$ are $\le9,6,6,4,3,2,2,1$, and $c_8=6$.

- $d=1$: the rest has weight $<0.24$ and rank $\le2<c_8$. **Dead.**
- $d=2$: the rest has weight $<0.423$ and rank $\le5<\chi(6)$. **Dead.**
- **Reducible patterns** (all $d=3$ patterns are reducible). The winning descendant at $n=6$ must be the survivor $m\{2,1,0,0\}$. So the pattern is $m\{2,1,0,0\}\cup\{m_t\}$ with $W=0.560+w(8-m_t)<1$. Lemma D on the $m=2$ term kills $m_t=0$ (rest rank $5<6$) and $m_t=1$ (rest is 4 units, $\nu(6)\ge5$ [c]). **Survivors, all conditional on Q1:**
  - $m\{5,2,1,0,0\}=d\{3,6,7,8,8\}$ ($W=0.9996$);
  - $m\{4,2,1,0,0\}$ ($0.893$);
  - $m\{3,2,1,0,0\}$ ($0.813$);
  - $m\{2,2,1,0,0\}$ ($0.753$).
- **Irreducible patterns with $d_{\min}=4$** (some $m=4$ term, $W\in[0.9107,1)$). I enumerated them all and applied Lemma D to the $m=4$ term, then again at $n=6$.
  - **Dead:**
    - $\{4,3,2,1\}$: gives $m\{2,1\}$ at 4;
    - $\{4,3,0,0,0\}$: gives 3 rays at 4;
    - $\{4,3,3,0\}$: gives $m\{3,0\}$ at 4;
    - $\{4,1,1,1,1\}$: 4 units at 6 [c].
  - **Survive:**
    - $\{4,3,2,2\}$ ($0.971$);
    - $\{4,3,1,1,0\}$ ($0.990$);
    - $\{4,2,2,2\}$ ($W=\tfrac13+3^{-1/2}=0.9107$, the family $\{e,6,6,6\}$);
    - $\{4,2,2,1,0\}$ ($0.975$);
    - $\{4,2,2,0,0\}$ ($0.940$);
    - $\{4,2,1,1,0\}$ ($0.929$);
    - $\{4,2,1,1,1\}$ ($0.964$);
    - $\{4,2,0,0,0,0\}$ ($0.970$);
    - $\{4,1,0,0,0,0\}$ ($0.924$; needs $T^{\otimes6}=$ pair $+4$ rays, tight for Theorem A).
  - **Conditional:**
    - $\{4,3,3,1\}$ (on Q2);
    - $\{4,3,1,0,0\}$ (on Q1);
    - $\{4,1,1,1,0,0\}$ and $\{4,1,1,0,0,0\}$ (on $\nu(6)=5$).
- **Irreducible patterns with $d_{\min}\ge5$:** $W\ge0.577+w(d_{\min})$, i.e. $W\ge0.831$, $0.770$, $0.724$, $0.688$ for $d_{\min}=5,6,7,8$. These include the known targets: $\nu(T^{\otimes8})\le6$ (6 units, $W=0.877$) and $\chi(8)\le8$ (8 rays, $W=0.889$). I did not list them one by one. The same Lemma-D-at-6 check applies to each, and the list is long, since counting at $n=8$ is weak ($\chi(8)\ge7$ only).

### $n=9$

Data: $\chi(9)\ge8$, $c_9\ge7$, and $\chi(8)\le12$.

- $d=1$: the rest has weight $<0.24$ and rank $\le4<c_9$. **Dead.**
- $d=2$: the winning descendant at $n=7$ would need weight $<\sqrt3\cdot0.423=0.732$, but every $n=7$ survivor has $W\ge0.829$. **Dead.**
- $d=3$ ($m=6$, reducible): $m\{6\}\cup S$, with $S$ an $n=7$ survivor of $n=7$ weight $<0.9718$. That gives $S\in\{$A1, A2, B1, B3, B4, B5, B6$\}$. All are conditional on that survivor.
- Other reducible patterns: an $n=7$ survivor $\cup$ one term.
- Irreducible: $d\ge4$ and $W\ge0.577+w_{\max}$.

**Proved summary.** For $n\le9$, no winning pattern has a saving $d\le2$. A $d=3$ term only appears on top of a lower survivor. Everything is controlled by three finite questions:
1. **Q1**, which is also the whole of $n=6$;
2. **$\chi(T^{\otimes7})\ge9$?**, which kills B1–B7 and leaves only A1, A2 at $n=7$;
3. the $n=7$ lifts A1/A2.

## 2026-09-19, entry 6: cat inputs (Sketch), and the most plausible survivor

**Mixed inputs.** Suppose $T^{\otimes n}=\sum_jF_j(T^{\otimes a_j}\otimes\mathrm{cat}_{b_j})$. Tensoring with $T^{\otimes N}$ gives $\chi(N+n)\le\sum_jc_{b_j}\chi(N+a_j)$. So the pattern wins iff $\sum_jc_{b_j}3^{-(n-a_j)/4}<1$.

Write $c_b=3^{(b-2)/4}\rho_b$. The factor is $\rho_b=1$ for $b=2,6$ (QPG nodes), and $\rho_b>1$ for $b=3,4,5,7,8,9$ (from $c_b=2,2,3,6,6,\ge7$). So a $\mathrm{cat}_b$ input costs exactly what a $T^{\otimes(b-2)}$ input costs when $b\in\{2,6\}$, and strictly more otherwise. The one possible exception is $b=10$, and only if $c_{10}\le8$ (open, round 17).

Descent still applies: Lemma D uses only the term's own Pauli stabilizers, not what the input is. A term $F(T^{\otimes a}\otimes\mathrm{cat}_b)$ with an isometric $F$ carries $n-a-b$ ancilla checks plus the image of $Z^{\otimes b}$. So "effective saving $e=n-a-b+2\le3$" terms are removable, with the same weight bookkeeping.

**Heuristic (Sketch):** Theorem 1 extends to mixed inputs. Cat inputs enlarge the realisability class but never the weight budget, except through $c_{10}\le8$.

**Most plausible survivor: A1**, $T^{\otimes7}=F(T^{\otimes3})+u_1+u_2+u_3$ with $\alpha\approx0.371$.
- It is compatible with $\chi(7)=9$.
- Its Lemma-D descendant is **forced** to be a 3-unit decomposition of $T^{\otimes5}$, i.e. QPG's.
- It is the $e=4$ member of the boundary family $\{e,6,6,6\}$ at $n=e+3$. (The $n=8$ member $m\{4,2,2,2\}$ survives too.)

B1 ($\alpha\approx0.349$) has the same structure but needs $\chi(7)\le8$.

**Construction route for A1 (Sketch).** Take the check $g=Z_1Z_2$ and write $T^{\otimes7}=\mathrm{cat}_2\otimes T^{\otimes5}+\omega\Psi^+\otimes T^{\otimes5}$. Put the QPG units $\mathrm{cat}_2\otimes u_j$ in the $\mathrm{cat}_2$ sector.
- By the fibre lemma, a 7-qubit unit $B_j$ with $\Pi_{\mathrm{cat}_2}B_j=\mathrm{cat}_2\otimes u_j$ has its other half equal to $\psi'_j\otimes R_ju_j$. Here $\psi'_j\in\{\ket{01}\pm i\ket{10},\ket{10}\pm i\ket{01}\}$ (an $X$-image of $\mathrm{cat}_2$) and $R_j$ is a 5-qubit Pauli. Note $\Psi^+$ itself is **not** allowed, by the phase argument of Cor E.
- A1 then says: $\omega\Psi^+\otimes T^{\otimes5}-\sum_jc_j\psi'_j\otimes R_ju_j$ is an image of $T^{\otimes3}$ with $\ge4$ commuting checks, one of them $g$.
- Uniform twist $R_j=Z^{\otimes5}$, $c_j=\omega$: the $\ket{01}$-component becomes $2i\,D_5$ (rank 3, fine). But the $\ket{10}$-component is $\omega(1-i)(\mathrm{cat}_5+\omega^3D_5)$, a Clifford image of $T^{\otimes5}$ (rank 6). **Fails.**

So any A1 must twist the three QPG units **differently**, using the three distinct Pauli structures of $\mathrm{cat}_6$'s terms $E_6,K_6,\ket{0^6}-i\ket{1^6}$. This is a finite fibre-lift problem, exactly the round-11 annealer setting with the right slice.

## Small computations that would settle things (not run)

1. Among the 449 optimal decompositions of $T^{\otimes4}$, is any pair of terms Pauli-related with coefficient ratio an odd power of $\omega$? This decides Q1: NO kills $n=6$ entirely and the four reducible $n=8$ rows.
2. $\chi(T^{\otimes7})\ge9$ (i.e. no rank-8 decomposition). YES kills B1–B7.
3. The A1 fibre lift over QPG's $T^{\otimes5}$ with a $ZZ$ slice: 3 units, 5-qubit twists $R_j$, 4 sign choices each.
4. Q2: is $T^{\otimes4}=F(T^{\otimes3})+$ unit with $F$ having a $\pm Z^{\otimes4}$ or $ZZZX$ check?

## Verdict

- **Proved.**
  - **Descent Lemma D**: deleting any term with a non-exceptional check (in particular any $d\ge2$ term) leaves an identity for $T^{\otimes(n-2)}$ with the same inputs.
  - Hand proofs of $\nu(T^{\otimes2})=2$ and $\nu(T^{\otimes4})=3$.
  - **Theorem 1 (Reduction)**: if any heterogeneous recursion beats QPG, then an *irreducible* one does. It has all savings $\ge4$, no $d=1$ term (the exceptional $Z^{\otimes n}$ / single-$X$ checks are handled by cat gluing), at least 3 terms, and $W-w_j\ge3^{-1/2}$ for every $j$. This makes the README's "savings $\ge4$" heuristic a theorem, and 2-term recursions never win.
  - At $n=6$, $\{4,5,5\}$, $\{4,4,5\}$ and $\{3,5,5\}$ are killed; only $\{4,5,6,6\}$ survives, and it hinges on Q1.
  - $n=7$: complete survivor table (A1, A2, B1–B7). Every survivor has $d\ge4$, and B1–B7 all need $\chi(7)\le8$.
  - $n=8,9$: no $d\le2$ terms; the reducible rows are listed; the irreducible $d_{\min}=4$ rows at $n=8$ are listed.
- **Sketch:** cat inputs add nothing to the weight budget unless $c_{10}\le8$.
- **Best candidate:** A1 ($\alpha\approx0.371$), a "QPG plus one $T^{\otimes3}$-image" lift. A construction route is given; the naive uniform twist fails.
- **Confidence:**
  - Lemma D and Theorem 1: 85%. They rest on Lemma 3.2 / Lemma R and the stabilizer-map normal form.
  - Tables: 75%. They are hand enumerations; the rows marked [c] use computer $\nu$ values.
  - That some survivor is realisable and beats QPG: under 5%.
