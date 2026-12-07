# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s46380

## Referee report on S46380 (multi-alphabet frames for subcube lists)

Fresh-context referee, 2026-12-07. Read: the card's Statement, `README.md#05-multi-alphabet-frames`, and the Statement of [[S44380]].

### Summary

Items 1, 2, 3 and 5 are correct, and I re-derived every step. Item 4 (splits) is false as stated. The proof asserts that the states of $U^{(\ell)}$ are supported in $R_\ell$, but an alphabet $e^{(\ell)}_j$ may eliminate a letter that $R_\ell$ fixes. The expansion then leaves $R_\ell$, so frames of different pieces need not be orthogonal. A one-qubit counterexample has $\lambda_{\min}=0$ where item 4 claims $\lambda_{\min}\ge\frac18$. One added hypothesis repairs it: $e^{(\ell)}_j(q)\ne r_\ell(q)$ at every qubit $q$ that $R_\ell$ fixes to the bit $r_\ell(q)$. Since a Statement is immutable, the card has to be deprecated and replaced by a successor with this hypothesis.

### Item-by-item check

**Item 1.** $\sqrt2|{+}\rangle=|0\rangle+|1\rangle$ gives $|0\rangle=\sqrt2|{+}\rangle-|1\rangle$ and $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$, so each of the three letters is a combination of the other two. Expanding $\psi_w$, $w\in W_j$, at each $q\in H_{e_j}(w)$ (where $w_q=e_j(q)$) writes it as a combination of the $2^{|H_{e_j}(w)|}$ states $\psi_u$, $u\in\mathrm{Exp}_{e_j}(w)$. Hence span containment, and $N\le\sum_j\sum_{w\in W_j}2^{|H_{e_j}(w)|}\le k2^{D'}$ by (i). Correct.

**Item 2.** Take $i<j$, $u\in\mathrm{Exp}_{e_i}(w')$ with $w'\in W_i$, and $v\in\mathrm{Exp}_{e_j}(w)$ with $w\in W_j$.
- $u_q\ne e_i(q)$ for every $q$: off $H_{e_i}(w')$ we have $u_q=w'_q\ne e_i(q)$, and on it the new letter is chosen $\ne e_i(q)$.
- For $q\in H_{e_i}(w)\setminus H_{e_j}(w)$ the word $v$ is not expanded at $q$, so $v_q=w_q=e_i(q)\ne u_q$.

Two distinct letters overlap by $0$ ($\{0,1\}$) or $2^{-1/2}$ (one of them ${+}$), and every other qubit gives a factor of modulus at most $1$. With (ii) this gives $|\langle\psi_u|\psi_v\rangle|\le2^{-\Delta/2}<1$, so $u\ne v$. The case $i>j$ is the same argument with the roles swapped, since $|\langle\psi_u|\psi_v\rangle|$ is symmetric. Condition (ii) is used in the right direction: it is imposed on the word of the later class, and that word is the one whose letters survive. Correct.

**Item 3.** On qubit $q$ every word of $U_j$ uses a letter of $\{0,1,{+}\}\setminus\{e_j(q)\}$, which is $\{0,1\}$ (overlap $0$) or $\{1,{+}\}$, $\{0,{+}\}$ (overlap $2^{-1/2}\le\frac34$). Distinct words give distinct points of $\{0,1\}^n$, and a qubit that shows only one of its two letters is allowed, because S44380 takes any nonempty $S\subseteq\{0,1\}^N$. So with one-qubit blocks S44380 gives $\lambda_{\min}(G(U_j))\ge|U_j|^{-2}\ge N^{-2}$. Write $G=B+E$. $E$ is Hermitian, and each row has at most $N-|U_j|\le N-1$ nonzero entries of modulus at most $2^{-\Delta/2}$, so $\|E\|\le(N-1)2^{-\Delta/2}$ (Schur test). Weyl's inequality gives $\lambda_{\min}(G)\ge N^{-2}-(N-1)2^{-\Delta/2}$.

Arithmetic: $\Delta\ge6\log_2N+2$ gives $2^{-\Delta/2}\le\frac12N^{-3}$, so $(N-1)2^{-\Delta/2}<\frac12N^{-2}$ and $\lambda_{\min}>\frac12N^{-2}$. Also $\lambda_{\max}\le\mathrm{tr}\,G=N$. Correct.

**Item 4.** False as stated (see Issues, R1). The identity $\mathbf 1_{Q_w}=\sum_\ell\mathbf 1_{Q_w\cap R_\ell}$ holds because the $R_\ell$ are disjoint and cover $Q_w$, and intersections of subcubes are subcubes, so span containment is correct. The Gram claim rests on "states supported in different $R_\ell$ are orthogonal". The words of $L_\ell$ lie in $R_\ell$, but their expansions need not. If $R_\ell$ fixes $x_q=b$ and $e^{(\ell)}_j(q)=b$, then $q\in H_{e_j}(w)$ for every $w$, and the expansion puts ${+}$ or $1-b$ at $q$, which leaves $R_\ell$.

**Item 5.** With $e_1=1^n$: $H_{e}(+^n)=\emptyset$, $H_e(\{x_q=0\})=\emptyset$ and $H_e(\{x_q=1\})=\{q\}$, whose expansion is $\{x_q=0\}$ and $+^n$. So $U=\{+^n\}\cup\{\{x_q=0\}:q\in[n]\}$, $N=n+1$ and $D'=1$. Every word of $U$ uses only $\{0,{+}\}$, and S44380 gives $\lambda_{\min}\ge(n+1)^{-2}$. For $m=1$ there is no off-diagonal block ($E=0$), and (ii) is vacuous, so no gap condition is needed. Correct.

### Issues

#### Required

**R1 (item 4 is false).** Counterexample with $n=1$, $L=\{{+}\}$, $R_1=\{x=0\}$ and $R_2=\{x=1\}$, so $L_1=\{0\}$ and $L_2=\{1\}$.
- For $L_1$ take $m=1$, $e^{(1)}_1=0$, $D'=1$: $H_e(0)=\{1\}$, so $U^{(1)}=\{1,{+}\}$ and $N_1=2$. Condition (ii) is vacuous, so $\Delta_1=8=6\log_2N_1+2$ is allowed. Item 5 of the card uses this same reading for $m=1$.
- For $L_2$ take $e^{(2)}_1=1$: $U^{(2)}=\{0,{+}\}$, $N_2=2$, $\Delta_2=8$.

The union is $\{0,1,{+}\}$, three vectors in $\mathbb C^2$, whose Gram matrix has $\lambda_{\min}=0$; its determinant is $1-2\cdot\frac12=0$. Item 4 claims $\lambda_{\min}\ge\frac12\cdot2^{-2}=\frac18$. Read as a multiset, the union repeats $|{+}\rangle$ and still has $\lambda_{\min}=0$. Span containment in item 4 does hold here.

**Fix (for a successor card).** Add to item 4 this hypothesis: for every $\ell$, every class $j$ of $L_\ell$, and every qubit $q$ that $R_\ell$ fixes to the bit $r_\ell(q)$, we have $e^{(\ell)}_j(q)\ne r_\ell(q)$.
- Then every $w\in L_\ell$ has $w_q=r_\ell(q)\ne e^{(\ell)}_j(q)$, so $q\notin H_{e_j}(w)$ and every expansion keeps $r_\ell(q)$.
- So $U^{(\ell)}$ consists of subcubes of $R_\ell$, and the states for different $\ell$ have disjoint supports.
- The Gram matrix of $\bigcup_\ell U^{(\ell)}$ is then block diagonal, the union is disjoint, and the stated window follows from item 3.

The hypothesis costs nothing: every word of $L_\ell$ has the same letter at such a $q$, so eliminating it there only adds expansions. An equivalent fix frames each $L_\ell$ on the free qubits of $R_\ell$, as the normal form of section 04 already does. The README proof of item 4 needs the matching sentence. The Statement is immutable, so S46380 has to be deprecated with `superseded_by` a new card carrying the fixed item 4. Items 1-3 and 5 can be carried over unchanged.

#### Optional

- **O1.** Item 5 and the Description ("item 3 with $m=1$ and no gap needed"): say directly that for $m=1$ we have $E=0$, so $\lambda_{\min}\ge N^{-2}$. The bound displayed in item 3 depends on $\Delta$, and it only reaches $N^{-2}$ because $\Delta$ is unconstrained when (ii) is vacuous.
- **O2.** The title's claim "split frames need $2^n$" is not in the Statement. It holds for Z-split-only hybrid frames, by the recursion $f(n)=2f(n-1)$ of section 02: every qubit is three-letter, and each Z-split child is the same family on $n-1$ qubits. The Description attributes it to the split frames of [[S46220]] without proof. In the successor, qualify it ("Z-split-only frames") or prove it.
- **O3.** In item 3 the row bound can be $(N-\min_j|U_j|)2^{-\Delta/2}$. This is cosmetic.

### Verdict

Items 1, 2, 3 and 5 are correct. Item 4 fails on the one-qubit example of R1: an alphabet may eliminate a letter fixed by $R_\ell$, so the expansions leave $R_\ell$ and different pieces are not orthogonal. With the hypothesis of R1 added, item 4 is correct.

Verdict: Wrong

# 02-referee-s46381

## Referee report on S46381 (multi-alphabet frames for subcube lists, corrected)

Fresh-context referee, 2026-12-07. Read: the card S46381 (Statement), `README.md` section 05 (proof), the Statement of [[S44380]]. No referee files read.

### Summary

All five items of the Statement follow from the proof in section 05, and I re-derived each step. The only external input is [[S44380]], used within its hypotheses (one-qubit blocks, two letters of overlap at most $2^{-1/2}\le\frac34$, any subset $S\subseteq\{0,1\}^N$, so a qubit showing one letter is allowed). The corrected item 4 hypothesis ($e(q)\ne r_\ell(q)$ on $F_\ell$) closes the gap of [[S46380]]. Small cases ($n=1,2$) and the listed traps (merged words, a word in two blocks, coinciding pieces) do not break it. Only optional remarks remain.

### Item-by-item check

**Item 1.** One-qubit identities: $\sqrt2|{+}\rangle=|0\rangle+|1\rangle$, so $|0\rangle=\sqrt2|{+}\rangle-|1\rangle$, $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$, and $|{+}\rangle=2^{-1/2}(|0\rangle+|1\rangle)$. So on qubit $q$ the letter $e_q$ is a combination of the other two. For $w\in W_j$, multilinear expansion at each $q\in H_{e_j}(w)$ gives $\psi_w\in\mathrm{span}\{\psi_u:u\in\mathrm{Exp}_{e_j}(w)\}\subseteq\mathrm{span}\,U_j$. The set $\mathrm{Exp}_e(w)$ has exactly $2^{|H_e(w)|}$ elements (two choices at each $q\in H_e(w)$, $w$ kept elsewhere). Hence $N\le\sum_j\sum_{w\in W_j}2^{|H_{e_j}(w)|}\le k2^{D'}$ by (i). Correct.

**Item 2.** Take $i<j$, $u\in U_i$, $v\in\mathrm{Exp}_{e_j}(w)$, $w\in W_j$. Every $u\in\mathrm{Exp}_{e_i}(w')$ has $u_q\ne e_i(q)$ for all $q$: off $H_{e_i}(w')$, $u_q=w'_q\ne e_i(q)$ by definition of $H$; on it, $u_q$ is chosen $\ne e_i(q)$. For $q\in H_{e_i}(w)\setminus H_{e_j}(w)$: $q\notin H_{e_j}(w)$ gives $v_q=w_q$, and $q\in H_{e_i}(w)$ gives $w_q=e_i(q)$. So $v_q=e_i(q)\ne u_q$, and distinct letters have $|\langle a|b\rangle|\in\{0,2^{-1/2}\}$. The direction of (ii) is the right one: it constrains the *later* word $w\in W_j$ against the *earlier* alphabet $e_i$, which is exactly what the argument uses. The case $i>j$ follows by exchanging the roles, since $|\langle\psi_u|\psi_v\rangle|$ is symmetric and the argument never uses anything about the source word of $u$. With $\Delta\ge1$ the overlap is $<1$, so $u\ne v$ and the $U_j$ are disjoint. Correct.

**Item 3.** Each $U_j$ uses on qubit $q$ only letters of $\{0,1,{+}\}\setminus\{e_j(q)\}$, a pair of overlap $0$ or $2^{-1/2}\le\frac34$. Its words are distinct, so they are distinct points of $\{0,1\}^n$ in the encoding of [[S44380]] (one-qubit blocks), and a qubit where only one letter appears is covered since $S$ is arbitrary. So $\lambda_{\min}(G(U_j))\ge|U_j|^{-2}\ge N^{-2}$, and $\lambda_{\min}(B)\ge N^{-2}$ for the block-diagonal part $B$. The off-block part $E$ is Hermitian with at most $N-|U_j|\le N-1$ nonzero entries per row, each of modulus $\le2^{-\Delta/2}$, so $\|E\|\le\max_{\rm row}\sum|E_{xy}|\le(N-1)2^{-\Delta/2}$. Weyl gives $\lambda_{\min}(G)\ge N^{-2}-(N-1)2^{-\Delta/2}$. Arithmetic: $\Delta\ge6\log_2N+2$ gives $2^{-\Delta/2}\le2^{-1}N^{-3}$, so $(N-1)2^{-\Delta/2}<\frac12N^{-2}$ and $\lambda_{\min}>\frac12N^{-2}$. Upper end: $G\succeq0$ with unit diagonal, so $\lambda_{\max}\le\mathrm{tr}\,G=N$. Correct.

**Item 4.** (a) Span: the $R_\ell$ are disjoint and cover $Q_w$, so $\mathbf 1_{Q_w}=\sum_\ell\mathbf 1_{Q_w\cap R_\ell}$, each nonempty term proportional to $\psi$ of a word of $L_\ell$, which item 1 puts in $\mathrm{span}\,U^{(\ell)}$. (b) Containment: $Q_w\cap R_\ell\ne\emptyset$ forces $w_q\in\{r_\ell(q),{+}\}$ on $F_\ell$, so the word of $Q_w\cap R_\ell$ carries $r_\ell(q)$ there. As $e(q)\ne r_\ell(q)$, such $q$ lies in no $H_e(w')$, so every expansion keeps $r_\ell(q)$ and its subcube lies in $R_\ell$. (c) Block diagonality: states supported in disjoint $R_\ell$ are orthogonal; in particular the $U^{(\ell)}$ are pairwise disjoint as word sets, so no merging across pieces occurs. (d) Window: the spectrum of a block-diagonal matrix is the union of the block spectra, each in $[\frac12N_\ell^{-2},N_\ell]\subseteq[\frac12(\max N_\ell)^{-2},\max N_\ell]$. I checked the referee example of [[S46380]] ($L=\{{+}\}$, $R_\ell=\{x=\ell\}$): alphabet $0$ for $L_0=\{0\}$ is now excluded, and the admissible alphabets ($1$ or ${+}$ on $L_0$) leave $U^{(0)}=\{0\}$. Correct.

**Item 5.** With $e=1^n$: $H_e({+}^n)=\emptyset$; for the half-cube word with $0$ at $q$, $H_e=\emptyset$; for the word with $1$ at $q$, $H_e=\{q\}$ and $\mathrm{Exp}_e=\{{+}^n,\ 0\text{ at }q\}$. So $U$ is the cube plus the $n$ half-cubes $\{x_q=0\}$, $N=n+1$, $D'=1$, $k=2n+1$. $U$ uses letters $\{0,{+}\}$ on every qubit, so [[S44380]] gives $\lambda_{\min}\ge(n+1)^{-2}$ (with $m=1$, $E=0$). Check at $n=1$: $U=\{{+},0\}$, $\lambda_{\min}=1-2^{-1/2}\approx0.29\ge\frac14$. Correct.

**Small cases tried.** $n=1$, $L=\{0,1,{+}\}$, $W_1=\{0,1\}$, $e_1={+}$, $W_2=\{{+}\}$, $e_2=0$, $\Delta=1$: (ii) holds, $U=\{0,1,{+}\}$ has $\lambda_{\min}=0$, and the item 3 bound $\frac19-2\cdot2^{-1/2}$ is negative, so no contradiction; the gap hypothesis fails ($6\log_23+2>1$). $n=2$, half-cube family: $U=\{{+}{+},0{+},{+}0\}$ has Gram entries $2^{-1/2},2^{-1/2},\frac12$; the antisymmetric vector gives $\frac12$ and the symmetric block $\begin{pmatrix}1&1\\1&3/2\end{pmatrix}$ gives $(5-\sqrt{17})/4\approx0.22$, so $\lambda_{\min}\approx0.22\ge\frac19$, and $\{x_q=1\}$ is in the span. Traps: a word lies in exactly one $W_j$ (partition); merging inside a $U_j$ only lowers $N$; merging across classes is excluded by item 2; pieces with coinciding restricted lists cannot occur, since disjoint subcubes $R_\ell,R_{\ell'}$ fix some qubit to opposite bits, which all their words carry.

### Issues

**Required fixes.** None.

**Optional.**
1. Item 5's floor $(n+1)^{-2}$ comes from the proof of item 3 with $E=0$ (or directly from [[S44380]]), not from the displayed inequality of item 3, which for finite $\Delta$ is slightly weaker. With $m=1$ condition (ii) is vacuous and $\Delta$ may be taken arbitrarily large, so the deduction is fine; a parenthetical "by [[S44380]] directly" would make it literal. The same remark shows that the gap hypothesis $\Delta_\ell\ge6\log_2N_\ell+2$ in item 4 is vacuous for pieces with $m_\ell=1$.
2. The title's claim that Z-split frames with two-letter leaves need $2^n$ states on the half-cube family is not part of the numbered Statement and is argued only in section 02. I checked it: a Z-split at $q$ maps the family to the same family on $n-1$ qubits (the half-cube at $q$ merges with the cube), every qubit stays three-letter, so every leaf is at depth $n$ and $f(n)=2f(n-1)$, $f(1)=2$. A one-line proof in section 05 would make the title self-contained.
3. The README Log ends with a duplicated sentence ("held for run 87. ... held for run 86.") and has no run 87 entry; cosmetic, outside the card.

### Verdict

Every item of the Statement is proved as stated; the corrected item 4 hypothesis is used exactly where needed, and S44380 is applied within its hypotheses.

Verdict: Correct
