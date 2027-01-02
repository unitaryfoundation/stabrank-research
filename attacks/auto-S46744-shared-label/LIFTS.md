# Five cases for a one-qubit map into three parties

A common way to lower-bound exact stabilizer rank is to send each qubit through a linear map and compare the resulting tensor with all possible stabilizer outputs. We classify the gains possible when the Choi vector is a stabilizer state. The full Pauli configuration accounts for three cases, one for each choice of party. The only other candidates are two weighted matrix multiplication tensors of format $4\times4\times4$.

This reduces a search over arbitrarily large output registers to five numbers at each spectral point. It leaves the best known lower exponent unchanged.

## 1. The optimization

Fix a complex tripartite spectral point $\phi$ as in S41561. Put $t=d(B,C)$, $u=d(A,C)$, $v=d(A,B)$ and $s=t+u+v$. Thus a bit shared by $B,C$ has value $2^t$, and a bit shared by all three parties has value 2. Use binary logarithms.

Allow any nonzero linear map $L$ from one qubit to three qubit registers such that
~~~math
           |0\rangle L|0\rangle+|1\rangle L|1\rangle
~~~
is proportional to a stabilizer state. This includes stabilizer ancillas, Clifford circuits and stabilizer postselection. Conversely, a Bell projection against the input leg of that vector implements $L$ up to scale. We disregard nonzero scalar factors throughout.

For one map per qubit put $D=L_1\otimes\cdots\otimes L_n$, grouping all outputs by party. Define
~~~math
 K(D)=\max_{\sigma\ {\rm stabilizer}}\phi(D\sigma),\qquad
 g(D)=\frac1n\log\frac{\phi(DT^{\otimes n})}{K(D)} .
~~~
A zero numerator gives $-\infty$. Applying $D$ to a shortest stabilizer expansion gives $g(D)\le n^{-1}\log\chi(T^{\otimes n})$ by subadditivity.

Define the full Pauli map on $A$ and the parity map on a triangle by
~~~math
\begin{aligned}
 L_A(\psi)&=\sum_{b,z\in\mathbb F_2} X^bZ^z\psi\otimes|b,z\rangle_B|b,z\rangle_C,\\[2pt]
 W(\psi)&=\sum_{x,y,z\in\mathbb F_2}\psi_{x+y+z}
              |x,y\rangle_A|x,z\rangle_B|y,z\rangle_C.
\end{aligned}
~~~
All sums in bit subscripts are in $\mathbb F_2$. Write $W_a=W((1,a))$, $\zeta=e^{i\pi/4}$ and $r=\sqrt2-1$. Put $p_J=\log\phi(L_J(T))-1-d(K,N)$ when $K,N$ are the two parties other than $J$.

**Theorem.** For every $n\ge1$, the largest possible $g(D)$ is
~~~math
 \max\left\{
 \begin{array}{l}
 0,\\[2pt]
 p_A,\quad p_B,\quad p_C,\\[2pt]
 \log\phi(W_\zeta)-\max(2,s),\quad
 \log\phi(W_r)-\max(2,s)
 \end{array}\right\}.
~~~
One repeated map attains the maximum. The formula allows entangled stabilizers in $K(D)$. It applies to separate maps on the inputs. A map acting jointly on several input qubits is a further possibility.

## 2. Exact stabilizer costs

Both displayed maps have stabilizer Choi vectors. For $L_A$, prepare uniform control bits, apply controlled Paulis and copy the controls. For $W$, adjoin two uniform bits $x,y$, replace the input bit $\ell$ by $z=\ell+x+y$, then copy each of $x,y,z$ to the required registers.

For the full Pauli map a stabilizer has $2^n$ orthogonal Pauli images up to phase, each with multiplicity $2^n$. Indeed its stabilizer group gives the cosets, and Paulis outside that group have zero expectation. Absorb phases at $B$ and permute the labels at $B,C$. The result is a common label of size $2^n$ and a separate $BC$ label of the same size. This gives $K(L_A^{\otimes n})=2^{(1+t)n}$.

For the triangle the stronger statement is useful.

**Lemma.** If a stabilizer has computational support of dimension $d$ over $\mathbb F_2$, its image under $W^{\otimes n}$ is locally Clifford equivalent to $d$ ordinary triangles of Bell pairs and $n-d$ copies of the four-level GHZ state.

**Proof.** The amplitudes on the affine support are a common scalar times $i^{q(h)}$, where $q$ has linear terms modulo four and even quadratic terms (S0001). Take $q$ on ambient bits by extending the support coordinates. Translate one edge to remove the affine offset, and discard the constant phase. For three strings,
~~~math
 q(x+y+z)=q(x+y)+q(x+z)+q(y+z)-q(x)-q(y)-q(z)\pmod 4.
~~~
The polar form of $q$ is bilinear, which gives this identity directly. Each term on the right uses two labels held by a single party. Remove these phases by local diagonal Cliffords.

Apply the same invertible binary change of coordinates at the two ends of each edge, bringing the support to a coordinate subspace. In a free coordinate all three labels are independent, giving the Bell triangle. In a constrained coordinate $x+y+z=0$, each of the three pairs determines the same two bits. Each party can therefore relabel its register to give the four-level GHZ state. This proves the lemma.

The log value is $ds+2(n-d)$. The inputs $|+\rangle^{\otimes n}$ and $|0\rangle^{\otimes n}$ attain the two endpoints. Hence
~~~math
                  K(W^{\otimes n})=2^{n\max(2,s)}.
~~~
Precomposing with a Clifford does not change either maximum.

## 3. Reducing an arbitrary stabilizer map

A rank-one map gives a fixed output ray and hence $g(L)\le0$. Otherwise the input leg of its Choi state is maximally mixed. The two computational slices are orthogonal stabilizers related by a Pauli. To see this, measure that leg in the computational basis and use a stabilizer generator with $X$ or $Y$ there to exchange the two outcomes. Absorb any fourth-root phase into an input Clifford.

Apply the [Bravyi–Fattal–Gottesman normal form, Theorem 5](https://arxiv.org/pdf/quant-ph/0504208#page=8) to the first slice, after removing local stabilizer factors as in S41567. It is a product of local zero bits, Bell pairs on the three edges and shared GHZ bits. The other slice has a Pauli applied to this product.

If any local zero bit flips, a single party can distinguish the two slices coherently. A local diagonal map then sends the output on $|+\rangle$ to the output on any desired input, so monotonicity gives no gain. Discard all remaining local factors.

Move the Pauli on each bundle of Bell pairs to one end by transposition. On any nontrivial bundle a Clifford at one end and its complex conjugate at the other preserve the Bell pairs and turn the Pauli into $Z$ on just one bit. All unused pairs and any other fixed tensor factors cancel in the ratio.

On the GHZ factors, subtract the shifts at $C$ from all three shifts. Combine the signs at the three parties into one character. Up to input phases the result is
~~~math
 \sum_{\ell,h,x,y,z}\psi_\ell
 (-1)^{\ell(f\cdot h+x+y+z)}
 |h+\ell d,x,y\rangle_A |h+\ell e,x,z\rangle_B |h,y,z\rangle_C .
~~~
Here $h,d,e,f$ are bit strings of the GHZ length. Each edge bit is either present and summed or absent and set to zero.

### Removing phases

If the GHZ shifts at the ends of an edge differ, pick a coordinate where they differ. The two local values at that coordinate sum to $\ell$. Applying a controlled sign between the edge bit and that coordinate at both ends removes the sign for that edge.

If some shifts differ, permute the parties so $d\ne0$, taking $C$ as the reference again. The sign from $f$ can also be removed. For $d_i=1$ use opposite $S$ powers at $A,C$, since
~~~math
                  i^{h_i-(h_i\mathbin\oplus\ell)}
                  =i^{-\ell}(-1)^{h_i\ell}.
~~~
Absorb $i^{-\ell}$ in the input. For $d_i=0$ choose $j$ with $d_j=1$ and apply a controlled sign between $i,j$ at both $A,C$. This gives $(-1)^{h_i\ell}$.

### Two independent shifts

All three edge signs disappear. Simultaneous changes of basis make $d,e$ the first two unit vectors. Apart from unchanged factors the three registers are
~~~math
             (h_1+\ell,h_2),\qquad(h_1,h_2+\ell),\qquad(h_1,h_2).
~~~
Set $x=\ell+h_1+h_2$, $y=h_2$ and $z=h_1$. Party $A$ can read $(x,y)$, party $B$ can read $(x,z)$ and party $C$ can read $(y,z)$. This is exactly $W(\psi)$.

### One independent shift

After a permutation only $A$ shifts, in a single coordinate. Only the $BC$ sign can remain. If it is present the vector at $A$ for fixed $h_1,z$ is $X^{h_1}Z^z\psi$, giving $L_A$. If it is absent, a local map on $A$ sending $|h_1\rangle$ to $X^{h_1}\psi$ suffices to obtain the output from that on $|0\rangle$.

### No shifts

With at most two active edges, one party sees every term of $f\cdot h+x+y+z$. A diagonal map on that party sends the output on $|0\rangle$ to the required output. With three active edges, replace $x$ by $x+f\cdot h$ at both ends of $AB$. The shared bits factor out. Summing over $\ell$ leaves $W(H\psi)$, where $H$ is a Hadamard.

## 4. Why just five cases suffice

A Clifford on the input of $L_A$ only permutes the Pauli labels and gives local transformations. For $W$, flipping one edge inverts the ratio of the two amplitudes. Multiplying the ratio by $i$ is local because
~~~math
         x\oplus y\oplus z=x+y+z-2(xy+xz+yz)+4xyz
~~~
as ordinary integers. The Bloch vector of a Clifford image of T has one zero coordinate and two coordinates of magnitude $1/\sqrt2$. Its amplitude ratio is therefore $\zeta$ or $r$, up to powers of $i$ and inversion. Both occur.

For the upper bound in the theorem, product stabilizer inputs give $K(D)\ge\prod_i K(L_i)$. Multiplicativity on the numerator and the case analysis prove the claim. For attainment use the repeated maps of Section 2 or a trivial local map for zero. In particular, no choice of different encodings on the individual qubits improves this optimum.

## 5. What to test next

The parity identity shows that $W_a$ for $a\ne0$ is locally equivalent to ordinary $2\times2$ matrix multiplication with only the $(1,1,1)$ coefficient changed to $a^4$. The factors $a^{x+y+z}$ and $a^{-2(xy+xz+yz)}$ are invertible local diagonal scalings. Thus the two coefficients to test are $-1$ and $17-12\sqrt2$.

**An eight-cycle.** For the first case Hadamards at both ends of the $BC$ edge change the sign $(-1)^{xyz}$ into the constraint $u+v=xy$ on the two new bits. Put
~~~math
 a=x\oplus y,\qquad b=-x-2u,\qquad c=-y-2(v\oplus y)
~~~
with $b,c$ taken modulo four. Then $c=b+a$. The resulting tensor is
~~~math
 \sum_{a=0,1}\sum_{b\in\mathbb Z_4}
       |a,b\bmod2\rangle_A |b\rangle_B |b+a\rangle_C .
~~~
Discarding the parity bit by a local linear map gives the cycle pencil $M_4$ in [PENCIL.md](PENCIL.md).

**A restriction on the spectral point.** Suppose $\phi$ extends to a fourth party $O$ whose three distances to $A,B,C$ sum to $s/2$. Connect each party to $O$ by one four-level shared label. Applying a linear functional at $O$ produces any tensor of format $4\times4\times4$. Its log value is therefore at most $s$. Neither weighted case gives a positive exponent at such a point. Any gain here requires a point without this extension.

The finite checker [verify_lifts.py](verify_lifts.py) tests 4,680 choices of the shifts, character and active edges through three GHZ bits. It also checks the stabilizer costs on all 1,146 stabilizers of one to three qubits and the eight-cycle relabeling. The proof above treats arbitrary register sizes.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S46744-shared-label/verify_lifts.py
~~~
