# Round 59, line 18: does TG$'$ need the tower structure of $\Psi$?

Status: DONE. **Uniform capped TG (UTG, S39261) is neither refuted nor proved. No base $\Psi$ of known rank absorbs $W_m$, and every instance that can currently be decided satisfies UTG.** TG$'$ is not proved; the window is unchanged.

PROVED:
- UTG holds uniformly below $m^{4/3}2^{-C\sqrt{\log m}}$ (S39260, NORM-BASED, from S38760).
- UTG is equivalent to its subspace form. So a refutation that needs no rank lower bound beyond dimension is a *linear absorption* (S39262).
- UTG $\Rightarrow$ TG$'$ (S39263). Through $T$-powers and S0302, UTG also gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ directly, with no tower. So a proof uniform in $\Psi$ is a direct proof of the goal at exactly goal strength. The cap is what keeps it from being too strong (S39264).
- Single-block bases $W_M$ (S39265, S39266).
  - UTG holds there whenever $\lceil M/2\rceil\le m^22^{-C\sqrt{\log m}}$, by running the descent along the big block.
  - It holds for every $M$ if $\lambda(3)>\frac12$ or if S0338 holds.
  - A refutation at $W_M$ would refute S0338.
- Absorbers are closed under rank-preserving maps on $R$. Dense generic subspaces are the easiest to absorb. Absorbing factors must lie in the window (S39267).
- Smallest generic case: $\chi(W_3\otimes\psi)=4$ for a generic qubit $\psi$.

OPEN: GTG (S39268), the generic slice of UTG, $\mathcal S(W_m\otimes\mathbb C^{2^n})$ against $2^n$.

Cards S39260–S39268 are in `cards-18/`; S39269–S39299 are unused. No Bash.

## 0 Inputs read

- Round 59: `00-brief-wave3.md`, `00-brief.md`, `README.md` (full); `04-calibration-adversary.md` (full, in particular §1.1, §1.2(a), §1.5); `05-referee-04.md` (full, in particular §1.2 and §1.5(c)); `12-large-m-scalars.md` (full: S39060, S39063, S39064); `15-referee-12.md` (full: the $W_3^{\otimes b}$ repair, $b\approx2.41\log_2m$); `cards-05/S38760` (full).
- Round 58: `08-referee-03.md` lines 1–130 (generalized RB with $q_\phi$, check (b) $\chi(T^{\otimes2})=\chi(T)$, check (f) on uniformity).
- Round 57: `cards-16/S38190` (TG$'$, full; check (5)).
- Ledger: `INDEX.md` rows 1–40 and 160–219; cards S0335 (spanning number = generic rank) and S0302 (exact transfer, a postselected stabilizer map) in full. Rows used as stated: S0030 ($\chi(W_n)=\lceil n/2\rceil$), S0300/S0301 (definitions of $\mathcal S$, $\gamma$, $c^{**}$), S0317, S0318, S0321, S0338 ($c^*_2>0$, equivalently $c^{**}>0$), S0350 ($\lambda(a)=\lim_b\gamma(a,b)/b$ exists, $c^{**}=\inf_a\lambda(a)/a$, $\frac12\le\lambda(3)\le\frac56$), S0005–S0017 (small $T$-ranks).
- Not read: `01-linear-merge-law.md` (S38608 is used only as the brief states it), lines 09–11 and 13–17 of round 59, round 57 S37700 itself (used through S38760 only).
- Notation:
  - $C$ is the new block ($m$ qubits) and $R$ the rest ($n$ qubits). $\Phi=W_m\otimes\Psi$, $g=\chi(\Psi)$, $K=\chi(\Phi)$.
  - A map is *admissible* if it sends stabilizer states to stabilizer states or $0$, up to scalars.
  - $\mathcal S(U)$ is the spanning number of a subspace (S0300), and $\gamma(a,b)=\chi(W_a\otimes W_b)$.
  - $W_m=\sum_i|e_i\rangle$, unnormalized.

## 1 Claims

### 1.1 Setting and the uniform statement UTG

**Definition (UTG$(\delta,\epsilon,m_0)$; card S39261).** For every integer $m\ge m_0$, every finite qubit set $R$, and every $\Psi\ne0$ on $R$ with $\chi(\Psi)<m^{2+\epsilon}$,
$$\chi(W_m\otimes\Psi)\ \ge\ \min\{(1+\delta)\chi(\Psi),\ m^{2+\epsilon}\}.$$
The brief's "uniform capped TG" is the restriction to $\chi(\Psi)\in[m^{4/3},m^{2+\epsilon})$. By S39260 (§1.2), the part below $m^{4/3}2^{-C_\delta\sqrt{\log m}}$ is a theorem. So UTG and the brief's form differ only on the subpolynomial sliver $[m^{4/3}2^{-C_\delta\sqrt{\log m}},m^{4/3})$, and I state UTG for all $\Psi$ below the cap.

**Three elementary facts (PROVED).**
- (F1) *UTG $\Rightarrow$ TG$'$ with the same $(\delta,\epsilon,m_0)$* (card S39263).
  - Take $\Psi=W_m^{\otimes j}$. If $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, UTG is the TG$'$ inequality.
  - Otherwise $\chi(W_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, by contracting the new block with $\langle e_1|$.
  - The $j$-range of TG$'$ is irrelevant.
- (F2) *Heredity.* For $l\le m$, $\langle0|^{\otimes(m-l)}$ on $m-l$ qubits of $C$ maps $W_m$ to $W_l$. So $\chi(W_l\otimes\Psi)\le\chi(W_m\otimes\Psi)$, and a base that absorbs $W_m$ (that is, $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$) absorbs every $W_l$ with $l\le m$, in particular $W_3$.
- (F3) *Closure* (card S39267(a)).
  - Let $F$ be admissible on $R$ with $\chi(F\Psi)=\chi(\Psi)$. Then $(I_C\otimes F)$ is admissible, so $\chi(W_m\otimes F\Psi)\le\chi(W_m\otimes\Psi)$.
  - Hence if $\Psi$ absorbs $W_m$, so does $F\Psi$.
  - Rank-preserving contractions, Pauli projections and Cliffords on $R$ preserve absorbers.

**What "uniform" can and cannot mean.**
- The uncapped uniform law, $\chi(W_m\otimes\Psi)\ge(1+\delta)\chi(\Psi)$ for all $\Psi$, at one fixed $m=m_0$, would give $\chi(T^{\otimes4(m_0-1)i})\ge(1+\delta)^i$ by S0302 (see §1.4). That is an exponential lower bound, the flag of S38190 check (5).
- The capped law UTG gives only $N^{2+\epsilon}$ (S39264). So the cap is exactly what places UTG at goal strength.
- The transfer barrier S39064 does not apply to UTG. That barrier replaces the *block* $W_m$ by a scalar-matched block ($T^{\otimes k}$ or $W_3^{\otimes b}$). UTG keeps the block equal to $W_m$ and quantifies over the *base*.
- What S39064 still says about UTG is that a proof of UTG cannot use only the scalars $(\nu,F,\xi,P_4)$ of the block. A scalar-only proof would apply verbatim to the block $W_3^{\otimes b}$ and give $2^{c\sqrt N}$ for $T$.

### 1.2 Uniform growth below $m^{4/3}$ (S39260)

**Theorem 1 (PROVED, NORM-BASED; card S39260).** For every $\delta>0$ there are $C=C(\delta)$ and $m_0=m_0(\delta)$ such that, for all $m\ge m_0$ and every $\Psi\ne0$ (any number of qubits) with $\chi(\Psi)\le m^{4/3}2^{-C\sqrt{\log m}}$, we have $\chi(W_m\otimes\Psi)\ge(1+\delta)\chi(\Psi)$.

*Proof.* This is the stall form of line 04 §1.2(a), which referee 05 §1.2 checked, written for an arbitrary base.
- Suppose $K=\chi(W_m\otimes\Psi)<(1+\delta)g$, and let $T$ be optimal. Then $T$ is linearly independent with $K$ terms, and $K\le\frac{mg}4$ once $m\ge4(1+\delta)$.
- S38760 (stated for every $\Psi$) gives an admissible $F$ with $F\Phi=2^{-s}\Psi$ that kills at least $\frac{m^2g}{32KD_K}$ terms.
- The nonzero images span a multiple of $\Psi$, so at least $g$ terms survive. Hence kills $\le K-g<\delta g$.
- Combining: $m^2<32\delta(1+\delta)\,g\,D_K$.
- $D_K\le((1+\delta)g)^{1/2}2^{C_1\sqrt{\log(mg)}}$, since $\Lambda$ is increasing and $\Lambda(N)=N^{1/2}2^{O(\sqrt{\log N})}$; the $\log m$ factors are $2^{O(\log\log m)}$.
- So $g^{3/2}\ge m^2\,2^{-C_1\sqrt{\log(mg)}}/(32\delta(1+\delta)^{3/2})$.
- For $g\le m^{4/3}2^{-C\sqrt{\log m}}$ we have $\log(mg)\le\frac73\log m$. The right side then exceeds $g^{3/2}$ once $C>2C_1$ and $m\ge m_0(\delta)$. Contradiction. $\square$

*Reading.* The descent reads only two things: the vanishing of $\Phi$ where the new block has weight $\ge2$, and $\langle e_i|_C\Phi=\Psi$ for every $i$ (block reach). Every $W_m\otimes\Psi$ has both. So the only proved growth mechanism in the program is already uniform in $\Psi$. The tower structure of $\Psi$ enters no known proof of TG$'$ below $m^{4/3}$, and no proof at all above it.

### 1.3 Subspace form and linear absorption (S39262)

Line 04 §1.5(c) proved $\chi(W_m\otimes\Psi_{\rm gen})=\mathcal S(W_m\otimes\mathbb C^{2^n})$ for generic $\Psi$. The same argument works for every subspace, and it gives an exact reformulation of UTG.

**Theorem 2 (PROVED; card S39262).** Fix $(\delta,\epsilon,m_0)$. UTG holds if and only if **SUTG** holds: for every $m\ge m_0$, every finite $R$, and every subspace $Q\subseteq\mathbb C^{\mathbb F_2^R}$ with $0<\mathcal S(Q)<m^{2+\epsilon}$,
$$\mathcal S(W_m\otimes Q)\ \ge\ \min\{(1+\delta)\mathcal S(Q),\ m^{2+\epsilon}\}.$$
Moreover, for every such $Q$ there is a $\psi\in Q$ with $\chi(\psi)=\mathcal S(Q)$ and $\chi(W_m\otimes\psi)=\mathcal S(W_m\otimes Q)$.

*Proof.*
- SUTG $\Rightarrow$ UTG: take $Q=\mathbb C\Psi$. Then $\mathcal S(\mathbb C\Psi)=\chi(\Psi)$ and $\mathcal S(W_m\otimes\mathbb C\Psi)=\chi(W_m\otimes\Psi)$.
- Common generic point. By S0335, $\chi(\psi)=\mathcal S(Q)$ for all $\psi\in Q$ outside a finite union $\mathcal E_1$ of proper subspaces of $Q$. The map $\psi\mapsto W_m\otimes\psi$ is a linear isomorphism $Q\to W_m\otimes Q$. Applying S0335 to $W_m\otimes Q$ and pulling back gives a second finite union $\mathcal E_2$ of proper subspaces of $Q$ outside which $\chi(W_m\otimes\psi)=\mathcal S(W_m\otimes Q)$. A complex vector space is not a finite union of proper subspaces, so some $\psi\in Q\setminus(\mathcal E_1\cup\mathcal E_2)$ exists.
  - Alternatively, use the field argument of referee 05 §1.5(c): coefficients linearly independent over the field generated by $\mathbb Q(\zeta_8)$ and the coordinates of a basis of $Q$.
- UTG $\Rightarrow$ SUTG: apply UTG to that $\psi$; its rank is $\mathcal S(Q)<m^{2+\epsilon}$. $\square$

**Corollary 2a (linear absorption; PROVED).** Suppose that for some $m\ge m_0$ there are a finite set $T$ of stabilizer states on $C\cup R$ and a subspace $Q$ with $W_m\otimes Q\subseteq\mathrm{span}\,T$ and $|T|<\min\{(1+\delta)\dim Q,\ m^{2+\epsilon}\}$. Then UTG$(\delta,\epsilon,m_0)$ fails at a generic $\psi\in Q$.
- Proof: $\mathcal S(Q)\ge\dim Q>\frac{|T|}{1+\delta}\ge\frac{\mathcal S(W_m\otimes Q)}{1+\delta}$, and $\mathcal S(Q)\le\mathcal S(W_m\otimes Q)\le|T|<m^{2+\epsilon}$ (the first inequality by contraction with $\langle e_1|_C$).
- No rank lower bound beyond dimension is needed.
- Conversely, every refutation of UTG is a pair $(T,Q_T)$, with $Q_T=\{\psi:W_m\otimes\psi\in\mathrm{span}\,T\}$, satisfying $|T|<(1+\delta)\,\mathcal S(Q_T)$. A refutation certified by dimension alone is exactly a linear absorption, $|T|<(1+\delta)\dim Q_T$.

**Corollary 2b (generic slice).** UTG implies **GTG** (S39268): $\mathcal S(W_m\otimes\mathbb C^{2^n})\ge\min\{(1+\delta)2^n,m^{2+\epsilon}\}$ for all $m\ge m_0$ and all $n$. Take $Q=\mathbb C^{2^n}$, with $\mathcal S(Q)=2^n$.

*Reading.* Three facts locate the refutable part of UTG:
- every lower bound on $\chi$ in the window is either dimension or something proved far from tight;
- the only exact rank families in the window are $W_M$ (§1.5) and generic points of dimension-tight subspaces;
- a refutation needs $\chi(\Psi)$ to within the factor $1+\delta$.

So the only refutations reachable with current technology are linear absorptions, or $W_M$ in the sliver of §1.5. This reading is SKETCH (a statement about available tools, not a theorem).

### 1.4 Consequences for $T$ (S39264)

**Theorem 3 (PROVED; card S39264).** Let UTG$_T(\delta,\epsilon,m_0)$ be UTG restricted to bases $\Psi=T^{\otimes k}$, $k\ge0$. Then there are $c,N_0>0$, depending on $(\delta,\epsilon,m_0)$, such that $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ for all $N\ge N_0$. In particular UTG $\Rightarrow$ S0023, without the tower and without S38191.

*Proof.*
- *Transfer.* By the Description of S0302, its proof is a postselected stabilizer map $F_m$ (Cliffords, Pauli projectors, ancillas, contractions) with $F_m(|{+}\rangle^{\otimes m}\otimes T^{\otimes a_m})=\kappa W_m$, where $\kappa\ne0$ and $a_m=4(m-h(m))\le4m-4$. Then $F_m\otimes I_R$ is admissible, and projection monotonicity gives
$$\chi(W_m\otimes\Psi)\le\chi(T^{\otimes a_m}\otimes\Psi)\quad\text{for every }\Psi.$$
- *Step.* Put $X_k=\chi(T^{\otimes k})$. It is nondecreasing, since $\langle0|$ on one copy maps $T^{\otimes(k+1)}$ to a nonzero multiple of $T^{\otimes k}$. If $X_k<m^{2+\epsilon}$ with $m\ge m_0$, UTG$_T$ gives $X_{k+a_m}\ge\min\{(1+\delta)X_k,m^{2+\epsilon}\}$.
- *Adaptive block size.* Start at $k=0$ ($X_0=1$). At the current $X=X_k$, choose $m$ minimal with $m\ge m_0$ and $m^{2+\epsilon}\ge(1+\delta)X$. Then $X_{k+a_m}\ge(1+\delta)X$, at cost $a_m\le4m\le4\big(m_0+1+((1+\delta)X)^{1/(2+\epsilon)}\big)$.
- *Counting.* Each step multiplies $X$ by at least $1+\delta$, so at most one step starts in each level $[(1+\delta)^j,(1+\delta)^{j+1})$. The step starting in level $j$ costs at most $4(m_0+1)+4(1+\delta)^{(j+2)/(2+\epsilon)}$. Reaching $X\ge Y$ therefore costs $N(Y)\le C_1\log Y+C_2Y^{1/(2+\epsilon)}$ qubits, a geometric sum.
- Monotonicity of $X$ turns $X_{N(Y)}\ge Y$ into $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$. $\square$

**Readings.**
1. *Goal strength, not more.* UTG yields exactly the exponent $2+\epsilon$ for $T$, with no log loss. This is the strength of S0023 and of TG$'$ via S38191. The cap is essential: without it, one fixed $m=m_0$ gives $\chi(T^{\otimes4(m_0-1)i})\ge(1+\delta)^i$, an exponential bound (S38190 check (5)).
2. *Is a uniform proof circular?* It is not excluded by anything proved. But a proof of TG$'$ that never uses the tower structure of $\Psi$ proves UTG$_T$, hence the goal for $T$ directly, with towers as a dispensable intermediate.
   - So TG$'$ is a genuine reduction only to the extent that its proof uses $\Psi=W_m^{\otimes j}$.
   - In the brief's terminology UTG$_T$ is the $W$-block, $T$-base analogue of the circular $T$-analogue of TG$'$. It is a $T$-statement of goal strength.
3. *Contrapositive.* If $\chi(T^{\otimes k})\le Ck^{c}$ for all $k$ with some $c<2+\epsilon$, then UTG$_T(\delta,\epsilon,m_0)$ fails for every $\delta$ and $m_0$. In a polynomial-rank world, $T$-powers absorb $W_m$, because $a_m=O(m)$ extra $T$'s cost a factor $(1+O(m/k))^c$, and $k$ ranges up to $m^{(2+\epsilon)/c}\gg m$.
4. *Calibration with $T\otimes T$.* UTG's block is $W_m$ with $m\ge m_0$, never $T$. So $\chi(T^{\otimes2})=\chi(T)$ and $\chi(T^{\otimes6})=\chi(T^{\otimes5})$ (S0011) are irrelevant to it.
   - The known small $T$-ranks are far below any window: $\chi(T^{\otimes k})\le9<m^{4/3}$ for $k\le7$ and $m\ge6$.
   - UTG$_T$ is consistent with every known bound on $\chi(T^{\otimes k})$: QPG $2^{0.3963k}$ above, $\Omega(k^2/\log k)$ below.

### 1.5 Single-block bases $W_M$ (S39265, S39266)

$\Psi=W_M$ is the one non-tower base in the window whose rank is known exactly, $\chi(W_M)=\lceil M/2\rceil$ (S0030). UTG at $W_M$ reads $\gamma(m,M)\ge(1+\delta)\lceil M/2\rceil$ for $2m^{4/3}\lesssim M<2m^{2+\epsilon}$. This is an unbalanced second-layer question, and the descent can be run along the *big* block.

**Theorem 4 (re-rooted descent; PROVED, NORM-BASED; card S39265).** There is an absolute $C_0$, and for every $\delta>0$ an $m_1(\delta)$, such that for all $m\ge m_1$ and all $M\le m^22^{-C_0\sqrt{\log m}}(1+\delta)^{-5}$:
$$\gamma(m,M)\ \ge\ (1+\delta)\lceil M/2\rceil .$$
More generally $\gamma(m,M)\ge\min\{\frac{Mm}8,\ (M^2m)^{2/5}2^{-C_0\sqrt{\log(mM)}}\}$ for $M\ge m\ge8$.

*Proof.*
- If $M<m$: here $\lceil M/2\rceil\le\frac m2\le m^{4/3}2^{-C\sqrt{\log m}}$, so Theorem 1 with $\Psi=W_M$ applies.
- Let $M\ge m\ge8$, $K=\gamma(m,M)$, $T$ optimal, and $g'=\chi(W_m)=\lceil m/2\rceil$.
- If $K>\frac{Mg'}4\ge\frac{Mm}8$: then $K\ge(1+\delta)M\ge(1+\delta)\lceil M/2\rceil$ for $m\ge8(1+\delta)$.
- Otherwise apply S38760 with the new block $W_M$ (block size $M$) and base $W_m$. This is legitimate because $W_m\otimes W_M=W_M\otimes W_m$ up to relabelling, and S38760 holds for every base.
  - It kills at least $\frac{M^2g'}{32KD'_K}$ terms, with $D'_K=2(\Lambda(K)+\log_2(2M)+1)(2+\ln(2M))+2$.
  - Kills $\le K$, so $K^2D'_K\ge\frac{M^2m}{64}$.
- Suppose $K<(1+\delta)\lceil M/2\rceil\le(1+\delta)M$. Then $D'_K\le((1+\delta)M)^{1/2}2^{C_1\sqrt{\log M}}$, and so $(1+\delta)^{5/2}M^{1/2}2^{C_1\sqrt{\log M}}>\frac m{64}$, i.e. $M>m^22^{-2C_1\sqrt{\log M}-12}(1+\delta)^{-5}$.
- With $M\le m^2$ we have $\sqrt{\log M}\le1.5\sqrt{\log m}$. So this contradicts the hypothesis on $M$ once $C_0\ge3C_1+1$ and $m\ge m_1$. The general bound is the same computation without the assumption on $K$. $\square$

So UTG at $W_M$ is **open only in the sliver** $\lceil M/2\rceil\in[m^22^{-C_0'\sqrt{\log m}},\ m^{2+\epsilon})$, where $C_0'$ absorbs the factor $(1+\delta)^5$. At $M=m^2$ the re-rooted bound is $(m^5)^{2/5-o(1)}=M^{1-o(1)}$, short of $\frac{1+\delta}2M$ only by the subpolynomial factor.

**Theorem 5 (slopes; PROVED, elementary; card S39266).** Recall $\lambda(a)=\lim_b\gamma(a,b)/b$ and $c^{**}=\inf_a\lambda(a)/a$ (S0350).
- (a) $\gamma(a,b)\ge\lambda(a)\,b$ for all $a,b$, and $\lambda(a)\ge\lambda(3)$ for $a\ge3$.
- (b) If $\lambda(3)>\frac12$, then for every $\delta<2\lambda(3)-1$ there is $M_0$ such that $\gamma(m,M)\ge(1+\delta)\lceil M/2\rceil$ for all $m\ge3$ and $M\ge M_0$. That is UTG at every single-block base, uncapped.
- (c) If $c^{**}>0$ (S0338), then $\gamma(m,M)\ge c^{**}mM\ge(1+\delta)\lceil M/2\rceil$ for all $M\ge1$ and $m\ge\frac{2(1+\delta)}{c^{**}}$.
- (d) Suppose that for infinitely many $m$ there is $M_m\ge m$ with $\gamma(m,M_m)<(1+\delta)\lceil M_m/2\rceil$. Then $\lambda(3)\le\frac{1+\delta}2$ and $c^{**}=0$. So S0338 is false, and if this happens for every $\delta>0$, then $\lambda(3)=\frac12$.

*Proof.*
- (a) Subadditivity: $W_{b+b'}=W_b\otimes|0^{b'}\rangle+|0^b\rangle\otimes W_{b'}$, so $\gamma(a,b+b')\le\gamma(a,b)+\gamma(a,b')$. By Fekete's lemma $\lambda(a)=\inf_b\gamma(a,b)/b$. Monotonicity in $a$: $\langle0|^{\otimes(a-3)}$ maps $W_a$ to $W_3$.
- (b) $\gamma(m,M)\ge\lambda(3)M\ge(1+\delta)\frac{M+1}2$ once $M(2\lambda(3)-1-\delta)\ge1+\delta$.
- (c) $\gamma(m,M)\ge\lambda(m)M\ge c^{**}mM$.
- (d) $\lambda(3)\le\lambda(m)\le\gamma(m,M_m)/M_m<(1+\delta)\frac{M_m+1}{2M_m}\le(1+\delta)\frac{m+1}{2m}$. Let $m\to\infty$ along the sequence for the first claim. Also $c^{**}\le\lambda(m)/m\le\frac{1+\delta}m\to0$. $\square$

*Reading.* A refutation of UTG at a single block is as expensive as refuting the milestone conjecture S0338. It also needs a new construction with slope near $\frac12$ at block size $m\to\infty$: the known constructions have $\lambda(3^j)\le\frac{3^j}4+O(1)$ (S0350), far above $\frac12$. Re-rooting is also what the tower lacks: in $W_m^{\otimes j}$ every block has the same size, so running the descent along another block gives nothing new.

### 1.6 Magic-like bases, absorbing factors, skeletons (S39267)

**(a) $T$-powers (PROVED, elementary).**
- In the window, $\chi(T^{\otimes k})\in[m^{4/3},m^{2+\epsilon})$ forces two bounds on $k$:
  - $k\ge\frac{4\log_2m}{3\cdot0.3963}\approx3.36\log_2m$, by QPG (S0006);
  - $k\le m^{1+\epsilon/2+o(1)}$, by the published $\Omega(k^2/\log k)$.
- A refutation at $T^{\otimes k}$ needs a certified lower bound $L(k)\le\chi(T^{\otimes k})$ with $\chi(W_m\otimes T^{\otimes k})<(1+\delta)L(k)$. That forces $\chi(T^{\otimes k})\le\chi(W_m\otimes T^{\otimes k})<(1+\delta)L(k)$.
- Every known lower bound has $L(k)\le k^{2+o(1)}$: exact values stop at $k=6$, and S0017 gives $\chi(T^{\otimes7})\ge7$.
- So a refutation at infinitely many $T$-powers certified by known lower bounds would give $\chi(T^{\otimes k})<(1+\delta)k^{2+o(1)}$ infinitely often, refuting S0023.
- Refuting UTG at $T$-powers with current tools is therefore at least as hard as refuting the goal. This is consistent with Theorem 3.

**(b) $W_3$-towers (PROVED, elementary).** Suppose $W_3^{\otimes b}$ absorbs $W_m$. By heredity (F2), $\chi(W_3^{\otimes(b+1)})\le\chi(W_m\otimes W_3^{\otimes b})<(1+\delta)\chi(W_3^{\otimes b})$. So **a $W_3^{\otimes b}$ refutation is a $W_3$-tower stall at a height $b$ with $\chi(W_3^{\otimes b})\ge m^{4/3-o(1)}$** (Theorem 1).
- Known exact values are only $\chi(W_3)=2$ and $\chi(W_3^{\otimes2})=\gamma(3,3)=3$ (S0321).
- Uncapped $W_3$-tower growth would give $\chi(T^{\otimes(12b-4)})\ge(1+\delta)^b$ (S3796 with S0302, as in referee 15 §1.5). So the converse "$W_3$-towers never stall" is a $T$-type statement, far beyond the goal.
- The scalar match of S39064 (repair: $b\approx2.41\log_2m$) concerns $W_3^{\otimes b}$ as a *block*. As a *base* the scalars play no role: Theorem P(b) of S39063 is an identity for every base.

**(c) Absorbing factors (PROVED; card S39267(b),(c)).** Let $\Psi=X\otimes Y$ on disjoint registers.
- If $\chi(W_m\otimes X)\le(1+\delta_0)\chi(X)$, then $\chi(W_m\otimes\Psi)\le(1+\delta_0)\chi(X)\chi(Y)$. So $\Psi$ absorbs at level $\delta$ only if $\chi(X\otimes Y)>\frac{1+\delta_0}{1+\delta}\chi(X)\chi(Y)$, which is near-multiplicativity. No near-multiplicativity lower bound is known except for stabilizer $Y$, where $\Psi$ is $X$ again.
- If $\Psi$ absorbs, then $\chi(X)\le\chi(\Psi)<m^{2+\epsilon}$. Theorem 1 gives $\chi(\Psi)>m^{4/3}2^{-C\sqrt{\log m}}$, and if $X$ itself absorbs, then also $\chi(X)>m^{4/3}2^{-C\sqrt{\log m}}$.
- So an absorbing factor must itself lie in the window. Factors add nothing to the search: a factor construction refutes UTG only through an in-window absorber together with a near-multiplicativity theorem.

**(d) Near-magic skeletons (PROVED reformulation).** By Theorem 2, a skeleton construction is a stabilizer-spanned space $V$ together with $Q_V=\{\psi:W_m\otimes\psi\in V\}$, so that $W_m\otimes Q_V=V\cap(W_m\otimes\mathbb C^{2^n})$.
- With current tools it refutes UTG only as a linear absorption: $\dim\big(V\cap(W_m\otimes\mathbb C^{2^n})\big)>\frac{\dim V}{1+\delta}$.
- Writing $\mathcal N(v)=(v_x)_{x\notin E}$ for the non-unit slices and $\Delta(v)=(v_{e_i}-v_{e_1})_i$ for the unit-slice differences, $V\cap(W_m\otimes\mathbb C^{2^n})=V\cap\ker\mathcal N\cap\ker\Delta$. So linear absorption needs $\mathrm{rank}\,\mathcal N|_V<\delta\dim V/(1+\delta)$.
- Concretely, the non-unit slices of $\dim V$ stabilizer states must span fewer than $\delta\dim V$ dimensions. By line 01 (S38251, quoted in the brief), almost all terms at a stall are near-full, so they have nonzero slices at every weight-3 point of their flat.
- The $T\otimes T$ skeleton $\mathrm{span}\{|00\rangle+i|11\rangle,|01\rangle+|10\rangle\}$ meets $T\otimes\mathbb C^2$ in the line $\mathbb C\,T\otimes T$. Its linear ratio is $2$. Its absorption is certified by the *rank* $\chi(T)=2$, not by dimension. The $T$-mechanism is not a linear absorption, so with current tools it has no $W$-analogue that could be certified.

### 1.7 Generic $\Psi$ (S39268)

**Question GTG (OPEN; card S39268).** Are there $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all $m\ge m_0$ and all $n$ with $2^n<m^{2+\epsilon}$,
$$\mathcal S(W_m\otimes\mathbb C^{2^n})\ \ge\ (1+\delta)2^n\ ?$$
By line 04 §1.5(c) (an instance of S0335), the left side is $\chi(W_m\otimes\Psi)$ for any $\Psi$ on $n$ qubits whose amplitudes are linearly independent over $\mathbb Q(\zeta_8)$, and then $\chi(\Psi)=2^n$.

**What is proved about GTG.**
- (i) It holds for $2^n\le m^{4/3}2^{-C\sqrt{\log m}}$ (Theorem 1).
- (ii) Product-dominated spanning sets satisfy it with factor $\frac32-\frac{61}m$ (S38724). Spanning sets with low-entanglement mass satisfy it by RB.
- (iii) *Small register.* In the window $n\le(2+\epsilon)\log_2m$, so every term has Schmidt rank at most $2^n\le m^{2+\epsilon}$ across $C|R$. RB's per-term rate is then at least $2^{-n}/12\ge\frac1{12}m^{-2-\epsilon}$, which gives only $O(1)$ kills in total. RB, the two-point bras of line 01, and Born-weighted RB are all too weak here.
- (iv) *Compression ordering (PROVED; S39267(d)).* Let $F$ be admissible on $R$, injective on a subspace $Q$, with $F(Q)=\mathbb C^{2^{n'}}$ and $2^{n'}=\dim Q=\mathcal S(Q)$. Then $\mathcal S(W_m\otimes\mathbb C^{2^{n'}})\le\mathcal S(W_m\otimes Q)$: apply $I_C\otimes F$ to a spanning set.
  - So GTG at $2^{n'}$ excludes linear absorption on every such $Q$.
  - Example: $m=2^\ell$ and $Q=\mathcal W_j=\mathrm{span}\{|e_{i_1}\rangle\otimes\cdots\otimes|e_{i_j}\rangle\}$, the $W$-supported states on $j$ blocks. The blockwise binary encoding $e_i\mapsto\mathrm{bin}(i)$ is linear on units, and $|x\rangle\mapsto|Lx\rangle$ is admissible (line 04 §1.2(b)).
  - Generic points of $\mathcal W_2$ have rank $m^2$, in the window. So they are no easier to absorb than dense generic states on $2\ell$ qubits.
  - The same compression sends the tower $W_m^{\otimes j}$ to $|{+}\rangle^{\otimes j\ell}$, of rank $1$. Towers are as far from generic in $\mathcal W_j$ as possible.
- (v) *Smallest case (PROVED by hand).* $\mathcal S(W_3\otimes\mathbb C^2)=4=\chi(W_3)\cdot2$, so a generic qubit absorbs nothing of $W_3$.

*Proof of (v).* The upper bound is products of $W_3=\frac12(U+V)$ with a basis of $\mathbb C^2$.
- Step 1: the two-term decompositions of $W_3$ (supports are flats, cancellation off $E$). Up to scaling they are $\{\frac U2,\frac V2\}$, $\{U,-|111\rangle\}$, $\{V,|111\rangle\}$, and $\{|e_k\rangle,|e_i\rangle+|e_j\rangle\}$. Here $U=\mathbf 1_{O_3}$ and $V=(-1)^{x_1x_2}\mathbf 1_{O_3}$. In none of them are the two terms related by a Pauli: Paulis preserve support size, and no Pauli maps $U$ to $V$ because $x_1x_2$ is not affine on $O_3$.
- Step 2: $\chi(W_3\otimes u)=2$ forces $u$ to be a stabilizer state, and then every 2-term decomposition consists of products $a\otimes u$.
  - Write a decomposition as $s+s'$ and take slices in a stabilizer basis $\{f,f^\perp\}$ of the qubit with $\langle f|u\rangle\langle f^\perp|u\rangle\ne0$. Each slice pair is a scaled decomposition from step 1.
  - An entangled term has Pauli-related slices, $s_{f^\perp}=\lambda Ps_f$. A product term has proportional slices.
  - Match the two slice decompositions term by term. Paulis preserve support size, no Pauli maps $U$ to $V$, and no Pauli maps a pair $\{e_i,e_j\}$ to a different pair. Singletons and pairs each occur in one decomposition type only, with a fixed scale.
  - Every case then forces $s_{f^\perp}\propto s_f$, so the "entangled" term is a product. The case where $U$ and $\eta$ swap partners fails on support sizes, $1$ against $4$.
- Step 3: suppose three stabilizer states span $V\supseteq W_3\otimes\mathbb C^2$. Then $\dim V=3$, since $W_3\otimes\mathbb C^2$ contains no stabilizer state. Write $V=W_3\otimes\mathbb C^2\oplus\mathbb Cw$ and $s_k=W_3\otimes v_k+c_kw$, with all $c_k\ne0$.
  - $s_1-\frac{c_1}{c_3}s_3=W_3\otimes u_1$ has rank $\le2$, so by step 2, $s_3=a\otimes u_1$ with $u_1$ stabilizer. Likewise $s_3=a'\otimes u_2$.
  - So $u_1\parallel u_2$, and all three $s_k$ lie in $\mathbb C^8\otimes u_1$, which does not contain $W_3\otimes\mathbb C^2$. $\square$

*Reading.* At the bottom, generic states multiply with $W_3$ exactly. Whether this survives at $n\approx2\log_2m$ is GTG. I see no mechanism for absorption by a generic base:
- terms cannot be maximally entangled with $C$ ($r_t\le n\ll m$);
- the $T\otimes T$ mechanism is not dimension-witnessed ((d) of §1.6).
I also see no proof. The $T$-analogue, whether $\mathcal S(T\otimes\mathbb C^2)$ is $3$ or $4$, is not settled here.

## 2 Obstruction

**Answer to the line's question.**
- *Does TG$'$ need the tower structure of $\Psi$?* Not provably. No base of known rank refutes UTG.
- The decidable instances all satisfy it:
  - every $\Psi$ with $\chi(\Psi)\le m^{4/3-o(1)}$ (Theorem 1);
  - $W_M$ with $\lceil M/2\rceil\le m^{2-o(1)}$ (Theorem 4);
  - all product-dominated spanning sets (S38724).
- The magic-like candidates cannot refute it with current tools:
  - for $T$-powers, a certified refutation would already refute S0023 (§1.6(a));
  - for $W_3$-towers, a refutation is a $W_3$-tower stall (§1.6(b));
  - absorbing factors and skeletons reduce to in-window absorbers or to linear absorption (§1.6(c),(d)).
- The tower *is* needed in one sense. A proof of TG$'$ that is uniform in $\Psi$ is a proof of UTG$_T$, hence a direct proof of $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ (Theorem 3). Towers are then a dispensable intermediate.

**Smallest open statements.**
1. **Conj UTG (S39261).** Uniform capped tower growth. Proved reductions: UTG $\Rightarrow$ TG$'$ (S39263), and UTG$_T\Rightarrow$ S0023 directly (S39264). Equivalent subspace form (S39262).
   - Restatement checks:
     - (1) Not TG$'$ in disguise. It is strictly stronger in scope: it includes $T$-bases, generic bases and $W_M$. Its $T$-base part alone gives the goal without towers.
     - (2) Not implied by S0023 or by TG$'$: neither says anything about $\chi(W_m\otimes\Psi)$ for non-tower $\Psi$.
     - (3) Not too strong: the consequence for $T$ is exactly $N^{2+\epsilon}$, and the uncapped form would be exponential.
     - (4) Consistent with every known value. The block is always $W_m$ with $m\ge m_0$, so $\chi(T^{\otimes2})=\chi(T)$ and $\chi(T^{\otimes6})=\chi(T^{\otimes5})$ do not apply. Small exact ranks lie below the window.
     - (5) Not covered by the transfer barrier S39064, which varies the block, not the base. A proof that uses only the block's scalars is still excluded by S39064.
     - (6) Calibrated: proved below $m^{4/3-o(1)}$ for all bases, and up to $m^{2-o(1)}$ for single-block bases.
2. **Question GTG (S39268).** The generic slice, $\mathcal S(W_m\otimes\mathbb C^{2^n})\ge(1+\delta)2^n$ for $2^n<m^{2+\epsilon}$. It is implied by UTG. It is the cleanest uniform test, and the only window family whose rank is known for every size (dimension).
   - A negative answer refutes UTG through Corollary 2a, by a linear absorption.
   - It would then show that a proof of TG$'$ must use the *non-genericity* of the tower: $\chi(W_m^{\otimes j})$ is far below the dimension of every subspace it is generic in.
   - A positive answer proves no new case of TG$'$.
   - Restatement checks:
     - not vacuous (the window contains $n$ with $2^n\ge m^{4/3}$);
     - not implied by Theorem 1;
     - does not imply TG$'$ or S0023 (one step, generic base);
     - consistent at the bottom ($\mathcal S(W_3\otimes\mathbb C^2)=4$);
     - the $T$-analogue $\mathcal S(T\otimes\mathbb C^{2^n})$ against $2^n$ implies nothing for $T$-powers either.
3. **The $W_M$ sliver.** UTG at $W_M$ for $\lceil M/2\rceil\in[m^{2-o(1)},m^{2+\epsilon})$. Implied by S0338 or by $\lambda(3)>\frac12$ (S39266). Not carded separately.

**If UTG fails** (conditional; what a proof of TG$'$ must then use). By Theorems 1 and 4 and §1.6, a failure happens at a base $\Psi$ with these properties:
- $\chi(\Psi)\in(m^{4/3-o(1)},m^{2+\epsilon})$, and $\Psi$ is not a single block below $m^{2-o(1)}$;
- every $W_l$ with $l\le m$ is absorbed by $\Psi$ (heredity), in particular $W_3$;
- if $\Psi$ is a $W_3$-tower, the $W_3$-tower stalls there;
- every optimal decomposition of $W_m\otimes\Psi$ has the stall profile of line 04 §1.5(b) (P1)–(P3), whose proofs are uniform in $\Psi$.

A proof of TG$'$ must then use a property that such a $\Psi$ lacks and $W_m^{\otimes j}$ has. The candidates visible here are:
- (a) equal block sizes, so that the new block is interchangeable with every old block (the symmetric re-rooting the tower admits; it gives nothing by itself);
- (b) block-local vanishing of $\Psi$ itself at weight $\ge2$ in every block;
- (c) rank far below dimension.

I could not turn any of (a)–(c) into a statement smaller than TG$'$, PBIL (S38761) or PG$_\theta$. So no further card is proposed.

NORM-BASED: Theorems 1 and 4 (through S38760, Theorem CC, S36820, S2303). Everything else is elementary. No 2-adic arguments, no numerics.

## Hand-back

Line 18 (uniformity in $\Psi$), `attacks/round59-bk-star/18-uniformity-in-Psi.md`. **Uniform capped TG (UTG) is neither refuted nor proved. No base of known rank absorbs $W_m$.** TG$'$ is not proved; the window is unchanged. No Bash, no numerics. Cards are in `cards-18/`: S39260–S39268 used, S39269–S39299 free.
- PROVED, NORM-BASED (S39260): growth is uniform in the base below $m^{4/3}2^{-C\sqrt{\log m}}$. The descent never uses the tower structure.
- OPEN (S39261, Conj UTG): $\chi(W_m\otimes\Psi)\ge\min\{(1+\delta)\chi(\Psi),m^{2+\epsilon}\}$ for every base. Restatement-checked: strictly broader than TG$'$; not too strong.
- PROVED (S39262): UTG is equivalent to its subspace form. A stabilizer set $T$ with $W_m\otimes Q\subseteq\mathrm{span}\,T$ and $|T|<(1+\delta)\dim Q$ refutes it with no rank lower bound. The $T\otimes T$ skeleton is not of this kind (linear ratio 2).
- PROVED (S39263): UTG $\Rightarrow$ TG$'$, same constants.
- PROVED (S39264): UTG at $T$-power bases gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ directly, via S0302 with adaptive block size.
  - A proof of TG$'$ uniform in $\Psi$ is therefore a direct proof of the goal, and towers are dispensable.
  - The cap is what keeps UTG at goal strength; the uncapped form is exponential.
  - The transfer barrier S39064 varies the block, so it does not apply to UTG.
- PROVED, NORM-BASED (S39265): re-rooted descent along the big block. $\gamma(m,M)\ge(1+\delta)\lceil M/2\rceil$ for $M\le m^{2-o(1)}$, so UTG holds at $W_M$ except in the sliver $[m^{2-o(1)},m^{2+\epsilon})$.
- PROVED (S39266): $\gamma(m,M)\ge\max\{\lambda(3),c^{**}m\}M$. UTG at all $W_M$ follows from $\lambda(3)>\frac12$ or from S0338, and a $W_M$ refutation would refute S0338.
- PROVED (S39267): absorbers are closed under rank-preserving maps on the base and inherited by smaller blocks. $W_3^{\otimes b}$-absorbers are $W_3$-tower stalls. Factors need near-multiplicativity. Dense generic subspaces are the easiest to absorb.
- Magic candidates: a certified refutation at $T$-powers, using any known lower bound, would refute S0023. $W_3^{\otimes b}$ needs exact ranks beyond $b=2$. No construction.
- PROVED by hand: $\mathcal S(W_3\otimes\mathbb C^2)=4$, so a generic qubit absorbs nothing.
- OPEN (S39268, Question GTG): is $\mathcal S(W_m\otimes\mathbb C^{2^n})\ge(1+\delta)2^n$ for $2^n<m^{2+\epsilon}$? This is the generic slice of UTG. A negative answer would show TG$'$ must use the non-genericity of towers.
- Files:
  - `S39260-tower-growth-is-uniform-in-the-base-below-m-four-thirds.md`
  - `S39261-Conj-UTG-uniform-capped-tower-growth-over-all-bases.md`
  - `S39262-UTG-is-equivalent-to-its-subspace-form-linear-absorption-refutes-it.md`
  - `S39263-UTG-implies-TG-prime.md`
  - `S39264-UTG-on-T-power-bases-implies-chi-T-N-at-least-c-N-to-the-2-plus-eps-without-towers.md`
  - `S39265-re-rooted-descent-gamma-m-M-at-least-one-plus-delta-times-M-over-2-for-M-up-to-m-squared.md`
  - `S39266-slope-bound-gamma-m-M-at-least-max-lambda-3-c-double-star-m-times-M-W-M-refutation-of-UTG-refutes-S0338.md`
  - `S39267-absorbers-closure-heredity-factors-and-compression-ordering.md`
  - `S39268-Q-GTG-generic-tower-growth-spanning-number-of-W-m-tensor-full-space.md`
