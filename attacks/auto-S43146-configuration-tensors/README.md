# S43146 (exploratory, linked to S43105): Pauli-configuration tensors beyond $\mathcal L_n$

Agent B, run 24, 2026-12-02. Branch `auto/S43146-configuration-tensors`, cut from `main`. Id block S43146-S43185.

## Card

S43146 is a new question, stated in this round: is there a linear "configuration map" $\Lambda$ from $b$ qubits to tripartite tensors, other than the Pauli tensor $\mathcal L_1$ of [[S43102]], whose rate on $|T\rangle^{\otimes b}$ beats the rate of $\mathcal L_1$ at the same spectral point?

## Why (the stated link)

The goal [[S43105]] ($c_T\ge0.07$) is claimed by pull request 104 with a different method (polynomial degree thresholds). This round does not attack S43105 itself. It studies the direction that the Description of S43105 and the barrier [[S43104]] leave open: the tensor $\mathcal L_n$ of S43102 gives at most $0.065626$ if the rectangular exponents of [[S43101]] are exact, so $0.07$ needs a different tensor. A configuration map with a larger rate at the point of S43101 would give a route to S43105. A proof that every Pauli-configuration map is capped at the rate of $\mathcal L_1$ would be a barrier card for that route.

## Method

1. **General principle.** For a linear map $\Lambda:(\mathbb C^2)^{\otimes n}\to A\otimes B\otimes C$ and a spectral point $\phi$, $\chi(\psi)\ge\phi(\Lambda\psi)/\max_s\phi(\Lambda s)$. This follows from subadditivity of $\phi$ under sums.
2. **Stabilizer side.** For $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)\otimes M_g$ with $G$ a set of Paulis, bound $\max_s\phi(\Lambda_Gs)$ by the coset classes of $G$ modulo the stabilizer group of $s$.
3. **Non-stabilizer side.** Lower-bound $\phi(\Lambda_G T^{\otimes b})$ by degenerations to tensors whose value is known: matrix multiplication tensors and the semidirect sums of Li's inequality [[S43100]].
4. **Comparison.** Compare with the rate $a\,t_A+(t_B+t_C)/2-1$ of S43102, and look for either a gain or a structural cap.

## Card ids

S43146-S43185 (reserved in the claim pull request).

## Log

- 2026-12-02 run 24: claimed; notes started.
- 2026-12-02 run 24: `README.md#01-configuration`.
  - **Proposition 1 (configuration bound).** The rate of a Pauli set $G$ on $b$ qubits through a degeneration $W$ is $\frac1bJ_G(W)$. The constraint is $|G|\ge\underline R(W)$.
  - **Optimality of $\mathcal L_1$ within the tried families.** With Li's inequality, EPR pieces are optimal at $b=1$, which is $\mathcal L_1$. $1_A$-generic sums of $\langle2,2,r\rangle$ pieces would reach the S43104 cap, but Strassen's equations force $|G|\ge3R$, and they then give only half of $\mathcal L_1$'s gain.
  - **Open.** $1_A$-degenerate targets at $b\ge2$.
  - **Next.** Search the two-qubit Pauli configurations of $T\otimes T$ for such targets, then card S43146 (question) and a reduction to S43105.
- 2026-12-02 run 25: `README.md#02-thresholds-and-koszul` and `koszul.py`.
  - **The bar.** 0.07 needs the gain factor $c\ge0.4219$, against $a=0.4150$. That means the ratio $|G|/S\le2^{0.578b}$.
  - **Koszul bounds close most candidates.** The two-qubit $\langle2,2,5\rangle$ mixture (both identifications tested) and the middle layers at $b=2,3,4$ are all closed.
  - **Still open.** Four-qubit layers 1 to 3: $\underline R\ge70$ against the 69 needed for 0.07 and the 70.9 of $\mathcal L_1^{\otimes4}$.
  - **Pattern.** Border rank is at least $(3/2)^bS$ in every case computed.
  - **Four qubits at $p=4$.** The bound is only 67.2, so 70 stays best.
- 2026-12-02 run 25, continued: `README.md#03-matmul-targets`.
  - **Counting does not cap the method.** Under the VW26 exponents, a single matrix-multiplication target $\langle2^P,2^P,2^Q\rangle^{\otimes m}$ has $c\to\frac12-\frac1{8k}$, which passes the 0.07 bar at $k\ge1.6$. The $(3/2)^bS$ pattern is therefore a finite-size effect.
  - **The real question.** Realizability: does the Pauli configuration of $T^{\otimes b}$ degenerate to matrix-multiplication tensors with $|G|\approx\tilde R$? S43146 will be stated in this form.

# 01-configuration

## 01 Pauli-configuration tensors: the rate of a degeneration target

Notation as in `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`: $\phi$ is a spectral point on $\{A,B,C\}$ ([[S41561]]), $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$, $\Sigma=t_A+t_B+t_C$, and $a=\log_2\frac43$. $E_{XY}(m)$ is the EPR tensor of dimension $m$ between $X$ and $Y$ (product vector at the third party), with $\phi(E_{XY}(m))=m^{d_\phi(X,Y)}$.

### 1. The configuration map

Fix $b\ge1$ and a set $G$ of $b$-qubit Pauli operators, distinct modulo phase. For $\psi\in(\mathbb C^2)^{\otimes b}$ put
$$\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C .$$
For $n=bm$ qubits put $\Lambda=\Lambda_G^{\otimes m}$ (Pauli set $G^m$). $\mathcal L_1$ of [[S43102]] is $b=1$, $G=\{I,X,Z\}$.

**Proposition 1 (configuration bound).** If $W$ is a degeneration of $\Lambda_G\psi$, then
$$\tfrac1{bm}\log_2\chi(\psi^{\otimes m})\ \ge\ \tfrac1b\Big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\Big)=:\tfrac1bJ_G(W).$$

Proof. This is the proof of S43102 with $G$ in place of $\{0,1,2\}$.
- **Stabilizer side.** Lemma 1 there uses only that $P_gs$ and $P_hs$ are parallel or orthogonal. So $\phi(\Lambda s)=\sum_xm_x^{t_A}\le2^{n(1-t_A)}|G|^{mt_A}$ for every $n$-qubit stabilizer state $s$: there are at most $2^n$ classes, and $\sum m_x=|G|^m$.
- **The power side.** Multiplicativity and monotonicity give $\phi(\Lambda\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$.
- **Combining.** Subadditivity over a stabilizer decomposition with $r$ terms gives $\phi(W)^m\le r\,2^{n(1-t_A)}|G|^{mt_A}$. $\square$

For $\mathcal L_1$ with $W=E_{AB}(2)\oplus_AE_{AC}(2)$ (Lemma 2 of S43102) this is the rate $a\,t_A+\frac{t_B+t_C}2-1$.

**Constraint.** Since $\Lambda_G\psi$ has rank at most $|G|$, every degeneration $W$ has border rank $\underline R(W)\le|G|$. In particular $|G|$ is at least each flattening rank of $W$.

### 2. What the lower-bound tools give

The only lower bound available on $\phi(W)$ for a general spectral point is Li's inequality ([[S43100]]):
$$\phi\Big(\textstyle\sum_iU_i\Big)\ \ge\ \Big(\textstyle\sum_i\phi(U_i)^{1/t_A}\Big)^{t_A}$$
for a semidirect sum along $A$ (shared $A$, disjoint supports at $B$ and $C$), with each piece $U_i$ of known value. Take $t_B=t_C=\tau$ in what follows; the point of [[S43101]] that S43103 uses is of this kind up to the symmetry $B\leftrightarrow C$.

**(a) EPR pieces.** Let $d=2^b$, and let $W$ have $k_1$ pieces $E_{AB}(d)$ and $k_2$ pieces $E_{AC}(d)$, with $k=k_1+k_2$.
- Li gives $\phi(W)\ge k^{t_A}d^{\tau}$.
- The $B$ and $C$ flattenings give $|G|\ge k_1d+k_2$ and $|G|\ge k_2d+k_1$, hence $|G|\ge k(d+1)/2$.
- So
$$\tfrac1bJ_G(W)\ \le\ \tau-1+t_A\Big(1-\tfrac1b\log_2\tfrac{2^b+1}2\Big).$$
The bracket is $a$ at $b=1$, and $1-\frac1b\log_2\frac{2^b+1}2$ decreases in $b$ (0.415, 0.339, 0.277, ...). With EPR pieces, blocks of more than one qubit lose. Li's gain $k^{t_A}$ is paid back by the flattening count $|G|^{t_A}$, and the overhead $\frac{d+1}2$ per piece grows with $d$.

**(b) Matrix-multiplication pieces.** Take pieces $\langle p,q,r_i\rangle=E_{AB}(p)\otimes E_{AC}(q)\otimes E_{BC}(r_i)$ with $pq=d$, and put $R=\sum r_i$.
- The value is $\phi(W)\ge d^\tau R^{t_A}$ at $p=q$.
- The flattenings give only $|G|\ge\sqrt d\,R$. That would give $\frac1bJ=\tau-1+\frac{t_A}2=\frac12(\Sigma-2)$, exactly the cap of [[S43104]], beating $\mathcal L_1$ by $(\frac12-a)t_A$.
- **Strassen kills it** (worked out at $b=2$, $p=q=2$):
  - The $A$-slices of the semidirect sum are $\alpha\mapsto\bigoplus_i\alpha\otimes I_{r_i}$, so $W$ is $1_A$-generic.
  - Restrict $A$ to $\langle I,E_{12},E_{21}\rangle$. The commutator $[E_{12},E_{21}]=\mathrm{diag}(1,-1)$ has full rank, so Strassen's equations give $\underline R(W)\ge2R+\frac12\cdot2R=3R$.
  - With $|G|\ge3R$: $\frac1bJ\le\tau-1+\frac a2t_A$, half the gain of $\mathcal L_1$.
  - This matches the known border rank $3n$ of $\langle2,2,n\rangle$.

**(c) Why $\mathcal L_1$ escapes.** $E_{AB}(2)\oplus_AE_{AC}(2)$ is $1_A$-degenerate: the slice $xa_0+ya_1$ has rank 2 on $\mathbb C^3$. Its border rank 3 equals its $B$ and $C$ flattening ranks.

### 3. What a gain needs

A target $W$ beating $\mathcal L_1$ at $t_B=t_C=\tau$, $b\ge2$, must have Li value above $d^{\tau}(\underline R(W))^{t_A}\cdot2^{-b(1-a)t_A}$ (by Proposition 1). EPR pieces cannot reach it ((a)), and $1_A$-generic matrix-multiplication sums cannot either ((b)). The candidates left are $1_A$-degenerate semidirect sums with pieces of value above $d^\tau$, whose border rank stays at their flattening rank.

# 02-thresholds-and-koszul

## 02 What a target must achieve, and Koszul bounds on the candidates

### 1. The gain factor and the threshold for 0.07

Let $W$ be a semidirect sum along $A$ of $S$ *full* pieces on a $b$-qubit block, $d=2^b$. A full piece is $E_{AB}(2^j)\otimes E_{AC}(2^{b-j})$, with the $j$ qubits of a set $J$ going to $B$ and the others to $C$. Assume the pieces come in $B\leftrightarrow C$ symmetric pairs, as the layers below do. Then:
- Li's inequality [[S43100]] and AM-GM on each pair give $\log_2\phi(W)\ge t_A\log_2S+b\frac{t_B+t_C}2$.
- Proposition 1 of `README.md#01-configuration` gives the rate
$$\tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1-\tfrac1b\log_2\rho,\quad\rho=|G|/S.$$
- For $\mathcal L_1$, $\rho=\frac32$ at $b=1$, so $c=a=0.41504$.
- Inserting [[S43101]] with $k=2c\in(\frac12,1]$, as in S43103, gives the rate $c-\frac12+\frac1{16c}$.
- This is $\ge0.07$ iff $c\ge c^*\approx0.4219$. The required ratios are
$$\rho\le2^{b(1-c^*)}=2^{0.5781b}:\qquad b=2:\ 2.229,\quad b=3:\ 3.33,\quad b=4:\ 4.96 .$$

**Constraint.** The bar is low (from $a=0.4150$ to $0.4219$), but $|G|\ge\underline R(W)$. So a target needs $\underline R(W)\le\rho S$.

### 2. Candidates and bounds

The script is `koszul.py`. A piece is given by its set $J$ of qubits sent to $B$. The script prints Koszul-flattening lower bounds $\operatorname{rank}T_{A'}^{\wedge p}/\binom{n-1}{p}$, with $A'$ a random $n=2p+1$-dimensional restriction of $A$; the full-$A$ bound is at $p=1$. All pieces use the natural identification of $A$ that $W^{\otimes b}$ induces ("untwisted"); one twisted case is marked.

| $b$ | pieces | $S$ | $B=C$ dim | Koszul $\underline R\ge$ | $\rho\ge$ | needed $\rho\le$ | $\mathcal L_1^{\otimes b}$ ratio |
|---|---|---|---|---|---|---|---|
| 1 | $\{0\},\emptyset$ ($\mathcal L_1$ target) | 2 | 3 | 3 | 1.5 | - | 1.5 |
| 2 | all four ($W\otimes W$) | 4 | 9 | 9 | 2.25 | 2.229 | 2.25 |
| 2 | $\{0\},\{1\}$ (middle layer) | 2 | 4 | 6 | 3 | 2.229 | 2.25 |
| 2 | five $\{0\}$ (= $\langle2,2,5\rangle$), $\{01\},\emptyset$ | 7 | 15 | 18 | 2.571 | 2.229 | 2.25 |
| 2 | same, three $\{0\}$ and two $\{1\}$ (twisted) | 7 | 15 | 18 | 2.571 | 2.229 | 2.25 |
| 3 | layers 1 and 2 | 6 | 18 | 21 | 3.5 | 3.33 | 3.375 |
| 4 | layer 2 | 6 | 24 | 40 | 6.67 | 4.96 | 5.06 |
| 4 | layers 1 to 3 | 14 | 64 | 70 ($p=3$) | 5.0 | 4.96 | 5.06 |

Reading the table:
- **Two qubits.** With $|G|\le16$, the only piece multisets whose flattening ratio stays below 2.229 contain $\langle2,2,5\rangle$-type parts plus at most one $E_{AB}(4)$ and one $E_{AC}(4)$ (count in `01`, Section 2(b)). This needs $|G|=15$ and $\underline R(W)=15$. Both identifications tested have border rank at least 18. For an arbitrary identification of the five pieces, Strassen's equations give only $15$, one short of excluding the case. So $b=2$ is closed only for the two identifications tested.
- **Middle layers lose.** They have border rank well above their flattening rank, so they are worse than $\mathcal L_1^{\otimes b}$.
- **Four qubits, layers 1 to 3.** The bound $70$ gives $\rho\ge5.0$, between the needed $4.96$ and $\mathcal L_1^{\otimes4}$'s $5.0625$. If $\underline R=70$ were attained it would give $c=0.4195>a$, a rate of $0.0685$: above 0.0656, below 0.07.

At $p=4$ ($n=9$) the four-qubit row gives only $67.2$ (rank 4704). The best lower bound stays $70$, and the trivial upper bound is $81$ (restriction of $W^{\otimes4}$).
- The row beats $\mathcal L_1$ only if $\underline R=70$ exactly, since $71/14>(\frac32)^4$.
- It cannot reach 0.07, since $70/14=5.0>4.96$.

**Five qubits, layers 1 to 4** ($S=30$, $B=C=210$):
- Koszul gives $150$, $166.7$ and $175$ at $p=1,2,3$ ($n=3,5,7$), all below the flattening rank $210$. The full-$A$ $p=1$ step exceeded the 6 GiB cap and was killed by `run_capped`.
- So the best lower bound is $210$, ratio $7.0$, against $7.41$ needed for 0.07 and $(\frac32)^5=7.59$ for $\mathcal L_1$. The trivial upper bound is $243$.
- The row is undecided: Koszul flattenings are too weak at this size.

### 3. A pattern

In every row, the Koszul bound is at least $(\frac32)^bS$, the value at which $\rho$ equals $\mathcal L_1$'s:
- $b=2$: middle layer $6\ge4.5$; $\langle2,2,5\rangle$ mixture $18\ge15.75$;
- $b=3$: $21\ge20.25$;
- $b=4$: $40\ge30.4$, and $70$ against $70.9$ (the one row still open).

**Conjecture (method barrier, not carded).** Every semidirect sum of $S$ full pieces on $b$ qubits has $\underline R\ge(\frac32)^bS$.

The conjecture would mean the configuration method with Li's inequality cannot beat $\mathcal L_1$.

**Cannot be unconditional.** For pieces $\langle2^{b/2},2^{b/2},R\rangle$ with $R\to\infty$, the asymptotic rank per piece is about $2^{b(\omega-1)/2}$. So the conjecture asymptotically needs $\omega\ge1+2\log_2\frac32\approx2.17$. Under S43101 itself, $\omega\ge2.25$ (Section 7 of the S41810 notes: $2^\Sigma\le2^{\omega}$, $\Sigma\ge2.25$ at $k=1$). The two effects are tied: a spectral point good enough for the bound also makes matrix-multiplication pieces expensive.

# 03-matmul-targets

## 03 Border-rank accounting does not cap the method: matrix-multiplication targets

### 1. A single matrix-multiplication piece

Take a block of $2P$ qubits, $A=\mathbb C^{4^P}$, and the target
$$W=\langle2^P,2^P,2^Q\rangle=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q},$$
with $k=Q/P$. Then:
- **Value.** No Li step is needed: $\phi(W)=2^{P(t_B+t_C)+Qt_A}$ exactly.
- **Size of $G$.** If $W$ is a degeneration of $\Lambda_G\psi$, then $|G|\ge\underline R(W)\ge\tilde R(W)$. For a non-product $G$ on $m$ blocks with target $W^{\otimes m}$, $|G|$ can approach $\tilde R(W)^m=2^{mP\omega(1,k,1)}$.
- **Rate.** Proposition 1 of `01` gives
$$\text{rate}=\tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1-\tfrac{\omega(1,k,1)-k}{2}.$$
- **Under VW26.** With $\omega(1,k,1)=1+k+\frac1{4k}$ for $k>\frac12$ (S43101 with its matching upper bound), $c=\frac12-\frac1{8k}$.
- **Best spectral point.** Re-optimising the point as in `02` §1, with $2c=1-\frac1{4k}\in(\frac12,1]$, the rate is $c-\frac12+\frac1{16c}$:

| $k$ | $c$ | rate |
|---|---|---|
| 1 | 0.375 | 0.0417 |
| 1.6 | 0.4219 | 0.0700 |
| 2 | 0.4375 | 0.0804 |
| 3 | 0.4583 | 0.0947 |

- **The Pauli budget.** $|G|\le4^{2P}$ per block requires $\omega(1,k,1)\le4$, that is $k\le2.92$.

So border rank and asymptotic rank alone do not forbid $0.07$. The obstruction in `02` (Strassen, Koszul) is a finite-size effect:
- At $P=1$, $\underline R\langle2,2,R\rangle\ge3R$ for every $R$, so $\rho\ge3$.
- The asymptotic ratio $\rho\to2^{1+1/(4k)}$ is reached only through powers $W^{\otimes m}$, with $G$ not a product over blocks.

### 2. What is actually needed (the real question for S43146)

**Realizability.** Is $\langle2^P,2^P,2^Q\rangle^{\otimes m}$, or any family with the same exponents, a degeneration of the Pauli-configuration tensor $\Lambda_G(T^{\otimes2Pm})$ for a set $G$ of size $2^{mP\omega(1,k,1)+o(m)}$?

The data are:
- $\Lambda_G\psi=(M\otimes1\otimes1)\langle|G|\rangle$, with $M$ the configuration of the points $P_g\psi$, $g\in G$.
- Its orbit closure is smaller than the set of tensors of border rank $\le|G|$, because the configuration $M$ is fixed.
- For $\mathcal L_1$ the configuration is three points of $\mathbb P^1$, which has no moduli, so nothing is lost.
- For $|G|>2^b+1$ the configurations have moduli, and the special configuration of $T$ (its Clifford symmetry) matters.

**Remarks.**
1. If $|G|\le2^b$ and the vectors $P_g\psi$ are independent, then $\Lambda_G\psi\cong\langle|G|\rangle$, which degenerates to everything of border rank $\le|G|$. But then $\phi\le|G|$ and the rate is at most $0$. A gain needs $|G|>2^b$.
2. The stabilizer side is untouched by the choice of $W$: its Hölder bound $2^{n(1-t_A)}|G|^{t_A}$ holds for every $G$.
3. The run-24 upper bound $\phi(\Lambda_GT^{\otimes b})\le2^{b\min(t_B,t_C)}|G|^{t_A}$ caps $c\le1$ only. It does not exclude $c=\frac12-\frac1{8k}$.

### 3. Consequence for the method barrier of `02` §3

The conjectured bound $\underline R(W)\ge(\frac32)^bS$ is false asymptotically under VW26 (its upper-bound half, Uznański and Amanov–van den Berg–Zuiddam, also unchecked) for the pieces $\langle2^P,2^P,2^Q\rangle^{\otimes m}$ with $k>1.47$. There the ratio per unit of weight tends to $2^{P(1+1/(4k))}$, which is below $(\frac32)^{2P}=2^{1.17P}$. It held in all the small cases of `02` only because they are far from the asymptotic regime. A barrier for S43146 therefore cannot come from rank counting. It would have to use the configuration of $T$.

# 04-reduction

## 04 Proofs for S43147 (configuration bound) and S43148 (S43146 implies S43105)

### 0. Conventions

**Spectral points.** Spectral points, $E_{ab}$ and $d_\phi$ are as in [[S41561]], on $\{A,B,C\}$, and $t_A=d_\phi(B,C)$, $t_B=d_\phi(A,C)$, $t_C=d_\phi(A,B)$. The standard facts F1 to F4 are those of `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 0:
- invariance under invertible local maps and nonzero scalars;
- $\phi=1$ on nonzero product vectors;
- subadditivity $\phi(U+V)\le\phi(U)+\phi(V)$;
- F1: $t_A\in[0,1]$;
- F2: $\phi(E^{(m)}_{BC})=m^{t_A}$;
- F3: additivity over independent supports;
- F4: degeneration at first order.

**Degeneration.** A tensor $W$ is a *degeneration* of $V$ if there are $e\ge0$ and tensors $W_1,\dots,W_e$ with $W+\sum_{j=1}^e\epsilon^jW_j\le V$ (a restriction) for every $\epsilon\ne0$.

**F4'.** If $W$ is a degeneration of $V$, then $\phi(W)\le\phi(V)$.

Proof (F4 at degree $e$):
- Expand $(W+\sum_j\epsilon^jW_j)^{\otimes N}=\sum_{i=0}^{Ne}\epsilon^iR_i$, with $R_0=W^{\otimes N}$.
- For distinct nonzero $\epsilon_0,\dots,\epsilon_{Ne}$, the Vandermonde system gives $\lambda_l$ with $\sum_l\lambda_l\epsilon_l^i=\delta_{i0}$ for $0\le i\le Ne$. So $W^{\otimes N}=\sum_l\lambda_l(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$.
- Each summand is a scalar multiple of a restriction of $V^{\otimes N}$, hence itself a restriction of $V^{\otimes N}$. By monotonicity under restriction, its value is at most $\phi(V)^N$.
- Subadditivity and multiplicativity give $\phi(W)^N\le(Ne+1)\phi(V)^N$. Take $N$-th roots and let $N\to\infty$. $\square$

**The configuration map.** For $b\ge1$, a nonempty set $G$ of $b$-qubit Pauli operators $P_g$, pairwise not proportional, and $\psi\in(\mathbb C^2)^{\otimes b}$, put
$$\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C,\qquad V_A=(\mathbb C^2)^{\otimes b},\ V_B=V_C=\mathbb C^G.$$
It is linear in $\psi$.

### 1. S43147: the configuration bound

**Theorem.** Let $\psi\ne0$ and let $W$ be a degeneration of $\Lambda_G\psi$. For every spectral point $\phi$ and every $m\ge1$,
$$\log_2\chi(\psi^{\otimes m})\ \ge\ m\big(\log_2\phi(W)-b(1-t_A)-t_A\log_2|G|\big).$$
If $W=0$, read $\log_20=-\infty$. A nonzero $W$ has $\phi(W)\ge1$, since a nonzero product vector is a restriction of it.

Proof. Put $n=bm$, and let $G^m$ be the set of the $n$-qubit Paulis $P_{g_1}\otimes\dots\otimes P_{g_m}$, which are pairwise not proportional. Write $\Lambda=\Lambda_{G^m}$.

*(i) Powers.* Under the natural identifications $V_A=((\mathbb C^2)^{\otimes b})^{\otimes m}$ and $\mathbb C^{G^m}=(\mathbb C^G)^{\otimes m}$, $\Lambda(\psi^{\otimes m})=(\Lambda_G\psi)^{\otimes m}$. Multiplicativity and F4' give $\phi(\Lambda\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$.

*(ii) Stabilizer states.* Let $s$ be an $n$-qubit stabilizer state with stabilizer group $\mathcal S$.
- **Parallel or orthogonal.** For Paulis $P,Q$ put $R=P^\dagger Q$. If $R$ commutes with every element of $\mathcal S$, then $Rs$ is stabilized by $\mathcal S$, so $Qs\propto Ps$. Otherwise some $M\in\mathcal S$ anticommutes with $R$. Since $Ms=s$, also $\langle s|M=\langle s|$, and $\langle s|Rs\rangle=\langle s|MRs\rangle=-\langle s|RMs\rangle=-\langle s|Rs\rangle=0$, so $\langle Ps|Qs\rangle=0$.
- **Classes.** So $G^m$ splits into classes $x$, of sizes $m_x$, with orthonormal vectors $e_x$ and unit scalars $c_g$ such that $P_gs=c_ge_x$ for $g\in x$. Orthonormality in $\mathbb C^{2^n}$ bounds the number of classes by $2^n$.
- **Value.** $\Lambda s=\sum_xe_x\otimes\sum_{g\in x}c_g|g\rangle|g\rangle$. The summands have independent supports at $A$, $B$ and $C$. The summand of $x$ becomes $e_x\otimes E^{(m_x)}_{BC}$ under the invertible diagonal map $|g\rangle\mapsto c_g^{-1}|g\rangle$ at $B$. By F3 and F2, $\phi(\Lambda s)=\sum_xm_x^{t_A}$.
- **Bound.** Let $N\le2^n$ be the number of classes. Since $\sum_xm_x=|G|^m$ and $m\mapsto m^{t_A}$ is concave for $t_A\in[0,1]$ (F1), Jensen gives $\sum_xm_x^{t_A}\le N^{1-t_A}|G|^{mt_A}$. Since $1-t_A\ge0$, this is at most $2^{n(1-t_A)}|G|^{mt_A}$.

*(iii) Decomposition.* Let $r=\chi(\psi^{\otimes m})$ and $\psi^{\otimes m}=\sum_{i\le r}c_is_i$ with $c_i\ne0$. By linearity, subadditivity, scale invariance and (ii),
$$\phi(\Lambda\psi^{\otimes m})\le\sum_i\phi(\Lambda s_i)\le r\,2^{n(1-t_A)}|G|^{mt_A}.$$
With (i): $\phi(W)^m\le r\,2^{bm(1-t_A)}|G|^{mt_A}$. Take $\log_2$. $\square$

### 2. S43148: a positive answer to S43146 gives $c_T\ge121/1728>7/100$

Write $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$. Its value is $V_A=\mathbb C^{4^P}$, and it is the tensor of $2^P\times2^Q$ by $2^Q\times2^P$ matrix multiplication up to naming.

**Theorem.** Suppose there are integers $P\ge1$, $Q\ge0$ and a set $G$ of pairwise non-proportional $2P$-qubit Pauli operators such that:
1. $M_{P,Q}$ is a degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$;
2. $32\log_2|G|\le32Q+37P$.

Then $c_T\ge\frac{121}{1728}>\frac7{100}$, and $\chi(|T\rangle^{\otimes n})\ge2^{7n/100}$ for every $n\ge1$.

Proof.
- **The value of the target.** By multiplicativity and the definition of $d_\phi$, $\phi(M_{P,Q})=2^{P(t_B+t_C)+Qt_A}$.
- **Apply S43147.** Take $b=2P$, $\psi=|T\rangle^{\otimes2P}$ and $W=M_{P,Q}$. For every $m\ge1$,
$$\tfrac1{2Pm}\log_2\chi(|T\rangle^{\otimes2Pm})\ \ge\ \tfrac{t_B+t_C}2-1+c\,t_A,\qquad c=1+\frac{Q-\log_2|G|}{2P}.$$
- **The constant.** Condition 2 gives $c\ge1-\frac{37}{64}=\frac{27}{64}$. Since $t_A\ge0$ (F1), the right side is at least $\frac12(k\,t_A+t_B+t_C)-1$ with $k=\frac{27}{32}\in(\frac12,1]$.
- **The spectral point.** Take $\phi$ from [[S43101]] at this $k$:
$$\tfrac1{2Pm}\log_2\chi(|T\rangle^{\otimes2Pm})\ \ge\ \tfrac12\Big(1+\tfrac{27}{32}+\tfrac8{27}\Big)-1=\tfrac{1849}{1728}-1=\tfrac{121}{1728}.$$
- **The exponent.** $c_T=\lim_n\frac1n\log_2\chi(|T\rangle^{\otimes n})$ exists and equals the infimum ([[S0300]]). So the limit along $n=2Pm$ gives $c_T\ge\frac{121}{1728}$, and the infimum gives the bound for every $n$.
- **Comparison.** $121\cdot100=12100>12096=7\cdot1728$. $\square$

**Remarks.**
1. **Necessary conditions.**
   - Condition 1 forces $|G|\ge2^{P+Q}$ (the $B$ flattening of $M_{P,Q}$), so condition 2 can hold only with $c\le\frac12$.
   - If the claimed lower bound $\omega(1,k',1)\ge1+k'+\frac1{4k'}$ also holds at $k'=Q/P>1$, then $|G|\ge\underline R(M_{P,Q})\ge2^{P+Q+P^2/(4Q)}$, and condition 2 needs $Q/P\ge\frac85$ (`README.md#03-matmul-targets`). That range lies outside S43101, so this is not a consequence of the imports here.
   - The claimed matching upper bound says only that border rank does not rule the condition out asymptotically.
2. The constant $\frac{37}{64}$ is chosen so that $k=2\cdot\frac{27}{64}$ lands at $0.07$. The route itself gives the rate $c-\frac12+\frac1{16c}$ for any $c\in(\frac14,\frac12]$ (`02` §1).
3. Only S43101 is imported, as in [[S43103]]. Nothing in the proof uses the upper-bound half of VW26.

**Remark (S43147).** For equal factors, $\mathcal L_n$ of [[S43102]] is the case $b=1$, $G=\{I,X,Z\}$, with $W$ the semidirect sum of Lemma 2 there. Recovering S43102's value of $W$ also needs Li's inequality [[S43100]]. The theorem is that proof with $G$ in place of $\{I,X,Z\}$, Paulis on blocks, and degenerations of any degree.
