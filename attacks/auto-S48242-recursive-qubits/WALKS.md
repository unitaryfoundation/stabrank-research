# A face exponent below 0.367796

The [six-letter identities and cycle cancellation](CYCLES.md#1-local-identities) give an expansion on any graph of degree two or three. Here we change the graph and the count. We prove

~~~math
 c_F\le\frac{19\log_2 21+21}{284}=0.3677958839\ldots<0.367796.
~~~

## 1. The pattern

Join two trivalent vertices at port 0 with shift 1. On each side call ports 1 and 2 $A$ and $B$. Number the external ports of 19 pairs from 0 to 75 in blocks of four, in order $`A_L,B_L,A_R,B_R`$. Match consecutive entries in this list, reading two at a time.

~~~text
29 71   25 67   65 69   53 55   45 47   27 35   19 31
13  4   74  0   63 72    2 61   38 36   14 22   48 57   52 51   66 43    7 34
41 64   18 73   42  6   58 21   11 24   70  5   30  3   60 20    1 28   40 15
 8 56   37 62   39 12   26 59   49 46   44 17   68 75   16 50   33 54   32  9   10 23
~~~

Take $N$ copies of each pair. For each listed edge connect the two sets of $N$ ports by a uniform random bijection, independently across edges. Subdivide all copies of the first seven edges, the first line, once each. Use ports 0 and 1 of a bivalent vertex. Except on the internal edges of pairs, choose uniform independent shifts.

For any bijections, the expected number of words from the empty cycle set is

~~~math
 B_N=189^{19N}24^{7N}3^{-45N}=(21^{19}8^7)^N .
~~~

Indeed, the port-0 counts of $W$ are $(9,9,6)$, with shifted dot product 189. Each of the $45N$ external edges after subdivision contributes a condition with probability $1/3$.

## 2. Rerouting a double visit

Suppress the subdivision vertices. For a cycle entering a pair at local port $i$ and leaving at $j$, with no other visit, the count is the entry $`T_{ij}`$ of

~~~math
 T=\begin{pmatrix}
 0&30&9&18\\[2pt]
 48&0&18&36\\[2pt]
 9&18&0&30\\[2pt]
 18&36&48&0
 \end{pmatrix}.
~~~

For a visit on one side, entering at $A$ or $B$ uses $`D_{21}`$ or $`D_{12}`$, with port-0 counts $(2,2,0)$ and $(2,2,2)$. Taking shifted dot products with the counts of $W$ gives 30 and 48. A visit across the internal edge costs a product of list sizes.

With two visits each side connects its own two ports, since the cycles are vertex-disjoint. Let $i,k$ be the incoming ports on the left and right, and $j,l$ the remaining ports on their respective sides. The shifted dot products give counts

~~~math
 (C_{ik})=\begin{pmatrix}4&8\\8&12\end{pmatrix},\qquad
 189 C_{ik}\le T_{ij}T_{kl}+T_{il}T_{kj}.
~~~

The four margins are 468, 252, 252 and 360. After division by the empty-set count, we may bound a double visit by summing both routings, using $`T_{ij}/189`$ per transition. The second routing need not be a valid original cycle set. It enters only in the upper estimate.

A traversed external edge saves a factor $1/3$. On a subdivided edge the new vertex costs $3/24$ and saves one further factor $1/3$. Thus a step entering at $i$, leaving at $j$ and following the external edge has weight $`T_{ij}/63`$ times a factor $3/8$ if the edge was subdivided.

## 3. The walk matrix

Let $`\pi`$ be the matching on 76 ports. Put $`f_s=3/8`$ if port $s$ is on a subdivided edge and $`f_s=1`$ otherwise. For $`h=0,4,\ldots,72`$ and $`0\le i\le3`$ define

~~~math
 (Ku)_{h+i}=\sum_{j=0}^3\frac{T_{ij}}{63}f_{h+j}u_{\pi(h+j)} .
~~~

All entries of $504K$ are integers. Start at $`u=10^6\mathbf1`$ and replace $u$ by $`\lceil Ku\rceil`$ coordinatewise 4,096 times. The largest entry is 711,087. The check in [walks.py](walks.py) takes only integer arithmetic. By positivity and upward rounding,

~~~math
 \|K^{4096}\|_\infty\le 0.711087.
~~~

In particular $`\operatorname{tr}(K^k)`$ decays exponentially.

## 4. Bounding the total number of words

Fix the bijections. Consider directed closed walks on the matched copies that use each external edge at most once, counting both directions together. Count walks up to cyclic rotation. Let $`w_C`$ be the product of step weights of a walk $C$ and $Z$ the sum of these weights.

After the two-visit estimate each term is a collection of such walks. The collection determines the oriented external edges used and the routing at each pair. Before rerouting, two visits must stay on their respective sides. Thus we have kept the original choice as well as the choice of routing. Dropping all compatibility conditions between walks gives

~~~math
 \frac{\mathbb E_{\rm shifts}[\text{word count}]}{B_N}
 \le\prod_C(1+w_C)\le e^Z.
~~~

For $`1\le k\le N/2`$, fix a rooted closed walk of length $k$ in the pattern and one of the $N$ copies of its starting port. Expose the bijections one step at a time. To avoid reusing an edge the last step must use a fresh match. At least $N-k+1$ partners remain and at most one closes the walk. The chance of closing without repetition is at most $2/N$. For larger $k$ use the bound one. The sum of weights of rooted walks in the pattern is $`\operatorname{tr}(K^k)`$, so

~~~math
 \mathbb E_{\rm bijections} Z
 \le 2\sum_{1\le k\le N/2}\operatorname{tr}(K^k)
    +N\sum_{k>N/2}\operatorname{tr}(K^k)=O(1).
~~~

First fix bijections with $Z=O(1)$. For those bijections choose shifts giving at most $`O(B_N)`$ words. We never need a bound on the mean of $`e^Z`$ over the bijections.

The $19N$ pairs and $7N$ subdivision vertices leave $`(19\cdot12+7\cdot8)N=284N`$ physical qubits. Taking the logarithm of the list size and dividing by $284N$ proves the claim. The [mask calculation](WALK_MASKS.md) uses this bound for the eight Clifford images of the face state.
