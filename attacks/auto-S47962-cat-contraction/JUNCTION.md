# Putting the last phase at the join

The projection in [Section 21](README.md#21-using-the-fixed-end-to-absorb-the-last-t) turns a 194-qubit cat into 193 copies of $T$. We move it from the outer end of the 23-site path to the last site before the 25-site path. This preserves the saving on the first path. Whenever the last letter of the first path is $A$, we can also put the phase on the second path. With the same 797 product identities as in [Section 25](QUADRATIC.md), this gives
~~~math
                              c_T<0.394562728796 .
~~~
The proof is unconditional. The key point is to account for the position of the phase throughout each product identity.

## 1. The two ports

Use an admissible $p$ attaining $p(T)=x=2^{c_T}$ as in [PRICES.md](PRICES.md). Every one-qubit state costs at most $q=1.31506809$ by Section 22. We may suppose
~~~math
 x\ge r=1.31454,
~~~
since $\log_2 r<0.39456$. Put $D=\operatorname{diag}(1,\zeta^{-1})$. Then $p(DV)\le x p(V)$ for a gate on any one qubit. Indeed take $S^\dagger T$, add the data bit into it by a CNOT and postselect the ancilla at zero.

On the last site of the 23-site path let $a$ be a free physical bit and $b$ the distinct bit joining it to the 25-site path. Write $c$ for the incident bit of the latter. Apply $\langle0|+\zeta^{-1}\langle1|$ at $a$. The joined target before this projection is $C_{194}$, symmetric on the remaining physical bits. The missing bit is fixed by parity, so this gives $T^{\otimes193}$.

First consider the separate 23-site corrections with direction $G(w)$ from Section 13. Expand the path towards the join using Section 9, with $a$ as the final designated outgoing bit. There are enough ports. In (12) the incoming bit and $a$ are two of the four fixed bits of the last summand. In (14) set bit 1 to $a$. The join at $b$ is applied after the expansion. The fixed count at $a$ is still $g_{23}=P_{22}$. Hence the saving of Section 21, divided by $x$, is still
~~~math
          q(1-1/x)D_0,\qquad D_0=314690103538836721280.            \tag{1}
~~~

Now take one of the **other** terms, a literal word $t$ of length 23 times a state $V_z$ on the second path. If its last letter is $A$, the bits $a,b$ agree on its entire support. The diagonal join $\langle00|-i\langle11|$ on $b,c$ also requires $b=c$. Thus we may replace the projection on $a$ by $\langle0|+\langle1|$ and act on $V_z$ with $D$ on $c$. The two maps agree term by term, for every vector on the second path. The operation left on the first word is now a stabilizer map.

For the label $z$ of the first word, put $`m_z=\#\{t:z(t)=z\}`$ and let $m_z^A$ count those ending in $A$. The scales in the label definitions at lengths 22 and 23 agree. Appending $A$ does not change a label, so $m_z^A$ is the length-22 count. Write $\theta_z=m_z^A/m_z$.

## 2. The cost on the second path

For each $\theta\in[0,1]$ set
~~~math
          p_\theta(V)=(1-\theta)p(V)+\theta\,p(DV)/x.
~~~
We use $D$ at $c$, before the join with the first path. Each literal on the second path costs at most one under this function. It is subadditive. The preceding calculation gives a total cost of at most $xm_z p_{\theta_z}(V_z)$ for all the words of label $z$ together with $V_z$.

Write $H(f)$ for a correction in direction $f$ on 25 sites and $N(f)$ for its price in [Section 2 of PRICES.md](PRICES.md#2-inequalities-for-the-25-site-states). Call a direction general if it lies off the axes and diagonals. For such $f$,
~~~math
          p_\theta(H(f))\le qP_{25}-\theta q(1-1/r)P_{24}.         \tag{2}
~~~
Expand from the opposite end of the 25-site path, designating $c$ as the last outgoing bit. The alternating signs may start with either sign by mirroring. Of $P_{25}$ paired branches, $g_{25}=P_{24}=12586269025$ have $c$ fixed in each of the two orientations. If their values are $j,1-j$, applying $D$ multiplies the two coefficients by $\zeta^{-j},\zeta^{-(1-j)}$. Their ratio is still a one-qubit control of price at most $q$. On the other branches use the ordinary bound $xq$ with the gate. Dividing by $x$, averaging and using $x\ge r$ gives (2). For all other directions just use $p_\theta(H(f))\le N(f)$.

## 3. Products with two different probabilities

A mixture $p_\theta$ need not itself be multiplicative. For a product with parameters $\theta,\eta$ take **independent** bits $i,j$ with these probabilities and define
~~~math
        P_{\theta,\eta}(Z)=
        \mathbb E\left[\frac{p((D^i\otimes D^j)Z)}{x^{i+j}}\right].
~~~
Here $D$ acts at the marked port of each path. This function is subadditive and satisfies
~~~math
                P_{\theta,\eta}(U\otimes W)=p_\theta(U)p_\eta(W).
~~~
These are precisely the properties used in the product expansion. A child multiplying a literal in the first coordinate retains the second coordinate's parameter $\eta$. In particular a self-pair may use independent bits even though the two parameters agree. The variables $i,j$ implement an algebraic average in a price bound. No random projection is needed in the decomposition.

To see explicitly why the estimates continue to hold, put $d_i=a_i-p_{\theta_i}(V_i)$ with the revised initial estimates $a_i$. Omitting literals of total cost $a_i-a$ leaves a state $U$ with $`p_{\theta_i}(U)\ge(a-d_i)_+`$. Do the same in the other coordinate. Evaluate the product expansion from PRICES.md by $`P_{\theta_i,\theta_j}`$. Its control product costs at most the product of the revised bounds. Each literal times a control or a whole child costs at most the revised bound in the surviving coordinate, with the child's saving deducted if it was selected. Thus
~~~math
             (a-d_i)_+(b-d_j)_+\le J-\sum_k N_k d_k.
~~~
All the bounds in [QUADRATIC.md](QUADRATIC.md) now apply to these variables.

## 4. Calculation

At each root reduce the price of a general correction by
~~~math
       \Delta_z=10^{-8}\left\lfloor 10^8\theta_z q(1-1/r)P_{24}\right\rfloor .
~~~
Pass this discount to children in the second coordinate, including children whose own starting direction is special. It is used whenever a **general** direction occurs on that coordinate. Keep the two mask groups of Section 23 separate as before. Neither has a general starting direction. The number of eligible first words in the general roots is $7359290336$ and the direct reduction is
~~~math
        \sum_{z:\,F(z)\ {\rm general}}m_z\Delta_z
                 =45541076234654432692209973/1562500.
~~~

Use the same [product table and multipliers](quadratic.json) with the revised prices. There are 372 positive starting bounds and three stages with 26, 29 and 31 improvements. With $S_0=2407932000\cdot 3^{48}/10^{12}$ the last test under $S<S_0$ gives $S>2407973360\cdot 3^{48}/10^{12}$, a contradiction. Deduct only $S_0$. This **replaces** the product saving of Section 25. After the direct reduction, the two mask savings and this replacement, the total before (1) is
~~~math
                     B=15975523325857286779751203651137/250000000.
~~~
Consequently
~~~math
               x^{193}\le x(B-qD_0)+qD_0 .
~~~
On dividing by $x$, the left side increases and the right side decreases. Rational bisection places the logarithm of the positive root between $0.394562728794$ and $0.394562728796$. This also covers $x<r$.

The [verifier](verify_junction.py) reuses the product calculations of [verify_quadratic.py](verify_quadratic.py) and takes no optimizer input beyond the earlier certificate.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_junction.py
~~~
