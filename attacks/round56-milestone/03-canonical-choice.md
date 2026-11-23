# Line 03 (round 56): choose the decomposition

Status: DONE. Nothing reaches $n^{1+\epsilon}$. LE at $h_3$ is **not settled** (OPEN), but a new exact tool (the *meeting lemma*, PROVED) cuts the witness search sharply: in every optimal decomposition of $h_3$ every block projection of every term is a linear subspace, every 2-flat term with three support points or with two support points of one group is a petal, and no term is spanned by $2$, $3$ or $4$ support points of distinct groups. For task (2): the inflation argument "a no at $h_3$ means no all-vector argument proves S37105" does **not** reach the class of vectors vanishing on $Y_B$ (PROVED: a shared block Pauli fixing a whole decomposition of such a vector forces block projection $1$); this isolates a new intermediate target LE$_Y$ (OPEN) with LE$_Y$ at $W_a\otimes W_b$ $\Rightarrow$ S37105 (PROVED, specialization). No canonical choice found.

## 0 Inputs read

- `00-brief.md` (round 56, rules 1-8).
- Round 55 cards: S37060, S37061, S37062 (`cards-18/`), S37200 (`cards-22/`), S37105, S37106 (`cards-19/`), S37140 (`cards-20/`), S37024, S37025 (`cards-17/`, Statements and Descriptions).
- `attacks/round55-beyond-linear/22-referee-18.md` in full (Lemmas A, B, C, Propositions 2, 2$'$, (O1)-(O3)).
- Not read: `18-LNP0.md` itself (used through the referee file), S37103/S37104 card files (used through the brief and S37105's Description), round 54 files.

Notation. Qubits $(a,y)$, $a\in\mathbb F_2^3$, $y=(y_j)_{j\in\mathbb F_2^3}$ with $y_j\in E_j\cong\mathbb F_2^2$ (the pair $Q_j$); $n=19$. Support $\mathcal P=\bigcup_jT_j$, $T_j=\{(j,y):y\in E_j\setminus0,\ y_k=0\ (k\ne j)\}$; $h_3=-\mathbf 1_{\mathcal P}$; $p_j=(j,0)=\sum T_j$. A *petal* is $\{j\}\times E_j=T_j\cup\{p_j\}$. For a flat $\Phi$, $\pi_j(\Phi)\subseteq E_j$ is its projection to block $j$. The sum of an odd set $I\subseteq\mathcal P$ is the point $(\sum_j|I\cap T_j|\,j,\ (\sum_{x\in I\cap T_j}y_j(x))_j)$; affine hulls are sets of such sums. Affine relations of $\mathcal P$: $T_R=\bigcup_{j\in R}T_j$, $R$ an affine plane of $\mathbb F_2^3$ (14), and $\mathcal P$ (Lemma A$_f$ of S37060).

## 1 Claims

### 1.1 The meeting lemma (PROVED, general)

**Lemma 1 (meeting).** Let $h\ne0$, $F$ an affine subspace, and $T$ an optimal decomposition of $h$. Then at most $\chi(h)-\chi(h\mathbf 1_F)$ terms $u\in T$ have $A_u\cap F=\emptyset$. In particular, if $\chi(h\mathbf 1_F)=\chi(h)$, every term meets $F$.

*Proof.* $\mathbf 1_F$ is a product of projectors $\frac12(I\pm Z_\ell)$, each mapping a stabilizer state to a stabilizer state or to $0$; it maps $u$ to $0$ iff $A_u\cap F=\emptyset$. So $h\mathbf 1_F=\sum_{A_u\cap F\ne\emptyset}c_u\,u\mathbf 1_F$ has at most $|T|-\#\{\text{missing}\}$ terms. $\square$

Trivial, but it was not used in round 55: every rank-preserving restriction is a constraint on *every* term of *every* optimal decomposition at once, with no profile hypothesis.

### 1.2 Rank-9 flats of $h_3$ (PROVED)

For $K_j\subseteq T_j$ (kept points) put $X=\bigcup_jK_j$, $d_j=3-|K_j|$.

**Lemma 2.** If $\sum_jd_j=7$ and $\sum_{j\in R}d_j\ge2$ for each of the 14 affine planes $R\subseteq\mathbb F_2^3$, then $F=\mathrm{aff}(X)$ has $F\cap\mathcal P=X$ and $\chi(h_3\mathbf 1_F)=9$. Hence every term of every optimal decomposition of $h_3$ meets $F$.

*Proof.* $X$ contains no relation ($T_R\subseteq X$ needs $d=0$ on $R$; $\mathcal P\not\subseteq X$). A dropped $q\in\mathrm{aff}(X)$ gives a relation $I\cup\{q\}$, $I\subseteq X$, containing exactly one dropped point, i.e. $\sum_{j\in R}d_j=1$ for a plane $R$ (the relation $\mathcal P$ contains $7$): excluded. So $h_3\mathbf 1_F=-\mathbf 1_X$ with $X$ a set of $17$ affinely independent points in $\mathbb F_2^{19}$; an affine bijection (a Clifford) maps $X$ onto $\{e_1,\dots,e_{17}\}$, so $h_3\mathbf 1_F\simeq-W_{17}\otimes|00\rangle$, of rank $9$ by [[S0030]]. Lemma 1. $\square$

Two families satisfy the hypothesis (checked: the plane sums are $3$ or $4$, resp. $\ge3$ through $j$ and $=2$ or $4$ otherwise, since two distinct affine planes of $\mathbb F_2^3$ meet in $0$ or $2$ points):

- **Standard** $F_{j_0,\lambda}$: $K_{j_0}=T_{j_0}$, and for $j\ne j_0$ two kept points, i.e. a nonzero functional $\lambda_j$ on $E_j$ equal to $1$ on them. Realizable pairs (block value, parity) per group give
$$F_{j_0,\lambda}=\Big\{(a,y):\ a=j_0+\sum_{j\ne j_0}\lambda_j(y_j)\,(j+j_0)\Big\}.$$
- **Hollow** $F^{j}_{\ell,\lambda}$ ($j\in\mathbb F_2^3$, $\ell\ne0$ linear): $K_j=\emptyset$; full groups $G=\{k\ne j:\ell(k+j)=0\}$; on $Q=\{k:\ell(k+j)=1\}$ two kept points given by $\lambda_k$. With $\Lambda(y)=\sum_{k\in Q}\lambda_k(y_k)$,
$$F^{j}_{\ell,\lambda}=\{(a,y):\ y_j=0,\ \ \ell(a+j)=\Lambda(y)\}.$$
*Derivation.* Group $j$ forces $y_j=0$ and parity $0$; groups in $Q$ force parity $\lambda_k(y_k)$; the full groups $G$ (with $G\cup\{j\}$ the plane $P=\{\ell(\cdot+j)=0\}$) contribute any $\epsilon_G$. An odd $\epsilon_G$ reaches $a$-values in $P$, an even one in $\vec P$; the $Q$-part $\sigma=\sum_Q\lambda_k(y_k)k$ lies in $\vec P$ if $\Lambda=0$ and in $Q$ if $\Lambda=1$. So the condition is $a\in P$ when $\Lambda=0$ and $a\in Q$ when $\Lambda=1$, i.e. $\ell(a+j)=\Lambda$. $\square$

### 1.3 What the meeting lemma forces in every optimal decomposition of $h_3$ (PROVED)

**Proposition 3.** Let $D$ be any optimal (9-term) decomposition of $h_3$ and $\Phi=A_u$, $u\in D$.
(a) For every $j$, $\Phi$ has a point with $y_j=0$; so every $\pi_j(\Phi)$ is a *linear* subspace of $E_j$.
(b) If $\Phi$ is a 2-flat containing three support points, or two support points of one group, then $\Phi$ is a petal.
(c) $\Phi$ is not the affine hull of $m\in\{2,3,4\}$ support points lying in pairwise distinct groups.
(d) A point $z=(a,y)$ lies in every hollow flat $F^j_{\ell,\lambda}$ (all $\ell,\lambda$, fixed $j$) iff $z=p_j$.

*Proof.* (a) $\Phi$ meets $F^j_{\ell,\lambda}\subseteq\{y_j=0\}$ (Lemma 2).
(d) If $y_k\ne0$ for some $k\ne j$, pick $\ell$ with $\ell(k+j)=1$ (so $k\in Q$) and flip $\lambda_k(y_k)$: $z$ fails one of the two. So $y=0$, $\Lambda=0$, and $\ell(a+j)=0$ for all $\ell\ne0$ gives $a=j$. Conversely $p_j$ satisfies $y=0$, $\ell(0)=0$.
(b) *Two support points of group $j$*: $x=(j,\alpha)$, $x'=(j,\beta)$, so $(0,\gamma)\in\vec\Phi$ ($\gamma=\alpha+\beta$, in block $j$) and $\Phi=\{x,x',z,z+(0,\gamma)\}$. $x,x'$ have $y_j\ne0$; exactly one of $z,z+(0,\gamma)$ can have $y_j=0$, and by (a) one does, say $z$. Every $F^j_{\ell,\lambda}$ meets $\Phi$ only possibly at $z$, so $z$ lies in all of them and $z=p_j$ by (d); then $\Phi\supseteq\{x,x',p_j\}$ is the petal. *Three support points in distinct groups*: this is (c) with $m=3$.
(c) Let $x_i=(j_i,\alpha_i)$, $\Phi=\mathrm{aff}(x_1,..,x_m)=\{x_I: I\subseteq[m]\text{ odd}\}$, $x_I=(\sum_Ij_i,(\alpha_i)_{i\in I})$.
- *$m\le3$, or $m=4$ with $j_1+j_2+j_3+j_4=0$ (coplanar groups)*: the odd sums $\sum_Ij_i$ form a set $S$ of at most $4$ points ($m=3$: $j_1,j_2,j_3,j_1+j_2+j_3$; coplanar $m=4$: the plane). Take $j_0\notin S\cup\{j_i\}$ ($|S\cup\{j_i\}|\le4$) and $\lambda_{j_i}(\alpha_i)=0$ (drop every $x_i$). Then $g(x_I):=\sum_Ij_i+j_0\ne0$: $\Phi$ misses $F_{j_0,\lambda}$.
- *$m=4$, $j_1,..,j_4$ affinely independent*: $d_i=j_i+j_1$ ($i=2,3,4$) are linearly independent, so some $\ell$ has $\ell(d_i)=1$ for all three; then $j_2,j_3,j_4\in Q$ for $F^{j_1}_{\ell,\lambda}$; drop $x_2,x_3,x_4$ there. Points $x_I$ with $1\in I$ have $y_{j_1}=\alpha_1\ne0$; for $1\notin I$, $\Lambda(x_I)=0$ and $\ell(\sum_Ij_i+j_1)=\sum_I\ell(d_i)=|I|=1\ne\Lambda$. So $\Phi$ misses it. $\square$

**Remarks.** (i) Proposition 3(b),(c) reprove at once the "no triple flat across groups" part of the profile classification of S37060/S37061: in a $(1,8)$ decomposition every triple-carrying 2-flat is a petal. (ii) The petal decomposition $S_3$ passes every test (as it must): $t_3$ meets $F_{j_0,\lambda}$ at $p_{j_0}$ and $F^j_{\ell,\lambda}$ at $p_j$; $u_k$ meets $F^j_{\ell,\lambda}$ at $p_k$ ($\ell(k+j)=0$) or at a point with $\lambda_k(y_k)=1$. (iii) Lemma 1 also gives *at most one* missing term for every closed independent $X$ with $|X|\in\{15,16\}$ (rank $8$), a further family not used here.

### 1.4 LE at $h_3$: status (OPEN; two witness families excluded)

LE at $h_3$ is not settled. What is now known about a witness $D$ (an optimal decomposition with a top term $\Theta$ padded by no sub-sum): $\Theta$ meets $\mathcal P$ (if $A_\Theta\cap\mathcal P=\emptyset$, $P=D\setminus\{\Theta\}$ pads, since $h_3=0$ on $A_\Theta$); $D$ has a 4-flat or two 3-flats (S37200(d)); every term satisfies Proposition 3. Two natural families are excluded:

- **(E1) Spans across groups (PROVED, Proposition 3(c)).** No term is $\mathrm{aff}$ of $\le4$ support points in distinct groups. This kills two building blocks of the hand constructions: triple flats across groups (so every triple-carrying 2-flat is a petal) and 3-flats spanned by four support points of four groups. Every surviving support-carrying 2-flat is a petal or carries at most two support points, from distinct groups.
- **(E2) Gluing two half decompositions by two crossing 3-flats (SKETCH).** For a nonzero $\ell$ on the $a$-register, a decomposition with $b_\ell=2$ crossing terms $\Theta_i=\beta_i\cup\Gamma_i$ ($\beta_i$ in $\{\ell=0\}$, $\Gamma_i=\beta_i+w_i$) restricts to an optimal 5-term decomposition $D_0$ of one half and a 6-term one of the other. If all half terms are 2-flats inside the support hulls $S_0,S_1$ of the halves (dimension $10$ each), then $\vec S_0\cap\vec S_1=\vec R\times0$ (pure $a$-directions), so a crossing pair needs either two terms of $D_0$ with a common pure-$a$ direction and a term of $D_1$ with pure-$a$ direction plane, or a term $R\times\{y_0\}$ in $D_0$. By Lemma C of referee 22 ($D_0$ is a petal, switched or $(3,3,2,2,2)$ type) only the petal centre $t_0$ has two pure-$a$ directions, the switched term $\{r,s_1,s_2,x\}$ has exactly one, and $R\times\{\gamma_j\}$ (one support point, three junk points of weight $5$) occurs in none (the only $m=1$ term, of the switched type, has junk weights $3,3,5$). So the only gluing is petal with petal, i.e. $S_3$. Not checked: half terms leaving $S_0,S_1$, half decompositions with a 3-flat, $b_\ell\ge3$.

**Why no all-vector canonical rule can be tested further here.** By S37061 and S36862, if LE fails at $h_3$ then every optimal decomposition of $h_3\otimes|+\rangle^{\otimes m}$ pads every top term by the whole rest, with every $I\otimes X_iX_j$ shared. Section 1.5 shows this particular mechanism cannot occur in the setting the descent actually uses (vectors vanishing on $Y_B$), whatever the answer at $h_3$.

### 1.5 Vanishing on $Y_B$ excludes whole-vector paddings (PROVED); LE$_Y$

**Lemma 4.** Let $B$ be a coordinate set, $\phi\ne0$ with $\phi=0$ on $Y_B=\{x:|x_B|\ge2\}$, and $Q=\theta X^vZ^w$ a Hermitian Pauli with $|v_B|\ge2$. If $Q$ fixes every term of a decomposition $T$ of $\phi$, then $v_B=e_i+e_k$ for some $i\ne k$ in $B$, $\phi$ is supported on $\{x_B\in\{e_i,e_k\}\}$, and a controlled-Pauli Clifford $C$ (control: qubit $k$, target: the non-$B$ part of $Q$) gives $C\phi=s\otimes\phi_1$ with $s=|e_i\rangle+c|e_k\rangle$ on $B$. If moreover $T$ is optimal, every $u\in T$ has $\dim\pi_B(A_u)=1$.

*Proof.* $Q\phi=\phi$, so $|\phi(x+v)|=|\phi(x)|$. If $\phi(x)\ne0$ then $|x_B|\le1$ and $|x_B+v_B|\le1$, so $|v_B|\le2$; hence $v_B=e_i+e_k$ and $x_B\in\{e_i,e_k\}$. Write $\phi=|e_i\rangle\phi_i+|e_k\rangle\phi_k$ (other $B$-qubits $0$) and $Q=\theta'(X_iX_kZ_B^{w_B})\otimes Q'$; $Q\phi=\phi$ gives $\phi_k=c\,Q'\phi_i$ with $|c|=1$. The Clifford $C$ applying $Q'^{-1}$ to the rest when qubit $k$ is $1$ maps $\phi$ to $(|e_i\rangle+c|e_k\rangle)\otimes\phi_i$. By S36862 every optimal decomposition of $s\otimes\phi_i$ is $\{w_0\otimes s\}$, and $C^{-1}$ moves supports only by a translation conditioned on qubit $k$, so $\pi_B(A_{C^{-1}(w_0\otimes s)})=\{e_i,e_k\}$. $\square$

**Corollary 5.** In the closure setting (S37020, S37105), a top term $t$ with $\dim\pi_B(A_t)\ge2$ of an optimal decomposition $T$ of a vector vanishing on $Y_B$ is never padded by $P=T\setminus\{t\}$ with a shared $B$-Pauli: such a padding is by a proper sub-sum, and some term of the remainder $R=T\setminus(\{t\}\cup P)\ne\emptyset$ is not fixed by $Q$. (Lemma 4 with the padding Pauli fixing all of $T$.) $\square$

So the obstruction of S37061 lifts by inflation only to vectors $h_3\otimes|+\rangle^{\otimes m}$ that do **not** vanish on $Y_B$ for the inflated block, and to $h_3\otimes s$ with $\dim\pi_B(A_s)\le1$ (block projection $1$, below every threshold). The remark in S37062 ("a no at $h$ shows that no argument valid for all vectors proves S37105") is right for all vectors and wrong for the class the descent needs. This isolates:

**Question LE$_Y$ (OPEN; card S37342).** Let $B_1,B_2$ be disjoint coordinate sets and $\phi\ne0$ with $\phi=0$ on $Y_{B_1}\cup Y_{B_2}$. Is there an optimal decomposition $T$ of $\phi$ and a top term $t\in T$ such that for each $i$ with $\dim\pi_{B_i}(A_t)\ge2$ no $P\subseteq T\setminus\{t\}$ has $c_tt+\sum_Pc_uu\equiv0$ on $A_t$ with some Hermitian Pauli, $X$-part with at least two ones in $B_i$, fixing $t$ and every $u\in P$?

**Proposition 6 (PROVED; card S37343).** LE (S37062) $\Rightarrow$ LE$_Y$, and LE$_Y$ at $\phi=W_a\otimes W_b$ ($B_1,B_2$ the blocks) $\Rightarrow$ S37105 with $p_*=2$ and every $A\ge1$; hence (S37106) $\Rightarrow$ S1125 for every $\epsilon<\frac17$.

*Proof.* LE gives $T,t$ with no padding at all. $W_a\otimes W_b$ vanishes on $Y_{B_1}\cup Y_{B_2}$; LE$_Y$ excludes every $P$ (any $r_0$) at each block with $\dim\pi_{B_i}(A_t)\ge2$, in particular at each block with $\dim\pi_{B_i}(A_t)\ge\max(2,r_0^A)$; S37105 is existential in $(T,t)$. $\square$

*Restatement check (rule 8).* LE$_Y$ is about every vector vanishing on two blocks, with no size hypothesis on $T$; no lower bound on any rank implies it (it posits a configuration in some optimal decomposition of each such vector, and the vectors include ones of every rank); it is not refuted by S37061 (Corollary 5). It is a strengthening-by-generality of S37105, not S1125 itself. Non-vacuous: it bites wherever some vanishing vector has all top terms of block projection $\ge2$.

### 1.6 Canonical choices for $W_a\otimes W_b$: what was tried (task 2; no result)

- **Local tie-breaks** (profile-maximal, profile-minimal, fewest padded top terms, fewest aligned-ancestor pairs), i.e. rules comparing $T$ with $T'=(T\setminus S)\cup S'$ for $S'$ an optimal decomposition of $h_S$: a padded $S=\{t\}\cup P$ can only be replaced by optimal decompositions of $h_S$ (inheritance), so the rule removes the padding iff LE holds at $h_S$ with the Pauli. If LE fails at $h_3$, sub-sums of type $h_3\otimes|+\rangle^{\otimes m}$ (sub-sums can be of this type, S37102) defeat every such rule. Corollary 5 says the defeat must come from a *proper* sub-sum, so the global vanishing enters only through the remainder $R$, which no local rule sees.
- **Global data** (OPEN). Odd$\times$Odd parity (S0316) and the grid structure (S37103) are invariants of $\phi$, not of sub-sums; I found no way to pass them to $h_S$. The one global fact used is Lemma 4 ($Q$ cannot fix $R$ entirely). For aligned ancestors (S37140) a rearrangement of $\{u',w\}$ and the terms around them is again local and meets the same LE-type wall.

## 2 Obstruction

The configuration that survives every rearrangement tried: a proper sub-sum $S=\{t\}\cup P\subsetneq T$ of an optimal decomposition of $W_a\otimes W_b$, all of $S$ fixed by one Hermitian Pauli $Q$ with $|v_B|\ge2$, $h_S\equiv0$ on $A_t$, $\dim\pi_B(A_t)$ large, every optimal decomposition of $h_S$ padding its top terms (as for $h_3\otimes|+\rangle^{\otimes m}$ if LE fails at $h_3$), and some term of $R=T\setminus S$ not fixed by $Q$ (Corollary 5).

Smallest open statement that would finish: **LE$_Y$ at $W_a\otimes W_b$** (S37342 specialized), which gives S37105 and S1125 for $\epsilon<\frac17$ (Proposition 6). Restatement-checked in 1.5: it posits an unpadded top term in *some* optimal decomposition, has no size hypothesis, and is not implied by a lower bound on $\gamma$. The general LE$_Y$ (all vectors vanishing on two blocks) is the all-vector form that survives S37061; a counterexample must be a vanishing vector whose every optimal decomposition pads a top term of block projection $\ge2$ by a *proper* shared-Pauli sub-sum.

Independent test, still open: LE at $h_3$ (S37062). Its answer no longer decides whether all-vector methods can reach S37105 (Section 1.5), but a yes would give the first switching beyond the profile class. A full answer needs the optimal decompositions of $h_3$ with a 4-flat or two 3-flats; Lemma 2's flats and the rank-8 flats of Remark (iii) are the tool for that classification.

Cards: `cards-03/S37340-meeting-lemma-rank-preserving-restrictions-meet-every-term.md`, `cards-03/S37341-h3-rank-nine-flats-force-petals-and-linear-block-projections.md`, `cards-03/S37342-Q-LE-Y-unpadded-top-term-for-vectors-vanishing-on-two-blocks.md`, `cards-03/S37343-LE-implies-LE-Y-and-LE-Y-at-WaWb-implies-NP-B-existence.md`, `cards-03/S37344-vanishing-on-Y-B-excludes-whole-vector-shared-Pauli-paddings.md`.
