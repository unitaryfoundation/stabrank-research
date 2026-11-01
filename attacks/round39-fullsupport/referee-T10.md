# Referee T10 (round 39, line L05)

Cards S4495-S4499. Proof note: `attacks/round39-fullsupport/L05-note.md`, Sections 0, 1, 2, 3, 6, 7, 8, 9, 10. I did not write these proofs. All checks by hand.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4495 | Correct | yes | Falling-factorial average with period-4 slices; $\kappa_e$ leading coefficient $(-2)^e/n^{\underline e}$ plus the $\mathbb Z_4$ transform; Lagrange; twin pairs lie in the radical on $Z$. Tests at $n=3,4$ recomputed. |
| S4496 | Correct | yes | Upper bound $4\cdot\frac32\binom n\delta$ holds. Lower bound is S4495(1) plus S1665(b) with $c=\delta-1$; binomial hypothesis rechecked for $n\ge9$; ray orbit equals phase orbit since $S_n$ fixes $0$. |
| S4497 | Correct | yes | Order-2 generators give one quadratic, order-4 generators one linear plus one carry quadratic; Chevalley-Warning gives $n\le2b+3a$. The tower attains $2^{\lceil n/2\rceil}$ for every $n$, odd included. |
| S4498 | Minor | yes | Clauses 1, 2, 4, 5 correct. Clause 3: proof eliminates the smallest group, leaving at least $\frac34$ of the terms. Take $r_0$ maximising $|A_r|$; same identity, and the sealed bound follows. |
| S4499 | Correct | yes | Lemma 1.1 checked. Each clause is its cited card on $\mathbb F_2^C$, using $s'\le s$, $L'\le\ell_0+1$, projected Walsh support, a homomorphism, $\delta(\psi_j)\le\delta(\phi_j)$. Rests on new S4490, S4491, S4493, S4494. |

No card is Gap, Overclaimed or Wrong, so there is no "clauses that stand" list.

## `uses` corrections

- S4495: $\Lambda_k$ in clause 3 is S0041, not listed. Add S0041.
- S4496: the same, for clause 3. Add S0041.
- S4499: S0004 is never invoked except through S0041. It may be removed.
- S4497, S4498: none. Every listed card is invoked, and nothing is missing.

## Notes

**S4495.** (0.1) rederived from $x\oplus y=x+y-2xy$. Clause 1: the formula $\Pr[x_\Delta=a\mid|x|=w]=w^{\underline{|a|}}(n-w)^{\underline{d-|a|}}/n^{\underline d}$ vanishes exactly where it should, so extending $\theta_a$ to all integers does no harm, and $\binom{u+4}2-\binom u2=4u+6$ is even. Clause 2: the coefficient of $w^e$ in $\kappa_e$ is $(-2)^e/n^{\underline e}$, and $\sum_\omega\omega^wR_\omega=F$. Clause 3: $\lceil(n+1)/4\rceil=\lfloor n/4\rfloor+1$. Also $N_k-1=\lfloor(n-(k\bmod4))/4\rfloor$, which agrees with S4488. Clause 4: for a twin pair $\{a,b\}$, $v^TBv=B_{aa}+B_{bb}=0$ and $v^TBv'=0$ for disjoint $v'$, so rank on $Z$ is at most $u_j\le\delta(\phi_j)$. Example with quadratic terms tested: $(-1)^{x_1|x_{2..n}|}$ has defect 1 and average $1-w/n+(w/n)(-1)^{w-1}$, in $\mathcal P_1$. Equality on the tower with pairs as blocks: $s=2^p$, $u_j=0$.

**S4496.** $\binom n{e-1}/\binom ne\le\delta/(n-\delta+1)\le\frac13$ iff $4\delta\le n+1$, true. $\binom n{\delta+1}/\binom n\delta\ge3n/(n+4)\ge27/13>2$ and $\delta+1\le\lfloor n/2\rfloor$ give the binomial hypothesis of S1665(b). At $n=9$: $\delta\le2$, $36\le63$. Clause 3 needs $\delta_k\ge1$: $n\ge9$ gives $\lfloor(n-3)/4\rfloor\ge1$. Recomputed: 20 phases at $n=4$, 32 at $n=7$, $H(1/4)=0.8113$. The lower bound depends on S1665(b), which is literature-dependent and refereed.

**S4497.** $|x_T|\equiv\ell+2e\pmod4$ is Lucas on $\binom w2$. All polynomials vanish at $0$, degree sum at most $2b+3a$. $n=3$: the only common zero of $x_1+x_2+x_3$ and $x_1x_2+x_1x_3+x_2x_3$ is $0$, so $n\le2b+3a=3$ is tight. $s=2$ is consistent: $|H|\le4$ allows $n\le3$ by the proof, and the truth is $n\le2$. The last clause needs only the tower, written out in Theorem 7.1. The "Reading" in the Description leans on Fact 5 of the brief, which is known to be wrong. It is not sealed, but it should not stand as a conclusion.

**S4498, clause 3 (the repair).** Note Proposition 8.2 says "let $r_0$ minimise $|A_r|$" and the card's Description says the identity "eliminates the smallest group". That removes at most $a(n)/4$ terms and leaves at least $\frac34$, the wrong direction; if some $A_r$ is empty it removes nothing. Repair: the identity $\sum_{r\ne r_0}(r_0-r)G_r=r_0\delta_0'$ holds for every $r_0$. Take $r_0$ maximising $|A_r|$, so $|A_{r_0}|\ge a(n)/4$ and at most $\frac34a(n)$ terms remain. Hence $a(n-1)\le\frac34a(n)$. The Statement is untouched; the Description and note should be fixed.

**S4498, other checks.** Clause 1: $n/K\le n/(m+1)<\lfloor n/(m+1)\rfloor+1\le\log_2(2s)$. Clause 2: the last clause of S4391 applied on $V=L^\perp$, restriction being a phase in a basis of $V$ by (0.1). Clause 3 values: $a(2)=3$ with coefficients $\frac{1-i}4,\frac{1+i}4,\frac12$ on $1,(-1)^{x_1+x_2},i^{x_1+x_2}$, checked at weights 0, 1, 2; $a(3)=4$. Clause 4: $\mathcal W\tau=2^c\tau$, $|E|\le2^c3^{c-W-1}$, $|A|\le2^c3^W$, $3^{\lceil c/2\rceil-1}\le3^{\lfloor c/2\rfloor}$; $c=1$ and $c=2$ recomputed; $\log_2(12)/4=0.8962$. Clause 5: Hoeffding with range $2\Lambda$ and $\eta=\epsilon/\sqrt2$ gives $2e^{-(n+2)}$, and $4\cdot2^ne^{-n-2}<1$; $36(n+2)$ correct. The Description's "by Alon-Furedi" for $3^n$ nonzero points: the degree-only form gives less, about $4^{2n/3}$; the claim is true by a one-variable induction on $P_0+\omega_nP_1$. Unsealed.

**S4499.** $|y\oplus\mathbf 1_A|=|y|+k$ gives Lemma 1.1. Clause 3: $s'\ge2$ as $n'\ge1$; $L'=\log_2(2s')\le\ell_0+1$; threshold $(2s')^{-1}$ is what "run on the distinct $\psi_j$" means. Clause 4: $\chi_u(y\oplus\mathbf 1_A)=\chi_u(\mathbf 1_A)\chi_{u|_C}(y)$, so the support projects to dimension at most $\ell$. Clause 5: the map is a pointwise homomorphism, so $|H|$ is at least the order of its image. Clause 6: $\Omega(\phi_j)\cap C$ lies in a block of $\psi_j$, so $\delta(\psi_j)\le|C\setminus\Omega(\phi_j)|\le\delta(\phi_j)$; S4496(2) applies as $N_k-1\ge1$ for $n\ge9$. Description numbers for $s<n^3$ rechecked.

## Flags outside the batch

- New cards cited and taken as given: S4490 (by S4495, S4498, S4499), S4491 (by S4498, S4499), S4493 and S4494 (by S4499). I rechecked S4490(1)(2), S4491, S4493(1)(2) and S4494 as used, and found no defect, but that is not their referee verdict.
- S4488 (line L04) is contained in S4495(1) and (3).
- S4491's Description and the Remark in note Section 3 read through Fact 6; note Sections 4 and 7 read through Fact 5. Both Facts are known to be wrong. No sealed text depends on them.
