# Line 26: referee of line 18 (Theorem A and Proposition B at general $a$)

Status (2026-11-21, complete): every mathematical claim of line 18 that is carded checks.
- Correct: S33370 (including all of $926$ and $33719$), S33371, S33374.
- Correct with Description fixes: S33372 and S33373.
- Correct (question), Description fix: S33375.

One justification is wrong-direction. "Tight on the pair product" does not show that $L$-side counting cannot give an $ab$ bound. Fix card S33440 proves the correct reason. Two route-file side remarks fail literally (worst codes at $a=4$; "$f_j(a)$ increasing"), and nothing depends on them. Pure reasoning, no code.

## 0 Inputs read

`00-brief.md`, `00-brief-wave2b.md`; `18-theorem-A-general-a.md` (all); `cards-18/S33370`–`S33375`; `01-lambda3-entangled.md` (all); `06-referee-01.md` (all); `cards-06/S32941`; further inputs listed where used. Conventions are line 18's: $n=a-1$, $E_a=\{e_1,\dots,e_a\}$, $O_a$ the odd strings, $E$ the even strings, $e=|T|-\chi(\phi)$, $B=\lceil b/2\rceil$. Everything below is by hand; no code.

## 1 Verdicts

### 1.1 S33370 (bras of $\mathcal O_a$ seeing $W_a$)

**(a) Orthogonality criterion — Correct.** On its support flat $A$ a stabilizer state is $c\,i^{\ell(x)}(-1)^{q(x)}$, so the values at the $t$ frame points of $A$ are $c\,\omega_k$ with $\omega_k\in\{\pm1,\pm i\}$. With $n_\omega$ the multiplicities, $\sum_k\omega_k=(n_1-n_{-1})+i(n_i-n_{-i})$, which vanishes iff $n_1=n_{-1}$ and $n_i=n_{-i}$. That is the balance condition (the set $\{\pm u,\pm iu\}$ does not depend on which value $u$ is taken), and $t=2(n_1+n_i)$ is even. The $45$-degree rotation in the route file is correct but not needed. The case $t=0$ is trivially orthogonal, consistent with $p_0=1$.

**(b) The fraction $p_t$ — Correct.** I rechecked each step.
- States with support a $k$-flat: $2^k$ linear forms $\ell$ times $2^{k(k+1)/2}$ quadratic forms $q$ with $q(0)=0$, so $2^{(k^2+3k)/2}$, pairwise non-proportional.
- Total check: $\sum_k\binom nk_22^{n-k}2^{(k^2+3k)/2}$ gives $6,60,1080,36720$ at $n=1,2,3,4$ (I added the terms: at $n=3$, $8+112+448+512$; at $n=4$, $16+480+4480+15360+16384$). These equal $N_n=2^n\prod_{i\le n}(2^i+1)$.
- The frame points are linearly independent in $\mathbb F_2^a$, hence affinely independent, so $e_{i_l}-p_0$ ($l<t$) extend to a basis of $A-p_0$. At $x=\varepsilon_l$ the value is $i^{\ell_l}(-1)^{q_{ll}}$, and the pairs $(\ell_l,q_{ll})$ are free coordinates of $(\ell,q)$. So the $t-1$ relative values are i.i.d. uniform on the fourth roots.
- $\Pr[1+\sum_{l<t}\omega_l=0]$ equals $\Pr[\sum_{l\le t}\omega_l=0]$ by rotation invariance. Writing $\omega=\frac{1+i}2(\epsilon_1+i\epsilon_2)$ (a bijection $\{\pm1\}^2\to\{\pm1,\pm i\}$: $(1,1)\mapsto i$, $(1,-1)\mapsto1$, $(-1,1)\mapsto-1$, $(-1,-1)\mapsto-i$), a uniform $\omega$ is a pair of independent uniform signs, and $\sum\omega_k=0$ iff $\sum\epsilon_{1,k}=\sum\epsilon_{2,k}=0$, each with probability $\binom t{t/2}2^{-t}$. So $p_t=(\binom t{t/2}2^{-t})^2$; $p_2=\frac14$, $p_4=\frac9{64}$, $p_6=\frac{25}{256}$ check.

**(c) Counts — Correct.** The Möbius formula is right: $k$-flats through a $u$-subset $J\subseteq E_a$ are the $k$-flats through $\operatorname{aff}(J)$ (dimension $u-1$, and $\operatorname{aff}(J)\cap E_a=J$), counted by $\binom{n-u+1}{k-u+1}_2$; inversion over supersets of $I$ gives the exact count. I recomputed every entry independently.

- $a=3$: $O_2=1$ (the point $111$) $+\,3\cdot4\cdot\frac14$ (the three frame pairs) $=4$; $|\mathcal B_3|=56$. This agrees with line 01 Lemma 2 (a) and with its referee (06, 1.2).
- $a=4$, total. $O_4$ has $8$ points: the frame $e_1,\dots,e_4$ and $f_i=1111+e_i$. The flats are $8$ points, $\binom82=28$ lines, $14$ planes and $O_4$ itself. In characteristic $2$ any three distinct points are affinely independent, so a plane is $\{p,q,r,p+q+r\}$ and there are $\binom83/4=14$ planes. States: $8\cdot1+28\cdot4+14\cdot32+512=8+112+448+512=1080=N_3$. So **$1080$ is the right total.**
- $a=4$, orthogonal states, by flat type.
  - Points: the $4$ points $f_i$ ($t=0$), so $4$.
  - Lines: $t=2$ for the $6$ frame pairs, $t=1$ for $16$, $t=0$ for the $\binom42=6$ pairs $\{f_i,f_l\}$. Orthogonal: $6\cdot4+6\cdot4\cdot\frac14=30$.
  - Planes. $\{e_i,e_l,e_m,f_k\}$ ($\{i,l,m,k\}=L$) has $t=3$: $4$ planes. $\{e_i,e_l,f_i,f_l\}$ (indeed $e_i+e_l+f_i=f_l$) has $t=2$: one per pair, $6$ planes. Through a frame pair there are exactly $3$ planes (the $6$ remaining points pair off), two with $t=3$ and this one. $\{e_k\}\cup\{f_i:i\ne k\}$ (sum $e_k+3\cdot1111+\sum_{i\ne k}e_i=0$) has $t=1$: $4$ planes. $\{f_1,\dots,f_4\}$ sums to $1111\ne0$, so no plane has $t=0$. Total $4+6+4=14$. Orthogonal: $6\cdot32\cdot\frac14=48$.
  - $O_4$: $t=4$, $512\cdot\frac9{64}=72$.
  - So $O_3=4+30+48+72=154$ and **$|\mathcal B_4|=1080-154=926$**, fully checked.
- $a=5$, total. $O_5$ has $16$ points: $5$ of weight $1$, $10$ of weight $3$, one of weight $5$. The flats are $120$ lines, $2^2\binom42_2=140$ planes and $2\binom43_2=30$ solids. States: $16+480+4480+15360+16384=36720=N_4$.
- $a=5$, orthogonal states, by flat type.
  - Points: $11$.
  - Lines: $t=2$ for $10$, $t=0$ for $\binom{11}2=55$: $55\cdot4+10=230$.
  - Planes. $g(2,3)=1$ (the fourth point of $\{e_i,e_l,e_m\}$ has weight $3$). $g(2,2)=7-3=4$ ($7$ planes through a line, $3$ of them pick up a third frame point). $g(2,1)=35-4\cdot4-6=13$. $g(2,0)=140-5\cdot13-10\cdot4-10=25$. Orthogonal: $32\cdot25+32\cdot40\cdot\frac14=1120$.
  - Solids. $g(3,4)=1$, since five frame points are affinely independent. $g(3,3)=3-2=1$ ($3$ solids through a plane). $g(3,2)=7-3-3=1$. $g(3,1)=15-4-6-4=1$. $g(3,0)=30-5-10-10-5=0$. Orthogonal: $512(10\cdot\frac14+5\cdot\frac9{64})=1280+360=1640$.
  - $O_5$: $t=5$ is odd, so $0$.
  - So $O_4=11+230+1120+1640=3001$ and **$|\mathcal B_5|=33719$**, fully checked.
- The fractions $4/60$, $154/1080$, $3001/36720$ are $0.067$, $0.143$, $0.082$.

**Verdict S33370: Correct.** Card nit, not a fix: the statement says "$a\ge2$" and the route file says $a\ge3$. Both are fine, since (a) and (b) hold at $a=2$. There $O_2=\{10,01\}$, and with $p_2=\frac14$ exactly $1$ of the $6$ states is orthogonal to $W_2$, namely $|10\rangle-|01\rangle$.

### 1.2 S33371 (orthogonality counts for codes, frame identity)

**(a) The orthogonal fraction — Correct.**
- The first-qubit trichotomy. Both slices nonzero forces equal norms and $s_1\propto Ps_0$ for a Pauli $P$, so $s_1/s_0$ runs over the $2^{n-1}$ basis states of the stabilizer basis of $s_0$ with four phases. Once a representative of each basis state is fixed, the state determines $(\beta',\omega,\beta'')$. The count $(2+4\cdot2^{n-1})N_{n-1}=2(2^n+1)N_{n-1}=N_n$ closes it, so the list is exhaustive and without repetition.
- Reduction to $V=|0\rangle\otimes V'$ ($j<n$): every $2^j$-dimensional code is Clifford equivalent to $|0^{n-j}\rangle\otimes(\mathbb C^2)^{\otimes j}$, and Cliffords preserve the set of stabilizer states and orthogonality.
- The three cases: $|0\rangle\beta'\perp V$ iff $\beta'\perp V'$; $|1\rangle\beta'$ always; the mixed state iff $\Pi_{V'}\beta'=0$. So $\Omega_n=\Omega_{n-1}+N_{n-1}+2^{n+1}\Omega_{n-1}$.
- With $N_n=(2^{n+1}+2)N_{n-1}$ this is $M_n=(2^{n+1}+1)M_{n-1}$, and $M_j=N_j$. Then $M_n/N_n=\frac{2^{n+1}+1}{2^{n-j}(2^{j+1}+1)}$, and
$$1-\frac{2^{n+1}+1}{2^{n-j}(2^{j+1}+1)}=\frac{2^{n+1}+2^{n-j}-2^{n+1}-1}{2^{n-j}(2^{j+1}+1)}=P^{(j)}_n .$$
- Values: $j=0$ gives $1,15,315,11475$ for $n=1,\dots,4$ ($3\cdot5$, $7\cdot5\cdot9$, $15\cdot5\cdot9\cdot17$); $j=n-1$ gives $N_{n-1}$; the $15$ agrees with 06, 3.2 (a).
- The independent $j=0$ check is right: $2^{(k^2+3k)/2}=2^{\binom k2}4^k$, and the Gaussian binomial theorem $\prod_{i<n}(1+2^it)=\sum_k2^{\binom k2}\binom nk_2t^k$ at $t=4$.

**(b) Frame identities — Correct.**
- $\sum_\beta|\beta\rangle\langle\beta|$ commutes with all Paulis, so it is scalar; its trace is $N_n$.
- For $V=|0^r\rangle\otimes(\mathbb C^2)^{\otimes j}$, $Q_V$ commutes with $\mathbb 1\otimes C_j$, hence equals $M\otimes\mathbb 1$. It also commutes with $Z^v\otimes\mathbb 1$ and with the CNOT circuits on the first $r$ qubits; both fix $|0^r\rangle$, hence preserve $V$ and the set $\{\beta\perp V\}$. So $M$ is diagonal and constant on $x\ne0$.
- $\Pi_VQ_V\Pi_V=0$, so $Q_V=y(\mathbb 1-\Pi_V)$. Then $y(2^n-2^j)=P^{(j)}_nN_n$, and with $2^n-2^j=2^j(2^{n-j}-1)$ this gives $y=\frac{N_n}{2^n(2^{j+1}+1)}$.
- Consequence used later: for a unit $\xi\perp V$, the stabilizer states orthogonal to $V$ carry the fraction exactly $\frac1{2^{j+1}+1}$ of $\sum_\beta|\langle\beta|\xi\rangle|^2$.
- Card wording: the card's Description says the commutant of the Cliffords preserving $V$ is spanned by $\Pi_V$ and $\mathbb 1-\Pi_V$. That is true, and the route file proves the weaker fact it needs (the commutant of the subgroup used), which suffices.

**Verdict S33371: Correct.**

### 1.3 S33372 (Theorem A$_a$ and class bounds)

Further inputs: `ledger/cards/S0032-fidelity-W.md` ($F(W_n)=\frac9{4n}$ for $n\ge3$, normalised $W_n$, refereed), `cards-02/S32830`, `cards-05/S32920`, ledger S0326 (statement: $\mathcal D(a,b)$ is the set of $Z_L$- and $Z_R$-odd stabilizer states), S0350 (statement: $\lambda(a)$ is a limit and an infimum).

**Lemma 0 — Correct.** This is line 01 Lemma 1 with $3$ replaced by $a$; refereed in 06, 1.1. Nothing in it used $a=3$. $-Z_L\in S^L_s$ gives $k\ge1$, so $0\le j_s\le n$. The contraction is zero iff $\beta$ is orthogonal to every column.

**Theorem A$_a$, general form — Correct.** For $\beta\in\mathcal B_a$ the images of the terms are zero or nonzero multiples of stabilizer states, and they span $\langle\beta|W_a\rangle\phi\ne0$. So at least $\chi(\phi)$ survive, and at most $e$ are killed. Averaging over any $\mu$ gives the result. No optimality and no coefficients are used.

**Theorem A$_a$, weighted form — Correct.** Take $\mu(\beta)=|\langle\beta|W_a\rangle|^2/Z$ over normalised representatives.
- The compression of [[S0326]] is unitary from $\mathcal O_a$ onto $n$ qubits and is a bijection on stabilizer states and codes, so S33371 (b) applies inside $\mathcal O_a$. With $\|W_a\|^2=a$ this gives $Z=\frac{N_n}{2^n}a$.
- Then $\mu\{\beta\perp V\}=\langle W_a|Q_V|W_a\rangle/Z=\frac1{2^{j+1}+1}\cdot\frac{a-\|\Pi_VW_a\|^2}a$.
- I checked three values against direct sums at $a=3$:
  - $V=\mathbb C|111\rangle$. The $15$ orthogonal states are $3$ frame points (weight $1$ each) and $3$ frame lines with $4$ phases each (weights $2,0,1,1$). The total is $15$, and $15/45=\frac13=\frac13(1-0)$.
  - $V=\mathbb Cu$, $u$ uniform on $P$. Here $\frac13(1-\frac34)=\frac1{12}$.
  - A pair state $\pi=(e_1+e_2)/\sqrt2$ at $a=4$. Here $Q_V=45(\mathbb 1-\Pi_V)$, $\langle W|Q_V|W\rangle=45(4-2)=90$ and $Z=540$, so the charge is $\frac16=\frac13(1-\frac24)$.

**Lemma 3 — Correct (NORM-BASED in (i)).**
- (i) A code has an orthonormal basis of stabilizer states. Each has $|\langle v|W_a\rangle|^2\le aF(W_a)=\frac94$ by [[S0032]], which needs $a\ge3$. That is the case here.
- (ii) Suppose $V\ne\mathcal O_a$. Its stabilizer group, restricted to $\mathcal O_a$, contains some $g\notin\pm\langle Z_L\rangle$, and $\|\Pi_{V^+_g}W_a\|^2=\frac12(a+\langle W_a|g|W_a\rangle)$. If $g$ is $\pm Z^v$, then $|a-2|v||\le a-2$. If $g$ has $X$-part $u\ne0$ with $|u|$ even, only $u=e_i+e_l$ contributes, through two matrix elements of modulus $1$. So the bound is $\max(a-2,2)$: $a-1$ for $a\ge4$, and $\frac52$ at $a=3$.

**Corollary A$_a$1 — Correct.**
- Both factors of $\kappa_j(a)$ are nonincreasing in $j$, so a term with $j_s\le j$ is charged at least $\kappa_j(a)$.
- For $j=0$: $1-\kappa_0=\frac23+\frac3{4a}$, which gives $|T|\ge\frac3{2+9/(4a)}\chi(\phi)$. At $a=3$ the min is $\frac94<\frac52$, so the formula holds there too ($\frac{12}{11}$).
- For $j=n-1$, $a\ge4$: $\frac94 2^{a-2}\ge a-1$, so $\kappa_{n-1}=\frac1{a(2^{a-1}+1)}$.
- The class statements extend to decompositions that are not $Z_L$-odd. $\Pi^-_{Z_L}$ is local to $L$, so it raises no Schmidt rank and keeps products products.

**Corollary A$_a$2 and the comparison table — Correct.**
- The constants of [[S32830]] and [[S32920]] are quoted correctly: $K_4=112$, $K_5=480$, hence $115$ and $484$; also $36$, $85$.
- The cap column $\frac1{2(2^{a-1}+1)}$ is $\frac1{10},\frac1{18},\frac1{34}$.
- The ratio $(a-1+K_a)/(a(2^{a-1}+1))\sim2^a/a$.

**The table of 1.8 — Correct.** I recomputed all $\kappa_j(a)$ and $P^{(j)}_{a-1}$ for $a=3,4,5$ (for example $\kappa_0(5)=\frac13\cdot\frac{11}{20}$, $P^{(1)}_4=\frac7{40}$, $P^{(2)}_4=\frac1{12}$), and every entry checks.

**Monotonicity remark — Correct with fix (wording).** Restricting $x_i=0$ maps $W_a$ to $W_{a-1}$, keeps $Z$-oddness and does not raise Schmidt rank. So for **fixed** $j$ the class rank is nondecreasing in $a$, and the product bound $\max(\frac{14}{11},\frac3{2+9/(4a)})$ follows ($\frac{84}{65}>\frac{14}{11}>\frac{24}{19}$ checks).
- Fix: "every class bound above at $a$ holds at all $a'\ge a$" holds for the fixed-$j$ classes only. It does not hold for the class "no maximal terms", whose $j=a-2$ moves with $a$.
- The $\frac{14}{11}$ input is S32941, which is still unrefereed (I rechecked its part (1): the four $W_3$-orthogonal states span $\mathcal O\cap W_3^\perp$, so at most $3$ of the $15$ states orthogonal to $\lambda$ are lost).

**"Meaning" paragraph — Correct with fix (wording).** "$f_j(a)$ increasing to $2^{-j-2}$" is false literally. In the regime $a-1\le\frac94 2^j$, $\kappa_j(a)=\frac1{(2^{j+1}+1)a}$ decreases in $a$: for example $\kappa_1=\frac1{30},\frac1{20},\frac1{25},\frac1{20},\frac1{14}$ at $a=3,\dots,7$. What is true is that $f_j(a)\to2^{-j-2}$, and that by monotonicity the certified gain $\max_{a'\le a}f_j(a')$ is nondecreasing.

**Card S33372 — Correct with fix (Description only).** Label the class bounds NORM-BASED (rule 3 of the brief): they use the fidelity [[S0032]] through Lemma 3 (i). The weighted inequality itself needs only the frame identity of S33371 (b). Its weights are squared overlaps, so a NORM-BASED tag on the whole card is also defensible.

### 1.4 S33373 (the cap)

**Averaging step — Correct.**
- The Clifford group of $\mathcal O_a$ (compressed: the $n$-qubit Clifford group) is transitive on stabilizer states, and also on codes of dimension $2^j$.
- Double counting incident pairs $(\beta,V)$ with $\beta\perp V$: $\#\{V:\beta\perp V\}$ does not depend on $\beta$, and it equals $\#\{\text{codes}\}\cdot\Omega^{(j)}_n/N_n$. So $\Pr_V[\beta\perp V]=P^{(j)}_n$ for every $\beta$, and some $V$ lies at or below the mean of $\mu\{\beta\perp V\}$.
- At $j=n-1$: $P=N_{n-1}/N_n=\frac1{2(2^{a-1}+1)}$. At $j=n$: $P=0$.
- At $a=3$, $j=1$ this reproduces line 01's Remark (1) cap $\frac1{10}$. At $a=3$, $j=0$ it is consistent with the uniform measure: the mean is $56\cdot15/(60\cdot56)=\frac14=P^{(0)}_2$, and the minimum $\frac{12}{56}$ lies below it.

**Realisation — Correct.** I checked the construction directly. Let $J$ be a Clifford encoder from $j$ qubits onto $V$ (in the compressed picture), and form $2^{-j/2}\sum_zJ|z\rangle\otimes|z,\,1+|z|\bmod2\rangle\otimes|0^{b-j-1}\rangle_R$. This is a CNOT-and-$X$ image of a maximally entangled stabilizer state, hence a stabilizer state. It is $Z_L$-odd because $V\subseteq\mathcal O_a$, $Z_R$-odd by construction, and its $L$-range is $J(\mathbb C^{2^j})=V$. It needs $b\ge j+1$. So the Statement of S33373 holds as written.

**The consequence for fixed weightings — Correct.** Among codes of dimension at most $2^j$, the least-charged is one of dimension exactly $2^j$, since a subcode is orthogonal to more bras. So the per-term charge in the class $\operatorname{sr}\le2^j$ is at most $P^{(j)}_n$. Then $\frac1{1-\kappa}<\frac{2^{j+1}+1}{2^{j+1}}$, and halving gives the slopes $\frac12+2^{-j-2}$ and $\frac12+\frac1{2(2^a+1)}$. Bras outside $\mathcal O_a$ act through $\Pi^-_{Z_L}\beta$, which is zero or a multiple of a stabilizer state of $\mathcal O_a$ (06, 1.4), so they add nothing.

**Strengthening (PROVED here; fix card S33440 (1)).** The cap also holds when the bras are chosen depending on $T$. Let $\Lambda$ be the multiset of all $2^j$-dimensional codes of $\mathcal O_a$. Every stabilizer bra $\beta$ is orthogonal to exactly $P^{(j)}_n|\Lambda|$ of them (the double count above). So the whole system of single-bra constraints $\#\{s:\beta\perp V_s\}\le e$ ($\beta\in\mathcal B_a$), read through the $L$-ranges alone, is satisfied by $m$ copies of $\Lambda$ with $e=P^{(j)}_n|T|$. Hence it cannot certify $e>P^{(j)}_n|T|$ in the class, even with $T$-adapted bras. Minimax over weightings is therefore not needed: the uniform code multiset is an explicit extremal "fake".

**"Products, sharper" (route file 1.5; repeated in the Descriptions of S33373, S33375) — Correct with fix (the justification is wrong).**
- Correct: for product terms, arbitrary $L$-bras kill exactly the terms with $\lambda_s\in H=\beta^\perp$. Their counting content is $\sigma(T)\ge\chi(\phi)$. On the pair product, $\sigma(T)=\lceil b/2\rceil$ while $|T|=\lceil a/2\rceil\lceil b/2\rceil$.
- Wrong inference: that example shows the constraint is *tight on a large decomposition*. To show the constraint *cannot prove* a large lower bound, one needs a *small* configuration satisfying it, and the pair product is the wrong direction for that. A ratio bound $|T|\ge c\,a\,\sigma(T)$ would be perfectly consistent with the pair product.
- Correct argument (fix card S33440 (2); PROVED modulo the standard fact that $n$-qubit stabilizer states form a complex projective $2$-design, which is not carded in the ledger).
  - For a unit $\beta\in\mathcal O_a$, write $w_\lambda=|\langle\beta|\lambda\rangle|^2$. Then $\sum_\lambda w_\lambda=N_n/2^n$ (S33371 (b)) and $\sum_\lambda w_\lambda^2=\frac{2N_n}{2^n(2^n+1)}$ (the $2$-design property).
  - Cauchy–Schwarz gives $\#\{\lambda:w_\lambda\ne0\}\ge\frac{N_n(2^n+1)}{2^{n+1}}>\frac{N_n}2$.
  - So $m$ copies of all stabilizer states of $\mathcal O_a$ have $\sigma\ge\frac{m(2^n+1)N_n}{2^{n+1}}$. With $m=\lceil2^{n+1}\chi/((2^n+1)N_n)\rceil$ this multiset has $\sigma\ge\chi$ and size $<2\chi+N_n$.
  - Hence $L$-side counting in the product class cannot certify $|T|\ge2\chi(\phi)+N_{a-1}$. At fixed $a$ that is slope at most $1$, so it gives nothing of order $ab$.
- So the conclusion ("a quadratic bound in the product class must bring in the $R$-side or the coefficients") stands, with this proof in place of the pair-product remark.

**Section 2, last sentence of the first paragraph — Correct with fix (scope).** "No argument that contracts or projects $L$ alone and counts survivors can reach [[S0339]] or [[S0338]]" is proved for these cases:
- full contractions of $L$ by stabilizer bras, preceded by any Pauli projection on $L$ (that composite is again a single bra), counted through the $L$-ranges (S33373 with the strengthening above);
- in the product class, arbitrary bras (S33440 (2)).

It is not proved for arguments that use the $R$-structure of the surviving images (which must span $\phi$, not just number $\chi(\phi)$), nor for partial contractions of $L$. Say so.

**Route file 1.7, a side remark — Wrong as stated, harmless.** The claim "$\|\Pi_VW_a\|^2=a-1$ only for $g=\pm Z^v$, $|v|\in\{1,a-1\}$" fails at $a=4$. There $g=X_1X_2$ commutes with $Z_L$, lies outside $\pm\langle Z_L\rangle$, and has $\langle W_4|X_1X_2|W_4\rangle=2=a-2$, so $\|\Pi_{V^+_g}W_4\|^2=3=a-1$. The claim holds for $a\ge5$, where $a-2>2$. Nothing depends on it.

**Verdict S33373: Statement Correct.** Description: Correct with fix (replace the pair-product justification by S33440 (2), and add the $T$-adapted strengthening S33440 (1)).

### 1.5 S33374 (Proposition B$_a$)

**Set-up — Correct.**
- A maximal term has $L$-range $\mathcal O_a$, hence $L$-support $O_a$ (the columns are supported on the $L$-support), and direction space $E$.
- Line 01 Lemma 3 (a)–(d) and its referee check (06, 1.6) use only that $\Sigma$ is affine and that the $X$-parts of $\mathcal L_s$ are exactly $\Delta$. So they hold at every $a$.
- $\tilde d_s=d_s+n-\kappa_s$, and $\tilde d_s\ge n$ because the $R$-range has dimension $2^n$.

**(F1$_h$) — Correct.**
- The junk point exists: for $|h|\ge4$ the point $e_k+h$ has weight $\ge3$; for $h=e_i+e_l$ take $k\notin\{i,l\}$, which needs $a\ge3$.
- $X^h$ sends only $x_h$ to $e_k$.
- $iX^hZ^{e_l}$ with $l\in\operatorname{supp}h$ is Hermitian, since $X^h$ and $Z^{e_l}$ anticommute. Its matrix element $\langle e_k|iX^hZ^{e_l}|x_h\rangle=\pm i$, so together with $\epsilon=\pm1$ all four $\omega$ occur.
- Both $Q$ commute with $Z_L$ ($|h|$ even). Pauli projection followed by $a$ restrictions keeps stabilizer states or kills them.
- On the target, $W_a(x_h)=0$ gives $F=\phi$.

**(F2) — Correct.** $\langle e_i+e_l|W_a\rangle=2$ and $\langle e_i+e_l|Z_lW_a\rangle=1-1=0$. The bra $(e_i+e_l)/\sqrt2$ is a stabilizer state.

**(i) — Correct.**
- For $h\in\ker\bar a_s$: $A_{x_h}=A_{e_k}+\bar a_s(h)=A_{e_k}$, and Lemma 3 (b) gives $s_{x_h}=\theta Z^{c_s}s_{e_k}$.
- The kill event is $c\in c_s+\Delta_0^\perp$ (coset of size $2^{|R|-d_s}$) together with one forced $\omega$. That is probability exactly $2^{-d_s-2}$, since all fibres have dimension $d_s$.
- For each $h$, the uniform average over $(\omega,c)$ is at most $e$. Summing over the $2^n-1$ nonzero $h$ counts each $s$ exactly $2^{\kappa_s}-1$ times.
- Substitution: $(2^{\kappa}-1)2^{-d-2}=(2^\kappa-1)2^{n-\kappa-2}2^{-\tilde d}=(1-2^{-\kappa})2^{n-2}2^{-\tilde d}\ge2^{n-3}2^{-\tilde d}$ for $\kappa\ge1$.
- So the constant is $(2^n-1)2^{3-n}=8-2^{4-a}$.

**(ii) — Correct.** $\ker\bar a_s=0$ gives $L$-classical columns $\kappa(y)|x(y)\rangle$ with $x(\cdot)$ affine (Lemma 3 (c)). The kill event contains the fibre of the surjection $(\epsilon,\alpha)\mapsto\epsilon(-1)^{\alpha\cdot y}|_{\tilde A_s}$ over the one affine sign function $-(-1)^{x(y)_l}$. One fixed pair $(i,l)$ suffices, giving $\sum_{\kappa_s=0}2^{-\tilde d_s}\le2e$.

**Constant — Correct.** $8-2^{4-a}+2=10-2^{4-a}$; at $a=3$ this is $8$.
- The comparison with line 01's $14$ is right. Line 01 used one $h$ per term and $d_s\le\tilde d_s$; here, at $a=3$, $\kappa=1$ gives $d=\tilde d-1$ and $\kappa=2$ gives $d=\tilde d$, and summing over the three $h$ gives $6+2$.
- Notation clash, not an error: $\kappa_s$ (kernel dimension), $\kappa(y)$ (column scalar) and $\kappa_j(a)$ (charge) share a letter. Rename one in the final card.

**Remark and Corollary B$_a$1 — Correct.**
- $(10-2^{4-a})2^{a-1}=5\cdot2^a-8$.
- $K\ge a2^{a-1}+a+5\cdot2^a-8\ge a2^{a-1}+5\cdot2^a-4$ for $a\ge4$.
- $|T|\le Ke$ gives $|T|\ge\frac K{K-1}\chi$. The gain decreases in $a$.

**Section 2, last paragraph — Correct.** Adding Corollary A$_a$2 and Proposition B$_a$ gives $(a(2^{a-1}+1)+10)(\gamma(a,b)-B)$ for optimal $T$, which are $Z_L$-odd by [[S0316]]/[[S0326]]. This is $o(b)$ if $\lambda(a)=\frac12$, since $\gamma(a,b)/b\to\lambda(a)$ and $B/b\to\frac12$.

**Verdict S33374: Correct.**

### 1.6 S33375 (Q18)

**Statement — well posed, open as far as I can tell.**
- The known bounds are quoted correctly: $\max(\frac{14}{11},\frac3{2+9/(4a)})\lceil b/2\rceil$ for $j=0$, with $\frac{14}{11}$ from the unrefereed S32941. The pair product gives $\lceil a/2\rceil\lceil b/2\rceil$.
- The symmetry in $a,b$ holds for $j=0$ only. For $j\ge1$ the condition "rank at most $2^j$ on the first $a$ qubits" is symmetric too (the two reduced states of a pure state have equal rank), so the card may say "symmetric for every $j$".
- I also checked that the question is not trivial. If the junk rows and columns are ignored (frame block only), one term $u_{O_a}\otimes u_{O_b}$ suffices. Suppose instead junk is forbidden: every $L$-support lies in $E_a$ and every $R$-support lies in $E_b$. A flat inside a frame has at most $2$ points, because three frame points span a plane whose fourth point is junk. So every term covers at most a $2\times2$ part of the $a\times b$ frame block, and $|T|\ge ab/4$ is immediate. So the content is exactly the cancellation of junk.

**Description — Correct with fix.** "For products all one-sided bras carry only ... which is tight on the pair product. A proof must use both sides at once, or the coefficients": replace the reason by S33440 (2), the small fake of size $<2\lceil b/2\rceil+N_{a-1}$.

**Verdict S33375: Correct (question), Description fix as stated.**

### 1.6 S33375 (Q18)

### 1.7 Hand tests

All by hand. "Charge" means the weighted rate of Theorem A$_a$, and $k_\beta$ is the number of terms killed by $\beta$.

**(T1) $\psi_{3,3}$, both block forms** ($|T|=3$, $e=1$). Form 1 is $\frac12(u\otimes u+v\otimes v)-|111\rangle|111\rangle$, with $u,v$ the all-$+$ and the $111$-flipped states on $P$; I re-expanded it ($1+\sigma(x)\sigma(y)$ is $2$ on frame$\times$frame and on $(111,111)$, and $0$ otherwise). Form 2 is $\frac12(u\otimes v+v\otimes u)+|111\rangle|111\rangle$.
- Both forms have $L$-ranges $u$, $v$, $|111\rangle$.
- Charges: $\frac13(1-\frac{9/4}3)=\frac1{12}$ for $u$ and for $v$; $\frac13$ for $|111\rangle$. The sum $\frac12\le e$.
- Uniform count: $3\cdot12=36\le56$.
- Product bound: all three terms are products and $B=2$. The weighted bound gives $\lceil2\cdot\frac{12}{11}\rceil=3$ and S32941 gives $\lceil\frac{28}{11}\rceil=3$; both are attained.
- There are no maximal terms, so Proposition B$_a$ is vacuous here.

**(T2) $\psi_{4,4}$, pair product** ($\gamma(4,4)=4$ by [[S0350]], $B=2$, $e=2$). The terms are $\pi_p\otimes\rho_q$ with $\pi_1=e_1+e_2$, $\pi_2=e_3+e_4$, and the same on $R$.
- Each $L$-range has $\|\Pi W_4\|^2=4/2=2$, so the charge is $\frac13\cdot\frac12=\frac16$. The sum $\frac23\le2$.
- Direct check of the $\frac16$: $Q_V=45(\mathbb 1-\Pi_V)$, $Z=540$, $90/540$.
- Product bound: $\lceil2\cdot\frac{48}{41}\rceil=3\le4$.
- Per bra: $\beta=|e_3\rangle$ kills $\pi_2\otimes\rho_1$ and $\pi_2\otimes\rho_2$, so $k_\beta=2=e$ and the per-bra step is attained. No bra kills three terms, since that would put $\beta\perp\pi_1,\pi_2$, hence $\beta\perp W_4$.
- Cap at $a=4$, $j=0$: the least-charged state for the weighted measure has overlap $\frac94$ (the plane state on $\{e_1,e_2,e_3,f_4\}$), with charge $\frac7{48}<P^{(0)}_3=\frac7{24}$. The pair states sit above it, at $\frac8{48}$.
- With $T_{\max}=\emptyset$, Proposition B$_a$ is vacuous. Any maximal term at $b=4$ would have $\tilde d\ge3$, so its bound $9e=18$ is far from binding.

**(T3) Pairing decompositions, general $a$** ($W_a=\sum_p\pi_p$, plus a singleton if $a$ is odd, times any decomposition of $\phi$; $e=(\lceil a/2\rceil-1)\chi$).
- Charges: $\frac13(1-\frac2a)$ for a pair term, $\frac13(1-\frac1a)$ for a singleton. The sum is at most $\frac13\lceil a/2\rceil\chi\le e$.
- $\beta=|e_{2p_0}\rangle$ kills every term with $\lambda\ne\pi_{p_0}$, so $k_\beta=e$ exactly, and $\sigma(T)=\chi$. The single-bra inequality is tight on a decomposition of size $\lceil a/2\rceil\chi$, which is the point made (in the wrong direction) in the route file (see 1.4).

**(T4) A decomposition with maximal terms, $a=3$** (new; $R=2$ qubits, $\phi=\sum_y|y\rangle$, $\chi(\phi)=1$). Put $s_t=\sum_{x\in P}|x\rangle|x_2x_3+t\rangle$ for $t\in\mathbb F_2^2$. Each $s_t$ is a uniform state on an affine $2$-flat, $Z_L$-odd and $L$-classical, with Schmidt rank $4$ and $\tilde d=2$.
- The decomposition: $\sum_ts_t=u\otimes\phi$, so $W_3\otimes\phi=\sum_ts_t-|111\rangle\otimes\phi$, with $|T|=5$ and $e=4$.
- (F2) with $(i,l)=(1,2)$ kills $s_t$ iff $\alpha_1=1$ and $\epsilon(-1)^{\alpha\cdot t}=-1$. That is probability $\frac14\ge2^{-\tilde d-1}=\frac18$, as claimed.
- For each fixed $(\epsilon,\alpha)$ with $\alpha_1=1$ exactly $2$ of the $4$ terms $s_t$ die, plus the point term, so $3\le e$.
- (F1) never kills $s_t$: $s_{e_k}$ and $s_{111}$ are distinct basis states, consistent with $\kappa_s=0$ contributing nothing in (i).
- Proposition B$_a$ ($a=3$): $\sum 2^{-\tilde d}=1\le8e$. Theorem A$_a$: the only charge is $\frac13$, on the point term.

**(T5) (F1$_h$) on an aligned maximal term, $a=4$.** Take $s=\sum_{x\in O_4}|x\rangle\otimes Z^{(x_2,x_3,x_4)}|{+}{+}{+}\rangle$.
- The map $x\mapsto(x_2,x_3,x_4)$ is a bijection $O_4\to\mathbb F_2^3$. So the $8$ slices are orthogonal: Schmidt rank $8$, $d_s=3$, $\ker\bar a_s=E$ ($\kappa_s=3$), $\tilde d_s=3$.
- For each of the $7$ nonzero $h$: $s_{x_h}=Z^{w(h)}s_{e_k}$, and $F_{h,\omega,c}$ kills $s$ iff $c=w(h)$ and $\omega=-1$. That is probability $2^{-5}=2^{-d_s-2}$.
- Total $7\cdot2^{-5}=(1-2^{-3})2^{1}2^{-3}$, which matches the substitution in (i).

No test strains an inequality. The per-bra step $k_\beta\le e$ is attained in (T2) and (T3), so the only loss in Theorem A$_a$ is the averaging, which is what S33373 caps.

## 2 Fix cards

### 2.1 S33440 (proposition, PROVED here): the $L$-side counting fakes

Setting: $a\ge2$, $n=a-1$, everything in the compressed picture of [[S0326]] ($\mathcal O_a\cong(\mathbb C^2)^{\otimes n}$, stabilizer states and codes preserved).

**(1)** For $0\le j\le n$, every stabilizer state $\beta$ of $\mathcal O_a$ is orthogonal to exactly the fraction $P^{(j)}_n$ of the stabilizer codes of dimension $2^j$ in $\mathcal O_a$.

*Proof.* The Clifford group is transitive on stabilizer states and on $2^j$-dimensional codes. So the number $c$ of codes orthogonal to $\beta$ does not depend on $\beta$, and double counting the incident pairs gives $N_nc=\#\{\text{codes}\}\cdot\Omega^{(j)}_n$ (S33371 (a)). $\square$

**(2)** For every unit $\beta\in\mathcal O_a$, at least $\frac{(2^n+1)N_n}{2^{n+1}}$ of the $N_n$ stabilizer states of $\mathcal O_a$ are not orthogonal to $\beta$. Hence for every integer $\chi\ge1$ there is a multiset $\Lambda$ of stabilizer states of $\mathcal O_a$ with $|\Lambda|<2\chi+N_n$ such that every hyperplane $H\subset\mathcal O_a$ misses at least $\chi$ members of $\Lambda$.

*Proof.*
- **Second moment.** Let $S=\sum_\lambda(|\lambda\rangle\langle\lambda|)^{\otimes2}$, summed over normalised representatives. It commutes with $C\otimes C$ for every Clifford $C$.
  - Expand $S=\sum_{A,B}c_{A,B}A\otimes B$ over Hermitian Paulis. Conjugation by $P\otimes P$ multiplies $c_{A,B}$ by the product of the commutation signs of $P$ with $A$ and with $B$. That product is $1$ for all $P$ iff $A=B$, since the symplectic form is nondegenerate. So $S=\sum_Ac_AA\otimes A$.
  - Since $CAC^\dagger=\pm A'$, conjugation by $C\otimes C$ permutes the $A\otimes A$. The Clifford group is transitive on nonidentity Paulis up to sign, so $S=x\mathbb 1+y\sum_{A\ne\mathbb 1}A\otimes A$. Using $\sum_AA\otimes A=2^n\,\mathrm{SWAP}$, $S$ lies in $\operatorname{span}\{\mathbb 1,\mathrm{SWAP}\}$.
  - $S$ vanishes on the antisymmetric subspace, so $S=\kappa\,\Pi_{\rm sym}$. Taking traces, $\kappa=\frac{2N_n}{2^n(2^n+1)}$.
- **Cauchy–Schwarz.** With $w_\lambda=|\langle\beta|\lambda\rangle|^2$: $\sum w_\lambda=\frac{N_n}{2^n}$ (S33371 (b)) and $\sum w_\lambda^2=\langle\beta\beta|S|\beta\beta\rangle=\frac{2N_n}{2^n(2^n+1)}$. So
$$\#\{w_\lambda\ne0\}\ \ge\ \frac{(\sum w)^2}{\sum w^2}\ =\ \frac{(2^n+1)N_n}{2^{n+1}}.$$
- **The multiset.** Take $m=\lceil2^{n+1}\chi/((2^n+1)N_n)\rceil$ copies of every stabilizer state. A hyperplane $H=\beta^\perp$ misses at least $m(2^n+1)N_n/2^{n+1}\ge\chi$ of them, and $mN_n<\frac{2^{n+1}}{2^n+1}\chi+N_n<2\chi+N_n$. $\square$

Checks.
- $n=1$: the bound $\frac{3\cdot6}4=4.5$ requires $5$ non-orthogonal of $6$, and indeed every qubit vector is orthogonal to at most one of the six states.
- $n=2$: for a stabilizer $\beta$, $45\ge37.5$; for $\beta=W_3/\sqrt3$, $56\ge37.5$.
- The constant: $\sum w^2$ is the standard $2$-design value, here proved from Clifford invariance alone.

**Use.**
- (1): every stabilizer bra kills the same fraction $P^{(j)}_n$ of the uniform code multiset. So the constraints $\#\{s:\beta\perp V_s\}\le e$ for all $\beta$ (bras chosen after seeing $T$, $L$-ranges only) are consistent with $e=P^{(j)}_n|T|$. This extends the cap S33373 from fixed weightings to $T$-adapted bras.
- (2): in the product class, every arbitrary-bra contraction of $L$ counts only $\sigma(T)\ge\chi(\phi)$, and a multiset of size $<2\chi(\phi)+N_{a-1}$ satisfies that. So $L$-side counting certifies at most slope $1$ at fixed $a$, never order $ab$.
- This is the correct reason behind the sentence of S33373/S33375 and route file 1.5 ("must bring in the $R$-side or the coefficients"). The pair product shows only tightness.

### 2.2 Card table

| card | verdict | fix |
|---|---|---|
| S33370 | Correct | none (optional: note $a\ge2$ is fine) |
| S33371 | Correct | none |
| S33372 | Correct | Description: label the class bounds NORM-BASED (Lemma 3 (i) uses [[S0032]]); the monotonicity extension holds for fixed $j$ only, not for the class without maximal terms |
| S33373 | Statement Correct | Description: replace "tight on the pair product" by [[S33440]] (2); add the $T$-adapted strengthening [[S33440]] (1); scope "no argument that contracts $L$ alone" to full $L$-contractions counted through $L$-ranges |
| S33374 | Correct | rename one of $\kappa_s$ / $\kappa(y)$ / $\kappa_j(a)$ |
| S33375 | Correct (question) | Description: reason via [[S33440]] (2); symmetry in $a,b$ holds for every $j$ |

Route file only (no card affected): 1.7 "$\|\Pi_VW_a\|^2=a-1$ only for $g=\pm Z^v$" is false at $a=4$ ($g=X_1X_2$), true for $a\ge5$; "Meaning" paragraph: $f_j(a)\to2^{-j-2}$, not monotone ($\kappa_1(5)<\kappa_1(4)$), monotone after taking $\max_{a'\le a}$. Ids S33441–S33459 unused. Nothing in `ledger/` edited.

## Hand-back

Referee line 26 on line 18. Everything is by hand, with no code; `ledger/` is untouched.

- **S33370: Correct.**
  - The balance criterion holds.
  - $p_t=(\binom t{t/2}2^{-t})^2$ is right: the frame values are i.i.d. fourth roots, i.e. two independent sign walks.
  - The counts are right. At $a=3$, $56$ of $60$, matching line 01 Lemma 2. At $a=4$, the total $1080=8+112+448+512$, and $926$ is fully rechecked ($4+30+48+72$, with plane types $4/6/4$). At $a=5$, $33719$ is fully rechecked.
- **S33371: Correct.** The recursion $M_n=(2^{n+1}+1)M_{n-1}$ checks, as do the $q$-binomial check and $Q_V=\frac{N_n}{2^n(2^{j+1}+1)}(\mathbb 1-\Pi_V)$.
- **S33372: Correct, with Description fixes.**
  - The weighted charges were verified directly at $a=3,4$. Lemma 3 and the products bound $3/(2+9/(4a))$ check, as does no-max $\le a(2^{a-1}+1)e$. The comparison constants with S32830/S32920 and the table of 1.8 are right.
  - Fixes: label the class bounds NORM-BASED (they use the fidelity S0032). The monotonicity extension holds for fixed $j$ only. "$f_j(a)$ increasing" is false literally ($\kappa_1(5)<\kappa_1(4)$); the limit is right.
- **S33373: Statement Correct.** The averaging is right, and the realisation for $b\ge j+1$ was checked explicitly.
  - **Description: Correct with fix.** The product-class claim is justified the wrong way round: tightness on the pair product cannot show that $L$-side counting fails to give $ab$. The correct reason is S33440 (2).
  - The claim "no $L$-only argument" should be scoped to full $L$-contractions counted through $L$-ranges.
- **S33374: Correct.** The (F1$_h$)/(F2) functionals, the exact $2^{-d_s-2}$, the sum over $\ker\bar a_s$, $(2^n-1)2^{3-n}+2=10-2^{4-a}$ ($8$ at $a=3$), and Corollary B$_a$1 all check. There is a notation clash in $\kappa$.
- **S33375: Correct (open question, not trivial).** With junk forbidden, $ab/4$ is immediate. The Description needs the S33440 reason, and symmetry holds for every $j$.
- **Route file side remark: Wrong, harmless.** "Worst codes only $Z^v$" fails at $a=4$ ($X_1X_2$).
- **Hand tests:** both block forms of $\psi_{3,3}$; the $\psi_{4,4}$ pair product ($k_\beta=e$ attained); pairing decompositions; a new $a=3$ decomposition with four maximal terms (kill rate $\frac14\ge\frac18$); an aligned maximal term at $a=4$ ($2^{-5}$ per $h$). All are consistent, and none strains.
- **Fix card** `cards-26/S33440` (proposition, PROVED in Section 2.1, unrefereed).
  - (1) Every stabilizer bra kills exactly the fraction $P^{(j)}_n$ of all $2^j$-codes, so the cap holds for $T$-adapted bras too.
  - (2) Every hyperplane misses at least $\frac{(2^n+1)N_n}{2^{n+1}}$ stabilizer states (second moment from Clifford invariance), so $L$-side counting for products certifies at most $|T|<2\chi+N_{a-1}$.
  - Ids S33441–S33459 are unused.
