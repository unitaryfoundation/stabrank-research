# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s41572

## Referee report: S41572

Referee: independent, fresh context. Only the `## Statement` of S41572 is judged.

### 1. Statement under review

Read: the card file `ledger/cards/S41572-...md` (Statement, statement_sha a453b3053c829c5d), the claimed proof in its Description and in `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 1 and 5, and the cards S41561, S41565, S41568.

Main claim: for a spectral point $\phi$ on $S\supseteq\{A,B,C\}$ and a tensor $U$ on $S$ with one-dimensional factors outside $A,B,C$, $\phi(U)\le\tilde R(U)$, the asymptotic rank of $U$ read as a three-party tensor. Clause (i): $2^{-n/3}\phi(\psi)>1$ implies $\tilde R(\psi)>2^{n/3}$. Clause (ii): the witness $\Psi\in V_j$ of S41565 is a tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, with $\tilde R(\Psi)>d$.

### 2. Definition of a spectral point (S41561)

From the Statement of S41561. A tensor on $S$ is a vector in $\bigotimes_{a\in S}V_a$ with finite-dimensional complex $V_a$. $U$ is a restriction of $V$ if $U=(\bigotimes_aL_a)V$ for arbitrary linear maps $L_a$ (no invertibility, no norm condition). A spectral point is $\phi\ge0$ with:
- (M) $\phi(U)\le\phi(V)$ whenever $U$ is a restriction of $V$;
- $\phi(0)=0$ and $\phi(1)=1$ for the scalar tensor $1$ (all $V_a=\mathbb C$);
- (Add) $\phi(U\oplus V)=\phi(U)+\phi(V)$, with $\oplus$ taken party by party (at all parties of $S$);
- (Mult) $\phi(U\otimes V)=\phi(U)\phi(V)$, party by party.

$R(U)$ is the least number of product vectors summing to $U$, and $\tilde R(U)=\lim_NR(U^{\otimes N})^{1/N}$. There is no normalisation by vector norm anywhere, and $\phi$ is not assumed monotone under degeneration; neither is needed below.

### 3. Check (1): product vectors and $\phi$

Let $p=\bigotimes_{a\in S}v_a$ with every $v_a\ne0$ (a nonzero product vector; a product with a zero factor is the zero vector). Take $L_a:\mathbb C\to V_a$, $1\mapsto v_a$. Then $p=(\bigotimes_aL_a)1$, so $p$ is a restriction of $1$ and (M) gives $\phi(p)\le\phi(1)=1$. Conversely choose functionals $\ell_a:V_a\to\mathbb C$ with $\ell_a(v_a)=1$; then $(\bigotimes_a\ell_a)p=1$, so $\phi(p)\ge1$. Hence $\phi(p)=1$ for every nonzero product vector, whatever its norm. Scalars are absorbed in the same way: $cp$ with $c\ne0$ is again a nonzero product vector ($v_A\mapsto cv_A$). The proof only needs the inequality $\phi(p)\le1$, which uses (M) and $\phi(1)=1$ alone.

Product vectors over $A,B,C$ versus over $S$. Let $V_a=\mathbb Ce_a$ for $a\notin\{A,B,C\}$. Every vector of $\bigotimes_{a\in S}V_a$ is $U'\otimes\bigotimes_{a\notin\{A,B,C\}}e_a$ with $U'\in V_A\otimes V_B\otimes V_C$, and this identification is linear. A three-party product $x\otimes y\otimes z$ corresponds to $x\otimes y\otimes z\otimes\bigotimes e_a$, which is a product vector on $S$. So a three-party decomposition of $U'$ into $R$ product terms is a decomposition of $U$ into $R$ product vectors on $S$; conversely every product vector on $S$ in this space is (up to moving a scalar) of that form. Hence $R_S(U)=R_{ABC}(U')$, and the "three-party" qualifier in the Statement is harmless.

The same holds for powers: $U^{\otimes N}$ on $S$ has factor $V_a^{\otimes N}$, still one-dimensional, at $a\notin\{A,B,C\}$, and its $A,B,C$ part is the party-wise (Kronecker) power $U'^{\otimes N}$. So $R(U^{\otimes N})$ is the same number in both readings, and by (Mult) $\phi(U^{\otimes N})=\phi(U)^N$.

### 4. Check (2): subadditivity / bound $\phi\le R$

Two independent derivations, both from the axioms.

(a) Sum in a common space (P2 of the analysis). For $u,v\in\bigotimes_aV_a$, $u\oplus v\in\bigotimes_a(V_a\oplus V_a)$ is $(\bigotimes\iota^1_a)u+(\bigotimes\iota^2_a)v$ with the summand inclusions. With $L_a(x,y)=x+y$ we have $L_a\iota^1_a=L_a\iota^2_a=\mathrm{id}$, so $(\bigotimes_aL_a)(u\oplus v)=u+v$ exactly (no cross terms, since each of $u\oplus v$'s two pieces lies in one block). By (M) and (Add), $\phi(u+v)\le\phi(u)+\phi(v)$. The direct sum is taken at all parties, including the one-dimensional ones, which become two-dimensional and are mapped back by $L_a$; this is fine because restrictions may change dimensions.

(b) Unit tensor. $\langle R\rangle:=1\oplus\cdots\oplus1$ ($R$ copies) has $\phi(\langle R\rangle)=R$ by (Add). If $U=\sum_{i\le R}p_i$ with $p_i=\bigotimes_av^{(i)}_a$, the maps $L_a:\mathbb C^R\to V_a$, $e_i\mapsto v^{(i)}_a$ send $\langle R\rangle=\sum_i\bigotimes_ae_i$ to $U$. So $U$ is a restriction of $\langle R\rangle$ and $\phi(U)\le R$.

Either way: if $U$ is a sum of $R$ product vectors on $S$, then $\phi(U)\le R$.

### 5. Check (3): from rank to asymptotic rank

If $U=0$ both sides are $0$. Otherwise, for each $N\ge1$, take a decomposition of $U^{\otimes N}$ into $R(U^{\otimes N})$ product vectors (three-party, hence on $S$ by Section 3). By Section 4 and (Mult), $\phi(U)^N=\phi(U^{\otimes N})\le R(U^{\otimes N})$, so $\phi(U)\le R(U^{\otimes N})^{1/N}$ for every $N$.

The limit in the definition of $\tilde R$ exists: $R(X\otimes Y)\le R(X)R(Y)$ (products of product vectors are product vectors), so $N\mapsto\log R(U^{\otimes N})$ is subadditive and finite, and Fekete gives $\lim_NR(U^{\otimes N})^{1/N}=\inf_NR(U^{\otimes N})^{1/N}$. A bound valid for every $N$ passes to the infimum: $\phi(U)\le\tilde R(U)$. The card's proof says "take $N$-th roots and the limit", which is this argument; it does not mention existence of the limit, but that is part of the definition in S41561 and is standard.

Border rank. Not used: the argument works with honest rank for every $N$, and the definition of $\tilde R$ uses rank. (Asymptotic rank equals asymptotic border rank anyway, but the proof does not need it, nor monotonicity of $\phi$ under degeneration.)

### 6. Check (4): clauses (i) and (ii)

(i) In S41568, $\psi$ is an $n$-qubit vector split into registers $A,B,C$, read on $S$ with one-dimensional factors elsewhere (S41561). So the main claim applies: $2^{-n/3}\phi(\psi)>1$ means $\phi(\psi)>2^{n/3}$, hence $\tilde R(\psi)\ge\phi(\psi)>2^{n/3}$, where $\tilde R$ is taken with respect to the same register split. Correct; the EPR hypothesis of S41568 is not used.

(ii) S41565 asserts the existence of $S$, $\phi$, $j\ge1$ and $\Psi\in V_j$ with $\phi(\Psi)>2^j$. By S41561, $V_j$ has $V_A=V_B=V_C=(\mathbb C^2)^{\otimes j}\cong\mathbb C^{2^j}$ and one-dimensional factors elsewhere. Under this identification (local linear isomorphisms, which preserve $R$ of every tensor power and hence $\tilde R$), $\Psi$ is a tensor in $(\mathbb C^d)^{\otimes3}$, $d=2^j$, and the main claim gives $\tilde R(\Psi)\ge\phi(\Psi)>2^j=d$. Correct; only the existence part of S41565 is used, not its EPR bound. Clause (ii) is conditional ("if S41565 holds") and S41572 proves exactly the implication.

### Notes

- The Statement follows from the four axioms of S41561 alone; the proof in the Description and in Section 5 of the analysis is complete, with the small omissions (product vectors on $S$ versus over $A,B,C$; existence of the limit) filled in above. Both are routine.
- $\phi=1$ on every nonzero product vector regardless of norm or scalar, because restriction uses arbitrary linear maps.
- The "Why it matters" part of the Description (extended asymptotic rank conjecture, $\tilde R\le d^{2\omega/3}$, the cap on S41569) is not part of the Statement and was not judged. Clause (ii) is a sound reason to treat S41565's OpenAI inputs with care: if they hold, a $d\times d\times d$ tensor with $\tilde R>d$ exists.
- Card metadata: `uses` lists S41561, S41568; clause (ii) also depends on the Statement of S41565, which is in `related`. Since (ii) is phrased as a conditional, citing it in `related` is acceptable, but the coordinator may prefer to add S41565 to `uses`.

Verdict: Correct

# 02-referee-s41573

## Referee report: S41573

Referee: independent, fresh context. Judged: the `## Statement` of S41573.

### Statement under review

For $\psi\in\mathrm{Sym}_n$ split into registers of $n_A\le n_B\le n_C$ qubits: tensor rank over $A,B,C$ at most $(n_A+1)(n_B+1)\le(n/3+1)^2$; for $D^n_k$ at most $\binom{k+2}2$. Hence for $n\ge18$ and every spectral point $\phi$ as in S41568, $2^{-n/3}\phi(\psi)\le2^{-n/3}(n/3+1)^2<1$, and $2^{-nN/3}\phi(\psi^{\otimes N})<1$ for every $N\ge1$ and every per-copy split. On $T^{\otimes n}$, $\phi=1$.

Sources read: the card S41573, Section 6 of `attacks/round64-spectral-point/01-liu-zhou-analysis.md` (and Sections 1, 2, 5 for (P1), (P2), Lemma 2.1, Prop. 5.1), cards S41561, S41568, S41572, S0300, S0004.

### Definitions used

- S0300: $\delta_{m,k}=\sum_{|x|=k}|x\rangle$ and $\mathrm{Sym}_m=\mathrm{span}\{\delta_{m,k}:0\le k\le m\}$. So every $\psi\in\mathrm{Sym}_n$ is $\sum_{k=0}^nx_k\delta_{n,k}$.
- S0004: $D^n_k\propto\delta_{n,k}$.
- S41561: a split $n=n_A+n_B+n_C$ makes $\psi$ a tensor with $V_A=(\mathbb C^2)^{\otimes n_A}$ etc. and one-dimensional factors at other parties; $R(U)$ is the least number of product vectors summing to $U$. The split is by sets of qubits; nothing requires contiguous blocks.

### Check 1: decomposition of $\delta_{n,k}$

Write $x=(x_A,x_B,x_C)$ according to the registers; $|x|=|x_A|+|x_B|+|x_C|$. Grouping the sum over $|x|=k$ by $(a,b,c)=(|x_A|,|x_B|,|x_C|)$:
$$\delta_{n,k}=\sum_{a+b+c=k,\ a,b,c\ge0}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes\delta_{n_C,c},$$
with the convention $\delta_{m,j}=0$ for $j>m$ (no $x_A$ of that weight exists, so the term is genuinely absent from the left side, and writing it as a zero term is harmless). This is valid for any partition of the qubit positions, contiguous or not, because $\delta_{n,k}$ is permutation invariant (in fact the identity only uses that weight is additive over a partition). The number of $(a,b,c)\in\mathbb Z_{\ge0}^3$ with $a+b+c=k$ is $\binom{k+2}2$; zero terms only lower the count. Each term is a product vector over $A,B,C$. Since $R$ is invariant under nonzero scalars, $R(D^n_k)\le\binom{k+2}2$. Confirmed.

### Check 2: rank of a general symmetric $\psi$

$\psi=\sum_kx_k\delta_{n,k}=\sum_{a=0}^{n_A}\sum_{b=0}^{n_B}\delta_{n_A,a}\otimes\delta_{n_B,b}\otimes w_{a,b}$ with $w_{a,b}=\sum_{c=0}^{n_C}x_{a+b+c}\delta_{n_C,c}$. Every index $a+b+c\le n$, so $x_{a+b+c}$ is defined; exchanging the sums is a finite rearrangement. Each of the $(n_A+1)(n_B+1)$ summands is a product vector (or zero), so $R(\psi)\le(n_A+1)(n_B+1)$. Confirmed.

Inequality. Since $n_C$ is the largest of three numbers summing to $n$, $n_C\ge n/3$, so $n_A+n_B=n-n_C\le2n/3$. AM-GM on $x+1,y+1$: $(x+1)(y+1)\le\big(\tfrac{x+y}2+1\big)^2$, and the right side is increasing in $x+y\ge0$, so $(n_A+1)(n_B+1)\le(n/3+1)^2$. Confirmed.

Labels. The statement names the registers so that $n_A\le n_B\le n_C$. For a split in which the labels $A,B,C$ are not in increasing order of size, the same grouping over the two smallest registers gives the same bound, since $R$ does not depend on which party is called what. So the rank bound $(m_1+1)(m_2+1)\le(n/3+1)^2$, with $m_1\le m_2$ the two smallest register sizes, holds for every split. Unbalanced splits are covered: the two smallest registers always total at most $2n/3$, so the case "$n_A+n_B>2n/3$" raised in the brief cannot occur once one groups by the two smallest registers.

### Check 3: $\phi \le$ tensor rank, normalisation of S41568

Directly from the axioms of S41561 (no need for S41572, which is itself unrefereed):

- (P1) A nonzero product vector $u=\bigotimes_au_a$ on $S$ is the restriction of the scalar tensor $1$ by $L_a:\mathbb C\to V_a$, $1\mapsto u_a$, so $\phi(u)\le\phi(1)=1$; conversely $1$ is a restriction of $u$ by functionals $\ell_a$ with $\ell_a(u_a)=1$, so $\phi(u)=1$. Likewise $\phi(cU)=\phi(U)$ for $c\ne0$.
- (P2) For $U,V$ in the same $\bigotimes_aV_a$, $U\oplus V\in\bigotimes_a(V_a\oplus V_a)$ has $U$ in the block $\bigotimes_a(V_a\oplus0)$ and $V$ in $\bigotimes_a(0\oplus V_a)$; applying $L_a(x,y)=x+y$ at every party gives $U+V$, with no cross terms. So $\phi(U+V)\le\phi(U)+\phi(V)$.

A decomposition of $U$ into $R$ product vectors over $A,B,C$ is a decomposition into product vectors on $S$ (one-dimensional factors elsewhere), so $\phi(U)\le R(U)$ (with $\phi(0)=0$ for the zero case). This is also the $N=1$ case of S41572's proof. Confirmed.

Normalisation of S41568. Its statement fixes an arbitrary split of the $n$ qubits into registers $A,B,C$ ("let $n$ qubits be split into registers $A,B,C$"), with no size condition, and the factor is $2^{-n/3}$ with $n$ the total number of qubits. Its Description says the paper's case is $j$ qubits per register and the unbalanced case has the same proof; I agree (the Bravyi–Fattal–Gottesman count $2e+3g\le n$ does not use register sizes). So S41573 must cover all splits, and by Check 2 it does. Note also that $\phi(\psi)\le(n/3+1)^2$ holds for every spectral point, without the hypothesis $\phi(E_{ab})\le2^{2/3}$; the hypothesis is only needed to make $2^{-n/3}\phi$ a lower bound on $\chi$.

### Check 4: the inequality $(t+1)^2 < 2^t$ and the splits

Let $f(t)=t\ln2-2\ln(t+1)$. Then $f'(t)=\ln2-2/(t+1)>0$ for $t+1>2/\ln2\approx2.885$, so $f$ is increasing on $[6,\infty)$, and $f(6)=\ln(64/49)>0$. Hence $(t+1)^2<2^t$ for all real $t\ge6$. For $n\ge18$, $t=n/3\ge6$ (any $n$, not only multiples of $3$), so $2^{-n/3}(n/3+1)^2<1$. Combined with Checks 2 and 3, $2^{-n/3}\phi(\psi)\le2^{-n/3}(n/3+1)^2<1$ for every split, balanced or not. The threshold $18$ is not sharp (the crossing is between $t=5$, where $36>32$, and $t=5.5$), but the statement only claims sufficiency. Confirmed.

### Check 5: tensor powers

Any split of the $nN$ qubits of $\psi^{\otimes N}$ into $A,B,C$ induces a split of each copy $i$ into registers $A_i,B_i,C_i$ (possibly empty, possibly unbalanced, labels in any order). Write $\psi^{(i)}$ for copy $i$ read as a tensor with its induced split. After reordering qubits inside each register, an invertible local map under which $\phi$ is invariant (P1), the tensor $\psi^{\otimes N}$ is the party-wise product $\psi^{(1)}\otimes\cdots\otimes\psi^{(N)}$ of S41561. Multiplicativity gives $\phi(\psi^{\otimes N})=\prod_i\phi(\psi^{(i)})$, and Checks 2 to 4 give $\phi(\psi^{(i)})\le(n/3+1)^2<2^{n/3}$ for each $i$, whatever its split. Hence $2^{-nN/3}\phi(\psi^{\otimes N})<1$. (Equivalently, without multiplicativity: $R(\psi^{\otimes N})\le\prod_iR(\psi^{(i)})\le(n/3+1)^{2N}$.) So "every way of splitting each copy" in fact covers every split of the $nN$ qubits, since every such split is copy by copy. Unbalanced per-copy splits are handled by the two-smallest-register bound of Check 2; nothing exceeds $(n/3+1)^2$ per copy. Confirmed.

### Check 6: the $T^{\otimes n}$ sentence

$|T\rangle$ is a nonzero single-qubit vector (S0001), so for any split $T^{\otimes n}$ is, after reordering qubits inside registers, $T^{\otimes n_A}\otimes T^{\otimes n_B}\otimes T^{\otimes n_C}$, a nonzero product vector over $A,B,C$. By (P1), $\phi(T^{\otimes n})=1$ for every $n$, every split and every spectral point. Confirmed. (So S41568 applied to $T^{\otimes n}$ gives only $\chi\ge2^{-n/3}$; the statement does not claim more.)

### Notes

- The statement's ordering $n_A\le n_B\le n_C$ is a naming convention; the rank bound and the vacuity conclusion hold for every assignment of sizes to labels (Check 2). A careful reader might want "every split" said explicitly in the first clause, but the tensor-power clause says it and the argument covers it; no gap.
- The card cites S41572 for $\phi\le$ rank. S41572 is unrefereed, but the needed step ($N=1$) follows in two lines from the S41561 axioms (Check 3), so the dependency is harmless.
- Not checked and not needed: anything about the Reading paragraph of the card (conversion S41569, S41574), which is outside the Statement.
- Minor: the bound $(n_A+1)(n_B+1)$ for $\psi$ and $\binom{k+2}2$ for $D^n_k$ are both upper bounds; neither is claimed sharp.

Verdict: Correct
