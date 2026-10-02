# Angle 11: the degeneracy principle and $\{6,6,6,6\}$ (2026-09-19)

Plan: (a) re-derive angle 10's degeneracy principle; (b) classify rank-3 vanishing and $D_3$-extremal Pauli groups for $T^{\otimes n}$; (c) kill $\{6,6,6,6\}$, then try $\{5,5,5,6\}$, $\{4,5,6,6\}$.

No computation (brief rule). Sources: `10-referee-wall.md` part (3), `01-rigidity-444.md` Thm E, `../round19-pure/10-Dj-conjecture.md`.

## Entry 1 (2026-09-19): (a) the degeneracy principle, re-derived with exact hypotheses

Setting: $T^{\otimes n}=\sum_{j=1}^kA_j$, $A_j\ne0$ arbitrary, $S_j=\mathrm{Stab}(A_j)$ (signed, $-I\notin S_j$), $s_j=\dim S_j$. Bars are unsigned images in $\mathbb F_2^{2n}$.

**Lemma 1.1 (one-shot kill, Proved).** Let $Q_j\in S_j$ ($j\ne i$) pairwise commute and put $\mathcal K=\langle -Q_j:j\ne i\rangle$. Then $\Pi_{\mathcal K}T^{\otimes n}=\Pi_{\mathcal K}A_i$. *Proof.* $\Pi_{\mathcal K}=\prod_{j\ne i}\Pi_{-Q_j}$ (commuting factors; if $-I\in\mathcal K$ both sides are $0$) and $\Pi_{-Q_j}A_j=\tfrac12(A_j-A_j)=0$. $\square$

**Lemma 1.2 (stabilizer of the survivor, Proved).** In 1.1, if $\Pi_{\mathcal K}A_i\ne0$ then
$$\mathrm{Stab}(\Pi_{\mathcal K}A_i)\supseteq\mathcal K\cdot C_{S_i}(\mathcal K),\qquad \dim\ge\mathrm{rk}\,\mathcal K+\big(s_i-\mathrm{rk}\,\mathcal K\big)-\dim(\bar{\mathcal K}\cap\bar S_i).$$
*Proof.* Elements of $S_i$ commuting with $\mathcal K$ commute with $\Pi_{\mathcal K}$. The pairing $\bar S_i\to\mathrm{Hom}(\bar{\mathcal K},\mathbb F_2)$ has kernel of dim $\ge s_i-\mathrm{rk}\,\mathcal K$. The product group has no $-I$ (it fixes a nonzero vector), and the two factors meet in $\bar{\mathcal K}\cap\bar S_i$. $\square$

**Theorem 1.3 (degeneracy principle, Proved).** Let $k=4$, $s_4=6$, and let $x\in S_1,y\in S_2,z\in S_3$ be pairwise commuting and independent with $\langle\bar x,\bar y,\bar z\rangle\cap\bar S_4=0$ (**admissible triple**). Put $\mathcal G=\langle -x,-y,-z\rangle$. Then either
- (V) $\Pi_{\mathcal G}T^{\otimes n}=0$, or
- (E) $\dim\mathrm{Stab}(\Pi_{\mathcal G}T^{\otimes n})=6=D_3$, hence (Theorem E, angle 01) $\lvert\mathrm{supp}\,\mathcal G\rvert=6$ and $\Pi_{\mathcal G}T^{\otimes n}=s_Q\otimes T^{\otimes([n]\setminus Q)}$, $s_Q$ a stabilizer state on $Q=\mathrm{supp}\,\mathcal G$. Moreover $W_4:=C_{S_4}(\mathcal G)$ has rank exactly 3, is supported in $Q$, and $\mathrm{Stab}(s_Q)=\mathcal G\times W_4$.

*Proof.* Lemmas 1.1, 1.2 give $\dim\ge3+3$, and $D_3=6$ (round 19 route 10, Thm 5.1) gives equality, so $\mathrm{rk}\,W_4=3$ and $\mathrm{Stab}=\mathcal G\times W_4$. Theorem E gives the form; $\mathrm{Stab}(s_Q\otimes T^{\otimes R})=\mathrm{Stab}(s_Q)\otimes I$ by (N), so $W_4$ lives on $Q$. $\square$

Checks of the hypotheses (adversarial):
- Independence and $-I\notin\mathcal G$: if $-I\in\mathcal G$ then $\Pi_{\mathcal G}=0$, which is case (V); harmless.
- Commutation is needed only pairwise among $x,y,z$; nothing is assumed about $x$ vs $S_4$.
- The two imported results are $D_3=6$ and Theorem E ($j=3$). Both are hand proofs (round 19 route 10; round 20 angle 01), refereed CORRECT at 90% (angle 10). Everything below inherits that.
- For $\{6,6,6,6\}$, Cor 3.3 of angle 10 gives $s_j=6$ for all $j$, so Theorem 1.3 holds with any label as survivor.

## Entry 2 (2026-09-19): (b1) rank-3 vanishing groups

Notation of round 19 route 10: $\rho_q:\mathcal G\to\mathbb F_2^2$ the letter at site $q$; a site has rank $0,1,2$. A **Bell block** is the signed stabilizer of $\Psi^-$ or $\Gamma$ on a pair of sites: $\{I,-XX,-YY,-ZZ\}$ or $\{I,-XY,-YX,+ZZ\}$. By angle 10 Lemma 5.3(d), these are exactly the rank-2 groups killing $T^{\otimes n}$. A **Bell letter** is a non-identity element of a Bell block.

Key observation: the singlet-reduction formula (route 10 Lemma 3.1) is an *operator identity*; it does not need $\Pi_{\mathcal G}T\ne0$. So **vanishing descends**: if $\Pi_{\mathcal G}T^{\otimes m}=0$ and $(a,b,\beta)$ is a good pair, then $0=\tfrac12c_2\,g_{2,r}\Pi_{\mathcal K}T^{\otimes(m-2)}$ with $c_2\ne0$, so $\Pi_{\mathcal K}T^{\otimes(m-2)}=0$ (read as $0$ when $-I\in\mathcal K$).

**Theorem 2.1 (rank-3 vanishing, Proved modulo route 10's Fano lemma).** Let $\mathrm{rk}\,\mathcal G=3$, $-I\notin\mathcal G$, $\Pi_{\mathcal G}T^{\otimes n}=0$. Then one of:
- (R) $\mathcal G$ contains a Bell block;
- (C) every support site of $\mathcal G$ has rank 2, and $\lvert\mathrm{supp}\,\mathcal G\rvert\le6$.

*Proof.* **Some support site $b$ has rank 1.** Put $K=\ker\rho_b$ (rank 2), $\mathcal G=K\sqcup g_2K$, append an idle $T_a$, contract with $\bra{\Psi^-}_{ab}$. Terms $k\in K$ give $\langle\Psi^-\vert TT\rangle=0$; terms $g_2k$ give $c_2\,g_{2,r}k_r$ with $c_2=\langle\Psi^-\vert I\otimes P_b\vert TT\rangle\ne0$. So $0=c_2g_{2,r}\sum_{k\in K}k\,T^{\otimes(n-1)}$, i.e. $\Pi_KT^{\otimes n}=0$ (put $T_b$ back). By Lemma 5.3(d) $K$ is a Bell block: (R).

**All support sites rank 2, support $\ge7$.** Route 10 Entry 4 (Fano) gives a good pair $(a,b,\beta)$, $\dim K=2$. Vanishing descends, so either (ii) $\kappa(K)$ is a Bell block on some $\{c',e'\}$, so $K$ lives on $\{a,b,c',e'\}$; or (i') some $k_0\in K\setminus\{I\}$ lives in $\{a,b\}$ (this covers $-I\in\kappa(K)$ and non-injective $\kappa$; a rank-1 $\kappa(K)$ never kills, Lemma 5.3(a)).
- (ii): a support site $q\notin\{a,b,c',e'\}$ exists and has $\dim\ker\rho_q=1<\dim K$, but $K\subseteq\ker\rho_q$. Impossible.
- (i'): then $\ker\rho_q=\langle k_0\rangle$ for all $\ge5$ support sites $q\notin\{a,b\}$. Take three, $c,e,f$. $\rho_c,\rho_e$ are isomorphisms onto $\mathbb F_2^2$ with the same kernel, so the $S_3$ parity argument gives a good pair $(c,e,\beta')$, and $k_0\in K'$. Vanishing descends again; (ii) is impossible as before; (i') gives $k'\in K'\setminus\{I\}$ living in $\{c,e\}$, so $k'\in\ker\rho_f=\langle k_0\rangle$, $k'=k_0$, which lives in $\{a,b\}$, disjoint from $\{c,e\}$. Contradiction.

**All rank 2, support $\le6$:** (C). $\square$

This is exactly the proof of route 10 Thm 5.1 run with "$v=0$" as hypothesis. Honest dependence: Lemma 5.3(d) (angle 10, re-proved by hand) and the Fano good-pair lemma (route 10 Entry 4, refereed CORRECT).

**Example 2.2 (case (C) is non-empty; Proved by hand).** $\mathcal G=\langle Z_1Z_2,\,Z_3Z_4,\,-X_1Y_2X_3Y_4\rangle$. Every site has rank 2, and $\mathcal G$ contains no Bell block. Its $Z$-free elements are $I$ and four weight-4 elements $-XYXY,-YXXY,-XYYX,-YXYX$, all with sign $-$, so $F_{\mathcal G}=1-4\cdot\tfrac14=0$ (angle 10 Lemma 5.2): it kills $T^{\otimes4}$. Mechanism: $\Pi_{\langle Z_1Z_2,Z_3Z_4\rangle}T^{\otimes 4}\propto(\ket{00}+i\ket{11})^{\otimes2}$, fixed by $+X_1Y_2$ and $+X_3Y_4$, hence by $+X_1Y_2X_3Y_4$. **So a primitive rank-3 vanishing group need not contain a Bell block**; but it is compact.

**Corollary 2.3 (locality of admissible triples, Proved).** In Theorem 1.3, every admissible triple has $\lvert\mathrm{supp}\,\mathcal G\rvert\le6$, or $\mathcal G$ contains a Bell block. In the second case the block meets $\langle -x,-y\rangle$ (two rank-2 subgroups of a rank-3 group), so **one of $-x,-y,xy$ (signed as in $\mathcal G$) is a Bell letter**; likewise for each of the three pairs.

## Entry 3 (2026-09-19): (b2) the $D_3$-extremal groups

Call $\mathcal G$ ($\mathrm{rk}=j$) **extremal** if $\Pi_{\mathcal G}T^{\otimes n}\ne0$ has stabilizer dimension $2j$. Call an extremal group a **block** if $j=1$ (a pair check), or $j\ge2$ and every support site has rank 2.

**Proposition 3.1 (structure, Proved from angle 01's proof of Theorem E).** For $j\le3$, $\mathcal G$ is extremal iff there are disjoint site sets $Q_1,\dots,Q_r$ with $\sum\lvert Q_i\rvert=2j$ and blocks $\mathcal B_i$ on $Q_i$ of ranks $j_i$, $\sum j_i=j$, with
$$\Pi_{\mathcal G}T^{\otimes n}=\Pi_{\mathcal B_1\times\cdots\times\mathcal B_r}T^{\otimes n}=s_{Q_1}\otimes\cdots\otimes s_{Q_r}\otimes T^{\otimes\mathrm{rest}} .$$
The block-size profiles for $j=3$ are $(2,2,2)$, $(4,2)$, $(6)$. The group $\mathcal G$ itself need not be a product: its elements may be "dressed" by elements of $\mathrm{Stab}(s_{Q_i})$.
*Proof.* Angle 01's induction. At a rank-1 site $b$: $K=\ker\rho_b$ is extremal of rank $j-1$ on a $(2j-2)$-set with projection $s'\otimes T$, and $g=P\otimes R$ with $P\in\pm\mathrm{Stab}(s')$ and $\pm R$ a pair check off the support of $K$. So $\Pi_{\mathcal G}T=s'\otimes\Pi_{\pm R}T$. Recurse on $K$. If there is no rank-1 site, $\mathcal G$ is a block. $\square$

Blocks known to me:
- size 2: the $D_1$-extremal pair checks $\pm ZZ,-XX,-YY,-XY,-YX$ (round 18 route 11 Cor 3.3; I rechecked $+ZZ$, $-ZZ$ and $-XX$ by hand);
- size 4: e.g. $\langle ZZZZ,-XXXX\rangle$, with $\Pi T^{\otimes4}\propto\ket{0000}-\ket{1111}$ (by hand: $\Pi_{ZZZZ}$ keeps even weights, amplitudes $1,i,-1$; $\Pi_{-XXXX}$ keeps the $\{0000,1111\}$ antisymmetric part and kills the symmetric weight-2 part).

The full list of size-4 and size-6 blocks is a finite check that I did not do (it would need computation). **Nothing below uses the list.** Only "support $=6$" is used.

## Entry 4 (2026-09-19): (c) the pair-locality lemma, for all three wall patterns

Setting: a wall identity ($\{6,6,6,6\}$, $\{4,5,6,6\}$ or $\{5,5,5,6\}$) with one saving-6 term $U=A_4$ ($s_4=6$, angle 10 Prop 3.2), and other labels $a,b,c$ with $s_a,s_b,s_c\ge4$. By angle 10 Lemma 4.1(2), $\dim(\bar S_i\cap\bar S_4)\le1$ for all $i$.

**Definition.** A pair $(x,y)\in S_a\times S_b$ is **very good** if $x,y$ commute, $\bar x,\bar y$ are independent, $\langle\bar x,\bar y\rangle\cap(\bar S_c+\bar S_4)=0$, and none of $-x,-y,xy$ is a Bell letter. Put $P=\mathrm{supp}\langle x,y\rangle$, $p=\lvert P\rvert$, $Z_c=C_{S_c}(x,y)$ (so $\dim Z_c\ge s_c-2\ge2$).

**Lemma 4.1 (pair locality, Proved).** For a very good pair, $p\le6$. If $p=6$, then $Z_c$ is supported in $P$, and $\langle\bar x,\bar y\rangle\oplus\bar Z_c$ is isotropic on $P$, so $\dim Z_c\le4$.

*Proof.* Let $Y=\bar Z_c\cap(\langle\bar x,\bar y\rangle+\bar S_4)$. Modulo $\bar S_4$, an element of $Y$ becomes some $x^ay^b$ lying in $\bar S_c+\bar S_4$, so $a=b=0$ by very-goodness. Hence $Y\subseteq\bar S_c\cap\bar S_4$ and $\dim Y\le1<\dim Z_c$. Every $z\in Z_c\setminus Y$ gives an admissible triple:
- $z\notin\langle\bar x,\bar y\rangle$, since $\langle\bar x,\bar y\rangle\cap\bar S_c=0$;
- an element $x^ay^bz^e\in\bar S_4$ forces $e=1$ and $z\in Y$, or $e=0$ and $a=b=0$.

By Theorem 1.3 and Corollary 2.3, $\langle -x,-y,-z\rangle$ has support $\le6$ or contains a Bell block. A Bell block would put a Bell letter in $\langle -x,-y\rangle$, which is excluded. So $P\cup\mathrm{supp}\,z$ has at most 6 sites. If $p=6$, every $z\in Z_c\setminus Y$ lives in $P$, and $Z_c\setminus Y$ generates $Z_c$ (it is the complement of a proper subgroup). Finally, $\bar Z_c\cap\langle\bar x,\bar y\rangle=0$, and isotropic subspaces on 6 qubits have dimension $\le6$. $\square$

**So all three wall patterns die as soon as some very good pair has $p\ge7$** (for any choice of the survivor among the saving-6 terms and any two of the remaining labels). This is the clean form of angle 10's heuristic "general position violates the principle". Examples of what it forbids:
- $x\in S_a$, $y\in S_b$ with **disjoint** supports, $\lvert x\rvert+\lvert y\rvert\ge7$, neither a weight-2 Bell letter, and $\langle\bar x,\bar y\rangle\cap(\bar S_c+\bar S_4)=0$;
- in $\{4,5,6,6\}$, with $U=U_2$ and $(a,b,c)=(A,B,U_1)$: every very good $(x,y)\in S_A\times S_B$ lives on $\le6$ sites.

This is also the first statement about the **slack** terms of $\{4,5,6,6\}$ and $\{5,5,5,6\}$ that goes beyond angle 01 4.3. Angle 01 showed that single projections of slack terms are non-local. Lemma 4.1 says that *commuting pairs* drawn from two slack terms are local.

**Corollary 4.2 ($p=6$ in $\{6,6,6,6\}$, Proved).** Now every label may be the survivor, so both $Z_c$ and $Z_4=C_{S_4}(x,y)$ have rank exactly 4 and live on $P$. Hence $\Pi_{\langle -x,-y\rangle}A_c=s_c\otimes\tau_c$ and $\Pi_{\langle -x,-y\rangle}A_4=s_4\otimes\tau_4$, with $s_c,s_4$ stabilizer states on $P$ (each is fixed by a rank-6 group on $P$). Now
$$\varphi_P\otimes T^{\otimes R}=\Pi_{\langle -x,-y\rangle}T^{\otimes n}=s_c\otimes\tau_c+s_4\otimes\tau_4 .$$
- $\varphi_P\ne0$, since a vanishing pair is a Bell block.
- If $s_c\parallel s_4$ or a term vanishes, then $\varphi_P$ is a stabilizer state. Then $\langle -x,-y\rangle$ is $D_2$-extremal, and Theorem E forces $p=4$. Contradiction.
- So $\tau_c,\tau_4\in\mathbb CT^{\otimes R}$ and **$\chi(\Pi_{\langle -x,-y\rangle}T^{\otimes6})=2$**, realised by two stabilizer states whose stabilizers both contain $\langle -x,-y\rangle$.

I could not refute this last configuration by hand. Singlet reduction only gives $\chi\ge2$ ($\Pi_{\mathcal K}T^{\otimes4}$ with $\mathrm{rk}\,\mathcal K=1$ can have $\chi=2$). Example: $\Pi_{Z_1Z_2Z_3}T^{\otimes3}=(1-i)\ket{000}+i\sum_{\lvert x\rvert\ \rm even}\ket x$ already has $\chi=2$.

## Entry 5 (2026-09-19): why this does not kill $\{6,6,6,6\}$ (adversarial check)

**5.1 The principle is a tautology on small cores (Proved).** Suppose, hypothetically, $T^{\otimes6}=\sum_{j\le4}\lambda_js_j$ with stabilizer states $s_j$ (a $\{6,6,6,6\}$ identity with core 6). Lift it to any $n$ by $\otimes T^{\otimes(n-6)}$. The groups $S_j=\mathrm{Stab}(s_j)\otimes I$ all live on the same 6-set. So:
- every triple and every pair has support $\le6$, and Lemma 4.1 is empty;
- for an admissible triple, $\Pi_{\mathcal G}T=\lambda_4\Pi_{\mathcal G}s_4\otimes T^{\otimes(n-6)}$ is $0$ or a stabilizer state, so (V)/(E) of Theorem 1.3 hold **automatically**.

This identity does not exist, but the only reason known is the computer value $\chi(T^{\otimes6})=6$. As far as I know, hand bounds give only $\chi(T^{\otimes6})\ge4$ (from $\chi(T^{\otimes7})\ge7$ and halving). So **any kill of $\{6,6,6,6\}$ through the degeneracy principle must bring in an independent argument that at least proves $\chi(T^{\otimes6})\ge5$.**

**5.2 The next cores are not automatic, but they are open or computer-only.**
- $n=7$ (four units). The principle now says something: every admissible triple misses a site or contains a Bell block, and no very good pair covers all 7 sites. But the configuration is excluded only by the computer theorem $\nu(T^{\otimes7})=6$ (round 13).
- $n=8$ (four Clifford images of $T^{\otimes2}$). Angle 01 5.2 notes this needs $\chi(T^{\otimes8})\le8$, which is **open**. Here the principle only says that admissible triples and very good pairs miss $\ge2$ of the 8 sites.

So a kill "at every $n$" contains a resolution of the $n=8$ core, which is open even with the computer results in hand. **Angle 10's 50% estimate was too optimistic.**

**5.3 What the principle does buy (Proved).** Together with angle 01, it turns the wall into a *clustering* statement. In every wall identity, for every saving-6 survivor:
- admissible triples have support $\le6$ or contain a Bell block (Cor 2.3);
- very good pairs from any two other labels have support $\le6$ (Lemma 4.1), including pairs from the **slack** terms of $\{4,5,6,6\}$ and $\{5,5,5,6\}$ (new; angle 01 had nothing for slack terms);
- at $p=6$ in $\{6,6,6,6\}$ the configuration collapses to $\chi(\Pi_{\langle-x,-y\rangle}T^{\otimes6})=2$ (Cor 4.2).

Magic that is spread out (very good pairs with support $\ge7$) is therefore impossible in all three patterns. What remains is magic clustered on overlapping 6-sets, and small cores are exactly that.

**5.4 $\{5,5,5,6\}$ and $\{4,5,6,6\}$.** Lemma 4.1 applies verbatim (only $s_4=6$ and $s_c\ge4$ are used). The same obstruction applies: $\{4,5,6,6\}$ at $n=7$ is route 02's open lookup (angle 01 5.3). There, every very good pair must miss a site, which slightly sharpens angle 01's "supports 5–7" to "supports 5–6 for very good pairs". Neither pattern is killed.

## Verdict

**$\{6,6,6,6\}$, $\{5,5,5,6\}$ and $\{4,5,6,6\}$ are not killed.** The degeneracy principle turns out to be a **locality** principle. It forbids spread-out magic in all three wall patterns, but it is blind to clustered magic. Clustered magic includes small cores, and those are settled only by the computer ($n=6,7$) or are open ($n=8$).

Proved (about 85%; this inherits $D_3=6$, Theorem E and the Fano good-pair lemma, all refereed CORRECT):
1. Theorem 1.3: the degeneracy principle, with exact admissibility hypotheses. In case (E), $\mathrm{Stab}(s_Q)=\mathcal G\times C_{S_4}(\mathcal G)$, and the centralizer is rank 3 and lives on $Q$.
2. Theorem 2.1: a rank-3 group killing $T^{\otimes n}$ either contains a Bell block, or has every site of rank 2 and support $\le6$. The second case is non-empty (Example 2.2, $\langle Z_1Z_2,Z_3Z_4,-X_1Y_2X_3Y_4\rangle$). Method: vanishing descends through good pairs, because the singlet reduction is an operator identity.
3. Proposition 3.1: $D_3$-extremal groups are exactly the "dressed" disjoint products of blocks of sizes $(2,2,2)$, $(4,2)$ or $(6)$. There are size-4 blocks beyond pairs, e.g. $\langle ZZZZ,-XXXX\rangle$. The full block list is not done; it needs computation.
4. Lemma 4.1 (pair locality, all three patterns): a very good commuting pair from any two non-survivor labels has support $\le6$, and at support 6 the third group's centralizer collapses onto that 6-set. This covers the slack terms.
5. Corollary 4.2: in $\{6,6,6,6\}$, a support-6 very good pair forces $\chi(\Pi_{\langle-x,-y\rangle}T^{\otimes6})=2$.

Negative (Proved): on a core-6 identity the principle is a tautology (5.1). So any kill through it must also prove $\chi(T^{\otimes6})\ge5$ by an independent argument, and a kill at every $n$ must settle the open $n=8$ core.

**Next step.** Combine pair locality with a *core bound*: show that clustered configurations have core $\le8$, improving angle 01's $\le42$. Then the wall reduces to three explicit finite checks at $n=6,7,8$, which is a computer task if the rule is lifted.

Confidence:
- the principle kills $\{6,6,6,6\}$ at every $n$ without extra input: under 10%;
- a wall pattern is realised: under 5% (unchanged).
