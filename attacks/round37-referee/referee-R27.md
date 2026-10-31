# Round 37 referee R27

Cards: S3516, S3569, S3612, S3613, S3673, S3674. Each verdict was written before reading the card's History.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3516 | Minor | yes | Formula, $C_{B,\{j,l\}}$ and mod-16 clause follow from S3502. $N^{\mathrm{odd}}_B$ is undefined in the sealed text and the gloss "wedges" is loose (a wedge has even parity); one-line definition repairs it. |
| S3569 | Minor | yes | All four claims, the refinement and $q_7=315/2048$ check. Only slip: $O(n^2\log(1/\delta))$ is not uniform as $\delta\to1$ (ceiling stays 1); read it for fixed $\delta$. The displayed bounds are exact. |
| S3612 | Overclaimed | unknown | Pointer proves $R_{k+4}\le8R_k$ for word rank, not $\chi(F^{\otimes8l+r})\le8^l\chi(F^{\otimes r})$: an arbitrary stabilizer term has no letter slot. In-particular clauses and $c_F\le3/8$ stand, re-proved by hand. |
| S3613 | Correct | yes | Certificate decoded into 15 words over $\{a,b,c\}$; the identity for $v^{\otimes5}$ checked by hand on all 32 monomials; $L(v)\propto F^{\otimes2}$ checked. Numerics of the three rates check. |
| S3673 | Correct | yes | At $x\in\Omega_{T,b}^H$ only pieces of $T$ are active; S3660 or S3665 collapses the sum; taking moduli and the branch relations give every clause. |
| S3674 | Correct | yes | Sign chain (G2), (F3), $\tilde c^+-i\tilde c^-=(1-i)(c_{l_3}+\overline{\eta^*}c_{12})$ all recomputed; both $\tilde c_{1234}^\pm\in M$ and $1-i=-i\varpi$ give the conclusion. |

## Clauses that stand

**S3612.** With $V,a,b,c,v,z$ as in its Description and $R_k=R_k(V,v)$ of S3600:

- $R_{k+4l}\le8^lR_k$ for $k\ge1$, $l\ge0$, hence $\chi(F^{\otimes2k+8l})\le8^lR_k$.
- The sealed first clause at $r=2$ only: $\chi(F^{\otimes2+8l})\le2\cdot8^l=8^l\chi(F^{\otimes2})$.
- $\chi(F^{\otimes4})\le3$.
- $\chi(F^{\otimes4+8l})\le3\cdot8^l$.
- $c_F\le3/8$.

Does not stand as proved: the first clause for general $r\ge2$ with true $\chi(F^{\otimes r})$. Nothing has it in `uses` (grep of `ledger/cards`), so no user is lost.

## `uses` corrections

- S3516: none. S3500 supplies only the definition of $\mathrm{Alt}_n$; keep.
- S3569: none. S3568 is rightly `related` only: the Statement redefines its quantities.
- S3612: add S3613. The proof needs the explicit 15-word identity, whose only copy in the repository is the S3613 certificate. No cycle: S3613 uses only S3611.
- S3613: none.
- S3673: none.
- S3674: none.

## Notes

**S3516.** $C_{B,T}=(-1)^{e_B(T)}$ at $|T|=3$; $C_{B,\{j,l\}}=\sum_{m\ne j,l}(-1)^{e_B(\{j,l,m\})}$. Repair: $N^{\mathrm{odd}}_B(j,l):=|\{m\notin\{j,l\}:e_B(\{j,l,m\})\text{ odd}\}|$ (route Corollary 2.3). Odd means one edge or a triangle; a wedge has two edges. $-8(\pm1)\equiv8\pmod{16}$ and $e_3(z)=\binom{|z|}3$ on $\{0,1\}^n$. Hand checks at $n=3$: $B=0$ gives $F=(-1)^{|z|}$; $B$ a single edge gives $F=-(-1)^{|z|}$, with $C_{B,\{1,2\}}=1-2=-1$ and cubic coefficient $+8$. Both agree.

**S3569.** Checked:
- Claim 1 and $|\mathcal F_\pi|\le4(n/4+2)^j$ via $D_j(m)\le(m+1)^j$ and $\lceil n/4\rceil+1\le n/4+2$.
- Claim 3 term by term: $m_i\ge n/4-1$, Bernoulli at $x=4(k+1)/n\le1$.
- Claim 4: the strict $<1$ at $\delta=0$ is valid since $(1-q_k/2)^p<e^{-pq_k/2}\le\binom nk^{-1}$.
- Refinement: $\lceil|Q_i|/b\rceil\le n/(4b)+1$, so blocks $+1\le n/(4b)+3$; core dimension $\le4jb\le T_4$; triples still $\ge\lfloor n/4\rfloor$.
- $q_7=4\cdot630/4^7=315/2048$, $2/q_7=4096/315<13.01$, $8\cdot7\cdot8=448$.
- S3568 at $T_4<0$: no jump cell exists, but its negation needs only one threshold pair, so the negative answer holds.

Repair of the $O$: $\lceil13.01\ln(1/\delta)\rceil\le1+13.01\ln(1/\delta)$, so $O(n^2(1+\log(1/\delta)))$ uniformly. Unsealed error: see flags.

**S3612.** Why the first clause is not proved: $E$ acts on $V$ only, and a term of a general decomposition need not have a letter in any slot. $V$ is not a stabilizer code (the stabilizer groups of $a,b,c$ share no non-identity Pauli), so projecting into $V$ does not keep terms stabilizer. Passing through $R_k$ goes the wrong way: $R_k\ge\chi(F^{\otimes2k})$. The clause would follow from $\chi(F^{\otimes8})\le8$, but only $\chi(F^{\otimes8})\le R_2^2=9$ is proved. No counterexample: one would need a lower bound on $\chi$.

Proof of what stands, independent of the unseen paper and of the wiki's narrative:
- Letters: $L(a)=(i,i,i,-i)$, $L(b)=(1-i,0,0,1+i)$, $L(c)=(1,i,i,1)=L(a)+L(b)$ are stabilizer states, and $L(a+zb)=\big((1+\sqrt3)(1+i)/2,\ i,\ i,\ (1-\sqrt3)(1-i)/2\big)=\frac{i}{(1+\sqrt3)(1+i)}F^{\otimes2}$. Hand-checked entrywise.
- $(1-z)aa-bb+zcc=aa+z\,ab+z\,ba+(z-1)bb=v^{\otimes2}$ by $z^2=z-1$.
- Start from the 15-word identity (S3613 notes). $\tau:a\mapsto b,\ b\mapsto-c,\ c\mapsto-a$ has $\tau^3=1$, $\tau v=-zv$, so $S=\tau^{\otimes4}\otimes\tau^2$ fixes $v^{\otimes5}$. The $S$-image has words bbbbc, cccca, aaaab, bbccc, ccbbc, bccba, cbbca, babac, ababc, baabb, abbab, ccaab, aaccb, cacaa, acaca.
- Shared words and coefficients (first, image): bbccc and ccbbc $(1-z,-z)$; baabb and abbab $(-z,-1)$; cacaa and acaca $(1,1-z)$. So $\alpha_w=z\beta_w$ on all six. Appending $a$ and $zb$ gives 24 words, grouped by first letter as $8+8+8$ (each group is $3+3+2$: first-only, image-only, shared).
- $A+C=v^{\otimes5}$, $B+C=zv^{\otimes5}$; then $E(a)+E(b)=E(c)$ by $-z^2=1-z$, and $E(v)=A+C$ by $z(1-z)=1$. Substitution in slot 1 gives $R_{k+4}\le8R_k$ for $k\ge1$.

**S3613.** Decoding the certificate: $k=10-\#b$; rows of `W` of the form $(1,1)$ on a qubit pair mark the $b$ slots; `l` is $0$ on $a$ and $1$ on $b,c$. Term order: aaaaa, bbbbb, ccccc, aabba, bbaaa, abbab, baabb, acaca, cacaa, accac, caacc, bbccc, ccbbc, bcbcb, cbcbb. Coefficients convert by $L(a)=2i\hat a$, $L(b)=2e^{-i\pi/4}\hat b$, $L(c)=2\hat c$, and after one common scalar this gives
$$v^{\otimes5}=-(1+z)aaaaa+(2z-1)bbbbb+(z-2)ccccc+z(aabba+bbaaa)-z(abbab+baabb)+(acaca+cacaa+accac+caacc)+(1-z)(bbccc+ccbbc+bcbcb+cbcbb).$$
Check on the monomial basis of $\{a,b\}^5$ with $c=a+b$; a monomial with $m$ letters $b$ must get $z^m$:
- $m=0$: $-(1+z)+(z-2)+4=1$.
- $m=1$: each monomial lies in two of the four $a$-$c$ words: $(z-2)+2=z$.
- $m=2$: eight monomials lie in one $a$-$c$ word: $(z-2)+1=z-1=z^2$; bbaaa and aabba get $(z-2)+z+(1-z)=z^2$.
- $m=3$: eight lie in one $(1-z)$ word: $(z-2)+(1-z)=-1=z^3$; abbab and baabb get $(z-2)-z+1=-1$.
- $m=4$: two $(1-z)$ words: $(z-2)+2(1-z)=-z=z^4$.
- $m=5$: $(2z-1)+(z-2)+4(1-z)=1-z=z^5$.

Rates: $\log_2(15)/10=0.39069$, $\log_2(3)/4=0.39624$, $3/8$. Submultiplicativity gives the exponent bound via S3611.

**S3673.** $\Omega_T^\circ$ removes $U_{\le T_*}$ and the other deep flats (S2240, S2940); $\Omega_{T,b}^H$ removes the shallow flats of $H$ too, so the whole decomposition reduces to $T$ at $x$. The normalization of S2342(1) preserves each $c_l\tau_l$. On a non-empty slice $\tilde c\,\tau_{l_*}\in\{0,1\}$ forces $\tilde c\in\{0\}\cup\mu_4$, so the modulus is unambiguous. Constancy: on S3660 branches $\tau_{l_3}=\overline{\zeta_{34}}\tau_{l_4}$, $\tau_{l_1}=\overline\eta\tau_{l_3}$, $\tau_{l_2}=\zeta\tau_{l_1}$; on S3665 branches $\tau_{l_1}=\overline\eta\tau_{l_3}$, $\tau_{l_2}=\zeta_1\tau_{l_1}$, $\tau_{l_4}=\zeta_2\tau_{l_3}$. The argument never uses $e_{\mathrm{sh}}=0$; it is only a restriction. Route Theorem 2.1 covers Type $(2+1+1)$ only, so note section 6 is the operative proof.

**S3674.** With $\overline{\eta^*}w=-1+\varpi^3s$ and $e_3=e_4+1$, I recomputed $\varpi^{e_4}\tilde c_{123}(\zeta,i\eta^*)=1+\varpi^2(r_{l_3}-is)$ and $\varpi^{e_4}\tilde c_{123}(\zeta,-i\eta^*)=-i+\varpi^2(r_{l_3}+is)$. (F3) at $\rho=1$: $1+2i\equiv-1$ since $2+2i=2\varpi$, and $-i+2i=i$. S3660 then gives $\xi_+=-\epsilon$, $\xi_-=i\epsilon=-i\xi_+$. Hence $\overline{\xi_-}=i\overline{\xi_+}$, and $c_{l_4}$ cancels because both branches share $T$. Expanding: $\tilde c^+-i\tilde c^-=(1-i)c_{l_3}+(1-i)\overline{\eta^*}c_{12}$. The conclusion is stronger than the automatic depth $\le e_3-3$, as it should be.

## Flags outside the batch

- S3569 Description ("every fixed $k\ge4$, where $\lceil k/4\rceil<k/3$") and route 01 section 6 item 3: false at $k=5$ ($2>5/3$), equality at $k=6,9$. Not sealed, but the claim that the slicing route fails by counting is unproved at $k=5$.
- S3569 Description, exponent range $[k/4,\lceil k/4\rceil]$: the lower end needs $T_4=O(\log n)$, which route section 5 assumes and the Description omits.
- S3612 and S3613 Descriptions say "not re-verified in this repository": the identities are now hand-verified in this file, and Evidence can point here.
