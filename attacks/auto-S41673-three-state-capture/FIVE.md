# Sharp capture for five independent Hadamard masks

**Draft, 16 December 2026.** Let $h=(\cos(\pi/8),\sin(\pi/8))$, $F=\cos^2(\pi/8)$ and $H$ be Hadamard. For any stabilizer state $s$ and any binary mask space $C$ of dimension at most five, put $`W=\operatorname{span}\{H^x s:x\in C\}`$. Then
~~~math
                   \|P_W h^{\otimes n}\|^2\le F^n\dim W.
~~~
This allows an entangled seed, overlapping masks and linear dependence in the orbit. Equality holds for $s=|0^n\rangle$ and $C=0$. The result restricts the search for a better approximate upper bound. It gives no new exponent for unrestricted lists.

We prove the stronger postselection theorem of [CHECKS.md](CHECKS.md), Section 1, with **five** in place of four in the hypothesis on each block. We use that note's notation and equation numbers. The only change in the induction is the choice of sites to average over. Deleting some sites before averaging lets us account for repeated masks.

## 1. Reducing multiplicities to lost coordinates

In Section 3 of [CHECKS.md](CHECKS.md) we need only the case of $k\ge7$ with X/Z mask space of dimension exactly five on the $m$ full sites $M$. The smaller cases are covered by Sections 4 and 5 there. The quotient $G=B/V$ embeds in the unsigned Pauli labels on $M$. Write $\lambda=m/k$, $\kappa=-\log_2 F$ and $\rho=1/\sqrt2$. Every subspace $J$ of $G$ uses at least $\lambda\dim J$ sites of $M$.

Let $K$ be the kernel of the mask map on $G$, so $\dim K=k-5$. Its elements have only Y and I on $M$. Write $K_S$ for those supported on $S\subseteq M$. Call a mask active if some lift in $G$ has no Y on $M$. Identify a mask $a$ with its support. Its active lifts, if any, are a coset of $K_a$, since adding Y inside the support interchanges X and Z. Put
~~~math
             d_a=\dim K_a,\qquad e_a=|a|-2d_a.
~~~
A nonempty active mask satisfies $|a|\ge\lambda(1+d_a)$ by adjoining one lift to $K_a$. It contributes at most $2^{-e_a}$ to the variance in (10), and at most $\rho^{e_a}$ to the negative part in (5). In particular
~~~math
                      e_a\ge\lambda+(\lambda-2)d_a.                  \tag{A}
~~~

Take a basis $a_1,\ldots,a_p$ of the span of the active masks by repeatedly choosing an active mask of least $e_a$ outside the current span. We have $p\le5$. Layer $i$ consists of all sums with largest index $i$. Every active mask in that layer has $e_a\ge e_{a_i}$. Let $U_i=\bigcup_{j\le i} a_j$, with $U_0=\varnothing$. When $p=5$, $U_5=M$ since every site is full.

**Choice of sites.** Suppose $\lambda\ge2$. There is a set $D\subseteq M$ of retained sites such that
~~~math
 \begin{aligned}
 |D\cap S|&\le |S|-2\dim K_S\quad(S\subseteq M),\\[2pt]
 |D|&=m-2(k-5),\qquad K_D=0,\\[2pt]
 M_i:=|D\cap U_i|&\ge\lambda i+(\lambda-2)\mathbf 1_{U_i\not\subseteq D}.
 \end{aligned}                                                       \tag{B}
~~~
Indeed $f(S)=|S|-2\dim K_S$ is nonnegative by the support bound. It is submodular since $K_{S\cap T}=K_S\cap K_T$ and $K_S+K_T\le K_{S\cup T}$. So is $f^+(S)=\min_{T\supseteq S} f(T)$, by taking a union and intersection of minimizers. This function is monotone, starts at zero and increases by at most one per site. Order the sites by first occurrence in the $U_i$, with any remaining sites last. Retain a site when it increases $f^+$ on the successive prefixes. This gives equality $|D\cap S|=f^+(S)$ on prefixes and the upper bound $|D\cap S|\le f^+(S)$ on all sets by diminishing returns. Apply this to $M$ and $D$. For a minimizer $T\supseteq U_i$, the space supported on $T$ includes $i$ independent lifts modulo $K_T$. Thus $M_i=f(T)\ge\lambda i+(\lambda-2)\dim K_T$. If a site of $U_i$ was lost, $\dim K_T>0$ since $f(T)<|U_i|$.

Write $w_a=|D\cap a|$, $u_i=M_i-M_{i-1}$. By (B), $w_a\le e_a$ and every mask in layer $i$ has $w_a\ge u_i$.

## 2. Up to four sites per dimension

We prove (8), using [verify_five.py](verify_five.py) for the finite comparisons.

For $\lambda<2$, the mean-one random variable in Section 3.2 depends on at most five random bits. Its positive fraction is at least $1/32$. For $k\ge9$ we have $2^k F^m\ge2^9 F^{17}>32$ since $m\le2k-1$ and $2F^2>1$. For $k=7,8$, test the same condition first. Otherwise compare $2^k F^m$ with
~~~math
      1+31\max\{2^{2d-w}:0\le d\le k-5,\ 1\le w\le m,\ kw\ge m(1+d)\}.
~~~
This bounds the second moment by (10). Only $(k,m)=(7,9)$ needs a refinement. The 31 nonzero masks have total weight $16m=144$ because every site is full. At least four have weight above four since $31\cdot4+3\cdot5<144$. Their variance terms are at most $1/2$ and the rest at most one. Thus the second moment is at most $30<2^7 F^9$.

For $2\le\lambda\le4$, apply (B). The sum of the variance bounds in layer $i$ is at most
~~~math
 \min\left(2^{i-1-\max_{j\le i}u_j},\;
            2^{-u_i}\prod_{j<i}(1+2^{-u_j})\right).
~~~
The first bound follows from the greedy order. For the second use $2^{-w_a}$ on all masks of the layer. On the $u_j$ retained sites first covered by row $j$, the weight depends only on bits $j$ and higher. Toggling bit $j$ exchanges $b$ and $u_j-b$ and $2^{-b}+2^{b-u_j}\le1+2^{-u_j}$. Sum out bits $1$ through $i-1$ in order.

For $\ell\le\lambda\le h_0$ enumerate up to five increments in $0,\ldots,9$ with $M_i\ge\ell i$, imposing $M_5\ge10+7(\ell-2)$ if $p=5$ by (B). At a first increment of at least ten in position $i$, charge at most $(32-2^{i-1})2^{-10}$ from that layer onward. The comparison uses denominator $2^{45}$ and includes the leading one in (10).

| $\ell$ | $h_0$ | Strict upper bound for the second moment | Required upper bound |
| ---: | ---: | ---: | ---: |
| 2 | 3 | 4.14 | $(2F^3)^7$ |
| 3 | 3.75 | 1.92 | $(2F^{3.75})^7$ |
| 3.75 | 4 | 1.48 | $(2F^4)^7$ |

Each required bound is at most $2^k F^m$, as needed.

## 3. More than four sites per dimension

We will prove
~~~math
 \sum_{a\ne0}\rho^{|a|}\left(1+\alpha\frac{w_a}{|D|}\right)
       \sum_{g\text{ active at }a}x_g <1.                            \tag{C}
~~~
Here $x_g=\max(0,-y_g)$ as in (6). Use the following parameters. We have $\lambda>L$ and $|D|\ge n_0$ by (B) and $k\ge7$. The bound $1/\kappa>4.377$ is checked in [verify_checks.py](verify_checks.py).

| Case | $L$ | $n_0$ | $\alpha$ |
| --- | ---: | ---: | ---: |
| $4<\lambda\le1/\kappa$ | 4 | 25 | 0 |
| $\lambda>1/\kappa$ | 4.377 | 27 | 0.641 |

**Why (C) suffices.** In both cases $S_B/S_V>0$ in (5) whenever $S_V>0$, for every sign choice. This gives (8) in the first case and preserves the positive fraction in the second. In the last paragraph of Section 3.1 of [CHECKS.md](CHECKS.md), average (4) over $D$ instead of $M$. An active coset is absent at exactly $w_a$ sites of $D$, and inactive cosets contribute zero. With the scalar $R$ in (4), the resulting factor is $1-R+R w_a/|D|$. Since $R/(1-R)<0.641$, failure of the theorem contradicts (C). The proof of the Hadamard orbit statement is then unchanged.

### 3.1. Lists to be tested

Set
~~~math
        C(e,w)=(1+\alpha w/n_0)\rho^e,\qquad c(e)=C(e,e),\qquad
        H_j=1+\lfloor Lj\rfloor .
~~~
The cost of mask $a$ in (C) is at most $C(e_a,w_a)\le c(e_a)$, with $c$ decreasing. By (A), $e_a\ge5$ on nonempty active masks, and if $e_a<7$ then $d_a=0$. Let $b$ be the first row with a deleted coordinate, taking $b=p+1$ if there is none. If $p=5$, then $b\le5$ because $|M|-|D|\ge4$. Set $v_0=5$ and take
~~~math
 v_i=\max(v_{i-1},w_{a_i})\quad\text{also including }\min(7,e_{a_i})
                                  \text{ in the maximum if }i=b.
~~~
The following conditions give the enumeration in `profiles` in [five.cpp](five.cpp).

* $u_i\le v_i\le e_{a_i}$ by the greedy order and (B). Also $M_i\ge H_i$, with $M_i\ge H_{i+1}-2$ for $i\ge b$. Thus $M_i\ge v_i$ even at the extra threshold at $b$. In particular $u_1=v_1$, since $M_1\ge7$ if $b=1$.
* For $i<b$, $v_i=e_{a_i}=w_{a_i}$ because $K_D=0$. At $i=b$ with $v_i<7$, $e_{a_i}=v_i$ and the row loses at least one position, so $u_i<v_i$. If $v_i>v_{i-1}$ after the cut, or at the cut with $v_i>7$, the retained row has weight $v_i$.
* If $p=5$, $M_5=|D|\ge n_0$. Shorter prefixes require no such constraint.

Test all these lists through $v_i\le30$. For length five the goal is a strict bound of one. For every shorter list the goal is $0.997$. This covers longer weights since all masks outside the span of a prefix ending just before a first $v_i>30$ contribute together at most $31c(31)<0.002$. The empty prefix costs zero.

### 3.2. Bounding a layer before choosing columns

Before row $b$, every active mask has a unique active lift, since $K_D=0$. Its charge is at most $c(w_a)x_g$ if $w_a\ge v_i$, and zero otherwise. If $b>1$, let $t$ be $x_g$ for row one. Its own charge is at most $tc(v_1)$. Within each subsequent layer $i<b$, pair masks differing by row one. If their union has size below $H_2$, neither can be active, since either would supply two independent lifts together with row one. Otherwise let $A,B$ be the two charges with the $x$ factors omitted, including the cutoff $w_a\ge v_i$. The pair costs at most
~~~math
                         \max(A,B)+(1-t)\min(A,B).
~~~
Indeed if both masks are active, the three lifts sum to zero by $K_D=0$, so (6) bounds the other two $x$ values by $2-t$ in total. With an inactive mask the larger charge suffices. From row $b$ onward charge $c(\max(v_i,w_a))$ per mask. For fixed columns the resulting bound is affine in $t$, so one of the two endpoints must reach the goal if the true sum does. Both endpoints are tested, or a single test if $b=1$.

The function `layer` bounds this sum over the possible columns for one layer $i$. A column first appearing in row $j$ is zero above $j$ and one in row $j$. Condition on the choice of higher-index bits. If the current weight on later columns is $h$, the $u_j$ columns first appearing in row $j$ raise that weight to $h+s$ or $h+u_j-s$ according to bit $j$.

Maintain two functions of $h$, an unrestricted upper bound $A(h)$ and a bound $B(h)$ for the branch containing the prescribed basis row $a_i$. For $i\ge b$ start with $A(h)=c(\max(v_i,h))$ and use the same $B(h)$ for $h\le v_i$, excluding larger $h$ on the constrained branch. For $1<i<b$ start with the preceding pair formula, maximizing over $0\le s\le u_1$. In $B$ require $h+s=v_i$ and $h+u_1\ge H_2$. The first row before the cut is evaluated directly.

For each earlier bit $j$ in increasing order, skipping the first if already paired, replace $A(h)$ by
~~~math
           \max_{0\le s\le u_j}\left(A(h+s)+A(h+u_j-s)\right)
~~~
and use $B$ in the first summand only for the constrained version. These maxima allow independent column choices on different branches, so they give upper bounds. The answer is $B(u_i)$. Infeasible branches start at $-100$, which cannot be offset by the remaining at most 31 terms.

If the layer bounds can reach the goal, `extend` enumerates the retained columns up to permutation. At row $i$ each old column type splits into two types according to the new bit. Try every split satisfying the row weight constraints in Section 3.1, adding $u_i$ new columns. Recompute the mask weights by symmetric difference and apply the same endpoint test with these exact weights. Use the `layer` bounds on all remaining layers.

### 3.3. Testing the remaining lists

The following tests start afresh from individual charges, independently of the endpoint used to reach the list. For each mask write its true cost as $z_a X_a$, where $z_a$ is the current upper bound and $0\le X_a\le1$ (take $X_a=0$ at zero cost). In a triple of distinct masks $i,j,k=i+j$ we can use
~~~math
                            X_i+X_j+X_k\le2                         \tag{D}
~~~
if their union is contained in $D$, or its size is strictly below $3\lambda$. In either case, if all three masks are active, they have unique active lifts summing to zero. This follows from $K_D=0$ in the first case and the dimension bound on the union in the second. Then $X_a\le x_g$ for each lift and (6) applies. If any mask is inactive the inequality is automatic. Spending a common amount $q$ from the three coefficients therefore saves $q$ in the overall bound. Coefficients can be spent in parts as long as their balances remain nonnegative.

For $p<5$, `inspect` uses (D) within the prefix before $b$ on the individual charges of Section 3.2. For $p=5$ the number of deleted sites is $2(k-5)$, at most
~~~math
        d_* = 2\left\lfloor
        \frac{1000 M_5-5000 L-1}{1000 L-2000}\right\rfloor ,
~~~
since $M_5=m-2(k-5)$ and $m>Lk$. For each mask at or after the cut try every possible number $r\in[0,d_*]$ of its deleted sites, requiring $r\ge1$ for row $b$. With $s=w_a+r$, a cap on $d_a$ is
~~~math
    D_a=\min\big(\lfloor r/2\rfloor,\ \lceil s/L\rceil-2,\;
                                   \lfloor(s-v_i)/2\rfloor\big).
~~~
The three bounds follow from (B), the support bound and the greedy order. Use the largest $C(s-2D_a,w_a)$ over nonnegative caps. Discard a list with an impossible basis row. Apply (D) before the cut and when the retained union size plus $d_*$ is below $H_3$. For a triple the union size is half the sum of the three weights.

Every remaining case has $d_*=4$, checked explicitly. Thus $k=7$. The routine `columns` restores the four deleted columns in nondecreasing order, using every nonzero five-bit column with zeros before the cut and requiring some column to meet row $b$. Now $m=M_5+4$ and all supports are known. Replace the middle bound on $D_a$ by $\lfloor 7|a|/m\rfloor-1$ and include the bound
~~~math
              D_a\le\lfloor7|a\cup a_j|/m\rfloor-2
                         \quad\text{for each basis mask }a_j\ne a.
~~~
Indeed the union supports two independent lifts modulo $K_a$ if $a$ is active. A negative cap excludes activity. Use (D) again with the true union sizes. The code shares the coefficients among eligible triples of weights at most six first, then spends the remaining balances greedily.

Finally, if two distinct masks $a,a'$ are active,
~~~math
 d_a+d_{a'}\le
    \left\lfloor 7|a\cup a'|/m\right\rfloor-2+
    \left\lfloor 7|a\cap a'|/m\right\rfloor .
~~~
Apply the support bound to the sum of the two kernel spaces together with two lifts, then to their intersection. If the two caps violate this inequality, at least one normalized cost is at most $1/2$, since one multiplicity loses a factor of two or one mask is inactive. Spending $q$ from each balance saves $q/2$.

## 4. Reproduction

~~~sh
p=attacks/auto-S41673-three-state-capture
python3 -u scripts/run_capped.py --gib 1 --floor 10 "$p/verify_five.py"
tmp=$(mktemp -d)
python3 -u scripts/run_capped.py --gib 1 --floor 10 c++ -std=c++17 -O3 "$p/five.cpp" -o "$tmp/five"
python3 -u scripts/run_capped.py --gib 1 --floor 10 "$tmp/five"
~~~

The C++ check rounds all charges up in billionths, using $\rho<0.707106782$. At $e\ge80$ one tick suffices since the retained weight is at most 150. Savings are rounded down. The counts include lists reached at both endpoints.

| $L$ | Retained lists tested through four rows | Retained lists tested at five rows | Restored lists tested | Failures |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 0 | 97,085 | 12,391,577 | 0 |
| 4.377 | 24 | 838,786 | 9,171,063 | 0 |

The two inequalities in (C) complete the proof.
