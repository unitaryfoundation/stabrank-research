# Route 06 (round 19): catalysed heterogeneous recursions

Started 2026-09-19. Pure math, no computation.

Object (round 18 route 14): a catalyst $R$ on $r$ qubits and stabilizer maps $F_j$ with
$$T^{\otimes n}\otimes R=\sum_{j=1}^kF_j\big(T^{\otimes m_j}\otimes R\big),\qquad d_j=n-m_j. \tag{C}$$
$f_R(m)=\chi(T^{\otimes m}\otimes R)$.

## Plan

1. Settle the "same exponent" question: what exactly is (trivially) true, and what is the contentful version (pattern survival).
2. Replace rank by **stabilizer nullity** in the descent machinery: nullity is additive and monotone under one-term stabilizer maps, and it does not care about the catalyst's rank. Get a catalysed descent lemma and catalyst-robust kills.
3. Pin down exactly which escape remains (checks on the catalyst alone) and what it forces.
4. Characterise catalysts by an exchange rate with $T$; show "$\Delta(R)=0$ catalysts are shifts".
5. Try concrete catalysts ($\mathrm{cat}_a$, CCZ, code states) against the surviving escape.
6. Verdict.

## Entry 1 (2026-09-19): what "same exponent" means, and the transfer theorem

Write $\mu^*=\lim\chi(T^{\otimes n})^{1/n}$ (Fekete). Rates below are $\lambda$ with $\sum_j\lambda^{-d_j}=1$.

**Proposition 1.1 (the exponent statement is trivial, Proved).** The infimum of rates of catalysed identities (C), over all $R$, equals the infimum over plain heterogeneous identities, and both equal $\mu^*$.
*Proof.* Every catalysed rate is $\ge\mu^*$ (route 14 Prop 2.2: $\chi(N)\le f_R(N)=O(\lambda^N)$). Plain identities include $T^{\otimes n}=\sum_{i\le\chi(n)}c_is_i$, pattern $\{n^{\chi(n)}\}$, rate $\chi(n)^{1/n}\to\mu^*$. $\square$

So "catalysts can be amortised away" is true at the level of exponents for free. The contentful question is **pattern-level**: which small-saving patterns (Fibonacci $\{2,4\}$, $\{3,3\}$, $\{1,d\}$, ...) killed for plain identities can come back with a catalyst. The next result says precisely how a catalysed identity turns into a plain one.

**Definition.** For a state $R$: $c(R)=\max\{c:\ T^{\otimes(k+c)}=G(T^{\otimes k}\otimes R)$ for some $k$ and some stabilizer map $G\}$ (the *yield*; $c\ge0$ by a computational bra). A *$T$-profile* of $R$ is a decomposition $R=\sum_{i=1}^\rho H_i(T^{\otimes c'_i})$ with stabilizer maps $H_i$ (always exists with $\rho=\chi(R)$, $c'_i=0$). $c'(R)=\min\{c':R=H(T^{\otimes c'})\}$ ($\infty$ if none), and the *exchange gap* $\Delta(R)=c'(R)-c(R)$.

**Theorem 1.2 (transfer, Proved).** If (C) holds with savings $d_j$, $R$ has yield $c$ (at $k$) and a $T$-profile $\{c'_i\}_{i\le\rho}$, then
$$T^{\otimes(n+k+c)}=\sum_{j}\sum_{i}\mathcal H_{ji}\big(T^{\otimes(k+m_j+c'_i)}\big),$$
a plain heterogeneous identity with savings $d_j+c-c'_i$. Iterating (C) $s$ times first gives savings $\lvert w\rvert+c-c'_i$ over the stopping words $w$ of the recursion tree (all $\lvert w\rvert\ge s$).
*Proof.* Tensor (C) with $T^{\otimes k}$, apply $G$ to the $T^{\otimes k}\otimes R$ register on the left (giving $T^{\otimes(n+k+c)}$) and termwise on the right; substitute the profile of $R$ in each input. Compositions of stabilizer maps are stabilizer maps. $\square$

**Corollary 1.3 (quantitative amortisation, Proved).** At the catalysed rate $\lambda$ the transferred pattern has weight $\sum_{j,i}\lambda^{-(d_j+c-c'_i)}=\lambda^{-c}\sum_i\lambda^{c'_i}$; with the trivial profile this is $\chi(R)\lambda^{-c}$. The $s$-fold version has the same weight but all savings $\ge s$, so its rate is $\le\lambda\,(\chi(R)\lambda^{-c})^{1/s}\to\lambda$.
Two regimes:
- if $\lambda\ge q(R):=\chi(R)^{1/c(R)}$, one level of transfer already gives a plain pattern at rate $\le\lambda$;
- if $q(R)<3^{1/4}$, then $R$ **alone** beats QPG ($\chi(k+c)\le\chi(R)\chi(k)$). So a catalyst matters only when $\lambda<3^{1/4}\le q(R)$, and then it must be amortised. ($q(\mathrm{cat}_6)=3^{1/4}$ exactly: QPG.)

**Theorem 1.4 ($T$-powers are the only lossless catalysts, Proved).** $c(R)\le\nu(R)\le c'(R)$ for the stabilizer nullity $\nu$, and $\Delta(R)=0$ iff $R$ is Clifford-equivalent to $T^{\otimes c}\otimes\ket{0\cdots0}$. For such $R$ the transfer has savings exactly $d_j$: catalysis by $R$ is a shift of the plain recursion. For single-term $R$ with gap $\Delta$ the transferred pattern is $\{d_j-\Delta\}$.
*Proof.* Nullity facts are Lemma 2.1 below. $\nu(T^{\otimes(k+c)})=k+c\le k+\nu(R)$ gives $c\le\nu$. $R=H(T^{\otimes c'})$ gives $\nu(R)\le c'$. If $\Delta=0$ then $\nu(R)=c'$. Write $H(v)=C_{\rm out}((\bra{0^p}C_{\rm in}v)\otimes\ket{0^a})$. The postselected vector lives on $c'-p$ qubits, so its nullity is $\le c'-p$, forcing $p=0$ and $R=C_{\rm out}(C_{\rm in}T^{\otimes c'}\otimes\ket{0^a})$. The converse is clear. $\square$

## Entry 2 (2026-09-19): nullity descent. The only escape is a check on the catalyst alone

Stabilizer nullity: $\nu(v)=N-\dim\mathrm{Stab}(v)$ for $v\ne0$ on $N$ qubits, where $\mathrm{Stab}(v)$ is the group of signed Paulis with $Pv=v$ (it never contains $-I$, so it is an elementary abelian 2-group).

**Lemma 2.1 (Proved).**
1. $\nu(u\otimes v)=\nu(u)+\nu(v)$.
2. If $F$ is a stabilizer map and $F(v)\ne0$, then $\nu(F(v))\le\nu(v)$.
3. $\nu(T^{\otimes n})=n$. More generally, $\nu(T^{\otimes n}\otimes R)=n+\nu(R)$.

*Proof.* (1) If $(P\otimes Q)(u\otimes v)=u\otimes v$ with Hermitian $P,Q$, then $Pu=\epsilon u$ and $Qv=\epsilon v$ with $\epsilon=\pm1$, so $P\otimes Q=(\epsilon P)\otimes(\epsilon Q)\in\mathrm{Stab}(u)\times\mathrm{Stab}(v)$. The reverse inclusion is clear.
(2) Cliffords preserve $\nu$, and appending $\ket0$ adds one qubit and one stabilizer. For a postselection $w=\bra0_1v\ne0$: the elements of $\mathrm{Stab}(v)$ commuting with $Z_1$ form a subgroup of index $\le2$. Each such element is $P_1\otimes P'$ with $P_1\in\{I,Z\}$, and $\bra0P_1=\bra0$, so $P'w=w$. The map $P\mapsto P'$ has kernel $\subseteq\{I,Z_1\}$. If $Z_1\notin\mathrm{Stab}(v)$, the kernel is trivial and the index is $\le2$. If $Z_1\in\mathrm{Stab}(v)$, the index is $1$ and the kernel has order 2. Either way $\lvert\mathrm{Stab}(w)\rvert\ge\lvert\mathrm{Stab}(v)\rvert/2$, so $\nu(w)\le\nu(v)$. ($-Z_1\in\mathrm{Stab}(v)$ would give $w=0$.)
(3) $\langle T\rvert P\lvert T\rangle\ne\pm\lVert T\rVert^2$ for $P\in\{X,Y,Z\}$, so $\nu(T)=1$. Then use (1). $\square$

Consequently, in (C) the term $A_j=F_j(T^{\otimes m_j}\otimes R)$ has $\dim\mathrm{Stab}(A_j)\ge(n+r)-(m_j+\nu(R))\ge d_j$. Unlike $\chi$, nullity ignores how expensive $R$ is. This is what makes it catalyst-robust.

**Lemma 2.2 (padding gadget, Proved).** Let $\sigma Q=\sigma Q_T\otimes Q_R$ with $Q_T\ne I$, and pad with one extra $T$ at site $k$. For $j\in\mathrm{supp}\,Q_T$ and $\langle\beta\rvert=\bra{01}-\bra{10}$ on $(j,k)$:
$$\langle\beta\rvert_{jk}\,\Pi_{-\sigma Q}\big(T^{\otimes n}\otimes R\otimes T\big)=c\,Q'\big(T^{\otimes(n-1)}\otimes R\big),\qquad c\ne0,$$
where $Q'$ is $Q$ with site $j$ removed, which is a Pauli and hence a Clifford.
*Proof.* $\langle\beta\vert T\otimes T\rangle=\omega-\omega=0$ kills the identity half of $\Pi_{-\sigma Q}=\tfrac12(I-\sigma Q)$. For the other half, $\langle\beta\rvert(PT\otimes T)$ is $2\omega$ for $P=Z$, $\omega^2-1=i-1$ for $P=X$, and nonzero for $P=Y$ as well (local $K$). This is route 14's Lemma 2.4(2b) applied at site pair $(j,\text{pad})$. $\square$
Padding removes the $Z^{\otimes n}$ exception, since $Z^{\otimes n}\otimes I_k$ has partial weight. (For plain identities this is the known cat-gluing step of route 03; here one gadget covers every $Q_T\ne I$.)

**Theorem 2.3 (catalysed descent, Proved).** In (C), if term $A_1$ is fixed by some $\sigma Q$ with $Q_T\ne I$, then
$$T^{\otimes(n-1)}\otimes R=\sum_{j\ge2}G_j\big(T^{\otimes(m_j+1)}\otimes R\big),$$
a catalysed identity with the same $R$ and savings $d_j-2$. Some terms may vanish.
*Proof.* Tensor (C) with $T$, apply $\Pi_{-\sigma Q}$ (which kills $A_1\otimes T$), then apply Lemma 2.2 and undo $cQ'$. $\square$

**Theorem 2.4 (one-term kill, Proved).** $T^{\otimes n'}\otimes R=G(T^{\otimes m}\otimes R)$ with $m<n'$ is impossible, by Lemma 2.1(2)–(3).

**Corollary 2.5 (catalysed descent criterion, Proved).** Suppose the sorted savings satisfy $d_{(t)}\ge2t$ for $t<k$ and $d_{(k)}\ge2k-1$ (route 05's criterion). Suppose also that at each deletion step $t$ the term being deleted has a check with $T$-part $\ne I$. Then the pattern is impossible with catalyst $R$. The second condition holds automatically if $d_{(t)}-2(t-1)>\kappa_t$, where $\kappa_t$ is the dimension of that term's *catalyst-only* stabilizer subgroup. Since $\kappa_t\le r$, it holds if $d_{(t)}-2(t-1)>r$.

So the **complete** catalyst escape is: a small-saving term all of whose Pauli checks act on $R$ alone. Route 14 thought $Z^{\otimes n}$-type checks were a second escape; padding removes them.

**Proposition 2.6 (what the escape forces, Proved).** WLOG $R$ is Pauli-free (route 14 Lemma 2.3). Let $A_1$ have catalyst-only stabilizer group $K_1=I_T\otimes K$ with $\dim K=g\ge1$, and put $R_\chi=\Pi_{K,\chi}R$ for characters $\chi$ of $K$. Then:
1. $R_\chi\ne0$ for some $\chi\ne1$, because $R$ is not fixed by all of $K$.
2. For every $\chi\ne1$: $T^{\otimes n}\otimes R_\chi=\sum_{j\ge2}\Pi_\chi A_j$.
3. In a two-term identity, $T^{\otimes n}\otimes R_\chi=\Pi_\chi F_2(T^{\otimes m_2}\otimes R)$, so $\nu(R_\chi)\le r-d_2$ and hence $r\ge d_2$.

*Proof.* $\Pi_\chi$ kills $A_1$ and commutes with $T^{\otimes n}\otimes\cdot$. Part 3 is Lemma 2.1. $\square$

**Corollary 2.7 (two-term catalysed patterns, Proved).** Let $d_1\le d_2$ with $d_2\ge3$.
- **Structure.** Deleting term 1 by Theorem 2.3 would leave a one-term identity with saving $d_2-2\ge1$, which Theorem 2.4 forbids. So every check of $A_1$ acts on the catalyst alone. It has $\ge d_1$ independent such checks, and the Pauli-free catalyst has $r\ge\max(d_1,d_2)$ qubits.
- **Catalysed Fibonacci $\{2,4\}$.** $A_1$ is fixed only by a group of dimension $\ge2$ on $R$. At least one nontrivial sector $R_\chi$ satisfies $T^{\otimes n}\otimes R_\chi=G_\chi(T^{\otimes(n-4)}\otimes R)$, and so has $\ge4$ independent stabilizers. The reduced catalyst has $r\ge4$ qubits.
- **Transfer kill.** If $R=H(T^{\otimes c'})$ is single-term with gap $\Delta$, Theorem 1.4 gives a plain two-term identity $\{d_1-\Delta,d_2-\Delta\}$. Route 11 Cor 3.5 (plain two-term: if both savings are $\ge1$ then both are $\le2$) then forces $\Delta\ge\min(d_1,d_2-2)$. **So a catalysed Fibonacci needs $\Delta(R)\ge2$**, and $\{1,d\}$ needs $\Delta\ge1$.

These sharpen route 14's Cor 2.7/2.8. That result needed "infinitely many levels" and only one check on $R$. Here one level suffices, *every* check of the greedy term is on $R$, and there is an explicit lower bound on the catalyst size. What is still missing is an argument that uses the rank of the catalyst-only term, not just its nullity (see Entry 3).

## Entry 3 (2026-09-19): concrete catalysts (cats, CCZ), splitting catalysts, errata to route 14

**Lemma 3.1 ($\mathrm{Stab}(\mathrm{cat}_a)=\langle Z^{\otimes a}\rangle$ for $a\ge3$, Proved).** Suppose a signed $X^uZ^v$ fixes $\mathrm{cat}_a$. Preserving the even-weight support needs $\lvert u\rvert$ even. For $u\ne0$, the amplitude ratio is $i^{(\lvert x+u\rvert-\lvert x\rvert)/2}=i^{\lvert u\rvert/2-\lvert x\wedge u\rvert}$. As $x$ runs over even-weight words, $\lvert x\wedge u\rvert$ takes at least three consecutive values, since $a\ge3$ and $\lvert u\rvert\ge2$ leave room. That gives three distinct powers of $i$, which cannot equal $c(-1)^{v\cdot x}$. So $u=0$, and then $(-1)^{v\cdot x}$ must be constant on even words, i.e. $v\in\{0,1^a\}$. $\square$
Hence $\nu(\mathrm{cat}_a)=a-1$.

**Proposition 3.2 (exchange data of cats, Proved).**
- $c'(\mathrm{cat}_a)=a$ whenever $c_a<\chi(a-1)$, i.e. for $a=4,5,6$. The bound $\le a$ comes from $\mathrm{cat}_a=2\Pi_{+Z^{\otimes a}}T^{\otimes a}$. Equality $c'=a-1=\nu$ would force Clifford equivalence with $T^{\otimes(a-1)}$ by the proof of Theorem 1.4, contradicting the ranks.
- $c(\mathrm{cat}_a)\ge a-2$ by gluing $\bra{\mathrm{cat}_2}(T\otimes\mathrm{cat}_a)=T^{\otimes(a-1)}$, and $c\le a-1$ by nullity.
- For $\mathrm{cat}_6$: yield $5$ at padding $k$ gives $\chi(k'+5)\le3\chi(k')$ for all $k'\ge k$. For $k\le2$ this is false ($\chi(7)\ge7>6$). For large $k$ it would give $\alpha\le\log_23/5\approx0.317$. So **$c(\mathrm{cat}_6)=4$ unless $\mathrm{cat}_6$ is a much better resource than QPG uses it for**, and $\Delta(\mathrm{cat}_6)=2$ in that case.
- Likewise $c(\mathrm{cat}_4)=2$ at $k\le2$ ($\chi(5)=6>4$).

**Observation 3.3 (route 14's Cor 2.8 is not an obstruction).** Route 14 showed that a catalysed Fibonacci forces $T^{\otimes M}=G(T^{\otimes(M-4)}\otimes R)$, "R secretly worth $T^{\otimes4}$", and read this as a strong requirement. But $R=\mathrm{cat}_6$ satisfies it by one gluing (consume one $T$, output five), with $\chi(\mathrm{cat}_6)=3<\chi(T^{\otimes4})=4$. That is **exactly QPG's resource**. The genuine obstructions are the ones in Entry 2: all checks of the greedy term on $R$, $r\ge4$, $\Delta(R)\ge2$. $\mathrm{cat}_6$ passes all three (reduced $r=5$, $\Delta=2$), so it is the natural test catalyst.

**Erratum to route 14, Entry 4.** Route 14 argued that for cat or code-state catalysts, "a check on $R$ alone must be a Pauli stabilizer of the gadget state, of which there are none". That is wrong: the check must fix the *term* $A_1=F_1(T^{\otimes(n-2)}\otimes R)$, not $R$. $F_1$ may discard and re-prepare the catalyst register. Its conclusion ("no construction") stands, but the cat case was not excluded by it.

**Attempt 3.4 (the obvious $\mathrm{cat}_6$ Fibonacci, killed by nullity).** Use the QPG split $\mathrm{cat}_6=s_1+s_2+s_3$ with $s_3=2(\ket{0^6}-i\ket{1^6})$ and $v:=s_1+s_2=\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6$. Then
$$T^{\otimes n}\otimes\mathrm{cat}_6=T^{\otimes n}\otimes v+T^{\otimes n}\otimes s_3 .$$
The second term is an image of $T^{\otimes(n-4)}\otimes\mathrm{cat}_6$ (glue, then append $s_3$), so it has saving 4. The first would have saving 2 if $v$ were an image of $T^{\otimes2}$. Check $v$: its amplitudes on even $x$ are $-1$ for $\lvert x\rvert\equiv0$ and $i$ for $\lvert x\rvert\equiv2\pmod 4$ (from $a+b=-1$, $a-b=i$). The proof of Lemma 3.1 goes through verbatim: fixing $v$ needs $u=0$, since the ratio pattern would need three values. So $\mathrm{Stab}(v)=\langle Z^{\otimes6}\rangle$ and $\nu(v)=5>2$. **Dead.** Also $v$ is not stabilizer: $\lvert x\rvert/2\bmod2$ is not linear on the even-weight code ($110000$, $101000$, sum $011000$).

**Proposition 3.5 (splitting catalysts are plain, Proved).** Call (C) *split* if every term is a product $T^{\otimes n}\otimes v_j$ with $R=\sum_jv_j$. Then:
- $d_j\le\nu(R)-\nu(v_j)$ by nullity;
- if $v_j=H_j(T^{\otimes c'_j})$, the best saving is $d_j=c(R)-c'_j$;
- Theorem 1.2 turns a split identity into the plain recursion $T^{\otimes(k+c)}=\sum_jG(T^{\otimes k}\otimes H_j(T^{\otimes c'_j}))$, i.e. just a $T$-profile of $R$.

QPG is the split identity for $\mathrm{cat}_6$, pattern $\{4,4,4\}$. **So a genuinely new catalysed identity must have non-product terms that entangle the $T$-register with the catalyst, and (Entry 2) its greedy terms must still be fixed only by catalyst checks.** Those two requirements pull in opposite directions: catalyst-only checks make $A_1\in(\mathbb C^2)^{\otimes n}\otimes V_{K,1}$, but the $T$-side then carries no Pauli constraint at all.

**CCZ (Heuristic/Proved mix).** $\chi(\mathrm{CCZ})=2$, $\nu=3$, and $\mathrm{CCZ}\otimes T\to T^{\otimes3}$ in one postselected branch (Gidney–Fowler catalysis), so $c\ge2$. A yield of $c=3$ would give $\chi(k+3)\le2\chi(k)$, i.e. $\alpha\le1/3$. So as with $\mathrm{cat}_6$, "yield $=\nu$" for a cheap state is itself the breakthrough. Presumably $c=2$ and $\Delta\ge1$ (since $c'\ge\nu=3$). With $q(\mathrm{CCZ})=\sqrt2>3^{1/4}$ it is a worse resource than $\mathrm{cat}_6$. It passes the Fibonacci tests only if $\Delta\ge2$, i.e. $c'(\mathrm{CCZ})\ge4$. I did not decide whether $c'(\mathrm{CCZ})=3$: is CCZ a one-term image of $T^{\otimes3}$? Nullity allows it only as a Clifford image, and $\chi(\mathrm{CCZ})=2<\chi(3)=3$ rules that out. So $c'\ge4$, and CCZ is **not** excluded either (Proved by the argument of Theorem 1.4).

(Addendum: Jones' 4-$T$ postselected CCZ circuit gives $c'(\mathrm{CCZ})\le4$. This is cited, not re-checked. So $c'=4$ and $\Delta(\mathrm{CCZ})=4-c\ge1$, with equality only if $c=3$, the breakthrough case.)

## Entry 4 (2026-09-19): a sanity template, and what is left

**Template 4.1 (a catalyst that "encodes" a plain identity, Proved).** Take $R=T^{\otimes(d-1)}\otimes\ket0+s\otimes\ket1$ and $P=Z$ on the last qubit. Then
$$T^{\otimes n}\otimes R=\underbrace{T^{\otimes(n+d-1)}\otimes\ket0}_{A_1}+\underbrace{T^{\otimes n}\otimes s\otimes\ket1}_{A_2}.$$
- $A_1$ has a catalyst-only check and is an image of $T^{\otimes(n-1)}\otimes R$ (bra $\bra0$ on the flag).
- $A_2$ is an image of $T^{\otimes(n-d)}\otimes R$ only if $T^{\otimes d}=G(R)$, i.e. only if $T^{\otimes d}=G'(T^{\otimes(d-1)})+(\text{stabilizer})$.

That last condition is itself the plain pattern $\{1,d\}$, dead for $d\ge3$ (route 11). This is the typical way the escape of Entry 2 gets used: the catalyst-only check makes a term a product on the $R$ side, and then the sector identities of Prop 2.6 **are** plain identities in disguise. I could not turn this into a theorem for non-product $A_1$.

**The one clean open question.** Is there a Pauli-free $R$, $r\ge4$, with
$$T^{\otimes n}\otimes R=F_1(T^{\otimes(n-2)}\otimes R)+F_2(T^{\otimes(n-4)}\otimes R),$$
where $F_1(\cdot)$ is fixed by a $\ge2$-dimensional group acting on $R$ only, and each nonzero sector satisfies $T^{\otimes n}\otimes R_\chi=\Pi_\chi F_2(\cdots)$ with $\ge4$ stabilizers? $\mathrm{cat}_6$ (reduced to 5 qubits) passes every test proved here. By Theorem 1.2 such an identity would transfer to a plain winning pattern (for $\mathrm{cat}_6$ with its trivial profile: $\{6^3,8^3\}$, $\alpha\approx0.378$). So it is **not** a way around the plain problem, only a different place to look for a winner.

## Verdict

- **(a) Exponent (Proved, trivial):** the catalysed and plain classes have the same infimal rate $\mu^*$ (Prop 1.1).
  - **Transfer theorem (Proved):** every catalysed identity turns into an explicit plain identity with savings $d_j+c(R)-c'_i$, and $s$-fold iteration amortises the catalyst, with rate $\le\lambda(\chi(R)\lambda^{-c})^{1/s}$.
  - **Characterisation (Proved):** $c(R)\le\nu(R)\le c'(R)$, and the exchange gap $\Delta(R)=0$ iff $R\cong T^{\otimes c}\otimes$ stabilizer. So $T$-powers are the only lossless catalysts, and every other catalyst loses $\Delta\ge1$ per term on transfer.
- **Nullity descent (Proved, new):**
  - nullity is additive and monotone, so any term with a check whose $T$-part is $\ne I$ can be deleted (padding removes the $Z^{\otimes n}$ exception);
  - one-term catalysed identities are impossible;
  - route 05's descent criterion holds with any catalyst whenever the deleted terms' savings exceed their catalyst-only checks.
  - **The only escape is a greedy term all of whose checks sit on the catalyst.**
  - For two-term patterns with $d_2\ge3$: $r\ge d_2$ and $\Delta(R)\ge\min(d_1,d_2-2)$. A catalysed Fibonacci needs $r\ge4$ and $\Delta\ge2$.
- **(b) Concrete catalysts:**
  - $\mathrm{cat}_6$ meets route 14's "worth $T^{\otimes4}$" condition by plain gluing, so that condition is no obstruction.
  - The obvious QPG-split Fibonacci dies by nullity: $\nu(s_1+s_2)=5$.
  - Split catalysts are plain (Prop 3.5).
  - Route 14's cat-state exclusion is erroneous (the reasoning, not the conclusion).
  - No winner found.
- **Confidence.** 90% in the Proved items (the nullity lemma is standard, and padding is route 14's Lemma 2.4 plus route 20's Lemma R). Chance that catalysed identities give anything beyond the plain problem: ~0% in exponent (Prop 1.1, Thm 1.2); as a search space, <3%.
- **Small computation that would settle the lead:** for $R=\mathrm{cat}_6$ (or reduced $r=4,5$), $n\le7$: search for a non-product $A_1$, fixed by a 2-dimensional group on $R$ only, that is an image of $T^{\otimes(n-2)}\otimes R$ and whose complement is an image of $T^{\otimes(n-4)}\otimes R$.
