# auto-S42050-code-postselection (agent A, run 6)

Card attacked: [[S42050]] (Q RATES). It asks whether there are enough $\lambda\in\mathbb Q(\zeta_8)$ whose power states $P_\lambda^{\otimes l}$, $P_\lambda=|0\rangle+\lambda|1\rangle$, have amortised exact $T$-rate below $1.6415$. A yes gives [[S41810]] through the refereed reduction [[S42051]], so the card is live on a one-hop chain to a goal.

Reserved ids: S42780 to S42819 (agent A). They lie above S42779, the highest id reserved by an open pull request (PR 77).

## Why this card, and what is different from the last attempt

The previous run (S42053, merged in PR 70) ruled out blocks of length 2 by brute force over all $(m+l)$-qubit stabilizer states. That method dies at 7 qubits ($8\cdot10^{10}$ states). The next decisive case is $m_3(\lambda)\le4$.

## Method

1. **Normal form (to prove).** Every stabilizer state on $A|B$ is local-Clifford equivalent to $r$ Bell pairs with $|0\rangle$ on the remaining qubits (Fattal, Cubitt, Yamamoto, Bravyi, Chuang, quant-ph/0406168). By nullity, an output proportional to $P_\lambda^{\otimes l}$ forces $r=l$. Hence
   $m_l(\lambda)\le m$ iff some Clifford $C$ has $(\langle0^{m-l}|\otimes I)\,C\,|T\rangle^{\otimes m}$ Clifford-equivalent to $P_\lambda^{\otimes l}$.
   Equivalently, $T^{\otimes m}$ is projected onto a stabilizer code with $m-l$ generators and then decoded. This is the Campbell–Browne normal form of distillation protocols (arXiv:0908.0838), to be checked.
2. **Spectrum test.** The squared Pauli spectrum $\{\langle Q\rangle^2\}$ is a Clifford invariant. For $P_\lambda^{\otimes l}$ it is the product of the single-qubit spectra $\{1,a,b,c\}$, with $(a,b,c)$ the squared Bloch components. The test is to compute the logical spectrum of the projected state and check whether it factorises.
3. **Search.** The search space is (number of codes) $\times$ (one spectrum each), not all stabilizer states. Cases with $m-l=1$ cost only $2(4^m-1)$ codes for every $m$; $(m,l)=(6,4)$ costs about $5.6\cdot10^6$ codes.

## Log

- 2026-12-02: claim opened.
- 2026-12-02: normal form proved (`README.md#01-normal-form`, card S42780). The Choi state is a bipartite stabilizer state, the Fattal et al. normal form applies, and nullity forces all $l$ outputs to be Bell-paired.
- 2026-12-02: `code_spectra.py` written. Controls reproduce the S42053 census (48 and 384 values) exactly. Codes with $k\le2$ generators for $m\le8$ give only $T$-type products at $l\ge3$, which yields S42781: $m_3\ge6$, $m_4\ge7$, $m_5\ge8$, $m_6\ge9$, $m_7\ge9$, so no rate below 1.6415 at $l\le4$. Question S42782 (no amortisation) is stated.
- Literature searched (2026-12-02, web): Campbell–Browne, arXiv:0908.0838 (projection-and-decoding for distillation, fidelity version), and work on postselected T-count lower bounds (Gosset–Kothari–Wu; Beverland et al., arXiv:1904.01124). None of them treats amortised exact synthesis of single-qubit power states.
- 2026-12-02: S42780 refereed Correct (`referees.md#03-referee-s42780`). S42781 first referee: Gap (fixable), the floating-point product test might give false negatives (`referees.md#04-referee-s42781`). Repaired with a full-spectrum residual, a $10^{-2}$ candidate threshold and exact triple confirmation (`README.md#02-search`, Section 1a). The repair found four stabilizer arrays at $(4,2)$ that the old test had missed; all conclusions unchanged, and every rejected array is at residual $\ge0.029$. Sent to a new referee (`referees.md#05-referee-s42781`).
- Next: an orderly enumeration of $k=3$ codes at $m=8,9$ (about $1.6\cdot10^5$ signed orbits at $m=8$) would settle $l=5,6$ at the 1.6415 threshold. A proof of S42782 would need an additive monotone.

# 01-normal-form

## Power states from T states are code projections: normal form and spectrum test

Proof file for [[S42780]] (and the method of [[S42781]]). Notation of [[S42047]]: a stabilizer map from $m$ to $l$ qubits is $v\mapsto(I_l\otimes\langle0^a|)\,C\,(v\otimes|0^b\rangle)$ with $C$ Clifford, $P_\lambda=|0\rangle+\lambda|1\rangle$, and $m_l(\lambda)$ is the least $m$ with $P_\lambda^{\otimes l}$ a nonzero multiple of a stabilizer image of $|T\rangle^{\otimes m}$. All Paulis below are Hermitian ($\pm$ tensor products of $I,X,Y,Z$). For a state $\psi$, write $\mathrm{Stab}(\psi)$ for the group of Paulis $Q$ with $Q\psi=\psi$.

### 1. Normal form

**Lemma 1.1 (bipartite stabilizer states; Fattal, Cubitt, Yamamoto, Bravyi, Chuang, quant-ph/0406168, Sec. IV).** For a stabilizer state $\Psi$ on $A\sqcup B$ with $|A|=m$ and $|B|=l$, there are Cliffords $C_A$, $C_B$ and $0\le r\le\min(m,l)$ such that $(C_A\otimes C_B)\Psi$ is proportional to $|\Phi^+\rangle^{\otimes r}\otimes|0^{m-r}\rangle_A\otimes|0^{l-r}\rangle_B$. Here the $r$ Bell pairs join the first $r$ qubits of $A$ to the first $r$ qubits of $B$.

**Lemma 1.2 (nullity).** Let $\nu(\psi)=n-\log_2|\mathrm{Stab}(\psi)|$. If $P_\lambda$ is not a stabilizer state, then $\nu(P_\lambda^{\otimes l})=l$. If $u$ is any vector on $r$ qubits and $D$ a Clifford on $l\ge r$ qubits, then $\nu(D(u\otimes|0^{l-r}\rangle))\le r$.

*Proof.* Let $Q=Q_1\otimes\dots\otimes Q_l$, up to sign, stabilize $P_\lambda^{\otimes l}$ (normalised). Then $1=|\langle Q\rangle|=\prod_j|\langle P_\lambda|Q_j|P_\lambda\rangle|/\|P_\lambda\|^2$, so every factor has modulus 1 and $P_\lambda$ is an eigenvector of each $Q_j$. A non-stabilizer qubit is an eigenvector of no non-identity Pauli, so $Q=\pm I$, and only $+I$ fixes the state. For the second claim, $\mathrm{Stab}$ contains the $2^{l-r}$ products of $DZ_jD^\dagger$, $j>r$. $\square$

**Theorem 1.3.** Let $\lambda\notin\{0,\pm1,\pm i\}$ (equivalently, $P_\lambda$ is not a stabilizer state) and $m\ge l$. Then $m_l(\lambda)\le m$ if and only if there is a group $S$ of Paulis on $m$ qubits with the following three properties:
- $S$ is generated by $k=m-l$ commuting, independent Paulis and $-I\notin S$;
- $\psi_S=\Pi_S|T\rangle^{\otimes m}\ne0$, where $\Pi_S=2^{-k}\sum_{s\in S}s$;
- the decoded state of $\psi_S$ is Clifford-equivalent to a multiple of $P_\lambda^{\otimes l}$.

Here *decoding* means: choose a Clifford $C$ with $CsC^\dagger\in\langle Z_1,\dots,Z_k\rangle$ for $s\in S$, so that $C\psi_S=|0^k\rangle\otimes u$, and take $u$. Two choices of $C$ give Clifford-equivalent $u$.

(The restriction to the code space of a Clifford that maps $S$ onto itself maps logical Paulis to logical Paulis, so it acts as a Clifford on the $l$ logical qubits.)

*Proof.* ($\Leftarrow$) If $u=cDP_\lambda^{\otimes l}$ with $D$ Clifford and $c\ne0$, then $v\mapsto D^{-1}(\langle0^k|\otimes I)Cv$ is a stabilizer map sending $|T\rangle^{\otimes m}$ to $cP_\lambda^{\otimes l}$, so $m_l(\lambda)\le m$.

($\Rightarrow$) Let $m'=m_l(\lambda)\le m$. By that same remark, $P_\lambda^{\otimes l}$ is also a stabilizer image of $|T\rangle^{\otimes m}$. By Lemma 1.1 of [[S42053]] there is a stabilizer state $\Psi$ on $m+l$ qubits with $P_\lambda^{\otimes l}\propto\sum_xv_x\Psi(x,\cdot)$, where $v=|T\rangle^{\otimes m}$. Write $\Psi\propto(C_A^{-1}\otimes C_B^{-1})\Psi_0$ with $\Psi_0$ the normal form of Lemma 1.1. The bilinear contraction satisfies $\sum_xv_x((G\otimes H)\Phi)(x,\cdot)=H\sum_x(G^{\mathsf T}v)_x\Phi(x,\cdot)$, so
$$P_\lambda^{\otimes l}\ \propto\ C_B^{-1}\Big(\big((\langle0^{m-r}|\otimes I_r)\,C'v\big)\otimes|0^{l-r}\rangle\Big),\qquad C'=(C_A^{-1})^{\mathsf T},$$
where $C'$ is a Clifford (transpose and inverse of a Clifford are Clifford), after reordering qubits. By Lemma 1.2, $l=\nu(\text{left side})\le r\le l$, so $r=l$ and $P_\lambda^{\otimes l}\propto C_B^{-1}(\langle0^{k}|\otimes I_l)C'v$. Put $S=\{C'^{\dagger}Z^{e}C':e\in\mathbb F_2^k\}$, with $Z^e$ acting on the $k$ postselected qubits. Then $(\langle0^k|\otimes I)C'=(\langle0^k|\otimes I)C'\Pi_S$, so the output is the decoding of $\psi_S$ composed with the Clifford $C_B^{-1}$, and $\psi_S\ne0$. $\square$

This is the projection-and-decoding form that Campbell and Browne (arXiv:0908.0838) proved for distillation protocols. Here it is exact, with no fidelity, and the nullity step forces full Schmidt rank.

### 2. The spectrum test

For a nonzero vector $w$ on $n$ qubits, let $\mathrm{spec}(w)$ be the multiset $\{\langle w|Q|w\rangle^2/\langle w|w\rangle^2\}$ over the $4^n$ unsigned Paulis $Q$.

**Lemma 2.1.** (a) If $D$ is a Clifford, then $\mathrm{spec}(Dw)=\mathrm{spec}(w)$. (b) If $P_\lambda$ has normalised Bloch vector $(x,y,z)$ and $(a,b,c)=(x^2,y^2,z^2)$, then $\mathrm{spec}(P_\lambda^{\otimes l})$ is the multiset of products $s_1\cdots s_l$ with each $s_j\in\{1,a,b,c\}$. (c) Let $S$, $\psi_S\ne0$ and $u$ be as in Theorem 1.3. Then $\mathrm{spec}(\psi_S)$ consists of $2^k$ copies of $\mathrm{spec}(u)$ together with $4^m-2^{k}4^{l}$ zeros.

*Proof.* (a) Conjugation by $D$ permutes the unsigned Paulis. (b) The expectation of a product Pauli in a product state is the product of the single-qubit expectations, which are $1,x,y,z$. (c) Write $C\psi_S=|0^k\rangle\otimes u$. A Pauli that anticommutes with some $s\in S$ has expectation $0$ in $\psi_S$, because $\langle Q\rangle=\langle Qs\rangle=-\langle sQ\rangle=-\langle Q\rangle$. The Paulis commuting with $S$ form $N(S)$, of order $2^{k}4^{l}$, and they split into $4^l$ cosets $sL$ of $S$. Each coset has a fixed $|\langle\cdot\rangle|$, since $s\psi_S=\psi_S$. The cosets correspond bijectively, through $C$, to the $l$-qubit Paulis $I\otimes Q'$, and $\langle\psi_S|C^\dagger(I\otimes Q')C|\psi_S\rangle=\langle u|Q'|u\rangle$. $\square$

**Corollary 2.2.** If $m_l(\lambda)\le m$ for a non-stabilizer $\lambda$ with squared Bloch components $(a,b,c)$, then some $S$ as in Theorem 1.3 has a logical spectrum equal to $\{1,a,b,c\}^{\otimes l}$, the multiset of products.

The multiset $\{a,b,c\}$ determines $\lambda$ up to the 48 sign changes and permutations of the Bloch axes. These are the single-qubit Cliffords together with complex conjugation, which preserves $m_l$ because $\overline{|T\rangle}=S^\dagger|T\rangle$ up to phase. The five stabilizer values have $\{a,b,c\}=\{1,0,0\}$, and the twelve $T$-type values (the twelve edge midpoints of the octahedron) have $\{a,b,c\}=\{\tfrac12,\tfrac12,0\}$.

### 3. Symmetry used in the search

$|T\rangle^{\otimes m}$ is fixed, up to phase, by permutations of the qubits and by $K=(X+Y)/\sqrt2$ on any qubit. $K$ is a Clifford ($X\leftrightarrow Y$, $Z\mapsto-Z$), and it is the $\pi$ rotation about the Bloch axis $(1,1,0)/\sqrt2$ of $|T\rangle$. If $G$ is a product of such symmetries, then $\psi_{GSG^\dagger}=G\psi_S$ up to phase, so $S$ and $GSG^\dagger$ give Clifford-equivalent outputs. Write the $k$ generators as a $k\times m$ array of single-qubit Paulis. It suffices to enumerate the columns as a multiset, each column up to $X\leftrightarrow Y$, with all $2^k$ sign patterns of the generators. The generator choice is irrelevant, since any generating set of $S$ gives the same $\Pi_S$.

`code_spectra.py m k` does exactly this: it keeps the commuting, independent arrays, computes $\psi_S$ and $\mathrm{spec}(\psi_S)$ (Walsh–Hadamard transform of $\overline{\psi(x\oplus a)}\psi(x)$ for each $a$), divides the nonzero part by $2^k$, and tests the product structure of Lemma 2.1(b). The test compares the full logical spectrum (zeros included) with $\{1,a,b,c\}^{\otimes l}$: known classes exactly, other candidates through a full-spectrum residual below $10^{-2}$ followed by an exact search over spectrum triples. `README.md#02-search`, Section 1a, describes it and shows that it cannot miss a product. It reports every $\{a,b,c\}$ found.

# 02-search

## Search results and consequences

Proof file for [[S42781]], using the normal form and spectrum test of `README.md#01-normal-form` ([[S42780]]). $\mathcal S_{17}$ is the set of the 5 stabilizer and 12 $T$-type values, as in [[S42053]].

### 1. Runs

All runs went through `scripts/run_capped.py --gib 2`, and each peaked below 0.05 GiB. In the table, "arrays" counts the signed generator arrays the script visits: column multisets up to $X\leftrightarrow Y$, commuting and independent, times $2^k$ sign patterns. Several arrays can generate the same code, which is harmless. The column "gap" is the smallest full-spectrum residual among rejected arrays (Section 1a), and $k=m-l$.

| $m$ | $k$ | $l$ | arrays | gap | classes $\{a,b,c\}$ found |
|---|---|---|---|---|---|
| 2 | 1 | 1 | 10 | — | stab, $T$-type, $(0,\tfrac19,\tfrac89)$, $(\tfrac14,\tfrac14,\tfrac12)$ |
| 3 | 1 | 2 | 18 | 0.056 | $T$-type |
| 3 | 2 | 1 | 392 | — | stab, $T$-type, 12 further classes |
| 4 | 1 | 3 | 28 | 0.099 | $T$-type |
| 4 | 2 | 2 | 1400 | 0.029 | stab, $T$-type, $(0,\tfrac19,\tfrac89)$, $(\tfrac14,\tfrac14,\tfrac12)$; one near-miss class rejected exactly |
| 5 | 1 | 4 | 40 | 0.085 | $T$-type |
| 5 | 2 | 3 | 4040 | 0.038 | $T$-type |
| 6 | 1 | 5 | 54 | 0.075 | $T$-type |
| 6 | 2 | 4 | 10200 | 0.043 | $T$-type |
| 7 | 1 | 6 | 70 | 0.068 | $T$-type |
| 7 | 2 | 5 | 23352 | 0.045 | $T$-type |
| 8 | 1 | 7 | 88 | 0.063 | $T$-type |
| 8 | 2 | 6 | 49572 | 0.046 | $T$-type |

### 1a. The product test, and why it cannot miss a product

For each array the script forms the full sorted logical spectrum $F$: the nonzero part of $\mathrm{spec}(\psi_S)$ divided by $2^k$, padded with zeros to $4^l$ entries. Then:
1. **Known classes, exactly.** $F$ is compared with the full product spectra of $(0,0,1)$ and $(0,\tfrac12,\tfrac12)$ (sup-norm tolerance $10^{-9}$).
2. **Candidates.** Otherwise $(a,b,c)$ is estimated as the roots of $t^3-t^2+e_2t-e_3$, from the first three power sums of $F$. The script computes the full-spectrum residual $\rho=\|\mathrm{sort}(\{1,a,b,c\}^{\otimes l})-F\|_\infty$, with zeros included, so no entry can fall on the wrong side of a cutoff. If $\rho\ge10^{-2}$ the array is rejected.
3. **Exact confirmation.** For a candidate ($\rho<10^{-2}$), every triple of spectrum values summing to 1 is tested exactly (tolerance $10^{-9}$). A true product contains $a$, $b$ and $c$ among its spectrum values (a product with one factor $\ne1$), so this step needs no root finding.

*No false negatives.* Suppose $F$ is a product spectrum for $(a,b,c)$. Then its power sums are exact up to rounding $\eta\lesssim10^{-12}$ (at most $4^8$ terms of size $\le1$). The roots of a cubic with all roots in $[0,1]$ move by at most $2(3\eta)^{1/3}$, the worst case being a triple root. Sorting is 1-Lipschitz in the sup norm, and $\{1,a,b,c\}^{\otimes l}$ is $3l$-Lipschitz in $(a,b,c)$ in the sup norm. Hence $\rho\le6l(3\eta)^{1/3}\le6\cdot10^{-3}<10^{-2}$ for $l\le7$ (the second referee estimates $\eta\lesssim10^{-13}$, which gives a wider margin), and the product reaches step 3. Step 3 either confirms it or prints it as NEAR; it never drops it. No NEAR line appears in any run with $l\ge3$. The "gap" column is at least $10^{-2}$ by construction; it records how far the rejected arrays are, not extra evidence. The near-miss at $(4,2)$ is not a product, because its residual $\rho=2.4\cdot10^{-3}$ exceeds the bound $12(3\eta)^{1/3}\approx1.7\cdot10^{-3}$ for a true product at $l=2$; this run is not used by the Statement. (A first version of the script compared root-derived spectra at tolerance $10^{-7}$. It missed four stabilizer arrays at $(4,2)$, which the referee's objection anticipated; the version described here replaced it, and every run above was redone with it.)

**Controls against the brute force of [[S42053]].** The two classes found at $(m,l)=(2,1)$ each have an orbit of 24 values under the 48 symmetries of Corollary 2.2. Together they are exactly the 48 values with $m_1=2$ listed in S42053 part 2:
- $(0,\tfrac19,\tfrac89)$ contains $3\pm2\sqrt2$, $2^{\pm1/2}$ and $(2\sqrt2\pm i)/3$, each with $i^s$;
- $(\tfrac14,\tfrac14,\tfrac12)$ contains $(1\pm i)(1\pm2^{-1/2})$, $\sqrt2\pm i$ and $(\sqrt2\pm i)/3$.

At $(3,1)$ the 12 further classes have orbit sizes 24 (eight classes) and 48 (four classes), which add up to $192+192=384$. That is the brute-force count of values with $m_1\le3$ outside $\mathcal S_{17}$. At $l=1$ the product filter is vacuous, since every one-qubit spectrum is $\{1,a,b,c\}$. These two runs therefore control the normal form, the symmetry reduction and the spectrum computation, not the product test. At $(3,2)$ the result agrees with S42053 part 1, which comes from the brute force. The $(4,2)$ run is a consistency check with S42053 part 3, not a reproduction: the brute force stopped at $m=3$. It also shows that $m_2(\lambda)\le4$ holds only for the 48 values with $m_1=2$, besides $\mathcal S_{17}$.

### 2. Consequences

**Proposition 2.1.** For every $\lambda\notin\mathcal S_{17}$:
- $m_3(\lambda)\ge6$;
- $m_4(\lambda)\ge7$;
- $m_5(\lambda)\ge8$;
- $m_6(\lambda)\ge9$;
- $m_7(\lambda)\ge9$.

*Proof.* Fix $l\in\{3,\dots,7\}$ and suppose $m_l(\lambda)\le m$. By Theorem 1.3 of `README.md#01-normal-form` some code with $k=m-l$ generators produces $P_\lambda^{\otimes l}$. By Corollary 2.2 its logical spectrum is the product spectrum of $\{a,b,c\}$. The table lists every such class for $k=1$ (all $l\le7$) and $k=2$ (all $l\le6$), and for $l\ge3$ the only class is $T$-type. For $k=0$ the only output is $T^{\otimes l}$ itself, again $T$-type. So $m-l\ge3$ for $l\le6$ and $m-l\ge2$ for $l=7$. The values in $\mathcal S_{17}$ are exactly those with class stab or $T$-type (Corollary 2.2). $\square$

**Corollary 2.2.** No $\lambda\notin\mathcal S_{17}$ has $m_l(\lambda)/l<1.6415$ for any $l\le4$. Also $m_l(\lambda)\ge2l$ for $l\le3$, and $m_l(\lambda)/l\ge\tfrac32$ for $l\le6$.

*Proof.* Combine Proposition 2.1 with S42053 part 1 ($m_2\ge4$) and S42053 part 2 ($m_1\ge2$), and check $6/3=2$, $7/4=1.75$, $8/5=1.6$ and $9/6=1.5$. $\square$

### 3. What this does to S42050, and what is left

$k\le2$ never produces a product of non-$T$-type states with $l\ge3$. At $l\le2$ the only products are the trivial ones: copies prepared independently in parallel, as $(4,2)$ shows. No code with at most two generators shows amortisation. (For the 336 values with $m_1=3$, $m_3\ge6<9$ leaves amortisation at $l=3$ through three-generator codes open.) To reach rate $<1.6415$ at $l=5$ one needs $k=3$ at $m=8$, and at $l=6$ one needs $k=3$ at $m=9$. With 36 column classes, the enumeration has $\binom{43}{8}\approx1.5\cdot10^8$ multisets before the $GL_3(\mathbb F_2)$ reduction, which is too many for this Python script. The orbits of signed $k=3$ codes under the symmetry number only about $1.6\cdot10^5$ for $m=8$ (the isotropic count $2.1\cdot10^{11}$ times $2^3$ signs, divided by $2^8\,8!$), so an orderly enumeration would make it feasible.

The evidence motivates question [[S42782]]: is $r(\lambda)\ge2$ for every $\lambda\notin\mathcal S_{17}$? A yes answers [[S42050]] in the negative, because [[S42049]] needs hundreds of values with rate in $(1,1.6415)$. It would close the Vandermonde route [[S42047]] to [[S41810]].

None of this moves [[S41800]] or [[S41810]].
