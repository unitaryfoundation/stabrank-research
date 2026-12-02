# Referee report on S42044

Referee of the Statement of S42044 (parts 1 and 2), proof in `01-product-spans.md`.

Referee: independent agent (not the prover), 2026-12-02. Every formula below was recomputed by hand; no code was run.

## 0. What is claimed

Part 1: the sector certificate ($q\ge0$, diagonal $D\succeq0$, $k|_L\succeq qJ+D$, $q+\min D\ge\xi$) exists iff $|L|=1$ or $L$ is one of the five listed pairs. Part 2: two fidelity-$F$ letters at rotation angle $\varphi\notin\{0,\pi\}$ about the $T$ axis give, for some $m$, $\mathrm{cap}>2F^m$ for the span of $u^{\otimes m},u'^{\otimes m}$; numerical claims at $\varphi=\pi/2$; failure at $\varphi=\pi$.

## 1. Notation, kernel k(a,b), values of c

**Well-definedness.** Replacing $a$ by $e^{i\alpha}a$ multiplies $\langle a|b\rangle$ and $\langle a|T\rangle$ by $e^{-i\alpha}$, so $k$ is a function of rays. With $x_a=a/\langle T|a\rangle$: $\langle x_a|x_b\rangle=\langle a|b\rangle/(\overline{\langle T|a\rangle}\langle T|b\rangle)=\langle a|b\rangle/(\langle a|T\rangle\langle T|b\rangle)$. Correct; $k(a,a)=1/f_a$.

**The Clifford map.** $\omega=e^{i\pi/4}$. $S^\dagger T=(|0\rangle+e^{-i\pi/4}|1\rangle)/\sqrt2$ (since $-i\omega=e^{-i\pi/4}$). $H$ of this is $\frac12[(1+e^{-i\pi/4})|0\rangle+(1-e^{-i\pi/4})|1\rangle]=e^{-i\pi/8}[\cos\frac\pi8|0\rangle+i\sin\frac\pi8|1\rangle]$, and $S^\dagger$ turns $i\sin$ into $\sin$. So $\Gamma T=e^{-i\pi/8}\hat v$. Correct.

**Images of the stabilizer states** (up to phase), computed step by step through $S^\dagger,H,S^\dagger$:
$|0\rangle\mapsto|{-i}\rangle$, $|1\rangle\mapsto|{+i}\rangle$, $|+\rangle\mapsto|+\rangle$, $|{+i}\rangle\mapsto|0\rangle$, $|-\rangle\mapsto|-\rangle$, $|{-i}\rangle\mapsto|1\rangle$.

**Coordinates.** Write $\Gamma a=\alpha\hat v+\beta\hat v^\perp$. Since $\langle T|a\rangle=e^{i\pi/8}\alpha$, $\Gamma x_a=e^{-i\pi/8}(\hat v+c_a\hat v^\perp)$ with $c_a=\beta/\alpha$, and $k(a,b)=1+\bar c_ac_b$ (unitarity of $\Gamma$, $\hat v\perp\hat v^\perp$). Correct. With $t=\tan\frac\pi8=\sqrt2-1$, $t^2=3-2\sqrt2=\kappa$:
- $|{+i}\rangle\mapsto|0\rangle$: $c=-\sin/\cos=-\sqrt\kappa$.
- $|+\rangle\mapsto|+\rangle$: $c=(\cos-\sin)/(\cos+\sin)=(1-t)/(1+t)=(2-\sqrt2)/\sqrt2=\sqrt2-1=+\sqrt\kappa$.
- $|{-i}\rangle\mapsto|1\rangle$: $c=\cos/\sin=1/\sqrt\kappa$.
- $|-\rangle\mapsto|-\rangle$: $c=-(\cos+\sin)/(\cos-\sin)=-1/\sqrt\kappa$.
- $|0\rangle\mapsto|{-i}\rangle$: $\alpha=(\cos-i\sin)/\sqrt2$, $\beta=(-\sin-i\cos)/\sqrt2=-i\alpha$, $c=-i$.
- $|1\rangle\mapsto|{+i}\rangle$: $c=+i$.

So $c\in\{\pm\sqrt\kappa\ (\text{top}),\pm i\ (\text{middle}),\pm1/\sqrt\kappa\ (\text{bottom})\}$, as stated. Correct.

**Diagonal check.** $1+\kappa=4-2\sqrt2=4/(2+\sqrt2)=1/F=\xi$; $1+1=2$; $1+1/\kappa=(4-2\sqrt2)(3+2\sqrt2)=4+2\sqrt2=4/(2-\sqrt2)=1/(1-F)$. Correct.

**Products $\bar c_ac_b$.** $(+,-)$: $\sqrt\kappa\cdot(-1/\sqrt\kappa)=-1$; $(+i,-i)$: $-\sqrt\kappa\cdot1/\sqrt\kappa=-1$; $(0,1)$: $\overline{(-i)}\cdot i=-1$; top pair $-\kappa$; bottom pair $-1/\kappa$; top-middle $\pm i\sqrt\kappa$; middle-bottom $\pm i/\sqrt\kappa$; $(+,-i)$: $+1$, $(+i,-)$: $(-\sqrt\kappa)(-1/\sqrt\kappa)=+1$. All correct.

**Direct cross-checks in the original frame** (independent of $\Gamma$):
- $k(+,+i)$: $\langle+|{+i}\rangle=(1+i)/2$, $\langle+|T\rangle=\langle T|{+i}\rangle=(1+\omega)/2$, $(1+\omega)^2=(1+i)(1+\sqrt2)$, so $k=2/(1+\sqrt2)=2\sqrt2-2=1-\kappa$. Agrees with $1+\bar c_+c_{+i}=1-\kappa$.
- $k(+,0)=2/(1+\omega)=2\sqrt2/((\sqrt2+1)+i)=1-i(\sqrt2-1)$. Agrees with $1+\sqrt\kappa\cdot(-i)$. This also confirms the conjugation convention.

## 2. Lemma 1 and Lemma 2.1 (the "if" direction)

**Lemma 1.** For $y=\sum_A\mu_Ax_A\in W$: $\langle T^{\otimes m}|y\rangle=\sum\mu_A$ (each $\langle T|x\rangle=1$), $\|y\|^2=\mu^*K\mu$; $\mathrm{cap}_W=\max|\langle T|y\rangle|^2/\|y\|^2$ for unit $T$. For $K\succ0$ the sup of $|\mathbf 1^*\mu|^2/\mu^*K\mu$ is $\mathbf 1^*K^{-1}\mathbf 1$ (Cauchy-Schwarz in the $K$ inner product). Schur: $\begin{pmatrix}K&\mathbf 1\\\mathbf 1^*&t\end{pmatrix}\succeq0$ iff $t\ge\mathbf 1^*K^{-1}\mathbf 1$ iff $K\succeq t^{-1}J$ ($t>0$). With $t=RF^m$: $K\succeq(\xi^m/R)J$. Correct; it needs only $\langle T|a\rangle\ne0$, so it applies to the non-stabilizer letters of part 2.

**Lemma 2.1 (gives "if").** Check $\xi p=2\kappa$ for $p=1-2^{-1/2}$: $\xi=2(2-\sqrt2)=2\sqrt2(\sqrt2-1)$, $p=(\sqrt2-1)/\sqrt2$, product $2(\sqrt2-1)^2=2\kappa$. So $q=\xi-2\kappa=1-\kappa>0$, $d=2\kappa$, $q+d=\xi$. The matrix $k-qJ-dI$ has diagonal $1+|c_a|^2-\xi=|c_a|^2-\kappa$ and off-diagonal $1+\bar c_ac_b-q$.
- Top pair: diagonal $0,0$; off-diagonal $1-\kappa-(1-\kappa)=0$. Zero matrix. Correct.
- Bottom pair: diagonal $1/\kappa-\kappa$ twice; off-diagonal $1-1/\kappa-1+\kappa=-(1/\kappa-\kappa)$. Equals $(1/\kappa-\kappa)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0$. Correct.
- $\{0,1\}$: diagonal $1-\kappa$ twice; off-diagonal $1-1-(1-\kappa)=-(1-\kappa)$. PSD. Correct.
- $\{+,-\}$, $\{+i,-i\}$ with $p=1$, $q=0$, $d=\xi$: diagonal $0$ and $1/\kappa-\kappa$, off-diagonal $1-1=0$. PSD. Correct.
- Singleton: $q=\xi$, $D=0$, $k(a,a)=1/f_a\ge1/F=\xi$. Correct.

In every case $q\ge0$, $D=dI\succeq0$ and $q+\min D=\xi$, so each of the five pairs and every singleton has a certificate. The "if" direction holds.

## 3. Proposition 3 (part 1): rank-2 argument, cases (a) and (b), the five sets

**Count.** 15 pairs of the six states: top pair, bottom pair, $\{0,1\}$, two orthogonal top-bottom pairs (5); top-middle $2\cdot2=4$, middle-bottom $4$, non-orthogonal top-bottom $\{+,-i\},\{+i,-\}$ (2): 10. Correct.

**Rank.** With $w_a=\bar c_a$: $(ww^*)_{ab}=\bar c_ac_b$, so $k|_L=\mathbf 1\mathbf 1^*+ww^*$, rank $\le2$. The six $c$ values are distinct, so for $|L|\ge2$, $w\notin\mathrm{span}(\mathbf 1)$; $\mathbf 1,w$ independent. Correct.

**(a) $q\ge\xi$.** $k-\xi J=(k-qJ-D)+(q-\xi)J+D\succeq0$. And $k-\xi J=ww^*-\kappa\mathbf 1\mathbf 1^*$. The space $w^\perp$ has dimension $|L|-1\ge1$; if it were inside $\mathbf 1^\perp$ then $\mathbf 1\in\mathrm{span}(w)$, contradicting independence. So some $z\perp w$ has $\mathbf 1^*z\ne0$, and $z^*(k-\xi J)z=-\kappa|\mathbf 1^*z|^2<0$. Contradiction. Correct.

**(b) $q<\xi$, $|L|\ge3$.** $D(a,a)\ge\xi-q>0$ for every $a$, so $qJ+D\succ0$. $\mathrm{rank}\,k|_L\le2<|L|$ gives $0\ne z\in\ker k|_L$ and $z^*(k-qJ-D)z=-z^*(qJ+D)z<0$. Correct.

**(b), pair with a top letter $a$.** $k(a,a)=\xi$, so the $(a,a)$ entry of $k-qJ-D$ is $\xi-q-D(a,a)\le0$; PSD forces it to be $0$, and a PSD matrix with a zero diagonal entry has that row zero. The off-diagonal entry is $k(a,b)-q$ ($D$ diagonal), so $k(a,b)=q\in[0,\xi)$, i.e. $\bar c_ac_b\in[-1,\kappa)$ real. Top-middle: $\pm i\sqrt\kappa$, not real. Non-orthogonal top-bottom: $\bar c_ac_b=1$, $k(a,b)=2>\xi\approx1.1716$. Both impossible. (Consistency: the admissible pairs with a top letter have $\bar c_ac_b=-\kappa$ or $-1$, inside $[-1,\kappa)$.) Correct. The proof writes "$\le\xi$" and "$[-1,\kappa]$"; the strict version holds in case (b) but the weaker one suffices.

**(b), middle $a$ with bottom $b$.** PSD needs nonnegative diagonals, each at most $k(\cdot,\cdot)-\xi$: $2-\xi=1-\kappa$ and $(1+1/\kappa)-(1+\kappa)=1/\kappa-\kappa$, both positive, so the product of the diagonals is at most $(1-\kappa)(1/\kappa-\kappa)=1/\kappa-1-\kappa+\kappa^2$. The off-diagonal is $(1-q)\pm i/\sqrt\kappa$ with $1-q$ real, modulus squared $(1-q)^2+1/\kappa\ge1/\kappa$. Since $-1-\kappa+\kappa^2<0$ ($\kappa\approx0.1716$, $\kappa^2\approx0.0294$), the $2\times2$ determinant is negative. Impossible. Correct.

Cases (a) and (b) are exhaustive in $q$, and every non-admissible pair falls under (a) or one of the two (b) subcases (top-middle and top-bottom by the top letter, middle-bottom by the determinant). So "only if" holds, and exactly the five pairs and singletons pass. **Part 1 is correct.**

## 4. Proposition 4 (part 2): phase rotation, gamma, capture ratio

**Rotation multiplies $c$ by a phase.** $\Gamma$ is unitary, so it acts on the Bloch sphere by an element of $SO(3)$ taking the $T$ axis to the $\hat v$ axis and preserving rotation angles. A Bloch rotation by $\varphi$ about $\hat v$ is (up to phase) the unitary $\hat v\mapsto\hat v$, $\hat v^\perp\mapsto e^{i\varphi}\hat v^\perp$, which sends $\alpha\hat v+\beta\hat v^\perp$ to $\alpha\hat v+e^{i\varphi}\beta\hat v^\perp$, so $c\mapsto e^{i\varphi}c$. Correct (the sign of $\varphi$ is irrelevant: $\varphi\to-\varphi$ conjugates $\gamma$, and the ratio below depends on $\mathrm{Re}\,g$ and $|g|$ only). Fidelity $f=1/(1+|c|^2)=F$ iff $|c|^2=\kappa$. Correct.

**$\gamma$.** $c_{u'}=e^{i\varphi}c_u$, $|c_u|^2=\kappa$: $k(u,u')=1+\bar c_ue^{i\varphi}c_u=1+\kappa e^{i\varphi}$; $k(u,u)=1+\kappa=\xi$. Correct.

**Closed form.** $u\ne u'$ as rays, so $u^{\otimes m},u'^{\otimes m}$ are independent. $K=\begin{pmatrix}A&B\\\bar B&A\end{pmatrix}$, $A=\xi^m$, $B=\gamma^m$, $K^{-1}=\frac1{A^2-|B|^2}\begin{pmatrix}A&-B\\-\bar B&A\end{pmatrix}$, $\mathbf 1^*K^{-1}\mathbf 1=\frac{2(A-\mathrm{Re}B)}{A^2-|B|^2}=2F^m\frac{1-\mathrm{Re}\,g}{1-|g|^2}$, $g=B/A=(\gamma/\xi)^m$. Correct. $|\gamma|<1+\kappa$ for $e^{i\varphi}\ne1$ (strict triangle inequality), so $0<|g|<1$ ($\gamma\ne0$ as $\kappa<1$); ratio $>1$ iff $|g|^2>\mathrm{Re}\,g$, in particular if $\mathrm{Re}\,g<0$. Correct.

**Existence of $m$.** $\mathrm{Re}\,\gamma=1+\kappa\cos\varphi\ge1-\kappa>0$, $\mathrm{Im}\,\gamma=\kappa\sin\varphi\ne0$ for $\varphi\notin\{0,\pi\}$; so $\theta=\arg\gamma\in(-\frac\pi2,\frac\pi2)\setminus\{0\}$ and $\arg g=m\theta$. Let $m_0$ be least with $m_0|\theta|>\pi/2$; then $m_0|\theta|\le\pi/2+|\theta|<\pi$, so $\cos(m_0\theta)<0$, $\mathrm{Re}\,g<0$. Correct.

**$\varphi=\pi/2$.** $\gamma=1+i\kappa$. $\kappa^2=17-12\sqrt2$, $1+\kappa^2=18-12\sqrt2=6\kappa$; $(1+\kappa)^2=(4-2\sqrt2)^2=24-16\sqrt2=8\kappa$; $|\gamma/\xi|^2=3/4$. $\theta=\arctan\kappa$. Correct.

**Numerics at $\varphi=\pi/2$** (hand computation). Series: $\theta=\arctan0.1715729=0.1699185$. Ratio $>1$ iff $|g|>\cos(m\theta)$ when $\cos>0$, always when $\cos<0$; $|g|=(3/4)^{m/2}$.
- $m=1..6$: $(|g|,\cos m\theta)=(0.866,0.986),(0.750,0.943),(0.650,0.873),(0.563,0.778),(0.487,0.660),(0.422,0.524)$: ratio $<1$.
- $m=7$: $7\theta=1.189430$, $\cos=0.37219$, $|g|=0.36535$, $\mathrm{Re}\,g=0.13598>|g|^2=0.13348$; ratio $0.86402/0.86652=0.9971<1$. Ratio minus one is negative, as claimed.
- $m=8$: $8\theta=1.359348$, $\cos=\sin(0.211448)=0.20988$, $|g|=0.31641$, $\mathrm{Re}\,g=0.06641<|g|^2=0.10011$; ratio $0.93359/0.89989=1.0375>1$. Positive, as claimed.
- $m=9$: $\cos(1.529267)=0.04152>0$ but $<|g|=0.27402$: ratio $>1$.
- $10\le m\le27$: $m\theta\in[1.6992,4.5878]\subset(\pi/2,3\pi/2)=(1.5708,4.7124)$, so $\mathrm{Re}\,g<0$, ratio $>1$. ($\pi/2/\theta=9.244$, $3\pi/2/\theta=27.733$.)
- $m=28$: $28\theta=4.75772$, $\cos=\sin(0.04533)=0.04531>|g|=0.75^{14}=0.01782$: ratio $<1$. So $8\le m\le27$ is exactly the maximal run starting at 8; the Statement claims only "every $8\le m\le27$". Correct.
- $m=13$: $13\theta=2.2089405$, $\cos=-\cos(0.9326522)=-0.5957058$ (Taylor to $x^{10}$), $|g|=0.75^{6.5}=0.1541339$, $\mathrm{Re}\,g=-0.0918185$, $|g|^2=0.75^{13}=0.0237573$; ratio $=1.0918185/0.9762427=1.11839$. Rounds to $1.1184$. Correct. (Neighbours: $m=12$: $1.1157$; $m=14$: $1.1164$; $m=15$: $1.1107$, consistent with "largest for $m\le30$" in the proof file, which is not part of the Statement.)

**$\varphi=\pi$.** $\gamma=1-\kappa\in(0,\xi)$, $g=((1-\kappa)/\xi)^m\in(0,1)$, ratio $(1-g)/(1-g^2)=1/(1+g)<1$ for every $m$. Correct.

**Part 2 is correct.**

## 5. check_pairs.py and numerical values

Not run; read. Constants $\kappa=3-2\sqrt2$, $\xi=1+\kappa$, $F=1/\xi$ are right. Part (i) tests only the equal-weight case $D=(\xi-q)I$ on a $q$-grid, which is a sanity check of Lemma 2.1 and of the failures, not of general $D$ (the proof handles general $D$). Part (ii): `g1=(1+1j*k)/xi` is $\gamma/\xi$ for $c_u=\sqrt\kappa$, $c_{u'}=i\sqrt\kappa$ ($\bar c_uc_{u'}=i\kappa$), `closed` is $(1-\mathrm{Re}\,g)/(1-|g|^2)$, and the Gram matrix `[[xi^m,(1+ik)^m],[(1-ik)^m,xi^m]]` is $K$ for the normalised vectors $x_u^{\otimes m},x_{u'}^{\otimes m}$ with the right conjugation ($K(u,u')=\gamma^m$, $K(u',u)=\bar\gamma^m$); `1 @ solve(K,1)/(2F^m)` is the ratio. So the script compares the right closed form against the right Gram solve. My hand values at $m=7,8,13$ agree with the reported signs and with $1.1184$.

## 6. Remarks (do not affect the Statement)

1. `check_pairs.py` labels `"mid+ [0]": 1j`, but in the stated frame $c(|0\rangle)=-i$ and $c(|1\rangle)=+i$ (§1 above). The two middle labels are swapped; harmless, since only $\pm$ products enter.
2. The script's docstring promises "plus exact test" in (i); only the grid test is present.
3. In Proposition 3 (b), top letter: the proof writes $k(a,b)=q\le\xi$, $\bar c_ac_b\in[-1,\kappa]$; in case (b) it is strict ($q<\xi$). The weaker form suffices.
4. Proposition 4 asserts the run of $m$ is $8..27$ for $m\le30$; I confirm the ratio is $<1$ at $m=28$ as well as $m\le7$, so the run is exact (the Statement claims only $8\le m\le27$).
5. The Description's consequence for tensor powers uses multiplicativity of capture, $\|(P_W\otimes P_{W'})(\psi\otimes\psi')\|^2=\|P_W\psi\|^2\|P_{W'}\psi'\|^2$, which is correct; it is not part of the Statement.

## Verdict

Verdict: Correct
