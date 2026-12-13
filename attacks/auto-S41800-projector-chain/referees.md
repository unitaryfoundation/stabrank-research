# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s47824

## Referee report on S47824 (independent referee A1)

### Card and Statement judged

`ledger/cards/S47824-planar-stability-to-ccz.md`, status `proved`, proof pointer `attacks/S44741-arithmetic-tensor-geometry/README.md`, Sections 1-4.

Statement, as on the card: Assume [[S47823]]. For $c_k=(CCZ|+\!+\!+\rangle)^{\otimes k}$,
$$\liminf_{k\to\infty}k^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64.$$

### Taken as given

- The positive answer to the question S47823, exactly as its Statement reads, and nothing more. I read that Statement as follows. A *system* is a family $(F_I)$, one complex spectral point of S41561 on each subset $I$ of $\{A,B,A',B',O\}$ with $|I|\ge2$, with raw value $H_I=W(I)\log_2F_I$, such that (C) $H_{I'}(T\otimes1)=H_I(T)$ when $I\subseteq I'$ and $T\otimes 1$ is $T$ with one-dimensional factors adjoined at $I'\setminus I$, and (L) the binary unit tensor on $J$ (one-dimensional elsewhere) has raw value $W(J)$ for every $J$ with $|J|\ge2$. The hypothesis is: for every sequence $X_k$ on the format $(2^k,2^k,2^k,2^k)$ at $A,B,A',B'$ with $\|X_k-Y_k\|_F=o(2^k)$, the supremum over all such systems of $H(X_k)$ is at least $4k-o(k)$. I do not judge S47823, the preprint, or equation (1) of the proof file.
- The Statements of S0001 (stabilizer rank, stabilizer states), S0040 ($\chi_\delta$ through capture; equivalently distance at most $\delta$ from the span of $M$ stabilizer states, for a unit vector), S41561 (axioms of a spectral point: monotone under restriction, $\phi(0)=0$, $\phi(1)=1$, additive under $\oplus$, multiplicative under $\otimes$), S41567 (three-register stabilizer normal form by local Cliffords: EPR pairs, GHZ triples, local $|0\rangle$).
- Not read: any referee or review file.

### Checks, step by step

Scripts (pure Python, exact integers where possible): `attacks/auto-S41800-projector-chain/scratch-A1/check_a1.py` and `check_a1_sec3.py`, with the shared `a1lib.py`. Both ran under `scripts/run_capped.py --gib 1 --floor 10` and exited 0. They test $k=2,3,4$ with codes of dimension $r=1,2$; they do not test S47823.

#### 1. What the proof takes from a system, and whether S47823 provides it

The proof uses, for one fixed system, exactly these facts.

1. $H_I$ does not increase under local linear maps and is invariant under nonzero scalars and invertible local maps. This is monotonicity of the spectral point $F_I$ under restriction, with $W(I)>0$.
2. $H_I(P\otimes Q)=H_I(P)+H_I(Q)$ on a fixed site set. This is multiplicativity of $F_I$.
3. $F_I(\sum_iZ_i)\le\sum_iF_I(Z_i)$ on a common format. The sum is the image of $\bigoplus_iZ_i$ under the sitewise sum maps, so this is additivity plus monotonicity. It is used with $I$ a triangle (twice) and $I$ the rectangle (once), each time with that set's own width.
4. Transport of raw values (C): from $\{A,B,O\}$ and from $\{A',B',O\}$ to the five sites, from the five sites to $\{A,B,A',B'\}$, and from pairs and one triple into the triangles and the rectangle.
5. Label values (L) for $J=\{A,B\},\{A,O\},\{B,O\},\{A,B,O\}$, their primed copies, and $\{A,A'\},\{B,B'\},\{A,B'\},\{B,A'\}$.
6. $H(0)=-\infty$ as a convention ($F(0)=0$).

Items 1-3 and 6 are axioms of S41561. Items 4 and 5 are the two requirements written in the Statement of S47823, under the reading (C), (L) above. Nothing else is used: no rotation or reflection invariance (the second triangle is bounded by repeating the argument with the lengths $|A'B'|=6/5$, $|A'O|=|B'O|=1$), no continuity of any single $F_I$, no single system serving all $k$, no additivity of the supremum. The supremum of S47823 is over all systems and is taken separately for each $k$; the proof bounds $H(X_k)$ for every system by the same number, so this is the right quantifier.

Sites and sets where a spectral point is evaluated: only pairs, the two triangles containing $O$, the rectangle, and the full five-site set. All have positive diameter. The collinear triples $\{A,O,A'\}$, $\{B,O,B'\}$ are never used.

#### 2. Geometry (exact rational arithmetic, also in the script)

$|AB|=|A'B'|=6/5$, $|AO|=|BO|=|A'O|=|B'O|=1$, $|AA'|=|BB'|=2$, $|AB'|=|BA'|=8/5$. Triangle widths $(6/5+1+1)/2=8/5$. Rectangle: sides $6/5,8/5,6/5,8/5$, semiperimeter $14/5$; $O$ is interior, so the five-site hull is the same rectangle. $Y_k=\sum_{u,v}|u\rangle_A|v\rangle_B|u\rangle_{A'}|v\rangle_{B'}$ is $k$ binary labels on $\{A,A'\}$ times $k$ on $\{B,B'\}$, so $H(Y_k)=2k+2k=4k$ by (L), (C) and item 2. $\|Y_k\|_F=2^k$.

#### 3. Code, Bell columns, sectors, identity (2)

- Code. A uniform linear map $\mathbb F_2^r\to\mathbb F_2^k$ sends a fixed nonzero word to a uniform word, which has weight below $k/4$ with probability at most $2^{-k(1-h_2(1/4))}$; union over fewer than $2^r$ words. $1-h_2(1/4)=0.18872>1/16$, so the failure probability is below $1$ for every $k\ge1$ with $r=\lfloor k/16\rfloor$. Nonzero words have positive weight, so the map is injective. Correct.
- $B_a$ are real and orthonormal: $\langle B_{a'},B_a\rangle=\delta_{xx'}2^{-k}\sum_b(-1)^{b\cdot(y+y')}=\delta_{aa'}$.
- $S_d|b,b+x\rangle=|b+d*x,\,b+x+d*x\rangle$; with $b'=b+d*x$ the sign becomes $(-1)^{b'\cdot y}(-1)^{d\cdot(x*y)}$. Eigenvalue $(-1)^{d\cdot(x*y)}$. Correct (script: all $d\in D$, all $a$).
- Every character of $D$ is $d\mapsto(-1)^{d\cdot w}$ for some $w\in\mathbb F_2^k$, and $x=1^k$, $y=w$ realises it. So all $2^r$ sectors are nonempty and the smallest has $1\le|\mathcal S|\le2^{2k-r}$ (script: sizes $6,10$; $28,36$; $12,12,12,28$; $28,36,84,108$).
- $UU^t=\sum_{a\in\mathcal S}B_aB_a^t$ is the orthogonal projector on the sector, and $2^{-r}\sum_d\sigma(d)S_d$ acts on $B_a$ by $2^{-r}\sum_d\sigma(d)\sigma_a(d)=[\sigma_a=\sigma]$. With $S_0=Y$ and $\sigma(0)=1$ this is (2). $\|U\|_{\rm op}=1$ since $U^tU$ is a nonzero diagonal projector. Correct (script, exact).

#### 4. Hashing

For $a\ne a'$ a uniform linear $h$ has $\Pr[h(a)=h(a')]=\Pr[h(a+a')=0]=2^{-\ell}$. With $\ell=2k-r+1$: $\Pr[a\text{ collides}]\le(|\mathcal S|-1)2^{-\ell}<2^{2k-r}2^{-(2k-r+1)}=1/2$. After $J=2k+1$ independent hashes, $\Pr[a\text{ never isolated}]<2^{-J}$, and the union over $|\mathcal S|\le2^{2k}$ labels is below $2^{2k-J}=1/2$. So the family exists. $L_h$ maps distinct singleton buckets to distinct basis vectors and everything else to $0$: a partial isometry. $(I\otimes L_h)V_h=\sum_{a\text{ assigned to }h}B_a\otimes|a\rangle$, because a non-isolated $a$ sits in a non-singleton bucket and an isolated $a$ assigned elsewhere is sent to $0$ by definition. Summing over $h$ gives $U$. Correct (script: decoding reproduces $U$ exactly, with collisions present).

#### 5. Normalisation and error bounds of Section 3

- $c_k=2^{-3k/2}\sum_{x,y,z}(-1)^{z\cdot(x*y)}|x,y,z\rangle$, unit norm.
- The bra $2^{-r/2}\sum_{d\in D}\sigma(d)\langle d|$ is a normalised stabilizer bra (uniform on a linear space with a linear sign). Applied to $z$: $2^{-3k/2}2^{-r/2}\sum_{x,y}\big(\sum_d\sigma(d)(-1)^{d\cdot(x*y)}\big)|x,y\rangle=2^{(r-3k)/2}\sum_{a\in\mathcal S}|a\rangle$. Correct.
- Copy, hash, postselect the $2k$ work qubits on $\langle+|^{\otimes2k}$: factor $(2^{-1/2})^{2k}=2^{-k}$. Bell transform: Hadamards on $y$ give $2^{-k/2}\sum_b(-1)^{b\cdot y}|x,b\rangle$, CNOTs give $|x+b,b\rangle$, reorder gives $|b,b+x\rangle$; this is $B_a$. Total $M_hc_k=2^{(r-3k)/2}2^{-k}V_h=2^{(r-5k)/2}V_h$. Correct (script, gate by gate, every hash, $k=2,3$).
- $\|M_h\|_{\rm op}\le1$: a normalised bra, isometric ancillas, unitaries, a normalised bra, unitaries. Each step maps a stabilizer state to $0$ or a multiple of one, so $M_hf$ is a sum of at most $R$ scaled stabilizer states on $(k,k,\ell)$ qubits.
- $\|\widehat V_h-V_h\|=2^{(5k-r)/2}\|M_h(f-c_k)\|\le2^{(5k-r)/2-3k}=2^{-(k+r)/2}$. $\|E\|_F\le\sum_h\|L_h\|\,\|\widehat V_h-V_h\|\le J2^{-(k+r)/2}=e$.
- $X-Y=2^r(\widehat U\widehat U^t-UU^t)=2^r(EU^t+UE^t+EE^t)$, an identity for the plain transpose. $\|EU^t\|_F\le\|E\|_F\|U\|_{\rm op}$, same for $UE^t$, and $\|EE^t\|_F\le e^2$. So $\|X-Y\|_F\le2^r(2e+e^2)$, with $2^r\cdot2e=2J\,2^{-(k-r)/2}$ and $2^re^2=J^22^{-k}$. With $r\le k/16$ this tends to $0$; S47823 asks only for $o(2^k)$. Correct (script: bound holds under random complex noise of norm $2^{-3k}$).

So $X_k$ is an admissible sequence for S47823. To have a sequence indexed by all $k$: for each $k$ take $R_k=\chi_{2^{-3k}}(c_k)$ and an optimal $f$ (the minimum in S0040 is attained); the construction works for every $k\ge1$. No subsequence argument is needed, and the conclusion holds for all large $k$, which is what a $\liminf$ needs.

#### 6. Upper bound (4)

- Triangle. $\widehat V_h$ lives on registers of $k,k,\ell$ qubits at $A,B,O$. By S41567 (applied to a stabilizer state on three nonempty registers, within its hypotheses) each term is, up to local Cliffords, a scalar and reordering, a product of EPR pairs, GHZ triples and local $|0\rangle$. Charge $3/5$ per qubit at $A$, $3/5$ at $B$, $2/5$ at $O$: $AB$ pair $6/5=|AB|$, $AO$ and $BO$ pairs $1$, GHZ $8/5=W(ABO)$, local qubit $0$. Hence $H(s)\le\frac35k+\frac35k+\frac25\ell=2k-\frac25(r-1)$. Correct. The same charges work on $A',B',O$.
- Sum. $\widehat U=\sum_h\sum_{i\le R}(I\otimes L_h)s_{h,i}$, $JR$ terms on the common format $(2^k,2^k,2^{2k})$, each with $F_{\rm tri}\le2^{(5/8)(2k-\frac25(r-1))}$. So $H_{\rm tri}(\widehat U)=\frac85\log_2F_{\rm tri}(\widehat U)\le2k-\frac25(r-1)+\frac85\log_2(JR)$. Correct; the triangle width multiplies the logarithm.
- Contraction. $(\widehat U\widehat U^t)_{(u,v),(u',v')}=\sum_c\widehat U_{(u,v),c}\widehat U_{(u',v'),c}$ is $\widehat U_{ABO}\otimes\widehat U_{A'B'O}$ on the five sites followed by the linear map $\sum_c\langle c|\langle c|$ at $O$. Raw values: (C) twice, item 2, item 1, (C) once. So $H_{\rm rect}(2^r\widehat U\widehat U^t)\le4k-\frac45(r-1)+\frac{16}5\log_2(JR)$. The second factor is $\widehat U$ itself, not its conjugate, so it is again a sum of $JR$ decoded stabilizer terms. Correct.
- Swaps. As a four-site tensor $S_d$ shares, at each position of $d$, one bit between $A$ and $B'$ and one between $B$ and $A'$, and off $d$ between $A,A'$ and $B,B'$ (script: all entries, $k\le4$). So $H(S_d)=4(k-|d|)+\frac{16}5|d|=4k-\frac45|d|$.
- Rectangle sum, dividing $F_{\rm rect}=2^{5H/14}$ by $2^{5\cdot4k/14}$: first term $2^{\frac5{14}(-\frac45(r-1)+\frac{16}5\log_2(JR))}=2^{[-4(r-1)+16\log_2(JR)]/14}$, swap terms $2^{-\frac5{14}\cdot\frac45|d|}=2^{-2|d|/7}$. Then $\sum_{d\ne0}2^{-2|d|/7}\le2^r2^{-2(k/4)/7}=2^{r-k/14}$ and $r-\frac k{14}\le\frac k{16}-\frac k{14}=-\frac k{112}$ (script: exact for $k<2000$). (4) is correct.

#### 7. Conclusion with the hypothesis of S47823 only

S47823 gives $\epsilon_k\to0$ and, for each $k$, a system with $H(X_k)\ge(4-\epsilon_k)k-1$. By (4), $2^{-\frac5{14}(\epsilon_kk+1)}\le2^{[-4(r-1)+16\log_2(J R_k)]/14}+2^{-k/112}$. For large $k$ the last term is at most half the left side, so $\log_2R_k\ge\frac{r-1}4-\log_2J-\frac5{16}(\epsilon_kk+1)-\frac78=\frac k{64}-o(k)$. Hence $\liminf k^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64$. The cosine form (1) is not needed.

#### 8. What I tried in order to break it

- Other pairings for $S_d$ (for instance $A$ with $B$, length $6/5$, which would change $2^{-2|d|/7}$): the script confirms $A$-$B'$ and $B$-$A'$.
- Adjoint instead of transpose: $U$ is real, the expansion of $X-Y$ and the contraction at $O$ are bilinear, no conjugate appears.
- An empty smallest sector ($U=0$): excluded, every character occurs.
- A $\liminf$ proved only along a subsequence: not the case (Section 5 above).
- Consistency of the cost bookkeeping on a case small enough to do by hand, $k=r=1$, $D=\{0,1\}$, smallest sector $\{(1,1)\}$: $Y=2UU^t+S_1$ with $UU^t$ a singlet on $AB$ times a singlet on $A'B'$. $F_{\rm rect}$: $2^{10/7}\approx2.69\le2^{6/7}+2^{8/7}\approx1.81+2.21$. No contradiction with subadditivity.
- A use of a property not in S47823 (symmetry of the configuration, a fixed system, a norm on coefficients): none found.

### Minor remarks

1. Reading of S47823. The words "compatibility under adjoining trivial sites" in S47823 carry the whole transport step. The proof needs them to mean that raw values are preserved (at least $H_{I'}(T\otimes1)\le H_I(T)$ from a triangle to the five sites and from a pair or triple to a larger set, and $H_I(T)\le H_{I'}(T\otimes1)$ from the rectangle to the five sites). The proof file states this in its Section 1 ("adding or removing trivial sites preserves raw values"); the card S47823 does not spell it out. A system must also be defined on every subset used (pairs, the two triangles through $O$, the rectangle, all five sites). With any weaker reading of S47823 the implication is not proved. The reading is the only coherent one I see: if the values $F_I$ rather than the raw values were preserved, an EPR pair on $\{A,B\}$ would have raw value $8/5$ in the triangle, against the label requirement $W(\{A,B\})=6/5$; and the label requirement read inside $J$ alone is automatic for any spectral point, so it must be meant inside larger sets. This does not affect the verdict under the natural reading, and S47823 cannot be reworded (immutable Statement), but whoever verifies S47823 should verify it in this form.
2. The copy-and-postselect step is redundant. The Bell transform $|x,y\rangle\mapsto B_{(x,y)}$ is a Clifford unitary, so one can compute $h(a)$ directly from the label and transform the label. As written, $\|M_h\|_{\rm op}=2^{-k}$ exactly (script: $0.25$ at $k=2$, $0.125$ at $k=3$), so $2^kM_h$ is still a contraction and $2^kM_hc_k=2^{(r-3k)/2}V_h$. The claim $\|M_h\|_{\rm op}\le1$ is true but loses $2^k$.
3. Stronger statement that the proof gives. The argument needs $2^r(2e+e^2)=o(2^k)$ with $e=J\,2^{(5k-r)/2}\delta_k$. The quadratic term is the binding one once $e>1$: the condition is $e=o(2^{(k-r)/2})$, that is $\delta_k=o(2^{-2k}/k)$, for instance $\delta_k=2^{-2.01k}$ in place of $2^{-3k}$. With remark 2, $e=J\,2^{(3k-r)/2}\delta_k$ and the condition is $\delta_k=o(2^{-k}/k)$, for instance $\delta_k=2^{-1.01k}$. The rate $1/64$ is unchanged in both cases. I derived this myself; it is not on any card and nobody else has checked it.
4. The rate is not optimised: a code of rate $\rho$ and relative distance $\beta$ works whenever $\rho<1-h_2(\beta)$ and $\rho<2\beta/7$, and gives rate $\rho/4$; the proof takes $\rho=1/16$, $\beta=1/4$. (Aside, not checked beyond this line.)
5. Section 4 says "Fix any of the systems in (1)" and the displayed final inequality contains $\gamma^2$ from (1), which is the preprint's stronger cosine bound. For the card, (1) is not available; the last sentence of Section 4 covers it and Section 7 above writes the estimate out. A reader of the proof file should not take (1) as part of what S47824 assumes.
6. Metadata. `uses: [S0001, S0040, S41561, S41567]` matches what the proof uses. S47823 is correctly absent from `uses`; the card has empty `assumes`/`concludes` although its Statement is conditional on S47823, which the protocol allows (both fields or neither, and the conclusion is not a card). The effective status computed by the build will therefore not show the dependence on S47823; the Statement does. `proofs` also lists `sources.md`, which is background and was not refereed here. The cards S41802, S41804-S41806 named in the Description are `related` only; the proof file is self-contained and I did not need them.
7. The proof file's header writes the error as "$\|f-c_k\|\le2^{-3k}$" for a vector in the span; S0040 defines $\chi_\delta$ by capture. For a unit vector the two agree ($1-\mathrm{cap}_M=\mathrm{dist}^2$).

### Verdict

The Statement follows from Sections 1-4 of the proof file, with S0001, S0040, S41561, S41567 as given and S47823 used only through the properties listed in check 1.

Verdict: Correct

# 01-referee-s47825

## Referee report on S47825 (independent referee A1)

### Card and Statement judged

`ledger/cards/S47825-planar-stability-to-t-rank.md`, status `proved`, `assumes: [S47823]`, `concludes: [S41583, S44741, S41800, S43620]`. Proof: `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, first two paragraphs and "Without a second new preprint".

Statement, as on the card: Assume [[S47823]]. Then
$$\liminf_{m\to\infty} m^{-1}\log_2\chi_{2^{-m}}(T^{\otimes m})\ge1/448.$$
For every $K>0$ and $0<\delta\le1/4$, $\chi_\delta(T^{\otimes m})\ge m^K$ for all sufficiently large $m$. In particular [[S41583]], [[S44741]], [[S41800]] and [[S43620]] follow.

### Taken as given

- S47824 as a sealed implication: under S47823, $\liminf_kk^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64$ with $c_k=(CCZ|+\!+\!+\rangle)^{\otimes k}$. (I refereed it separately, `referees.md#01-referee-s47824`.) S47823 itself is not judged and enters only through S47824.
- The Statements of S0001, S0040, S41577 (transfer $\chi_{\delta_1}(T^{\otimes m})\ge\chi_{\delta_1+\epsilon}(\psi)$ for $m\ge\tau_\epsilon(\psi)$, $\delta_1+\epsilon\le1$, and monotonicity in $m$), S4550 ($\|P_HT^{\otimes n}\|^2\le\cos^{2\ell}(\pi/8)$ for a stabilizer group of rank $\ell$), S41581 (error reduction, $0<\delta\le1/4$), S41584 (S41583 with constants $B,c'$ implies $\chi_\delta(T^{\otimes n})\ge n^K$ for all large $n$, every $K>0$, every $0<\delta\le1/4$).
- The Statements of the four concluded cards S41583, S44741, S41800, S43620, read in full.

### Checks, step by step

#### 1. The seven-$T$ identity

$4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)+(a\oplus b\oplus c)$ on $\{0,1\}^3$: at $(1,1,1)$, $3-0+1=4$; at $(1,1,0)$, $2-0-1-1+0=0$; at $(1,0,0)$, $1-1-1-0+1=0$; at $(0,0,0)$, $0$; the rest by symmetry (script `scratch-A1/check_a1.py`: all eight points). Hence $(-1)^{abc}=e^{i\frac\pi4\cdot4abc}$ is a product of four phases $e^{i\pi/4}$ and three phases $e^{-i\pi/4}$ on parities. Each parity is computed in place by CNOTs and uncomputed, so no ancilla is needed. $S^\dagger T=\mathrm{diag}(1,-i)\,\mathrm{diag}(1,e^{i\pi/4})=\mathrm{diag}(1,e^{-i\pi/4})=T^\dagger$, one $T$ gate. So $CCZ$ costs seven $T$ gates and $c_k=C|0^{3k}\rangle$ for a Clifford+$T$ circuit with $7k$ $T$ gates: $\tau_0(c_k)\le7k$ in the notation of S41577 (with $\lambda=0$).

#### 2. The rate $1/448$

Let $k=\lfloor m/7\rfloor$, so $7k\le m$. S41577 with $\psi=c_k$, $\epsilon=0$, $\delta_1=2^{-m}$ (hypotheses: $c_k$ a unit vector, $\delta_1+\epsilon\le1$, $m\ge\tau_0(c_k)$; all hold) gives $\chi_{2^{-m}}(T^{\otimes m})\ge\chi_{2^{-m}}(c_k)$. Since $m\ge7k\ge3k$, $2^{-m}\le2^{-3k}$ and $\chi_\delta$ is nonincreasing in $\delta$ (S0040: capture threshold $1-\delta^2$), so $\chi_{2^{-m}}(c_k)\ge\chi_{2^{-3k}}(c_k)$. By S47824, $\log_2\chi_{2^{-3k}}(c_k)\ge(\frac1{64}-o(1))k$ and $k\ge m/7-1$. Hence $\liminf m^{-1}\log_2\chi_{2^{-m}}(T^{\otimes m})\ge\frac1{64\cdot7}=\frac1{448}$. Correct. Also $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})$ since $2^{-m^2}\le2^{-m}$ for $m\ge1$.

#### 3. S41583, quantifiers and constants

S41583 asks for constants $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.

- Take $B=2$. By check 2 there is $m_0$ with $\chi_{2^{-2m}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})\ge2^{m/449}$ for all $m\ge m_0$.
- Finite prefix. A stabilizer state $s$ is the range of $P_H$ for a group $H$ of rank $\ell=m$, so S4550 gives $|\langle s,T^{\otimes m}\rangle|^2\le\cos^{2m}(\pi/8)$, that is $\mathrm{cap}_1(T^{\otimes m})\le\cos^{2m}(\pi/8)$. At $m=1$: $1-\cos^2(\pi/8)=\sin^2(\pi/8)=0.14645>2^{-4}=0.0625$. The left side increases with $m$ and the right side decreases, so $1-\cos^{2m}(\pi/8)>2^{-4m}=(2^{-2m})^2$ for every $m\ge1$ (script: $m<200$). Hence $\mathrm{cap}_1<1-(2^{-2m})^2$ and $\chi_{2^{-2m}}(T^{\otimes m})\ge2$ for every $m\ge1$.
- Constant. With $c'=\min(1/449,1/m_0)$: for $m<m_0$, $2^{c'm}<2\le\chi_{2^{-2m}}(T^{\otimes m})$; for $m\ge m_0$, $2^{c'm}\le2^{m/449}$. So S41583 holds literally with $(B,c')=(2,c')$. Correct. The squared error $2^{-4m}$ in the proof file is the square of $2^{-Bm}$ at $B=2$; the exponents match.

#### 4. S44741

It asks for $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$. By check 2, $\chi_{2^{-m^2}}(T^{\otimes m})\ge2^{m/449}\ge m^3$ for large $m$. Follows, with $\epsilon=1$.

#### 5. The fixed-error sentence

S41584 reads: if S41583 holds with constants $B$ and $c'$, then for every $0<\delta\le\frac14$ and every $K>0$ there is $n_0$ with $\chi_\delta(T^{\otimes n})\ge n^K$ for $n\ge n_0$. Check 3 supplies its hypothesis, and its conclusion is the second sentence of the Statement word for word, same range of $\delta$ and same quantifier order. So that sentence follows from sealed cards alone.

The paragraph "Without a second new preprint" re-derives it; I checked it too. With $B=2$, $s=\lceil(K\log_2m+1)/c'\rceil$, an integer $j>2K/c'$ and $m'=15^j\lfloor m/15^j\rfloor$:
$$\chi_\delta(T^{\otimes m})\ge\chi_\delta(T^{\otimes m'})\ge\tfrac12\chi_{\delta_j}(T^{\otimes m'/15^j})\ge\tfrac12\chi_{2^{-2s}}(T^{\otimes s})\ge\tfrac122^{c's}\ge m^K.$$
First step: monotonicity in the number of qubits (S41577). Second: S41581 with $\ell=j$, $n=m'$, $0<\delta\le1/4$, and $\delta_j=O_j(m^{-j})$. Third: $2^{-2s}\ge2^{-2/c'-2}m^{-2K/c'}$ (from $s<(K\log_2m+1)/c'+1$), which exceeds $\delta_j$ for large $m$ because $j>2K/c'$; and $m'/15^j\ge s$ for large $m$, with monotonicity in $\delta$ and in the number of qubits. Fourth: S41583 at length $s$ with $B=2$. Fifth: $c's\ge K\log_2m+1$. Correct.

#### 6. S41800

It asks for constants $0<\delta<1$, $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$. Take $\delta=1/4$, $K=3$ in check 5. Follows.

#### 7. S43620

It asks for $\epsilon>0$ and $0<c<\theta=\log_2(1/\cos^2\frac\pi8)\approx0.2284$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for all large $m$, $\delta_m=2^{-cm/2-1}$. Take any $c\in(0,\theta)$, say $c=0.2$. For $m\ge2/c$, $\delta_m\le1/4$, so $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{1/4}(T^{\otimes m})\ge m^3>m^{2.5}$ for large $m$. Follows, strict inequality included. Note that the exponential bound of check 2 does not give this directly: $\delta_m>2^{-m}$, so monotonicity in $\delta$ goes the wrong way; the proof file correctly derives S43620 from the fixed-error sentence, not from the first display.

#### 8. What I tried in order to break it

- Direction of each monotonicity (in $\delta$, in $m$), in particular for S43620, where a careless reading would use the wrong one.
- "Every $m\ge1$" in S41583: the $\liminf$ gives nothing for small $m$; the prefix argument is needed and is correct, including at $m=1$.
- Hypotheses of the sealed cards: $\delta\le1/4$ for S41581 and S41584; $\delta_1+\epsilon\le1$ and exactness ($\epsilon=0$) for S41577; rank $\ell=m$ in S4550. All within range.
- Ancillas or extra $T$ gates hidden in the CCZ circuit: none; $T^\dagger$ costs one $T$.

### Minor remarks

1. The first display holds at a larger error: the same two lines give $\chi_{2^{-3\lfloor m/7\rfloor}}(T^{\otimes m})\ge\chi_{2^{-3k}}(c_k)$, so the rate $1/448$ holds at error $2^{-3m/7}$. This does not lower $B$ in S41583, and the choice $B=2$ there is not cosmetic: "every $m\ge1$" forces $\chi_{2^{-Bm}}(T^{\otimes m})\ge2$ at $m=1$, that is $2^{-2B}<\sin^2(\pi/8)$, $B>\log_2(1/\sin\frac\pi8)\approx1.386$. With $B=1$ the statement fails at $m=1$ ($\mathrm{cap}_1(T)=0.854\ge1-\frac14$, so $\chi_{1/2}(T)=1<2^{c'}$). The prefix argument of the proof file works exactly for $B>1.386$.
2. The paragraph "Without a second new preprint" is redundant given S41584 (refereed); it is a correct re-derivation with $B=2$. The Description's "Apply [[S41584]]" is the shorter proof.
3. Metadata. `assumes: [S47823]` and `concludes` are consistent with the Statement; S47823 is not repeated in `uses`, as the protocol requires. `uses` contains S47824, which is declared `proved` with empty `assumes`, so the effective status of S47825 will not show S47823 through `uses`; it shows through `assumes` on this card. S41581 is in `uses` only because of the redundant paragraph. `proofs` lists `sources.md`, which is background.
4. S41800 is already a `concludes` of S41584, and S43620 follows from S41800 by a carded implication mentioned in the Description of S43620; listing them here is correct and merely shortcuts those chains.
5. The title says "superpolynomial fixed-error rank"; the Statement restricts to $0<\delta\le1/4$, inherited from S41581. Fine as stated.

### Verdict

Both sentences of the Statement and each of the four concluded cards follow, quantifiers and constants included, from S47824 (hence from S47823) and the sealed cards.

Verdict: Correct

# 01-referee-s47827

## Referee report on S47827 (independent referee A1)

### Card and Statement judged

`ledger/cards/S47827-planar-stability-and-liu-to-fixed-error.md`, status `proved`, `assumes: [S47823]`, `concludes: [S41800]`. Proof: `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, paragraph "Using Liu".

Statement, as on the card: Assume [[S47823]]. For every $0\le\epsilon<1$ and any $A$ as in [[S47826]],
$$\liminf_{m\to\infty}m^{-1}\log_2\chi_\epsilon(T^{\otimes m})\ge1/(192A)>0.$$

### Taken as given

- S47826, exactly as its Statement reads: for every fixed $0\le\epsilon<1$ there is $A>0$ such that for every positive integer $k$, $\chi_{2^{-3k}}(c_k)\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$, $c_k=(CCZ|+\!+\!+\rangle)^{\otimes k}$. It is a literature import and I do not judge it or the source. "Any $A$ as in S47826" is read as: any $A>0$ for which that inequality holds for the given $\epsilon$ and every $k\ge1$.
- S47824 as a sealed implication from S47823 (refereed separately in `referees.md#01-referee-s47824`); S47823 itself is not judged.
- The Statements of S0001, S0040 and S41577; from S41577 only the last sentence is used: $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$ (for $0\le\delta\le1$).

### Checks, step by step

1. Choice of $k$. Let $k=\lfloor(m-3)/(3A)\rfloor$. Then $k\ge1$ as soon as $m\ge3A+3$, so S47826 applies for all large $m$. Also $Ak\le(m-3)/3$, hence $\lceil Ak\rceil<Ak+1\le m/3$ and $3\lceil Ak\rceil<m$. The $T$ register of S47826 fits inside $m$ qubits.
2. Chain. For large $m$,
$$\chi_\epsilon(T^{\otimes m})\ \ge\ \chi_\epsilon(T^{\otimes3\lceil Ak\rceil})\ \ge\ \chi_{2^{-3k}}(c_k).$$
The first step is monotonicity in the number of qubits (S41577 with the same $\delta_1=\epsilon$ on both sides; $\epsilon\le1$, and $\epsilon=0$ is allowed, where $\chi_0$ is the exact rank). The second is S47826 in the stated direction. Both errors are the fixed $\epsilon$; no error is changed outside S47826.
3. Rate. By S47824, $\log_2\chi_{2^{-3k}}(c_k)\ge(\frac1{64}-o(1))k$ as $k\to\infty$, and $k\to\infty$ with $m$ because $k\ge\frac{m-3}{3A}-1$. So $k/m\to\frac1{3A}$ and
$$\liminf_{m\to\infty}m^{-1}\log_2\chi_\epsilon(T^{\otimes m})\ge\frac1{64}\cdot\frac1{3A}=\frac1{192A}.$$
Recomputed: $64\cdot3=192$. It is positive because $A$ is a finite positive real.
4. Which part of S47824 is used: its conclusion at error exactly $2^{-3k}$, the same error and the same state as on the left side of S47826. The two cards fit without any conversion. The seven-$T$ identity and S4550 are not used here.
5. `concludes: [S41800]`. S41800 asks for $0<\delta<1$, $\epsilon'>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon'}$ for large $n$. Take $\epsilon=\delta=1/2$ in the Statement: $\chi_{1/2}(T^{\otimes n})\ge2^{n/(193A)}\ge n^3$ for large $n$. Follows.
6. What I tried in order to break it. The direction of S47826 (an upper bound on the CCZ rank at tiny error by the $T$ rank at fixed error: this is the direction needed). The off-by-a-few in the floor: $3\lceil Ak\rceil\le m$ holds with the $-3$; with $k=\lfloor m/(3A)\rfloor$ it could fail, so the $-3$ is needed. Small $m$ with $k=0$: irrelevant for a $\liminf$. A hidden dependence of $A$ on $m$ or $k$: none, S47826 fixes $A$ after $\epsilon$. $A<1$ or non-integer $A$: the ceiling handles it. I found no gap.

### Minor remarks

1. The Statement is uniform in the choice of $A$ but the bound is only as good as the $A$ of the import; with the value quoted in `sources.md` ($A=9\,732\,096\,L_0$) the rate is below $10^{-9}$. Only finiteness matters, as the proof file says.
2. The conclusion holds for every fixed $\epsilon<1$, a wider range than the $\delta\le1/4$ of S47825; at $\epsilon=0$ it is an exponential lower bound on the exact rank of $T^{\otimes m}$, conditional on S47823 and S47826.
3. Metadata. `uses: [S0001, S0040, S47824, S47826, S41577]` matches the proof. S47826 is declared `proved` with tag `unchecked-import`, and S47824 is conditional on S47823 by its Statement; the card's own tag `unchecked-import` and `assumes: [S47823]` record both. S43620 is in `related` only; it also follows (through S41800), but the card does not claim it.
4. The Description says the transfer uses S41577 "to increase the T register to $m$"; that is the monotonicity clause, not the $T$-count transfer. The proof file's sentence "This uses only the T-to-CCZ part of the transfer" refers to the content of S47826.

### Verdict

The Statement follows from S47824, S47826 as given, and monotonicity in the number of qubits (S41577), with the constant $1/(192A)$ as stated.

Verdict: Correct

# 02-referee-s47824

## Referee report on S47824 (planar stability to CCZ)

### Card and Statement judged

`ledger/cards/S47824-planar-stability-to-ccz.md`, status `proved`, proof pointer `attacks/S44741-arithmetic-tensor-geometry/README.md`, Sections 1 to 4.

Statement: assume [[S47823]]. For $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$,
$$\liminf_{k\to\infty}k^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge 1/64 .$$

Fresh-context referee. I did not write the proof, and I read no other referee or review file.

### Taken as given

- The positive answer to the question S47823, exactly as its Statement reads: the class $\mathcal H$ of systems consists of one complex spectral point $F_I$ (S41561) for each subset $I$ of the five sites $A,B,A',B',O$ with $|I|\ge 2$, with raw value $H_I=W(I)\log_2F_I$, such that (C1) $H_I(T)=H_{I'}(T\otimes 1)$ when $I\subset I'$ and the factors at $I'\setminus I$ are one-dimensional, and (C2) $H(\Delta_J(2))=W(J)$ for the binary label shared on any $J$ with $|J|\ge 2$. The hypothesis is: for every sequence $X_k$ on the format of $Y_k$ with $\|X_k-Y_k\|_F=o(2^k)$, $\sup_{H\in\mathcal H}H(X_k)\ge 4k-o(k)$. I did not judge S47823 or the preprint.
- S0001 (stabilizer states, complex coefficients), S0040 ($\chi_\delta$ through capture), S41561 (axioms of a spectral point), S41567 (tripartite normal form), as sealed.
- Equation (1) of the proof file (the squared-cosine form) is NOT taken as given and is not needed: see check 8.

### Checks

Notation: registers are $k$-bit, a label is $a=(x,y)\in\mathbb F_2^{2k}$, $*$ is the coordinatewise product, $r=\lfloor k/16\rfloor$, $\ell=2k-r+1$, $J=2k+1$. Everything below was re-derived by hand; the script `scratch-A2/check_a2.py` (pure Python, $k=3$, $D=\langle110,011\rangle$, $r=2$, run under `scripts/run_capped.py --gib 1`, output "ALL CHECKS PASSED") re-checks the items marked [script].

#### 1. The code $D$ (Section 2, first paragraph)

For a uniform linear map $G:\mathbb F_2^r\to\mathbb F_2^k$ and $u\ne0$, $Gu$ is uniform, and at most $2^{kh_2(1/4)}$ words have weight below $k/4$. The union bound over $2^r-1$ words gives failure probability below $2^{r-k(1-h_2(1/4))}$. With $h_2(1/4)=0.8113$ and $r\le k/16$ the exponent is at most $-0.1262\,k<0$ [script]. Nonzero words go to words of positive weight, so $G$ is injective and $\dim D=r$. Holds for every $k\ge16$ (and trivially with $r=0$ below). Correct.

#### 2. Bell columns, sectors, identity (2)

- $S_d|u,v\rangle=|u+d*(u+v),\,v+d*(u+v)\rangle$, so $S_d|b,b+x\rangle=|b+d*x,\,(b+d*x)+x\rangle$. Reindexing $b'=b+d*x$ gives $S_dB_a=(-1)^{(d*x)\cdot y}B_a=(-1)^{d\cdot(x*y)}B_a$. Correct [script, all $64\cdot4$ pairs].
- $\langle B_a,B_{a'}\rangle=\delta_{xx'}2^{-k}\sum_b(-1)^{b\cdot(y+y')}=\delta_{aa'}$; the $2^{2k}$ columns are a real orthonormal basis [script].
- $d\mapsto S_d$ is a representation of $D$ ($S_dS_{d'}=S_{d+d'}$) and the $B_a$ are joint eigenvectors with character $d\mapsto(-1)^{d\cdot(x*y)}$. With $x=1^k$ this is $d\mapsto(-1)^{d\cdot y}$, and every character of $D$ is of that form, so all $2^r$ sectors are non-empty and the smallest has $1\le|\mathcal S|\le2^{2k-r}$. The non-emptiness of all sectors is needed for the upper bound and is proved. Correct. [script: sizes $12,12,12,28$, bound $16$.]
- $UU^t=\sum_{a\in\mathcal S}B_aB_a^t$ is the orthogonal projector on the $\sigma$-isotypic space, which is $2^{-r}\sum_{d\in D}\sigma(d)S_d$ since $\sigma$ is real. Hence $Y=I=2^rUU^t-\sum_{d\ne0}\sigma(d)S_d$, and $\|U\|_{\rm op}=1$. Identity (2) is correct [script, entrywise].

#### 3. Hashing and $U=\sum_h(I\otimes L_h)V_h$

- One uniform linear hash into $\ell$ bits: a fixed $a\in\mathcal S$ collides with another element of $\mathcal S$ with probability at most $(|\mathcal S|-1)2^{-\ell}<2^{2k-r}2^{-(2k-r+1)}=1/2$. After $J$ independent draws, some $a\in\mathcal S$ is never isolated with probability below $|\mathcal S|2^{-J}\le2^{2k-r-(2k+1)}=2^{-r-1}<1$. Correct.
- In index notation, $(V_h)_{(u,v),w}=\sum_{a\in\mathcal S}(B_a)_{(u,v)}\,[h(a)=w]$ and $(L_h)_{a,w}=1$ iff $a\in\mathcal S$ is assigned to $h$ and $h^{-1}(w)\cap\mathcal S=\{a\}$. Then $\big((I\otimes L_h)V_h\big)_{(u,v),a}=\sum_w(L_h)_{a,w}(V_h)_{(u,v),w}$. For $a$ assigned to $h$ the bucket $w=h(a)$ contains only $a$ from $\mathcal S$, so the entry is $(B_a)_{(u,v)}$; for any other column $a$ it is $0$. Each $a\in\mathcal S$ is assigned to exactly one $h$, so the sum over $h$ is $U$. $L_h$ sends distinct basis vectors to distinct basis vectors or to zero, so $\|L_h\|_{\rm op}\le1$. Correct [script].
- $L_h$ is a partial permutation that is not affine in general, hence not a stabilizer map. It is applied only at the single site $O$ and only after the stabilizer bound (check 6), where any local linear map is allowed. Correct.

#### 4. Normalisations of Section 3

- $c_k=2^{-3k/2}\sum_{x,y,z}(-1)^{z\cdot(x*y)}|x,y,z\rangle$. Contracting $z$ with the unit stabilizer bra $2^{-r/2}\sum_{d\in D}\sigma(d)\langle d|$ gives $2^{-(3k+r)/2}\sum_{x,y}\big[\sum_{d\in D}\sigma(d)(-1)^{d\cdot(x*y)}\big]|x,y\rangle=2^{(r-3k)/2}\sum_{a\in\mathcal S}|a\rangle$ by character orthogonality. Correct.
- Copy by CNOTs, compute $h(a)$ by CNOTs ($h$ is linear), contract the copy with $\langle+|^{\otimes2k}$: factor $2^{-k}$ on every basis label. Hadamards on $y$, CNOTs from $y$ into $x$, reorder: $|x,y\rangle\mapsto2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle=B_a$, a Clifford unitary [script: the product of the three gate layers equals the matrix of Bell columns]. Total: $M_hc_k=2^{(r-3k)/2-k}V_h=2^{(r-5k)/2}V_h$. Correct [script, gate by gate, all $J$ hashes].
- $\|M_h\|_{\rm op}\le1$: composition of contractions against unit bras, isometries and unitaries. Correct. In fact $M_h^tM_h=2^{-2k}(\mathbb 1\otimes|\sigma_D\rangle\langle\sigma_D|)$, so $\|M_h\|_{\rm op}=2^{-k}$ exactly [script]; see minor remark 3.
- Stabilizer preservation: a stabilizer bra on a subset of qubits, adjoining $|0\rangle$, CNOT, Hadamard, and a reordering each send a stabilizer state to zero or a nonzero multiple of a stabilizer state. So for $f=\sum_{i\le R}c_is_i$ with arbitrary complex $c_i$, $M_hf$ is a combination of at most $R$ stabilizer states on $(k,k,\ell)$ qubits. No bound on the $c_i$ is used anywhere. Correct.

#### 5. Error bound (3), complex approximants

By S0040, $R=\chi_{2^{-3k}}(c_k)$ gives a span of $R$ stabilizer states with $\|P c_k\|^2\ge1-2^{-6k}$; $f=Pc_k$ lies in the span and $\|f-c_k\|\le2^{-3k}$. Then:

- $\|\widehat V_h-V_h\|_F=2^{(5k-r)/2}\|M_h(f-c_k)\|\le2^{(5k-r)/2-3k}=2^{-(k+r)/2}$.
- $E=\widehat U-U=\sum_h(I\otimes L_h)(\widehat V_h-V_h)$, so $\|E\|_F\le J2^{-(k+r)/2}=e$.
- $X-Y=2^r(\widehat U\widehat U^t-UU^t)=2^r(EU^t+UE^t+EE^t)$ and $\|EU^t\|_F\le\|E\|_F\|U\|_{\rm op}$, $\|EE^t\|_F\le\|E\|_F\|E\|_{\rm op}\le e^2$. These hold for the plain transpose of a complex matrix. So $\|X-Y\|_F\le2^r(2e+e^2)$.
- $2^re=J2^{-(k-r)/2}$ and $2^re^2=J^22^{-k}$, so $\|X-Y\|_F\le2J2^{-(k-r)/2}+J^22^{-k}=2^{-(k-r)/2+O(\log k)}\to0$.

Correct [script: four random complex perturbations of norm exactly $2^{-3k}$; all three inequalities hold]. The bound is $o(1)$, far inside the $o(2^k)$ that S47823 asks for.

The transpose (not the adjoint) matters: $\widehat U\widehat U^t$ is the image of $\widehat U\otimes\widehat U$ under a linear map, which check 7 needs. With the adjoint the construction would be antilinear in one factor. The proof uses the transpose throughout. Correct.

#### 6. Triangle bound (Section 4, first paragraph)

Site assignment: first Bell register at $A$, second at $B$, hash leg ($\ell$ qubits) at $O$. Distances: $|AB|=6/5$, $|AO|=|BO|=1$; $W(ABO)=(6/5+1+1)/2=8/5$ [script].

For a stabilizer state $s$ on $(k,k,\ell)$ qubits, S41567 gives local Cliffords (invertible local maps, so $F_{ABO}$ is unchanged, as it is under nonzero scalars) to a product of $e_{AB},e_{AO},e_{BO}$ EPR pairs, $g$ GHZ triples and local $|0\rangle$. By (C2) and (C1), in the system on $\{A,B,O\}$ an EPR pair on $\{A,B\}$ has raw value $6/5$, on $\{A,O\}$ or $\{B,O\}$ raw value $1$, a GHZ triple $8/5$; a local $|0\rangle$ is a product vector, $F=1$. Multiplicativity of $F_{ABO}$ gives
$$H(s)=\tfrac65e_{AB}+e_{AO}+e_{BO}+\tfrac85g=\tfrac35(e_{AB}+e_{AO}+g)+\tfrac35(e_{AB}+e_{BO}+g)+\tfrac25(e_{AO}+e_{BO}+g)\le\tfrac35k+\tfrac35k+\tfrac25\ell .$$
The weights check: $3/5+3/5=6/5$, $3/5+2/5=1$, sum $8/5$. With $\ell=2k-r+1$ the bound is $2k-\tfrac25(r-1)$. Correct [script: brute force over all normal forms on $(4,4,6)$ qubits attains exactly the weight bound $36/5$].

$\widehat U=\sum_h\sum_{i\le R}c_i'(I\otimes L_h)s_{h,i}$ has $JR$ terms. Subadditivity of the spectral point $F_{ABO}$ (the sum is a restriction of the direct sum; S41561 Description), scalar invariance and monotonicity under $I\otimes L_h$ give $F_{ABO}(\widehat U)\le JR\cdot2^{[2k-\frac25(r-1)]/(8/5)}$, i.e. $H(\widehat U)\le2k-\tfrac25(r-1)+\tfrac85\log_2(JR)$. The width used to convert is $W(ABO)=8/5$, the width of the system in which the sum is taken. Correct. The triangle $A'B'O$ has the same side lengths ($|A'B'|=6/5$, $|A'O|=|B'O|=1$), so the same argument applies to it directly; no congruence invariance is used.

#### 7. The contraction really is $\widehat U\widehat U^t$ on the right sites

Place $\widehat U^{(1)}$ on $\{A,B,O\}$ and $\widehat U^{(2)}$ (same array) on $\{A',B',O\}$ with first register at $A'$, second at $B'$. By (C1) both keep their raw values on the five sites; by multiplicativity of $F_5$ the product, with $V_O=\mathbb C^{2^{2k}}\otimes\mathbb C^{2^{2k}}$, has raw value the sum. The bra $\sum_a\langle a|\langle a|$ is a linear map $V_O\to\mathbb C$, so monotonicity applies, and the result has entries
$$\sum_a\widehat U_{(u,v),a}\,\widehat U_{(u',v'),a}=(\widehat U\widehat U^t)_{(u,v),(u',v')},\qquad u\in A,\ v\in B,\ u'\in A',\ v'\in B'.$$
Site $O$ is now one-dimensional and (C1) moves the value to the rectangle. So $H_{\rm rect}(2^r\widehat U\widehat U^t)\le2\big[2k-\tfrac25(r-1)+\tfrac85\log_2(JR)\big]$. Correct [script: `X` recomputed entrywise as this contraction].

Consistency with $Y$ and $S_d$: in $Y=I$ the label $u$ is shared by $A,A'$ and $v$ by $B,B'$, both at distance $2$, so $H(Y)=4k$ as S47823 presupposes. In $S_d$, at a position of $d$ the bit at $A$ equals the bit at $B'$ and the bit at $B$ equals the bit at $A'$, and $|AB'|=|BA'|=8/5$ [script]. So $H(S_d)=4k-2|d|(2-\tfrac85)=4k-\tfrac45|d|$ exactly, by (C2), (C1) and multiplicativity on the rectangle. Correct.

#### 8. Inequality (4) and the conclusion from S47823 alone

Rectangle: sides $|AB|=6/5$ and $|AB'|=8/5$, so $W=14/5$ [script]. Subadditivity of $F_{\rm rect}$ applied to $X=2^r\widehat U\widehat U^t-\sum_{d\ne0}\sigma(d)S_d$ ($\sigma(d)=\pm1$ are scalars), divided by $F_{\rm rect}(Y)=2^{4k\cdot5/14}$:
$$2^{(H(X)-4k)\cdot\frac5{14}}\le2^{[-\frac45(r-1)+\frac{16}5\log_2(JR)]\cdot\frac5{14}}+\sum_{d\ne0}2^{-\frac45|d|\cdot\frac5{14}}=2^{[-4(r-1)+16\log_2(JR)]/14}+\sum_{d\ne0}2^{-2|d|/7}.$$
With $|d|\ge k/4$ and fewer than $2^r$ terms the last sum is below $2^{r-k/14}\le2^{k/16-k/14}=2^{-k/112}$. All exponents agree with (4) [script, exact fractions]. The bound holds for every system of $\mathcal H$, with constants independent of the system.

The proof file concludes through (1), the squared-cosine form, which is not what the card assumes. The card's hypothesis is the weaker form, covered in the file by one sentence. I wrote that argument out:

Suppose $\liminf_kk^{-1}\log_2R_k<1/64$, $R_k=\chi_{2^{-3k}}(c_k)$. Then there are $\eta>0$ and an infinite set $K$ of $k\ge16$ with $\log_2R_k\le(1/64-\eta)k$. Put $X_k$ as constructed for $k\in K$ and $X_k=Y_k$ otherwise. By check 5, $\|X_k-Y_k\|_F\to0$, so the sequence is admissible in S47823 and there are $g_k=o(k)$ and systems $H^{(k)}\in\mathcal H$ with $H^{(k)}(X_k)\ge4k-g_k$. For $k\in K$, (4) gives $2^{-5g_k/14}\le2^{[-4(r-1)+16\log_2(JR_k)]/14}+2^{-k/112}$. For large $k$ the last term is at most half the left side, so $16\log_2(JR_k)\ge4(r-1)-5g_k-14$, that is $\log_2R_k\ge\frac{r-1}4-\log_2(2k+1)-\frac{5g_k+14}{16}=\frac k{64}-o(k)$, a contradiction. Correct.

The supremum in S47823 may be attained by a different system for each $k$ and each $X_k$; this is harmless because (4) is uniform over $\mathcal H$. No continuity of an individual $F_I$ is used.

#### 9. Which properties of the systems are used, against the Statement of S47823

| property used | where | provided by |
|---|---|---|
| $F_I$ monotone under local linear maps, for $I=ABO$, $A'B'O$, five sites | decoders $L_h$, local Cliffords, bra at $O$ | S41561 (restriction) |
| invariance under nonzero scalars | coefficients $c_i$, $2^r$, $\sigma(d)$ | S41561 (restriction both ways) |
| multiplicativity of $F_I$ on a fixed $I$ | normal form on a triangle; product of the two copies on five sites; $S_d$ on the rectangle | S41561 |
| subadditivity $F_I(\sum Z_i)\le\sum F_I(Z_i)$ with width $W(I)$ | $I=ABO$, $A'B'O$ ($8/5$) and $I=$ rectangle ($14/5$) | S41561 (additivity plus monotonicity) |
| $F=1$ on product vectors | local $\vert0\rangle$ | S41561 |
| (C1) adjoining or deleting one-dimensional sites | pair to triangle, triangle to five sites, five sites to rectangle, pair to rectangle | S47823, "compatibility under adjoining trivial sites" |
| (C2) label values | pairs $AB$, $AO$, $BO$, $A'B'$, $A'O$, $B'O$ (normal form), $AA'$, $BB'$, $AB'$, $BA'$ (the swaps $S_d$); triples $ABO$, $A'B'O$ | S47823, "raw value $W(J)$ ... any subset $J$ with at least two sites" |
| the lower bound | sequence $X_k$ with $\Vert X_k-Y_k\Vert_F=o(2^k)$, sup over $\mathcal H$ at each $k$ | S47823 |

Not used: congruence or rotation invariance, scaling, values of labels of size other than two, any system outside the five sites, a single maximising system, the value $H(Y)=4k$ as a separate input, equation (1). Every property used is in the Statement of S47823 as I read it. Two points of reading are recorded in minor remarks 1 and 2.

### Minor remarks

1. Reading of S47823, compatibility. The Statement says "compatibility under adjoining trivial sites" without a formula. The proof needs it as an equality of raw values, $H_I(T)=H_{I'}(T\otimes1)$, in both directions (adjoining: pair to triangle, triangle to five sites; deleting: five sites to rectangle). This is the reading of S41801 ("enlarging $S$ preserves $P$") and of Section 1 of the proof file. The Description of S47823 could say so.
2. Reading of S47823, pairing. The Statement does not say which row register of $Y_k$ is identified with which column register. The proof needs $A$ with $A'$ and $B$ with $B'$ (antipodal, length $2$). The other pairing would give $H(Y_k)=16k/5$ in every system and a negative answer at $X_k=Y_k$, so the reading is forced by the value $4k$; a line in the Description of S47823 would remove the ambiguity.
3. Stronger statement from the same proof. The copy-and-postselect step of Section 3 is redundant ($h(a)$ can be computed from the label itself), and correspondingly $\|M_h\|_{\rm op}=2^{-k}$ exactly, not just $\le1$ [script]. With that value, an approximant at distance $\delta$ gives $e=J2^{(3k-r)/2}\delta$ and $\|X-Y\|_F\le2^r(2e+e^2)=o(2^k)$ as soon as $\delta=o(2^{-k}/k)$. So the argument proves the rate $1/64$ for $\chi_{\delta_k}(c_k)$ at every $\delta_k=o(2^{-k}/k)$ (and at $\delta_k=o(2^{-2k}/k)$ with the file's own bound $\|M_h\|\le1$), which is stronger than the card. Through S41577 this would give the rate $1/448$ for $T^{\otimes m}$ at error $2^{-(1/7+\eta)m}$. Not on any card; I checked it only to this extent.
4. Metadata. The Statement is an implication from the open question S47823, but `assumes` and `concludes` are empty and S47823 is only in `related`, so the computed effective status of S47824 does not show the hypothesis. S47825 and S47827 do carry `assumes: [S47823]`, so the chains to the goal are right. A card that cites S47824 in `uses` without that field would look unconditional. The protocol allows `assumes` only together with `concludes`; carding the conclusion as an open statement would let S47824 carry both.
5. `proofs` lists `sources.md`. It is background (source audit and two alternative routes). Sections 1 to 4 of `README.md` do not depend on it, and I did not referee its alternative routes.
6. The proof file should spell out the last sentence of Section 4: the conclusion from the sequence form of S47823 needs the padding argument of check 8 (define $X_k=Y_k$ off the bad subsequence), and "Fix any of the systems in (1)" should name the class of S47823.
7. Wording: "for large $k$ choose $D$" holds for every $k\ge16$. $H(S_d)=4k-\frac45|d|$ is an equality; only the upper bound is used. The formula after (4), $\log R\ge\frac{r-1}4-\log J+\frac{14}{16}\log(\gamma^2-2^{-k/112})$, is the correct rearrangement of (4) with (1), but it is not needed for the card.
8. The cards S41802 and S41804 to S41806 named in the Description are context; the proof is self-contained and I did not need their Statements. `uses: [S0001, S0040, S41561, S41567]` is exactly what the proof uses.

### Verdict

The Statement follows from the proof file (Sections 1 to 4) given the positive answer to S47823 as stated and the sealed cards S0001, S0040, S41561, S41567. Every step and constant was re-derived; the small case $k=3$, $r=2$ was checked numerically with complex perturbations.

Verdict: Correct

# 02-referee-s47825

## Referee report on S47825 (planar stability to T rank)

### Card and Statement judged

`ledger/cards/S47825-planar-stability-to-t-rank.md`, status `proved`, `assumes: [S47823]`, `concludes: [S41583, S44741, S41800, S43620]`. Proof pointer `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, first two paragraphs and the paragraph "Without a second new preprint".

Statement: assume [[S47823]]. Then
$$\liminf_{m\to\infty}m^{-1}\log_2\chi_{2^{-m}}(T^{\otimes m})\ge1/448 .$$
For every $K>0$ and $0<\delta\le1/4$, $\chi_\delta(T^{\otimes m})\ge m^K$ for all sufficiently large $m$. In particular [[S41583]], [[S44741]], [[S41800]] and [[S43620]] follow.

Fresh-context referee. I did not write the proof, and I read no other referee or review file.

### Taken as given

- S47824 as a sealed card: under S47823, $\liminf_kk^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64$ for $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. (I refereed it separately, `referees.md#02-referee-s47824`.) S47823 itself is not judged; this card uses it only through S47824.
- The Statements of S0001, S0040, S41577, S4550, S41581, S41584 as sealed, and the Statements of the four target cards S41583, S44741, S41800, S43620 as the things to be derived.

### Checks

#### 1. Seven $T$ gates for CCZ

For bits $a,b,c$: $4abc=a+b+c-(a\oplus b)-(a\oplus c)-(b\oplus c)+(a\oplus b\oplus c)$. Checked on all eight inputs (by symmetry: $000\to0$; $100\to1-1-1+1=0$; $110\to2-0-1-1+0=0$; $111\to3-0-0-0+1=4$) [script]. Hence $(-1)^{abc}=e^{i\frac\pi4\cdot4abc}$ is the product of $T$ on $a$, $b$, $c$, $a\oplus b\oplus c$ and $T^\dagger$ on the three pairwise parities, each parity computed and uncomputed in place by CNOTs. $T^\dagger=S^\dagger T$ since both are diagonal and $e^{-i\pi/4}=(-i)e^{i\pi/4}$ [script]. So CCZ is an exact Clifford circuit with $7$ $T$ gates and no ancilla, and $c_k=C|0^{3k}\rangle$ with $7k$ $T$ gates: $\tau_0(c_k)\le7k$ in the notation of S41577, with $\lambda=0$. The gate $T=\mathrm{diag}(1,e^{i\pi/4})$ matches the state $|T\rangle$ of S0001. Correct.

#### 2. Transfer by S41577 and the rate $1/448$

S41577 with $\psi=c_k$ (a unit vector), $\epsilon=0$, $\delta_1=2^{-m}$ (so $\delta_1+\epsilon\le1$) and $m\ge7k\ge\tau_0(c_k)$: $\chi_{2^{-m}}(T^{\otimes m})\ge\chi_{2^{-m}}(c_k)$. With $k=\lfloor m/7\rfloor$, $2^{-m}\le2^{-7k}\le2^{-3k}$, and $\chi_\delta$ is nonincreasing in $\delta$ (S0040: a smaller $\delta$ is a stronger capture requirement), so $\chi_{2^{-m}}(c_k)\ge\chi_{2^{-3k}}(c_k)$. Also $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})$ for $m\ge1$. The chain in the proof file is correct and within the hypotheses of S41577.

Rate: for every $\eta>0$ there is $k_0$ with $\log_2\chi_{2^{-3k}}(c_k)\ge(\frac1{64}-\eta)k$ for $k\ge k_0$ (S47824). For $m\ge7k_0$, $\log_2\chi_{2^{-m}}(T^{\otimes m})\ge(\frac1{64}-\eta)(\frac m7-1)$. Dividing by $m$ and letting $\eta\to0$: $\liminf\ge\frac1{64\cdot7}=\frac1{448}$. Correct. This is the first assertion of the Statement.

#### 3. S44741 (E$_2$)

Statement of S44741: there is $\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all sufficiently large $m$. From check 2, $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})\ge2^{m/449}\ge m^3$ for large $m$. Follows literally, with $\epsilon=1$.

#### 4. S41583 (TE), for every $m\ge1$, with $B=2$

Statement of S41583: there are $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.

- Large $m$: by check 2 there is $m_0$ with $\chi_{2^{-m}}(T^{\otimes m})\ge2^{m/449}$ for $m\ge m_0$, and $\chi_{2^{-2m}}\ge\chi_{2^{-m}}$.
- Prefix $1\le m<m_0$: a stabilizer state on $m$ qubits is $P_H$ for a group $H$ as in S4550 with $\ell=m$, so $\mathrm{cap}_1(T^{\otimes m})\le\cos^{2m}(\pi/8)$. With $\delta=2^{-2m}$, $\chi_\delta\ge2$ iff $\mathrm{cap}_1<1-2^{-4m}$, i.e. iff $1-\cos^{2m}(\pi/8)>2^{-4m}$. At $m=1$: $\sin^2(\pi/8)=0.1464>0.0625$; the left side increases and the right side decreases in $m$, so it holds for all $m\ge1$ [script, $m<200$]. Hence $\chi_{2^{-2m}}(T^{\otimes m})\ge2$ for every $m\ge1$.
- Constants: $B=2$, $c'=\min(1/449,\,1/m_0)$. For $m\ge m_0$: $2^{c'm}\le2^{m/449}\le\chi_{2^{-2m}}(T^{\otimes m})$. For $m<m_0$: $2^{c'm}<2\le\chi_{2^{-2m}}(T^{\otimes m})$.

S41583 follows literally. The choice $B=2$ is needed and right: with $B=1$ the claim fails at $m=1$, because $\mathrm{cap}_1(T)=\cos^2(\pi/8)=0.854\ge1-\frac14$ gives $\chi_{1/2}(T)=1<2^{c'}$ [script]. S4550 is applied within its hypotheses ($-I\notin H$, $|H|=2^m$, $\phi=T$ with $F_T=\cos^2(\pi/8)$).

#### 5. The fixed-error assertion, through the Statement of S41584

Statement of S41584: if S41583 holds with constants $B$ and $c'$, then for every $0<\delta\le\frac14$ and every $K>0$ there is $n_0$ with $\chi_\delta(T^{\otimes n})\ge n^K$ for $n\ge n_0$. Check 4 supplies S41583 (under S47823), so the second assertion of the Statement of S47825 is exactly the conclusion of S41584, same quantifiers and same range $0<\delta\le\frac14$. Correct.

The explicit paragraph of the proof file re-derives this; I checked it too. With $B=2$, $s=\lceil(K\log_2m+1)/c'\rceil$, a fixed integer $j>2K/c'$ and $m'=15^j\lfloor m/15^j\rfloor$:
$$\chi_\delta(T^{\otimes m})\ \ge\ \chi_\delta(T^{\otimes m'})\ \ge\ \tfrac12\chi_{\delta_j}(T^{\otimes m'/15^j})\ \ge\ \tfrac12\chi_{2^{-2s}}(T^{\otimes s})\ \ge\ \tfrac122^{c's}\ \ge\ m^K .$$
Step 1 is monotonicity in the number of qubits (S41577, last sentence). Step 2 is S41581 with $\ell=j$, $n=m'$, $0<\delta\le\frac14$, and $\delta_j=7\delta\,56^{j/2}15^{j(j-1)/2}/m'^{\,j}=O_j(m^{-j})$ since $m'\ge m/2$ for large $m$. Step 3 needs $\delta_j\le2^{-2s}$ and $m'/15^j\ge s$: $2^{-2s}\ge2^{-2/c'-2}m^{-2K/c'}$, so $j>2K/c'$ suffices for large $m$, and $s=O(\log m)$; then monotonicity in $\delta$ and in the number of qubits. Step 4 is S41583 at length $s$ with $B=2$. Step 5: $2^{c's}\ge2^{K\log_2m+1}=2m^K$. Correct, and S41581 and S41577 are applied within their hypotheses.

#### 6. S41800 (the goal)

Statement of S41800: there are $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$. Take $\delta=\frac14$ and $K=3$ in check 5. Follows literally, with $\epsilon=1$.

#### 7. S43620 (ESR)

Statement of S43620: with $\theta=\log_2(1/\cos^2\frac\pi8)=0.2284$ and $\delta_m=2^{-cm/2-1}$, there are $\epsilon>0$ and $0<c<\theta$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for all sufficiently large $m$. Take $c=0.1$ and $\epsilon=\frac12$. For $m\ge20$, $\delta_m\le\frac14$, so $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{1/4}(T^{\otimes m})\ge m^3>m^{5/2}$ for large $m$, by monotonicity in $\delta$ and check 5 with $K=3$. Follows literally, strict inequality included. Note that the exponential bound of check 2 does not give ESR directly, because $\delta_m>2^{-m}$; the route through the fixed-error assertion, as in the proof file ("This implies S41800 and S43620 by monotonicity"), is the right one.

#### 8. Dependence on S47823

This card never touches the systems of S47823. It uses S47823 only through the Statement of S47824, so nothing about the axioms, sites or supremum enters beyond what was checked for S47824.

### Minor remarks

1. "In particular" in the Statement is slightly loose for S41583: TE for every $m\ge1$ does not follow from the two displayed assertions alone; it needs the prefix argument with S4550 (check 4). The proof file gives it and S4550 is in `uses`, so nothing is missing.
2. `uses` lists S41581. It enters only inside S41584 (which already cites it) and in the explicit re-derivation of the proof file. Harmless.
3. `uses` lists S47824, whose own frontmatter does not show its dependence on S47823 (remark 4 of `referees.md#02-referee-s47824`). This card has `assumes: [S47823]`, so its own bookkeeping is right.
4. `concludes` lists four cards. Given S41583, the other three are already reached by existing reductions (S41584 concludes S41800; the Description of S43620 records TE to ESR; S44744 records ESR to E$_2$). Listing them directly is redundant, not wrong; each one was checked literally above.
5. Stronger statement from the same proof. S41577 preserves the error, so the first assertion holds with $2^{-m}$ replaced by $2^{-3\lfloor m/7\rfloor}$ (error about $2^{-3m/7}$). For the every-$m$ form of TE, any $B$ with $2^{-2B}<\sin^2(\pi/8)$, i.e. $B>1.386$, passes the prefix test at $m=1$; $B=2$ is a valid choice and $B=1$ is not. If remark 3 of `referees.md#02-referee-s47824` is adopted, the error improves further to $2^{-(1/7+\eta)m}$.
6. The proof of S41584 gives a quasi-polynomial bound $m^{\Omega(\log m)}$ at fixed error (its Description); the card claims only every polynomial, which is what S41584 states.
7. Title and Description are accurate. The Description's "independent of Liu's December error reduction" is right: no step above uses S47826.

### Verdict

Both displayed assertions follow from S47824, S41577, S4550 and S41584 (with S41581 inside), all applied within their hypotheses, and each of S41583, S44741, S41800, S43620 follows literally, with explicit constants: $B=2$, $c'=\min(1/449,1/m_0)$ for S41583; $\epsilon=1$ for S44741 and S41800 (at $\delta=\frac14$); $c=0.1$, $\epsilon=\frac12$ for S43620.

Verdict: Correct

# 02-referee-s47827

## Referee report on S47827 (planar stability and Liu to fixed error)

### Card and Statement judged

`ledger/cards/S47827-planar-stability-and-liu-to-fixed-error.md`, status `proved`, `assumes: [S47823]`, `concludes: [S41800]`. Proof pointer `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, paragraph "Using Liu".

Statement: assume [[S47823]]. For every $0\le\epsilon<1$ and any $A$ as in [[S47826]],
$$\liminf_{m\to\infty}m^{-1}\log_2\chi_\epsilon(T^{\otimes m})\ge1/(192A)>0 .$$

Fresh-context referee. I did not write the proof, and I read no other referee or review file.

### Taken as given

- S47826, a literature import, exactly as stated: for every fixed $0\le\epsilon<1$ there is $A>0$ such that $\chi_{2^{-3k}}(c_k)\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$ for every positive integer $k$, with $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. Not judged; Liu's manuscript was not opened.
- S47824 as a sealed card: under S47823, $\liminf_kk^{-1}\log_2\chi_{2^{-3k}}(c_k)\ge1/64$ (refereed separately in `referees.md#02-referee-s47824`). S47823 is not judged and enters only through S47824.
- S0001, S0040, S41577 as sealed.

I read "any $A$ as in S47826" as: for the given $\epsilon$, any $A>0$ for which the displayed inequality of S47826 holds for every positive integer $k$. S47826 says such $A$ exists, so the Statement is not vacuous.

### Checks

#### 1. The rounding

Let $m\ge3A+3$ and $k=\lfloor(m-3)/(3A)\rfloor\ge1$. Then $3Ak\le m-3$ and $\lceil Ak\rceil<Ak+1$, so $3\lceil Ak\rceil<3Ak+3\le m$. Correct for every real $A>0$, including $A<1$ [script: $A\in\{0.4,1,7.3,50\}$, several $m$].

#### 2. The chain

$$\chi_\epsilon(T^{\otimes m})\ \ge\ \chi_\epsilon(T^{\otimes3\lceil Ak\rceil})\ \ge\ \chi_{2^{-3k}}(c_k).$$
The first step is the last sentence of S41577 ($\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$), which holds for $\delta_1=\epsilon\in[0,1)$ with the card's $\epsilon$-parameter equal to $0$, so $\delta_1+0\le1$ is satisfied; it covers $\epsilon=0$ (exact rank, S0040 at $\delta=0$). The second step is S47826 at the positive integer $k$, with the same $\epsilon$ and $A$. Both cards are applied within their hypotheses, and the direction of each inequality is the one needed.

#### 3. The rate

By S47824, for every $\eta>0$ there is $k_0$ with $\log_2\chi_{2^{-3k}}(c_k)\ge(\frac1{64}-\eta)k$ for $k\ge k_0$. Since $k\ge\frac{m-3}{3A}-1\to\infty$,
$$\frac1m\log_2\chi_\epsilon(T^{\otimes m})\ \ge\ \Big(\frac1{64}-\eta\Big)\frac1m\Big(\frac{m-3}{3A}-1\Big)\ \longrightarrow\ \Big(\frac1{64}-\eta\Big)\frac1{3A},$$
and $\eta\to0$ gives $\liminf\ge\frac1{64\cdot3A}=\frac1{192A}$, which is positive because $A$ is a finite positive real. Correct. The $A$ and the $k_0$ depend on $\epsilon$ only through S47826; the liminf is at fixed $\epsilon$, as stated.

#### 4. `concludes: [S41800]`

Statement of S41800: there are $0<\delta<1$ and $\epsilon'>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon'}$ for all sufficiently large $n$. Take $\delta=\frac12$ in the Statement above: $\chi_{1/2}(T^{\otimes n})\ge2^{n/(193A)}\ge n^3$ for large $n$. Follows literally.

#### 5. Dependence on S47823 and sanity

The card uses S47823 only through the Statement of S47824; no property of the systems enters here. The seven-$T$ circuit for CCZ is not used in this card: S41577 serves only for monotonicity in the number of $T$ states, and the passage from CCZ to $T$ is S47826.

Sanity check against known upper bounds: $\chi(T^{\otimes m})\le2^{0.3963m}$ forces $1/(192A)\le0.3963$, i.e. $A\ge0.0132$ for any valid $A$ (under S47823). The value recorded in `sources.md` for Liu's constant is about $10^7$, so there is no conflict.

### Minor remarks

1. Effective status. The conclusion rests on two unverified inputs: the open question S47823 (in `assumes`) and the literature import S47826 (in `uses`, tagged `unchecked-import`, declared `proved`). S47825 reaches S41800 without S47826, at superpolynomial rather than exponential strength.
2. More could be listed in `concludes`. An exponential bound at one fixed $\epsilon<1$ also gives S43620 (for large $m$, $\delta_m\le\frac12$ and $\chi_{\delta_m}\ge\chi_{1/2}$), S44741, and S41583 (with $B=2$ and the prefix argument of S47825 through S4550). S43620 is only in `related`. Not an error.
3. "Any $A$ as in S47826" is not a defined term: S47826 asserts existence of some $A$ for each $\epsilon$. The reading above (any $A$ valid for all $k\ge1$ at this $\epsilon$) is the only one under which the Statement is meaningful, and the proof is valid for it.
4. `proofs` lists `sources.md`; the paragraph refereed here does not depend on it beyond the identification of S47826, which I took as given.
5. The Description's "The floor loses only a bounded number of copies" is accurate (at most $3A+3$ copies).

### Verdict

The Statement is a three-line combination of S47824, S47826 and the monotonicity clause of S41577, each applied within its hypotheses; the rounding and the constant $1/(192A)=\frac1{64}\cdot\frac1{3A}$ are right, and S41800 follows literally.

Verdict: Correct

# 03-referee-s47902

## Referee report on S47902 (reduction S47901 $\Rightarrow$ S47823)

### Statement judged

S47902: "If the answer to S47901 is positive, then the answer to S47823 is positive."
Proof judged: `README.md`, Section 3 (nothing else of that file was read except Section 4).

### Taken as given

- S47900 (definition of a compatible planar system), S41561 (spectral point): Statements as sealed.
- S47901 and S47823 are open questions; I only check the implication between their positive answers.

### Checks

1. **Parameters.** S47901 is quantified over all $0<x<1$ and all $n_A,n_B\ge0$ with $n_A+n_B\ge1$. Take $x=3/5$: $y_x=\sqrt{1-9/25}=4/5$, so $A=(3/5,4/5)$, $B=(-3/5,4/5)$, $A'=-A$, $B'=-B$, exactly the sites of S47823, and $W_x=2(3/5+4/5)=14/5$. Take $n_A=n_B=k\ge1$: $I_{n_A,n_B}=I_{2^{2k}}$, $w=2(n_A+n_B)=4k$, $\|I_{n_A,n_B}\|_F=\sqrt{2^{2k}}=2^k$.

2. **Format.** S47901: rows $(a,b)$ at $A,B$, columns $(a',b')$ at $A',B'$, entries $\delta_{aa'}\delta_{bb'}$. S47823: "$Y_k=I_{2^{2k}}$ with row registers at $A,B$ and column registers at $A',B'$, each of dimension $2^k$". Same tensor (wires $A'\to A$ and $B'\to B$, which cross at $O$). A complex tensor "on this format" in S47823 is a complex tensor "of the format of $I_{k,k}$" in S47901.

3. **Hypothesis of S47901.** If $\|X_k-Y_k\|_F=o(2^k)$ then $t_k:=3\|X_k-Y_k\|_F/2^k\to0$ and $\alpha_k=\log_2(1+t_k)\to0$. So $0\le\alpha_k<1$ for all $k\ge k_0$. For those $k$, S47901 gives $(1-\alpha_k)(4k-\sup_HH(X_k))\le\tfrac{14}{5}h_2(\alpha_k)$, i.e.
$$\sup_HH(X_k)\ \ge\ 4k-\frac{14}{5}\,\frac{h_2(\alpha_k)}{1-\alpha_k}.$$
Since $h_2$ is continuous on $[0,1]$ with $h_2(0)=0$ (the case $X_k=Y_k$, $\alpha_k=0$, is covered), the subtracted term is $o(1)$, hence $o(k)$. The finitely many $k<k_0$ do not matter for an $o(k)$ statement.

4. **Comparison of the two suprema.** The supremum in S47901 is over compatible planar systems (S47900); the one in S47823 is over systems on subsets of the five sites $\{A,B,A',B',O\}$. Given a compatible planar system $(F_I)_I$, keep only $I\subseteq\{A,B,A',B',O\}$, $|I|\ge2$. Then:
   - each $F_I$ is a spectral point of S41561 on the party set $I$ (over complex tensors; S41561 has only complex tensors, so "complex spectral point" is met);
   - $H=W(I)\log_2F_I$ with $W$ the hull semiperimeter and segment length for pairs: identical convention in S47900 and S47823 (for the collinear triples $\{A,O,A'\}$, $\{B,O,B'\}$ both conventions give the length $2$: half the perimeter of the degenerate hull is the segment length);
   - compatibility under adjoining trivial sites is S47900 (i) restricted to $I\subseteq I'$ inside the five sites;
   - the common binary label on $J$, $|J|\ge2$, has raw value $W(J)$: S47900 (ii).
   So the restriction is a system in the sense of S47823. The number $H(X_k)$ is $H_I(X_k)$ with $I=\{A,B,A',B'\}$ (or with a trivial factor at $O$; equal by (i)) in both readings. Therefore $\sup_{\text{S47823}}H(X_k)\ge\sup_{\text{S47900}}H(X_k)\ge4k-o(1)$.

5. **Direction of the inclusion.** The S47823 class could be strictly larger (a five-site system need not extend to the plane); only "$\supseteq$ restrictions" is needed, because the claim is a lower bound on a supremum. Correct direction.

6. **Emptiness.** If there were no compatible planar system, the supremum in S47901 would be $-\infty$ and S47901 would be false (e.g. $X=I$, $\alpha=0$: $w-(-\infty)\le0$ fails), so under the hypothesis the class is non-empty; nothing else is needed.

### Minor remarks

- S47823 does not say which column register is paired with which row register; the title ("two crossing identity wires") and the geometry fix $A\leftrightarrow A'$, $B\leftrightarrow B'$, which is S47901's convention. Under the other pairing ($A\leftrightarrow B'$, $B\leftrightarrow A'$, wires of length $8/5$) the value of $Y_k$ would be $3.2k<4k$ and S47823 would be trivially false, so there is no real ambiguity.
- The Description of S47902 says the loss is $o(1)$; this is right, and stronger than the $o(k)$ required.
- The proof does not use the site $O$ at all.

### Verdict

Verdict: Correct

# 03-referee-s47903

## Referee report on S47903 (transport between rectangles)

### Statement judged

S47903: for a compatible planar system $H$ (S47900), $0<x,b<1$, $0<\eta<1$, and a tensor $Z$ with four legs of $n_A,n_B,n_A,n_B$ qubits, with $w=2(n_A+n_B)$ and $c=xb+y_xy_b$,
$$H_x(Z)\ \le\ H_{b,\eta}(Z)+w\sqrt{1-2\eta c+\eta^2}\ \le\ H_{b,\eta}(Z)+w\bigl(1-\eta c+\tfrac12\eta^2\bigr).$$
Proof judged: `README.md` Section 4 and Lemma "Transport" of `projector-paper.tex`.

### Taken as given

S47900 (items (i), (ii) and the convention for $H(Z)$), S41561 (a spectral point is monotone under restriction, multiplicative under party-by-party tensor product, additive on direct sums, $\phi(0)=0$).

### Checks

1. **Distances.** Write $p_x^{(j)}$, $p_b^{(j)}$, $j=1,\dots,4$, for the corners of $S_x$, $S_b$ in the order of the Statement. The sign patterns are the same for $S_x$ and $S_b$, so $p_x^{(j)}\cdot p_b^{(j)}=xb+y_xy_b=c$ for each $j$ (checked for all four: $(x,y_x)\cdot(b,y_b)$, $(-x,y_x)\cdot(-b,y_b)$, $(-x,-y_x)\cdot(-b,-y_b)$, $(x,-y_x)\cdot(b,-y_b)$). Both are unit vectors, so
$$\|p_x^{(j)}-\eta p_b^{(j)}\|^2=1-2\eta c+\eta^2=(\eta-c)^2+(1-c^2)=:D_\eta^2 .$$
By Cauchy-Schwarz $0<c\le1$, with $c=1$ iff $x=b$; then $D_\eta=1-\eta>0$. So $D_\eta>0$ always.

2. **The eight points are distinct.** Points of $\eta S_b$ have norm $\eta<1$, points of $S_x$ have norm $1$; inside each rectangle the four points are distinct because $0<x,b<1$ gives nonzero coordinates. So no grouping of legs (S47900, last paragraph) occurs, and $I=S_x\cup\eta S_b$ is an admissible index set.

3. **Value of a wire from binary labels only.** A wire of $q$ qubits between two points $u\ne v$ is $\sum_{a\in\{0,1\}^q}|a\rangle_u|a\rangle_v=\bigl(\sum_{i=0}^1|i\rangle_u|i\rangle_v\bigr)^{\otimes q}$, the tensor power taken party by party. S47900 (ii) with $J=\{u,v\}\subseteq I$ gives each factor $H_I=W(J)=\|u-v\|$ (segment convention); multiplicativity of $F_I$ gives $H_I=q\|u-v\|$. Only the binary label condition is used. For $q=0$ the wire is the scalar $1$ with $H_I=0$. The four wires sit on four disjoint pairs of $I$; their product $V$ has $H_I(V)=(n_A+n_B+n_A+n_B)D_\eta=wD_\eta$, again by multiplicativity of the single functional $F_I$.

4. **Product with $Z$.** $Z$ with legs at $\eta S_b$ and one-dimensional factors at $S_x$ has $H_I=H_{b,\eta}(Z)$ by (i) (for $I\supseteq\eta S_b$). Multiplicativity of $F_I$: $H_I(Z\otimes V)=H_{b,\eta}(Z)+wD_\eta$. If $Z=0$ both sides of the claim are $-\infty$ ($F(0)=0$).

5. **Contraction.** At $\eta p_b^{(j)}$ the local space is (leg of $Z$) $\otimes$ (end of wire), both of dimension $2^{n_j}$; the functional $\sum_a\langle a|\otimes\langle a|$ is a linear map to $\mathbb C$. Applying it at the four inner points sends $Z\otimes V$ to $\sum_{a_1..a_4}Z_{a_1a_2a_3a_4}\bigotimes_j|a_j\rangle_{p_x^{(j)}}$, i.e. $Z$ with its legs at $S_x$ in the same order and one-dimensional factors at $\eta S_b$. Monotonicity under restriction gives $H_I(\text{result})\le H_I(Z\otimes V)$, and (i) with $S_x\subseteq I$ identifies $H_I(\text{result})=H_x(Z)$. Hence the first inequality.

6. **Second inequality.** With $t=-2\eta c+\eta^2$ one has $1+t=D_\eta^2>0$, so $t>-1$; for $t\ge-1$, $1+t/2\ge\tfrac12>0$ and $(1+t/2)^2=1+t+t^2/4\ge1+t$. So $D_\eta\le1-\eta c+\eta^2/2$; multiply by $w\ge0$.

7. **Numerical spot check** (pure Python, script `scratch-C1/check_geometry.py`, run under `scripts/run_capped.py`): over $20000$ random triples $(x,b,\eta)\in(0,1)^3$ the four corner-to-corner distances agree with $\sqrt{1-2\eta c+\eta^2}$ to $1.1\cdot10^{-14}$, $0<c\le1$, and $\sqrt{1-2\eta c+\eta^2}\le1-\eta c+\eta^2/2$ in every sample.

8. **What is not used.** No homogeneity in $\eta$, no label of dimension other than a power of two, no property of $H$ beyond S47900 (i), (ii) and the spectral-point axioms. The class "every compatible planar system" in the Statement is the class the proof handles.

9. **Manuscript Lemma "Transport" and the "Use" paragraph.** With $L_x(b)=1-c$ the manuscript's cost $w\sqrt{1-2\eta(1-L_x(b))+\eta^2}$ is $wD_\eta$. If $H_{b,\eta}(Z)\le\eta[wc-\gamma n]$ then $H_x(Z)\le w-\eta\gamma n+\tfrac12\eta^2w$; with $w\le Cn$ and $\eta=\min(\tfrac12,\gamma/C)$ this is $\le w-\tfrac12\eta\gamma n$. The choice of $\eta$ depends only on $\gamma$ and $C$, not on the system or on $n$; this is the quantifier order needed later in S47906.

### Minor remarks

- The Statement allows $n_A=0$ or $n_B=0$ (one-dimensional legs); the proof covers it (wire of dimension $1$).
- The README says "the eight points are distinct" from $D_\eta>0$ alone; that only separates corresponding points. The full claim needs the norm argument of check 2. Cosmetic.
- For $x=b$ the bound reads $H_x(Z)\le H_{x,\eta}(Z)+w(1-\eta)$, which is sharp for the identity wires if $H_{x,\eta}(I)=\eta w$; consistent.

### Verdict

Verdict: Correct

# 03-referee-s47904

## Referee report on S47904 (triangle cap)

### Statement judged

S47904: let $H$ be a compatible planar system (S47900), $0<b<1$, $y_b=\sqrt{1-b^2}$, $\eta>0$. Registers of $n_A,n_B,\ell$ qubits at $P_1=\eta(b,y_b)$, $P_2=\eta(-b,y_b)$, $O=(0,0)$. Every stabilizer state $s$ on the $n_A+n_B+\ell$ qubits satisfies
$$H(s)\ \le\ \eta\,[\,b(n_A+n_B)+(1-b)\ell\,],$$
and the same with the outer registers at $-P_1,-P_2$.
Proof judged: Lemma "Three registers" (`lem:cap`) of `projector-paper.tex`.

### Taken as given

- S41567 (tripartite normal form): local Clifford unitaries $U_A,U_B,U_C$ bring $s$, up to a nonzero scalar and a reordering of qubits inside each register, to a tensor product of states $|00\rangle+|11\rangle$ shared by two registers, states $|000\rangle+|111\rangle$ with one qubit in each register, and single-qubit $|0\rangle$.
- S47900 (i), (ii); S41561 axioms; S0001 (stabilizer state).

### Checks

1. **Geometry.** $\|P_1-P_2\|=2\eta b$, $\|P_1\|=\|P_2\|=\eta$. The three points are distinct and not collinear ($b>0$, $y_b>0$), so $I=\{P_1,P_2,O\}$ has $W(I)=\tfrac12(2\eta b+\eta+\eta)=\eta(1+b)$. Opposite triangle: same three side lengths.

2. **Invariance.** $F_I$ is monotone under restriction (S41561), so it is invariant under invertible local maps (apply the map and its inverse). A nonzero scalar is an invertible local map at any one site. A permutation of the qubits inside a register and a Clifford unitary on a register are invertible local maps. So $H(s)=H(s')$ with $s'$ the normal form of S41567.

3. **Additivity.** $s'$ is a party-by-party tensor product on $I$ of factors each of which is a tensor on $I$ (one-dimensional at the sites where it has no qubit). $F_I$ is multiplicative, so $H_I(s')=\sum_{\text{factors}}H_I(\text{factor})$.

4. **Values of the factors, from S47900 (ii) with binary labels only.**
   - EPR pair on $\{P_1,P_2\}$: $J=\{P_1,P_2\}$, $H_I=W(J)=2\eta b$. Charge: two outer qubits, $2\cdot\eta b$. Equal.
   - EPR pair on $\{P_i,O\}$: $H_I=\eta$. Charge: $\eta b+\eta(1-b)=\eta$. Equal.
   - GHZ triple: $J=I$, $H_I=W(I)=\eta(1+b)$. Charge: $2\eta b+\eta(1-b)=\eta(1+b)$. Equal.
   - $|0\rangle$ at one site: a nonzero product vector; it restricts to the scalar tensor $1$ and conversely, so $F_I=1$, $H_I=0$. Charge $\eta b$ or $\eta(1-b)$, both $\ge0$ because $0<b<1$.
   S41567 guarantees that every EPR pair is shared by two different registers and every GHZ state has one qubit in each register, so no other factor type occurs.

5. **Sum.** Each qubit lies in exactly one factor (the Cliffords and the reordering preserve the number of qubits in each register). So $H(s)=\sum_{\text{EPR, GHZ}}(\text{charge})\le\sum_{\text{all qubits}}(\text{charge})=\eta[b(n_A+n_B)+(1-b)\ell]$.

6. **Degenerate cases.** Empty registers ($n_A$, $n_B$ or $\ell$ equal to $0$) are one-dimensional legs and are covered; then some factor types simply do not occur. $\eta$ is any positive real; nothing in the argument needs $\eta<1$. The condition $0<b<1$ is used for non-negativity of both charges and for non-collinearity.

7. **Binary versus general labels.** Only binary labels on $J$ with $|J|\in\{2,3\}$ are used, which is exactly S47900 (ii). The manuscript's stronger label axiom is not needed.

8. **Sharpness (consistency test).** Steps 2 to 4 are equalities, so in every compatible planar system a stabilizer state whose normal form has $e_{12},e_{1O},e_{2O}$ EPR pairs and $g$ GHZ states has value exactly $\eta[2b\,e_{12}+e_{1O}+e_{2O}+(1+b)g]$, and the cap is attained exactly when there are no local qubits. Small cases by hand: $n_A=n_B=1,\ell=0$, EPR pair: $2\eta b=\eta[b\cdot2]$; $n_A=n_B=\ell=1$, GHZ: $\eta(1+b)=\eta[2b+(1-b)]$; $n_A=\ell=1,n_B=0$, EPR pair to $O$: $\eta=\eta[b+(1-b)]$. No inconsistency (an inequality in the wrong direction would have shown here).

### Minor remarks

- The manuscript states the lemma for "the triangle $\eta ABO$ of parameter $b$" while $A,B$ were defined with the letter $x$; the card's explicit coordinates remove the ambiguity.
- The bound also holds for nonzero scalar multiples of stabilizer states (check 2), which is the form in which S47905 (a) supplies the terms; and trivially for $0$ ($H=-\infty$).
- The manuscript cites "Sections III and VI" of Bravyi-Fattal-Gottesman, consistent with the History of S41567.

### Verdict

Verdict: Correct

# 03-referee-s47905

## Referee report on S47905 (randomized reconstruction)

### Statement judged

S47905 as on the card: $k\ge1$, $D\le\mathbb F_2^k$ of dimension $r$ with $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, $\ell=2k-r+1$, $J=2k+1$, $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. There is a character $\sigma$ of $D$, depending only on $D$, such that for every $R\ge1$, $\epsilon\ge0$ and $f$ in the span of $R$ stabilizer states with $\|f-c_k\|_2\le\epsilon$ there are $\widehat U,\widehat U'$ with (a) each of $\widehat U$, $\overline{\widehat U'}$ a sum of at most $JR$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes L)s$, $s$ a scalar multiple of a stabilizer state on registers $k,k,\ell$; (b) $X=2^r\widehat U(\widehat U')^\dagger-\sum_{d\ne0}\sigma(d)S_d$ has $\|X-I\|_F^2\le3\cdot2^{2k+r}(2\beta+\beta^2)$, $\beta=4J^2\epsilon^2$.
Proof judged: `projector-paper.tex`, Sections 3.1 and 3.2 (`sec:sector`, `sec:reconstruct`).

### Taken as given

S0001 (stabilizer states; the Clifford orbit of $|0^n\rangle$). Standard facts about stabilizer states that I re-derived or accept as textbook: Clifford unitaries, appending $|0\rangle$, and contracting a subset of qubits against a stabilizer bra send a stabilizer state to a scalar multiple of a stabilizer state or to $0$; the complex conjugate (in the computational basis) of a stabilizer state is a stabilizer state.

### Checks

Notation. Two-register basis vectors $|p,q\rangle$, $p,q\in\mathbb F_2^k$; labels $a=(x,y)\in\mathbb F_2^{2k}$; $M=2^{2k-r}$; $*$ is the coordinatewise product.

**1. Bell basis and swap eigenvalues.** $B_a=2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle$. For $x\ne x'$ the supports $\{(b,b+x)\}$ are disjoint; for equal $x$, $\langle B_{x,y},B_{x,y'}\rangle=2^{-k}\sum_b(-1)^{b\cdot(y+y')}=\delta_{yy'}$. So $\{B_a\}$ is a real orthonormal basis ($2^{2k}$ vectors). $S_d|p,q\rangle=|p+d*(p+q),\,q+d*(p+q)\rangle$, so $S_d|b,b+x\rangle=|b+d*x,(b+d*x)+x\rangle$ and with $b'=b+d*x$: $S_dB_a=(-1)^{(d*x)\cdot y}B_a=(-1)^{d\cdot(x*y)}B_a$. Confirmed.

**2. Sector identity.** $d\mapsto(-1)^{d\cdot(x*y)}$ is a character $\chi_a$ of $D$. The sets $\mathcal S_\tau=\{a:\chi_a=\tau\}$, $\tau\in\widehat D$, partition the $2^{2k}$ labels into $2^r$ classes. Each is nonempty: for $x=1^k$, $\chi_a(d)=(-1)^{d\cdot y}$ and every linear functional on $D$ is $d\mapsto d\cdot y$ for some $y$. Hence the smallest class $\mathcal S=\mathcal S_\sigma$ has $1\le|\mathcal S|\le M$ (fix a tie-break; then $\sigma$ depends only on $D$). With $U=\sum_{a\in\mathcal S}B_a\langle a|$: $U^{\mathsf T}U=U^\dagger U=\Pi$ (projector on the labels of $\mathcal S$), $UU^{\mathsf T}=\sum_{a\in\mathcal S}B_aB_a^{\mathsf T}$, and on $B_a$ the operator $2^{-r}\sum_{d\in D}\sigma(d)S_d$ acts by $2^{-r}\sum_d\sigma(d)\chi_a(d)=\mathbf 1[\chi_a=\sigma]$. So $2^rUU^{\mathsf T}=\sum_{d\in D}\sigma(d)S_d$ and, since $S_0=I$, $\sigma(0)=1$: $I=2^rUU^{\mathsf T}-\sum_{d\ne0}\sigma(d)S_d$. Confirmed.

**3. Size of every sector.** $|\mathcal S_\tau|=\operatorname{tr}\bigl(2^{-r}\sum_d\tau(d)S_d\bigr)\le2^{-r}\sum_d\operatorname{tr}S_d$ and $\operatorname{tr}S_d=\#\{(p,q):p_i=q_i\ \forall i\in\operatorname{supp}d\}=2^{2k-|d|}$. So $|\mathcal S_\tau|\le M\bigl(1+\sum_{d\ne0}2^{-|d|}\bigr)\le2M$, using exactly the card's hypothesis on $D$. Confirmed.

Script `scratch-C1/check_sector.py` (explicit matrices): orthonormality, the eigenvalues, the identity (max entry error $\le4.4\cdot10^{-16}$), $\operatorname{tr}S_d$, and the sector sizes, for $(k,D)$ = $(1,\{0,1\})$: sizes $[1,3]$, $M=2$; $(2,\langle11\rangle)$: $[6,10]$, $M=8$; $(2,\langle01\rangle)$: $[4,12]$; $(3,\langle111\rangle)$: $[28,36]$, $M=32$; $(3,\langle011,101\rangle)$: $[12,12,12,28]$, $M=16$; $(3,\langle111,011\rangle)$: $[6,10,18,30]$; $(4,\langle1111,0011\rangle)$: $[36,60,60,100]$, $M=64$. In all cases $1\le\min\le M$ and $\max\le2M$.

**4. Label compression.** For a uniform linear $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$ and $a\ne a'$, $\Pr[h(a)=h(a')]=\Pr[h(a+a')=0]=2^{-\ell}$. So a fixed $a\in\mathcal S$ is not isolated inside $\mathcal S$ with probability $\le(|\mathcal S|-1)2^{-\ell}<M2^{-\ell}=\tfrac12$, and for $J$ independent maps $\Pr[\text{some }a\in\mathcal S\text{ never isolated}]\le|\mathcal S|2^{-J}\le2^{2k-r-(2k+1)}=2^{-r-1}\le\tfrac12$. So the isolation event $\mathcal G$ has probability $\ge\tfrac12$. On $\mathcal G$ assign to each $a\in\mathcal S$ the first $j=j(a)$ isolating it and set $L_j|h_j(a)\rangle=|a\rangle$ for the $a$ assigned to $j$, $L_j=0$ on the other basis vectors. This is well defined (labels assigned to the same $j$ have different buckets) and is a real partial isometry $(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$. In index notation, with $V_j=\sum_{a\in\mathcal S}B_a\otimes|h_j(a)\rangle$,
$$(\mathrm{id}\otimes L_j)V_j=\sum_{a\in\mathcal S}B_a\otimes L_j|h_j(a)\rangle=\sum_{a:\,j(a)=j}B_a\otimes|a\rangle ,$$
because if $h_j(a)=h_j(a'')$ with $a\in\mathcal S$ and $a''$ assigned to $j$ then $a=a''$ by isolation. Summing over $j$ gives $\sum_{a\in\mathcal S}B_a\otimes|a\rangle=U$. Confirmed.

**5. Preparation, coefficient $2^{(r-3k)/2}$.** $c_k=2^{-3k/2}\sum_{x,y,z}(-1)^{z\cdot(x*y)}|x,y,z\rangle$ (registers grouped by type). $|D,\sigma\rangle=2^{-r/2}\sum_{d\in D}\sigma(d)|d\rangle$ is a unit stabilizer state (uniform superposition on a linear subspace with a linear sign $\sigma(d)=(-1)^{v\cdot d}$) and is real. Then
$$(\mathrm{id}\otimes\mathrm{id}\otimes\langle D,\sigma|)c_k=2^{-(3k+r)/2}\sum_{x,y}\Bigl[\sum_{d\in D}\sigma(d)(-1)^{d\cdot(x*y)}\Bigr]|x,y\rangle=2^{(r-3k)/2}\sum_{a\in\mathcal S}|a\rangle .$$
The Clifford isometry $|a\rangle\mapsto|a\rangle|h_j(a)\rangle$ ($\ell$ ancillas, CNOTs, $h_j$ linear) and the Clifford unitary $|x,y\rangle\mapsto B_{(x,y)}$ on the first two registers (Hadamards on $y$: $|x\rangle2^{-k/2}\sum_b(-1)^{b\cdot y}|b\rangle$; CNOTs: $|x+b\rangle|b\rangle$; exchange: $|b\rangle|b+x\rangle$) give $M_jc_k=2^{(r-3k)/2}V_j$. $M_j$ is (isometry)$\circ$(contraction against a unit bra), so $\|M_j\|\le1$, and each factor sends stabilizer states to scalar multiples of stabilizer states or $0$. Output registers: $k,k,\ell$ qubits. Hence $U=\sum_j(\mathrm{id}\otimes L_j)\,2^{(3k-r)/2}M_jc_k$. Confirmed; `check_sector.py` checks the coefficient ("prep err" $\le2.2\cdot10^{-16}$).

**6. The twirl.** $C=CCZ^{\otimes k}$ is diagonal with sign $(-1)^{g(v)}$, $g(x,y,z)=\sum_ix_iy_iz_i$, and $C^2=1$. $T_b=CX^bC$ has $(T_bv)(i)=(-1)^{g(i)+g(i+b)}v(i+b)$, and $g(i)+g(i+b)$ is a polynomial of degree $\le2$ in $i$, so $T_b=(\text{product of }CZ,Z,\pm1)\cdot X^b$ is Clifford. $T_bc_k=CX^b|{+}\rangle^{\otimes3k}=c_k$. The vectors $Z^ec_k=CZ^e|{+}\rangle^{\otimes3k}$ form an orthonormal basis and $T_bZ^ec_k=CX^bZ^e|{+}\rangle^{\otimes3k}=(-1)^{b\cdot e}Z^ec_k$. Script: no failure among all $64$ pairs $(b,e)$ at $k=1$ and all $4096$ at $k=2$.

**7. Maps applied to the approximant.** $f=\sum_{i\le R}\gamma_is_i$. $\widehat V_j=2^{(3k-r)/2}M_jT_bf$ is a sum of at most $R$ scalar multiples of stabilizer states on registers $k,k,\ell$ ($T_b$ Clifford, then item 5). The decoders $L_j$ act on the third register only and are not required to preserve anything. So $\widehat U=\sum_j(\mathrm{id}\otimes\mathrm{id}\otimes L_j)\widehat V_j$ is a sum of at most $JR$ terms of the form required in (a), for every realization of $(b,h)$.

**8. The error for one basis vector.** Write $e=(e_1,e_2,e_3)$. The same computation as in item 5 gives
$$2^{(3k-r)/2}(\mathrm{id}\otimes\mathrm{id}\otimes\langle D,\sigma|)Z^ec_k=\sum_{a=(x,y)\in\mathcal S_e}(-1)^{e_1\cdot x+e_2\cdot y}|a\rangle,\qquad\mathcal S_e=\mathcal S_{\sigma\cdot(-1)^{e_3\cdot(\cdot)}},$$
a full sector with signs, $|\mathcal S_e|\le2M$ by item 3. Its decoded matrix $A_{j,e}$ has column $a$ equal to $\sum_{a'\in\mathcal S_e,\ h_j(a')=h_j(a)}\pm B_{a'}$ if $a$ is assigned to $j$, and $0$ otherwise (in particular for $a\notin\mathcal S$). Labels assigned to the same $j$ have different buckets, so different nonzero columns are sums over disjoint sets of orthonormal $B_{a'}$: they are orthogonal, and $A_{j,e}^\dagger A_{j,e}$ is diagonal with entries $N_{j,e}(a)\mathbf 1[j(a)=j]$, $N_{j,e}(a)=|\{a'\in\mathcal S_e:h_j(a')=h_j(a)\}|$. This holds whether or not $\mathcal S_e=\mathcal S$. Script `check_reconstruct_a.py` (all $e$, all $j$, $k=1,2$): off-diagonal entries $0$, diagonal equal to the bucket counts to $10^{-15}$, buckets of size up to $3$ occur.

**9. Bucket size before and after conditioning.** For fixed $a\in\mathcal S$ and unconditioned uniform $h_j$: $\mathbb EN_{j,e}(a)\le\mathbf 1[a\in\mathcal S_e]+|\mathcal S_e|2^{-\ell}\le1+2M2^{-\ell}=2$. For a nonnegative variable, $\mathbb E[N\mid\mathcal G]\le\mathbb E[N]/\Pr[\mathcal G]\le2\,\mathbb E[N]$. Hence $\mathbb E[A_{j,e}^\dagger A_{j,e}\mid\mathcal G]\preceq4\Pi$ (the assignment depends on the hashes, but $\mathbf 1[j(a)=j]\le1$). Confirmed.

**10. Operator Cauchy-Schwarz.** $A_e=\sum_{j=1}^JA_{j,e}$ and for every vector $v$, $\|\sum_jA_{j,e}v\|^2\le J\sum_j\|A_{j,e}v\|^2$, i.e. $A_e^\dagger A_e\preceq J\sum_jA_{j,e}^\dagger A_{j,e}$. So $\mathbb E[A_e^\dagger A_e\mid\mathcal G]\preceq J\cdot J\cdot4\Pi=4J^2\Pi$. Confirmed (and loose: each column of $A_e$ is nonzero in one $j$ only).

**11. Cross terms.** Expand $f-c_k=\sum_{e\in\mathbb F_2^{3k}}\alpha_eZ^ec_k$ (complex $\alpha_e$, $\sum_e|\alpha_e|^2=\|f-c_k\|^2\le\epsilon^2$; the term $e=0$ is allowed, with $A_0=U$). By item 6, $T_bf=c_k+\sum_e\alpha_e(-1)^{b\cdot e}Z^ec_k$, and since on $\mathcal G$ the ideal input decodes to $U$ exactly (item 4, 5), linearity gives $E=\widehat U-U=\sum_e\alpha_e(-1)^{b\cdot e}A_e$. The $A_e$ depend only on the hashes; $b$ is uniform on $\mathbb F_2^{3k}$ and independent of the hashes (conditioning on $\mathcal G$ involves the hashes only). So
$$\mathbb E[E^\dagger E]=\sum_{e,e'}\overline{\alpha_e}\alpha_{e'}\,\mathbb E_b[(-1)^{b\cdot(e+e')}]\,\mathbb E[A_e^\dagger A_{e'}\mid\mathcal G]=\sum_e|\alpha_e|^2\,\mathbb E[A_e^\dagger A_e\mid\mathcal G]\preceq4J^2\epsilon^2\,\Pi=\beta\Pi .$$
Confirmed. `check_reconstruct_a.py`: for fixed hashes and a random complex perturbation, the exact average over all $2^{3k}$ values of $b$ of $E^\dagger E$ equals $\sum_e|\alpha_e|^2A_e^\dagger A_e$ to $10^{-16}$ ($k=1,2$), the expansion $E=\sum_e\alpha_e(-1)^{b\cdot e}A_e$ holds entrywise to $4\cdot10^{-16}$, the ideal input decodes exactly, and the columns of $E$ outside $\mathcal S$ vanish.

**12. The two trace estimates; where independence enters; $\dagger$ versus $\mathsf T$.** Let $(b,h)$, $(b',h')$ be independent, each as above, $\widehat U=U+E$, $\widehat U'=U+E'$, $B=\mathbb E[E^\dagger E]=\mathbb E[E'^\dagger E']$, $0\preceq B\preceq\beta\Pi$. Since $U$ is real, $UU^{\mathsf T}=UU^\dagger$ and by item 2
$$X-I=2^r\bigl(\widehat U\widehat U'^\dagger-UU^\dagger\bigr)=2^r\bigl(EU^\dagger+UE'^\dagger+EE'^\dagger\bigr).$$
- $\|EU^\dagger\|_F^2=\operatorname{tr}(UE^\dagger EU^\dagger)=\operatorname{tr}(E^\dagger E\,U^\dagger U)=\operatorname{tr}(E^\dagger E\,\Pi)$, expectation $\operatorname{tr}(B\Pi)\le\beta\operatorname{tr}\Pi=\beta|\mathcal S|\le\beta M$. No independence needed.
- $\|UE'^\dagger\|_F^2=\|E'U^\dagger\|_F^2$, same bound.
- $\|EE'^\dagger\|_F^2=\operatorname{tr}(E'E^\dagger EE'^\dagger)=\operatorname{tr}\bigl((E^\dagger E)(E'^\dagger E')\bigr)$. Here independence of the two copies is used: the expectation factors as $\operatorname{tr}(B\cdot B)$, and $\operatorname{tr}(B^2)=\operatorname{tr}(B^{1/2}BB^{1/2})\le\beta\operatorname{tr}(B\Pi)\le\beta^2M$.
Because the product is $\widehat U(\widehat U')^\dagger$ (conjugate transpose), both Gram matrices are of the form $E^\dagger E$ on the column labels, for complex $E,E'$; nothing requires $f$ or $E$ real. (With a plain transpose one would get $\operatorname{tr}(B\overline B)$ and the same bound, since $\Pi$ is real; so the estimate is robust, but the identity of item 2 and property (a) are stated for $\dagger$, consistently.)

**13. The constant.** $\|X-I\|_F^2\le3\cdot2^{2r}(\|EU^\dagger\|_F^2+\|UE'^\dagger\|_F^2+\|EE'^\dagger\|_F^2)$, so $\mathbb E\|X-I\|_F^2\le3\cdot2^{2r}(2\beta M+\beta^2M)=3\cdot2^{2k+r}(2\beta+\beta^2)$ because $2^{2r}M=2^{2k+r}$. The probability space is finite, so some pair of realizations in $\mathcal G\times\mathcal G$ attains at most the mean. This is (b).

**14. Property (a) for both factors.** For $\widehat U$: item 7. For $\widehat U'$: $\overline{\widehat U'}=\sum_j(\mathrm{id}\otimes\mathrm{id}\otimes\overline{L'_j})\,\overline{\widehat V'_j}$; $L'_j$ is a real $0/1$ matrix, and $\overline{\widehat V'_j}$ is a sum of at most $R$ scalar multiples of complex conjugates of stabilizer states, which are stabilizer states (the conjugate of a Clifford unitary is Clifford: $H$, $CNOT$ real, $\overline S=S^3$). The conjugate is the right object: $(\widehat U\widehat U'^\dagger)_{(p,q),(p',q')}=\sum_a\widehat U_{(p,q),a}\,\overline{\widehat U'_{(p',q'),a}}$, the contraction of $\widehat U$ with $\overline{\widehat U'}$ along the column register. (a) holds for every realization, in particular for the one chosen in item 13.

**15. Monte Carlo** (`check_reconstruct_b.py`, hashes conditioned on $\mathcal G$ by rejection, uniform $b$, complex perturbation of norm $\epsilon$). $k=1$, $D=\{0,1\}$: $\Pr[\mathcal G]\approx1.00$, conditional mean bucket $\le1.00$, $\max_e\lambda_{\max}\mathbb E[A_e^\dagger A_e\mid\mathcal G]=1.00\le36$. $k=2$, $D=\langle11\rangle$: $\Pr[\mathcal G]\approx0.99$, conditional mean bucket $\le1.39\le4$, $\max_e\lambda_{\max}=1.00\le100$. Means over independent pairs at $k=2$: $\epsilon=0.02$: $\mathbb E\|EU^\dagger\|^2=0.0019\le\beta M=0.32$, $\mathbb E\|EE'^\dagger\|^2=6.3\cdot10^{-7}\le0.0128$, $\mathbb E\|X-I\|^2=0.016\le7.83$; $\epsilon=0.2$: $0.21\le32$, $0.0067\le128$, $1.71\le2304$; $\epsilon=1$: $4.9\le800$, $4.1\le8\cdot10^4$, $62.6\le9.8\cdot10^5$. All claims hold with large slack at these sizes.

### Minor remarks

- The card's hypothesis $\sum_{d\ne0}2^{-|d|}\le1$ is the only property of $D$ used (item 3); the manuscript gets it from its inequality (eq:cczcode) and $\lambda<1$. The card's version is cleaner and suffices.
- Lemma "Sector identity" asserts $\|U\|_{\mathrm{op}}=1$; true ($U$ has orthonormal nonzero columns and $\mathcal S\ne\emptyset$) but never used.
- Lemma `lem:cov` is stated without saying that the expectation is conditional on isolation and that $E=\sum_e\alpha_e(-1)^{b\cdot e}A_e$ needs exact decoding of the ideal input, which holds only on $\mathcal G$; the proof does use it this way. Presentation only.
- The bound $\mathbb E[A_e^\dagger A_e]\preceq4J^2\Pi$ is very loose (items 10, 15); a factor $J$ at least could be saved since each column is produced by one decoder. Irrelevant for the Statement.
- The sentence in the card's Description that a single copy $\widehat U\widehat U^\dagger$ "would not give this" is about the method of proof ($\mathbb E\operatorname{tr}((E^\dagger E)^2)$ is not controlled by $B$ alone); it is not proved as an impossibility, and in the small Monte Carlo runs a reused copy is not visibly worse ($1.64$ against $1.71$ at $k=2$, $\epsilon=0.2$). Not part of the Statement.
- The Statement writes $c_k$ with its qubits ordered triple by triple, the proof with the three registers grouped by type; the two differ by a fixed qubit permutation, which preserves stabilizer states, spans and Euclidean distances, so $f$ can be permuted first. Not mentioned on the card.
- $r=0$ is allowed by the Statement and is covered ($\mathcal S$ is everything, $M=2^{2k}$, $\ell=2k+1$).
- "Scalar multiple of a stabilizer state" in (a) must be read as allowing the scalar $0$ (a projection can kill a term), or zero terms are dropped; "at most $JR$" covers both readings.

### Verdict

Verdict: Correct

# 03-referee-s47906

## Referee report on S47906 (CCZ rate 0.0582)

### Statement judged

S47906: assume a positive answer to S47901. Let $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$ and $\epsilon_k\ge0$ with $\epsilon_k=o(2^{-0.10175k}/k)$. Then $\liminf_{k\to\infty}\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$.
Proof judged: `projector-paper.tex`, Section 2 (`sec:plane`) and Section 3 including `sec:upper`.

### Taken as given

- S47901 (open; its positive answer is the hypothesis), with the supremum over the class of S47900.
- S47900, S41561, S0001, S0040 as definitions; S47903, S47904, S47905 exactly as their cards state them (I refereed these three separately; here they are black boxes).
- Not taken as given: the sum inequality $2^{H(\sum_jZ_j)/W(I)}\le\sum_j2^{H(Z_j)/W(I)}$, which is in the Description of S47900 and not in its Statement. I re-derive it in check 2.

### Checks

Throughout $x=0.6$, $y_x=0.8$, $W_x=2.8$, $n_A=n_B=k$, $w=4k$, $u=0.84$, $b=0.5$. Numbers are from `scratch-C1/check_geometry.py` (50-digit decimal arithmetic): $y_u=0.5425864$, $W_u=2.7651728$, $\lambda=4(1-y_u)/W_u=0.6616781<1$, $L_x(u)=1-xu-y_xy_u=0.0619309$, $L_x(b)=1-xb-y_xy_b=0.0071797$.

**1. Translation of $\chi_\delta$ (S0040).** $c_k$ is a unit vector. $\chi_{\epsilon}(c_k)\le R$ iff some set $S$ of $R$ stabilizer states has $\|P_Sc_k\|^2\ge1-\epsilon^2$; then $f=P_Sc_k\in\operatorname{span}S$ has $\|f-c_k\|^2=1-\|P_Sc_k\|^2\le\epsilon^2$. So with $R_k=\chi_{\epsilon_k}(c_k)$ there is $f_k$ in the span of $R_k$ stabilizer states with $\|f_k-c_k\|\le\epsilon_k$, which is the input format of S47905.

**2. Sum inequality from the axioms.** For tensors $Z_1,\dots,Z_m$ of one format on $I$, $\sum_jZ_j=(\bigotimes_{a\in I}\Sigma_a)\bigoplus_jZ_j$ with $\Sigma_a:\bigoplus_jV_a\to V_a$ the sum of the blocks. A spectral point is monotone and additive (S41561), so $F_I(\sum_jZ_j)\le\sum_jF_I(Z_j)$; with $H=W(I)\log_2F_I$ this is the displayed inequality, with the $W(I)$ of the set on which the tensors live. $F_I(\pm Z)=F_I(Z)$. Confirmed.

**3. Existence of the code.** $r=\lfloor0.2035k\rfloor$, $q=(1+2^{-\lambda})/2$. For a uniform linear $G:\mathbb F_2^r\to\mathbb F_2^k$ and $v\ne0$, $Gv$ is uniform, so $\mathbb E\,2^{-\lambda|Gv|}=q^k$ (checked by enumeration at $k=3,6$) and $\mathbb E\sum_{v\ne0}2^{-\lambda|Gv|}=(2^r-1)q^k$. Some $G$ has $\sum_{v\ne0}2^{-\lambda|Gv|}<2^rq^k=2^{r-k(1-\log_2(1+2^{-\lambda}))}$. My value: $1-\log_2(1+2^{-\lambda})=0.2932329$, so $2^rq^k\le2^{-0.0897k}<1$; a non-injective $G$ would contribute a term $1$, so $G$ is injective, $D=\operatorname{im}G$ has dimension $r$ and $\sum_{d\in D\setminus\{0\}}2^{-\lambda|d|}<2^rq^k$. Since $\lambda<1$, $\sum_{d\ne0}2^{-|d|}\le\sum_{d\ne0}2^{-\lambda|d|}<1$: the hypothesis of S47905 holds.

**4. First numerical inequality.** $q_1:=1-\log_2(1+2^{-\lambda})-4L_x(u)/W_u=0.29323292-0.08958700=0.20364593>0.2036$. (The card's Description quotes $0.203646$; agreed.) Consequently
$$\sum_{d\ne0}2^{-\lambda|d|}\le2^{r-0.2932329k}\le2^{0.2035k-(0.2036+4L_x(u)/W_u)k}=2^{-4kL_x(u)/W_u-0.0001k}.$$

**5. Norm side.** S47905 with $D$, $R=R_k$, $\epsilon=\epsilon_k$, $f=f_k$ gives $\widehat U,\widehat U'$ and $X_k=M_k-R_{0,k}$, $M_k=2^r\widehat U(\widehat U')^\dagger$, $R_{0,k}=\sum_{d\ne0}\sigma(d)S_d$, with $\|X_k-I\|_F^2/2^{2k}\le3\cdot2^r(2\beta+\beta^2)$, $\beta=4J^2\epsilon_k^2$. Now $2^r\beta=4\bigl(2^{r/2}(2k+1)\epsilon_k\bigr)^2$ and $2^{r/2}\le2^{0.10175k}$ ($0.2035/2=0.10175$ exactly), so $2^r\beta\to0$ by the hypothesis on $\epsilon_k$, and then $\beta\to0$, $2^r\beta^2\to0$. Hence $\|X_k-I\|_F/\|I\|_F\to0$, $\alpha_k\to0$, and S47901 at $x=0.6$, $n_A=n_B=k$ gives $\sup_HH_x(X_k)\ge4k-2.8\,h_2(\alpha_k)/(1-\alpha_k)=4k-o(1)$ for large $k$. The rows $(p,q)$ of $X_k$ are at $A,B$ and the columns at $A',B'$, the format of S47901.

**6. The swap sum at $\eta S_u$.** Let $H$ be any compatible planar system and $0<\eta<1$. As a tensor, $\langle p,q|S_d|p',q'\rangle$ is, coordinate by coordinate, the wires $A'_i\to A_i$, $B'_i\to B_i$ for $i\notin\operatorname{supp}d$ and $A'_i\to B_i$, $B'_i\to A_i$ for $i\in\operatorname{supp}d$. At $\eta S_u$: $\|A-A'\|=\|B-B'\|=2\eta$ and $\|B-A'\|=\|A-B'\|=2\eta y_u$ (script: $2.0$ and $1.0851728=2y_u$ at $\eta=1$). Each wire is a binary label on a pair $J\subset\eta S_u$, so by S47900 (ii) and multiplicativity of $F_{\eta S_u}$, $H_{u,\eta}(S_d)=\eta[4(k-|d|)+4y_u|d|]=\eta[4k-4(1-y_u)|d|]$. $W(\eta S_u)=\eta W_u$ (rectangle $2\eta u\times2\eta y_u$). Check 2 on $\eta S_u$:
$$2^{H_{u,\eta}(R_0)/(\eta W_u)}\le\sum_{d\ne0}2^{[4k-4(1-y_u)|d|]/W_u}=2^{4k/W_u}\sum_{d\ne0}2^{-\lambda|d|}\le2^{[4k-4kL_x(u)]/W_u-0.0001k},$$
so $H_{u,\eta}(R_0)\le\eta\,[4k(1-L_x(u))-0.0001\,W_uk]$ for every $H$, every $\eta\in(0,1)$, every $k$. ($\eta$ cancels in the exponent; no homogeneity is used.)

**7. The bound for $M$ at the triangles, $b=0.5$.** By S47905 (a), $\widehat U=\sum_{t\le JR}(\mathrm{id}\otimes\mathrm{id}\otimes L_t)s_t$. Put the two row registers at $\eta(b,y_b)$, $\eta(-b,y_b)$ (the first two points of $\eta S_b$) and the third register at $O$. S47904 with $n_A=n_B=k$, $\ell=2k-r+1$ (nonzero scalars do not change $H$; zero terms are dropped): $H(s_t)\le\eta[2bk+(1-b)(2k-r+1)]=\eta[2k-(1-b)(r-1)]$. $L_t$ is a local map at $O$: $H$ does not increase. Check 2 on the triangle, whose $W$ is $\eta(1+b)$ (script: $1.5$ at $\eta=1$): $H(\widehat U)\le\eta[2k-(1-b)(r-1)+(1+b)\log_2(JR)]$. The same for $\overline{\widehat U'}$ on the opposite triangle $-\eta(b,y_b)$, $-\eta(-b,y_b)$, $O$, by the last sentence of S47904 and the second half of S47905 (a). On the five points $\eta S_b\cup\{O\}$, S47900 (i) and multiplicativity give $H(\widehat U\otimes\overline{\widehat U'})=H(\widehat U)+H(\overline{\widehat U'})$, the two $2k$-qubit legs at $O$ being one factor. The functional $\sum_a\langle a|\otimes\langle a|$ at $O$ yields $\sum_a\widehat U_{(p,q),a}\overline{\widehat U'_{(p',q'),a}}=(\widehat U\widehat U'^\dagger)_{(p,q),(p',q')}$ with a one-dimensional factor at $O$, removed by (i). The scalar $2^r$ is irrelevant. Hence, for every $H$ and every $\eta\in(0,1)$,
$$H_{b,\eta}(M)\le\eta\,[4k-2(1-b)(r-1)+2(1+b)\log_2(JR)] .$$
The legs of $M$ sit at $\eta S_b$ in the order $A,B,A',B'$ of S47903. Confirmed.

**8. Second numerical inequality.** $q_2:=\bigl((1-b)\cdot0.2035-2L_x(b)\bigr)/(1+b)=(0.10175-0.01435935)/1.5=0.05826043>0.0582$ (card: $0.058260$; agreed).

**9. Transport to the target; order of quantifiers.** S47903 with $(x,b)\to(0.6,u)$ and $(0.6,0.5)$, $w=4k$, $c=1-L_x(\cdot)$:
- $H_x(R_0)\le H_{u,\eta}(R_0)+4k(1-\eta c_u+\tfrac12\eta^2)\le4k-\eta\gamma_2k+2k\eta^2$ with $\gamma_2=0.0001W_u=2.765\cdot10^{-4}$. Taking $\eta=\gamma_2/4$: $H_x(R_0)\le4k-\delta_2k$, $\delta_2=\gamma_2^2/8=9.56\cdot10^{-9}$.
- $H_x(M)\le4k+\eta\,\mathcal B_k+2k\eta^2$ with $\mathcal B_k=4kL_x(b)-2(1-b)(r-1)+2(1+b)\log_2(JR)$. If $\log_2R\le0.0582k$, then with $r-1\ge0.2035k-2$ and $J=2k+1$: $\mathcal B_k\le-3k(q_2-0.0582)+2+3\log_2(2k+1)=-1.813\cdot10^{-4}k+2+3\log_2(2k+1)$, which is $\le-\gamma_1k$ for any fixed $\gamma_1<1.813\cdot10^{-4}$ and all $k\ge k_0(\gamma_1)$. Taking $\eta=\gamma_1/4$: $H_x(M)\le4k-\delta_1k$, $\delta_1=\gamma_1^2/8$ (up to $4.1\cdot10^{-9}$).
In both lines the bound before transport holds for every system and every $\eta\in(0,1)$, with $k_0$ independent of both; $\eta$ is then chosen as a constant depending only on $\gamma$. The tensors $M_k,R_{0,k}$ were fixed (check 5) before any system is considered, and property (a) is a structural property of the realization. So the bounds on $H_x(M_k)$, $H_x(R_{0,k})$ are uniform over all compatible planar systems. This is the order of quantifiers the supremum in S47901 requires.

**10. Sum inequality at the target.** Check 2 on $S_x$ ($W_x=2.8$) for $X_k=M_k-R_{0,k}$: $2^{H_x(X_k)/2.8}\le2\cdot2^{(4k-\delta k)/2.8}$ with $\delta=\min(\delta_1,\delta_2)>0$, i.e. $\sup_HH_x(X_k)\le4k-\delta k+2.8$.

**11. The liminf for an arbitrary sequence.** Suppose the conclusion fails. Then there is an infinite set $K$ of $k$ with $\log_2R_k\le0.0582k$. For $k\in K$, checks 5 and 10 give $4k-o(1)\le\sup_HH_x(X_k)\le4k-\delta k+2.8$, false for large $k$. So in fact $\log_2\chi_{\epsilon_k}(c_k)>0.0582k$ for all sufficiently large $k$ (how large depends on the sequence $\epsilon_k$ only through check 5), which implies the liminf statement. Only $\epsilon_k=o(2^{-0.10175k}/k)$ and $\epsilon_k\ge0$ were used; S47901 is a pointwise inequality, so applying it along a subsequence is legitimate.

**12. Binary labels suffice; class of systems.** Every value computed above is of a product of binary labels on two or three points (wires in checks 6 and in S47903, EPR and GHZ in S47904). No label of another dimension occurs, so every upper bound holds for every system of S47900, which is the class of the supremum in S47901. The cards S47903, S47904, S47905 are used within their hypotheses: $0<\eta<1$, $0<b<1$, four legs of $k,k,k,k$ qubits, registers $k,k,\ell$, $\sum_{d\ne0}2^{-|d|}\le1$.

### Minor remarks

- The sum inequality is cited from the Description of S47900, not from a sealed Statement; it is a two-line consequence of S41561 (check 2). It would be cleaner as part of a carded statement.
- S47904 is stated for stabilizer states and is applied to nonzero scalar multiples; harmless (scalar invariance from S41561), but the mismatch with the wording of S47905 (a) is worth a word in the Description.
- The constants are extremely small: $\mathcal B_k<0$ needs $k\gtrsim3.3\cdot10^5$, and $\delta k>2.8$ needs $k\gtrsim7\cdot10^8$. The Statement is asymptotic, so this is not an error, but no finite-$k$ bound of practical size follows.
- The proof gives slightly more than stated: $\log_2\chi_{\epsilon_k}(c_k)>0.0582k$ for all large $k$, and any rate below $q_2=0.058260$.
- Only $x=0.6$ of S47901 is used, and only a loss $o(k)$; the full strength (all $x$, unequal bundles, $o(1)$) is not needed here.
- Notation in the manuscript: $M$ is both $2^{2k-r}$ (Section 3.2) and $2^r\widehat U(\widehat U')^\dagger$ (Section 3.3); $R$ is both the rank and the correction in Section 2; $b$ is a bit string, a label value and a rectangle parameter. Lemma "Transport" is stated with $O(\eta^2)$; the explicit form of S47903 is what makes the choice of $\eta$ checkable.
- The manuscript's Lemma "Three registers" refers to "the triangle $\eta ABO$ of parameter $b$" although $A,B$ were defined with $x$.

### Verdict

Verdict: Correct

# 04-referee-s47902

## Referee report: S47902 (reduction S47901 implies S47823)

Referee C2, fresh context, 2026-12-13. Proof judged: `README.md`, Section 3 only.

### Statement judged

"If the answer to S47901 is positive, then the answer to S47823 is positive."

### Taken as given

- The Statements of S47900 (compatible planar system), S47901 (the open question, in its positive form), S47823 (the open question to be concluded) and S41561 (spectral point), exactly as on the cards. Neither S47901 nor S47823 is judged.

### Checks

1. **Parameters.** S47901 at $x=3/5$: $y_x=4/5$, $A=(3/5,4/5)$, $B=(-3/5,4/5)$, $A'=-A$, $B'=-B$. These are the sites of S47823. With $n_A=n_B=k$ the tensor $I_{k,k}$ is the identity of size $2^{2k}$ with row registers of $k$ qubits at $A,B$ and column registers of $k$ qubits at $A',B'$; this is $Y_k=I_{2^{2k}}$ of S47823 ("row registers at $A,B$ and column registers at $A',B'$, each of dimension $2^k$"). Format and placement agree. $w=2(n_A+n_B)=4k$, $\|I_{k,k}\|_F=2^k$, $W_x=2(3/5+4/5)=14/5$. All recomputed; they agree with the README.

2. **The error parameter.** The hypothesis of S47823 is $\|X_k-Y_k\|_F=o(2^k)$, so $\tau_k:=\|X_k-Y_k\|_F/2^k\to0$ and $\alpha_k=\log_2(1+3\tau_k)\to0$, with $\alpha_k\ge0$. There is $k_0$ with $\alpha_k<1$ for $k\ge k_0$ (namely $\tau_k<1/3$). For those $k$ S47901 applies to $X=X_k$ (S47901 quantifies over every complex tensor of the format; no further hypothesis) and gives
$$4k-\sup_HH(X_k)\le\frac{(14/5)\,h_2(\alpha_k)}{1-\alpha_k}\longrightarrow0 ,$$
since $h_2$ is continuous at $0$ with $h_2(0)=0$ (the case $X_k=Y_k$, $\alpha_k=0$, is covered: the right side is $0$). The finitely many $k<k_0$ do not matter for an $o(k)$ statement. So $\sup_HH(X_k)\ge4k-o(1)$, the supremum over compatible planar systems.

3. **Direction of the two classes.** S47823 takes the supremum over five-site systems; S47901 over compatible planar systems. To pass from a lower bound on the second supremum to a lower bound on the first one needs: every compatible planar system $H$ yields a five-site system $H'$ with $H'(X_k)=H(X_k)$. This is the direction the README uses ("the supremum in S47823 is over a class that contains these restrictions"). Correct direction.

4. **The restriction is a five-site system.** Let $P=\{A,B,A',B',O\}$ and restrict $I\mapsto F_I$ to subsets $I\subseteq P$, $|I|\ge2$. I check each requirement of S47823:
   - *"$F_I$ is a complex spectral point of S41561"*: S47900 gives a spectral point of S41561 on the party set $I$ for every finite planar $I$ with at least two points; tensors in S41561 are complex. Satisfied.
   - *"raw value $H=W(I)\log_2F_I$, $W$ the convex-hull semiperimeter (segment length for a pair)"*: the same $W$ as S47900. The only degenerate hulls inside $P$ with more than two points are the collinear triples $\{A,O,A'\}$ and $\{B,O,B'\}$; both conventions give the length $2$ (S47900 says "a segment has $W$ equal to its length", S47823 says semiperimeter, and the degenerate perimeter is twice the length). No discrepancy.
   - *"compatibility under adjoining trivial sites"*: S47900 (i) for $I\subseteq I'\subseteq P$.
   - *"raw value $W(J)$ for a common binary label shared on any subset $J$ with at least two sites"*: S47900 (ii) for $J\subseteq I\subseteq P$ (with $I=J$, or with trivial factors on $I\setminus J$; both readings of S47823 are covered).
   S47823 lists no other requirement. So the restriction is admissible.

5. **Same value.** $H(X_k)$ in S47901 is "the value of $X$ with its legs at $A,B,A',B'$", i.e. $H_I(X_k)$ for any finite $I\supseteq\{A,B,A',B'\}$, well defined by (i). In S47823 it is $H_I$ for $I=\{A,B,A',B'\}$ or $I=P$ with a trivial factor at $O$; these agree by compatibility, and equal the planar system's value because the restriction uses the same $F_I$.

6. **Conclusion.** $\sup_{\text{five-site}}H(X_k)\ge\sup_{\text{planar}}H(X_k)\ge4k-o(1)\ge4k-o(k)$. This is the positive answer to S47823.

**Attack attempted.** I tried to make the classes fail to nest: (a) a requirement of S47823 not implied by S47900 (none found, item 4); (b) the label condition of S47900 being weaker than that of S47823 (it is the same: binary labels only, on both cards); (c) a sequence with $\alpha_k\ge1$ infinitely often (excluded by $\tau_k\to0$); (d) $X_k=0$ for some $k$ (then $\tau_k=1$, $\alpha_k=2$, only finitely often). No failure.

### Minor remarks

- The README writes "$\alpha_k<1$ for large $k$ and S47901 gives ..." and then "$4k-o(1)$"; strictly the bound holds for $k\ge k_0$ only. Harmless for the $o(k)$ conclusion.
- The reduction uses S47901 only at $x=3/5$, $n_A=n_B$; it would be worth saying so on the card (the Description does).
- S47902 lists S41561 and S47900 in `uses`; both are definitions and are used as stated.

### Verdict

Verdict: Correct

# 04-referee-s47903

## Referee report: S47903 (transport between rectangles)

Referee C2, fresh context, 2026-12-13. Proof judged: `README.md`, Section 4, and Lemma "Transport" of `projector-paper.tex`.

### Statement judged

For $0<t<1$, $y_t=\sqrt{1-t^2}$, $S_t=\{(t,y_t),(-t,y_t),(-t,-y_t),(t,-y_t)\}$ in this order. For a compatible planar system $H$ (S47900), $0<x,b<1$, $0<\eta<1$ and a tensor $Z$ with four legs of $n_A,n_B,n_A,n_B$ qubits, with $w=2(n_A+n_B)$, $c=xb+y_xy_b$:
$$H_x(Z)\le H_{b,\eta}(Z)+w\sqrt{1-2\eta c+\eta^2}\le H_{b,\eta}(Z)+w\bigl(1-\eta c+\tfrac12\eta^2\bigr).$$

### Taken as given

- S47900, Statement: (i) adjoining one-dimensional factors preserves $H$; (ii) a common binary label on $J\subseteq I$ has $H_I=W(J)$; each $F_I$ is a spectral point of S41561.
- S41561, Statement: a spectral point is monotone under restriction (local linear maps $\bigotimes_aL_a$) and multiplicative under the party-by-party tensor product.

### Checks

1. **The four distances.** The $i$-th point of $S_x$ is $p^{(i)}_x=(\pm x,\pm y_x)$ and the $i$-th point of $S_b$ is $p^{(i)}_b=(\pm b,\pm y_b)$ with the *same* pair of signs, because both lists are in the order $(+,+),(-,+),(-,-),(+,-)$. Hence $\langle p^{(i)}_x,p^{(i)}_b\rangle=xb+y_xy_b=c$ for all four $i$, both are unit vectors, and
$$\|p^{(i)}_x-\eta p^{(i)}_b\|^2=1-2\eta c+\eta^2 .$$
The last block of `scratch-C2/check_constants.py` confirms that the four distances agree with $\sqrt{1-2\eta c+\eta^2}$ to $10^{-12}$ on a grid of $(x,b,\eta)$, see below.

2. **Distinct sites.** Needed so that the eight points are eight parties and each leg of $Z$ meets only the end of its own wire. The four points of $S_x$ are distinct since $x,y_x\ne0$; the same for $\eta S_b$; a point of $S_x$ has norm $1$ and a point of $\eta S_b$ has norm $\eta<1$. The README derives distinctness from $D_\eta>0$, which by itself only separates corresponding points; the norm argument gives all pairs. (Minor.)

3. **Value of the wires (which axiom).** Let $I$ be the eight points. A wire of $q$ qubits between $\eta p^{(i)}_b$ and $p^{(i)}_x$ is the $q$-fold tensor product, inside the two factors, of the binary label on $J=\{\eta p^{(i)}_b,p^{(i)}_x\}$ with one-dimensional factors on $I\setminus J$. By S47900 (ii) each copy has $H_I=W(J)=D_\eta$ (a pair has $W$ equal to its distance); by multiplicativity of $F_I$ (S41561) $H_I$ is additive, so the wire has value $qD_\eta$ and $V$, the product of the four wires, has $H_I(V)=(n_A+n_B+n_A+n_B)D_\eta=wD_\eta$. Only binary labels are used, so the binary form of (ii) in S47900 suffices. A wire of $0$ qubits is the scalar $1$, value $0$.

4. **Product.** $Z$ placed at $\eta S_b$ with one-dimensional factors at $S_x$ has $H_I=H_{b,\eta}(Z)$ by (i). Multiplicativity gives $H_I(Z\otimes V)=H_{b,\eta}(Z)+wD_\eta$ (also when $Z=0$, both sides $-\infty$).

5. **Contraction.** At the party $\eta p^{(i)}_b$ the factor of $Z\otimes V$ is $V_{\text{leg}}\otimes V_{\text{wire end}}$, both $(\mathbb C^2)^{\otimes q}$. The map $\sum_a\langle a|\otimes\langle a|$ is a linear map from this factor to $\mathbb C$; applying one such map at each of the four inner parties and the identity at the outer ones is a restriction in the sense of S41561, so $F_I$, hence $H_I$ (as $W(I)>0$), does not increase. Computation: $\sum_a(\langle a|\otimes\langle a|)\bigl(\sum_iZ_i|i\rangle\otimes\sum_c|c\rangle|c\rangle_{p_x}\bigr)=\sum_iZ_i|i\rangle_{p_x}$. The functional is bilinear, so no conjugation or transpose appears: the result is exactly $Z$ with its $i$-th leg at $p^{(i)}_x$ and one-dimensional factors at $\eta S_b$.

6. **Removing trivial sites.** By (i), $H_I$ of the result equals $H_{S_x}(Z)=H_x(Z)$. Hence $H_x(Z)\le H_{b,\eta}(Z)+wD_\eta$.

7. **Second inequality.** $1-2\eta c+\eta^2=D_\eta^2\ge0$, so with $t=-2\eta c+\eta^2\ge-1$, $\sqrt{1+t}\le1+t/2$ (square both sides: $1+t\le1+t+t^2/4$, and $1+t/2\ge\tfrac12>0$). With $w\ge0$ the second inequality follows.

8. **Edge cases tried as counterexamples.** $x=b$ ($c=1$, $D_\eta=1-\eta$: radial wires, fine); $n_A=0$ or $n_B=0$ (two legs are one-dimensional, their wires are scalars); $Z=0$; $Z$ a product vector ($H=0$ on both sides, inequality $0\le wD_\eta$). No scaling of the plane is used: both placements are evaluated by the same system, as S47900 allows because one system covers every finite planar set.

9. **Manuscript's Lemma "Transport".** The lemma is the asymptotic consequence: with hypothesis $H_{b,\eta}(Z)\le\eta[wc-\gamma n]$, the card gives $H_x(Z)\le w-\eta\gamma n+\tfrac12\eta^2w$. I recomputed: at $\eta=\min(\tfrac12,\gamma n/w)$ the deficit is $\gamma^2n^2/(2w)$ if $\gamma n/w\le\tfrac12$ and at least $\gamma n/4$ otherwise; linear in $n$ when $w=O(n)$. This is consistent with the lemma, whose "$O(\eta^2)$" remainder is made explicit ($\le w\eta^2/2$) by the card.

Script output (`scratch-C2/check_constants.py`, last block, run through `scripts/run_capped.py`): over the grid $x\in\{0.1,0.5,0.6,0.84,0.99\}$, $b\in\{0.05,0.5,0.6,0.84,0.97\}$, $\eta\in\{0.001,0.3,0.6,0.999\}$ the largest deviation of any of the four distances from $\sqrt{1-2\eta c+\eta^2}$ is $1.3\cdot10^{-13}$; the eight sites are distinct in every case (including $x=b$); and $\sqrt{1-2\eta c+\eta^2}\le1-\eta c+\eta^2/2$ in every case.

### Minor remarks

- README Section 4: "Since $D_\eta^2>0$ ... the eight points are distinct" should be replaced by the norm argument of item 2.
- The Statement's phrase "legs of $n_A,n_B,n_A,n_B$ qubits" allows $n_A+n_B=0$; then $w=0$ and the claim is trivial.

### Verdict

Verdict: Correct

# 04-referee-s47904

## Referee report: S47904 (triangle cap for stabilizer states)

Referee C2, fresh context, 2026-12-13. Proof judged: Lemma "Three registers" (`lem:cap`) of `projector-paper.tex`.

### Statement judged

$H$ a compatible planar system (S47900), $0<b<1$, $y_b=\sqrt{1-b^2}$, $\eta>0$. Registers of $n_A,n_B,\ell$ qubits at $P_1=\eta(b,y_b)$, $P_2=\eta(-b,y_b)$, $O=(0,0)$. Every stabilizer state $s$ on these qubits satisfies
$$H(s)\le\eta\bigl[b(n_A+n_B)+(1-b)\ell\bigr],$$
and the same with the outer registers at $-P_1,-P_2$.

### Taken as given

- S41567 (sealed, refereed): local Cliffords $U_A\otimes U_B\otimes U_C$ bring a three-register stabilizer state, up to a nonzero scalar and a reordering of the qubits inside each register, to a tensor product of two-qubit states $|00\rangle+|11\rangle$ shared by two registers, three-qubit states $|000\rangle+|111\rangle$ with one qubit in each register, and single-qubit states $|0\rangle$.
- S47900 (i), (ii) and the axioms of S41561 (monotone under restriction, multiplicative, $\phi(1)=1$).
- S0001: stabilizer state.

### Checks

1. **Reduction to the normal form.** $U_A\otimes U_B\otimes U_C$ and its inverse are restrictions (S41561), so $F_I$, hence $H$, is unchanged. A nonzero scalar $\lambda$ is the local map $\lambda\cdot\mathrm{id}$ at one site, invertible: harmless. A reordering of qubits inside a register is a permutation matrix on that register, an invertible local map: harmless. So $H(s)=H(s_0)$ with $s_0$ the product of S41567.

2. **Additivity.** After the reordering, $s_0$ is the party-by-party tensor product (S41561) of its factors, each read on $I=\{P_1,P_2,O\}$ with one-dimensional factors at the sites it does not touch. $F_I$ is multiplicative, so $H(s_0)$ is the sum of the values of the factors, all computed with the same $W(I)$.

3. **Geometry.** $|P_1-P_2|=2\eta b$, $|P_1-O|=|P_2-O|=\eta\sqrt{b^2+y_b^2}=\eta$. The triangle $P_1P_2O$ is nondegenerate ($y_b>0$) with perimeter $2\eta b+2\eta$, so $W(I)=\eta(1+b)$.

4. **Every type of factor against the charge** ($\eta b$ per outer qubit, $\eta(1-b)$ per central qubit):

| factor | value, by which axiom | charge | value $\le$ charge |
|---|---|---|---|
| EPR pair $P_1$–$P_2$ | $W(\{P_1,P_2\})=2\eta b$, S47900 (ii) with $J=\{P_1,P_2\}\subset I$ | $\eta b+\eta b$ | equality |
| EPR pair $P_1$–$O$ | $W(\{P_1,O\})=\eta$, (ii) | $\eta b+\eta(1-b)=\eta$ | equality |
| EPR pair $P_2$–$O$ | $\eta$, (ii) | $\eta$ | equality |
| GHZ triple | $W(I)=\eta(1+b)$, (ii) with $J=I$ | $2\eta b+\eta(1-b)=\eta(1+b)$ | equality |
| local $\lvert0\rangle$ at an outer site | product vector, $F_I=1$, value $0$ | $\eta b>0$ | strict |
| local $\lvert0\rangle$ at $O$ | $0$ | $\eta(1-b)>0$ | strict |

A product vector has $F_I=1$: it is a restriction of the scalar tensor $1$ and conversely, and $\phi(1)=1$. Only binary labels occur, so the binary form of (ii) in S47900 is enough; the manuscript's stronger label axiom is not used. (ii) gives $W(J)$, not $W(I)$, for a label on a sub-pair inside the three-site system, which is what the EPR rows need.

5. **Summation.** Each qubit lies in exactly one factor, so the charges sum to $\eta b(n_A+n_B)+\eta(1-b)\ell$, and $H(s)=\sum\text{values}\le\sum\text{charges}$. This is the claim.

6. **Opposite triangle.** With outer points $-P_1,-P_2$ the three distances are the same, so the table is unchanged.

7. **Attempted counterexamples.** (a) Many EPR pairs between the outer registers with $\ell$ large: value $2\eta b\min(n_A,n_B)$, below the bound. (b) All GHZ: $n_A=n_B=\ell=g$, value $g\eta(1+b)$, bound $g\eta(2b+1-b)$: equality, no slack to violate. (c) Empty registers: with $\ell=0$ the state lives on $\{P_1,P_2\}$ and (i) makes the value independent of whether $O$ is listed; S41567 with an empty register is the bipartite normal form (EPR pairs and local qubits). With $n_A=n_B=0$ the state is a product vector and both sides are $\ge0$. (d) A scalar multiple of a stabilizer state: item 1. (e) A pair $|00\rangle+|11\rangle$ inside one register is not produced by S41567 ("shared by two registers"); if it were, it is a local vector with value $0$. The normal form is exhaustive, so no stabilizer state escapes the table.

8. **Range of $\eta$.** The Statement allows every $\eta>0$; nothing in the proof needs $\eta<1$.

### Minor remarks

- The manuscript's proof says "The charges on an EPR pair sum to its length"; there are two kinds of EPR pair (outer–outer of length $2\eta b$, outer–centre of length $\eta$) and both are equalities. The card's Description spells this out; the manuscript could too.
- The manuscript cites BFG Sections III and VI; the card cites S41567, whose Statement is exactly what is used (local Clifford unitaries, three building blocks, scalar, reordering).
- The cap is for a single stabilizer state. Sums of such states and non-Clifford maps at $O$ are handled in S47906, not here.

### Verdict

Verdict: Correct

# 04-referee-s47905

## Referee report: S47905 (randomized reconstruction of a near-identity matrix)

Referee C2, fresh context, 2026-12-13. Proof judged: `projector-paper.tex`, Sections 3.1 (`sec:sector`) and 3.2 (`sec:reconstruct`).

### Statement judged

$k\ge1$, $D\le\mathbb F_2^k$ of dimension $r$ with $\sum_{d\in D\setminus\{0\}}2^{-|d|}\le1$, $S_d$ the partial swaps, $\ell=2k-r+1$, $J=2k+1$, $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. There is a character $\sigma:D\to\{\pm1\}$ depending only on $D$ such that for every $R\ge1$, $\epsilon\ge0$ and $f$ in the span of $R$ stabilizer states with $\|f-c_k\|_2\le\epsilon$ there are $\widehat U,\widehat U'$ of size $2^{2k}\times2^{2k}$ with

(a) each of $\widehat U$ and $\overline{\widehat U'}$ is a sum of at most $JR$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes L)s$, $s$ a scalar multiple of a stabilizer state on registers of $k,k,\ell$ qubits, $L:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ linear;

(b) $X=2^r\widehat U(\widehat U')^\dagger-\sum_{d\ne0}\sigma(d)S_d$ has $\|X-I\|_F^2\le3\cdot2^{2k+r}(2\beta+\beta^2)$, $\beta=4J^2\epsilon^2$.

### Taken as given

- S0001 (stabilizer state, as the Clifford orbit of $|0^n\rangle$). Standard closure facts about stabilizer states that the proof uses and that I checked by hand: closed under Clifford unitaries, under permutations of qubits, under adjoining $|0\rangle$ ancillas, under entrywise complex conjugation (the generators $H$, $S$, $CX$ go to $H$, $S^\dagger$, $CX$), and projecting some qubits against a stabilizer bra gives a scalar multiple of a stabilizer state or $0$.

### Checks

#### A. The algebra, re-derived

1. **Swap eigenvalues.** With $B_a=2^{-k/2}\sum_b(-1)^{b\cdot y}|b,b+x\rangle$, $a=(x,y)$: $S_d|b,b+x\rangle=|b',b'+x\rangle$ with $b'=b+d*x$, and $(-1)^{b\cdot y}=(-1)^{b'\cdot y}(-1)^{d\cdot(x*y)}$. So $S_dB_a=(-1)^{d\cdot(x*y)}B_a$. Verified numerically for all $d,a$ (script `s47905_fp1.py`).

2. **Sector identity.** $\chi_a(d)=(-1)^{d\cdot(x*y)}$ is a character of $D$; every character occurs (take $x=\mathbf 1$). The sector of $\sigma$ is $\mathcal S=\{a:\chi_a=\sigma\}$; the $2^r$ sectors partition $2^{2k}$ labels, so the smallest has $1\le|\mathcal S|\le M=2^{2k-r}$. Choosing a smallest sector (with a fixed tie-break) makes $\sigma$ depend on $D$ only. $2^{-r}\sum_d\sigma(d)S_d$ acts on $B_a$ by $2^{-r}\sum_d\sigma(d)\chi_a(d)=\mathbf 1[a\in\mathcal S]$, so it equals $UU^{\mathsf T}$ and $I=S_0=2^rUU^{\mathsf T}-\sum_{d\ne0}\sigma(d)S_d$.

3. **Sector sizes.** For any character $\tau$, $|\mathcal S_\tau|=2^{-r}\sum_d\tau(d)\operatorname{tr}S_d\le2^{-r}\sum_d2^{2k-|d|}=M(1+\sum_{d\ne0}2^{-|d|})\le2M$. This is the only place the hypothesis $\sum_{d\ne0}2^{-|d|}\le1$ is used, and it is used as stated on the card (the manuscript has the stronger $\lambda$-weighted hypothesis; the card's weaker one suffices).

4. **Isolation.** For a uniform linear $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$ and $a\ne a'$, $\Pr[h(a)=h(a')]=2^{-\ell}$. A fixed $a\in\mathcal S$ is not isolated inside $\mathcal S$ with probability $\le(|\mathcal S|-1)2^{-\ell}<M2^{-\ell}=\tfrac12$. With $J$ independent hashes, $\Pr[\text{some label never isolated}]\le|\mathcal S|2^{-J}\le2^{2k-r-2k-1}=2^{-r-1}\le\tfrac12$. So the isolation event $\mathcal I$ has probability $\ge\tfrac12$.

5. **Preparation.** $c_k=2^{-3k/2}\sum_{x,y,z}(-1)^{z\cdot(x*y)}|x,y,z\rangle$ after grouping the qubits by type (a permutation of qubits). Projecting the $z$ register on $\langle D,\sigma|=2^{-r/2}\sum_d\sigma(d)\langle d|$ gives the coefficient $2^{-(3k+r)/2}\sum_d\sigma(d)\chi_a(d)=2^{(r-3k)/2}\mathbf 1_{\mathcal S}(a)$ at $|x,y\rangle$. Then $|a\rangle\mapsto|a\rangle|h_j(a)\rangle$ (CNOTs into $\ell$ fresh qubits, since $h_j$ is linear) and $|x,y\rangle\mapsto B_a$ (Hadamards on $y$: $|x\rangle2^{-k/2}\sum_b(-1)^{b\cdot y}|b\rangle$; CNOTs: $|x+b\rangle|b\rangle$; exchange: $|b\rangle|b+x\rangle$). Hence $M_jc_k=2^{(r-3k)/2}\sum_{a\in\mathcal S}B_a\otimes|h_j(a)\rangle$, $M_j$ is a contraction (unit bra, then isometries), and $M_j$ maps a stabilizer state to a scalar multiple of a stabilizer state on $k+k+\ell$ qubits or to $0$.

6. **Decoding.** Assign each $a\in\mathcal S$ to one hash $j(a)$ that isolates it; $L_j|h_j(a)\rangle=|a\rangle$ for the labels assigned to $j$ and $L_j=0$ on the other basis vectors. This is well defined because two labels assigned to the same $j$ lie in different buckets. Then $\sum_j(\mathrm{id}\otimes L_j)V_j=\sum_{a\in\mathcal S}B_a\otimes|a\rangle=U$.

7. **Twirl.** $T_b=CX^bC$ is Clifford ($CX_iC=X_i\cdot CZ$ on the other two qubits of the triple), $T_bc_k=CX^b|{+}\rangle^{\otimes3k}=c_k$, and $T_bZ^ec_k=CX^bZ^e|{+}\rangle^{\otimes3k}=(-1)^{b\cdot e}Z^ec_k$. The $Z^ec_k=CZ^e|{+}\rangle^{\otimes 3k}$ are an orthonormal basis. Verified numerically (all $(b,e)$ for $k\le2$, 300 random pairs at $k=3$).

#### B. The probabilistic argument, re-derived

8. **Image of a basis vector.** Write $e=(e_1,e_2,e_3)$ on the registers $x,y,z$. Projecting $Z^ec_k$ on $\langle D,\sigma|$ gives the coefficient $2^{(r-3k)/2}(-1)^{e_1\cdot x+e_2\cdot y}\mathbf 1_{\mathcal S_e}(a)$, where $\mathcal S_e$ is the sector of the character $\sigma(d)(-1)^{e_3\cdot d}$. So $2^{(3k-r)/2}M_jZ^ec_k=\sum_{a'\in\mathcal S_e}\pm B_{a'}\otimes|h_j(a')\rangle$ and $|\mathcal S_e|\le2M$ by item 3. The decoded matrix $A_{j,e}$ has, for a label $a$ assigned to $j$, the column $\sum_{a'\in\mathcal S_e,\ h_j(a')=h_j(a)}\pm B_{a'}$, and zero columns elsewhere (in particular outside $\mathcal S$). Two labels assigned to the same $j$ are in different buckets, so their columns are sums over disjoint sets of orthonormal vectors: orthogonal, with squared norm $N_{j,e}(a)=|\{a'\in\mathcal S_e:h_j(a')=h_j(a)\}|$. Hence $A_{j,e}^\dagger A_{j,e}$ is diagonal with entries $N_{j,e}(a)\mathbf 1[j(a)=j]$ on $\mathcal S$.

9. **The conditioning (attack 2).** The assignment $j(a)$ depends on all $J$ hashes jointly, and so does $\mathcal I$. The proof needs only
$$\mathbb E\bigl[N_{j,e}(a)\mathbf 1[j(a)=j]\ \big|\ \mathcal I\bigr]\le\frac{\mathbb E[N_{j,e}(a)\mathbf 1_{\mathcal I}]}{\Pr[\mathcal I]}\le2\,\mathbb E[N_{j,e}(a)],$$
which uses $N_{j,e}(a)\ge0$, $\mathbf 1[j(a)=j]\le1$ and $\Pr[\mathcal I]\ge\tfrac12$, and no independence between the assignment and the bucket size. The unconditional mean is over the single uniform hash $h_j$: $\mathbb E[N_{j,e}(a)]\le1+|\mathcal S_e|2^{-\ell}\le1+2M2^{-\ell}=2$ (the term $a'=a$ counts $1$ if $a\in\mathcal S_e$, every other $a'$ counts $2^{-\ell}$). So $\mathbb E[A_{j,e}^\dagger A_{j,e}\mid\mathcal I]\preceq4\Pi$. The conditioning is handled correctly; the manuscript's "Conditioning costs a factor at most two" is this argument.

10. **Sum over hashes and twirl.** $A_e^\dagger A_e\preceq J\sum_jA_{j,e}^\dagger A_{j,e}$ (operator Cauchy–Schwarz), so $\mathbb E[A_e^\dagger A_e\mid\mathcal I]\preceq4J^2\Pi$. With $f-c_k=\sum_e\alpha_eZ^ec_k$, $\sum_e|\alpha_e|^2\le\epsilon^2$, linearity and item 7 give $E=\widehat U-U=\sum_e\alpha_e(-1)^{b\cdot e}A_e$ (the $c_k$ part decodes to $U$ by item 6; the term $e=0$ has $A_0=U$). Since $b$ is uniform on $\mathbb F_2^{3k}$ and independent of the hashes, $\mathbb E_b[E^\dagger E]=\sum_e|\alpha_e|^2A_e^\dagger A_e$ and then $\mathbb E[E^\dagger E]\preceq4J^2\epsilon^2\Pi=\beta\Pi$. Complex $\alpha_e$ are covered: only $|\alpha_e|^2$ survives.

11. **Restoring the identity.** $X-I=2^r(\widehat U\widehat U'^\dagger-UU^{\mathsf T})=2^r(EU^\dagger+UE'^\dagger+EE'^\dagger)$ since $U$ is real. With $B=\mathbb E[E^\dagger E]=\mathbb E[E'^\dagger E']$ and $U^\dagger U=\Pi$: $\mathbb E\|EU^\dagger\|_F^2=\operatorname{tr}(B\Pi)\le\beta|\mathcal S|\le\beta M$; $\mathbb E\|UE'^\dagger\|_F^2=\operatorname{tr}(\Pi B\Pi)\le\beta M$; by independence $\mathbb E\|EE'^\dagger\|_F^2=\mathbb E\operatorname{tr}(E^\dagger EE'^\dagger E')=\operatorname{tr}(B^2)\le\beta\operatorname{tr}(B\Pi)\le\beta^2M$ (using $0\preceq B\preceq\beta\Pi$). With $\|u+v+w\|^2\le3(\|u\|^2+\|v\|^2+\|w\|^2)$:
$$\mathbb E\|X-I\|_F^2\le3\cdot2^{2r}M(2\beta+\beta^2)=3\cdot2^{2k+r}(2\beta+\beta^2).$$
The expectation is under the product of the two conditional laws (each copy conditioned on its own isolation event; the copies stay independent), so some realization inside both events attains at most the mean. This is (b), with the same $\sigma$ for every $f$.

12. **Property (a) (attack 3).** $\widehat U=\sum_{j=1}^J(\mathrm{id}\otimes L_j)\,2^{(3k-r)/2}M_jT_bf$ and $f=\sum_{i=1}^R\gamma_is_i$. $T_b$ is Clifford and $M_j$ maps stabilizer states to scalar multiples of stabilizer states on $k,k,\ell$ qubits or to $0$ (item 5), so $\widehat U$ is a sum of $JR$ terms $(\mathrm{id}\otimes\mathrm{id}\otimes L_j)s_{ij}$; zero terms are dropped, hence "at most $JR$". The same holds for $\widehat U'$, for every realization. Its entrywise conjugate is $\sum(\mathrm{id}\otimes\mathrm{id}\otimes\overline{L_j})\overline{s_{ij}}$; $\overline{L_j}=L_j$ is a real $0/1$ matrix and the conjugate of a scalar multiple of a stabilizer state is one. So (a) holds for $\overline{\widehat U'}$ with at most $JR$ terms, and the register widths are $k,k,\ell$ with $L:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ as stated.

13. **Edge cases.** $\epsilon=0$: $E=E'=0$, $X=I$. $r=0$: $D=\{0\}$, $\mathcal S$ is everything, $U$ is the orthogonal Bell matrix, $\Pr[\mathcal I]\ge\tfrac12$ exactly from the union bound; checked numerically at $k=2$. $k=1$, $D=\mathbb F_2$: $\mathcal S=\{11\}$, $2UU^{\mathsf T}=I-\mathrm{SWAP}$ (singlet projector), checked. $R$ plays no role in (b).

#### C. What the scripts found

All scripts are in `scratch-C2/`, pure Python, run through `scripts/run_capped.py --gib 1 --floor 10`; all assertions passed.

- `s47905_fp1.py` (cases $k=1$, $D=\mathbb F_2$; $k=2$, $D=\{00,11\}$; $k=3$, $D=\langle110,011\rangle$; $k=3$, $D=\{000,111\}$; $k=2$, $D=\{0\}$). Bell vectors orthonormal; $S_dB_a=(-1)^{d\cdot(x*y)}B_a$ for all $d,a$; $\operatorname{tr}S_d=2^{2k-|d|}$; sector sizes $[1,3]$, $[6,10]$, $[12,12,12,28]$, $[28,36]$, $[16]$, so $|\mathcal S|\le M$ and every sector $\le2M$ ($M=2,8,16,32,16$); the identity $I=2^rUU^{\mathsf T}-\sum_{d\ne0}\sigma(d)S_d$ holds entrywise to $4\cdot10^{-16}$; $T_bZ^ec_k=(-1)^{b\cdot e}Z^ec_k$ exactly, with $T_b=CX^bC$ applied to the vector.
- `s47905_fp2.py`. The preparation maps (projection on $\langle D,\sigma|$, hash, Bell rotation) and the decoders were applied to the vectors $Z^ec_k$ for **every** $e$ ($8$, $64$, $512$ of them at $k=1,2,3$) and for hash tuples drawn conditioned on isolation ($6$, $4$, $1$ tuples). The decoded matrices agree with the claimed form of item 8 to $2\cdot10^{-16}$; same-hash columns use disjoint buckets; squared column norms equal the bucket sizes; $A_0=U$. For a dense random complex error of norm $0.3$, enumerating all $b$ and applying $T_b$ to $f$ itself gives $\frac1{2^{3k}}\sum_bE_b^\dagger E_b=\sum_e|\alpha_e|^2A_e^\dagger A_e$ to $10^{-16}$.
- `s47905_stats.py`. $\mathbb E[A_e^\dagger A_e\mid\mathcal I]$ per sector, exactly over all $16^3=4096$ hash tuples at $k=1$ and by sampling otherwise ($4000$, $2000$, $1500$, $400$ accepted tuples). Largest eigenvalue found: $1.0000$ on the sector of $\mathcal S$ itself (there $A_e=\pm U$ columnwise) and $0.75$, $0.81$, $1.07$, $0.47$, $0.82$ on the other sectors, against the claimed $4J^2=36,100,196$. Largest diagonal entry $1.0$ against $4J$. Isolation frequency $1.0$, $0.990$, $0.990$, $0.999$, $0.990$ against the claimed $\ge\tfrac12$. So Lemma `lem:cov` holds with a factor of about $4J^2$ to spare in these cases; no violation.
- `s47905_final.py`. Monte Carlo of $\|X-I\|_F^2$ over $(b,\text{hashes},b',\text{hashes}')$, for five complex adversarial $f$ at $\epsilon\in\{0.02,0.5\}$: a single $e$ in the sector of $\mathcal S$ with a complex phase; a single $e$ in the largest other sector; $f=(1+\epsilon)c_k$; the error concentrated on **one Bell label of one sector** ($\alpha_e=\epsilon2^{-k}(-1)^{e_{12}\cdot a_0}$, which without the twirl puts an entry of size $\epsilon2^k$ in $E$); half the weight on $e=0$ and half on another sector. In all $30$ cases mean$/$bound is between $5\cdot10^{-5}$ and $10^{-2}$. Cross-check by hand: $f=(1+\epsilon)c_k$ gives $X-I=2^r(2\epsilon+\epsilon^2)UU^{\mathsf T}$, $\|X-I\|_F^2=4^r(2\epsilon+\epsilon^2)^2|\mathcal S|=0.03917$ at $k=2$, $\epsilon=0.02$, equal to the script's value. The one-Bell-label family shows the role of the twirl: single realizations reach $4608$ at $k=3$, $\epsilon=0.5$, while the mean is $125$.

Limits of the numerics: the hash average at $k=2,3$ is sampled, not exact, and the Monte Carlo of `s47905_final.py` uses the Bell-coordinate form of $A_e$ (validated against the vector simulation in `s47905_fp2.py`), not the vector simulation itself. The proof, not the numerics, carries the verdict.

#### D. Attempts to break the statement

- *Sector of $\mathcal S$ versus other sectors.* The bound must hold when $e_3$ moves the error to a sector larger than $M$; that is why $|\mathcal S_e|\le2M$ is needed, and the card's hypothesis gives it. Sectors of size $28>M=16$ occur at $k=3$ and behave as claimed.
- *Dependence of the assignment on all hashes.* Item 9: harmless.
- *Complex $f$, component along $c_k$.* $\alpha_0\ne0$ makes $\mathbb E_b[E]=\alpha_0U\ne0$, so the three terms of $X-I$ are correlated; the proof uses the squared triangle inequality, not orthogonality, so this is covered (and tested).
- *A single copy.* With $\widehat U'=\widehat U$ the term $\operatorname{tr}(B^2)$ would become $\mathbb E\operatorname{tr}((E^\dagger E)^2)$, not controlled by $B$; the Statement uses two matrices and the proof two independent copies. Consistent.

### Minor remarks

- The constant $4J^2$ is very loose in every case computed (observed operator norm about $1$). This only affects constants.
- Manuscript, proof of `lem:cov`: "Conditioning costs a factor at most two" deserves the one-line justification of item 9 (nonnegativity and $\Pr[\mathcal I]\ge\tfrac12$), and a sentence that the assignment is a fixed function of the hash tuple (for instance the first isolating hash, as in my scripts).
- Manuscript, `lem:hash`: "$(|\mathcal S|-1)2^{-\ell}<1/2$" and "$|\mathcal S|2^{-J}<1$" are right; in fact $\Pr[\mathcal I]\ge1-2^{-r-1}$.
- The manuscript writes $\mathbb E\|EU^\dagger\|_F^2=\operatorname{tr}(B\Pi)$ and treats the third term $UE'^\dagger$ implicitly through "$2\beta$"; fine (item 11).
- The card fixes $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$ with the qubits in triples, the proof groups them by type. This is a permutation of qubits and preserves stabilizer states and norms.
- In (a) the terms with $M_jT_bs_i=0$ are covered by "at most $JR$" (or by the scalar $0$).
- The card's hypothesis $\sum_{d\ne0}2^{-|d|}\le1$ is weaker than the manuscript's and is exactly what the proof uses (item 3).

### Verdict

Verdict: Correct

# 04-referee-s47906

## Referee report: S47906 (quantitative stability gives CCZ rate 0.0582)

Referee C2, fresh context, 2026-12-13. Proof judged: `projector-paper.tex`, Section 2 (`sec:plane`) and Section 3 including `sec:upper`.

### Statement judged

"Assume a positive answer to S47901. Let $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$ and let $\epsilon_k\ge0$ be a sequence with $\epsilon_k=o(2^{-0.10175k}/k)$. Then $\liminf_{k\to\infty}\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$."

### Taken as given

- S47901 in its positive form, exactly as on the card: for all $0<x<1$, $n_A,n_B$ and every complex $X$ of the format of $I_{n_A,n_B}$ with $\alpha<1$, $(1-\alpha)(w-\sup_HH(X))\le W_xh_2(\alpha)$, the supremum over the compatible planar systems of S47900. Not judged.
- S47900 (definition, with the label condition for **binary** labels only), S41561 (spectral point), S0001, S0040 ($\chi_\delta$ through capture).
- S47903, S47904, S47905 exactly as their cards state them (sealed for this report; I refereed them separately and found each Correct).

### Checks

#### 1. From $\chi_{\epsilon_k}$ to a vector (S0040)

S0040: $\chi_\delta(\psi)=\min\{M:\max_{|S|=M}\|P_S\psi\|^2\ge1-\delta^2\}$. If $\chi_{\epsilon_k}(c_k)=R$, there are $R$ stabilizer states with $\|P_Sc_k\|^2\ge1-\epsilon_k^2$, and $f=P_Sc_k$ lies in their span with $\|f-c_k\|_2^2=1-\|P_Sc_k\|^2\le\epsilon_k^2$. This is the hypothesis of S47905. (The manuscript's $\chi_\delta$, a minimum over linear combinations with arbitrary coefficients, is the same number.)

#### 2. The code

$u=0.84$, $\lambda=4(1-y_u)/W_u$, $r=\lfloor0.2035k\rfloor$. For a uniform linear map $G:\mathbb F_2^r\to\mathbb F_2^k$ and $v\ne0$, $Gv$ is uniform, so $\mathbb E\sum_{v\ne0}2^{-\lambda|Gv|}=(2^r-1)\bigl(\tfrac{1+2^{-\lambda}}2\bigr)^k<2^{r-k(1-\log_2(1+2^{-\lambda}))}$. My numbers (40-digit decimals, `scratch-C2/check_constants.py`): $1-\log_2(1+2^{-\lambda})=0.2932329\ldots>0.2035$, so the bound is $<1$; a map with sum $<1$ has no nonzero kernel vector (it would contribute $2^0=1$), so its image $D$ has dimension $r$ and satisfies the display `eq:cczcode`. Since $\lambda=0.6616781\ldots<1$, $\sum_{d\ne0}2^{-|d|}\le\sum_{d\ne0}2^{-\lambda|d|}<1$: the hypothesis of S47905 holds.

#### 3. Applying S47905 (shape check)

S47905 returns $\widehat U,\widehat U'$ with (a) $\widehat U$ and $\overline{\widehat U'}$ sums of at most $JR$ terms $(\mathrm{id}\otimes\mathrm{id}\otimes L)s$, $s$ a scalar multiple of a stabilizer state on $k,k,\ell$ qubits; (b) $\|X-I\|_F^2\le3\cdot2^{2k+r}(2\beta+\beta^2)$, $\beta=4J^2\epsilon_k^2$, for $X=M-R_0$, $M=2^r\widehat U\widehat U'^\dagger$, $R_0=\sum_{d\ne0}\sigma(d)S_d$. The manuscript at this point uses its own randomized construction; the card gives exactly the two facts that the rest of the proof consumes, so the card suffices. In particular the card states (a) for the *conjugate* of $\widehat U'$, which is the factor that appears in $M_{i,j}=2^r\sum_a\widehat U_{i,a}\overline{\widehat U'_{j,a}}$.

Relative error: $\tau_k^2:=\|X-I\|_F^2/2^{2k}\le3(2\cdot2^r\beta+2^r\beta^2)$ and $2^r\beta\le4\,(2^{0.10175k}(2k+1)\epsilon_k)^2\to0$ because $2\cdot0.10175=0.2035$ exactly and $\epsilon_k=o(2^{-0.10175k}/k)$. So $\tau_k\to0$, with a rate depending only on the sequence $(\epsilon_k)$, not on $f$ or $R$.

#### 4. Lower bound from S47901

$X$ is a $2^{2k}\times2^{2k}$ complex matrix, read with row registers at $A,B$ and column registers at $A',B'$ of the rectangle $x=0.6$; this is the format of $I_{k,k}$, with $w=4k$, $\|I\|_F=2^k$, $W_x=2.8$. With $\alpha_k=\log_2(1+3\tau_k)\to0$, for $k\ge k_1$ (depending only on $(\epsilon_k)$) S47901 gives
$$\sup_HH_x(X)\ge4k-\frac{2.8\,h_2(\alpha_k)}{1-\alpha_k}=4k-o(1).$$

#### 5. Upper bound for $R_0$, for every compatible planar system $H$ and every $0<\eta<1$

As a tensor, $S_d$ is a product over the $k$ positions: at $i\notin\operatorname{supp}d$ the two binary wires $A$–$A'$, $B$–$B'$; at $i\in\operatorname{supp}d$ the two binary wires $A$–$B'$, $B$–$A'$. At $\eta S_u$ the lengths are $2\eta$ and $2\eta y_u$. By S47900 (ii) for pairs and multiplicativity, $H_{u,\eta}(\sigma(d)S_d)=\eta[4k-4(1-y_u)|d|]$ (the sign is a scalar). The sum inequality on the four sites, $W(\eta S_u)=\eta W_u$ (it follows from the Statement of S41561: $U+V$ is the image of $U\oplus V$ under the local folds $(v,v')\mapsto v+v'$, and $\phi$ is additive on $\oplus$), gives
$$2^{(H_{u,\eta}(R_0)-4k\eta)/(\eta W_u)}\le\sum_{d\ne0}2^{-\lambda|d|}\le2^{r-k(1-\log_2(1+2^{-\lambda}))}\le2^{-4kL_x(u)/W_u-0.0001k}.$$
The last step needs $0.2035+0.0001\le1-\log_2(1+2^{-\lambda})-4L_x(u)/W_u$; my value of the right side is $0.2036459283$ (margin $4.59\cdot10^{-5}$). So $H_{u,\eta}(R_0)\le\eta[4k(1-L_x(u))-\gamma_1k]$, $\gamma_1=0.0001W_u=2.765\cdot10^{-4}$. S47903 with $b\to u$, $c=1-L_x(u)$, $w=4k$: $H_x(R_0)\le4k-\eta\gamma_1k+2k\eta^2$. At $\eta_1=\gamma_1/4=6.91\cdot10^{-5}$: $H_x(R_0)\le4k-\delta_1k$, $\delta_1=\gamma_1^2/8=9.56\cdot10^{-9}$.

#### 6. Upper bound for $M$, for every compatible planar system $H$ and every $0<\eta<1$

Take $b=0.5$ and the five sites $\eta A_b,\eta B_b,\eta A'_b,\eta B'_b,O$.

- *One term.* By S47905 (a) a term of $\widehat U$ is $(\mathrm{id}\otimes\mathrm{id}\otimes L)s$ with $s$ a scalar multiple of a stabilizer state on $k,k,\ell$ qubits. Place the registers at $\eta A_b,\eta B_b,O$. S47904 (with $n_A=n_B=k$; a nonzero scalar does not change $H$; a zero term has $H=-\infty$) gives $H(s)\le\eta[2bk+(1-b)\ell]=\eta[2k-(1-b)(r-1)]$ since $\ell=2k-r+1$. $L$ is a local map at $O$, so the term has at most this value.
- *Sum on the triangle.* All terms have the format $(2^k,2^k,2^{2k})$ on the triangle, whose $W$ is $\eta(1+b)$. The sum inequality gives $H(\widehat U)\le\eta[2k-(1-b)(r-1)+(1+b)\log_2(JR)]$. By S47900 (i) this is also the value on the five sites.
- *Second factor.* S47905 (a) gives the same decomposition for $\overline{\widehat U'}$; S47904 covers the opposite triangle $\eta A'_b,\eta B'_b,O$ (its last sentence). Same bound.
- *Product and contraction.* On the five sites $H(\widehat U\otimes\overline{\widehat U'})=H(\widehat U)+H(\overline{\widehat U'})$ (multiplicativity; the two label registers are grouped at $O$). The functional $\sum_a\langle a|\otimes\langle a|$ at $O$ is a local map and produces $2^{-r}M$; the scalar $2^r$ is harmless and (i) removes the trivial factor at $O$. Hence
$$H_{b,\eta}(M)\le\eta\bigl[4k-2(1-b)(r-1)+2(1+b)\log_2(JR)\bigr].$$
The legs of $M$ sit at $\eta S_b$ in the order $A,B,A',B'$ with $k$ qubits each: rows of $\widehat U$ at $A,B$, rows of $\widehat U'$ (the columns of $M$) at $A',B'$. This is the order of S47903 and of S47901.
- *Transport.* S47903 with $c=1-L_x(b)$: $H_x(M)\le4k-\eta\,\mathcal B_k+2k\eta^2$, where $\mathcal B_k=2(1-b)(r-1)-2(1+b)\log_2(JR)-4kL_x(b)$.
- *The constant terms (attack 4).* With $r\ge0.2035k-1$, $J=2k+1$ and $\log_2R\le0.0582k$:
$$\mathcal B_k\ge(0.2035k-2)-3\log_2(2k+1)-3\cdot0.0582k-4L_x(b)k=\gamma_2k-2-3\log_2(2k+1),$$
$\gamma_2=2(1+b)\Bigl[\frac{(1-b)\,0.2035-2L_x(b)}{1+b}-0.0582\Bigr]$. My values: $L_x(b)=0.0071796770$, the fraction is $0.0582604307>0.0582$ (margin $6.04\cdot10^{-5}$), $\gamma_2=1.8129\cdot10^{-4}$. The floor in $r$, the $-1$ in $r-1$ and $\log_2J$ cost $2+3\log_2(2k+1)=o(k)$. At $\eta_2=\gamma_2/4=4.53\cdot10^{-5}$: $H_x(M)\le4k-\delta_2k+\eta_2(2+3\log_2(2k+1))$, $\delta_2=\gamma_2^2/8=4.11\cdot10^{-9}$.

#### 7. Combination and the order of quantifiers

Sum inequality at $S_x$ ($W_x=2.8$) for $X=M+(-R_0)$: for every compatible planar system
$$H_x(X)\le\max(H_x(M),H_x(R_0))+2.8\le4k-\min(\delta_1,\delta_2)k+\eta_2(2+3\log_2(2k+1))+2.8 .$$
Order of choices: the constants $u,b,x$, then $\gamma_1,\gamma_2$, then $\eta_1,\eta_2$ (numbers, independent of $k$, of $f$ and of the system), then $k$, $D$, $f$, the realization $X$, and only then the system $H$. S47903 and S47904 hold for every system with these fixed parameters, so the right side is a bound on $\sup_HH_x(X)$. Two different $\eta$ are used for the two parts; this is legitimate because each part is transported separately to the same target $S_x$ inside the same system.

Contradiction: if $\liminf<0.0582$ there are infinitely many $k$ with $\log_2\chi_{\epsilon_k}(c_k)\le0.0582k$. For each such $k\ge k_1$ items 4 and 7 give $\min(\delta_1,\delta_2)k\le2.8+\eta_2(2+3\log_2(2k+1))+o(1)$, false for large $k$. The error sequence is arbitrary subject to the $o(\cdot)$ condition and enters only through $\tau_k\to0$ (item 3). In fact the argument shows $\log_2\chi_{\epsilon_k}(c_k)>0.0582k$ for all $k\ge k_0((\epsilon_k))$, which is stronger than the liminf.

#### 8. Binary labels only (S47900 versus the manuscript)

The manuscript's systems satisfy the label condition for every dimension $d$; S47900 asks it for $d=2$ only, a larger class. S47901 on the card takes the supremum over the larger class, so the upper bounds of items 5 to 7 must hold for every member of the larger class. They do: the only labels evaluated are binary wires between two sites (identity, swaps, transport wires) and, inside S47904, binary EPR pairs and GHZ triples; wires of $q$ qubits are products of binary ones. Nothing in Sections 2 and 3 of the manuscript uses a label of dimension other than a power of $2$ built by multiplicativity. The other properties used (monotonicity under local maps, multiplicativity, additivity on direct sums for the sum inequality, value $0$ of product vectors, scalar invariance) follow from the Statement of S41561, and (i) is in S47900.

#### 9. Constants recomputed (`scratch-C2/check_constants.py`, 40-digit decimals)

| quantity | my value | manuscript / card |
|---|---|---|
| $y_u$, $u=0.84$ | $0.5425863987$ | |
| $W_u$ | $2.7651727973$ | |
| $\lambda=4(1-y_u)/W_u$ | $0.6616781444$ | $<1$ needed |
| $L_x(u)$, $x=0.6$ | $0.0619308811$ | |
| $1-\log_2(1+2^{-\lambda})$ | $0.2932329243$ | |
| $1-\log_2(1+2^{-\lambda})-4L_x(u)/W_u$ | $0.2036459283$ | $>0.2036$; card: $0.203646$ |
| slack over $0.2035+0.0001$ | $4.59\cdot10^{-5}$ | |
| $L_x(b)$, $b=0.5$ | $0.0071796770$ | |
| $((1-b)\,0.2035-2L_x(b))/(1+b)$ | $0.0582604307$ | $>0.0582$; card: $0.058260$ |
| $0.2035/2$ | $0.10175$ exactly | error exponent |

### Minor remarks

- The linear deficits are tiny: $\delta_1=9.6\cdot10^{-9}$, $\delta_2=4.1\cdot10^{-9}$ per copy. The contradiction of item 7 needs $\delta_2k>2.8$, so $k$ of order $10^9$ before the argument says anything. Irrelevant for a liminf, but any card that turns this into "for all $k\ge k_0$" with an explicit $k_0$ (I did not read S47911) must track it.
- The proof gives the rate $0.05826$, slightly more than stated, and a bound for all large $k$, not only a liminf.
- Manuscript, `sec:upper`: "Lemma Transport gives $H_x(R_0)\le4k-\Omega(k)$" hides that the hypothesis of the lemma must hold for all $\eta$ and all systems with one $\gamma$; it does (item 5). The lemma's "$O(\eta^2)$" is made explicit by S47903 ($\le w\eta^2/2$), which is what makes "sufficiently small fixed $\eta$" independent of the system.
- Manuscript: "conjugate the second preparation term by term" is the content of S47905 (a) for $\overline{\widehat U'}$.
- The sum inequality is in the Description of S47900, not its Statement; it is a two-line consequence of S41561 (item 5) and I used it from there.
- The Description of the card writes "$R_0$" and "$M$" as in the manuscript; the Statement does not depend on this notation.

### Verdict

Verdict: Correct

# 05-referee-s47826

## Referee report on S47826, second proof (README Section 5)

### Card and Statement judged

`ledger/cards/S47826-liu-t-to-ccz-error-reduction.md`, Statement as written:

For every fixed $0\le\epsilon<1$ there is $A>0$ such that for every positive integer $k$,
$$\chi_{2^{-3k}}\bigl((CCZ|{+}{+}{+}\rangle)^{\otimes k}\bigr)\le\chi_\epsilon\bigl(T^{\otimes3\lceil Ak\rceil}\bigr).$$

Proof judged: only the second proof, `attacks/auto-S41800-projector-chain/README.md`, Section 5. The first proof (the literature pointer to Liu's Theorem 1(b)) is not judged here, and I read no other section of that README.

### Taken as given

- S47910, Statement as on its card (refereed in `referees.md#05-referee-s47910`).
- S47909 (literature card, not refereed): at $u=16^{i-1}$, $i\ge1$, a function field over $\mathbb F_{256}$, full constant field, genus at most $16(u-1)$, at least $240u+1$ places of degree one. Available $u$: $1,16,256,\dots$
- S41577 (refereed): $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$ for $\delta\le1$.
- S0001, S0040.

### Checks

Notation: $a=\epsilon/\sqrt{1-\epsilon^2}\in[0,\infty)$, $\lambda_\epsilon=\max(0,\log_2a)$ ($=0$ if $a=0$), $c_k=(CCZ|{+}{+}{+}\rangle)^{\otimes k}$. Fix $k\ge1$.

1. Choice of $t$. $a\,255^{-t/2}\le2^{-3k}$ iff $a=0$ or $t\ge x:=(6k+2\log_2a)/\log_2255$. The least integer $t\ge1$ with this property is $1$ if $a=0$ or $x\le1$, and $\lceil x\rceil$ otherwise; in all cases $t\le1+\max(0,x)\le1+(6k+2\lambda_\epsilon)/\log_2255$. With $\log_2255=7.99435$: $6/\log_2255=0.75053\le0.76$ and $2/\log_2255=0.25018\le0.26$. So $t\le1+0.76k+0.26\lambda_\epsilon$. Holds at $\epsilon=0$ ($t=1$) and for $\epsilon$ near $1$ ($a$ large, $\lambda_\epsilon$ large but finite).
2. $s=\lceil k/4\rceil\le(k+3)/4$. Then $4s+3t-2\le(k+3)+(3+2.28k+0.78\lambda_\epsilon)-2=3.28k+4+0.78\lambda_\epsilon\le(7.28+0.78\lambda_\epsilon)k$, the last step because $k\ge1$.
3. Choice of $u$: least $u\in\{1,16,256,\dots\}$ with $144u\ge4s+3t-2$. Every such $u$ is covered by S47909, genus at most $16(u-1)\le16u$, at least $240u+1$ places: the field hypothesis of S47910 holds, including at $u=1$ (genus $0$, $241$ places: the rational function field, $257$ places).
4. Hypotheses of S47910 with $r=k\ge1$, $t\ge1$, $\delta=\epsilon\in[0,1)$: $s=\lceil r/4\rceil$ as required; $d=32u+s+t-1$; $P=3d+1=96u+3s+3t-2$; $s+P=96u+(4s+3t-2)\le96u+144u=240u$. So $\chi_{a255^{-t/2}}(c_k)\le\chi_\epsilon(T^{\otimes108P})$.
5. Left side: $a255^{-t/2}\le2^{-3k}$, and $\chi_\eta$ is nonincreasing in $\eta$, so $\chi_{2^{-3k}}(c_k)\le\chi_{a255^{-t/2}}(c_k)$. Right direction.
6. Size of $u$: by minimality $u=1$ or $144\cdot(u/16)<4s+3t-2$, i.e. $9u<4s+3t-2$. So $u\le\max\bigl(1,(7.28+0.78\lambda_\epsilon)k/9\bigr)=\max\bigl(1,(0.8089+0.0867\lambda_\epsilon)k\bigr)\le(1+0.09\lambda_\epsilon)k$, using $k\ge1$ for the case $u=1$.
7. Size of $P$: $P=96u+3s+3t-2\le96u+(4s+3t-2)\le240u$. Then $108P\le25920u\le25920(1+0.09\lambda_\epsilon)k=3Ak\le3\lceil Ak\rceil$ with $A=8640(1+0.09\lambda_\epsilon)>0$, a function of $\epsilon$ only.
8. S41577: $\chi_\epsilon(T^{\otimes108P})\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$ ($\epsilon<1$).

Chain: $\chi_{2^{-3k}}(c_k)\le\chi_{a255^{-t/2}}(c_k)\le\chi_\epsilon(T^{\otimes108P})\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$ for every $k\ge1$. This is the Statement.

Small cases by hand. $k=1$, $\epsilon=0$: $s=1$, $t=1$, $4s+3t-2=5$, $u=1$, $d=33$, $P=100$, $s+P=101\le240$, $108P=10800\le25920=3A$. $k=1$, $\epsilon$ with $a=2^{20}$: $x=(6+40)/7.994=5.75$, $t=6$, $4s+3t-2=20$, $u=1$, $P=115$, $108P=12420\le3A=25920\cdot2.8$.

Brute force (`scratch-D1/numerics.py`, exact integers for $t$): $k\in\{1,\dots,199,1000,4096,10^4\}$, $a=0$ and $a=2^{L}$ for $2L\in\{-400,-377,\dots,1992\}$, $21412$ cases. In every case $t\le1+0.76k+0.26\lambda_\epsilon$, $4s+3t-2\le3.28k+4+0.78\lambda_\epsilon$, $s+P\le240u$, $P\le240u$, $u\le(1+0.09\lambda_\epsilon)k$ and $108P\le3Ak$ hold; $\max u/((1+0.09\lambda_\epsilon)k)=1$ (at $k=u=1$), $\max108P/(3Ak)=0.4167$ (at $k=1$, $\epsilon=0$).

### Minor remarks

1. The card's front matter still describes the first proof: `uses: [S0001, S0040]`, tag `unchecked-import`, `proofs` without this README. If the second proof becomes the proof of record, `uses` needs S47909, S47910 and S41577 and `proofs` needs `attacks/auto-S41800-projector-chain/README.md`. (For the coordinator; I edited nothing.)
2. The second proof removes the dependence on Liu's code construction but keeps one literature input, the tower S47909, which is itself unrefereed and whose Evidence cites the same preprint (Section III.D) next to Garcia-Stichtenoth 1996.
3. The step "$t\le1+(6k+2\lambda_\epsilon)/\log_2255$" is stated without the case $x<0$ (small $a>0$); it holds there because $t=1$.
4. The constants are far from tight ($108P/(3Ak)\le0.42$ in the brute force); irrelevant for the Statement.
5. The comparison with Liu's constant and the reading of Liu's Theorem 1(b) in the last paragraph of Section 5 are not part of the proof and were not checked.

### Verdict

Verdict: Correct

# 05-referee-s47907

## Referee report on S47907 (four $T$ states per CCZ state at equal error)

### Card and Statement judged

`ledger/cards/S47907-four-T-states-per-CCZ-state-at-equal-error.md`, Statement as written:

Let $c_M=(CCZ|{+}{+}{+}\rangle)^{\otimes M}$. For every $M\ge1$, every $m\ge4M$ and every $0\le\delta<1$,
$$\chi_\delta(c_M)\le\chi_\delta(T^{\otimes m}).$$

Proof judged: `projector-paper.tex`, Section 4 (`sec:transfer`), paragraph "Four $T$ states per CCZ", with the card's Description.

### Taken as given

- S0001 (stabilizer rank, $|T\rangle=(|0\rangle+\zeta|1\rangle)/\sqrt2$, $\zeta=e^{i\pi/4}$).
- S0040: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, i.e. $\chi_\delta(\psi)\le M$ iff some span $W$ of $M$ stabilizer states has $\operatorname{dist}(\psi,W)\le\delta$. The approximant in $W$ may have any norm.
- Nothing else. S41577 is only in `related` and is not needed.

### Checks

#### 1. The phase identity

For bits $b,x,y$ (integers in $\{0,1\}$, $\oplus$ = XOR): at $b=0$, $0-x-y+(x\oplus y)=-2xy$ because $x\oplus y=x+y-2xy$; at $b=1$, $1-(1-x)-(1-y)+(1-(x\oplus y))=x+y-(x\oplus y)=2xy$. So the left side is $(-2+4b)xy$. Also checked on the $8$ inputs in `scratch-D1/four_t_instrument.py`.

#### 2. The gadget for one CCZ

Data $x,y,z$ in $|{+}\rangle$, ancilla $b$ in $|{+}\rangle$. With CNOTs from $x,y$ onto the ancilla, apply $T$ at parity $b$, $T^\dagger$ at $b\oplus x$, $T^\dagger$ at $b\oplus y$, $T$ at $b\oplus x\oplus y$, and undo the CNOTs. The phase is $\zeta^{(-2+4b)xy}$, that is $(-i)^{xy}$ at $b=0$ and $i^{xy}$ at $b=1$. The ancilla is $|{+}\rangle$ if $xy=0$ and $(-i|0\rangle+i|1\rangle)/\sqrt2=-i|{-}\rangle$ if $xy=1$. Hadamard gives $|0\rangle$, resp. $-i|1\rangle$; the phase gate gives $|0\rangle$, resp. $|1\rangle$. So the ancilla is exactly $|xy\rangle$, no residual phase. $CZ$(ancilla, $z$) gives $(-1)^{xyz}$. Measuring the ancilla in the $X$ basis: $\langle\pm|xy\rangle=(\pm1)^{xy}/\sqrt2$, and the sign $(-1)^{xy}$ of the outcome $-$ is removed by $CZ(x,y)$. Output on the data: $2^{-1/2}\,CCZ|{+}{+}{+}\rangle$ in both outcomes.

Injection of one $T$ on a qubit $q$ from a magic qubit: CNOT $q\to$ magic, measure the magic qubit in the computational basis. Outcome $0$ applies $2^{-1/2}T$; outcome $1$ applies $2^{-1/2}\zeta T^\dagger$, corrected by the phase gate to $2^{-1/2}\zeta T$. $T^\dagger=S^\dagger T$ costs one $T$ state. So one CCZ costs four $T$ states and every outcome pattern has amplitude of modulus $2^{-1/2}$ per measurement.

#### 3. The instrument

For $m\ge4M$: the branch label is $\beta=(o,\xi,\mu)$ with $o\in\{0,1\}^{4M}$ the injection outcomes, $\xi\in\{0,1\}^M$ the $X$ outcomes, $\mu\in\{0,1\}^{m-4M}$ the computational outcomes on the unused magic qubits. $K_\beta$ maps the $m$-qubit magic register to the $3M$ data qubits: adjoin $|{+}\rangle^{\otimes4M}$, apply Clifford gates, project measured qubits on stabilizer bras, apply the outcome-dependent Clifford corrections. Each $K_\beta$ sends a stabilizer state to a scalar multiple of a stabilizer state or to $0$.

- $\sum_\beta K_\beta^\dagger K_\beta=1$: the circuit is an isometry followed by complete projective measurements with unitary corrections; sum over the last outcome first, then backwards. Checked exactly for $M=1$, $m=4$ by building the $32$ matrices $K_\beta$ ($8\times16$) in `scratch-D1/four_t_instrument.py`: $\max|\sum_\beta K_\beta^\dagger K_\beta-1|=1.1\cdot10^{-16}$.
- $K_\beta T^{\otimes m}=\gamma_\beta c_M$ with $|\gamma_\beta|^2=2^{-(5M+(m-4M))}=2^{-(m+M)}$ for every $\beta$ (unused copies: $\langle\mu|T\rangle\in\{2^{-1/2},2^{-1/2}\zeta\}$, never zero). Script, $M=1$: residual $5\cdot10^{-17}$, all $|\gamma_\beta|^2=1/32$, sum $1$.
- The gadgets for different CCZ states act on disjoint qubits, so the $M=1$ check and the product structure give general $M$.

#### 4. The branch argument

Let $R=\chi_\delta(T^{\otimes m})$, $W$ a span of $R$ stabilizer states and $g\in W$ with $\|g-T^{\otimes m}\|\le\delta$. Then
$$\sum_\beta\|K_\beta g-\gamma_\beta c_M\|^2=\|g-T^{\otimes m}\|^2\le\delta^2=\delta^2\sum_\beta|\gamma_\beta|^2 .$$
If every $\beta$ had $\|K_\beta g-\gamma_\beta c_M\|>|\gamma_\beta|\delta$ the left side would exceed $\delta^2$ (all $\gamma_\beta\ne0$ here; in general restrict to $\gamma_\beta\ne0$, the other terms being nonnegative). So some $\beta$ has $\|\gamma_\beta^{-1}K_\beta g-c_M\|\le\delta$, and $\gamma_\beta^{-1}K_\beta g$ lies in the span of the at most $R$ stabilizer states $K_\beta s_i$. Hence $\chi_\delta(c_M)\le R$. This holds at $\delta=0$ (exact case) and for every $\delta<1$; the restriction $\delta<1$ is not needed by the argument.

### Minor remarks

1. The manuscript calls the ancilla $b$ and the card calls it $a$; the card's formula is the manuscript's with $b\to a$.
2. The manuscript says "$\sum_b|\gamma_b|^2=1$" without saying that completeness of the instrument needs the sum over outcomes in reverse order because the corrections are adaptive; standard, and confirmed by the script.
3. The Statement is true for all $\delta\ge0$ (for $\delta\ge1$ both sides are $1$ under S0040); the card restricts to $\delta<1$, which is harmless.
4. The Evidence line points to a check in `verify_projector.py`, which I did not open; my check of the identity is the hand computation above and my own script.

### Verdict

Verdict: Correct

# 05-referee-s47908

## Referee report on S47908 ($T$ rate $0.01455$ at exponentially small error)

### Card and Statement judged

`ledger/cards/S47908-quantitative-stability-gives-T-rate-0.01455-at-exponentially-small-error.md`, Statement as written:

Assume a positive answer to S47901. Let $\delta_m\ge0$ be a sequence with $\delta_m=o(2^{-0.0254375m}/m)$. Then
$$\liminf_{m\to\infty}\frac{\log_2\chi_{\delta_m}(T^{\otimes m})}{m}\ge0.01455 .$$
In particular S41583 and S44741 hold.

Proof judged: `projector-paper.tex`, Theorem `thm:main` (second estimate) and the first part of Section 4 (the sentence "Taking $M=\lfloor m/4\rfloor$ ..."); the finite-prefix step in the card's Description.

### Taken as given

- S47901: open; the Statement is an implication from its positive answer. Not judged.
- S47906, Statement as on its card: under S47901, for every sequence $\epsilon_k\ge0$ with $\epsilon_k=o(2^{-0.10175k}/k)$, $\liminf_k\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$.
- S47907: $\chi_\delta(c_M)\le\chi_\delta(T^{\otimes m})$ for $M\ge1$, $m\ge4M$, $0\le\delta<1$.
- S4550 (refereed): $\|P_HT^{\otimes n}\|^2\le\cos^{2\ell}(\pi/8)$ for a stabilizer group of rank $\ell$.
- S0001, S0040 (definitions). Sealed targets S41583, S44741 read for their exact wording.

### Checks

#### 1. The rate

Let $m\ge4$ and $M=\lfloor m/4\rfloor\ge1$, so $4M\le m\le4M+3$. Since $\delta_m\to0$, $\delta_m<1$ for $m\ge m_1$, and S47907 gives $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{\delta_m}(c_M)$.

S47906 needs one error per $k$, while four values of $m$ share the same $M$. Put $\epsilon_k=\max\{\delta_m:4k\le m\le4k+3\}$. For $m\ge4k$, $2^{-0.0254375m}/m\le2^{-0.10175k}/(4k)$ because $0.0254375\cdot4=0.10175$ exactly (checked with rationals in `scratch-D1/numerics.py`). Hence $\epsilon_k=o(2^{-0.10175k}/k)$, and $\chi_{\delta_m}(c_M)\ge\chi_{\epsilon_M}(c_M)$ by monotonicity in the error. S47906 applies to $(\epsilon_k)$:
$$\frac{\log_2\chi_{\delta_m}(T^{\otimes m})}{m}\ge\frac{M}{m}\cdot\frac{\log_2\chi_{\epsilon_M}(c_M)}{M},\qquad\frac Mm\to\frac14 ,$$
so the $\liminf$ is at least $0.0582/4=0.01455$ (exact rational identity, checked). The card's one-line version ("$\delta_m=o(2^{-0.10175M}/M)$ because $0.10175M\le0.0254375m$") is this argument without the $\max$; the $\max$ is the only thing to add and it costs nothing.

S47906 is used within its hypotheses: an arbitrary nonnegative sequence with the stated decay, conclusion along $k\to\infty$, and $M\to\infty$ as $m\to\infty$.

#### 2. S41583 (TE): $\exists B,c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$

Take $B=2$. $\delta_m=2^{-2m}$ is $o(2^{-0.0254375m}/m)$. Since $1/69=0.014493<0.01455$, there is $m_0$ with $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{m/69}$ for $m\ge m_0$.

Finite prefix. A one-dimensional stabilizer span is the range of $P_H$ with $|H|=2^m$, so by S4550 at $\ell=n=m$ the squared distance from $T^{\otimes m}$ to it is at least $1-\cos^{2m}(\pi/8)\ge1-\cos^2(\pi/8)=0.14645>2^{-4}\ge2^{-4m}$. So $\mathrm{cap}_1(T^{\otimes m})<1-\delta_m^2$ and $\chi_{2^{-2m}}(T^{\otimes m})\ge2$ for every $m\ge1$. With $c'=\min(1/69,1/m_0)$: for $m<m_0$, $2^{c'm}<2\le\chi$; for $m\ge m_0$, $2^{c'm}\le2^{m/69}\le\chi$. The quantifier "for every $m\ge1$" of S41583 is met. The "equivalently" clause of S41583 is the same statement by S0040.

#### 3. S44741 (E$_2$): $\exists\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$

$2^{-m^2}\le2^{-2m}$ for $m\ge2$, so $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-2m}}(T^{\otimes m})\ge2^{m/69}\ge m^3$ for large $m$; $\epsilon=1$. (Also directly: $2^{-m^2}$ is an admissible $\delta_m$.) The card goes through $\chi_{2^{-m}}$; same thing.

#### 4. Reduction fields

`assumes: [S47901]`, `concludes: [S41583, S44741]`: both conclusions follow literally, constants $B=2$, $c'=\min(1/69,1/m_0)$, $\epsilon=1$. The constant $c'$ is not explicit ($m_0$ comes from a $\liminf$), which S41583 allows.

### Minor remarks

1. The manuscript states the $T$ bound in one sentence; the grouping of four $m$ per $M$ (the $\max$ above) is not written anywhere. Trivial, but it is the step that makes S47906 applicable as stated.
2. S47907 is stated for $\delta<1$; the proof here uses it only for $m\ge m_1$, which is all a $\liminf$ needs.
3. `proofs` lists `attacks/auto-S41800-projector-chain/README.md`; I read only Section 5 of that file as instructed, and the Evidence line points to `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, for the finite-prefix step. I judged the finite-prefix step from the card's Description, where it is complete.
4. The manuscript's "in particular ... at errors $2^{-m/6}$, $2^{-m}$, $2^{-m^2}$" is right: $1/6>0.0254375$.
5. The Statement inherits the status of S47906 (refereed by someone else) and of S47907.

### Verdict

Verdict: Correct

# 05-referee-s47910

## Referee report on S47910 (rank-preserving error reduction from $T$ states to CCZ states)

### Card and Statement judged

`ledger/cards/S47910-rank-preserving-error-reduction-from-T-states-to-CCZ-states.md`, Statement as written:

Let $K=\mathbb F_{256}$ and let $u\ge1$ be an integer for which there is an algebraic function field of one variable over $K$, with full constant field $K$, of genus at most $16u$ and with at least $240u+1$ places of degree one. Let $r,t\ge1$ be integers, $s=\lceil r/4\rceil$, $d=32u+s+t-1$, $P=3d+1$. If $s+P\le240u$, then for every $0\le\delta<1$, with $a_\delta=\delta/\sqrt{1-\delta^2}$ and $c_r=(CCZ|{+}{+}{+}\rangle)^{\otimes r}$,
$$\chi_{a_\delta 255^{-t/2}}(c_r)\le\chi_\delta\bigl(T^{\otimes 108P}\bigr).$$

Proof judged: `projector-paper.tex`, Theorem `transfer`, paragraphs "The tower input", "Evaluation", "Four binary coordinates per reserved point", "Cost per transmitted point", subsection "Random multipliers and branch selection".

### Taken as given

- S0001, S0040 (definitions: $\chi_\delta(\psi)\le M$ iff some span $W$ of $M$ stabilizer states has $\operatorname{dist}(\psi,W)\le\delta$; the approximant may have any norm).
- S47907, Statement only: $\chi_\delta(c_M)\le\chi_\delta(T^{\otimes m})$ for $m\ge4M$, $0\le\delta<1$ (refereed separately in `referees.md#05-referee-s47907`).
- The function field is a hypothesis of the Statement; S47909 is not used in the proof of S47910.
- Riemann-Roch for a function field with full constant field $K$: $\ell(D)=\deg D+1-g$ when $\deg D\ge2g-1$, and $\ell(D)=0$ when $\deg D<0$.

### Checks

#### (b) The two facts about $\mathbb F_{256}$ (own script)

Script `scratch-D1/gf256_checks.py` (written for this report, imports nothing from the repository), run through `scripts/run_capped.py`. Field $\mathbb F_2[X]/(X^8+X^4+X^3+X+1)$, integer bit $i$ = coefficient of $X^i$, $\lambda$ = bit $0$. Output:

- no zero divisors and $a^{255}=1$ for all $a\ne0$ (the modulus is irreducible);
- $\lambda(e_ie_je_k)=[i=j=k]$ on all $64$ triples for $(e_1,\dots,e_4)=(1,12,120,122)$: $0$ violations; the $16$ binary combinations of the $e_i$ are distinct (linear independence over $\mathbb F_2$, which also follows from the identity: $\lambda((\sum_ic_ie_i)e_j^2)=c_j$);
- tower: $\omega=188$ generates $\mathbb F_4$, $\alpha=12\in\mathbb F_{16}\setminus\mathbb F_4$, $\beta=2\notin\mathbb F_{16}$. At each quadratic step $(x_0+x_1\theta)(y_0+y_1\theta)=x_0y_0(1+\theta)+(x_0+x_1)(y_0+y_1)\theta+x_1y_1(\theta+\theta^2)$. Composing the three steps gives $27$ binary forms $n_c$ and constants $C_c\in K$ with $xy=\sum_{c=1}^{27}C_c\,n_c(x)n_c(y)$: checked on all $65536$ pairs, $0$ violations; every $n_c$ is additive (all pairs checked);
- hence $\lambda(xyz)=\sum_cn_c(x)\,n_c(y)\,\lambda(C_cz)$, a sum of $27$ products of binary linear forms; rechecked on the $512$ basis triples and on $300000$ random triples, $0$ violations.

Both facts hold. The manuscript's justification (three quadratic extensions, three products per step, reduction linear) is the same construction.

#### (a) Riemann-Roch facts

Let $g\le16u$ be the genus. Places: one place $Q$, $s$ places $S$, $P$ places $B$, all of degree one and distinct; needs $1+s+P\le240u+1$, which is the hypothesis $s+P\le240u$. $E=\mathcal L(dQ)$; its elements are regular at $S\cup B$ and take values in $K$ there.

1. Surjectivity. For $T\subseteq B$ with $|T|=t$ (possible, $t\le d<P$) the kernel of evaluation at $S\cup T$ is $\mathcal L(D')$, $D'=dQ-\sum_{S\cup T}$, of degree $d-s-t=32u-1\ge2g-1$. Then $\ell(dQ)=d+1-g$ and $\ell(D')=d-s-t+1-g$, so the image has dimension $s+t$: onto $K^{s+t}$. Consequences used later: evaluation at $S$ alone is onto $K^s$ (a $K$-linear section $\iota$ exists), and $U=\ker(\mathrm{ev}_S)$ maps onto $K^T$ for every such $T$.
2. Injectivity. $fg_1h\in\mathcal L(3dQ)$ for $f,g_1,h\in E$, and the kernel of $\mathrm{ev}_B$ on $\mathcal L(3dQ)$ is $\mathcal L(3dQ-\sum_B)$ of degree $3d-P=-1<0$, hence $0$.
3. Weights. The functional $\phi\mapsto\sum_{j\in S}\phi(j)$ on $\mathcal L(3dQ)$ factors through the injective map $\mathrm{ev}_B$; extend it from the image to $K^P$. This gives $\sigma\in K^P$ with $\sum_{j\in B}\sigma_j\phi(j)=\sum_{j\in S}\phi(j)$ on $\mathcal L(3dQ)$, in particular on products. Some $\sigma_j$ may vanish; the proof allows it.

All three are correct and use exactly $g\le16u$, $P=3d+1$ and the place count.

#### (c) The circuit

Registers: three logical registers $x,y,z'\in\mathbb F_2^r$ in $|{+}\rangle^{\otimes3r}$ and three registers $w_1,w_2,w_3\in U$ in the uniform superposition ($U$ is a $K$-space, so this is $|{+}\rangle^{\otimes8\dim_KU}$ in binary coordinates). Packing $\pi:\mathbb F_2^r\to K^s$, four bits $b_1..b_4\mapsto\sum_qb_qe_q$ per place, last group padded. $f=\iota(\pi(x))+w_1$, $g_1=\iota(\pi(y))+w_2$, $h=\iota(\pi(z'))+w_3$; all evaluations $f(j)$ are $\mathbb F_2$-linear in the register bits.

Ideal output. For an active $j$ ($\sigma_j\ne0$) the product of the three arguments is $a_jb_j\gamma_j\,f(j)g_1(j)h(j)=\sigma_jf(j)g_1(j)h(j)$ for every choice of multipliers. Summing over $j$ and using the weights and $\mathrm{ev}_S(w_i)=0$:
$$\sum_{j\in B}\lambda\bigl(\sigma_jf(j)g_1(j)h(j)\bigr)=\lambda\Bigl(\sum_{i\in S}\pi(x)_i\pi(y)_i\pi(z')_i\Bigr)=\sum_{l=1}^rx_ly_lz'_l$$
by fact 1 of (b). The sign does not depend on $w$, so projecting the three $U$ registers on their uniform superpositions returns exactly $2^{-3r/2}\sum(-1)^{\sum_lx_ly_lz'_l}|x,y,z'\rangle=c_r$ (registers grouped by type, a qubit permutation).

Stabilizer steps and the scalar. For a term $q\le27$ at an active $j$ the three bits $l=(L_q(a_jf(j)),L'_q(b_jg_1(j)),L''_q(\gamma_jh(j)))$ are binary linear in the registers (multiplication by a fixed field element is $\mathbb F_2$-linear), so CNOTs compute them. CNOT them into the resource triple and project the triple on $\langle000|$: on the resource $Z^{\zeta}c_1$, $\zeta\in\mathbb F_2^3$, this leaves the multiplier $\langle l|Z^\zeta c_1\rangle=2^{-3/2}(-1)^{l_1l_2l_3+\zeta\cdot l}$. An unused triple projected on $\langle000|$ gives $2^{-3/2}$ for every $\zeta$. So for every fault word and every choice of multipliers the scalar is $2^{-81P/2}$, and every step (adjoining $|{+}\rangle$, CNOT, projection on a stabilizer bra) is a stabilizer operation. Resources: $27$ per place of $B$, $27P$ in all.

Fault word. A word $\zeta=(\zeta_{j,q})\in(\mathbb F_2^3)^{27P}$ multiplies the amplitude by $(-1)^{\Phi}$ with
$$\Phi=\sum_{j\ \mathrm{active}}\bigl[\ell_j(a_jf(j))+\ell'_j(b_jg_1(j))+\ell''_j(\gamma_jh(j))\bigr],\qquad\ell_j=\sum_q\zeta_{j,q,1}L_q ,$$
and similarly $\ell'_j,\ell''_j$. The forms are functions of $\zeta$ and of the fixed $27$-term formula only; the multipliers enter through the argument. Bits of $\zeta$ on triples at inactive places have no effect at all.

Trace pairing and projection. $\ell_j=\operatorname{Tr}_{K/\mathbb F_2}(\beta_j\,\cdot)$ with a unique $\beta_j\in K$ depending on $\zeta$ only. On the first register $\Phi$ contributes $\operatorname{Tr}\bigl(\sum_j\beta_ja_j\iota(\pi(x))(j)\bigr)+\operatorname{Tr}\bigl(\sum_j\beta_ja_jw_1(j)\bigr)$. The first part is linear in $x$; the second is a character $\psi_1$ of $U$. The projection gives the factor $|U|^{-1}\sum_{w_1}\psi_1(w_1)\in\{0,1\}$, equal to $1$ iff $\operatorname{Tr}(\sum_j\beta_ja_jw(j))=0$ for all $w\in U$. Because $U$ is closed under multiplication by $K$, this means $\operatorname{Tr}(c\sum_j\beta_ja_jw(j))=0$ for all $c\in K$, hence $\sum_j\beta_ja_jw(j)=0$ for all $w\in U$. Without $K$-linearity only the trace would vanish and the counting below would fail. The same holds for the other two registers, and the three factors multiply. So the output for a fault word is $0$, or the unit vector $Z^ec_r$ with $e\in\mathbb F_2^{3r}$ read off from the parts linear in $x,y,z'$.

(In this report $\zeta$ is the fault word, not $e^{i\pi/4}$.)

The two cases. Fix $\zeta$ and suppose some form is nonzero, say on the first register; let $\Sigma=\{j\text{ active}:\beta_j\ne0\}\ne\emptyset$ and $c_j=\beta_ja_j$. The $c_j$, $j\in\Sigma$, are independent and uniform on $K^\times$ (for the second register $b_j$, for the third $\gamma_j=\sigma_j/(a_jb_j)$: each family alone is independent and uniform on $K^\times$). Acceptance on this register requires $c\in\mathrm{ev}_B(U)^\perp$.

- $|\Sigma|\le t$: take $T\supseteq\Sigma$, $|T|=t$, $T\subseteq B$ (inactive places may be used). By (a)1 some $w\in U$ has $w(j_0)=1$ at one $j_0\in\Sigma$ and $w=0$ on $T\setminus\{j_0\}$, so $\sum_jc_jw(j)=c_{j_0}\ne0$. Rejected for every choice of multipliers; output $0$.
- $|\Sigma|>t$: fix $T\subseteq\Sigma$, $|T|=t$, and condition on $c_j$, $j\notin T$. Two solutions that agree outside $T$ differ by an element of $\mathrm{ev}_B(U)^\perp$ supported in $T$, which is $0$ because $U\to K^T$ is onto. So at most one value of $(c_j)_{j\in T}\in(K^\times)^t$ is accepted: probability at most $255^{-t}$.
- Inactive places: no multiplier and no form there; they do not enter $\Sigma$.
- $\zeta\ne0$ with all forms zero (faults only on unused triples, or a combination of dependent $L_q$): $\Phi\equiv0$, the output is $c_r$. This only adds to the parallel mass.

A nonzero output needs acceptance on all three registers, so for a word with a nonzero form $\Pr[\text{output}\ne0]\le255^{-t}$ whichever register is picked. Correct.

#### (d) Averaging and branch selection

Let $R=\chi_\delta(T^{\otimes108P})$. By S47907 with $M=27P$, $m=4M$, there is a span $W$ of $R$ stabilizer states with $\operatorname{dist}(c_M,W)\le\delta$. $\hat g=P_Wc_M/\|P_Wc_M\|$ is a unit vector of $W$ with $|\langle c_M,\hat g\rangle|^2=\|P_Wc_M\|^2\ge1-\delta^2>0$. The vectors $Z^\zeta c_M$ form an orthonormal basis ($CCZ^{\otimes M}$ applied to the Hadamard basis); write $\hat g=\sum_\zeta\alpha_\zeta Z^\zeta c_M$, $p_0=|\alpha_0|^2\ge1-\delta^2$. The twirl $T_b=CX^bC$ is Clifford and $T_bZ^\zeta c_M=(-1)^{b\cdot\zeta}Z^\zeta c_M$.

A branch is a choice $\omega=(b,(a_j),(b_j))$; let $\Lambda_\mu$ be the rescaled linear map of (c) for multipliers $\mu$, and $\psi_{\zeta,\mu}=\Lambda_\mu Z^\zeta c_M\in\{0\}\cup\{Z^ec_r\}$. The branch output is $o_\omega=\sum_\zeta\alpha_\zeta(-1)^{b\cdot\zeta}\psi_{\zeta,\mu}$. Put $\mathrm{par}_\omega=|\langle c_r,o_\omega\rangle|^2$ and $\mathrm{orth}_\omega=\|o_\omega\|^2-\mathrm{par}_\omega$. Since $\mathbb E_b(-1)^{b\cdot(\zeta+\zeta')}=[\zeta=\zeta']$, for fixed $\mu$
$$\mathbb E_b\,\mathrm{par}=\sum_\zeta|\alpha_\zeta|^2|\langle c_r,\psi_{\zeta,\mu}\rangle|^2\ge p_0,\qquad\mathbb E_b\,\mathrm{orth}=\sum_\zeta|\alpha_\zeta|^2\|\psi^\perp_{\zeta,\mu}\|^2 ,$$
the first because $\psi_{0,\mu}=c_r$ for every $\mu$. Then $\mathbb E_\mu\|\psi^\perp_{\zeta,\mu}\|^2\le\Pr_\mu[\psi_{\zeta,\mu}\ne0]\le255^{-t}$ for words with a nonzero form and $=0$ for the others (including $\zeta=0$), so $\mathbb E\,\mathrm{orth}\le(1-p_0)255^{-t}$. The interference between different fault words is removed by the twirl, as claimed; no independence between positions of the fault word is used.

Selection. With $\rho=\frac{1-p_0}{p_0}255^{-t}\le a_\delta^2255^{-t}$ we get $\mathbb E[\mathrm{orth}-\rho\,\mathrm{par}]\le0$. If every branch with $\mathrm{par}_\omega>0$ had $\mathrm{orth}_\omega>\rho\,\mathrm{par}_\omega$, the expectation would be positive, because such branches exist ($\mathbb E\,\mathrm{par}\ge p_0>0$) and the others contribute $\mathrm{orth}_\omega\ge0$. So one fixed branch has $\mathrm{par}>0$ and $\mathrm{orth}/\mathrm{par}\le a_\delta^2255^{-t}$. Dividing $o_\omega$ by $\langle c_r,o_\omega\rangle$ gives a vector within $a_\delta255^{-t/2}$ of $c_r$. At $\delta=0$ this is exact.

#### (e) Rank

$o_\omega=\Lambda_\mu T_b\hat g$ with $\hat g\in W$; $T_b$ is Clifford and $\Lambda_\mu$ is a composition of stabilizer operations and one scalar. Each of the $R$ generators of $W$ goes to a multiple of a stabilizer state on $3r$ qubits or to $0$. So $\chi_{a_\delta255^{-t/2}}(c_r)\le R$.

#### (f) Count

$27$ triples per place of $B$, $P$ places, $M=27P$ CCZ states, and $4M=108P$ $T$ states by S47907. $108=4\cdot27$.

### Minor remarks

1. The manuscript compresses (d) into two sentences ("after averaging we have a distribution on whole error words", "some fixed pure branch with positive parallel mass"). Both are right, by the cross-term computation and the selection argument above, but neither is written out.
2. An accepted faulty output is $Z^ec_r$ and $e$ may be $0$; the manuscript's bound treats all accepted mass as orthogonal, which is an over-count in the safe direction.
3. Notation in the manuscript: $b$ is the twirl vector, $b_j$ the second multiplier and (in Section 4, first paragraph) the ancilla; $g_1$ is a function because $g$ is the genus. No ambiguity in the argument.
4. The Statement needs "full constant field $K$" for Riemann-Roch in the form used; the card has it, the manuscript's Theorem `transfer` leaves it implicit.
5. "The tower input" paragraph of the manuscript indexes the tower by $u=16^i$ and S47909 by $u=16^{i-1}$; the same fields, and S47910 does not depend on either since the field is a hypothesis.
6. The constant $27$ is an upper bound for the bilinear complexity of multiplication in $\mathbb F_{256}$ over $\mathbb F_2$; a smaller decomposition would lower $108$ (not needed, not checked).
7. Evidence cites `verify_projector.py` and its log; I did not open them. The two field facts are confirmed by my own script.

### Verdict

Verdict: Correct

# 05-referee-s47911

## Referee report on S47911 (rank $2^{m/3000}$ at fidelity $2^{-m/3000}$)

### Card and Statement judged

`ledger/cards/S47911-quantitative-stability-gives-rank-2-to-the-m-over-3000-at-fidelity-2-to-the-minus-m-over-3000.md`, Statement as written:

Assume a positive answer to S47901. Then for every $m\ge1$ and every nonzero $m$-qubit vector $v$ with $|\langle T^{\otimes m},v\rangle|^2/\|v\|_2^2\ge2^{-m/3000}$, the stabilizer rank of $v$ is at least $2^{m/3000}$. Consequently $\chi_\delta(T^{\otimes m})\ge2^{m/3000}$ whenever $0\le\delta<1$ and $1-\delta^2\ge2^{-m/3000}$. In particular S41800 and S43620 hold.

Proof judged: `projector-paper.tex`, Theorem `thm:fixed` and the subsection "Fixed error without a rounding loss".

### Taken as given

- S47901: open; not judged.
- S47906, Statement as on its card: under S47901, for every sequence $\epsilon_k\ge0$ with $\epsilon_k=o(2^{-0.10175k}/k)$, $\liminf_{k\to\infty}\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$.
- S47909 (literature card, not refereed): for every $i'\ge1$, at $u=16^{i'-1}$, a function field over $\mathbb F_{256}$ with full constant field, genus at most $16(u-1)$, at least $240u+1$ places of degree one.
- S47910 (refereed in `referees.md#05-referee-s47910`), S41577 (refereed; only "$\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$", $\delta\le1$), S0001, S0040.
- Sealed targets S41800, S43620 read for their exact wording.

### Checks

#### 1. Parameters (exact, `scratch-D1/numerics.py`, $i=1,\dots,6$, and by hand)

$u=16^i$, $i\ge1$, so $u$ is even. $r=130u$; $s=\lceil130u/4\rceil=65u/2$ (integer); $t=9u/2$ (integer, $\ge1$); $d=32u+s+t-1=32u+\tfrac{65}2u+\tfrac92u-1=69u-1$; $P=3d+1=207u-2$; $s+P=\tfrac{479}2u-2\le240u$ (slack $u/2+2$; at $u=16$: $s=520$, $t=72$, $d=1103$, $P=3310$, slack $10$); $N=108P=22356u-216$ (at $u=16$: $357480$). All as in the manuscript.

Which $u$ are available: S47909 gives the field at $u\in\{1,16,256,\dots\}$; $u=16^i$ with $i\ge1$ is level $i'=i+1$. Genus at most $16(u-1)\le16u$ and at least $240u+1$ places: the hypothesis of S47910 holds. S47909 is used within its Statement.

#### 2. From $v$ to a CCZ approximant

Fix $m\ge1$ and $v\ne0$ of rank $R$ with squared fidelity $f\ge2^{-m/3000}$; $f>0$. Let $j=\lceil N/m\rceil$, so $N\le mj<N+m$.

- $v^{\otimes j}$ is a combination of $R^j$ stabilizer states on $mj$ qubits and has squared fidelity $f^j$ with $T^{\otimes mj}$. The projection of $T^{\otimes mj}$ on its line is at distance $\delta=\sqrt{1-f^j}\in[0,1)$. So $\chi_\delta(T^{\otimes mj})\le R^j$.
- S41577: $\chi_\delta(T^{\otimes N})\le\chi_\delta(T^{\otimes mj})$ since $N\le mj$.
- S47910 with $(u,r,t)$ as above: $\chi_\epsilon(c_r)\le\chi_\delta(T^{\otimes N})\le R^j$, $\epsilon=a_\delta255^{-t/2}$.
- $a_\delta^2=\delta^2/(1-\delta^2)=(1-f^j)/f^j\le f^{-j}\le2^{mj/3000}$, so $a_\delta\le2^{mj/6000}$ and $\epsilon\le\epsilon'_i:=2^{(N+m)/6000}\,255^{-9u/4}$. By monotonicity $\chi_{\epsilon'_i}(c_r)\le R^j$. Note $\epsilon'_i$ depends on $m$ and $i$ only.

#### 3. The two numerical inequalities

$\log_2255=7.9943534$. $\tfrac94\log_2255-\tfrac{22356}{6000}=17.987295-3.726=14.261295>13.2275=0.10175\cdot130$; gap $1.0338$. Exact form: $255^{90000}>2^{678140}$, true by integer arithmetic. $130\cdot0.0582/22356=7.566/22356=0.000338433>0.000333333=1/3000$; exactly, $7.566\cdot3000=22698>22356$.

Hence $\log_2\bigl(\epsilon'_i\cdot r\,2^{0.10175r}\bigr)\le-1.0338u+\tfrac{m-216}{6000}+\log_2(130u)\to-\infty$ as $i\to\infty$ with $m$ fixed. Tabulated: $m=1$: $-5.6,-249.7,-4215.4,\dots$ for $i=1,2,3$; $m=10^6$: $+161.1,-83.0,-4048.8,\dots$ (large $m$ only delays the decay).

#### 4. Applying S47906 along $u=16^i$ at fixed $m$ and $v$

S47906 quantifies over all sequences indexed by every $k\ge1$. Define $\epsilon_k=\epsilon'_i$ if $k=130\cdot16^i$ for some $i\ge1$ and $\epsilon_k=0$ otherwise. This is a nonnegative sequence with $\epsilon_k=o(2^{-0.10175k}/k)$ by step 3 (it is a single sequence because $m$ is fixed; nothing uniform in $m$ or $v$ is needed). S47906 gives $\liminf_k\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$, and a $\liminf$ along a subsequence is at least the $\liminf$. So for every $\eta>0$ and all $i\ge i_0(\eta,m)$:
$$j\log_2R\ge\log_2\chi_{\epsilon'_i}(c_{130u})\ge(0.0582-\eta)\,130u .$$
With $j<N/m+1=(22356u-216+m)/m$:
$$\log_2R\ge(0.0582-\eta)\,\frac{130u\,m}{22356u-216+m}\ \xrightarrow[i\to\infty]{}\ (0.0582-\eta)\frac{130}{22356}\,m .$$
$R$ does not depend on $i$ or $\eta$, so $\log_2R\ge0.000338433\,m>m/3000$ for the fixed $m\ge1$. This is legitimate: the asymptotic parameter is $i$, and $m$ and $v$ are constants of the sequence. It holds for every $m\ge1$, including $m=1$ (where it says only $R\ge2$). Strictness: $0.000338433m>m/3000$ since $m>0$, so in fact $\chi(v)>2^{m/3000}$.

#### 5. The consequence for $\chi_\delta$

Let $0\le\delta<1$, $1-\delta^2\ge2^{-m/3000}$, and $W$ a span of $\chi_\delta(T^{\otimes m})$ stabilizer states with $\operatorname{dist}(T^{\otimes m},W)\le\delta$. $v=P_WT^{\otimes m}\ne0$ has $|\langle T^{\otimes m},v\rangle|^2/\|v\|^2=\|v\|^2\ge1-\delta^2$ and $\chi(v)\le\dim W$. So $\chi_\delta(T^{\otimes m})\ge2^{m/3000}$.

#### 6. S41800 and S43620

- S41800 ($\exists\,0<\delta<1,\epsilon>0$: $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$): $\delta=\tfrac12$, $\epsilon=1$. $\tfrac34\ge2^{-n/3000}$ for $n\ge1246$ ($3000\log_2\tfrac43=1245.1$), and $2^{n/3000}\ge n^3$ from $n=155194$ on.
- S43620 ($\exists\,\epsilon>0$, $0<c<\theta=0.2284$: $\chi_{2^{-cm/2-1}}(T^{\otimes m})>m^{2+\epsilon}$ for large $m$): any $c\in(0,\theta)$, $\epsilon=\tfrac12$. $\delta_m\le\tfrac12$, so $\chi_{\delta_m}\ge\chi_{1/2}\ge2^{m/3000}>m^{5/2}$ for large $m$.

Both follow literally. `assumes: [S47901]`, `concludes: [S41800, S43620]` are right.

### Minor remarks

1. The manuscript writes "the CCZ estimate ... along these lengths"; padding the subsequence with $\epsilon_k=0$ is what makes S47906 applicable as stated. Not written, trivial.
2. The manuscript's display $\frac{\log R}{m}\ge\frac{130\cdot0.0582}{22356}$ is the limit of step 4; the factor $j\le N/m+1$ and the $o(1)$ disappear only in the limit, which the card's Description says and the manuscript leaves to the reader.
3. Theorem `thm:fixed` of the manuscript assumes "the tower estimates"; on the card this is the citation of S47909, a literature card that nobody has refereed. S47911 is conditional on S47901 and rests on S47909 as an unrefereed import.
4. The conclusion is strict ($>$) and the true constant from this proof is $130\cdot0.0582/22356\approx1/2954.8$.
5. Evidence cites `verify_projector.py`; not opened. Numbers recomputed in `scratch-D1/numerics.py`.

### Verdict

Verdict: Correct

# 06-referee-s47826

## Referee report: S47826 (second proof only)

Referee D2, fresh context, 2026-12-13. I did not write the proof, and I read no other referee file, no other `scratch-*` directory and not `verify_projector.py`. Of `attacks/auto-S41800-projector-chain/README.md` I read Section 5 only.

### Statement judged

S47826: for every fixed $0\le\epsilon<1$ there is $A>0$ such that for every positive integer $k$,
$$\chi_{2^{-3k}}\big((CCZ|{+}{+}{+}\rangle)^{\otimes k}\big)\le\chi_\epsilon\big(T^{\otimes3\lceil Ak\rceil}\big).$$

Proof judged: `attacks/auto-S41800-projector-chain/README.md`, Section 5 ("A second proof of S47826, without Liu's code construction"). The first proof (the literature import from Liu's preprint) is not judged here.

### Taken as given

- S47910 (Statement as on its card; refereed by me in `referees.md#06-referee-s47910`).
- S47909 (literature card, Statement as on its card): for every $i\ge1$, $u=16^{i-1}$, a function field over $\mathbb F_{256}$ with full constant field, genus at most $16(u-1)$, at least $240u+1$ places of degree one.
- S41577 (sealed, refereed): $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$.
- S0001, S0040; $\chi_\delta$ is nonincreasing in $\delta$.

### Checks

Notation of the proof: $a=\epsilon/\sqrt{1-\epsilon^2}$, $\lambda_\epsilon=\max(0,\log_2a)$ ($0$ if $\epsilon=0$), $r=k$, $s=\lceil k/4\rceil$, $t\ge1$ least with $a\,255^{-t/2}\le2^{-3k}$.

1. Bound on $t$. The condition is $t\ge\tau:=(6k+2\log_2a)/\log_2255$ (always true if $a=0$), so $t=\max(1,\lceil\tau\rceil)\le1+\max(0,\tau)\le1+(6k+2\lambda_\epsilon)/\log_2255$. With $\log_2255=7.994353$: $6/\log_2255=0.75053\le0.76$ and $2/\log_2255=0.25018\le0.26$. So $t\le1+0.76k+0.26\lambda_\epsilon$.

2. $s\le(k+3)/4$, hence $4s+3t-2\le(k+3)+3+2.28k+0.78\lambda_\epsilon-2=3.28k+4+0.78\lambda_\epsilon\le(7.28+0.78\lambda_\epsilon)k$ for $k\ge1$.

3. Choice of $u$: least power of $16$, $u=1$ allowed, with $144u\ge4s+3t-2$. S47909 at $u=16^{i-1}$ gives genus at most $16(u-1)\le16u$ and at least $240u+1$ places, with full constant field: exactly the hypothesis of S47910 on $u$.

4. Hypotheses of S47910: $r=k\ge1$, $t\ge1$, $s=\lceil r/4\rceil$, $d=32u+s+t-1$, $P=3d+1=96u+3s+3t-2$, and $s+P=96u+(4s+3t-2)\le96u+144u=240u$. $0\le\epsilon<1$ is the range of $\delta$ there. So $\chi_{a255^{-t/2}}(c_k)\le\chi_\epsilon(T^{\otimes108P})$, and $\chi_{2^{-3k}}(c_k)\le\chi_{a255^{-t/2}}(c_k)$ because $a255^{-t/2}\le2^{-3k}$.

5. Size. By minimality $u=1$ or $144(u/16)<4s+3t-2$, i.e. $9u<4s+3t-2$; so $u\le\max\big(1,(7.28+0.78\lambda_\epsilon)k/9\big)$, and $7.28/9=0.8089\le1$, $0.78/9=0.0867\le0.09$ give $u\le(1+0.09\lambda_\epsilon)k$ for $k\ge1$. $P=96u+3s+3t-2\le96u+(4s+3t-2)\le240u$, so $108P\le25920u\le25920(1+0.09\lambda_\epsilon)k=3Ak\le3\lceil Ak\rceil$ with $A=8640(1+0.09\lambda_\epsilon)$, which depends on $\epsilon$ only.

6. Monotonicity (S41577): $\chi_\epsilon(T^{\otimes108P})\le\chi_\epsilon(T^{\otimes3\lceil Ak\rceil})$. Chain complete; the quantifiers are those of the Statement ($A$ chosen from $\epsilon$ before $k$).

7. Numerical test (`scratch-D2/params.py`): for $\epsilon\in\{0,\,10^{-9},\,0.1,\,0.5,\,0.9,\,0.99,\,0.999999,\,1-10^{-12}\}$ and every $k=1,\dots,200$ the script recomputes $t$ (in logarithms), $s$, $u$, $d$, $P$ and asserts every inequality of steps 1 to 5, including $a255^{-t/2}\le2^{-3k}$, $s+P\le240u$, $u=1$ or $9u<4s+3t-2$, $u\le(1+0.09\lambda_\epsilon)k$ and $108P\le3\lceil Ak\rceil$. All hold. Values: $\lambda_\epsilon=0$ and $A=8640$ for $\epsilon\le0.5$; $\lambda_{0.9}=1.046$, $A=9453.3$; $\lambda_{0.999999}=9.466$, $A=16000.6$; largest ratio $108P/(3\lceil Ak\rceil)$ on the grid $0.4167$ (for instance at $\epsilon=0$, $k=1$: $s=t=u=1$, $d=33$, $P=100$, $108P=10800$ against $25920$), so the constant has slack.

### Minor remarks

- The card S47826 lists `uses: [S0001, S0040]` and its proofs field points at the Liu import. If this second proof is to carry the card, `uses` needs S47909, S47910 and S41577, and the proofs field needs the README pointer; the effective status then rests on S47909 (literature, not refereed) instead of on Liu's construction.
- At $\epsilon=0$: $a=0$, $t=1$, and the claim reduces to S47910 at $\delta=0$; covered.
- The last paragraph of Section 5 (comparison with Liu's constant, what was read in the Zenodo PDF) is not part of the proof and was not checked.
- "$t\le1+(6k+2\lambda_\epsilon)/\log_2255$" silently covers the case where $\tau\le1$ forces $t=1$; fine as shown in step 1.

### Verdict

Verdict: Correct

# 06-referee-s47907

## Referee report: S47907 (four $T$ states per CCZ state at equal error)

Referee D2, fresh context, 2026-12-13. I did not write the proof, and I read no other referee file, no other `scratch-*` directory and not `verify_projector.py`.

### Statement judged

Let $c_M=(CCZ|{+}{+}{+}\rangle)^{\otimes M}$. For every $M\ge1$, every $m\ge4M$ and every $0\le\delta<1$,
$$\chi_\delta(c_M)\le\chi_\delta(T^{\otimes m}).$$

Proof judged: `projector-paper.tex`, Section 4 (`sec:transfer`), paragraph "Four $T$ states per CCZ", with the card's Description.

### Taken as given

- S0001 (stabilizer rank, $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$) and S0040 ($\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$). For a unit $\psi$ and a span $V$ of stabilizer states, $\|P_V\psi\|^2\ge1-\delta^2$ holds iff some $g\in V$ has $\|g-\psi\|\le\delta$, so the manuscript's definition (approximant of arbitrary norm) is the same quantity.
- Standard facts: a Clifford unitary, a tensor factor in a stabilizer state, and a contraction with a stabilizer bra each send a stabilizer state to a scalar multiple of a stabilizer state or to zero.

### Checks

1. Phase identity. For bits $a,x,y$: at $a=0$ the left side is $-x-y+(x\oplus y)=-2xy$; at $a=1$ it is $1-(1-x)-(1-y)+(1-(x\oplus y))=2xy$. So $a-(a\oplus x)-(a\oplus y)+(a\oplus x\oplus y)=(-2+4a)xy$ on all eight inputs (also enumerated in `scratch-D2/four_t.py`).

2. Temporary AND. With $\zeta=e^{i\pi/4}$ the four phases give the ancilla $2^{-1/2}\big((-i)^{xy}|0\rangle+i^{xy}|1\rangle\big)=(-i)^{xy}H|xy\rangle$. A Hadamard gives $(-i)^{xy}|xy\rangle$ and the phase gate gives $|xy\rangle$ with coefficient exactly $1$. "No residual phase" is correct, and it is the phase gate that removes the $(-i)^{xy}$.

3. CCZ. A controlled $Z$ from the ancilla $|xy\rangle$ to the third bit $w$ gives $(-1)^{xyw}$. Measuring the ancilla in the $X$ basis gives $\langle\pm|xy\rangle=(\pm1)^{xy}/\sqrt2$; the sign $(-1)^{xy}$ of the outcome $-$ is undone by a controlled $Z$ on $x,y$.

4. Injection. For a data qubit $\alpha|0\rangle+\beta|1\rangle$ and a $T$ state, CNOT (data to magic) and a computational measurement of the magic qubit give $\alpha|0\rangle+\zeta\beta|1\rangle$ on outcome $0$ and $\zeta(\alpha|0\rangle+\zeta^{-1}\beta|1\rangle)$ on outcome $1$, each with weight $\frac12$; the phase gate on outcome $1$ gives $\zeta\,T$. $T^\dagger=S^\dagger T$ is the same followed by $S^\dagger$. One $T$ state per $T$ or $T^\dagger$, four per CCZ.

5. Exact simulation (`scratch-D2/four_t.py`, 8 qubits, pure Python). The circuit $T(a)$, CNOT$(x\to a)$, $T^\dagger$, CNOT$(y\to a)$, $T$, CNOT$(x\to a)$, $T^\dagger$, CNOT$(y\to a)$, $H$, $S$, CZ$(a,w)$, $X$-measurement, correction, was run in all $32$ outcome branches on $|{+}{+}{+}\rangle|{+}\rangle T^{\otimes4}$: every branch returns $\gamma_\beta\,CCZ|{+}{+}{+}\rangle$ with residual below $10^{-24}$, $|\gamma_\beta|^2=1/32$ for all $\beta$, sum $1$. The branch maps on the four magic qubits satisfy $\sum_\beta K_\beta^\dagger K_\beta=1$ (deviation $2\cdot10^{-16}$ on the $16\times16$ Gram matrix).

6. Instrument argument. For $M$ gadgets on $4M$ magic qubits and $m-4M$ further magic qubits measured in the computational basis, the branch maps $K_\beta$ (tensor with $|+\rangle^{\otimes4M}$, Cliffords, computational projections, outcome-dependent Cliffords) are stabilizer maps with $\sum_\beta K_\beta^\dagger K_\beta=1$: summing over the last outcome first, each measurement step is an isometry composed with a complete set of projectors. $K_\beta T^{\otimes m}=\gamma_\beta\,c_M\otimes|\beta\rangle$ and $\sum_\beta|\gamma_\beta|^2=\|T^{\otimes m}\|^2=1$. If $g$ is in a span of $R$ stabilizer states and $\|g-T^{\otimes m}\|\le\delta$, then $\sum_\beta\|K_\beta g-\gamma_\beta c_M\otimes|\beta\rangle\|^2=\|g-T^{\otimes m}\|^2\le\delta^2\sum_\beta|\gamma_\beta|^2$, so some $\beta$ with $\gamma_\beta\ne0$ has $\|K_\beta g-\gamma_\beta c_M\otimes|\beta\rangle\|\le|\gamma_\beta|\delta$ (if every such $\beta$ had strictly more, the sum would exceed $\delta^2$). Contracting with $\langle\beta|$ and dividing by $\gamma_\beta$ gives a vector in a span of at most $R$ stabilizer states within $\delta$ of $c_M$. Here all $|\gamma_\beta|^2$ are equal to $2^{-(m+M)}$, so no branch is degenerate.
   Numerical test: for $200$ random $g$ at $\delta\in\{0.01,0.3,0.9,0.999\}$ the squared branch errors sum to $\delta^2$ and the best branch has error at most $0.9985\,\delta$ after rescaling.

7. Range. $M\ge1$ and $m\ge4M$ are what the construction needs. $\delta<1$ is not used by the argument (for $\delta\ge1$ both sides equal $1$ under S0040). $\delta=0$ gives the exact-rank inequality.

### Minor remarks

- The manuscript says "$\chi_\delta(c_M)\le\chi_\delta(t_{4M})$" and "The same argument proves monotonicity in the number of input copies"; the card states $m\ge4M$ directly. The extra copies are covered by measuring them inside the same instrument (step 6), or by S41577, which the card lists only as related. Either is fine.
- The sentence "$\sum_\beta K_\beta^\dagger K_\beta=1$" needs the remark that corrections depend on earlier outcomes, so the sum is taken from the last measurement backwards. Not a gap.
- The gadget writes the parities in the order $a,\ a\oplus x,\ a\oplus x\oplus y,\ a\oplus y$ in my check; any order works since the phases commute.

### Verdict

Verdict: Correct

# 06-referee-s47908

## Referee report: S47908 ($T$ rate $0.01455$ at exponentially small error)

Referee D2, fresh context, 2026-12-13. I did not write the proof, and I read no other referee file, no other `scratch-*` directory and not `verify_projector.py`.

### Statement judged

Assume a positive answer to S47901. Let $\delta_m\ge0$ be a sequence with $\delta_m=o(2^{-0.0254375m}/m)$. Then
$$\liminf_{m\to\infty}\frac{\log_2\chi_{\delta_m}(T^{\otimes m})}{m}\ge0.01455 .$$
In particular S41583 and S44741 hold.

Proof judged: `projector-paper.tex`, Theorem `thm:main` (second estimate) and the first part of Section 4 ("Taking $M=\lfloor m/4\rfloor$ ..."); the finite-prefix step in the card's Description.

### Taken as given

- S47901: open; the Statement is an implication from its positive answer and I do not judge it.
- S47906, Statement exactly as on its card: under S47901, for every sequence $\epsilon_k\ge0$ with $\epsilon_k=o(2^{-0.10175k}/k)$, $\liminf_k\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$. Refereed by someone else.
- S47907 (refereed by me in `referees.md#06-referee-s47907`), S4550 (sealed, refereed), S0001, S0040.
- Statements of S41583 and S44741 as sealed on their cards.

### Checks

1. Arithmetic (exact rationals, `scratch-D2/params.py`): $0.0582/4=291/20000=0.01455$ and $0.10175/4=407/16000=0.0254375$.

2. Passage to CCZ. For $m\ge4$ put $M=\lfloor m/4\rfloor\ge1$, so $4M\le m\le4M+3$. For $m$ large $\delta_m<1$, and S47907 gives $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{\delta_m}(c_M)$.

3. The sequence handed to S47906. S47906 wants one sequence indexed by $k$. Define $\epsilon_k=\max\{\delta_m:4k\le m\le4k+3\}$. For such $m$, $k\le m$ and $0.10175k\le0.0254375m$, hence $\delta_m\,k\,2^{0.10175k}\le\delta_m\,m\,2^{0.0254375m}\to0$, and the maximum of four such terms tends to $0$: $\epsilon_k=o(2^{-0.10175k}/k)$. Since $\chi_\epsilon$ is nonincreasing in $\epsilon$, $\chi_{\delta_m}(c_M)\ge\chi_{\epsilon_M}(c_M)$. The card's one-line version ("$\delta_m=o(2^{-0.10175M}/M)$ because $0.10175M\le0.0254375m$") is this, with the four residues of $m$ mod $4$ left implicit. S47906 is applied within its hypotheses: same assumption S47901, a sequence defined for every $k$, nonnegative, with the required decay.

4. The limit. $\dfrac{\log_2\chi_{\delta_m}(T^{\otimes m})}{m}\ge\dfrac{\log_2\chi_{\epsilon_M}(c_M)}{M}\cdot\dfrac Mm$, $M\to\infty$ with $m$, $M/m\to\frac14$, and the first factor has $\liminf\ge0.0582$ (a liminf over all $k$ bounds the liminf along $k=\lfloor m/4\rfloor$, which runs through all $k$). So the $\liminf$ is at least $0.0582/4=0.01455$. No rounding loss: the limit of $M/m$ is exactly $\frac14$.

5. Admissible errors. $2^{-m/6}\,m\,2^{0.0254375m}=m\,2^{-(0.1667-0.0254)m}\to0$; $2^{-m}$, $2^{-2m}$, $2^{-m^2}$ are smaller.

6. S41583 (constants $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$). Take $B=2$. Since $1/69=0.0144928<0.01455$, the liminf at $\delta_m=2^{-2m}$ gives $m_0$ with $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{m/69}$ for all $m\ge m_0$. For $1\le m<m_0$: by S4550 at $\ell=m$ every stabilizer state has squared overlap at most $\cos^{2m}(\pi/8)$ with $T^{\otimes m}$, so $\mathrm{cap}_1(T^{\otimes m})\le\cos^{2m}(\pi/8)\le0.85356<1-2^{-4}\le1-2^{-4m}$, and by S0040 $\chi_{2^{-2m}}(T^{\otimes m})\ge2$ (checked numerically for $m\le399$; for all $m$ because $1-\cos^{2m}(\pi/8)\ge0.1464>0.0625\ge2^{-4m}$). With $c'=\min(1/69,1/m_0)$: for $m\ge m_0$, $2^{c'm}\le2^{m/69}$; for $m<m_0$, $2^{c'm}<2$. The Statement of S41583 follows literally. $m_0$ is not effective, which S41583 does not ask.

7. S44741 ($\epsilon>0$ with $\chi_{2^{-m^2}}(T^{\otimes m})\ge m^{2+\epsilon}$ for large $m$). $2^{-m^2}\le2^{-m}$ for $m\ge1$, so $\chi_{2^{-m^2}}(T^{\otimes m})\ge\chi_{2^{-m}}(T^{\otimes m})\ge2^{m/69}$ for large $m$, and $2^{m/69}\ge m^3$ from $m=2314$ on. Literal with $\epsilon=1$. (The theorem also applies directly at $\delta_m=2^{-m^2}$.)

8. `uses` and reduction fields. The proof uses S47906, S47907, S4550 and the definitions, as listed; `assumes: [S47901]`, `concludes: [S41583, S44741]` match the Statement.

### Minor remarks

- The card's Description should name the sequence $\epsilon_k=\max_{4k\le m\le4k+3}\delta_m$ (or split $m$ by residue mod $4$); as written, "$\delta_m=o(2^{-0.10175M}/M)$" mixes two indices.
- The requirement $\delta_m<1$ in S47907 holds only for large $m$; harmless for a liminf.
- The proofs pointer lists `attacks/auto-S41800-projector-chain/README.md`, and the Evidence cites `attacks/S44741-arithmetic-tensor-geometry/README.md`, Section 5, for the finite-prefix step. I was asked not to read those parts; the step is complete in the card's Description, which is what I checked.
- The conclusion inherits the status of S47906 (refereed elsewhere), on which everything rests.

### Verdict

Verdict: Correct

# 06-referee-s47910

## Referee report: S47910 (rank-preserving error reduction from $T$ states to CCZ states)

### Statement judged

S47910, as on the card: $K=\mathbb F_{256}$, $u\ge1$ an integer for which there is a function field over $K$ with full constant field $K$, genus $g\le16u$ and at least $240u+1$ places of degree one; $r,t\ge1$, $s=\lceil r/4\rceil$, $d=32u+s+t-1$, $P=3d+1$. If $s+P\le240u$, then for every $0\le\delta<1$, with $a_\delta=\delta/\sqrt{1-\delta^2}$ and $c_r=(CCZ|{+}{+}{+}\rangle)^{\otimes r}$,
$$\chi_{a_\delta255^{-t/2}}(c_r)\le\chi_\delta(T^{\otimes108P}).$$

Proof judged: `projector-paper.tex`, Theorem `transfer`, paragraphs "The tower input", "Evaluation", "Four binary coordinates per reserved point", "Cost per transmitted point", and the subsection "Random multipliers and branch selection".

### Taken as given

- S0001, S0040 (definitions). I read $\chi_\delta$ as in S0040; for $\delta<1$ it is the least number of stabilizer states whose span contains a vector (of any norm) within $\delta$ of the unit target.
- S47907 ($\chi_\delta(c_M)\le\chi_\delta(T^{\otimes m})$ for $m\ge4M$), which I referee separately.
- Riemann-Roch for a function field with full constant field $K$: $\ell(A)=\deg A+1-g$ when $\deg A\ge2g-1$, and $\ell(A)=0$ when $\deg A<0$.
- The existence of the function field is a hypothesis of the Statement, so S47909 is not needed here.

### Checks

#### 1. The finite-field facts (own script `scratch-D2/field_check.py`)

Written from scratch; I did not open `verify_projector.py`. Output:

- every one of the $255$ nonzero classes of $\mathbb F_2[X]/(X^8+X^4+X^3+X+1)$ is invertible, so the quotient is a field;
- $\lambda(e_ie_je_k)=[i=j=k]$ for $(e_1,\dots,e_4)=(1,12,120,122)$: $0$ mismatches over the $64$ index triples, and $\lambda(fgh)=\sum_ix_iy_iz_i$ on all $4096$ packed inputs;
- $\mathbb F_4=\{0,1,188,189\}$ and $\mathbb F_{16}$ found as the fixed points of $x\mapsto x^4$, $x\mapsto x^{16}$; three Karatsuba steps along $\mathbb F_2<\mathbb F_4<\mathbb F_{16}<\mathbb F_{256}$ give $27$ triples $(A_q,B_q,c_q)$ with $A_q,B_q$ $\mathbb F_2$-linear forms on $K$ (linearity checked) and $xy=\sum_qA_q(x)B_q(y)c_q$ on all $65536$ pairs. Hence $\lambda(xyz)=\sum_{q\le27}A_q(x)B_q(y)C_q(z)$ with $C_q(z)=\lambda(c_qz)$, for all $(x,y,z)$ (it is the bilinear identity composed with the linear map $w\mapsto\lambda(wz)$; in addition $200000$ random triples were tested).

The manuscript's argument for $27$ (each quadratic step costs the three products $a_0b_0$, $a_1b_1$, $(a_0+a_1)(b_0+b_1)$ and reduction is linear over the smaller field, hence over $\mathbb F_2$) is the same induction and is correct.

#### 2. Riemann-Roch, with the hypotheses exactly as on the card

Let $g\le16u$ be the genus, $Q$ a place of degree one, $S$ and $B$ disjoint sets of $s$ and $P$ further places of degree one. This needs $1+s+P$ places, and $1+s+P\le240u+1$ is the hypothesis $s+P\le240u$. $E=\mathcal L(dQ)$, $d=32u+s+t-1$.

- Surjectivity. For $D$ the sum of the $s$ places of $S$ and of any $t$ places of $B$, the kernel of evaluation $E\to K^{s+t}$ is $\mathcal L(dQ-D)$, of degree $d-s-t=32u-1\ge2g-1$. Both $dQ$ and $dQ-D$ have degree at least $2g-1$, so $\ell(dQ)-\ell(dQ-D)=s+t$ and evaluation is onto. Equality $g=16u$ is allowed. Consequently $E\to K^S$ is onto (a $K$-linear section exists) and $U=\ker(\mathrm{ev}_S)$ maps onto $K^{T'}$ for every $T'\subseteq B$ with $|T'|=t$ ($t\le P$ holds since $P=3d+1>t$).
- Weights. For $f,g_1,h\in E$ the product is in $\mathcal L(3dQ)$ and $(fg_1h)(j)=f(j)g_1(j)h(j)$ at every place other than $Q$. The kernel of $\mathrm{ev}_B$ on $\mathcal L(3dQ)$ is $\mathcal L(3dQ-\sum_{j\in B}j)$, of degree $3d-P=-1<0$, hence zero. So the $K$-linear functional $\phi\mapsto\sum_{j\in S}\phi(j)$ on $\mathcal L(3dQ)$ factors through $\mathrm{ev}_B$ and extends to $K^P$: there is $\sigma\in K^B$ with $\sum_{j\in B}\sigma_j\phi(j)=\sum_{j\in S}\phi(j)$ on $\mathcal L(3dQ)$.

Both facts hold as stated in the paragraph "Evaluation". "Full constant field $K$" (on the card, not in the manuscript's theorem) is what makes Riemann-Roch over $K$ apply.

#### 3. Toy model of the code facts (`scratch-D2/toy_code.py`)

Rational function field over $\mathbb F_q$, $Q=\infty$, $E$ = polynomials of degree at most $d=s+t-1$ (so $d-s-t=-1=2g-1$), $P=3d+1$, $S$ and $B$ the first $s+P$ field elements. For each case the script solves for $\sigma$, verifies the weight identity on all monomial triples of $E^3$, verifies that any $t$ columns of $\mathrm{ev}_B(U)$ have rank $t$, and counts exactly, for every support $\Sigma\subseteq B$, the vectors $c\in(K^\times)^\Sigma$ with $\sum_{j\in\Sigma}c_jw(j)=0$ for all $w\in U$ (inclusion-exclusion over subsets with ranks by Gaussian elimination). The acceptance probability of a fault pattern with support $\Sigma$ is that count over $(q-1)^{|\Sigma|}$.

| $q$ | $s$ | $t$ | $d$ | $P$ | zero weights | supports $\le t$ | max probability, larger supports | bound $(q-1)^{-t}$ |
|---|---|---|---|---|---|---|---|---|
| 8 | 1 | 1 | 1 | 4 | 0 | none accepted | $0.142857$ at size 2 | $0.142857$ |
| 8 | 1 | 2 | 2 | 7 | 0 | none accepted | $0.020408$ at size 3 | $0.020408$ |
| 16 | 1 | 2 | 2 | 7 | 0 | none accepted | $0.004444$ at size 3 | $0.004444$ |
| 16 | 2 | 2 | 3 | 10 | 0 | none accepted | $0.004444$ at size 3 | $0.004444$ |
| 16 | 1 | 3 | 3 | 10 | 0 | none accepted | $0.000296$ at size 4 | $0.000296$ |
| 16 | 2 | 3 | 4 | 13 | 1 | none accepted | $0.000296$ at size 4 | $0.000296$ |

So claims (ii) and (iii) hold in every toy case, and the bound $(q-1)^{-t}$ is attained exactly at supports of size $t+1$ (for larger supports the probability tends to $q^{-t}$). The constant $255^{-t}$ of the theorem cannot be improved by this argument, and it is not exceeded.

#### 4. Toy model of the whole circuit (`scratch-D2/toy_circuit.py`)

$K=\mathbb F_8$, $S=\{0\}$, $B=\{1,2,3,4\}$, $s=t=d=1$, $P=4$, one logical bit per register, $U=\{uX\}$, $\lambda(xyz)$ as $9$ products of binary forms, so $36$ CCZ resources with a $Z$-fault in $\mathbb F_2^3$ each. The script applies the multiplier $(-1)^{l_1l_2l_3+z\cdot l}$ of every resource to the data bits $l$ (the postselected injection), with $l$ computed from $a_jf(j)$, $b_jg(j)$, $\gamma_jh(j)$, sums over the $8^3$ values of the three $U$ registers, and compares the $8$ output amplitudes with the formula of the proof ($0$, or $Z^ec_1$ with $e$ read off from the fault forms at the lifted labels).

- (i) No fault: output exactly $c_1$ for every multiplier draw tested; the phase does not depend on $U$.
- (ii) Words supported on one transmitted point ($108$ single-bit words and $40$ random ones, two multiplier draws each): $296$ of $296$ rejected (output $0$).
- (iii) $150$ random words on all points and $360$ words on one register and at least two points: simulation equals prediction in every case; of the latter, $34$ accepted ($14$ with output $c_1$, $20$ with output $Z^ec_1$, $e\ne0$); the proof bounds the expected number of accepted ones by $360/7\approx51$.
- Superposition and twirl: for a state $\sum_z\alpha_zZ^zc_M$ over the $64$ words on six chosen resource bits and $16$ multiplier draws, the averages over all $64$ twirl signs of the squared parallel and orthogonal components equal $\sum_{z\in G_\mu}|\alpha_z|^2$ and $\sum_{z\in A_\mu\setminus G_\mu}|\alpha_z|^2$ to $4\cdot10^{-16}$ ($G_\mu$: words with output $c_1$; $A_\mu$: words with nonzero output). Draws with $|G_\mu|=2$ occur: a nonzero accepted word can give the ideal output, which only adds to the parallel mass.

#### 5. The proof in the manuscript's setting, re-derived

Notation: $M=27P$, $R=\chi_\delta(c_M)$, and $R\le\chi_\delta(T^{\otimes108P})$ by S47907 ($m=4M$). The case $\delta=0$ is included below ($p_0=1$).

(a) Input. Let $V$ be a span of $R$ stabilizer states with $\|P_Vc_M\|^2\ge1-\delta^2>0$ and $\psi=P_Vc_M/\|P_Vc_M\|$. In the orthonormal basis $Z^zc_M$, $z\in\mathbb F_2^{3M}$, write $\psi=\sum_z\alpha_zZ^zc_M$; then $p_0=|\alpha_0|^2=\|P_Vc_M\|^2\ge1-\delta^2$.

(b) Twirl. $T_b=CX^bC$ is Clifford (CCZ is in the third level of the hierarchy) and $T_bZ^zc_M=CX^bZ^z|{+}\rangle^{\otimes3M}=(-1)^{b\cdot z}Z^zc_M$. So $T_b\psi=\sum_z(-1)^{b\cdot z}\alpha_zZ^zc_M$, still in a span of $R$ stabilizer states.

(c) The circuit is linear. For fixed multipliers $\mu=(a_j,b_j)_j$ the circuit is one linear map $W_\mu$ on the resource space: tensor with $|{+}\rangle$ registers (three logical registers of $r$ bits, three $U$ registers in $\mathbb F_2$-coordinates) and zero ancillas, CNOT networks (the bits $A_q(a_jf(j))$, $B_q(b_jg_1(j))$, $C_q(\gamma_jh(j))$ are $\mathbb F_2$-linear in the register bits for fixed $\mu$; the lift is a $K$-linear section of $\mathrm{ev}_S$ composed with the $\mathbb F_2$-linear packing), CNOTs into the resource, the bra $\langle000|$ on every resource, and the bras $\langle{+}|$ on the $U$ registers. Each step sends a stabilizer state to a multiple of a stabilizer state or to zero. So $W_\mu T_b\psi$ has stabilizer rank at most $R$ for every $(b,\mu)$.

(d) One fault word. For a resource in the state $Z^zc_1$ and data bits $l$, CNOTs and $\langle000|$ give the factor $2^{-3/2}(-1)^{l_1l_2l_3+z\cdot l}$; a resource that is not used gives $\langle000|Z^zc_1\rangle=2^{-3/2}$. The scalar $\kappa$ collecting these factors and the register normalisations is the same for every word $z$, every $b$ and every $\mu$. This answers the normalisation question: one common rescaling. With the $27$-term formula, the word $z=(z_{j,q,i})$ adds on the first register the exponent $\sum_qz_{j,q,1}A_q(a_jf(j))=\ell_j(a_jf(j))$ with $\ell_j=\sum_qz_{j,q,1}A_q$, a form that depends on the word and on the fixed decomposition only; likewise $\ell'_j(b_jg_1(j))$ and $\ell''_j(\gamma_jh(j))$ with $\ell'_j=\sum_qz_{j,q,2}B_q$, $\ell''_j=\sum_qz_{j,q,3}C_q$. At a point with $\sigma_j=0$ nothing is applied and the word has no effect there. The ideal exponent is $\lambda\big(\sum_{j\in B}\sigma_jf(j)g_1(j)h(j)\big)=\lambda\big(\sum_{p\in S}f(p)g_1(p)h(p)\big)=\sum_{i\le r}x_iy_iz'_i$ by Section 2 and the packing, for every value of the $U$ registers.

(e) Projection of the $U$ registers. With $f=F_x+u_1$ ($F_x$ the lift), the amplitude at $(x,y,z')$ is $\kappa\,2^{-3r/2}(-1)^{\sum x_iy_iz'_i}(-1)^{\epsilon(x,y,z')}\prod_{\rho=1}^3\mathbb E_{u_\rho\in U}(-1)^{\chi_\rho(u_\rho)}$, where $\chi_1(u)=\sum_j\ell_j(a_ju(j))$ and $\epsilon$ is $\mathbb F_2$-linear. Each average is $1$ or $0$ according to whether the character is trivial on $U$. Hence $W_\mu Z^zc_M=\kappa\,v_{z,\mu}$ with $v_{z,\mu}=0$ or $v_{z,\mu}=Z^{e}c_r$ for some $e=e(z,\mu)\in\mathbb F_2^{3r}$: norm at most one, and either equal to $c_r$ or orthogonal to it. Writing $\ell_j=\mathrm{Tr}(\beta_j\,\cdot)$, $\chi_1$ is trivial on $U$ iff $\mathrm{Tr}\big(c\sum_j\beta_ja_jw(j)\big)=0$ for all $c\in K$, $w\in U$ ($U$ is a $K$-space), iff $\sum_j\beta_ja_jw(j)=0$ for all $w\in U$.

(f) Probability. If all forms of $z$ vanish at the active points, $v_{z,\mu}=c_r$ for every $\mu$. Otherwise take a register with a nonzero form and let $\Sigma\ne\emptyset$ be the set of active points where it is nonzero. The relevant multipliers ($a_j$, or $b_j$, or $\gamma_j=\sigma_j/(a_jb_j)$) are independent and uniform on $K^\times$ over $j$, so $(\beta_ja_j)_{j\in\Sigma}$ is uniform on $(K^\times)^\Sigma$. If $|\Sigma|\le t$: extend $\Sigma$ to $T'$ of size $t$ and pick $w\in U$ with $w(j_0)=1$ and $w=0$ on $T'\setminus\{j_0\}$; the condition gives $\beta_{j_0}a_{j_0}=0$, impossible. If $|\Sigma|>t$: fix $T'\subseteq\Sigma$ of size $t$ and condition on the multipliers outside $T'$; the same functions $w$ show that each $\beta_{j_0}a_{j_0}$, $j_0\in T'$, is determined, so the probability is at most $255^{-t}$. Hence $\Pr_\mu[v_{z,\mu}\ne0]\le255^{-t}$ for every word whose forms do not all vanish.

(g) Expectations. $W_\mu T_b\psi=\kappa\sum_z(-1)^{b\cdot z}\alpha_zv_{z,\mu}$. With $G_\mu=\{z:v_{z,\mu}=c_r\}\ni0$ and $A_\mu=\{z:v_{z,\mu}\ne0\}$, and $\mathbb E_b(-1)^{b\cdot(z+z')}=[z=z']$,
$$\mathbb E_b\,|\langle c_r,W_\mu T_b\psi\rangle|^2=\kappa^2\sum_{z\in G_\mu}|\alpha_z|^2\ge\kappa^2p_0,\qquad \mathbb E_b\,\|\text{orthogonal part}\|^2=\kappa^2\sum_{z\in A_\mu\setminus G_\mu}|\alpha_z|^2 .$$
The second identity does not need the vectors $v_{z,\mu}$ to be mutually orthogonal: the cross terms vanish by the twirl. Averaging over $\mu$ and using (f), the orthogonal mass is at most $\kappa^2(1-p_0)255^{-t}$.

(h) Branch selection. With $\rho=\frac{1-p_0}{p_0}255^{-t}\le a_\delta^2255^{-t}$, $\mathbb E_{b,\mu}[\mathrm{orth}^2-\rho\,\mathrm{par}^2]\le0$. If every $(b,\mu)$ with $\mathrm{par}>0$ had $\mathrm{orth}^2>\rho\,\mathrm{par}^2$, the expectation would be positive, because some branch has $\mathrm{par}>0$ ($\mathbb E\,\mathrm{par}^2\ge\kappa^2p_0>0$) and branches with $\mathrm{par}=0$ contribute $\mathrm{orth}^2\ge0$. So some branch has $\mathrm{par}>0$ and $\mathrm{orth}\le\sqrt\rho\,\mathrm{par}$; dividing $W_\mu T_b\psi$ by $\langle c_r,W_\mu T_b\psi\rangle$ gives a vector of rank at most $R$ within $a_\delta255^{-t/2}$ of $c_r$ (the output qubits are those of $c_r$ up to a permutation of qubits). This is the Statement.

### Minor remarks

1. The sentence "after averaging we have a distribution on whole error words" is shorthand. The input is the pure state $\sum_z\alpha_zZ^zc_M$ and a single word is not in the stabilizer span, so the argument must be the one in (g)-(h): linearity of $W_\mu$, vanishing of the cross terms under the twirl, then one fixed pair $(b,\mu)$. The manuscript's last paragraph says this in one line; the two expectation identities deserve to be displayed.
2. "If all forms vanish the output is ideal" is used with nonzero words too (the $27$ forms on $\mathbb F_2^8$ are dependent), and a word whose forms do not vanish can be accepted with output $c_r$ ($e=0$). Both cases only increase the parallel mass; the bound "at least $p_0$" is right, but "the squared mass along $c_r$ is $p_0$" would not be.
3. "Each word gives a vector of norm at most one" is true in the stronger form $v_{z,\mu}\in\{0\}\cup\{Z^ec_r\}$, which is also what makes the split into parallel and orthogonal parts exact.
4. The manuscript's Theorem `transfer` omits "full constant field $K$" and "places of degree one"; the card has both. The manuscript's "The tower input" indexes $u=16^i$ by the degree over the rational base, the card S47909 by $u=16^{i-1}$; no conflict.
5. The existence of the section and $t\le P$ are implicit; both follow from the surjectivity statement.
6. In the toy model the bound $(q-1)^{-t}$ is attained at supports of size $t+1$, so the factor $255^{-t/2}$ is the true strength of this test.
7. The card's Evidence cites `verify_projector.py` for the field facts; I did not open it and re-derived them in `scratch-D2/field_check.py`.

### Verdict

Verdict: Correct

# 06-referee-s47911

## Referee report: S47911 (rank $2^{m/3000}$ at fidelity $2^{-m/3000}$)

Referee D2, fresh context, 2026-12-13. I did not write the proof, and I read no other referee file, no other `scratch-*` directory and not `verify_projector.py`.

### Statement judged

Assume a positive answer to S47901. Then for every $m\ge1$ and every nonzero $m$-qubit vector $v$ with
$$\frac{|\langle T^{\otimes m},v\rangle|^2}{\|v\|_2^2}\ge2^{-m/3000},$$
the stabilizer rank of $v$ is at least $2^{m/3000}$. Consequently $\chi_\delta(T^{\otimes m})\ge2^{m/3000}$ whenever $0\le\delta<1$ and $1-\delta^2\ge2^{-m/3000}$. In particular S41800 and S43620 hold.

Proof judged: `projector-paper.tex`, Theorem `thm:fixed` and the subsection "Fixed error without a rounding loss".

### Taken as given

- S47901: open; not judged.
- S47906, Statement exactly as on its card (under S47901, for every sequence $\epsilon_k\ge0$ with $\epsilon_k=o(2^{-0.10175k}/k)$: $\liminf_k\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$). Refereed by someone else.
- S47909 (literature card), Statement as on its card.
- S47910 (refereed by me in `referees.md#06-referee-s47910`), S41577 (sealed, refereed: $\chi_\delta(T^{\otimes m})$ nondecreasing in $m$), S0001, S0040.
- Statements of S41800 and S43620 as sealed.

### Checks

1. Parameters (`scratch-D2/params.py`, exact integers, $u=16^i$, $i=1,\dots,8$, and by hand for general even $u$). $r=130u$; $s=\lceil130u/4\rceil=65u/2$ ($u$ even); $t=9u/2$; $d=32u+s+t-1=69u-1$; $P=3d+1=207u-2$; $s+P=239.5u-2\le240u$; $N=108P=22356u-216$. $r,t\ge1$ are integers.

2. The function field. S47909 at index $i+1$ gives, for $u=16^i$, genus at most $16(u-1)\le16u$, at least $240u+1$ places of degree one, full constant field $\mathbb F_{256}$. These are the hypotheses of S47910 on $u$; the tower is used at levels $i+1\ge2$ only.

3. Tensor power. Let $v\ne0$ have rank $R$ and squared fidelity $f\ge2^{-m/3000}$ (so $0<f\le1$). For $j=\lceil N/m\rceil$, $v^{\otimes j}$ is a nonzero vector on $mj\ge N$ qubits of rank at most $R^j$ and squared fidelity $f^j$ with $T^{\otimes mj}$; the distance from $T^{\otimes mj}$ to its line is $\delta=\sqrt{1-f^j}<1$. So $\chi_\delta(T^{\otimes mj})\le R^j$, and by S41577 $\chi_\delta(T^{\otimes N})\le\chi_\delta(T^{\otimes mj})\le R^j$.

4. Error reduction. S47910 with these parameters: $\chi_\epsilon(c_r)\le\chi_\delta(T^{\otimes N})\le R^j$, $\epsilon=a_\delta255^{-t/2}$, and $a_\delta=\sqrt{(1-f^j)/f^j}\le f^{-j/2}\le2^{mj/6000}$, $255^{-t/2}=255^{-9u/4}$. With $mj<N+m$: $\log_2\epsilon\le\bar e_i:=(22356u-216+m)/6000-\tfrac94u\log_2255$.

5. First inequality. $\tfrac94\log_2255-\tfrac{22356}{6000}=17.987295-3.726=14.261295>13.2275=0.10175\cdot130$. Hence $\bar e_i+0.10175\,r+\log_2r\le-1.0338\,u+\log_2(130u)+m/6000\to-\infty$ as $i\to\infty$ with $m$ fixed. (For $m=1$ this is already $-5.55$ at $i=1$; for $m=10^9$ it is positive up to $i=4$ and negative from then on; only the limit matters.)

6. Legitimacy of the appeal to S47906. Fix $m$. Define $\epsilon_k=2^{\bar e_i}$ if $k=130\cdot16^i$ for some $i\ge1$ and $\epsilon_k=0$ otherwise. This is one nonnegative sequence defined for every $k$, it depends on $m$ only (not on $v$, $R$ or $f$), and $\epsilon_k=o(2^{-0.10175k}/k)$ by step 5. S47906 gives $\liminf_{k\to\infty}\log_2\chi_{\epsilon_k}(c_k)/k\ge0.0582$ over all $k$, hence along the subsequence $k=130\cdot16^i$. So the fact that the construction only produces a subsequence of lengths does not matter. Since $\epsilon\le\epsilon_{r}$ at $r=130u$ and $\chi$ is nonincreasing in the error, $\log_2\chi_{\epsilon_r}(c_r)\le\log_2\chi_\epsilon(c_r)\le j\log_2R$.

7. The limit. $j\log_2R\ge(0.0582-o(1))\,130u$ and $j\le N/m+1\le22356u/m+1$, so
$$\log_2R\ \ge\ \frac{(0.0582-o(1))\,130u}{22356u/m+1}\ \xrightarrow[i\to\infty]{}\ \frac{130\cdot0.0582}{22356}\,m=0.000338433\,m .$$
$R$, $m$ are fixed, so $\log_2R\ge0.000338433\,m$. Exactly, $130\cdot\frac{582}{10000}/22356>\frac1{3000}$ (checked with rationals; $0.00033843>0.00033333$). The limit gives a non-strict inequality with the larger constant, and the comparison of constants is strict, so $\log_2R>m/3000$ for every $m\ge1$, including $m=1$ (there it says $R\ge2$, which is right: a rank-one $v$ has fidelity at most $\cos^2(\pi/8)<2^{-1/3000}$). There is no "sufficiently large $m$": the asymptotic input is used along $i\to\infty$.

8. "Consequently". If $0\le\delta<1$, $1-\delta^2\ge2^{-m/3000}$ and $V$ is a span of $\chi_\delta(T^{\otimes m})$ stabilizer states with $\|P_VT^{\otimes m}\|^2\ge1-\delta^2$ (S0040), then $v=P_VT^{\otimes m}\ne0$ has squared fidelity $\|P_VT^{\otimes m}\|^2\ge2^{-m/3000}$, so $\chi_\delta(T^{\otimes m})\ge\chi(v)\ge2^{m/3000}$.

9. S41800 (constants $0<\delta<1$, $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$). Take $\delta=\frac12$: $1-\delta^2=\frac34\ge2^{-n/3000}$ for $n\ge1246$, and $2^{n/3000}\ge n^3$ for $n\ge155194$. Literal with $\epsilon=1$.

10. S43620 ($\theta=\log_2(1/\cos^2\frac\pi8)=0.22845$, $\delta_m=2^{-cm/2-1}$, constants $\epsilon>0$, $0<c<\theta$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for large $m$). For any $c\in(0,\theta)$, $\delta_m\le\frac12$, so $\chi_{\delta_m}(T^{\otimes m})\ge2^{m/3000}>m^{2.5}$ for large $m$. Literal, strict, with $\epsilon=\frac12$.

11. Fields. `uses` lists S41577, S47906, S47909, S47910 and the definitions: all are used, nothing else is. `assumes: [S47901]`, `concludes: [S41800, S43620]` match.

### Minor remarks

1. The manuscript's proof says "this is $o(2^{-0.10175r}/r)$ for fixed $m$ as $i\to\infty$" and "the CCZ estimate ... along these lengths". The extension of the error sequence by $0$ off the subsequence (step 6) should be said, since the first theorem is stated for sequences indexed by all $k$.
2. The manuscript's abstract says "for all sufficiently large $m$" while Theorem `thm:fixed` and the card hold for every $m\ge1$; the abstract undersells the theorem. Conversely the theorem in the manuscript assumes "the tower estimates"; on the card this is the dependency S47909, a literature card whose Evidence says the 1996 paper was not opened. The effective status of S47911 is therefore conditional on S47909 as well as on S47906 and S47901. (From memory the genus formula and the count $(q^2-q)q^{n-1}$ of completely split places quoted on S47909 agree with Garcia-Stichtenoth 1996, and $16(u-1)$ follows from them at every level, with equality at level one; this is not a check of the source.)
3. The proof shows the strict inequality $R>2^{m/3000}$, and in fact $R\ge2^{0.000338m}$, slightly more than stated.
4. The card's Evidence cites `verify_projector.py` for the two numerical inequalities; I recomputed them independently: $14.261295>13.2275$ and $0.00033843>1/3000$.
5. The card notes that a card settling S41800 needs two independent referees; this report is one.

### Verdict

Verdict: Correct
