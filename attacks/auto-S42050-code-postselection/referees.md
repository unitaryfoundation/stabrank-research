# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s42780

## Referee report on S42780

Verdict: Correct

Both numbered parts of the Statement are established by Sections 1 and 2 of `attacks/auto-S42050-code-postselection/README.md#01-normal-form`, given the published bipartite normal form of Fattal, Cubitt, Yamamoto, Bravyi and Chuang (quant-ph/0406168), which is applied correctly. Every step was rederived independently. Nothing below is fatal, and nothing needs a change to the Statement.

### Findings

1. **Facts used without proof** (Lemma 1.2 and Theorem 1.3; cosmetic). Two standard facts are used without being stated. (i) For $\psi\ne0$, $\mathrm{Stab}(\psi)$ is abelian and does not contain $-I$: if $Q_1,Q_2$ fix $\psi$ and anticommute, then $\psi=-\psi$. So $|\mathrm{Stab}|$ is a power of 2, at most $2^n$, and $\nu$ is a non-negative integer. It is unchanged when $\psi$ is multiplied by a nonzero scalar, which the step "$l=\nu(\text{left side})$" needs because the identity holds only up to proportionality. (ii) For independent commuting Hermitian $g_1,\dots,g_k$ with $-I\notin S$, there is a Clifford $C$ with $Cg_iC^\dagger=+Z_i$. Extend to a symplectic basis, then fix the signs by conjugating with a Pauli. This fact gives the existence of the $C$ named in part 1. A one-line mention of each would be enough.
2. **Proof that decoding is well defined** (Theorem 1.3, the parenthetical remark; cosmetic). The remark is brief but correct. If $C_1$ and $C_2$ both satisfy $C_iSC_i^\dagger=\langle Z_1,\dots,Z_k\rangle$ as signed groups, then $E=C_2C_1^\dagger$ maps that signed group onto itself. So $E$ fixes $\Pi=|0^k\rangle\langle0^k|\otimes I$, and $U=(\langle0^k|\otimes I)E(|0^k\rangle\otimes I)$ is unitary. $E(I\otimes Q')E^\dagger$ is a Hermitian Pauli commuting with every $Z_i$, so it has the form $\pm Z^a\otimes Q''$, and hence $UQ'U^\dagger=\pm Q''$. So $U$ is a Clifford and $u_2=Uu_1$ exactly, with no phase. The remark speaks of a Clifford mapping $S$ onto itself, which is $C_1^\dagger C_2$. That version works equally well.
3. **Multiset notation** (part 2 of the Statement, and Lemma 2.1(b); cosmetic). The multiset $\{s_1\cdots s_l:s_j\in\{1,a,b,c\}\}$ must be read as indexed by the $4^l$ tuples, with $a,b,c$ as labelled entries even when they coincide or vanish. The count $2^k4^l+(4^m-2^k4^l)=4^m$ requires this reading. It is the natural one, but the text could say so.
4. **"48 symmetries and conjugation"** (Description of the card, not the Statement; cosmetic). In the Description, "the 48 octahedral symmetries and conjugation" counts conjugation twice. The 48 signed permutations of the Bloch axes are already the 24 single-qubit Cliffords together with their composites with complex conjugation, which is the reflection $y\mapsto-y$. The proof file states this correctly. Also, "up to" allows orbits smaller than 48, for example when $a=b$.
5. **Zeros in the Section 3 test** (outside this card; a remark for [[S42781]]). The Section 3 test divides only the nonzero part of $\mathrm{spec}(\psi_S)$ by $2^k$. Now $\mathrm{spec}(u)$ contains zeros whenever one of $a,b,c$ vanishes. This happens exactly when $\lambda$ is real ($b=0$), purely imaginary ($a=0$) or of modulus 1 ($c=0$). Several of the 48 values at $(2,1)$ in [[S42053]] are of this kind. Power sums of order $p\ge1$ ignore zeros, so recovering $(a,b,c)$ is unaffected. The final comparison with $\{1,a,b,c\}^{\otimes l}$ must also drop zeros, or count them as $2^k\cdot\#\{\text{zero products}\}$. Whoever referees S42781 should check that `code_spectra.py` does this.

### What I checked

- **Reduction to a contraction.** If $m_l(\lambda)=m'\le m$, then extra $T$ qubits can be projected on $\langle0|$, since $\langle0|T\rangle\ne0$ (Remark 1.3 of [[S42053]]). This is a stabilizer map with one more postselected qubit, so $P_\lambda^{\otimes l}$ is a stabilizer image of $|T\rangle^{\otimes m}$. Lemma 1.1 of [[S42053]] then writes it as $\sum_xv_x\Psi(x,\cdot)$, and $\Psi\ne0$ because the output is nonzero.
- **Fattal et al.** The theorem gives Cliffords $C_A$ on all of $A$ and $C_B$ on all of $B$ taking $\Psi$ to Bell pairs and $|0\rangle$ states. Other Bell states and local stabilizer qubits are moved to $\Phi^+$ and $|0\rangle$ by further local Cliffords, and qubit permutations are Cliffords. $r\le\min(m,l)$ is automatic. The theorem is applied correctly.
- **Bilinear identity.** $\sum_xv_x\sum_{x',y'}G_{xx'}H_{yy'}\Phi(x',y')=\sum_{y'}H_{yy'}\sum_{x'}(G^{\mathsf T}v)_{x'}\Phi(x',y')$, which is the claimed identity. $C^{\mathsf T}=\overline{C^{-1}}$, and entrywise conjugation sends Cliffords to Cliffords ($\bar X=X$, $\bar Z=Z$, $\bar Y=-Y$). So $C'=(C_A^{-1})^{\mathsf T}$ is a Clifford.
- **Contraction with the normal form.** $\Psi_0(x,y)\propto[x_{\le r}=y_{\le r}][x_{>r}=0][y_{>r}=0]$, so the contraction is $((I_r\otimes\langle0^{m-r}|)C'v)\otimes|0^{l-r}\rangle$, as displayed in the proof up to qubit order.
- **Nullity forces $r=l$.** For $\lambda\notin\{0,\pm1,\pm i\}$, $P_\lambda$ is not an eigenvector of $X$, $Y$ or $Z$: their eigenvectors are $\lambda\in\{0,\infty,\pm1,\pm i\}$, and $\infty$ is excluded. If $Q$ stabilizes $P_\lambda^{\otimes l}$, the factorisation of $|\langle Q\rangle|=1$ together with equality in Cauchy–Schwarz forces $Q=+I$. So $\nu=l$. The $2^{l-r}$ elements $DZ^eD^\dagger$ give $\nu\le r$. Hence $l\le r\le l$. When $P_\lambda$ is a stabilizer state the theorem claims nothing, and the hypothesis on $\lambda$ excludes that case.
- **The group $S$.** $S=C'^\dagger\langle Z_1,\dots,Z_k\rangle C'$ is the image of $\langle Z_1,\dots,Z_k\rangle$ under an isomorphism. So it has $k$ independent commuting Hermitian generators and does not contain $-I$, and $\Pi_S=C'^\dagger(|0^k\rangle\langle0^k|\otimes I)C'$. This gives $(\langle0^k|\otimes I)C'\Pi_S=(\langle0^k|\otimes I)C'$, so $u=(\langle0^k|\otimes I)C'v\propto C_BP_\lambda^{\otimes l}$ is nonzero, and therefore $\psi_S\ne0$.
- **Direction ($\Leftarrow$).** $(\langle0^k|\otimes D^{-1})C$ is a stabilizer map in the sense of [[S42047]], with $a=k$, $b=0$ and Clifford $(I_k\otimes D^{-1})C$. It sends $|T\rangle^{\otimes m}$ to $(\langle0^k|\otimes D^{-1})C\psi_S=cP_\lambda^{\otimes l}$, using $C\Pi_SC^\dagger=|0^k\rangle\langle0^k|\otimes I$. The edge case $k=0$ is consistent: $S$ is trivial and $u=C|T\rangle^{\otimes l}$.
- **Part 2, vanishing.** If $Q$ anticommutes with some $s\in S$, then $\langle Q\rangle=\langle Qs\rangle=-\langle sQ\rangle=-\langle Q\rangle$, using $s\psi_S=\psi_S$ and that $s$ is Hermitian. So $\langle Q\rangle=0$.
- **Part 2, counting.** The centraliser of a $k$-dimensional isotropic subspace of $\mathbb F_2^{2m}$ has $2^{2m-k}=2^k4^l$ elements. The unsigned image of $S$ is injective because $-I\notin S$. So there are $4^l$ cosets.
- **Part 2, cosets.** For commuting Hermitian $s$ and $Q$, $sQ$ is $\pm$ an unsigned Pauli, so $\langle\cdot\rangle^2$ is constant on each coset. $C$ takes the cosets bijectively to the classes of $I\otimes Q'$. Then $\langle\psi_S|C^\dagger(I\otimes Q')C|\psi_S\rangle=\langle u|Q'|u\rangle$ and $\langle\psi_S|\psi_S\rangle=\langle u|u\rangle$, so the normalised squares agree, including signs and phases.
- **Part 2, invariance.** $\mathrm{spec}$ is invariant under Cliffords (they permute unsigned Paulis up to sign) and under nonzero scalars. With Lemma 2.1(b) this gives the multiset in part 2.
- **Octahedral symmetry and invariance of $m_l$.** The multiset $\{x^2,y^2,z^2\}$ fixes $(x,y,z)$ up to $2^3\cdot3!=48$ signed permutations. The Bloch vector fixes the ray of $P_\lambda$, hence $\lambda$, and the orbit of a non-stabilizer $\lambda$ stays in $\mathbb C$. $m_l$ is invariant under these maps: composing with $D^{\otimes l}$ is a stabilizer map, and conjugating the whole map works because $\overline{|T\rangle}=S^\dagger|T\rangle$ exactly. The five stabilizer values give $\{1,0,0\}$. The twelve $T$-type values have Bloch vectors $(\pm1,\pm1,0)/\sqrt2$ and permutations of these, for example $\sqrt2-1=\tan(\pi/8)$, which gives $(1,0,1)/\sqrt2$. They give $\{\tfrac12,\tfrac12,0\}$.

# 04-referee-s42781

## Referee report on S42781

Verdict: Gap (fixable), in the step "`product_match` returns `None`, so no class exists". The floating-point product test in `code_spectra.py` has no argument that it cannot return a false negative. For classes with a repeated Bloch component it is ill-conditioned against its fixed tolerances. Everything else checks: the symmetry reduction, the enumeration (I reproduced every "codes" count in the table by hand), the Pauli and spectrum code, the logic of Proposition 2.1, the arithmetic of Corollary 2.2 and the controls. Once the false-negative question is closed (see finding 1), I would confirm the card.

### Findings

1. **No false-negative control for the product test.** Where: `code_spectra.py`, `product_match` (lines 70-88), and `README.md#02-search` Section 1. Severity: fixable.
   The Statement is a completeness claim: no code produces a non-$\mathcal S_{17}$ class. So the only failure that matters is a genuine product spectrum that the test rejects. The test recovers $(a,b,c)$ as the roots of $t^3-t^2+e_2t-e_3$. When two components coincide, $(a,a,1-2a)$, the root is double, with $f''(a)=2(3a-1)$. A coefficient error $\delta$ then moves the computed roots by about $\varepsilon\approx\sqrt{\delta/|3a-1|}$. If the split comes out real, the reconstructed spectrum differs from the logical one by about $\varepsilon$, and the comparison tolerance is $10^{-7}$.
   - With $\delta\sim10^{-15}$ (relative error of $s_2,s_3$ after the $l$-th root), $\varepsilon\approx4.5\cdot10^{-8}$ for $(\tfrac12,\tfrac12,0)$ and $6\cdot10^{-8}$ for $(\tfrac14,\tfrac14,\tfrac12)$. That is within a factor of 2 of the tolerance.
   - For a hypothetical class with $a$ near $1/3$ (roughly $|3a-1|<0.1$), $\varepsilon$ exceeds $10^{-7}$ whenever the split is real.
   - Orbit-24 classes, the ones with a repeat or a zero, are common here: eight of the twelve classes at $(m,l)=(3,1)$ have orbit 24.
   - The imaginary-part tolerance $10^{-6}$ cannot be met near a triple root ($\varepsilon\sim\delta^{1/3}\approx10^{-5}$). The only exact triple root is $a=b=c=\tfrac13$, the face state. It cannot occur, because outputs have $\lambda\in\mathbb Q(\omega)$ and that $\lambda$ needs $\sqrt3$. The file does not say this, though.

   Evidence that the test is not failing in practice: the double-root class $(\tfrac12,\tfrac12,0)$ is found at every $l\le7$, and $(\tfrac14,\tfrac14,\tfrac12)$ at $l=1,2$. But the l=1 controls do not exercise the product filter at all (see finding 3). So nothing shows that a new double-root class at $l\ge3$ would be detected. [[S42053]] supplied an algebraic-integer separation argument for exactly this point; this file supplies none.
   Suggested fix, any one of these:
   - (a) For every code, log the residual of the best product fit and report that matches sit below $10^{-9}$ and non-matches above some clear gap, such as $10^{-3}$.
   - (b) Polish the roots, for example by merging roots closer than $10^{-6}$ before rebuilding the product, and loosen the match to $10^{-5}$. Then verify each hit exactly.
   - (c) Prove an a-priori bound. Unnormalised squared expectations lie in $2^{-2k-m}\cdot\{|z|^2: z\in\mathbb Z[\omega]\}$ with Galois conjugates bounded by $2^{2k+m}$. So every nonzero entry is at least $2^{-4k-2m}\ge2^{-24}$, and distinct entries are separated by a computable amount. That gives a rigorous tolerance.

2. **"codes" is not a count of codes up to symmetry.** Where: `README.md#02-search` Section 1, the sentence before the table. Severity: cosmetic.
   The script counts signed generator arrays (column multisets times $2^k$ signs). For $k=2$, the arrays $(g_1,g_2)$, $(g_2,g_1)$ and $(g_1,g_1g_2)$ give the same group, so the count overcounts groups. This is harmless for completeness, since it is redundant and nothing is missed. The words should be "signed generator arrays (column multisets up to $X\leftrightarrow Y$)".

3. **What the controls actually control.** Where: `README.md#02-search` Section 1, and the card's Description ("reproduce the brute-force census ... exactly"). Severity: cosmetic, but it matters for finding 1.
   - At $l=1$ every pure qubit state passes the "product" test, so the $(2,1)$ and $(3,1)$ controls validate the enumeration, the projector, the spectrum and the root extraction, but not the product filter.
   - $(3,2)$ is a genuine brute-force control (S42053 ran $(3,2)$), but it only confirms that nothing new appears.
   - $(4,2)$ is not in the S42053 brute force, which stops at $m=3$. S42053 part 3 only says the 48 values have $m_2=4$. So $(4,2)$ is a consistency check: the two parallel classes are recovered, including the double-root class at $l=2$. It is not a census reproduction.
   - The card's "Controls at (2,1),(3,1),(3,2),(4,2) reproduce the brute-force census of S42053 exactly" should say this.

4. **The $k=3$ orbit estimate is off by a factor of 8.** Where: `README.md#02-search` Section 3 and the card's Description ("about $2\cdot10^4$ orbits"). Severity: cosmetic; it is not in the Statement.
   The number of isotropic 3-dimensional subspaces of $\mathbb F_2^{16}$ is $(2^{16}-1)(2^{14}-1)(2^{12}-1)/21\approx2.09\cdot10^{11}$. That counts unsigned groups. With the $2^3$ sign patterns, signed groups number about $1.7\cdot10^{12}$. Divided by $2^8\,8!\approx1.03\cdot10^7$, that is about $1.6\cdot10^5$ signed orbits, not $2\cdot10^4$.

5. **The $l=7$ run is redundant.** Where: Proposition 2.1. Severity: cosmetic.
   $m_l\le m_{l+1}$ (proof file of [[S42047]]: postselect one output qubit on $\langle0|$, and $\langle0|P_\lambda\rangle=1$). So $m_7\ge9$ already follows from $m_6\ge9$. The $(8,1,7)$ run is a consistency check only.
   Likewise, by Theorem 1.3 of S42780 (an "iff" for $m_l\le m$), only the $k=2$ run at each $l$ is needed. The $k=1$ and $k=0$ cases are implied, so listing them is harmless.

### What I checked

**Symmetry (Section 3 of `README.md#01-normal-form`).**
- $K=(X+Y)/\sqrt2$ satisfies $K|0\rangle=\omega|1\rangle$ and $K|1\rangle=\omega^{-1}|0\rangle$, so $K|T\rangle=|T\rangle$ exactly.
- $KXK=Y$ and $KZK=-Z$, and $K^2=I$.
- Hence $\psi_{GSG^\dagger}=G\psi_S$ up to phase. Applying $K$ on a qubit swaps $X\leftrightarrow Y$ in that whole column, and its sign flips from $Z$ are absorbed by enumerating all $2^k$ sign patterns. Qubit permutations sort the columns.
- So every signed $k\times m$ array is equivalent to an enumerated one. Enumerating all arrays rather than groups is redundant but complete.
- The representatives `min(c, swapped)` keep exactly one element of each orbit $\{c,c'\}$. For $k=1$ that gives $\{I,X,Z\}$. For $k=2$ it gives 10 classes: $II,IZ,ZI,ZZ,IX,XI,XX,XY,XZ,ZX$.

**Counts.** Every "codes" entry in the table matches my hand count.
- $k=1$: $2\big(\binom{m+2}2-1\big)$, giving 10, 18, 28, 40, 54, 70, 88.
- $k=2$: the anticommuting column classes are $\{XY,XZ,ZX\}$, and I counted multisets with an even number of them. I subtracted the dependent arrays ($g_1=I$, $g_2=I$ or $g_1=g_2$; each case is a multiset from 3 classes, $3\binom{m+2}{m}-2$ in total) and multiplied by 4. This gives 392, 1400, 4040, 10200, 23352, 49572.
- So the commutation test, the rank test and the representatives behave as described.

**Script.**
- `pauli_bits` and `Tm` both put qubit 0 at the most significant bit.
- `apply` implements $i^{|a\wedge b|}X^aZ^b$ with $(X^aZ^bv)[x\oplus a]=(-1)^{b\cdot x}v[x]$, which gives the Hermitian $Y=iXZ$.
- `commute` counts the anticommuting positions.
- The $\mathbb F_2$ elimination is correct.
- The sequential $(1+s\,g)/2$ gives $\Pi_S$ because the generators commute.
- $F[a,x]=\overline{\psi(x\oplus a)}\psi(x)$, and the WHT butterfly gives $\sum_x(-1)^{b\cdot x}F[a,x]$, which equals $\langle X^aZ^b\rangle$ up to a phase. $E$ is normalised by $\|\psi\|^4$.
- The $10^{-9}$ cutoff and the zero-norm test are safe: nonzero entries are at least $2^{-4k-2m}\ge2^{-24}$ (finding 1c), and nonzero $\|\psi\|^2\gtrsim2^{-k-4}/200$.
- `[::2**k]` is valid by Lemma 2.1(c).
- The power-sum algebra is right: $s_1=2^l$ by purity, $p_j=s_j^{1/l}-1$, $e_2=(1-p_2)/2$, $e_3=(p_3-p_2+e_2)/3$.
- Clipping to $[0,1]$ and the $l=1$ case are harmless. Mislabels from rounding would show as "NEW", not vanish.

**Proposition 2.1.** The runs needed are $(5,2,3)$, $(6,2,4)$, $(7,2,5)$ and $(8,2,6)$, with $l=7$ following from $l=6$. All are in the table. The $k=0$ argument ($u=CT^{\otimes l}$ is $T$-type) is right. $\mathcal S_{17}$ is exactly the classes stab and $T$-type (12 edge midpoints plus 5 finite stabilizer values).

**Corollary 2.2.** $2,2,2,7/4,8/5,9/6$. So the ratio is at least $1.75>1.6415$ for $l\le4$, at least $3/2$ for $l\le6$, and $m_l\ge2l$ for $l\le3$.

**Controls.**
- I verified that the listed $\lambda$ give classes $(0,\tfrac19,\tfrac89)$ and $(\tfrac14,\tfrac14,\tfrac12)$, with 24 Bloch vectors each, together exactly S42053's 48 values.
- Orbit sizes 24 (a zero or a repeat) and 48 (distinct and nonzero) under the 48 octahedral symmetries are right.
- $8\cdot24+4\cdot48=384=48+336$.

# 05-referee-s42781

## Referee report on S42781 (second referee, after the repair)

Card: `ledger/cards/S42781-no-amortised-power-states-at-block-lengths-three-to-seven.md`
Proof: `README.md#02-search`, `code_spectra.py`. Uses S42780 (refereed), S42053 (refereed), S42047 (refereed).

Verdict: Correct

The Statement follows from Theorem 1.3 and Corollary 2.2 of S42780, S42053 parts 1-2, and the runs $(5,2,3)$, $(6,2,4)$, $(7,2,5)$, $(8,2,6)$, $(8,1,7)$, read as "only $T$-type, no NEW or NEAR line printed". The repaired product test cannot silently drop a product spectrum: a true product always reaches the candidate stage, and a candidate is either confirmed or printed as NEAR. The findings below are minor or cosmetic. None touches the Statement.

### Findings

1. **The constant in the no-false-negative bound.** Location: `README.md#02-search` Section 1a, "roots ... move by at most $O(\eta^{1/3})\approx10^{-4}$", and "$\rho\le7\cdot10^{-4}$". Severity: minor (the conclusion survives).
   - The step from $O(\eta^{1/3})$ to $10^{-4}$ drops the constant. Here is an honest version. Perturbing $e_2,e_3$ by at most $\eta$ gives $f+g$ with $|g(t)|\le3\eta$ for $|t|\le2$, and every root lies in $|t|\le2$.
   - So every root $t$ of $f+s g$, $s\in[0,1]$, satisfies $\prod|t-a_i|\le3\eta$, and it lies in the union of the discs $D(a_i,r)$ with $r=(3\eta)^{1/3}$.
   - By continuity along $s$, each connected component of that union holds equally many roots of $f$ and of $f+g$. So the bottleneck matching distance is at most the component diameter, $6r$.
   - Taking real parts, sorting (optimal for the bottleneck distance on $\mathbb R$) and clipping to $[0,1]$ (nonexpansive towards $[0,1]$) keep the bound $6r$. Products of $l$ factors in $[0,1]$ then move by at most $6lr$.
   - Rounding error $\eta$. Each Walsh-Hadamard output has error about $m\varepsilon\|\psi\|^2$, so each normalised entry has error about $2m\varepsilon\approx2\cdot10^{-15}$. Then $\delta s_2\lesssim2\cdot2^l\cdot3\cdot10^{-15}$, and since $s_2\ge(4/3)^l$, the $l$-th root gives $\eta\lesssim10^{-13}$. Even with the file's $\eta=10^{-12}$ we get $r\approx1.4\cdot10^{-4}$ and $\rho\le6\cdot7\cdot r\approx6\cdot10^{-3}<10^{-2}$ at $l=7$.
   - The imaginary-part test is safe too: every perturbed root is within $r<10^{-3}$ of a real root.
   - Fix: replace "$\approx10^{-4}$" and "$7\cdot10^{-4}$" by the $6l(3\eta)^{1/3}$ bound and a line on $\eta$. The margin is a factor of about 1.7 in the worst case. Realistically, simple and double roots are far more accurate ($\eta$ and $\eta^{1/2}$).

2. **The exact triple search can miss an $(a,b,b)$ class.** Location: `code_spectra.py`, lines 112-117. Severity: minor (no effect on the runs).
   - `vals` is rounded to 12 decimals, which adds an error of up to $5\cdot10^{-13}$ per value. The break test is `z < vals[j] - 1e-12`.
   - For a true class $a<b=c$, take $x\approx a$ and $y\approx b$ with errors $e_a,e_b$. Then $z-y=-e_a-2e_b$, which can reach about $-1.8\cdot10^{-12}$. The loop then breaks before the triple is tested.
   - The failure is not silent. `product_match` then returns a `NEAR(...)` class, which goes into `found` and is printed.
   - The table reports no NEAR line in any $l\ge3$ run, so no such miss occurred there. Section 1a's sentence "step 3 confirms it" should become "step 3 confirms it or prints it as NEAR".
   - Fix: break on `z < vals[j] - 1e-9`, or skip the rounding.

3. **The $(4,2)$ near-miss.** Location: `README.md#02-search` Section 1a, "had $\rho=2.4\cdot10^{-3}$ and no exact triple, so it is not a product". Severity: cosmetic. It is not used by the Statement.
   - By finding 2, "no exact triple" is not by itself a proof. The residual does settle it. A true product at $l=2$ has $\rho\le12(3\eta)^{1/3}\approx1.7\cdot10^{-3}<2.4\cdot10^{-3}$ for $\eta\le10^{-12}$ (realistically $\rho\le10^{-5}$).
   - The $(4,2)$ run only backs the side remark "$m_2\le4$ only for the 48 values". The Statement takes $m_2\ge4$ from S42053 part 1.

4. **The "gap" column is not evidence by itself.** Location: `README.md#02-search` Section 1, the table. Severity: cosmetic.
   - `min_rejected` only records arrays with $\rho\ge10^{-2}$, and arrays rejected by the imaginary-part test are recorded as $1.0$. So every gap is $\ge10^{-2}$ by construction.
   - The values $0.029$ to $0.099$ are informative only in that they are not barely above the threshold. Completeness rests on finding 1, not on the gap.

5. **"No amortisation at all" in the Description.** Location: card, Description, "No block length tested shows any amortisation at all". Severity: cosmetic.
   - For the 336 values with $m_1=3$, the bound $m_3\ge6$ is below $3m_1=9$. Amortisation at $l=3$ is therefore not excluded for them.
   - What the runs show is narrower: no non-$T$-type product class appears at $k\le2$. The second half of the sentence ("every product state found ...") is accurate. Suggest "no code with at most two generators shows amortisation".

6. **Redundant runs in Proposition 2.1.** Location: `README.md#02-search` Proposition 2.1, proof. Severity: cosmetic.
   - Theorem 1.3 of S42780 is an "iff" at each fixed $m$. So $m_l\le l+2$ already forces a code with $k=2$ at $m=l+2$, and the $k=0,1$ cases are implied. The proof's case split over $m=m_l(\lambda)$ is also valid.
   - $m_7\ge9$ is given both by the $(8,1,7)$ run and by $m_7\ge m_6\ge9$ (monotonicity, S42047 proof file).

### What I checked

**Symmetry and enumeration (question 1).**
- $K=(X+Y)/\sqrt2$ is the $\pi$ rotation about $(1,1,0)/\sqrt2$, the Bloch vector of $|T\rangle$. So $K|T\rangle\propto|T\rangle$, and $K$ acts as $X\leftrightarrow Y$, $Z\to-Z$.
- $\Pi_{GSG^\dagger}T^{\otimes m}=G\Pi_ST^{\otimes m}$ up to phase, so the decoded outputs are Clifford-equivalent and $m_l$ is preserved.
- $K$ on a qubit relabels that whole column and flips signs, and all $2^k$ sign patterns are enumerated. Qubit permutations sort the columns. `combinations_with_replacement` over the representatives `min(c, swapped)` covers every sorted multiset: $\{I,X,Z\}$ for $k=1$, and the 10 classes $II,IZ,ZI,ZZ,IX,XI,XX,XY,XZ,ZX$ for $k=2$.
- Arrays are enumerated rather than groups, which is redundant but complete. `commute` counts the positions where both entries are non-identity and differ.
- The $\mathbb F_2$ elimination is correct. Independence gives $-I\notin S$: every nonempty product has a nonzero symplectic vector.
- Spot check of the counts: for $k=1$, $2(\binom{m+2}2-1)$ gives 10 and 88. The 10 column classes for $k=2$ agree with the first referee.

**Product test (question 2).**
- A true product with $(a,b,c)$, repeated or zero entries included, passes step 2 (finding 1).
- In step 3 the spectrum contains $a,b,c$: the entries with one factor and the rest equal to 1. Zeros enter `vals` exactly, through the padding, whenever some component is $0$ and $l\ge1$. The loop allows $y=x$, and the break condition is monotone in $j$.
- Only the $(a,b,b)$ rounding edge can fail, and then visibly (finding 2).
- Known classes are compared exactly first. A mislabel would print as NEW, not vanish.
- The power-sum algebra is right: $p_j=s_j^{1/l}-1$, $e_2=(1-p_2)/2$, $e_3=(p_3-p_2+e_2)/3$.
- The multiset $\{1,a,b,c\}^{\otimes l}$ determines $\{a,b,c\}$, through the power sums. So the class label is well defined.

**Spectrum (question 3).**
- $\sum_x(-1)^{b\cdot x}\overline{\psi(x\oplus a)}\psi(x)=\langle\psi|X^aZ^b|\psi\rangle$. This equals the Hermitian Pauli's expectation up to the phase $i^{|a\wedge b|}$, so the squares agree. The butterfly in `wht` is the standard one, and the bit order matches `Tm` and `pauli_bits` (qubit 0 most significant).
- `apply` implements the Hermitian $i^{|a\wedge b|}X^aZ^b$. The sequential $(1+sg)/2$ equals $\Pi_S$ because the generators commute.
- `[::2**k]`. By S42780 part 2, the sorted nonzero list is a concatenation of blocks, one per value, each of length divisible by $2^k$. A progression of step $2^k$ from index 0 picks exactly length$/2^k$ entries from each block. Interleaving of values that are equal up to rounding only perturbs entries by about $10^{-14}$.
- The cutoff $E>10^{-9}$ is harmless. A dropped value changes `full` by less than $10^{-9}$ in sup norm and does not break the block alignment.
- The zero-norm test is safe: a nonzero $\|\psi_S\|^2=2^{-k}\sum_{s}\langle s\rangle_T$ lies in $2^{-k-4}\mathbb Z[\sqrt2]$ with bounded conjugate, so it is far above $10^{-12}$.

**Proposition 2.1 and Corollary 2.2 (question 4).**
- $\lambda\notin\mathcal S_{17}$ gives $\lambda\notin\{0,\pm1,\pm i\}$, so Theorem 1.3 applies. Its $k=0$ output $T^{\otimes l}$ is $T$-type.
- $\mathcal S_{17}$ is exactly the set of $\lambda\in\mathbb C$ in class stab ($\{1,0,0\}$: the 6 axis points minus $\lambda=\infty$) or class $T$-type ($\{\frac12,\frac12,0\}$): $\omega^{\pm1},\omega^{\pm3}$ on the equator, and $\pm(\sqrt2\pm1)$ and $\pm i(\sqrt2\pm1)$ in the $xz$ and $yz$ planes, 12 in all.
- The runs give $m_3\ge6$, $m_4\ge7$, $m_5\ge8$, $m_6\ge9$ and $m_7\ge9$.
- With $m_1\ge2$ and $m_2\ge4$, the ratios are $2,2,2,1.75$ for $l\le4$, so $\ge1.75>1.6415$, and $1.6$ and $1.5$ for $l=5,6$, so $\ge3/2$ for $l\le6$. Also $m_l\ge2l$ for $l\le3$.
- The Statement uses exactly these inputs.
