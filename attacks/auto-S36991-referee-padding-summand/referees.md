# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s36991

## Referee report on S36991 (padding summand form, corrected)

Referee independent of the prover and of the card's author. Sources read: the card S36991; `attacks/round55-beyond-linear/12-padding-adversary.md` (Conventions paragraph of Section 0 and Section 1.1); `attacks/round55-beyond-linear/16-referee-12.md` (Section 1.1 and Fix S1 of Section 3); the cards [[S0001]], [[S0316]], [[S36474]]. No shell, no numerics. Every step below was redone by hand.

### 1. Verdict

Verdict: Correct

All five items (a)-(e) hold exactly as stated, with the hypotheses as written; each proof step in the two source files was re-derived, and the only external input, [[S0316]] in (e), is refereed and is applied within its hypotheses (optimality of $S$ for $h_S\ne0$, supplied by (b)). The problems found are wording issues only: $F_u$ is used in the Description without definition, and (c) silently uses (b) for its second half.

### 2. Notation fixed

- A stabilizer state $u$ on $n$ qubits has the form $u(x)=\kappa\,i^{q(x)}(-1)^{\ell(x)}\mathbf 1_{A_u}(x)$ ([[S0001]], Description), $\kappa\ne0$, $A_u\subseteq\mathbb F_2^n$ a nonempty affine flat (the support), $V_u$ its direction space, $d_u=\dim A_u=\dim V_u$.
- A decomposition of $\phi$ is a finite set $T$ of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ and $\sum_Tc_uu=\phi$. It is *optimal* if $|T|=\chi(\phi)$. An optimal representation $\phi=\sum_{i\le\chi(\phi)}c_iu_i$ automatically has all $c_i\ne0$ and no two $u_i$ proportional (otherwise dropping or merging gives fewer terms).
- $\mathrm{prof}(T)=(n_D)_{D=n,n-1,\dots,0}$, $n_D=\#\{u\in T:d_u=D\}$, compared lexicographically from $D=n$ down. $T$ is *profile-minimal* if $\mathrm{prof}(T)$ is lex-least among optimal decompositions of $\phi$ (the minimum exists: finitely many profiles). $\mathrm{prof}$ depends only on the supports, not on the coefficients.
- $h_S=\sum_{u\in S}c_uu$ for $S\subseteq T$. For $t\in T$ and $u\in P$: $F_u:=A_u\cap A_t$ (an intersection of flats, so a flat or empty; no hull is needed), $e_u=\dim(V_t+V_u)-d_t$. When $F_u\ne\emptyset$, $V_{F_u}=V_u\cap V_t$, so $\dim F_u=d_u+d_t-\dim(V_u+V_t)=d_u-e_u$ and $e_u=\mathrm{codim}_{A_u}F_u$. Overhang $o_u=u\mathbf 1_{A_u\setminus F_u}$.
- Fact R (restriction). For a flat $M$, $u\mathbf 1_M$ is $0$ or a stabilizer state with support $A_u\cap M$, of dimension $\le d_u$, with equality iff $A_u\subseteq M$. Proof: $\mathbf 1_M$ is a product of commuting projectors $\frac12(I\pm Z^{a})$, each of which sends a stabilizer state to itself, to $0$, or to a stabilizer state supported on a hyperplane section; equivalently, restricting a $\mathbb Z_4$-quadratic phase to an affinely parametrized subflat gives a $\mathbb Z_4$-quadratic phase.

### 3. Items

#### (a)

$P\subseteq T\setminus\{t\}$, so $t\notin P$ and $h_{\{t\}\cup P}=c_tt+\sum_Pc_uu$ by definition. The equivalence is a tautology. Note in passing: such $P$ is nonempty, since $c_tt$ does not vanish on $A_t$ ($c_t\ne0$, $t$ nonzero at every point of $A_t$). Correct.

#### (b)

Let $\emptyset\ne S\subseteq T$.

- $h_S\ne0$: otherwise $\phi=\sum_{T\setminus S}c_uu$ is a representation with $|T|-|S|<|T|=\chi(\phi)$ terms. Correct.
- Optimality: if $\chi(h_S)<|S|$, pick a representation $h_S=\sum_{D}c'_vv$ with $|D|=\chi(h_S)$; then $\phi=\sum_{T\setminus S}c_uu+\sum_Dc'_vv$ uses $|T|-|S|+|D|<|T|$ stabilizer states. No merging is even needed, since $\chi$ counts representations, not decompositions. $S$ itself is a decomposition of $h_S$ (non-proportional terms, nonzero coefficients, inherited from $T$). Correct.
- Profile-minimality: let $D$ be an optimal decomposition of $h_S$ ($|D|=|S|$) with $\mathrm{prof}(D)<_{\rm lex}\mathrm{prof}(S)$. Put $T'=(T\setminus S)\sqcup D$ with the obvious coefficients. It represents $\phi$ with $|T|=\chi(\phi)$ terms. *No merge or cancellation:* if a term of $D$ were proportional to a term of $T\setminus S$ (or equal to it), adding them gives a representation of $\phi$ with $|T|-1$ terms (whether or not the merged coefficient vanishes), contradicting $\chi(\phi)=|T|$; terms inside $D$ and inside $T\setminus S$ are already pairwise non-proportional. So $T'$ is an optimal decomposition and, being a disjoint union, $\mathrm{prof}(T')=\mathrm{prof}(T\setminus S)+\mathrm{prof}(D)=\mathrm{prof}(T)+(\mathrm{prof}(D)-\mathrm{prof}(S))$. *Translation invariance:* for $x,y,c\in\mathbb Z^{n+1}$, $x+c$ and $y+c$ differ exactly where $x,y$ differ and with the same signed differences, so $x<_{\rm lex}y\iff x+c<_{\rm lex}y+c$. Taking $x=\mathrm{prof}(D)$, $y=\mathrm{prof}(S)$, $c=\mathrm{prof}(T\setminus S)$ gives $\mathrm{prof}(T')<_{\rm lex}\mathrm{prof}(T)$, contradicting profile-minimality of $T$. Correct.
- Lex order is used only through this translation invariance; profiles of $S$ and $D$ are taken on the same $n$ qubits. Nothing else is needed.

#### (c)

*First claim.* If $T=\emptyset$ there is nothing to prove; otherwise $\phi\ne0$ (as $\chi(0)=0$), and $M:=\mathrm{aff}(\mathrm{supp}\,\phi)$ is a flat with $\phi\mathbf 1_M=\phi$. By Fact R, $\phi=\sum_Tc_u(u\mathbf 1_M)$ is a representation by at most $|T|$ stabilizer states; by optimality no $u\mathbf 1_M$ is $0$ and no two are proportional (either would give fewer terms). So $T_M=\{u\mathbf 1_M\}$ is an optimal decomposition, and $d_{u\mathbf 1_M}\le d_u$ with equality iff $A_u\subseteq M$. Suppose some $A_u\not\subseteq M$ and let $D^*$ be the largest $d_u$ among such $u$. A term with $A_u\subseteq M$ keeps its dimension; a term with $A_u\not\subseteq M$ has $d_u\le D^*$ and new dimension $<d_u\le D^*$. Hence $n_D(T_M)=n_D(T)$ for $D>D^*$, and $n_{D^*}(T_M)=n_{D^*}(T)-\#\{u:d_u=D^*,A_u\not\subseteq M\}<n_{D^*}(T)$ (nothing new lands at $D^*$). So $T_M<_{\rm lex}T$, contradicting profile-minimality. Correct. Optimality alone only gives that $T_M$ is another optimal decomposition; the containment $A_u\subseteq M$ for the terms of $T$ itself is exactly where profile-minimality enters. (The non-optimal $|11\rangle=(|00\rangle+|11\rangle)-|00\rangle$ of [[S0316]] shows the containment is not automatic for arbitrary representations.)

*Second claim.* Let $P$ be as in (a) and $S=\{t\}\cup P$. By (b), $S$ is an optimal, profile-minimal decomposition of $h_S\ne0$, so the first claim applied to $(h_S,S)$ gives $A_t\subseteq M_h:=\mathrm{aff}(\mathrm{supp}\,h_S)$. As $h_S|_{A_t}=0$, $\mathrm{supp}\,h_S\subseteq M_h\setminus A_t$, and $A_t$ is a subflat of $M_h$ (direction $V_t\subseteq V_{M_h}$).
- Codimension $0$: $A_t=M_h$ forces $\mathrm{supp}\,h_S=\emptyset$, i.e. $h_S=0$, against (b).
- Codimension $1$: $M_h\setminus A_t$ is the other coset of $V_t$ in $M_h$, a flat containing $\mathrm{supp}\,h_S$; minimality of the affine hull gives $M_h\subseteq M_h\setminus A_t$, impossible as $A_t\ne\emptyset$.

So $\mathrm{codim}_{M_h}A_t\ge2$. Correct. Maximality of $\dim A_t$ is not used, and the statement of (c) does not assume it. The word "hence" in the Statement hides the use of (b) (wording only, W2).

*Hand test (2 qubits, the geometric part only).* $A_t=\{00\}$. A vector $h$ with $h(00)=0$ and $00\in\mathrm{aff}(\mathrm{supp}\,h)$: if the hull were a line $\{00,x\}$, then $\mathrm{supp}\,h\subseteq\{x\}$ and the hull is $\{x\}$, a contradiction; the smallest admissible support is $\{01,10,11\}$ (three affinely independent points), hull $\mathbb F_2^2$, codimension $2$. Consistent.

#### (d)

Hypotheses: $d:=d_t=\max_Td_u$; $P$ as in (a); $F_u=A_u\cap A_t\ne\emptyset$ for every $u\in P$. Put $S=\{t\}\cup P$, $r=|P|$, $J_1=\{u\in P:e_u=1\}$.

*Overhang identity.* $h_S=\sum_Pc_uo_u$ pointwise: on $A_t$ the left side is $0$ (by (a)) and each $o_u$ vanishes there ($A_u\cap A_t=F_u$); off $A_t$, $t=0$ and $\mathbf 1_{A_u\setminus F_u}=\mathbf 1_{A_u}$. This step does not use the meeting hypothesis.

*Pieces (the meeting hypothesis enters through $\dim F_u=d_u-e_u$).*
- $e_u=0$: $F_u=A_u$, so $o_u=0$. (If $A_u\cap A_t=\emptyset$ and $V_u\subseteq V_t$, then $e_u=0$ but $o_u=u\ne0$: the defect of S36860(d), repaired by the hypothesis.)
- $e_u=1$: $F_u$ is a hyperplane of $A_u$, $A_u\setminus F_u$ is the other coset, a flat of dimension $d_u-1$, and by Fact R $o_u$ is one stabilizer state of dimension $d_u-1<d$. (A disjoint $u$ with $e_u=1$ would give $o_u=u$ of dimension $d_u$, possibly $=d$, breaking the equality step below.)
- $e_u\ge2$: $o_u=u-u\mathbf 1_{F_u}$, two stabilizer states ($u\mathbf 1_{F_u}\ne0$ by Fact R, as $F_u\ne\emptyset$), of dimensions $d_u\le d$ and $\dim F_u=\dim(V_u\cap V_t)=d_u+d-\dim(V_u+V_t)=d_u-e_u\le d-2$.
- $A_u\setminus F_u$ for $e\ge2$ has $2^{d_u}(1-2^{-e})$ points, not a power of $2$, so it is not a flat and one piece cannot be $o_u$; the count is in any case only used as an upper bound on the number of terms.

*Count.* The pieces represent $h_S$ by at most $N=|J_1|+2|J_2|$ stabilizer states. By (b), $\chi(h_S)=|S|=r+1$, so $N\ge r+1=|J_0|+|J_1|+|J_2|+1$, i.e. $|J_2|\ge|J_0|+1$.

*Equality case.* If $|J_2|=|J_0|+1$ then $N=r+1=\chi(h_S)$, so $R=\{o_u:u\in J_1\}\cup\{u,\ u\mathbf 1_{F_u}:u\in J_2\}$ (coefficients $c_u$; $c_u$ and $-c_u$) has exactly $r+1$ terms, none zero and no two proportional (else fewer terms): an optimal decomposition of $h_S$. $S\subseteq T$ and $d$ is maximal in $T$, so no term of $S$ or of $R$ has dimension $>d$ (terms of $R$ have dimensions $d_u\le d$, $d_u-1<d$, $d_u-e_u<d$). At $D=d$: $n_d(R)=\#\{u\in J_2:d_u=d\}$ and $n_d(S)=1+\#\{u\in P:d_u=d\}\ge1+n_d(R)$ (the $1$ is $t$). So $\mathrm{prof}(R)<_{\rm lex}\mathrm{prof}(S)$, contradicting profile-minimality of $S$ for $h_S$ from (b). Hence $|J_2|\ge|J_0|+2$. Correct.

*Where the hypotheses enter.* Meeting $A_t$: the pieces for $e_u=0,1$ and the formula $\dim F_u=d_u-e_u$. Maximality of $d_t$: only in the equality case (nothing of $R$ above $d$; maximality in $S$ would suffice). Profile-minimality: only in the equality case, via (b). Optimality: the inequality, via (b).

*Hand tests (2 qubits).* $u=\mathbf 1_{\mathbb F_2^2}$, $A_t=\{00\}$: $e_u=2$, $o_u=\mathbf 1_{\{01,10,11\}}=\mathbf 1_{\mathbb F_2^2}-\mathbf 1_{\{00\}}$, two states and not one. $u=\mathbf 1_{\{00,01\}}$, $A_t=\{00,10\}$: $e_u=1$, $F_u=\{00\}$, $o_u=\mathbf 1_{\{01\}}$, one state of dimension $0=d_u-1$. $u=\mathbf 1_{\{01,11\}}$, $A_t=\{00,10\}$: $V_u=V_t$, $e_u=0$, disjoint, $o_u=u$: excluded by the hypothesis, as it must be. Consistency with [[S36474]]: $\sum_Pe_u\ge|J_1|+2|J_2|\ge r+2$ is equivalent to $|J_2|\ge|J_0|+2$ given the first inequality, so (d) implies S36474's profile-minimal bound (under S36474's own meeting hypothesis).

#### (e)

For $S=\emptyset$ the claim is vacuous; let $S\ne\emptyset$. By (b), $h_S\ne0$ and $S$ is an optimal decomposition of $h_S$. $Q$ is a Hermitian Pauli with $Q\ne\pm I$, so it acts nontrivially on some qubit $j$, and $X_j$ or $Z_j$ is a Hermitian Pauli anticommuting with $Q$. So [[S0316]] applies with its $\phi:=h_S$ and its $P:=Q$ (eigenvalue $+1$), and gives $Qu=\pm u$ for every $u\in S$. Let $S_-=\{u\in S:Qu=-u\}$. Applying $\frac12(I+Q)$ to $h_S=\sum_Sc_uu$ gives $h_S=\sum_{S\setminus S_-}c_uu$, with $|S|-|S_-|$ terms; optimality forces $S_-=\emptyset$. Correct. Only the optimality half of (b) is used; profile-minimality is not needed. S0316 is refereed (and Lean-formalized), and its hypotheses ($\phi\ne0$, $P\phi=\pm\phi$, an anticommuting Hermitian Pauli, an optimal decomposition) are exactly those verified here.

### 4. Problems found

- **W1 (wording issue).** The Description uses $F_u$ without defining it. It is $F_u=A_u\cap A_t$ (a flat, nonempty under the hypothesis of (d)); no hull is involved. Fix: add "$F_u=A_u\cap A_t$" in the Description of (d).
- **W2 (wording issue).** In (c), "hence" hides that the second half uses (b) (optimality and profile-minimality of $S$ for $h_S$, and $h_S\ne0$ for codimension $0$). Fix: "hence, by (b) applied to $S=\{t\}\cup P$, ...". The Statement is immutable, so this belongs in the Description.
- **W3 (wording issue).** (e) is vacuous for $S=\emptyset$ and uses only optimality. Optional Description note.

No fatal problem and no gap. Items (a)-(e) are proved by the two source files together: file 12, Section 1.1, under its Conventions paragraph (which already assumed the meeting hypothesis), and file 16, Section 1.1 and Fix S1, which moves that hypothesis into the Statement.
