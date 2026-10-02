# R13 — novelty and correctness audit of round 6 (12 Sept 2026)

**Summary (audit complete).** The round's two genuinely safe results are the W/Dicke lower bounds
(nothing of the kind exists in the literature, confirmed by a fresh three-route survey) and the
$\lfloor n/2\rfloor+1$ proof for $\ket T^{\otimes n}$, which is a **new proof with by far the best
explicit constant** (PSV prove $\chi>n/100$, Labib needs $r\le n/200$, Lovitz--Steffan give only
$(n+1)/(4\log_2(n+1))$) but is **not** the record: Mehraban--Tahmasbi's
$\chi_\delta(\ket T^{\otimes m})=\Omega((1-\delta^2)^2m^2/\mathrm{polylog}\,m)$ holds for every
$0<\delta<1$ and $\chi\ge\chi_\delta$, so $\tilde\Omega(n^2)$ stands for the exact rank — the W
paper already says this correctly and must keep saying it. The one serious novelty failure is
**route R6: its Theorems A, B, C and the bound $S(m)\ge m+1$ are Lovitz--Steffan arXiv:2110.07781
§5 (Fact 5.1, Props. 5.2--5.3), where $S(m)$ is already named the *generic stabilizer rank*
$\chi_m$, and a uniform $\chi(\ket\phi^{\otimes m})=O(2^{m/2})$ over all single-qubit $\ket\phi$
(hence $\chi(D^n_k)=O(2^{n/2})$) is already published** — $2^{0.49812m}$ is a real but incremental
improvement of the exponent, not a first. Strict sub-multiplicativity is Bravyi--Smith--Smolin
2016 ($\chi(\ket H^{\otimes2})=2<4$) and the exact mechanism R4 rediscovers is in Lovitz--Steffan
§4. The failure of $\xi\le\chi$ is **new but one line from a published theorem** ($\xi\ge1/F$ is
BBCCGH Thm. 4 / Eq. (127); MT Table 1 lists the $\xi$--$\chi$ relation as open in both
directions); the LP value $\xi=12/5$ was verified numerically here; $\xi(\ket T)=\sec^2(\pi/8)$ is
known (BBCCGH Prop. 2). $\chi(\ket T^{\otimes5})\le4$ is **not** in the literature (QPG Table 1
gives $\le6$); dropping it was right. Finally, R1's Lemma 9.1 is folklore (BSS App. C) and R3's
rationality bound is essentially the proof of LS Thm. 4.1.

## Verdict lines

1. $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ — **Novel proof, best explicit constant; NOT
   the best known bound** (Mehraban--Tahmasbi arXiv:2305.10277 Thm 3.1 gives $\tilde\Omega(n^2)$
   exactly). $\chi(\ket T^{\otimes5})\le4$ — **not in the literature** (QPG arXiv:2106.07740
   Table 1: $\le6$).
2. $\xi\le\chi$ is false — **Novel, but immediate from BBCCGH arXiv:1808.00128 Thm 4/Eq. (127)
   ($\xi\ge1/F$); listed as open in MT Table 1.** $\xi(\ket T)=\sec^2(\pi/8)$ — **Known** (BBCCGH
   Prop. 2 + Eq. (32)).
3. $S(U)=\max_{\psi\in U}\chi(\psi)$ and $\chi(\ket\phi^{\otimes m})\le2^{0.4982m}$ — **Known
   (Lovitz--Steffan arXiv:2110.07781, Fact 5.1, Props. 5.2, 5.3)** for the symmetric case and for
   the uniform $O(2^{m/2})$ bound; the exponent $0.49812$ and the values $S(4),S(5),S(6),S(12)$ are
   new; general-$U$ Theorem A is a new easy generalisation.
4. $\chi(W_3\otimes W_3)=3<\chi(W_3)^2$ — **Value novel, phenomenon Known (Bravyi--Smith--Smolin
   arXiv:1506.01396, p. 3: $\chi(\ket H^{\otimes2})=2<4$; mechanism in Lovitz--Steffan §4;
   multiplicativity question raised in Qassim's thesis §4.4 and settled in LS Thm 4.1).**
5. $\chi(W_n)=\lceil n/2\rceil$ and the Dicke values — **Novel; no lower bound on $\chi(W_n)$ or
   $\chi(D^n_k)$ exists, nothing new in 2025--2026.** Caveat: $\chi(D^n_k)=O(2^{n/2})$ already
   follows from LS Props. 5.2+5.3 and must be cited.
6. Own initiative — **R1 Lemma 9.1 Known (BSS App. C); R3 rationality bound Partially known (LS
   Thm 4.1 proof, BSS App. C); R7's 2-design input Known (Kueng--Gross arXiv:1510.02767); R6's
   $\chi(\ket T^{\otimes n})\Rightarrow\chi(D^n_{n/2})$ implication Unresolved/overstated.**

---

## Claim 1 — $\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ (route R1)

**Verdict: Novel as a proof and as an explicit constant; NOT an improvement on the best known
asymptotic exact lower bound, which is $\tilde\Omega(n^2)$ (Mehraban--Tahmasbi, arXiv:2305.10277).**

### What the three linear papers actually achieve

- **Peleg--Shpilka--Volk, arXiv:2106.03214, Quantum 6, 645 (2022).** Theorem 1.1: "$\chi(H^{\otimes
  n})=\Omega(n)$, and similarly, $\chi(R^{\otimes n})=\Omega(n)$." The explicit constant is visible
  in Lemma 3.1 and its proof: "Let $F:\mathbb F_2^n\to\mathbb C$ be a function of stabilizer rank
  $r$ such that $r\le n/100$" — the argument derives a contradiction, so the theorem proved is
  $\chi(\ket H^{\otimes n})>n/100$. **Constant $1/100$.**
- **Labib, arXiv:2107.10551, Quantum 6, 645 (2022).** Theorem 1.1: "Let $p$ be any prime and let
  $\ket{\psi_U}^{\otimes n}$ be the $n$-qudit magic state over $\mathbb F_p$. We [prove]
  $\chi=\Omega(n)$." The constant is implicit: the proof invokes PSV Claim 5.1 "(using $r\le n/C$),
  there is an affine subspace $U$ of dimension $cn$ for some $c\ge0.99$", which needs
  $n-2r\ge0.99n$, i.e. $r\le n/200$. **Constant $\le1/200$, not stated explicitly.**
- **Lovitz--Steffan, arXiv:2110.07781, Quantum 6, 692 (2022).** Corollary 3.3 and the displayed
  bound: "$\chi(T^{\otimes n})\ge\frac{n+1}{4\log_2(n+1)}$", and for a general non-stabilizer
  qubit state $\chi(\psi^{\otimes n})=\Omega(n/\log_2 n)$. **This is sub-linear**, so $n/2$ beats
  it for all $n\ge2$.

So $\lfloor n/2\rfloor+1$ is **$50\times$ better than PSV, $\approx100\times$ better than Labib, and
asymptotically better than Lovitz--Steffan**. That is a real and quotable improvement in the
constant, and I found no paper with a better explicit constant for exact $\chi(\ket T^{\otimes n})$.

### But Mehraban--Tahmasbi already give $\tilde\Omega(n^2)$ *exactly*

arXiv:2305.10277 (STOC'24), **Theorem 3.1**, verbatim: "Let $1>\delta>0$. We have
$\chi_\delta(\ket T^{\otimes m})=\Omega\big((1-\delta^2)^2m^2/\mathrm{poly}\log(m)\big)$."
Since $\chi(\psi)\ge\chi_\delta(\psi)$ for every $\delta>0$ by definition, taking any fixed
$\delta$ gives $\chi(\ket T^{\otimes n})=\tilde\Omega(n^2)$ unconditionally. (This does not even
need their remark on p.~3, "for $\delta=0$, our result holds for any magic state", whose proof
this programme has never located — see `LITERATURE.md` §6.) Kalra--Sinha arXiv:2503.04101 also
attribute $\Omega(n^2/\mathrm{polylog}\,n)$ to the exact rank via MT.

**Consequence for the paper.** A sentence such as "a fourth proof of the linear lower bound" is
fine; "the best known lower bound" or any phrasing implying $n/2$ is the record is **false**. The
correct framing: *elementary, self-contained, coefficient-aware, and with by far the best explicit
constant; the asymptotic record is $\tilde\Omega(n^2)$ [MT], obtained by a non-elementary
probabilistic/T-count-compression route that gives no usable constant.*

### Small-$n$ exact values and $\chi(\ket T^{\otimes5})\le4$

Qassim--Pashayan--Gosset, arXiv:2106.07740, Quantum 5, 606 (2021), **Table 1** ("Known values of
the stabilizer rank of $\ket T^{\otimes m}$ and $\ket{\mathrm{cat}_m}$ for small $m$"), for
$m=2,\dots,8$:
$$\chi(\ket T^{\otimes m})\ =\ 2,\ 3,\ \le4,\ \le6,\ \le6,\ \le12,\ \le12 .$$
Together with $\chi(\ket T)=2$ and the exact values now in the literature ($\chi(\ket T^{\otimes
4})=4$, computer-certified by Labib--Russo arXiv:2605.28586), the exact record is
$\chi(\ket T^{\otimes m})=2,2,3,4$ for $m=1,2,3,4$ and only upper bounds beyond. QPG also record
$\chi(\ket T^{\otimes6})\le6$, "disproving the conjecture that $\chi(T^{\otimes6})=7$" (their p.~2).

**$\chi(\ket T^{\otimes5})\le4$ is NOT in the literature** — the published value is $\le6$. I
searched QPG, Bravyi--Smith--Smolin, Bravyi--Gosset, BBCCGH, Labib--Russo and the
`StabRankSearcher` numerical literature and found nothing below $6$ at $m=5$. If R6's
$\chi(\ket T^{\otimes5})\le4$ could be certified it would be a new upper bound worth its own
statement (and would give $\alpha\le\log_2 4/5=0.4$, still weaker than QPG's $0.3963$). R10 was
right to drop it as unconfirmed.

**Also to fix:** the claim in `attacks/round6/REPORT.md` that the bound is "tight against the known
$\chi=2,2,3$ at $n=1,2,3$" is wrong. $\lfloor n/2\rfloor+1$ gives $1,2,2,3$ at $n=1,2,3,4$ versus
the true $2,2,3,4$: it is *consistent with* but tight only at $n=2$.

---

## Claim 2 — $\xi\le\chi$ is false (route R9)

**Verdict: Novel as an explicit counterexample, but essentially immediate from a known theorem;
must be presented as an observation, not a discovery. The ingredient $\xi(\ket T)=\sec^2(\pi/8)$ is
Known (BBCCGH). The "polynomial extent--rank bound implies Bravyi--Gosset" remark is
Partially known (equivalent in strength to Mehraban--Tahmasbi Conjecture 1.13).**

One more reason to keep the framing modest: it was already *implicitly* known that $\xi\le\chi$
cannot be proved without settling Bravyi--Gosset, since $\xi(\ket T^{\otimes n})=\sec^{2n}(\pi/8)$
(BBCCGH Props. 1--2), so $\xi\le\chi$ would give $\chi(\ket T^{\otimes n})\ge2^{0.228n}$ outright.
The contribution of the $3$-qubit example is that it is unconditional and tiny.

### Is $\xi\le\chi$ asserted anywhere?

**I could not find the inequality $\xi\le\chi$ asserted in any paper**, and I checked the places it
would have to be: Bravyi--Browne--Calpin--Campbell--Gosset--Howard arXiv:1808.00128 (the paper that
defines $\xi$; §2.1, §5.2, §6), Bravyi--Gosset arXiv:1601.07601, Bravyi--Smith--Smolin
arXiv:1506.01396, Heimendahl--Montealegre-Mora--Vallentin--Gross arXiv:2007.04363 ("Stabilizer
extent is not multiplicative", Quantum 5, 400 (2021)), Qassim--Pashayan--Gosset arXiv:2106.07740,
Lovitz--Steffan arXiv:2110.07781, Kalra--Sinha arXiv:2503.04101. BBCCGH state only the *other*
direction, Eq. (3): "$\chi_\delta(\psi)\le1+\xi(\psi)/\delta^2$."

Decisively, **Mehraban--Tahmasbi arXiv:2305.10277, Table 1 ("Known relations among measures of
stabilizerness")** lists the cell (row $\xi(\ket\varphi)$, column $\chi(\ket\varphi)$) and the cell
(row $\chi$, column $\xi$) both as "**Open question**". So the literature explicitly records that
no relation between extent and *exact* rank is known in either direction. The counterexample
therefore settles one of MT's open cells in the negative — worth saying, and worth citing Table 1
when saying it.

### The counterexample is correct, and near-trivial

Verified numerically here (`uv run --with numpy --with scipy`; all $1080$ three-qubit stabilizer
states, primal $\ell_1$ LP over a $64$-phase discretisation):
$\psi=(\ket{000}+e^{3i\pi/4}\ket{+{+}{+}})/\sqrt{3/2}$ has $F(\psi)=5/12=0.41\overline{6}$ and LP
value $\|c\|_1^2=2.4018$, converging to $12/5$ from above; $\chi(\psi)=2$ since $\psi$ is a
combination of two stabilizer states and $F<1$. So $\xi=12/5>2=\chi$.

**But the mechanism is one line from a published theorem.** BBCCGH arXiv:1808.00128 **Theorem 4**:
"For any $n$-qubit state $\psi$ we have $\xi(\psi)=\max_\omega|\langle\psi|\omega\rangle|^2/F(\omega)$",
and immediately **Eq. (127)**: "choosing $\omega=\psi$, we get the lower bound $\xi(\psi)\ge1/F(\psi)$."
Hence **any** state with $\chi(\psi)=2$ and $F(\psi)<1/2$ refutes $\xi\le\chi$, and more generally
any state with $\chi=r$ and $F<1/r$. The paper should present it this way: it is honest, it is
shorter, and it makes clear the counterexample is not delicate. (Note $\xi\le\chi$ *is* true
whenever some optimal decomposition is orthogonal, since then $\|c\|_2=1$ and
$\|c\|_1^2\le\chi\|c\|_2^2$; $\ket{000}$ and $\ket{+{+}{+}}$ are not orthogonal.)

### $\xi(\ket T)=\sec^2(\pi/8)$ is known

BBCCGH **Proposition 2**: "Let $\psi$ be a Clifford magic state. Then $\xi(\psi)=F(\psi)^{-1}$",
together with their Eq. (32) "$F(T)=|\langle+|T\rangle|^2=\cos(\pi/8)^2\approx0.853$" and their
text "$\xi(T)=\xi(\ket T)=\ldots$". Their Proposition 1 (multiplicativity of $\xi$ for factors of
at most three qubits) then gives $\xi(\ket T^{\otimes n})=\sec^{2n}(\pi/8)=2^{0.2284n}$, which is
exactly the source of Bravyi--Gosset's $O(2^{0.228t})$ approximate upper bound. **Cite BBCCGH
Prop. 2; do not present $\xi(\ket T)=\sec^2(\pi/8)$ as new.**

### "Any polynomial extent--rank bound implies Bravyi--Gosset"

Partially known. Because $\xi\ge1/F$ (Eq. 127), a bound $\xi\le\mathrm{poly}(\chi)$ is *implied by*
and essentially equivalent in strength to $F\ge1/\mathrm{poly}(\chi)$, which is
**Mehraban--Tahmasbi Conjecture 1.13** and is already noted there to yield exponential rank lower
bounds for $\ket T^{\otimes n}$ (only $F\ge4^{-\chi}$ is provable). State the remark, but cite
MT Conjecture 1.13 rather than presenting the implication as new.

---

## Claim 3 — $S(U)=\max_{\psi\in U}\chi(\psi)$ and the uniform bound $2^{0.4982m}$ (route R6)

**Verdict: KNOWN (Lovitz--Steffan, arXiv:2110.07781, §5) for the case actually used. The
numerical value $S(12)\le63$, hence the exponent $0.49812$, is a genuine but *incremental*
improvement of a published bound ($O(2^{n/2})$), not a first uniform bound.**

This is the most serious novelty problem in the round. **Lovitz--Steffan §1.3 and §5 define
exactly R6's $S(m)$** and prove exactly R6's Theorems A (symmetric case), B and C.

- **R6 Theorem C = LS Fact 5.1 + definition.** LS, §1.3: "For any positive integer $n$, all but
  finitely many qubit states $\psi$ (up to phase) maximize $\chi(\psi^{\otimes n})$ (Fact 5.1).
  This motivates us to define the $n$-th generic stabilizer rank, denoted $\chi_n$, to be the
  maximum stabilizer rank of any state of the form $\psi^{\otimes n}$." Their **Fact 5.1** is proved
  by exactly R6's Theorem C argument: $\nu_n(\mathbb P^1)$ is a $1$-dimensional irreducible
  variety, so $\Sigma_r(\widehat{\mathrm{Stab}}_n)\cap\nu_n(\mathbb P^1)$ is finite or everything.
  **So $S(m)$ already has a name in the literature: the generic stabilizer rank $\chi_m$.**
- **R6 Theorem A (for $U=\mathrm{Sym}_m$, the only case used) = LS Proposition 5.3**, verbatim:
  "For any positive integer $n$, there exists a set of stabilizer states
  $\{\sigma_1,\dots,\sigma_{\chi_n}\}\subseteq\mathrm{Stab}_n$ for which
  $S^n(\mathbb C^2)\subseteq\mathrm{span}\{\sigma_1,\dots,\sigma_{\chi_n}\}$." Their proof is the
  secant-variety version of R6's "a $\mathbb C$-vector space is not a finite union of proper
  subspaces". **R6's statement for an arbitrary subspace $U$ is a correct and easy generalisation**,
  and its proof is more elementary; I did not find the general-$U$ statement in the stabilizer
  literature, nor an explicit X-rank analogue stated for a finite base set $X$ (Landsberg's
  *Tensors: Geometry and Applications* has the standard lower-semicontinuity/secant-variety
  machinery, which is what LS use). It may be stated as "Novel in this generality, standard in
  substance, and the case we use is Lovitz--Steffan Prop. 5.3."
- **R6 Theorem B ($\chi(\ket T^{\otimes m})\le S(m)$) = LS §5**, verbatim: "Note that $\chi_n$
  upper bounds $\chi(T^{\otimes n})$."
- **R6's $S(m)\ge m+1$ = LS §5**, verbatim: "Since $\dim(S^n(\mathbb C^2))=n+1$, it follows from
  Proposition 5.3 that $\chi_n\ge n+1$."
- **R6's "generic product state has rank $2^n$" = LS §5**, verbatim: "a similar proof as below can
  be used to show that a generic product state of the form $\psi_1\otimes\cdots\otimes\psi_n$ ...
  has stabilizer rank $2^n$."

### The uniform upper bound over all single-qubit $\ket\phi$ IS already known

- **Qassim--Pashayan--Gosset, arXiv:2106.07740, Theorem 2**: "For every angle $\theta$ we have
  $\chi(R_\theta^{\otimes m})=O(2^{m/2})$", with the explicit chain bound
  $\chi(R_\theta^{\otimes(24t+6)})\le2^{12t+4}$. This is the equatorial family only.
- **Lovitz--Steffan Proposition 5.2**: "$\chi_n=O(2^{n/2})$", proved "directly from our Fact 5.1
  and [QPG, Theorem 2], which states that equatorial states (an infinite family of states mod
  phase) have stabilizer rank $O(2^{n/2})$". LS state this as improving "the best-known upper
  bound on $\chi_n$, recently obtained by Qassim et al., from $O((n+1)2^{n/2})$ to $O(2^{n/2})$".

So a **uniform-over-$\ket\phi$ bound $\chi(\ket\phi^{\otimes m})=O(2^{m/2})$ has been in the
literature since 2021**, and via LS Prop. 5.3 it *also* already gives
$\chi(\psi)=O(2^{n/2})$ for **every symmetric state, hence every Dicke state $D^n_k$**. R6's
$S(12)\le63$ improves the exponent from $0.5$ to $\log_263/12=0.49812$ — the first bound strictly
below $2^{m/2}$, and I found nothing better in the literature. That is a real contribution, but it
must be stated as *"improving the exponent $1/2$ of [LS, Prop. 5.2] / [QPG, Thm. 2] to
$0.49812$"*, **not** as "a uniform exponential upper bound ... publishable on its own".
Best known constant for $\ket T$ specifically remains QPG's $2^{0.3963n}$ ($\alpha=\log_2(3)/4$),
which is far better and which R6 does not touch.

Small values $S(4)=5$, $S(5)=6$, $S(6)=8$, $S(12)\le63$ are, as far as I can find, **new** — LS
compute no values of $\chi_n$. LS Proposition 5.6 (a quantitative bound on the number of
sub-generic states) is the right citation for R6's observation that $\ket T$ is an exceptional
point; LS Proposition 5.5 ($\chi_n\le r(n+1)$ if $n+1$ pairwise non-collinear states have
$\chi(\psi_i^{\otimes n})\le r$) is the right citation for R6's block/structure results, and
Proposition 5.4 ($\chi^{\mathbb R}_n\le2\chi_n$) is worth knowing before more search work.

---

## Claim 4 — strict sub-multiplicativity, $\chi(W_3\otimes W_3)=3<\chi(W_3)^2$ (route R4)

**Verdict: The phenomenon is KNOWN and a decade old (Bravyi--Smith--Smolin, arXiv:1506.01396).
The specific value for $W_3$ is new; "first evidence that the multiplicative bound is not the
truth" must be deleted.**

- **Sub-multiplicativity and its strictness, earliest and cleanest:**
  Bravyi--Smith--Smolin, arXiv:1506.01396, Phys. Rev. X **6**, 021043 (2016), p.~3, verbatim:
  "one can easily check that $\chi(H^{\otimes2})=2$. More generally, let $\chi_n$ be the stabilizer
  rank of $\ket{H^{\otimes n}}$. Note that $\chi_{n+m}\le\chi_n\chi_m$ since a tensor product of
  two stabilizer states is a stabilizer state. In particular, $\chi_n\le(\chi_2)^{n/2}=2^{n/2}$."
  Since $\chi(\ket H)=2$, this *is* a strict sub-multiplicativity statement:
  $\chi(\ket H^{\otimes2})=2<4$, and it is the whole basis of every $2^{\alpha n}$ upper bound in
  the field. QPG restate it as $\chi(\varphi_1\otimes\varphi_2)\le\chi(\varphi_1)\chi(\varphi_2)$
  and exploit it further ($\chi(\ket T^{\otimes6})\le6<2^6$, disproving a conjectured equality).
- **The mechanism R4 identifies is also published.** Lovitz--Steffan §4, verbatim: "for any
  single-qubit state $\psi\propto e_0+\alpha e_1$, it holds that
  $\psi^{\otimes2}\propto e_{00}+\alpha(e_{01}+e_{10})+\alpha^2e_{11}$, which has stabilizer rank
  at most $3$" — i.e. $\chi(\psi\otimes\psi)\le3<4=\chi(\psi)^2$ for *every* non-stabilizer qubit
  state. This is R4's "$\psi$ in a $2$-dimensional space carrying three stabilizer rays
  $\Rightarrow\chi(\psi\otimes\psi)\le3$", in print since 2021.
- **The multiplicativity question has been studied directly.** Qassim's thesis
  ("Classical simulations of quantum systems using stabilizer decompositions", U. Waterloo 2021)
  §2.1.3 states sub-multiplicativity and §4.4 remarks "there are no known examples of quantum
  states $\psi$ of stabilizer rank greater than one for which equality holds"; **Lovitz--Steffan
  Theorem 4.1** answers it: $\psi_\alpha=(e_{00}+\alpha(e_{01}+e_{10}))/\sqrt{1+2|\alpha|^2}$ has
  $\chi(\psi_\alpha)=2$ and $\chi(\psi_\alpha^{\otimes2})=4$ for all but finitely many $\alpha$
  (in particular every $\alpha$ transcendental over $\mathbb Q$) — the **first** examples of
  multiplicative stabilizer rank. Tensor products of *different* states are handled routinely
  (QPG's $\ket{\mathrm{cat}_m}$ chains, LS Prop. 5.5); I found **no** paper computing $\chi$ of a
  tensor product of two *distinct* non-product entangled states, so $\chi(W_3\otimes W_4)=4$ and
  R4's $X$-sparsity tensorisation look new.

**What is new in R4:** the exact values $\chi(W_2^{\otimes2})=1$, $\chi(W_3\otimes W_3)=3$,
$\chi(W_3\otimes W_4)=4$, $\chi(W_4\otimes W_4)=4$; the lower bound
$\chi(W_a\otimes W_b)\ge\lfloor(a-1)/2\rfloor+\lfloor(b-1)/2\rfloor+1$; and the $c^{\ast\ast}$
analysis. **What is not new:** that $\chi$ is strictly sub-multiplicative, and that a
$2$-dimensional span with three stabilizer rays gives $\chi(\psi^{\otimes2})\le3$.

---

## Claim 5 — $\chi(W_n)=\lceil n/2\rceil$ and the Dicke values

**Verdict: Novel. No lower bound on $\chi(W_n)$ or $\chi(D^n_k)$ exists in the literature, and
nothing appeared in 2025--2026 that changes this. The upper bound $\chi(W_n)\le\lceil n/2\rceil$
for $n\le8$ was found numerically before (LIMDD); the W paper already cites it correctly.**

I re-ran the survey by three independent routes on 12 Sept 2026: (a) the arXiv API, all fields,
`"stabilizer rank"`, 48 hits sorted by date, every quantum-relevant one inspected; (b) the arXiv
API restricted to `"stabilizer decomposition" OR "stabilizer rank"` intersected with `Dicke`;
(c) targeted web searches on "stabilizer rank of the W state / Dicke state". The only genuinely new
quantum items since the 8 Sept survey are:

- arXiv:2605.29944 (rev. 19 Aug 2026), *Quadratic Sums-of-Powers for Fixed-Parameter Tractable
  Quantum-Circuit Simulation* (de Colnet--Geerts--Hai--Laarman--Lee--P\'erez) — simulation
  algorithm, **no state-specific rank bounds**.
- arXiv:2603.06377 (6 Mar 2026), *Unifying Graph Measures and Stabilizer Decompositions for the
  Classical Simulation of Quantum Circuits* — focused tree-width / rank-width; **no exact ranks**.
- arXiv:2604.27058 *Clifft*, arXiv:2512.23799 *Efficient simulation of logical magic state
  preparation protocols*, arXiv:2609.06177 *Quantifying Nonstabilizerness of Quantum Codes ...*
  (which does contain "a formula for all Dicke states", but for **stabilizer R\'enyi entropy /
  nonstabilizerness, not stabilizer rank**), arXiv:2608.00414 *Sparse Quantum State Preparation
  with Sublinear T-Count* (T-count $\tilde O(\min\{s,n^{3/4}\sqrt s\}+\dots)$ for $s$-sparse
  states; gives nothing competitive for $W_n$ or $D^n_k$).

So: **not found anywhere**, and I am confident this is "it is not there" rather than "I could not
find it" for lower bounds, since the whole lower-bound literature is four papers
(PSV / Labib / Lovitz--Steffan / Mehraban--Tahmasbi, plus Kalra--Sinha) and none of them treats a
state that is not a tensor power. One caveat in the other direction: **Lovitz--Steffan Prop. 5.2 +
Prop. 5.3 already imply $\chi(D^n_k)=O(2^{n/2})$ for every $k$**, because $\chi_n$ stabilizer
states span the whole symmetric subspace (see Claim 3). The Dicke paper must cite this as the
prior upper bound that $2^{0.49812n}$ improves.

For $F(W_n)=9/(4n)$ and $\xi(W_n)\ge4n/9$: I could not find these in the literature (searched
de Silva--Yin--Strelchuk arXiv:2311.17384, which computes $\xi(W_6)=8/3$ and is already cited, and
the nonstabilizerness-computation literature, e.g. arXiv:2406.16673). **Could not find $\ne$ not
there** here; the extent/fidelity-computation literature is scattered and I would check
arXiv:2311.17384's tables and arXiv:2406.16673 once more before claiming $F(W_n)$ is new.

---

## Claim 6 — items I flag on my own initiative

1. **R1 Lemma 9.1 ("a stabilizer-state overlap on $k$ qubits does not increase $\chi$") is
   folklore, not new.** Bravyi--Smith--Smolin arXiv:1506.01396, Appendix C, verbatim: "we can
   prepare $\varphi$ starting from $\tau(\varphi)$ copies of the magic state $\ket H$ by a sequence
   of (postselective) Pauli measurement and Clifford operations. **Since the latter do not increase
   stabilizer rank**, we can write $\varphi$ as a linear combination of $\chi_{\tau(\varphi)}$
   stabilizer states." Projecting onto a stabilizer state on $k$ qubits *is* a sequence of $k$
   commuting postselected Pauli measurements. `writeup/wstate/main.tex` line 122 calls this "the new
   ingredient"; that must be softened to "the new ingredient is the *use* of this standard fact with
   a two-qubit stabilizer state orthogonal to $\ket T^{\otimes2}$" and cite \cite{BSS}, App. C.
   (The genuinely new and non-obvious part is Lemma 9.2/9.3, the existence of such a $\ket\lambda$
   and the pair-selection argument; that stands.)
2. **R3 Theorem A (the $\mathbb Q(i)$-rationality bound) is partially known.** The counting version
   is Bravyi--Smith--Smolin App. C ("any stabilizer state has $C=O(1)$ distinct amplitudes ... thus
   any linear combination of $\chi$ stabilizer states has at most $C^\chi$ distinct amplitudes"),
   and the field-theoretic version is exactly the proof of **Lovitz--Steffan Theorem 4.1**: they
   write $S=(\sigma_1,\sigma_2,\sigma_3)\in\mathbb Q(i)^{\{0,1\}^2\times3}$ and conclude that a
   decomposition forces "a non-trivial $\mathbb Q(i)$-linear combination of $\{1,\alpha,\alpha^2\}$
   that equals zero, which at most finitely many $\alpha$ will satisfy (and in particular, no
   transcendental $\alpha$ will satisfy)". R3's Theorem A is the clean general statement of this
   argument; present it as such, citing LS Thm 4.1 and BSS App. C.
3. **R7's 2-design input needs a citation.** That the qubit stabilizer states form a (complex
   projective) $3$-design, hence a $2$-design, is Kueng--Gross arXiv:1510.02767, Webb
   arXiv:1510.02769 and Zhu arXiv:1510.02619. Do not state it bare.
4. **R6 consequence (i) looks overstated.** Theorem A gives $\chi(D^n_k)\le S(n)$ for every $k$ —
   the *wrong* direction for deducing $\chi(D^n_{n/2})=2^{\Omega(n)}$ from
   $\chi(\ket T^{\otimes n})=2^{\Omega(n)}$. What Theorem A plus $\mathrm{span}\{D^n_k\}=\mathrm{Sym}_n$
   gives is only $\max_k\chi(D^n_k)\ge S(n)/(n+1)\ge\chi(\ket T^{\otimes n})/(n+1)$ — some layer,
   not the middle one. Fix the statement or supply the missing step.
5. **R3's $\mathrm{sfc}(D^n_k)=O(k^2\log n)$** should be cross-checked against the Dicke-state
   preparation literature (B\"artschi--Eidenbenz arXiv:1904.07358 and *Short-Depth Circuits for
   Dicke State Preparation* arXiv:2207.09998; arXiv:2601.10693 *Constant-Depth Unitary Preparation
   of Dicke States*) and against Gosset--Kothari--Wu arXiv:2411.04790 (*Quantum state preparation
   with optimal T-count*) before being claimed as new. I did not resolve this.
6. **Claim in `REPORT.md` that $\lfloor n/2\rfloor+1$ is "tight against the known $\chi=2,2,3$ at
   $n=1,2,3$".** It is not: the bound gives $1,2,2,3$ against the true $2,2,3,4$ at $n=1,2,3,4$.

---

## Corrections the papers must make

**`writeup/wstate/main.tex`**

- C1. Add the constant comparison where the fourth proof is introduced (line ~122): PSV prove
  $\chi>n/100$ (their Lemma 3.1), Labib's proof needs $r\le n/200$, Lovitz--Steffan give
  $(n+1)/(4\log_2(n+1))$, so $\lfloor n/2\rfloor+1$ is the best explicit constant. Keep the
  existing, correct sentence that the asymptotic record is $\tilde\Omega(n^2)$ \cite{MT}. Never
  write "best known lower bound" for $n/2$.
- C2. Line 122: "The new ingredient is that overlapping a state with a stabilizer state on a few
  qubits never increases the stabilizer rank" $\to$ attribute the fact to \cite{BSS}, App. C
  (postselected Pauli measurements do not increase $\chi$) and claim only its *use*.
- C3. Lines 309 and 407: cite \cite{BBCCGH}, Theorem 4 and Eq. (127), for $\xi\ge1/F$, and
  \cite{BBCCGH}, Proposition 2 ($\xi=F^{-1}$ for Clifford magic states) together with their
  Eq. (32) ($F(T)=\cos^2(\pi/8)$) for $\xi(\ket T)=\sec^2(\pi/8)$. Neither is new.
- C4. Line 407: add one sentence saying that the relation between $\xi$ and *exact* $\chi$ is listed
  as an open question in both directions in \cite{MT}, Table 1, and that the counterexample follows
  from $\xi\ge1/F$ alone: *any* state with $\chi=r$ and $F<1/r$ works. Also note $\xi\le\chi$ does
  hold when an optimal decomposition is orthogonal.
- C5. Line 407: the remark that "any polynomial bound $\Xi(r)=O(r^\alpha)$ would give
  $\chi(\ket T^{\otimes n})=2^{\Omega(n)}$" should be attributed as a restatement of
  \cite{MT}, Conjecture 1.13 (via $\xi\ge1/F$), not presented as new.
- C6. If $\chi(\ket T^{\otimes5})\le4$ is ever reinstated, say explicitly that the published value
  is $\le6$ \cite{QPG}, Table 1.

**`writeup/dicke/main.tex`**

- C7. **Rename and re-attribute $S(m)$.** It is Lovitz--Steffan's *generic stabilizer rank*
  $\chi_m$ \cite{LS}, §1.3 and §5. The three structural theorems must be cited, not proved as new:
  $S(m)=\max_\psi\chi(\psi^{\otimes m})$ attained off a finite set = LS Fact 5.1; the spanning
  characterisation = LS Proposition 5.3; $\chi(\ket T^{\otimes m})\le S(m)$ and $S(m)\ge m+1$ = LS
  §5. What may be stated as new is Theorem A for an **arbitrary** subspace $U$ (with the elementary
  "not a finite union of proper subspaces" proof), flagged as a generalisation of LS Prop. 5.3.
- C8. **Re-frame the uniform bound.** $\chi(\ket\phi^{\otimes m})=O(2^{m/2})$ uniformly over
  single-qubit $\ket\phi$ is **already known**: QPG \cite{QPG}, Theorem 2 gives it on the equatorial
  family and LS Proposition 5.2 upgrades it to all $\ket\phi$ ("$\chi_n=O(2^{n/2})$", improving
  QPG's $O((n+1)2^{n/2})$); via LS Prop. 5.3 it also already gives $\chi(D^n_k)=O(2^{n/2})$ for
  every $k$. State $2^{0.49812n}$ as *the first bound with exponent strictly below $1/2$*,
  improving \cite{LS}, Prop. 5.2. Delete "publishable on its own" framing and the implication that
  no uniform bound was known.
- C9. Add LS Propositions 5.4 ($\chi^{\mathbb R}_n\le2\chi_n$), 5.5 ($\chi_n\le r(n+1)$ from $n+1$
  non-collinear states) and 5.6 (quantitative count of sub-generic states) to the related-work
  discussion; Prop. 5.5 in particular is a ready-made tool for the $S(m)$ search.
- C10. **Strict sub-multiplicativity is not new.** Cite Bravyi--Smith--Smolin \cite{BSS}, p.~3
  ("$\chi(H^{\otimes2})=2$ ... $\chi_{n+m}\le\chi_n\chi_m$ ... $\chi_n\le(\chi_2)^{n/2}=2^{n/2}$"),
  which is already a strict instance, and Lovitz--Steffan §4 ("for any single-qubit state
  $\psi\propto e_0+\alpha e_1$ ... $\psi^{\otimes2}$ ... has stabilizer rank at most $3$") for the
  precise mechanism R4 rediscovers. Cite Qassim's thesis §2.1.3/§4.4 for the multiplicativity
  question and LS Theorem 4.1 for the first states with $\chi(\psi^{\otimes2})=\chi(\psi)^2$.
  $\chi(W_3\otimes W_3)=3<4$ may be presented as a new *value*, never as new *evidence that the
  multiplicative bound is not tight*.
- C11. Attribute the $\mathbb Q(i)$-rationality bound as in flag 2 above, and the 2-design fact as
  in flag 3.
- C12. Fix the $S(n)\Rightarrow\chi(D^n_{n/2})$ implication (flag 4).

**Both papers**

- C13. Keep the existing (correct) sentence "lower bounds are $\Omega(n)$ by three different
  exact-rank methods \cite{PSV,Labib,LS} and $\tilde\Omega(n^2)$ for the approximate rank, hence
  also for the exact rank \cite{MT}" — it is exactly right. Make sure nothing later in either paper
  contradicts it.
