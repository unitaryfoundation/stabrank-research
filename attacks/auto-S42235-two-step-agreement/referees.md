# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s43940

## 01-referee-S43940

Fresh-context referee of the lemma S43940 (two-step agreement for label-cube decodings). Proof read: `README.md`, section "# 01-agreement" (Lemma A). Date 2026-12-03.

### Statement versus proof

The card's Statement and Lemma A agree word for word in substance. Both define $\eta$ as the probability, under a $\frac34$-coupled pair, of the event $\exists i\in\mathrm{Agr}(\ell,\ell'):u(\ell)_i\ne u(\ell')_i$. Both conclude that some $c_1,\dots,c_n:\{X,Y\}\to\mathbb F_2$ have $\Pr_\ell[\exists i:u(\ell)_i\ne c_i(\ell_i)]\le4\eta$. Nothing in the proof depends on $n$, and $u$ is an arbitrary map.

### Step 1: independent pairs

1. Law of $(\ell,\ell^1)$. Fix $i$ and condition on $\ell_i$. Since $\ell^*_i$ is uniform and independent of $\ell_i$, $\ell^*_i=\ell_i$ with probability $\frac12$, and then $\ell^1_i=\ell_i$. Otherwise the fair coin gives $\ell^1_i=\ell_i$ with probability $\frac12$. So $\Pr[\ell^1_i=\ell_i\mid\ell_i]=\frac34$, whatever $\ell_i$ is. The triples $(\ell_i,\ell^*_i,\text{coin}_i)$ are independent over $i$, so given $\ell$ the agreement indicators are independent across $i$. Hence $(\ell,\ell^1)$ is $\frac34$-coupled exactly as defined in the Statement. Checked.
2. Symmetry. The construction is invariant under exchanging $\ell$ and $\ell^*$ (the coin chooses between the two values, and a fair coin is symmetric). So $(\ell^*,\ell^1)$ is $\frac34$-coupled as well. Checked.
3. Ordering. $\eta$ is defined with an ordered pair, but the failure event is symmetric in $(\ell,\ell')$, so the pair $(\ell^1,\ell^*)$ fails with probability exactly $\eta$. Checked.
4. No independence between the two steps is needed: the two failure events each have probability $\eta$ under their marginal law, and the union bound gives $2\eta$. Checked.
5. Transitivity. On $A=\mathrm{Agr}(\ell,\ell^*)$ we have $\ell^1=\ell=\ell^*$, so $A\subseteq\mathrm{Agr}(\ell,\ell^1)\cap\mathrm{Agr}(\ell^1,\ell^*)$. If both links hold, then $u(\ell)_i=u(\ell^1)_i=u(\ell^*)_i$ for every $i\in A$. Checked.

Conclusion: $\Pr_{\ell,\ell^*\text{ indep.}}[u(\ell)\ne_{\mathrm{Agr}(\ell,\ell^*)}u(\ell^*)]\le2\eta$.

### Step 2: reference and complement

6. $\mathbb E_m\beta(m)$ equals the probability in step 1 with $\ell^*=m$, so it is at most $2\eta$. Checked.
7. $m\mapsto\bar m$ is a bijection of $\Lambda$, so $\bar m$ is uniform and $\mathbb E_m\beta(\bar m)\le2\eta$. Averaging gives some $m$ with $\beta(m)+\beta(\bar m)\le4\eta$. Checked.
8. $c_i$ is well defined on both labels since $\{m_i,\bar m_i\}=\{X,Y\}$. Checked.
9. Partition. For every $\ell$ and $i$, $\ell_i$ equals exactly one of $m_i,\bar m_i$, so $\mathrm{Agr}(\ell,m)$ and $\mathrm{Agr}(\ell,\bar m)$ partition $[n]$. If $\ell_i=m_i$ and $u(\ell)=_{\mathrm{Agr}(\ell,m)}u(m)$, then $u(\ell)_i=u(m)_i=c_i(m_i)=c_i(\ell_i)$, and likewise on the other part. Checked.
10. Union bound: the failure probability is at most $\beta(m)+\beta(\bar m)\le4\eta$. Checked.

### Small cases by hand

- $n=1$. $\mathrm{Agr}$ is empty or equal to $\{1\}$ with $\ell'=\ell$, so $\eta=0$. The lemma asks for $c_1$ with zero error, and $c_1=u(\cdot)_1$ works. Consistent.
- $n=2$, $u(XX)=(1,1)$ and $u=0$ elsewhere. The failure event needs exactly one of $\ell,\ell'$ to be $XX$, together with a nonempty agreement set, so $\eta=2\cdot\frac14\cdot\frac38=\frac3{16}$. The section $c=0$ errs with probability $\frac14\le\frac34$. Consistent.

### Gaps

None. The proof is complete and elementary, and the constant $4$ holds for every $n$.

Verdict: Correct

# 02-referee-s43941

## 02-referee-S43941

Fresh-context referee of the theorem S43941 (LIN$_D$ with $K=25$). Proof read: `README.md`, section "# 02-lin-d" (Theorem B). It uses Lemma A = S43940, refereed in `referees.md#01-referee-s43940`. Date 2026-12-03.

### Statement versus S42235

The setup paragraph of S43941 is the same as that of S42235: $D$, $p_D$, $\mu$, $\epsilon(s)$, and the definition of a character with $c_j(I)=1$. The conclusion, "for every $n$ and every $s:D\to\{\pm1\}$ some character $\chi$ has $\Pr_{p_D}[s\ne\chi]\le25\,\epsilon(s)$", is the conjecture with the constant $K=25$ instantiated. Checked.

### Step 0: $\mu$ as an average of cube tests

1. Per coordinate, with $a=\ell_i$ uniform on $\{X,Y\}$ and $(x_i,y_i)$ uniform, the values $(0,0),(0,1),(1,0),(1,1)$ give $(I,I,I),(I,a,a),(a,I,a),(a,a,I)$. The last uses $x_i+y_i=0$. So $(I,I,I)$ has probability $\frac14$ and each of the six others has probability $\frac14\cdot\frac12=\frac18$. Coordinates are independent, so the triple has law $\mu$. Checked.
2. $P(\ell,x)$ is $I$ with probability $\frac12$ and $X$, $Y$ with probability $\frac14$ each, independently over coordinates. So it has law $p_D$. Checked.
3. Hence $\epsilon(s)=\mathbb E_\ell\epsilon_\ell$, with $\epsilon_\ell$ the uniform BLR rejection probability of $f_\ell$ on $\mathbb F_2^n$. Checked.

### Step 1: BLR

4. $\Pr[f(x)f(y)f(x+y)=-1]=\frac12(1-\sum_v\hat f(v)^3)$. With $M=\max_v\hat f(v)$, $\hat f(v)^3\le M\hat f(v)^2$ holds for every $v$, whatever the sign of $M$, so $\sum\hat f^3\le M$ by Parseval. Hence $M\ge1-2\epsilon_\ell$, and the maximiser $u(\ell)$ has $\delta_\ell=\frac12(1-M)\le\epsilon_\ell$. This holds even when $\epsilon_\ell>\frac12$, for example for $f\equiv-1$, where $\epsilon_\ell=\delta_\ell=1$. Checked.

### Step 2: the coupled agreement test

5. Law of $(\ell',x)$. Given $x_i=1$, $\ell'_i=\ell_i$ is uniform; given $x_i=0$, $\ell'_i$ is fresh and uniform. So $(\ell',x)$ is a uniform independent pair, and also $(\ell,x)$ is. Hence $\Pr[f_{\ell'}(x)\ne(-1)^{u(\ell')\cdot x}]=\mathbb E\delta_{\ell'}\le\epsilon$, and likewise for $\ell$. Checked.
6. $P(\ell',x)=P(\ell,x)$, since the two label vectors agree on $\mathrm{supp}\,x$. So if $(-1)^{u(\ell)\cdot x}\ne(-1)^{u(\ell')\cdot x}$, one of the two decodings errs at $x$. The union bound gives at most $2\epsilon$. Checked.
7. The $\frac34$-coupling. The per-coordinate triples $(\ell_i,x_i,\ell'_i)$ are independent over $i$. Given $\ell_i$, $\Pr[\ell'_i=\ell_i]=\frac12+\frac12\cdot\frac12=\frac34$. So $(\ell,\ell')$ has exactly the law in S43940. Checked.
8. $S$ given $(\ell,\ell')$. By the independence in item 7, the conditional law factorises over $i$. If $\ell_i\ne\ell'_i$, then $x_i=0$. If $\ell_i=\ell'_i=b$, then $\Pr[x_i=1\mid\ell_i=\ell'_i=b]=\frac{\frac12\cdot\frac12}{\frac12\cdot\frac34}=\frac23$, the same for both values of $b$. So $S$ is a $\frac23$-random subset of $\mathrm{Agr}(\ell,\ell')$. Checked.
9. Conditional independence of $w$ and $S$. $u$ is a fixed map, so $w$ is a function of $(\ell,\ell')$, and item 8 is the law of $S$ given $(\ell,\ell')$. Since $S\subseteq\mathrm{Agr}$, $(u(\ell)+u(\ell'))\cdot x=w\cdot1_S$. Checked.
10. Parity detection. For $k$ independent bits, each $1$ with probability $p$, the parity is odd with probability $\frac12(1-(1-2p)^k)$. With $p=\frac23$ this is $\frac12(1-(-\frac13)^k)$: $\frac23$ at $k=1$, $\frac49$ at $k=2$, $\frac{14}{27}$ at $k=3$. In general it is at least $\frac12(1-\frac19)=\frac49\ge\frac13$. So the claimed bound $\frac13$ is valid, with room to spare. Checked.
11. Hence $\frac13\Pr[w\ne0]\le\Pr[w\cdot1_S=1]\le2\epsilon$, and $\eta=\Pr[w\ne0]\le6\epsilon$. This $\eta$ is the quantity of S43940, because the pair has the right law (item 7). Checked.

### Step 3: the global character

12. S43940 gives $c$ with $\Pr_\ell[u(\ell)\ne c(\ell)]\le4\eta\le24\epsilon$. Checked.
13. $\chi_i(I)=1$ and $\chi_i(a)=(-1)^{c_i(a)}$ is a character in the sense of the Statement, and $\chi(P(\ell,x))=\prod_{i:x_i=1}(-1)^{c_i(\ell_i)}=(-1)^{c(\ell)\cdot x}$. Checked.
14. $\Pr_{p_D}[s\ne\chi]=\Pr_{\ell,x}[f_\ell(x)\ne(-1)^{c(\ell)\cdot x}]$ by item 2. If $f_\ell(x)$ differs from $(-1)^{c(\ell)\cdot x}$, then either $f_\ell(x)\ne(-1)^{u(\ell)\cdot x}$ or $u(\ell)\ne c(\ell)$. The bound is $\epsilon+24\epsilon=25\epsilon$. Checked.

### Small cases by hand

- $n=1$, $s(I)=-1$, $s(X)=s(Y)=1$. Every triple in the support of $\mu$ has an odd number of $I$'s, so $\epsilon=1$. The distance to the character $1$ is $\frac12\le25$. Consistent.
- $n=1$, $s(X)=-1$, $s(I)=s(Y)=1$. Every triple has an even number of $X$'s, so $\epsilon=0$, and $s$ is the character with $c(X)=-1$. Consistent.

### Remarks (not gaps)

- The detection bound can be $\frac49$ instead of $\frac13$, which gives $\eta\le\frac92\epsilon$ and $K=19$. The card's constant $25$ is valid as stated.
- No step uses $n$; the constant is uniform.

### Gaps

None.

Verdict: Correct

# 03-referee-s43942

## 03-referee-S43942

Fresh-context referee of the theorem S43942 (STAB with $K=152$). Proof read: Corollary C in `README.md`, section "# 02-lin-d", together with the reduction S42237 (`attacks/auto-S41800-pauli-distribution-stability/README.md`, section 02). S43941 is refereed in `referees.md#02-referee-s43941`, and the lemma S43940 that it uses in `referees.md#01-referee-s43940`. Date 2026-12-03.

### Statement versus S42236

1. S42236 reads: there is a constant $K$ such that, for every $n$ and every unit $f$, some Pauli string $Q$ has $1-|\langle f|QT^{\otimes n}\rangle|^2\le K\cdot\frac12\sum_P|\Xi_f(P)-\Xi_{T^{\otimes n}}(P)|$, with $\Xi_f$ as in S42234. The Statement of S43942 is this inequality with $K=152$, for every $n$ and every unit $f$. It refers to the same $\Xi_f$, the same sum over all $4^n$ Pauli strings, and the same total variation. Checked.

### Hypothesis of S42237 versus what S43941 supplies

2. S42237 assumes "[[S42235]] holds with constant $K$", which means that for every $n$ and every $s:D\to\{\pm1\}$ some character $\chi$ has $\Pr_{p_D}[s\ne\chi]\le K\epsilon(s)$. The proof file spells this out as LIN$_D(K)$. S43941 states exactly this with $K=25$, with the same $D$, $p_D$, $\mu$, $\epsilon$ and the same class of characters, for every $n$. Checked.
3. Characters. The reduction needs the character to be a commutation sign $\chi_Q$ of a Pauli string. On one qubit, the pairs $(c(X),c(Y))$ equal to $(+,+),(-,-),(+,-),(-,+)$ come from $Q_j=I,Z,X,Y$. So every character in the sense of S42235 and S43941 is some $\chi_Q$. Checked.
4. Use of the hypothesis. Step 4 of the reduction applies LIN$_D(K)$ to one specific sign pattern: $s_P=\mathrm{sign}\langle P\rangle_f$ on $D$, with $+1$ where the expectation vanishes. This is a function $D\to\{\pm1\}$, which S43941 covers. No other property of the character, and no condition on $n$ or $s$, is used. Checked.
5. Side conditions. The reduction uses $t\le1$, which holds for a total variation distance, and $K\ge0$, which holds for $K=25$. Checked.

### Arithmetic

6. S42237 gives $|\langle f|QT^{\otimes n}\rangle|^2\ge1-(2+3K)t-2\sqrt2Kt^{3/2}\ge1-(2+6K)t$. The second inequality uses $t^{3/2}\le t$ and $3+2\sqrt2\approx5.83<6$. With $K=25$, $2+6\cdot25=152$. Rearranged, $1-|\langle f|QT^{\otimes n}\rangle|^2\le152\,t$, which is the Statement. Checked.

### Spot-check of the reduction (refereed, not re-refereed)

7. I re-read the four steps of S42237 to make sure it uses LIN$_D$ only in the form above. The steps are: Bhattacharyya $\ge1-t$; $\mathrm{tr}\,O_s^3\ge1-3t-2\sqrt2t^{3/2}$; $\mathrm{tr}\,O_s^3=1-2\epsilon(s)$; closing with $\mathrm{BC}-F_Q\le p(B)+\Xi_f(B)\le2p(B)+t$. Here $p(B)$ is $\Pr_{p_D}[B]$, because $p=\Xi_{T^{\otimes n}}$ restricted to $D$ is $p_D$ and vanishes off $D$. This matches the probability in S43941. I found no mismatch.

### Uniformity

8. Neither S43941 nor S42237 uses $n$ in its constants, so $152$ holds for every $n$. Checked.

### Remarks (not gaps)

- The description's claim "improves $2n$ once $n>76$" compares with the cruder form $2nt$ of S42234; S42234's sharper $2\sum_jt_j$ can be smaller. This is description only, not part of the Statement.
- `uses: [S42234, S42237, S43941]` is complete: S42234 supplies the definition of $\Xi_f$, S42237 the reduction, and S43941 the hypothesis.

### Gaps

None. The corollary is a direct instantiation of a refereed reduction with a hypothesis that S43941 proves exactly.

Verdict: Correct
