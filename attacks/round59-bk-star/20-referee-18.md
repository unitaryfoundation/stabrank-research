# Round 59, referee 20: line 18 (uniformity in $\Psi$)

Status: DONE. Referee of `18-uniformity-in-Psi.md` and cards S39260–S39268. Every proof re-derived by hand.
- **Correct:** S39260, S39263, S39264, S39266.
- **Correct with fixes** (Description or reading only): S39261, S39262, S39265, S39268.
- **Gap (scope):** S39267. Its map class ("sends stabilizer states to stabilizer states or $0$") does not make $I_C\otimes F$ admissible: $F=\langle T|$ on one qubit qualifies, but $I\otimes\langle T|$ sends $|00\rangle+|11\rangle$ to $|0\rangle+e^{-i\pi/4}|1\rangle$. So (a) and (d) are proved only for completely admissible maps. Every use in the line is of that kind. Superseded by **S39330** (`cards-20/`).
- **Headline S39264 confirmed.** UTG at $T$-power bases gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$: transfer, step, adaptive block size and geometric count all check, and the cap never binds, so there is no exponential overclaim.
  - New support (PROVED here, elementary): stabilizer nullity shows that every postselected stabilizer map producing $W_m\otimes\Psi$ from $T^{\otimes a}\otimes\Psi$ needs $a\ge m-1$.
  - So S0302's $a_m\le4m-4$ is optimal up to the factor 4, and no map-based transfer can extract more than $N^{2+\epsilon}$ from UTG$_T$.
- **$\mathcal S(W_3\otimes\mathbb C^2)=4$ confirmed** by hand, including a complete re-derivation of the list of two-term decompositions of $W_3$.
- **S39260 and S39265 are correct, but neither is new.** Both are immediate corollaries of round 57's Theorem D / Corollary D3 (S37700), which is already stated for every base and every block size.
- S39268: the card drops UTG's cap, so "UTG implies GTG" holds only after shrinking $\epsilon$. Fixed in the Description; the question is well posed.
- Ids used: S39330. Free: S39331–S39359. No Bash, no numerics, nothing 2-adic, no web.

## 0 Inputs read

- Round 59: `00-brief-wave3.md`, `00-brief.md`, `README.md` (full); `18-uniformity-in-Psi.md` (full); all nine cards in `cards-18/` (full).
- Inputs named in my brief:
  - `cards-05/S38760` (full) and `05-referee-04.md` (full; §1.2 and §1.5(c) in detail);
  - `12-large-m-scalars.md` lines 1–40 (headline of S39064);
  - `15-referee-12.md` lines 1–220 (the S39064 check and the $W_3^{\otimes b}$ repair, $b\approx2.41\log_2m$).
- Round 57: `02-increment-law.md` lines 1–100 (Lemma D0, Theorem D = S37700, Corollaries D1–D3, move lemma, ceiling); `cards-16/S38190` (TG$'$, full; check (5)).
- Ledger: `TEMPLATE.md`; `INDEX.md` rows 1–60 and 160–219; cards S0023, S0301, S0302, S0335, S0338, S0350 (full). S0030 ($\chi(W_n)=\lceil n/2\rceil$) is used as its row states.
- Not read: lines 01–04 and 09–17 of round 59, except as quoted above; round 58 files; S38251 and S3796 (used only as the line quotes them, in readings I do not grade).
- Notation is the line's. $C$ is the new block of $m$ qubits and $R$ the rest; $\Phi=W_m\otimes\Psi$ with $W_m=\sum_i|e_i\rangle$; $g=\chi(\Psi)$; $\mathcal S$ is the spanning number; $\gamma(a,b)=\chi(W_a\otimes W_b)$.
- Two map classes are needed (§1.7):
  - *admissible*: $F$ sends stabilizer states to stabilizer states or $0$, up to scalars;
  - *completely admissible*: $I_X\otimes F$ is admissible for every disjoint qubit set $X$.
  Compositions of Cliffords, stabilizer ancillas, Pauli projections $\frac12(I\pm Q)$ and contractions with stabilizer bras ("postselected stabilizer maps") are completely admissible.

## 1 Checks

### 1.1 S39261 (Conj UTG) and S39263 (UTG implies TG')

**S39261 is well posed.**
- The quantifiers are explicit: there exist $\delta>0$, $\epsilon\in(0,1]$ and $m_0$; then for all $m\ge m_0$, all finite $R$, and all $\Psi\ne0$ with $\chi(\Psi)<m^{2+\epsilon}$.
- $R=\emptyset$ is allowed. Then $\Psi$ is a scalar, $\chi=1$, and the inequality reads $\lceil m/2\rceil\ge\min\{1+\delta,m^{2+\epsilon}\}$, which is true once $\lceil m/2\rceil\ge1+\delta$ (for instance $m\ge3$ and $\delta\le1$; for any fixed $\delta$ once $m_0$ is large).
- Bases above the cap are excluded, and the cap sits inside the minimum, so the demand only weakens near the cap.

**S39263 re-derived (Correct).**
- Take $\Psi=W_m^{\otimes j}$. If $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, UTG is the TG$'$ inequality verbatim.
- Otherwise $\langle e_1|$ on the new block maps $W_m^{\otimes(j+1)}$ to $W_m^{\otimes j}$ (since $\langle e_1|W_m=1$) and stabilizer states to stabilizer states or $0$. So $\chi(W_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, which is at least the minimum.
- TG$'$'s range $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ is a subset of all $j$. Same $(\delta,\epsilon,m_0)$. **Correct**, and elementary.

**Restatement checks of S39261.**
1. *Not TG$'$ in disguise.* UTG $\Rightarrow$ TG$'$ is proved; the converse is not known, since TG$'$ says nothing at non-tower bases. **Confirmed.**
2. *Not implied by S0023 or TG$'$.* S0023 gives lower bounds on $\chi(T^{\otimes N})$, never on $\chi(W_m\otimes T^{\otimes k})$ relative to $\chi(T^{\otimes k})$. **Confirmed** (as a reading).
3. *Not too strong.* The line's justification is that the consequence for $T$ is exactly $N^{2+\epsilon}$. That is right for the route used (S0302). "Exactly" cannot be proved in general, but I can close the map-based loophole:
   - The danger would be a cheaper transfer $\chi(W_m\otimes\Psi)\le\chi(T^{\otimes a}\otimes\Psi)$ with $a=o(m)$. For instance, $a=O(\log m)$ would turn the same iteration into $2^{c\sqrt N}$, the strength of the S39064 barrier.
   - **Lemma N (PROVED here, elementary).** Let $\nu(\psi)=n-\dim\mathrm{Stab}(\psi)$ be the stabilizer nullity, where $\mathrm{Stab}(\psi)$ is the group of Paulis, mod phase, having $\psi$ as an eigenvector. It does not increase under postselected stabilizer maps, it is additive under $\otimes$, $\nu(T)=1$, and $\nu(W_m)=m-1$ for $m\ge3$. Hence a postselected stabilizer map $F$ with $F(T^{\otimes a}\otimes\Psi\otimes s)=\kappa W_m\otimes\Psi$, $\kappa\ne0$ and $s$ stabilizer, needs $a\ge m-1$.
   - Proof in §1.2. The lemma is standard: the nullity is due to Beverland–Campbell–Howard–Kliuchnikov (2020), cited from memory and re-derived here.
   - So every map-based transfer costs $\Theta(m)$ $T$'s per $W_m$ block, and UTG$_T$ cannot yield more than $N^{2+\epsilon}$ that way. Transfers that are rank inequalities without a map are not covered.
   - Check (3) is **correct as a reading; the "exactly" is SKETCH** beyond map transfers. The uncapped comparison is right: it is S38190 check (5) at $m=m_0$.
4. *Consistent with all known values.* Checked:
   - single blocks: $\gamma(m,M)\le\lceil m/2\rceil\lceil M/2\rceil$ and S0319-type bounds of order $mM/4$ are far above $\frac{1+\delta}2M$;
   - $T$-powers (§1.2);
   - generic bases: $\mathcal S\le\lceil m/2\rceil2^n$;
   - small cases lie below $m_0$.
   **Confirmed.**
5. *S39064.* It changes the block, not the base, so it does not apply to UTG. **Confirmed.** Wording: "a proof using only the block's scalars is excluded" should read "would apply verbatim to the block $W_3^{\otimes b}$ ($b\approx2.41\log_2m$, referee 15) and give $\chi(T^{\otimes n})\ge2^{c\sqrt n}$; this is a strength barrier, not a refutation".
6. *Refutation costs.* Each is checked in its own section (§1.2, §1.6, §1.7). In "at $W_M$ they refute S0338", add: "a refutation for every $m_0$ at fixed $\delta$, that is, failures at infinitely many $m$ (S39266's Statement)". One failure at one $m$ refutes nothing.

**Verdict S39261: Correct with fixes** (Description only: checks (3), (5), (6)).

### 1.2 S39264 (UTG at T-power bases gives the goal)

**Transfer.**
- S0302's Description: a carry-save tree with $n-h(n)$ Toffolis, each a four-$T$ postselected gadget, plus Pauli-projector erasure and computational contractions, applied to $|{+}\rangle^{\otimes n}\otimes T^{\otimes4(n-h(n))}$, gives $\kappa D^n_k$ with $\kappa\ne0$.
- At $n=m$, $k=1$ this is $\kappa W_m$, with $a_m=4(m-h(m))\le4m-4$ because $h(m)\ge1$.
- $F_m$ is a postselected stabilizer map, so $F_m\otimes I_R$ is completely admissible.
- Projection monotonicity: apply the map to an optimal decomposition; the nonzero images are stabilizer states spanning the image. So $\chi(W_m\otimes\Psi)\le\chi(|{+}\rangle^{\otimes m}\otimes T^{\otimes a_m}\otimes\Psi)=\chi(T^{\otimes a_m}\otimes\Psi)$.
- The last equality holds because $\langle{+}|^{\otimes m}$ undoes the tensor factor. **Correct.**

**Step.**
- $X_k=\chi(T^{\otimes k})$ is nondecreasing, since $\langle0|T=1$ on one copy. $X_0=1$ (empty register).
- If $X_k<m^{2+\epsilon}$ and $m\ge m_0$, then UTG$_T$ and the transfer give $X_{k+a_m}\ge\chi(W_m\otimes T^{\otimes k})\ge\min\{(1+\delta)X_k,m^{2+\epsilon}\}$. **Correct.**

**Adaptive block size.**
- Let $m$ be minimal with $m\ge m_0$ and $m^{2+\epsilon}\ge(1+\delta)X$. Then $X<m^{2+\epsilon}$, so UTG applies, and the minimum is $(1+\delta)X$. **The cap never binds; this is the point that prevents an exponential overclaim.**
- Minimality gives $m=m_0$ or $(m-1)^{2+\epsilon}<(1+\delta)X$. So $a_m\le4m\le4(m_0+1)+4((1+\delta)X)^{1/(2+\epsilon)}$. **Correct.**

**Counting.**
- Let $k_0=0$, $k_{i+1}=k_i+a_{m_i}$. Then $X_{k_{i+1}}\ge(1+\delta)X_{k_i}$, so the starting values lie in distinct levels $[(1+\delta)^j,(1+\delta)^{j+1})$.
- A step starting in level $j$ costs at most $4(m_0+1)+4(1+\delta)^{(j+2)/(2+\epsilon)}$.
- Reaching $Y$ uses only levels $j\le J=\lfloor\log_{1+\delta}Y\rfloor$, so $k\le4(m_0+1)(J+1)+4(1+\delta)^{2/(2+\epsilon)}\frac{(1+\delta)^{(J+1)/(2+\epsilon)}}{(1+\delta)^{1/(2+\epsilon)}-1}\le C_1\log Y+C_2Y^{1/(2+\epsilon)}$.
- With $Y=(N/C_3)^{2+\epsilon}$, where $C_3$ bounds the right side by $C_3Y^{1/(2+\epsilon)}$ for $Y\ge2$, monotonicity gives $X_N\ge cN^{2+\epsilon}$. Then S0023 follows with any $\epsilon'<\epsilon$. **Correct.**

**Calibration.**
- With $\chi(T^{\otimes k})\le9$ for $k\le7$ (S0013) and $m_0\ge6$ ($6^{4/3}\approx10.9$), the known small $T$-ranks lie below every window. $\chi(T^{\otimes2})=\chi(T)$ concerns a $T$-block, never a $W_m$-block.
- In a world with $\chi(T^{\otimes k})=k^c$, $c>2+\epsilon$: window bases have $k<m^{(2+\epsilon)/c}<m$, and $\chi(T^{\otimes(k+4m)})\ge(4m)^c>m^{2+\epsilon}$. So UTG$_T$ is not contradicted there by the transfer.

**Contrapositive reading.** "If $\chi(T^{\otimes k})\le Ck^c$ with $c<2+\epsilon$, then UTG$_T(\delta,\epsilon,m_0)$ fails for every $\delta$ and $m_0$." This is **correct** as the contrapositive of the theorem. The line's heuristic ("$(1+O(m/k))^c$ with $k\gg m$") is not a proof: in the window $k$ may be smaller than $m$, and the heuristic uses lower bounds on $X_k$ that are not available. Cite the contrapositive instead.

**Proof of Lemma N (§1.1 check (3)).**
- *Group.* If $P\psi=a\psi$ and $P'\psi=b\psi$ with $PP'=-P'P$, then $ab\psi=-ab\psi$, which is impossible. So $\mathrm{Stab}(\psi)$ is abelian (isotropic).
- *Clifford:* the group is conjugated, so $\nu$ is unchanged.
- *Stabilizer ancilla:* $n$ and $\dim\mathrm{Stab}$ both grow by one.
- *Pauli projection* $\psi'=\frac12(I+Q)\psi\ne0$:
  - every $P\in\mathrm{Stab}(\psi)$ commuting with $Q$ still has $\psi'$ as an eigenvector, and so does $Q$;
  - the commuting part has codimension at most 1;
  - if it is proper, then $Q$ is not in it, because $Q\in\mathrm{Stab}(\psi)$ would commute with all of the isotropic group.
  So $\dim\mathrm{Stab}(\psi')\ge\dim\mathrm{Stab}(\psi)$.
- *Contraction* $\langle0|_i$: equal to the projection $\frac12(I+Z_i)$ followed by removing a qubit in the state $|0\rangle$. For $|0\rangle\otimes\varphi$, $\mathrm{Stab}=\langle Z\rangle\times\mathrm{Stab}(\varphi)$, so $\nu$ is unchanged. A contraction with any stabilizer bra is a Clifford followed by $\langle0|$.
- *Additivity:* if $(P_1\psi)\otimes(P_2\varphi)\propto\psi\otimes\varphi$, then $P_1\psi\propto\psi$ and $P_2\varphi\propto\varphi$.
- *Values:*
  - $\nu(T)=1$, since no Pauli has $T$ as an eigenvector.
  - For $W_m$ with $m\ge3$: $X^aZ^b$ needs $e_i+a$ of weight one for all $i$, which forces $a=0$; and $b\cdot e_i$ constant, which forces $b\in\{0,1^m\}$. So $\mathrm{Stab}=\langle Z^{\otimes m}\rangle$ and $\nu(W_m)=m-1$.
- Hence $a+\nu(\Psi)\ge m-1+\nu(\Psi)$. $\square$

The same count gives $\nu(D^n_k)\ge n-2$ for $0<k<n$, $n\ge3$ ($X^{\otimes n}$ is an extra symmetry only at $n=2k$). So **S0302's constant 4 is within a factor 4 of optimal for every postselected stabilizer transfer**, which is a side remark for S0302's "not claimed optimal".

**"A base-uniform proof of TG$'$ proves the goal directly."** This is correct, provided "uniform" covers $T$-power bases.
- A proof uniform only over heterogeneous $W$-towers $W_{m_1}\otimes\cdots\otimes W_{m_s}$ does not reach $T$-powers.
- It still gives the goal (SKETCH):
  - iterate with growing new blocks, as in the adaptive step;
  - the cut $\prod_l\frac12(I-Z^{B_l})$ (round 57 §1.2) maps $D^{\sum m_i}_s$ onto the heterogeneous tower;
  - then S0302. This is the S38191 route again.
- Since TG$'$ $\Rightarrow$ S0023 already (S38191), "towers dispensable" means a shorter chain at the same strength, not a stronger conclusion.

**Verdict S39264: Correct.** Description fixes: replace the contrapositive heuristic, and qualify "exactly goal strength" by Lemma N ("for map-based transfers").

### 1.3 S39262 (subspace form, linear absorption)

**(ii) $\Rightarrow$ (i).** $Q=\mathbb C\Psi$: a set of stabilizer states spans a space containing $\Psi$ iff $\Psi$ is a combination of them. So $\mathcal S(\mathbb C\Psi)=\chi(\Psi)$ and $\mathcal S(W_m\otimes\mathbb C\Psi)=\chi(W_m\otimes\Psi)$. Also $0<\mathcal S$ iff $\Psi\ne0$. **Correct.**

**(i) $\Rightarrow$ (ii).**
- S0335 is stated for every subspace $U\subseteq\mathbb C^{\mathbb F_2^k}$: $\chi(u)=\mathcal S(U)$ off a finite union of proper subspaces of $U$.
- Apply it to $Q$ (union $\mathcal E_1$) and to $W_m\otimes Q$. Pull the second union back through the linear isomorphism $\psi\mapsto W_m\otimes\psi$ (union $\mathcal E_2$).
- Add $\{0\}$, which is a proper subspace since $Q\ne0$. A nonzero complex vector space is not a finite union of proper subspaces, so a good $\psi\ne0$ exists.
- Then (i) at $\psi$: $\chi(\psi)=\mathcal S(Q)<m^{2+\epsilon}$, and $\mathcal S(W_m\otimes Q)=\chi(W_m\otimes\psi)\ge\min\{(1+\delta)\mathcal S(Q),m^{2+\epsilon}\}$. **Correct.**
- Small hygiene point: add $\{0\}$ to the exceptional union explicitly (the proof needs $\psi\ne0$, and S0335's union may be empty).

**Moreover part (Corollary 2a).**
- $\mathcal S(Q)\ge\dim Q$, since a spanning set of a $d$-dimensional space has $\ge d$ elements.
- $\mathcal S(Q)\le\mathcal S(W_m\otimes Q)$: $\langle e_1|_C$ maps $W_m\otimes\psi$ to $\psi$, and a spanning set to stabilizer states or $0$ spanning a space containing $Q$.
- $\dim Q>0$ is forced by $|T|<(1+\delta)\dim Q$.
- Chain: $\mathcal S(W_m\otimes Q)\le|T|<(1+\delta)\dim Q\le(1+\delta)\mathcal S(Q)$, and $\mathcal S(Q)\le|T|<m^{2+\epsilon}$. So (ii) fails at $Q$, and (i) fails at a generic $\psi\in Q$. **Correct.**

**Readings.**
- "Every refutation is a pair $(T,Q_T)$ with $|T|<(1+\delta)\mathcal S(Q_T)$" is a correct necessary condition: take $T$ optimal for $W_m\otimes\Psi$ at the failure, so $\Psi\in Q_T$ and $\mathcal S(Q_T)\ge\chi(\Psi)$. As a characterization it needs **also $|T|<m^{2+\epsilon}$** (fix). With both conditions the pair is a refutation by the moreover argument with $\mathcal S$ in place of $\dim$.
- "$V=\mathrm{span}\,T$ meets $W_m\otimes\mathbb C^{2^n}$ in more than $\frac{\dim V}{1+\delta}$ dimensions" is equivalent to linear absorption. One direction: for independent $T$, $\dim V=|T|$ and $V\cap(W_m\otimes\mathbb C^{2^n})=W_m\otimes Q_T$. Conversely, given $V$, replace $T$ by a basis of stabilizer states taken from it. **Correct.**
- Slice criterion. $W_m\otimes\mathbb C^{2^n}=\ker\mathcal N\cap\ker\Delta$, where $\mathcal N(v)=(v_x)_{|x|\ne1}$ and $\Delta(v)=(v_{e_i}-v_{e_1})_i$. So $\dim(V\cap\ker\mathcal N\cap\ker\Delta)\le\dim V-\mathrm{rank}\,\mathcal N|_V$, and linear absorption forces $\mathrm{rank}\,\mathcal N|_V<\frac{\delta}{1+\delta}\dim V$. **Correct.** Wording fix: what must span few dimensions is the vectors $\mathcal N(t)=(t_x)_{|x|\ne1}\in\bigoplus_{|x|\ne1}\mathbb C^{2^n}$, one per term, not "the non-unit slices" individually.
- Side remark: a term with $\mathcal N(t)=0$ has its $C$-flat inside the unit vectors. Such a flat has dimension $\le1$, since a 2-flat through $e_i,e_j,e_k$ contains $e_i+e_j+e_k$. So these terms are $|e_i\rangle\otimes s$ or $|e_i\rangle s+|e_j\rangle\lambda Ps$.

**$T\otimes T$ calibration, by hand.**
- $\alpha(|00\rangle+i|11\rangle)+\beta(|01\rangle+|10\rangle)=|0\rangle(\alpha|0\rangle+\beta|1\rangle)+|1\rangle(\beta|0\rangle+i\alpha|1\rangle)$.
- This equals $T\otimes\psi$, with $T=|0\rangle+\omega|1\rangle$ and $\omega=e^{i\pi/4}$, iff $\psi=\alpha|0\rangle+\beta|1\rangle$ and $\omega\psi=\beta|0\rangle+i\alpha|1\rangle$. That is, $\beta=\omega\alpha$ and $\omega\beta=i\alpha$, consistent because $\omega^2=i$.
- So $V\cap(T\otimes\mathbb C^2)=\mathbb C\,T\otimes T$, $Q_T=\mathbb CT$, and the linear ratio is $\dim V/\dim Q_T=2$.
- Absorption is certified by $\mathcal S(Q_T)=\chi(T)=2$; it is not a linear absorption for $\delta<1$. **Correct.**

**Verdict S39262: Correct with fixes** (Description: the cap in the refutation characterization, the $\mathcal N(t)$ wording, $\{0\}$ in the union).

### 1.4 S39260 (uniform growth below $m^{4/3}$)

**Re-derivation through S38760.**
- Suppose $K=\chi(\Phi)<(1+\delta)g$, and let $T$ be optimal. Then $T$ is linearly independent, $N=K$, and $K\le\frac{mg}4$ once $m\ge4(1+\delta)$. S38760 needs $m\ge8$ and $N\le\frac{mg}2$, and both hold.
- S38760 is stated for every $\Psi\ne0$ on any $R$. It gives $F=\langle e_1|M$ with $F\Phi=2^{-s}\Psi$, killing at least $\frac{m^2g}{32KD_K}$ terms.
- The nonzero images are stabilizer states spanning a space that contains $\Psi$, so at least $g$ survive. Hence kills $\le K-g<\delta g$.
- So $m^2<32\delta KD_K<32\delta(1+\delta)gD_K$.
- $D_K=2(\Lambda(K)+\log_2(2m)+1)(2+\ln(2m))+2$. With $\Lambda$ increasing, $\Lambda(N)\le N^{1/2}2^{C\sqrt{\log N}}$, and the $\log m$ factors absorbed, $D_K\le((1+\delta)g)^{1/2}2^{C_1\sqrt{\log(mg)}}$ for $m$ large. This uses $(1+\delta)g\le mg$.
- For $g\le m^{4/3}2^{-C\sqrt{\log m}}$: $\log(mg)\le\frac73\log m$, so $\sqrt{\log(mg)}\le1.53\sqrt{\log m}$. The inequality becomes
  $m^22^{-\frac32C\sqrt{\log m}}\ge g^{3/2}>m^2\,2^{-1.53C_1\sqrt{\log m}}/(32\delta(1+\delta)^{3/2})$,
  which is false once $\frac32C>1.53C_1$ (the line's $C>2C_1$ suffices) and $m\ge m_0(\delta)$. **Correct.**
- Remark: $C$ can be taken absolute; only $m_0$ needs to depend on $\delta$.

**Not new.** Round 57's Theorem D (S37700, `02-increment-law.md` §1.1) is stated for every $\Psi\ne0$: $\chi(\Psi\otimes W_m)\ge(m^2g)^{2/5}2^{-O(\sqrt{\log(mg)})}$. Its Corollary D3 spells out the every-base form.
- $(m^2g)^{2/5}2^{-O}\ge(1+\delta)g$ iff $g\le m^{4/3}(1+\delta)^{-5/3}2^{-O(\sqrt{\log})}$. That is S39260 in one line.
- S38190's own Description ("S37700 proves the inequality whenever $\chi(W_m^{\otimes j})\le m^{4/3}2^{-C\sqrt{\log m}}$") already rests on this base-uniform theorem.
- So the line's reading "the only proved growth mechanism is already uniform in $\Psi$" is right, and was already true of S37700 as stated. S39260's value is that it records the statement as a card.
- **Fix:** add S37700 to `uses` and cite Corollary D3 as the direct source; S38760 is the one-decomposition version.

The reading about what the descent uses (block-local vanishing, block reach, zero-sum-free setting) matches round 57 §1.5. **Correct.**

**Verdict S39260: Correct** (front matter and citation fix only).

### 1.5 S39265 (re-rooted descent)

**Case $M<m$.** $\chi(W_M)=\lceil M/2\rceil\le\frac m2\le m^{4/3}2^{-C\sqrt{\log m}}$ for $m$ large, so S39260 with $\Psi=W_M$ applies. **Correct** ($m_1\ge m_0$ of S39260).

**Case $M\ge m\ge8$** (S38760 with block $W_M$, base $W_m$, $g'=\lceil m/2\rceil$).
- Legitimacy: $W_m\otimes W_M$ is $W_M\otimes W_m$ after relabelling qubits, and S38760 holds for every base. Its hypotheses: block size $M\ge8$, and $N=K\le\frac{Mg'}2$ in the branch used. **Correct.**
- Branch $K>\frac{Mg'}4$: $K>\frac{Mm}8\ge(1+\delta)M\ge(1+\delta)\lceil M/2\rceil$ for $m\ge8(1+\delta)$. **Correct.**
- Branch $K\le\frac{Mg'}4$:
  - kills $\ge\frac{M^2g'}{32KD'_K}$, and kills $\le K$, so $K^2D'_K\ge\frac{M^2g'}{32}\ge\frac{M^2m}{64}$;
  - if $K<(1+\delta)\lceil M/2\rceil\le(1+\delta)M$, then $D'_K>\frac m{64(1+\delta)^2}$;
  - with $D'_K\le((1+\delta)M)^{1/2}2^{C_1\sqrt{\log M}}$ this gives $M>m^22^{-2C_1\sqrt{\log M}-12}(1+\delta)^{-5}$, as stated.
- Hypothesis $M\le m^2$ gives $\sqrt{\log M}\le\sqrt2\sqrt{\log m}<1.5\sqrt{\log m}$. So the hypothesis $M\le m^22^{-C_0\sqrt{\log m}}(1+\delta)^{-5}$ contradicts this once $C_0\sqrt{\log m}\ge3C_1\sqrt{\log m}+12$, e.g. $C_0=3C_1+1$ and $\sqrt{\log m}\ge12$. **Correct.**

**Cross-check through S37700.**
- Corollary D3 with $a=M$, $\Phi=W_m$ gives $\gamma(m,M)\ge(M^2\lceil m/2\rceil)^{2/5}2^{-O(\sqrt{\log(mM)})}$ directly, without the case split.
- Then $(M^2m/2)^{2/5}\ge(1+\delta)\frac{M+1}2$ holds for $M\lesssim32m^2(1+\delta)^{-5}2^{-O(\sqrt{\log})}$, the same range.
- So the "re-rooted descent" is S37700 applied with the larger block as the new block. **Not a new argument**; cite S37700. The "moreover" bound is exactly Corollary D3 (its $\min$ with $\frac{Mm}8$ is harmless).

**Consequences.**
- At $M=m^2$: $(M^2m)^{2/5}=m^2=M$, times $2^{-O(\sqrt{\log m})}$, so the bound falls short of $\frac{1+\delta}2M$ only by the subpolynomial factor. **Correct.**
- The sliver $\lceil M/2\rceil\in[m^22^{-C_0'\sqrt{\log m}},m^{2+\epsilon})$ is the right open range. **Correct.**
- "Improves the standard descent $(m^2M)^{2/5}$ when $M>m$": the ratio is $(M/m)^{2/5}$. **Correct.** It is a choice of which block to contract, not an improvement of the method.
- Small-parameter hygiene: "for all $M\ge m\ge8$ with absolute $C_0$" requires $C_0$ large enough to absorb $\log_2(2M)$ factors at small $M$. Fine as a NORM-BASED asymptotic statement.

**Verdict S39265: Correct with fixes** (Description: cite S37700 Corollary D3 as the source, and drop "new" for the re-rooting).

### 1.6 S39266 (slopes)

**Main inequality.**
- Subadditivity: $W_{b+b'}=W_b\otimes|0^{b'}\rangle+|0^b\rangle\otimes W_{b'}$, so $W_a\otimes W_{b+b'}$ is a sum of a $\gamma(a,b)$-term and a $\gamma(a,b')$-term decomposition (products with $|0\rangle$'s).
- Fekete then gives $\lambda(a)=\inf_b\gamma(a,b)/b$, as in S0350's Statement. Hence $\gamma(a,b)\ge\lambda(a)b$ for all $b$.
- $\langle0|^{\otimes(m-3)}$ maps $W_m\to W_3$, so $\gamma(m,b)\ge\gamma(3,b)$ and $\lambda(m)\ge\lambda(3)$.
- $c^{**}=\inf_{a,b}\gamma(a,b)/(ab)$ (S0301) equals $\inf_a\lambda(a)/a$ (S0350), so $\gamma(m,M)\ge c^{**}mM$ holds directly from the definition.
- So $\gamma(m,M)\ge\max\{\lambda(3),c^{**}m\}M$ for $m\ge3$, $M\ge1$. **Correct.**

**Consequence (Statement).**
- $\lambda(3)\le\lambda(m)\le\gamma(m,M_m)/M_m<(1+\delta)\frac{\lceil M_m/2\rceil}{M_m}\le(1+\delta)\frac{M_m+1}{2M_m}\le(1+\delta)\frac{m+1}{2m}$, using $M_m\ge m$ and that $\frac{M+1}M$ decreases.
- Along the infinite sequence $m\to\infty$: $\lambda(3)\le\frac{1+\delta}2$.
- $c^{**}\le\lambda(m)/m<\frac{(1+\delta)(m+1)}{2m^2}\le\frac{1+\delta}m\to0$, and $c^{**}\ge0$ is a fixed number, so $c^{**}=0$. **Correct.**

**Readings.**
- (b) $\lambda(3)>\frac12$ and $\delta<2\lambda(3)-1$: $\lambda(3)M\ge(1+\delta)\frac{M+1}2$ once $M(2\lambda(3)-1-\delta)\ge1+\delta$. For the finitely many smaller $M$, $\chi(W_M)<M_0$ is bounded and S39260 covers them for large $m$. So UTG holds at every single-block base. **Correct.**
- (c) $c^{**}>0$: $c^{**}mM\ge(1+\delta)M\ge(1+\delta)\lceil M/2\rceil$ already for $m\ge(1+\delta)/c^{**}$; the card's $2(1+\delta)/c^{**}$ is more than enough. **Correct.**
- "A $W_M$ refutation refutes S0338." Correct in the precise sense of the Statement: failures at infinitely many $m$ for one fixed $\delta$, which is what a refutation of the conjecture restricted to single-block bases provides (every $m_0$ has a failure beyond it).
  - Failures with $M_m<m$ are impossible for $m\ge m_1(\delta)$ (S39265), so $M_m\ge m$ comes for free.
  - A single counterexample for one triple $(\delta,\epsilon,m_0)$ refutes nothing.
  - The README and hand-back phrasing should say "a refutation of UTG restricted to $W_M$ bases".
- Known constructions: S0350 gives $\lambda(3^j)\le\frac{3^j}4+\frac34 3^{-j}$, stronger than the card's "$+O(1)$". A refutation needs $\lambda(m)\le\frac{(1+\delta)(m+1)}{2m}$ at unbounded $m$, slope about $\frac12$. **Correct.**

**Verdict S39266: Correct.** Optional: replace "+O(1)" by S0350's exact $\frac34 3^{-j}$.

### 1.7 S39267 (absorbers)

**(b) Heredity.** $\langle0|^{\otimes(m-l)}$ on $m-l$ qubits of $C$ maps $W_m\mapsto W_l$ and is a computational contraction. So $\chi(W_l\otimes\Psi)\le\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$. **Correct.** For $l\in\{1,2\}$ every $\Psi$ absorbs ($W_1,W_2$ are stabilizer states), consistent with the statement.

**(c) Factors.**
- Tensoring an optimal decomposition of $W_m\otimes X$ with one of $Y$ gives $\chi(W_m\otimes X\otimes Y)\le(1+\delta_0)\chi(X)\chi(Y)$.
- If $\chi(X\otimes Y)>\frac{1+\delta_0}{1+\delta}\chi(X)\chi(Y)$, the right side is $<(1+\delta)\chi(X\otimes Y)$. **Correct.**
- The reading "an absorbing factor lies in the window" is also right: $\chi(X)\le\chi(X\otimes Y)$ by a stabilizer bra on $Y$ with nonzero overlap, and S39260 at level $\delta_0$ applies.

**(a) and (d): the map class (Gap).**
- The proofs apply $I_C\otimes F$ to stabilizer states on $C\cup R$. That needs $I_C\otimes F$ to be admissible.
- The Statement only assumes that $F$ sends stabilizer states on $R$ to stabilizer states or $0$, "to any qubit set".
- **Counterexample to the step.** Let $R$ be one qubit, target the empty register, and $F=\langle T|$. Every scalar is a 0-qubit stabilizer state, so $F$ qualifies. But $(I\otimes\langle T|)(|00\rangle+|11\rangle)=|0\rangle+e^{-i\pi/4}|1\rangle$, which is not a stabilizer state. The same happens with $F=|0\rangle\langle T|$ (target one qubit).
- Does the Statement itself fail?
  - For $\mathrm{rank}\,F\le1$ it holds trivially. In (a), $F\Psi$ is a multiple of a stabilizer state, so $\chi(F\Psi)=\chi(\Psi)$ forces $\Psi$ stabilizer, and both sides are $\lceil m/2\rceil$. In (d), $\dim Q=1$ and $\chi(W_m\otimes\psi)\ge\chi(W_m)$.
  - I checked one rank-2 family, $F(v)=\langle\rho_0|v\rangle|0\rangle+\langle\rho_1|v\rangle|1\rangle$ with $\rho_x=|x\rangle\otimes\chi_x$. There weak admissibility on products and Bell-type inputs forces a controlled Clifford followed by a contraction, which is completely admissible.
  - I could not prove that every admissible map of rank $\ge2$ is completely admissible, and I found no counterexample.
  - So (a) and (d) are **unproved in the generality stated**. That is a Gap, not a refutation.
- **All uses are covered.** The line applies (a) and (d) only to Cliffords, Pauli projections, computational contractions, the $T$-transfer $F_m$, and the compression $|x\rangle\mapsto|Lx\rangle$ (a CNOT circuit, then $\sum_z\langle z|$ on the other qubits; referee 05 §1.5). All of these are postselected stabilizer maps, hence completely admissible.
- **Fix:** superseding card **S39330**, which assumes complete admissibility (in particular any postselected stabilizer map). The same restriction belongs in the line's (F3) and its §0 notation.

**(d) Compression, re-derived for completely admissible $F$.**
- $(I_C\otimes F)(W_m\otimes Q)=W_m\otimes F(Q)=W_m\otimes\mathbb C^{2^{n'}}$. Images of a spanning set of $W_m\otimes Q$ are stabilizer states or $0$ and span a space containing $W_m\otimes\mathbb C^{2^{n'}}$. **Correct.**
- Injectivity and $2^{n'}=\dim Q$ are not needed for the inequality; they matter only for the reading.
- Example $m=2^\ell$, $Q=\mathcal W_j$:
  - the encoding $Le_i=\mathrm{bin}(i-1)$ is linear (the $e_i$ form a basis) and bijective from units onto $\mathbb F_2^\ell$;
  - so $|e_{i_1}\cdots e_{i_j}\rangle\mapsto|\mathrm{bin}(i_1-1)\cdots\rangle$ maps $\mathcal W_j$ bijectively onto $\mathbb C^{m^j}$;
  - $\mathcal S(\mathcal W_j)=\dim\mathcal W_j=m^j$, since it is spanned by computational basis states;
  - $W_m\mapsto\sum_z|z\rangle=2^{\ell/2}|{+}\rangle^{\otimes\ell}$, so towers go to rank 1.
  **Correct.**
- Title wording: "dense generic subspaces are the easiest to absorb" holds **relative to dimension-tight subspaces that compress onto them** (as in (d)), not among all subspaces. Fix the title/Description wording in the superseding card.

**Verdict S39267: Gap (scope of $F$ in (a), (d)); (b), (c) correct.** Superseded by S39330 (`cards-20/S39330-absorbers-under-completely-admissible-maps-closure-heredity-factors-compression.md`). No use is affected.

### 1.8 S39268 (GTG) and $\mathcal S(W_3\otimes\mathbb C^2)=4$

**Well posed.** The quantifiers are explicit: there exist $\delta,\epsilon,m_0$; then for all $m\ge m_0$ and integers $n\ge0$ with $2^n<m^{2+\epsilon}$. The left side is a finite minimum. Not vacuous: $[m^{4/3},m^{2+\epsilon})$ has ratio $\ge2$, so it contains a power of 2.

**Relation to UTG: constants (fix).**
- SUTG at $Q=\mathbb C^{2^n}$ gives $\mathcal S(W_m\otimes\mathbb C^{2^n})\ge\min\{(1+\delta)2^n,m^{2+\epsilon}\}$. This is the line's Corollary 2b.
- The card's Statement drops the cap. For $2^n\in[\frac{m^{2+\epsilon}}{1+\delta},m^{2+\epsilon})$ it asks more than UTG gives. So "UTG implies it (S39262, with $Q=\mathbb C^{2^n}$)" is false with the same constants.
- Repair (PROVED, elementary): UTG$(\delta,\epsilon',m_0)$ $\Rightarrow$ GTG$(\delta,\epsilon,\max\{m_0,(1+\delta)^{1/(\epsilon'-\epsilon)}\})$ for every $\epsilon<\epsilon'$. Indeed $2^n<m^{2+\epsilon}$ gives $(1+\delta)2^n<m^{2+\epsilon'}$ for such $m$, so the minimum is $(1+\delta)2^n$.
- Hence the existential conjecture UTG implies a positive answer to GTG (with $\epsilon=\epsilon'/2$).
- Conversely, a negative answer refutes UTG for every constant triple. Apply it at $(\delta,\epsilon/2,m_0'')$ with $m_0''\ge(1+\delta)^{2/\epsilon}$: the resulting spanning set has fewer than $(1+\delta)2^n<m^{2+\epsilon}$ elements, which is a linear absorption at $Q=\mathbb C^{2^n}$ (S39262).
- So restatement check 3 is **correct** after the $\epsilon$-shift.

**Description items.**
- Genericity identity (line 04 §1.5(c), referee 05, an instance of S0335). **Correct.**
- Trivial bounds $2^n<\mathcal S\le\lceil m/2\rceil2^n$. The strict lower bound holds because $W_m\otimes\psi$ is never a stabilizer state for $m\ge3$. **Correct.**
- S38724 for product-dominated sets: $(\frac32-\frac{61}m)2^n$ (referee 05 §1.3). **Correct.**
- Small-register reading: every term has Schmidt rank $\le2^n$ across $C|R$, so $r_t\le n$, RB rates are $\gtrsim2^{-n}$, and only $O(1)$ kills are certified. **Correct** (order of magnitude).
- Checks 1, 2, 4, 5: **correct**. Check 4 uses S39267(d), so it should cite S39330 once that card replaces S39267.

**$\mathcal S(W_3\otimes\mathbb C^2)=4$, re-derived.** Notation: $U=\mathbf 1_{O_3}$, $V=(-1)^{x_1x_2}\mathbf 1_{O_3}$, $W_3=\frac12(U+V)$. The products $\{U,V\}\otimes\{|0\rangle,|1\rangle\}$ give $\le4$.

*Step 1: all two-term decompositions $W_3=\sigma+\sigma'$* ($A,A'$ the support flats; $A\triangle A'\subseteq E$, $A\cup A'\supseteq E$, cancellation on $(A\cap A')\setminus E$).
- *Disjoint supports:* a partition of $E=\{e_1,e_2,e_3\}$ into flats of sizes 1 and 2, giving $\{|e_k\rangle,|e_i\rangle+|e_j\rangle\}$. The coefficients are forced to be 1.
- *$A=A'$:* $A$ contains the affine hull of $E$, which is $O_3$.
  - $A=\mathbb F_2^3$: the ratio $g=\sigma'/\sigma$ is a $\mathbb Z_4$-quadratic phase, $g(x)=-i^{\sum a_jx_j+2\sum b_{jk}x_jx_k}$, equal to $-1$ at the five points outside $E$. The equations at $110,101,011,111$ force $a_1+a_2+a_3\equiv0$ and all $a_j$ even. Then $g(e_j)=\pm1$, and $g(e_j)=-1$ would give $\sigma+\sigma'=0$ at $e_j$, so $g(e_j)=+1$ for all $j$. That forces $a_j=2$, contradicting $\sum a_j\equiv0$. No solution.
  - $A=O_3$ with affine coordinates $y$: cancellation at $111$ forces $|\sigma|=|\sigma'|=r$. On $E$, $\sigma=\frac12+it_y$ with $t_y=\pm t$ and $t=\sqrt{r^2-\frac14}$.
  - *Equal values on $E$*, $\sigma_0=\frac12+it$: then $\sigma(111)=\pm\sigma_0$. Since $\sigma'$ is constant $1-\sigma_0$ on $E$, it needs $\sigma'(111)/\sigma'(00)=\mp\sigma_0/(1-\sigma_0)\in\{\pm1\}$, which forces $\sigma_0=\frac12$. This gives $\{\frac U2,\frac V2\}$.
  - *Unequal values*: the ratio $(\frac12-it)/(\frac12+it)\in\{\pm i\}$ forces $t=\frac12$. On $E$, $\sigma'=1-\sigma=\bar\sigma$. The stabilizer conditions at $111$ for $\sigma$ and $\sigma'$ require $\sigma(111)\in\{\pm z\}\cap\{\pm\bar z\}$, where $z=\sigma(10)\sigma(01)/\sigma(00)$ has argument an odd multiple of $\frac\pi4$. That set is empty.
- *$A\ne A'$, overlapping:* sizes $(8,\le4)$ and $(4,4)$ violate $|E|=3$, since $A\setminus A'$ and $A'\setminus A$ are disjoint subsets of $E$. $(4,2)$ forces $A=O_3\ni111\in A'$, so $A'=\{111,e_k\}$. That needs $|1-\mu|=1$ with $\mu\in\{\pm1,\pm i\}\setminus\{1\}$, impossible. $(4,1)$ gives $\{U,-|111\rangle\}$, $\{V,|111\rangle\}$. $(2,2)$ needs $\mu+\mu'=1$ with $\mu,\mu'\in\{\pm1,\pm i\}$, impossible.
- The list $\{\frac U2,\frac V2\},\{U,-|111\rangle\},\{V,|111\rangle\},\{|e_k\rangle,|e_i\rangle+|e_j\rangle\}$ is **complete**, as the line says.
- No Pauli maps $U$ to a multiple of $V$: a Pauli image of $U$ is $c(-1)^{b\cdot x}\mathbf 1_{O_3}$, but $x_1x_2=y_1y_2$ is not affine on $O_3$. Pauli images preserve support size, and translation preserves the direction $e_i+e_j$ of a pair. **Correct.**

*Step 2:* if $W_3\otimes u=s+s'$, then $u$ is a stabilizer state and $s=a\otimes u$, $s'=a'\otimes u$.
- Some stabilizer basis $\{f,f^\perp\}$ has $\langle f|u\rangle\langle f^\perp|u\rangle\ne0$: $u$ is proportional to a basis vector in at most one of the three bases.
- All four slices are nonzero, since $W_3$ is not a stabilizer state. The slice pairs $D_1,D_2$ are decompositions from the list, with the second slice of each term Pauli-related to (or proportional to) its first.
- Size patterns $(1,2)$, $(4,1)$, $(4,4)$ must match term by term. In each pattern the Pauli constraints force $D_2=D_1$ as vectors. So $\langle f^\perp|s\rangle/\langle f^\perp|u\rangle=\langle f|s\rangle/\langle f|u\rangle=a$, and $s=a\otimes u$.
- A product stabilizer state has stabilizer factors. **Correct.**

*Step 3.*
- Three stabilizer states spanning $V\supseteq W_3\otimes\mathbb C^2$ force $\dim V=3$ and $s_k=W_3\otimes v_k+c_kw$ with $c_k\ne0$.
- $s_1-\frac{c_1}{c_3}s_3=W_3\otimes u_1$ with $u_1\ne0$ (otherwise $\dim V\le2$). This is a two-term decomposition, so by Step 2, $s_1,s_3\in\mathbb C^8\otimes u_1$. Likewise $s_2,s_3\in\mathbb C^8\otimes u_2$, hence $u_1\parallel u_2$.
- Then $V\subseteq\mathbb C^8\otimes u_1$, which meets $W_3\otimes\mathbb C^2$ in one dimension. Contradiction. **$\mathcal S(W_3\otimes\mathbb C^2)=4$ confirmed.**

**Verdict S39268: Correct with fixes** (Description: the $\epsilon$-shift in "UTG implies it" and in check 3; cite S39330 in check 4).

## 2 Verdicts

| card | kind | verdict | note |
|---|---|---|---|
| S39260 | theorem | **Correct** | Re-derived via S38760. It is a one-line corollary of S37700 Theorem D / Corollary D3, which is already base-uniform. Add S37700 to `uses`. Not new. |
| S39261 | conjecture | **Correct with fixes** | Well posed, not TG$'$ in disguise, not trivially false. Check (3): "exactly goal strength" holds for map-based transfers (Lemma N) and is SKETCH beyond them. Check (5): "excluded" means a strength barrier. Check (6): refuting S0338 needs failures at infinitely many $m$. |
| S39262 | theorem | **Correct with fixes** | Equivalence and linear-absorption corollary re-derived; $T\otimes T$ ratio 2 checked by hand. Fixes: add the cap $|T|<m^{2+\epsilon}$ to the refutation characterization; read "non-unit slices" as the vectors $\mathcal N(t)$; add $\{0\}$ to the exceptional union. |
| S39263 | theorem | **Correct** | Elementary; same constants. |
| S39264 | theorem | **Correct** | Transfer, step, adaptive block size and counting re-derived; the cap never binds; exponent exactly $2+\epsilon$. Stabilizer nullity: map transfers need $\ge m-1$ $T$'s per $W_m$, so S0302 is optimal up to a factor 4. Replace the contrapositive heuristic by the contrapositive of the theorem. |
| S39265 | theorem | **Correct with fixes** | Ranges and constants re-derived. It is S37700 Corollary D3 with the larger block as the new block; cite it and drop the claim of a new argument. |
| S39266 | theorem | **Correct** | Slopes, (b), (c), (d) re-derived. Readings: "a $W_M$ refutation" means failures at infinitely many $m$ (as in the Statement). |
| S39267 | lemma | **Gap** (scope) | (a), (d) need $I_C\otimes F$ admissible, which does not follow from the stated class ($F=\langle T|$). True for completely admissible maps, which covers every use. Superseded by **S39330**. (b), (c) correct. |
| S39268 | question | **Correct with fixes** | Well posed. The card drops UTG's cap, so "UTG implies GTG" and "a negative answer refutes UTG" hold after shrinking $\epsilon$ (proved in §1.8). $\mathcal S(W_3\otimes\mathbb C^2)=4$ confirmed by hand. |

**Line-level verdict.**
- The line's main conclusions stand:
  - UTG is well posed, open, and at goal strength through $T$-powers;
  - no base of known rank absorbs $W_m$;
  - the decidable instances (below $m^{4/3-o(1)}$, single blocks below $m^{2-o(1)}$, product-dominated sets) all satisfy it;
  - GTG is the cleanest uniform test.
- Two of the "PROVED" items (S39260, S39265) are restatements of S37700. The genuinely new items are:
  - the subspace equivalence and linear-absorption criterion (S39262);
  - the $T$-power reduction (S39264);
  - the slope reading (S39266);
  - the small case $\mathcal S(W_3\otimes\mathbb C^2)=4$.
- TG$'$ is not proved; the window is unchanged.

## 3 Fixes

No Statement edits. The coordinator applies these when adopting.

Cards:
1. **S39260:** `uses` add S37700. Description: "a corollary of S37700 Theorem D (Corollary D3), which is stated for every $\Psi$; S38760 gives the one-decomposition form". Optional: $C$ may be absolute, with only $m_0$ depending on $\delta$.
2. **S39261** Description, restatement checks:
   - (3): add Lemma N. Any postselected stabilizer map producing $W_m\otimes\Psi$ from $T^{\otimes a}\otimes\Psi$ has $a\ge m-1$, so map-based transfers cannot make UTG$_T$ stronger than $N^{2+\epsilon}$. "Exactly goal strength" beyond map transfers is SKETCH.
   - (5): "excluded" should read "would give $\chi(T^{\otimes n})\ge2^{c\sqrt n}$ via the block $W_3^{\otimes b}$ (strength barrier)".
   - (6): "at $W_M$ they refute S0338" should read "a refutation of UTG restricted to $W_M$ bases (failures at infinitely many $m$ for fixed $\delta$) refutes S0338".
3. **S39262** Description:
   - add "and $|T|<m^{2+\epsilon}$" to the refutation characterization;
   - replace "the non-unit slices of all terms span fewer than ..." by "the vectors $\mathcal N(t)=(t_x)_{|x|\ne1}$, one per term, span fewer than $\frac{\delta}{1+\delta}\dim V$ dimensions";
   - in the proof, add $\{0\}$ to the exceptional union.
4. **S39263:** none.
5. **S39264** Description:
   - replace the contrapositive's heuristic by "contrapositive of the Statement";
   - qualify "exactly goal strength" by Lemma N;
   - optional: note that $T$-power bases are needed for the direct route, while heterogeneous $W$-towers reach the goal only through Dicke cuts and S0302.
6. **S39265** Description: cite S37700 Corollary D3 ($a=M$, $\Phi=W_m$) as the source. Replace "improves the standard descent" by "chooses the larger block as the new block". `uses` add S37700.
7. **S39266** Description: "known constructions $\lambda(3^j)\le\frac{3^j}4+\frac34 3^{-j}$" (S0350 exact). In the reading, say "refutation of the single-block restriction".
8. **S39267:** `superseded_by: S39330`. Gap in the map class of (a), (d); see §1.7.
9. **S39268** Description:
   - "UTG implies it" should read "UTG$(\delta,\epsilon',m_0)$ implies GTG$(\delta,\epsilon,m_0')$ for $\epsilon<\epsilon'$, $m_0'=\max\{m_0,(1+\delta)^{1/(\epsilon'-\epsilon)}\}$; the card drops UTG's cap";
   - check 3 is likewise with an $\epsilon$-shift;
   - check 4: cite S39330 for the compression.

Line file `18-uniformity-in-Psi.md`:
- §0 notation and (F3): "admissible" should be "completely admissible (e.g. a postselected stabilizer map)" wherever $I_C\otimes F$ is used.
- §1.2: cite S37700 Theorem D as the base-uniform source. §1.5 Theorem 4: same.
- §1.3 Corollary 2a, "Conversely": add $|T|<m^{2+\epsilon}$.
- §1.4 Reading 3: use the contrapositive, not the $(1+O(m/k))^c$ heuristic.
- §1.7, Corollary 2b vs the card: keep the min form (2b) or add the $\epsilon$-shift.
- README row 18: "a refutation at a $W_M$ base" should be "a refutation of UTG restricted to $W_M$ bases".

**Proposed card for the coordinator** (not created; my brief allows new cards only for corrected statements): Lemma N.
- Stabilizer nullity is monotone under postselected stabilizer maps and additive.
- $\nu(T)=1$, $\nu(W_m)=m-1$ ($m\ge3$), $\nu(D^n_k)\ge n-2$ ($0<k<n$, $n\ge3$).
- Hence every postselected stabilizer transfer $T^{\otimes a}\otimes\Psi\to\kappa\,D^n_k\otimes\Psi$ has $a\ge n-2$.
- PROVED, elementary, §1.2; literature: Beverland–Campbell–Howard–Kliuchnikov 2020, from memory.

Labels used here:
- PROVED, elementary: every check; Lemma N; the $\epsilon$-shift; $\mathcal S(W_3\otimes\mathbb C^2)=4$.
- NORM-BASED (inherited): S39260, S39265.
- SKETCH: "exactly goal strength" beyond map transfers; the heterogeneous-tower route.
- OPEN: UTG, GTG.

## Hand-back

Referee 20 (of line 18), `attacks/round59-bk-star/20-referee-18.md`. Every proof re-derived by hand. No Bash, no numerics, nothing 2-adic, no web. Ids: S39330 used, S39331–S39359 free.

**Verdicts**
- Correct: S39260, S39263, S39264, S39266.
- Correct with fixes (Description or reading only): S39261, S39262, S39265, S39268.
- **Gap (scope): S39267.** Its map class ("stabilizer states to stabilizer states or 0") does not make $I_C\otimes F$ admissible: $F=\langle T|$ qualifies, but $(I\otimes\langle T|)(|00\rangle+|11\rangle)$ is not a stabilizer state. So (a) and (d) are proved only for completely admissible maps; every use is of that kind. Superseded by the new card `cards-20/S39330-absorbers-under-completely-admissible-maps-closure-heredity-factors-compression.md`.

**Key checks**
- **S39264 headline confirmed.** UTG at $T$-power bases gives $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$:
  - the transfer is S0302's postselected map with $a_m\le4m-4$;
  - the adaptive $m$ keeps $m^{2+\epsilon}\ge(1+\delta)X$, so the cap never binds and there is no exponential overclaim;
  - the cost is $\le C_1\log Y+C_2Y^{1/(2+\epsilon)}$.
- So a base-uniform proof of TG$'$ (one that covers $T$-powers) proves the goal directly.
- New (PROVED, elementary): stabilizer nullity is monotone under postselected stabilizer maps, with $\nu(W_m)=m-1$ and $\nu(T)=1$. So any map transfer needs $\ge m-1$ $T$'s per $W_m$: S0302 is optimal up to a factor 4, and map routes cannot make UTG stronger than goal strength. "Exactly goal strength" beyond map transfers is SKETCH.
- S39262: the equivalence with the subspace form and the linear-absorption refutation both check; the $T\otimes T$ skeleton has linear ratio 2 (by hand). Fix: the refutation characterization also needs $|T|<m^{2+\epsilon}$.
- S39260 and S39265: ranges $m^{4/3}2^{-C\sqrt{\log m}}$ and $M\le m^22^{-C_0\sqrt{\log m}}(1+\delta)^{-5}$ re-derived. Both are corollaries of round 57's S37700 (Theorem D / Corollary D3, already stated for every base and block); "re-rooting" is S37700 with the big block as the new block. Not new; cite S37700.
- S39266: $\gamma(m,M)\ge\max\{\lambda(3),c^{**}m\}M$ checks. A refutation of UTG restricted to $W_M$ bases (failures at infinitely many $m$) gives $c^{**}=0$, refuting S0338, and $\lambda(3)\le\frac{1+\delta}2$.
- S39261 is well posed and not too strong (capped; S38190 check (5) is about the uncapped form). Check (6) needs "infinitely many $m$".
- S39268 drops UTG's cap, so "UTG implies GTG" holds only with an $\epsilon$-shift (proved, §1.8). $\mathcal S(W_3\otimes\mathbb C^2)=4$ is confirmed, including a full re-derivation of $W_3$'s two-term decompositions.
- Proposed card, not created: Lemma N (nullity bound on transfers).
