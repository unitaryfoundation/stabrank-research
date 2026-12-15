# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s47915

## Referee report 01 on S47915 (sectors of the partial-swap characters)

Card: `ledger/cards/S47915-sectors-of-the-partial-swap-characters.md`, title "Sectors of the partial-swap characters - every sector of Bell labels has between 1 and 2 2^(2k-r) labels and gives I = 2^r U U^T - sum of signed swaps". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 2, against the manuscript (Lemma "sector" and the paragraph after it). Referee: an independent session with no part in the proof. The Statement was judged as written.

### 1. My own derivation

Notation of the card. $a=(x,y)$, $p(a)=x*y$, $B_a=2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle$.

**(a), orthonormal basis.** $B_{x,y}$ is supported on the $2^k$ basis states $|b,b'\rangle$ with $b+b'=x$, so $\langle B_{x,y},B_{x',y'}\rangle=0$ for $x\ne x'$. For $x=x'$, $\langle B_{x,y},B_{x,y'}\rangle=2^{-k}\sum_b(-1)^{b\cdot(y+y')}=[y=y']$. These are $4^k$ orthonormal real vectors in a space of dimension $4^k$, hence a basis.

**(a), eigenvalue.** $S_d$ exchanges, at each position $i$ with $d_i=1$, bit $i$ of the first register with bit $i$ of the second. On $|b,b+x\rangle$: at such a position the pair $(b_i,b_i+x_i)$ becomes $(b_i+x_i,b_i)$, elsewhere nothing changes. So $S_d|b,b+x\rangle=|b',b'+x\rangle$ with $b'=b+d*x$ (second register: $b+x+d*x=b'+x$). Hence
$$S_dB_a=2^{-k/2}\sum_{b'}(-1)^{(b'+d*x)\cdot y}|b',b'+x\rangle=(-1)^{(d*x)\cdot y}B_a,$$
and $(d*x)\cdot y=\sum_id_ix_iy_i=d\cdot p(a)$. This holds for every $d\in\mathbb F_2^k$, not only $d\in D$.

**(b).** $v\mapsto G^{\mathsf T}v$ is a bijection $\mathbb F_2^r\to D$ because the rows of $G$ are a basis, so $\sigma_s$ is well defined and is a character; $\sigma_s(0)=1$. Put $\Pi_s=2^{-r}\sum_{d\in D}\sigma_s(d)S_d$. With $d=G^{\mathsf T}v$, $d\cdot p(a)=v\cdot Gp(a)$, so by (a)
$$\Pi_sB_a=2^{-r}\sum_{v\in\mathbb F_2^r}(-1)^{v\cdot(s+Gp(a))}B_a=[Gp(a)=s]\,B_a .$$
So $\Pi_s$ is diagonal in the orthonormal basis $(B_a)$ with eigenvalue $1$ on $\mathcal S_s$ and $0$ elsewhere, and $|\mathcal S_s|=\operatorname{tr}\Pi_s=2^{-r}\sum_{d\in D}\sigma_s(d)\operatorname{tr}S_d$.

$\operatorname{tr}S_d$ counts the basis states $|p,q\rangle$ fixed by the permutation: $p_i=q_i$ on the support of $d$, free elsewhere, so $2^{|d|}4^{k-|d|}=2^{2k-|d|}$. Therefore
$$|\mathcal S_s|\le2^{-r}\sum_{d\in D}2^{2k-|d|}=M\Bigl(1+\sum_{d\ne0}2^{-|d|}\Bigr)\le2M .$$
Lower bound: take $x=1^k$; then $p(a)=y$, and $G$ has rank $r$, so $y\mapsto Gy$ is onto $\mathbb F_2^r$ and $Gy=s$ has a solution. So $|\mathcal S_s|\ge1$ (in fact $\ge2^{k-r}$). The sets $\mathcal S_s$, $s\in\mathbb F_2^r$, partition the $4^k$ labels into $2^r$ classes, so the smallest class has at most $4^k/2^r=M$ elements.

**(c).** The nonzero columns of $U_s$ are orthonormal and there is at least one, so $U_s^{\mathsf T}U_s$ is a nonzero diagonal $0/1$ matrix and $\|U_s\|_{op}=1$. $U_sU_s^{\mathsf T}=\sum_{a\in\mathcal S_s}B_aB_a^{\mathsf T}$, which is the orthogonal projector on the span of these real orthonormal vectors, i.e. $\Pi_s$. Then $2^r\Pi_s=S_0+\sum_{d\ne0}\sigma_s(d)S_d$ with $S_0=I$ gives the identity. $U_s$ is real because the $B_a$ are.

Every step of Section 2 of the notes agrees with this derivation. I found no step that I had to repair.

### 2. Computation

My own script (pure Python, exact integer arithmetic on $2^{k/2}B_a$, not derived from `verify_rates.py`; kept outside the repository in the session scratch directory as `referee01/check_sectors.py`, run through `scripts/run_capped.py --gib 2 --floor 10`, peak 0.02 GiB). For each case it checks: $\langle B_a,B_{a'}\rangle=[a=a']$ for all pairs; $S_dB_a=(-1)^{d\cdot p(a)}B_a$ for all $d\in\mathbb F_2^k$ and all $a$, with $S_d$ applied as a permutation of positions; the sizes of all sectors; and the identity (c) entry by entry for every $s$, with $S_d$ built as a permutation matrix.

| $k$ | basis of $D$ | $\sum_{d\ne0}2^{-\lvert d\rvert}$ | $M$ | sector sizes | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|
| 1 | none ($r=0$) | 0 | 4 | 4 | ok | ok | ok |
| 1 | 1 | 0.5 | 2 | 1, 3 | ok | ok | ok |
| 2 | none ($r=0$) | 0 | 16 | 16 | ok | ok | ok |
| 2 | 11 | 0.25 | 8 | 6, 10 | ok | ok | ok |
| 2 | 10 | 0.5 | 8 | 4, 12 | ok | ok | ok |
| 3 | 110, 011 | 0.75 | 16 | 12, 12, 12, 28 | ok | ok | ok |
| 3 | 100 | 0.5 | 32 | 16, 48 | ok | ok | ok |
| 3 | 111 | 0.125 | 32 | 28, 36 | ok | ok | ok |
| 4 | 1100, 0011 | 0.5625 | 64 | 36, 60, 60, 100 | ok | ok | ok |
| 4 | 1110, 0111 | 0.5 | 64 | 48, 48, 64, 96 | ok | ok | ok |
| 2 | 10, 01 | 1.25 (condition violated) | 4 | 1, 3, 3, 9 | ok | $9>2M=8$ | ok |
| 3 | 100, 010, 001 | 2.375 (condition violated) | 8 | 1, 3, 3, 3, 9, 9, 9, 27 | ok | $27>2M=16$ | ok |

The sizes agree with the exact formula $|\mathcal S_s|=M\bigl(1+\sum_{d\ne0}\sigma_s(d)2^{-|d|}\bigr)$, e.g. $16(1+\tfrac34)=28$ and $16(1-\tfrac14)=12$ at $k=3$, $r=2$.

### 3. Remarks (none is a gap)

1. The weight condition $\sum_{d\ne0}2^{-|d|}\le1$ is used only for the upper bound $|\mathcal S_s|\le2M$ in (b). Parts (a), (c), the bound $|\mathcal S_s|\ge1$ and the existence of a sector with at most $M$ labels hold for every subspace $D$. The last two rows of the table show that the bound $2M$ does fail without the condition, so the hypothesis is not decorative.
2. The eigenvalue relation in (a) holds for every $d\in\mathbb F_2^k$; the card states it for $d\in D$, which is weaker and true.
3. $r=0$ is allowed by the Statement and is consistent: $\mathbb F_2^0$ has one element, $\mathcal S_s$ is the set of all $4^k=M$ labels, $U_s$ is the orthogonal matrix of all Bell vectors, and (c) reads $I=U_sU_s^{\mathsf T}$ with an empty sum. Checked at $k=1,2$.
4. The lower bound can be sharpened to $|\mathcal S_s|\ge2^{k-r}$ (labels with $x=1^k$), and with the weight condition to $|\mathcal S_s|\ge M(1-\sum_{d\ne0}2^{-|d|})$. Not needed.
5. $\sigma_s$ depends on $G$ and $s$ only through the functional $d\mapsto v\cdot s$; it is well defined because $v\mapsto G^{\mathsf T}v$ is injective. The card's phrase "the character $\sigma_s(G^{\mathsf T}v)=(-1)^{v\cdot s}$" is therefore legitimate.
6. $\|U_s\|_{op}=1$ needs $\mathcal S_s\ne\emptyset$, which is the lower bound of (b); the notes say so.

Verdict: Correct

# 01-referee-s47916

## Referee report 01 on S47916 (paired product test on two halves of a CCZ approximant)

Card: `ledger/cards/S47916-paired-product-test-on-two-halves-of-a-CCZ-approximant.md`, title "Paired product test - a stabilizer map sends a fault word Z^e CCZ^(2k) to a signed sum of Bell labels in the sector s + G z if its two halves have the same product shift z, and to zero otherwise". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 3, against the manuscript (Section "Reconstruction from a noisy CCZ state", subsections "The product test" and "Which shifts to protect"). [[S47915]] and [[S0001]] are taken as stated; only the notation of S47915 and its orthonormal vectors $B_a$ are used (the weight condition is excluded by the card and is indeed not used). Referee: an independent session with no part in the proof.

### 1. My own derivation

The Statement asks for the existence of a map $\Phi_{s,\xi,\pi,h}$, so the referee may accept the eight-step map of the notes as the definition and has to check (a), (b) for it, and (c) as a counting statement.

Index a computational basis state of the $6k$ qubits by $(x_j,y_j,t_j)_{j\le2k}$. Then $c_{2k}=2^{-3k}\sum(-1)^{g}|\cdot\rangle$ with $g=\sum_jx_jy_jt_j$, $C=CCZ^{\otimes2k}$ is the diagonal matrix $(-1)^g$, $c_{2k}=C|{+}\rangle^{\otimes6k}$, and $C^2=I$.

**Step 1 (twirl).** $CX^\xi C=X^\xi\,(X^\xi CX^\xi)\,C$, and $X^\xi CX^\xi$ is diagonal with entry $(-1)^{g(w+\xi)}$ at $w$. So $CX^\xi C=X^\xi\cdot\operatorname{diag}\bigl((-1)^{g(w+\xi)+g(w)}\bigr)$. For one triple, $(x+\xi_1)(y+\xi_2)(t+\xi_3)+xyt$ has degree at most $2$ in $(x,y,t)$ over $\mathbb F_2$, so the diagonal factor is a product of $CZ$ gates, $Z$ gates and a sign: a Clifford unitary. On a fault word: $Z^e$ commutes with $C$, so
$$CX^\xi C\,Z^eC|{+}\rangle^{\otimes6k}=CX^\xi Z^e|{+}\rangle^{\otimes6k}=(-1)^{\xi\cdot e}CZ^eX^\xi|{+}\rangle^{\otimes6k}=(-1)^{\xi\cdot e}Z^ec_{2k},$$
using $X^\xi Z^e=(-1)^{\xi\cdot e}Z^eX^\xi$ and $X|{+}\rangle=|{+}\rangle$.

**Step 2 (permutation).** The unitary that moves triple $j$ to place $\pi(j)$ fixes $c_{2k}$ (a tensor power over triples) and conjugates $Z^e$ to $Z^{\pi e}$ with $(\pi e)_{\pi(j)}=e_j$, the convention of the card. So the state is $(-1)^{\xi\cdot e}Z^{\pi e}c_{2k}$, the tensor product over the halves $i=1,2$ of
$$2^{-3k/2}\sum_{x,y,t\in\mathbb F_2^k}(-1)^{u_i\cdot x+v_i\cdot y+z_i\cdot t+t\cdot(x*y)}|x,y,t\rangle .$$

**Step 3 (Hadamards on $t$).** $H^{\otimes k}\sum_t(-1)^{t\cdot w}|t\rangle=2^{k/2}|w\rangle$ with $w=z_i+x*y$. Half $i$ becomes $2^{-k}\sum_{a=(x,y)}(-1)^{u_i\cdot x+v_i\cdot y}|x,y,p(a)+z_i\rangle$.

**Step 4 (compare the halves).** The CNOTs send $|w_1\rangle|w_2\rangle$ to $|w_1\rangle|w_1+w_2\rangle$ ($w_i\in\mathbb F_2^{3k}$), and $\langle0|^{\otimes3k}$ on the second half keeps $w_2=w_1$. Here $w_i=(x^{(i)},y^{(i)},p(a^{(i)})+z_i)$, so the surviving terms have $a^{(1)}=a^{(2)}=a$ and $p(a)+z_1=p(a)+z_2$, i.e. $z_1=z_2$. The result is
$$[z_1=z_2]\;2^{-2k}\sum_{a=(x,y)}(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}|x,y,p(a)+z_1\rangle .$$

**Step 5.** The projector on $\{q:Gq=s\}$ keeps the $a$ with $Gp(a)=s+Gz_1$, i.e. $a\in\mathcal S_{s+Gz_1}$; then $\langle{+}|^{\otimes k}|q\rangle=2^{-k/2}$ for every basis state $q$. Total scalar so far: $2^{-5k/2}$.

**Steps 6, 7, 8.** Step 6 sends $|x,y\rangle$ to $|x,y\rangle|h(x,y)\rangle$. Step 7: Hadamards on $y$ give $2^{-k/2}\sum_b(-1)^{b\cdot y}|x,b\rangle$; the CNOTs from the second register to the first give $|x+b,b\rangle$; the exchange gives $|b,b+x\rangle$. So $|x,y\rangle\mapsto B_{(x,y)}$, and the hash register is untouched. Step 8 removes $2^{-5k/2}$. This is formula (b) of the card, including the sign $(-1)^{\xi\cdot e}$ (with the unpermuted $e$, since the twirl comes first), the indicator, the sector $s+Gz_1$ and the sign $(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}$.

**(a), step by step.** I checked that each step is of a kind that maps a scaled stabilizer (scalar multiple of a stabilizer state, zero allowed) to a scaled stabilizer:

1. $CX^\xi C$: Clifford unitary (shown above; note that $C$ alone is not Clifford, only the conjugate $CX^\xi C$ is).
2. Permutation of qubits: Clifford.
3. Hadamards: Clifford.
4. CNOTs: Clifford. $\langle0|^{\otimes3k}$ on a subset of qubits: the projector $|0\rangle\langle0|=(I+Z)/2$ on each qubit sends a stabilizer state to a scaled stabilizer state whose projected qubits are in the product state $|0\rangle$; dropping that tensor factor leaves a stabilizer state on the remaining qubits.
5. The projector on $\{q:Gq=s\}$ is $\prod_{i\le r}\tfrac12\bigl(I+(-1)^{s_i}Z^{g_i}\bigr)$ with $g_i$ the rows of $G$, a product of commuting projectors on Pauli eigenspaces; each maps scaled stabilizers to scaled stabilizers. $\langle{+}|^{\otimes k}=\langle0|^{\otimes k}H^{\otimes k}$, as in step 4.
6. Tensoring with $|0\rangle^{\otimes\ell}$ and CNOT gates: $h$ is linear, so bit $i$ of $h(x,y)$ is the sum of a subset of the bits of $(x,y)$, written by CNOTs. For $\ell=0$ the step is empty.
7. Hadamards, CNOTs, a permutation: Clifford.
8. A scalar.

So $\Phi$ is linear from $(\mathbb C^2)^{\otimes6k}$ to $(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes\ell}$ and has property (a).

**(c).** Let $E=\{j:e_{j,3}=1\}$, $|E|=W$. The third entries of $\pi e$ are $1$ exactly on $T=\pi(E)$. For each $W$-subset $T$ of $\{1,\dots,2k\}$ there are exactly $W!\,(2k-W)!$ permutations with $\pi(E)=T$, so $T$ is uniform over the $\binom{2k}W$ subsets. $z_1$ is the indicator of $T\cap\{1,\dots,k\}$ and $z_2$ that of $(T\cap\{k+1,\dots,2k\})-k$, so $z_1=z_2$ iff $T=Z\cup(Z+k)$ with $Z\subseteq\{1,\dots,k\}$. Then $W=2|Z|$ and $|z_1|=|Z|=W/2$. For $W$ odd there is no such $T$; for $W=2w$ there are $\binom kw$. Vandermonde: $\binom{2k}{2w}=\sum_i\binom ki\binom k{2w-i}\ge\binom kw^2$, so $\binom kw/\binom{2k}{2w}\le\binom kw^{-1}$. The extreme cases $W=0$ and $W=2k$ give fraction $1\le1$.

Every step of Section 3 of the notes agrees with this derivation.

### 2. Computation

My own implementation, written from the eight steps of the notes and not from `verify_rates.py` (scripts kept outside the repository in the session scratch directory: `referee01/phi.py`, `referee01/check_phi.py`, `referee01/check_stab.py`; each run through `scripts/run_capped.py --gib 2 --floor 10`, peak 0.03 GiB). The state is a tensor with $6k$ binary axes; every step is applied literally as a gate, a slice or a contraction (twirl as $C$, bit flips, $C$; the comparison as $3k$ CNOT gates followed by the slice at $0$; the hash by CNOT gates). The right side of (b) is built separately from the definition of $B_a$.

- (b), $k=1$: all $64$ words $e$, both permutations, $r=0$ and $r=1$ with both $s$, all linear $h$ for $\ell=0,1,2$ and six random $h$ for $\ell=3$, a random $\xi$ each time: $10368$ instances, $5184$ with nonzero image, maximal entrywise deviation $4.4\cdot10^{-16}$.
- (b), $k=2$: $600$ random instances over $G\in\{\emptyset,(11),(10),(10;01),(11;01)\}$ (the last two violate the weight condition of S47915, which this card does not assume), random $s,\xi,\pi,h$, $\ell\in\{0,\dots,4\}$, half of the words forced to match: $383$ with nonzero image, maximal deviation $1.3\cdot10^{-15}$.
- (c): for $k=1,2,3$, all $2^{2k}$ patterns of third entries against all $(2k)!$ permutations: the number of matching permutations is $0$ for odd $W$ and $\binom k{W/2}W!\,(2k-W)!$ for even $W$, $|z_1|=W/2$ on every match, and the fraction is at most $\binom k{W/2}^{-1}$. The inequality $\binom kw^2\le\binom{2k}{2w}$ was checked for all $k<400$.
- (a): a test for "scaled stabilizer" (support an affine subspace, constant modulus, and every difference quotient along the support a fourth root of unity times a character; it rejects $CCZ|{+}{+}{+}\rangle$, $T\otimes|0\rangle$ and two other non-stabilizer vectors and accepts $1200$ random stabilizer states). Images under $\Phi$ of random stabilizer states (random circuits of $H$, $S$, CNOT on $|0\rangle^{\otimes6k}$) with random parameters: $k=1$: $3000$ of $3000$ are scaled stabilizers ($534$ are zero); $k=2$: $400$ of $400$ ($135$ are zero).

### 3. Remarks (none is a gap)

1. $C=CCZ^{\otimes2k}$ is not Clifford; step 1 is Clifford only as the conjugate $CX^\xi C$. The notes prove exactly this. I confirm the claim and the numerical test of (a) includes the twirl.
2. In step 4 "the projection of the second half onto $|0\rangle^{\otimes3k}$" has to be read as the map $\langle0|^{\otimes3k}$ that removes the second half, and in step 5 the factor $\langle{+}|^{\otimes k}$ removes the register $q$; otherwise the target space would not be $(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes k}\otimes(\mathbb C^2)^{\otimes\ell}$. With this reading the dimensions and the scalar $2^{5k/2}$ are right ($2^{-3k}\cdot2^{k}$ from the Hadamards, $2^{-k/2}$ from $\langle{+}|^{\otimes k}$).
3. The sign $(-1)^{\xi\cdot e}$ pairs $\xi$ with the unpermuted word $e$; this is correct because the twirl is applied before the permutation, and it is what the proof of [[S47917]] needs (it only uses that $\xi\mapsto(-1)^{\xi\cdot e}$ are distinct characters for distinct $e$).
4. The weight condition on $D$ is not used; (b) holds for every subspace $D$ and every $G$ whose rows are a basis (in fact for any matrix $G$). $r=0$ and $\ell=0$ are allowed and were tested.
5. The formula (b) shows that $\Phi(Z^ec_{2k})$ depends on $h$ only through the labels $|h(a)\rangle$, and that the coefficient of $B_a\otimes|h(a)\rangle$ is $0$ or $\pm1$, independent of $h$ and of $\ell$. This is the form used in [[S47917]].
6. In (c) the count is over permutations of the triples, and it depends on $e$ only through the set of triples with third entry $1$; the entries $u,v$ play no role.

Verdict: Correct

# 01-referee-s47917

## Referee report 01 on S47917 (projection onto the joint column space of paired product trials)

Card: `ledger/cards/S47917-projection-onto-the-joint-column-space-of-paired-product-trials.md`, title "Projection onto the joint column space - a rank-R approximant of CCZ^(2k) at error 1/2 gives W = P U, a sum of J R decoded stabilizers, with 2^(2r-2k) ||W - U||_F^2 at most 2^r (3/4)^J + 1/(4(k+1)^2)". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 4, against the manuscript (Lemma "column" and the two subsections before it). [[S0001]], [[S47915]], [[S47916]] are taken exactly as their Statements say. Referee: an independent session with no part in the proof. The Statement was judged as written.

### 1. My own derivation

Throughout, $\mathcal S=\mathcal S_s$ with $|\mathcal S|\le M=2^{2k-r}$, $U=U_s$, $t=r/2$ (a real number, not assumed to be an integer), $\ell=\lceil2k-t+2\log_2(k+1)+4\rceil$, so that
$$2^{-\ell}\ \le\ \frac{2^{-2k+t}}{16(k+1)^2}=\frac{1}{16(k+1)^2\,M\,2^{t}}\qquad(\star)$$
because $M2^t=2^{2k-r/2}$.

**1.1 Expansion of $f$.** $\langle Z^ec_{2k},Z^{e'}c_{2k}\rangle=2^{-6k}\sum_w(-1)^{(e+e')\cdot w}=[e=e']$, since every amplitude of $c_{2k}$ is $\pm2^{-3k}$. So $(Z^ec_{2k})_{e\in\mathbb F_2^{6k}}$ is an orthonormal basis, $f-c_{2k}=\sum_e\alpha_eZ^ec_{2k}$ and $\sum_e|\alpha_e|^2=\|f-c_{2k}\|^2\le\frac14$.

**1.2 One trial.** Let $\omega=(\xi,\pi,h)$ be uniform on $\mathbb F_2^{6k}\times\mathrm{Sym}(2k)\times\mathrm{Hom}(\mathbb F_2^{2k},\mathbb F_2^\ell)$, a finite set, and $V=\Phi_{s,\xi,\pi,h}(f)$ read as a $4^k\times2^\ell$ matrix (rows: the two Bell registers; column: the hash register). By S47916 (a) and linearity, if $f=\sum_{i\le R}c_i\phi_i$ with stabilizer states $\phi_i$ then $V=\sum_{i\le R}c_i\Phi(\phi_i)$ is a sum of at most $R$ scaled stabilizers on $(k,k,\ell)$ qubits. By S47916 (b) and linearity,
$$V=\sum_{a'\in\mathbb F_2^{2k}}\gamma_{a'}\,B_{a'}\langle h(a')|,\qquad\gamma_{a'}=[a'\in\mathcal S]+\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a'},$$
$$m_{e,a'}=[z_1=z_2]\,[a'\in\mathcal S_{s+Gz_1}]\,(-1)^{(u_1+u_2)\cdot x'+(v_1+v_2)\cdot y'}\in\{0,1,-1\},$$
where $(u_i,v_i,z_i)$ are read from $\pi e$ and $a'=(x',y')$. The term $[a'\in\mathcal S]$ is the image of $c_{2k}$ (the word $e=0$ with coefficient $1$). $m_{e,a'}$ depends on $\pi$ only, not on $\xi$ or $h$. For $a\in\mathcal S$ the column of $V$ at $h(a)$ is
$$V|h(a)\rangle=\sum_{a':\,h(a')=h(a)}\gamma_{a'}B_{a'}=d\,B_a+e_a,\qquad d=\gamma_a=1+\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a},\quad e_a=\sum_{a'\ne a,\ h(a')=h(a)}\gamma_{a'}B_{a'}\perp B_a .$$
So $d$ depends on $(\xi,\pi)$ only, and $e_a$ on $(\xi,\pi,h)$. This agrees with the notes (which say $m_e$ depends on $(\pi,h)$; in fact on $\pi$ only, which is harmless).

**1.3 Protected shifts.** $\Lambda=\{z:\binom k{|z|}\le2^t\}$. Membership depends on $|z|$ only. $0\in\Lambda$ since $2^t\ge1$. For each of the $k+1$ weights $w$ with $\binom kw\le2^t$ there are $\binom kw\le2^t$ vectors, so $|\Lambda|\le(k+1)2^t$. $\mathcal A=\bigcup_{z\in\Lambda}\mathcal S_{s+Gz}\supseteq\mathcal S$ and, by S47915 (b) (this is where the weight condition on $D$ enters), $|\mathcal A|\le2M(k+1)2^t$.

For a fixed word $e$ with $W$ third entries equal to $1$ and uniform $\pi$: if $W$ is odd there is no match. If $W=2w$, on a match $|z_1|=w$ (S47916 (c)), so the event "match and $z_1\notin\Lambda$" is empty when $\binom kw\le2^t$ and otherwise has probability at most $\binom kw^{-1}<2^{-t}$. Hence $\Pr_\pi(z_1=z_2\notin\Lambda)\le2^{-t}$ for every $e$.

**1.4 Isolation.** $I_a=1$ iff no $a'\in\mathcal A\setminus\{a\}$ has $h(a')=h(a)$. It is a function of $h$ alone. For a uniform linear $h$ (a uniform $\ell\times2k$ matrix over $\mathbb F_2$) and $a'\ne a$, $h(a')=h(a)$ iff $h(a+a')=0$, and each of the $\ell$ rows vanishes on the nonzero vector $a+a'$ with probability $\frac12$, independently: probability exactly $2^{-\ell}$. Union bound and $(\star)$:
$$\Pr(I_a=0)\le(|\mathcal A|-1)2^{-\ell}<2M(k+1)2^t\cdot\frac1{16(k+1)^2M2^t}=\frac1{8(k+1)}\le\frac1{16}.$$
So $p=\Pr(I_a=1)\ge\frac{15}{16}\ge\frac12$.

**1.5 First moment.** For fixed $(\pi,h)$: $1-d=-\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a}$, and $\mathbb E_\xi(-1)^{\xi\cdot(e+e')}=[e=e']$ for $\xi$ uniform on $\mathbb F_2^{6k}$. So $\mathbb E_\xi|1-d|^2=\sum_e|\alpha_e|^2m_{e,a}^2\le\frac14$, for every $(\pi,h)$.

**1.6 Second moment.** By orthonormality of the $B_{a'}$, $\|e_a\|^2=\sum_{a'\ne a,\ h(a')=h(a)}|\gamma_{a'}|^2$. Suppose $I_a=1$. Then every $a'\ne a$ with $h(a')=h(a)$ lies outside $\mathcal A$. For such $a'$: $[a'\in\mathcal S]=0$ because $\mathcal S\subseteq\mathcal A$; and $m_{e,a'}\ne0$ forces $z_1=z_2$ and $a'\in\mathcal S_{s+Gz_1}$, which is inside $\mathcal A$ when $z_1\in\Lambda$, so $m_{e,a'}\ne0$ forces $z_1=z_2\notin\Lambda$. Hence on $I_a=1$, $\gamma_{a'}=\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a'}$ for all colliding $a'$, and averaging over $\xi$ (which is independent of $I_a$ and of the collision pattern, both functions of $h$):
$$I_a\,\mathbb E_\xi\|e_a\|^2=I_a\sum_{a'\ne a,\ h(a')=h(a)}\sum_e|\alpha_e|^2m_{e,a'}^2\ \le\ \sum_e|\alpha_e|^2\,[z_1=z_2\notin\Lambda]\cdot\#\{a'\ne a:\ a'\in\mathcal S_{s+Gz_1},\ h(a')=h(a)\}.$$
The right side is a function of $(\pi,h)$ in which $h$ enters only through the count. For every $\pi$, $\mathbb E_h$ of the count is $(|\mathcal S_{s+Gz_1}|-[a\in\mathcal S_{s+Gz_1}])2^{-\ell}\le2M2^{-\ell}$ by S47915 (b). Then $\mathbb E_\pi[z_1=z_2\notin\Lambda]\le2^{-t}$ by 1.3. Since $\xi,\pi,h$ are independent,
$$\mathbb E\bigl[I_a\|e_a\|^2\bigr]\le2M2^{-\ell-t}\sum_e|\alpha_e|^2\le\tfrac12M2^{-\ell-t}.$$

**1.7 Contraction.** Trials $\omega_1,\dots,\omega_J$ are independent copies; $V_j$ the matrix of trial $j$; $P_j$ the orthogonal (Hermitian) projector on the span of all columns of $V_1,\dots,V_j$, $P_0=0$; $D_j=\|(I-P_j)B_a\|^2$ for a fixed $a\in\mathcal S$. Ranges increase, so $D_j\le D_{j-1}$, $D_0=1$. With $c=d\,B_a+e_a$ the column of $V_j$ at $h_j(a)$: the vector $P_{j-1}(B_a-c)+c$ lies in the range of $P_j$, and $B_a$ minus it is $(I-P_{j-1})(B_a-c)$. So
$$D_j\le\|(I-P_{j-1})\bigl((1-d)B_a-e_a\bigr)\|^2\le2|1-d|^2D_{j-1}+2\|e_a\|^2 .$$
Hence, pathwise, $D_j\le(1-I_a)D_{j-1}+I_a\bigl(2|1-d|^2D_{j-1}+2\|e_a\|^2\bigr)$, with $I_a,d,e_a$ those of trial $j$. $D_{j-1}$ is a function of $\omega_1,\dots,\omega_{j-1}$ and $(I_a,d,e_a)$ of $\omega_j$, which is independent of them. Using 1.5 inside $\mathbb E[I_a|1-d|^2]=\mathbb E_{\pi,h}\bigl[I_a\,\mathbb E_\xi|1-d|^2\bigr]\le\frac p4$ and 1.6:
$$\mathbb E[D_j\mid\omega_1,\dots,\omega_{j-1}]\le\bigl(1-p+\tfrac p2\bigr)D_{j-1}+M2^{-\ell-t}\le\tfrac34D_{j-1}+M2^{-\ell-t},$$
and by induction $\mathbb ED_J\le(3/4)^J+M2^{-\ell-t}\sum_{i<J}(3/4)^i\le(3/4)^J+4M2^{-\ell-t}$.

**1.8 Conclusion.** $U$ has columns $B_a$ for $a\in\mathcal S$ and $0$ otherwise, so $\|P_JU-U\|_F^2=\sum_{a\in\mathcal S}\|(I-P_J)B_a\|^2$ and, with $|\mathcal S|\le M$ and $2^{2r-2k}=2^r/M$,
$$2^{2r-2k}\,\mathbb E\|P_JU-U\|_F^2\le2^r(3/4)^J+4\cdot2^rM\,2^{-\ell-t}=2^r(3/4)^J+4\cdot2^{2k-t}2^{-\ell}\le2^r(3/4)^J+\frac1{4(k+1)^2}$$
by $(\star)$. The probability space is finite, so some realization $(\omega_1,\dots,\omega_J)$ has $2^{2r-2k}\|P_JU-U\|_F^2$ at most this mean. For it put $P=P_J$, $W=PU$: (b) holds ($\|W\|_{op}\le\|P\|_{op}\|U\|_{op}=1$ by S47915 (c)) and (c) holds. For $J=4k$: $r\le k$ because $D\le\mathbb F_2^k$, so $2^r(3/4)^{4k}\le(2\cdot81/256)^k=(81/128)^k$.

**1.9 Property (a).** For any realization, each column of $W=P_JU$ lies in the range of $P_J$, which is the column space of $[V_1\ \cdots\ V_J]$. So there are matrices $K_j$ of size $2^\ell\times4^k$ with $W=\sum_jV_jK_j$. Write $V_j=\sum_{i\le R}s'_{j,i}$ with scaled stabilizers $s'_{j,i}$ (1.2). In index notation, with rows $(b,b')$, hash index $c$ and column $a$: $(s'_{j,i}K_j)_{bb',a}=\sum_c(s'_{j,i})_{bb'c}(K_j)_{c,a}$, which is $(\mathrm{id}\otimes\mathrm{id}\otimes K_j^{\mathsf T})s'_{j,i}$ with $K_j^{\mathsf T}:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$. So $W$ is a sum of at most $JR$ tensors of the required form.

Every step of Section 4 of the notes agrees with this derivation.

### 2. Computation

All scripts are my own, kept outside the repository in the session scratch directory (`referee01/phi.py`, `referee01/check_moment.py`, `referee01/check_chain.py`), each run through `scripts/run_capped.py --gib 2 --floor 10` (peak 0.11 GiB). `phi.py` is the literal eight-step map that my report on S47916 validates against formula (b).

**2.1 Exact enumeration of the second-moment bound (1.6) and of the isolation bound (1.4).** For one fault word with $2w$ third entries, the quantity bounded in 1.6 is $Q=\mathbb E_{\pi,h}\bigl[I_a\,[z_1=z_2]\,\#\{a'\ne a\in\mathcal S_{s+Gz_1}:h(a')=h(a)\}\bigr]$, and the proof gives $Q\le2M2^{-\ell}/\tau$ for any hash length $\ell$ and any threshold $\tau=2^t$ in the definition of $\Lambda$ (the argument of 1.3 and 1.6 never uses the particular values). I computed $Q$ exactly, over all $2^{2k\ell}$ linear maps $h$ and all placements of the faults, for every $s$ with $|\mathcal S_s|\le M$, every target $a\in\mathcal S_s$ and every $w$:

| $k$ | basis of $D$ | $\ell$ | thresholds $\tau$ | cases | $\max Q/(2M2^{-\ell}/\tau)$ | $\max\bigl[\Pr(I_a=0)-(\lvert\mathcal A\rvert-1)2^{-\ell}\bigr]$ |
|---|---|---|---|---|---|---|
| 1 | 1 | 0 to 6 | $\sqrt2$, 1 | 28 | 0 | $-4.9\cdot10^{-4}$ |
| 1 | none | 0 to 6 | 1 | 56 | 0 | $-4.9\cdot10^{-4}$ |
| 2 | 11 | 0 to 4 | $\sqrt2$, 1, 2, 1.9 | 360 | 0.3044 | $-3.7\cdot10^{-2}$ |
| 2 | 10 | 0 to 4 | $\sqrt2$, 1, 2, 1.9 | 240 | 0 | $-2.5\cdot10^{-1}$ |
| 2 | none | 0 to 4 | 1, 1.5 | 480 | 0 | $-2.5\cdot10^{-1}$ |
| 3 | 110, 011 | 0 to 3 | 2, 1, 2.9, 3 | 2304 | 0.0821 | $-5.9\cdot10^{-1}$ |
| 3 | 111 | 0 to 3 | $\sqrt2$, 1, 2.9 | 1344 | 0 | $-1.0$ |

The bound holds in every case. A ratio $0$ means that every sector reachable by a matching word is protected (at $k=1$ always, since $\Lambda=\mathbb F_2^1$), so $e_a$ vanishes on isolation; the nontrivial cases are $D=\langle11\rangle$ and $D=\langle110,011\rangle$.

**2.2 Monte Carlo over chains of trials, literal $\Phi$ applied to an explicit $f$.** For each configuration I drew independent chains $\omega_1,\dots,\omega_J$, applied the eight steps to $f$, built $P_j$ by incremental orthogonalization, and for each $a\in\mathcal S$ read $d$, $e_a$, $I_a$, $D_j$ off the actual matrices. Inputs with $\|f-c_{2k}\|=\frac12$ exactly: "random" (a random complex error), "half" ($f=c_{2k}/2$), "words" (four fault words with amplitude $-\frac14$), "zfaults" (all error weight on words with exactly two third-register faults, the unprotected weight at $k=2$).

Pathwise inequalities of 1.7 ($D_j\le D_{j-1}$ and $D_j\le2|1-d|^2D_{j-1}+2\|e_a\|^2$): largest violation over all runs below is $5.6\cdot10^{-15}$ (rounding).

Prescribed $\ell$, $J=8$:

| $k$, $D$, $s$ | $\lvert\mathcal S\rvert$, $M$, $\ell$ | $f$ | chains | $\mathbb E\lvert1-d\rvert^2$ ($\le0.25$) | $\mathbb E[I_a\lVert e_a\rVert^2]$ (bound) | $\mathbb ED_1$, $\mathbb ED_2$ (bound $0.75+4\epsilon$, $0.5625+4\epsilon$) | mean of left side of (c) | right side of (c) |
|---|---|---|---|---|---|---|---|---|
| 1, $\langle1\rangle$, 1 | 1, 2, 8 | random | 1500 | 0.0645 | 0 ($2.8\cdot10^{-3}$) | 0.0005, 0 | $<10^{-5}$ | 0.2627 |
| 1, $\langle1\rangle$, 1 | 1, 2, 8 | half | 1500 | 0.2500 | 0 | 0, 0 | $<10^{-5}$ | 0.2627 |
| 1, $\langle1\rangle$, 1 | 1, 2, 8 | words | 1500 | 0.1272 | 0 | 0.0012, 0 | $<10^{-5}$ | 0.2627 |
| 1, $\langle1\rangle$, 1 | 1, 2, 8 | zfaults | 1500 | 0 | 0 | 0.0029, 0 | $<10^{-5}$ | 0.2627 |
| 1, $r=0$ | 4, 4, 8 | random | 1500 | 0.1201 | 0 ($7.8\cdot10^{-3}$) | 0.0050, 0 | $<10^{-5}$ | 0.1626 |
| 1, $r=0$ | 4, 4, 8 | half | 1500 | 0.2500 | 0 | 0.0060, 0 | $<10^{-5}$ | 0.1626 |
| 1, $r=0$ | 4, 4, 8 | words | 1500 | 0.2492 | 0 | 0.0713, 0.0032 | $<10^{-5}$ | 0.1626 |
| 1, $r=0$ | 4, 4, 8 | zfaults | 1500 | 0.2500 | 0 | 0.0050, 0 | $<10^{-5}$ | 0.1626 |
| 2, $\langle11\rangle$, 1 | 6, 8, 11 | random | 250 | 0.0313 | $1.6\cdot10^{-4}$ ($1.4\cdot10^{-3}$) | 0.0022, 0 | $<10^{-5}$ | 0.2280 |
| 2, $\langle11\rangle$, 1 | 6, 8, 11 | words | 250 | 0.1235 | $1.9\cdot10^{-4}$ ($1.4\cdot10^{-3}$) | 0.0024, 0 | $<10^{-5}$ | 0.2280 |
| 2, $\langle11\rangle$, 1 | 6, 8, 11 | zfaults | 250 | 0 | $3.3\cdot10^{-4}$ ($1.4\cdot10^{-3}$) | 0.0010, 0 | $<10^{-5}$ | 0.2280 |

Every chain (not only the mean) satisfied (c). For "zfaults" at $k=2$ the exact value of $\mathbb E[I_a\|e_a\|^2]$ is about $\frac14\cdot\frac13\cdot10\cdot2^{-11}=4.1\cdot10^{-4}$, consistent with the estimate.

Short hashes (not the prescribed $\ell$; here collisions are frequent, so the general-$\ell$ forms of 1.4 to 1.7 are exercised: $\mathbb E[I_a\|e_a\|^2]\le\frac12M2^{-\ell-t}$ and $\mathbb ED_1\le1-\frac p2+M2^{-\ell-t}$). $k=2$, $D=\langle11\rangle$, $s=1$, $J=4$, $1500$ chains each:

| $f$ | $\ell$ | $\mathbb E\lvert1-d\rvert^2$ | $\mathbb E[I_a\lVert e_a\rVert^2]$ | bound $\frac12M2^{-\ell-t}$ | $\Pr(I_a=0)$ | $\mathbb ED_1,\dots,\mathbb ED_4$ |
|---|---|---|---|---|---|---|
| random | 2 | 0.0310 | 0.0219 | 0.7071 | 0.765 | 0.481, 0.190, 0.055, 0.010 |
| random | 4 | 0.0310 | 0.0149 | 0.1768 | 0.275 | 0.161, 0.006, 0.000, 0.000 |
| words | 2 | 0.1249 | 0.0290 | 0.7071 | 0.768 | 0.502, 0.187, 0.048, 0.008 |
| words | 4 | 0.1252 | 0.0200 | 0.1768 | 0.277 | 0.172, 0.010, 0.000, 0.000 |
| zfaults | 2 | 0 | 0.0571 | 0.7071 | 0.767 | 0.512, 0.256, 0.114, 0.048 |
| zfaults | 4 | 0 | 0.0396 | 0.1768 | 0.274 | 0.182, 0.025, 0.003, 0.001 |

In all rows $\mathbb ED_1\le1-\frac p2+M2^{-\ell-t}$ with a wide margin, and the estimates of $\Pr(I_a=0)$ are below the union bound $(|\mathcal A|-1)2^{-\ell}$ ($1.25$ and $0.3125$).

Statistical note. In the runs with the prescribed $\ell$ the Monte Carlo estimate of $\Pr(I_a=0)$ lies within two standard errors of the union bound and in six of the eleven runs slightly above it (e.g. $0.01358$ against $3\cdot2^{-8}=0.01172$ at $k=1$, standard error $0.001$). This is sampling noise: at $k=1$ the exact value is $3\cdot2^{-8}-2\cdot2^{-16}=0.011688$, and the exact enumeration of 2.1 has $\Pr(I_a=0)\le(|\mathcal A|-1)2^{-\ell}$ in every case.

**2.3 Arithmetic of $\ell$.** Both uses of $\ell$ (in 1.4 and 1.8) are the single inequality $(\star)$, which is the definition of the ceiling: $\ell\ge2k-\frac r2+2\log_2(k+1)+4$ iff $2^{2\ell}\ge2^{4k-r+8}(k+1)^4$. No case distinction on the parity of $r$ is needed. Values used above: $\ell=8$ at $(k,r)=(1,1)$ and $(1,0)$; $\ell=11$ at $(2,1)$.

### 3. The questions of the brief

- **Is $r\le k$ needed?** Only in the last sentence of (c) ($J=4k$), and there it is automatic because $D\le\mathbb F_2^k$. The main bound holds for every $r$ allowed by the hypotheses.
- **Must $t=r/2$ be an integer?** No. $t$ enters through the real threshold $2^t$ in $\Lambda$ and through $(\star)$; the ceiling in $\ell$ absorbs the half-integer. Odd $r$ was tested ($r=1$).
- **$r=0$.** Then $t=0$, $\Lambda=\{0,1^k\}$, $\mathcal S=\mathcal A=\mathbb F_2^{2k}$, $M=4^k$, $U$ is orthogonal, and the proof goes through unchanged (the bound $|\mathcal A|\le2M(k+1)2^t$ is far from tight). Tested at $k=1$.
- **$R$ larger than needed.** $R$ enters only in the count "at most $JR$" of (a), which gets weaker as $R$ grows; (b) and (c) do not involve $R$. $f$ need not be normalized and may be complex.
- **Choice of the realization.** The space of $(\omega_1,\dots,\omega_J)$ is finite with the uniform measure, so a realization at or below the mean exists. (a) and (b) hold for every realization; only (c) uses the choice.
- **Independence structure.** $I_a$ is a function of $h_j$; $d$ of $(\xi_j,\pi_j)$; $e_a$ of $(\xi_j,\pi_j,h_j)$; $D_{j-1}$ of $\omega_1,\dots,\omega_{j-1}$. The first-moment bound is used pointwise in $(\pi_j,h_j)$, so multiplying by $I_a$ is legitimate; in the second-moment bound $I_a$ is used once (to remove the ideal term and the protected words) and then dropped, after which $h_j$ and $\pi_j$ are averaged in that order using their independence. I found no circularity.
- **Hash collisions.** For a uniform linear map the collision probability of two distinct labels is exactly $2^{-\ell}$; no pairwise independence beyond this is used (only first moments and a union bound).
- **Protected labels.** $|\mathcal A|\le|\Lambda|\cdot2M$ is a union bound over $z\in\Lambda$ (different $z$ may give the same sector), with S47915 (b) for the factor $2M$. This is the only use of the weight condition on $D$.

### 4. Remarks (none is a gap)

1. The notes say that $m_e,m_{e,a'}$ "depend on $(\pi,h)$ and not on $\xi$". They depend on $\pi$ only; $h$ enters only through the set of colliding labels. The weaker claim of the notes is what the proof uses.
2. The notes bound $\Pr(I_a=0)$ by $|\mathcal A|2^{-\ell}$; the exact union bound has $|\mathcal A|-1$. Either gives $\le\frac1{8(k+1)}$, so in fact $p\ge\frac{15}{16}$ and the contraction factor could be taken as $\frac{17}{32}$ in place of $\frac34$. The Statement's $\frac34$ is weaker and true.
3. The manuscript conditions on $V_1,\dots,V_{j-1}$, the notes on $\omega_1,\dots,\omega_{j-1}$. Both are fine: $D_{j-1}$ is measurable with respect to either and trial $j$ is independent of both.
4. The contraction $D_j\le2|1-d|^2D_{j-1}+2\|e_a\|^2$ is valid in every trial, isolated or not (it is a deterministic statement about the column at $h_j(a)$); isolation is needed only to control $\mathbb E\|e_a\|^2$. Confirmed pathwise in the simulation.
5. The bound is far from tight at the sizes I could simulate: observed $\mathbb ED_1\le0.08$ against $\frac34$. This is expected (the factor $2|1-d|^2$ is a crude bound for the distance to a line) and says nothing against the Statement.
6. In (a) the matrices $K$ are the transposes $K_j^{\mathsf T}$ of the right factors, one per trial; the Statement allows a different $K$ for each term. A zero image $\Phi(\phi_i)=0$ counts as the scalar multiple $0$ of a stabilizer state, in line with S47916 (a).
7. $P$ is an orthogonal projector on $\mathbb C^{4^k}$ (Hermitian), since $f$ and hence the $V_j$ may be complex; $U$ is real. (b) reads $\|W\|_{op}\le\|P\|_{op}\|U\|_{op}\le1$, with $\|U\|_{op}=1$ from S47915 (c).
8. At small $k$ the prescribed $\ell$ exceeds $2k$ (e.g. $\ell=8$ at $k=1$), so the hash register is longer than the label register. The Statement does not claim $\ell<2k$; the saving $2k-\ell\ge\frac r2-2\log_2(k+1)-5$ is positive only for large $r$, which is how [[S47919]] uses it.
9. The Statement's hypothesis "$s$ such that $|\mathcal S_s|\le M$" is satisfiable by S47915 (b), and is used only in 1.8 (the sum over at most $M$ labels).

Verdict: Correct

# 02-referee-s47915

## Referee report 02 on S47915 (sectors of the partial-swap characters)

Card: `ledger/cards/S47915-sectors-of-the-partial-swap-characters.md`. Proof read: `README.md` of this directory, Section 2. Referee: independent session of 2026-12-15, fresh context, no other referee file read.

### 1. Attempts to break the Statement

- $r=0$. Then $D=\{0\}$, $G$ is the empty $0\times k$ matrix, $\mathbb F_2^0=\{0\}$, the only sector is $\mathcal S_0=\mathbb F_2^{2k}$ and $M=4^k$. (b) reads $1\le4^k\le2\cdot4^k$ and $4^k\le M$; (c) reads $I=U_0U_0^{\mathsf T}$ with an empty sum, which is (a). True.
- $r=k$. The weight condition for $D=\mathbb F_2^k$ is $(3/2)^k-1\le1$, so only $k=1$. There $G=(1)$, $\mathcal S_0=\{(0,0),(0,1),(1,0)\}$, $\mathcal S_1=\{(1,1)\}$, $M=2$: sizes $3\le4$ and $1\le2$. (c) at $s=0$: $2U_0U_0^{\mathsf T}-S_1=2(I-B_{11}B_{11}^{\mathsf T})-S_1$, and $S_1=I-2B_{11}B_{11}^{\mathsf T}$ because $B_{11}$ is the singlet. True. At $s=1$: $2B_{11}B_{11}^{\mathsf T}+S_1=I$. True.
- The bound $2M$ in (b) is the only place where the weight condition is used, and it is needed: for $k=2$, $D=\mathbb F_2^2$ (weight sum $5/4$) the sector $s=0$ has $9>8=2M$ labels. So the hypothesis cannot be dropped, and the Statement does not drop it.
- A sector of size exactly $2M$ would need $\sum_{d\ne0}\sigma_s(d)2^{-|d|}=1$; not excluded by the Statement, which only claims $\le$.
- $\sigma_s$ is well defined because the rows of $G$ are a basis, so $v\mapsto G^{\mathsf T}v$ is a bijection from $\mathbb F_2^r$ to $D$.
- The Statement fixes $G$ but the conclusions depend on $G$ only through the labelling $s$ of the sectors; no hidden dependence.

No counterexample found.

### 2. My derivation

(a) $B_{x,y}$ is supported on the $|b,b'\rangle$ with $b+b'=x$, so different $x$ give orthogonal vectors; for equal $x$, $\langle B_{x,y},B_{x,y'}\rangle=2^{-k}\sum_b(-1)^{b\cdot(y+y')}=[y=y']$. That is $4^k$ orthonormal vectors in a space of dimension $4^k$. For the swap: at a position $i$ of the support of $d$ the bits $b_i$ and $b_i+x_i$ change places, so $S_d|b,b+x\rangle=|b+d*x,\ (b+d*x)+x\rangle$. Substituting $b'=b+d*x$,
$$S_dB_a=2^{-k/2}\sum_{b'}(-1)^{(b'+d*x)\cdot y}|b',b'+x\rangle=(-1)^{(d*x)\cdot y}B_a,\qquad(d*x)\cdot y=d\cdot(x*y)=d\cdot p(a).$$
This holds for every $d\in\mathbb F_2^k$, in particular for $d\in D$.

(b) For $d=G^{\mathsf T}v$: $d\cdot p(a)=v\cdot Gp(a)$. With $\Pi_s=2^{-r}\sum_{d\in D}\sigma_s(d)S_d$ and (a),
$$\Pi_sB_a=2^{-r}\sum_{v\in\mathbb F_2^r}(-1)^{v\cdot(s+Gp(a))}B_a=[Gp(a)=s]\,B_a,$$
so $\Pi_s=\sum_{a\in\mathcal S_s}B_aB_a^{\mathsf T}$ and $|\mathcal S_s|=\operatorname{tr}\Pi_s$. A basis state $|b,b'\rangle$ is fixed by $S_d$ iff $b_i=b'_i$ on the support of $d$, so $\operatorname{tr}S_d=2^{2k-|d|}$, and
$$|\mathcal S_s|=2^{-r}\sum_{d\in D}\sigma_s(d)2^{2k-|d|}\le M\Bigl(1+\sum_{d\ne0}2^{-|d|}\Bigr)\le2M.$$
Nonempty: $G$ has rank $r$, so there is $y$ with $Gy=s$, and $a=(\mathbf 1,y)$ has $p(a)=y$. The $2^r$ sectors partition $4^k=2^rM$ labels, so the smallest has at most $M$.

I also cross-checked the count by a second route: the number of $(x,y)$ with $x*y=q$ is $3^{k-|q|}$, so $|\mathcal S_s|=\sum_{q:\,Gq=s}3^{k-|q|}$; at $k=1,r=1$ this gives $3$ and $1$, as above.

(c) The nonzero columns of $U_s$ are orthonormal and there is at least one by (b), so $\|U_s\|_{op}=1$. $U_sU_s^{\mathsf T}=\sum_{a\in\mathcal S_s}B_aB_a^{\mathsf T}=\Pi_s$ ($B_a$ real). $2^r\Pi_s=S_0+\sum_{d\ne0}\sigma_s(d)S_d$ with $S_0=I$, $\sigma_s(0)=1$. This is the identity.

Every step of Section 2 of the notes agrees with this. The manuscript (Lemma "sector" and the paragraph after it) states the same for one smallest sector plus the bound $2M$ for all sectors; the card's statement for all sectors is what the same proof gives.

### 3. Computation (my own script, not `verify_rates.py`)

`/private/tmp/claude-501/s/459997762432/scratchpad/referee02/s47915_check.py`, run through `scripts/run_capped.py --gib 2 --floor 10`, numpy, dense matrices of size $4^k\le256$. For $k=1,2,3,4$ and EVERY subspace $D\le\mathbb F_2^k$ (2, 5, 16, 67 subspaces), with one basis each:

- orthonormality of the $B_a$ and $S_dB_a=(-1)^{d\cdot p(a)}B_a$ for all $d\in\mathbb F_2^k$, entry by entry;
- for every $s$: $|\mathcal S_s|\ge1$, the sizes sum to $4^k$, the smallest is at most $M$, $U_s^{\mathsf T}U_s$ is a nonzero $0/1$ diagonal matrix (so $\|U_s\|_{op}=1$), and $I=2^rU_sU_s^{\mathsf T}-\sum_{d\ne0}\sigma_s(d)S_d$ entry by entry (this needs no weight condition);
- for the subspaces with $\sum_{d\ne0}2^{-|d|}\le1$ (2, 4, 12, 45 of them): $\max_s|\mathcal S_s|\le2M$. The largest ratio $|\mathcal S_s|/M$ found is $1.5$ at $k=1,2$ and $1.875$ at $k=3,4$.
- Subspaces violating the weight condition do exceed $2M$ (first case $k=2$, $D=\mathbb F_2^2$, sector of size $9>8$), so the hypothesis is doing work.

All assertions passed.

### 4. Remarks (none is a gap)

1. (a) holds for all $d\in\mathbb F_2^k$, not only $d\in D$; the card states less than is true.
2. The identity in (c) and the bounds $1\le|\mathcal S_s|$, $\min_s|\mathcal S_s|\le M$ do not use the weight condition; only $|\mathcal S_s|\le2M$ does. The card puts the condition in the standing hypotheses, which is harmless.
3. The card says "the real $4^k\times4^k$ matrix"; the row index is the pair of registers $(b,b')$ and the column index is $a\in\mathbb F_2^{2k}$, and zero columns are allowed. With that reading everything is consistent with the use in S47917.
4. The Evidence line of the card quotes sector sizes $12,12,12,28$ at $k=3$, $r=2$ (from the notes). I did not re-run that script; my exhaustive run covers all $r=2$ subspaces of $\mathbb F_2^3$ and found no violation.

Verdict: Correct

# 02-referee-s47916

## Referee report 02 on S47916 (paired product test on two halves of a CCZ approximant)

Card: `ledger/cards/S47916-paired-product-test-on-two-halves-of-a-CCZ-approximant.md`. Proof read: `README.md` of this directory, Section 3; manuscript Sections 4.1 and 4.2. Referee: independent session of 2026-12-15, fresh context, no other referee file read. Cited cards taken as stated: S0001 (definition), S47915 (notation only; the weight condition is explicitly not assumed and is not needed).

### 1. Attempts to break the Statement

- $k=1$, $r=0$, $\ell=0$. $\Phi$ maps $6$ qubits to $2$ qubits, $\mathcal S_{s+Gz}=\mathbb F_2^2$ always, $|h(a)\rangle$ is the scalar $1$. (b) reads $\Phi(Z^ec_2)=\pm[z_1=z_2]\sum_{x,y}(-1)^{(u_1+u_2)x+(v_1+v_2)y}B_{(x,y)}$. Checked by computation (Section 3 below), all $64$ words.
- $k=1$, $r=1$ ($D=\mathbb F_2$, which violates nothing here since the weight condition is dropped): the sector moves from $\mathcal S_s$ to $\mathcal S_{s+z_1}$. Checked for both $s$.
- $r=k$ with $k=2$ ($G$ invertible, weight sum $5/4>1$): allowed by this card, checked numerically with $G$ rows $(10),(01)$ and $(11),(01)$.
- $\ell>2k$, non-injective and zero hashes: (b) has no injectivity assumption; with $h=0$ all labels land in one column. Checked (every hash with $\ell\le2$ at $k=1$, random hashes with $\ell\le5>2k$ at $k=2$, including rows equal to $0$ and repeated rows).
- (c) with $W=0$: fraction $1=\binom k0/\binom{2k}0\le1$, and $z_1=z_2=0$. With $W=2k$: fraction $1$, $|z_1|=k$. With $W$ odd: $0$. With $k=1$, $W=2$: $1/1\le1$. No failure.
- The sign conventions: could $(-1)^{\xi\cdot e}$ need $\pi e$ in place of $e$? No, the twirl acts before the permutation. Could the direction of $\pi$ matter? The Statement fixes $(\pi e)_{\pi(j)}=e_j$ and claims existence of $\Phi$; the permutation unitary that moves triple $j$ to position $\pi(j)$ does exactly this, and $c_{2k}$ is invariant under it.

No counterexample found.

### 2. My derivation

Write $C=CCZ^{\otimes2k}$, $c=c_{2k}=C|{+}\rangle^{\otimes6k}$. I take $\Phi$ to be the eight steps of the notes and check each.

**Step 1, twirl $CX^\xi C$.** $C$ and $Z^e$ are diagonal and $C^2=I$, so $CX^\xi C\,Z^eC|{+}\rangle=CX^\xi Z^e|{+}\rangle=(-1)^{\xi\cdot e}CZ^eX^\xi|{+}\rangle=(-1)^{\xi\cdot e}Z^ec$. Clifford: on one triple $CCZ\,X_1\,CCZ=X_1\,CZ_{23}$ (and cyclically), so $CX^\xi C$ is a product of $X$, $CZ$ and $Z$ gates up to sign. This agrees with the notes' argument (difference of a cubic is quadratic).

**Step 2, permutation.** $Z^ec\mapsto Z^{\pi e}c$, a qubit permutation. The state is the product over the halves $i=1,2$ of $2^{-3k/2}\sum_{x,y,t}(-1)^{u_i\cdot x+v_i\cdot y+z_i\cdot t+t\cdot(x*y)}|x,y,t\rangle$.

**Step 3, Hadamards on the $t$ registers.** $H^{\otimes k}\sum_t(-1)^{t\cdot w}|t\rangle=2^{k/2}|w\rangle$ with $w=z_i+x*y$, so half $i$ becomes $2^{-k}\sum_{a=(x,y)}(-1)^{u_i\cdot x+v_i\cdot y}|x,y,p(a)+z_i\rangle$.

**Step 4, CNOTs and projection of the second half on $|0\rangle^{\otimes3k}$.** On basis states $\langle0|_2\,\mathrm{CNOT}\,|A\rangle|A'\rangle=[A=A']\,|A\rangle$, so a product $\phi_1\otimes\phi_2$ goes to the pointwise product $\sum_A\phi_1(A)\phi_2(A)|A\rangle$. Here $\phi_i(x,y,q)=2^{-k}(-1)^{u_i\cdot x+v_i\cdot y}[q=p(x,y)+z_i]$; the product vanishes identically unless $z_1=z_2=:z$, and then equals $2^{-2k}(-1)^{(u_1+u_2)\cdot x+(v_1+v_2)\cdot y}[q=p(a)+z]$. CNOT is Clifford and the projection of qubits on a computational basis state (and discarding them) maps a stabilizer state to a scaled stabilizer state on the remaining qubits.

**Step 5.** The projector on $\{q:Gq=s\}$ is $\prod_{i\le r}\frac12\bigl(1+(-1)^{s_i}Z^{g_i}\bigr)$ with $g_i$ the rows of $G$: a product of commuting projectors on Pauli eigenspaces, each of which maps scaled stabilizers to scaled stabilizers. It keeps the $a$ with $G(p(a)+z)=s$, i.e. $a\in\mathcal S_{s+Gz}$. Then $\langle{+}|^{\otimes k}=\langle0|^{\otimes k}H^{\otimes k}$ on $q$ contributes the scalar $2^{-k/2}$ for every basis state. For $r=0$ the projector is the identity.

**Step 6.** Adjoining $|0\rangle^{\otimes\ell}$ and CNOTs: $|x,y\rangle\mapsto|x,y\rangle|h(x,y)\rangle$ since $h$ is linear. Stabilizer-preserving.

**Step 7.** $H$ on $y$: $|x\rangle\,2^{-k/2}\sum_b(-1)^{b\cdot y}|b\rangle$; CNOT from the second register to the first: $|x+b,b\rangle$; exchange: $|b,b+x\rangle$. Total: $|x,y\rangle\mapsto B_{(x,y)}$, a Clifford unitary that does not touch the hash register.

**Step 8.** $2^{-2k}\cdot2^{-k/2}\cdot2^{5k/2}=1$.

So $\Phi$ is linear, (a) holds as a composition of maps each sending scaled stabilizers to scaled stabilizers, and (b) holds with exactly the stated sign, sector and indicator.

(c) The triples with $e_{j,3}=1$ are sent by $\pi$ to a set $T\subseteq\{1,\dots,2k\}$ of size $W$, and $z_1=z_2$ iff $T=Z\cup(Z+k)$ with $Z\subseteq\{1,\dots,k\}$, in which case $|z_1|=|Z|=W/2$. Each $W$-subset is the image under exactly $W!(2k-W)!$ permutations, so $T$ is uniform; there are $\binom k{W/2}$ symmetric sets for even $W$ and none for odd $W$. The inequality is $\binom kw^2\le\binom{2k}{2w}$, one term of Vandermonde's identity $\binom{2k}{2w}=\sum_i\binom ki\binom k{2w-i}$.

### 3. Computation (my own scripts, not `verify_rates.py`)

Scripts in `/private/tmp/claude-501/s/459997762432/scratchpad/referee02/`: `phi_lib.py` (a gate-level simulator: each of the eight steps is applied literally to a state tensor on $6k$ qubits, with CCZ, $X$, $H$, CNOT, axis permutation, slicing for the projections), `s47916_check.py`, `s47916_check2.py`. Run through `scripts/run_capped.py --gib 2 --floor 10`; peak memory $0.04$ GiB.

- **(b), $k=1$, exhaustive.** $G\in\{\text{empty},(1)\}$, all $s$, both $\pi$, all $64$ twirls $\xi$, all linear hashes with $\ell\in\{0,1,2\}$ ($1+4+16$ of them): $8064$ parameter choices, each applied to all $64$ words $Z^ec_2$. Largest entrywise difference between the literal map and the right side of (b): $3.2\cdot10^{-17}$.
- **(b), $k=2$, random.** $240$ parameter choices with $G$ rows among $\emptyset$, $(11)$, $(10)$, $(01)$, $\{(10),(01)\}$, $\{(11),(01)\}$, random $s$, $\pi$ among the $24$ permutations, random $\xi\in\mathbb F_2^{12}$, $\ell\in\{0,1,2,3,5\}$ with random rows; each applied to $24$ words ($e=0$, $11$ uniform words, $12$ words with prescribed third bits so that matches are frequent). $5760$ words in all, $2359$ with a nonzero image. Largest difference: $8.9\cdot10^{-16}$.
- **(a), sanity check.** $600$ random stabilizer states on $6$ qubits and $150$ on $12$ qubits (random $H$, $S$, CNOT circuits of $0$ to $150$ gates on $|0\cdots0\rangle$) were pushed through $\Phi$ with random parameters ($\ell\le3$, resp. $\ell\le2$). The image was tested exactly for being a scaled stabilizer (zero, or exactly $2^n$ Pauli operators with $|\langle P\rangle|=\|\psi\|^2$ and all others $0$): $336$ images were zero, $414$ were scaled stabilizers, none failed. Controls: the test rejects $|000\rangle+|001\rangle+|010\rangle+|100\rangle$ and rejects $CCZ|{+}{+}{+}\rangle$.
- **(c).** For $k=1,2,3,4$, all $(2k)!$ permutations and every $W\in\{0,\dots,2k\}$: the number of $\pi$ with $z_1=z_2$ equals $(2k)!\binom k{W/2}/\binom{2k}W$ for even $W$ and $0$ for odd $W$, and $|z_1|=W/2$ on every match. $\binom kw^2\le\binom{2k}{2w}$ checked in exact integers for $k<400$.

### 4. Remarks (none is a gap)

1. $\Phi$ is not norm-preserving and (a) is a statement about rays; the scalar $2^{5k/2}$ of step 8 only normalises (b). That is what the card says ("scalar multiple, possibly zero").
2. Step 4 is where "paired" enters: on a product of the two halves the CNOT-and-project map is the pointwise product of the two amplitude functions. For an input that is not a product across the halves (a general $f$) the map is still the linear map $\psi\mapsto\sum_A\psi(A,A)|A\rangle$, and (b) is only claimed on the basis $Z^ec_{2k}$, which is a product. No issue.
3. In the notes, Section 3 (a), the phrase "product of $Z$ and $CZ$ gates and signs" for $X^\xi CX^\xi C$ is right; explicitly $CCZ\,X_1\,CCZ=X_1CZ_{23}$.
4. The notes list "projection onto a subspace $\{q:Gq=s\}$ of computational basis states" among the stabilizer-preserving maps without proof; the one-line reason is the product of Pauli-eigenspace projectors given in my step 5. This is the only step of the map that is not literally a Clifford unitary, a qubit permutation, an adjoined $|0\rangle$ or a projection of single qubits on $|0\rangle$ or $|{+}\rangle$, and it is of the allowed kind.
5. The card's (b) holds for every linear $h$, with no relation between $\ell$ and $k$; S47917 then chooses $\ell$.
6. The bound $\binom k{W/2}^{-1}$ in (c) is far from sharp for middle weights (at $k=2$, $W=2$: $1/3$ against $1/2$); this only affects constants downstream.

Verdict: Correct

# 02-referee-s47917

## Referee report 02 on S47917 (projection onto the joint column space of paired product trials)

Card: `ledger/cards/S47917-projection-onto-the-joint-column-space-of-paired-product-trials.md`. Proof read: `README.md` of this directory, Section 4; manuscript Sections 4.2 and 4.3, Lemma "column". Referee: independent session of 2026-12-15, fresh context, no other referee file read. Cited cards taken as stated: S0001, S47915 (a), (b), S47916 (a), (b), (c) and the linearity of $\Phi$.

Notation: $\mathcal S=\mathcal S_s$, $t=r/2$, $\alpha_e$ the coefficients of $f-c_{2k}=\sum_e\alpha_eZ^ec_{2k}$, $A=\sum_e|\alpha_e|^2\le\frac14$.

### 1. Attempts to break the Statement

- **$f=c_{2k}$ exactly.** Then $\gamma_{a'}=[a'\in\mathcal S]$, the columns of $V$ are sums of $B_{a'}$ over the labels of $\mathcal S$ in one hash class, and $P_JU=U$ as soon as every label of $\mathcal S$ has been alone in its class within $\mathcal S$ in some trial. (c) holds with room; computed exactly for one trial in Section 3 ($\mathbb ED_1\le0.0018$ at $k=2$).
- **$f$ at distance exactly $\frac12$, chosen against the first moment.** $f=c\cdot(1-[b_{x_1}=b_{y_1}=1])$ removes a quarter of the computational basis; $f-c=-\frac14(1-Z_{x_1})(1-Z_{y_1})c$ has four words of amplitude $\frac14$, so $A=\frac14$. For the labels $a$ that see these words, $d=1-[\xi\text{ in a subcube of density }\tfrac14]$, so the column at $h(a)$ carries NO $B_a$ component for a quarter of the twirls and $D_1(a)=1$ there. This saturates $\mathbb E_\xi|1-d|^2=\frac14$ and gives $\mathbb ED_J\approx4^{-J}$, below $(3/4)^J$. So the worst case of the first moment is attained, and the Statement survives it. Since $\Pr(d=0)\le\mathbb E|1-d|^2\le\frac14$, no $f$ can do worse than this through $d$ alone.
- **$f$ chosen against the second moment.** A single word with two third bits at amplitude $\frac12$ (and all such words with random signs): on a match the shift has weight $1$; at $k=2$, $r=1$, $D=\{00,11\}$ this shift is unprotected and moves all labels to the other sector. Exact computation in Section 3: $\mathbb E[I_a\|e_a\|^2]$ is $29\%$ of the bound at the card's $\ell$. The Statement survives.
- **$f=c/2$** ($\alpha_0=-\frac12$). $d=\frac12$ always, $|1-d|^2=\frac14$ always, but the projector is insensitive to the scale of a column and $D_1=0$ on isolation. Shows the proof's use of $|1-d|^2$ is lossy, not wrong.
- **$r=0$.** $s$ is the empty vector, $\mathcal S=\mathcal A=\mathbb F_2^{2k}$, $M=4^k$, $t=0$, $\Lambda=\{0,\mathbf 1\}$ for $k\ge2$ and $\Lambda=\mathbb F_2$ for $k=1$, $\ell=\lceil2k+2\log_2(k+1)+4\rceil>2k$. Every step of the proof goes through; with $\mathcal A$ everything, isolation means no collision at all and $e_a=0$. Checked numerically at $k=1,2$.
- **$r=k$.** Forces $k=1$ by the weight condition; then $s=1$, $\mathcal S=\{(1,1)\}$, $U$ has one column, $\ell=8$. Checked numerically.
- **$J=1$.** The right side of (c) is $\frac34\cdot2^r+\frac1{4(k+1)^2}$ while the left side never exceeds $2^{2r-2k}|\mathcal S|\le2^r$; so (c) at $J=1$ says only that a quarter is gained, which the proof gives. No failure.
- **$R=1$.** No role: $R$ enters only through the count in (a). (Whether a vector $f$ with $R=1$ exists at a given $k$ is irrelevant: the Statement is universal over $f$, and the proof never uses $R$ except in (a).)
- **$\ell$ versus $2k$.** For small $r$ the card's $\ell$ exceeds $2k$. Nothing in the Statement or the proof needs $\ell\le2k$.
- **Is (c) compatible with (a) and (b) for the same $W$?** Yes: (a) and (b) hold for every realization of the trials, and only (c) selects one.
- **Could the bound fail because the sector $\mathcal S_{s+Gz}$ of an unprotected shift is one of the protected sectors?** Then some colliding labels are excluded by isolation and the proof's count is an overcount. Harmless.
- **Non-integer $t=r/2$.** $2^t$ is a real threshold; $\Lambda$ is still a union of weight classes. Harmless.

No counterexample found.

### 2. My derivation

**Expansion.** $\langle c_{2k},Z^ec_{2k}\rangle=2^{-6k}\sum_b(-1)^{e\cdot b}=[e=0]$ because the entries of $c_{2k}$ have modulus $2^{-3k}$; so the $Z^ec_{2k}$ are $2^{6k}$ orthonormal vectors and $A=\|f-c_{2k}\|^2\le\frac14$. The word $e=0$ is allowed ($f$ need not have $\langle c_{2k},f\rangle=1$).

**One trial.** A trial is $\omega=(\xi,\pi,h)$, uniform on the finite set $(\mathbb F_2^3)^{2k}\times S_{2k}\times\mathrm{Hom}(\mathbb F_2^{2k},\mathbb F_2^\ell)$, the three components independent. $V=\Phi_{s,\omega}(f)$ read as a $4^k\times2^\ell$ matrix. By linearity of $\Phi$ and S47916 (b),
$$V=\sum_{a'\in\mathbb F_2^{2k}}\gamma_{a'}\,B_{a'}\langle h(a')|,\qquad\gamma_{a'}=[a'\in\mathcal S]+\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a'},$$
$$m_{e,a'}=[z_1=z_2]\,[a'\in\mathcal S_{s+Gz_1}]\,(-1)^{(u_1+u_2)\cdot x'+(v_1+v_2)\cdot y'}\in\{0,1,-1\},$$
where $u_i,v_i,z_i$ are read from $\pi e$. So $m_{e,a'}$ depends on $\pi$ only (not on $h$, not on $\xi$). The column of $V$ at the index $h(a)$ is $\sum_{a':h(a')=h(a)}\gamma_{a'}B_{a'}=dB_a+e_a$ with $d=\gamma_a$ and $e_a=\sum_{a'\ne a,\,h(a')=h(a)}\gamma_{a'}B_{a'}\perp B_a$ (S47915 (a)). Also, by linearity and S47916 (a), $V$ is a sum of at most $R$ scaled stabilizers on $(k,k,\ell)$ qubits.

**Protected shifts.** $\Lambda=\{z:\binom k{|z|}\le2^t\}$ is a union of full weight classes, each of size at most $2^t$, and there are $k+1$ weights: $|\Lambda|\le(k+1)2^t$, $0\in\Lambda$. $\mathcal A=\bigcup_{z\in\Lambda}\mathcal S_{s+Gz}\supseteq\mathcal S$ is a fixed set (it depends on $s,G,k,r$ only, not on any random choice), and $|\mathcal A|\le|\Lambda|\cdot2M\le2M(k+1)2^t$ by S47915 (b); this is where the weight condition on $D$ is used.

For a fixed word $e$ with $W$ third bits: if $W$ is odd there is no match. If $W=2w$ and $\binom kw\le2^t$, a match has $|z_1|=w$, so $z_1\in\Lambda$. If $\binom kw>2^t$, $\Pr_\pi(z_1=z_2)\le\binom kw^{-1}<2^{-t}$ by S47916 (c). In all cases $\Pr_\pi(z_1=z_2\notin\Lambda)\le2^{-t}$.

**Isolation.** $I_a=1$ iff no $a'\in\mathcal A\setminus\{a\}$ has $h(a')=h(a)$. It is a function of $h$ alone. For a uniform linear $h$ (a uniform $\ell\times2k$ matrix) and $v\ne0$, $h(v)$ is uniform on $\mathbb F_2^\ell$ (some coordinate of $v$ is $1$, and the corresponding column of the matrix is uniform and independent of the rest), so $\Pr(h(a')=h(a))=\Pr(h(a+a')=0)=2^{-\ell}$ exactly. Only this one-pair probability is used (union bound and linearity of expectation); no pairwise independence is needed. Since $\ell\ge2k-\frac r2+2\log_2(k+1)+4$,
$$2^{-\ell}\le\frac{2^{-(2k-r)}2^{-r/2}}{16(k+1)^2}=\frac{M^{-1}2^{-t}}{16(k+1)^2},\qquad\Pr(I_a=0)\le|\mathcal A|2^{-\ell}\le\frac1{8(k+1)}\le\frac1{16}.$$

**First moment.** Fix $(\pi,h)$. $1-d=-\sum_e\alpha_e(-1)^{\xi\cdot e}m_{e,a}$, and $\mathbb E_\xi(-1)^{\xi\cdot(e+e')}=[e=e']$, so $\mathbb E_\xi|1-d|^2=\sum_e|\alpha_e|^2m_{e,a}^2\le A\le\frac14$ for EVERY $(\pi,h)$.

**Second moment.** Fix $(\pi,h)$ with $I_a=1$. Every $a'\ne a$ with $h(a')=h(a)$ lies outside $\mathcal A$. For such $a'$: $[a'\in\mathcal S]=0$ since $\mathcal S\subseteq\mathcal A$; and $m_{e,a'}\ne0$ forces $z_1=z_2$ and $a'\in\mathcal S_{s+Gz_1}$, which with $a'\notin\mathcal A$ forces $z_1\notin\Lambda$. By orthonormality of the $B_{a'}$ and the same twirl average,
$$\mathbb E_\xi\|e_a\|^2=\sum_{a'\ne a,\ h(a')=h(a)}\ \sum_e|\alpha_e|^2m_{e,a'}^2\ \le\ \sum_e|\alpha_e|^2\,[z_1=z_2\notin\Lambda]\cdot N_e(\pi,h),$$
$$N_e(\pi,h)=\#\{a'\ne a:\ a'\in\mathcal S_{s+Gz_1},\ h(a')=h(a)\}.$$
The right side is nonnegative for every $(\pi,h)$, so $I_a\,\mathbb E_\xi\|e_a\|^2\le$ right side holds for all $(\pi,h)$, isolated or not. This is the step "drop $I_a$", and it is legitimate: it is a pointwise inequality between $I_a\cdot X$ and a nonnegative $Y$ with $X\le Y$ on $\{I_a=1\}$; nothing is conditioned on isolation. (The right side also counts labels $a'\in\mathcal A$ when $\mathcal S_{s+Gz_1}$ happens to coincide with a protected sector, which only makes it larger.)

Now average over $h$ with $\pi$ fixed: the set $\mathcal S_{s+Gz_1}$ depends on $(\pi,e)$ and not on $h$, and $h$ is independent of $\pi$, so $\mathbb E_hN_e\le|\mathcal S_{s+Gz_1}|\,2^{-\ell}\le2M2^{-\ell}$ (S47915 (b), every sector). Then average over $\pi$: $\Pr_\pi(z_1=z_2\notin\Lambda)\le2^{-t}$. Since $I_a$ does not depend on $\xi$,
$$\mathbb E\bigl[I_a\|e_a\|^2\bigr]=\mathbb E_{\pi,h}\bigl[I_a\,\mathbb E_\xi\|e_a\|^2\bigr]\le2M\,2^{-\ell-t}A\le\tfrac12M2^{-\ell-t}.$$

**Contraction.** $P_j$ is the projector on the span of the columns of $V_1,\dots,V_j$; $D_j=\|(I-P_j)B_a\|^2=\min_{v\in\operatorname{ran}P_j}\|B_a-v\|^2$. Let $c=dB_a+e_a$ be the column of $V_j$ at $h_j(a)$; then $v=P_{j-1}(B_a-c)+c\in\operatorname{ran}P_j$ and $B_a-v=(I-P_{j-1})(B_a-c)$, so
$$D_j\le\|(1-d)(I-P_{j-1})B_a-(I-P_{j-1})e_a\|^2\le2|1-d|^2D_{j-1}+2\|e_a\|^2,$$
and always $D_j\le D_{j-1}$. Hence pointwise
$$D_j\le(1-I_a)D_{j-1}+I_a\bigl(2|1-d|^2D_{j-1}+2\|e_a\|^2\bigr),$$
where $I_a,d,e_a$ are functions of $\omega_j$ only and $D_{j-1}$ (through $P_{j-1}$) is a function of $\omega_1,\dots,\omega_{j-1}$ only. The trials are independent, so conditioning on $\omega_1,\dots,\omega_{j-1}$ freezes $D_{j-1}$ and leaves the law of $\omega_j$ unchanged: this is a correct use of conditioning, the dependence of $P_{j-1}$ on the past is entirely inside the frozen factor $D_{j-1}$ and inside the contraction $\|(I-P_{j-1})e_a\|\le\|e_a\|$. With $p=\Pr(I_a=1)$ and $\mathbb E[I_a|1-d|^2]=\mathbb E_{\pi,h}[I_a\mathbb E_\xi|1-d|^2]\le p/4$,
$$\mathbb E[D_j\mid\omega_1,\dots,\omega_{j-1}]\le\bigl(1-p+\tfrac p2\bigr)D_{j-1}+M2^{-\ell-t}\le\tfrac34D_{j-1}+M2^{-\ell-t}$$
(using only $p\ge\frac12$; in fact $p\ge\frac{15}{16}$). Taking expectations and iterating from $D_0=1$: $\mathbb ED_J\le(3/4)^J+M2^{-\ell-t}\sum_{i\ge0}(3/4)^i=(3/4)^J+4M2^{-\ell-t}$.

**Sum over labels and realization.** $P_JU-U$ has columns $-(I-P_J)B_a$ for $a\in\mathcal S$ and $0$ elsewhere, so $\|P_JU-U\|_F^2=\sum_{a\in\mathcal S}D_J(a)$, and with $|\mathcal S|\le M$ and $2^{2r-2k}=2^r/M$:
$$2^{2r-2k}\,\mathbb E\|P_JU-U\|_F^2\le2^r(3/4)^J+4\cdot2^rM2^{-\ell-t}=2^r(3/4)^J+4\cdot2^{2k-\ell-t}\le2^r(3/4)^J+\frac4{16(k+1)^2},$$
because $2k-\ell-t\le\frac r2-t-2\log_2(k+1)-4=-2\log_2(k+1)-4$. The probability space is finite, so some realization $(\omega_1,\dots,\omega_J)$ has the left side at most its mean. This is the only property that needs a good realization; (a) and (b) hold for every realization, so there is no conflict between the three properties. Put $P=P_J$, $W=PU$.

(b) $P$ is an orthogonal projector (Hermitian idempotent, complex in general), and $\|PU\|_{op}\le\|U\|_{op}=1$ (S47915 (c); or directly, the nonzero columns of $U$ are orthonormal).

(a) Every column of $W=P_JU$ lies in $\operatorname{ran}P_J$, the column space of the $4^k\times J2^\ell$ matrix $[V_1\ \cdots\ V_J]$, so $W=[V_1\cdots V_J]K$ for some $J2^\ell\times4^k$ matrix $K$; cutting $K$ into $J$ blocks, $W=\sum_jV_jK_j$. Each $V_j=\sum_{i\le R}s'_{j,i}$ with $s'_{j,i}$ scaled stabilizers on $(k,k,\ell)$ qubits, and as a tensor $(s'K_j)_{b,b',a}=\sum_gs'_{b,b',g}(K_j)_{g,a}$, which is $(\mathrm{id}\otimes\mathrm{id}\otimes K_j^{\mathsf T})s'$ with $K_j^{\mathsf T}:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$. At most $JR$ terms. Note that (a) does not follow from the bare fact "$W=PU$ for some projector $P$"; it follows from $P$ being the projector on the joint column space of the $V_j$, which is what the proof constructs. The Statement asserts (a) and (b) for the same $W$, which is what is proved.

(c), last sentence: $r\le k$ gives $2^r(3/4)^{4k}\le2^k(81/256)^k=(81/128)^k$.

Every step of Section 4 of the notes agrees with this derivation, and the notes agree with Lemma "column" of the manuscript (whose $\ell=\lceil2k-r+t+2\log(k+1)+4\rceil$ with $t=r/2$ is the card's $\ell$). The generalisation from $J=4k$ to any $J\ge1$ is harmless: $J$ enters only through the iteration.

### 3. Computation (my own scripts, not `verify_rates.py`)

Scripts in `/private/tmp/claude-501/s/459997762432/scratchpad/referee02/`: `s47917_lib.py`, `s47917_core.py`, `s47917_run.py` (and `phi_lib.py`, the gate-level $\Phi$ of my S47916 report). Run through `scripts/run_capped.py --gib 2 --floor 10`, one job at a time, peak memory $0.09$ GiB.

**Method.** In the basis $B_{a'}$ a trial matrix is $V=\sum_{a'}\gamma_{a'}B_{a'}\langle h(a')|$. For a vector $f$ given by its coefficients $\alpha$, the table $\gamma_{a'}(\xi,\pi)$ is computed for ALL $\xi$ and ALL $\pi$ by a Walsh transform over $e$. For each $f$ this table is compared with the literal gate-level map applied to the actual vector $f$ on $6k$ qubits (six random $(\xi,\pi,h)$ per $f$; agreement to $10^{-15}$ in every case), so the experiment does not presuppose S47916 (b). The column space of $V$ depends on $h$ only through $\ker h$, and columns with different hash values have disjoint label supports, so for one trial $D_1(a)=\|e_a\|^2/(|d|^2+\|e_a\|^2)$ (and $1$ if the column vanishes). Summing over all subspaces $K\le\mathbb F_2^{2k}$ with the exact probability $\Pr(\ker h=K)=2^{-\ell\dim K}\prod_{i<2k-\dim K}(1-2^{i-\ell})$ gives EXACT one-trial expectations. For $J\ge2$: Monte Carlo with literally sampled $(\xi,\pi,h)$ and an SVD of the joint column matrix.

**Instances.** $k=1$, $D=\mathbb F_2$, $s=1$ ($|\mathcal S|=1\le M=2$, $\Lambda=\mathbb F_2$, $|\mathcal A|=4$, $\ell=8$). $k=2$, $D=\{00,11\}$, $s=1$ ($|\mathcal S|=6\le M=8$, $\Lambda=\{00,11\}$, so shifts of weight $1$ are unprotected and land in the other sector; $|\mathcal A|=6$, $\ell=11$). Further instances are listed at the end of this section.

**Vectors $f$, all at distance exactly $\frac12$ except the first.** $f=c$; $f=c/2$; three "cuts" $f=c\cdot(1-[b_q=b_{q'}=1])$ for the qubit pairs $(x_1,y_1)$, $(t_1,t_2)$, $(x_1,x_2)$ (remove a quarter of the computational basis); a complex Gaussian error; one word with two third bits at amplitude $\frac12$; all words with exactly two third bits, random signs; all words with no third bit, equal amplitudes.

**One trial, exact, for $\ell\in\{1,2,3,4,6\}$ and the card's $\ell$** (the proof's inequalities hold for every $\ell$, and small $\ell$ is where collisions are frequent). For every instance, every $f$, every $\ell$ and every $a\in\mathcal S$:

- $\max_\pi\mathbb E_\xi|1-d|^2\le A$ held, with equality $0.2500$ for the cuts on $(x_1,y_1)$, $(x_1,x_2)$, for $f=c/2$ and for the equal $W=0$ words;
- $\Pr(I_a=0)\le(|\mathcal A|-1)2^{-\ell}$ held; e.g. $k=2$: $0.4873\le0.625$ at $\ell=3$, $2.439\cdot10^{-3}\le2.441\cdot10^{-3}$ at $\ell=11$ (against $\frac1{8(k+1)}=0.0417$);
- $\mathbb E[I_a\|e_a\|^2]\le2M2^{-\ell-t}A$ held; the largest ratio is for the single word with two third bits at $k=2$: $4.06\cdot10^{-4}$ against $1.38\cdot10^{-3}$ at $\ell=11$, $5.98\cdot10^{-2}$ against $3.54\cdot10^{-1}$ at $\ell=3$. The exact value agrees with the hand count $A\cdot\frac13\cdot10\cdot2^{-\ell}$ (match probability $\frac13$, ten labels in the other sector) up to the isolation factor;
- $\mathbb ED_1\le(1-p)+2pA+4M2^{-\ell-t}A$ (the contraction with $D_0=1$) held with room in every case;
- at the card's $\ell$: $\mathbb ED_1\le\frac34+M2^{-\ell-t}$ per label and $2^{2r-2k}\mathbb E\|P_1U-U\|_F^2\le2^r\frac34+\frac1{4(k+1)^2}$. Largest exact values: $0.2500$ per label ($k=1$, cut on $(x_1,y_1)$) and $0.2507$ per label, $0.3761$ for the normalised sum ($k=2$, $r=1$, the cuts on $(x_1,y_1)$ and $(x_1,x_2)$), against bounds $0.7555$, $0.7528$ and $1.5278$.

**$J$ trials, Monte Carlo at the card's $\ell$** ($3000$ samples per point at $k=1$, $1200$ at $k=2$; value of $2^{2r-2k}\|P_JU-U\|_F^2$, mean $\pm$ standard error, against the right side of (c)). The only vectors with a visible value are the cuts on $(x_1,y_1)$ and $(x_1,x_2)$; for all other $f$ the mean is below $0.005$ at $J=1$ and $0$ to the sampling resolution for $J\ge2$.

| instance, $f$ = cut on $(x_1,y_1)$ | $J=1$ | $J=2$ | $J=3$ | $J=4$ | $J=8$ | $J=16$ |
|---|---|---|---|---|---|---|
| $k=1,r=1$: mean | $0.235\pm0.008$ (exact $0.2500$) | $0.070\pm0.005$ | $0.015\pm0.002$ | $0.003\pm0.001$ | $0$ | $0$ |
| $k=1,r=1$: bound (c) | $1.5625$ | $1.1875$ | $0.9063$ | $0.6953$ | $0.2627$ | $0.0826$ |
| $k=2,r=1$: mean | $0.388\pm0.006$ (exact $0.3760$) | $0.095\pm0.005$ | $0.024\pm0.003$ | $0.006\pm0.001$ | $0$ | $0$ |
| $k=2,r=1$: bound (c) | $1.5278$ | $1.1528$ | $0.8715$ | $0.6606$ | $0.2280$ | $0.0478$ |
| $k=2,r=0$: mean | $0.2509\pm0.0005$ (exact $0.2510$) | $0.064\pm0.002$ | not recorded | $0.004\pm0.001$ | $0$ | $0$ |
| $k=2,r=0$: bound (c) | $0.7778$ | $0.5903$ | | $0.3442$ | $0.1279$ | $0.0378$ |

The Monte Carlo value at $J=1$ agrees with the exact one-trial value in every case (the $k=1$, $r=1$ and $k=2$, $r=1$ entries are $1.9$ standard errors off, in opposite directions). The observed decay is about $4^{-J}$, as it must be for this $f$: with an injective hash $D_1(a)\in\{0,1\}$ and $D_1(a)=1$ exactly when $d=0$, which for the cut happens for a quarter of the twirls. No violation of (c), of the per-label recursion, or of any intermediate inequality was found in any instance.

**Further instances.** $k=1$, $r=0$ ($|\mathcal S|=M=4$, $\ell=8$): exact one-trial value $0.2529$ for the cut on $(x_1,y_1)$ against $0.8125$; $J=2$: $0.068\pm0.002$ against $0.625$. $k=2$, $r=0$ ($|\mathcal S|=M=16$, $\Lambda=\{00,11\}$, $\mathcal A$ = all labels, $\ell=12$): in the table. In both, $\mathbb E[I_a\|e_a\|^2]=0$ exactly, as the proof predicts when $\mathcal A$ is everything.

**Adversarial search.** A hill climb on the sphere $\|f-c\|=\frac12$ at $k=1$ (both $r$), maximising the exact one-trial value at the card's $\ell$, 500 steps from the cut and from five random starts: nothing above the cut's value ($0.2529$ for $r=0$, $0.2500$ for $r=1$); random starts stay below $0.006$. The landscape is nearly flat (the value is essentially $\Pr(d=0)$), so this search is weak evidence only; the structural reason is $\Pr_\xi(d=0)\le\mathbb E_\xi|1-d|^2\le\frac14$.

**Limits of the computation.** At $k\le2$ the card's $\ell$ exceeds $2k$ ($8>2$, $11>4$, $12>4$), so the hash is injective with probability about $0.99$ and the bound (c) has a lot of room; the regime $\ell<2k$ that the application needs starts at large $k$ and cannot be simulated. That is why the intermediate inequalities were also evaluated exactly at small $\ell$, where collisions dominate.

### 4. The points the brief asked to scrutinise

1. **Which random choices each quantity depends on.** $\mathcal A$, $\Lambda$, $\mathcal S$: none. $I_a$: $h$ only. $m_{e,a'}$, $z_1,z_2$, the sector $\mathcal S_{s+Gz_1}$ of a word: $\pi$ only. The signs $(-1)^{\xi\cdot e}$: $\xi$ only. $d=\gamma_a$: $(\xi,\pi)$. $e_a$: $(\xi,\pi,h)$. $D_{j-1}$, $P_{j-1}$: trials $1,\dots,j-1$ only. Correct in the notes.
2. **Dropping the isolation indicator.** Legitimate, as a pointwise inequality $I_a\cdot X\le Y$ with $Y\ge0$ and $X\le Y$ on $\{I_a=1\}$ (Section 2, second moment). The notes say "the right side no longer contains $I_a$", which is this.
3. **Conditioning on earlier trials.** Correct: independence of $\omega_j$ from the past, and $P_{j-1}$ enters only through the frozen number $D_{j-1}$ and through $\|(I-P_{j-1})e_a\|\le\|e_a\|$, which holds for every projector.
4. **The collision probability $2^{-\ell}$.** Exact for a uniform linear map and a fixed pair $a\ne a'$. For $a'$ ranging over $\mathcal S_{s+Gz_1}$, which depends on $\pi$: the expectation over $h$ is taken with $\pi$ fixed, and $h$ is independent of $\pi$, so linearity of expectation gives $|\mathcal S_{s+Gz_1}|2^{-\ell}$. No independence between different collision events is used anywhere (only the union bound for $I_a$ and linearity of expectation for the count), so the dependencies that a linear hash creates between collisions do not matter.
5. **Count of protected labels and the arithmetic of $\ell$.** $|\mathcal A|\le2M(k+1)2^t$ and $2^{-\ell}\le M^{-1}2^{-t}/(16(k+1)^2)$ give $\Pr(I_a=0)\le\frac1{8(k+1)}$ and $4\cdot2^{2k-\ell-t}\le\frac1{4(k+1)^2}$. Both constants in the Statement come out exactly. `s47917_arith.py` checks in exact integer arithmetic, for all $1\le k\le400$ and $0\le r\le k$ (with $\ell$ computed exactly as the least integer with $2^{2\ell}\ge2^{4k-r+8}(k+1)^4$, which agreed with the floating-point ceiling in every case): the squares of $4\cdot2^{2k-\ell-r/2}\le\frac1{4(k+1)^2}$ and of $2M(k+1)2^{r/2}2^{-\ell}\le\frac1{8(k+1)}$, and $2^r(3/4)^{4k}\le(81/128)^k$. Equality occurs in the first (e.g. $k=1$, $r=0$, $\ell=8$: $4\cdot2^{-6}=\frac1{16}$), so the constant $4$ in $\ell$ cannot be lowered with this proof.
6. **The realization argument.** Legitimate: finite probability space, one nonnegative random variable, and (a), (b) hold surely.
7. **(a) from $W=PU$.** Follows from the construction of $P$ as the projector on the column space of $[V_1\cdots V_J]$, not from $W=PU$ alone; the Statement does not claim the latter. $K_j^{\mathsf T}$ acts on the hash register only.

### 5. Remarks (none is a gap)

1. The contraction factor $\frac34$ is not sharp: $p\ge1-\frac1{8(k+1)}\ge\frac{15}{16}$ gives $1-\frac p2\le\frac{17}{32}$ with the same proof, and the cut example shows that no argument can go below $\frac14$ per trial. This affects only the choice of $J$, which is free in the card.
2. The proof bounds $D_j$ through $|1-d|^2$, although the projector does not see the scale of a column ($f=c/2$ gives $|1-d|^2=\frac14$ and $D_1=0$). Lossy, not wrong.
3. The notes write "$m_e,m_{e,a'}\in\{0,1,-1\}$ depend on $(\pi,h)$ and not on $\xi$". In fact they depend on $\pi$ only; $h$ enters only through which $a'$ are summed. Harmless.
4. The notes' sentence "Use this bound when $a$ is isolated in trial $j$ and $D_j\le D_{j-1}$ otherwise" is the pointwise inequality displayed in my Section 2; the factor $2\cdot\frac p4=\frac p2$ in $(1-p+\frac p2)$ needs $\mathbb E[I_a|1-d|^2]\le\frac p4$, which uses that the first-moment bound holds for every $(\pi,h)$ and that $I_a$ does not depend on $\xi$. The notes say exactly this.
5. In the Statement, (a) refers to the $\ell$ fixed above it, so the terms $s'$ live on $(k,k,\ell)$ qubits with that $\ell$; for small $r$ this $\ell$ is larger than $2k$ and the "compression" is vacuous, which is consistent with the use in S47919 (only large $k$ and $r=\lfloor\rho k\rfloor$ matter there).
6. (c) for small $J$ is weaker than the trivial bound $2^{2r-2k}\|W-U\|_F^2\le2^{2r-2k}|\mathcal S|\le2^r$ only by the factor $(3/4)^J$; it becomes useful when $(3/4)^J\ll2^{-r}$, e.g. $J=4k$.
7. The Description's "isolated with probability at least $\frac12$" is the weak form of $\ge1-\frac1{8(k+1)}$.
8. The weight condition on $D$ enters only through the bound $2M$ on the protected and the shifted sectors. $W$, $P$ and the realization depend on $f$.
9. The card's Evidence cites `verify_rates.py`, part 5, for the arithmetic of $\ell$; I did not run or rely on that script.
10. Scope of this report: the Statement of S47917, taking S47915 and S47916 as stated (I refereed both separately and found them correct). Nothing here concerns the later cards that use this one.

Verdict: Correct

# 03-referee-s47918

## Referee report 03 on S47918

Card: S47918, "Rank budget of a decoded approximation to the partial-swap factor". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 5 (conventions from Section 1), against the `## Statement` of the card and the `## Statement` sections of S47900, S41561, S47903, S47904, S47912, S47915, S0001. S47912 is taken as given (it is an unchecked import and not refereed here). Fresh context; no other referee file was read.

Method: every inequality of Section 5 was re-derived by hand from the cited Statements (Sections 1 to 6 below), the use of each cited card was compared with its Statement (Section 7), and the Statement was tested numerically against two exact decodings (Section 8). The manuscript's Lemma 6 and Section 2 were read for comparison; the notes follow them, with explicit quantifiers.

### 1. Hypotheses of the Statement and what they give

Notation of the card: $y_t=\sqrt{1-t^2}$, $W_t=2(t+y_t)$, $L_x(t)=1-xt-y_xy_t$, $\lambda=4(1-y_u)/W_u$, $C_x(u)=1-\log_2(1+2^{-\lambda})-4L_x(u)/W_u$.

- $0<\lambda$ because $y_u<1$, and $\lambda<1$ is assumed.
- $L_x(u)=1-(x,y_x)\cdot(u,y_u)\ge0$ (inner product of two unit vectors). Hence $C_x(u)\le1-\log_2(1+2^{-\lambda})<1$, so $0<\rho<1$ and $r=\lfloor\rho k\rfloor\le\rho k<k$. For small $k$ one can have $r=0$; then $D=\{0\}$, $R_0=0$ below and every step still reads correctly (the value of the zero tensor is $-\infty$). Only large $k$ matters for a $\liminf$.
- Hypothesis of S47915. S47915 needs $k\ge1$ and $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$. From the code condition and $r\le\rho k$,
$$\sum_{d\ne0}2^{-\lambda|d|}\le2^{\,r-k+k\log_2(1+2^{-\lambda})}\le2^{\,k(\rho-1+\log_2(1+2^{-\lambda}))}<1,$$
because $\rho<C_x(u)\le1-\log_2(1+2^{-\lambda})$. Since $0<\lambda<1$ and $|d|\ge1$, $2^{-|d|}\le2^{-\lambda|d|}$, so $\sum_{d\ne0}2^{-|d|}<1$. So the Statement's hypotheses do guarantee the hypothesis of S47915, for every $k\in\mathcal K$, and $U=U_s$ is defined for every $s\in\mathbb F_2^r$ with S47915 (c) available: $\|U\|_{op}=1$, $U$ real, $I=2^rUU^{\mathsf T}-\sum_{d\ne0}\sigma_s(d)S_d$.

### 2. The tensor format and the placement of the legs

S47912 reads $I_{n_A,n_B}$ with row registers of $n_A,n_B$ qubits at $A=(x,y_x)$, $B=(-x,y_x)$ and column registers of $n_A,n_B$ qubits at $A'=-A=(-x,-y_x)$, $B'=-B=(x,-y_x)$. S47903 places four legs of $n_A,n_B,n_A,n_B$ qubits at $(t,y_t),(-t,y_t),(-t,-y_t),(t,-y_t)$ in this order, which is $A,B,A',B'$. So with $n_A=n_B=k$ the two cards use the same placement: (row 1, row 2, column 1, column 2) at the four points of the rectangle in the order of S47903, $w=4k$. The matrices $P=2^rWW^\dagger$, $R_0=\sum_{d\ne0}\sigma_s(d)S_d$ and $X=P-R_0$ all act on two registers of $k$ qubits (the space spanned by the $B_a$), so they have this format; the $2k$-qubit column register of $W$ does not appear in them. I checked this against the notes: same reading.

### 3. Closeness to the identity

By S47915 (c) and $U^{\mathsf T}=U^\dagger$ ($U$ is real), $X-I=2^r(WW^\dagger-UU^\dagger)$. Then
$$\|WW^\dagger-UU^\dagger\|_F\le\|W-U\|_F\,\|W^\dagger\|_{op}+\|U\|_{op}\,\|W-U\|_F\le2\|W-U\|_F,$$
using (ii) and $\|U\|_{op}=1$ from S47915 (c). With $\|I\|_F=2^k$,
$$\frac{\|X-I\|_F}{\|I\|_F}\le2^{r+1-k}\|W-U\|_F=2\sqrt{\theta_k},\qquad\theta_k=2^{2r-2k}\|W-U\|_F^2\to0\ \text{by (iii)}.$$
So (ii) and (iii) are used exactly here and nowhere else. Correct.

### 4. The value of a swap and the bound on $R_0$ at $\eta S_u$

Fix a compatible planar system $H$ and $0<\eta<1$. Write $A_\eta=\eta(u,y_u)$, $B_\eta=\eta(-u,y_u)$, $A'_\eta=-A_\eta$, $B'_\eta=-B_\eta$. With $S_d|p,q\rangle=|p',q'\rangle$, the legs are $p'$ at $A_\eta$, $q'$ at $B_\eta$, $p$ at $A'_\eta$, $q$ at $B'_\eta$.

- Position $i\notin\operatorname{supp}d$: $p'_i=p_i$ and $q'_i=q_i$, two one-qubit wires $A_\eta A'_\eta$ and $B_\eta B'_\eta$, each of length $2\eta$ (opposite points on the circle of radius $\eta$).
- Position $i\in\operatorname{supp}d$: $p'_i=q_i$ and $q'_i=p_i$, wires $A_\eta B'_\eta$ from $\eta(u,y_u)$ to $\eta(u,-y_u)$ and $B_\eta A'_\eta$ from $\eta(-u,y_u)$ to $\eta(-u,-y_u)$, each of length $2\eta y_u$.

A one-qubit wire is the binary label on a pair $J$, with value $W(J)$, the length of the segment (S47900 (ii)); $H$ is additive on site-by-site products. So
$$H_{u,\eta}(S_d)=\eta\bigl[4(k-|d|)+4y_u|d|\bigr]=\eta\bigl[4k-4(1-y_u)|d|\bigr],$$
as in the notes. (Had the column registers been placed at $B',A'$ instead, the swap wires would have length $2\eta u$; the placement is forced by S47912, and the notes use the right one.) The signs $\sigma_s(d)$ are nonzero scalars and do not change $H$.

Sum inequality, first use. The set is $\eta S_u$, a rectangle with sides $2\eta u$, $2\eta y_u$, so $W(\eta S_u)=\eta W_u$; all $S_d$ have one format on it. Hence
$$2^{H_{u,\eta}(R_0)/(\eta W_u)}\le\sum_{d\ne0}2^{[4k-4(1-y_u)|d|]/W_u}=2^{4k/W_u}\sum_{d\ne0}2^{-\lambda|d|}\le2^{4k/W_u}\,2^{\,r-k+k\log_2(1+2^{-\lambda})}.$$
With $r\le\rho k$ and $\rho-1+\log_2(1+2^{-\lambda})=-(C_x(u)-\rho)-4L_x(u)/W_u$ (definition of $C_x(u)$), the exponent is at most $4k/W_u-4kL_x(u)/W_u-(C_x(u)-\rho)k$. Multiplying by $\eta W_u$:
$$H_{u,\eta}(R_0)\le\eta\bigl[4k-4kL_x(u)-\gamma_1k\bigr],\qquad\gamma_1=W_u\,(C_x(u)-\rho)>0 .$$
I re-derived this line by line; it agrees with the notes. $\gamma_1$ depends on $x,u,\rho$ only.

First transport. S47903 with its $b$ equal to $u$, $Z=R_0$, $n_A=n_B=k$, $w=4k$, $c=xu+y_xy_u=1-L_x(u)$ (hypotheses $0<x,u<1$, $0<\eta<1$ hold):
$$H_x(R_0)\le\eta\bigl[4k(1-L_x(u))-\gamma_1k\bigr]+4k\bigl(1-\eta(1-L_x(u))+\tfrac12\eta^2\bigr)=4k-\eta\gamma_1k+2\eta^2k .$$
Correct, for every $k\in\mathcal K$, every system and every $0<\eta<1$.

### 5. The source: the bound on $P$ at $\eta S_b$

Now the rectangle is $\eta S_b$ with points $A_\eta=\eta(b,y_b)$, $B_\eta=\eta(-b,y_b)$, $A'_\eta=-A_\eta$, $B'_\eta=-B_\eta$, and $O$ is the origin. The five points are distinct.

One term. $W$ has row registers of $k,k$ qubits, placed at $A_\eta,B_\eta$, and a column register of $2k$ qubits, placed at $O$. A term is $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ with $s'$ a scalar multiple of a stabilizer state on $(k,k,\ell)$ qubits. S47904 (first clause, $n_A=n_B=k$, any $\ell\ge0$, $\eta>0$, $0<b<1$) is applied to $s'$ itself, before $K$: $H(s')\le\eta[2kb+(1-b)\ell]$ for a nonzero multiple (scalars do not change $H$), and $H=-\infty$ for the zero multiple. The map $\mathrm{id}\otimes\mathrm{id}\otimes K$ is a local linear map at $O$, so the term is a restriction of $s'$ in the sense of S41561 and its value is at most $H(s')$. This is the correct order: S47904 is a statement about stabilizer states only, and it is not applied to the decoded term. Algebra: $2kb+(1-b)\ell=2k-(1-b)(2k-\ell)$. Correct. For $\ell=0$ the third factor of $s'$ is one-dimensional, which S47900 (i) covers.

Sum inequality, second use. All decoded terms have the one format $(2^k,2^k,2^{2k})$ on the triangle $\{A_\eta,B_\eta,O\}$, whose sides are $2\eta b,\eta,\eta$, so $W=\eta(1+b)$ (nondegenerate because $y_b>0$). With at most $N$ terms,
$$2^{H(W)/(\eta(1+b))}\le N\,2^{[2k-(1-b)(2k-\ell)]/(1+b)},\qquad H(W)\le\eta\bigl[2k-(1-b)(2k-\ell)+(1+b)\log_2N\bigr].$$
The sum is taken on the three-point set, so the normalisation $\eta(1+b)$ is the right one; by S47900 (i) the resulting bound on $H(W)$ is the same in any larger set. Correct.

The conjugate. $\overline W=\sum(\mathrm{id}\otimes\mathrm{id}\otimes\overline K)\,\overline{s'}$, and $\overline{s'}$ is again a scalar multiple of a stabilizer state (its stabilizer group is the entrywise conjugate group, and $\overline X=X$, $\overline Z=Z$, $\overline Y=-Y$). Its row registers are placed at $A'_\eta=-\eta(b,y_b)$ and $B'_\eta=-\eta(-b,y_b)$, column register at $O$: this is exactly the configuration of the second clause of S47904 (register $n_A$ at $-\eta(b,y_b)$, $n_B$ at $-\eta(-b,y_b)$, $\ell$ at $O$). The opposite triangle has the same semiperimeter, so $H(\overline W)$ has the same bound. Correct.

Contraction at $O$. $(WW^\dagger)_{(p_1p_2),(q_1q_2)}=\sum_aW_{(p_1p_2),a}\,\overline W_{(q_1q_2),a}$. So $WW^\dagger$ is obtained from the site-by-site product $W\otimes\overline W$ on the five points (two factors at $O$, grouped) by the functional $\sum_a\langle a|\otimes\langle a|$ at $O$, a local linear map into a one-dimensional space, followed by removing the trivial site (S47900 (i)). The legs of the result are $p_1,p_2,q_1,q_2$ at $A_\eta,B_\eta,A'_\eta,B'_\eta$: rows at the first two points of $\eta S_b$, columns at the last two, in the order of S47903. Additivity and monotonicity give
$$H_{b,\eta}(P)=H_{b,\eta}(WW^\dagger)\le H(W)+H(\overline W)\le\eta\bigl[4k-2(1-b)(2k-\ell)+2(1+b)\log_2N\bigr].$$
Correct.

Second transport. S47903 with $c=xb+y_xy_b=1-L_x(b)$, $w=4k$:
$$H_x(P)\le4k+\eta\bigl[2(1+b)\log_2N-2(1-b)(2k-\ell)+4kL_x(b)\bigr]+2\eta^2k=4k+2\eta E_k+2\eta^2k,$$
where $E_k=(1+b)\log_2N-(1-b)(2k-\ell)+2kL_x(b)$ is the bracket of the Statement. Correct.

### 6. The contradiction and the order of quantifiers

Suppose $\liminf_{k\in\mathcal K}E_k/k<0$ (this includes $-\infty$). Then there are $\gamma_2>0$ and an infinite $\mathcal K'\subseteq\mathcal K$ with $E_k\le-\gamma_2k$ on $\mathcal K'$. Put $\eta=\frac14\min(\gamma_1,\gamma_2,1)$; then $0<\eta\le\frac14<1$, and $\eta$ depends on $x,u,\rho$ and on $\gamma_2$ only, not on $k$ and not on the system.

- $2\eta^2\le\frac12\eta\gamma_1$, so $H_x(R_0)\le4k-\frac12\eta\gamma_1k$ for every $k\in\mathcal K$.
- $2\eta^2\le\frac12\eta\gamma_2$, so $H_x(P)\le4k-2\eta\gamma_2k+\frac12\eta\gamma_2k\le4k-\eta\gamma_2k$ for $k\in\mathcal K'$.

Sum inequality, third use, at $S_x$ with $W(S_x)=W_x$, for the two tensors $P$ and $-R_0$ of one format:
$$2^{H_x(X)/W_x}\le2^{H_x(P)/W_x}+2^{H_x(R_0)/W_x}\le2\cdot2^{(4k-\gamma_3k)/W_x},\qquad\gamma_3=\eta\min(\tfrac12\gamma_1,\gamma_2)>0,$$
so $H_x(X)\le4k-\gamma_3k+W_x$. Every inequality so far holds for every compatible planar system with the same constants, so $\sup_HH_x(X)\le4k-\gamma_3k+W_x$ for $k\in\mathcal K'$.

S47912 with $n_A=n_B=k$ ($w=4k$, format of $I_{k,k}$, legs at $A,B,A',B'$, which is the order of $S_x$): $\alpha_k=\log_2(1+3\|I-X\|_F/\|I\|_F)\le\log_2(1+6\sqrt{\theta_k})\to0$, so $\alpha_k<1$ for large $k$ and
$$4k-\sup_HH_x(X)\le\frac{W_x\,h_2(\alpha_k)}{1-\alpha_k}\ \longrightarrow\ 0 .$$
Together: $\gamma_3k-W_x\le W_xh_2(\alpha_k)/(1-\alpha_k)$ for all large $k\in\mathcal K'$, which is false since $\mathcal K'$ is infinite. So $\liminf_{k\in\mathcal K}E_k/k\ge0$, which is the Statement.

Quantifiers. $\eta$ is chosen after $\gamma_1$ (parameters) and $\gamma_2$ (the hypothetical failing subsequence) and before $k$; the two transport bounds are uniform in the system; S47912 is used only as a lower bound on the supremum over the same class (compatible planar systems of S47900) for which the upper bounds were proved; the $\liminf$ is over the given set $\mathcal K$, and (iii) passes to $\mathcal K'$. All in order.

### 7. Use of the cited cards as stated

- S47900: axioms (i), (ii) for pairs (wires), and the consequences listed in its Description (monotonicity, scalar invariance, additivity on products, the sum inequality with the normalisation of the set where the sum is taken). I re-derived each from the axioms of S41561: the sum inequality is $F_I(U+V)\le F_I(U\oplus V)=F_I(U)+F_I(V)$ (fold the direct sum by $(p,q)\mapsto p+q$ at every site); additivity of $H_I$ is multiplicativity of $F_I$; scalar invariance is a local invertible map.
- S47903: used twice with $(b,c)=(u,1-L_x(u))$ and $(b,1-L_x(b))$, legs $k,k,k,k$, $0<\eta<1$. Only the second (quadratic) form of its bound is used.
- S47904: used on stabilizer states with $n_A=n_B=k$ and third register $\ell$ at $O$, first clause for $W$, second clause for $\overline W$; never on a decoded term or on a sum.
- S47912: used once, as stated, with $n_A=n_B=k$.
- S47915: hypothesis verified in Section 1; only (c) is used.
- S0001: the meaning of "stabilizer state". S41561: the axioms.

### 8. Independent sanity test of the Statement (not part of the proof)

The Statement can be tested against exact decodings $W=U$ (so (ii), (iii) hold trivially). By S47915 the sector has $M(1+o(1))$ labels under the code condition. (A) $\ell=0$: $U=\sum_{a\in\mathcal S_s}B_a\langle a|$, $N\le2^{2k-r+1}$ stabilizer terms; the Statement then requires $\rho\le(4b+2L_x(b))/(1+b)$. (B) $\ell=k-r$: for each first half $x$ of the label the admissible $y$ form an affine space, cut into pieces of dimension $k-r$; $N\le2^{k+1}$; the Statement requires $\rho\le(2b+2L_x(b))/(1-b)$. Both right sides tend to $2(1-y_x)$ as $b\to0$ and are larger for $b>0$ on the grid. I computed $\sup_uC_x(u)$ (over $u$ with $\lambda<1$) on a grid of $x$ from $0.001$ to $0.999$ (script `/private/tmp/claude-501/s/459997762432/scratchpad/referee03/sanity.py`, 40 digits): it is always below $2(1-y_x)$, e.g. $9.980\cdot10^{-7}$ against $1.000\cdot10^{-6}$ at $x=0.001$, $8.497\cdot10^{-4}$ against $9.002\cdot10^{-4}$ at $x=0.03$, $0.2151$ against $0.4272$ at $x=0.61767$. So the Statement is not contradicted by these decodings; the ratio tends to $1$ as $x\to0$, so the Statement is close to sharp there. This is a consistency check only.

### 9. Remarks

1. (Not a gap.) For $k<1/\rho$ one has $r=0$, $D=\{0\}$ and $R_0=0$; the notes do not mention it. Every step reads correctly with value $-\infty$ for the zero tensor, and finitely many $k$ do not affect the $\liminf$.
2. (Not a gap.) The consequences of the axioms that the proof needs are in the Description of S47900, not in its Statement. I re-derived them (Section 7), so nothing is taken on trust beyond the axioms.
3. (Not a gap.) The notes say "All terms have the format $(k,k,2k)$" before summing; this is needed for the sum inequality and holds because $K$ maps into $(\mathbb C^2)^{\otimes2k}$ for every term, as (i) of the Statement requires.
4. (Not a gap.) Condition (i) with "at most $N$" and a zero multiple allowed is covered: fewer or zero terms only lower the sum.
5. (Not a gap.) The card's title abbreviates the conclusion in a garbled way ("U - (1+b) log N >= ..."); the Statement is unambiguous and is what was judged.
6. (Not a gap.) The effective strength of the card is that of S47912, which was taken as given and not examined.

Conditions (i), (ii), (iii) are exactly what the proof uses: (i) in Section 5, (ii) and (iii) in Section 3.

Verdict: Correct

# 03-referee-s47919

## Referee report 03 on S47919

Card: S47919, "Approximate CCZ rank at error 1/2 - liminf of log chi_(1/2)(CCZ^(2k)) / k exceeds 0.027225". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 6, against the `## Statement` of the card and the `## Statement` sections of S47915, S47917, S47918, S0040, S0001, each taken exactly as written. Fresh context; no other referee file was read. The numbers were recomputed by my own script, not by `verify_rates.py`.

### 1. The general inequality

Fix $0<x,u,b<1$ and $0<\rho<1$ with $\lambda=4(1-y_u)/W_u<1$ and $\rho<C_x(u)$. These are the parameter hypotheses of S47918 ($\rho>0$ there). Recall $L_x(u)\ge0$, so $\rho<C_x(u)\le1-\log_2(1+2^{-\lambda})$.

**Existence of the code, for every $k\ge1$.** Put $r=\lfloor\rho k\rfloor\le\rho k<k$ and $q=(1+2^{-\lambda})/2$. For a uniformly random $k\times r$ matrix $A$ over $\mathbb F_2$ and a fixed $v\ne0$, $Av$ is uniform on $\mathbb F_2^k$, and $\mathbb E\,2^{-\lambda|z|}=q^k$ for uniform $z$ (independent coordinates). So
$$\mathbb E\sum_{v\ne0}2^{-\lambda|Av|}=(2^r-1)\,q^k<2^rq^k=2^{\,r-k+k\log_2(1+2^{-\lambda})}\le2^{\,k(\rho-1+\log_2(1+2^{-\lambda}))}<1 .$$
Some $A$ has the sum at most its mean, hence below $1$. If $Av=0$ for some $v\ne0$ that term alone is $2^0=1$; so $A$ is injective, $D=A\mathbb F_2^r$ has dimension $r$, and $\sum_{d\in D\setminus\{0\}}2^{-\lambda|d|}=\sum_{v\ne0}2^{-\lambda|Av|}\le2^rq^k$. This is the code condition of S47918. As in my report on S47918, it gives $\sum_{d\ne0}2^{-|d|}\le\sum_{d\ne0}2^{-\lambda|d|}<1$ (because $0<\lambda<1$), the hypothesis of S47915 and S47917. Correct.

**The approximant.** $c_{2k}$ is a unit vector on $6k$ qubits. Put $R_k=\chi_{1/2}(c_{2k})\ge1$. By S0040 there is a set $S$ of $R_k$ stabilizer states with $\|P_Sc_{2k}\|^2\ge\frac34$; $f=P_Sc_{2k}$ lies in their span and $\|f-c_{2k}\|^2=1-\|P_Sc_{2k}\|^2\le\frac14$. So $f$ and $R=R_k$ satisfy the hypothesis of S47917.

**S47917.** Its hypotheses: $k,D,G,r,M$ as in S47915 with the weight condition (verified above); $s$ with $|\mathcal S_s|\le M$, which exists by S47915 (b); $J\ge1$, here $J=4k$; $\ell=\lceil2k-\frac r2+2\log_2(k+1)+4\rceil$; $f$ as above. Its conclusions, as stated: a $4^k\times4^k$ matrix $W$ with (a) $W$ a sum of at most $JR=4kR_k$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$, with the same reading of the indices, the same kind of $s'$ on $(k,k,\ell)$ qubits and the same kind of $K$ as in (i) of S47918; (b) $\|W\|_{op}\le1$; (c) for $J=4k$, $2^{2r-2k}\|W-U\|_F^2\le(81/128)^k+\frac1{4(k+1)^2}$, which tends to $0$. So (i), (ii), (iii) of S47918 hold with $N=4kR_k\ge1$, this $\ell\ge0$, $U=U_s$ for the same $G$ and $s$, and $\mathcal K$ the set of all positive integers. The clause "(for $J=4k$ ...)" is part of the Statement of S47917; it is $2^r(3/4)^{4k}\le2^k(81/256)^k$.

**The bound on $2k-\ell$.** $\ell<2k-\frac r2+2\log_2(k+1)+5$ and $r>\rho k-1$, so
$$2k-\ell>\frac r2-2\log_2(k+1)-5>\frac{\rho k}2-2\log_2(k+1)-\frac{11}2 ,$$
which is stronger than the $-6$ of the notes. (Also checked by machine for $k\le2000$ at $\rho=0.21507$.)

**The limit.** S47918 gives $\liminf_kE_k/k\ge0$ with $E_k=(1+b)\log_2(4kR_k)-(1-b)(2k-\ell)+2kL_x(b)$. Since $1-b>0$,
$$E_k\le(1+b)\log_2R_k-(1-b)\frac{\rho k}2+2kL_x(b)+(1+b)\log_2(4k)+(1-b)\bigl(2\log_2(k+1)+6\bigr),$$
and the last two terms are $o(k)$. Hence $(1+b)\liminf_k\log_2R_k/k-(1-b)\rho/2+2L_x(b)\ge0$; dividing by $1+b>0$ gives the displayed inequality of the Statement. Correct.

### 2. The numbers

Script: `/private/tmp/claude-501/s/459997762432/scratchpad/referee03/rates.py`, run through `scripts/run_capped.py`. Three independent evaluations at $(x,u,b,\rho)=(0.61767,\,0.85672,\,0.57331,\,0.21507)$: `mpmath` at 80 digits, Python `decimal` at 80 digits (its own square root, logarithm and exponential), and `mpmath` interval arithmetic at 60 digits, which gives rigorous enclosures. The first two agree to 39 printed digits, and all three give:

| quantity | value |
|---|---|
| $\lambda$ | $0.70559941118320665945498641498184\ldots$ |
| $W_u$ | $2.74500355422242404850924364018620\ldots$ |
| $L_x(u)$ | $0.06519968211042938258421714592645\ldots$ |
| $C_x(u)$ | $0.21507719621106985379764872882037\ldots$ |
| $L_x(b)$ | $0.00152514759444752758598379436320\ldots$ |
| right side | $0.02722528551976720724334836190807\ldots$ |

Interval enclosures (60 digits): $\lambda\in[0.7055994111832066594549864149818421461313750,\ 0.7055994111832066594549864149818421461313751]$, and likewise for $C_x(u)$ and the right side with widths below $10^{-57}$. So:

- $0<\lambda<1$, with $1-\lambda=0.2944\ldots$;
- $C_x(u)-0.215077=1.9621\ldots\cdot10^{-7}>0$, and $0.215077>0.21507=\rho$; the actual margin is $C_x(u)-\rho=7.1962\ldots\cdot10^{-6}$;
- right side $-\,0.027225=2.8552\ldots\cdot10^{-7}>0$;
- $0<x,u,b<1$ and $0<\rho<1$ hold by inspection.

These agree with the figures quoted in the card and in the notes ($0.7055994\ldots$, $0.2150771962\ldots$, $0.0272252855\ldots$, margins $1.96\cdot10^{-7}$ and $2.86\cdot10^{-7}$). The hypotheses hold at the stated point and the right side exceeds $0.027225$; with the general inequality, $\liminf_k\log_2\chi_{1/2}(c_{2k})/k\ge0.027225285\ldots>0.027225$, strictly. Correct.

### 3. Remarks

1. (Not a gap.) For $k<1/\rho$ (here $k\le4$) one has $r=0$ and $D=\{0\}$. S47915 and S47917 are stated for "a subspace of dimension $r$" and read correctly at $r=0$, but to avoid the question take $\mathcal K=\{k:\ k\ge1/\rho\}$ in S47918; the $\liminf$ over $k\to\infty$ is unchanged. The notes use all positive integers.
2. (Not a gap.) The margin "$1.96\cdot10^{-7}$" quoted in the card is $C_x(u)-0.215077$; the margin that matters for the hypothesis $\rho<C_x(u)$ is $7.2\cdot10^{-6}$.
3. (Not a gap.) The notes bound $2k-\ell$ from below with the constant $6$; $\frac{11}2$ suffices. Either is $o(k)$.
4. (Not a gap.) The Statement asks for $0<\rho<1$; this is implied by $\rho<C_x(u)<1$, as the card's History says.
5. (Not a gap.) The theorem inherits its strength from S47917 and S47915 (status `proved`, not refereed by me) and, through S47918, from the unchecked import S47912. Each was used exactly as its Statement says: S47917 with $J=4k$, its own $\ell$, $R=R_k$ and a smallest sector; S47918 with $N=4kR_k$ and the same $\ell$, $G$, $s$; S47915 (b) for the choice of $s$.
6. (Not a gap.) Sanity: the right side is at most $\rho/2<1/2$ and $\chi_{1/2}(c_{2k})\le2^{6k}$ trivially, so the Statement does not contradict the trivial upper bound.

Verdict: Correct

# 03-referee-s47920

## Referee report 03 on S47920

Card: S47920, "Clifford averaging on tensor powers of T and CCZ states". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 7, against the `## Statement` of the card and the definitions S0001 and S0040. Fresh context; no other referee file was read. I re-derived each step by hand and checked the small cases exactly by my own script (`/private/tmp/claude-501/s/459997762432/scratchpad/referee03/averaging.py`, run through `scripts/run_capped.py`).

### 1. The two random Clifford unitaries

**One $T$ state.** $D=(X+Y)/\sqrt2$ has entries $D_{01}=(1-i)/\sqrt2=e^{-i\pi/4}$, $D_{10}=e^{i\pi/4}$, zero diagonal. It is Hermitian with $D^2=\frac12(X^2+Y^2+XY+YX)=I$, so unitary, with trace $0$ and eigenvalues $\pm1$. $D\,|T\rangle=\frac1{\sqrt2}(e^{-i\pi/4}e^{i\pi/4}|0\rangle+e^{i\pi/4}|1\rangle)=|T\rangle$. Hence $(I+D)/2$ is the projector on the $+1$ eigenline, $|T\rangle\langle T|$. Conjugation, using $YXY=-X$, $XYX=-Y$, $XZY=-i$, $YZX=i$:
$$DXD=\tfrac12(X+Y+Y+YXY)=Y,\quad DYD=\tfrac12(XYX+X+X+Y)=X,\quad DZD=\tfrac12(XZX+XZY+YZX+YZY)=-Z .$$
So $D$ normalizes the Pauli group: a Clifford unitary. $I$ and $D$ with probability $\frac12$ each have mean $|T\rangle\langle T|$. Correct.

**One CCZ triple.** $\mathbb E_\xi X^\xi=\bigotimes_{i=1}^3\frac12(I+X)=(|{+}\rangle\langle{+}|)^{\otimes3}$, so $\mathbb E_\xi\,CCZ\,X^\xi\,CCZ=CCZ\,(|{+}\rangle\langle{+}|)^{\otimes3}\,CCZ=|c_1\rangle\langle c_1|$ because $CCZ$ is Hermitian. Clifford: $CCZ\,X_1\,CCZ=X_1\,CZ_{23}$ and symmetrically for the other two qubits, and $CCZ\,X^\xi\,CCZ$ is the product of these for the $i$ with $\xi_i=1$ (insert $CCZ^2=I$). Correct.

**Products.** Independent choices on the $n$ factors give $A=\bigotimes_iA_i$, a Clifford unitary on the qubits of $\psi_n$, and $\mathbb EA=\bigotimes_i\mathbb EA_i=|\psi_n\rangle\langle\psi_n|$ by independence. Correct.

Machine check: all the identities above for $D$; for each of the eight $CCZ\,X^\xi\,CCZ$, unitarity and that conjugation sends each of the $64$ three-qubit Pauli matrices to a phase times a Pauli matrix; the mean equals $|c_1\rangle\langle c_1|$. All pass.

### 2. The variance computation

Replace $v$ by $v/\|v\|$; this changes neither $\chi(v)$ nor $F$. So $\|v\|=1$, $F=|\langle\psi_m,v\rangle|^2\in(0,1]$. Put $n=mj$, $w=v^{\otimes j}$, a unit vector, and $\alpha=\langle\psi_n,w\rangle=\langle\psi_m,v\rangle^j$ since $\psi_{mj}=\psi_m^{\otimes j}$; $|\alpha|^2=F^j>0$. Let $A_1,\dots,A_\Lambda$ be independent copies of $A$ and $g_i=A_iw-\alpha\psi_n$.

- $\mathbb EA_iw=\psi_n\langle\psi_n,w\rangle=\alpha\psi_n$, so $\mathbb Eg_i=0$.
- $\|A_iw\|=1$, so $\mathbb E\|g_i\|^2=1-2\operatorname{Re}\langle\alpha\psi_n,\mathbb EA_iw\rangle+|\alpha|^2=1-2|\alpha|^2+|\alpha|^2=1-F^j$.
- For $i\ne i'$, $\mathbb E\langle g_i,g_{i'}\rangle=\langle\mathbb Eg_i,\mathbb Eg_{i'}\rangle=0$ by independence.

With $g=\frac1{\Lambda\alpha}\sum_iA_iw$ one has $g-\psi_n=\frac1{\Lambda\alpha}\sum_ig_i$ and
$$\mathbb E\|g-\psi_n\|^2=\frac1{\Lambda^2F^j}\cdot\Lambda(1-F^j)=\frac{1-F^j}{\Lambda F^j}.$$
The probability space is finite, so some realization has $\|g-\psi_n\|^2$ at most this mean. Correct.

Machine check: exhaustive enumeration of all realizations $(A_1,\dots,A_\Lambda)$ for random $v$, comparing the exact mean of $\|g-\psi_n\|^2$ with $(1-F^j)/(\Lambda F^j)$: $T$ with $(m,j,\Lambda)=(1,1,1),(1,2,2),(2,1,3),(2,2,2),(1,3,2)$ and CCZ with $(1,1,1),(1,1,2),(1,2,1)$. Agreement to $10^{-10}$ in every case (for example $T$, $(1,3,2)$, $F=0.727322$: mean $0.7995389282$, predicted $0.7995389282$, best realization $0.4216641617$).

### 3. The rank count and the "in particular"

$\chi(w)\le\chi(v)^j$: the tensor product of $j$ stabilizer states is a stabilizer state, so expanding $v^{\otimes j}$ gives at most $\chi(v)^j$ terms. A Clifford unitary maps stabilizer states to stabilizer states, so $\chi(A_iw)\le\chi(v)^j$ and $\chi(g)\le\Lambda\chi(v)^j$ (S0001). This is the first claim.

For the second, take $\Lambda=\lceil4F^{-j}\rceil\ge4F^{-j}$, an integer $\ge4$. Then $\|g-\psi_n\|^2\le(1-F^j)/4\le\frac14$. Let $S$ be the at most $\Lambda\chi(v)^j$ stabilizer states of a decomposition of $g$; then $\|P_S\psi_n\|^2=1-\operatorname{dist}(\psi_n,\operatorname{span}S)^2\ge1-\|g-\psi_n\|^2\ge\frac34=1-(\tfrac12)^2$, and enlarging $S$ to exactly $\Lambda\chi(v)^j$ states does not decrease it. By S0040, $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil\chi(v)^j$. Correct.

### 4. Edge cases

- $F=1$: then $v$ is a multiple of $\psi_m$, each $A_i$ fixes $\psi_n$ (every factor $I$, $D$, $CCZ\,X^\xi\,CCZ$ fixes its own magic state: $CCZ\,X^\xi\,CCZ\,c_1=CCZ\,X^\xi|{+}{+}{+}\rangle=c_1$), $g=\psi_n$ and the bound $0$ is attained. Checked by machine for $T$, $m=2$, and CCZ, $m=1$.
- $j=1$: $w=v$, nothing changes.
- $\Lambda=1$: $g=A_1w/\alpha$ and every realization has $\|g-\psi_n\|^2=1/F^j-2\operatorname{Re}(\langle\psi_n,A_1w\rangle/\alpha)+1$, with mean $1/F^j-1$; with $A_1=I$ this is exactly $(1-F^j)/F^j$, so the bound is attained (machine: mean and best coincide for $\Lambda=1$).
- $F$ small: $\alpha\ne0$ is all that is needed; the hypothesis $F>0$ gives it.

### 5. Remarks

1. (Not a gap.) The Statement has $v$ nonzero and $F$ normalized by $\|v\|^2$; the notes normalize $v$ first. Equivalent.
2. (Not a gap.) "Some realization is at most the mean" uses that the probability space is finite ($2^n$, respectively $8^n$, choices per copy).
3. (Not a gap.) S0040 defines $\mathrm{cap}_M$ over sets of exactly $M$ stabilizer states; a set of fewer states is padded, which can only enlarge the span. The notes identify the two forms of $\chi_\delta$ in Section 1; I checked that identification above.
4. (Not a gap.) The card uses no other card beyond the two definitions, and no norm bound other than the elementary ones above.

Verdict: Correct

# 03-referee-s47921

## Referee report 03 on S47921

Card: S47921, "Stabilizer rank at least 2^(cm) times the squared fidelity with T^m (c = 0.003403) or CCZ^m (c = 0.013612), for every m; hence chi_delta >= (1 - delta^2) 2^(cm)". Proof refereed: `attacks/auto-S47913-arxiv-rates/README.md`, Section 8, against the `## Statement` of the card and the `## Statement` sections of S47907, S47919, S47920, S0040, S0001, each taken exactly as written. Fresh context; no other referee file was read. The card's Statement was also compared with Theorem 1 of `manuscript-2026-12-14.tex`: same three clauses, same constants.

Notation: $t_n=T^{\otimes n}$, $c_n=(CCZ|{+}{+}{+}\rangle)^{\otimes n}$, logarithms binary, $\kappa=\liminf_{k\to\infty}\log\chi_{1/2}(c_{2k})/k$. By S47919, $\kappa>0.027225$; trivially $\kappa\le6$.

### 1. First clause: $\chi(v)\ge2^{cm}F$

Fix the target, $m\ge1$ and $v\ne0$ on the qubits of $\psi_m$. Scaling $v$ changes neither $\chi(v)$ nor $F=|\langle\psi_m,v\rangle|^2/\|v\|^2$; put $R=\chi(v)\ge1$. If $F=0$ the claim is $R\ge0$. Let $F>0$; then $0<F\le1$.

**Subsequences.** Let $j$ run through the positive multiples of $8$.

- $T$ target: $k=mj/8$ is a positive integer and $\psi_{mj}=t_{8k}$. S47907 with $M=2k\ge1$, its $m$ equal to $8k\ge4M$, and $\delta=\frac12\in[0,1)$ gives $\chi_{1/2}(c_{2k})\le\chi_{1/2}(t_{8k})$. The parameters are inside the stated range (equality $m=4M$ is allowed).
- CCZ target: $k=mj/2$ is a positive integer and $\psi_{mj}=c_{mj}=c_{2k}$, so $\chi_{1/2}(c_{2k})=\chi_{1/2}(\psi_{mj})$. (Even $j$ would do; multiples of $8$ are a sub-case.)

**S47920**, last clause, with these $m,j$ and this $v$ (hypotheses: $m,j\ge1$, $v\ne0$, $F>0$): $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil R^j$.

**The ceiling.** $F^{-j}\ge1$, so $\lceil4F^{-j}\rceil\le4F^{-j}+1\le5F^{-j}$. Hence, in both cases,
$$\log\chi_{1/2}(c_{2k})\le\log5+j\log\frac1F+j\log R,\qquad\log R+\log\frac1F\ \ge\ \frac kj\cdot\frac{\log\chi_{1/2}(c_{2k})}k-\frac{\log5}j,$$
with $k/j=m/8$ for $T$ and $m/2$ for CCZ, constant in $j$.

**The limit against a $\liminf$.** The left side does not depend on $j$. As $j\to\infty$ through multiples of $8$, $k=k(j)\to\infty$ through a subsequence of the positive integers (the multiples of $m$, respectively of $4m$). For every $\varepsilon>0$ the definition of $\liminf$ gives $\log\chi_{1/2}(c_{2k})/k\ge\kappa-\varepsilon$ for all large $k$, in particular for all large $k(j)$; a subsequence is handled correctly because only a lower bound for all large $k$ is used. So
$$\log R+\log\frac1F\ \ge\ \frac kj(\kappa-\varepsilon)-\frac{\log5}j\ \xrightarrow[j\to\infty]{}\ \frac kj(\kappa-\varepsilon),$$
and $\varepsilon\to0$ gives $\log R+\log(1/F)\ge\kappa m/8$ for $T$ and $\ge\kappa m/2$ for CCZ.

**The two divisions.** Exactly, $0.027225/8=1089/320000=0.003403125>0.003403$ and $0.027225/2=1089/80000=0.0136125>0.013612$ (rational arithmetic in `/private/tmp/claude-501/s/459997762432/scratchpad/referee03/rates.py`, and by hand: $8\cdot0.003403125=0.027225$). Put $\kappa'=\kappa/8$ for $T$ and $\kappa/2$ for CCZ; then $\kappa'>c$ strictly, $\kappa'$ does not depend on $m$ or $v$, and
$$R\ \ge\ 2^{\kappa'm}F\ \ge\ 2^{cm}F .$$
This is the first clause, for every $m\ge1$ and every nonzero $v$. Correct.

### 2. Second clause: $\chi_\delta(\psi_m)\ge(1-\delta^2)2^{cm}$

Let $m\ge1$, $0\le\delta<1$ and $M=\chi_\delta(\psi_m)$. By S0040 there is a set $S$ of $M$ stabilizer states with $\|P_S\psi_m\|^2\ge1-\delta^2>0$. Put $g=P_S\psi_m$. Then $g\ne0$, $\chi(g)\le M$, and $\langle\psi_m,g\rangle=\|g\|^2$, so the squared fidelity of $g$ is $\|g\|^4/\|g\|^2=\|g\|^2\ge1-\delta^2$. The first clause, in the sharper form with $\kappa'$, gives
$$\chi_\delta(\psi_m)=M\ \ge\ \chi(g)\ \ge\ (1-\delta^2)\,2^{\kappa'm}\ \ge\ (1-\delta^2)\,2^{cm}.$$
The notes argue with a vector $g$ of rank $R$ within $\delta$ of $\psi_m$ and the distance to the line through $g$; that is the same computation in the other form of the definition. At $\delta=0$ this is $\chi(\psi_m)\ge2^{cm}$, the first clause at $v=\psi_m$. Correct.

### 3. Third clause: $\chi_\delta(\psi_m)\ge2^{cm}$ for all large $m$

Fix $0\le\delta<1$. From Section 2, $\chi_\delta(\psi_m)\ge(1-\delta^2)\,2^{(\kappa'-c)m}\,2^{cm}$, and $(1-\delta^2)2^{(\kappa'-c)m}\ge1$ as soon as $m\ge\log\bigl(1/(1-\delta^2)\bigr)/(\kappa'-c)$, which is finite because $\kappa'-c>0$ does not depend on $m$. With the proved margins, $\kappa'-c>1.25\cdot10^{-7}$ for $T$ and $>5\cdot10^{-7}$ for CCZ, so the threshold is at most $8\cdot10^6\log(1/(1-\delta^2))$, respectively $2\cdot10^6\log(1/(1-\delta^2))$. The quantifier in the Statement is "for every fixed $\delta$, for all sufficiently large $m$", which is what is proved. Correct.

### 4. Sanity checks

- $m=1$, $T$: $v=T$ gives $2\ge2^{0.003403}$; a stabilizer state of maximal fidelity $\cos^2(\pi/8)=0.8535\ldots$ gives $1\ge2^{0.003403}\cdot0.8535$.
- Any $m$, $v$ a stabilizer state: the stabilizer fidelity of $t_m$ is $\cos^{2m}(\pi/8)=2^{-0.2284\ldots m}$ and that of $c_m$ is $(9/16)^m=2^{-0.830\ldots m}$ (both multiplicative for these states, a known fact that I use only as a plausibility check), so the first clause asks $1\ge2^{(c-0.2284)m}$, respectively $1\ge2^{(c-0.830)m}$: consistent.
- $v=\psi_m$: $\chi(t_m)\ge2^{0.003403m}$, far below the known upper bounds $2^{0.396m}$; consistent.

### 5. Remarks

1. (Not a gap.) The passage "divide by $j$ and let $j\to\infty$" is against a $\liminf$ taken over all $k$, evaluated along the subsequence $k=mj/8$ or $mj/2$. This is legitimate because a $\liminf$ gives a lower bound for all large $k$; I wrote the $\varepsilon$ argument out in Section 1. The notes state it in one line.
2. (Not a gap.) The first clause is proved with $\kappa'>c$ in place of $c$; the strictness is used only in the third clause. The Statement's constants $0.003403$ and $0.013612$ are the truncations of $0.027225/8$ and $0.027225/2$, which are themselves below $\kappa/8$ and $\kappa/2$.
3. (Not a gap.) S47907 is used at the boundary $m=4M$ of its range and at the single error $\delta=\frac12$; S47920 is used only through its last clause; S47919 only through its last display. All three exactly as stated.
4. (Not a gap.) The case $F=0$ and the case $\delta=0$ are covered.
5. (Not a gap.) The theorem is an implication from S47919, hence from S47917, S47915 and S47918 (status `proved`) and from the unchecked import S47912; I judged the deduction, not those inputs.

Verdict: Correct

# 04-referee-s47918

## Referee report 04: S47918 (rank budget of a decoded approximation to the partial-swap factor)

Card: `ledger/cards/S47918-rank-budget-of-a-decoded-approximation-to-the-partial-swap-factor.md`.
Proof judged: `attacks/auto-S47913-arxiv-rates/README.md`, Section 5 (with Section 1 for conventions), against the manuscript, Lemma 6.
Cited cards taken exactly as stated: S0001, S41561, S47900, S47903, S47904, S47912, S47915. S47912 is an unchecked import and is not refereed here.

Throughout, $\log=\log_2$, $\theta_k=2^{2r-2k}\|W-U\|_F^2$, and for a point set the "semiperimeter" is $W(\cdot)$ of S47900.

### 1. Reduction to a perturbation of the identity

- Hypothesis of S47915. S47915 asks for $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$; the Statement of S47918 gives instead the code condition with exponent $\lambda$. I checked that the first follows. $L_x(u)=1-xu-y_xy_u=1-\cos(\varphi_x-\varphi_u)\ge0$ with $(t,y_t)=(\sin\varphi_t,\cos\varphi_t)$, so $\rho<C_x(u)\le1-\log(1+2^{-\lambda})$, and with $r\le\rho k$ the right side of the code condition is $2^{k(r/k-1+\log(1+2^{-\lambda}))}<1$. Also $0<\lambda<1$, hence $2^{-|d|}\le2^{-\lambda|d|}$ and $\sum_{d\ne0}2^{-|d|}<1$. So S47915 (c) applies to every $s$: $\|U\|_{op}=1$ and $I=2^rUU^{\mathsf T}-R_0$, $R_0=\sum_{d\ne0}\sigma_s(d)S_d$. ($\rho<C_x(u)<1$ also makes $r\le k$ consistent with $D\le\mathbb F_2^k$.)
- With $P=2^rWW^\dagger$ and $X=P-R_0$: $X-I=2^r(WW^\dagger-UU^\dagger)$ because $U$ is real. $\|WW^\dagger-UU^\dagger\|_F\le\|W-U\|_F(\|W\|_{op}+\|U\|_{op})\le2\|W-U\|_F$ by (ii) and S47915 (c). $\|I\|_F=2^k$ for the identity of size $4^k$. Hence $\|X-I\|_F/\|I\|_F\le2^{r+1-k}\|W-U\|_F=2\sqrt{\theta_k}$. Correct.

### 2. Leg placement, checked literally against S47912 and S47903

- S47912: $I_{n_A,n_B}$ has row registers at $A=(x,y_x)$, $B=(-x,y_x)$ and column registers at $A'=-A=(-x,-y_x)$, $B'=-B=(x,-y_x)$. S47903 orders $S_t$ as $(t,y_t),(-t,y_t),(-t,-y_t),(t,-y_t)$, that is $A,B,A',B'$, and takes legs of $n_A,n_B,n_A,n_B$ qubits in this order. The notes place (row 1, row 2, column 1, column 2) at these four points in this order. The two cards and the notes agree, with $n_A=n_B=k$, $w=4k$.
- Identity: entry $\langle p,q|I|p',q'\rangle=[p=p'][q=q']$ joins row 1 to column 1 ($A$ to $-A$) and row 2 to column 2 ($B$ to $-B$): at $\eta S_u$ both wires have length $2\eta$.
- $S_d$: at a position of the support of $d$ the entry is $[p_i=q'_i][q_i=p'_i]$, so row 1 is joined to column 2, $\eta(u,y_u)$ to $\eta(u,-y_u)$, and row 2 to column 1, $\eta(-u,y_u)$ to $\eta(-u,-y_u)$; both have length $2\eta y_u$. This is what the notes say.
- $P=2^rWW^\dagger$: $(WW^\dagger)_{(p,q),(p',q')}=\sum_aW_{(p,q),a}\overline{W_{(p',q'),a}}$. Rows of $W$ sit at $\eta(b,y_b)$, $\eta(-b,y_b)$ (points 1, 2 of $\eta S_b$). Rows of $\overline W$ sit at $-\eta(b,y_b)=\eta(-b,-y_b)$ and $-\eta(-b,y_b)=\eta(b,-y_b)$ (points 3, 4 of $\eta S_b$), and they are the column registers 1, 2 of $P$. So $P$ is placed on $\eta S_b$ in the order of S47903, rows above, columns below, opposite points paired, as in S47912. The second clause of S47904 puts the register $n_A$ at $-\eta(b,y_b)$ and $n_B$ at $-\eta(-b,y_b)$, which is exactly this placement.

### 3. Audit of every upper bound on a value $H(\cdot)$

Each line names the axiom of S41561 or S47900, or the consequence listed in the Description of S47900, that is used. $H$ is any compatible planar system and $0<\eta<1$.

**(B1) $H_{u,\eta}(S_d)=\eta[4k-4(1-y_u)|d|]$.** $S_d=\bigotimes_{i=1}^kZ_i$, a tensor product taken site by site over the four points of $\eta S_u$ (which are distinct because $0<u<1$): $Z_i=E_{13}\otimes E_{24}$ if $d_i=0$ and $Z_i=E_{14}\otimes E_{23}$ if $d_i=1$, where $E_{ab}$ is the binary label on the pair $\{a,b\}$ with one-dimensional factors at the other two points. This is literally a product of $2k$ one-qubit wires; the regrouping of qubits inside one site is a relabelling of a basis. S47900 (ii) with $J=\{a,b\}$ gives $H(E_{ab})=W(J)$, the distance (segment convention), and multiplicativity of $F_I$ (S41561) gives additivity of $H_I$ on one set $I$. The lengths are $2\eta$ and $2\eta y_u$ by Section 2. Total: $\eta[4(k-|d|)+4y_u|d|]$. Correct. Only the equality's upper half is needed.

**(B2) $H_{u,\eta}(R_0)\le\eta[4k-4kL_x(u)-\gamma_1k]$, $\gamma_1=W_u(C_x(u)-\rho)>0$.** Sum inequality of S47900 on $I=\eta S_u$, a rectangle with sides $2\eta u,2\eta y_u$ and $W(I)=\eta W_u$: correct point set and semiperimeter. The signs $\sigma_s(d)$ are nonzero scalars (invariance). All $S_d$ have one format. So $2^{H(R_0)/(\eta W_u)}\le2^{4k/W_u}\sum_{d\ne0}2^{-\lambda|d|}$ with $\lambda=4(1-y_u)/W_u$ exactly. The code condition and $r\le\rho k$ bound the sum by $2^{k(\rho-1+\log(1+2^{-\lambda}))}=2^{-4kL_x(u)/W_u-(C_x(u)-\rho)k}$; I rechecked this identity from the definition of $C_x(u)$. Multiplying the exponent by $\eta W_u$ gives the claim. $\gamma_1$ depends on $(x,u,\rho)$ only. If $r=0$ then $R_0=0$, $H=-\infty$, and the bound is trivially true.

**(B3) $H_x(R_0)\le4k-\eta\gamma_1k+2\eta^2k$.** S47903 with its $b$ replaced by $u$, $n_A=n_B=k$, $w=4k$, $c=xu+y_xy_u=1-L_x(u)$, in the second (weaker) form. Arithmetic: $\eta[4k-4kL_x(u)-\gamma_1k]+4k-4k\eta(1-L_x(u))+2k\eta^2=4k-\eta\gamma_1k+2\eta^2k$. Correct. S47903 is stated for every tensor $Z$ of the format and every $0<\eta<1$, so it is used as stated.

**(B4) One term of $W$: $H((\mathrm{id}\otimes\mathrm{id}\otimes K)s')\le\eta[2kb+(1-b)\ell]=\eta[2k-(1-b)(2k-\ell)]$** with the registers at $\eta(b,y_b),\eta(-b,y_b),O$. S47904 with $n_A=n_B=k$ bounds a stabilizer state; a nonzero multiple has the same value (scalar invariance), the zero multiple has value $-\infty$; $K$ is a local linear map at $O$ and all other sites carry the identity, so monotonicity under restriction (S41561) applies, also when $K$ changes the dimension. The algebra $2kb+(1-b)\ell=2k-(1-b)(2k-\ell)$ is right.

**(B5) $H(W)\le\eta[2k-(1-b)(2k-\ell)+(1+b)\log N]$.** Sum inequality on the triangle $\{\eta(b,y_b),\eta(-b,y_b),O\}$, sides $2\eta b,\eta,\eta$, $W=\eta(1+b)$: correct set and semiperimeter. All terms have the format $(k,k,2k)$ after decoding. At most $N$ terms, each $\le2^{\max/(\eta(1+b))}$; zero terms contribute $0$.

**(B6) Same bound for $\overline W$** on the opposite triangle. The entrywise conjugate of $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ is $(\mathrm{id}\otimes\mathrm{id}\otimes\overline K)\overline{s'}$ and the conjugate of a stabilizer state is a stabilizer state; second clause of S47904; the opposite triangle has the same side lengths.

**(B7) $H_{b,\eta}(P)\le\eta[4k-2(1-b)(2k-\ell)+2(1+b)\log N]$.** On the five-point set $I'=\eta S_b\cup\{O\}$: $W$ and $\overline W$ are extended by one-dimensional factors (S47900 (i), values unchanged); their site-by-site product has the two column registers grouped at $O$ and value $H(W)+H(\overline W)$ (multiplicativity of $F_{I'}$); the functional $\sum_a\langle a|\otimes\langle a|$ at $O$ is a local linear map to a one-dimensional space (monotonicity); the result is $WW^\dagger$ on $\eta S_b$ with a one-dimensional factor at $O$, removed by (i); $2^r$ is a scalar. Correct.

**(B8) $H_x(P)\le4k+\eta[2(1+b)\log N-2(1-b)(2k-\ell)+4kL_x(b)]+2\eta^2k$.** S47903 with $c=1-L_x(b)$, $w=4k$; arithmetic rechecked.

**(B9) $H_x(X)\le\max(H_x(P),H_x(R_0))+W_x$.** Sum inequality with two terms on $S_x$, $W(S_x)=W_x$; $-R_0$ is a scalar multiple of $R_0$; a zero term contributes $0$.

No step uses homogeneity of $H$ under dilations, labels of dimension other than $2$ on pairs, or anything outside the listed consequences. Every bound holds for every compatible planar system with constants independent of the system, as the supremum of S47912 requires.

### 4. The two deficits, the choice of $\eta$, and the logic of the contradiction

- Negation. The conclusion fails iff $\liminf_{k\in\mathcal K}\frac1kQ_k<0$ (possibly $-\infty$), $Q_k=(1+b)\log N-(1-b)(2k-\ell)+2kL_x(b)$. Then there are $\gamma_2>0$ and an infinite $\mathcal K'\subseteq\mathcal K$ with $Q_k\le-\gamma_2k$ on $\mathcal K'$. This is correct for an arbitrary infinite $\mathcal K$, and it does not matter that $r,D,G,s,\ell,N,W$ change with $k$: the only constants carried along are $\gamma_1=W_u(C_x(u)-\rho)$ (a function of $x,u,\rho$) and $\gamma_2$.
- $\eta=\frac14\min(\gamma_1,\gamma_2,1)\in(0,\frac14]$ is fixed before $k$ and lies in the range $0<\eta<1$ of S47903.
- From (B3): $2\eta^2k\le\frac12\eta\gamma_1k$ because $\eta\le\gamma_1/4$, so $H_x(R_0)\le4k-\frac12\eta\gamma_1k$. From (B8) on $\mathcal K'$: $H_x(P)\le4k-2\eta\gamma_2k+2\eta^2k\le4k-\frac32\eta\gamma_2k\le4k-\eta\gamma_2k$ because $\eta\le\gamma_2/4$. Both rechecked.
- (B9) gives $H_x(X)\le4k-\gamma_3k+W_x$ for every system, $\gamma_3=\eta\min(\frac12\gamma_1,\gamma_2)>0$, hence the same bound for $\sup_H$ (also if the class were empty).
- S47912 with $n_A=n_B=k$, $w=4k$: $\alpha_k=\log(1+3\|I-X\|_F/\|I\|_F)\le\log(1+6\sqrt{\theta_k})\to0$ along $\mathcal K$ by (iii), so $\alpha_k<1$ for large $k$ and $4k-\sup_HH_x(X)\le W_xh_2(\alpha_k)/(1-\alpha_k)\to0$ (with $h_2(0)=0$ when $X=I$). Together: $\gamma_3k-W_x\le W_xh_2(\alpha_k)/(1-\alpha_k)$ for all large $k\in\mathcal K'$, which is false. The contradiction is sound.
- S47912 is used exactly as stated: format of $I_{k,k}$, legs at $A,B,A',B'$ (Section 2), the supremum over all compatible planar systems, and the hypothesis $\alpha<1$.

### 5. Attempts to break the Statement

**Degenerate regimes.**

- $\ell\ge2k$: $-(1-b)(2k-\ell)\ge0$, $\log N\ge0$, $L_x(b)\ge0$, so $Q_k\ge0$ trivially. Same for huge $N$.
- $r=0$ (when $\rho k<1$): finitely many $k$, irrelevant for the liminf; the proof also survives there ($R_0=0$, value $-\infty$).
- Large sector $s$: the proof never uses $|\mathcal S_s|\le M$, and the Statement does not assume it. Correct as written.
- $W=0$ is not admissible: by S47915 and its proof idea $|\mathcal S_s|=\operatorname{tr}\Pi_s\ge M(1-\sum_{d\ne0}2^{-|d|})$, so $\theta_k\ge2^r(1-o(1))\to\infty$.
- $\ell=0$: S47904 is then used with a register of $0$ qubits at $O$. Its Statement does not exclude this, and its bound $2\eta bk$ is the value of $k$ outer EPR pairs; I read S47904 as covering it. Not a gap, and in the application $\ell>2k-r/2$.

**An exact family.** Take $W=U$ ($\theta_k=0$, $\|W\|_{op}=1$) and any $s$, so $|\mathcal S_s|\le2M$. For fixed $x$ the fibre $\{y:G(x*y)=s\}$ is empty or affine of dimension at least $k-r$; cut every fibre into affine pieces $A$ of dimension $\ell\le k-r$. Each piece gives one term: $s'=\sum_{a\in A}B_a\otimes|h(a)\rangle$ with $h$ an affine bijection $A\to\mathbb F_2^\ell$ is a Clifford image of the uniform superposition on an affine subspace, hence a scaled stabilizer on $(k,k,\ell)$ qubits, and $K=\sum_{a\in A}|a\rangle\langle h(a)|$ decodes it to the columns of $U$ in $A$. So $\log N\le2k-r-\ell+1$ for every $0\le\ell\le k-r$. With $\tau=\lim\ell/k$ the Statement demands $(1+b)(2-\rho-\tau)-(1-b)(2-\tau)+2L_x(b)=4b-\rho(1+b)-2b\tau+2L_x(b)\ge0$, and at the worst case $\tau=1-\rho$ this reads
$$\rho\ \le\ g_x(b):=\frac{2b+2L_x(b)}{1-b}\quad\text{for all }0<b<1,\qquad g_x(0^+)=2(1-y_x).$$
So the Statement (hence the proof, or else S47912 itself) would be refuted by any $x$ with $\sup_{u:\lambda(u)<1}C_x(u)>\inf_bg_x(b)$. This is a sharp test: with $x=\sin\varphi$ small, a Taylor expansion gives $\sup_uC_x(u)=\varphi^2-2\varphi^3+O(\varphi^4)$, attained near $\varphi_u=2\varphi$, against $2(1-y_x)=\varphi^2+O(\varphi^4)$: equal to leading order. A wrong factor in the swap saving $\lambda$, in the semiperimeter $\eta W_u$ or in the cap would fail it.

Computed with `/private/tmp/claude-501/s/459997762432/scratchpad/referee04/consistency.py` (mpmath, 30 digits, $u$ and $b$ on a grid of step $1/2000$, $x=i/200$; on the grid the minimum of $g_x$ is always at the smallest $b$):

| $x$ | $\sup_uC_x(u)$ | $2(1-y_x)$ |
|---|---|---|
| $0.001$ | $9.980\cdot10^{-7}$ | $1.0000\cdot10^{-6}$ |
| $0.01$ | $9.8048\cdot10^{-5}$ | $1.00003\cdot10^{-4}$ |
| $0.03$ | $8.4970\cdot10^{-4}$ | $9.0020\cdot10^{-4}$ |
| $0.1$ | $0.0084004$ | $0.0100251$ |
| $0.3$ | $0.059843$ | $0.092122$ |
| $0.6$ | $0.203658$ | $0.400000$ |
| $0.9$ | $0.408547$ | $1.128220$ |

For all $199$ grid values of $x$, $\sup_uC_x(u)<2(1-y_x)$, with ratio about $1-2\varphi_x$ for small $x$ as predicted. The family $\ell=0$, $N=|\mathcal S_s|$ gives the weaker condition $\rho\le(4b+2L_x(b))/(1+b)$, also satisfied. At the card's point $x=0.61767$: $C_x(u)=0.21508$ against $0.42713$. For $\ell>k-r$ the constructions I could find give only $\log N\le2k-\ell$, where the Statement is trivially true. The Statement survives; I found no counterexample.

### 6. Remarks (none is a gap)

1. The Statement gives the code condition with exponent $\lambda$, while S47915 is stated under $\sum_{d\ne0}2^{-|d|}\le1$. The implication (Section 1 above) needs $L_x(u)\ge0$, $r\le\rho k$ and $0<\lambda<1$; the notes do this in the first paragraph of their Section 5. This is the only place where $\lambda<1$ is used.
2. The sum inequality and the invariances are in the Description of S47900 and S41561, not in their Statements. They follow in one line from the Statement of S41561 ($U+V$ is a restriction of $U\oplus V$ by the fold map at every site; a scalar and its inverse are local maps), so nothing beyond the two definitions is assumed.
3. The proof bounds values on three different point sets ($\eta S_u$, the two triangles with $O$, $S_x$) and each time uses the semiperimeter of the set on which the sum is taken: $\eta W_u$, $\eta(1+b)$, $W_x$. I checked each one. A mismatch here would be the typical error of this kind of argument, and there is none.
4. Edge $\ell=0$ of S47904, see Section 5. If one insists that S47904 needs $\ell\ge1$, pad the third register with one qubit in $|0\rangle$; this changes $\ell$ by $1$ and nothing in the liminf.
5. The Statement holds for every $s$ and every $\ell\ge0$, $N\ge1$; nothing ties $N$ or $\ell$ to the reconstruction of S47917, as the card says.
6. The conclusion is an implication from S47912, which nobody has checked. The test of Section 5 is evidence that the constants of the whole chain (S47912, S47903, S47904, and this proof) are mutually consistent, since the bound comes within a factor $1-2\varphi_x$ of an exact construction; it is no substitute for a referee of S47912.
7. Notation only: in the notes $W$ is the matrix, $W_t$ and $W(I)$ are semiperimeters, and $P$ is $2^rWW^\dagger$ here but a projector in Section 4.
8. The manuscript's Lemma 6 writes "$=o(1)$" and "$-o(k)$"; the card's version with an arbitrary infinite $\mathcal K$ and a liminf is a faithful and precise form of it, and the proof in the notes proves that form.

Verdict: Correct

# 04-referee-s47919

## Referee report 04: S47919 (CCZ rate 0.027225 per pair at error one half)

Card: `ledger/cards/S47919-CCZ-rate-0.027225-per-pair-at-error-one-half.md`.
Proof judged: `attacks/auto-S47913-arxiv-rates/README.md`, Section 6, against the manuscript, Section 5.1.
Cited cards taken exactly as stated: S0001, S0040, S47915, S47917, S47918. (S47918 is refereed in my separate report; here it is used as a black box.)

$\log=\log_2$ throughout; $R_k=\chi_{1/2}(c_{2k})$.

### 1. The general inequality

Fix $0<x,u,b<1$, $0<\rho<1$ with $\lambda<1$ and $\rho<C_x(u)$. I rederived every step.

**The code.** $L_x(u)=1-\cos(\varphi_x-\varphi_u)\ge0$, so $\rho<C_x(u)\le1-\log(1+2^{-\lambda})=:c_\lambda$, and for $r=\lfloor\rho k\rfloor$ the number $\beta_k=2^r\bigl(\frac{1+2^{-\lambda}}2\bigr)^k=2^{r-kc_\lambda}$ is $<1$ for every $k\ge1$. For a uniformly random $k\times r$ matrix $A$ over $\mathbb F_2$ and a fixed $v\ne0$ the vector $Av$ is uniform on $\mathbb F_2^k$ (some coordinate of $v$ is $1$, and the corresponding column is uniform and independent of the others), and $\mathbb E\,2^{-\lambda|Av|}=\prod_{i=1}^k\frac{1+2^{-\lambda}}2$. Hence $\mathbb E\sum_{v\ne0}2^{-\lambda|Av|}=(2^r-1)2^{-r}\beta_k<\beta_k<1$. Choose $A$ with the sum at most its mean. A nonzero $v$ with $Av=0$ would contribute $2^0=1>$ the sum; so $A$ is injective, $D=\operatorname{im}A$ has dimension $r$, $v\mapsto Av$ is a bijection of the nonzero vectors onto $D\setminus\{0\}$, and $\sum_{d\in D\setminus\{0\}}2^{-\lambda|d|}\le\beta_k$: the code condition of S47918. For $r=0$ there is nothing to do ($D=\{0\}$, empty sum). Correct.

**Hypotheses of S47917.** S47917 needs the setting of S47915 "including the condition $\sum_{d\ne0}2^{-|d|}\le1$", a sector with $|\mathcal S_s|\le M$, $J\ge1$, the specific $\ell=\lceil2k-r/2+2\log(k+1)+4\rceil$, and $f$ in the span of $R$ stabilizer states with $\|f-c_{2k}\|\le\frac12$.

- Weight condition: $0<\lambda<1$ gives $2^{-|d|}\le2^{-\lambda|d|}$, so $\sum_{d\ne0}2^{-|d|}\le\beta_k<1$. The code condition does imply it; this is where $\lambda<1$ is needed.
- Sector: S47915 (b) gives an $s$ with $|\mathcal S_s|\le M$.
- $f$: by S0040, $\chi_{1/2}(c_{2k})=R_k$ means there is a set $S$ of $R_k$ stabilizer states with $\|P_Sc_{2k}\|^2\ge\frac34$; $f=P_Sc_{2k}$ lies in their span and $\|f-c_{2k}\|^2=1-\|P_Sc_{2k}\|^2\le\frac14$.
- $J=4k$.

**Output of S47917, fed to S47918.** $W$ is a sum of at most $N=4kR_k$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)s'$ of exactly the kind in S47918 (i) (same registers $k,k,\ell$, same $K$); $\|W\|_{op}\le1$ is (ii); and $\theta_k=2^{2r-2k}\|W-U\|_F^2\le2^r(3/4)^{4k}+\frac1{4(k+1)^2}\le(81/128)^k+\frac1{4(k+1)^2}\to0$ (using $r\le k$ and $2\cdot81/256=81/128$) is (iii). $\ell\ge0$ and $N\ge1$ are integers. So S47918 applies with $\mathcal K$ the set of all positive integers, with the same $D,G,s,U$.

**The chain for $2k-\ell$.** $\ell<2k-\frac r2+2\log(k+1)+5$ and $r>\rho k-1$, so
$$2k-\ell>\frac r2-2\log(k+1)-5>\frac{\rho k}2-2\log(k+1)-\frac{11}2>\frac{\rho k}2-2\log(k+1)-6 .$$
Correct.

**The limit.** S47918 gives $\liminf_k\frac1k[(1+b)\log(4kR_k)-(1-b)(2k-\ell)+2kL_x(b)]\ge0$. Replacing $-(1-b)(2k-\ell)$ by the larger $-(1-b)\frac{\rho k}2+(1-b)(2\log(k+1)+6)$ keeps the inequality, and $[(1+b)\log(4k)+(1-b)(2\log(k+1)+6)]/k\to0$. Hence $(1+b)\liminf_k\frac{\log R_k}k\ge(1-b)\frac\rho2-2L_x(b)$, the claim. The liminf is over all $k\ge1$, as in the Statement.

### 2. The numbers, recomputed with rigorous error control

Script: `/private/tmp/claude-501/s/459997762432/scratchpad/referee04/rates_iv.py`, run through `scripts/run_capped.py`. I did not read or run `verify_rates.py`. Two independent methods, at $(x,u,b,\rho)=(0.61767,\,0.85672,\,0.57331,\,0.21507)$ entered as exact decimals.

**Method 1: `mpmath.iv` interval arithmetic** (outward rounding; `iv.sqrt`, `iv.log`, `iv.exp`), at 40 and at 80 digits. Enclosures at 40 digits:

- $\lambda\in[0.705599411183206659454986414981842146131309,\ 0.705599411183206659454986414981842146131425]$, so $\lambda<1$;
- $L_x(u)\in[0.06519968211042938258421714592645876416639,\ 0.06519968211042938258421714592645876416649]$;
- $C_x(u)\in[0.215077196211069853797648728820372828108056,\ 0.215077196211069853797648728820372828108321]$, so $C_x(u)>0.215077>0.21507=\rho$;
- $L_x(b)\in[0.001525147594447527585983794363203320040167,\ 0.001525147594447527585983794363203320040249]$;
- right side $\in[0.027225285519767207243348361908074924788822,\ 0.027225285519767207243348361908074924788928]$, so it exceeds $0.027225$.

The 80-digit run gives nested, narrower intervals.

**Method 2: exact rational arithmetic written by hand** (Python `fractions`, every operation rounded outward to $10^{-45}$): square roots by integer square roots, $\ln z=2\sum_{j<60}v^{2j+1}/(2j+1)$, $v=(z-1)/(z+1)$, with the tail bound $2v^{121}/(121(1-v^2))$, and $e^{-t}$ for $0\le t\le1$ by the bracketing partial sums of the alternating series. Result: $\lambda=0.70559941118320665945\ldots$, $C_x(u)=0.21507719621106985379\ldots$ (interval width $1.4\cdot10^{-42}$), right side $=0.02722528551976720724\ldots$ (width $4\cdot10^{-45}$). All three inequalities hold for the lower ends of the intervals.

Margins: $C_x(u)-0.215077=1.9621\ldots\cdot10^{-7}$, $C_x(u)-\rho=7.196\ldots\cdot10^{-6}$, right side $-\,0.027225=2.8552\ldots\cdot10^{-7}$. These agree with the figures quoted in the card ($1.96\cdot10^{-7}$ and $2.86\cdot10^{-7}$).

The remaining hypotheses at this point are evident: $0<x,u,b<1$ and $0<\rho<1$. So the general inequality applies and gives $\liminf_k\log R_k/k\ge0.0272252855\ldots>0.027225$, a strict inequality as the Statement says.

### 3. Remarks (none is a gap)

1. The hypothesis $\rho<1$ in the Statement is redundant: $\rho<C_x(u)\le1-\log(1+2^{-\lambda})<1$. The History of the card says so.
2. For the finitely many $k$ with $\rho k<1$ one has $r=0$, $D=\{0\}$ and a matrix $G$ with no rows. S47915, S47917 and S47918 make sense there, but one can avoid the question by applying S47918 with $\mathcal K=\{k:\rho k\ge1\}$; the liminf is the same.
3. The notes write "$\mathbb E\sum_{v\ne0}2^{-\lambda|Av|}=(2^r-1)(\frac{1+2^{-\lambda}}2)^k<2^r(\ldots)^k<1$"; the last inequality is the capacity condition and uses $L_x(u)\ge0$ and $r\le\rho k$, which I checked above.
4. S47917 is used only through its Statement, with $J=4k$ and $R=R_k$; the specific hash length $\ell$ of S47917 is what puts $\rho/2$, not $\rho$, in the rate. S47916 is not needed here and is correctly absent from `uses`.
5. The point is close to the optimum of the formula: with $\rho\to C_x(u)$ at the same $(x,u,b)$ the right side tends to $0.0272262\ldots$, and a coarse grid search over $(x,u,b)$ finds nothing larger than this to four digits. The card claims only the inequality at the stated point.
6. The result is conditional on the unchecked import S47912, through S47918.

Verdict: Correct

# 04-referee-s47920

## Referee report 04: S47920 (Clifford averaging on tensor powers of T and CCZ states)

Card: `ledger/cards/S47920-Clifford-averaging-on-tensor-powers-of-T-and-CCZ-states.md`.
Proof judged: `attacks/auto-S47913-arxiv-rates/README.md`, Section 7, against the manuscript, Section 5.3.
Cited cards taken exactly as stated: S0001 (stabilizer rank, the state $T$), S0040 (capture, $\chi_\delta$).

### 1. The random Clifford, by hand

**$T$ factor.** $D=(X+Y)/\sqrt2=\begin{pmatrix}0&e^{-i\pi/4}\\e^{i\pi/4}&0\end{pmatrix}$ since $(1\mp i)/\sqrt2=e^{\mp i\pi/4}$. It is Hermitian, $D^2=(X^2+Y^2+XY+YX)/2=I$, so it is unitary with eigenvalues $\pm1$, and $\operatorname{tr}D=0$, so each eigenvalue has multiplicity one. $D\,T=\frac1{\sqrt2}\bigl(e^{-i\pi/4}e^{i\pi/4}|0\rangle+e^{i\pi/4}|1\rangle\bigr)=T$ for the $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$ of the Statement (and of S0001). Hence $(I+D)/2$ is the projector on the $+1$ eigenline, $|T\rangle\langle T|$. Clifford: $DXD=\frac12(X+Y)X(X+Y)=\frac12(X+YXX+XXY+YXY)=\frac12(X+2Y-X)=Y$; by the symmetric computation $DYD=X$; and $DZD=\frac12(XZX+YZY+XZY+YZX)=\frac12(-Z-Z+(-i)+i)=-Z$, using $ZY=-iX$, $ZX=iY$. So conjugation by $D$ maps the Pauli group to itself.

**CCZ triple.** $A_\xi=CCZ\,X^\xi\,CCZ$ is unitary. Since $CCZ\,X_1\,CCZ=X_1\,CZ_{23}$ (and symmetrically), each $A_\xi$ is a product of $X$ and $CZ$ gates, a Clifford unitary. $\frac18\sum_\xi X^\xi=\bigotimes_{i=1}^3\frac{I+X}2=(|{+}\rangle\langle{+}|)^{\otimes3}$, so $\mathbb E_\xi A_\xi=CCZ(|{+}\rangle\langle{+}|)^{\otimes3}CCZ=|c_1\rangle\langle c_1|$ because $CCZ$ is Hermitian.

**Products.** With independent choices on the $n$ factors, $A=\bigotimes_iA^{(i)}$ is a Clifford unitary and $\mathbb EA=\bigotimes_i\mathbb EA^{(i)}=|\psi_n\rangle\langle\psi_n|$.

### 2. The averaging, rederived

Normalize $v$ (the Statement allows any nonzero $v$; $F$ and $\chi(v)$ do not change). Put $n=mj$, $w=v^{\otimes j}$, $\alpha=\langle\psi_n,w\rangle$. Because $\psi_{mj}=\psi_m^{\otimes j}$ on the same grouping of qubits, $\alpha=\langle\psi_m,v\rangle^j$ and $|\alpha|^2=F^j>0$.

- $g_i=A_iw-\alpha\psi_n$ has $\mathbb Eg_i=|\psi_n\rangle\langle\psi_n|w-\alpha\psi_n=0$.
- $\|g_i\|^2=\|A_iw\|^2-2\operatorname{Re}\bigl(\overline\alpha\langle\psi_n,A_iw\rangle\bigr)+|\alpha|^2$, with $\|A_iw\|=1$ and $\mathbb E\langle\psi_n,A_iw\rangle=\alpha$; so $\mathbb E\|g_i\|^2=1-|\alpha|^2=1-F^j$.
- For $i\ne i'$, independence gives $\mathbb E\langle g_i,g_{i'}\rangle=\langle\mathbb Eg_i,\mathbb Eg_{i'}\rangle=0$.
- $\frac1{\Lambda\alpha}\sum_iA_iw-\psi_n=\frac1{\Lambda\alpha}\sum_ig_i$, so its expected squared norm is $\frac{\Lambda(1-F^j)}{\Lambda^2|\alpha|^2}=\frac{1-F^j}{\Lambda F^j}$. The probability space is finite, so some realization is at most the mean; call it $g$.
- Rank: $\chi(w)\le\chi(v)^j$ (products of stabilizer states are stabilizer states), $\chi(A_iw)=\chi(w)$ (Clifford unitaries permute stabilizer states up to phase), and a sum of $\Lambda$ such vectors times a scalar has rank at most $\Lambda\chi(v)^j$.

**The last clause.** With $\Lambda=\lceil4F^{-j}\rceil\ge4F^{-j}$: $\|g-\psi_{mj}\|^2\le(1-F^j)/4<\frac14$. $g$ lies in the span of a set $S$ of at most $\Lambda\chi(v)^j$ stabilizer states, so $\|P_S\psi_{mj}\|^2=1-\operatorname{dist}(\psi_{mj},\operatorname{span}S)^2\ge\frac34=1-(\frac12)^2$; padding $S$ with further stabilizer states does not decrease the capture. By S0040, $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil\chi(v)^j$.

### 3. Explicit matrix computation

Script: `/private/tmp/claude-501/s/459997762432/scratchpad/referee04/clifford_avg.py` (numpy, double precision), run through `scripts/run_capped.py`; `verify_rates.py` was not used.

- $D_{01}=e^{-i\pi/4}$, $D_{10}=e^{i\pi/4}$; $\|DD^\dagger-I\|_{\max}$, $\|DT-T\|_{\max}$, $\|(I+D)/2-|T\rangle\langle T|\|_{\max}$, $\|DXD-Y\|_{\max}$, $\|DYD-X\|_{\max}$, $\|DZD+Z\|_{\max}$ are all at most $2.3\cdot10^{-16}$; $D=D^\dagger$ and $\operatorname{tr}D=0$ exactly.
- $\|\frac18\sum_\xi CCZ\,X^\xi\,CCZ-|c_1\rangle\langle c_1|\|_{\max}=2.8\cdot10^{-17}$. Each of the eight $CCZ\,X^\xi\,CCZ$ is unitary and conjugates each of $X_1,X_2,X_3,Z_1,Z_2,Z_3$ to a phase times one of the $64$ Pauli strings (searched exhaustively), so it is Clifford.
- The variance identity by complete enumeration of all tuples $(A_1,\dots,A_\Lambda)$: for $T$ with $(m,j,\Lambda)\in\{(1,1,1),(1,1,3),(1,2,1),(1,2,2),(2,1,2),(2,2,1),(2,2,2),(1,3,2),(3,1,2)\}$ and for CCZ with $(m,j,\Lambda)\in\{(1,1,1),(1,1,2),(1,1,3),(1,2,1),(1,2,2)\}$, each with a random $v$, a stabilizer $v$ ($|0\cdots0\rangle$; also $|{+}{+}{+}\rangle$ for CCZ), $v=\psi_m$, and for $T$ a small perturbation of $\psi_m$; plus a low-fidelity $v$ ($F=0.0099$). In all $58$ cases the exact mean of $\|\frac1{\Lambda\alpha}\sum_iA_iw-\psi_{mj}\|^2$ equals $(1-F^j)/(\Lambda F^j)$ to relative error below $10^{-13}$, $\mathbb EA=|\psi_{mj}\rangle\langle\psi_{mj}|$ to $1.2\cdot10^{-16}$, and the best realization is at most the formula.

Samples: $T$, $m=j=1$, $v=|0\rangle$, $F=\frac12$: mean $1$ at $\Lambda=1$ and $\frac13$ at $\Lambda=3$. $T$, $m=2,j=2$, $v=|00\rangle$, $F=\frac14$, $\Lambda=2$: mean $7.5=(1-\frac1{16})/(2\cdot\frac1{16})$, best $7$. CCZ, $m=1$, $j=2$, $v=|{+}{+}{+}\rangle$, $F=\frac9{16}$, $\Lambda=2$: mean $1.0802469\ldots=(1-\frac{81}{256})/(2\cdot\frac{81}{256})$, best $0.9753$.

### 4. Edge cases

- $F=1$: $v\propto\psi_m$, every $g_i$ vanishes almost surely, $g=\psi_{mj}$, and the Statement says $\chi(\psi_{mj})\le\Lambda\chi(\psi_m)^j$, true already at $\Lambda=1$. The enumeration gives mean $0$.
- $\Lambda=1$: $g=A_1w/\alpha$ for a suitable $A_1$; the bound $(1-F^j)/F^j$ can exceed $1$ and is then weak but true. With $A_1=I$ one has exactly $\|w/\alpha-\psi\|^2=F^{-j}-1$, so for $\Lambda=1$ the bound is attained by the identity and no averaging is needed.
- $j=1$: $w=v$, nothing special.
- $v$ a stabilizer state: $\chi(v)=1$, and $g$ has rank at most $\Lambda$. Example $m=j=\Lambda=1$, $v=|0\rangle$: $g\in\{\sqrt2|0\rangle,\sqrt2e^{i\pi/4}|1\rangle\}$, both at squared distance $1=(1-F)/F$ from $T$.
- $F$ tiny: the bound is large; the last clause still holds with the large $\Lambda=\lceil4F^{-j}\rceil$.

### 5. Remarks (none is a gap)

1. $D=e^{i\pi/4}\,X\,S^\dagger$ exactly, with $S=\operatorname{diag}(1,i)$ the phase gate: $XS^\dagger=\begin{pmatrix}0&-i\\1&0\end{pmatrix}$ and $-ie^{i\pi/4}=e^{-i\pi/4}$. So $D$ is a Clifford gate times a global phase; it normalizes the Pauli group (verified above), and stabilizer rank is insensitive to phases.
2. The realization $g$ is chosen by the first-moment method on a finite probability space; no measurability or concentration is involved.
3. The Statement needs $F>0$ only to divide by $\alpha$; it is assumed.
4. The grouping of qubits: $\psi_{mj}$ must be read as $\psi_m^{\otimes j}$ with the $j$ blocks matching the factors of $v^{\otimes j}$. For $T^{\otimes n}$ and $c_n$ this is the natural order, and the claim is invariant under qubit permutations anyway.
5. The card is independent of the planar input S47912.

Verdict: Correct

# 04-referee-s47921

## Referee report 04: S47921 (rank at least 2 to the cm times squared fidelity with T and CCZ powers)

Card: `ledger/cards/S47921-rank-at-least-2-to-the-cm-times-squared-fidelity-with-T-and-CCZ-powers.md`.
Proof judged: `attacks/auto-S47913-arxiv-rates/README.md`, Section 8, against the manuscript, proof of Theorem 1.
Cited cards taken exactly as stated: S0001, S0040, S47907, S47919, S47920. (S47919 and S47920 are refereed in my separate reports; here they are black boxes.)

$\log=\log_2$. $t_n=T^{\otimes n}$, $c_n=(CCZ|{+}{+}{+}\rangle)^{\otimes n}$.

### 1. The fidelity bound (first clause), both targets

Fix the target, $m\ge1$ and $v\ne0$; normalize $v$; $R=\chi(v)\ge1$, $F=|\langle\psi_m,v\rangle|^2\in[0,1]$. If $F=0$ the right side is $0$. Let $F>0$.

Let $\kappa=\liminf_{k\to\infty}\log\chi_{1/2}(c_{2k})/k$. By S47919, $\kappa>0.027225$; and $\kappa\le6$ because $\chi\le2^{6k}$ on $6k$ qubits, so $\kappa$ is a real number.

Let $j=8i$, $i=1,2,\dots$.

- **CCZ.** $k=mj/2=4mi$ is an integer and $\psi_{mj}=c_{mj}=c_{2k}$, the same vector. No transfer is needed. (Only $mj$ even is needed.)
- **$T$.** $k=mj/8=mi$ is an integer and $\psi_{mj}=t_{8k}$. S47907 is stated for $M\ge1$, $m'\ge4M$, $0\le\delta<1$; it is applied with $M=2k\ge2$, $m'=8k=4M$ (the boundary case, allowed), $\delta=\frac12$. It gives $\chi_{1/2}(c_{2k})\le\chi_{1/2}(t_{8k})$. Inside its range. Here $mj$ divisible by $8$ is exactly what makes $t_{mj}=t_{4\cdot2k}$; the choice $j\in8\mathbb Z$ arranges it for every $m$.
- **Averaging.** S47920 with the same $m$, this $j$ and its last clause: $\chi_{1/2}(\psi_{mj})\le\lceil4F^{-j}\rceil R^j$. Since $F^{-j}\ge1$, $\lceil4F^{-j}\rceil\le4F^{-j}+1\le5F^{-j}$.

So $\log\chi_{1/2}(c_{2k})\le\log5+j\log(1/F)+j\log R$ and, dividing by $j$,
$$\log R+\log\frac1F\ \ge\ \frac kj\cdot\frac{\log\chi_{1/2}(c_{2k})}k-\frac{\log5}j,\qquad\frac kj=\frac m8\ (T),\quad\frac m2\ (CCZ).$$
The left side does not depend on $j$. As $i\to\infty$, $k=mi$ (resp. $4mi$) runs through an infinite subset of the positive integers, and a liminf along a subsequence is at least the liminf over all $k$. Hence
$$\log R+\log\frac1F\ \ge\ \kappa'm,\qquad\kappa'=\frac\kappa8>\frac{0.027225}8=0.003403125\ (T),\qquad\kappa'=\frac\kappa2>\frac{0.027225}2=0.0136125\ (CCZ).$$
Exact arithmetic: $0.027225/8=1089/320000=0.003403125>0.003403$ and $0.027225/2=1089/80000=0.0136125>0.013612$ (checked with Python `fractions` in `/private/tmp/claude-501/s/459997762432/scratchpad/referee04/rates_iv.py`). So $\kappa'>c$ strictly in both cases, with $\kappa'-c>1.25\cdot10^{-7}$ for $T$ and $\kappa'-c>5\cdot10^{-7}$ for CCZ, and
$$\chi(v)=R\ \ge\ 2^{\kappa'm}F\ \ge\ 2^{cm}F .$$
This holds for every $m\ge1$: $m$ and $v$ are fixed and only $j$ tends to infinity. Correct.

### 2. The approximate-rank bound (second clause), including $\delta=0$ and $m=1$

Let $m\ge1$, $0\le\delta<1$, $M=\chi_\delta(\psi_m)$. By S0040 there is a set $S$ of $M$ stabilizer states with $\|P_S\psi_m\|^2\ge1-\delta^2>0$. Put $g=P_S\psi_m\ne0$. Then $\chi(g)\le M$ and
$$\frac{|\langle\psi_m,g\rangle|^2}{\|g\|^2}=\frac{\|P_S\psi_m\|^4}{\|P_S\psi_m\|^2}=\|P_S\psi_m\|^2\ge1-\delta^2 .$$
The first clause for $v=g$ gives $M\ge\chi(g)\ge2^{\kappa'm}(1-\delta^2)\ge2^{cm}(1-\delta^2)$. No restriction on $m$ or $\delta$ was used: at $\delta=0$ this is $\chi(\psi_m)\ge2^{cm}$ (the vector $g=\psi_m$, $F=1$), and at $m=1$ it reads $\chi_\delta(\psi_1)\ge(1-\delta^2)2^{c}$, a true statement (see Section 4). The notes argue with a vector $g$ within $\delta$ of $\psi_m$ and the distance to the line through $g$; that is the same computation.

### 3. The eventual bound (third clause)

Fix $0\le\delta<1$. From Section 2 with $\kappa'$ in place of $c$: $\chi_\delta(\psi_m)\ge(1-\delta^2)2^{(\kappa'-c)m}\,2^{cm}\ge2^{cm}$ as soon as
$$m\ \ge\ \frac{\log\frac1{1-\delta^2}}{\kappa'-c} .$$
This needs $\kappa'>c$ strictly, which Section 1 provides: the margin is strict twice over (the division leaves $1.25\cdot10^{-7}$, resp. $5\cdot10^{-7}$, and $\kappa>0.027225$ is itself strict in S47919). An explicit sufficient threshold is $m\ge8\cdot10^6\log\frac1{1-\delta^2}$ for $T$ and $m\ge2\cdot10^6\log\frac1{1-\delta^2}$ for CCZ. The clause is justified. Note that it is essential here that the proof of the first clause delivers $\kappa'm$ and not only $cm$; the notes keep $\kappa'$ for this purpose.

### 4. Attempts to break the Statement against known facts

- Rank one. With $\chi(v)=1$ the first clause says that the stabilizer fidelity of $\psi_m$ is at most $2^{-cm}$. The stabilizer fidelity is multiplicative on these products (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3, 181 (2019); quoted from memory, not rechecked), equal to $\cos^{2m}(\pi/8)=2^{-0.2284m}$ for $t_m$ and $(9/16)^m=2^{-0.830m}$ for $c_m$, far below $2^{-0.003403m}$ and $2^{-0.013612m}$. No conflict.
- $m=1$, $T$: the nearest stabilizer state has squared fidelity $\cos^2(\pi/8)=0.85355$. For $\delta^2<0.14645$, $\chi_\delta(T)=2\ge(1-\delta^2)2^{0.003403}$; for $\delta^2\ge0.14645$, $\chi_\delta(T)=1\ge0.85355\cdot1.00236=0.8556$. The second clause holds at $m=1$ for every $\delta$, and at $\delta=0$ it reads $2\ge1.00236$.
- $m=1$, CCZ: nearest stabilizer squared fidelity $9/16$, $\chi(c_1)=2$; same check with $2^{0.013612}=1.00948$: $2\ge1.00948$ and $1\ge\frac9{16}\cdot1.00948$.
- Upper bounds. $\chi(t_m)\le2^{0.3963m}$ and $\chi_\delta(t_m)=O(2^{0.228m}\delta^{-2})$ from the literature are far above $2^{0.003403m}$. No conflict.
- $F$ small: for $F\le2^{-cm}$ the first clause is implied by $\chi(v)\ge1$.

I found no counterexample.

### 5. Remarks (none is a gap)

1. The notes use $\lceil4F^{-j}\rceil\le5F^{-j}$ and carry $\log5/j$; the manuscript leaves the constant implicit. The constant is right and disappears in the limit.
2. The limit is taken with $m$, $v$, $R$, $F$ fixed and $j\to\infty$; the left side $\log R+\log(1/F)$ is constant, so the inequality passes to the liminf of the right side, and the liminf along $k\in m\mathbb N$ (or $4m\mathbb N$) dominates $\kappa$. This is the only place where a subsequence meets the liminf of S47919, and it goes in the right direction.
3. S47907 is used at the boundary $m'=4M$ of its range and at $\delta=\frac12$. For CCZ it is not used at all.
4. S47920 is used only through its last clause; S47919 only through the final strict inequality $\kappa>0.027225$.
5. The third clause comes with an explicit threshold, $m\ge8\cdot10^6\log\frac1{1-\delta^2}$ for $T$ and $2\cdot10^6\log\frac1{1-\delta^2}$ for CCZ, which the card does not state and does not need.
6. $\chi_\delta$ in S0040 is the capture form; the equivalence with "a vector of rank $\le M$ within distance $\delta$" used in the notes is the identity $\operatorname{dist}(\psi,\operatorname{span}S)^2=1-\|P_S\psi\|^2$. Section 2 above works directly with the capture form.
7. The theorem is conditional on the unchecked import S47912, through S47918 and S47919; the steps of this card add no further input.

Verdict: Correct
