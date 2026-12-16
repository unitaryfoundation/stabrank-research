# Sharp capture for Hadamard orbits

**16 December 2026. Proposed S48023–S48027.** Let $H$ be the Hadamard matrix, $h=(\cos(\pi/8),\sin(\pi/8))$, $U_x=\bigotimes_i H^{x_i}$ and $F=\cos^2(\pi/8)$. This is the Clifford frame of [the companion note](README.md). In particular $U_x$ fixes $h^{\otimes n}$. Write $\rho=2^{-1/2}$, $\xi=1/F$ and
~~~math
 y=F^{-n/2}h^{\otimes n},\qquad p=|\langle s|y\rangle|^2,\qquad K_x=\langle s|U_x|s\rangle .
~~~

**Theorem.** Let $s$ be any unit stabilizer state and $C\subseteq\mathbb F_2^n$ a linear subspace. Write $`W_C=\operatorname{span}\{U_xs:x\in C\}`$ and $d_C=\dim W_C$. Then
~~~math
           \|P_{W_C}h^{\otimes n}\|^2\le d_CF^n                         \tag{1}
~~~
if **any** of the following holds.

* $\dim C\le3$.
* $p>4437/10000$, with no restriction on $C$.
* $K_x\ge0$ for all $x\in C$.

The starting stabilizer may be entangled across every cut. The masks may overlap and the orbit may be linearly dependent. This rules out one source of possible improvements to the approximate upper exponent via S41671. It leaves the general capture question S41673 open.

## 1. The eigenvalue to test

For $B\le C$ let $S_B=\sum_{x\in B}K_x$. The Gram matrix is a convolution on $B$. Its eigenvalues are $\lambda_\chi=\sum_{x\in B}\chi(x)K_x$, one per character. They are nonnegative, sum to $|B|$ and exactly $d_B$ are positive. In fact $\lambda_\chi/|B|$ is the squared norm of the corresponding symmetry component of $s$. We may assume $p>0$. The constant component is then present for every $B$. Since every orbit member has the same overlap with the target, only this component contributes and
~~~math
             \|P_{W_B}y\|^2=|B|p/S_B.                                 \tag{2}
~~~
It suffices to prove $d_CS_C\ge|C|p$. If every $K_x$ is nonnegative then $S_C$ is the largest eigenvalue, at least $|C|/d_C$. Apply $p\le1$ by S4550.

## 2. Starting states above the threshold

We call a product of $|0\rangle$ and $|+\rangle$ top. Write $t=\sqrt2-1$, $\theta=(1+t^2)^2/2=12-8\sqrt2$ and $\beta=(1+t^2)/2$. By Section 2 of the companion note, a non-top stabilizer has relative squared fidelity at most $\theta$. Moreover if that fidelity exceeds $\beta$, the state is a top product times a Bell pair $(|00\rangle+|11\rangle)/\sqrt2$ up to local Hadamards. Indeed the list there gives $(1+t^3)^2/2<\beta$ for the next positive cat and at most $\beta$ for an imaginary phase.

For $p>4437/10000$ we claim that, up to local Hadamards and phase, $s$ is either a top product times two Bell pairs or
~~~math
                    (|0^n\rangle+\lambda |u\rangle)/\sqrt2,\qquad
                    u\ne0,\quad\lambda\in\{1,i,-1,-i\},             \tag{3}
~~~
or top. This holds for product states by the six one-qubit fidelities. Otherwise take a maximally mixed site and denote the four postselection fidelities on the rest by $p_{Z\pm},p_{X\pm}$, scaled by $F^{-(n-1)}$. As in Section 2 of the companion note,
~~~math
 p=\frac{p_{Z+}+p_{X+}}{2\sqrt2}
       -\frac{t}{8F}(p_{Z-}+p_{X-}),\qquad
 p_{Z+}+p_{Z-}=p_{X+}+p_{X-}.
~~~
A top positive branch gives (3) by affine support. Otherwise if one positive fidelity is at most $\beta$, the bound is
~~~math
           p\le(\theta+\beta)/(2\sqrt2)-t(\theta-\beta)/(8F)
              =0.4436508138\ldots .
~~~
Here we used that the negative sum is at least the absolute difference of the positive fidelities and that the resulting bound increases in both fidelities.

Thus both positive branches contain a Bell pair. They have mutual overlap $\rho$ in modulus by maximal mixing of the measured site. Their Bell pairs must have the same support. With one shared qubit the contraction across the two pairs has modulus at most $1/2$ by the two normalized Bell matrices, and for disjoint pairs each contracts against a product at cost at most $\rho$. On the same pair the two Hadamard orientations are orthogonal, so the Bell factor agrees. It factors out of $s$ since the two measurement bras span the dual. The residual top products differ on exactly one qubit by their overlap. They have positive mutual inner product in the phases from postselection, since the reduced density on the measured site is $I/2$. The two orthogonal computational branches on that last qubit therefore give a second Bell pair up to local Hadamards.

Bell and top factors have nonnegative $K_x$. For (3) direct multiplication gives
~~~math
 K_x=\rho^{|x|}\left(\mathbf1_{x\cdot u=0}
                     +\operatorname{Re}\lambda\,\mathbf1_{u\subseteq x}\right).
~~~
Here inclusion refers to supports. Negative entries require $\lambda=-1$ and $|u|$ odd. In the product Hadamard eigenbasis every amplitude is nonzero. Up to a nonzero common factor at index $w$ it is $t^{|w|}-(-1)^{u\cdot w}t^{|u+w|}$, with the two weights of opposite parity. Thus $d_C=|C|$. If $`C_0=\{x\in C:x\cap u=\varnothing\}`$, the negative entries form at most one coset of $C_0$. The weight sum $\sum_{x\in C_0}\rho^{|x|}$ dominates the sum on any translate because the Walsh transform of $\rho^{|x|}$ is nonnegative. Applying this on the complement of $u$ yields
~~~math
 S_C\ge(1-\rho^{|u|})\sum_{x\in C_0}\rho^{|x|}
      \ge1-\rho^{|u|}\ >\ (1-t^{|u|})^2/2=p .
~~~
The last inequality follows directly for $|u|=1$ and from $1-\rho^3>1/2$ thereafter. This proves (1) above the threshold.

## 3. Common stabilizers and a compression bound

For $K_x\ne0$ put $e_x=-2\log_2|K_x|$. This is a nonnegative integer. Also $e_x\equiv |x|\pmod 2$, since expanding $H=\rho(X+Z)$ gives an integer times $\rho^{|x|}$. For a subspace $B$ write $D_B$ for $n$ minus the rank of the common **signed** stabilizer group of the states in its orbit. Its code has dimension $2^{D_B}$. Equations (2) and S4550 give
~~~math
                    p\le S_B\xi^{D_B}/|B|.                            \tag{4}
~~~

When $B$ has a basis $x_i$ with $K_{x_i}\ne0$, the common group is already determined by $s,U_{x_i}s$. To see this, take a signed Pauli $P$ stabilizing these states. Ignoring sign, conjugation by $U_x$ acts on binary Pauli labels as $I+N_x$, where on a selected qubit $N$ sends $(a,b)$ to $(a+b,a+b)$ and is zero elsewhere. Thus $N_xN_z=0$. The labels of all conjugates of $P$ by $B$ belong to the unsigned stabilizer of $s$ by linearity. At any generator step, a signed stabilizer of $s$ whose conjugate belongs to this unsigned group has the correct sign after conjugation. Otherwise it distinguishes $s$ from $U_{x_i}s$ perfectly, contradicting their nonzero overlap. Induction proves the assertion.

Take $s$ by a common Clifford to $|0^n\rangle$ and retain the notation $U_x$ for the transformed operators. For $K_x\ne0$ the state $U_xs$ has linear support $V_x$ of dimension $e_x$. The common code is the coordinate space on $V_B=\sum_i V_{x_i}$, since a common Pauli must be of $Z$ type, perpendicular to all the supports. In particular $D_B=\dim V_B$. This also proves
~~~math
 D_{B+B'}\le D_B+D_{B'}-e_z                                         \tag{5}
~~~
for any $z\in B\cap B'$ with $K_z\ne0$, when both spaces admit such bases. One can always use $z=0$.

For a plane $B=\langle x,z\rangle$ with nonzero $K_x,K_z$, let $w=x+z$. The overlap of the two supports, including the phases as in Section 3 of the companion note, gives
~~~math
 \frac{K_w}{K_x K_z}=\sum_{v\in V_x\cap V_z}\psi(v),
~~~
where $\psi$ is a quadratic phase with $\psi(0)=1$. If $K_w=0$ the intersection is nontrivial. Otherwise a negative sum has modulus at most half its length by the quadratic average calculation in Section 1 of the companion note. Therefore
~~~math
 D_B\le
 \begin{cases}
 e_x+e_z-1 & K_w=0,\\[2pt]
 (e_x+e_z+e_w)/2-\mathbf1_{K_xK_zK_w<0} & K_w\ne0.
 \end{cases}                                                        \tag{6}
~~~
Each finite $e$ on the plane is also a lower bound on $D_B$.

Suppose $C=B+\langle z\rangle$, $z\notin B$, $K_z\ne0$. On the common code of $B$ the compression of $U_z$ has norm at most
~~~math
                    2^{e_z/2-(D_C-D_B)} .
~~~
Every column of $U_z$ has support a translate of $V_z$ because $U_z$ is Clifford and computational basis vectors are Pauli translates. Nonzero entries have modulus $2^{-e_z/2}$. At most $2^{D_B+e_z-D_C}$ entries per column survive compression. The operator is Hermitian, so the same holds for rows. Apply this norm bound to the normalized sum of the $B$ orbit to obtain
~~~math
       |S_C-S_B|\le S_B\,2^{e_z/2-(D_C-D_B)}.                        \tag{7}
~~~

## 4. Small negative correlations

Suppose $K_x<0$ and $1\le e=e_x\le4$. We may either conclude (1) or use the stronger inequality
~~~math
                        p\le\theta(1+K_x)\xi^e/2 .                   \tag{8}
~~~
Indeed, let $P$ be the common code projector for $s,U_xs$, of check rank $n-e$. If two noncommuting local axes occur at a site in its group, the four-letter step of the S4550 proof gives $`\|Py\|^2\le \xi^e/(2F^2)=\theta\xi^e`$. Explicitly the subgroup trivial there has rank $n-e-2$. The partial expectation on that site is bounded by half the projector for this subgroup on the remaining sites, because the three lifted Paulis on the rest anticommute. If only the $Y$ axis occurs at some active site, the nonidentity coset has zero expectation, giving $`\|Py\|^2\le\xi^e/(2F)`$. Either inequality implies (8) via (2).

Otherwise each active site uses only one axis from $X,Z$. Conjugation by $U_x$ preserves the common signed group, so every position in $x$ must be free. This gives $|x|\le e$, and $e\le|x|$ by the integer expansion. The remaining sites must each be fixed to an individual eigenstate, since the group has full rank there. A negative eigenvalue at any site reduces the fidelity by $(1-F)/F<\theta$ and again gives (8).

We are left with $s=s_x\otimes s_0$ with $s_0$ top off $x$. Let $B$ consist of masks in $C$ supported on $x$. The full $+1$ Hadamard outcome on the $x$ sites has probability $p/\xi^e$. Off $x$ every outcome is possible and the probability of the trivial character on the restricted masks is at least $|B|/|C|$ by nonnegativity of all top correlations. Thus $S_C\ge |B|p/\xi^e$. On $B$ at least two characters occur since $-1<K_x<0$. Each extends to all $|C|/|B|$ possible characters on $C$ by varying the outcome off $x$. Consequently $d_CS_C/|C|\ge2p/\xi^e>p$.

## 5. Reduction to a finite check

We now prove (1) for $\dim C\le3$. By Section 2 we may take $0<p\le4437/10000$. A mask with $K_x=-1$ is impossible. Masks with $K_x=1$ form a subgroup that fixes $s$, and we replace $C$ by a linear complement. If the nonzero correlations span a proper subspace, the Gram matrix is a direct sum of identical blocks on its cosets. Both capture and dimension multiply by the number of cosets. Thus we need only deal with a basis of nonzero correlations, with $e_x\ge1$ at nonzero labels.

Choose a basis by successively taking the smallest $e$ outside the span so far, ignoring zero correlations. Write $a,b,c$ for the successive exponents as applicable. Dimensions of the orbit span at most three follow from S4550, S41819 and S48005. In the remaining cases $D_C\ge9$ is necessary for a counterexample by (4) and $\xi^8<4$. Likewise $d_C=8$ requires $D_C\ge14$ since $\xi^{13}<8$.

**First plane.** Let $B$ be the span of the first two generators. We check that every positive eigenvalue of its Gram matrix exceeds $1/25$ and
~~~math
                        S_B-4p/d_B>1/50 .                            \tag{9}
~~~
Only $p\le1/2$ is needed here. For $b\ge17$ every eigenvalue is at least $1-\rho-2\rho^{17}>1/4$. Use $S_B\ge1+K_1-2\rho^{17}$ where $K_1$ is the first generator correlation. If $K_1>0$ or $a\ge3$ this suffices immediately. For $K_1<0$ and $a=1,2$ use $p\le(1-\rho^a)\xi^a/2$ from (4). For $b\le16$ the script checks (9) using (4) on the plane and its lines and (6). The third correlation can be zero or have exponent in $[b,a+b]$ of parity $a+b$. This settles two generators. If $c\ge17$ each eigenvalue on $B$ splits into two values at distance at most $4\rho^{17}<1/50$ from it. A zero splits into two zeros by positivity. Positive eigenvalues remain positive, so $d_C=2d_B$ and (9) settles this case too.

**Three generators with $c\le16$.** Label the generators $1,2,4$ and add labels by binary XOR. For entries $5,6,7$ try zero and both signs at all exponents between $c$ and $c+a,c+b,c+D$ respectively, where $D$ is the upper bound (6) on $D_B$. The parities are $c+a,c+b,c+a+b$ respectively. These ranges follow from (5) and the basis choice. The script uses the following tests.

1. Reject negative Walsh eigenvalues or $S_C=0$. Count positive eigenvalues for $d_C$. Before generating all entries, any positive plane eigenvalue gives at least one positive child and one exceeding $4\rho^c$ gives two. Each unassigned correlation off $B$ is at least $-\rho^c$.
2. Use (4) on the first plane and its lines, then on every plane with two nonzero correlations. Reject a plane whose bound (6) is below a finite exponent on it. Bound $D_C$ using (5) on each plane and outside generator and each pair of planes.
3. Apply $\xi^{D_C}<d_C$ or $d_CS_C>8p$ whenever the bounds imply either one. For $d_C=8$ use (8) as needed and check (7) with $D_C\ge14$ on the first plane.

These tests leave no pattern. They only discard cases that are impossible or already satisfy (1). The script uses integer intervals with unit $2^{-80}$. A nonzero Walsh sum has absolute value at least $2^{-51}$, because its product with its algebraic conjugate is a nonzero multiple of $2^{-48}$ (all exponents are at most 48), and the conjugate has absolute value at most eight. The sign test is therefore exact. Bounds on $\xi^j$ round upward at every multiplication.

## Reproduction

~~~sh
python3 -u scripts/run_capped.py --gib 1 --floor 10 attacks/auto-S41673-three-state-capture/verify_orbit.py
~~~

Expected output is 4,042 first planes, 86,707 third-generator trials and 25,857 full tests. The counts concern candidate correlation patterns. No enumeration of stabilizers at a fixed qubit count is used in the proof.
