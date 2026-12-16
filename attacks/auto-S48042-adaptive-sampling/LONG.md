# Shorter lists at 100, 128 and 150 copies

**16 December 2026.** We give explicit upper bounds for the unrestricted approximate stabilizer rank at Euclidean error $1/2$. We use products of the two nearest stabilizers. The columns of the three matrices are in [verify_long.py](verify_long.py). The matrices require only $n$ short integers each. The leading exponent is unchanged.

| Copies | Rescaled independent samples | Basis bound | Explicit list | Terms saved from basis bound |
|---:|---:|---:|---:|---:|
| 100 | 22,597,064 | 22,541,515 | **22,370,698** | 170,817 |
| 128 | 1,903,674,526 | 1,902,600,024 | **1,900,381,471** | 2,218,553 |
| 150 | 62,017,960,262 | 62,009,413,352 | **61,988,712,377** | 20,700,975 |

The comparison columns are from [Section 6](README.md#6-finite-bounds-at-euclidean-error-12) and the [basis construction](BASIS.md). The counts are sufficient. We make no optimality claim.

## 1. Choosing the next rows of a matrix

Let $G$ be a binary $d\times n$ matrix and write $L=2^d$, $K=\ker G$. Give each word $z$ a weight $w_z\ge0$, with $w_0=0$ and $Z=\sum_z w_z$. For uniform samples of the form $G^{\mathsf T}j$, the sum of squared character averages with these weights is $E(G)=\sum_{z\in K} w_z$. Define
~~~math
                     S(G)=Z-L E(G).
~~~
We want to increase $S(G)$. For a single new row $y$ the exact increase is
~~~math
             S\binom{G}{y}-S(G)
             =-L\sum_{z\in K} w_z(-1)^{y\cdot z}.                 \tag{1}
~~~
Indeed the new indicator on the old kernel is $(1+(-1)^{y\cdot z})/2$, and the new list length is $2L$.

**Completion rule.** Fix a subspace $A\le K$ and a linear map $f:A\to\mathbb F_2^s$. There is a matrix $Y$ of $s$ additional rows with $Y|_A=f$ and
~~~math
            S\binom{G}{Y}-S(G)\ \ge\;
                L\left(\sum_{z\in A} w_z
                        -2^s\sum_{z\in A\cap\ker f} w_z\right).      \tag{2}
~~~
Choose a uniform linear extension of $f$ to the whole space. For $z\in K\setminus A$, $Yz$ is uniform by extending a basis of $A$ through $z$. Its expected contribution to the difference is zero. The terms on $A$ are fixed. This proves (2), including for dependent prescriptions that give a well-defined $f$. It also works if $G$ already has redundant rows.

For the magic-state lists $w_z=t^{|z|}$ away from zero, where $t=3-2\sqrt2$. The short words have the largest weights. With a single row, minimizing the signed sum in (1) before multiplication by $-L$ amounts to choosing a parity that hits many heavy words. Equation (2) can certify a choice on a small span if one sums every weight in that span. In our search we instead scored a selection of short words, then verified the resulting matrices on the whole space. Summing just the selected terms need not give a bound.

For example, to search for short words, tabulate syndromes $Gz$ of words supported on at most four positions. Two entries with the same syndrome give a kernel word by addition. Every kernel word of weight at most eight splits in this way. For weights nine and ten we used several partitions into two halves, matching syndromes of words on four or five positions in each half. For a proposed new row $y$, changing the bits on a small set $D$ changes the signs according to $z|_D$. Grouping the signed weights by this substring and taking the Walsh transform gives the scores for **all** such changes. This is a search heuristic. The proof below uses only the final columns.

## 2. Verifying all terms with small memory

For the columns $g_i$ of $G$, the product with index $j$ uses the binary string $x_j=G^{\mathsf T}j$. Use ordinary binary indexing starting at zero. Write $\rho=1/\sqrt2$ and $F=(1+\rho)/2$. For $0\le b<d$, the only shell data required by the prefix recursion are
~~~math
  h_{b,k}=\#\{j:2^b\le j<2^{b+1},\ |x_j|=k\},\qquad
  W_b=2^{-b}\sum_{k=0}^n h_{b,k}\rho^k .
~~~
The Gray permutation $j\mapsto j\mathbin{\mathrm{xor}}\lfloor j/2\rfloor$ preserves every shell because it preserves the highest set bit and is invertible. At successive indices its images differ at exactly the position of the least significant one of the new index. Thus one pass with one current $n$-bit word and the $d$ rows of $G$ suffices to count all shells. This counts exactly $2^d-1$ nonzero indices, including any whose image is zero.

The [C++20 helper](shells.cpp) tabulates the images of the low 13 bits in ordinary order. It applies the Gray permutation only to the upper bits. This still preserves every shell, since the bottom shells are unchanged and each later shell has its highest set bit in the upper part. The largest image table uses 192 KiB. The largest test visits $2^{36}-1$ indices, so the running time is exponential. The Python alternative uses the Gray permutation on all bits.

In [Section 6](README.md#6-finite-bounds-at-euclidean-error-12), the full block of size $2^b$ has squared norm $V_b$ with $V_0=1$ and $V_{b+1}=(V_b+W_b)/2$. The tail of a prefix has inner product $W_b$ with the complete block before it, regardless of its internal weights of total mass one. Starting at the lowest set bit of the desired count, the verifier uses these values to combine each tail and complete block. Each mixing probability is rounded on the $2^{-48}$ grid. The coefficients and the final line projection are thereby specified by the columns and the requested count.

The rational calculation uses an upper bound for $\rho$ to bound the squared norm $D$ from above. It bounds the squared overlap $F^n$ from below. All coefficients are nonnegative. In each case it checks the strict rational inequality $3D<4F^n$, so that the squared error after rescaling is below $1/4$. No spectral-point input is used.

### Reproduction

Run from the root. The default option builds a temporary executable with a C++20 compiler. For a slower run without a compiler use the same command with `--python` appended.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S48042-adaptive-sampling/verify_long.py
~~~

The count for 150 copies is close to the threshold. The strict comparison uses exact fractions throughout. The printed decimal values are for orientation only.
