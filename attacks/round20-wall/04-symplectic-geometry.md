# Route 04: $\mathbb F_2$-symplectic geometry of the four check groups

Round 20, 2026-09-19. Pure math, no computation.

## Plan
1. Recall the framework (round 18), descent (round 19 route 09), separation / multi-kill / spread cap (route 11), A2 structure (route 02).
2. Formulate the check-group data $(S_j,\text{signs})$ for a 4-term identity and list every $\mathbb F_2$-linear constraint that is actually proved.
3. Record how checks transform under descent (the gadget).
4. Try to kill $\{4,5,6,6\}$ and $\{5,5,5,6\}$ from the constraints alone; else describe surviving configurations.
5. Decide whether the spread cap applies.

## Entry 1 (2026-09-19): data, and how checks pass through a gadget

**Data.** An identity $T^{\otimes n}=\sum_{j=1}^kA_j$, $A_j=F_j(T^{\otimes m_j})$. The range of $F_j$ is a stabilizer code, so $A_j$ is fixed by a signed isotropic group $\tilde S_j$ with unsigned image $S_j\le\mathbb F_2^{2n}$, $\dim S_j\ge d_j$, and a sign function $\sigma_j:S_j\to\{\pm1\}$ ($P_xA_j=\sigma_j(x)A_j$, $P_x$ the Hermitian Pauli of $x$). Padding (tensor with $T^{\otimes p}$) keeps the pattern and replaces $S_j$ by $S_j\oplus0$; the pad sites are **idle** for every $S_j$.

**Lemma 1.1 (inheritance through a singlet gadget, Proved).** Let $x\in S_1\setminus\{0,Z^{\otimes n}\}$, $\sigma=\sigma_1(x)$, and $\{j,k\}$ a pair with $x_j\ne x_k$ (letters, $I$ allowed). Put $\Gamma=Q_r\bra{\Psi^-}_{jk}\Pi_{-\sigma x}$ (round 18 route 05, Lemma 2.2; $Q_r=x$ off $\{j,k\}$, a Pauli, so letters are preserved). For another term $i$ put
$$M_i=(S_i\cap x^\perp)+\langle x\rangle,\qquad \varphi:M_i\to\mathbb F_2^4/\Delta_\Psi,\ R\mapsto R_{jk}\bmod\Delta_\Psi ,$$
with $\Delta_\Psi=\{II,XX,YY,ZZ\}$. Then $\Gamma A_i$ is fixed by every $\pm R_r$ with $R\in K_i:=\ker\varphi$. Hence the inherited group $S_i'$ has
$$\dim S_i'\ \ge\ \dim K_i-\dim(K_i\cap\Delta_{jk}),\qquad \dim K_i=\dim(S_i\cap x^\perp)+1-\operatorname{rk}\varphi .$$
*Proof.* $R$ commutes with $x$, so it commutes with $\Pi_{-\sigma x}$; on the range of $\Pi_{-\sigma x}$, $P_x$ acts as $-\sigma$, so $x$ and $x$-multiples act as scalars there. If $R_{jk}\in\Delta_\Psi$ then $\bra{\Psi^-}R_{jk}=\pm\bra{\Psi^-}$, so $R$ passes through as $\pm R_r$. Elements of $K_i$ supported on $\{j,k\}$ only act as scalars (they either kill $\Gamma A_i$ or are lost). $\varphi(x)\ne0$ since $x_j\ne x_k$ means $x_{jk}\notin\Delta_\Psi$. $\square$

**Consequences (Proved).**
- (L2) $\operatorname{rk}\varphi\le2$, so $\dim S'_i\ge\dim S_i-2$ (the generic "savings drop by 2").
- (L1) **Good pair.** If $\operatorname{rk}\varphi=1$, i.e. the restriction of $S_i\cap x^\perp$ to $\{j,k\}$ lies in $\Delta_\Psi+\langle x_{jk}\rangle$, then $\dim S_i'\ge\dim S_i-1$ (loss from commutation only). This holds in particular if $S_i$ is idle on $j$ and $k$.
- (Padded good pair.) Pad one site $k$. For $j\in\operatorname{supp}x$, the pair $(j,k)$ is good for $S_i$ iff every $s\in S_i\cap x^\perp$ has $s_j\in\{I,x_j\}$. (In $\Delta_\Psi+\langle x_jI\rangle$ the only elements with $I$ on $k$ are $II$ and $x_jI$.)
- Same statements with $\bra\Gamma$ ($\Delta_\Gamma=\{II,ZZ,XY,YX\}$) when $x_{jk}\notin\Delta_\Gamma$.

## Entry 2 (2026-09-19): the coincidence constraints, and why they alone cannot kill (spread-cap analogue)

A *kill event* is a signed commuting group $G=\langle x_t\rangle$ plus a character $\chi$ with $\Pi_{G,\chi}A_i=0$ for $i\in J$. Descent at depth $g$ (sequential gadgets) turns it into an identity at $n-2g$ on the terms outside $J$, savings $d-2g$. Listing which $J$ are forbidden for $P=\{4,5,6,6\}$ (terms $1..4$):

| depth $g$ | forbidden $J$ | reason |
|---|---|---|
| 1 | any $\lvert J\rvert\ge2$ | complement pattern has $d_{(2)}\ge3$ (2-term classification) |
| 2 | $\lvert J\rvert=3$ except $J=\{2,3,4\}$; $\lvert J\rvert=4$ | complement $\{1\}$ or $\{2\}$ single term; $T^{\otimes(n-4)}=0$ |
| $\ge3$ | $\lvert J\rvert=4$ | $T^{\otimes(n-2g)}=0$ |

For $\{5,5,5,6\}$: depth 1 forbids $\lvert J\rvert\ge2$; depth 2 forbids $\lvert J\rvert\ge3$; depth $\ge3$ forbids $\lvert J\rvert=4$.

**Linear shadow (Proved).** With $\lvert J\rvert>g$ a kill at depth $g$ needs a linear relation $\sum_{t\in J'}x_t=0$ with $x_t\in S_t\setminus0$ from distinct groups (a *coincidence*). Depth 1, $\lvert J\rvert=2$: $S_a\cap S_b\ne0$ with equal signs (round 19 Prop 2.4). Depth 2, $\lvert J\rvert=3$: a *triangle* $x_a+x_b+x_c=0$, $[x_a,x_b]=0$, with $\sigma_c(x_c)=\sigma_a(x_a)\sigma_b(x_b)\epsilon(x_a,x_b)$ ($\epsilon$ the Hermitian product sign).

**Remark (dimension count at $n=7$, Proved).** $\dim(S_1+S_2)+\dim S_3\ge 4+5+6=15>14$, so for $\{4,5,6,6\}$ at $n=7$ the triple $\{1,2,3\}$ always has an unsigned relation $x_1+x_2+x_3=0$ (and likewise $\{1,2,4\}$). It is a forbidden kill only if $[x_1,x_2]=0$ and the sign condition holds; half the sign classes are harmless. So this gives structure at $n=7$ (A2), not a kill.

**Proposition 2.1 (coincidence arguments are capped, Proved).** For $2n\ge21$ there are signed isotropic $S_1,..,S_4$ of dims $4,5,6,6$ whose sum is direct, so no relation $\sum_{t\in J'}x_t=0$ with $x_t\in S_t\setminus0$ exists. Then no depth-$g$ kill has $\lvert J\rvert>g$, so every row of the table above is respected except the all-kills with $\lvert J\rvert=g=4$ (and $g\ge3$ with $\lvert J\rvert=4$), which need no coincidence.
*Proof.* Generic isotropic subspaces of total dimension $21\le2n$ have direct sum. $\square$

So an argument that only uses "which linear coincidences occur among the $S_j$" (the analogue of round 19's spread cap, Prop 2.2) cannot kill either pattern for large $n$. **But the table has entries that are not coincidences:** the all-kill at depth $g\ge|J|$. Whether a rank-$4$ commuting cross-selection $(x_1,..,x_4)$ can be contracted down depends on the Pauli *letters*, i.e. on $T^{\otimes n}$, not on the symplectic geometry. That is where the spread cap stops applying.

## Entry 3 (2026-09-19): the annihilation constraint, and rigidity of 2-term identities

**Lemma 3.1 (all-kill, Proved).** In any identity $T^{\otimes n}=\sum_{j\in J}A_j$, pick $x_j\in S_j\setminus0$ pairwise commuting and linearly independent. Let $\chi$ be the character of $G=\langle x_j\rangle$ with $\chi(x_j)=-\sigma_j(x_j)$. Then $\Pi_{G,\chi}T^{\otimes n}=0$.
*Proof.* $\Pi_{G,\chi}$ contains the factor $\Pi_{-\sigma_jx_j}$, which kills $A_j$. Independence makes $\chi$ well defined and $\Pi_{G,\chi}\ne0$. $\square$

**Lemma 3.2 (the annihilation test is a letter enumerator, Proved).** For a signed commuting group $G$ with character $\chi$,
$$\langle T^{\otimes n}\vert\Pi_{G,\chi}\vert T^{\otimes n}\rangle=2^{-g}\sum_{h\in G_0}\varepsilon(h)\,2^{-\lvert h\rvert/2},$$
where $G_0$ is the set of $h\in G$ with all letters in $\{I,X,Y\}$ (*$Z$-free*), $\lvert h\rvert$ the weight, and $\varepsilon(h)=\pm1$ is $\chi(h)$ times the sign of $h$ as a tensor of Hermitian letters. So $\Pi_{G,\chi}T^{\otimes n}=0$ iff this signed $Z$-free weight enumerator vanishes.
*Proof.* $T=(\ket0+\omega\ket1)/\sqrt2$ has $\langle Z\rangle=0$, $\langle X\rangle=\langle Y\rangle=\cos\frac\pi4=2^{-1/2}$. $\square$

This is not invariant under $\mathrm{Sp}(2n,\mathbb F_2)$: it sees letters and weights. So constraints derived from it are **not** subject to the spread cap (Entry 2 / round 19 Prop 2.2). Separating $\mathbb Q$ and $\sqrt2\,\mathbb Q$ parts: annihilation needs $1+\sum_{h\in G_0\setminus I,\ \lvert h\rvert\text{ even}}\varepsilon(h)2^{-\lvert h\rvert/2}=0$ and the odd-weight part to vanish separately.

**Lemma 3.3 (rank-2 annihilators are local, Proved).** Let $G$ have rank 2. Then $\Pi_{G,\chi}T^{\otimes n}=0$ iff there is a pair of sites $\{a,b\}$ with $G=\Delta_\Psi$ or $G=\Delta_\Gamma$ on $\{a,b\}$ (tensor $I$ elsewhere) and $\chi$ the character of $\Psi^-$ resp. $\Gamma=\ket{00}-i\ket{11}$.
*Proof.* $G=\{I,a,b,ab\}$. The rational part is $1+\sum\varepsilon(h)2^{-w/2}$ over $Z$-free $h\in\{a,b,ab\}$ of even weight $w\ge2$; it must vanish, so it needs even-weight terms summing to $1$: only $\frac12+\frac12$ or $\frac12+\frac14+\frac14$, all with $\varepsilon=-1$. In the first case the third element must contribute nothing to the $\sqrt2$-part either, so it is not $Z$-free (a lone odd-weight term cannot cancel).
- $\frac12+\frac14+\frac14$: all three of $a,b,ab$ are $Z$-free, so $a,b$ never carry $\{X,Y\}$ on one site; then the Hermitian product sign is $+$ and $\varepsilon(ab)=\varepsilon(a)\varepsilon(b)=+1$. Contradiction.
- $\frac12+\frac12$ with $ab\notin G_0$: $a,b$ are $Z$-free of weight 2 and commute, and $ab$ has a $Z$. If the supports differ, commuting forces equal letters on the overlap and $ab$ is $Z$-free. So the supports coincide, and $\{a,b\}$ is $\{XX,YY\}$ or $\{XY,YX\}$ on one pair. With $\varepsilon=-1$ this is exactly the $\Psi^-$ resp. $\Gamma$ projector (round 18 route 05, Lemma 2.1). $\square$

**Theorem 3.4 (rigidity of 2-term identities, Proved).** Let $T^{\otimes N}=B+B'$ with $B,B'$ fixed by signed isotropic groups $S,S'$.
1. If $\dim S\ge2$ and $\dim S'\ge2$: every nonzero element of $S$ and of $S'$ is a weight-2 Pauli of type $ZZ$, $XX$, $YY$, $XY$ or $YX$ on some pair, and $\dim S=\dim S'=2$. More precisely each $y\in S\setminus0$ has a partner $y'\in S'$ with $\langle y,y'\rangle=\Delta_\Psi$ or $\Delta_\Gamma$ on the pair of $y$.
2. If $S'=\langle y\rangle$ and $\dim S\ge2$: $y$ is of that weight-2 type on a pair $p$, $S\cap y^\perp$ lies in the Paulis on $p$ commuting with $y$, and $\dim S\le3$.

*Proof.* (1) For $y\in S\setminus0$, $S'\cap y^\perp$ has dim $\ge1$. If it contained only $0,y$, then $\dim S'=2$ and $y\in S'$; but $S'$ is isotropic, so $S'\subseteq y^\perp$, a contradiction. So some $y'\in S'\cap y^\perp$ is independent of $y$. Lemma 3.1 gives an annihilating rank-2 $(G,\chi)$ with $G=\langle y,y'\rangle$; Lemma 3.3 makes it $\Delta_\beta$ on a pair, and $y\in\Delta_\beta\setminus I$. An isotropic space all of whose nonzero elements are of this type has dim $\le2$ (same pair: $\Delta_\Psi$ or $\Delta_\Gamma$; else a triangle $P_aP_b,P_bP_c,P_aP_c$). (2) Same argument with the roles swapped; the Paulis on $p$ commuting with $y$ form a 3-dim space containing $y$, whose isotropic subspaces have dim $\le2$, so $\dim S\le\dim(S\cap y^\perp)+1\le3$. $\square$

**Checks.** $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$: $S=\langle ZZ,XY\rangle$, $S'=\langle XX,-ZZ\rangle$; the four commuting cross-pairs give $\Delta_\Psi$ (from $(ZZ,XX)$, $(ZZ,YY)$) and $\Delta_\Gamma$ (from $(XY,-ZZ)$, $(YX,-ZZ)$), with the singlet resp. $\Gamma$ characters. (By hand.) Theorem 3.4(1) also re-proves that $\{2,3\}$ is dead: $\dim S'\ge3$ is impossible.

**Reading.** Every $\{2,2\}$-type identity, at any $N$, has its checks on at most 3 sites, in the letters of the $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$ split. Two-term identities are **local**. This uses $T$ (Lemma 3.2), so it is not blocked by the spread cap.

## Entry 4 (2026-09-19): consequences for $\{4,5,6,6\}$ and $\{5,5,5,6\}$ — the good-pair exclusion

**Lemma 4.0 (dimension through a gadget, Proved).** For any term $i$ not killed, the new term $\Gamma A_i$ lies in the image of the code $\Pi_{-\sigma x}C_i$ under a 2-site contraction, so its full check group has dim $\ge\dim S_i-2$ (a linear map cannot raise code dimension; the $x$-projected code has group $(S_i\cap x^\perp)+\langle x\rangle$ of dim $\ge\dim S_i$). At a padded or idle good pair (Entry 1), the inherited group alone has dim $\ge\dim S_i-1$: there $K_i\supseteq S_i\cap x^\perp$ and no nonzero element of $K_i$ is supported on $\{j,k\}$ inside $\Delta_\Psi$ (it would have $I$ on the pad or idle site, hence be $II$).

**Theorem 4.1 (good-pair exclusion for $\{4,5,6,6\}$, Proved).** Let terms $1,2,3,4$ have savings $4,5,6,6$. For $a\in\{1,2\}$, $i\in\{3,4\}$ and $x\in S_a\setminus\{0,Z^{\otimes n}\}$:
1. for every site $j\in\operatorname{supp}x$ there is $s\in S_i$ with $[s,x]=0$ whose letter $s_j$ anticommutes with $x_j$;
2. $x$ carries a single letter on all of $\mathrm{Idle}(S_i)$.

*Proof.* Otherwise there is a good pair: padded (pad a site $k$, pair $(j,k)$) in case 1, idle in case 2. Kill term $a$ there: $\dim S_i'\ge5$, and the other killed-to-be term $b\in\{1,2\}$ keeps $\dim S_b'\ge d_b-2\ge2$, so it has a check $x'\ne Z^{\otimes(n-2)}$. Kill $b$ with any gadget (singlet if two letters of $x'$ differ, else $\bra{00}$ with a Clifford $e^{\pm i\pi Q/4}$; Lemma 4.0 applies to both). Now $T^{\otimes(n-4)}=B_i+B_{i'}$ with $\dim S(B_i)\ge3$, $\dim S(B_{i'})\ge2$. Neither term is $0$ (a single term with saving $\ge2$ is impossible). Theorem 3.4(1) says both dims equal 2. Contradiction. $\square$

**Corollary 4.2 (exact tightness, Proved).** In a $\{4,5,6,6\}$ identity, $\dim S_3=\dim S_4=6$ exactly. For every depth-2 descent that kills terms 1 and 2 (any checks, any gadgets), every gadget costs $S_3$ and $S_4$ **exactly** 2 dimensions, and the result is
$$T^{\otimes(n-4)}=B_3+B_4,\qquad S(B_3),S(B_4)\ \text{2-dim, weight-2 local on one pair (or triangle)},$$
i.e. up to the local structure it is the split $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$ on one pair, tensor $T^{\otimes(n-6)}$ (Theorem 3.4(1)). With two padded gadgets the inherited groups equal the full groups, so $\langle S_3,x_1,x_2\rangle\cap\langle x_1,x_2\rangle^\perp$ contains a 2-dim group of **weight-2** Paulis vanishing at $j_1,j_2$; likewise for $S_4$, on the same sites.

**Theorem 4.3 ($\{5,5,5,6\}$, Proved; weaker).** Terms $1,2,3$ with $d=5$, term 4 with $d=6$. There is no chain: $x\in S_a$ with a padded or idle good pair for $S_4$, followed (in the descendant) by $x'\in S_b'$, $b\ne a$, $b\le3$, with a good pair for $S_4'$ or for $S_c'$ ($c\notin\{a,b,4\}$).
*Proof.* Either way the final 2-term identity at $n-4$ has dims $(\ge2,\ge3)$ [Thm 3.4(1)] or $(\ge1,\ge4)$ [Thm 3.4(2): $\le3$]. $\square$
One good step is not enough here: it gives dims $(\ge1,\ge3)$, allowed by Theorem 3.4(2).

## Entry 5 (2026-09-19): why this does not yet kill, and what it says a construction must look like

**5.1 Higher-rank annihilators are not local (Proved, by hand).** On 4 sites let $a=XXXX$, $b=YYYY$, $c=XXYY$ (pairwise commuting), $\varepsilon=-1$ on each. Then $ab=ZZZZ$, $ac=-I\,I\,ZZ$, $bc=-ZZ\,I\,I$ are not $Z$-free, and $abc=+YYXX$ (site letters $XYX=-Y$, $XYY=X$) has $\varepsilon=(-1)^3=-1$. The enumerator is $1-4\cdot\frac14=0$, so this rank-3 group annihilates $T^{\otimes4}$, and it contains no $\Delta_\Psi$ or $\Delta_\Gamma$. Mechanism: $Z_1Z_2,Z_3Z_4\in G$ turn each pair into a *stabilizer* effective qubit ($\Pi_{ZZ=+}T^{\otimes2}\propto\ket{00}+i\ket{11}$, $\Pi_{ZZ=-}T^{\otimes2}\propto\Psi^+$), and then $XXXX$ is a stabilizer orthogonality. So rank $\ge3$ annihilators include "$ZZ$-cheap pair + stabilizer" combinations. The rank-4 all-kill of Lemma 3.1 applied to the whole 4-term identity is therefore **not** a locality statement, and I could not turn it into a kill. Lemma 3.3 is special to rank 2, which is why Theorem 3.4 is the sharp tool.

**5.2 Is Theorem 4.1 satisfiable? (Heuristic: yes.)** Condition 1 asks, for each $x\in S_1\cup S_2$ and $j\in\operatorname{supp}x$, for some $s\in S_i\cap x^\perp$ ($\dim\ge5$) anticommuting with $x$ at $j$. Groups with full support and generic letters satisfy it. So Theorem 4.1 and Corollary 4.2 are strong *necessary* conditions (pure $\mathbb F_2$ + letters), not a kill. They do exclude all "padded/product" shapes: e.g. a winner in which $S_3$ is idle on a site of $\operatorname{supp}x$ for some $x\in S_1\cup S_2$, or in which some $x\in S_1\cup S_2$ commutes with all of $S_3$ at a site.

**5.3 Construction guide (Proved reformulation, conditional on a normal form).** Corollary 4.2 says every depth-2 shadow of $A_3+A_4$ is the pair split $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$. *If* the split already lives at size $n$ on a pair $p$ (the "pair normal form" $A_3=\varphi_p\otimes u_3$, $A_4=\varphi'_p\otimes u_4$ with $\langle\varphi,\varphi'\rangle$ a Bell pair spanning $\mathrm{cat}_2,\Psi^+$ up to local Clifford), then, writing $T^{\otimes n}=T^{\otimes2}_p\otimes T^{\otimes(n-2)}$, a $\{4,5,6,6\}$ identity is **equivalent** to:
- $\bra{\Psi^-}_p(A_1+A_2)=\bra{\Gamma}_p(A_1+A_2)=0$, and
- two identities $T^{\otimes(n-2)}=u_3+\bra{\varphi}_pA_1+\bra{\varphi}_pA_2$ and $T^{\otimes(n-2)}=u_4+\bra{\varphi'}_pA_1+\bra{\varphi'}_pA_2$ (after normalising coefficients), each of pattern $\{2,3,4\}$ and sharing their $d=2,3$ terms through the common parents $A_1,A_2$.

Each $\{2,3,4\}$ exists; the content is the *sharing*. That is the precise shape a constructor should search, and also the cleanest target for a kill (it is a 2-term identity in the $\mathbb C^2\otimes\mathbb C^2$ pair factor with operator-valued coefficients). I did not prove the normal form at size $n$ (only its depth-2 shadows).

**5.4 Does the spread cap apply? (Answer.)** Yes to every argument that only uses which linear/signed coincidences occur among the $S_j$ (Proposition 2.1: for $2n\ge21$ a direct-sum configuration meets all such constraints). No to arguments through Lemma 3.2: annihilation is a letter/weight condition tied to $T^{\otimes n}$, not $\mathrm{Sp}(2n,\mathbb F_2)$-invariant. Theorem 3.4 and Theorem 4.1 are of the second kind. For example, a spread-type configuration with full-weight generic letters has no weight-2 elements, so it violates Corollary 4.2 at once.

## Verdict

- **No kill of $\{4,5,6,6\}$ or $\{5,5,5,6\}$, and no construction.**
- **Proved (about 85–90%; every step by hand, no computer input):**
  - Lemma 1.1 / 4.0: how checks pass through the singlet gadget. Loss is at most 2, and at most 1 at a *good pair* (idle, or padded with $s_j\in\{I,x_j\}$).
  - Proposition 2.1: every coincidence-type constraint that descent generates (shared checks, triangles, depth-$g$ kills of $>g$ terms) is met by a direct-sum configuration once $2n\ge21$. **The spread cap applies to these.**
  - Lemma 3.2: $\Pi_{G,\chi}T^{\otimes n}=0$ iff a signed $Z$-free weight enumerator vanishes. This is letter-sensitive, so **the spread cap does not apply** to constraints built on it.
  - **Lemma 3.3:** rank-2 annihilators of $T^{\otimes n}$ are exactly $\Psi^-$ and $\Gamma$ on one pair.
  - **Theorem 3.4 (2-term rigidity):** if $T^{\otimes N}=B+B'$ with both check groups of dim $\ge2$, then both are exactly 2-dim and made of weight-2 $ZZ/XX/YY/XY/YX$ checks on one pair (or triangle). If one group is 1-dim, the other has dim $\le3$. This re-proves that $\{2,3\}$ is dead, and it holds at every $N$.
  - **Theorem 4.1 (good-pair exclusion) for $\{4,5,6,6\}$:** for $x\in S_1\cup S_2$ and every $j\in\operatorname{supp}x$, both 6-groups contain an element commuting with $x$ that anticommutes with $x$ at $j$. Also $x$ is constant on their idle sets.
  - **Corollary 4.2:** $\dim S_3=\dim S_4=6$ exactly. Every depth-2 descent that kills the $4$ and the $5$ loses exactly 2 per gadget and lands on the pair split $\mathrm{cat}_2+\omega\Psi^+$ tensor $T^{\otimes(n-6)}$.
  - Theorem 4.3: a two-step version for $\{5,5,5,6\}$ (weaker, since descendants there contain a saving-1 term).
- **Why it stops.** Rank-$\ge3$ annihilators are not local: $\langle XXXX,YYYY,XXYY\rangle$ annihilates $T^{\otimes4}$ through $ZZ$-cheap pairs (5.1). So the 4-term all-kill does not reduce to locality. The necessary conditions of 4.1/4.2 are satisfiable by full-support generic-letter groups (Heuristic).
- **Leads.**
  1. Prove the **pair normal form** at size $n$: that the depth-2 split already sits on a pair. Then $\{4,5,6,6\}$ becomes two $\{2,3,4\}$ identities sharing parents, plus $\Psi^-/\Gamma$ vanishing (5.3), a small, concrete target in either direction.
  2. Classify rank-3 annihilators (the $ZZ$-pair mechanism plus local ones?). This would give 3-term rigidity for $\{3,4,4\}$ and $\{3,3,4\}$, the depth-1 descendants of both walls.
- **Confidence.** That a 4-term winner exists: under 5%, unchanged. That Theorem 3.4 is correct: 90%.
