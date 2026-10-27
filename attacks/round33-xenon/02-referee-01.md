# Round 33 (xenon), referee report 01: cards S3601, S3602, S3603, S3604, S3607, S3608, S3614

Date: 2026-10-27. Referee: independent agent, round 33. Proofs read in `attacks/round33-xenon/01-hword-dictionaries.md` (Sections 2, 3, 4, 5, 8); statements read on the cards. No code run; every step re-derived by hand. No card was edited.

## S3601 — Correct

Statement. With $E_n=\sum_{|x|\ \mathrm{even}}i^{|x|/2}|x\rangle$, $O_n=\sum_{|x|\ \mathrm{odd}}i^{(|x|-1)/2}|x\rangle$: for stabilizer states $\phi_1,\dots,\phi_r$ on $n$ qubits, $T^{\otimes n}\in\mathrm{span}(\phi_j)$ iff $E_n$ and $O_n$ both lie in the span; hence $\chi(T^{\otimes n})=S(\mathrm{span}(E_n,O_n))$.

Steps checked.

(a) $T^{\otimes n}=\sum_x\omega^{|x|}|x\rangle$; $\omega^{2m}=i^m$ and $\omega^{2m+1}=\omega\,i^m$, so the even part is $E_n$ and the odd part is $\omega O_n$. Both $E_n,O_n$ have entries in $\{0\}\cup\{i^k\}\subset\mathbb Z[i]$. Correct.

(b) Scaling each $\phi_j$ to $\sum_{x\in A}i^{q(x)}|x\rangle$ does not change the span and puts all coefficients of the linear system $\sum_jc_j\phi_j=E_n+\omega O_n$ in $K=\mathbb Q(i,\sqrt2)$. Solvability over $\mathbb C$ means $\mathrm{rank}[\Phi\mid b]=\mathrm{rank}[\Phi]$; ranks are the largest orders of nonvanishing minors, which are computed inside $K$, so the system is solvable over $K$. Correct.

(c) $\omega=(1+i)/\sqrt2=\sqrt2\cdot\frac{1+i}2$, so $\mathbb Q(i,\omega)=\mathbb Q(i,\sqrt2)$, and $\sqrt2\notin\mathbb Q(i)$ (the only quadratic subfield of $\mathbb Q(i)$ is itself), so $\{1,\sqrt2\}$ is a $\mathbb Q(i)$-basis. Writing $c_j=a_j+\sqrt2\,b_j$ and using that every entry of every $\phi_j$, of $E_n$ and of $O_n$ lies in $\mathbb Q(i)$, the coordinatewise decomposition along this basis is unique and gives $\sum a_j\phi_j=E_n$, $\sum b_j\phi_j=\frac{1+i}{2}O_n$; $\frac{1+i}2\ne0$. Correct. The converse direction is trivial.

(d) $S(\Pi_n)$ is the least $r$ with $\Pi_n\subseteq\mathrm{span}(s_1,\dots,s_r)$ (S0300). $\Pi_n=\mathrm{span}(E_n,O_n)$ lies in a span iff both generators do iff (by the iff) $T^{\otimes n}$ does. So the admissible sets of stabilizer states for $\chi(T^{\otimes n})$ and for $S(\Pi_n)$ coincide and the two minima agree. $E_n,O_n$ have disjoint supports and are nonzero for $n\ge1$, so $\Pi_n$ is indeed a plane. Correct.

(e) Description claim $O_n=K_0E_n$, $K_0=XS^\dagger$ on qubit 1, $S^\dagger=\mathrm{diag}(1,-i)$: $K_0|0\rangle=|1\rangle$, $K_0|1\rangle=-i|0\rangle$. Even $x$ with $x_1=0$: $i^{|x|/2}|x\rangle\mapsto i^{|x|/2}|x\oplus e_1\rangle$, target weight $|x|+1$, and $O_n$'s coefficient there is $i^{((|x|+1)-1)/2}=i^{|x|/2}$. Even $x$ with $x_1=1$: $\mapsto -i\cdot i^{|x|/2}|x\oplus e_1\rangle=i^{(|x|-2)/2}|x\oplus e_1\rangle$, target weight $|x|-1$, and $O_n$'s coefficient is $i^{((|x|-1)-1)/2}=i^{(|x|-2)/2}$. The map $x\mapsto x\oplus e_1$ is a bijection even $\to$ odd, so $O_n=K_0E_n$. Correct. The remark $\sqrt2\mapsto-\sqrt2$ acts as $Z^{\otimes n}$ is also right ($\omega\mapsto-\omega$, so $\omega^{|x|}\mapsto(-1)^{|x|}\omega^{|x|}$).

Dependencies: S0001, S0002, S0300 cover everything invoked in the proof (S0016 is only cited in the Description, for an inequality not part of the Statement). No gap.

Verdict: Correct

## S3602 — Correct

Statement. $V=V_1\oplus\cdots\oplus V_s$, every letter in one summand, $v=\sum v_i$ with $0\ne v_i\in V_i$; then $R_k(V,v)\ge s^k$ and $\gamma\ge\log_2(s)/m$.

Steps checked.

- Existence of $f_i$: since $v_i\ne0$ there is a functional $g_i$ on $V_i$ with $g_i(v_i)=1$; extend it by $0$ on the other summands (well defined because the sum is direct). Then $f_i|_{V_j}=0$ for $j\ne i$ and $f_i(v)=f_i(v_i)=1$.
- A letter $\ell\in V_i$ has $\Psi(\ell)=f_i(\ell)e_i$ (possibly $0$); so $\Psi^{\otimes k}(\ell_1\otimes\cdots\otimes\ell_k)=\prod_tf_{i_t}(\ell_t)\,e_{i_1}\otimes\cdots\otimes e_{i_k}$, a multiple of one standard basis vector. The hypothesis "every letter lies in one summand" is exactly what makes the image a monomial; it is used correctly.
- $\Psi(v)=(f_1(v),\dots,f_s(v))=(1,\dots,1)$, so $\Psi^{\otimes k}(v^{\otimes k})$ is the all-ones tensor, all $s^k$ coordinates equal to $1$.
- Applying $\Psi^{\otimes k}$ to $v^{\otimes k}=\sum_wc_ww$ (all vectors lie in $V^{\otimes k}$): the coordinate of $e_I$ on the right is a sum over the words whose index pattern is $I$; it must equal $1$, so every $I\in[s]^k$ is the pattern of at least one word, i.e. at least $s^k$ words. This is the "span of monomials containing a full-support vector contains all basis vectors" step; it holds.
- $R_k=\infty$ is covered trivially. For $\gamma$: $\log_2R_k/(mk)\ge\log_2(s)/m$ for every $k$, so the infimum (= limit, S3600) is at least $\log_2(s)/m$.

No gap.

Verdict: Correct

## S3603 — Correct

Statement. Hyperplanes $H_1,\dots,H_t$ of $V$ with $v\notin H_i$ covering $L(V)$: in any $R_k$-word identity for $v^{\otimes k}$ ($k\ge2$, $R_k<\infty$) the number of words whose $j$-th letter lies in $H_i$ is at most $R_k-R_{k-1}$; hence $R_{k-1}\le R_k-\lceil R_k/t\rceil$, $R_k\ge\frac t{t-1}R_{k-1}$, $\gamma\ge\log_2(\frac t{t-1})/m$; for the six-ray line $W_k\ge W_{k-1}+1$ and $\rho\ge6/5$.

Steps checked.

- $f_i$ with $\ker f_i=H_i$ and $f_i(v)=1$ exists because $v\notin H_i$ (rescale any functional with kernel $H_i$).
- Applying $\mathrm{id}^{\otimes(j-1)}\otimes f_i\otimes\mathrm{id}^{\otimes(k-j)}$ to $v^{\otimes k}=\sum_wc_ww$: the left side becomes $f_i(v)\,v^{\otimes(k-1)}=v^{\otimes(k-1)}$; the word $w$ becomes $c_wf_i(w_j)\cdot(w\text{ with position }j\text{ deleted})$, zero when $w_j\in H_i$. Words that coincide after deletion merge (their coefficients add, possibly to zero), which can only lower the count. So $v^{\otimes(k-1)}$ is spanned by at most $R_k-(\text{killed})$ words and $R_{k-1}\le R_k-(\text{killed})$, i.e. killed $\le R_k-R_{k-1}$, for every $i$ and $j$. Correct; this is the "multiplicity form".
- Pigeonhole: every $j$-th letter lies in at least one $H_i$; assign each of the $R_k$ words to one such $i$; some $i$ receives at least $\lceil R_k/t\rceil$ words. Hence $R_{k-1}\le R_k-\lceil R_k/t\rceil\le R_k(1-1/t)$, i.e. $R_k\ge\frac t{t-1}R_{k-1}$. Iterating, $R_k\ge(\frac t{t-1})^{k-1}R_1$ with $R_1\ge1$ ($v\ne0$ because $v\notin H_i$), so $\log_2R_k/(mk)\to$ a limit $\ge\log_2(\frac t{t-1})/m$. Correct. (If $t=1$ the argument gives $R_{k-1}\le0$, so $R_k=\infty$ and the statement is vacuous; the expression $t/(t-1)$ is only ever used when $R_k<\infty$, hence $t\ge2$. Not a gap.)
- Six-ray specialisation: $V=\mathbb C^2$, the hyperplanes are lines; each of the six letters spans its own line $\mathbb Cd$, and $u=|0\rangle+\omega|1\rangle$ is on none of them because its slope $\omega\notin\{0,\infty,\pm1,\pm i\}$ (equivalently $u$ is not a stabilizer state). Six lines are also necessary since a line contains at most one of the six rays. So $t=6$: $W_{k-1}\le W_k-\lceil W_k/6\rceil\le W_k-1$ and $W_k\ge\frac65W_{k-1}$, giving $\rho=\lim W_k^{1/k}\ge\lim((6/5)^{k-1}\cdot2)^{1/k}=6/5$. Correct.

Dependencies: only S3600 is needed. No gap.

Verdict: Correct

## S3604 — Correct with remark

Statement. $W_k=k+1$ for $1\le k\le5$; consequently $6/5\le\rho\le6^{1/5}\approx1.431$, $\log_2\rho\in[0.263,0.517]$.

Steps checked.

- $W_1=2$: $u$ is not proportional to any of the six rays (slope $\omega$), so $W_1\ge2$; any two distinct rays are independent and span $\mathbb C^2\ni u$, so $W_1\le2$.
- Lower bound: S3603 gives $W_k\ge W_{k-1}+1$, so $W_k\ge k+1$.
- Upper bound. For $d=\alpha|0\rangle+\beta|1\rangle$, $d^{\otimes k}=\sum_{w=0}^k\alpha^{k-w}\beta^w\delta_{k,w}$ in the layer basis $\delta_{k,w}$ of $\mathrm{Sym}^k(\mathbb C^2)$, which has dimension $k+1$. For $k+1$ rays $[\alpha_r:\beta_r]$ the coefficient matrix $(\alpha_r^{k-w}\beta_r^w)_{r,w}$ has determinant $\pm\prod_{r<s}(\alpha_r\beta_s-\alpha_s\beta_r)$ (homogeneous Vandermonde), nonzero iff the slopes are projectively distinct. The ray $|1\rangle$ ($\alpha=0,\beta=1$) is covered: its row is $(0,\dots,0,1)$ and its factors are $\alpha_r\ne0$; equivalently, expand along that row and get the ordinary Vandermonde of the remaining $k$ finite distinct slopes. So any $k+1$ of the six pure powers are independent and span $\mathrm{Sym}^k(\mathbb C^2)$ when $k+1\le6$; $u^{\otimes k}\in\mathrm{Sym}^k(\mathbb C^2)$. Hence $W_k\le k+1$ for $k\le5$. Correct.
- Window: $\rho\ge6/5$ is S3603; $\rho\le W_5^{1/5}=6^{1/5}$ uses $\rho=\inf_kW_k^{1/k}$. That equality is asserted in S3600 with its justification ($W_{a+b}\le W_aW_b$ by tensoring two identities, then Fekete for $\log W_k$); it is sound, so the step is justified by the cited definition card. Numerics: $6^{1/5}=1.4310$, $\log_2(6/5)=0.2630$, $\log_26/5=0.5170$. Correct.

Remark (Description only, the Statement and proof are fine). The sentence "Compare $\chi(T^{\otimes k})=2,3,4,6,6$ (S0011): the product restriction costs one extra term already at $k=4$ ($W_4=5$) and nothing at $k=5$" is misleading twice. (i) The list $2,3,4,6,6$ is $\chi(T^{\otimes k})$ for $k=2,\dots,6$, and S0011 only covers $k=5,6$ (S0005 gives $k=2,3$, S0010 gives $k=4$). (ii) The product restriction already costs one term at $k=2$ ($W_2=3>2=\chi(T^{\otimes2})$, since $E_2=|00\rangle+i|11\rangle$ and $O_2=|01\rangle+|10\rangle$ are entangled stabilizer states) and at $k=3$ ($W_3=4>3$), not first at $k=4$. The route file, Section 4, has the same "already costs at $k=4$" phrasing.

Verdict: Correct with remark: in the Description replace the comparison sentence by "Compare $\chi(T^{\otimes k})=2,3,4,6$ for $k=2,\dots,5$ (S0005, S0010, S0011): the product restriction costs exactly one extra term at each of $k=2,3,4$ ($W_k=\chi(T^{\otimes k})+1$) and nothing at $k=5$ ($W_5=\chi(T^{\otimes5})=6$)", and in route file Section 4 change "the product restriction already costs at $k=4$" to "the product restriction costs one term at each of $k=2,3,4$".

## S3607 — Correct

Statement. Substitution $\Phi$ of order $j$, cost $c$: $W_{k+j-1}\le cW_k$ for all $k\ge1$, hence $\rho\le c^{1/(j-1)}$ and $c_T\le\log_2(c)/(j-1)$; conversely $c\ge\lceil W_j/2\rceil$.

Steps checked.

- Upper bound. Take $u^{\otimes k}=\sum_wc_ww$ with $W_k$ words and apply $\Phi\otimes\mathrm{id}^{\otimes(k-1)}$. Left side: $\Phi(u)\otimes u^{\otimes(k-1)}=u^{\otimes j}\otimes u^{\otimes(k-1)}=u^{\otimes(k+j-1)}$. Right side: $\sum_wc_w\Phi(w_1)\otimes w_2\otimes\cdots\otimes w_k$; $w_1$ is a scalar multiple of one of the six letters, $\Phi$ is linear, and by the definition of cost (S3606) $\Phi(d)$ lies in the span of at most $c$ product stabilizer states on $j$ qubits, each of which is a length-$j$ word over the six-ray line. Tensoring with $w_2\otimes\cdots\otimes w_k$ gives length-$(k+j-1)$ words. So $u^{\otimes(k+j-1)}$ is in the span of at most $cW_k$ words. Correct.
- Iteration: $W_{1+l(j-1)}\le c^lW_1=2c^l$. Since $\rho=\lim_kW_k^{1/k}$ exists (S3600), the subsequence $k_l=1+l(j-1)$ gives $\rho=\lim_lW_{k_l}^{1/k_l}\le\lim_l(2c^l)^{1/(1+l(j-1))}=c^{1/(j-1)}$. (Equivalently with $\rho=\inf$: $\rho\le(2c^l)^{1/k_l}$ for every $l$, and the right side decreases to $c^{1/(j-1)}$.) Then $c_T\le\log_2\rho\le\log_2(c)/(j-1)$ by S3600. Correct. ($c\ge1$ since $\Phi\ne0$ forces some $\Phi(d)\ne0$.)
- Pair bound. Two distinct letters $d,d'$ span $\mathbb C^2$, so $u=\alpha d+\beta d'$ and $u^{\otimes j}=\Phi(u)=\alpha\Phi(d)+\beta\Phi(d')$, which lies in the span of at most $2c$ words. Hence $W_j\le2c$ and, $c$ being an integer, $c\ge\lceil W_j/2\rceil$. Correct.

Dependencies: S3600, S3606 suffice. No gap.

Verdict: Correct

## S3608 — Correct with remark

Statement. For $2\le j\le9$ every substitution of order $j$ has $c^{1/(j-1)}\ge3^{1/4}$, equality possible only at $j=9$, $c=9$; the first order not excluded is $j=10$, needing $W_{10}=22$ and cost $11$.

Recomputed tables.

(i) Thresholds. $3^{(j-1)/4}$ for $j=2,\dots,9$: $1.316,\ 1.732,\ 2.280,\ 3,\ 3.948,\ 5.196,\ 6.839,\ 9$. Beating QPG means $c<3^{(j-1)/4}$; the largest integer $c$ doing so is $1,\mathbf 1,2,\mathbf 2,3,5,6,8$. The card and route file state $1,\mathbf 2,2,\mathbf 3,3,5,6,8$: the entries at $j=3$ and $j=5$ are wrong. At $j=3$, $c=2$ gives $2^{1/2}=1.414>3^{1/4}$, so cost $2$ does not beat QPG; at $j=5$, $c=3$ gives exactly $3^{1/4}$, a tie, not a beat (the card's own later sentence treats it as a tie, so the list mixes the conventions $c<3^{(j-1)/4}$ and $c\le3^{(j-1)/4}$; under the latter the $j=9$ entry would have to be $9$).

(ii) Pair bound $c\ge\lceil W_j/2\rceil$ (S3607): $W_2,\dots,W_5=3,4,5,6$ (S3604) give $2,2,3,3$; $W_6,\dots,W_9\ge10,12,15,18$ (S3605) give $5,6,8,9$. So $c\ge2,2,3,3,5,6,8,9$ for $j=2,\dots,9$. Matches the card.

(iii) Comparison, done directly against the Statement ($c\ge3^{(j-1)/4}$, i.e. $c\ge\lceil3^{(j-1)/4}\rceil=2,2,3,3,4,6,7,9$): the pair bound meets or exceeds this at every $j$, so $c^{1/(j-1)}\ge3^{1/4}$ holds throughout. Equality $c=3^{(j-1)/4}$ needs $3^{(j-1)/4}\in\mathbb Z$, i.e. $j=5$ ($c=3$) or $j=9$ ($c=9$). At $j=5$ the pair bound allows $c=3$ and S3609 ($c\ge4$) removes it; at $j=9$ the pair bound allows exactly $c=9$ and $9^{1/8}=3^{1/4}$, so the tie is not excluded. Strictness elsewhere by hand: $2>1.316$, $2^{1/2}=1.414$, $3^{1/3}=1.442$, $5^{1/5}=1.380$, $6^{1/6}=1.348$, $8^{1/7}=1.346$, all $>1.316$. So the Statement is true and the two cases named in the card are the only ones.

(iv) $j=10$: beating needs $c<3^{9/4}=11.84$, so $c\le11$; the pair bound gives $c\ge\lceil W_{10}/2\rceil\ge11$ (S3605, $W_{10}\ge22$); so a beating substitution needs $c=11$ and $W_{10}\le22$, i.e. $W_{10}=22$. Correct.

Gap in the proof text as written. With the printed threshold list, order $j=3$ is not settled: "beating needs $c\le2$" and "pair bound $c\ge2$" leave $c=2$ open, yet the proof says "this settles every order except $j=5$ and $j=9$". The conclusion is saved only by the correct threshold ($c\le1$ at $j=3$). The error is arithmetic, the argument is otherwise exactly right, and every ingredient is in `uses` (S3600, S3604, S3605, S3606, S3607, S3609; the QPG value itself is S0006, listed under `related`, which is acceptable since only the number $3^{1/4}$ is used).

Verdict: Correct with remark: in route file Section 5 and in the card Description replace "$c\le2,2,3,3,5,6,8$ for $j=3,\dots,9$ and $c\le1$ for $j=2$" (card: "$c\le1,2,2,3,3,5,6,8$ for $j=2,\dots,9$") by "$c\le1,1,2,2,3,5,6,8$ for $j=2,\dots,9$", and replace "This settles every order except $j=5$ ($c=3$ would tie) and $j=9$" by "The pair bound exceeds this threshold at every $j$, so no order $\le9$ beats QPG; equality $c^{1/(j-1)}=3^{1/4}$ is only possible where $3^{(j-1)/4}$ is an integer, $j=5$ ($c=3$) and $j=9$ ($c=9$), and at $j=5$ the computation S3609 gives $c\ge4$." Optionally add S0006 to `uses`.

## S3614 — Correct

Statement. For any postselected map $\mathcal M$ (Cliffords, tensoring with stabilizer states, Pauli projectors, computational-basis restrictions), all $k\ge0$, $m\ge1$ and every stabilizer state $\sigma$ (possibly on zero qubits): $\mathcal M(F^{\otimes k})$ is not a nonzero multiple of $T^{\otimes m}\otimes\sigma$, and $\mathcal M(T^{\otimes k})$ is not a nonzero multiple of $F^{\otimes m}\otimes\sigma$.

Steps checked.

(a) Clifford $C$: $C|x\rangle=CX^xC^\dagger\,C|0\rangle$. $CX^xC^\dagger$ is in the Pauli group, so as a matrix it has entries in $\{0,\pm1,\pm i\}$ (a phase in $\{\pm1,\pm i\}$ times a tensor product of $I,X,Y,Z$). $C|0\rangle=\lambda\sum_{y\in A}i^{q(y)}|y\rangle$ with one scalar $\lambda$. Hence every column is $\lambda$ times a $\mathbb Z[i]$-vector, with the same $\lambda$, so $C=\lambda M$, $M$ over $\mathbb Z[i]$. Correct.

(b) $(\mathbb 1\pm P)/2$ has entries in $\frac12\mathbb Z[i]\subset\mathbb Q(i)$; a basis restriction is a $0/1$ matrix; $\psi\mapsto\psi\otimes\sigma$ is the matrix $\mathbb 1\otimes\sigma$, a scalar times a $\mathbb Z[i]$-matrix. Products of (scalar $\times$ $\mathbb Q(i)$-matrix) are of the same form. So $\mathcal M=\lambda M$ with $M$ over $\mathbb Q(i)$. Correct. The class matches S0300's list, and the Statement restates it, so it is self-contained.

(c) Field facts. $\zeta_{12}=(\sqrt3+i)/2$, $\sqrt3=\zeta_{12}+\zeta_{12}^{-1}$, $i=\zeta_{12}^3$, so $\mathbb Q(\zeta_{12})=\mathbb Q(i,\sqrt3)$, which contains all entries $(1+\sqrt3)^{a}(1+i)^{b}$ of $F^{\otimes k}$. Entries of $T^{\otimes k}$ are powers of $\omega=\zeta_8$. $\mathbb Q(\zeta_8)\cap\mathbb Q(\zeta_{12})=\mathbb Q(\zeta_{\gcd(8,12)})=\mathbb Q(\zeta_4)=\mathbb Q(i)$. $\omega\notin\mathbb Q(\zeta_{12})$: otherwise $\omega\in\mathbb Q(i)$, but $[\mathbb Q(\omega):\mathbb Q]=4$. $\sqrt3\notin\mathbb Q(\zeta_8)$: $\mathrm{Gal}\cong(\mathbb Z/8)^\times\cong(\mathbb Z/2)^2$ has three index-2 subgroups, quadratic subfields $\mathbb Q(i),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{-2})$, none containing $\sqrt3$ (or: $\sqrt3\in\mathbb Q(\zeta_{12})$, so it would lie in the intersection $\mathbb Q(i)$). Correct.

(d) Ratios. $\mathcal M(F^{\otimes k})=\lambda\cdot(\text{a }\mathbb Q(\zeta_{12})\text{-vector})$, so any ratio of two entries with nonzero denominator lies in $\mathbb Q(\zeta_{12})$. If it equalled $\mu T^{\otimes m}\otimes\sigma$ with $\mu\ne0$, pick $y$ with $\sigma_y\ne0$ (for $\sigma$ on zero qubits, $\sigma$ is a nonzero scalar and $y$ is empty) and $x\in\mathbb F_2^m$ with $x_1=0$; the entries at $(x,y)$ and $(x\oplus e_1,y)$ are $\mu\omega^{|x|}\sigma_y$ and $\mu\omega^{|x|+1}\sigma_y$, ratio $\omega$. Contradiction with (c); $m\ge1$ is exactly what provides the bit to flip. Conversely $\mathcal M(T^{\otimes k})$ has entry ratios in $\mathbb Q(\zeta_8)$, while $\mu F^{\otimes m}\otimes\sigma$ has entries $\mu(1+\sqrt3)^{m-|x|}(1+i)^{|x|}\sigma_y$, and flipping $x_1$ from $0$ to $1$ gives ratio $(1+i)/(1+\sqrt3)$; $1+i\in\mathbb Q(\zeta_8)^\times$ would force $1+\sqrt3\in\mathbb Q(\zeta_8)$. Contradiction. Correct.

(e) Quantifiers. $k=0$: $F^{\otimes0}=T^{\otimes0}=1$, whose entry lies in $\mathbb Q(i)\subset$ both fields, so the same argument applies. $m\ge1$ and arbitrary $\sigma$ (including zero qubits) are handled in (d). If an intermediate projector kills the vector then $\mu=0$, excluded by "nonzero". All cases covered.

Dependencies: S0001, S0300, S3611 suffice. No gap.

Verdict: Correct

## Summary

| card | verdict | action for the coordinator |
|---|---|---|
| S3601 | Correct | set `refereed`, add this file to `referees` |
| S3602 | Correct | set `refereed` |
| S3603 | Correct | set `refereed` |
| S3604 | Correct with remark | fix the Description's comparison sentence (list is $k=2,\dots,5$; cite S0005, S0010, S0011; the product restriction costs one term at each of $k=2,3,4$, not first at $k=4$); same phrase in route file Section 4; then `refereed` |
| S3607 | Correct | set `refereed` |
| S3608 | Correct with remark | correct the threshold list to $c\le1,1,2,2,3,5,6,8$ ($j=2,\dots,9$) in route file Section 5 and the Description, and reword the case split as given above; then `refereed` |
| S3614 | Correct | set `refereed` |

All seven Statements are true and proved by the cited sections; the two remarks concern a Description sentence (S3604) and an arithmetic slip in the printed case table (S3608) whose correction makes the written proof go through as intended.
