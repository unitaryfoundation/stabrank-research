# Approximate T rank for lists with local stabilizer generators

**15 December 2026. Proposed results S48018–S48022.** For $0\le\delta<1$, suppose a list of $k$ stabilizer states spans a vector within Euclidean distance $\delta$ of $T^{\otimes n}$. The table gives unconditional lower bounds of the form
~~~math
              k\ \ge\ (1-\delta^2)^p\,2^{rn}.
~~~
All restrictions are **per term**. Neither the axes nor the groups of qubits need to agree across terms.

| Restriction on each stabilizer state | Lower exponent $r$ | $p$ | $C$ |
| --- | ---: | ---: | ---: |
| Factors on at most two qubits | **0.0609573476** | 0.5920399 | 4.218179166 |
| Factors on at most three qubits | **0.0456256302** | 0.5791453 | 4.598725193 |
| Local-Clifford GHZ factors of any sizes | **0.0430199686** | 0.5886801 | 4.318082646 |
| Factors on at most four qubits | 0.0271945837 | 0.5191528 | 6.344807412 |
| Factors on at most six qubits | 0.0173980929 | 0.4892333 | 7.246833096 |
| Factors on at most eight qubits | 0.0127703382 | 0.4729555 | 7.755945449 |
| Factors on at most eleven qubits | 0.0091197026 | 0.4588603 | 8.210016789 |
| At least $\gamma n$ factors | $`0.0952188817\,\gamma`$ | $p_*$ | $C_*$ |
| At least $\gamma n$ independent generators of weight at most $w$ | $`\gamma\,r_w`$ | $p_*$ | $C_*$ |

The last row allows arbitrary entanglement and generator overlap. We have $r_w>0$ for each fixed $w$, for example $r_3>0.00094839$. This resolves the polynomial capture question in this class. It does not prove the conjectured sharp prefactor in S41673 or an unrestricted exponential bound. For one-qubit products the two-site argument in [ERASURE.md](ERASURE.md) gives **0.16216436625**, improving the one-site estimate of 0.15630997461 in [Section 9](README.md#9-an-extra-projection-in-the-six-outcome-bound).

## 1. Charging the largest child

Write $F=\cos^2(\pi/8)$, $\kappa=-\log_2 F$. Use the single-qubit Clifford frame of the companion note, in which the target is $h=\sqrt F a$, $a=(1,t)$, $t=\sqrt2-1$. All classes in the table are invariant under the frame change.

Contract the first qubit of a term $s$ against any of the six one-qubit Pauli eigenstates $\sigma$. Write $L_\sigma$ for the cost of the normalized surviving state, or zero on a zero branch. The scalar has cost one. Suppose at every step with parent cost $L$ that
~~~math
           L_\sigma\le L,\qquad
           \sum_\sigma L_\sigma+C\max_\sigma L_\sigma\le(5+C)L.       \tag{1}
~~~
For $C\ge0$ and $0<p\le 2/3$ use the scalar condition
~~~math
  (2+C)m^p+2\left(\frac{m}{8(m-F^2)}\right)^p+2F^p\ge5+C
                  \qquad(F\le m\le1).                                \tag{2}
~~~
**Claim (S48018).** If (1) and (2) hold and the initial total cost is $K$, then for the span $V$ of the list,
~~~math
                 \|P_V h^{\otimes n}\|^2\le F^n K^{1/p}.            \tag{3}
~~~

As in Section 7 of the companion note, use induction to bound $|\langle a^{\otimes n}|f\rangle|^2$ by $`K^{1/p}\|f\|^2`$ for each $f\in V$. The scalar case is immediate. In a hypothetical failure define
~~~math
 u=\frac{(I\otimes\langle a^{\otimes(n-1)}|)f}{\langle a^{\otimes n}|f\rangle},
 \qquad q_\sigma=\frac{\|(\langle\sigma|\otimes I)f\|^2}{\|f\|^2},
 \qquad R_\sigma=\frac{|\langle\sigma|u\rangle|^2}{q_\sigma}.
~~~
Set $0/0=0$. Write $K_\sigma$ for the total cost of the projected list. By induction $R_\sigma^p\le K_\sigma/K\le1$, strictly in the first comparison if $R_\sigma>0$. Put $M=\max_\sigma R_\sigma$. Since $\max_\sigma K_\sigma\le\sum_i\max_\sigma L_{i,\sigma}$, it suffices to prove
~~~math
               \sum_\sigma R_\sigma^p+C M^p\ge5+C.                 \tag{4}
~~~

### Proof of (4)

Set $c=1/\sqrt2$ and write $u=(x-itv,y+iv)$, $x=1-ty$, for real $x,y,v$. Let $R=x^2+y^2$ and $J=1+t^2$. From any opposite pair,
~~~math
        F\le R\le\|u\|^2=R+Jv^2\le M\le1,\qquad 0\le y\le c .
~~~
If $y=0,c$ then $u$ is a Pauli eigenstate of norm one. On every pair the two probabilities equal the squared overlaps, so (4) follows with equality.

Suppose $0<y<c$. In the $Z$ pair $q=q_0\ge x^2/M$. The sum of the two powers is at least
~~~math
       (x^2/q)^p+(y^2/(1-q))^p+2pv^2.
~~~
Indeed $1-q\le1-x^2\le1/2$ and $(y^2+v^2)/(1-q)\le1$. The real terms increase with $q$ for $q\ge x^2$. Their sum is convex with nonnegative derivative at $x^2$, from $xy\ge1-x^2$ and $y^2\le1-x^2$ as in Section 7.1 of the companion note. Thus the pair contributes at least
~~~math
           M^p\left[1+\left(\frac{y^2}{M-x^2}\right)^p\right]+2pv^2.
~~~
Apply the same bound to the $X$ pair with $y'=c-y$, $x'=1-ty'$. For $Y$, AM–GM gives at least $2|(x-itv)^2+(y+iv)^2|^p\ge 2(R-Jv^2)^p\ge2R^p-2p(J/c)v^2$, since $R-Jv^2\ge2F-1=c$. The two gains cover the loss because $J/c<2$.

Write $z=|1-2y/c|$ and $M=R+e(1-R)$ for $0\le e\le1$. Then $R=F+(1-F)z^2$ and the two fractions $y^2/(M-x^2)$ and $(y')^2/(M-(x')^2)$ are, in some order,
~~~math
          b(\pm z),\qquad b(z)=\frac{F(1+z)}{F(1+z)+e(1-z)}.
~~~
The lower bound for the left side of (4) is
~~~math
       M^p\big(2+C+b(z)^p+b(-z)^p\big)+2R^p.                       \tag{5}
~~~

For fixed $e$ this is concave in $z^2$. Indeed $M^p,R^p$ are positive increasing concave functions of $z^2$. The sum $b(z)^p+b(-z)^p$ is decreasing and concave. For $e=0$ the latter sum is constant two. Otherwise put $H=(F-e)/(F+e)$. Up to a positive multiple the derivative of $b(z)^p$ is
~~~math
                  (1+z)^{-(1-p)}(1+Hz)^{-(1+p)} .
~~~
For $H\ge0$ all odd coefficients of this derivative are nonpositive. For $H<0$ they are also nonpositive. To see this, write the product as $(\sum_i(-1)^i A_i z^i)(\sum_j B_j z^j)$ with positive coefficients and pair each positive term $A_{2i}B_{2j+1}$ in an odd coefficient with $-A_{2i+1}B_{2j}$. We have
~~~math
 A_{i+1}/A_i\ge 1-p\ge |H|(1+p)\ge B_{j+1}/B_j,
~~~
using $|H|\le(1-F)/(1+F)$ when $H<0$. Thus every nonconstant coefficient of the sum in powers of $z^2$ is nonpositive. The product of two positive twice differentiable concave functions with opposite monotonicities is concave by the product rule. This proves the assertion on $0\le z<1$.

As $z$ tends to one the expression (5) tends to at least $5+C$. At zero it is the left side of (2) with $m=F+e(1-F)$. This proves (4) and (3).

### Checking (2)

The derivative of its left side is
~~~math
 p m^{p-1}\left(2+C-\frac{2F^2}{8^p(m-F^2)^{p+1}}\right).
~~~
The bracket increases. Thus only the endpoints or the unique zero of the bracket need checking. In particular set
~~~math
 C_*=16 F^2-2,\quad
 \rho=\frac{5+C_*}{6+C_*},\qquad
 p_*=\frac{\log\rho}{\log F}=0.4168100614\ldots .                  \tag{6}
~~~
Here the bracket vanishes at $F$, as $F-F^2=1/8$, and (2) holds with equality there. Also $-\log_2\rho=0.095218881735\ldots$.

## 2. Bounds from a factorization, with no common partition (S48019)

For a given decomposition into $j$ nonempty stabilizer factors set
~~~math
                 L=\left(\frac{6+C}{5+C}\right)^{n-j}.
~~~
A singleton has five nonzero Pauli branches, each preserving the cost. In a larger factor every surviving branch reduces $n-j$ by at least one, even if we keep the remainder as a single factor. These facts imply (1). When every term has at least $j$ factors we get
~~~math
   \log_2 k\ge p\log_2(1-\delta^2)+n p\kappa
                   -(n-j)\log_2\frac{6+C}{5+C}.                     \tag{7}
~~~
Taking (6) gives $k\ge(1-\delta^2)^{p_*}\rho^{-j}$. For factors of size at most $b$ use $j\ge n/b$ and the row parameters to improve this. Larger fixed $b$ always give an exponent of at least $0.0952188817/b$.

For local-Clifford images of GHZ states use products of the costs
~~~math
     d_m=2-\left(\frac{4+C}{5+C}\right)^{m-1}
~~~
on factors of size $m$. These handle singletons. When $m\ge2$, two Pauli projections give products at cost one, the remaining four give cost at most $d_{m-1}$. Equation (1) follows from $(5+C)d_m=2+(4+C)d_{m-1}$. For the unrestricted sizes in the GHZ row the largest $\log_2 d_m/m$ occurs at four. Check through ten and use $d_m<2$ thereafter. For sizes at most three the largest value in the corresponding row occurs at three.

Every stabilizer on three qubits is a product of these factors. The only point to check is a state entangled across every singleton cut. The subgroup on each pair then has rank one because the reduced state has rank two. Take the stabilizers on the first and second pairs sharing one site. They have weight two and the same local axis at the shared site by commutation. Single-qubit Cliffords can make them $ZZI$ and $IZZ$. Their common eigenspace is spanned by $|000\rangle,|111\rangle$. An independent third generator must exchange the two coordinates, since both appear. Their relative phase is a fourth root of unity, removable by a local Clifford. The two-qubit argument is the Bell case in Section 9.2 of the companion note.

## 3. Many independent small Pauli generators (S48020–S48022)

No partition is needed. Fix the qubit order. For a stabilizer $s$ write $S$ for its $n$-dimensional unsigned binary stabilizer space. An axis string $`b\in\{X,Y,Z\}^n`$ defines the space $B_b$ spanned by the individual single-site Paulis along those axes. Put
~~~math
         D_S(b)=\dim(S\cap B_b),\qquad \eta=\frac{2}{6+C_*}.
~~~
Consider all probability laws for $b$ in which each of the three axes has conditional probability at least $\eta$ at every step given all previous choices. For $0<t\le1$ define
~~~math
           W_S(t)=\max_{\text{such laws}}\mathbb E\,t^{D_S(b)}.
~~~

### 3.1 A cost for arbitrary stabilizers

We claim $L(s)=\rho^{-n} W_S(1/2)$ satisfies (1) at $`(p_*,C_*)`$. For a fixed string $b$ the number of nonzero outcomes of measurement in the product basis $b$ is $2^{n-D_S(b)}$. Indeed the stabilizer projector expansion on the diagonal contains just the signed elements of $S\cap B_b$, which impose that many independent sign checks. The two surviving branches of a Pauli projection have the same unsigned stabilizer space whenever both survive. This follows from retaining the commuting subgroup, adjoining the signed measurement and removing the measured site. Consequently $D_S$ drops by one at a deterministic measurement and stays unchanged when both signs survive, with the remaining string held fixed.

If the first qubit is a singleton, $`W_S(1/2)=\rho\,W_{S'}(1/2)`$ for the remaining stabilizer space $S'$. Indeed the matching axis costs a factor $1/2$ and can be chosen with the minimum probability $\eta$, giving $1-\eta/2=\rho$. All five nonzero branches thus have cost $L(s)$. Otherwise all three axes give two signs each. If $W_i$ denotes the child's value at $1/2$ for axis $i$,
~~~math
      W_S(1/2)=\eta\sum_i W_i+(1-3\eta)\max_i W_i .
~~~
Multiplying by $\rho^{-n}$ proves the sum inequality in (1) with equality.

To check the individual cost bound, fix a law for the future attaining $\max_i W_i$, and use this same law after each choice of first axis. For each fixed future string, measure the last $n-1$ qubits first. This leaves the first qubit in a Pauli eigenstate with the same unsigned axis on every surviving branch. Therefore exactly one of the three possible first axes gives an additional deterministic measurement. The three values of $2^{-D_S}$ are proportional to $1,1,1/2$ in some order. Their sum is at least $5/2$ times the value for the originally maximizing axis. Averaging and allowing separate optimal laws gives $\sum_i W_i\ge(5/2)\max_i W_i$. Hence $W_S(1/2)\ge \rho\max_i W_i$, proving the other part of (1).

### 3.2 A bound that allows arbitrary overlap

Suppose $S$ contains independent elements $g_1,\ldots,g_l$ with Pauli weights $w_1,\ldots,w_l$. We will show
~~~math
  W_S(1/2)\le2^{-\sum_{j=1}^l r_{w_j}},\qquad
  r_w=\frac{1}{\ln2}\int_{\eta/(2-\eta)}^\eta \frac{u^{w-1}}{1-u}\,du.  \tag{8}
~~~
This estimate does not multiply probabilities of matching different checks. Those events can be strongly correlated.

For fixed $t$, an optimal law is obtained by dynamic programming. Give each axis probability $\eta$ and allocate the remainder to one maximizing continuation. There are finitely many such policies. Thus $W_S(t)$ is the maximum of finitely many polynomials and is differentiable except at finitely many points on $[1/2,1]$. At differentiability points choose an optimal policy and give each string probability proportional to its policy probability times $t^{D_S(b)}$. Under this tilted law,
~~~math
           \mathbb E_t D_S=t\,\frac{d}{dt}\ln W_S(t).
~~~
At any prefix compare the three optimal continuation values. For a fixed future string, changing the next axis changes $D_S$ by at most one since the two spaces $B_b$ share a subspace of codimension one. The same future policy is feasible after either choice. It follows that every continuation value is at least $t$ times every other. Thus, under the tilted law, each particular axis still has conditional probability at least
~~~math
                       u(t)=\frac{\eta t}{1-\eta+\eta t}.
~~~
Indeed the conditional probabilities are the original probabilities times the continuation values, renormalized. For each fixed $g_j$, successively condition on its $w_j$ specified positions. The chance that $g_j\in B_b$ is at least $u(t)^{w_j}$. Since the matching subset of these $g_j$ is linearly independent,
~~~math
               \mathbb E_t D_S\ge \sum_{j=1}^l u(t)^{w_j}.
~~~
Integrate from $1/2$ to one, use $W_S(1)=1$ and substitute $dt/t=du/(u(1-u))$ to get (8).

### 3.3 Consequence for lists

By (3), the normalization $\rho=F^{p_*}$ cancels, giving the bound for **every** stabilizer list
~~~math
 \boxed{\displaystyle
     \|P_V T^{\otimes n}\|^{2p_*}
      \le\sum_{i=1}^k W_{S_i}(1/2)
      \le\sum_{i=1}^k 2^{-\sum_j r_{w_{ij}}}.}                      \tag{9}
~~~
Here each term can choose its own independent checks. In particular if every term has at least $l$ independent checks of weight at most $w$, then $k\ge(1-\delta^2)^{p_*}2^{l r_w}$. For fixed $w$ and $l\ge\gamma n$ this also gives a polynomial amplification bound
~~~math
                \|P_V T^{\otimes n}\|^2 \le F^n k^{\kappa/(\gamma r_w)} .
~~~
Indeed interpolate the estimate $`k^{1/p_*}2^{-n\gamma r_w/p_*}`$ with the trivial bound one, using $r_w\le r_1=p_*\kappa$ and $0<\gamma\le1$.

| $w$ | Strict lower bound on $r_w$ |
| ---: | ---: |
| 1 | 0.0952188817 |
| 2 | 0.0093610462 |
| 3 | 0.0009483930 |
| 4 | 0.0000987515 |
| 5 | 0.0000105348 |
| 6 | 0.0000011477 |

For example any state prepared from a stabilizer product by $d$ layers of disjoint two-qubit Clifford gates and arbitrary single-qubit Cliffords has $n$ independent checks of weight at most $2^d$. The circuits can differ arbitrarily between terms. For large $w$, the integral in (8) is of order $\eta^w/w$. Highly entangled stabilizers with no short checks need not give a positive rate by this estimate.

## 4. Checks and scope

The rational bounds in the table use the derivative test for (2), the elementary costs in Section 2 and $r_{w+1}=r_w-(\eta^w-(\eta/(2-\eta))^w)/(w\ln 2)$ for the last table. The finite tests use direct intersections with all product axes and a separate Bellman evaluation. They are checks of the formulas. The proofs of the rates for all lengths are above.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41673-three-state-capture/verify_generators.py
~~~

The method uses no outside spectral comparison. The generators and product structures must be those of the actual terms in the approximating sum. A subsequent shared entangling Clifford can destroy the weight bounds.
