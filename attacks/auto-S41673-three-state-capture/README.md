# Three stabilizer states capture at most three times the best single fidelity

**Proposed proof, 15 December 2026.** NORM-BASED. This resolves the three-dimensional case of S41673. Put $F=\cos^2(\pi/8)$. For every three-dimensional span $W$ of stabilizer states and every $n$,
$$
   \|P_W T^{\otimes n}\|^2 < 3 F^n.                                \tag{1}
$$
If a spanning triple contains a state of squared fidelity less than $F^n$, the factor $3$ can be replaced by **2.959**. The factor 3 is sharp as a supremum over all $n$. There is no asymptotic spectral input.

S41819 handles dimension two. S42741 and S42742 cover parts of dimension three. By S41671 a single failure of S41673 would lower the fixed-error upper exponent below $\log_2(1/F)$. Equation (1) excludes all triples as a source of that improvement. It also proves S41673 for **all** dimensions through eight qubits, extending the range through six in S41819. The general question stays open.

## 1. Phases relative to a nearest product state

We work in the Clifford frame given by $(I-iX)/\sqrt2$ on each qubit. The T state becomes, up to phase,
$$
 h=\sqrt F (|0\rangle+t|1\rangle),\qquad t=\sqrt2-1.
$$
Write $y=F^{-n/2}h^{\otimes n}$, $b_s=\langle s|y\rangle$, $p_s=|b_s|^2$ for unit stabilizers $s$. We call a state **top** if, up to phase, it is a product with letters $|0\rangle,|+\rangle$. Give these products their positive phase, so $b_s=1$. Write $\theta=12-8\sqrt2$. S41819 gives $p_s\le\theta$ for every other state. As a check, Section 2 derives the relevant classification from its measurement argument.

**Lemma 1 (S48002).** Suppose $a$ is top and $\langle s|a\rangle>0$ is real. Then
$$
 |\operatorname{Im} b_s|\le 1/2,\qquad
 \operatorname{Re} b_s<0\ \Longrightarrow\ |b_s|\le 1/2 .
                                                                    \tag{2}
$$

Apply Hadamards to make $a=|0^n\rangle$. They fix $h$. The stabilizer $s$ has linear support containing zero and a positive amplitude at zero. Choose $d$ pivot coordinates. In these coordinates the points of the support are $(x,Lx)$ with $x\in\mathbb F_2^d$. The conjugate amplitudes are $2^{-d/2}\phi(x)$ with $\phi(0)=1$ and
$$
 \phi(x+x')=\phi(x)\phi(x')(-1)^{B(x,x')}
$$
for a symmetric bilinear form $B$. Indeed the $Z$-only stabilizers impose linear equations, and the translation parts of the stabilizers run through the whole solution space by dimension. Choose a stabilizer lift for each basis translation and form products of these lifts. The phase ratio under translation is its value at zero times the character given by the $Z$ part. This gives the displayed rule, symmetric by commutation.

Since $1+t=\sqrt2$,
$$
 b_s=\mathbb E_x\ \phi(x)t^{|Lx|},\qquad
 \Pr(x_i=1)=t/(1+t)
$$
with independent bits. The factor $t^{|Lx|}$ is an average of characters of $x$, obtained by selecting each row of $L$ independently with probability $(1-t)/2$. A bit of bias $t/(1+t)$ is a mixture of zero and a fair bit, with fair-bit weight $2t/(1+t)$. Thus $b_s$ is a convex combination of uniform quadratic phase averages on coordinate subspaces, all with constant phase one. Multiplying by a character preserves the displayed rule.

For such an average $z$ on a space $V$, shifting one summation variable in $|z|^2$ gives
$$
 |z|^2=|V|^{-1}\sum_{w\in\operatorname{rad} B}\phi(w).
$$
The sum vanishes unless the phase is trivial on the radical. Otherwise $|z|^2=2^{-\operatorname{rank}B}$. Rank zero gives $z=1$. In rank one the induced phase on the nonzero coset of the radical is $\pm i$, giving $z=(1\pm i)/2$. All other averages are in the disk of radius $1/2$. The convex hull of that disk and these three points has imaginary part in $[-1/2,1/2]$. Its part in the left half-plane lies in the disk, since every segment crossing the imaginary axis crosses inside the disk. This proves (2).

## 2. Alignment above one half

**Lemma 2 (S48003).** If $p_s,p_r>1/2$, then
$$
              \operatorname{Re}(\overline{b_s}\langle s|r\rangle b_r)\ge0.    \tag{3}
$$

Here is the additional information from the proof of S41819. Up to a global phase, every non-top $s$ with $p_s>1/2$ has the form
$$
 s=H^A (|0^n\rangle+\lambda |u\rangle)/\sqrt2,\qquad
 u\ne0,\quad \lambda\in\{1,i,-i\},                              \tag{4}
$$
where $H^A$ applies Hadamards in positions $A$. For products of single-qubit stabilizers this follows by inspection. A non-top letter has squared relative overlap $t^2$ or $(1+t^2)/2$, and two non-top letters give less than $1/2$.

Otherwise choose a maximally mixed site. Denote by $s_{X\pm},s_{Z\pm}$ the four normalized postselections on the remaining qubits, with the normalization in $p$ changed to $n-1$. The single-qubit identity $|h\rangle\langle h|=(I+(X+Z)/\sqrt2)/2$ and the two equal outcome probabilities give
$$
 p_s\le \frac{p_{s_{X+}}+p_{s_{Z+}}}{2\sqrt2}.
$$
The omitted terms are $-(\sqrt2-1)(p_{s_{X-}}+p_{s_{Z-}})/(8F)$. If neither positive outcome is top, this is at most $\theta/\sqrt2<1/2$. Thus we may make one positive outcome $|0^{n-1}\rangle$ by Hadamards and take the measurement in the computational basis. The support is affine and has just one point with first bit zero. There are two points in all and their relative phase is a fourth root of unity. The value $-1$ gives $p_s<1/2$, proving (4). Conversely (4) gives $p_s=|1+\bar\lambda t^{|u|}|^2/2\le\theta$ unless $s$ is top, since $\lambda=1$ with $|u|=1$ is top. This also gives the induction for the bound from S41819.

For two states as in (4), use data $(A,u,\lambda)$ and $(A',u',\mu)$ and put $D=A\triangle A'$. Up to positive factors their overlap is
$$
 L=\sum_{\substack{a,b\in\mathbb F_2\\ a u_{D^c}=b u'_{D^c}}}
       \bar\lambda^a\mu^b(-1)^{ab\,u_D\cdot u'_D}.
$$
We need the real part of $(1+\lambda t^{|u|})(1+\bar\mu t^{|u'|})L$. The first two factors each have argument of magnitude at most $\pi/8$. The pairs $(a,b)$ in the sum form a linear space. In dimensions zero and one, $L$ is either zero or has argument of magnitude at most $\pi/4$. The same holds in dimension two with odd dot product, since $1+\bar\lambda+\mu-\bar\lambda\mu$ is $2,0$ or $2\pm2i$. With even dot product $L=(1+\bar\lambda)(1+\mu)$, and each paired factor such as $(1+\lambda t^{|u|})(1+\bar\lambda)$ has argument of magnitude at most $\pi/4$. This proves (3). If one state is top, (2) suffices after choosing phases. A zero overlap is immediate.

## 3. An eigenvalue bound for triples

Let $G=(\langle s_i|s_j\rangle)_{i,j=1}^3$ be the Gram matrix of the three states. Write $D=n-\operatorname{rank}\bigcap_i G(s_i)$, using the signed stabilizer groups. The smallest stabilizer code containing all three states has dimension $2^D$.

**Lemma 3 (S48004).** Suppose $D\ge7$ and all three pairwise overlaps have modulus at most $1/4$. Then
$$
       (1-\sigma)I\preceq G\preceq \tfrac32 I,
       \qquad \sigma=\frac1{2\sqrt2}.                              \tag{5}
$$

The upper estimate follows from row sums. Reorder and rephase so the overlaps with the first state are $x\ge y'\ge |z|$, both real and nonnegative, with $z=\langle s_2|s_3\rangle$. The lower estimate reduces by principal minors to
$$
 \sigma(1/8-x^2-(y')^2-|z|^2)+2xy'\operatorname{Re}z\ \ge\ 0.         \tag{6}
$$
The moduli are zero or inverse square roots of powers of two. If $x\le1/\sqrt{32}$, row sums prove the lower estimate. For $x=1/4$ and $y'\le1/8$, (6) is at least $\sigma/32-1/128>0$.

In the remaining cases take $s_1$ by a Clifford to $|0^n\rangle$, and let $U,V$ be the linear supports of $s_2,s_3$. Write $x=2^{-\dim U/2}$ and $y'=2^{-\dim V/2}$. The common signed stabilizers are exactly $Z^w$ for $w\perp U+V$, so $D=\dim(U+V)$. By the amplitude description of Section 1,
$$
 z=xy'\sum_{w\in U\cap V}\phi(w)
$$
with a quadratic phase equal to one at zero.

* If $x=y'=1/4$ then $\dim(U\cap V)\le1$. Thus $z/(xy')$ is 1 or one plus a fourth root of unity, so $2xy'\operatorname{Re}z\ge |z|^2$. This proves (6).
* If $x=1/4$, $y'=1/\sqrt{32}$ and $\operatorname{Re}z\ge0$, then $x^2+2(y')^2=1/8$ suffices. Otherwise the phase average has negative real part, so it has modulus at most $1/2$ by Section 1. Since $\dim(U\cap V)\le2$, we have $|z|\le2xy'$. Now (6) is at least $(3\sigma-1)/128>0$.

## 4. Proof of (1)

We prove the sharper bound
$$
  w=\|P_W y\|^2\le F^{-3}+27/20=2.958081\ldots
                     \quad\text{if a spanning triple includes a non-top state}.   \tag{7}
$$
Here $y$ is the rescaled target from Section 1. For an independent triple and column $b=(b_{s_i})_i$ we have $w=b^*G^{-1}b$.

### 4.1. Small codes and close pairs

The code bound S4550 gives $w\le F^{-D}$, sufficient if $D\le6$. Henceforth $D\ge7$. Suppose two states have overlap of modulus $2^{-m/2}$ with $m\le3$. Their common signed stabilizers define a code $C$ of dimension $2^m$. Indeed the trace of the product of the two stabilizer projectors gives squared overlap $2^{-n}$ times the order of their common group for nonorthogonal states. The third state $s$ is outside $C$. By S42740, $P_C s=\nu r$ for a unit stabilizer $r$ and $\nu=0$ or $2^{-(D-m)/2}$. Using $W\subset C+\operatorname{span}(s)$,
$$
           w\le F^{-m}+\frac{|b_s-\nu b_r|^2}{1-\nu^2}.
$$
For $m\le2$ this is at most $F^{-2}+(1+1/\sqrt{32})/(1-1/\sqrt{32})<2.81$. For $m=3$ we have $\nu\le1/4$. If $s$ is non-top, $\sqrt\theta+\nu\le9/8$. If $s$ is top take $b_s=1$. For $\nu>0$ we have $\langle r|s\rangle=\nu$, so (2) gives either $|1-\nu b_r|\le1+\nu/2$ or $|1-\nu b_r|^2\le1+\nu^2$. In all cases the second term is at most $(9/8)^2/(15/16)=27/20$.

We now have the hypotheses of (5). We treat the possible counts of top states separately.

### 4.2. No top state

If some $p_{s_i}\le1/2$, then by (5)
$$
          w\le(2\theta+1/2)/(1-\sigma)<2.90.
$$
Otherwise (3) gives $b^*Gb\ge\|b\|^2$. Write $a=1-\sigma$, $c=3/2$. For $\lambda\in[a,c]$ the chord bound is $1/\lambda\le(a+c-\lambda)/(ac)$. Apply this to (5) to obtain
$$
           w\le3\theta(a+c-1)/(ac)<2.44 .
$$

### 4.3. One top state

Project off the top state $s_1$ and phase the other two so that $x_i=\langle s_i|s_1\rangle\ge0$. Their residual Gram matrix $G'$ satisfies
$$
 G'\succeq \tfrac34 I-xx^*\succeq
              \operatorname{diag}(3/4-2x_i^2)_{i=2,3}.
$$
Indeed the original two-by-two Gram matrix dominates $(3/4)I$ and Cauchy–Schwarz gives the second inequality. Thus
$$
 w\le1+\sum_{i=2,3}\frac{|b_{s_i}-x_i|^2}{3/4-2x_i^2}.
$$
Each summand is at most $4\theta/3$. To see this write $x=x_i\le1/4$, $p=p_{s_i}$. For $p\le1/4$ the summand is at most $(3/4)^2/(5/8)=9/10$. For $p>1/4$ and $x>0$, (2) gives $\operatorname{Re}b_{s_i}\ge p-1/4$ since its real part lies in $[0,1]$ and its imaginary part has magnitude at most $1/2$. The numerator is therefore at most
$$
 \theta-(2\theta-1/2)x+x^2\le(4\theta/3)(3/4-2x^2).
$$
This also holds at $x=0$. The final inequality uses $(1+8\theta/3)/4\le2\theta-1/2$. Hence $w\le1+8\theta/3<2.84$.

### 4.4. Two top states

Write $s_1,s_2$ in their positive phases, and put
$$
 c=\langle s_1|s_2\rangle>0,\quad
 x=\langle s_3|s_1\rangle,\quad z=\langle s_3|s_2\rangle,\quad
 A=|x|^2+|z|^2,\quad B=2\operatorname{Re}(\bar xz).
$$
All three moduli are at most $1/4$. Also $|xz|\le c$. To see this if $x\ne0$, apply Hadamards taking $s_1$ to $|0^n\rangle$. Then $s_3$ has $|x|^{-2}$ nonzero entries of modulus $|x|$, while $s_2$ has entries of modulus zero or $c$. The triangle inequality gives $|z|\le c/|x|$.

Let $b=b_{s_3}$, $p=|b|^2$, $R=\operatorname{Re}(\bar b(x+z))$ and $D_0=1-c^2-A+c B=\det G\in(0,1]$. Orthogonalizing the third state against the two top states gives
$$
 w=\frac2{1+c}+\frac{|b-(x+z)/(1+c)|^2(1-c^2)}{D_0}.
$$
On expanding, the coefficient of $B$ in $(3-w)D_0$ is $-(1-3c)$. Since $B\le2c$,
$$
 (3-w)D_0\ge1-p+(3+p)c^2-2A+2(1-c)R.                          \tag{8}
$$
If $p>1/4$, (2) applied in the phase of each overlap gives $R\ge0$. The right side is at least $1-\theta-1/4>0.06$. If $p\le1/4$ it is at least
$$
          3/4+(13/4)c^2-2A-(1-c)(|x|+|z|).
$$
For $|x|=|z|=1/4$ use $c\ge1/16$ to get a lower bound $45/1024$. Otherwise one of the moduli is at most $1/\sqrt{32}$, so the lower bound is at least $3/4-2(1/16+1/32)-1/4-1/\sqrt{32}>0.13$. In either case $w<2.957$.

This proves (7).

### 4.5. All three top and sharpness

S41670 gives the non-strict inequality. For strictness index each top state by its string of choices between $|0\rangle$ and $|+\rangle$. Reveal each coordinate independently with probability $1-1/\sqrt2$. The expected matrix of equality on revealed strings equals $G$, as each differing bit has to be hidden. Each partition matrix dominates the all-ones matrix divided by the number of parts, by Cauchy–Schwarz. There is positive probability of just one part, so $G$ dominates $\beta\,\mathbf1\mathbf1^*$ for some $\beta>1/3$. Since $b=\mathbf1$ this proves (1).

On $3k$ qubits take the strings which choose $|+\rangle$ on just the first, second or third block of $k$ sites, respectively. Each overlap is $2^{-k}$. For this triple $w=3/(1+2^{1-k})\to3$, proving sharpness.

## 5. Consequences and checks

In the original T frame, the same proof applies by unitary invariance. Any vector of rank at most three has squared fidelity strictly less than $3F^n$ by (1) and S41819. In particular $\chi_\delta(T^{\otimes n})\ge4$ whenever $1-\delta^2\ge3F^n$ for $0\le\delta<1$. For $n\le8$, every dimension at least four satisfies S41673 automatically because $F^{-8}<4$. Thus the first parameter pair left by this result is $(n,\dim W)=(9,4)$.

The verifier in this directory checks the finite comparisons with rational enclosures, the phase cases used in (3), the two-top identity, and the sign tests in (6). The argument for all $n$ is in the text.

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41673-three-state-capture/verify.py
~~~

**Scope.** This attack uses S48002–S48041, the next block after the pending drafts at the time of opening. I checked the existing work through S47921 and searched the literature on capture by three stabilizer states. The general conjecture S41673 and the rate in S41671 remain open. The new deductions have not been independently refereed.
