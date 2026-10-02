# Route 20 (round 21, phase 2): $\gamma(a,b)=\chi(W_a\otimes W_b)$, slope in $b$

Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Pure reasoning; all checks are hand checks written out. Inputs: `03-WxW.md` (Lemmas 2.2, 3.4, 3.5, Fact 3.2, Thm 4.1, Prop 6.2), `14-W5-rank3.md`.

## Plan
1. Normal form; the exact effect of one Pauli kill on $K_{a,b}$ (merge formula) and the freedom Lemma A$^+$ gives (which rows of a merged column can be steered).
2. A counting cap: what slope a chain of single-kill steps can give, as a function of the ambient dimension. For $\gamma(3,b)$ slope 1 is exactly the ceiling, so a proof must be "perfect" (no Bell-type step, up to $O(1)$).
3. The qubit reduction $\gamma(3,b)\ge\chi(\tilde u\otimes W_b)$ with $\tilde u=2\lvert0\rangle+\lvert1\rangle$: the conjecture becomes near-multiplicativity for a qubit times $W_b$.
4. Heavy-factor lemma ($\chi(h)=3\Rightarrow\chi(g_2\otimes h)\ge4$) and the finite list of states whose rank-4 lower bounds would give $\gamma(3,5)\ge5$.
5. Induction scheme for $\gamma(3,b+1)\ge\gamma(3,b)+1$: the column calculus, where it breaks.
6. $a=4,5$ and the $\Omega(ab)$ pattern: why single kills cannot give it; what a group kill must do.
7. Where the $W$ structure of both sides enters (vs Prop 6.2).

**Update (coordinator, mid-route): $\gamma(3,b)=b$ is False.** $\gamma(3,6)\le5$: on $O_A\times O_{B_1}$ ($\lvert A\rvert=\lvert B_1\rvert=3$) the level set $e_2(x_A)+e_2(x_B)=0$ is the 9 edges of $K_{3,3}$ plus the junk point $(1_A,1_{B_1})$ (odd weights are $1$ or $3$, $e_2=\binom w2\equiv0,1$), so $K_{3,3}+\delta_{(1_A,1_{B_1})}=\tfrac12(1+(-1)^{Q})\mathbf 1_{O_A\times O_{B_1}}$ has rank 2. I re-derived this. Two such blocks on $B=B_1\sqcup B_2$ have disjoint supports, and the two junk points form a line (one term). Generally $\gamma(3s,3t)\le2st+\gamma(s,t)$, with fixed point $ab/4$. Consequences for this file:
- Conjecture Q below (§3) is also **False** as stated ($\chi(\tilde u\otimes W_6)\le\gamma(3,6)\le5$). The reduction $\gamma(3,b)\ge\chi(\tilde u\otimes W_b)$ stays valid.
- §2's "perfect chain" statement stays true as bookkeeping, but its target moves. The new target is $\gamma(3,b)\approx\lceil5b/6\rceil$ (upper: $2t+\lceil t/2\rceil$ for $b=3t$, i.e. sieve blocks plus the junk $\delta_{1_A}\otimes W_t$). Against dimension $b+1$, this leaves slack $b/6$.
- Redirected goals: settle $\gamma(3,5)\ge5$ (still open); test $\gamma(3,b)=\lceil5b/6\rceil+O(1)$; and look for lower bounds $\gamma(a,b)\ge ab/4-O(a+b)$, or anything super-additive.

## 1. Normal form and the merge formula

Coordinates: $A=\{e_1,\dots,e_a\}$, $B=\{f_1,\dots,f_b\}$ (qubits), $\psi=W_a\otimes W_b=\sum_{i,j}\delta_{e_i+f_j}$ (edges of $K_{a,b}$). $O_A=\{\lvert x_A\rvert\text{ odd}\}$, $E_A=\{\lvert x_A\rvert\text{ even}\}$, same for $B$. More generally a **weighted $K_{a,b}$** is $\Theta=\sum\beta_{ij}\delta_{e_i+f_j}$, and its **columns** are $\beta_{\cdot j}\in\mathbb C^a$.

**Lemma 1.1 (normal form; Proved).** Every decomposition of a weighted $K_{a,b}$ can be replaced by one with no more terms, all supports inside $O_A\times O_B$, hence all direction spaces $D_l\subseteq E_A\times E_B$. (Restrict every term to the affine subspace $O_A\times O_B$; restrictions of stabilizer vectors to flats are stabilizer or $0$, and $\Theta$ lives there.) In particular no term has a stabilizer whose $X$-part has odd weight on $A$ or on $B$.

**Lemma 1.2 (merge formula; Proved).** Let $s$ be a term, $q=\omega X^vZ^w\in\mathrm{Stab}(s)$ with $v\ne0$ (so $\Pi_{-q}s=0$), and put $\theta(y)=\omega(-1)^{w\cdot(y+v)}$, so $(q\phi)(y)=\theta(y)\phi(y+v)$. Let $H$ be an affine hyperplane of $O_A\times O_B$ with $v\notin\vec H$. Then $\Theta'(y):=2(\Pi_{-q}\Theta)(y)=\Theta(y)-\theta(y)\Theta(y+v)$, $y\in H$, satisfies $\chi(\Theta')\le r-1$.
*Proof.* $\Pi_{-q}\Theta=\sum_{l}\Pi_{-q}X_l$ has $\le r-1$ nonzero terms, and restricting to $H$ keeps stabilizer vectors stabilizer. $\square$

For the shapes of $v$ that matter (take $H=\{x_{f_k}=0\}$ when $f_k\in\mathrm{supp}\,v_B$):
- **(M) $v=(0,f_j+f_k)$:** $\Theta'$ is the weighted $K_{a,b-1}$ on $B\setminus f_k$ with column $j$ replaced by $c=\beta_{\cdot j}-\theta\odot\beta_{\cdot k}$, where $\theta_i=\theta(e_i+f_j)$ and $\theta_i/\theta_{i'}=(-1)^{w_A\cdot(e_i+e_{i'})}$. Hand check: for $y=e_i+f_m\in H$, $y+v$ is an edge iff $m=j$; a non-edge $y\in H$ with $y+v$ an edge would need $y+v=e_i+f_k$, i.e. $y=e_i+f_j$, an edge.
- **(X) $v=(e_1+e_2,f_j+f_k)$:** $\Theta'$ is the weighted $K_{a,b-1}$ on $B\setminus f_k$ whose column $j$ becomes $c_1=\beta_{1j}-\theta\beta_{2k}$, $c_2=\beta_{2j}-\theta'\beta_{1k}$, $c_i=\beta_{ij}$ ($i\ge3$). (Edges $e_1+f_j\leftrightarrow e_2+f_k$ and $e_2+f_j\leftrightarrow e_1+f_k$ are the only identified pairs.)
- **(J) $v=(v_A,v_B)$ with $\lvert v_B\rvert\ge4$:** no two edges are identified; $\Theta'$ is the weighted $K_{a,b-1}$ on $B\setminus f_k$ plus a **junk column** at the $B$-point $u=f_k+v_B$ (odd weight $\ge3$), with entries $-\theta\,\beta_{i'k}$ at $e_{i'}+v_A$ whenever $e_{i'}+v_A\in O_A$ has weight 1 or at a non-edge $A$-point otherwise. Junk cannot be removed by a further restriction that keeps all $f_m$, $m\ne k$: an affine functional constant on $\{f_m\}_{m\ne k}$ (inside $x_{f_k}=0$) is a constant or constant plus $B$-parity, and $u$ has odd weight like the $f_m$.
- **(A) $v=(v_A,0)$:** rows are merged, $\Theta'$ is a weighted $K_{a-1,b}$ (plus junk if $\lvert v_A\rvert\ge4$).

**Lemma 1.3 (steering the merged column; Proved).** In case (M), let $F=\mathrm{supp}\,s=p+D$ and $p_i=e_i+f_k$. The elements of $\mathrm{Stab}(s)$ with $X$-part exactly $v$ are $q\cdot\epsilon_zZ^z$, $z\in D^\perp$, $\epsilon_z=(-1)^{z\cdot p}$. Replacing $q$ by $q\epsilon_zZ^z$ multiplies $\theta_i$ by $(-1)^{z\cdot(p+p_i)}$. Hence the realisable sign-flip patterns are exactly $\{(\lambda(\bar u_i))_{i\le a}\}$, $\lambda$ ranging over linear functionals on $\mathbb F_2^{a+b}/D$, where $\bar u_i$ is the class of $u_i=p+p_i$. In particular:
- **forced row:** if $p_i\in F$ (equivalently $e_i+f_j\in F$), $\theta_i$ cannot be changed, and it equals $s(e_i+f_j)/s(e_i+f_k)$; then $c_i=0$ iff $\beta_{ij}/\beta_{ik}=s(e_i+f_j)/s(e_i+f_k)$, i.e. iff the term reproduces the target's ratio on that row;
- **free rows:** if the $\bar u_i$ of the non-forced rows are linearly independent mod $D$ (and independent of nothing else), every sign pattern on them is realisable, so each such $c_i$ can be made nonzero (of $c_i=\beta_{ij}-\theta_i\beta_{ik}$ and $\beta_{ij}+\theta_i\beta_{ik}$ at most one vanishes, as $\beta_{ik}\ne0$).
*Proof.* $\epsilon Z^z\in\mathrm{Stab}(s)$ iff $z\perp D$ and $\epsilon=(-1)^{z\cdot p}$; it commutes with $X^v$ since $v\in D$. The new phase is $\theta_i(-1)^{z\cdot p}(-1)^{z\cdot p_i}$. $z\cdot(p+p_i)$ depends only on $p+p_i$ mod $D$, and $\{z\mapsto z\cdot u\}_{z\in D^\perp}$ is the full dual of $\mathbb F_2^{a+b}/D$. If $p_i\in F$ then $u_i\in D$ and the flip is trivial; $qs=s$ at $y=e_i+f_j$ reads $s(e_i+f_j)=\theta_is(e_i+f_k)$. $\square$

*Example (the Bell adversary seen through 1.3).* $K_{3,2}=W_3\otimes W_2$ with the terms $\mathbf 1_{\{e_1,e_2\}}\otimes\mathbf 1_{\{f_1,f_2\}}$, $\delta_{e_3}\otimes\mathbf 1_{\{f_1,f_2\}}$. For the second term row 3 is forced with $c_3=0$ and rows 1, 2 are free, so the best kill leaves the column $(2,2,0)/2$, a stabilizer vector: consistent with $\chi=2$. Every kill of every term in the pairing decomposition of $K_{3,b}$ produces a forced zero in the merged column. So Lemma 1.3 never removes zeros on rows the killed term itself covers correctly; it removes them on the other rows.

## 2. Accounting: a proof of $\gamma(3,b)\ge b$ by kills must be perfect

Call a **chain certificate** a sequence of steps, each a Pauli projection certifying one killed term (Lemma A / A$^+$ / 1.2) or a restriction to a hyperplane (certifying the terms known to vanish there), ending at a state $\Theta_{\rm fin}$ whose rank is known. Let $d(\cdot)$ be the dimension of the affine hull of the support.

**Proposition 2.1 (Proved, bookkeeping).** Every step lowers $d$ by at least 1. If a chain from $K_{3,b}$ ($d=b+1$ in normal form) certifies $\kappa$ kills and ends at $\Theta_{\rm fin}$, then the certified bound is $\kappa+\chi(\Theta_{\rm fin})\le(b+1-d_{\rm fin}-w)+\chi(\Theta_{\rm fin})$, where $w$ is the number of dimension units lost without a certified kill. If $\Theta_{\rm fin}$ satisfies $\chi\le d-1$ (true for $K_{3,b'}$ if the conjecture holds, $d=b'+1$; true for $K_{3,3}$, $K_{3,4}$), the bound is $\le b-w$.
*Proof.* A projection by $q$ with $X$-part $v$ passes to the quotient by $v$, and the image of the support hull has dimension $\le d-1$; a restriction to a hyperplane not containing the hull lowers $d$ by 1, and one containing it is vacuous. $\square$

**Consequences.**
- A chain proof of $\gamma(3,b)\ge b$ (or of $\gamma(3,b+1)\ge\gamma(3,b)+1$ by descent to $K_{3,b'}$) must have $w=0$: **every** dimension lost must be paid by a kill. The Bell step $\Pi_{-X_{f_j}X_{f_k}}$, which leaves $W_3\otimes\Psi^-\otimes W_{b-2}$ of dimension $b-1=d-2$, wastes one unit; a kill of type (M) whose merged column is $0$ is exactly this. Also restriction $x_{f_j}=0$ wastes a unit unless some term is supported in $x_{f_j}=1$.
- So the target is sharp in a strong sense: slope 1 for $\gamma(3,b)$ equals the dimension slope, and **no** step of the proof may be a Bell step. The only perfect moves available in §1 are: (M) with merged column $c\ne0$ and $\chi(\Theta')\ge b-1$; (X) likewise (row 3 of the merged column is automatically nonzero, $c_3=\beta_{3j}$); (J) if the junk column does not lower the rank; restrictions that kill a term.
- For $a\ge4$ the same bookkeeping gives: chain certificates with one kill per step prove at most $d+O(1)=a+b+O(1)$. Hence **$\gamma(5,b)\ge cb$ with $c>1$ cannot be proved by single-kill chains**; see §6 for what a group kill must achieve.

## 3. The qubit reduction: $\gamma(3,b)\ge\chi(\tilde u\otimes W_b)$

**Lemma 3.1 (Proved).** $\Pi_{+X_1X_2}W_3=(\lvert10\rangle+\lvert01\rangle)\lvert0\rangle+\tfrac12(\lvert00\rangle+\lvert11\rangle)\lvert1\rangle=\sqrt2\,\Psi^+\lvert0\rangle+\tfrac1{\sqrt2}\Phi^+\lvert1\rangle$. The Clifford $H_1\mathrm{CNOT}_{12}$ maps $\Phi^+\mapsto\lvert00\rangle$, $\Psi^+\mapsto\lvert01\rangle$, so the state becomes $\lvert0\rangle\otimes(\sqrt2\lvert10\rangle+\tfrac1{\sqrt2}\lvert01\rangle)$, and $\mathrm{CNOT}_{23}$, $X_3$ turn the last factor into $(\tfrac1{\sqrt2}\lvert0\rangle+\sqrt2\lvert1\rangle)\lvert0\rangle$. Hence
$$\gamma(3,b)=\chi(W_3\otimes W_b)\ \ge\ \chi(\Pi_{+X_1X_2}W_3\otimes W_b)=\chi(\tilde u\otimes W_b),\qquad\tilde u=2\lvert0\rangle+\lvert1\rangle .$$
Likewise $\gamma(a,b)\ge\chi(\tilde W_{a-1}\otimes W_b)$ with $\tilde W_{a-1}=2\delta_{0}\oplus W_{a-2}$ (a $W_{a-1}$ with one vertex of weight 2): $\Pi_{+X_1X_2}W_a=\sqrt2\Psi^+\lvert0^{a-2}\rangle+\tfrac1{\sqrt2}\Phi^+W_{a-2}$.

**Upper bounds.** $\chi(\tilde u\otimes W_b)\le\min(\gamma(3,b),2\lceil b/2\rceil)$, and it is subadditive over a splitting $W_b=W_{b_1}\oplus W_{b_2}$, with $\chi(\tilde u\otimes W_2)=2$ and $\chi(\tilde u\otimes W_3)\le\gamma(3,3)=3$. So $\chi(\tilde u\otimes W_b)\le b$.

**Reformulation.** Conjecture 6.3 of `03` ($\gamma(3,b)=b$) would follow from
> **Conjecture Q (False for $b=6$; see Update).** $\chi(\tilde u\otimes W_b)\ge b$ for $\tilde u=2\lvert0\rangle+\lvert1\rangle$ (equivalently $\chi(\tilde u\otimes W_b)=b$).

For even $b$ this says $\chi(\tilde u\otimes W_b)=\chi(\tilde u)\chi(W_b)$: **multiplicativity for one non-stabilizer qubit times $W_b$**; for odd $b$ it is multiplicativity up to the one-unit saving of the $W_3$ block. Conjecture Q is a strictly simpler object than $\gamma(3,b)$ (one fewer qubit, a product with a single qubit), and it is where the slope question lives.

**Caveat (barrier, Proved as in `03` Prop 6.2).** Conjecture Q cannot be proved by a statement that holds for all $w$: $\chi(\tilde u\otimes w)\ge(1+\epsilon)\chi(w)$ for all $w$ would give $\chi(\tilde u^{\otimes n})\ge(1+\epsilon)^{n-1}$, an exponential lower bound for a product magic state (the best known lower bounds for such products are polynomial, the best upper bounds exponential with base $<2$). Any proof must use that the second factor is $W_b$.

**What is easy.** Only additive bounds, $\chi(\tilde u\otimes W_b)\ge\lceil b/2\rceil+O(1)$, by the same Lemma-A chains as for $W_b$ (the Bell step $\tilde u\otimes W_b\to\tilde u\otimes\Psi^-\otimes W_{b-2}$ is available exactly when a term carries $+X_{f_j}X_{f_k}$). By §2, Conjecture Q has no slack either: $\tilde u\otimes W_b$ has $d=b$ in normal form and target $b$.

## 4. Heavy-factor lemma and consequences for $\gamma(3,5)$

Reduced form (`03` §1): $\gamma(3,b)=\chi(g_2\otimes g_{b-1})$, $A$ = 2 qubits, $g_2=\mathbf 1_{\{00,10,01\}}$.

**Lemma 4.1 (heavy factor; Proved).** Let $h$ be a vector on $n_B\ge3$ qubits with $\chi(h)=3$ which is not a $+1$ eigenvector of any signed Pauli $\ne I$. Then $\chi(g_2\otimes h)\ge4$.
*Proof.* Suppose $g_2\otimes h=X_1+X_2+X_3$.
(i) *No term has an $A$-local stabilizer.* If $+P\in\mathrm{Stab}(X_l)$ with $P$ an $A$-Pauli, then $(\Pi_{-P}g_2)\otimes h=\sum_{l'\ne l}\Pi_{-P}X_{l'}$. Since no Pauli fixes $g_2$ (`03` Fact 1.3), $\Pi_{-P}g_2\ne0$; contracting $A$ with a basis functional $\langle x\rvert$ not killing it gives $c\,h$ ($c\ne0$) as a sum of $\le2$ stabilizer vectors, contradicting $\chi(h)=3$.
(ii) So every term has Schmidt exponent $k=2$ across $A|B$, and its $B$-local stabilizer subgroup has rank $n_B-2\ge1$. Pick $+Q\in\mathrm{Stab}(X_l)$ $B$-local, $Q\ne I$. Then $g_2\otimes w=\sum_{l'\ne l}\Pi_{-Q}X_{l'}$ with $w=\Pi_{-Q}h\ne0$ by hypothesis. If $w$ is not a stabilizer state this contradicts `03` Lemma 3.4. If it is, `03` Lemma 3.5 makes both surviving terms products (Schmidt exponent 0; both are nonzero because $g_2\otimes w$ is not a stabilizer state), while `03` Fact 3.2 gives exponent $\ge k-1=1$. $\square$

This is the argument of `03` Thm 4.1, Steps 2–3, with Step 1 (the frame analysis) made unnecessary by $\chi(h)=3$. It gives nothing new for $h=g_4$ ($\gamma(3,5)\ge4$ is already known), but it applies to weighted $W_4$'s.

**Lemma 4.2 (weighted $g_3$; Proved).** Let $S\subset\mathbb F_2^3$ be 4 affinely independent points and $\tilde g=\sum_{s\in S}\beta_s\delta_s$ with all $\beta_s\ne0$ and **exactly one modulus $\lvert\beta_{s^\ast}\rvert$ different from the other three**. Then $\chi(\tilde g)=3$, and no signed Pauli $\ne I$ fixes $\tilde g$.
*Proof.* Upper bound: $\beta_{s^\ast}\delta_{s^\ast}$ plus a rank-2 vector on the other three points (it is $\le3$ in any case). Lower bound: rerun the case analysis of `03` Lemma 2.2 for $\tilde g=X+Y$, supports $A,B$, $\lvert A\rvert\ge\lvert B\rvert$; points off $S$ in one support lie in the other.
- $A\cap B=\emptyset$: two lines partitioning $S$, each of constant modulus; the line through $s^\ast$ has two different moduli. ✗
- $A=B=\mathbb F_2^3$: $X(1+\rho)=\tilde g$, $\rho=-1$ off $S$, $\lvert X\rvert\equiv m$, and $\lvert1+\rho\rvert\in\{\sqrt2,2\}$ on $S$. So the moduli ratio is $\sqrt2^{\pm1}$. With $f=-\rho$ ($f=1$ off $S$) the plane test of `03` gives, in coordinates $S=\{0,e_1,e_2,e_3\}$, $f(0)=f(e_1)f(e_2)f(e_3)=f(e_1)/(f(e_2)f(e_3))$. Ratio $\sqrt2$: $f(s^\ast)=-1$ and $f=\pm i$ at the other three points. If $s^\ast=0$ the product of three $\pm i$ is $\pm i\ne-1$; if $s^\ast=e_1$, $f(0)=-f(e_2)f(e_3)\in\{\pm1\}$ but $f(0)=\pm i$. Ratio $1/\sqrt2$: $f(s^\ast)=\pm i$, $f=-1$ at the others; $s^\ast=0$ gives $\pm i=-1$, $s^\ast=e_1$ gives $f(0)=f(e_1)f(e_2)f(e_3)=\pm i$, but $f(0)=-1$. ✗
- $A$ the whole space, $B\ne A$: $B\supseteq R=\mathbb F_2^3\setminus S$, which is not a plane, so $B=A$. ✗ Hence $\lvert A\rvert\le4$.
- $A$ a plane: if $\lvert A\cap S\rvert\le1$ then $B\supseteq A$; if $2$, the two planes through the line $A\setminus S$ would make $S$ a plane; both are support arguments as in `03`. If $\lvert A\cap S\rvert=3$, $A=T\cup\{p\}$; $B$ must contain $q=S\setminus T$ and $p$ (as $X(p)\ne0=\tilde g(p)$), and $B\subseteq\{q,p\}\cup T$ is a line or plane; no plane through $q$ lies in $\{q,p\}\cup T$ ($\{q,p,t,t'\}$ is a plane iff $p=q+t+t'$, but $p=t_1+t_2+t_3$), so $B=\{p,q\}$. Then $\lvert\beta\rvert=\lvert X\rvert$ on $T$ and $\lvert\beta_q\rvert=\lvert Y(q)\rvert=\lvert Y(p)\rvert=\lvert X(p)\rvert$: all four moduli equal. ✗
- $\lvert A\rvert\le2$: two lines meeting cannot cover 4 points. ✗

No Pauli fixes $\tilde g$: the support $S$ is invariant under no translation (a translation by $v\ne0$ would pair up $S$, forcing $S$ to be a union of two parallel lines, i.e. a plane), and $(-1)^{w\cdot s}\omega=1$ on an affinely spanning $S$ forces $w=0$, $\omega=1$. $\square$

**Corollary 4.3 (Proved).** $\chi(W_3\otimes\tilde W_4)\ge4$ whenever $\tilde W_4$ is a $W_4$ with nonzero weights, exactly one of different modulus; in particular for the weight patterns $(1,1,1,2)$ and $(1,1,1,1\pm i)$. (Lemma 4.1 with $h=\tilde g_3$ from Lemma 4.2, transported by the reduction Clifford of `03` §1, which carries weights.) Easy upper bounds: 6 in general; 5 for weight $2$ ($K_{3,2}$ pairing plus $\chi(W_3\otimes(\delta+2\delta'))=\chi(W_3\otimes\tilde u)\le3$ by Lemma 3.1 at $b=3$).

**Corollary 4.4 (Proved).** In a 4-term decomposition of $K_{3,5}$ (normal form) no term has a stabilizer $q$ with $X$-part $(0,f_j+f_k)$ and **$A$-uniform phase** $\theta_1=\theta_2=\theta_3\ne1$ in Lemma 1.2 (M). Equivalently: if a term has an (M)-direction $f_j+f_k$ in $D$, then either every admissible $q$ (Lemma 1.3) has $\theta$ non-uniform, or $\theta\equiv1$ (the Bell case).
*Proof.* A uniform $\theta\ne1$ gives $\Theta'=K_{3,3}\oplus(1-\theta)(1,1,1)$ on the columns $B\setminus f_k$, i.e. $W_3\otimes\tilde W_4$ with pattern $(1,1,1,1-\theta)$, $\lvert1-\theta\rvert\in\{2,\sqrt2\}$, and $\chi(\Theta')\le3$ contradicts Cor. 4.3. $\square$

### 4.2 The $B$-side projections of $g_4$

Reduced $B$: $g_4=\mathbf 1_S$, $S=\{s_1,\dots,s_5\}\subset\mathbb F_2^4$ affinely independent, barycentric labels as in `14` (points $\leftrightarrow$ odd $\Lambda\subseteq[5]$, directions $\leftrightarrow$ even subsets; $H_q=\{q\notin\Lambda\}$, $V_q=\{q\in\Lambda\}$). For a signed $B$-Pauli $Q=\omega X^vZ^w\ne I$, $w_Q:=\Pi_{-Q}g_4\ne0$ (no Pauli fixes $g_4$), and up to a Clifford it is a vector on 3 qubits of one of the following kinds (hand computation with Lemma 1.2 on a transversal):
- **(Z$_k$)** $v=0$: the restriction of $\mathbf 1_S$ to the kill side of an affine hyperplane, containing $k\in\{1,2,3,4\}$ points of $S$: $\cong g_3$ ($k=4$), $g_2$ ($k=3$), a stabilizer state ($k\le2$).
- **(P$_\theta$)** $v=s_a+s_b$ (a pair): three unit-weight points and the merged point with weight $1-\theta$, $\theta\in\{\pm1,\pm i\}$. $\theta=1$: $\cong g_2$ (unit phases on 3 affinely independent points are removed by a diagonal Clifford $i^{\ell}$, $\ell$ affine). $\theta\ne1$: $\cong\tilde g_3$ of Lemma 4.2 (one modulus $2$ or $\sqrt2$).
- **(4)** $v$ a quadruple $s_a+s_b+s_c+s_d$: five unit-weight points in $\mathbb F_2^3$, the images of $s_a,\dots,s_d$ coplanar (plane $\Pi$), the fifth point $p\notin\Pi$. Either $\chi(w_Q)=3$, or the four weights on $\Pi$ form a stabilizer function $\phi$, and then $w_Q=\phi+\omega\delta_p$ **with this as its unique rank-2 decomposition**.

*Proof of the uniqueness in (4).* Let $w=X+Y$. Common full support: the zero set of $1+\rho$ would have the 3 points of $\mathbb F_2^3\setminus(\Pi\cup p)$, odd, but quadric level sets in $\mathbb F_2^3$ are even. One full support $A=\mathbb F_2^3$, $B\ne A$: $B$ contains the 3 zeros, so $B$ is the coset $p+\vec\Pi$ and $\lvert X(p)\rvert=\lvert\omega-Y(p)\rvert=1$ with $X(p),Y(p),\omega$ in one $\{\pm1,\pm i\}$-orbit up to a common factor: impossible, as $\lvert u+u'\rvert\in\{0,\sqrt2,2\}$ for such units. Two planes meeting in a line $\{x,y\}$: the two outside pairs are parallel, so they are the four points of $\Pi$ and $p=y$ lies in both planes: then $w(p)=X(p)+Y(p)$ is again a sum of two such units, modulus $\ne1$. Line plus plane: the same sum-of-units obstruction at the common point. What remains is plane $\Pi$ plus point $p$. $\square$

### 4.3 A qubit times $W_5$, and the kill lemmas for a 4-term $K_{3,5}$

**Lemma 4.5 (Proved).** For every non-stabilizer qubit $\tilde u$: (a) $\chi(\tilde u\otimes g_2)\ge3$; (b) $\chi(\tilde u\otimes(\phi+\omega\delta_p))\ge3$ for the vectors of type (4) with rank 2; (c) $\chi(\tilde u\otimes g_4)\ge4$.
*Proof.* Apply a one-qubit Clifford so that $\lvert\tilde u_0\rvert\ne\lvert\tilde u_1\rvert$ (some Bloch coordinate is nonzero, and Cliffords permute the axes).
(a) If $\tilde u\otimes g_2=X_1+X_2$, both qubit slices $\tilde u_tg_2$ need both terms, so each term has two nonzero slices, Pauli-related and of equal norm. Dividing by $\tilde u_t$ gives two of the six decompositions of $g_2$ (`03` Lemma 2.3), whose member-norm multisets are $\{1,\sqrt2\}$, $\{1,1\}$, $\{2,1\}$. Equal slice norms force the multisets to be proportional with factor $\lvert\tilde u_1/\tilde u_0\rvert\ne1$, which never happens.
(b) Same, using the uniqueness in (4): the plane members of the two rows are Pauli partners (equal support size) with norms $2\lvert\tilde u_0\rvert\ne2\lvert\tilde u_1\rvert$.
(c) Let $\tilde u\otimes g_4=X_1+X_2+X_3$. A term with a qubit-local stabilizer $+P$ is killed by $\Pi_{-P}$; since $\Pi_{-P}\tilde u\ne0$, contracting the qubit leaves $c\,g_4$ as a sum of $\le2$ stabilizer vectors. ✗ So every term has Schmidt rank 2 across qubit$|B$, and its $B$-local group $G$ has rank $4-1=3$. For $+Q\in G\setminus I$, $\tilde u\otimes w_Q$ is a sum of $\le2$ stabilizer vectors. By (a), (b), `03` Lemma 3.3 ($\chi(\tilde u\otimes g_3)\ge3$) and $\chi(\tilde u\otimes w)\ge\chi(w)$, this is impossible for types (Z$_4$), (Z$_3$), (P$_\theta$), (4). So all 7 nontrivial elements of $G$ are of type (Z$_k$), $k\le2$. Then $G$ is the full group of $Z$-type stabilizers of a line $\ell=\pi_B(\mathrm{supp})$ with direction $d\leftrightarrow D$. The side of each functional containing $\ell$ must hold $\ge3$ points of $S$. But:
- $\lvert D\rvert=2$, $D=\{a,b\}$: for $q\notin D$, $[q\in\Lambda]$ is constant on $\ell$, so $\ell\subseteq H_q$ (the side $V_q$ holds one point). Hence the labels on $\ell$ lie in $D$, so $\ell=\{s_a,s_b\}$, and the functional $\lvert\Lambda\cap\{a,b\}\rvert$ has only $s_a,s_b$ on $\ell$'s side. ✗
- $\lvert D\rvert=4$, $D=[5]\setminus e$: likewise $\ell\subseteq H_e$, so $\ell=\{s_a,\ bcd\}$ with $D=\{a,b,c,d\}$, and $\lvert\Lambda\cap\{a,b\}\rvert$ is constant ($=1$) on $\ell$ with only $s_a,s_b$ on that side. ✗ $\square$

**Lemma 4.6 (Proved).** $\chi(g_2\otimes w)\ge4$ for $w=\phi+\omega\delta_p$ of type (4). *Proof.* `03` Thm 4.1's proof uses exactly these properties of its second factor $g_3$: (i) 3 qubits, rank 2; (ii) rigidity (Cor 2.5) and no Pauli-related members (Cor 2.4(b)); (iii) $\chi(\tilde u\otimes\cdot)\ge3$ for non-stabilizer qubits; (iv) no Pauli fixes it. For $w$: (ii) holds because the decomposition is unique with members of support sizes 4 and 1; case (d) of Step 1 runs as for type L (a plane member forces its Pauli partners to be plane members); (iii) is Lemma 4.5(b); (iv) holds because the support has odd size 5 and spans. $\square$

**Theorem 4.7 (structure of a hypothetical 4-term decomposition of $g_2\otimes g_4$; Proved).** Suppose $g_2\otimes g_4=\sum_{l\le4}X_l$ and let $k_l$ be the Schmidt exponent across $A|B$.
0. *(C1)* Every support meets $\mathbb F_2^2\times H_q$ for each $q\in S$: the restriction there is $g_2\otimes g_3$, of rank $\gamma(3,4)=4$. So no term is a basis state, and the $B$-labels on each support have empty intersection.
1. *($A$-side kills are cheap.)* If $k_l\le1$, every $+P$ in the $A$-local group of $X_l$ is **cheap**: $\Pi_{-P}g_2$ is a stabilizer vector. From the frame coefficients of `03` §3 (ZZ: $1,1,1$; Bell: $\tfrac1{\sqrt2},\tfrac1{\sqrt2},\sqrt2$; ZX, XZ: $\sqrt2,\tfrac1{\sqrt2},\tfrac1{\sqrt2}$), and Fact 3.1 for $\mathcal Y$, the cheap signed Paulis are the 12 elements $\pm Z_1,\pm Z_2,\pm Z_1Z_2,+X_1X_2,+Y_1Y_2,+X_1,+X_2,+X_1Z_2,+Z_1X_2$.
   *Proof.* Otherwise $\Pi_{-P}g_2\cong\lvert0\rangle\otimes\tilde u$ with $\tilde u$ a non-stabilizer qubit, and $\tilde u\otimes g_4$ would have $\le3$ terms, contradicting Lemma 4.5(c).
2. *(Products.)* If $k_l=0$ then $X_l=\alpha\otimes\beta$ with $\alpha$ one of the 9 states all of whose stabilizers are cheap: $\lvert00\rangle,\lvert10\rangle,\lvert01\rangle,\lvert11\rangle,\lvert0+\rangle,\lvert+0\rangle,\lvert{+}{+}\rangle,\Psi^+,\sigma$. Moreover $\beta\in\{\mathbf 1_{\{s_a,s_b\}}\}\cup\{\mathbf 1_{P_{abc}},\sigma_{P_{abc}}\}$, where $P_{abc}=\mathrm{aff}(s_a,s_b,s_c)$ and the values at $s_a,s_b,s_c$ are equal.
   *Proof of the $\beta$ part.* Every element of $\mathrm{Stab}(\beta)$ is $B$-local and must be of a harmless type (item 3). So the direction space of $\mathrm{supp}\,\beta$ contains no quadruple and only pairs with $\theta=1$; pairs close under addition only inside a triangle $\{ab,ac,bc\}$, so $\dim\le2$. Then (C1) forces the labels on $\mathrm{supp}\,\beta$ to have empty intersection, which leaves the line $\{s_a,s_b\}$ or the plane $P_{abc}$. The condition $\theta=1$ is a forced-row condition (Lemma 1.3), which gives $\beta(s_a)=\beta(s_b)$ (and $=\beta(s_c)$). Points are excluded by (C1).
3. *($B$-side kills are harmless.)* For every $l$ and every nontrivial $+Q$ in the $B$-local group, $w_Q$ is of type (Z$_k$) with $k\le3$ or (P$_1$). *Proof.* Otherwise $g_2\otimes w_Q$ has $\le3$ terms, but it has rank $\ge4$: (Z$_4$) by $\gamma(3,4)=4$; (P$_{\theta\ne1}$) by Cor. 4.3/Lemma 4.1; (4) with $\chi(w_Q)=3$ by Lemma 4.1 (no Pauli fixes $w_Q$: odd spanning support); (4) with $\chi(w_Q)=2$ by Lemma 4.6.
4. *(Kill-disjointness.)* For every stabilizer functional $\eta$ on $A$ with $\eta(g_2)\ne0$, at most one term has $\eta_A(X_l)=0$ (the others must still give $g_4$, rank 3). A term with $+P$ in its $A$-local group is killed by every $\eta$ in the $-1$ eigenspace $E^-_P$. Hence two distinct terms never share an $A$-local $+P$ ($E^-_P$ contains $\Pi_{-P}g_2\ne0$, cheap by item 1). If $+P$, $+P'$ from different terms commute and $P'\ne\pm P$, their joint $(-1,-1)$ eigenstate must be one of the four stabilizer states orthogonal to $g_2$: $\lvert11\rangle,\lvert0-\rangle,\lvert-0\rangle,\Psi^-$.
5. *(At most three products.)* Each of the 9 states in item 2 is orthogonal to one of $\eta_1=\langle10\rvert$, $\eta_2=\langle{+}1\rvert$, $\eta_3=\langle{+}{-}\rvert$ (hand check: $\lvert00\rangle,\lvert01\rangle,\lvert11\rangle,\lvert0+\rangle\perp\eta_1$; $\lvert10\rangle,\lvert+0\rangle,\sigma\perp\eta_2$; $\lvert{+}{+}\rangle,\Psi^+\perp\eta_3$), and $\eta_j(g_2)=1,\tfrac1{\sqrt2},\tfrac12\ne0$. By item 4 each $\eta_j$ kills at most one term, so at most 3 of the 4 terms are products. **In particular $\gamma_{\rm prod}(3,5)=5$** (every term a product across $A|B$).

**What is left for $\gamma(3,5)\ge5$ (precise).** Item 5 applies to all six $S_3$-images of the triple $(\eta_1,\eta_2,\eta_3)$ (the affine permutations of $\{00,10,01\}$ fix $g_2$). The images are $\{\langle10\rvert,\langle{+}1\rvert,\langle{+}{-}\rvert\}$, $\{\langle01\rvert,\langle1{+}\rvert,\langle{-}{+}\rvert\}$, $\{\langle00\rvert,\langle{+}1\rvert,\langle{+}{-}\rvert\}$, $\{\langle10\rvert,\Phi^+,\langle{-}{-}\rvert\}$, $\{\langle01\rvert,\Phi^+,\langle{-}{-}\rvert\}$, $\{\langle00\rvert,\langle1{+}\rvert,\langle{-}{+}\rvert\}$. Each must leave a surviving term. A $k=1$ term with $A$-local $+P$ survives a triple iff no functional of the triple lies in $E^-_P$ (equivalently $-P\notin\mathrm{Stab}(\eta)$). Hand tabulation gives these survivor sets:
- $N_1=\{-Z_1,-Z_1Z_2,Y_1Y_2,X_1,Z_1X_2\}$
- $N_2=\{-Z_2,-Z_1Z_2,Y_1Y_2,X_2,X_1Z_2\}$
- $N_3=\{+Z_1,+Z_1Z_2,Y_1Y_2,X_1,Z_1X_2\}$
- $N_4=\{-Z_1,+Z_2,X_1X_2,X_1Z_2,Z_1X_2\}$
- $N_5=\{+Z_1,-Z_2,X_1X_2,X_1Z_2,Z_1X_2\}$
- $N_6=\{+Z_2,+Z_1Z_2,Y_1Y_2,X_2,X_1Z_2\}$

Products survive none. So a 4-term decomposition needs **a term with $k=2$**, or $k=1$ terms whose $P$'s hit all six $N_i$ and are pairwise compatible in the sense of item 4. Example: $\{+X_1X_2,+Y_1Y_2\}$, whose joint $(-1,-1)$ state is $\Psi^-\perp g_2$, so it is compatible. The pair $\{Z_1X_2,X_1Z_2\}$ hits all six but is incompatible: its joint state $(1,-1,-1,-1)$ has overlap $-1$ with $g_2$. The residual cases are therefore:
- (R1) at least one maximally entangled term ($k=2$), each of whose three $B$-local stabilizers is of type (Z$_{\le3}$) or (P$_1$);
- (R2) $k\le1$ only, containing $k=1$ terms such as the Bell-frame pair $+X_1X_2$, $+Y_1Y_2$.

Neither is excluded here. **Status: $\gamma(3,5)\ge5$ is Proved in the product class and reduced to (R1), (R2) in general.**

## 5. The product class: a super-additive bound for $\gamma(3,b)$

The coordinator's construction ($\gamma(3,6)\le5$), the $\gamma(3,3)$ identity and the recursion $\gamma(3s,3t)\le2st+\gamma(s,t)$ are all **product-class** decompositions. The sieve terms are $\tfrac12\mathbf 1_{O_A}\otimes\mathbf 1_{O_{B_i}}$ and $\tfrac12(-1)^{e_2}\mathbf 1_{O_A}\otimes(-1)^{e_2}\mathbf 1_{O_{B_i}}$, since $(-1)^{e_2(x_A)+e_2(x_B)}$ factorises, and the junk is $W_s\otimes W_t$. So every known optimal or record decomposition of $W_a\otimes W_b$ is a sum of products $\alpha\otimes\beta$ across $A|B$. Write $\gamma_{\rm prod}$ for the minimum over such decompositions.

**Theorem 5.1 (Proved).** $\gamma_{\rm prod}(3,b)\ge\tfrac{14}{11}\lceil b/2\rceil$, so $\gamma_{\rm prod}(3,b)\ge\tfrac7{11}b$. The slope $7/11$ exceeds $1/2$.
*Proof.* Reduced form $g_2\otimes h$, $h=g_{b-1}$, $m=\chi(h)=\lceil b/2\rceil$. Group the terms by the ray of their $A$-factor: $g_2\otimes h=\sum_\alpha\alpha\otimes B_\alpha$, so $r\ge\sum_\alpha\chi(B_\alpha)=:\sum_\alpha x_\alpha$. For any functional $\eta$ on $A$ with $\eta(g_2)\ne0$, $\eta(g_2)h=\sum_{\alpha:\eta(\alpha)\ne0}\eta(\alpha)B_\alpha$, so $\sum_{\alpha\not\perp\eta}x_\alpha\ge m$. Average over $\eta$ uniform in the set $U$ of the 56 two-qubit stabilizer states not orthogonal to $g_2$ (60 minus $\lvert11\rangle,\lvert0-\rangle,\lvert-0\rangle,\Psi^-$): $\sum_\alpha x_\alpha\Pr_\eta[\eta\not\perp\alpha]\ge m$. Every stabilizer state is orthogonal to exactly 15 stabilizer states (transitivity of the Clifford group; for $\lvert00\rangle$ they are the 15 supported off $00$). At most 3 of them lie outside $U$: the four excluded states span the 3-dimensional $g_2^\perp$, and $\alpha$ orthogonal to all four would be $\propto g_2$. So $\Pr[\eta\not\perp\alpha]\le(56-12)/56=11/14$ for every ray, and $r\cdot\tfrac{11}{14}\ge m$. $\square$

*Note.* This duplicates route 25's Prop 6.3 (`25-grid.md` Entry 6), which I found independently and read only afterwards. Their Prop 6.4 caps the method at $\tfrac85\lceil b/2\rceil$, or at $\tfrac43\lceil b/2\rceil$ if 15 is the maximum number of stabilizer rays in a hyperplane of $\mathbb C^4$.

**Proposition 5.2 (Sketch: hand-computed orthogonality table, classes assumed to be orbits).** Non-uniform weights improve $14/11$ to $25/19\approx1.316$, still below the $4/3$ cap.
- Symmetry group of $g_2$: $G=\langle S_3,\ CZ,\ \text{complex conjugation}\rangle$. Usable functionals split into classes $O_1$ (the 3 grid points), $L_1$ ($\delta_x+\delta_{x'}$), $L_3$ ($\delta_x\pm i\delta_{x'}$), $L_4$ ($\delta_x\pm\delta_{11}$), $L_5$ ($\delta_x\pm i\delta_{11}$), and full-support classes $P_1=\{\lvert{+}{+}\rangle,\sigma\}$, $P_2$ (grid values $\sim\{1,1,-1\}$), $P_3$ ($\{1,1,\pm i\}$), $P_4$ ($\{1,-1,\pm i\}$). The sizes are $3,3,6,6,6,2,6,12,12$.
- Weights: 1 on every class except $P_3$, which gets $\tfrac12$. Total weight 50.
- Tabulated: every ray $\alpha$ is orthogonal to usable functionals of total weight $\ge12$. The binding rays are $\lvert11\rangle$, $\lvert{+}{+}\rangle$, $\sigma$ (orthogonal to 12 usable rays, none in $P_3$), and $\lvert x\text{-}x'\rangle$-lines, $L_3$, $L_5$, $P_2$ (orthogonal to 14, four of them in $P_3$).
- Hence $q_3\le38/50$ and $\gamma_{\rm prod}(3,b)\ge\tfrac{25}{19}\lceil b/2\rceil$.

## 6. Lemma MX (route 25, Entry 9.4) through the merge calculus

Setting: reduced $A$ (2 qubits); target $g_2\otimes h$ with $h$ a weighted $g_{b-1}$ (points $s_1,\dots,s_b$ of $\mathbb F_2^{b-1}$, weights $h_j\ne0$). $X$ is a term with $k=2$, $D$ is the direction space of $\mathrm{supp}\,X$, and $G_B$ is its $B$-local stabilizer group (rank $b-3$).

**Lemma 6.1 ($B$-local merges are $A$-uniform; Proved).** For $Q\in G_B$, $\Pi_{-Q}(g_2\otimes h)=g_2\otimes\Pi_{-Q}h$. So every such kill stays in the class $\{g_2\otimes h'\}$. In Lemma 1.2 (M) the phase $\theta$ is the same on all three rows, and the merged column is $(h_a-\theta h_b)(1,1,1)$. Hence a $B$-local pair kill is **Bell iff $h_a=\theta h_b$**, and otherwise it leaves $W_3\otimes\tilde W_{b-1}$ with one reweighted vertex (for unit weights: modulus 2 or $\sqrt2$, as in Cor 4.3).

**Lemma 6.2 ($B$-local steering; Proved).** Let $Q\in G_B$ have $X$-part $s_a+s_b$. The elements of $G_B$ with the same $X$-part are $Q\cdot\epsilon_zZ^z$, $z\perp\pi_B(D)$, and they multiply $\theta$ by $(-1)^{z\cdot(p_B+s_b)}$ ($p\in\mathrm{supp}\,X$). So **$\theta$ can be flipped iff $s_b\notin\pi_B(\mathrm{supp}\,X)$** (the pair is not covered by the $B$-shadow of $X$). If the pair is covered, $\theta$ is forced to the ratio $X(x,s_a)/X(x,s_b)$ in any row $x$ covering it, and the kill is Bell iff that ratio equals $h_a/h_b$. *Proof:* Lemma 1.3 with $A$-part $0$. $\square$

**Corollary 6.3 (the exact shape of an MX-adversary; Proved).** MX fails for a $k=2$ term $X$ only if **all** of the following hold.
- (a) Every pair element of $G_B$ has its pair covered by $\pi_B(\mathrm{supp}\,X)$, with $X$ reproducing the target ratio there ("Bell-saturated").
- (b) Every $Z$-type element of $G_B$ has $\ge2$ points of $\{s_j\}$ on the term's side. If exactly one point $s_q$ is on the term's side, the kill is the restriction $x_{f_q}=0$ in unreduced coordinates, a perfect step to $K_{3,b-1}$.
- (c) Every element with $\lvert v\rvert\ge4$ produces rank-losing junk (type (J)).

**Refinement (Proved, bookkeeping).** A Bell element $Q$ wastes a dimension only if $Q$ lies in the stabilizer group of **exactly one** term. $\Pi_{-Q}$ kills every term carrying $+Q$ and removes two vertices, so if $\ge2$ terms share it, the step has slope 1. So (a) can be weakened to "Bell-saturated, and each Bell element is private to $X$". The pairing decomposition is the model: each Bell element $X_{f_{2j-1}}X_{f_{2j}}$ is shared by the two terms $\mathbf 1_{\{00,10\}}\otimes$pair and $\delta_{01}\otimes$pair, so its Bell steps are group kills and pairing is certified at slope 1. (Those terms are products, not $k=2$; for $k=2$ terms, privacy of Bell elements is the real issue.)

**What I could not do.** Exclude (a)+(b)+(c) for general $b$. The obstruction is (c). Excluding rank loss needs a lower bound for $\chi(g_2\otimes h')$ where $h'$ is $W$ with one affine dependency among $\lvert v\rvert$ of its points. That is a "$W$ plus junk" statement, and the coordinator's example ($K_{3,3}$ sieve junk) shows junk really can lower the rank. At $b=5$, (c) is Lemma 4.1 plus Lemma 4.6 (type (4) is never rank-losing), so there MX reduces to (a)+(b). Theorem 4.7 item 3 is exactly MX-failure at $b=5$, which is why (R1) remains.

## 7. $a\ge4$ and the $ab/4$ target

1. **Single kills are capped at $a+b+O(1)$** (Prop 2.1). So $\gamma(a,b)\ge ab/4-O(a+b)$ needs steps that certify $\Omega(\min(a,b))$ kills at once. **One-sided contraction** (route 25 Lemma 6.2, my Thm 5.1) is capped at $<b+1$ for every $a$ (route 25 Prop 6.4). Both linear mechanisms are therefore exhausted.
2. **Where group kills come from (Proved, bookkeeping).** A projection $\Pi_{-Q}$ certifies as many kills as there are terms carrying $+Q$. A restriction to a hyperplane certifies as many as there are terms supported off it. The induction $\gamma(a+2,b)\ge\gamma(a,b)+\beta b$ asked for in the brief is exactly: **some $A$-Bell element $Q=X_{e_i}X_{e_{i'}}$ (cost 2 dimensions, leaving $\Psi^-\otimes W_a\otimes W_b$) is carried by $\ge\beta b$ terms.** In the constructions:
   - pairing: every $A$-Bell element of the pairing is carried by $\lceil b/2\rceil$ terms, which gives $\beta=\tfrac12$ and exactly $\lceil a/2\rceil\lceil b/2\rceil$;
   - the $K_{3,3}$ recursion: $X_{u_1}X_{u_2}$ ($u_1,u_2\in U_p$) is carried by the $t$ terms $\tfrac12\mathbf 1_{O(U_p)}\otimes\mathbf 1_{O(V_q)}$, i.e. $\beta=\tfrac13$ per 2 $A$-qubits. The remaining saving is realised elsewhere (sieve $\sigma\otimes\sigma$ terms and the junk layer).

   So the brief's induction with a *fixed* $Q$ fails already on the record construction ($\beta=1/3<1/2$ for that $Q$, while $ab/4$ needs average $\beta=1/2$ per 2 qubits). A proof must choose $Q$ adaptively or use restrictions.
3. **Restriction version (Proved observation).** Restricting $\langle y\rvert_A$ to a basis point $y=e_i$ gives a decomposition of $W_b$, which needs $\ge\lceil b/2\rceil$ living terms. Summing over the $a$ points gives $\sum_l\lvert\pi_A(\mathrm{supp}X_l)\cap S_A\rvert\ge a\lceil b/2\rceil$. So $r\ge a\lceil b/2\rceil/\max_l\lvert\pi_A(\mathrm{supp}X_l)\cap S_A\rvert$, which is quadratic whenever every term's $A$-shadow meets $O(1)$ points of $S_A$ (bounded $A$-dimension). Terms with large $A$-shadow (sieves, $d_A\ge3$) are exactly what the record constructions use. Hence a quadratic bound needs a charging rule that makes a large-shadow term pay for the junk it creates. This is route 25's layered potential; I have nothing beyond it.
4. **Status.** No super-additive bound for $a\ge4$ and general decompositions. The product class gives slope $\tfrac{14}{11}\cdot\tfrac12$ in $b$ for $a=3$ only; for $a\ge4$ the same LP gives $\tau_a\lceil b/2\rceil$ with $\tau_a<2$, i.e. linear.

## 8. Where the $W$ structure of both sides is used (goal 3)

- **Prop 6.2 of `03` is respected everywhere.** Lemma 4.1 (heavy factor) is one-sided but only additive ($+1$). Lemma 4.5 (qubit times $g_4$) is one-sided on the qubit, but uses the **full list of Pauli projections of $W_5$** (types Z$_k$, P$_\theta$, (4), with the uniqueness in (4)) and the label combinatorics of $W_5$. It is false for general $w$, e.g. $\chi(T\otimes T)=2$.
- **Theorem 4.7 uses both sides.** The $A$-side enters through the cheap/expensive split of $g_2$'s frame projections and the kill-disjointness functionals ($\eta_1,\eta_2,\eta_3$ and their $S_3$-images, built from $g_2$'s support). The $B$-side enters through the classification of $\Pi_{-Q}g_4$ and the fact that each outcome other than (Z$_{\le3}$, P$_1$) has rank $\ge4$ against $g_2$.
- **Theorem 5.1 is one-sided and multiplicative**, $\chi_{\rm prod}(g_2\otimes w)\ge\tfrac{14}{11}\chi(w)$ for every $w$. It does not contradict Prop 6.2, because the right side is the unrestricted $\chi(w)$ and the product class at one cut does not iterate: the iteration behind Prop 6.2 would need products at every cut of $g_2^{\otimes n}$. The barrier forbids multiplicative one-sided lemmas for **all** decompositions, not within a class that restricts the terms.
- **For MX (§6)** the $W_b$ structure is used through Lemma 6.1 ($B$-local kills keep the $g_2\otimes h$ form, with $h$ a weighted $W$) and the forced/free dichotomy of Lemma 6.2 on pairs $\{s_a,s_b\}$ of $W_b$. The missing piece (c) is a statement about $W_b$ plus one affine dependency, i.e. about the $B$ side alone *given* the $A$-uniform form.

## 9. Route 25's row lemma (handoff): partial results

Target (`25-grid.md` Entry 11): $\chi(R)\ge4$ for $R=\lvert0\rangle h+\lvert1\rangle g$, $g=g_4=\mathbf 1_S$, $h=g+cQ'g\notin U\cdot g$. There are two test families: (F1) $h=2g_K$ (so $R=\tilde u\otimes g_K+\lvert1\rangle g_{K^c}$, $K$ one side of a hyperplane, $1\le\lvert K\rvert\le4$); (F2) $h=(1+c)Dg$, $c=\pm i$, $D=i^{\mp\ell}$ with $\ell$ affine extending $\mathbf 1_{K^c}$.

**Lemma 9.1 (support lemma; Proved).** Every vector whose support is exactly five affinely independent points of $\mathbb F_2^4$ (any nonzero weights) has $\chi\ge3$.
*Proof.* Suppose $X+Y$ with supports $A$, $B$. Off $S$ the two terms cancel, so $A\setminus B,B\setminus A\subseteq S$.
- $A=B$: then $A=\mathbb F_2^4$, and the zero set of $1+Y/X$ is the 11 points off $S$. But it is a level set of a quadratic on a flat of dimension $\ge3$, hence even. ✗
- $A\ne B$, $\lvert A\rvert\ge\lvert B\rvert$: $A\setminus B$ contains half of $A$ as a flat inside $S$, and flats inside $S$ have $\le2$ points, so $\lvert A\rvert\le4$.
  - Two planes meeting in a line $\{s,j\}$ force $s_1+s_2=s_3+s_4$. ✗
  - Two planes meeting in a point would need 6 points of $S$. ✗
  - Plane plus line forces 4 coplanar points of $S$. ✗
  - Lines, or disjoint supports: they cover $\le4$ points. ✗ $\square$

**Proposition 9.2 (frames; Proved).** Suppose $R=X_1+X_2+X_3$.
- (F1): the qubit-frame rows are $\langle1\rvert R=g$, $\langle\pm\rvert R\propto3g_K+g_{K^c}$ or $g_K-g_{K^c}$, and $\langle\pm i\rvert R\propto(2\mp i)g_K\mp ig_{K^c}$. All five are supported on all of $S$, so by Lemma 9.1 each needs all three terms. Hence **every term is either maximally entangled across qubit$|B$ or of the form $\lvert1\rangle\otimes w$.**
- (F2): the rows are $\langle0\rvert R\propto Dg$, $\langle1\rvert R=g$, $\langle\pm\rvert R$ with weights $(2+i,2-i)$ or $(i,-i)$ on $(K,K^c)$, and the $Y$-rows with weights $(1,1-2i)$ or $(1+2i,1)$. All six have support $S$. Hence **all three terms are maximally entangled across qubit$|B$.**

**Proposition 9.3 ($B$-local constraints for an entangled term; Proved).** Let $X$ be a maximally entangled term, $G_B$ its $B$-local group (rank 3), and $+Q\in G_B$. Then $\Pi_{-Q}R$ is a sum of 2 stabilizer vectors, so every qubit-frame row of it has rank $\le2$. Consequently:
- (a) **No element of $G_B$ has $X$-part a pair $\{s_a,s_b\}$ straddling $K|K^c$.**
  - In (F1), $Z^w$ (with $K$ its $+1$ side) anticommutes with $Q$, so the rows $\langle1\rvert$ and $\langle-\rvert$ carry merged weights $1-\theta$ and $1+\theta$. One is in $\{2,1\pm i\}$, which gives $\tilde g_3$ of rank 3 (Lemma 4.2).
  - In (F2), conjugating by $D$ multiplies $\theta$ by $i^{\pm1}$ on straddling pairs, with the same conclusion.
- (b) Pair elements inside $K$ or inside $K^c$ have $\theta=1$ (Bell in every row). Quadruple elements must be $K$ or $K^c$ themselves: a plane of mixed moduli (F1) or with ratio $(2+i)/(2-i)\notin\{\pm1,\pm i\}$ (F2) has no rank-2 splitting, by the case list in the proof of §4.2 (4).
- (c) A $Z$-type element's kill side cannot meet $S$ in a $3{+}1$ split between $K$ and $K^c$ (Lemma 4.2 in (F1); in (F2) all four moduli are equal but the phase ratio is not in $\{\pm1,\pm i\}$, which kills all three rank-2 shapes). In (F1) it also cannot contain 3 or 4 points of $K$ and none of $K^c$: then $R$ restricts to $\tilde u\otimes g_2$ or $\tilde u\otimes g_3$, of rank $\ge3$ by Lemma 4.5(a) and `03` Lemma 3.3.
So the $X$-parts of $G_B$ lie in the even subsets of $K$ or in those of $K^c$ (straddling pairs are excluded, and a pair from $K$ plus a pair from $K^c$ is a straddling quadruple).

**What remains.** The same finishing move as Lemma 4.5(c): show that no flat $Y=\pi_B(\mathrm{supp}X)$ of dimension $\dim V+1$ has all its constant functionals avoid (c). For (F2) this looks within reach, since all terms are entangled. For (F1) the $\lvert1\rangle\otimes w$ terms add a case: killing one via $\Pi_{+Z}$ leaves $2g_K$, of rank $\le2$, so no contradiction. The $2{+}2$ and $2{+}1$ kill sides in (F1) need the small lemmas $\chi(\tilde u\otimes L+\lvert1\rangle L')\ge3$ and $\chi(\tilde u\otimes L+\lvert1\rangle\delta)\ge3$ ($L$, $L'$ lines). I believe both but did not prove them. **Status: row lemma open; (F2) reduced to a finite label check, (F1) to that plus two 3-point/4-point lemmas.**

## Summary

**Retracted (False):** `03` Conjecture 6.3 $\gamma(3,b)=b$, via the coordinator's $\gamma(3,6)\le5$, which I re-derived. So is my Conjecture Q ($\chi(\tilde u\otimes W_b)\ge b$). The new upper benchmark is $\gamma(3,b)\le\tfrac56b+O(1)$.

**Proved.**
1. *Merge calculus* (§1).
   - Lemma 1.2 gives the exact effect of one Pauli kill on a weighted $K_{a,b}$: column merge (M), cross merge (X), junk column (J), row merge (A).
   - Lemma 1.3 (steering): which rows of a merged column Lemma A$^+$ can make nonzero. A row is forced exactly when the killed term covers it, and then it vanishes iff the term reproduces the target's ratio.
2. *Accounting* (Prop 2.1). A chain of single-kill steps certifies at most (support dimension) $+O(1)$. So $\gamma(3,b)\ge b$ would have needed zero wasted steps. For $a\ge4$, super-additivity ($\gamma(5,b)\ge cb$ with $c>1$, or $ab/4$) is out of reach of single kills.
3. *Qubit reduction* $\gamma(3,b)\ge\chi(\tilde u\otimes W_b)$, $\tilde u=2\lvert0\rangle+\lvert1\rangle$, and $\gamma(a,b)\ge\chi(\tilde W_{a-1}\otimes W_b)$ (Lemma 3.1).
4. *Rank lemmas.*
   - Heavy factor: $\chi(h)=3$ and no Pauli fixes $h$ imply $\chi(g_2\otimes h)\ge4$ (Lemma 4.1).
   - Weighted $g_3$ with one deviating modulus has rank 3 (Lemma 4.2), so $\chi(W_3\otimes\tilde W_4)\ge4$ (Cor 4.3).
   - $\chi(\tilde u\otimes g_2)\ge3$ and $\chi(\tilde u\otimes g_4)\ge4$ for **every** non-stabilizer qubit (Lemma 4.5).
   - `03` Thm 4.1 transfers to the 5-point vectors $\phi+\omega\delta_p$ (Lemma 4.6).
   - Any vector supported on 5 affinely independent points of $\mathbb F_2^4$ has $\chi\ge3$ (Lemma 9.1).
5. *Structure of a hypothetical 4-term $K_{3,5}$* (Thm 4.7).
   - $A$-local stabilizers are among 12 "cheap" signed Paulis.
   - Products are $\alpha\otimes\beta$ with $\alpha$ in a list of 9 and $\beta$ a pair-line or $\mathbf 1_P$/$\sigma_P$ on a triple-plane.
   - Every $B$-local kill is of type (Z$_{\le3}$) or Bell (P$_1$).
   - Kill-disjointness holds for $A$-functionals, and there are at most 3 products. Hence **$\gamma_{\rm prod}(3,5)=5$**.
   - The residual cases are (R1) a maximally entangled term with only Bell or small-$Z$ $B$-kills, and (R2) the $k\le1$ configurations hitting all six survivor sets $N_i$ (example $\{+X_1X_2,+Y_1Y_2\}$).
6. *Product class* (Thm 5.1): $\gamma_{\rm prod}(3,b)\ge\tfrac{14}{11}\lceil b/2\rceil$, slope $7/11>1/2$. This duplicates route 25 Prop 6.3, found independently. Every known record decomposition is product-class. The improvement to $\tfrac{25}{19}$ (Prop 5.2) is a Sketch resting on a hand orthogonality table.
7. *Lemma MX* (§6).
   - $B$-local kills are $A$-uniform (Lemma 6.1), and the steering criterion holds for them (Lemma 6.2).
   - An MX-adversary must be Bell-saturated on every covered pair of its $B$-local group, with each Bell element private to it (a shared Bell element is a slope-1 group kill), must have no single-point $Z$-side, and must have only rank-losing junk (Cor 6.3).
8. *Row lemma* (§9). Both of route 25's families force every term to be maximally entangled (F2) or entangled/$\lvert1\rangle$-product (F1) (Prop 9.2). The $B$-local group of an entangled term has no straddling pairs, only Bell pairs inside $K$ or $K^c$, and restricted $Z$-sides (Prop 9.3).

**Goal (3), barrier.** Every one-sided lemma here is either additive (Lemma 4.1) or uses the explicit list of Pauli projections of $W_5$ (Lemma 4.5; false for general $w$, e.g. $T\otimes T$). Thm 5.1 is multiplicative and one-sided, but only inside the product class, which does not iterate across cuts, so Prop 6.2 does not apply (§8).

**Open.** $\gamma(3,5)\in\{4,5\}$ (residuals R1/R2, equivalently route 25's row lemma plus the $k\le1$ cases). Whether $\gamma(3,b)=\lceil5b/6\rceil+O(1)$: the lower bounds are $b/2+O(1)$ in general and $0.636b$ (Sketch: $0.658b$) in the product class. For $a\ge4$ nothing beyond linear. A quadratic bound needs group kills or large-shadow charging, not single kills or one-sided contraction (§7).

**Most promising next step (superseded by Part 2 below).** Finish the row lemma for (F2) with the Lemma 4.5(c)-style label check (all terms are entangled there), then (F1). Separately, look for a two-row class $\{\lvert0\rangle h+\lvert1\rangle g\}$ closed under $B$-local kills with a potential, which is what iterating MX needs.

---

# Part 2: the row lemma for (F1), (F2), and what remains of $\gamma(3,5)$

## 10. A norm-rigidity lemma for two-row states

**Lemma 10.1 (Proved).** Let $f\in\{g_2,g_3\}$ (3 or 4 affinely independent points), let $C$ be a diagonal Clifford, and let $\lambda\in\mathbb C$ with $\lvert\lambda\rvert\notin\{0,1\}$. Then $\chi(\lvert0\rangle\lambda Cf+\lvert1\rangle f)\ge3$. The same holds for $f=\phi+\omega\delta_p$ of type (4) with rank 2.
*Proof.* Suppose the state is $X_1+X_2$. Both rows have rank 2, so both terms are alive in both rows; for each term the two slices are Pauli-related and of equal norm. Row 0 is $\lambda C$ applied to a rank-2 decomposition $\{d_1,d_2\}$ of $f$, so its member norms are $\lvert\lambda\rvert\,\lVert d_l\rVert$. Row 1 is a decomposition of $f$, and Pauli partners have equal norm.
- For $g_2$ the member-norm multisets are $\{1,\sqrt2\},\{1,1\},\{2,1\}$ (`03` Lemma 2.3).
- For $g_3$ they are $\{\sqrt2,\sqrt2\}$ (types P, F) and $\{2,\sqrt2\}$ (type L) (`03` Lemma 2.2).
- For type (4) the decomposition is unique, and the plane members (partners by support size) have norms $2\lvert\lambda\rvert\ne2$.

No multiset in either list is a nontrivial scalar multiple of one in the same list. $\square$
(This is Lemma 4.5(a),(b) with a diagonal Clifford twist allowed.)

## 11. (F2) is closed

**Theorem 11.1 (Proved).** For $R=\lvert0\rangle(1+c)Dg_4+\lvert1\rangle g_4$ ($c=\pm i$, $D=i^{\mp\ell}$ with $\ell$ affine and $\ell\vert_S=\mathbf 1_{K^c}$): $\chi(R)\ge4$.
*Proof.* Suppose $R=X_1+X_2+X_3$. By Prop 9.2 every term is maximally entangled across qubit$\vert B$. Take one, $X$, with $B$-local group $G_B$ (rank 3). For each $+Q\in G_B$, $\Pi_{-Q}R$ is a sum of $\le2$ stabilizer vectors. I show that every non-$Z$ element, and every $Z$-element whose kill side holds $\ge3$ points of $S$, makes this impossible:
- **straddling pair:** Prop 9.3(a).
- **pair inside $K$ or $K^c$:** row 1 forces $\theta=1$ (otherwise it has rank 3). Then $\Pi_{-Q}R=\lvert0\rangle(1+c)D'g_2+\lvert1\rangle g_2$ on the three unmerged points, with $D'$ diagonal. Lemma 10.1 with $\lvert1+c\rvert=\sqrt2$ gives rank $\ge3$.
- **quadruple:** if $\chi(\Pi_{-Q}g)=3$, row 1 already fails. Otherwise both rows are of type (4) with rank 2, row 0 being $(1+c)D\,\Pi_{-Q'}g$ with $Q'=D^\dagger QD$ of the same shape. Lemma 10.1 applies.
- **$Z$-element whose kill side $T$ has $\lvert T\cap S\rvert\in\{3,4\}$:** the restriction is $\lvert0\rangle(1+c)Dg_T+\lvert1\rangle g_T$ with $g_T\cong g_2$ or $g_3$. Lemma 10.1 applies.

So $G_B$ consists of 7 $Z$-type elements, each with $\le2$ points of $S$ on its kill side. Then $\pi_B(\mathrm{supp}\,X)$ is a line, and the label computation in the proof of Lemma 4.5(c) produces a functional constant on it whose side contains only 2 points of $S$. Its kill side then holds 3 points. ✗ $\square$

## 12. (F1) is closed

$R=\lvert0\rangle2g_K+\lvert1\rangle g$ with $g=g_4$, $\emptyset\ne K\subsetneq S$. Write $k=\lvert K\rvert$.

**Lemma 12.1 (the small lemmas; Proved).** Let $x,y,z,t$ be affinely independent, $L=\delta_x+\delta_y$, $L'=\delta_z+\delta_t$, and $\tilde u=2\lvert0\rangle+\lvert1\rangle$.
- (S1) $\chi(\tilde u\otimes\delta_x+\lvert1\rangle(\delta_y+\delta_z))=3$. The support is 4 affinely independent points $(0,x),(1,x),(1,y),(1,z)$ (they sum to $(1,y+z)\ne0$), with weights $2,1,1,1$. Apply Lemma 4.2.
- (S2) $\chi(\tilde u\otimes L+\lvert1\rangle\delta_z)=3$. The support is the plane $\{0,1\}\times\{x,y\}$ (weights $2,2,1,1$) plus the point $(1,z)$. Run the case list of §4.2(4):
  - common support: 3 zeros, odd ✗;
  - full plus coset: forces equal moduli on the plane ✗;
  - two planes through a line, or line plus plane: force equal moduli on the four coplanar points ✗;
  - plane plus point: the plane pattern is not constant-modulus ✗.
- (A) $\chi(\tilde u\otimes L+\lvert1\rangle L')\ge3$. The $X$-frame rows are $3L+L'$ and $L-L'\cong g_3$, both of rank 2.
  - $3L+L'$ is 4 affinely independent points with moduli $3,3,1,1$. By the case list of `03` Lemma 2.2, its only rank-2 decomposition is $\{3L,L'\}$, with norms $\{3\sqrt2,\sqrt2\}$.
  - $L-L'$ has norm multisets $\{\sqrt2,\sqrt2\}$ or $\{2,\sqrt2\}$.
  - Both terms are alive in both rows, and partners have equal norms: ✗ ($3\sqrt2$ never occurs). $\square$

**Lemma 12.2 (which $B$-local kills survive in (F1); Proved).** Let $X$ be any term of a 3-term decomposition of $R$, and $+Q\in G_B(X)$ a $B$-local stabilizer. Then $\Pi_{-Q}R$ has rank $\ge3$, which is a contradiction, unless $Q$ is one of:
- (i) a $Z$-element whose kill side $T$ meets $S$ in $\le2$ points, or in 3 or 4 points all in $K^c$;
- (ii) the Bell pair $\{s_a,s_b\}=K$ with $\theta=1$, when $k=2$.

*Proof.* Straddling pairs: Prop 9.3(a).

A pair inside $K$ or $K^c$ needs $\theta=1$ (row 1). The merged remainder is the (F1)-state on the three other points with $K'=K\setminus\{a,b\}$ or $K$:
- $K'=$ all three points: $\tilde u\otimes g_2$, rank $\ge3$ (Lemma 4.5(a));
- $\lvert K'\rvert=2$: (S2);
- $\lvert K'\rvert=1$: (S1);
- $K'=\emptyset$: the only escape, and it means $\{a,b\}=K$.

Quadruples must be $K$ or $K^c$ (Prop 9.3(b)). Then the $X$-rows are plane-plus-point vectors with unique decompositions $\{3\phi,\omega\delta_p\}$ and $\{\phi,-\omega\delta_p\}$ (for quadruple $K$), or $\{\phi,3\omega\delta_p\}$ and $\{-\phi,\omega\delta_p\}$ (for $K^c$). Equal-support partners have norms $6$ vs $2$, or $3$ vs $1$. ✗

$Z$-elements with kill side $T$ (the restriction is $\lvert0\rangle2g_{K\cap T}+\lvert1\rangle g_T$), sorted by the $(\lvert T\cap K\rvert,\lvert T\cap K^c\rvert)$ split:
- $4{+}0$: $\tilde u\otimes g_3$, rank $\ge3$ (`03` L3.3);
- $3{+}1$ and $1{+}3$: the $X{+}$ row has one deviating modulus (Lemma 4.2);
- $2{+}2$: (A);
- $3{+}0$: $\tilde u\otimes g_2$, rank $\ge3$ (Lemma 4.5(a));
- $2{+}1$: (S2);
- $1{+}2$: (S1).

That leaves $\lvert T\cap S\rvert\le2$, or $T\cap S\subseteq K^c$. $\square$

**Theorem 12.3 (Proved).** $\chi(\lvert0\rangle2g_K+\lvert1\rangle g_4)\ge4$ for every $\emptyset\ne K\subsetneq S$.
*Proof.* Suppose it equals $X_1+X_2+X_3$. By Prop 9.2 each term is maximally entangled (qubit$\vert B$) or $\lvert1\rangle\otimes w$.

*Product terms.* $G_B=\mathrm{Stab}(w)$ has rank 4, and all its elements are of the kinds (i)/(ii) of Lemma 12.2. So $\mathrm{supp}\,w$ has direction space $\subseteq\{0,s_a{+}s_b\}$ with $\{a,b\}=K$ ($k=2$ only).
- If $\mathrm{supp}\,w$ is a point $z$: every functional $\lambda_{\{x\}}$ is constant on it, and if $x\in\Lambda(z)$ its kill side $H_x$ holds $S\setminus x$ (4 points), which must lie in $K^c$. So $\Lambda(z)\subseteq K$ with $\lvert K\rvert=1$, i.e. $w\propto\delta_{s_k}$ and $k=1$.
- If $\mathrm{supp}\,w$ is a line in direction $ab=K$: the same test with $x\notin\{a,b\}$ gives labels $\subseteq\{a,b\}$, so $w\propto\mathbf 1_{\{s_a,s_b\}}=L_K$.

So **products exist only for $k\le2$, and are $\lvert1\rangle\otimes c\,g_K$.**

*Entangled terms.* The $X$-parts $V$ of $G_B$ are $0$, or $\{0,ab\}$ with $\{a,b\}=K$. If $V=0$, $Y=\pi_B(\mathrm{supp}X)$ is a line with direction $\leftrightarrow D$, and all 7 constant functionals must satisfy (i). Rerunning the label computation of Lemma 4.5(c):
- $\lvert D\rvert=2$, $D=\{a,b\}$: if some $q\notin D$ has $Y\subseteq V_q$, then $S\setminus q\subseteq K^c$, so $K=\{q\}$. Otherwise $Y=\{s_a,s_b\}$, and the functional $\lvert\Lambda\cap\{a,b\}\rvert$ has kill side $S\setminus\{a,b\}$, which must lie in $K^c$, so $K\subseteq\{a,b\}$.
- $\lvert D\rvert=4$, $D=S\setminus e$: either $Y\subseteq V_e$ and $K=\{e\}$, or $Y=\{s_a,\ bcd\}$. In the latter case the functionals $\lambda_{\{a,x\}}$ ($x\in D$) and $\lambda_{\{e,x,y\}}$ ($x,y\in\{b,c,d\}$) are constant on $Y$ with 3-point kill sides $\{y,z,e\}$ and $\{e,x,y\}$. Their union is $\{b,c,d,e\}$, so $K=\{a\}$.

In every case $k\le2$. If $V=\{0,ab\}$ then $k=2$ already. **Hence $k\ge3$ admits no terms at all.** ✗

*$k=1$, $K=\{s_k\}$.* Products are $\lvert1\rangle c\,\delta_{s_k}$. Entangled terms have $V=0$, so their support is a line $\{(0,y_0),(1,y_1)\}$, one point per row. Row 0 is $2\delta_{s_k}=\sum$ (entangled row-0 points), and row 1 is $g_4=\sum$ (entangled row-1 points) $+\sum c_l\delta_{s_k}$. So row 1 writes the 5-point $g_4$ as a sum of $\le3$ point vectors. ✗

*$k=2$, $K=\{a,b\}$.* Products are $\lvert1\rangle c\,L_K$. Entangled terms are of two kinds:
- (E0) $V=0$, $Y=\{s_a,s_b\}$, support $\{(0,y_0),(1,y_1)\}$;
- (E1) $V=\{0,ab\}$, $Y$ a plane, and the two row slices are the two cosets of $\langle ab\rangle$ in $Y$ (lines of direction $ab$).

In row 1 the points $s_c,s_d,s_e$ must be covered. Products and (E0) terms only touch $\{s_a,s_b\}$, and an (E1) row-1 slice is a line of direction $ab$ holding at most one of $s_c,s_d,s_e$, namely $\{s_x,abx\}$. So there are three (E1) terms, with row-1 slices on $\{s_x,abx\}$ for $x=c,d,e$. The junk points $abc,abd,abe$ are then each covered exactly once in row 1. ✗ $\square$

**Corollary 12.4.** Route 25's row lemma holds for both families of its Lemma 10.2. So in a 4-term decomposition of $g_2\otimes g_4$, **no maximally entangled term has a stabilizer with $A$-part of nonzero $X$-part and $Z$-type $B$-part**. Equivalently, for every $k=2$ term, $D\cap(\mathbb F_2^2\times0)=0$ ($\pi_B$ is injective on the direction space).

## 13. What is left of $\gamma(3,5)$

**Proposition 13.1 (shape (II) is never useful; Proved).** For any $B$-Pauli $Q$, $\lvert0\rangle\Pi_{+Q}g+\lvert1\rangle\Pi_{-Q}g$ is Clifford-equivalent to $\lvert+\rangle\otimes g$, so it has rank exactly $\chi(g)$. Indeed $H$ on the qubit gives $\lvert+\rangle g+\lvert-\rangle Qg$, then $H$ again gives $\lvert0\rangle g+\lvert1\rangle Qg=CQ(\lvert+\rangle\otimes g)$, where $CQ$ is controlled-$Q$. This generalises route 25's Lemma 10.1 to non-$Z$ $B$-parts: kills along lifts with $v_A=0$ never beat rank 3.

**Proposition 13.2 (global slice shapes; Proved).** In a 4-term decomposition of $g_2\otimes g_4$, every term $X_l$ has $B$-local $X$-parts $V_l\in\{0,\ \langle s_a{+}s_b\rangle,\ \langle ab,ac\rangle\}$ (Thm 4.7 item 3: quadruples are excluded, and two disjoint pairs would sum to one). Pair elements are Bell ($\theta=1$). Consequently **every ZZ-row slice of every term is a point, a line of a pair direction, or a coset of a triangle plane $\langle ab,ac\rangle$.** Any row with exactly 3 living terms is one of:
- (P1) $\mathbf 1_{T}\pm\delta_{p_T}$ on $C_T$, plus the line $\mathbf 1_{S\setminus T}$, plus the point $\mp\delta_{p_T}$;
- (P2) the $\mathcal F_1$ decomposition (a sieve pair on $C_T$ plus a line);
- (P3) two pair lines plus a point.

This is by S-counting: pieces hold $\le3$ points of $S$, and junk must cancel, so the $\mathcal F_2$ planes, whose direction contains a quadruple, are excluded.

**Remaining cases (open).**
- **(R1$'$)** A maximally entangled term with $\pi_B$ injective on $D$ (Cor 12.4). By Prop 13.2 it is one of:
  - (a) $V=0$: four points, one per $A$-row, forming a plane $Y$;
  - (b) $V=\langle ab\rangle$: four parallel $ab$-lines forming a 3-flat;
  - (c) $V=\langle ab,ac\rangle$: the four triangle-cosets, one per row.

  Its shape-(I) lifts give route 25's $R(g+cQ'g)$ with $Q'$ of pair or quadruple type. The frame step still works there: rows $Z1=g$ and $X{-}\propto Q'g$ have rank 3. But the other rows are 6- to 8-point vectors whose ranks I have not controlled.
- **(R2)** Only $k\le1$ terms. Now every row slice has one of the three shapes of Prop 13.2, every $A$-local stabilizer is cheap (Thm 4.7), there are at most 3 products, and the six survivor sets $N_i$ must all be hit (§4). The candidate $\{+X_1X_2,+Y_1Y_2\}$ pair has not been excluded.

I did not finish either. **$\gamma(3,5)\in\{4,5\}$ remains open.** I found no 4-term decomposition, and every structural constraint points towards 5.

## Summary 2

**Proved in this part.**
1. **Lemma 10.1 (norm rigidity).** $\chi(\lvert0\rangle\lambda Cf+\lvert1\rangle f)\ge3$ for $f\in\{g_2,g_3,\phi+\omega\delta_p\}$, $C$ a diagonal Clifford, $\lvert\lambda\rvert\ne1$. The reason is that the optimal decompositions of these small $W$'s have member-norm multisets that are never nontrivially proportional.
2. **(F2) closed (Thm 11.1).** $\chi(\lvert0\rangle(1\pm i)Dg_4+\lvert1\rangle g_4)\ge4$. Frames force every term to be maximally entangled. Every non-$Z$ $B$-local kill and every $Z$-kill whose kill side holds $\ge3$ points is killed by Lemma 10.1 or Prop 9.3. The Lemma 4.5(c) label computation then finishes.
3. **(F1) closed (Thm 12.3).** $\chi(\lvert0\rangle2g_K+\lvert1\rangle g_4)\ge4$ for all $K$.
   - Uses the two requested small lemmas (S2) $\chi(\tilde u\otimes L+\lvert1\rangle\delta)=3$ and (A) $\chi(\tilde u\otimes L+\lvert1\rangle L')\ge3$, plus (S1) $\chi(\tilde u\otimes\delta+\lvert1\rangle L)=3$ (Lemma 12.1).
   - Surviving $B$-local kills are listed (Lemma 12.2); a label check then gives: $k\ge3$ admits no terms, and $k=1,2$ fail by $S$-point counting in row 1.
4. **Row lemma for route 25's Lemma 10.2 families: Proved (Cor 12.4).** So no $k=2$ term of a 4-term decomposition has a lift with $Z$-type $B$-part and $v_A\ne0$.
5. **Shape (II) is always rank 3** (Prop 13.1: a controlled-Pauli identity), for every $B$-part.
6. **Slice shapes (Prop 13.2).** All row slices are points, pair-lines or triangle-cosets. The 3-term rows are (P1)–(P3).

**Open.** (R1$'$): maximally entangled terms of types (a)–(c), i.e. the row lemma for pair and quadruple $Q'$. (R2): the $k\le1$ configurations. So $\gamma(3,5)\in\{4,5\}$. No 4-term decomposition was found, and none of the constraints produced one.

**Iteration question (answer: no, not from this argument).** Both two-row families are closed under the kills used:
- a $Z$-restriction of (F1) is (F1) on fewer points, and the same holds for (F2);
- a Bell merge inside $K$ keeps the (F1) form.

But the proofs certify only $\chi(\text{row})+1$. They rest on norm and rigidity mismatches that exist only because $g_2$, $g_3$ and $g_4$ have few optimal decompositions. For large $b$ the class itself has slope $\tfrac12$: $\chi(\lvert0\rangle2g_K+\lvert1\rangle g_{b-1})\le\chi(\tilde u\otimes g_K)+\chi(g_{K^c})\approx\tfrac56\lvert K\rvert+\tfrac12(b-\lvert K\rvert)$, which is $b/2+O(1)$ for bounded $K$. So no potential of slope $>\tfrac12$ exists on this class. A slope-$>\tfrac12$ induction would need a class in which the "heavy" part ($K$) grows linearly with $b$, i.e. the full four-fold twisted structure of route 25 Entry 9, not a two-row reduction. **This is a finite-size method, like `03` Thm 4.1.**

---

# Part 3: attempt on (R1$'$) and (R2)

## 14. Additional constraints (Proved)

**Lemma 14.1 (columns).** Contracting $B$ with $\langle z\rvert$ gives:
- for $z\in S$, the $A$-columns $X_l(\cdot,z)$ of the terms sum to $g_2$, so at least 2 are nonzero;
- for $z\notin S$, they sum to $0$.

The nonzero columns of one term are Pauli images of each other with a common norm $\nu_l$.
- For an (R1$'$) term ($D\cap(\mathbb F_2^2\times0)=0$), every column is a single $A$-point $\omega\delta_x$ with $\lvert\omega\rvert=\nu$.
- If exactly two terms cover $s\in S$, their columns form one of the six decompositions of $g_2$. If one of the two is an (R1$'$) term, the pair is $\{\delta_p,\mathbf 1_{S_2\setminus p}\}$, $\{-\delta_{11},\mathbf 1\}$ or $\{\delta_{11},\sigma\}$, and that term has $\nu=1$.

**Lemma 14.2 (row slices of (R1$'$) type (a)).** A type-(a) term is $X=\sum_x\omega_x\lvert x\rangle\otimes\delta_{y_x}$ with $\{y_x\}$ a plane. In the ZZ-row $x\in S_A$, the other terms must decompose $g_4-\omega_x\delta_{y_x}$.
- If $y_x\in S$ and $\omega_x\ne1$, this has rank $\ge3$ by Lemma 9.1, so all four terms are alive in that row.
- If $y_x\in S$ and $\omega_x=1$, it is a $g_3$ and may use 2 terms.
- If $y_x\notin S$, it is $g_4$ plus one point. That can have rank 2: for $y_x=p_T$ and $\omega_x=\pm1$ it equals $(\mathbf 1_T\mp\delta_{p_T})+\mathbf 1_{S\setminus T}$.

**Lemma 14.3 (R2 with $\{+X_1X_2,+Y_1Y_2\}$).** In the Bell frame the two terms have projections $\{\Phi^+,\Psi^+\}$ and $\{\Phi^-,\Psi^+\}$. So rows $\Phi^\pm$ (coefficient $\tfrac1{\sqrt2}$) are **3-term** decompositions of $g_4$ that share the other two terms $T_3,T_4$ with Pauli-related, equal-norm slices. By Prop 13.2 (valid in every $A$-frame, since $V_l$ is frame-independent) each of these rows is of type (P1), (P2) or (P3). The support-size multisets are $\{4,2,1\}$, $\{4,4,2\}$, $\{2,2,1\}$, and $T_3,T_4$ must take matching sizes in both rows.

## 15. Why I stop here

Closing (R1$'$) and (R2) is a finite check, but I estimate several dozen cases. It runs over the three injective shapes (a)–(c), crossed with the admissible $B$-planes and 3-flats of Prop 13.2 and the column decompositions of Lemma 14.1, plus the (P1)–(P3) pairings of Lemma 14.3 in all four $A$-frames. Each step so far has been correct but compressed, and I do not trust a hand enumeration of this size to be error-free under the no-computation rule. In particular I cannot state $\gamma(3,5)=5$ as a theorem. Every constraint obtained so far points that way, and no 4-term candidate survived any partial check.

## Summary 3

**Not achieved: $\gamma(3,5)\in\{4,5\}$ remains open.** No decomposition with 4 terms was found.

**Proved this part:**
- Column lemma 14.1: (R1$'$) terms have single-point $A$-columns, and exactly-twice-covered $S$-points force one of three column pairs with $\nu=1$.
- Lemma 14.2: exactly when an (R1$'$) type-(a) term forces all four terms alive in a row.
- Lemma 14.3: the $\{+X_1X_2,+Y_1Y_2\}$ case of (R2) forces two rigid 3-term rows (types P1–P3) sharing two terms.

**What a proof of $\gamma(3,5)=5$ would rest on, if the remaining check succeeds:**
- `03`: Lemmas 2.2, 2.3, 3.3, 3.4, 3.5, Fact 3.2, Thm 4.1 ($\gamma(3,4)=4$);
- `14`: Thm 2.1 (not needed in the end);
- here: Lemmas 1.2, 1.3, 4.1, 4.2, 4.5, 4.6, 9.1, 10.1, 12.1, Thm 4.7, Thms 11.1, 12.3, Props 9.2, 9.3, 13.1, 13.2;
- plus the unfinished enumeration of (R1$'$) types (a)–(c) and (R2).

**Recommendation.** This residual check is the right size for a machine-assisted verification in a later round, if the no-computation rule is lifted: $2+4$ qubits, 4 terms, with every term shape already restricted. By hand, the most economical order is:
1. (R1$'$) type (a), using Lemma 14.1 at the $S$-points of its plane;
2. (R2) via Lemma 14.3 in all four frames;
3. types (b) and (c).


