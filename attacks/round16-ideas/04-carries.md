# Route 04: digit / carry arithmetic for $\lvert x\rvert\bmod 8$ over blocks (2026-09-19)

## Plan

1. Verify the carry formula for adding two block weights mod 8 (bit 2 of $u_1+u_2$).
2. Write $\omega^{\lvert x\rvert}=\prod_j\omega^{u_j}\cdot(-1)^{\mathrm{carry}}$ and study decompositions of $(-1)^{\mathrm{carry}}$ into terms which, multiplied by block-local pieces, are stabilizer.
3. Re-express QPG's cat gluing in carry language.
4. Set up the recursion for $\chi(T^{\otimes n})$ from carry-based schemes, compute its rate by hand.
5. Either beat $0.3963$ or prove a barrier for carry-based schemes.

## Progress log

### 2026-09-19, step 1: the carry formula (Proved)

Digits $u=u_0+2u_1+4u_2$, $v=v_0+2v_1+4v_2$. Full adder: carry into bit 1 is $c_1=u_0v_0$; carry into bit 2 is $c_2=\mathrm{maj}(u_1,v_1,c_1)=u_1v_1+c_1(u_1+v_1)\bmod 2$. Hence
$$
(u+v)_2=u_2+v_2+u_1v_1+u_0v_0(u_1+v_1)\pmod 2 ,
$$
as stated in the prompt. Cross-check with Lucas ($e_1=u_0$, $e_2\equiv u_1$, $e_3=\binom u3\equiv u_0u_1$, $e_4\equiv u_2$ mod 2) and $e_4(y,z)=\sum_{k}e_k(y)e_{4-k}(z)$: $u_2+v_2+u_0u_1v_0+u_0v_0v_1+u_1v_1$. Same. For $t$ blocks,
$$
w_2=\sum_j (u_j)_2+\sum_{j<k}b_jb_k+\sum_{j\ne k}a_jb_ja_k+\sum_{j}\ \sum_{\{k<l\}\not\ni j}b_ja_ka_l+e_4(a),
$$
with $a_j=(u_j)_0$ (linear in $x$), $b_j=(u_j)_1$ (quadratic in $x$).

Key observation for everything below: of the block digits only $a_j$ is a *linear* function of $x$. Pulling a stabilizer function back along an affine map $\mathbb F_2^n\to\mathbb F_2^t$ gives a stabilizer function (true: $i^{\ell}(-1)^q$ with $\mathbb Z_4$-lifted $\ell$ pulls back to the same form, since $i^{y_1\oplus\cdots\oplus y_r}=i^{\sum y}(-1)^{e_2(y)}$). Pulling back along the quadratic digits $b_j$ does not: e.g. $(-1)^{b_1b_2}$ is quartic.

### 2026-09-19, step 2: QPG is the "round to even" carry scheme (Proved)

**Identity.** For an integer $u$ with parity $a=u\bmod2$: $2\lceil u/2\rceil=u+a$, so
$$
\omega^{u}=i^{\lceil u/2\rceil}\,\bar\omega^{a}.
$$
Apply to each block $j$ (size $b_j$, weight $u_j$, parity $a_j$):
$$
\omega^{\lvert x\rvert}=\prod_j i^{\lceil u_j/2\rceil}\cdot\bar\omega^{\lvert a\rvert},\qquad a=(a_1,\dots,a_t)=L x .
$$
The rounding error of every block is a $\bar T$-phase on the block parity, a linear digit, so all the rounding errors together form $\overline{T^{\otimes t}}$ pulled back along the linear surjection $L$.

**Proposition 2.1 (Proved).** $\chi(T^{\otimes(b_1+\dots+b_t)})\le\chi(T^{\otimes t})\prod_j\chi(\mathrm{cat}_{b_j+1})$.

*Proof.* $\sum_{y\in\mathbb F_2^{b}}i^{\lceil\lvert y\rvert/2\rceil}\ket y$ is $\mathrm{cat}_{b+1}$ with its last qubit (which equals the parity of $y$ on the support) removed by CNOTs, so it has rank $\chi(\mathrm{cat}_{b+1})$. Expand each block factor and $\bar\omega^{\lvert a\rvert}=\sum_kc_k\phi_k(a)$ ($\chi(\bar T^{\otimes t})=\chi(T^{\otimes t})$ by complex conjugation). Each $\phi_k(Lx)$ is stabilizer (affine pullback) and a pointwise product of stabilizer amplitude functions is stabilizer or zero (support intersection affine, phases add). $\square$

With all $b_j=b$: rate $r$ satisfies $r=(\log_2\chi(\mathrm{cat}_{b+1})+r)/b$, i.e. $r=\log_2\chi(\mathrm{cat}_{b+1})/(b-1)$, the QPG node rate $\log_2\chi(\mathrm{cat}_m)/(m-2)$ at $m=b+1$. At $b=5$: $\chi(T^{\otimes5t})\le3^t\chi(T^{\otimes t})$, rate $\log_23/4$. Checks: $t=2$ gives $\chi(T^{\otimes10})\le18$ (known value).

**Reading.** QPG's cat gluing is exactly: *round every block weight up to even; the carry of the bit-0 digit is a T-phase of the block parities; recurse on the parities.* The cat phase $i^{\lceil u/2\rceil}$ lives in $\mu_4$ and on $\le5$ free qubits is in the symmetric window, which is why $\mathrm{cat}_6$ is cheap.

### 2026-09-19, step 3: all linear-digit carry schemes are QPG code states (Proved)

General linear-digit scheme on one block of $b$ qubits: pick $k$ linear digits $\ell_1\cdot x,\dots,\ell_k\cdot x$ and write $\omega^{\lvert x\rvert}=g(x)\,h(\ell_1\cdot x,\dots,\ell_k\cdot x)$. For the recursion to close on the same target, $h$ must be (up to a stabilizer phase absorbed into $g$) $\bar\omega^{\lvert a\rvert}$ on $k$ digits. Then
$$
g(x)=\omega^{\lvert x\rvert+\sum_{i\le k}(\ell_i\cdot x\bmod2)} ,
$$
which is precisely the gadget form of a QPG code state on $m=b+k$ qubits ($T^{\otimes b}$ plus $k$ parity gadgets), and the recursion $r=(\log_2\chi(g)+kr)/b$ gives $r=\log_2\chi(\hat L)/(b-k)=\log_2\chi(\hat L)/(m-2k)$: **QPG Theorem 4 exactly.** So carry schemes whose digits sent upstairs are linear contain nothing new; the $k=1$ case with $\ell=$ all-ones is cat. Any new mechanism must send a *nonlinear* digit ($b_j=(u_j)_1$) upstairs, and then the top-level function can no longer be pulled back as a stabilizer function; the only way to carry it is in an explicit register (a bond of a tensor network). That is step 4.

### 2026-09-19, step 4: carrying the weight mod $2^k$ in a register reduces to the parity bond

Chain (matrix-product) form of a carry scheme: split $x$ into blocks of $d$ qubits, and let the bond between consecutive blocks carry the running weight $s\in\mathbb Z_4$ in two qubits (binary $s=s_0+2s_1$; every bijection $\mathbb Z_4\to\mathbb F_2^2$ is affine, since $\lvert\mathrm{AGL}(2,2)\rvert=24=4!$, so the encoding is irrelevant up to Clifford). The carry into bit 2 is paid by a sign on the node:
$$
N_d(x;s,t)=[\,t\equiv s+\lvert x\rvert \ (\mathrm{mod}\ 4)\,]\;(-1)^{\lfloor (s+\lvert x\rvert)/4\rfloor}=\bigl(Q^{\lvert x\rvert}\bigr)_{ts},
$$
where $Q$ is the negacyclic shift $Qe_s=e_{s+1}$ ($s<3$), $Qe_3=-e_0$. *Check:* $Q^we_s=(-1)^{\lfloor (s+w)/4\rfloor}e_{(s+w)\bmod4}$, the floors telescope along the chain, and capping the last bond with $\sum_t\omega^t\bra t$ (starting from $s=0$) gives $\omega^{S\bmod 4}(-1)^{\lfloor S/4\rfloor}=\omega^S$. Rate of the chain: $\log_2\chi(N_d)/d$. The parity analogue is $Q_2$ ($e_0\to e_1$, $e_1\to ie_0$, eigenvalues $\pm\omega$), node $[q\equiv p+w]\,i^{\lfloor(p+w)/2\rfloor}=[q\equiv p+w]\,\omega^{p+w-q}$, which differs from $\mathrm{cat}_{d+2}$ ($\omega^{w+p+q}$) by $i^{q}$, a Clifford. So the $k=1$ chain is QPG.

**Proposition 4.1 (Proved).** $N_d$ is Clifford-equivalent to $\mathcal C_d\otimes\ket{00}_{\sigma\sigma'}+\overline{\mathcal C_d}\otimes\ket{11}_{\sigma\sigma'}$ with $\mathcal C_d\cong\mathrm{cat}_{d+2}$ (bonds $p,q$), where $\sigma,\sigma'$ are one qubit of the in- and out-bond. Hence $\chi(\mathrm{cat}_{d+2})\le\chi(N_d)\le2\chi(\mathrm{cat}_{d+2})$, and the chain restricted to the sector $\sigma=0$ fixed at the start (the cap lives there) *is* the QPG cat chain.

*Proof.* $Q^2e_{s_0,0}=e_{s_0,1}$, $Q^2e_{s_0,1}=-e_{s_0,0}$, so $Q^2=I\otimes(-iY)$ acting on $s_1$ only. Put $g^{(c)}_{s_0}=e_{s_0,0}+c\,e_{s_0,1}$, $c=\pm i$ (a Clifford change of basis on $s_1$: columns $\ket0\pm i\ket1$). Then $Qg^{(c)}_0=e_{1,0}+ce_{1,1}=g^{(c)}_1$ and $Qg^{(c)}_1=e_{0,1}-ce_{0,0}=-c\,(e_{0,0}+c\,e_{0,1})=-c\,g^{(c)}_0$ (using $-1/c=c$). For $c=-i$ this is exactly $Q_2$; for $c=i$ it is $\overline{Q_2}$. $Q$ preserves each block, so $Q^w=Q_2^w\oplus\overline{Q_2}^{\,w}$ in the new basis. $\square$

**Why (Galois reading).** Over $\mathbb Q(i)$ (the field of Clifford amplitudes) $\lambda^4+1=(\lambda^2-i)(\lambda^2+i)$, and the eigenvalue $\omega$ the cap needs sits in the degree-2 factor $\lambda^2-i$, because $[\mathbb Q(\omega):\mathbb Q(i)]=2$. The same holds for a mod-8 counter ($\lambda^8-1=(\lambda^4-1)(\lambda^2-i)(\lambda^2+i)$; $Q_8^4=X$ on the top bit, diagonalised by $H$, then the negacyclic step above): **any weight-counter bond in its canonical basis splits by Cliffords into blocks, and the block carrying $\omega$ is the 2-dimensional parity bond of QPG.** Carrying more carry information costs rank and buys nothing.

**Gauged nodes (open).** One may conjugate the bonds by any invertible $G$ (internal gauges cancel in the chain). Then $N^G_d=\sum_{k\in\mathbb Z_4}(S^{k})^{\otimes d}T^{\otimes d}\otimes\ket{l_k}\ket{r_k}$ ($\{l_k\},\{r_k\}$ dual bases), i.e. a cat node plus "junk" components with eigenvalues $\pm i\omega$ that the cap annihilates. This is a strictly larger family than gauged cat nodes, and I cannot rule it out by hand. What I can prove:

**Proposition 4.2 (Proved).** If $N^G_d$ has a decomposition into stabilizer terms each invariant under $S_d$ on the physical qubits, then $d\le5$.

*Proof.* Fix bond values $(s,t)$ (a stabilizer projection, preserving termwise $S_d$-invariance). The slice is $F_{st}(w)=\sum_k(l_k)_s(r_k)_t(i^k\omega)^w=\omega^wf_{st}(w\bmod4)$, which satisfies $F(w+4)=-F(w)$. Every term lies in $V_d$ (4-periodic on $1..d-1$, round 15). If $d\ge6$, the interior pair $(1,5)$ forces $F_{st}(1)=0$ for all $s,t$, i.e. $\sum_k i^k\omega\,\ket{l_k}\ket{r_k}=0$, contradicting linear independence of the $l_k\otimes r_k$. $\square$

So a symmetric-node mod-4 chain beats QPG only if $\chi(N^G_5)\le3$, $\chi(N^G_4)\le2$ or $\chi(N^G_3)\le2$ for some $G$ (9-, 8-, 7-qubit states). I could not decide these by hand (see "computations" at the end). Ring closure gives only $\chi(N^G_d)\ge\chi(\mathrm{cat}^{(4)}_d)$ with $\mathrm{cat}^{(4)}_d=\sum_{\lvert x\rvert\equiv0\,(4)}(-1)^{\lvert x\rvert/4}\ket x$ (trace of $Q^w$ is gauge invariant and equals $4\omega^w[w\equiv0\bmod4]$), too weak.

### 2026-09-19, step 5: the top digit alone; carry identities (idea (a)); Wallace trees (idea (b))

**Proposition 5.1 (Proved).** Let $H^{(4)}_n=\sum_x(-1)^{e_4(x)}\ket x$ (complete 4-uniform hypergraph state; $e_4(x)\bmod2=w_2$ by Lucas). Then
$$
\tfrac14\chi(T^{\otimes n})\le\chi(H^{(4)}_n)\le4\chi(T^{\otimes n}).
$$
*Proof.* $\omega^w=\omega^{w_0}i^{w_1}(-1)^{w_2}$ and $\omega^{w_0}i^{w_1}$ depends only on $w\bmod4$, so it is $\sum_{c\in\mathbb Z_4}\hat f(c)\,i^{cw}$; hence $T^{\otimes n}=\sum_c\hat f(c)\,(S^c)^{\otimes n}H^{(4)}_n$, and symmetrically with $\bar f$. Check at $w=3$: $\omega\cdot i=\omega^3$; at $w=6$: $1\cdot i\cdot(-1)=\omega^6$. $\square$

So the exponent problem is the stabilizer-rank rate of $H^{(4)}_n$, and carry arithmetic is a way to write $e_4$ of a concatenation: $e_4(y,z)=e_4(y)+e_4(z)+e_1(y)e_3(z)+e_2(y)e_2(z)+e_3(y)e_1(z)$.

**(a) Short identities for $(-1)^{\text{carry}}$ (Proved identity, Heuristic verdict).** For two blocks, with $c=a_1a_2$ (quadratic):
$$
b_1b_2+a_1a_2(b_1+b_2)=(b_1+c)(b_2+c)+c ,
$$
(expand: $(b_1+c)(b_2+c)=b_1b_2+c(b_1+b_2)+c$), so $(-1)^{\kappa}=(-1)^{a_1a_2}(-1)^{AB}$ with $A=b_1+a_1a_2$, $B=b_2+a_1a_2$ quadratic, and $(-1)^{AB}=\tfrac12\bigl(1+(-1)^A+(-1)^B-(-1)^{A+B}\bigr)$ is 4 stabilizer phases. But the block pieces left over are $\omega^{u_j\bmod4}$, which cost as much as $\omega^{u_j}$, so this multiplies the cost by 4 per carry. For $t$ blocks the carry polynomial contains $e_2(b_1,\dots,b_t)$, and $(-1)^{e_2(b)}=\tfrac{1+i}2\,i^{-\lvert b\rvert}+\tfrac{1-i}2\,i^{\lvert b\rvert}$ (checked for $\lvert b\rvert=0,1,2,3$: $1,1,-1,-1$) with $i^{b_j}=\tfrac{1+i}2+\tfrac{1-i}2(-1)^{b_j}$ not stabilizer. So a direct expansion pays a factor 2 for each quadratic digit raised to the power $i$. The non-stabilizer atom is $i^{q}$ with $q$ quadratic, and every carry out of a quadratic digit produces one. Direct carry identities give rate $\ge$ (number of blocks)/$n$ on top of the block costs. **Not competitive.**

**(b) Wallace / carry-save trees (Proved: same as Prop 2.1).** A full adder on a 3-qubit block writes $\lvert x\rvert=s+2c$, $s=x_1\oplus x_2\oplus x_3$ (linear) and $c=\mathrm{maj}$ (quadratic), so $\omega^{\lvert x\rvert}=\omega^{s}\,i^{c}$. The sum bits are linear digits and can be sent upstairs as $T^{\otimes n/3}$, while $i^{\mathrm{maj}}$ (values $1,1,i,i$ on $w=0..3$, not stabilizer) is paid locally at rank $2=\chi(\mathrm{cat}_4)$. This is Proposition 2.1 with $b=3$ in the round-down form $\omega^u=\omega^{a}i^{\lfloor u/2\rfloor}$: rate $r=(1+r)/3$, $r=1/2$. A deeper carry-save tree re-associates the same linear digits and does not change the recursion. The best block is $b=5$ ($\mathrm{cat}_6$), tied by $b=9$ ($\chi(\mathrm{cat}_{10})\le9$).

Proposition 2.1 with mixed block sizes reproduces the known $\chi(T^{\otimes8})\le12$ via $(5,3)$: $3\cdot2\cdot\chi(T^{\otimes2})=12$; $(5,4)$ gives $18$ for $T^{\otimes9}$; $(5,5,1)$ gives $27$ for $T^{\otimes11}$. Nothing below the known values, as expected since it is equivalent to cat gluing.

### 2026-09-19, step 6: which digit functions can be sent upstairs (the endpoint digit)

**Lemma 6.1 (Proved, "if" direction).** For block digits $a_j$ (linear) and $b_j$ (quadratic), $\Phi(a(x),b(x))$ is a stabilizer function of $x$ whenever $\Phi=i^{\ell(a)}(-1)^{q(a)+\lambda\cdot b}$ on an affine support in $a$. Functions with $(-1)^{a_jb_k}$ (cubic), $(-1)^{b_jb_k}$ (quartic) or $i^{b_j}$ are not stabilizer. In addition there are block-size-specific "endpoint digits": for a block of size 3, $\{u\in\{0,3\}\}=\{a=b\}$ is affine (GHZ), so $[a_j=b_j]\lambda^{a_j}$ pulls back to a stabilizer. For size 4, $\{u\equiv0\bmod4\}=\{0,4\}$ is affine. For size 5 no residue class is affine (6 points).

On the endpoint sector a 3-block acts like a *single* qubit $a_j$ of weight $3a_j$ (phase $\omega^{3a_j}$), so an $S_3^t$ Young decomposition is a sum over which blocks are collapsed. This is exactly how $\mathrm{cat}_6$ works in $S_3\times S_3$ (round 15), and it is the only nonlinear digit information that can be passed upstairs for free. A recursion "collapse blocks into virtual qubits of weight 3" gives upstairs the target $\omega^{3\lvert a\rvert}=\overline{T}{}^{\otimes}$-type (up to Clifford $\omega^3=i\omega$), so again $T$ on linear digits. By step 3 this is again a code state (the collapsed block is the gadget $3\times$ the same parity; $\omega^{3a}=i^a\omega^a$). **(Sketch)** endpoint digits add nothing beyond code states. The mixture of collapsed and uncollapsed terms is the Young-model rank problem, and round 15 found QPG optimal at $S_5\times S_5$ and worse at $S_5\times S_4$.

### 2026-09-19, step 7: parity projections (idea (c)) and summary of the landscape

A $Z$-parity projection kills the digit $w_0$; that is the cat, and in carry language it is the round-to-even step of Prop 2.1. Killing $w_1$ too means restricting to $w\equiv0\bmod4$. That is not a stabilizer projection (the support is not affine) and gives $\mathrm{cat}^{(4)}_n$. Its rank is within constant factors of $\chi(T^{\otimes n})$: $\mathrm{cat}^{(4)}_n=\tfrac14\sum_{k}(S^k)^{\otimes n}T^{\otimes n}$, and $T^{\otimes n}$ is obtained from $\mathrm{cat}^{(4)}_{n+3}$ by contracting 3 qubits with the symmetric state $\sum_z\bar\omega^{\lvert z\rvert}\binom{3}{\lvert z\rvert}^{-1}\ket z$ (rank $\le4$) (Proved). $\mathrm{cat}^{(4)}$ states cannot be glued along single qubits: gluing through a block forces binomial multiplicities, which a stabilizer bra cannot undo. They can only be glued through registers, which is step 4, and in canonical gauge that collapses back to the parity bond.

Landscape of carry schemes:

| scheme | status | rate |
|---|---|---|
| linear digits sent upstairs (parities, general parity checks) | = QPG code states (step 3) | $\log_2\chi(\hat L)/(m-2k)$ |
| block parities only, block size $b$ | = cat gluing (Prop 2.1) | $\log_2\chi(\mathrm{cat}_{b+1})/(b-1)$, best $0.3963$ at $b=5,9$ |
| Wallace / carry-save tree | = Prop 2.1, $b=3$ | $1/2$ |
| explicit carry identities $(-1)^{AB}$ | factor 2 per quadratic digit | worse |
| mod-$2^k$ counter bond, canonical gauge | Clifford-splits into cat $\oplus$ conj-cat (Prop 4.1) | = QPG |
| mod-4 counter bond, arbitrary gauge $G$ | **open**; termwise-symmetric nodes need $d\le5$ (Prop 4.2) | beats QPG iff $\chi(N^G_5)\le3$ or $\chi(N^G_{3,4})\le2$ for some $G$ |
| endpoint (GHZ) digits of 3-blocks | Sketch: reduce to code states | – |

## Verdict

- **Best concrete outcome (Proved):** the carry-arithmetic view reduces to QPG. The identity $\omega^u=i^{\lceil u/2\rceil}\bar\omega^{u\bmod2}$ turns $T^{\otimes n}$ into cat phases on blocks times $\overline{T}^{\otimes t}$ on block parities, which gives $\chi(T^{\otimes(b_1+\cdots+b_t)})\le\chi(T^{\otimes t})\prod_j\chi(\mathrm{cat}_{b_j+1})$ (QPG's rate at $b=5$). A carry scheme that sends only linear digits upstairs is exactly a QPG code state. A register carrying the weight mod $2^k$ splits by Cliffords into a cat node $\oplus$ its conjugate, because $\omega$ has degree 2 over $\mathbb Q(i)$. Also $\chi(H^{(4)}_n)$ and $\chi(T^{\otimes n})$ agree within a factor of 4.
- **Barrier (Proved, restricted class):** no carry scheme with linear upstairs digits, and no canonical-gauge counter chain, beats the best code state, so it can beat $0.3963$ only through a better code state. That is not a proof that $0.3963$ is optimal.
- **Open:** gauged mod-4 counter nodes $N^G_d=\sum_{k\in\mathbb Z_4}(S^k)^{\otimes d}T^{\otimes d}\otimes\ket{l_k r_k}$, a cat node plus boundary-annihilated junk. Symmetric nodes need $d\le5$.
- **Confidence:** 90% that the propositions are correct. 0% that anything here beats $0.3963$. 60% that gauged counter nodes give nothing new either (Heuristic).
- **Computation that would settle the open case:** exact $\min_G\chi(N^G_d)$ for $d=3,4$ (7 and 8 qubits); even $G$ restricted to Clifford·diagonal-$\mu_8$ would be informative.
