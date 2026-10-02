# Round 20, angle 01: rigidity of tight 3-term identities (2026-09-19)

Pure math, no computation. Target: classify 3-term identities with savings pattern $\{4,4,4\}$ (and tight 3-term identities in general), then use the classification against $\{4,5,6,6\}$ and $\{5,5,5,6\}$.

## Plan
1. Recall framework (round 18 README, round 19 routes 09, 02, 03, 10).
2. Pin down what a 3-term identity $T^{\otimes n}=\sum_{j=1}^3F_j(T^{\otimes(n-4)})$ is, and what "QPG-like" should mean precisely.
3. Attempt rigidity: structure of each $F_j$ forced by the identity.
4. Descent from 4-term patterns: compatibility across kills.
5. Verdict.

## Entry 1 (2026-09-19): zero-slack rigidity (Proved)

Setting (route 10 Entry 6(a) of round 19): $T^{\otimes n}=\sum_{j=1}^kA_j$ with arbitrary vectors $A_j\ne0$, $S_j=\mathrm{Stab}(A_j)$ (signed, no $-I$), $s_j=\dim S_j$. Stabilizer-map images $F_j(T^{\otimes m_j})$ have $s_j\ge d_j$.

Three facts used throughout (all from rounds 18–19, re-checked):
- (P) Pauli projection does not lower stabilizer dimension: if $\Pi_{\pm g}A\ne0$ then $\dim\mathrm{Stab}(\Pi_{\pm g}A)\ge s_A$.
- (C) A 2-site stabilizer contraction, and the $\langle\mathrm{cat}_2\rvert$ gluing, cost at most 2 dimensions.
- (N) $T^{\otimes m}$ is an eigenvector of no Pauli other than $I$: by route 10 Lemma 1.2, $P T^{\otimes m}=u_P\cdot T^{\otimes m}$ with $u_P(x)=\varepsilon\prod_q u_{P_q}(x_q)$, a product of non-constant functions of independent bits.

**Lemma 1.1 (zero-slack rigidity, Proved).** Suppose there is an order $i_1,\dots,i_{k-1}$ of the terms other than $j$ with $s_{i_t}\ge2t-1$ for all $t$, and $s_j\ge2(k-1)$. Then $s_j=2(k-1)$ and
$$A_j=\lambda\,C\big(T^{\otimes(n-s_j)}\otimes\ket{0^{s_j}}\big),\qquad C\ \text{Clifford}.$$
If $A_j=F_j(T^{\otimes m_j})$ with $d_j=s_j$, the map $F_j$ is injective (no input postselection).

*Proof.* Run uniform descent (round 19 route 09, Lemma 1.1), deleting $i_1,\dots,i_{k-1}$ in order. By (P),(C) the term deleted at step $t$ still has dimension $\ge s_{i_t}-2(t-1)\ge1$, so it has a check. Let $\gamma$ be the number of steps that used the $Z^{\otimes n}$ gluing (size drops by 1) instead of a gadget (size drops by 2). At the end, $T^{\otimes n'}=\Phi(A_j)$ with $n'=n-2(k-1)+\gamma$ and $\Phi$ a nonzero stabilizer map. Write $A_j=C'(w\otimes\ket{0^{s_j}})$ with $w$ on $n-s_j$ qubits. Then $v\mapsto\Phi C'(v\otimes\ket{0^{s_j}})$ is a stabilizer map from $n-s_j$ to $n'$ qubits whose image contains $T^{\otimes n'}$. In normal form its image is fixed by $n'-(n-s_j)+k'$ Paulis ($k'$ = postselected inputs). By (N) this number is $0$. So $n'=n-s_j-k'\le n-s_j$. With $s_j\ge2(k-1)$ this forces $\gamma=0$, $k'=0$ and $s_j=2(k-1)$. A stabilizer map between equal sizes with no postselection is $\lambda$ times a Clifford, so $w$ is Clifford-equivalent to $T^{\otimes(n-s_j)}$. $\square$

**Corollary 1.2 (Proved).** The terms forced into the form $C(T^{\otimes(n-s)}\otimes\ket{0^s})$ with $s$ exactly as shown:

| pattern | rigid terms |
|---|---|
| $\{4,4,4\}$ | all three, $s=4$ |
| $\{2,2\}$ | both, $s=2$ |
| $\{3,4,4\}$, $\{2,4,4\}$, $\{2,3,4\}$ | the $4$'s |
| $\{6,6,6,6\}$, and the $6$'s of $\{4,6,6,6\}$, $\{5,6,6,6\}$ | $s=6$ |
| $\{4,5,6,6\}$ | the two $6$'s |
| $\{5,5,5,6\}$ | the $6$ |

In $\{4,5,6,6\}$ and $\{5,5,5,6\}$ the terms with savings 4 or 5 have slack: in any chain that ends on them, the final map goes from $n-s$ to $n-6$ qubits, which does not force anything.

Remark: Lemma 1.1 is the first place where a chain of descents returns *structure* (a Clifford) instead of mere existence. It gives the brief's notion "QPG-like" its first precise form: every term of a $\{4,4,4\}$ identity is an honest Clifford encoding of $T^{\otimes(n-4)}$ with 4 ancillas.

## Entry 2 (2026-09-19): the extremal projections are local (Theorem E, Proved for $j\le3$)

Round 19 route 10 proved $D_j:=\max\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes n})=2j$ for $j=\dim\mathcal G\le3$. Rigid chains land exactly on this bound (Entry 3), so I need the **equality cases**.

**Locality remark (Proved).** If $S=\mathrm{supp}\,\mathcal G$ then $\Pi_{\mathcal G}T^{\otimes n}=\varphi_S\otimes T^{\otimes([n]\setminus S)}$ with $\varphi_S=\Pi_{\mathcal G}T^{\otimes S}$, and $\mathrm{Stab}(\varphi_S\otimes T^{\otimes r})=\mathrm{Stab}(\varphi_S)\otimes I$ by (N). Also $\mathrm{Stab}(\sigma\otimes\psi)=\mathrm{Stab}\,\sigma\times\mathrm{Stab}\,\psi$ for any $\sigma,\psi$ (an element $P\otimes Q$ with $P\sigma=-\sigma$, $Q\psi=-\psi$ equals $(-P)\otimes(-Q)$).

**Theorem E (Proved for $j\le3$).** Let $\dim\mathcal G=j\le3$ and $\Pi_{\mathcal G}T^{\otimes n}\ne0$. Then $\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes n})=2j$ **iff** $\lvert\mathrm{supp}\,\mathcal G\rvert=2j$ and $\Pi_{\mathcal G}T^{\otimes n}=s\otimes T^{\otimes(n-2j)}$ with $s$ a stabilizer state on $\mathrm{supp}\,\mathcal G$.

*Proof.* "If" is clear. For "only if", induct on $j$, with $d$ the stabilizer dimension.
- $j=1$: round 18 route 11 Cor 3.3 (the pair checks).
- $j\ge2$, **some site $b$ of rank 1** (route 10 Lemma 4.1). Then $d\le2+\dim\mathrm{Stab}(\Pi_KT)$ with $K=\ker\rho_b$ of dimension $j-1$. So $d=2j$ forces $K$ to be extremal, and by induction $\Pi_KT^{\otimes n}=s'\otimes T^{\otimes\mathrm{rest}}$ with $s'$ a stabilizer state on a $(2j-2)$-set $Q$. Take $g\in\mathcal G\setminus K$ and write $g=P_Q\otimes R$.
  - If $P_Qs'=\pm s'$, then $\Pi_{\mathcal G}T=s'\otimes\Pi_{\pm R}T^{\otimes\mathrm{rest}}$ and $d=(2j-2)+\dim\mathrm{Stab}(\Pi_{\pm R}T)$. This equals $2j$ iff $\pm R$ is a pair check off $Q$: support $2j$, stabilizer state.
  - Otherwise $P_Qs'\perp s'$. A Clifford on $Q$ sends $s'\mapsto\ket{0^{2j-2}}$ and $P_Qs'\mapsto\lambda\ket{0\cdots01}$ with $\lambda\in\mu_4$. Then $\Pi_{\mathcal G}T\cong\ket{0^{2j-3}}\otimes\mathrm{C}(\lambda R)(\ket+\otimes T^{\otimes\mathrm{rest}})$, which has $d=(2j-3)+1<2j$.
- $j\ge2$, **all sites of rank 2**. Then every non-identity element has full support $S$.
  - If $\lvert S\rvert\le2j$: $d\le\lvert S\rvert$, and equality means $\varphi_S$ is a stabilizer state on $2j$ qubits.
  - If $\lvert S\rvert>2j$: route 10 (Lemma 3.2 for $j=2$; Theorem 5.1 for $j=3$, including its switch to a second pair $(c,e)$ when $v=0$) gives a good pair $(a,b,\beta)$ with $v=\langle\beta\rvert_{ab}\varphi\ne0$ and $d\le2+\dim\mathrm{Stab}(\Pi_{\mathcal K}T^{\otimes(n-2)})$, $\dim\mathcal K=j-1$. Equality forces $\mathcal K$ extremal, so $\lvert\mathrm{supp}\,\mathcal K\rvert=2j-2$. But $\kappa$ changes only signs, and every site $q\in S\setminus\{a,b\}$ has rank 2, so $\ker\rho_q$ has dimension $j-2<\dim K=j-1$ and some element of $K$ is non-identity at $q$. Hence $\mathrm{supp}\,\mathcal K=S\setminus\{a,b\}$, of size $>2j-2$. Contradiction. $\square$

**Corollary 2.1 (Z-type, all $j$, Proved).** A $Z$-type $\mathcal G$ is extremal iff it is generated by $j$ disjoint $Z_pZ_q$. *Proof.* Route 10 Theorem 2.1. **Erratum** there: $V$ must also satisfy $a\in C^\perp$; e.g. $C=\langle110,011\rangle$ gives $\lvert000\rangle+\omega^3\lvert111\rangle$, dimension 2, not 4. With the correction, extremality needs $C\subseteq C^\perp$. Let $a$ have minimal weight $w$. Then $C_{\mathrm{supp}\,a}=\{0,a\}$, so $\dim C^\perp\vert_{\mathrm{supp}\,a}=w-1$, and this must be self-orthogonal inside $\{0,\mathbf 1\}$. So $w=2$. Every $c\in C\subseteq C^\perp$ agrees on the pair, so $C=\langle a\rangle\oplus C_0$. Induct. $\square$

So **extremal postselection eats exactly $2j$ qubits into a stabilizer state and leaves the other $T$'s literally untouched.** This is the "locality" that the rigidity argument needs.

## Entry 3 (2026-09-19): every $\{4,4,4\}$ identity is local (Proved)

Let $T^{\otimes n}=A_1+A_2+A_3$ with $s_j\ge4$. By Lemma 1.1, $s_j=4$ and $A_j\cong T^{\otimes(n-4)}\otimes\ket{0^4}$. Write $\Pi_{\mathcal G}$ for the projection onto the $+1$ space of a signed group.

**3.1 Pairwise facts (Proved).**
- (a) No shared signed check. If $\sigma g\in S_i\cap S_j$, then $\Pi_{-\sigma g}T=\Pi_{-\sigma g}A_l$ has stabilizer dimension $\ge4>D_1=2$.
- (b) $\dim(S_i\cap S_j)\le1$ (unsigned). Two independent common elements would carry opposite signs by (a), so their product would be a shared signed check.

**3.2 The key projection (Proved).** Take $g\in S_1$ and $h\in S_2$ commuting, with $\langle g,h\rangle\cap S_3=\{I\}$ (unsigned). Put $\mathcal G=\langle-g,-h\rangle$ and assume $\Pi_{\mathcal G}T\ne0$ (call such $(g,h)$ *admissible*). Then $\Pi_{\mathcal G}T=\Pi_{\mathcal G}A_3$, since $\Pi_{-g}A_1=\Pi_{-h}A_2=0$. Its stabilizer contains $\mathcal G\cdot(S_3\cap C(\mathcal G))$, of dimension $2+\dim(S_3\cap C(\mathcal G))\ge2+2$. Since $D_2=4$, we get:
1. $\dim(S_3\cap C(\mathcal G))=2$ exactly. So the commutation pairing $S_3\to\mathrm{Hom}(\mathcal G,\mathbb F_2)$ is onto: there are $k_3,k_4\in S_3$ with $k_3$ anticommuting only with $g$ and $k_4$ only with $h$.
2. $\mathcal G$ is $D_2$-extremal. By Theorem E, $Q:=\mathrm{supp}\,\mathcal G$ has $\lvert Q\rvert=4$ and $\Pi_{\mathcal G}T=s_Q\otimes T^{\otimes R}$, with $R=[n]\setminus Q$ and $s_Q$ a stabilizer state.
3. $S_3\cap C(\mathcal G)\subseteq\mathrm{Stab}(s_Q)\otimes I$ is supported in $Q$.
4. **Reconstruction:** $A_3=\sum_{\chi}\Pi_{\mathcal G,\chi}A_3$, and $k_3,k_4$ permute the four character spaces. Hence
$$A_3=(I+k_3)(I+k_4)\big(s_Q\otimes T^{\otimes R}\big)=\sum_{a,b\in\{0,1\}}(k_3^ak_4^b)\vert_Q\,s_Q\ \otimes\ (t_3^at_4^b)\,T^{\otimes R},$$
with tails $t_i=k_i\vert_R$. So $A_3$ is a **controlled-Pauli encoding of $T^{\otimes R}$** controlled by 4 orthogonal stabilizer states on $Q$. Its fuel qubits are literally $R$.

**3.3 Admissible partners exist for every check (Proved).** Fix $g\in S_1\setminus\{I\}$. Then $H_g=S_2\cap C(g)$ has $\ge8$ elements. The following are excluded:
- $h\in S_2\cap(\langle g\rangle+S_3)$: a subgroup of dimension $\le\dim(S_2\cap S_3)+1\le2$ by (b), so at most 4 elements.
- $h$ with $\Pi_{\mathcal G}T=0$. This needs $h\in\mathrm{Stab}(\Pi_{-g}T)\setminus\pm\langle g\rangle$, which by round 18 route 11 Cor 3.3 happens only if $g$ is a pair check and $h$ lives on the same pair: at most 2 more elements.

So at least 2 admissible $h$ remain. By symmetry in the three labels:

**Theorem 3.4 (locality of $\{4,4,4\}$, Proved).**
1. Every non-identity element of every $S_j$ lies in a 4-set $Q$ carrying a $D_2$-extremal group, so it has **weight $\le4$**.
2. Each term has the form 3.2(4). Its non-spectator set $N_j$ (the qubits $q$ at which $A_j$ is not $T_q\otimes(\cdot)$) satisfies $N_j\subseteq Q\cup\mathrm{supp}\,t_3\cup\mathrm{supp}\,t_4$. Since $k_i\vert_Q\ne I$ and $\lvert k_i\rvert\le4$, we get $\lvert N_j\rvert\le10$.
3. *Two-of-three:* a spectator of two terms is a spectator of the third. Apply $\langle T^\perp\rvert_q$ to the identity.
4. So $T^{\otimes n}=T^{\otimes(n-c)}\otimes(\text{a }\{4,4,4\}\text{ identity on a core of }c\text{ qubits})$. In the core every qubit is a non-spectator of $\ge2$ terms, so $c\le\tfrac12\sum_j\lvert N_j\rvert\le15$.

**Consequence.** "Classify all $\{4,4,4\}$ identities at all $n$" is now a **finite** problem on at most 15 qubits. QPG is the case $c=5$, $N_1=N_2=N_3$, where each $A_j$ is a unit on the 5-block. The descent-only statement (route 09, Theorem 3.2) could not see this: an identity at large $n$ cannot spread its magic over many qubits.

**Conjecture 3.5 (QPG rigidity).** $c=5$ always, so every $\{4,4,4\}$ identity is $T^{\otimes(n-5)}\otimes(T^{\otimes5}=u_1+u_2+u_3)$ with units $u_j$. Evidence: the tails $t_i$ have weight $\le3$ and must be compatible with *every* admissible pair, which pins the tails to one fuel qubit in the QPG example. I could not finish the tail analysis by hand; see Entry 5.

## Entry 4 (2026-09-19): what rigidity says about the 4-term patterns

**Proposition 4.1 (triple extremality, Proved).** Let $T^{\otimes n}=\sum_{j=1}^4A_j$ and let $U=A_4$ be rigid ($s_U=6$, Cor 1.2). Take $x\in S_1$, $y\in S_2$, $z\in S_3$ pairwise commuting, with $\langle x,y,z\rangle$ of dimension 3, $\langle x,y,z\rangle\cap S_U=\{I\}$, and $\Pi_{\mathcal G}T\ne0$ for $\mathcal G=\langle-x,-y,-z\rangle$ (an *admissible triple*). Then:
- $\Pi_{\mathcal G}T=\Pi_{\mathcal G}U$ has stabilizer dimension $\ge3+3=6=D_3$;
- so $Q=\mathrm{supp}\,\mathcal G$ has exactly 6 qubits, $\Pi_{\mathcal G}T=s_Q\otimes T^{\otimes([n]\setminus Q)}$, and $S_U\cap C(\mathcal G)$ is 3-dimensional and lives on $Q$;
- and $U=\prod_{i=1}^3(I+k_i)\,(s_Q\otimes T^{\otimes([n]\setminus Q)})$ with $k_i\in S_U$ dual to $x,y,z$.

The proof is that of 3.2, with Theorem E at $j=3$.

**Existence for $\{4,5,6,6\}$ (Proved).** Write $T=A+B+U_1+U_2$ with $s_A\ge4$, $s_B\ge5$, $s_{U_i}=6$. Pairwise $\dim(S_i\cap S_j)\le1$ (round 19 route 09 Prop 2.4 plus the sign argument of 3.1(b)). Fix $x\in S_A\setminus\{I\}$.
- *Choosing $y$.* $S_B\cap C(x)$ has $\ge16$ elements. Exclude three subgroups of dimension $\le2$: $\langle x\rangle+S_{U_1}$, $\langle x\rangle+S_{U_2}$, and the vanishing set $S_B\cap\mathrm{Stab}(\Pi_{-x}T)$. They cover at most 10 elements, so a valid $y$ exists.
- *Choosing $z$.* $S_{U_1}\cap C(x,y)$ has $\ge16$ elements. Exclude two subgroups of dimension $\le3$: $S_{U_1}\cap(\langle x,y\rangle+S_{U_2})$, and the vanishing set. The vanishing set has dimension $\le3$ because $\dim\mathrm{Stab}(\Pi_{\langle-x,-y\rangle}T)\le4$ and $\langle x,y\rangle\cap S_{U_1}\subseteq\{I,x\}$. Together they cover at most 15 elements, so a valid $z$ exists.

**Corollary 4.2 (Proved).** In any $\{4,5,6,6\}$ identity at any $n$:
1. every element of $S_A$ has weight $\le6$;
2. for each such $x$ there are 6-sets $Q,Q'$ on which $U_2$, resp. $U_1$, is a controlled-Pauli encoding of $T^{\otimes(n-6)}$ as in 4.1.

The same holds in $\{6,6,6,6\}$ for all four groups (every group has dimension 6, so the counting is easier). In $\{5,5,5,6\}$ it holds for every admissible triple, but my counting does not guarantee one through every element: the third choice has only $\ge8$ candidates against a possibly 8-element exclusion.

**4.3 The slack terms are not local (Proved, by example).** A chain that ends on $B$ (resp. $A$) only gives $\dim\mathrm{Stab}\ge5$ (resp. $\ge4$) for a 3-dimensional projection: near-extremal, not extremal. Near-extremal groups have unbounded support. Example: $\langle Z_1Z_2,Z_3Z_4,g\rangle$ with $g$ any check off $\{1,2,3,4\}$ gives $\sigma\otimes\sigma'\otimes\Pi_gT$, of dimension $4+1=5$. So Theorem E says nothing about $A,B$ in $\{4,5,6,6\}$, or about the three 5's in $\{5,5,5,6\}$. That is exactly where these two patterns differ from $\{4,4,4\}$ and $\{6,6,6,6\}$, whose terms are all rigid.

**4.4 Descent compatibility, as the brief proposed.**
- Deleting a term of $\{4,5,6,6\}$ gives $\{3,4,4\}$, $\{2,4,4\}$ or $\{2,3,4\}$ at $n-2$. In each, only the saving-4 terms are rigid (Cor 1.2), and they are the images of $U_1,U_2$ (or of $U_2$ alone).
- Their locality in the descendant (Entry 3 argument with $D_2$) is **implied by** Proposition 4.1 at the top level: the gadget acts on 2 sites plus a Clifford correction.
- So "QPG-like for every kill and every check" adds no constraint beyond 4.1. **The cross-kill compatibility the brief hoped to exploit is automatic** once a single top-level identity exists. It cannot produce a contradiction by itself.

## Entry 5 (2026-09-19): finite reductions, one $n=7$ fact, and why rigidity stops here

**5.1 $\{6,6,6,6\}$ is a finite problem (Proved).**
- All four terms are rigid, and Cor 4.2 applies to all four groups. So every stabilizer element has weight $\le6$.
- Each term is $\prod_{i\le3}(I+k_i)(s_Q\otimes T^{\otimes\mathrm{rest}})$ with tails of weight $\le5$, so $\lvert N_j\rvert\le6+15=21$.
- The spectator lemma holds with "three of four": apply $\langle T^\perp\rvert_q$.
- So every $\{6,6,6,6\}$ identity is $T^{\otimes(n-c)}\otimes(\text{core})$ with $c\le42$.
- The analogous statement for $\{4,4,4\}$ is Theorem 3.4, with $c\le15$.

**5.2 Does QPG rigidity (Conj 3.5) kill $\{6,6,6,6\}$, as round 19 route 09 suggested? No, not by itself (Heuristic, checked on the numbers).**
- Deleting any term gives a $\{4,4,4\}$ identity at $n-2$. If Conj 3.5 holds, its core is a 5-block. The gadget touches 2 sites plus a Clifford correction, which suggests (Sketch) that the top core has $c\le7+O(1)$.
- $c=7$ means $T^{\otimes7}$ = 4 units. That is dead by $\nu(T^{\otimes7})=6$ (computer, round 13) but not by the hand bound $\nu\ge\lfloor7/2\rfloor+1=4$.
- $c=8$ means $T^{\otimes8}$ = 4 images of $T^{\otimes2}$. It needs $\chi(T^{\otimes8})\le8$, which is open (Conjecture P territory), and it passes unit accounting ($\nu\le8$).
- So even full $\{4,4,4\}$ rigidity leaves a small finite check. Route 09's hope that rigidity "alone" kills $\{6,6,6,6\}$ is over-optimistic.

**5.3 A new hand fact for A2 $=\{4,5,6,6\}$ at $n=7$ (Proved).**
- Here $U_1,U_2$ are units and $s_A=4$, $s_B=5$.
- For commuting $x\in S_A$, $y\in S_B$ with $\langle x,y\rangle\cap S_{U_i}=\{I\}$, each $\Pi_{\langle-x,-y\rangle}U_i$ has stabilizer dimension $\ge6$ on 7 qubits, so it is a unit. Hence $\nu(\Pi_{\mathcal G}T^{\otimes7})\le2$.
- Now let $S=\mathrm{supp}\langle x,y\rangle$ with $\lvert S\rvert\le4$. Round 19 route 02 Lemma 2.1 gives $\nu(\varphi_S\otimes T^{\otimes(7-\lvert S\rvert)})\ge\nu(\varphi_S\otimes T^{\otimes(5-\lvert S\rvert)})+1$. The inner state is on 5 qubits, so it is a unit iff $\dim\mathrm{Stab}\,\varphi_S=4$, i.e. iff $\langle x,y\rangle$ is $D_2$-extremal.
- **So every such pair of support $\le4$ is extremal, hence has support exactly 4 (Theorem E).** Pairs of support 2 or 3 are impossible.
- Together with Cor 4.2 (weights in $S_A$ are $\le6$), the open cases of route 02's "joint 2-cheap test" shrink to pairs with $\lvert\mathrm{supp}\rvert\in\{5,6,7\}$. I could not close those by hand.

**5.4 Why rigidity cannot finish the wall (the adversarial check).**
1. Rigidity (Lemma 1.1) and locality (Theorem E) bite only on **zero-slack** terms. In $\{4,5,6,6\}$ the terms $A,B$ have slack 2 and 1; in $\{5,5,5,6\}$ the three 5's have slack 1. Near-extremal projections are non-local (4.3), so these terms may spread their magic over unboundedly many qubits. No finite reduction of these two patterns follows.
2. Every constraint derived here is a consequence of *one* hypothetical top-level identity. Cross-kill compatibility (4.4) is therefore automatic. It becomes a contradiction only after the descendants are *classified*, and classifying $\{3,4,4\}$, $\{2,4,4\}$, $\{2,3,4\}$, $\{3,3,4\}$, $\{3,3,3\}$ is at least as hard as Conj 3.5, because each of them has slack terms.
3. Even the ideal outcome, all 3-term tight identities classified, leaves finite checks (5.2). That is consistent with round 16's Theorem U: rigidity is a pointwise-in-$n$ tool, and upward closure only transports finite obstructions.

## Verdict

**No kill of $\{4,5,6,6\}$ or $\{5,5,5,6\}$. There is new structure, and a proof that the rigidity route by itself cannot reach them.**

Proved (confidence about 85%, inheriting route 10's $D_2$/$D_3$ case analysis and round 18 route 11 Cor 3.3):
1. **Zero-slack rigidity (Lemma 1.1).** A term that ends a chain with zero slack is exactly $C(T^{\otimes(n-s)}\otimes\ket{0^s})$ with $s=2(k-1)$. Every $\{4,4,4\}$ term, and every saving-6 term of a 4-term winner, is an honest Clifford encoding. There is no input postselection and no $Z^{\otimes n}$ gluing in its chain.
2. **Theorem E ($j\le3$).** $\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes n})=2j$ iff $\mathcal G$ eats exactly $2j$ qubits into a stabilizer state and leaves the other $T$'s untouched. For $Z$-type $\mathcal G$ at every $j$: iff it is generated by disjoint $ZZ$ pairs. This includes an **erratum** to round 19 route 10's Theorem 2.1, which needs $a\in C^\perp$.
3. **Locality of $\{4,4,4\}$ (Theorem 3.4).**
   - Stabilizer weights are $\le4$.
   - Each term is a controlled-Pauli encoding $(I+k)(I+k')(s_Q\otimes T^{\otimes R})$.
   - A spectator of two terms is a spectator of the third.
   - Every $\{4,4,4\}$ identity is $T^{\otimes(n-c)}\otimes$ core with $c\le15$. So "all $\{4,4,4\}$ are QPG-like" is now a **finite** statement (Conj 3.5: $c=5$).
4. $\{6,6,6,6\}$ reduces to cores of $\le42$ qubits (5.1).
5. In $\{4,5,6,6\}$, $S_A$ has weights $\le6$ and admissible triples are $D_3$-extremal (Cor 4.2). At $n=7$, pairs in $S_A\times S_B$ of support $\le4$ are exactly the extremal 4-supports (5.3). This shrinks route 02's open lookup.

Negative (Proved or Heuristic as marked):
- The slack terms are not controlled: near-extremal groups are non-local (4.3, Proved).
- Cross-kill compatibility is automatic without a classification of the descendants (4.4 and 5.4, Heuristic but I think sharp).
- Even full QPG rigidity leaves finite checks ($T^{\otimes7}$ = 4 units, which needs the computer value $\nu(T^{\otimes7})=6$; and $\chi(T^{\otimes8})\le8$) for $\{6,6,6,6\}$ (5.2, Heuristic).

**Recommendation.** The rigidity route turns the wall into finite core problems, but not small ones. The best next step is a computer-free proof of Conj 3.5, which is a tail analysis on at most 15 qubits. Or, if the no-computation rule is ever lifted, the $n=7$ lookup of 5.3 for supports 5–7.

Confidence that either 4-term winner exists: still under 5%. Confidence that rigidity alone can kill them: under 10%.
