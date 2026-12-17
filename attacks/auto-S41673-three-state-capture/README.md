# Capture by triples and by stabilizers on small blocks

Sections 1–5 address arbitrary triples. Sections 6–7 give exponential lower bounds for restricted decompositions of any length. Section 8 proves the sharp capture bound for any two choices per block, including all fifteen single-qubit pairs. Section 9 improves all three exponents from Section 7.

[CHECKS.md](CHECKS.md) bounds stabilizer fidelity after projecting a magic product onto the common eigenspace of up to six Pauli checks. [FIVE.md](FIVE.md) extends its sharp capture bound to **five** independent Hadamard masks on any stabilizer. With full support in the Y basis, **six** are covered by CHECKS.md. [ORBITS.md](ORBITS.md) has a separate argument through three masks and handles arbitrarily many masks if the starting fidelity exceeds $0.4437 F^n$.

[Two lists](TWO_LISTS.md) proves that adding **any one product stabilizer** to any selection of the nearest products preserves the sharp capture bound. More generally, take additional words that use non-nearest letters on a common set of qubits and nearest letters elsewhere. All four non-nearest letters are allowed on up to 64 changed qubits. [The theorem](TWO_LISTS.md) also handles arbitrarily many changed qubits with a restriction on how many use all four letters, and gives a separate criterion for entangled states.

**Three-site tests.** [THIRD.md](THIRD.md) improves the unconditional lower exponent for products of arbitrary single-qubit stabilizers from 0.16216436625 to **0.16283680550**. Projecting one more site onto the target preserves all surviving terms. The new estimate uses the extra constraint on the norm. The unrestricted bound is unchanged.

**Two-qubit tests.** [ERASURE.md](ERASURE.md) raises the lower exponent for products of arbitrary one-qubit stabilizers from 0.15630997461 in Section 9 to **0.16216436625**. It counts exactly how often testing both sites kills the same word twice.

**Further results.** [GENERATORS.md](GENERATORS.md) treats arbitrary overlapping bounded-weight generators and improves the matching and GHZ rates to 0.0609573476 and 0.0430199686. It includes an unconditional capture bound for stabilizer lists whose members may be entangled across every cut.

**Proposed proof, 15 December 2026.** NORM-BASED. This resolves the three-dimensional case of S41673. Put $F=\cos^2(\pi/8)$. For every three-dimensional span $W$ of stabilizer states and every $n$,
~~~math
   \|P_W T^{\otimes n}\|^2 < 3 F^n.                                \tag{1}
~~~
If a spanning triple contains a state of squared fidelity less than $F^n$, the factor $3$ can be replaced by **2.959**. The factor 3 is sharp as a supremum over all $n$. There is no asymptotic spectral input.

S41819 handles dimension two. S42741 and S42742 cover parts of dimension three. By S41671 a single failure of S41673 would lower the fixed-error upper exponent below $\log_2(1/F)$. Equation (1) excludes all triples as a source of that improvement. It also proves S41673 for **all** dimensions through eight qubits, extending the range through six in S41819. The general question stays open.

## 1. Phases relative to a nearest product state

We work in the Clifford frame given by $(I-iX)/\sqrt2$ on each qubit. The T state becomes, up to phase,
~~~math
 h=\sqrt F (|0\rangle+t|1\rangle),\qquad t=\sqrt2-1.
~~~
Write $y=F^{-n/2}h^{\otimes n}$, $b_s=\langle s|y\rangle$, $p_s=|b_s|^2$ for unit stabilizers $s$. We call a state **top** if, up to phase, it is a product with letters $|0\rangle,|+\rangle$. Give these products their positive phase, so $b_s=1$. Write $\theta=12-8\sqrt2$. S41819 gives $p_s\le\theta$ for every other state. As a check, Section 2 derives the relevant classification from its measurement argument.

**Lemma 1 (S48002).** Suppose $a$ is top and $\langle s|a\rangle>0$ is real. Then
~~~math
 |\operatorname{Im} b_s|\le 1/2,\qquad
 \operatorname{Re} b_s<0\ \Longrightarrow\ |b_s|\le 1/2 .
                                                                    \tag{2}
~~~

Apply Hadamards to make $a=|0^n\rangle$. They fix $h$. The stabilizer $s$ has linear support containing zero and a positive amplitude at zero. Choose $d$ pivot coordinates. In these coordinates the points of the support are $(x,Lx)$ with $x\in\mathbb F_2^d$. The conjugate amplitudes are $2^{-d/2}\phi(x)$ with $\phi(0)=1$ and
~~~math
 \phi(x+x')=\phi(x)\phi(x')(-1)^{B(x,x')}
~~~
for a symmetric bilinear form $B$. Indeed the $Z$-only stabilizers impose linear equations, and the translation parts of the stabilizers run through the whole solution space by dimension. Choose a stabilizer lift for each basis translation and form products of these lifts. The phase ratio under translation is its value at zero times the character given by the $Z$ part. This gives the displayed rule, symmetric by commutation.

Since $1+t=\sqrt2$,
~~~math
 b_s=\mathbb E_x\ \phi(x)t^{|Lx|},\qquad
 \Pr(x_i=1)=t/(1+t)
~~~
with independent bits. The factor $t^{|Lx|}$ is an average of characters of $x$, obtained by selecting each row of $L$ independently with probability $(1-t)/2$. A bit of bias $t/(1+t)$ is a mixture of zero and a fair bit, with fair-bit weight $2t/(1+t)$. Thus $b_s$ is a convex combination of uniform quadratic phase averages on coordinate subspaces, all with constant phase one. Multiplying by a character preserves the displayed rule.

For such an average $z$ on a space $V$, shifting one summation variable in $|z|^2$ gives
~~~math
 |z|^2=|V|^{-1}\sum_{w\in\operatorname{rad} B}\phi(w).
~~~
The sum vanishes unless the phase is trivial on the radical. Otherwise $|z|^2=2^{-\operatorname{rank}B}$. Rank zero gives $z=1$. In rank one the induced phase on the nonzero coset of the radical is $\pm i$, giving $z=(1\pm i)/2$. All other averages are in the disk of radius $1/2$. The convex hull of that disk and these three points has imaginary part in $[-1/2,1/2]$. Its part in the left half-plane lies in the disk, since every segment crossing the imaginary axis crosses inside the disk. This proves (2).

## 2. Alignment above one half

**Lemma 2 (S48003).** If $p_s,p_r>1/2$, then
~~~math
              \operatorname{Re}(\overline{b_s}\langle s|r\rangle b_r)\ge0.    \tag{3}
~~~

Here is the additional information from the proof of S41819. Up to a global phase, every non-top $s$ with $p_s>1/2$ has the form
~~~math
 s=H^A (|0^n\rangle+\lambda |u\rangle)/\sqrt2,\qquad
 u\ne0,\quad \lambda\in\{1,i,-i\},                              \tag{4}
~~~
where $H^A$ applies Hadamards in positions $A$. For products of single-qubit stabilizers this follows by inspection. A non-top letter has squared relative overlap $t^2$ or $(1+t^2)/2$, and two non-top letters give less than $1/2$.

Otherwise choose a maximally mixed site. Denote by $s_{X\pm},s_{Z\pm}$ the four normalized postselections on the remaining qubits, with the normalization in $p$ changed to $n-1$. The single-qubit identity $|h\rangle\langle h|=(I+(X+Z)/\sqrt2)/2$ and the two equal outcome probabilities give
~~~math
 p_s\le \frac{p_{s_{X+}}+p_{s_{Z+}}}{2\sqrt2}.
~~~
The omitted terms are $-(\sqrt2-1)(p_{s_{X-}}+p_{s_{Z-}})/(8F)$. If neither positive outcome is top, this is at most $\theta/\sqrt2<1/2$. Thus we may make one positive outcome $|0^{n-1}\rangle$ by Hadamards and take the measurement in the computational basis. The support is affine and has just one point with first bit zero. There are two points in all and their relative phase is a fourth root of unity. The value $-1$ gives $p_s<1/2$, proving (4). Conversely (4) gives $p_s=|1+\bar\lambda t^{|u|}|^2/2\le\theta$ unless $s$ is top, since $\lambda=1$ with $|u|=1$ is top. This also gives the induction for the bound from S41819.

For two states as in (4), use data $(A,u,\lambda)$ and $(A',u',\mu)$ and put $D=A\triangle A'$. Up to positive factors their overlap is
~~~math
 L=\sum_{\substack{a,b\in\mathbb F_2\\ a u_{D^c}=b u'_{D^c}}}
       \bar\lambda^a\mu^b(-1)^{ab\,u_D\cdot u'_D}.
~~~
We need the real part of $(1+\lambda t^{|u|})(1+\bar\mu t^{|u'|})L$. The first two factors each have argument of magnitude at most $\pi/8$. The pairs $(a,b)$ in the sum form a linear space. In dimensions zero and one, $L$ is either zero or has argument of magnitude at most $\pi/4$. The same holds in dimension two with odd dot product, since $1+\bar\lambda+\mu-\bar\lambda\mu$ is $2,0$ or $2\pm2i$. With even dot product $L=(1+\bar\lambda)(1+\mu)$, and each paired factor such as $(1+\lambda t^{|u|})(1+\bar\lambda)$ has argument of magnitude at most $\pi/4$. This proves (3). If one state is top, (2) suffices after choosing phases. A zero overlap is immediate.

## 3. An eigenvalue bound for triples

Let $G=(\langle s_i|s_j\rangle)_{i,j=1}^3$ be the Gram matrix of the three states. Write $D=n-\operatorname{rank}\bigcap_i G(s_i)$, using the signed stabilizer groups. The smallest stabilizer code containing all three states has dimension $2^D$.

**Lemma 3 (S48004).** Suppose $D\ge7$ and all three pairwise overlaps have modulus at most $1/4$. Then
~~~math
       (1-\sigma)I\preceq G\preceq \tfrac32 I,
       \qquad \sigma=\frac1{2\sqrt2}.                              \tag{5}
~~~

The upper estimate follows from row sums. Reorder and rephase so the overlaps with the first state are $x\ge y'\ge |z|$, both real and nonnegative, with $z=\langle s_2|s_3\rangle$. The lower estimate reduces by principal minors to
~~~math
 \sigma(1/8-x^2-(y')^2-|z|^2)+2xy'\operatorname{Re}z\ \ge\ 0.         \tag{6}
~~~
The moduli are zero or inverse square roots of powers of two. If $x\le1/\sqrt{32}$, row sums prove the lower estimate. For $x=1/4$ and $y'\le1/8$, (6) is at least $\sigma/32-1/128>0$.

In the remaining cases take $s_1$ by a Clifford to $|0^n\rangle$, and let $U,V$ be the linear supports of $s_2,s_3$. Write $x=2^{-\dim U/2}$ and $y'=2^{-\dim V/2}$. The common signed stabilizers are exactly $Z^w$ for $w\perp U+V$, so $D=\dim(U+V)$. By the amplitude description of Section 1,
~~~math
 z=xy'\sum_{w\in U\cap V}\phi(w)
~~~
with a quadratic phase equal to one at zero.

* If $x=y'=1/4$ then $\dim(U\cap V)\le1$. Thus $z/(xy')$ is 1 or one plus a fourth root of unity, so $2xy'\operatorname{Re}z\ge |z|^2$. This proves (6).
* If $x=1/4$, $y'=1/\sqrt{32}$ and $\operatorname{Re}z\ge0$, then $x^2+2(y')^2=1/8$ suffices. Otherwise the phase average has negative real part, so it has modulus at most $1/2$ by Section 1. Since $\dim(U\cap V)\le2$, we have $|z|\le2xy'$. Now (6) is at least $(3\sigma-1)/128>0$.

## 4. Proof of (1)

We prove the sharper bound
~~~math
  w=\|P_W y\|^2\le F^{-3}+27/20=2.958081\ldots
                     \quad\text{if a spanning triple includes a non-top state}.   \tag{7}
~~~
Here $y$ is the rescaled target from Section 1. For an independent triple and column $b=(b_{s_i})_i$ we have $w=b^*G^{-1}b$.

### 4.1. Small codes and close pairs

The code bound S4550 gives $w\le F^{-D}$, sufficient if $D\le6$. Henceforth $D\ge7$. Suppose two states have overlap of modulus $2^{-m/2}$ with $m\le3$. Their common signed stabilizers define a code $C$ of dimension $2^m$. Indeed the trace of the product of the two stabilizer projectors gives squared overlap $2^{-n}$ times the order of their common group for nonorthogonal states. The third state $s$ is outside $C$. By S42740, $P_C s=\nu r$ for a unit stabilizer $r$ and $\nu=0$ or $2^{-(D-m)/2}$. Using $W\subset C+\operatorname{span}(s)$,
~~~math
           w\le F^{-m}+\frac{|b_s-\nu b_r|^2}{1-\nu^2}.
~~~
For $m\le2$ this is at most $F^{-2}+(1+1/\sqrt{32})/(1-1/\sqrt{32})<2.81$. For $m=3$ we have $\nu\le1/4$. If $s$ is non-top, $\sqrt\theta+\nu\le9/8$. If $s$ is top take $b_s=1$. For $\nu>0$ we have $\langle r|s\rangle=\nu$, so (2) gives either $|1-\nu b_r|\le1+\nu/2$ or $|1-\nu b_r|^2\le1+\nu^2$. In all cases the second term is at most $(9/8)^2/(15/16)=27/20$.

We now have the hypotheses of (5). We treat the possible counts of top states separately.

### 4.2. No top state

If some $p_{s_i}\le1/2$, then by (5)
~~~math
          w\le(2\theta+1/2)/(1-\sigma)<2.90.
~~~
Otherwise (3) gives $`b^*Gb\ge\|b\|^2`$. Write $a=1-\sigma$, $c=3/2$. For $\lambda\in[a,c]$ the chord bound is $1/\lambda\le(a+c-\lambda)/(ac)$. Apply this to (5) to obtain
~~~math
           w\le3\theta(a+c-1)/(ac)<2.44 .
~~~

### 4.3. One top state

Project off the top state $s_1$ and phase the other two so that $x_i=\langle s_i|s_1\rangle\ge0$. Their residual Gram matrix $G'$ satisfies
~~~math
 G'\succeq \tfrac34 I-xx^*\succeq
              \operatorname{diag}(3/4-2x_i^2)_{i=2,3}.
~~~
Indeed the original two-by-two Gram matrix dominates $(3/4)I$ and Cauchy–Schwarz gives the second inequality. Thus
~~~math
 w\le1+\sum_{i=2,3}\frac{|b_{s_i}-x_i|^2}{3/4-2x_i^2}.
~~~
Each summand is at most $4\theta/3$. To see this write $x=x_i\le1/4$, $p=p_{s_i}$. For $p\le1/4$ the summand is at most $(3/4)^2/(5/8)=9/10$. For $p>1/4$ and $x>0$, (2) gives $\operatorname{Re}b_{s_i}\ge p-1/4$ since its real part lies in $[0,1]$ and its imaginary part has magnitude at most $1/2$. The numerator is therefore at most
~~~math
 \theta-(2\theta-1/2)x+x^2\le(4\theta/3)(3/4-2x^2).
~~~
This also holds at $x=0$. The final inequality uses $(1+8\theta/3)/4\le2\theta-1/2$. Hence $w\le1+8\theta/3<2.84$.

### 4.4. Two top states

Write $s_1,s_2$ in their positive phases, and put
~~~math
\begin{aligned}
 &c=\langle s_1|s_2\rangle>0,\quad
 x=\langle s_3|s_1\rangle,\quad z=\langle s_3|s_2\rangle,\\[2pt]
 &A=|x|^2+|z|^2,\quad B=2\operatorname{Re}(\bar xz).
\end{aligned}
~~~
All three moduli are at most $1/4$. Also $|xz|\le c$. To see this if $x\ne0$, apply Hadamards taking $s_1$ to $|0^n\rangle$. Then $s_3$ has $|x|^{-2}$ nonzero entries of modulus $|x|$, while $s_2$ has entries of modulus zero or $c$. The triangle inequality gives $|z|\le c/|x|$.

Let $b=b_{s_3}$, $p=|b|^2$, $R=\operatorname{Re}(\bar b(x+z))$ and $D_0=1-c^2-A+c B=\det G\in(0,1]$. Orthogonalizing the third state against the two top states gives
~~~math
 w=\frac2{1+c}+\frac{|b-(x+z)/(1+c)|^2(1-c^2)}{D_0}.
~~~
On expanding, the coefficient of $B$ in $(3-w)D_0$ is $-(1-3c)$. Since $B\le2c$,
~~~math
 (3-w)D_0\ge1-p+(3+p)c^2-2A+2(1-c)R.                          \tag{8}
~~~
If $p>1/4$, (2) applied in the phase of each overlap gives $R\ge0$. The right side is at least $1-\theta-1/4>0.06$. If $p\le1/4$ it is at least
~~~math
          3/4+(13/4)c^2-2A-(1-c)(|x|+|z|).
~~~
For $|x|=|z|=1/4$ use $c\ge1/16$ to get a lower bound $45/1024$. Otherwise one of the moduli is at most $1/\sqrt{32}$, so the lower bound is at least $3/4-2(1/16+1/32)-1/4-1/\sqrt{32}>0.13$. In either case $w<2.957$.

This proves (7).

### 4.5. All three top and sharpness

S41670 gives the non-strict inequality. For strictness index each top state by its string of choices between $|0\rangle$ and $|+\rangle$. Reveal each coordinate independently with probability $1-1/\sqrt2$. The expected matrix of equality on revealed strings equals $G$, as each differing bit has to be hidden. Each partition matrix dominates the all-ones matrix divided by the number of parts, by Cauchy–Schwarz. There is positive probability of just one part, so $G$ dominates $`\beta\,\mathbf1\mathbf1^*`$ for some $\beta>1/3$. Since $b=\mathbf1$ this proves (1).

On $3k$ qubits take the strings which choose $|+\rangle$ on just the first, second or third block of $k$ sites, respectively. Each overlap is $2^{-k}$. For this triple $w=3/(1+2^{1-k})\to3$, proving sharpness.

## 5. Consequences and checks

In the original T frame, the same proof applies by unitary invariance. Any vector of rank at most three has squared fidelity strictly less than $3F^n$ by (1) and S41819. In particular $\chi_\delta(T^{\otimes n})\ge4$ whenever $1-\delta^2\ge3F^n$ for $0\le\delta<1$. For $n\le8$, every dimension at least four satisfies S41673 automatically because $F^{-8}<4$. Thus the first parameter pair left by this result is $(n,\dim W)=(9,4)$.

The verifier in this directory checks the finite comparisons with rational enclosures, the phase cases used in (3), the two-top identity, and the sign tests in (6). The argument for all $n$ is in the text.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41673-three-state-capture/verify.py
~~~

**Scope.** This attack uses S48002–S48041, the next block after the pending drafts at the time of opening. I checked the existing work through S47921 and searched the literature on capture by three stabilizer states. The general conjecture S41673 and the rate in S41671 remain open. The new deductions have not been independently refereed.

## 6. Polynomial extent on a common partition

**15 December 2026.** NORM-BASED. For arbitrary list sizes I asked whether the recursion of S43860 and S43900 could prove a polynomial version of S41673. Here the new step is to reconstruct a vector from two *anticommuting* Pauli projections. It removes the factor $\log(n+1)$ in the exponent of S43861 and gives a positive answer to S45263. Section 7 uses the specific target to get a better rate when the stabilizers are products in the original coordinates.

Write $\Lambda(v)$ for the least sum of coefficient magnitudes in a decomposition into unit stabilizer states, so $\xi(v)=\Lambda(v)^2$. Fix a partition into blocks of at most $b$ qubits. For a stabilizer state $s$, let $e_B(s)$ denote the entropy in bits of its reduced state on $B$, and set
~~~math
 L(s)=\prod_B\frac{3}{2+2^{-e_B(s)}} ,\qquad K=\sum_{i=1}^k L(s_i).
~~~
For $D=2^b$ use any $\alpha$ from the following table.

| $D$ | $\alpha$ | lower exponent for T when $K=k$ |
|---:|---:|---:|
| 2 | 2.04915 | 0.0557418 |
| 4 | 3.61003 | 0.0316405 |
| 8 | 6.738 | 0.0169521 |
| 16 | 13 | 0.0087864 |
| any $D\ge2$ | $0.783(D+1)$ | $\log_2(1/F)/(1.566(D+1))$ |

**Theorem.** For a single Clifford $C$ and $`V=\operatorname{span}\{Cs_1,\ldots,Cs_k\}`$,
~~~math
 \xi(v)\le K^{2\alpha}\|v\|^2\quad(v\in V),\qquad
 \|P_V T^{\otimes n}\|^2\le K^{2\alpha} F^n.                     \tag{10}
~~~
In particular $K=k$ for block products, and $K\le k(6/5)^W$ if the sum of block entropies of each term is at most $W$. At fixed $b$ the extent bound stays polynomial for $W=O(\log k)$. S44100 and S44180 gave quasi-polynomial extent via frames in these regimes. We make no claim about the conditioning of a frame. For block products the proof even bounds the coefficient sum using only products over the same blocks, before applying $C$.

The Clifford can be removed for the first inequality. The second follows since S4550 bounds every individual squared fidelity by $F^n$. Thus if capture is at least $1-\delta^2$, then
~~~math
 \log_2 K\ \ge\ \frac{n\log_2(1/F)+\log_2(1-\delta^2)}{2\alpha}.
~~~

### 6.1 Projections and their costs

Induct on the number of qubits, starting with scalars. Take $C=I$, $v\ne0$ and a nonempty block of dimension $d\le D$. For a signed nonidentity Hermitian Pauli $P$ on this block write $v_P=(I-P)v/2$. Thus the states fixed by $P$ disappear. After a Clifford within this block we can drop the now fixed qubit. The stabilizer list after projection uses the nonzero normalized images, retaining repetitions. Write its new total weight as $K_P$ and put
~~~math
\begin{aligned}
 &w_P=1-K_P/K,\quad s_P=\|v_P\|/\|v\|,\\[2pt]
 &z_P=(1-w_P)^\alpha s_P,\quad W(P)=w_P+w_{-P}.
\end{aligned}
~~~
By induction $`\Lambda(v_P)\le z_P K^\alpha\|v\|`$. Inserting a fixed stabilizer qubit and applying a Clifford preserve this upper bound. Below, $P$ in a sum over axes stands for the pair of signs.

The weights never increase. Indeed, let $U$ be the space of unsigned stabilizers of one input $s$ supported on the chosen block. Its order is $l=d/2^e$ with $e=e_B(s)$, since the reduced state is the normalized projector for $U$. In the binary symplectic space of Pauli axes let $U^\perp$ denote the commutant. For the contribution of $s$ to $W(P)$, in units of $L(s)/K$, we have the following lower bounds.

| Position of $P$ | Lower bound | Reason |
|---|---:|---|
| $U$ | 1 | one sign kills the term |
| $U^\perp\setminus U$ | $1/(2^e+1)$ | both outcomes reduce $e$ by one |
| outside $U^\perp$ | 0 | the block entropy cannot increase |

For the middle row the new block stabilizer space adds $P$, then the fixed qubit is removed. The weight ratio per outcome is at most $(2+2^{-e})/(2+2^{1-e})=1-1/(2(2^e+1))$. Across any block cut a single branch is a local linear map on one side, so Schmidt rank cannot increase. Each stabilizer entropy is the log of this rank, as in S43900.

For every axis $P$ we obtain
~~~math
  1\ \le\ W(P)+\frac2d\sum_{Q:\,PQ=-QP}W(Q).                       \tag{11}
~~~
To check this for a single term, set $r=2^e$. It holds immediately for $P\in U$. Otherwise exactly half of the $dr$ elements of $U^\perp$ anticommute with $P$, since $P\notin(U^\perp)^\perp$. If $P$ belongs to $U^\perp$, none of these is in $U$ and the bound is $(1+r)/(1+r)=1$. Otherwise $l/2$ of them are in $U$, giving $1/r+(r-1/r)/(r+1)=1$. Average with weights $L(s_i)/K$. There are $d^2/2$ axes in the sum, so the sum of their multipliers is $d$.

### 6.2 Two ways to reconstruct a vector

Suppose $`\Lambda(v)> K^\alpha\|v\|`$. Opposite signs give $z_P+z_{-P}>1$. For anticommuting $P,Q$ we also have, with $c=1/\sqrt2$,
~~~math
 z_P+z_Q>c,\qquad z_P+c(z_Q+z_{-Q})>1.                            \tag{12}
~~~
Indeed a block Clifford takes $P,Q$ to $Z_1,X_1$. Write $v=|0\rangle u+|1\rangle w$. The projections give $w$ and $(u\mp w)/\sqrt2$. Use
~~~math
 v=|0\rangle(u-w)+\sqrt2|+\rangle w
~~~
for the first inequality, and recover $u$ by adding the two $X$ projections after stripping their first qubit and multiplying by $c$ for the second. This uses only the triangle inequality and one-qubit stabilizer preparations.

Set $\beta=2/(2\alpha+1)$ and
~~~math
 B(x,y)=2-(x^\beta+y^\beta)^{1/(\alpha\beta)},\qquad f(x)=B(x,1-x).
~~~
Hölder's inequality with $\alpha\beta+\beta/2=1$ and $s_P^2+s_{-P}^2=1$ gives
~~~math
  W(P)\le B(z_P,z_{-P}).
~~~
The function $B$ decreases in both arguments and is convex on the nonnegative quadrant. Indeed $(x^\beta+y^\beta)^{1/\beta}$ is concave there by the reverse triangle inequality for positive vectors at $0<\beta<1$ (normalize the vectors and use concavity of $t^\beta$). Raising it to $1/\alpha\le1$ preserves concavity. In particular $f$ decreases on $[0,1/2]$.

Choose the smallest $m=z_P$ over all signed axes. If $m\ge c/2$, every axis $R$ has $W(R)\le f(c/2)$, by the sum bound $z_R+z_{-R}>1$ and symmetry and convexity. Otherwise $W(P)< f(m)$, and for each anticommuting $Q$, both $z_{\pm Q}$ exceed $c-m$ while their sum exceeds $s=\max(1,\sqrt2(1-m))$. Hence $W(Q)\le B(c-m,s-c+m)$ by symmetry and convexity on a line of constant sum, decreasing coordinates first if needed. Here $2(c-m)\le s$.

By (11), to rule out the failure it suffices that
~~~math
 (D+1)f(c/2)<1,\qquad f(1-c)+D f(2c-1)<1.                         \tag{13}
~~~
Indeed $f(m)+D B(c-m,s-c+m)$ is convex separately on $[0,1-c]$ and $[1-c,c/2]$. At zero its value is $1$ because $B(c,c)=0$, and the inequality for $W(P)$ is strict. The other two endpoints give (13).

For all $D\ge2$ the uniform row follows from
~~~math
 f(x)\le2-2(2x(1-x))^{1/(2\alpha)}\le-\log(2x(1-x))/\alpha
~~~
by AM–GM, with natural logarithm. At $c/2,1-c,2c-1$ the three numerators are below $0.783,0.882,0.724$ respectively. The verifier checks (13) directly for each small row.

### 6.3 Two variants and the hitting-family question

If each block carries at most $A\ge2$ distinct letters across the list of block products, use $D=A$ regardless of block size. This is preserved by the local projections. For (11), cover the letters not fixed up to sign by $P$ by selecting, for each such letter, one anticommuting stabilizer axis $Q$ of that letter. Such a $Q$ exists since $U=U^\perp$ for a pure letter. With coefficient one on each selected axis we have a sum of at most $A$ coefficients. The proof now goes through with the uniform row of (13). This gives exponential fixed-error growth for every fixed alphabet size in S4544.

For qubit products where each position uses at most **two Pauli axes**, take just those two axes at that position, adding a second one if necessary. Equation (11) becomes $W(P)+W(Q)\ge1$. Condition (13) holds for $D=1,\alpha=1.286$. We obtain $`\xi(v)\le k^{2.572}\|v\|^2`$.

In S45263, let $Z$ be the nonempty complement of $a$ disjoint subcubes $T_i$. The identity
~~~math
 1_Z=1_{\{0,1\}^n}-\sum_{i=1}^a 1_{T_i}
~~~
writes the indicator as a sum of $a+1$ products over $|0\rangle,|1\rangle,|+\rangle$, allowing scalar coefficients. It follows that
~~~math
 \xi(1_Z/\sqrt{|Z|})\le(a+1)^{2.572}.
~~~
This is uniform in the number of variables and in the density of the complement.

## 7. A stronger bound for T in the original coordinates

Here we use the actual product structure of the target. We allow a different decomposition into tensor factors for each stabilizer and use **no** common entangling Clifford. Let $p$ be the unique positive root
~~~math
 F^p+b_0^p=3/2,\qquad b_0=\frac{1}{8(1-F^2)}.
~~~
It lies between $0.6603018384$ and $0.6603018385$.

Assign positive weights $L(s)$ to unit stabilizer rays, with the empty state of weight one. At each step contract the first qubit against the six unit Pauli eigenstates $\sigma$. Let $s_\sigma$ denote the normalized remainder on a nonzero branch and give zero branches weight zero. Assume throughout the recursion that each branch weight is at most its parent's and that
~~~math
             \sum_{\sigma} L(s_\sigma)\le 5 L(s).                 \tag{14}
~~~
For a list with $K=\sum_i L(s_i)$ the span satisfies
~~~math
       \|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.                     \tag{15}
~~~
Weights may also be carried along with each term and its history. In particular:

* Unit weights work for product stabilizer states. At fixed error this gives $k\ge(1-\delta^2)^p 2^{0.1508437738 n}$.
* Let $j(s)$ be the number of tensor factors in a specified factorization of $s$ into nonempty stabilizer factors. Take $L(s)=(6/5)^{n-j(s)}$. A singleton has one zero outcome. For a larger factor all surviving branches decrease $n-j(s)$ by at least one. Thus (14) holds. In particular arbitrary products of one- and two-qubit stabilizers on **term-dependent matchings** require $k\ge(1-\delta^2)^p 2^{0.01932657 n}$.
* Tensor products of arbitrary local-Clifford images of GHZ states, with sizes and supports varying between terms, admit the product of weights $d_m=2-(4/5)^{m-1}$ on their factors of size $m$. For $m\ge2$ two outcomes give products and four give smaller GHZ states, so $5d_m=2+4d_{m-1}$. Here $\max_{m\ge1}(\log_2 d_m)/m$ occurs at three, by checking $m\le6$ and using $d_m<2$ thereafter. The resulting exponent is at least $0.00297489$ without a spectral assumption.

### 7.1 A one-qubit inequality

Use the local Clifford frame of Section 1, with $a=(1,t)$ and $t=\sqrt2-1$. Let $u\in\mathbb C^2$ satisfy $\langle a|u\rangle=1$. Suppose that for each signed Pauli eigenstate $\sigma$,
~~~math
 r_\sigma=|\langle\sigma|u\rangle|^2\le q_\sigma,\qquad
 q_\sigma+q_{\sigma^\perp}=1,\qquad q_\sigma\ge0.
~~~
We claim that, with $0/0$ counted as zero,
~~~math
                   \sum_\sigma (r_\sigma/q_\sigma)^p\ge5.        \tag{16}
~~~

Write $u=(x-itv,y+iv)$ for real $x,y,v$ with $x=1-ty$. We have $`\|u\|^2\le1`$, so $0\le y\le c=1/\sqrt2$. Applying the Hadamard changes $y$ to $c-y$ and $v$ to $-v$ (it fixes $a$). Put $R=x^2+y^2\ge F$, $J=1+t^2=1/F$. For $0<y<c$, define $b(y)=y/(2t-t^2 y)$, so $b(c/2)=b_0$.

For the $Z$ pair, use $q=q_0\ge x^2$ and minimize
~~~math
    (x^2/q)^p+\big((y^2+v^2)/(1-q)\big)^p.
~~~
This convex function increases from its left endpoint $q=x^2$. Its derivative there is nonnegative since $xy\ge1-x^2$ (expand $x(x+y)$ on $[0,c]$), $y^2\le1-x^2$ and $p\le1$. The value is therefore at least
~~~math
 1+\big(b(y)+v^2/(1-x^2)\big)^p \ \ge\ 1+b(y)^p+2pv^2.
~~~
For the last inequality the base is at most one, and $x^2\ge1/2$. For $X$ use the same bound at $c-y$.

For the $Y$ pair, AM–GM and $q_+q_-\le1/4$ give at least
~~~math
 2\,|(x-itv)^2+(y+iv)^2|^p
 \ \ge\ 2(R-Jv^2)^p
 \ \ge\ 2R^p-2p(J/c)v^2 .
~~~
Here $R-Jv^2\ge2F-1=c$ and $J/c<2$, so the two positive corrections cover the loss. At the endpoints $y=0,c$ we have $v=0$ and $u$ is a unit Pauli eigenstate, giving (16) directly.

It remains to show $b(y)^p+b(c-y)^p+2R^p\ge3$. Write $h=tc/(4-tc)$ and $z=(2y/c-1)^2$. Then $R=F+(1-F)z$, and the first two terms equal
~~~math
 b_0^p\big[g(\sqrt z)+g(-\sqrt z)\big],
 \qquad g(w)=\left(\frac{1+w}{1-hw}\right)^p.
~~~
This is concave in $z$. In fact, in
~~~math
 g'(w)=p(1+h)(1+w)^{-(1-p)}(1-hw)^{-(1+p)}
~~~
every odd coefficient is nonpositive. To see it, write the last two factors as $\sum_i(-1)^i a_i w^i$ and $\sum_i b_i w^i$ with positive coefficients. Then $a_{i+1}/a_i\ge1-p\ge h(1+p)\ge b_{j+1}/b_j$ for all $i,j$. In an odd coefficient pair every positive term $a_{2i}b_{2j+1}$ with $-a_{2i+1}b_{2j}$. Thus each even nonconstant coefficient of $g$ is nonpositive. The series proves concavity for $0\le z<1$, and continuity includes one. The term $2R^p$ is concave as well. At $z=0$ the total equals three by the equation for $p$. At $z=1$ it is $0+1+2$. This proves (16).

### 7.2 Induction for (15)

For every nonzero $f$ in the span, prove
~~~math
    |\langle a^{\otimes n}|f\rangle|^2\le K^{1/p}\|f\|^2.
~~~
The scalar case is clear. If the left hand side is nonzero, set
~~~math
 u=\frac{(I\otimes\langle a^{\otimes(n-1)}|)f}{\langle a^{\otimes n}|f\rangle},
 \qquad q_\sigma=\|(\langle\sigma|\otimes I)f\|^2/\|f\|^2 .
~~~
Let $K_\sigma$ be the cost of the projected list. By (14) and the branch bound, $\sum_\sigma K_\sigma\le5K$ and each $K_\sigma\le K$. If the inequality for $f$ fails, induction gives $r_\sigma\le q_\sigma$ and $(r_\sigma/q_\sigma)^p\le K_\sigma/K$, strictly wherever $r_\sigma>0$. Summing contradicts (16). Multiplication by $F^n$ and maximization over $f$ prove (15).

These restricted bounds give no improvement for unrestricted lists consisting of highly entangled states with no useful common partition. The proof of (15) uses coordinates matched to the T target. Applying a common entangling Clifford to the list can invalidate that hypothesis.

## 8. Sharp capture for two choices per block

**15 December 2026.** Here we prove S41673 for lists of arbitrary length with a common partition into blocks of **any size** and at most two possible stabilizer rays per block. This includes all fifteen single-qubit pairs. The one-qubit minorant of S42043 stops at five of these pairs by S42044. The proof below uses rank-one matrices and a dual operator instead. It allows larger sets of letters in Section 8.3.

Let $y_m=F^{-m/2}h^{\otimes m}$ in the frame of Section 1. A letter on $m$ qubits will be represented by a rank-one matrix. We require two properties for the local alphabet:
* The linear map $A$ on the span of the letters preserves the inner product for the Frobenius inner product on matrices.
* Some matrix $C$ with $`\|C\|_{\rm op}\le1`$ satisfies $\operatorname{Tr}(C^*A(s))=\langle y_m|s\rangle$ on every letter.

No positivity of $C$ is required. If these properties hold for each block, take the tensor products of the maps and of the matrices. If $f$ is in the span of $R$ products, its image $M$ has rank at most $R$ and $`\|M\|_F=\|f\|`$. By the singular value inequalities,
~~~math
 |\langle y_n|f\rangle|
 \le\left\|\bigotimes_j C_j\right\|_{\rm op}\|M\|_*
 \le\sqrt R\,\|M\|_F.
~~~
Here $`\|M\|_*`$ is the sum of the singular values. Taking an independent sublist spanning $V$ and maximizing over unit vectors gives
~~~math
           \boxed{\displaystyle \|P_V T^{\otimes n}\|^2\le F^n\dim V.}       \tag{17}
~~~
We have returned both $V$ and the target to the T frame in (17). This is an unconditional lower bound $\chi_\delta\ge (1-\delta^2)F^{-n}$ for approximations within the specified class. As the class includes products of the two nearest letters, the optimal fixed-error exponent over this class is exactly $\log_2(1/F)$. Indeed the uniform mean of $|0\rangle$ and $|+\rangle$ is $\sqrt F h$. Averaging $R$ independent uniform products scaled by $F^{-n/2}$ has expected squared error $(F^{-n}-1)/R$.

### 8.1 The criterion for a pair

For distinct unit rays $s_0,s_1$ choose phases with $g=\langle s_0|s_1\rangle\ge0$, and put $a_i=\langle y_m|s_i\rangle$, $d_i=1-|a_i|^2\ge0$. It suffices that
~~~math
              |g-\bar a_0 a_1|\le 1-g+\sqrt{d_0d_1}.               \tag{18}
~~~
Choose two unit vectors $u_i$ in dimension two with inner product $\sqrt g$ and send $s_i$ to $P_i=u_i u_i^*$. This preserves the Gram matrix. For any complex $x_0,x_1$,
~~~math
 \left\|x_0P_0+x_1P_1\right\|_*^2
 =|x_0|^2+|x_1|^2+2g\operatorname{Re}(\bar x_0x_1)+2(1-g)|x_0x_1|.
~~~
Indeed the square of the sum of two singular values equals the squared Frobenius norm plus twice the absolute determinant. The formula dominates $|x_0a_0+x_1a_1|^2$ by (18) and $d_0|x_0|^2+d_1|x_1|^2\ge2\sqrt{d_0d_1}|x_0x_1|$. Thus the desired linear functional has norm at most one on the span in the trace norm. Extend it to all matrices with the same norm by complex Hahn–Banach. Trace norm duality supplies $C$. A single letter only needs a scalar.

### 8.2 Proof of (18) for stabilizers

If $g=0$ this follows from $|a_i|\le1$. Suppose $s_0$ is top. Apply Hadamards within the block so that $s_0=|0^m\rangle$ and $a_0=1$. Since $g>0$, the support of $s_1$ is linear of dimension $d$ with amplitude magnitudes $g=2^{-d/2}$. Choose $d$ pivot coordinates as in Section 1. Each support vector has weight at least the weight of its pivot vector. Therefore
~~~math
 |a_1-g|\le g\sum_{x\in\mathbb F_2^d\setminus\{0\}}t^{|x|}
          = g((1+t)^d-1)=1-g .
~~~
The same argument applies if $s_1$ is top.

Otherwise $d_i\ge1-\theta$ by Section 2. When $g\le1/4$, we have $g+\theta\le1-g+1-\theta$, giving (18). Every remaining case has $g=2^{-d/2}$ with $d=1,2,3$. The two states lie in a common stabilizer code of dimension $2^d$. To see this, take the first by a Clifford to $|0^m\rangle$. The second then has support a linear subspace of dimension $d$, and we can pull back its coordinate span. By S4550 the squared projection of $y_m$ onto this code is at most $F^{-d}$. Inverting the Gram matrix of the pair gives
~~~math
 |g-\bar a_0a_1|^2-d_0d_1
 = |a_0|^2+|a_1|^2-2g\operatorname{Re}(\bar a_0a_1)-1+g^2
 \le (F^{-d}-1)(1-g^2).
~~~
For $d=1,2,3$ respectively, $(F^{-d}-1)(1+g)$ is below $0.30,0.56,0.83$, whereas $1-g+2(1-\theta)$ is above $0.91$ throughout. Hence the last bound is at most $(1-g)^2+2(1-g)\sqrt{d_0d_1}$. This proves (18), and thus (17).

### 8.3 Larger alphabets

Two closure rules extend the conclusion beyond pairs.

**Orthogonal groups.** A local alphabet can be a union of alphabets with mutually orthogonal spans. Place the corresponding matrices in separate diagonal blocks, taking the direct sum of the dual matrices. This preserves every inner product and the dual norm remains at most one.

**Letters meeting at a top state.** Let $s_0$ be top and suppose, after rephasing so $g_j=\langle s_0|s_j\rangle\ge0$, that the residuals $s_j-g_js_0$, $j\ge1$, are mutually orthogonal. Use $u_0=e_0$ and $u_j=\sqrt{g_j}e_0+\sqrt{1-g_j}e_j$ in an orthonormal basis, and map $s_j$ to $u_j u_j^*$. The off-diagonal overlaps away from the center are $g_i g_j$, as required. Take $a_0=1$. Use the diagonal dual with $\overline{C_{00}}=1$ and $\overline{C_{jj}}=(a_j-g_j)/(1-g_j)$ for $j\ne0$. These entries have modulus at most one by the top case of (18). Duplicate rays can be discarded.

For example, with $s_0=|0^m\rangle$, take letters with linear supports intersecting pairwise only at zero. One may include a letter $(|0^m\rangle+\lambda_x|x\rangle)/\sqrt2$ for every nonzero binary word $x$, for arbitrary individual fourth roots of unity $\lambda_x$. This gives $2^m$ letters, all mutually nonorthogonal. A term in (17) may select any one of them on this block. These constructions can also be iterated by taking tensor products of local representations.

No common entangling Clifford can be inserted in (17) without a further argument, since it could alter the functional on the letters. The general question S41673 is still open.

## 9. An extra projection in the six-outcome bound

A seventh projection improves all three rates in Section 7. It suffices to use the T target itself, or $h$ in the coordinates of that section. On a product input every one-qubit contraction leaves the rest unchanged. On a GHZ factor this contraction can change the relative weights of the two summands. We allow those intermediate states explicitly.

Keep (14) and the individual branch bounds for the six Pauli eigenstates. Also require that contraction with $\langle h|$ leaves a list of total cost at most the original cost, throughout the recursion. The statements about $K$ allow arbitrary unit vectors in the intermediate lists provided the recursion and its empty-state condition hold. With $p$ now the solution of
~~~math
     A+B+F^p=\tfrac52,\qquad A=(4F^2/3)^p,\quad B=2^{-p},            \tag{19}
~~~
we have
~~~math
     \|P_V T^{\otimes n}\|^2\le F^n K^{1/p},\qquad
     0.6842295239271<p<0.6842295239272 .                            \tag{20}
~~~
At fixed Euclidean error the following exponents $r$ give lower bounds $(1-\delta^2)^p 2^{rn}$ on the number of terms.

| Class | Section 7 | With the extra projection |
| --- | ---: | ---: |
| Products of arbitrary one-qubit stabilizers | 0.1508437738 | **0.15630997461** |
| Products of one- and two-qubit stabilizers | 0.01932657 | **0.02479277170** |
| Products of local-Clifford images of GHZ states | 0.00297489 | **0.00844109079** |

[ERASURE.md](ERASURE.md) improves the first row to **0.16216436625**. [GENERATORS.md](GENERATORS.md) improves the other two to **0.0609573476** and **0.0430199686**.

The last two rows allow the partition to change from term to term. All three bounds are unconditional. They still impose restrictions on the stabilizers.

### 9.1 Proof of (20)

Use the induction in Section 7.2. With the same notation, a hypothetical failure also implies $q_h\ge|\langle h|u\rangle|^2=F$ by induction after projecting onto $h$. Since $|0\rangle\langle0|+|+\rangle\langle+|=(1-c)I+2c|h\rangle\langle h|$, we now have
~~~math
                  q_0+q_+\ge 1-c+2cF=\tfrac32,\qquad c=1/\sqrt2.  \tag{21}
~~~
We show that (16) holds at this larger $p$ under (21).

Use $x,y,v,R,J$ from Section 7.1, and $x'=1-t(c-y)$, $y'=c-y$. The endpoint cases $y=0,c$ are unchanged. In the $Z$ pair, dropping the imaginary parts costs at least $2pv^2$ in the direction of a lower bound. More precisely, since $r_1/(1-q_0)\le1$ and $q_0\ge x^2\ge1/2$,
~~~math
 \sum_{\sigma=0,1}(r_\sigma/q_\sigma)^p
 \ge (x^2/q_0)^p+(y^2/(1-q_0))^p+2pv^2.
~~~
The analogous estimate for the $X$ pair and the $Y$ estimate of Section 7.1 allow us to work with just the four real terms and $2R^p$. The real terms in each pair are nondecreasing as functions of $q_0$ or $q_+$ above $x^2$ or $(x')^2$ respectively, as proved in Section 7.1. We may therefore reduce these two probabilities to have sum $3/2$ while keeping them at least $x^2,(x')^2$. Indeed $x^2+(x')^2\le3/2$.

Put $z=|2y/c-1|$. For $1/2\le z\le1$ use the coarser lower bound from Section 7.1. The function $b(y)^p+b(c-y)^p+2R^p$ is concave in $z^2$ by the same coefficient argument, since $1-p>tc(1+p)/(4-tc)$ still holds. It equals three at $z=1$ and is greater than $3.001$ at $z=1/2$. This suffices on that interval.

For $0\le z\le1/2$ set $D=(1-F)/F$, $\nu=2p/(1+p)$ and
~~~math
 g(w)=\tfrac12\big((1+w)^\nu+(1-w)^\nu\big),\qquad S(w)=g(w)^{1+p}.
~~~
Up to interchange, $x,x'$ are $F(1\pm Dz)$ and $y,y'$ are $(c/2)(1\mp z)$. By Hölder,
~~~math
 \frac{x^{2p}}{q_0^p}+\frac{(x')^{2p}}{q_+^p}
 \ge \frac{(x^\nu+(x')^\nu)^{1+p}}{(3/2)^p}=2A S(Dz).
~~~
The same bound for $y,y'$ uses denominators summing to $1/2$, giving $2B S(z)$. Thus half the sum in (16) is at least
~~~math
                A S(Dz)+B S(z)+F^p(1+Dz^2)^p .
~~~
All nonconstant even coefficients of $(1+w)^\nu$ are negative. Hence on $[0,1/2]$,
~~~math
 g(w)\ge1-\eta w^2,\qquad \eta=4(1-g(1/2))<0.082,\qquad
 S(w)\ge1-(1+p)\eta w^2 .
~~~
Also $(1+Dz^2)^p\ge1+0.115 z^2$ by concavity in $z^2$ and the endpoint test. We have
~~~math
   0.115 F^p-(1+p)\eta(AD^2+B)>0.013 .
~~~
By (19) this proves (16), completing the induction.

### 9.2 The weights still work

A one-qubit stabilizer of weight one gives five nonzero Pauli branches and the extra branch costs at most one. For GHZ factors use the weights $d_m=2-(4/5)^{m-1}$ from Section 7. In addition, allow intermediate factors of the form
~~~math
    \alpha |u_1\cdots u_m\rangle+\beta |u_1^\perp\cdots u_m^\perp\rangle
~~~
in local Pauli bases with arbitrary normalized coefficients, at cost $d_{m+1}$. Products use the product of the costs. On such a generalized factor of size $m\ge2$, the two basis outcomes leave products of cost at most one. The four other Pauli outcomes leave factors of cost at most $d_m$. For $m=1$ all six outcomes cost at most one. So (14) follows from $5d_{m+1}=2+4d_m$. For the original local-Clifford GHZ factors the four other outcomes are again local-Clifford GHZ factors, as in Section 7. The new projection onto $h$ leaves at most a generalized factor of size $m-1$, costing $d_m$ for either type of parent. The one-site case leaves a scalar.

The worst cost per qubit is $d_3^{1/3}$, and in a matching it is $d_2^{1/2}$. Subtract the binary logarithm of the respective cost from $p\log_2(1/F)$ for the table. A two-qubit stabilizer is either a product or a local-Clifford image of a Bell state. This follows by choosing two independent generators, which in the entangled case anticommute locally on both qubits and can be sent to $XX,ZZ$ by single-qubit Cliffords.
