# One multiplicative assignment for all exact stabilizer decompositions

The 25-site states in [the cat construction](README.md) occur in several different sums. In the first pairing proof we used those sums one at a time. Here we show how to combine inequalities from all of them. The argument also gives a characterization of the exact stabilizer rank exponent of any fixed pure state. It has no matrix multiplication or tensor geometry assumptions.

## 1. Characterization

Use arbitrary complex vectors on finitely many qubits, including zero qubits, and ignore global nonzero scalars. A stabilizer map here is an individual linear branch made of Clifford operations, stabilizer ancillas and postselection onto stabilizer states. Such maps act also in the presence of ancillary registers. Put
~~~math
        \chi_\infty(X)=\lim_{m\to\infty}\chi(X^{\otimes m})^{1/m}.
~~~
Call a nonnegative function $p$ on the vectors admissible if

- $p(0)=0$ and $p(1)=1$ on the zero vector and the unit scalar, respectively,
- $p$ is invariant under multiplication by nonzero scalars and cannot increase under stabilizer maps,
- $p(X\otimes Y)=p(X)p(Y)$,
- $p(X+Y)\le p(X)+p(Y)$ for vectors in the same space.

**Claim.** For each $X$ there exists a **single** admissible $p$ that attains
~~~math
                       \chi_\infty(X)=\max_p p(X).
~~~
The maximizing function can depend on the target $X$. There is no assumption that $\chi_\infty$ itself is multiplicative on distinct inputs.

Every nonzero vector can be projected onto a nonzero scalar by a computational-basis bra, and a stabilizer can be prepared from a scalar. Hence $p\ge1$ on nonzero vectors and $p=1$ on nonzero stabilizers. By subadditivity $p(Y)\le\chi(Y)$. Taking powers gives $p(Y)\le\chi_\infty(Y)$.

This is an instance of the principle behind [Strassen duality for preordered semirings](https://www.math.ias.edu/~avi/PUBLICATIONS/Wigderson_Zuiddam_Final_2025.pdf#page=8). We give a direct proof. In particular the addition of two physical states need only satisfy the triangle inequality.

### 1.1. Joint rates

Take finitely many nonzero states $X_i$ including the chosen target $X_1$. For a nonnegative integer vector $a$ define
~~~math
 g(a)=\log_2\chi\left(\bigotimes_i X_i^{\otimes a_i}\right).
~~~
Then $g$ is subadditive, by multiplying expansions, and coordinatewise nondecreasing, by projecting unused factors onto nonzero scalars. In particular
~~~math
               |g(a)-g(b)|\le\sum_i |a_i-b_i|\,g(e_i).
~~~
Subadditivity gives $h(a)=\lim_{N\to\infty}g(Na)/N$. By common denominators and continuity this extends to a positively homogeneous, subadditive, Lipschitz function on the closed nonnegative orthant. Thus $h$ is convex. Also $g(\lfloor Nv\rfloor)/N$ converges to $h(v)$ uniformly on compact sets. To see it, first take rational $v$ and round $N$ down to a multiple of its denominator at bounded cost. Use a finite rational net and the Lipschitz bound for all other $v$.

### 1.2. Slopes at an interior point

At an interior point $v$ of differentiability let $b=\nabla h(v)$. We have $0\le b_i\le h(e_i)$ by monotonicity and subadditivity, and $b\cdot v=h(v)$ by homogeneity. Put $p_i=2^{b_i}$.

Any relation between states on our list given by postselection or nonzero scaling passes to the $p_i$. For example, if a stabilizer map sends $X_i$ to $X_j$, then $h(v+t e_j)\le h(v+t e_i)$ for $t>0$, by applying the map on the added copies. Take the derivative at zero. Likewise $X_k=X_i\otimes X_j$ gives $b_k=b_i+b_j$ since the two ways to append the registers agree. These relations at real $v,t$ follow first at rational points by clearing denominators, then by continuity.

Suppose $X_k=X_i+X_j$. Expand the added copies in $h(v+t e_k)$ and group by the number of copies of $X_i$. Permuting registers is Clifford. The binomial bound, the uniform convergence above and the fact that there are only linearly many groups give
~~~math
 h(v+t e_k)\le\max_{0\le r\le1}
     \big\{tH_2(r)+h(v+t r e_i+t(1-r)e_j)\big\}.
~~~
Here $H_2$ is binary entropy. Differentiability gives a remainder $o(t)$ uniform in $r$ since the directions on the right are bounded. Therefore
~~~math
 b_k\le\max_r\{H_2(r)+r b_i+(1-r)b_j\}
                  =\log_2(2^{b_i}+2^{b_j}).
~~~
This proves the required subadditivity. Relations involving zero hold by assigning it value zero.

### 1.3. Attaining the target

For completeness, differentiability points exist arbitrarily close to $e_1$. In a closed ball entirely in the positive orthant with center $w$ and radius $r>0$, maximize $`h(y)-C\|y-w\|^2`$ with $C$ larger than a Lipschitz constant divided by $r$. A maximizer $v$ is interior. For small $z$,
~~~math
 h(v+z)-h(v)\le2C(v-w)\cdot z+C\|z\|^2.
~~~
Use the same estimate at $-z$ and convexity at the midpoint to get the matching lower estimate with $`-C\|z\|^2`$. Thus $h$ is differentiable at $v$.

Take such points approaching $e_1$. The slopes are bounded, so a subsequence converges. Since $b\cdot v=h(v)$, the limiting first slope is $h(e_1)$, as required. All the equalities and inequalities on this finite list are closed and persist in the limit.

This suffices for any finite calculation below. For the full claim take the product over all nonzero $Y$ of the compact intervals $[1,\chi_\infty(Y)]$. The closed conditions of admissibility, together with $p(X)=\chi_\infty(X)$, have the finite intersection property by the finite-list argument. Compactness gives the desired $p$ on all states. For the zero target the same conclusion follows by choosing any nonzero target and setting $p(0)=0$.

### 1.4. A consequence for lower bounds

In particular, showing $c_T\ge c$ is equivalent to constructing one such function with $p(T)\ge2^c$. To show $c_T>c$ the strict version works as well. This characterization by itself does not give the value of $p(T)$. Its use below is to **upper-bound** the maximum, by counting resources in several decompositions at once.

## 2. Inequalities for the 25-site states

Fix an admissible $p$ attaining $p(T)=x=2^{c_T}$. Write $q=1.31506809$ as in Section 22 of the main note. Every nonzero one-qubit input has $p$ at most $q$, by the symmetric subspace bound already proved there.

Use the notation of Sections 14 and 20. Each state below lives on the remaining open qubits of a 25-site path, after joining internally. It has the form
~~~math
       V_i = L(r_i)+H(f_i),\qquad L(r_i)=\sum_w r_i(w) A_w .
~~~
Here $A_w$ is the original sum of words with label $w$, including their coefficients. It costs at most $n_w$, the number of such words. The correction $H(f)$ is real-linear in its direction, and equals $L(w\mapsto f\cdot w)$. It has upper estimate
~~~math
 N(f)=P_{25}\begin{cases}
 0 & f=0,\\[2pt]
 1 & f\ne0\text{ lies on a coordinate axis or a diagonal},\\[2pt]
 q & \text{otherwise}.
 \end{cases}
~~~
Define $a(f,r)=N(f)+\sum_{r(w)\ne0}n_w$, the initial estimate $a_i=a(f_i,r_i)$ and the unknown saving
~~~math
                       d_i=a_i-p(V_i)\ \in [0,a_i].
~~~
For each first-word label $z$ of length 23 there is a root state $V_z$ with $f_z=F(z)$ and $r_z$ as in Section 20. It occurs $m_z$ times.

### 2.1. One pair

Take two states $i,j$, possibly equal. Write $f=f_i$ and $g=f_j$. We can omit some literal words, giving $U=L(r)+H(f)$ and $W=L(s)+H(g)$. This means $r(w)$ equals $r_i(w)$ or zero, and likewise $s(v)$ equals $r_j(v)$ or zero. Set $a=a(f,r), b=a(g,s)$. The omitted terms cost at most $a_i-a$ and $a_j-b$. Hence
~~~math
                 0\le a-p(U)\le d_i,\qquad 0\le b-p(W)\le d_j.
~~~
By multiplicativity
~~~math
                   ab-bd_i-ad_j\le p(U\otimes W).                        \tag{1}
~~~
Indeed expand the product using the two actual savings and discard their nonnegative product.

For two tables of directions $D(w),E(v)$ form the child at $w$ by
~~~math
\begin{aligned}
  h_w &= r(w)g+D(w),\\[2pt]
  t_w(v)&=r(w)s(v)-D(w)\cdot v-E(v)\cdot w,\\[2pt]
  Y_w &= L(t_w)+H(h_w).
\end{aligned}
~~~
The product identity from Section 20.2 is
~~~math
 U\otimes W=H(f)\otimes H(g)
     +\sum_v H(s(v)f+E(v))\otimes A_v+\sum_w A_w\otimes Y_w .
~~~
It follows by substituting $H(f)=L(w\mapsto f\cdot w)$. The initial estimate of the right side is
~~~math
 J=N(f)N(g)+\sum_v n_v N(s(v)f+E(v))
                    +\sum_w n_w a(h_w,t_w).
~~~
A child can be used in another pair, with its own saving $d_{Y_w}=a(h_w,t_w)-p(Y_w)$. Choose any subset $I$ of the children. In the last sum we may subtract $\sum_{w\in I}n_w d_{Y_w}$. Combining with (1),
~~~math
            \boxed{\ b d_i+a d_j-\sum_{w\in I} n_w d_{Y_w}\ge ab-J.\ }   \tag{2}
~~~
The inequality applies even when two different pairs use the same state. Since the same $p$ is used throughout, the saving for that state is a single variable. In particular a child of one pair can be matched with a child of another pair or with a root state.

### 2.2. Adding the inequalities

For each row $e$ of the table take a nonnegative rational multiplier $\lambda_e$. Summing (2) gives
~~~math
          \sum_i C_i d_i\ge H,\qquad H=\sum_e\lambda_e(a_e b_e-J_e),
~~~
where $C_i$ collects all occurrences of $d_i$, including any negative coefficients from the child terms. Set $M_i=m_z$ for a root with label $z$ and zero for a child. We leave the two labels of Section 23 out of this sum and handle them separately. The saving at the roots used here satisfies
~~~math
     \sum_i M_i d_i\ge H-\sum_i \max(0,C_i-M_i)a_i .                     \tag{3}
~~~
This follows from $0\le d_i\le a_i$. It allows the verifier to charge any excess due to rounding the multipliers, using only integers. Finding good multipliers was a linear program. Inequality (3) holds for every choice, so the proof needs no optimizer.

## 3. Verifying the table

The files [pool.json](pool.json) and [verify_pool.py](verify_pool.py) specify the following integers. A row is
~~~math
                 [i,\ j,\ u_e,\ D,\ E].
~~~
A reference $[0,x,y]$ denotes a root with label $(x,y)/16$. A reference $[k,x,y]$, $k>0$, denotes the child of the $`k`$th row at label $(x,y)/16$, counting rows from 1. Only children of pairs of roots are referenced. The subset $I$ in (2) consists of all the referenced children of the row.

Labels in the direction tables are likewise in units of $1/16$. A root residual is represented with denominator $R_i=512$, a child residual with denominator $R_i=512^2$. The corresponding direction $f_i$ has denominator $R_i/16$. Entries $[x,y,a,b]$ of either table give the direction $16(a,b)/(R_i R_j)$ at the specified label. Missing directions are zero. The residual $r$ retains a literal at $w$ if $D(w)\ne0$ or $w\cdot E(v)\ne0$ for some $v$. Otherwise it is set to zero. Apply the reversed rule for $s$.

The multiplier is $\lambda_e=u_e/(9\cdot10^{15})$. The factor $9$ is the ratio of $3^{25}$ to $3^{23}$. For integer arithmetic the verifier multiplies every single price by $G=10^8$ and the product prices by $G^2$. In those units it accumulates $u_e$ times the two single prices in (2), and credits $u_e G n_w$ to a referenced child. The budget for a root is $9\cdot10^{15}G m_z$. It subtracts any excess times the corresponding scaled initial estimate, then divides the result by $9\cdot10^{15}G^2$.


### 3.1. Result

There are 502 inequalities involving 521 states. Thirty rows contribute children used by later inequalities. In units of $3^{48}/10^{12}$, the weighted right side before the excess charge is $2373408356.7020\ldots$ and the excess charge is $0.0666\ldots$. After subtraction and rounding down the saving is at least
~~~math
                   2373408356\cdot 3^{48}/10^{12}.
~~~
This **replaces** the earlier $2330740711$ units from Section 22.3. The two mask groups from Section 23 are disjoint from every root used here, so their saving is added separately.

In the estimate on the capped path use $p(T)=x$. A word of the first block together with its cap costs at most $x$, so the bound from (3) on the second-block summands gives a saving multiplied by $x$. The separate 23-site corrections with general controls and fixed outgoing bits, as counted in Section 21, keep their saving $q(x-1)$ per branch. Thus with $D=314690103538836721280$ the final inequality is
~~~math
 \begin{aligned}
       x^{193}&\le x(B-qD)+qD,\\[2pt]
       B&=15983498355125814541772934537768871/250000000000 .
 \end{aligned}
~~~
The logarithm of the positive root is between $0.3945664846108$ and $0.3945664846109$. Hence **$c_T<0.394566484611$**.

Run from the repository root.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_pool.py
~~~
