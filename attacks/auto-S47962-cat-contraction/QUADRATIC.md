# Keeping the product of two savings

We strengthen the final step of [PRICES.md](PRICES.md) to
~~~math
                     c_T < 0.3945663948352.
~~~
This is a small change to the upper bound. In the earlier calculation we discarded a nonnegative product. This time we first bound the two factors, then use those bounds in a linear inequality. We use the same 23-site and 25-site blocks and the same control price $q=1.31506809$.

## 1. A sharper inequality

Use the multiplicative function $p$ with $p(T)=2^{c_T}$. As in [Section 2 of the price proof](PRICES.md#2-inequalities-for-the-25-site-states), $d_i=a_i-p(V_i)$ is the saving on a state with initial estimate $a_i$. In one row trim two states to $U,W$ of costs $a,b$. Omitting terms cannot increase the saving, so
~~~math
    (a-d_i)_+\le p(U),\qquad (b-d_j)_+\le p(W).
~~~
The product expansion of the earlier proof gives, for initial cost $J$ and selected children $k$ of multiplicities $N_k$,
~~~math
        (a-d_i)_+(b-d_j)_+\le p(U\otimes W)
                       \le J-\sum_k N_k d_k.                         \tag{1}
~~~
In particular a row with $i=j$ gives
~~~math
          d_i\ge\frac{a+b-\sqrt{(a-b)^2+4J}}2.                         \tag{2}
~~~
Indeed, below this smaller root both factors are positive and their product is greater than $J$. We can use every such row, regardless of whether its multiplier in a later test is positive.

Suppose we know $0\le l_i\le d_i$ and $0\le l_j\le d_j$. Put $u=\min(a,l_i)$ and $w=\min(b,l_j)$. Then
~~~math
  \boxed{(b-w)d_i+(a-u)d_j-\sum_k N_k d_k
                         \ \ge\ ab-J-uw.}                            \tag{3}
~~~
When $d_i\le a$ and $d_j\le b$, insert $d_i d_j\ge u d_j+w d_i-uw$ into (1). If $d_i>a$, the two positive terms on the left of (3) already total at least $(b-w)a+(a-u)w=ab-uw$. This also works with the roles reversed. The earlier inequality used $u=w=0$.

## 2. Improving the bounds on the factors

Let $M_i$ be the number of occurrences of each root in the 23-site block, with $M_i=0$ for children. We exclude the two roots handled by masks. It suffices to prove
~~~math
            S=\sum_i M_i d_i\ge S_0,
            \qquad S_0=2382970000\cdot 3^{48}/10^{12}.
~~~
Assume $S<S_0$. Starting with zero and the bounds (2), we use three stages of auxiliary tests, then a final test. Each test takes a nonnegative combination of (3), giving $\sum_i C_i d_i\ge H$. Choose one index $h$ and a number $t>0$. Write $`e_i=C_i-M_i-t\,\mathbf 1_{i=h}`$. Using both endpoints of $l_i\le d_i\le a_i$ gives
~~~math
 H \le S+t d_h+L,\qquad
 L=\sum_i\left[(e_i)_+a_i-(-e_i)_+l_i\right].
~~~
Thus $d_h\ge(H-L-S_0)/t$. A positive excess coefficient costs its upper estimate. A negative coefficient credits the lower bound already proved. This second part helps when the current lower bounds exceed those used to choose the multipliers. All tests in one stage use the same input lower bounds. Each output is rounded down. We take the maximum with the old bound after the stage.

For the final test put $t=0$. The combination gives $S\ge 2383006516\cdot 3^{48}/10^{12}$ **under the assumption** $S<S_0$, a contradiction. Only $S\ge S_0$ follows without that assumption. The difference between these two numbers is slack in the verification.

## 3. Certificate

The [data](quadratic.json) consist of two lists.

1. Each of 797 product rows has the form $[i,j,D,E]$, with references, scale factors, trimming and selected children exactly as in [Section 3 of PRICES.md](PRICES.md#3-verifying-the-table). There are 560 distinct input states. Of the 797 pairs, 84 are between roots, 12 between a root and a child, and 701 between children.
2. The tests form four groups of sizes 28, 31, 31 and 1. A test $[h,\delta,k,L']$ copies multiplier vector $k$, then overwrites entry $j$ by $u$ for each $[j,u]$ in $L'$. Start with vector zero consisting entirely of zeros. Append each decoded vector in order. Here vector and entry indices start at zero, whereas the parent references in the product list start at one. Divide every multiplier by $9\cdot 10^{16}$ and take $t=\delta\cdot 3^{23}/10^{16}$. The last test has an empty reference and $\delta=0$.

The [verifier](verify_quadratic.py) multiplies prices by $G=10^8$, with products scaled by $G^2$. For (2) it uses one plus the integer square root of the scaled radicand and rounds the result down in units of $1/G$. For each auxiliary test it uses the indicated value of $t$ and again rounds the bound down in the same units. It accounts for both positive and negative $e_i$, including for children. The first pass gives 374 positive starting bounds. The 90 auxiliary tests each increase one bound. The choice of multipliers came from linear programs, which play no role in the verification.

## 4. Return to the T exponent

Replace the saving of Section 3.1 of PRICES.md by $S_0$. Keep the extra corrections of Section 23 of the [main proof](README.md) and the fixed endpoint of Section 21. With $x=2^{c_T}$ this gives
~~~math
 \begin{aligned}
 x^{193}&\le x(B-qD)+qD,\\[2pt]
 B&=1278664614443428216950380764091/20000000,\\[2pt]
 D&=314690103538836721280.
 \end{aligned}
~~~
As before $x^{192}$ is increasing and $B-qD+qD/x$ decreasing. The base-two logarithm of the positive root lies between $0.3945663948350$ and $0.3945663948352$.

Run from the root of the research repository using the Python standard library.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S47962-cat-contraction/verify_quadratic.py
~~~
