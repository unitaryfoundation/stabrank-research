# Line 46 (round 52, wave 4): skip states (SK) and the diverse case of TD

Status: DONE. The quadratic third layer is not proved. Part 1 is settled in the form it was needed: SK is bypassed. For every Pauli $Q$ of $X$-weight $2$, $\chi(\Pi^\pm_Q D^n_3)\ge\chi(D^{n-5}_3)$ (Theorem 1, S34100), so every non-diagonal Pauli is shared by at most $e+\Delta_5(n)$ terms, and S33801, S33802, S33804 extend to anchored twists (S34101, S34102). SK proper is proved for light characters only (S34103). Part 2: the remainder is the single-step TD$^\star$ (S34104), whose diversity hypothesis holds automatically in the regime to be excluded; the Hamming barrier survives (S34105); a junk lemma links aligned cancellation to shared stabilizers (S34106) but does not see the quadratic-phase cancellations of the tiles. Ids S34100–S34106 used, cards in `cards-46/`; S34107–S34129 unused.

Ids S34100–S34129; proposed cards in `cards-46/`. Notation of lines 31, 39, 44: $\delta_{n,k}=\sum_{|x|=k}|x\rangle$, $f_k(n)=\chi(D^n_k)$, $\iota(m)=f_3(m+1)-f_3(m)$, $\Delta_j(n)=f_3(n)-f_3(n-j)$, $\Lambda_k$ the weight-$k$ layer; skip states $\psi_{c,J}=\delta_{N,3}+c\,Z^{\mathbf 1_J}\delta_{N,1}$, $c\in\{\pm1,\pm i\}$ ([[S33950]]: $J=\{1,\dots,j\}$, $\sigma^\ast(N)$ the least rank over $c\in\{1,i\}$, $j\le\lfloor N/2\rfloor$).

## 0 Inputs read

- Briefs `00-brief-wave4.md`, `00-brief.md`; `README.md`.
- Line 39 in full (`39-twist-rigidity.md`) and `cards-39/` S33803; referee `44-referee-39.md` in full and `cards-44/` S33950, S33951.
- Line 31 in full (`31-quadratic-third-layer.md`): S33560, S33561, S33563, S33564 and the phase-rigidity remark of its Section 2, item 4.
- Ledger: [[S0316]], [[S0373]], [[S0302]], [[S0312]], [[S0314]], [[S0311]], [[S0004]], `TEMPLATE.md`. Titles of [[S0030]], [[S0351]], [[S33281]], [[S33565]].
- `42-junk-charge-third-layer.md` (skeleton only, nothing to cite).

Conventions. A Pauli is $Q=\omega X^SZ^z$, $Q|x\rangle=\omega(-1)^{z\cdot x}|x+\mathbf 1_S\rangle$; $|S|$ is its $X$-weight (positions with $X$ or $Y$); $Q$ is *diagonal* iff $S=\emptyset$. $\Pi^\epsilon_Q=\frac12(I+\epsilon Q)$, $T_{Q,\lambda}=\{s\in T:Qs=\lambda s\}$. For $\nu\in\{\pm1,\pm i\}$ the two-qubit bra $\langle00|+\nu\langle11|$ is $\sqrt2$ times the bra of a stabilizer state; partial inner products with stabilizer states (and restrictions $\langle0|,\langle1|$) map stabilizer states to scalar multiples of stabilizer states or to $0$ (projection lemma, Note 0, Lemma 1, uncarded; [[S0373]](1)), so they never increase $\chi$. $\Delta_j(n)=f_3(n)-f_3(n-j)=\sum_{l=0}^{j-1}\iota(n-1-l)$, with $f_3(k)=0$ for $k<3$.

## 1 Claims

### 1.1 Part 1: anchored Paulis without SK (PROVED, S34100)

Line 39 bounded $\chi(\Pi_Q\delta_{n,3})$, $Q$ of $X$-weight $2$, from below by the skip state $\langle00|_{ab}\Pi_Q\delta_{n,3}$, which throws away the slice $x_a\ne x_b$. That slice carries the twist and can be used to undo it.

**Theorem 1.** Let $n\ge5$, $Q=\omega X_aX_bZ^z$ a Pauli operator on $n$ qubits with $X$-support $\{a,b\}$ ($\omega\ne0$, $z\in\mathbb F_2^n$ arbitrary), and $\epsilon\in\{\pm1\}$. Then
$$\chi\big(\Pi^\epsilon_Q\,\delta_{n,3}\big)\ \ge\ \chi(D^{n-5}_3).$$
Hence for every finite set $T$ of stabilizer states with $\delta_{n,3}\in\operatorname{span}T$, every Hermitian Pauli $Q$ of $X$-weight $2$ and $\lambda=\pm1$: $|T_{Q,\lambda}|\le|T|-\chi(D^{n-5}_3)$.

Proof. Put $R=[n]\setminus\{a,b\}$, $\alpha=z_a$, $\beta=z_b$, $z_R=z|_R$, and write $Z^{z_R}\delta_{R,k}=\sum_{y\in\mathbb F_2^R,|y|=k}(-1)^{z_R\cdot y}|y\rangle$.

(1) Restrict $x_a=0$. $\langle0|_a\delta_{n,3}=|0\rangle_b\delta_{R,3}+|1\rangle_b\delta_{R,2}$. The $x_a=0$ part of $Q\delta_{n,3}$ comes from the $x$ with $x_a=1$: $x=e_a+e_b+e_d$ goes to $\omega(-1)^{\alpha+\beta+z_d}|0_b,e_d\rangle$, and $x=e_a+e_d+e_{d'}$ ($d,d'\in R$) goes to $\omega(-1)^{\alpha+z_d+z_{d'}}|1_b,e_d+e_{d'}\rangle$. So
$$2\langle0|_a\Pi^\epsilon_Q\delta_{n,3}=|0\rangle_b\big(\delta_{R,3}+c_1Z^{z_R}\delta_{R,1}\big)+|1\rangle_b\big(\delta_{R,2}+c_2Z^{z_R}\delta_{R,2}\big),\quad c_1=\epsilon\omega(-1)^{\alpha+\beta},\ c_2=\epsilon\omega(-1)^{\alpha}.$$
The $|0\rangle_b$ slice is the skip state of [[S33950]]; the $|1\rangle_b$ slice is new information, and $c_1/c_2=(-1)^{\beta}$.

(2) Fix $d\in R$, put $R'=R\setminus\{d\}$, $\mu=-(-1)^{\beta+z_d}\in\{\pm1\}$, and apply $\langle00|_{bd}+\mu\langle11|_{bd}$. The $\langle00|_{bd}$ part is $\langle0|_d$ of the first slice, $\delta_{R',3}+c_1Z^{z_{R'}}\delta_{R',1}$. The $\langle11|_{bd}$ part is $\langle1|_d$ of the second slice: the weight-2 points through $d$ give $\delta_{R',1}+c_2(-1)^{z_d}Z^{z_{R'}}\delta_{R',1}$. The sum is
$$\delta_{R',3}+\mu\,\delta_{R',1}+\big(c_1+\mu c_2(-1)^{z_d}\big)Z^{z_{R'}}\delta_{R',1}=\delta_{R',3}+\mu\,\delta_{R',1},$$
because $\mu c_2(-1)^{z_d}=-(-1)^{\beta}c_2=-c_1$. The character twist is gone.

(3) Fix $e\ne f$ in $R'$, put $R''=R'\setminus\{e,f\}$ ($|R''|=n-5$), apply $\langle00|_{ef}-\mu\langle11|_{ef}$. $\langle00|_{ef}$ gives $\delta_{R'',3}+\mu\delta_{R'',1}$; $\langle11|_{ef}$ gives $\delta_{R'',1}$ from layer $3$ and $0$ from layer $1$. The sum is $\delta_{R'',3}$.

So the composite $\Phi=(\langle00|_{ef}-\mu\langle11|_{ef})(\langle00|_{bd}+\mu\langle11|_{bd})\langle0|_a$, a product of stabilizer bras, has $\Phi\,\Pi^\epsilon_Q\delta_{n,3}=\frac12\delta_{n-5,3}$, and $\chi$ does not increase under $\Phi$. For the second statement: $\Pi^{-\lambda}_Q$ kills $T_{Q,\lambda}$ and maps every other term to $0$ or a multiple of a stabilizer state ($Q$ Hermitian), so $\Phi\Pi^{-\lambda}_Q\delta_{n,3}=\frac12\delta_{n-5,3}$ lies in the span of at most $|T|-|T_{Q,\lambda}|$ stabilizer states. $\square$

Hand check ($n=8$, $Q=X_1X_2Z_3$, $\epsilon=+1$): $c_1=c_2=1$; at $(x_2,x_R)=(0,e_3)$ the first slice has $-1$ (from $x=e_1+e_2+e_3$), at $(1,e_3+e_4)$ the second slice has $1-1=0$. With $d=4$, $\mu=-1$: $\langle0|_4$ of slice one is $\delta_{R',3}+Z_3\delta_{R',1}$, $\langle1|_4$ of slice two is $\delta_{R',1}+Z_3\delta_{R',1}$, and the difference is $\delta_{R',3}-\delta_{R',1}$, as claimed.

Remark. Nothing about Hermiticity or the sign $\epsilon$ is used in (1)–(3): the twist cancels because the two slices carry the same character $Z^{z_R}$ with constants in the ratio $(-1)^\beta$.

### 1.2 Consequences: every non-diagonal Pauli is shared boundedly (PROVED, S34101, S34102)

**Corollary 2.** Let $T$ decompose $\delta_{n,3}$, $|T|=f_3(n)+e$, $n\ge5$. For every Hermitian Pauli $Q$ with $X$-weight $\ge1$ and each $\lambda$:
$$|T_{Q,\lambda}|\le|T|-f_3(n-5)=e+\Delta_5(n).$$
(a) (Few twists, any weight; extends [[S33802]].) Let $T$ decompose $\delta_{m+1,3}$, $m\ge4$, and let the straddlers at $0$ be covered by $p$ classes $T_{Q_g,\lambda_g}$, $Q_g$ any non-diagonal Hermitian Paulis (for instance any twists at $0$, anchored or not, [[S33800]]). Then $(p+1)|T|\ge f_3(m)+f_2(m)+p\,f_3(m-4)$; at $|T|=f_3(m+1)$: $(p+1)\iota(m)+p\Delta_4(m)\ge f_2(m)$.
(b) If $p(m)\le P$ for $m_0\le m<n$ (now $p(m)<\infty$ always: every straddler has a twist), then $(5P+1)f_3(n)\ge\sum_{m=m_0}^{n-1}f_2(m)$: IIL3 ([[S33421]]) with $\epsilon=\frac1{5P+1}$, no anchored exception. If $f_3(n)\le\Lambda n$ for all $n$, then for at least $\frac N2-O(1)$ of the $m<N$ every choice of twists for the straddlers of an optimal decomposition of $\delta_{m+1,3}$ uses at least $\frac{m-1}{20\Lambda}-1$ distinct twists.

Proof. $X$-weight $2$: Theorem 1. $X$-weight odd: [[S33801]](i) gives $f_3(n)$. Even $\ge4$: [[S33801]](ii) gives $f_3(n-4)\ge f_3(n-5)$ ([[S0314]]). (a) The proof of [[S33802]] with the per-class bound $|T|-f_3(m+1-5)$. (b) As Corollary 1.3 of line 39: $\sum_{m_0\le m<n}\Delta_4(m)\le4f_3(n)$, $\sum\iota(m)\le f_3(n)$; and $\sum_{m<N}(\iota+\Delta_4)\le5\Lambda N$, so fewer than $\frac N2$ of the $m$ have $\iota+\Delta_4>10\Lambda$, and at the others $f_2(m)\le(p+1)10\Lambda$ with $f_2(m)\ge\frac{m-1}2$ ([[S0311]]). $\square$

**Strong diversity.** Call $T$ *strongly $K$-diverse* if $|T_{Q,\lambda}|\le K$ for every non-diagonal Hermitian Pauli $Q$ and each $\lambda$. Line 39's $K$-diverse ([[S33803]]) only asks this for $X$-weight $\ge4$.

**Proposition 3 (strong dichotomy, S34102).** (a) Every optimal decomposition of $\delta_{n,3}$ is strongly $\Delta_5(n)$-diverse. (b) Let TD$^\star_\epsilon$ be the statement of Section 1.4 (for all large $m$: if every optimal decomposition of $\delta_{m+1,3}$ is strongly $\epsilon m$-diverse, then $\iota(m)\ge\epsilon m$). TD$^\star_\epsilon$ implies $\Delta_5(m+1)\ge\epsilon m$ for all large $m$, hence
$$\chi(D^n_3)\ge\tfrac{\epsilon}{10}n^2-O(n),\qquad\chi(T^{\otimes M})\ge\tfrac{\epsilon}{160}M^2-O(M).$$
(c) [[S33803]] (TD$_\epsilon$) implies TD$^\star_\epsilon$; so do the intermediate forms TD$^+_\epsilon$ (S33803 with "strongly" in the hypothesis) and TD$^+_\epsilon$ for optimal $T$ only.

Proof. (a) Corollary 2 at $e=0$. (b) If $\iota(m)<\epsilon m$, TD$^\star$ gives an optimal $T$ and a non-diagonal $(Q,\lambda)$ with $|T_{Q,\lambda}|>\epsilon m$, so $\epsilon m<\Delta_5(m+1)$ by (a); if $\iota(m)\ge\epsilon m$ then $\Delta_5(m+1)\ge\iota(m)$. Sum over $m_1\le m\le n-1$: each $\iota(l)$ occurs at most five times on the left, so $5f_3(n)\ge\epsilon\binom n2-O(1)$. Transfer exactly as in [[S33804]] (referee 44, Section 1.1): $n=\lfloor M/4\rfloor+1$, [[S0302]], monotonicity in $M$; $\frac\epsilon{10}\cdot\frac{M^2}{16}=\frac{\epsilon}{160}M^2$. (c) A strongly $\epsilon m$-diverse $T$ is $\epsilon m$-diverse, so S33803 applies to it; the forms are successively weaker. $\square$

So the anchored twists, the only large shared twists of the known tiles (line 39, Section 1.7), are no longer an exception: the open part of the quadratic third layer is the strongly diverse case, with constant $\frac{\epsilon}{10}$ instead of $\frac\epsilon8$ (the price of $\Delta_5$ for $\Delta_4$).

### 1.3 The skip state itself: SK for light tails, a bra barrier (PROVED, S34103)

SK proper ($\sigma(N)\ge f_3(N-c)$, line 39 Section 1.5) asks more than Theorem 1 needs: $\chi(\Pi_Q\delta_{n,3})\ge\sigma(n-2)$ is the inequality the skip state gives, not its converse. Write $\psi_{c,J}=\delta_{N,3}+c\,Z^{\mathbf 1_J}\delta_{N,1}$ ($c\in\{\pm1,\pm i\}$, $|J|=j$, $K=[N]\setminus J$), so $\psi_{c,J}=\delta_{N,3}-c\,\delta_{J,1}+c\,\delta_{K,1}$ (with $\delta_{J,1}=\sum_{a\in J}e_a$), and $k=\min(j,N-j)$; by [[S33950]] ($\psi_{c,J}=\psi_{-c,K}$) we may take $j\le N/2$.

**Proposition 4.** (a) $\chi(\psi_{c,J})\ge f_3(N-2-k)$; in particular the symmetric skip state has $\chi(\delta_{N,3}+c\,\delta_{N,1})\ge f_3(N-2)$.
(b) If $N-j\ge2$: $\chi(\psi_{c,J})\ge\chi(\delta_{N-2,3}-2c\,\delta_{J,1})\ge f_3(N-2)-\lceil j/2\rceil$. Hence $\sigma^\ast(N)\ge f_3(N-2)-\lceil\lfloor N/2\rfloor/2\rceil$, halving the loss $\lceil N/2\rceil$ of line 39's Lemma 1.5.
(c) (Equivalence with one-sided states.) $\chi(\delta_{M,3}-2c\,\delta_{J,1})\ge\chi(\psi_{c,J'})$ on $M-2$ qubits, $J'=J$ minus two points. So the skip states and the one-sided states $\delta_{M,3}+2c\,\delta_{J,1}$ have the same rank up to a shift of $2$ qubits.
(d) (Bra barrier.) Let $\gamma$ be any vector supported on $\Lambda_1$, $\beta$ a stabilizer state on $B\subseteq[N]$ with $\beta(0)\ne0$, $R=[N]\setminus B$. Then the weight-$1$ part of $\langle\beta|_B(\delta_{N,3}+\gamma)$ is $\sum_{d\in R}\big(B_2+\overline{\beta(0)}\gamma_d\big)e_d$ with $B_2=\sum_{y\subseteq B,|y|=2}\overline{\beta(y)}$, its weight-$3$ part is $\overline{\beta(0)}\delta_{R,3}$. So the image is a multiple of $\delta_{R,3}$ plus a weight-$0$ term only if $\gamma$ is constant on $R$; for $\gamma=cZ^{\mathbf 1_J}\delta_{N,1}$ this forces $|R|\le N-k$.

Proof. (a) $\langle0_J|\psi_{c,J}=\delta_{K,3}+c\,\delta_{K,1}$. For $b\ne b'$ in $K$: $\langle00|_{bb'}$ of it is $\delta_{K',3}+c\,\delta_{K',1}$, $\langle11|_{bb'}$ of it is $\delta_{K',1}$ (from layer $3$; layer $1$ has no point with $x_b=x_{b'}=1$); so $\langle00|_{bb'}-c\langle11|_{bb'}$ gives $\delta_{K',3}$, $|K'|=N-j-2$. (b) The same bra on two points of $K$, without first restricting $J$: $\langle00|$ gives $\delta_{N-2,3}-c\,\delta_{J,1}+c\,\delta_{K',1}$, $\langle11|$ gives $\delta_{N-2,1}=\delta_{J,1}+\delta_{K',1}$; the combination with $-c$ is $\delta_{N-2,3}-2c\,\delta_{J,1}$. Then subadditivity with $\chi(\delta_{J,1})=\chi(W_j)=\lceil j/2\rceil$ ([[S0030]]). (c) $\langle00|_{aa'}+c\langle11|_{aa'}$ on $a,a'\in J$: $\delta_{M-2,3}-2c\,\delta_{J',1}+c\,(\delta_{J',1}+\delta_{K,1})=\psi_{c,J'}$. (d) $\langle\beta|_B|x\rangle=\overline{\beta(x_B)}|x_R\rangle$; a weight-$1$ point of $R$ arises from $x\in\Lambda_3$ with $|x_B|=2$ or from $x=e_d\in\Lambda_1$, $d\in R$. $\square$

Reading. (a) proves SK, with constant $k+2$, for every skip state whose character has bounded weight or co-weight; in particular for $Q\in\pm\{X_aX_b,Y_aY_b\}$, the anchored twists of the tiles (tail $z'=0$, line 39 Section 1.7), already with $f_3(n-4)$. (d) says no single restriction to a sub-register can untwist a heavy tail: the level sets $J$, $K$ of the character survive every bra. This is why Theorem 1 goes through the projected state, whose second slice carries the same character. SK proper for $k\to\infty$ stays OPEN, and is no longer needed for anything in lines 39 or 44.

### 1.4 What remains of TD (reductions PROVED; the statements OPEN, S34104)

Three forms, from strong to weak; each implies the next (Proposition 3(c)), and the last gives the quadratic third layer (Proposition 3(b)).
- **TD$^+_\epsilon$**: for all large $m$, every strongly $\epsilon m$-diverse decomposition of $\delta_{m+1,3}$ has $\ge f_3(m)+\epsilon m$ terms. (S33803 with anchored and odd $X$-weights added to the hypothesis.)
- **TD$^\star_\epsilon$** (the remainder; OPEN, S34104): for all large $m$, if every optimal decomposition of $\delta_{m+1,3}$ is strongly $\epsilon m$-diverse, then $\chi(D^{m+1}_3)\ge\chi(D^m_3)+\epsilon m$. Equivalently: if $\iota(m)<\epsilon m$, some optimal decomposition of $D^{m+1}_3$ has more than $\epsilon m$ terms with a common stabilizer of nonzero $X$-part.
- **W$_\epsilon$** (window growth): $\chi(D^n_3)-\chi(D^{n-5}_3)\ge\epsilon(n-1)$ for all large $n$. This is all that Proposition 3(b) uses.

**Proposition 5 (the diversity hypothesis is free).** Suppose $\Delta_5(n)<\epsilon n$. Then every decomposition $T$ of $\delta_{n,3}$ with $|T|=f_3(n)+e$ satisfies:
(F1) $T$ is strongly $(e+\epsilon n)$-diverse;
(F2) for every $S\subseteq[n]$ with $1\le|S|\le5$, fewer than $e+\epsilon n$ terms have $|x_S|$ odd on their whole support; in particular fewer than $e+\epsilon n$ have $x_i\equiv1$, or $x_i+x_j\equiv1$;
(F3) for every $S$ with $|S|\le5$, $\langle0_S|T$ is a decomposition of $\delta_{n-|S|,3}$ of excess $<e+\epsilon n$;
(F4) $\chi(\Pi^\pm_Q\delta_{n,3})>f_3(n)-\epsilon n$ for every non-diagonal $Q$;
and if $e=0$, all terms are odd ([[S0316]]) and the straddlers at every coordinate need more than $\frac{f_2(n-1)}{\epsilon n}-1$ distinct twists.
Conversely, W$_\epsilon$ fails at $n$ exactly when some decomposition has $|T|<f_3(n-5)+\epsilon(n-1)$, and every such $T$ is strongly $\epsilon(n-1)$-diverse (Corollary 2: $e+\Delta_5(n)=|T|-f_3(n-5)$).

Proof. (F1) Corollary 2. (F2) $\Pi^+_{Z^S}$ kills the terms with $|x_S|$ odd on the support, and $\langle0_S|\Pi^+_{Z^S}\delta_{n,3}=\delta_{n-|S|,3}$, so there are at most $|T|-f_3(n-|S|)\le e+\Delta_5(n)$ of them. (F3) $\langle0_S|$ maps $T$ to at most $|T|$ stabilizer states spanning $\delta_{n-|S|,3}$. (F4) Theorem 1 and [[S33801]](i),(ii). Last clause: by Corollary 2(a) with $\iota(n-1)+\Delta_4(n-1)=\Delta_5(n)<\epsilon n$, $f_2(n-1)<(p+1)\epsilon n$. $\square$

Reading. Theorem 1 changes what "the diverse case" means. Line 39 needed TD as a hypothesis-carrying statement because anchored sharing was uncontrolled. Now, in a counterexample to the quadratic bound in window form, *every* near-optimal decomposition is strongly diverse, has (F2)–(F4), and the single-step form TD$^\star$ asks only to exclude the step $\iota(m)<\epsilon m$ in that situation. Strong diversity is not an extra restriction on the class of decompositions, it is a structural fact about all of them in the regime to be excluded. The open content is exactly W$_\epsilon$ (or the single-step TD$^\star_\epsilon$), with (F1)–(F4) free.

Barrier status (PROVED, S34105). The scaled odd-Hamming system of [[S33951]] at weight $W$ ($n=2^k-1\ge15$) satisfies the new constraints too: its terms have no stabilizer of $X$-weight $2$ ($X$-supports lie in relabelled $V_H$, distance $4$), so every $X$-weight-$2$ class has weight $0$ and Theorem 1's floor $f_3(n-5)$ is never tested; its diagonal classes $Z^S$ with $1\le|S|\le5$ have weight $0$ (the dual $V_H^\perp$, simplex code plus $\mathbf 1$, has minimum weight $\frac{n-1}2\ge7$), so (F2) holds; (F3) is a restriction floor, met by [[S33951]] (every copy meets every subcube of codimension $\le\frac{n-3}2$). So with quadratic floors fed in, covering, slices, all sharing constraints and (F1)–(F3) together still cannot prove TD$^\star$ or W$_\epsilon$: a proof needs junk cancellation.

### 1.5 Junk attack on the diverse case (lemma PROVED; no bound)

The barrier says the attack must look at how junk cancels. Theorem 1 suggests a link: shared stabilizers are what aligned junk cancellation produces.

**Lemma 6 (S34106).** Let $s,s'$ be stabilizer states with $F=A_s\cap A_{s'}\ne\emptyset$ and $s|_F=\kappa\,s'|_F$ for a scalar $\kappa$. Then for every $v\in V_s\cap V_{s'}$ there is a Hermitian Pauli $h$ with $X$-part $v$, $hs=s$ and $hs'=s'$. By line 31's phase rigidity (Section 2, item 4: a combination $cs+c's'$ vanishing on more than $\frac34$ of an affine subspace of $A_s\cap A_{s'}$ vanishes on all of it), the hypothesis holds as soon as $cs+c's'$ vanishes on more than $\frac34$ of $F$.

Proof. $F$ is affine with direction space $V_s\cap V_{s'}$, so $F+v=F$. Take $g=\omega X^vZ^w\in\mathrm{Stab}(s)$ and $g'=\omega'X^vZ^{w'}\in\mathrm{Stab}(s')$ ([[S33800]](b)); $(gs)(x)=\omega(-1)^{w\cdot(x+v)}s(x+v)$. On $F$ both $s$ and $s'$ are nowhere zero and proportional, so $\omega(-1)^{w\cdot y}=\omega'(-1)^{w'\cdot y}$ for all $y\in F$. Hence $w+w'\in V_F^\perp=V_s^\perp+V_{s'}^\perp$, say $w+w'=u+u'$, and $\omega/\omega'=(-1)^{(w+w')\cdot y_0}$ for any $y_0\in F$. For $u\in V_s^\perp$, $Z^us=(-1)^{u\cdot y_0}s$, so $h=(-1)^{u\cdot y_0}\omega X^vZ^{w+u}$ stabilizes $s$; likewise $h'=(-1)^{u'\cdot y_0}\omega'X^vZ^{w'+u'}$ stabilizes $s'$. Now $w+u=w'+u'$ and $(-1)^{u\cdot y_0}\omega=(-1)^{u'\cdot y_0}\omega'$, so $h=h'$. $\square$

**Corollary 7.** In a strongly $K$-diverse decomposition, fix a term $s$, a nonzero $v\in V_s$ and $g\in\mathrm{Stab}(s)$ with $X$-part $v$. At most $K-1$ other terms $s'$ satisfy: $v\in V_{s'}$, $s'\propto s$ on $A_s\cap A_{s'}$, and the common stabilizer with $X$-part $v$ given by Lemma 6 is $g$. Summing over the $2^{n-d_s}$ choices of $g$: at most $(K-1)2^{n-d_s}$ partners of $s$ in direction $v$ cancel or copy $s$ on more than $\frac34$ of their common support. (Immediate from Lemma 6 and the definition.)

What this does and does not give.
- Exact or $\frac34$-cancellation of junk between two terms on a common flat is a shared non-diagonal stabilizer (if the flat has a direction). So under (F1) such aligned cancellations come in groups of at most $\epsilon n$ per Pauli. For terms of codimension $O(\log n)$ (the odd Hamming terms have codimension $\log_2(n+1)+1$, [[S33563]]) the count in Corollary 7 is polynomial, $O(\epsilon n^2)$ per direction; this is too weak to bound $|T|$.
- The junk cancellations of every known construction are of the other kind. In the tile ([[S0312]]), $\frac12\mathbf 1_A$ and $-\frac12(-1)^{\binom{|x|}2}\mathbf 1_A$ have the same support $A$ (odd vectors of a $7$-block, $64$ points) and cancel on its weight-$1$ and weight-$5$ points, $28$ of $64$, below $\frac34$: the phases differ by the quadratic form $\binom{|x|}2$, and the two terms share no stabilizer of $X$-weight $\ge1$ ($X_aX_b$ against $Y_aY_b$, referee 44, Section 6.1). Lemma 6 is blind to this, as it must be: a level set $\{q=0\}$ of a quadratic form is not a flat.
- So the junk-cancellation input that TD$^\star$ needs is quantitative control of *quadratic-phase cancellation among three or more terms*: on a common flat, two terms cancel on at most $\frac34$ of it unless aligned (rigidity), and Jamison's lemma ([[S33564]]) controls a singly covered target point, but nothing so far controls junk points covered three or more times, where three proper subspaces already cover $\mathbb F_2^D$ (line 31, Section 1.4).

I found no inequality of this kind that survives the scaled Hamming system. The obstacle is concrete: a (hypothetical) integral large set of $n-2$ relabelled odd Hamming terms whose phases cancel all junk would give $f_3(n)\le n-2$ at $n=2^k-1$ and refute [[S0351]]; nothing proved in lines 31, 39, 44 or here excludes it, because its fractional version satisfies all of those constraints ([[S33951]], S34105). TD$^\star$ and W$_\epsilon$ must exclude it through its junk, which sits at the odd weights $5,\dots,n-4$ and $n$ ([[S33563]]) and has to cancel between terms whose supports are distinct relabellings of one code.

### 1.6 Tile packings against each hypothesis (PROVED class counts; SKETCH where a near-complete packing is assumed)

Setting of line 39, Section 1.7 and referee 44, Section 6.1: $T_{\rm pack}$ decomposes $\delta_{m+1,3}$ by the two tile terms $\frac12\mathbf 1_{A_B}$, $-\frac12(-1)^{\binom{|x|}2}\mathbf 1_{A_B}$ of each block $B$ ($|B|=7$, blocks meeting in $\le2$ points), corrections, and leftover basis states. Write $n=m+1$.

- **TD ([[S33803]], $X$-weight $\ge4$): satisfied.** $T_{\rm pack}$ is $1$-diverse there (referee 44).
- **Strong diversity (TD$^+$, TD$^\star$, (F1)): violated for $\epsilon<\frac15$.** The first tile term of $B$ is stabilized by $X_aX_b$ for all $a,b\in B$, the second by $Y_aY_b$ (line 39). Blocks through a pair $\{a,b\}$ use disjoint $5$-sets of the other $n-2$ points, so $|T_{X_aX_b,+1}|$ is at most $\frac{n-2}5$ plus corrections, and equals the number of blocks through $\{a,b\}$ on tile terms. Each block meets $21$ pairs; in a packing covering all but $o(n^3)$ triples there are $(1-o(1))\binom n3/35$ blocks, so the average pair lies in $(1-o(1))\frac{n-2}5$ blocks (SKETCH: assumes the near-complete packing). Some anchored class has $\ge(\frac15-o(1))m$ terms.
- **Theorem 1 is consistent with it.** It requires $|T_{\rm pack}|\ge f_3(m-4)+(\frac15-o(1))m$. Packings have $|T_{\rm pack}|=(1+o(1))\binom n3/12$, and if $f_3$ is close to the packing values the margin is $\Theta(m^2)$. Nothing about $f_3$ follows.
- **Diagonal sharing: unbounded and allowed.** A tile term has $x_i\equiv0$ for $i\notin B$, so $T_{Z_i,+1}$ contains almost every tile term; the only bound is $|T|-f_2(m)$ (restrict $x_i=1$). The hypotheses of TD, TD$^+$, TD$^\star$ say nothing about diagonal Paulis, consistently. The odd-parity classes of (F2) are small: for $1\le|S|\le5$, $|x_S|$ is constant on $A_B$ only if $S\cap B=\emptyset$ (even), since $\mathbf 1_{S\cap B}\in E(B)^\perp=\langle\mathbf 1_B\rangle$ on $B$ forces $S\cap B\in\{\emptyset,B\}$. Only corrections and leftover basis states can enter $T_{Z^S,-1}$.
- **At a Pascal step (coordinate $0$).** The straddlers are the tile terms of blocks through $0$, with anchored twists $X_0X_i$, $Y_0Y_i$: $2m$ twist classes of size $\le\frac{m-1}5$, so Corollary 2(a) with $p=2m$ is vacuous. Packing steps are on the non-diverse side of the dichotomy, where Theorem 1 asks for $\Delta_5\gtrsim\frac m5$; a packing's own increment is $|T_{\rm pack}(m+1)|-|T_{\rm pack}(m)|\approx\frac{m^2}{24}$.

So the known constructions are excluded from the remaining case by Theorem 1. Line 39 could not exclude them: anchored classes of size $\frac m5$ were allowed by TD's hypothesis and bounded only through SK. Whatever the truth about $f_3$, a decomposition that witnesses the failure of W$_\epsilon$ cannot look like a tile packing: its anchored classes are below $\epsilon(n-1)$, a factor $5\epsilon$ smaller than the packings'.

## 2 Obstruction

The quadratic third layer is not proved. Where each part stands:

1. (Part 1, PROVED, S34100, S34101.) What SK was for is done without SK: for every Pauli $Q$ of $X$-weight $2$, $\chi(\Pi^\pm_Q\delta_{n,3})\ge\chi(D^{n-5}_3)$ (Theorem 1), so every non-diagonal Pauli stabilizes at most $e+\Delta_5(n)$ terms of a decomposition of excess $e$ (Corollary 2). Line 39's few-twist bound, IIL3 under boundedly many twists, and the TD dichotomy hold for all twists, anchored included, with $\Delta_5$ for $\Delta_4$ and constant $\frac\epsilon{10}$ for $\frac\epsilon8$. The trick is to keep the slice $x_a\ne x_b$ of the projected state, which carries the same character as the skip state and cancels it.
2. (SK proper, partly PROVED, S34103; rest OPEN, parked.) $\chi(\delta_{N,3}+cZ^{\mathbf 1_J}\delta_{N,1})\ge f_3(N-2-\min(j,N-j))$ and $\ge f_3(N-2)-\lceil\min(j,N-j)/2\rceil$; skip states and the one-sided states $\delta_{M,3}+2c\,\delta_{J,1}$ are equivalent up to two qubits; no single bra untwists a heavy character (Proposition 4(d)). SK for $\min(j,N-j)\to\infty$ is open and no longer used.
3. (Part 2, PROVED reductions.) The remainder is TD$^\star_\epsilon$ (S34104), or its window form W$_\epsilon$: $\Delta_5(n)\ge\epsilon(n-1)$. In the regime to be excluded ($\Delta_5(n)<\epsilon n$) strong diversity, odd-parity bounds for $|S|\le5$ and near-optimal restrictions hold for all near-optimal decompositions (Proposition 5); they are free, not a restriction of the class.
4. (Barrier, PROVED, S34105.) The scaled odd-Hamming system satisfies all of these together with the constraints of [[S33951]]; so TD$^\star$ and W$_\epsilon$ cannot be proved from covering, slice and sharing constraints, even with Theorem 1 and quadratic floors.
5. (Junk, PROVED lemma S34106, no bound.) Aligned cancellation of two terms on more than $\frac34$ of their common support is a shared non-diagonal stabilizer for every common direction, hence limited by strong diversity (Corollary 7). The cancellations of the known tiles are quadratic-phase cancellations on a common support at density $\frac7{16}$, invisible to this lemma. No inequality for junk points covered three or more times was found.
6. (Tile packings, Section 1.6.) They satisfy TD's hypothesis ($X$-weight $\ge4$, 1-diverse), violate strong diversity for $\epsilon<\frac15$ through anchored classes $T_{X_aX_b,+1}$ of size about $\frac m5$, and are therefore excluded from the remaining case by Theorem 1.
7. (SKETCH, not carded.) The untwisting works at every layer $k$ for $X$-weight $2$: steps (1)–(2) leave $\delta_{R',k}+\mu\,\delta_{R',k-2}$, and the GHZ bras $\langle0^{2^t}|+\nu_t\langle1^{2^t}|$ with $\prod_t(1+\nu_t\lambda^{2^t})\equiv(1+\mu\lambda^2)^{-1}$ modulo $\lambda^{k+1}$ clear the lower layers, at a cost of $O(k)$ qubits.
8. No 2-adic or valuation arguments; nothing NORM-BASED.

Smallest precise open statements:
- **TD$^\star_\epsilon$** (S34104): for all large $m$, if every optimal decomposition of $\delta_{m+1,3}$ is strongly $\epsilon m$-diverse (no Pauli with nonzero $X$-part stabilizes more than $\epsilon m$ terms), then $\chi(D^{m+1}_3)\ge\chi(D^m_3)+\epsilon m$. Implies $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and $\chi(T^{\otimes M})=\Omega(M^2)$ (S34102); implied by [[S33803]].
- Its window form W$_\epsilon$, with (F1)–(F4) free (Proposition 5).
- The missing ingredient, not formalized: a quantitative bound on quadratic-phase junk cancellation among three or more stabilizer states on a common flat.

## Hand-back

Line 46: the quadratic third layer is not proved. SK is bypassed rather than proved: the anchored case is closed, and TD reduces to a single-step statement whose diversity hypothesis is automatic in the regime to be excluded. Cards in `cards-46/`, ids S34100–S34106 (S34107–S34129 unused). No 2-adic arguments, nothing NORM-BASED.
- PROVED (S34100, Theorem 1) for every Pauli $Q$ of $X$-weight $2$, $\chi(\Pi^\pm_Q\delta_{n,3})\ge\chi(D^{n-5}_3)$. Proof: restrict $x_a=0$, then the bra $\langle00|_{bd}+\mu\langle11|_{bd}$ with $\mu=-(-1)^{z_b+z_d}$, then $\langle00|_{ef}-\mu\langle11|_{ef}$. The slice $x_b=1$ (which line 39 discarded) carries the same character $Z^{z}$ as the skip state, and the first bra cancels it.
- PROVED (S34101) every non-diagonal Pauli stabilizes at most $e+\chi(D^n_3)-\chi(D^{n-5}_3)$ terms of a decomposition of $D^n_3$ with excess $e$; at most $e+\Delta_{|S|}(n)$ terms have $|x_S|$ odd on their support. S33802 holds for all twists: $(p+1)|T|\ge f_3(m)+f_2(m)+pf_3(m-4)$, so boundedly many twists give IIL3 with $\epsilon=\frac1{5P+1}$, and a linear third layer needs $\ge\frac{m-1}{20\Lambda}-1$ distinct twists for half of all $m$.
- PROVED reduction (S34102) strong dichotomy: TD$^\star_\epsilon$ implies $\chi(D^n_3)\ge\frac\epsilon{10}n^2-O(n)$ and $\chi(T^{\otimes M})\ge\frac\epsilon{160}M^2-O(M)$; S33803 implies TD$^\star$.
- OPEN (S34104) TD$^\star_\epsilon$: if every optimal decomposition of $D^{m+1}_3$ has no Pauli with nonzero $X$-part stabilizing more than $\epsilon m$ terms, then $\chi(D^{m+1}_3)\ge\chi(D^m_3)+\epsilon m$. Its window form W$_\epsilon$ ($\Delta_5(n)\ge\epsilon(n-1)$) suffices too. In a counterexample, every near-optimal decomposition is automatically strongly diverse, has few terms with $|x_S|$ odd ($|S|\le5$), and has near-optimal restrictions (route file, Proposition 5).
- PROVED (S34103) SK for light characters: $\chi(\delta_{N,3}+cZ^{\mathbf 1_J}\delta_{N,1})\ge f_3(N-2-\min(j,N-j))$ and $\ge f_3(N-2)-\lceil\min(j,N-j)/2\rceil$ (the loss is half the $\lceil N/2\rceil$ of line 39). Skip states are equivalent to $\delta_{M,3}+2c\,\delta_{J,1}$ up to two qubits. Bra barrier: no restriction to a sub-register untwists a character of weight and co-weight $\to\infty$. SK proper stays open (uncarded) and is no longer needed.
- PROVED barrier (S34105) the scaled odd-Hamming system of S33951 also meets the anchored constraint (weight $0$), the odd-parity constraints for $|S|\le5$ (weight $0$) and the restriction floors, so TD$^\star$ and W$_\epsilon$ still need junk cancellation.
- PROVED (S34106) junk-to-sharing lemma: two stabilizer states proportional on $F=A_s\cap A_{s'}$ share a stabilizer with $X$-part $v$ for every $v\in V_s\cap V_{s'}$. With line 31's rigidity, more than $\frac34$ cancellation on $F$ suffices. So aligned junk cancellation is limited by strong diversity. The tile's cancellation is quadratic-phase (density $\frac7{16}$) and escapes the lemma; the missing ingredient is control of multi-term quadratic-phase cancellation.
- Tile packings (Section 1.6): they satisfy S33803's hypothesis (1-diverse at $X$-weight $\ge4$) but violate strong diversity for $\epsilon<\frac15$ (anchored classes $X_aX_b$ of size about $\frac m5$, near-complete packings, SKETCH). They are excluded from the remaining case, consistently with Theorem 1. Diagonal sharing in packings is unbounded, and no hypothesis restricts it.
- SKETCH: the untwisting extends to $X$-weight $2$ at every layer $k$ with an $O(k)$-qubit loss (GHZ bras).
- Novelty: INDEX has no card bounding anchored sharing, none on agreement-forced common stabilizers; S34101/S34102 are short consequences of S34100 plus line 39.
