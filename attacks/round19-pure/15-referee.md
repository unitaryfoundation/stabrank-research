# Round 19, route 15: referee of the new round-18 agent claims (2026-09-19)

Adversarial referee, hand checks only (no computation). Targets:
1. route 05: singlet gadget, descent criterion, hand proofs of $\nu(T^{\otimes4})=3$ and $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$;
2. route 03: Theorem 1 (irreducible winners) and Lemma D;
3. route 08: parity bump and the $\nu_8(T^{\otimes6})\le5$ rate claim;
4. route 11: Theorem 3.4 and Theorem 1.1;
5. route 12: hand proof of $\chi(T^{\otimes4})=4$ and the pencil theorem;
6. route 02: unit accounting Lemma 1.1 and the aligned-group lemma;
7. route 07: Theorem S and Theorem B3.

Each item gets CORRECT / FIXABLE / WRONG with confidence.

## Log

### 2026-09-19, entry 1: route 05 (singlet gadget, descent criterion, $\nu$ bounds)

**Singlet gadget (Lemma 2.2, Thm 2.4). CORRECT, 97%.** Re-derived: $\langle\Psi^-\vert u\otimes v\rangle=u_0v_1-u_1v_0=\det(u,v)$ (real bra coefficients), so $\bra{\Psi^-}(T\otimes T)=\omega-\omega=0$ kills the $I$ part and leaves $\tfrac\sigma2\det(Q_jT,Q_kT)\,Q_rT^{\otimes(n-2)}$. $\det\ne0$ iff $Q_kQ_j\not\propto I$, because $T=(1,\omega)$ is an eigenvector of none of $X$ ($XT=(\omega,1)$, $\omega^2\ne1$), $Y$ ($YT=(-i\omega,i)$, ratio $-\bar\omega\ne\omega$) or $Z$. The all-equal-letter cases $X^{\otimes n},Y^{\otimes n}$ use $\bra{00}$ with ratio $\omega^2=i$ and $\bar\omega^2=-i$ (checked $\langle0\vert Y\vert T\rangle=-i\omega=\bar\omega$). The output is a Pauli (resp. Clifford) image, so $\Gamma_Q$ is an invertible-on-output stabilizer map with $\Gamma_QT^{\otimes n}=T^{\otimes(n-2)}$.

**Descent (Thm 3.1) and base (Lemma 3.2). CORRECT, 95%.** Composition of stabilizer maps is a stabilizer map or $0$; a term with $d_j\ge2$ has $\ge d_j$ independent ancilla checks from the normal form, and a rank-$\ge2$ group has $\ge3$ non-identity elements, at most one $\pm Z^{\otimes n}$. Base: normalised $\lvert\langle X\rangle_T\rvert=\lvert\langle Y\rangle_T\rvert=2^{-1/2}$, $\langle Z\rangle_T=0$, so $T^{\otimes n}$ is fixed by no signed Pauli $\ne I$.

**Descent criterion (Thm 3.3). CORRECT, 95%.** Induction re-checked: removing $d_{(1)}\ge2$ gives $e_t=d_{(t+1)}-2$ with $e_t\ge2t$ ($t\le k-2$) and $e_{k-1}\ge2k-3$; all $e_t\ge1$ for $k\ge2$. Dropping zero terms: for a sub-multiset of size $k'\le k-2$, its $k'$-th order statistic is $\ge e_{k'}\ge2k'>2k'-1$. Pattern checks ($\{4,5,5\},\{4,4,5\},\{3,5,5\},\{2,4\},\{3,3\},\{2,6,6\},\{3,4,6\},\{3,5,6\},\{5,5,5\}$ dead; $\{4,4,4\},\{4,5,6,6\},\{2,2\},\{6,6,6,6\}$ survive) all confirmed. The explicit $\{1,2\}$ identity $T^{\otimes2}=[\mathrm{cat}_2+\omega X_1\mathrm{cat}_2]+\omega(1-i)\ket{01}$ checked amplitude by amplitude.

**$\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$. CORRECT, 95%.** $k$ units have savings $\ge n-1$; the criterion holds iff $n-1\ge2k-1$. Note: descent gives only the lower bound. $\nu(T^{\otimes4})\le3$ needs $\nu(T^{\otimes n})\le\chi(T^{\otimes(n-1)})$ ($s_j\otimes T$ is a unit) or route 08's bridge $\nu\le c_{n+1}$; both are one-liners, so "$\nu(T^{\otimes4})=3$ by hand" stands.

### 2026-09-19, entry 2: route 03 (Lemma D, Theorem 1)

**Lemma D. CORRECT, 95%** (now simplest via route 05's gadget; the Lemma-R / $XX$ / cat-gluing case split is superseded).

**Theorem 1. CORRECT, 92%.** Re-checked:
- descendant weight $\sqrt3(W-w_j)$ since $w(d-2)=\sqrt3\,w(d)$; $d_j\in\{2,3\}$ gives $W-w_j<1-0.4387<3^{-1/2}$; descendant savings are $\ge1$ because a term of weight $\ge1$ would contradict weight $<1$;
- $d=1$, exceptional $\pm Z^{\otimes n}$: the glue $\bra{\mathrm{cat}_2}(T\otimes D_n)=\bar\omega T^{\otimes(n-1)}$ re-verified on both parities of $\lvert y\rvert$; new savings $d_i-2$, weight $<\sqrt3\cdot0.2402$;
- the single-$X$ exceptional case is correct but redundant after route 05;
- property 3: after deleting $w_{\max}\le1/3$ the rest must weigh $\ge3^{-1/2}>1/3$, so $\ge2$ more terms; reductions never increase the number of terms, so 2-term winners are impossible (consistent with route 11's stronger rate-$\ge\tfrac12$ result).

**New by-product (Proved here).** Route 03's **Q2** ($T^{\otimes4}=F(T^{\otimes3})+$unit) is **dead by hand**: the $F$-term has a Pauli symmetry and the unit has $\ge3$ checks, contradicting route 11 Thm 3.4 ($\dim\mathrm{Stab}(B)\le2$). Directly: a non-$Z^{\otimes4}$ check descends to $T^{\otimes2}=$unit; a $\pm Z^{\otimes4}$ check gives $\mathrm{cat}_4$ or $D_4=G(T)$, and gluing gives $T^{\otimes3}=H(T^{\otimes2})$, one term, impossible. Hence route 03's $n=8$ row $m\{4,3,3,1\}$ is dead.

### 2026-09-19, entry 3: route 08 (parity bump)

**Lemma 4.2 ($\chi_8(T^{\otimes(2j-1)})=\chi_8(T^{\otimes2j})$). CORRECT, 93%.** $T^{\otimes(n+1)}=T^{\otimes n}\ket0+\omega^{n+1}X^{\otimes n}\overline{T^{\otimes n}}\ket1$ re-checked. $L_n$ is additive (real-linear), so it can be applied termwise whatever the coefficients; for $v=\rho\zeta t$, $\bar t=\pm Z^ct$ (conjugating $i^{\ell}$ flips $i^{\ell}\to i^{\ell}(-1)^{\ell}$, a $Z$-sign), and $\omega^{n+1}\bar\zeta^2\in\mu_4$ exactly for odd $n$. The step fails for arbitrary complex coefficients ($\bar c/c$ not in $\mu_4$), which is why it needs $\chi_8$.

**Theorem 4.3 (bump). CORRECT, 90%.** The one point the report leaves implicit is that $F_j\otimes I_N$ is $\mu_8$-closed. Proof: every entry of $(F_j\otimes I)(t)$ is an inner product of two $\mu_4$-normalised stabilizer vectors, i.e. a quadratic Gauss sum in $\mathbb Z[i]$ of modulus $0$ or $2^{k/2}$. A Gaussian integer of norm $2^k$ is a unit times $(1+i)^k$, so it lies in $\mathbb R_{>0}\mu_8$. The recursion bookkeeping $E_t=O_{t-1}\le\sum_{d\ \rm odd}E_{t-1-d}+\sum_{d\ \rm even}E_{t-d}$ holds for $t-1\ge n$. This constraint matters: it stops the bump from giving the false bound $E_4\le3E_0$ from $\nu_8(T^{\otimes4})=3$.

**Rate claims. CORRECT.** $\nu_8(T^{\otimes6})\le5$ gives $E_t\le5E_{t-6}$, so $\alpha\le\log_25/6\approx0.387$. Also $\chi(T^{\otimes8})\le\chi_8(T^{\otimes8})=\chi_8(T^{\otimes7})\le5\chi_8(T^{\otimes2})=10$. QPG is the bump of $\nu_8(T^{\otimes4})=3$.

**FIXABLE: the §4.5 bumped $n=6$ table is out of date.** The bump hypothesis is a *linear* identity at $n=6$, so every round-18 linear kill applies:
- the descent criterion kills $\{3,5,5\},\{4,5,5\},\{3,4,5\},\{4,4,5\},\{2,5,5\}$;
- descent to $m\{3,0\}$ or to Q2 at $n=4$ (both dead) kills $\{3,3,6\},\{3,3,5\}$;
- route 11 kills $\{1,3\}$, a 2-term pattern with a $d=3$ term. So **the "bumped Fibonacci" is dead**;
- $\{1,5,5\}$ and $\{1,5,6\}$ die. For a non-$Z^{\otimes6}$ check, descend to 2 units at $n=4$. For a $\pm Z^{\otimes6}$ check, glue to a 2-term $T^{\otimes5}$ identity with savings 3 (resp. 3, 4), which route 11 kills;
- route 02's Thm 3.2 kills $\{4,5,6,6\}$ (computer data).

What survives: all-unit $\{5^k6^{5-k}\}$, $\{4,5,5,5\}$ and $\{4,5,5,6\}$. Each gives $\nu_8(T^{\otimes6})\le5$, since a $T^{\otimes2}$-image is two $\mu_8$ rays. So **the entire bumped $n=6$ question is exactly $\nu_8(T^{\otimes6})=5$.**

### 2026-09-19, entry 4: route 11 (Theorems 1.1, 3.4)

**Thm 1.1 ($a^\infty=$ Choi rank). CORRECT, 97%.** Monotonicity via $s\otimes\ket0$. Lower bound via the stabilizer input $\ket{\Phi_m}$. Upper bound by splitting $J(M)$. Caveat (scope, not an error): it covers complex-linear maps. Route 08's $\mu_8$ bump is real-linear, restricted to $\mu_8$ inputs. It escapes Thm 1.1: $L\circ F_j$ acting on $T$-powers is linear with Choi rank 2, but has amplification 1 on $\mu_8$-phased inputs.

**Lemma 3.1 / 3.2 / Cor 3.3 / Thm 3.4. CORRECT, 93%.**
- The norm identity is re-derived.
- Rationality split: three irrational values can cancel ($2^{-3/2}+2^{-3/2}-2^{-1/2}=0$), but then the rational part is $0\ne1$, so the claim survives.
- The enumeration $x+y+z=\tfrac12$ over $\{0,\tfrac14,\tfrac38,\dots,\tfrac12\}$ gives exactly the six triples.
- Sign kill and the parity count of differing sites are re-checked. Signs: $XX\cdot YY=-ZZ$ and $XY\cdot YX=+ZZ$.
- In Cor 3.3, a stabilizer $R$ of $\Pi_{-Q}T$ must commute with $Q$, since $\Pi_{-Q}T\ne0$.
- The equality step in Thm 3.4 ($\dim=3\Rightarrow-Q\in S_B\Rightarrow B=\Pi_{-Q}T\Rightarrow\dim S_B=2$) is valid.
- Cor 3.5, $\nu(T^{\otimes n})\ge3$ for $n\ge4$, and "no Pauli symmetry of $T^{\otimes n}-cs$" all follow.

### 2026-09-19, entry 5: route 12 (pencil theorem, $\chi(T^{\otimes4})=4$)

**Pencil theorem. CORRECT, 95%.** The coefficients lie in $\mathbb Q(\omega)$ by uniqueness over independent $\mathbb Q(i)$ terms. Lemma 1.1's vanishing criterion holds, including $\lambda=\infty$. With no generic label, $C_n$ and $D_n$ use disjoint term sets, and $\chi(D_n)=c_n$.

**Theorem 3.1 ($\chi(C_4+\lambda D_4)\ge3$). CORRECT, 90%.** Every step re-checked:
- profile $(1,\lambda,i,i\lambda,-1)$;
- plane ratios $-i$ and $i$ (the $c=0$ plane $\{1001,0101,0011,1111\}$ recomputed);
- block split $p^{(n)}_\lambda=C_2\otimes p^{(n-2)}_\lambda+\lambda\Psi^+\otimes p^{(n-2)}_{i/\lambda}$ on all four prefixes;
- $\lambda^2=\pm i$ has no solution in $\mathbb Q(i)$;
- two weight-3 vectors sum to weight 2;
- the circle argument;
- the odd-set value table $\{v_0,\varepsilon iv_0,0,(1\pm i)v_0\}$;
- $d-m_0\in\{0,2\}$ forces a linear part $0$, so $G$ is quadratic.

Newton differences: $\Delta\pi(0)=a$, $\Delta^2=1-2a$, $\Delta^3=4a-2$, $\Delta^4=4-8a\equiv0$. So $G\equiv e_2+$affine. Its lift has quartic coefficient $-2\cdot3\equiv2\pmod4$ (three disjoint edge pairs of $K_4$), while a stabilizer phase has degree $\le2$ mod 4. Minor gap: the rank-1 case ($B=0$) is not stated. It is immediate: $C_4=\Pi_+p_\lambda$ would be a stabilizer state.

### 2026-09-19, entry 6: route 02 (Lemma 1.1, Lemma 3.1)

**Lemma 1.1 (unit accounting). CORRECT, 97%.** The clean proof: a unit is $E(T)$ with $E$ a 1-qubit-input stabilizer map, and $F\circ E$ is again one. Values $\nu(T^{\otimes m})=1,2,2,3,3$ confirmed.

**Lemma 3.1 (aligned subspaces, weights $\{2,5,6\}$, $\dim\le3$). CORRECT, 97%.** Re-checked:
- the triangle/star argument;
- a weight-5 vector plus a weight-2 vector has weight 3 unless the pair contains the missing site;
- $k\le3$ weight-5 vectors;
- the $1^6$ kernel case;
- the $a\cap b\cap(a+b)=\emptyset$ step;
- the example $\langle Z_1Z_2,Z_1Z_3,X_1\cdots X_5\rangle$.

Isotropy is not even needed. **Thm 3.2 is only as good as the round-13 class data** (524 = 140 + 384; the arithmetic is checked). That data cannot be verified by hand. It is now needed only for $\{4,5,6,6\}$, since descent kills $\{4,4,5\}$ by hand.

### 2026-09-19, entry 7: route 07 (Theorem S, Theorem B3)

**Theorem S. CORRECT, 95%.** Re-checked K' for $XX$, $YY$ and $XY$ (with $\bra{01}X_jY_k=i\bra{10}$). With K(1), K(2) (or route 05 Cor 2.7), every $Q\notin\{I,Z^{\otimes m}\}$ projects to rank $\ge c_{m-2}$. For $-Z^{\otimes m}$ the bound is $c_m$.

Small caveat to consequence 3: the claim "an image of $\mathrm{cat}_5$/$\mathrm{cat}_6$ cannot occur" assumes its 3 image terms remain distinct final terms. If terms of different pieces merge, apply Theorem S to the merged decomposition instead. The pattern-level statement is fine.

**Theorem B3. CORRECT, 93%.** Its input ("each $S_S$-symmetric stabilizer term, $\lvert S\rvert\ge3$, lies in $\mathrm{Rep}_P(S)$ for exactly one $P$, with $+P_aP_b$") is re-proved independently. $\mathrm{SWAP}\psi=\psi$ gives $\langle XX\rangle+\langle YY\rangle+\langle ZZ\rangle=1$ with values in $\{0,\pm1\}$, so some $+P_aP_b$ is a stabilizer. By $S_S$-invariance the same $P$ works on all pairs. Two types would give anticommuting $Z_aZ_b$, $X_bX_c$. Then $r\le3(r-c_{m-2})$. Cor S1's count $2+2+1+1+1+1$ is also confirmed.

## Verdict

| item | verdict | conf. |
|---|---|---|
| 05 singlet gadget, Thm 2.4 | CORRECT | 97% |
| 05 descent + criterion | CORRECT | 95% |
| 05 $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$, $\nu(T^{\otimes4})=3$ | CORRECT ($\le$ half via $\nu\le\chi(n-1)$) | 95% |
| 03 Lemma D, Theorem 1 | CORRECT | 92% |
| 08 parity bump, rate $\log_25/6$, $\chi(T^{\otimes8})\le10$ | CORRECT | 90% |
| 08 §4.5 bumped table | FIXABLE (stale; reduces to $\nu_8(T^{\otimes6})=5$) | 90% |
| 11 Thm 1.1, Thm 3.4 | CORRECT | 95% / 93% |
| 12 pencil theorem, $\chi(T^{\otimes4})=4$ | CORRECT (trivial rank-1 gap) | 95% / 90% |
| 02 Lemma 1.1, Lemma 3.1 | CORRECT (Thm 3.2 rests on computer data) | 97% |
| 07 Thm S, Thm B3 | CORRECT | 95% / 93% |

Nothing WRONG. New by hand: Q2 is dead, so route 03's $m\{4,3,3,1\}$ at $n=8$ is dead too; the bumped Fibonacci $\{1,3\}$ is dead at every $n$. Lead 1 of round 18 is exactly $\nu_8(T^{\otimes6})=5$.
