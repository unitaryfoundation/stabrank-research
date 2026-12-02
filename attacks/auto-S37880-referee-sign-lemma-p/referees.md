# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s37880

## Referee of S37880 (sign-refined Lemma P, corrected)

Independent referee. Only the `## Statement` of the card is judged.

Inputs read: card `ledger/cards/S37880-sign-refined-lemma-P-corrected.md` (full); `attacks/round57-layer-three/03-local-uncertainty.md` §1.3 (Lemma P$^\pm$, Corollary P$^\pm$1, examples, Proposition D) and §1.2; `attacks/round57-layer-three/07-referee-03.md` §1.1; cards S36330, S36780, S37381 (full files); INDEX row of S0001. Every step below was re-derived; no shell, no numerics.

### 1. The statement

Three clauses are judged.

- (G) General clause. $u$ a stabilizer state, $B$ a coordinate set, $N'$ a finite set of stabilizer states, $G\le\mathrm{Stab}(u)$ with $Qw=\pm w$ for all $Q\in G$, $w\in N'$; $U=\pi_B(X(G))$, $\omega=|\{v\in U:|v|\le1\}|/|U|$. Claims: (G0) $\omega\le(\dim U+1)2^{-\dim U}$; (G1) if $\omega<1$, some $Q\in G$ with $|\pi_BX(Q)|\ge2$ fixes $u$ and at least $\frac{1/2-\omega}{1-\omega}|N'|$ elements of $N'$.
- (M) Moreover clause: if all signs are $+1$ (and $\omega<1$, which is in force from (G1)), some such $Q$ fixes all of $N'$.
- (P) In particular clause: if $Y\supseteq N\cup\{u\}$ is finite and $\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)\ge6$, some Hermitian Pauli with at least two $X$-ones in $B$ fixes $u$ and at least $\frac{25}{57}|N\setminus\{u\}|$ elements of $N$.

### 2. Definitions and cards used

- $\mathrm{Stab}(u)$: the Hermitian Pauli operators $Q$ with $Qu=u$ (S37381). Two elements commute (if $QQ'=-Q'Q$ then $QQ'u=u$ and $Q'Qu=u$ give $u=-u$), each squares to $I$, and $-I\notin\mathrm{Stab}(u)$. So $\mathrm{Stab}(u)$, and every subgroup $G$, is an elementary abelian $2$-group, and the class map $\mathrm{Stab}(u)\to L_u\subseteq\mathbb F_2^{2n}$ is an isomorphism (each class of $L_u$ has exactly one sign that stabilizes $u$). Products of commuting Hermitian Paulis are Hermitian, so "subgroup of Hermitian Paulis" is consistent.
- $X(Q)\in\mathbb F_2^n$, the $X$-part, satisfies $X(QQ')=X(Q)+X(Q')$ for all Paulis (phases do not affect the $X$-part). So $\pi_B\circ X:G\to U$ is a surjective group homomorphism.
- $\delta(u,w)=n-\dim(L_u\cap L_w)$ (S36330, S36780), integer valued; $\mathrm{MST}_\delta(Y)$ the weight of a minimum spanning tree of the complete graph on $Y$ with weights $\delta$ (S37381).
- $V_u$: direction space of the support $A_u=a_u+V_u$ (S36780).
- S36330 Lemma A(a), as used: a Hermitian Pauli $Q$ whose class lies in $L_w$ satisfies $Qw=\pm w$. Re-derived: $Q=\pm P$ with $P$ the element of the stabilizer group of $w$ in that class, and $Pw=w$.
- Fact X (used in (P)): $X(\mathrm{Stab}(u))=V_u$. Re-derived: if $Qu=u$ then $Q$ maps the support onto itself, so $X(Q)\in V_u$. The kernel of $X$ on $\mathrm{Stab}(u)$ is its diagonal part, $\{\pm Z^z\}$ stabilizing $u$; $Z^z$ acts on $a_u+V_u$ by $(-1)^{z\cdot x}$, which is a constant sign iff $z\in V_u^\perp$, so the kernel has rank $n-d_u$. The image therefore has dimension $n-(n-d_u)=d_u=\dim V_u$, so $X$ maps $\mathrm{Stab}(u)$ onto $V_u$. Checked (also stated in S37381's Description and implicit in S36780(b)).

### 3. The bound on omega (G0)

Let $d=\dim U$. The vectors of $U$ of weight $\le1$ are $0$ and those unit vectors $e_i$ ($i\in B$) that lie in $U$. Distinct unit vectors are linearly independent, so at most $d$ of them lie in $U$. Hence $|\{v\in U:|v|\le1\}|\le d+1$ and $\omega\le(d+1)2^{-d}$. Checked. Values: $d=0,1$ give the trivial bound $1$; $d=2$: $\frac34$; $d=6$: $\frac7{64}$. The ratio $\frac{(d+2)2^{-d-1}}{(d+1)2^{-d}}=\frac{d+2}{2(d+1)}\le1$ for $d\ge0$, so the bound is nonincreasing in $d$; for $d\ge6$ it is $\le\frac7{64}$.

Equality cases (sanity): $U=\mathbb F_2^B$ with $|B|=d$ gives exactly $(d+1)2^{-d}$. And $\omega<1$ iff $U$ contains a vector of weight $\ge2$, which for $d\ge2$ always holds.

### 4. The averaging argument (G1)

*Signs.* For $w\in N'$ define $\varepsilon_w(Q)\in\{\pm1\}$ by $Qw=\varepsilon_w(Q)w$ ($w\ne0$, so this is well defined). For $Q,Q'\in G$: $QQ'w=Q(\varepsilon_w(Q')w)=\varepsilon_w(Q)\varepsilon_w(Q')w$, so $\varepsilon_w:G\to\{\pm1\}$ is a homomorphism. Its kernel $K_w=\{Q\in G:Qw=w\}$ has index $1$ or $2$ in $G$. So each $w$ is fixed either by all of $G$ or by exactly half of $G$; elements acting with sign $-1$ on $w$ form the nontrivial coset of $K_w$ (if any) and are simply not counted for that $w$. For $Q$ uniform on $G$: $\Pr[Qw=w]\in\{1,\frac12\}$, in all cases $\ge\frac12$. Checked.

*Uniformity on $U$.* $\pi_B\circ X:G\to U$ is a surjective homomorphism; its fibres are cosets of the kernel, all of equal size $|G|/|U|$. So $\pi_BX(Q)$ is uniform on $U$, and the event $E=\{|\pi_BX(Q)|\ge2\}$ has $\Pr[E^c]=\omega$, $\Pr[E]=1-\omega>0$ under the hypothesis $\omega<1$. Checked.

*Counting.* Let $Z(Q)=|\{w\in N':Qw=w\}|$, so $0\le Z\le|N'|$ and $\mathbb E[Z]=\sum_{w\in N'}\Pr[Qw=w]\ge\frac12|N'|$. Then
$\mathbb E[Z\mathbf 1_E]=\mathbb E[Z]-\mathbb E[Z\mathbf 1_{E^c}]\ge\frac12|N'|-|N'|\Pr[E^c]=(\frac12-\omega)|N'|$,
and $\mathbb E[Z\mid E]=\mathbb E[Z\mathbf 1_E]/(1-\omega)\ge\frac{1/2-\omega}{1-\omega}|N'|$. Some $Q\in E$ attains $Z(Q)\ge\mathbb E[Z\mid E]$. This $Q$ has at least two $X$-ones in $B$ (that is the event $E$), fixes $u$ (every element of $G\le\mathrm{Stab}(u)$ does), and fixes at least $\frac{1/2-\omega}{1-\omega}|N'|$ elements of $N'$. Checked. When $\omega>\frac12$ the bound is negative and the clause reduces to the existence of $Q\in E$, which $\omega<1$ gives; when $N'=\emptyset$ likewise. The hypothesis $\omega<1$ is necessary: $G=\{I\}$, or $U=\{0,e_1\}$, makes $E$ empty (the defect of S37743, correctly repaired here).

*Example (near-tightness).* $u=|+\rangle^{\otimes6}$, $B=[6]$, $G=\mathrm{Stab}(u)=\{X^S\}$, $N'=\{Z_ju:j\in[6]\}$. Here $X^SZ_ju=(-1)^{[j\in S]}Z_ju$, signs nontrivial, $U=\mathbb F_2^6$, $\omega=\frac7{64}$. $\Pr[j\notin S,|S|\ge2]=\frac{32-1-5}{64}=\frac{26}{64}$, so $\mathbb E[Z\mid E]=6\cdot\frac{26}{57}=\frac{156}{57}$, against the lemma's $6\cdot\frac{25}{57}=\frac{150}{57}$. The best $Q$ ($|S|=2$) fixes $4$ elements. Consistent; the slack $\frac1{64}$ per $w$ is $\Pr[j\in S,|S|=1]$.

### 5. The "moreover" clause (M)

If $Qw=w$ for all $Q\in G$, $w\in N'$, then $Z\equiv|N'|$ on $G$, and any $Q\in E$ (nonempty since $\omega<1$, which the Statement's "If $\omega<1$" sentence puts in force; "some such $Q$" refers back to the $Q$ of that sentence) fixes $u$ and all of $N'$. Checked. Without $\omega<1$ the clause would be false for the same reason as in §4, so reading it under that hypothesis is the only reading, and the card's sentence structure supports it.

### 6. The "In particular" clause (P) and the constant 25/57

*The group.* All states of $Y$ live on the same $n$ qubits. Order $Y=\{y_0=u,y_1,\dots,y_m\}$ along a minimum spanning tree rooted at $u$, so each $y_k$ ($k\ge1$) has a parent $p(k)\in\{y_0,\dots,y_{k-1}\}$ and $\sum_k\delta(y_k,p(k))=\mathrm{MST}_\delta(Y)$. Put $M_0=L_u$, $M_k=M_{k-1}\cap L_{y_k}$. Since $M_{k-1}\subseteq L_{p(k)}$, $M_k=M_{k-1}\cap(L_{p(k)}\cap L_{y_k})$, and $L_{p(k)}\cap L_{y_k}$ has codimension $\delta(y_k,p(k))$ in the $n$-dimensional $L_{p(k)}$; intersecting the subspace $M_{k-1}\subseteq L_{p(k)}$ with it costs codimension at most $\delta(y_k,p(k))$. So $M=M_m=L_u\cap\bigcap_{y\in Y}L_y$ has codimension $\le\mathrm{MST}_\delta(Y)$ in $L_u$. (This is the first half of the proof of S37381, not its Statement; re-derived here.) Let $G$ be the preimage of $M$ under the isomorphism $\mathrm{Stab}(u)\to L_u$ of §2: $\mathrm{rank}\,G=\dim M\ge n-\mathrm{MST}_\delta(Y)$.

*Hypotheses of (G).* $G\le\mathrm{Stab}(u)$. For $w\in Y$ and $Q\in G$ the class of $Q$ lies in $M\subseteq L_w$, so $Qw=\pm w$ (S36330 Lemma A(a), §2). Take $N'=N\setminus\{u\}\subseteq Y$. Checked.

*Dimension of $U$.* By Fact X, $X:\mathrm{Stab}(u)\to V_u$ is onto, so the image of the subgroup $G$ of codimension $\le\mathrm{MST}_\delta(Y)$ has codimension $\le\mathrm{MST}_\delta(Y)$ in $V_u$ (a linear surjection does not increase codimension). Applying the surjection $\pi_B:V_u\to\pi_B(V_u)$ again, $U=\pi_BX(G)$ has codimension $\le\mathrm{MST}_\delta(Y)$ in $\pi_B(V_u)$. Hence $\dim U\ge\dim\pi_B(V_u)-\mathrm{MST}_\delta(Y)\ge6$. Checked.

*The constant.* By §3, $\omega\le(\dim U+1)2^{-\dim U}\le\frac7{64}<1$; the worst admissible case is $\dim U=6$. The function $f(\omega)=\frac{1/2-\omega}{1-\omega}$ has $f'(\omega)=\frac{-(1-\omega)+(1/2-\omega)}{(1-\omega)^2}=\frac{-1/2}{(1-\omega)^2}<0$, so it is decreasing on $[0,1)$ and $f(\omega)\ge f(\frac7{64})=\frac{25/64}{57/64}=\frac{25}{57}$. Checked ($\frac{25}{57}\approx0.4386>\frac{25}{64}\approx0.3906$, the S37743 constant, so this is a genuine sharpening from the same proof). (G1) then gives $Q\in G$ with at least two $X$-ones in $B$ that fixes $u$ and at least $\frac{25}{57}|N\setminus\{u\}|$ elements of $N\setminus\{u\}\subseteq N$. This is exactly the clause.

*$N$ versus $N\setminus\{u\}$.* The fraction refers to $|N\setminus\{u\}|$ and counts elements of $N$; the proof produces that many elements of $N\setminus\{u\}$, which are elements of $N$, so the Statement matches the proof. (If $u\in N$, $Q$ also fixes $u$, so the count of fixed elements of $N$ is at least $\frac{25}{57}|N\setminus\{u\}|+1$; the Statement does not claim this and need not.) Note that $\frac{25}{57}|N|$ would also follow when $u\in N$ (since $\frac{25}{57}(|N|-1)+1\ge\frac{25}{57}|N|$), but with $|N\setminus\{u\}|$ the clause holds in both cases.

*Example for (P).* $u=|+\rangle^{\otimes6}$, $N=Y\setminus\{u\}=\{Z_ju\}_{j\le6}$, $B=[6]$: $L_{Z_ju}=L_u$, so $\mathrm{MST}_\delta(Y)=0$ and $\dim\pi_B(V_u)=6$; the clause promises $\ge\frac{150}{57}$, i.e. $3$ fixed elements, and $X_1X_2$ fixes $4$. Consistent.

### Notes

1. Wording: the In particular clause uses $N$ without declaring it; it should read "if $N$ is a finite set of stabilizer states and $Y\supseteq N\cup\{u\}$ ...". All states are tacitly on the same qubit set (needed for $\delta$). Neither affects truth.
2. Citation: the Description cites S37381 for "$G$ has codimension $\le\mathrm{MST}_\delta(Y)$". S37381's Statement bounds $\mathrm{cd}_u(N)$ of the all-$+1$ group $G_N(u)$, not the codimension of the sign group $\hat M$; the needed bound is the first step of S37381's proof. It is re-derived in §6 (three lines); a History note could point to `attacks/round56-milestone/04-many-centres.md` §1.4 rather than the card's Statement.
3. "$X(\mathrm{Stab}(u))=V_u$" is not a clause of any cited Statement either (S36780(b) gives the containment $X(L_t)\subseteq V_t$ via the kernel count in its Description); it is standard and re-derived in §2 (Fact X).
4. The phrase "the group of Hermitian Pauli operators $Q$ with $Qu=u$" is $\mathrm{Stab}(u)$; that it is a group (commutation, no $-I$) is used implicitly and checked in §2.
5. The "moreover" clause inherits $\omega<1$ from the preceding sentence ("some such $Q$"); a rewording "if $\omega<1$ and moreover ..." would make this explicit. No change of content.
6. For $\omega\ge\frac12$ the bound in (G1) is vacuous but true; the substantive range is $\dim U\ge3$ ($\omega\le\frac12$).

Verdict: Correct
