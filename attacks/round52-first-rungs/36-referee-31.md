# Referee line 36 (round 52, wave 3): review of line 31

Status: DONE. Every proved claim of line 31 that I checked is correct (S33560–S33564, phase rigidity); HW (S33565) is well-posed. Fixes are wording and scope only; one card (S33710) extends the counting barrier of S33563 from $n=2^m-1$ to all lengths except four per dyadic block. No 2-adic arguments, no computation.

Object: `31-quadratic-third-layer.md`, cards `cards-31/` S33560–S33565. Fix cards (if any) in `cards-36/`, ids S33710–S33739.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave3.md`; line 31 in full; its cards S33560–S33565.
- `cards-15/` S33286, S33292 (IL3), S33300 (RL3); `cards-25/` S33421 (IIL3).
- Ledger: [[S0373]], [[S0408]], [[S0210]], [[S0302]], [[S2605]], [[S3826]]; INDEX searched for lifting identities, twists and Pascal (only S0408, S0210/S4225 and S0373 are related).

Everything below is checked by hand, independently of the author's text, with no computation.

## 1 S33560 (Theorem A, twisted lifting)

Verdict: **Correct.** Novelty: a correct and convenient repackaging of [[S0373]](1)–(3); it is more than [[S0373]](4) in content (it gives the exact increment $\chi(t)-\chi(a)$, not only the case of zero increment), but it needs no idea beyond the restrict-and-lift bookkeeping.

($\ge$) Let $t=\sum_{s\in T}c_ss$, $|T|=\chi(t)$, $s=|0\rangle u_s+|1\rangle v_s$. By [[S0373]](1) the slices are $0$ or (unnormalised) stabilizer states. For $s\in T''$ ($u_s=0$) we have $s=|1\rangle v_s$ with $v_s\ne0$. For $s\in T'$, [[S0373]](2) gives $v_s=0$ or $v_s=\mu_sP_su_s$ with $\mu_s^4=1$; the modulus is $1$ automatically, since $P_s$ is unitary and both slices of a stabilizer state with nonzero slices carry half of its norm (the support splits into two cosets of equal size, amplitudes have equal modulus). Comparing slices: $a=\sum_{T'}c_su_s$ (the family indexed by $T'$ is admissible), and $b-\sum_{T'}c_s\mu_sP_su_s=\sum_{T''}c_sv_s$, of rank $\le|T''|$. So the minimum is $\le|T'|+|T''|=\chi(t)$. Checked.

($\le$) The vectors $|0\rangle u_j+|1\rangle\mu_jP_ju_j$ (including $\mu_j=0$) are stabilizer states by [[S0373]](3), and $|1\rangle w_l=(X\otimes I)(|0\rangle w_l)$ is one too. The sum is $|0\rangle a+|1\rangle b$ identically. Repeated or coinciding states only lower the count. Checked.

The minimum exists: the bracket takes values in $\mathbb Z_{\ge0}$ and the set is nonempty (any decomposition of $a$, all $\mu_j=0$). Both directions also show that the data of every optimal decomposition of $t$ attain the minimum.

Relation to [[S0373]](4). If $\chi(t)=\chi(a)$, any admissible $U$ has $r\ge\chi(a)$ (it decomposes $a$), so a minimiser has $r=\chi(a)$ and defect $0$, which is the "consequently" clause of (4); applying ($\ge$) to an arbitrary $\chi(a)$-term decomposition of $t$ gives $|T'|\ge\chi(a)=|T|$, so $T''=\emptyset$, which is the first clause. So "(4) is the equality case" is accurate. The card title calls it a theorem; "lemma" would match its weight, but that is cosmetic.

## 2 S33561 (Dicke form and equivalences)

Verdict: **Correct.** The identity and all four readings check; two remarks of the Description are heuristic or off by $O(1)$ (below), no fix card needed since the Statement is right.

Identity. With the sliced qubit first, $\delta_{m+1,k}=|0\rangle\delta_{m,k}+|1\rangle\delta_{m,k-1}$ for $1\le k\le m$ (both slices nonzero; $\delta_{m,0}=|0^m\rangle$). [[S33560]] gives $f_k(m+1)=\min_U\big(r+\tau(U)\big)$, the inner minimum over $(\mu,P)$ being $\tau(U)$; subtract $f_k(m)$. Since $r\ge f_k(m)$, $\mathrm{ex}\ge0$. Checked.

Parity restriction ($k$ odd). $\Pi_{\rm odd}=\frac12(I-Z^{\otimes(m+1)})$ fixes $\delta_{m+1,k}$ and sends each stabilizer state to $0$, itself, or a stabilizer state; an optimal $T$ stays optimal (it cannot lose terms). Each surviving $s$ is supported on odd vectors, so $u_s$ is odd-supported, $v_s$ even-supported, and $v_s=\mu_sP_su_s$ forces $|\alpha_s|$ odd. By the remark after Section 1 (the data of an optimal decomposition attain the minimum), the minimum is attained with this parity. Checked. (For $k$ even the same holds with $u_s$ even and $|\alpha_s|$ odd.)

Readings.
- $\tau\le f_{k-1}(m)$ (all $\mu_j=0$), and with [[S0408]]'s $\delta(n,k)=\chi(D^{n-1}_k)+\chi(D^{n-1}_{k-1})-\chi(D^n_k)$: $\delta(m+1,3)=f_2(m)-\min_U(\mathrm{ex}+\tau)=\max_U(f_2(m)-\tau-\mathrm{ex})$. Checked (in S0408's range, $m\ge4$).
- IL3 ([[S33292]]: $f_3(n)\ge f_3(n-1)+\epsilon f_2(n-1)$ for all $n\ge n_0$) is, with $m=n-1$, exactly "$\mathrm{ex}(U)+\tau(U)\ge\epsilon f_2(m)$ for every $U$ and every $m\ge n_0-1$". Same quantifiers, same $\epsilon$. Checked. The $\epsilon m$ form telescopes to $\frac\epsilon2n^2-O(n)$, and [[S0302]] ($\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$) gives $\Omega(M^2)$ for $T^{\otimes M}$. Checked. (IL3 implies the $\epsilon m$ form with $\epsilon/2$, via [[S0311]], $f_2(m)\ge\frac{m-1}2$.)
- IIL3 ([[S33421]]: $f_3(n)\ge\epsilon\sum_{m=2}^{n-1}f_2(m)-C$) versus the Pascal bound $f_3(n)\le f_3(6)+\sum_{m=6}^{n-1}f_2(m)$ (iterate $\delta\ge0$, [[S0408]]; note the referee remark there that $\delta\ge0$ itself is the one-qubit split, i.e. [[S33560]] with $\mu\equiv0$). The two sums differ by the constant $\sum_{m\le5}f_2(m)$, so IIL3 is the same as $f_3(n)\ge\epsilon'\cdot(\text{Pascal upper bound})-C'$. Equivalently, via S0408's telescoping, $\sum_{m=4}^{n-1}\delta(m+1,3)\le(1-\epsilon)\sum_{m<n}f_2(m)+C''$. Correct, and it is a tautology: "optimal up to a constant factor" is defined so as to make it one. That is fine as a reading, not as a result.
- Linear third layer. If $f_3(n)\le\Lambda n$, the increments $\iota(m)=f_3(m+1)-f_3(m)\ge0$ sum over $3\le m\le N-1$ to $\le\Lambda N-1$, so fewer than $N/2$ of them exceed $2\Lambda$, hence more than $N/2-3$ values $m\in[3,N-1]$ have $\iota(m)\le2\Lambda$, and there a $U$ with $\mathrm{ex}\le2\Lambda$, $\tau\le2\Lambda$ exists. "At least half of the $m\le N$" is off by an additive $3$; read "all but $N/2+O(1)$". Cosmetic.

Description, last sentence ("a proof of twist rigidity must use the translations $\alpha_j$"): heuristic, and the route file labels it SKETCH, but the card states it flat. It is also slightly misdirected: the $Z$-parts $z_j$ and the phases $\mu_j$ change the relative phases between twisted terms, which decide cancellation just as much as the $\alpha_j$ do. Recommend: add "(heuristic)" and "the translations $\alpha_j$ and the relative phases" when the card is merged.

## 3 S33563 (odd Hamming terms)

Verdict: **Correct** (Statement: bound, equality case, consequence). The barrier of the Description is **Correct with a scope fix**: it is proved at the lengths $n=2^m-1$ only (see 3.4; I extend it to most other lengths).

### 3.1 Lemma 1.3, checked in general

- $C=\{x:\sum_ix_ig_i=0\}$ has dimension $n-m$ and contains the lines (odd), so $A_H=C\cap O_n$ is the nontrivial coset of $V=C\cap E_n$; $\dim A_H=n-m-1$. Weight $1$ is impossible ($g_i\ne0$), weights $0,2$ are even. $V$ is the even subcode of a distance-3 code, so it has minimum distance $4$, and by Lemma 1.2(i) all labels are distinct and nonzero. (Wording: $V$ *is* the even Hamming subcode, not merely inside it.)
- $e_a+e_b+e_c\in A_H$ iff $g_a+g_b+g_c=0$, which for distinct indices is a line of $PG(m-1,2)$; every pair is on exactly one line, so $t_3=\frac{n(n-1)}6=\frac13\binom n2$.
- Slice $x_i=1$: the weight-3 points through $i$ are $\{i,b,c\}$ with $g_c=g_b+g_i$; $c\ne b$ (as $g_i\ne0$), $c\ne i$ (as $g_b\ne0$), so $b\mapsto c$ is a fixed-point-free involution of $[n]\setminus\{i\}$: a perfect matching with $\frac{n-1}2$ edges. Pair slice $\{i,j\}$: the unique $k$ with $g_k=g_i+g_j$. Balanced: $i$ is on $\frac{n-1}2$ of the $\frac{n(n-1)}6$ lines, so for $n\ge7$ it misses some. $N=B=[n]$.
- Junk: $A_H\setminus\Lambda_3$ sits at odd weights $\ge5$. It contains $\mathbf 1$ ($\sum_ig_i=0$ for $m\ge2$). The finer claim of Section 1.5 that every odd weight in $[5,n-4]$ occurs is the classical weight distribution of Hamming codes, quoted, not load-bearing.

### 3.2 The $n=7$ instance by hand

Label $g_i$ = binary of $i$. Lines ($a\oplus b=c$): $123,145,167,246,257,347,356$. $\sum_{i\le7}g_i=0$, so $\mathbf 1\in C$ and $C$ = $\{0\}\cup$ 7 lines $\cup$ 7 complements of lines $\cup\{\mathbf 1\}$ (16 words, dimension 4). $A_H$ = 7 lines $\cup\{\mathbf 1\}$: 8 points, dimension $3=7-3-1$. Check of affineness: $123+\overline{167}=123+2345=145$, $123+\overline{123}=\mathbf 1$. $V=\{0\}\cup\{\overline L\}$ (the $[7,3,4]$ simplex code), minimum distance $4$. $t_3=7=\frac13\binom72$. Slice $x_1=1$: lines $123,145,167$ give the matching $\{23,45,67\}$ of $\{2,\dots,7\}$, plus the junk point $\mathbf 1$. Pair slice $\{1,2\}$: $e_3$ only (and the junk $\mathbf 1$). Junk: exactly $\{\mathbf 1\}$, $8-7=1=2^{n-m-1}-\frac{n(n-1)}6$, consistent with "odd weights $5..n-4$ (none at $n=7$) and $n$". Every relabelled copy meets every slice $x_J=1$ through $\mathbf 1$. All as claimed.

### 3.3 Proposition 1.3 and Corollary 1.3

Checked line by line. The functional $\varphi$ exists because $\mathbf 1$ is constant on $A_s$, hence in the row space of $H$ (full row rank assumed, as in [[S2605]]); $\varphi(\sigma)=1$ also gives $\sigma\ne0$. Equality in Lemma 1.2(ii) at $K=1$ means every pair $\{a,b\}$ has exactly one third point; $\sigma=\lambda_a$ would force it to be $b$; so $g_i=\lambda_i+\sigma$ are $n$ distinct nonzero vectors with $g_a+g_b=g_c$, and $\{0\}\cup\{g_i\}$ is a subgroup of order $n+1$. For $x$ with $Hx=\sigma$, $|x|$ is odd and $\sum x_ig_i=Hx+|x|\sigma=0$; conversely an odd $x$ with $\sum x_ig_i=0$ has $Hx=|x|\sigma=\sigma$. So $A_s=A_H$. Without the odd-support hypothesis the equality case is larger (the full Hamming code $C$ has the same $t_3$), so the hypothesis is needed and is stated.

The consequence $|T|\ge n-2$ needs only Lemma 1.2(ii) at $K=1$: $\binom n3\le|T|\cdot\frac13\binom n2$ and $3\binom n3/\binom n2=n-2$. The equality analysis: $\Pi_{\rm odd}$ sends a class member to $0$, itself, or a member (new label row $\mathbf 1$; labels $(\lambda_i,1)$ stay distinct and nonzero; $V\cap E_n\subseteq V$), and no term can die at equality; then every term attains the maximum and every triple is covered once. Checked. $n=7$: a large set of $STS(7)$ would be five pairwise disjoint Fano planes on one point set, and at most two exist (Cayley); so the singleton class needs $\ge6$ terms at $n=7$, while $\chi(D^7_3)=3$ ([[S0371]]). Whether a large set of *projective* $STS(2^m-1)$ exists for some $m\ge4$ may be settled in the design literature; I could not check this (no web), and the card correctly says only that equality needs one.

### 3.4 The barrier (Section 1.5, card Description)

The fractional family: weight $(n-2)/n!$ on each relabelling of $\mathbf 1_{A_H}$, total $n-2$. Covering weight of a triple: $(n-2)\cdot t_3/\binom n3=(n-2)\cdot\frac{n(n-1)/6}{n(n-1)(n-2)/6}=1$. Checked. Slices $x_J=1$, $|J|\le3$: every relabelled copy contains $\mathbf 1$, so it meets every slice (simpler than the file's "onto or contains $111$", which is also right: for $m\ge4$ the dual $V^\perp=\text{simplex}+\langle\mathbf 1\rangle$ has minimum weight $2^{m-1}-1>3$; for $m=3$ its weight-3 words are the lines). So every listed constraint with floor $\le n-2$ is met at total weight $n-2$, and the floors used are $\le n-2$: $f_2(n-1)\ge\lfloor\frac{n-1}2\rfloor+1$ ([[S32860]], $n\ge8$), $f_1(n-2)$, $1$, and Jamison's $1+\dim(A_s\cap F_Q)\le1+(n-3)$. **Correct**, for the constraint list as stated (sums of term weights over slices and over target points), and at $n=2^m-1$.

Scope fix (no card; wording for the S33563 Description and Section 1.5). As written, "routes (ii) and (iii) cannot pass $n-2$" is proved only at $n=2^m-1$. A counting proof run at another length is not blocked by the example, and monotonicity in $n$ does not transfer an LP cap from $2^m-1$ down to $n'<2^m-1$. The extension below is my own; it covers most lengths.

**Shortening (PROVED here; card S33710 in `cards-36/`).** Let $n=2^m-1$, $2^{m-1}+4\le n'\le n$, $R\subseteq[n]$ with $|R|=n-n'$. Restrict every relabelled copy to $x_R=0$ and delete $R$. The result is a stabilizer state of the singleton class (direction space $V\cap\{x_R=0\}$, still of minimum distance $\ge4$) on $n'$ qubits, and the family still decomposes the covering of $\binom{[n']}3$ with weight exactly $1$ per triple (target points have $x_R=0$). For $J\subseteq[n']$, $|J|\le3$: the coordinate functionals on $J\cup R$ are independent on $V$ unless a nonzero word of $V^\perp$ lies in $J\cup R$, and $|J\cup R|\le n-n'+3\le2^{m-1}-2<2^{m-1}-1$. So $A_H\to\mathbb F_2^{J\cup R}$ is onto, every shortened copy meets $\{x_J=1\}$, and the LP at length $n'$ has value $\le n-2=2^m-3<2n'$. Hence the counting cap is linear at every length $n'$ outside $\{2^{m-1},\dots,2^{m-1}+3\}$, $m\ge4$ (four lengths per dyadic block, not covered).

The other consequences in 1.5: the layer-2 contrast (a term covers $\le\frac n2K(s)$ weight-2 points, since $e_i+e_k\in A_s$ needs $\lambda(k)=\sigma+\lambda(i)$) is correct; "useful reach maximal" is right at $|J|\le2$ and, at $|J|=3$, maximal within the class (it equals $t_3$). The sentence "routes (ii) and (iii) must charge a term for its junk" is a correct reading of the LP cap with the proved floors, not a theorem about all proofs: an argument that uses the true $f_2(n-1)$ (if it is superlinear, [[S1125]]) escapes it, as the file itself notes.

## 4 S33564 (Jamison junk lemma)

Verdict: **Correct.** Theorem quoted correctly (hyperplane case), application correct.

Jamison's theorem, stated correctly. Jamison (J. Combin. Theory A 22, 1977): the affine space $AG(D,q)$ minus one point cannot be covered by fewer than $D(q-1)$ affine hyperplanes; Brouwer–Schrijver (J. Combin. Theory A 24, 1978) proved the same bound in the dual form (a blocking set for hyperplanes in $AG(D,q)$ has $\ge D(q-1)+1$ points). At $q=2$: covering $\mathbb F_2^D\setminus\{0\}$ by affine hyperplanes avoiding $0$ needs $\ge D$ of them, and $D$ suffice ($\{y_i=1\}$). This is what the lemma uses. (Jamison's general form, as I recall it: covering $AG(D,q)$ minus a point by $k$-flats needs $q^{D-k}-1+k(q-1)$ of them. Not used by line 31 and not needed for my verdicts; I flag it in 7.3 as a possible sharpening, from memory.)

Proof of the $q=2$ case, checked. $P=\prod_{l\le k}(1+\ell_l)$, where the hyperplanes are $\{\ell_l=1\}$ with $\ell_l$ linear (so they avoid $0$). Then $P(0)=1$, and $P(y)=0$ for $y\ne0$ (some $\ell_l(y)=1$). So $P=\delta_0=\prod_i(1+y_i)$ as functions on $\mathbb F_2^D$; the multilinear representation of a Boolean function is unique, reduction $y_i^2\to y_i$ does not raise degree, $\deg\delta_0=D$, so $k\ge D$. In the file $\ell$ is linear ($\ell\in V'^\perp$ with $\ell(q)=1$), as it must be. Checked.

Application, checked. On $S=A_{s_0}\cap F$ (affine, $\ni x_0$, dimension $D$): for $x\in S\setminus\{x_0\}$, $\psi(x)=0$ and $c_{s_0}s_0(x)\ne0$, so some $s\ne s_0$ has $x\in A_s$; no such $s$ contains $x_0$. Each nonempty $A_s\cap S=q+V'$ avoids $x_0$ (translate to $0$), so $q\notin V'$ and a linear $\ell$ with $\ell|_{V'}=0$, $\ell(q)=1$ exists; $A_s\cap S\subseteq\{\ell=1\}$. Distinct terms with the same hyperplane only help. So $\#\{s\ne s_0:A_s\cap S\ne\emptyset\}\ge D$. The hypotheses $c_s\ne0$ and $\psi(x_0)\ne0$ are harmless (the second is automatic: only $s_0$ is nonzero at $x_0$). The statement does not need $\psi|_F$ to vanish off $x_0$ outside $S$; vanishing on $S\setminus\{x_0\}$ suffices. Fine as stated.

Corollary J1. $\delta_{n,3}|_{\{x_Q=1\}}=\delta_{\mathbf 1_Q}$ and likewise on $\{x_Q=1,x_R=0\}$: checked. $A_s\cap F_Q\ni\mathbf 1_Q$ has dimension $\ge d_s-3$, so $|T|\ge1+(d_s-3)$. For $A_H$, $m\ge4$, $Q$ a line: the three coordinate functionals are independent on $V$ because $V^\perp$ has minimum weight $2^{m-1}-1\ge7$ (computed in 3.4), so $\dim(A_H\cap F_Q)=n-m-4$ and $|T|\ge n-m-3$. Checked. At $m=3$ the line $Q$ is itself a word of $V^\perp$, the rank is $2$ and $A_H\cap F_Q=\{\mathbf 1_Q,\mathbf 1\}$ (dimension $1$, one cleaner): the restriction $m\ge4$ is needed and present.

Counterexample for two covering terms: on $\mathbb F_2^2$ (order $00,01,10,11$), $(1,1,1,-1)=CZ|{+}{+}\rangle$ and $(1,-1,-1,1)=|{-}{-}\rangle$ sum to $2\delta_{00}$: two full-support terms, no cleaner. Checked. The remark that a sum over singly covered triples stays linear is correct (each term is counted at most once per triple).

## 5 S33562 (class bounds)

Verdict: **Correct.** One-line calibrations, as the author says.

- Lemma 1.2(i): $e_a+e_b\in\ker H$ iff equal labels, $e_a\in\ker H$ iff zero label. Labels and classes are intrinsic (they depend only on $V_s=\ker H$). Note: the singleton class is $K(s)=1$ *and* $m_0=0$; the card's Description says "$K(s)=1$ (direction space of minimum distance $\ge3$)", which drops $m_0=0$. Bound (c) holds for $K=1$ alone, so nothing breaks; wording only.
- (ii): for a pair $\{i,j\}$ the third points $k\notin\{i,j\}$ satisfy $\lambda(k)=\sigma+\lambda(i)+\lambda(j)$, at most $K(s)$ of them; each triple is counted from its three pairs. No hypothesis on $A\cap(\Lambda_0\cup\Lambda_1)$ is used, and none is needed (e.g. $A=\mathbb F_2^n$: $\binom n3\le\frac{n^2(n-1)}6$). Comparison with [[S3826]]: $(n-s_0)(n+2s_0-1)=n(n-1)+s_0(n+1-2s_0)$, so (ii) equals S3826 at $s_0=0$ and is stronger than it whenever $s_0\le\frac{n+1}2$. Correct as stated.
- (iii) information set: $A_s\to\mathbb F_2^I$ is a bijection and weights do not increase under coordinate projection; (iv) weight-3 points lie in $N(s)$. Both checked; $\sum_{j\le3}\binom dj\le(d+1)^3$, so the remark on $\sum_s(d_s+1)^3$ is right.
- Theorem B: covering (every target point lies in some support, since $\delta_{n,3}\in\operatorname{span}T$) plus the three bounds; (a) first bound is [[S33286]](b) at $k=3$; (b) gives $cn^{3-3\gamma}$; (c) gives $3\binom n3/(K\binom n2)=(n-2)/K$. All checked.

## 6 S33565 (HW), well-posedness

Verdict: **Correct (well-posed)**, with one clarification recommended (no fix card needed).

- The class is nonempty for every $n$ and the class minimum $h(n)$ satisfies $n-2\le h(n)\le\binom n3$: basis states $|x\rangle$ have direction space $\{0\}$, which contains no nonzero vector of weight $\le2$. Convention: if one insists that "minimum distance" is undefined for $\{0\}$, replace $|x\rangle$ by $\frac12(|x\rangle+|y\rangle)+\frac12(|x\rangle-|y\rangle)$ with $|x+y|\ge3$; both are class members (direction space $\{0,x+y\}$). So the two readings change $h(n)$ by a factor $\le2$ and HW does not depend on the convention. Recommended wording when merged: "contains no nonzero vector of weight $\le2$".
- HW is implied by [[S33281]] (which bounds every decomposition), so "the singleton-class case of S33281" is right; it is not known to imply anything about $\chi(D^n_3)$ or $T^{\otimes m}$, as stated.
- Non-triviality: the proved lower bound is $n-2$ ([[S33563]]), and the classes in which superlinearity is easy ([[S33562]](a),(b)) are not contained in HW's (odd Hamming terms have dimension $\approx n$ and full reach). The weak form $h(n)-n\to\infty$ is not decided by anything in the file or the ledger that I found. Note for the coordinator: nobody has an upper bound on $h(n)$ below $\Theta(n^3)$ (a junk-free term has $2^{d_s}\le\sum_{j\le3}\binom{d_s}j$ by Lemma 1.2(iii), so $d_s\le3$ and it covers at most $8$ target points; e.g. the class member on the 2-flat $\{123,145,246,356\}$, directions $2345,1346,1256$; so $o(n^3)$ needs junk-bearing terms with cancellation, and the file has no class construction with $o(n^3)$ terms). So HW might be true for a cheap reason not yet seen; that does not affect well-posedness, but a first test of its interest would be any class decomposition with $o(n^3)$ terms.

## 7 Other claims in the file

### 7.1 Phase rigidity (Section 2, item 4): Correct

On $B\subseteq A_s\cap A_{s'}$ write both amplitudes in normal form $i^{\ell}(-1)^{q}$ ($\ell$ linear $0/1$-valued, $q$ quadratic). The ratio is $\kappa\,i^{\ell'-\ell}(-1)^{q'-q}$, and $i^{-\ell}=i^{\ell}(-1)^{\ell}$, $i^{\ell+\ell'}=i^{\ell\oplus\ell'}(-1)^{\ell\ell'}$, so it is $\kappa\,i^{L}(-1)^{Q}$ with $L$ affine and $\deg Q\le2$ on $B$. The zero set of $cs+c's'$ on $B$ is a level set of the ratio. If $L$ is nonconstant on $B$ the level set lies in $\{L=a\}$ (density $\frac12$); if $L$ is constant it is $\{Q=b\}$, and a nonzero function of degree $\le2$ on $\mathbb F_2^D$ is nonzero on $\ge2^{D-2}$ points (minimum distance of $RM(2,D)$), so density $\le\frac34$. Density $>\frac34$ forces a constant ratio, hence vanishing on all of $B$. Checked (also for $D\le1$, where $>\frac34$ means all of $B$).

### 7.2 Smaller items

- Section 2 item 3, "pair cuts never kill odd Hamming terms": correct if the pair maps are the parity projectors $\frac12(I\pm Z_iZ_j)$ (killing needs $e_i+e_j\in V^\perp$, and $V^\perp$ has minimum weight $\ge3$); I did not check the maps of [[S33287]], so **Unchecked** beyond that reading. The kill probability $2^{-(n-m-1)}$ is a quotation of the line-15 heuristic, not checked.
- Section 2 item 5 (NORM-BASED, $|\langle\delta_{m,3},u\rangle|\le\frac{15}{2\sqrt2}$ via [[S0063]]): **Unchecked**, unused by any claim.
- Novelty. The singleton-class bound $t_3\le\frac13\binom n2$ is in substance [[S3242]](1) (refereed): directions of weight $\ne2$ make the weight-3 points a partial Steiner triple system. S3242 states it for reduced layer hulls with $d_{\min}\ge4$; line 31 should cite it in S33562/S33563. The equality case (odd Hamming halves), the slice and pair-slice structure, the barrier and Lemma J are not in the ledger as far as INDEX and a grep of the cards for Jamison, Brouwer, Hamming code and Steiner show (the hyperplane-covering cards S2804, S2948 are 2-adic, refuted or unrelated). Theorem A: no earlier card states the general identity; [[S0210]]/[[S4225]] are the nearest relatives (the $Z_i$ dichotomy).

### 7.3 A possible sharpening of Lemma J (SKETCH, offered, not a verdict)

Lemma J uses only the hyperplane case. Jamison's general bound (as I recall it; check the citation before relying on it) says $AG(D,2)$ minus a point needs $\ge2^{D-k}-1+k$ flats of dimension $\le k$ (a smaller flat avoiding the point extends to a $k$-flat avoiding it, inside a hyperplane that avoids it). Sanity: $k=D-1$ gives $D$, $k=0$ gives $2^D-1$, $k=1$ gives $2^{D-1}$. Applied as in Lemma J: if a target point is covered only by $s_0$ and every cleaner meets $S=A_{s_0}\cap F$ in dimension $\le D-j$, then there are $\ge2^j-1+D-j$ cleaners. So the cap "$\le n$" of the file holds only when some cleaner meets $S$ in a near-hyperplane; a junk argument for HW could charge exactly those high-intersection cleaners. Not checked further.

## Hand-back

Referee 36 on line 31 (S33560–S33565). All checks by hand; no 2-adic arguments, no numerics.
- **S33560** (twisted lifting identity): **Correct.** Both inequalities check from [[S0373]](1)–(3); it recovers (4) as the zero-increment case and gives the exact increment in general. It is more than (4), but it is a repackaging with no new idea (a "lemma" in weight).
- **S33561** (Pascal step = $\min_U(\mathrm{ex}+\tau)$): **Correct.** IL3 ⇔ twist rigidity holds with the same quantifiers. IIL3 ⇔ "Pascal recursion optimal up to a constant factor" is correct but tautological (the two sums differ by a constant; [[S0408]] telescoping). Parity restriction checked. Wording only: "at least half of the $m\le N$" should be "more than $N/2-3$"; the closing "must use the translations $\alpha_j$" is heuristic, and the $Z$-parts and phases matter too. No card.
- **S33563** (odd Hamming terms): **Correct.** Dimension $n-m-1$, distance-4 direction space, STS of lines, perfect matching in every slice $x_i=1$, one point per pair slice, extremality (needs odd support: the full Hamming code ties), $\ge n-2$ in the class. $n=7$ instance verified by hand: 7 Fano lines plus junk $\{\mathbf 1\}$; no large set of Fano planes exists (Cayley), so the class needs $\ge6$ at $n=7$. Barrier: **Correct with a scope fix**. It is proved only at $n=2^m-1$, and the LP cap does not pass to other lengths by monotonicity. Fix card **S33710**: shortened copies give LP value $2^m-3<2n$ at every $n\in[2^{m-1}+4,2^m-1]$.
- **S33564** (Jamison junk lemma): **Correct.** Jamison 1977 / Brouwer–Schrijver 1978: $AG(D,q)$ minus a point needs $\ge D(q-1)$ affine hyperplanes; at $q=2$ the polynomial proof is right. The application, $|T|\ge d_s-2$, and $n-m-3$ for odd Hamming terms ($m\ge4$; at $m=3$ the line lies in $V^\perp$) all check. So does the two-term counterexample. Remark (SKETCH, from memory): Jamison's $k$-flat bound $2^{D-k}-1+k$ would make cleaners that meet $S$ in low dimension cost exponentially.
- **S33562** (class bounds): **Correct.** Lemma 1.2(ii) equals [[S3826]] at $s_0=0$ and beats it for $s_0\le\frac{n+1}2$. The singleton class is $K=1$ and $m_0=0$ (the card drops $m_0=0$; harmless). Cite [[S3242]](1) in S33562/S33563: the partial-STS bound is already there in substance.
- **S33565** (HW): **well-posed.** The class contains basis states, so $n-2\le h(n)\le\binom n3$, and the convention for $\{0\}$ changes $h$ by a factor of at most 2. Suggested wording: "no nonzero vector of weight $\le2$". Nobody has a class construction with $o(n^3)$ terms.
- Phase rigidity (Section 2.4): **Correct.** Pair-cut remark: Unchecked against S33287's maps. NORM-BASED item 5: Unchecked, unused.
- Fix cards: `cards-36/S33710` only (S33711–S33739 unused). File: `attacks/round52-first-rungs/36-referee-31.md`.
