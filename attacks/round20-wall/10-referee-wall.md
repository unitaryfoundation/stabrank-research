# Round 20, angle 10: referee of the wall + exact reformulation (2026-09-19)

Plan.
1. Referee round 19 routes 09 (descent cap), 04 ($\chi(T^{\otimes n})\ge c_{n+1}$), 01 (unit pairing, lift $L_n$), 10 ($D_2=4$, $D_3=6$). Verdict per claim: CORRECT / FIXABLE / WRONG.
2. Reformulate a 4-term identity with pattern $\{4,5,6,6\}$ concretely (Choi states, normal forms); prove WLOG reductions.
3. Is "descent cannot decide" robust? Does choosing the check (not only the term) add power?

No computation (brief rule). Entries appended in small pieces.

## Entry 1 (2026-09-19): referee of round 19 route 09 (descent cap)

All checks by hand. Conventions of round 18.

**Lemma 1.1 (uniform descent). CORRECT, 95%.**
- Non-$Z^{\otimes n}$ check: route 05's gadget re-derived. $\bra{\Psi^-}(T\otimes T)=0$, and the $Q$-part gives $\det(Q_jT,Q_kT)\,Q_rT^{\otimes(n-2)}$, nonzero iff $Q_j\ne Q_k$. For $X^{\otimes n},Y^{\otimes n}$ the $\bra{00}$ ratio is $\pm i$, a Clifford $I\pm iQ_r$.
- $Z^{\otimes n}$ check: I recomputed the glue. With the bra $\bra{00}+\beta\bra{11}$ on $(t,c)$, $T_t\otimes\mathrm{cat}_a\mapsto\mathrm{cat}_{a-1}+i\beta\,\omega D_{a-1}$, and $T_t\otimes\omega D_a\mapsto\omega D_{a-1}+\beta\omega^2\mathrm{cat}_{a-1}$. Both equal $T^{\otimes(a-1)}$ iff $\beta=-i$, i.e. the bra is $\langle\mathrm{cat}_2\rvert$ (conjugate transpose). The map $v\mapsto\langle\mathrm{cat}_2\rvert(T\otimes v)$ is **not** a stabilizer map, but $\langle\mathrm{cat}_2\rvert(T\otimes F_i(T^{\otimes m_i}))=F'_i(T^{\otimes(m_i+1)})$ with $F'_i$ stabilizer, so the savings drop by 2 at size $n-1$. Correct as written.

**Theorem 1.2 (criterion $d_{(t)}\ge2t-1$). CORRECT, 95%.** Induction and the order-statistic monotonicity of sub-multisets re-checked.

**Theorem 2.1, Cor 2.2, Thm 2.3. CORRECT, 95%.** Recomputed: the minimum of $\log_2t/\min(2t-2,D)$ is $\log_23/4$ for $D\le5$, $1/3$ for $D=6$ ($t=4$), $\log_25/7$ for $D=7$, $\log_25/8$ for $D=8$. $4\cdot3^{-5/4}=1.013>1$.

**Prop 2.4 (no shared signed check). CORRECT.** All six 2-element deletions of $\{4,5,6,6\}$ and $\{5,5,5,6\}$ leave $\{2,3\},\{2,4\},\{3,4\},\{4,4\}$ or $\{3,3\}$, all dead.

**Theorem 3.1, Theorem 3.2, winner list, Cor 3.3. CORRECT, 93%.**
- The winner list is complete: a 4-term survivor has some $t$ with $d_{(t)}\le2t-2$; $t=2,3$ give $W>1$, so $t=4$ and all $d\le6$. The minimal elements with $W<1$ are exactly $\{4,5,6,6\}$ ($W=0.970$) and $\{5,5,5,6\}$ ($0.951$), and they are incomparable.
- Small gap in Thm 3.2 as stated for $d_{(1)}\le2$: some descendants then have savings $\le0$, while (M) is stated "still $\ge1$". Fix: (M) holds for any lowering (discard inputs with $\bra{0^e}$; nothing requires $m\le n$). For the two winners all descendant savings are $\ge2$, so nothing depends on this.
- "Descent cannot decide" is correct **as a statement about pattern-level logic**: adding $P$ and everything pointwise below it to the realized set gives a model closed under (M), (S), upward closure and every descent implication. Entry 5 below checks how far this is robust.

**Structural constraint 3 (Entry 3). FIXABLE.** "Every descendant of $\{4,6,6,6\}$, $\{5,6,6,6\}$, $\{6,6,6,6\}$ has pattern exactly $\{4,4,4\}$" is false for the first two: deleting a 6 from $\{4,6,6,6\}$ gives $\{2,4,4\}$, and from $\{5,6,6,6\}$ gives $\{3,4,4\}$. Correct version: deleting the **smallest** saving gives $\{4,4,4\}$; for $\{6,6,6,6\}$ every descendant is $\{4,4,4\}$.

**"Why a full cap is out of reach" (Heuristic). FIXABLE (overstated).** The claim "excluding $\{(2t-2)^t\}$ for large $t$ is an exponential lower bound" has the implication backwards. An exponential bound $\chi(n)\ge2^{\beta n}$ **implies** that $\{(2t-2)^t\}$ is dead whenever $\log_2t/(2t-2)<\beta$. The converse does not follow. The only link from $\chi$ to patterns is the all-rays pattern $\{n^{\chi(n)}\}$, and it dominates $\{(2t-2)^t\}$ only when $n\ge2\chi(n)-2$, i.e. in the linear regime. So killing the frontier family, or the 4-term wall, is **not known to be** as hard as an exponential lower bound. Theorem U (round 16) concerns the full cap over all $k$. The brief's sentence "a 4-term cap ... need not be that hard" is the right reading.

## Entry 2 (2026-09-19): referee of routes 04, 01, 10

**Route 04, Lemma 1.1 and Theorem 1.2 ($\chi(T^{\otimes n})\ge c_{n+1}$). CORRECT, 95%.**
- $\mathrm{cat}_{n+1}=\ket0C_n+i\ket1D_n$ (split off one qubit: odd $y$ carries $i^{(\lvert y\rvert+1)/2}=i\cdot i^{(\lvert y\rvert-1)/2}$). So $\bra0-i\lambda\bra1$ gives $p_\lambda=C_n+\lambda D_n$, hence $F_n(\lambda)\le c_{n+1}$ for all $\lambda$.
- $\Pi_{+Z^{\otimes(n+1)}}\big((\ket0+i\ket1)\otimes(C_n+D_n)\big)=\ket0C_n+i\ket1D_n$, so $c_{n+1}\le F_n(1)$. $F_n(\lambda)=F_n(i\lambda)$ by the diagonal Clifford $\Pi_++i\Pi_-=\bar\omega e^{i\pi Z^{\otimes n}/4}$, and $F_n(-\lambda)=F_n(\lambda)$. So $F_n=c_{n+1}$ on $\mu_4$.
- Galois span lemma re-derived: $W$ has a $\mathbb Q(i)$-basis, coordinates are unique and lie in $\mathbb Q(\omega)=\mathbb Q(i)\oplus\omega\mathbb Q(i)$, so $C_n,D_n\in W$ and $p_i\in W$. Tight at $n=6$.

**Route 01, lift $L_n$ and unit pairing (Lemma 2.1). CORRECT, 92%.**
- $X^{\otimes n}\overline{T^{\otimes n}}=\omega^{-n}T^{\otimes n}$: the amplitude at $x$ is $\bar\omega^{\,n-\lvert x\rvert}$ on both sides. Hence $L_nT^{\otimes n}=T^{\otimes n}\otimes T$.
- For even $n$ I redid the pair computation. With $\bar a=\varepsilon Z^ca$, $\bar P=\eta P$ and $PX^{\otimes n}P=\xi X^{\otimes n}$: $A=a\ket0+\kappa\bar\mu\eta\varepsilon XPZ^ca\ket1$, $B=\mu(Pa\ket0+\kappa\bar\mu\varepsilon XZ^ca\ket1)=\mu(P\otimes Z^e)A$ with $(-1)^e=\eta\xi$. The coefficient phase $\zeta\in\mu_8$ only replaces $\kappa$ by $\kappa\bar\zeta^2\in\mu_4$. Rays go to pairs.
- Thm 3.1 (bump = lift), even-$d$ formula re-derived: $\tilde F(T^{\otimes(m+1)})=F(T^{\otimes m})\ket0+\omega^{d+1}X\bar FX\,T^{\otimes m}\ket1=L_n(F(T^{\otimes m}))$.
- Thm 2.2 ($\nu_8(T^{\otimes6})=6$) is exactly as strong as the round-13 computer theorem $\nu(T^{\otimes7})=6$. This is flagged correctly in the route.

**Route 10, $D_2=4$ and $D_3=6$. CORRECT, 90%.**
- Lemma 3.1 (singlet reduction) re-derived. Elements of $K$ satisfy $\bra\beta k_{ab}=\eta_k\bra\beta$ with $\eta_k=\pm1$ and $\langle\beta\vert T^{\otimes2}\rangle=0$. Coset terms give $\eta_kc_2k_rg_{2,r}$. $\kappa$ is multiplicative because $\Delta_\beta$ is abelian. The contraction count $\dim\mathrm{Stab}(\bra\beta\phi)\ge d-2$ follows from the stabilizer-map normal form.
- Lemma 3.2: the $S_3$ parity argument is right (in $GL_2(\mathbb F_2)\cong S_3$, involutions are the odd elements, and $\sigma$ is odd).
- Theorem 5.1: I checked the Fano step. The zero-sum sets of distinct lines of $PG(2,2)$ are 3 concurrent lines, 4 lines in general position, or all 7. The marking argument works for each (pigeonhole on 3 lines through a point; 6 intersection points against 4 marks).
- The one imported input is the vanishing classification of rank-2 projections (round 18 route 11 Cor 3.3). **I re-prove it independently in Entry 5 (Lemma 5.3)** with a one-line inner-product criterion. So $D_3=6$ no longer depends on that citation.
- Remark 6(a) (descent works for arbitrary vectors with $\dim\mathrm{Stab}(A_i)\ge s_i$): CORRECT, and used heavily below.

| item | verdict | conf. |
|---|---|---|
| 09 uniform descent, criterion, $k$-term and bounded-savings caps | CORRECT | 95% |
| 09 Prop 2.4, Thm 3.1, Thm 3.2, winner list, Cor 3.3 | CORRECT (trivial $d\le0$ convention gap) | 93% |
| 09 structural constraint 3 | FIXABLE (true only for $\{6,6,6,6\}$ / smallest deletion) | 95% |
| 09 "excluding $\{(2t-2)^t\}$ is an exponential lower bound" | FIXABLE (implication reversed) | 90% |
| 04 $\chi(T^{\otimes n})\ge c_{n+1}$ | CORRECT | 95% |
| 01 $L_n$, unit pairing, bump = lift | CORRECT (Thm 2.2 inherits computer) | 92% |
| 10 $D_2=4$, $D_3=6$ | CORRECT | 90% |

Nothing WRONG.

## Entry 3 (2026-09-19): the wall in normal form (reductions, Proved)

For a term write $A_j=F_j(T^{\otimes m_j})$, $S_j:=\mathrm{Stab}(A_j)$ (full signed stabilizer group) and $s_j:=\dim S_j\ge d_j$. Write $V(S)$ for the joint $+1$ space of $S$.

**Lemma 3.1 (normal form, Proved).** Every stabilizer map $F$ from $m$ to $n=m+d$ qubits satisfies
$$F(v)=C\big(\ket{0^d}\otimes\Pi_Gv\big)$$
with $C$ an $n$-qubit Clifford and $G$ a signed abelian Pauli group on the $m$ input qubits of rank $k$ (the number of postselections), up to a scalar. Moreover $\mathrm{Stab}(F(T^{\otimes m}))\cong\langle Z_1,\dots,Z_d\rangle\times\mathrm{Stab}(\Pi_GT^{\otimes m})$, so
$$s_j=d_j+\dim\mathrm{Stab}(\Pi_{G_j}T^{\otimes m_j})\ \ge\ d_j+k_j .$$
*Proof.* The Choi normal form gives $F(v)=C_{\rm out}\big((\bra{0^k}C_{\rm in}v)\otimes\ket{0^{d+k}}\big)$. Now $\ket{0^k}\bra{0^k}C_{\rm in}=C_{\rm in}\Pi_G$ with $G=C_{\rm in}^\dagger\langle Z_1..Z_k\rangle C_{\rm in}$. Absorb $C_{\rm in}$ and the reordering into $C$. A Pauli $P\otimes R$ fixes $\ket{0^d}\otimes\phi$ iff $P$ is a signed $Z$-string with $P\ket{0^d}=\pm\ket{0^d}$ and $R\phi=\pm\phi$ with the same sign. $\square$

**Proposition 3.2 (stabilizer profile is pinned, Proved).** In any identity with pattern $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$, every term has $s_j\le6$. Hence $s_j=6$ for every $d_j=6$ term.

*Proof.* Use route 10's remark 6(a): descent works for decompositions into arbitrary vectors with $\dim\mathrm{Stab}(A_i)\ge s_i$, deleting a term costs $\le2$ in every other $s_i$, and the profile criterion is $s_{(t)}\ge2t-1$. Suppose $s_i\ge7$. Delete a term $j\ne i$ with the smallest saving among the others. The descendant profile is $\ge$ the lowered savings with the $i$-entry raised to $\ge5$:
- $\{4,5,6,6\}$: the descendants are $\ge(3,4,4)$, $(2,4,4)$ or $(2,3,4)$ with one entry $\ge5$. The possibilities $(3,4,5)$, $(2,4,5)$, $(2,3,5)$, $(4,4,5)$, $(3,5,4)$, ... all have $s_{(2)}\ge3$ and $s_{(3)}\ge5$, so they are dead.
- $\{5,5,5,6\}$: $(3,3,4)$ or $(3,3,3)$ with one entry $\ge5$: dead.
- $\{6,6,6,6\}$: $(4,4,4)$ with one entry $\ge5$: dead.

In each case some choice of $j\ne i$ works (for $i$ the $d=4$ term of $\{4,5,6,6\}$, delete the 5). No term vanishes in a first descent, since every proper sub-pattern of every descendant is dead. $\square$

**Corollary 3.3 (postselection, Proved).** In a wall identity:
- every $d=6$ term is postselection-free, $A_j=c_jC_j(\ket{0^6}\otimes T^{\otimes(n-6)})$ (Lemma 3.1 with $k_j=0$);
- in $\{4,5,6,6\}$ the $d=5$ term has $k\le1$, and if $k=1$ then $\mathrm{Stab}(\Pi_gT^{\otimes(n-5)})=\langle g\rangle$ exactly, so $g$ is not a $D_1$-extremal check (such as $ZZ$ or $-XX$ on two sites). The $d=4$ term has $k\le2$ and $\dim\mathrm{Stab}(\Pi_{G_1}T^{\otimes(n-4)})\le2$;
- in $\{5,5,5,6\}$ each $d=5$ term has $k\le1$, with the same restriction.

Postselection **cannot** be assumed absent in general. Writing $\Pi_g=\tfrac12(I+g)$ turns a $k=1$ term into two $k=0$ terms with the same $d$, which gives $\{4,5,5,6,6\}$ with $W>1$.

**Corollary 3.4 (the three wall statements, concretely).** With Cliffords $C_j$ and scalars $c_j$:
- $\{6,6,6,6\}$ at $n$ $\iff$ $T^{\otimes n}=\sum_{j=1}^4c_jC_j\big(\ket{0^6}\otimes T^{\otimes(n-6)}\big)$;
- $\{4,5,6,6\}$ at $n$ $\iff$ $T^{\otimes n}=c_1C_1(\ket{0^4}\otimes\Pi_{G_1}T^{\otimes(n-4)})+c_2C_2(\ket{0^5}\otimes\Pi_{G_2}T^{\otimes(n-5)})+\sum_{j=3,4}c_jC_j(\ket{0^6}\otimes T^{\otimes(n-6)})$, with $\mathrm{rk}\,G_1\le2$, $\mathrm{rk}\,G_2\le1$ and $s_1,s_2\le6$;
- $\{5,5,5,6\}$: three terms $C_j(\ket{0^5}\otimes\Pi_{G_j}T^{\otimes(n-5)})$ with $\mathrm{rk}\,G_j\le1$, plus one postselection-free $d=6$ term.

In Choi language, a $d=6$ term's Choi state is $(C_j\otimes I)(\ket{0^6}\otimes\ket{\Phi^+}^{\otimes(n-6)})$: maximal Schmidt rank across the in/out cut.

**Same argument, descendants (Proved).** Every $\{4,4,4\}$ identity has $s_j=4$ for all $j$ (otherwise a descent gives $\{2,3\}$, which is dead). So it is $T^{\otimes N}=\sum_{j\le3}c_jC_j(\ket{0^4}\otimes T^{\otimes(N-4)})$: three postselection-free Clifford encodings. Likewise every $\{2,2\}$ identity is $\sum_{j\le2}c_jC_j(\ket{0^2}\otimes T^{\otimes(N-2)})$. So the "rigidity of $\{4,4,4\}$" that route 09 asks for is a question about **three Clifford encodings of $T^{\otimes(N-4)}$ summing to $T^{\otimes N}$**.

## Entry 4 (2026-09-19): what the freedom of choosing the check forces (Proved)

Descent on term $j$ may use **any** $Q\in S_j\setminus\{I\}$ (at least $2^{s_j}-1$ choices, $\ge15$), and each choice gives a different identity at $n-2$. Pattern-level each is the same descendant. But Prop 3.2's bookkeeping applies to **each** choice separately, and that gives constraints on how the $S_j$ sit relative to each other.

**Lemma 4.1 (commutation rigidity, Proved).** Let a wall identity ($\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$) have a term $i$ with $s_i=6$ (every $d=6$ term, by Prop 3.2). Then for every $j\ne i$ (bars denote unsigned images in $\mathbb F_2^{2n}$):
1. $\bar S_j\cap\bar S_i^{\perp}\subseteq\bar S_i$. That is, an element of $S_j$ that commutes with all of $S_i$ lies in $\pm S_i$, and then in $-S_i$.
2. $\dim(\bar S_j\cap\bar S_i)\le1$.

Hence the commutation pairing $\bar S_j\times\bar S_i\to\mathbb F_2$ has left kernel of dimension $\le1$. So it has rank $\ge s_j-1$: at least 5 between two $d=6$ terms, and at least 3 against the $d=4$ term.

*Proof.* Take $Q\in S_j\setminus\{I\}$ with $\bar Q\in\bar S_i^\perp$.
- $Q\in S_i$ (same sign) is a shared signed check, excluded by route 09 Prop 2.4.
- If $\pm Q\notin S_i$, then $Q$ is a logical Pauli of $V(S_i)$. $\Pi_{-Q}A_i\ne0$, because $QA_i=A_i$ would put $Q$ in $S_i=\mathrm{Stab}(A_i)$. Its stabilizer contains $\langle S_i,-Q\rangle$, of rank 7. After the gadget the descended term has $s\ge5$. The descendant profile then has an entry $\ge5$ next to the lowered savings. Exactly as in Prop 3.2, every case is dead: $(3,5,4)$, $(2,4,5)$, $(2,3,5)$, $(3,3,5)$, $(4,4,5)$.
- So $-Q\in S_i$, which is (1).

For (2): if $g,h$ are independent in $\bar S_j\cap\bar S_i$, their signs in $S_j$ are opposite to those in $S_i$ (same sign would be a shared check). Then $gh$ has the **same** sign in both, a shared signed check. $\square$

The same proof gives the analogue inside every $\{4,4,4\}$ identity (all $s=4$, and a rank-5 descendant gives the dead $\{2,3\}$). So Lemma 4.1 also holds for QPG. It is a **rigidity** statement, not a kill.

**Lemma 4.2 (equality in projection descent, Proved; uses $D_3=6$).** In $\{4,5,6,6\}$ take pairwise commuting signed checks $Q_j\in S_j$, $j=1,2,3$, independent, and put $\mathcal K=\langle-Q_1,-Q_2,-Q_3\rangle$. Then either $\Pi_{\mathcal K}T^{\otimes n}=0$, or $\phi=\Pi_{\mathcal K}T^{\otimes n}=\Pi_{\mathcal K}A_4$ satisfies
$$\langle\mathcal K,\ C_{S_4}(Q_1,Q_2,Q_3)\rangle\subseteq\mathrm{Stab}(\phi),\qquad\dim\mathrm{Stab}(\phi)\le D_3=6 .$$
We have $\mathrm{rk}\,C_{S_4}(Q_1,Q_2,Q_3)\ge3$. If $\bar{\mathcal K}\cap\bar S_4=0$, this forces $\mathrm{rk}\,C_{S_4}(\cdot)=3$ exactly, and $\phi$ is a **$D_3$-extremal** projection of $T^{\otimes n}$: its stabilizer dimension is exactly twice the rank. In general the rank is $\le3+\dim(\bar{\mathcal K}\cap\bar S_4)$.

*Proof.* The three projectors commute and kill $A_1,A_2,A_3$. Elements of $S_4$ commuting with the $Q$'s fix $\Pi_{\mathcal K}A_4$. Apply route 10's Theorem 5.1. $\square$

The only $D_3$-extremal projection I know is three disjoint $ZZ$-type pairs (route 10's equality case). **Open sub-question (finite, pure algebra):** classify the $D_3$-extremal $\mathcal K$. If they are all "three disjoint 2-site blocks", Lemma 4.2 becomes very restrictive: every non-vanishing commuting triple from $S_1,S_2,S_3$ would generate three Bell-type blocks. I did not finish this.

## Entry 5 (2026-09-19): is "descent cannot decide" robust?

**5.1 Profile level: robust (Proved).** Replace each saving $d_j$ by the stabilizer dimension $s_j\ge d_j$ and allow arbitrary vectors $A_j$ (route 10, 6(a)). A realized profile stays realized when entries are lowered, and $(4,4,4)$ is realized (QPG). Every descendant of $(4,5,6,6)$ or $(5,5,5,6)$, by any term and any check (including the $Z^{\otimes n}$ glue), at any depth, is dominated by $(4,4,4)$. So the set {realized profiles} $\cup$ {everything below $(4,5,6,6)$} is a consistent model of all descent implications. The choice of check changes the identity, but not the profile bound it certifies. **So no argument that only tracks savings or stabilizer dimensions along descent chains can decide the wall.** This is Theorem 3.2 of route 09 in its strongest form.

**5.2 The check choice is not idle: one-shot multi-kill (Proved).** Descent contracts after every kill and pays 2 each time. Killing all terms at once pays nothing:

*Lemma 5.2.* If $T^{\otimes n}=\sum_{j=1}^kA_j$ with $A_j\in V(S_j)$, then for **every** choice of pairwise commuting $Q_j\in S_j\setminus\{I\}$,
$$\langle T^{\otimes n}\vert\,\Pi_{-Q_1}\cdots\Pi_{-Q_k}\vert T^{\otimes n}\rangle=0 .$$
If $\mathcal K=\langle-Q_1,\dots,-Q_k\rangle\not\ni-I$, the left side is $2^{-\mathrm{rk}\,\mathcal K}\lVert T\rVert^2F_{\mathcal K}$ with
$$F_{\mathcal K}=\sum_{g\in\mathcal K,\ g\ Z\text{-free}}\varepsilon_g\,2^{-\mathrm{wt}(g)/2},$$
where $g=\varepsilon_g\cdot$(letters) and "$Z$-free" means no site carries $Z$.

*Proof.* The projectors commute and $\Pi_{-Q_j}A_j=0$. For normalised $T$: $\langle X\rangle=\langle Y\rangle=2^{-1/2}$ and $\langle Z\rangle=0$, and the expectation factorises over sites. $\square$

So $\Pi_{\mathcal K}T^{\otimes n}=0$ is an exact, checkable condition: rational part $1+\sum_{\rm even\ wt}\varepsilon_g2^{-\mathrm{wt}/2}=0$ and irrational part $\sum_{\rm odd\ wt}\varepsilon_g2^{-(\mathrm{wt}-1)/2}=0$.

*Lemma 5.3 (small vanishing sets, Proved).*
- (a) A rank-1 $\mathcal K$ never kills $T^{\otimes n}$.
- (b) A $Z$-type $\mathcal K$ never does ($F=1$).
- (c) A $Z$-free $\mathcal K$ never does. At each site its letters lie in $\{I,X\}$ or $\{I,Y\}$ (an $X$ and a $Y$ at one site multiply to a $Z$). Local $K$'s make it $X$-type, and $T^{\otimes n}$ has no zero amplitude in the $X$ basis ($1\pm\omega\ne0$).
- (d) A rank-2 $\mathcal K$ kills $T^{\otimes n}$ iff $\mathcal K$ is, on one pair of sites, $\{I,-XX,-YY,-ZZ\}$ ($\Psi^-$) or $\{I,-XY,-YX,+ZZ\}$ ($\Gamma$).

*Proof of (d).* The three nontrivial values are in $\{0,\pm\tfrac12,\pm\tfrac14,\dots\}\cup2^{-1/2}\{\dots\}$. A lone odd-weight $Z$-free element leaves a nonzero irrational part. To reach $-1$ with three rational values of modulus $\le\tfrac12$ one needs either
- $\{-\tfrac12,-\tfrac12,0\}$, or
- $\{-\tfrac12,-\tfrac14,-\tfrac14\}$. This is impossible: three negative signs cannot occur in a group, since $\varepsilon_{g_1g_2}=\varepsilon_{g_1}\varepsilon_{g_2}$ when the product is $Z$-free, because the overlap letters then agree.

So $g_1,g_2$ are $Z$-free of weight 2 with sign $-$, and $g_1g_2$ contains a $Z$. Commutation forces an even number of letter clashes, so equal supports with clashes at both sites. $\square$

This re-proves, independently, the input route 10 took from round 18 route 11 Cor 3.3.

**5.3 The degeneracy principle (Proved; generalises Lemma 4.2).** Combining 5.2 with $D_j$: kill all terms but one, say $A_i$, by commuting checks. Then $\Pi_{\mathcal K}T^{\otimes n}=\Pi_{\mathcal K}A_i$ is either $0$ or has stabilizer $\supseteq\langle\mathcal K,C_{S_i}(\mathcal K)\rangle$, of dimension $\le D_{\mathrm{rk}\mathcal K}$. For a wall pattern and $s_i=6$, **every** commuting independent triple of checks from the other three terms yields a projection of $T^{\otimes n}$ that vanishes or is $D_3$-extremal (when $\bar{\mathcal K}\cap\bar S_i=0$). For $\{4,4,4\}$ the analogue is "vanishes or $D_2$-extremal", which QPG's $ZZ$-aligned groups satisfy. Vanishing (5.3) and extremality are **rare** events among Pauli projections. So this is a strong necessary condition on the configuration $(S_j)$, one that pattern descent cannot see.

**5.4 A hierarchy of relaxations (Proved as implications).** For a pattern $P$, consider four successively stronger kinds of impossibility:
1. **Descent-dead:** the criterion $d_{(t)}\ge2t-1$ holds (single chains, any checks).
2. **Degeneracy-dead:** every configuration of signed groups $(S_j)$ of ranks $\ge P$ has some commuting check choice with $\Pi_{\mathcal K}T^{\otimes n}\ne0$ (Lemma 5.2), or violates 5.3 / Lemma 4.1.
3. **Code-space-dead:** $T^{\otimes n}\notin\sum_jV(S_j)$ for all signed groups with $\mathrm{rk}\,S_j\ge d_j$. The vectors $A_j\in V(S_j)$ are arbitrary.
4. **Dead:** no identity with fuels $T^{\otimes m_j}$ (Cor 3.4).

Each of 1–3 is a consequence of code-space realizability failing. That is, all arguments in rounds 18–19 and all of Entries 3–5 apply verbatim to the code-space relaxation, because none of them used that the fuel is $T^{\otimes m}$. So:

**Code-space wall question (CWQ).** Are there $n$ and signed abelian groups $S_1,\dots,S_4$ on $n$ qubits of ranks $(4,5,6,6)$ [resp. $(5,5,5,6)$, $(6,6,6,6)$] with $T^{\otimes n}\in\sum_jV(S_j)$?
- **No** $\Rightarrow$ the wall falls, and the argument never needs fuel structure. This is the natural target for a "new invariant": a dual certificate $w\in\bigcap_jV(S_j)^\perp$ with $\langle w\vert T^{\otimes n}\rangle\ne0$.
- **Yes** $\Rightarrow$ every argument that uses only stabilizer groups, Pauli projections, gadgets and inner products with $T^{\otimes n}$ fails. A kill must then use that the logical states are $T^{\otimes(n-6)}$ (resp. $\Pi_GT^{\otimes m}$).
- Smallest instance (by upward closure, block size $b$): $\{6,6,6,6\}$ at $b=7$ asks whether $T^{\otimes7}\in\mathrm{span}\{a_j,P_ja_j\}_{j\le4}$ for 4 stabilizer states $a_j$ and Paulis $P_j$ with $a_j\perp P_ja_j$ and **arbitrary** coefficient ratios. The true problem fixes the ratio to $\omega\mu_4$ (round 13 unit). Since $\chi(T^{\otimes7})\ge7$ and the span is 8-dimensional, counting does not decide this. It is a finite computation, not done here (rules).

**5.5 Answer to question (3).**
- (Proved) At the level of patterns and of stabilizer-dimension profiles, "descent cannot decide" is **robust**: any term, any check, the $Z^{\otimes n}$ glue, any depth, any sequence (5.1).
- (Proved) The freedom to choose the check is **not** empty beyond that level. It forces:
  - the profile pinning $s_j\le6$ and postselection-free $d=6$ terms (Prop 3.2, Cor 3.3);
  - commutation rigidity, $\bar S_j\cap\bar S_i^\perp\subseteq\bar S_i$ (Lemma 4.1);
  - the degeneracy principle: every commuting triple of checks gives a vanishing or $D_3$-extremal projection (Lemma 4.2, 5.3).
- (Heuristic) Lemma 4.1 alone is satisfied by groups in general position for large $n$, and QPG satisfies all $\{4,4,4\}$ analogues, so single-descent consequences alone will not kill. The **degeneracy principle is the one constraint here that general-position configurations violate**: vanishing needs a Bell-type 2-site sub-block (5.3(d)) or a primitive higher-rank zero, and extremality is rare. The configuration must therefore be highly aligned, as QPG's $ZZ$-paired groups are.
- (Conjecture, 50%) Classifying (i) rank-3 vanishing groups and (ii) $D_3$-extremal groups (both finite $\mathbb F_2$/sign problems, via Lemma 5.2's formula) turns the degeneracy principle into a combinatorial statement strong enough to kill $\{6,6,6,6\}$ and probably $\{4,5,6,6\}$. I could not carry this out by hand. The principle applies equally to all three wall patterns: each has a $d=6$ term, and leaving that term as the survivor forces extremality. For $\{6,6,6,6\}$ this holds with any of the four as survivor. Leaving a $d=5$ (resp. $d=4$) term gives only stabilizer dimension $\ge5$ (resp. $\ge4$) against $D_3=6$.

## Entry 6 (2026-09-19): two small normal-form facts (Proved)

- **Independence and coefficient field.** In a wall identity the four terms are linearly independent. Otherwise $T^{\otimes n}$ would be a combination of three of them, a realized 3-term sub-pattern. But every 3-subset of $\{4,5,6,6\}$, $\{5,5,5,6\}$, $\{6,6,6,6\}$ is dead: $\{5,6,6\},\{4,6,6\},\{4,5,6\},\{5,5,5\},\{5,5,6\},\{6,6,6\}$ all satisfy $d_{(2)}\ge3$ and $d_{(3)}\ge5$. So the $c_j$ in Cor 3.4 are unique and lie in $\mathbb Q(\omega)$, because every vector involved has entries in $\mathbb Q(\omega)$.
- **Galois action.** $\sigma_a:\omega\mapsto\omega^a$ ($a\in\{3,5,7\}$) sends $T$ to $ST$, $ZT$, $S^\dagger T$, and stabilizer states to stabilizer states (only $\sqrt2\mapsto\pm\sqrt2$ changes). Undoing the local diagonal Clifford, each wall identity at $n$ yields three more with the same pattern. So $(\mathbb Z/8)^\times$ acts on the set of wall identities at fixed $n$. This is route 03's label action $\lambda\mapsto\lambda,i/\lambda$ seen on whole identities.

## Verdict

**Referee (item 1).** Nothing WRONG.
- Route 09 is CORRECT (95%): uniform descent (the glue needs the bra $\langle\mathrm{cat}_2\rvert=\bra{00}-i\bra{11}$, re-derived), the criterion $d_{(t)}\ge2t-1$, the $\le3$-term and savings-$\le5$ caps with equality only at $\{4,4,4\}$, the winner list, the equivalence with $\{4,5,6,6\}$ and $\{5,5,5,6\}$, and "descent cannot decide" at the pattern level.
- Two items in route 09 are FIXABLE:
  - Structural constraint 3 holds only for $\{6,6,6,6\}$, or for the smallest-saving deletion.
  - "Excluding $\{(2t-2)^t\}$ is an exponential lower bound" is reversed. Exponential bounds imply these exclusions, not conversely. So the 4-term wall is **not** shown to be Theorem-U-hard.
- Routes 04 ($\chi(T^{\otimes n})\ge c_{n+1}$), 01 ($L_n$, unit pairing, bump = lift) and 10 ($D_2=4$, $D_3=6$) are CORRECT (90–95%). $D_3$'s imported vanishing lemma is re-proved here (Lemma 5.3).

**Reformulation (item 2), Proved.**
- Every term is $C_j(\ket{0^{d_j}}\otimes\Pi_{G_j}T^{\otimes m_j})$.
- In any wall identity all stabilizer dimensions are $\le6$. So $d=6$ terms are postselection-free, $d=5$ terms have $\le1$ postselection, and $d=4$ has $\le2$.
- $\{6,6,6,6\}$ is exactly $T^{\otimes n}\in\mathrm{span}\{C_j(\ket{0^6}\otimes T^{\otimes(n-6)})\}_{j\le4}$. Every $\{4,4,4\}$ identity is three postselection-free Clifford encodings.
- The terms are independent, with $\mathbb Q(\omega)$ coefficients, and there is a Galois action.
- Commutation rigidity (Lemma 4.1).

**Robustness (item 3).**
- Proved robust at the pattern and stabilizer-profile level, whatever the choice of term, check, glue or depth.
- Not robust beyond that. The one-shot multi-kill (Lemma 5.2, with the exact criterion $F_{\mathcal K}=\sum\varepsilon_g2^{-\mathrm{wt}/2}$) plus $D_3=6$ gives the **degeneracy principle**: every commuting triple of checks from the other terms must give a vanishing or $D_3$-extremal projection of $T^{\otimes n}$.
- Everything so far also applies to the code-space relaxation (CWQ). So either CWQ fails, and a fuel-free certificate exists, or any kill must use that the fuel is $T$.

**Most promising next step (finite, pure algebra):** classify rank-3 vanishing groups and $D_3$-extremal groups using Lemma 5.2's formula, then feed them into the degeneracy principle.

**Confidence.**
- Referee verdicts: 90–95%.
- Entries 3–4 and Lemmas 5.2–5.3: 90%.
- The degeneracy principle kills $\{6,6,6,6\}$ once the classification is done: 50%.
- A wall pattern is realized: under 5%.
