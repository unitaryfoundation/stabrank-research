# Round 59, referee 08: line 02 (strongly entangled regime, W against T)

Status: DONE. Every proof re-derived by hand; no Bash, no code, no numerics, nothing 2-adic, nothing NORM-BASED.
- **Correct:** S38640, S38642, S38644, S38647.
- **Correct with fixes:**
  - S38641: (d) "same constants" is unproved when $m_0<l$; superseded by **S38850**. Its Description heuristic ("arguments that read boundedly many units at once prove TG$_l$") is false; Theorem S is a counterexample.
  - S38643: (b) is false as stated when some $c_t=0$; superseded by **S38851**. The route file's "all fibres singletons w.h.p." is false.
  - S38645: (a) and (b) are right, and the transfer is proved. The *barrier reading* is not established: $\chi(f_4)=2$, and $f_4$ restricts to $W_3$ and $W_4$, so growth under $f_4$ **follows from** growth under $W_3$. Lemma C transfers only at $f_4(x)=0$. RB does read the vanishing.
  - S38646 (conjecture, well posed): CG is implied by fixed-block growth TG$_{r_0}$, since $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$. The "main risk" argument (7) is wrong. Moreover $\iota_5(m)\to\infty$ (Ramsey).
- No card is Wrong, and there is no Gap.

## 0 Inputs read

- Round 59: `00-brief.md`; `02-entangled-regime.md` in full; all 8 cards in `cards-02/` in full; `cards-04/S38721` (context only, not refereed).
- Round 58: `01-near-full-rigidity.md` in full (S38250–S38257 as stated there); `05-referee-01.md` in full (S38414, the $\lambda(a)$ remark in §1.2); `08-referee-03.md` in full (S38330 §1.3, RB S38332 §1.1(iii) and §1.2); `cards-08/S38501`.
- Round 57: `cards-16/S38190`.
- Ledger: `INDEX.md` rows 160–163 and 200–229 (S0301, S0339–S0368); cards `S0350` and `S0301` in full; `ledger/TEMPLATE.md`.
- Not opened:
  - the card files S38250–S38257, S38330, S38332 and S38414 (used as stated in the round-58 line and referee files, which reproduce their statements);
  - S0030 (cited as $\chi(W_m)=\lceil m/2\rceil$);
  - S0339, S0366, S0368 (INDEX rows only).
- Private folders: untouched.

## 1 Checks

### 1.1 S38640: Correct

**(a), re-derived.** $F(V)=\mathrm{span}\{Ft\}$. The nonzero $Ft$ are stabilizer states (admissibility), and a spanning set contains a basis. $F\Phi=\sum c_tFt\in F(V)$, so $\chi(F\Phi)\le\dim F(V)$. For linearly independent $T$, $\dim(V\cap\ker F)=|T|-\dim F(V)\le|T|-\chi(F\Phi)\le|T|-\chi(\Psi)$. ✓

**(b).** As written it is tautological: $\Phi$ is *defined* as $W_m\otimes\Psi=\sum c_tt$, so both sides hold. The intended content concerns $\Theta=\sum_tc_tt$: $\Theta\in W_m\otimes\mathbb C^{2^{|R|}}$ iff $(\langle\phi|\otimes I)\Theta=0$ for all $\phi\perp W_m$. That is linear algebra in an orthonormal basis of $\mathbb C^{2^m}$ containing $W_m/\|W_m\|$. True either way; wording only.

**Rank-preserving examples in the Description.**
- $R_I$: $\chi(W_I\otimes\Psi)\ge\chi(\Psi)$ by $\langle e_i|$, $i\in I$.
- $\langle\phi|_C\circ U_{\mathcal Q}$ with $|\mathrm{supp}\,\phi\cap E|=1$: image a nonzero multiple of $\mathcal Q(e_i)\Psi$.
- Two-point maps with $\alpha\in\{\pm1,\pm i\}$; $Q$ must be in the Pauli group (referee 05 §1.1).
- All three check.

**Consistency with S38721 (asked).** Consistent, and S38721 is the sharper form.
- S38721(i): every spanning set $T$ with $|T|<(1+\delta)\chi(\Psi)$ has $\dim\mathrm{span}\{Ft\}>(1-\delta')|T|$ for every rank-preserving $F$. No independence is needed.
- S38640(a) at a stall is the same fact for independent $T$, in kernel form. A collapse ($\dim F(V)\le(1-\delta')|T|$) with $\dim F(V)\ge g$ gives $|T|\ge g/(1-\delta')=(1+\delta)g$, which is not a stall (route Lemma 1(b)).
- The Reading "at a stall, forcing a collapse means deriving a contradiction" is S38721(ii): the stall form of any collapse statement is TG$'$ itself.
- The Reading "the identities give one relation with the single vector $c$" is a correct interpretation: for each $F$ the identities yield $\sum c_tFt=F\Phi\ne0$, and for $\phi\perp W$ the relations $\sum c_t\langle\phi|_Ct=0$ all carry the same $c$.
- Fix: add S38721 to `related`.

### 1.2 S38641 (heredity): Correct with fixes

**(a).** $W_m$ has odd weight, so $\Pi_{\rm odd}\Phi=\Phi$. $\Pi_{\rm odd}$ is a Pauli projector, so each $\Pi_{\rm odd}t$ is a stabilizer state or $0$. The nonzero images decompose $\Phi$ with at most $K$ terms, so by optimality all $K$ are nonzero and pairwise non-parallel. Also $\langle e_i|\Pi_{\rm odd}t=\langle e_i|t$, so $S_t$ is unchanged. ✓

**(b).** $R_I=\langle0^{C\setminus I}|\otimes I_R$ contracts with a computational stabilizer bra, hence is admissible (line 01 (F1)). $\langle0^{C\setminus I}|W_m=W_I$. ✓

**Heredity with constants (key check).** Assume a stall: $K=|T|<(1+\delta)g$, $\Delta=K-g$. For every $I\subseteq C$ with $|I|=l\ge2$:
1. $R_IT$ spans $W_I\otimes\Psi$ with at most $K$ distinct nonzero rays. So $\chi(W_l\otimes\Psi)\le K<(1+\delta)g$, and the excess of $R_IT$ over $\chi(\Psi)$ is at most the same $\Delta$.
2. Terms killed by $R_I$: at most $K-\chi(W_l\otimes\Psi)\le\Delta$, since $\chi(W_l\otimes\Psi)\ge g$.
3. After $\Pi_{\rm odd}$, if $I\subseteq S_t$ then the $C$-support of $R_It$ is $P_t\cap\mathbb F_2^I\subseteq O_I$. This flat contains $\{e_i\}_{i\in I}$, hence their affine hull, which is $O_I$. So the support is exactly $O_I$. ✓
4. For uniform $I$: $\Pr[I\not\subseteq S_t]\le\sum_{i\in I}\Pr[i\notin S_t]=l(m-n_t)/m$. With S38251(a) (valid for any spanning set), $\mathbb E|\{t:I\not\subseteq S_t\}|\le\frac lm\sum_t(m-n_t)\le l\Delta$. ✓

So the same terms, restricted, give a stall for $W_l$ with the same $\delta$ and $\Delta$, and in expectation all but $l\Delta$ of them restrict to complete terms on $I$. **Confirmed.**

**(d): Statement defect.** The proof $\chi(W_m^{\otimes(j+1)})\ge\chi(W_l\otimes W_m^{\otimes j})$ needs $l\le m$, but the Statement claims TG$'$ "with the same constants" for every $m\ge m_0$.
- Take $m_0=2$, $l=3$, $\delta\le1$. TG$'$ fails at $m=2$: $W_2$ is a stabilizer state, so $\chi(W_2^{\otimes(j+1)})=1<\min\{1+\delta,2^{2+\epsilon}\}$, and $j=1$ is in range.
- The hypothesis holds at $m=2$: $\chi(W_3\otimes W_2^{\otimes j})=\chi(W_3)=2\ge1+\delta$.
- So the Statement at $(\delta,\epsilon,2)$ asserts that the hypothesis fails at some $m\ge3$. That is unproved, and contrary to the program's conjectures.
- Repair: conclude TG$'$ for $m\ge\max(m_0,l)$. The capped hypothesis $\chi(W_l\otimes W_m^{\otimes j})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ suffices and is weaker.
- Superseded by **S38850**. The defect is of the same kind as S38257 → S38410 in round 58; it is harmless for the goal.

**The $\lambda(3)$ identification (asked): right.** With $\gamma(3,b)=\chi(W_3\otimes W_b)$ (S0301) and $\lambda(3)=\lim_b\gamma(3,b)/b=\inf_b\gamma(3,b)/b$ (S0350):
- If $\gamma(3,m)\ge(1+\delta)\lceil m/2\rceil$ for all $m\ge m_0$, then $\lambda(3)\ge\frac{1+\delta}2$.
- Conversely, if $\lambda(3)>\frac12$, then for $0<\delta<2\lambda(3)-1$ and large $m$ we get $\gamma(3,m)\ge\lambda(3)m\ge(1+\delta)\frac{m+1}2\ge(1+\delta)\lceil m/2\rceil$.
- So TG$_3$ at $j=1$ (for some $\delta>0$) is exactly $\lambda(3)>\frac12$. This is open: S0350 gives $\frac12\le\lambda(3)\le\frac56$, and S0368 is open. It is predicted by the program's own Conj S0339 ($\gamma(a,b)\ge ab/4$ gives $\lambda(3)\ge\frac34$).
- TG$'$ at $j=1$ is known (S38721(iv), via S37385).
- Fix: cite S0350, S0366, S0368 (ledger) instead of the round-52 pointer.

**Description heuristic: false as stated.** The claim: "arguments that use boundedly many units of the new block at once prove growth under a fixed-size W block", hence "a proof must use $\omega(1)$ units simultaneously".
- *Counterexample: Theorem S (S38252).* Every map it uses ($\langle e_i|$, $\langle e_i|+\alpha\langle e_i+e_j+e_k|$) reads at most 3 units. Yet it proves the factor $\frac76$ for product decompositions of $W_m\otimes\Psi$ at large $m$, and nothing at $m=3$ (the loss $\frac{3K}{7(m-1)}$ wins for $m\le4$; referee 05 §1.2).
- The averaging couples the restrictions $R_IT$ for *all* $I$ through the same terms; that is not a statement about one $W_l\otimes\Psi$.
- Correct form: an argument whose maps all factor through $\Pi_{B_l}$ (every $F\circ R_I$ with $|I|\le l$ does) proves its bound for the relaxed rank $\rho_l(m;\Psi)$ of S38646. By §1.7 (R1), $\rho_l(m;\Psi)\ge\chi(W_l\otimes\Psi)$.
- So such arguments prove **CG$_l$, which TG$_l$ implies**: they need less than TG$_l$, not more. The conclusion "a proof must use $\omega(1)$ units" is unsupported. The proved heredity stands.

### 1.3 S38642 (twist coordinates): Correct

Re-derived from the normal form (S38330, referee 08 §1.3).

**Parametrization.** $x(L)=e_i+\sum_{l\in L}(e_i+e_l)$ equals $e_i+\sum_Le_l$ for $|L|$ even and $\sum_Le_l$ for $|L|$ odd. Either way it is a sum of an odd number of points of $\{e_i\}\cup\{e_l\}_{L_0}$, so it lies in the flat $P_t$. $L\mapsto x(L)$ is injective ($i\in\mathrm{supp}\,x$ iff $|L|$ even), hence a bijection onto $O$ when $L_0=C\setminus i$.

**Twists.** $\tau$ is affine, so $\tau(x(L))=\tau(e_i)+\sum_L v_l$ with $v_l=\tau(e_l)+\tau(e_i)$. Then $U|\tau(e_i)+\sum v_l\rangle=\prod_L(UX^{v_l}U^\dagger)\,U|\tau(e_i)\rangle$. Each $Q_l:=UX^{v_l}U^\dagger$ is Hermitian, a Pauli up to sign, and they commute. ✓

**Phase.** In affine coordinates $y=1_L$ the $\mathbb Z_4$-quadratic is $a_0+\sum\lambda_ly_l+2\sum b_{ll'}y_ly_{l'}$. This form survives affine reparametrization, by $\bigoplus z_k\equiv\sum z_k-2\sum_{k<k'}z_kz_{k'}\ (4)$. So $i^{a(x(L))-a(e_i)}=i^{\sum_L\lambda_l}(-1)^{B(L)}$. ✓

**Polynomial identity.** The coefficient of $z^L$ is $\sum_tc_t\langle x(L)|t=W_m(x(L))\Psi$. Since $|x(L)|\in\{|L|,|L|+1\}$, this is $\Psi$ for $|L|\le1$ and $0$ otherwise. Completeness ($S_t=C$, $P_t\subseteq O$) gives $P_t=O$, so every $x(L)\in P_t$. ✓ Corollary 3 with error terms: split $\{t:x(L)\in P_t\}$ by whether $\{i\}\cup L\subseteq S_t$ (take $L_0=S_t\setminus i$ per term). ✓

**Product bras.** In the $y$-coordinates $\phi_\zeta$ is a product of single-qubit stabilizer states ($\zeta_l\in\{0,\pm1,\pm i\}$). $y\mapsto x(y)$ is realized by CNOTs into qubit $i$ and an $X$, so $\phi_\zeta$ is a stabilizer state and $F_\zeta$ is admissible. $\langle\phi_\zeta|W_m\rangle=\bar\phi_\zeta(e_i)+\sum_l\bar\phi_\zeta(e_l)=1+\sum\zeta_l$. ✓

**Kill criterion** ($b^t=0$). The factors $I\pm iQ_l$ are invertible and commute with the projectors $I\pm Q_l$. So $F_\zeta t=0$ iff the joint projector of $\{\mu_lQ_l\}$ ($\mu_l=\zeta_li^{\lambda_l}=\pm1$) kills $s_t$, iff some nonempty product $\prod_{L'}\mu_lQ_l$ acts as $-1$ on $s_t$. This forces $\prod_{L'}Q_l\in\langle i\rangle\mathrm{Stab}(s_t)$, i.e. $L'\in\mathcal K_t$. And $\prod_{L'}Q_l\propto UX^{\sum_{L'}v_l}U^\dagger$ stabilizes $s_t$ up to phase iff $\sum_{L'}v_l=0$. So $\dim\mathcal K_t=|L_0|-\mathrm{rank}$. ✓

**Strengthening (no fix needed).** Fully twisted terms are never killed by any $F_\zeta$, *even with $b^t\ne0$*. For injective $\tau$ the vectors $O_Ls_t$ are pairwise orthogonal and nonzero, and the $L=\emptyset$ coefficient of $G_t(\zeta)$ is $1$.

**Magic block.** $T^{\otimes k}(\sum_Le_l)=\omega^{|L|}$, so the generating polynomial is $\prod_l(1+\omega z_l)$. ✓

The card is fine. The route file's §1.3 closing sentence ("so the vanishing must be used at weight $\ge5$") inherits the overreach discussed in §1.6 below.

### 1.4 S38643 (single frame): Correct with fixes

**Hypothesis form.** If every slice is $\propto U|\lambda\rangle$, each term's frame equals that of $U$. The normal-form Clifford $U_t$ then differs from $U$ by a monomial Clifford (permutation affine, phases $\mathbb Z_4$-quadratic). So $\langle x|t=\kappa_ti^{a_t(x)}U|\tau_t(x)\rangle$, with $\tau_t$ affine and $a_t$ a $\mathbb Z_4$-quadratic, as the card writes. ✓

**(a).** Take the inner product of $\sum_tc_t\langle x|t=W_m(x)\Psi$ with $U|\lambda\rangle$. $P_t\cap\tau_t^{-1}(\lambda)$ is a flat or empty, and a $\mathbb Z_4$-quadratic restricts to one, so $h_{t,\lambda}$ is a stabilizer function. ✓

**(c).** For $\lambda\in\mathrm{supp}\,\psi$, the nonzero $h_{t,\lambda}$ sum to $\psi_\lambda W_m\ne0$, so there are at least $\chi(W_m)=\lceil m/2\rceil$ of them (S0030). Term $t$ has $h_{t,\lambda}\ne0$ for exactly $|\tau_t(P_t)|=2^{r_t}$ values of $\lambda$. Different $\tau$-classes are orthogonal and equal ones proportional, so this count is the Schmidt rank. Double counting gives $\sum_t2^{r_t}\ge\lceil m/2\rceil|\mathrm{supp}\,\psi|\ge\lceil m/2\rceil\chi(\Psi)$. ✓ Zero coefficients only add terms, so (c) needs no $c_t\ne0$.

**Small cases.**
- $m=3$, $R$ one qubit, $U=I$, $\Psi=|0\rangle+|1\rangle$; the bound is $4$.
  - Four product terms: sum $4$ ✓.
  - $\{|e_1\rangle|0\rangle+|e_2\rangle|1\rangle,\ |e_2\rangle|0\rangle+|e_3\rangle|1\rangle,\ |e_3\rangle|0\rangle+|e_1\rangle|1\rangle\}$ (affine lines, $r=1$): sum $6\ge4$ ✓.
  - Trying to meet the bound with two $r=1$ terms, starting from $t_1=|e_1\rangle|0\rangle+|e_2\rangle|1\rangle$: the pieces force $t_2$ to have support $\{(e_2,0),(e_3,0),(e_1,1),(e_3,1)\}$, which is not affine. Consistent: the bound is a lower bound, not always attained ✓.
- $\Psi=|0\rangle$, $T=\{(|e_1\rangle+|e_2\rangle)|0\rangle,|e_3\rangle|0\rangle\}$: sum $2=\lceil3/2\rceil$, so the bound is tight ✓.
- (b): with $t_1=(|100\rangle+|010\rangle+|001\rangle+|111\rangle)|0\rangle$ and $t_2=|111\rangle|0\rangle$, $W_3|0\rangle=t_1-t_2$. The fibre at $111$ is $\{t_1,t_2\}$ ✓.

**(b): Statement defect.** The Statement allows $c_t=0$ ("$W_m\otimes\Psi=\sum_{t\in T}c_tt$", with no $c_t\ne0$), and then (b) is false. Take $T=\{t_1,t_2,t_3\}$ with
- $t_1=(|e_1\rangle+|e_2\rangle)|0\rangle$, $t_2=|e_3\rangle|0\rangle$, $t_3=|e_1+e_2+e_3\rangle|1\rangle$;
- $c=(1,1,0)$, $U=I$, $m=3$.

This is single-frame, and the fibre at the non-unit point $111$ with $\lambda=1$ is $\{t_3\}$, a singleton. The route file assumes $c_t\ne0$ (§1.0), so only the card is affected. Superseded by **S38851** (adds $c_t\ne0$; (a), (c) unchanged).

**(d) and the Description: precision.** The route file's parenthesis "all fibres singletons w.h.p." is false.
- For independent uniform $\pi,\pi'\in GL_m(\mathbb F_2)$ and fixed $x\ne0$, $\Pr[\pi x=\pi'x]=\frac1{2^m-1}$.
- So the expected number of colliding pairs at non-unit odd points is $\binom K2\frac{2^{m-1}-m}{2^m-1}\approx K^2/4$, which is large at window sizes.
- What is true, and suffices for (d), is that **every non-unit point has a singleton fibre**, w.h.p. for $4\le K\le2^{m/4}$. If all fibres at $x$ had size $\ge2$, the $K$ i.i.d. values $\pi x$ (uniform on $N=2^m-1$ points) would take at most $K/2$ values. That has probability at most $\binom N{\lfloor K/2\rfloor}(\frac K{2N})^K\le(\frac{eK}{2N})^{K/2}\le e^22^{-3m/2}$. A union bound over fewer than $2^{m-1}$ points gives at most $e^22^{-m/2-1}\to0$.
- For $K\le3$ a single collision with $c_\pi=-c_{\pi'}$ can satisfy the vanishing at a point, so "at no non-unit point" needs $K\ge4$. Window sizes are far above this.
- Fix the Description's "singleton fibres" to "a singleton fibre at every non-unit point".

The §1.4 SKETCH (collisions do not force merges) checks: every affine hyperplane of $O$ meets $E$, since an affine function constant on $E$ is constant on its hull $O$. And $\{x\in O:x_a=x_b=1\}$ avoids $E$. Fine as SKETCH.

### 1.5 S38644 (block permutations): Correct

**Re-derivation.** Convention: $(\sigma v)(y)=v(\sigma^{-1}y)$ and $\sigma e_l=e_{\sigma(l)}$.
- $\sigma s=\sum_y(-1)^{q_0(\sigma^{-1}y)+\ell_s\cdot\sigma^{-1}y}|y\rangle r_s=\sum_y(-1)^{q_0(y)+(\sigma\ell_s)\cdot y}|y\rangle r_s=Z_A^{\ell_s+\sigma\ell_s}s$. This uses that $q_0$ and $F_A$ are invariant and that permutation matrices are orthogonal. ✓
- $\sigma\Psi=\Psi$, since a permutation inside block $A$ fixes $W_m$. ✓
- $t_s$ is $\prod_l\Lambda_l(Z_A^{v_l})$ applied to $|{+}\rangle^{\otimes m}\otimes s$, with $\langle e_l|_Ct_s=\sigma_ls$. ✓
- At $x=e_a+e_b+e_c$: the three twists multiply to $Z^{\ell+\sigma_a\ell+\sigma_b\ell+\sigma_c\ell}$, so the amplitude at $y$ is $(-1)^{q_0(y)+\ell\cdot My}$. ✓
- $|My|\equiv3|y|\equiv|y|\pmod 2$, so $My\in F_A$, and $\sum_sd_s(-1)^{\ell_s\cdot z}r_s=(-1)^{q_0(z)}\langle z|_A\Psi$ applies at $z=My$. ✓
- The $|y\rangle$ components are orthogonal, and $\langle z|_A\Psi\ne0$ iff $z$ is a unit of $A$. So the sum vanishes iff $M(F_A)$ avoids the units. ✓
- If $\sigma_a(q)=\sigma_b(q)=p$, then $Me_p=e_q+e_q+e_{\sigma_c^{-1}(p)}$, a unit, and $e_p\in F_A$. ✓

The Statement allows $r_s$ to be any vector; the identity holds in that generality, while the S38414 reading needs $r_s$ stabilizer. Fine.

**Small case by hand.** $m=3$, $(a,b,c)=(1,2,3)$, $\sigma_1=\mathrm{id}$, $\sigma_2=(12)$, $\sigma_3=(13)$; $\sigma_1,\sigma_2$ agree at $q=3$.
- $Me_3=e_3+e_3+e_1=e_1$.
- The slice at $111$ has the nonzero component $|e_3\rangle_A\otimes\langle e_1|_A\Psi$. ✓
- A two-qubit check of $\sigma s=Z^{\ell+\sigma\ell}s$ ($\sigma=(12)$, $\ell=(1,0)$): both sides have amplitude $(-1)^{y_2}$. ✓

**Reading.**
- Cyclic shifts: $\sigma_a^{-1}\sigma_b$ is a nonzero shift, hence fixed-point free. $M_{012}$ is multiplication by $y^{-2}(1+y+y^2)$. $1+y+y^2$ is irreducible with primitive cube roots as roots, so it is invertible mod $y^m-1$ iff $3\nmid m$.
- When $M$ is invertible it maps $O_A$ onto $O_A$ (parity-preserving bijection), so units lie in the image whether $F_A=O_A$ or $\mathbb F_2^A$. ✓
- Two random permutations agree somewhere with probability $\to1-e^{-1}$. ✓

**Scope (Description precision, no fix required).** Proposition 5 is about one choice of twist representatives, $P'_{s,l}=Z_A^{\ell_s+\sigma_l\ell_s}$. In S38414 the representatives are only fixed modulo $\mathrm{Stab}(s)$, subject to pairwise commutation. Another admissible choice changes the weight-$\ge2$ slices (by signs from commutation with stabilizer elements) without changing the unit slices. So "the second mechanism is not free" is proved for this representative choice, which the card's "Not claimed" sentence essentially says. Suggest adding "for the $Z$-type representatives".

### 1.6 S38645 (mod-4 wall): Correct with fixes (Statement right; barrier reading not established)

**(a) by hand.**
- $(|0\rangle+i^k|1\rangle)^{\otimes m}=\sum_xi^{k|x|}|x\rangle$, and $\frac14\sum_{k=0}^3i^{k(|x|-1)}=[|x|\equiv1\ (4)]$. ✓
- For $|x|\le4$: $|x|\equiv1\ (4)$ iff $|x|=1$, so $f_4=W_m$ on $B_4$. ✓ (For $m\le4$, $f_4=W_m$.)

**Sharper: $\chi(f_4)=2$ for every $m\ge3$ (PROVED).**
- $f_4=\frac12\big(\sum_{|x|\ \rm odd}|x\rangle-i\sum_{|x|\ \rm odd}i^{|x|}|x\rangle\big)$: the bracket is $1-i\cdot i=2$ at $|x|\equiv1$ and $1-i(-i)=0$ at $|x|\equiv3$.
- Both summands are stabilizer states: the uniform state on the odd coset, and a $\mathbb Z_4$-linear phase on it.
- Lower bound: $R_If_4=W_I$ for $|I|\le4$ (all $x\subseteq I$ have $|x|\le4$), and $\chi(W_3)=2$.
- So the card's "rank $\le4$" is right but loose: $f_4$ has the **same rank as $W_3$ and $W_4$**.

**(b).** $\Pi_Bf_4=\Pi_BW_m$, so the claim is immediate. ✓ The examples in $\mathfrak M_4$ check:
- $R_I$ with $|I|\le4$;
- flat bras on $\{e_i,e_j,e_k,e_i+e_j+e_k\}$;
- controlled Paulis diagonal in $x$ followed by a bra supported in $B_4$ (they commute with $\Pi_B$).

**Which round-58 arguments transfer (key check).**

| tool | maps it uses | in $\mathfrak M_4$? | transfers to $f_4\otimes\Psi$? |
|---|---|---|---|
| S38250 Lemma C | $\langle e_i\rvert$; $F_{i,x,Q,\alpha}$ for **all** $\lvert x\rvert\ge2$ (and $x=0$) | only for $\lvert x\rvert\le4$ | only where $f_4(x)=0$ ($\lvert x\rvert\not\equiv1$ mod 4). At $\lvert x\rvert=5$: $F(f_4\otimes\Psi)=(I+\alpha Q)\Psi$, which is $0$ for $Q=I,\alpha=-1$, so the kill bound fails |
| S38251 Thm F (a)–(e) | $\langle e_i\rvert$; $\lvert x\rvert=3$, any $Q$ | yes | verbatim |
| S38252 Thm S | $\langle e_i\rvert$; $\lvert x\rvert=3$, $Q=I$ | yes | verbatim: product decompositions of $f_4\otimes\Psi$ need $\ge\frac{7(m-1)}{6m-3}\chi(\Psi)$ terms; consistent with $\chi(f_4\otimes\Psi)\le2\chi(\Psi)$ |
| S38254, S38255 | $M_{jk}$, $\langle e_i\rvert$, Pauli projectors on $R$ | yes | verbatim |
| S38332 RB | $\langle\sigma\rvert_C$ for all stabilizer $\sigma$ | no | only as generalized RB with $q_{f_4}=\Pr[\langle\sigma\vert f_4\rangle\ne0]$ (referee 08 §1.2); not computed |

So the route file's Lemma 6(c) sentence "Lemma C ... hold[s] with $W_m$ replaced by $f_4$" must read "Lemma C at points $x$ with $|x|\le4$ (more generally $f_4(x)=0$)". The card itself only cites $|x|=3$ and is fine.

**Does RB read high weights? Yes.**
- $\langle\sigma|W_m\rangle=\sum_{i:e_i\in F_\sigma}\bar\sigma(e_i)$ is a sum over $F_\sigma\cap E$ *only because $W_m$ vanishes at every other point of $F_\sigma$*, at all weights.
- The bound $\Pr[\langle\sigma|W_m\rangle=0]\le40/m$ then uses that these phases are i.i.d. uniform, which holds because $E$ is affinely independent.
- So RB uses the vanishing at all weights, through anti-concentration of the single vector $W_m$ rather than through relations among terms. The line's "never through the vanishing" is wrong as worded.
- **Witness** (PROVED). Take $\sigma=\phi_0\otimes\phi_1\otimes\phi_2\otimes\phi_3\otimes\sigma'$ with $\phi_k=|0\rangle+i^k|1\rangle$ and $\sigma'$ any stabilizer state on the other $m-4$ qubits.
  - $\langle\phi_{k+2}|\phi_k\rangle=1+i^{-2}=0$, so $\sigma\perp\phi_k^{\otimes m}$ for every $k$, and hence $\langle\sigma|f_4\rangle=0$.
  - But $\langle\sigma|W_m\rangle=\bar\sigma'(0)(1-i-1+i)+\langle\sigma'|W_{m-4}\rangle=\langle\sigma'|W_{m-4}\rangle$, nonzero for most $\sigma'$.
  - So RB's maps can be rank-preserving for $W_m\otimes\Psi$ and annihilating for $f_4\otimes\Psi$.

**Is "TG$'$ with $f_4$ for $W_m$" false for some $\Psi$, making the transfer a genuine barrier? Not known, and the evidence points the other way.**
- (R2, PROVED) For every $\Psi$ and $m\ge4$: $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)\le2\chi(\Psi)$, applying $R_I$ ($|I|=4$, then $3$) to an optimal decomposition of $f_4\otimes\Psi$.
- Hence growth under $f_4$ at $(m,j)$ **follows from** growth under $W_3$ at $(m,j)$ (TG$_3$ of S38641(d)). A $\Psi$ near-absorbing $f_4$ near-absorbs $W_3$ and $W_4$ too.
- At $j=1$, $f_4$-growth follows from $\lambda(3)>\frac12$ (§1.2), which the program's Conj S0339 predicts ($\lambda(3)\ge\frac34$).
- The one case I can settle has full growth: $\chi(f_4\otimes f_4)\ge\gamma(4,4)=4=2\chi(f_4)$ (S0350 cell list).
- So the comparison with "the regime in which magic blocks are absorbed ($\chi(T\otimes T)=\chi(T)$)" is by rank only, and misleading. $f_4$ has rank 2, like $W_3$, and contains $W_3$ and $W_4$ by admissible restriction, while growth under $W_3$ is a standing conjecture.

**What the transfer does prove.** Any argument proving TG$'$ through $\mathfrak M_4$ proves the same bound for $\rho_4(m;\Psi)\le\chi(f_4\otimes\Psi)$, hence growth under $f_4$, including at $j=1$. There that growth is open: it follows from $\lambda(3)>\frac12$, but I know no proof from proved results; I did not check whether S37700's descent transfers to $f_4$. That is a correct and useful *calibration*: weight-$\le4$ arguments must prove something open even at $j=1$. It is not an obstruction.

The headline "the vanishing at weight 3 cannot be the W-specific input; the input must be the vanishing at weight $\ge5$ or a large-$m$ scalar property" (route §1.6 Remark (3), hand-back, card Description) is **unsupported**. It would follow only if $f_4$ failed to grow the tower, and then TG$_3$ and TG$_4$ would fail too. Remark (2) (symmetric imitations fail at weight 5, SKETCH) is confirmed in a stronger form by §1.7 (R4).

### 1.7 S38646 (CG) and S38647

**Well posed.**
- $\rho_r(m;\Psi)$ is a minimum over finite sets and is finite: an optimal decomposition of $W_m\otimes\Psi$ qualifies.
- Quantifiers and constants are explicit, and the $j$-range and cap match S38190.
- The three properties stated in the Description check:
  - $\rho_r\le\rho_{r+1}$: more constraints.
  - $\rho_m=\chi(W_m\otimes\Psi)$: all $x$ are constrained, so $\Theta=W_m\otimes\Psi$.
  - $\rho_r\ge\chi(\Psi)$: apply $\langle e_1|$.

**(R1, PROVED) CG is implied by fixed-block growth.** For $r\le m'\le m$: $\rho_r(m';\Psi)\le\rho_r(m;\Psi)$, and $\rho_r(r;\Psi)=\chi(W_r\otimes\Psi)$. Hence
$$\rho_r(m;\Psi)\ \ge\ \chi(W_r\otimes\Psi)\qquad(m\ge r).$$
*Proof.*
- Let $T$ attain $\rho_r(m;\Psi)$ with $\Theta\in\mathrm{span}\,T$, and take $|I|=m'$.
- $R_I$ is admissible, $R_I\Theta\in\mathrm{span}\{R_It\}$, and $\langle x|_IR_I\Theta=\langle(x,0)|_C\Theta=W_{m'}(x)\Psi$ for $|x|\le r$. So $\rho_r(m';\Psi)\le\rho_r(m;\Psi)$.
- At $m'=r$ every $x\in\mathbb F_2^r$ has $|x|\le r$, so the constraint is $\Theta=W_r\otimes\Psi$ exactly, and $\rho_r(r;\Psi)=\chi(W_r\otimes\Psi)$. $\square$

Consequences:
- The capped TG$_{r_0}$, $\chi(W_{r_0}\otimes W_m^{\otimes j})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for $m\ge\max(m_0,r_0)$, implies CG with $r_0$.
- So **TG$_3\Rightarrow$TG$_{r_0}\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$** (the first step because $\chi(W_l\otimes\Psi)$ is nondecreasing in $l$, S38641(b)).
- At $j=1$, CG is implied by $\lambda(r_0)>\frac12$, hence by $\lambda(3)>\frac12$ ($\gamma(a,b)$ is nondecreasing in $a$).
- Also $\rho_r(m;\Psi)$ is exactly what an argument through $\mathfrak M_r$ bounds. So "CG$_r$" is the precise target of weight-$\le r$ arguments, and §1.2's correction of S38641's heuristic follows.

**(R3, PROVED) Small imitation ranks.**
- $\iota_r(m)\ge\chi(W_r)=\lceil r/2\rceil$ for $m\ge r$ (restrict to $r$ units).
- $\iota_3(m)=\iota_4(m)=2$ for $m\ge4$ (§1.6, $f_4$).

**(R4, PROVED) $\iota_5(m)\to\infty$.** For every $C$ there is $M(C)$ such that no combination of $C$ stabilizer states agrees with $W_m$ on all $|x|\le5$ when $m\ge M(C)$.

*Proof.* Let $f=\sum_{k\le C}a_ks_k$ agree with $W_m$ on $B_5$.
1. *Phase formula.* Write $s_k=\kappa_ki^{q_k}\mathbf 1_{F_k}$. On $F_k$, $q_k(y)=c_k+\sum_l\alpha^k_ly_l+2\sum_{l<l'}\beta^k_{ll'}y_ly_{l'}\pmod4$ with $\alpha^k_l\in\mathbb Z_4$, $\beta^k_{ll'}\in\mathbb F_2$. Parametrize $F_k$ affinely, write each coordinate bit as an $\mathbb F_2$-affine function of $y$, and expand with $\bigoplus z\equiv\sum z-2\sum zz'\ (4)$.
2. *Ramsey.* Colour
   - each $l\in[m]$ by $(\alpha^k_l,[e_l\in F_k])_k$, with $8^C$ colours;
   - each pair by $(\beta^k_{ll'})_k$;
   - each 5-set $S$ by $([1_S\in F_k])_k$.

   By pigeonhole, then Ramsey for graphs, then for 5-uniform hypergraphs (finitely many colours), there is $H\subseteq[m]$ homogeneous for all three, with $|H|\to\infty$ as $m\to\infty$ for fixed $C$. Take $m$ with $|H|\ge8$.
3. *Supports.* Fix $k$. If $e_l\in F_k$ for $l\in H$ (hence for all of them), $F_k$ contains their affine hull $O_H$, so it contains every weight-5 subset of $H$. If no unit of $H$ lies in $F_k$, then no weight-5 subset does: otherwise all do, and $e_1=x+y+z$ for the weight-5 sets $x=\{2,3,4,5,6\}$, $y=\{4,5,6,7,8\}$, $z=\{1,2,3,7,8\}$ (relabelled inside $H$), so $e_1\in F_k$ (a flat is closed under sums of three points), a contradiction.
4. *Phases.* With $\alpha^k$ and $\beta^k$ constant on $H$, $q_k=c_k+\alpha^k|x|+2\beta^k\binom{|x|}2$ on $F_k\cap\mathbb F_2^H$. At $|x|=1$ this is $c_k+\alpha^k$. At $|x|=5$ it is $c_k+5\alpha^k+20\beta^k\equiv c_k+\alpha^k\pmod4$.
5. So every $s_k$ takes the same value at each unit of $H$ and at each weight-5 subset of $H$. Then $1=f(e_l)=f(x)=0$, a contradiction. $\square$

The rate is the inverse of 5-uniform Ramsey numbers (iterated logarithms), useless quantitatively. But it settles the line's "cheapest next check" ($\iota_5$ bounded or not) qualitatively, and it proves the conclusion of the line's SKETCH Remark (2) without the classification of symmetric stabilizer states.

**Restatement checks of S38646.**
1. *"Strictly stronger than TG$'$; TG$'$ does not imply it."* Neither half is proved. Correct form: at least as strong as TG$'$ (S38647); no converse known. Also add (R1): CG is implied by capped TG$_{r_0}$, so it sits between TG$_{r_0}$ and TG$'$.
2. Not IR$_m$. ✓
3. The magic-block analogue is false. ✓ (This is a sanity check of non-uniformity only.)
4. S38644. ✓ (scope: $Z$-type representatives, §1.5)
5. S38643. ✓ (after the singleton-fibre precision of §1.4)
6. Uniformity. ✓
7. *Main risk: the reasoning is wrong.* $\rho_r\le\iota_r\chi(\Psi)$ ✓. But bounded $\iota_r$ would **not** make CG "likely the wrong target": by (R1), $\rho_r\ge\chi(W_r\otimes\Psi)$, and growth under the bounded-rank block $W_r$ is the conjectured $\lambda(r)>\frac12$ type of statement, not $T$-type absorption. Moreover $\iota_r(m)\to\infty$ for $r\ge5$ (R4), and $\iota_4=2$ (not "$\le4$"). Rewrite (7) as: "$\chi(W_{r_0}\otimes\Psi)\le\rho_{r_0}(m;\Psi)\le\min\{\iota_{r_0}(m)\chi(\Psi),\chi(W_m\otimes\Psi)\}$; $\iota_4=2$, $\iota_5\to\infty$ (Ramsey rate)".
8. *Calibration.* Add "implied by $\lambda(r_0)>\frac12$, in particular by $\lambda(3)>\frac12$".

Description: "Round 58's kill-count tools (S38250–S38252) read only weights $\le3$" should be "S38251, S38252 and the $|x|\le3$ instances of S38250".

Verdict S38646: **Correct with fixes** (as a conjecture: well posed and not a restatement; Description fixes 1, 7, 8). Status `stated` is right.

**S38647: Correct.**
- If $r_0\ge m$, every $x$ has $|x|\le r_0$, so $\rho_{r_0}(m;\Psi)=\chi(W_m\otimes\Psi)$. If $r_0<m$, monotonicity in $r$ applies.
- Either way $\chi(W_m^{\otimes(j+1)})\ge\rho_{r_0}(m;W_m^{\otimes j})$ for every $m$. CG then gives TG$'$ with the same $\delta,\epsilon$, already for $m\ge m_0$. The card's $\max(m_0,r_0)$ is weaker and true.
- The $j$-range and cap match S38190 verbatim, and S38191 gives S0023.
- Front matter right (`assumes: [S38646]`, `concludes: [S38190]`).

## 2 Verdicts

| card | verdict | note |
|---|---|---|
| S38640 kernel $\le\Delta$, one vector $c$ | **Correct** | (b) tautological as worded (intended for $\Theta=\sum c_tt$); consistent with S38721, which is the sharper form (no independence needed); add S38721 to `related` |
| S38641 heredity | **Correct with fixes** | heredity with constants confirmed; $\lambda(3)$ identification right (TG$_3$ at $j=1$ $\iff\lambda(3)>\frac12$, S0350); (d) unproved for $m_0<l$ ($m=2$, $l=3$), superseded by **S38850**; Description heuristic false (Theorem S); weight-$\le l$ arguments prove CG$_l$, which TG$_l$ implies |
| S38642 twist coordinates | **Correct** | fully twisted terms are unkillable by product bras even with $b^t\ne0$ |
| S38643 single frame | **Correct with fixes** | (a), (c) right, tested at $m=3$; (b) false with $c_t=0$, superseded by **S38851**; "all fibres singletons w.h.p." false, but "a singleton fibre at every non-unit point" holds w.h.p. for $4\le K\le2^{m/4}$ |
| S38644 block permutations | **Correct** | re-derived and tested at $m=3$; scope is the $Z$-type twist representatives |
| S38645 mod-4 wall | **Correct with fixes** | (a), (b) right, $\chi(f_4)=2$ exactly; Lemma C transfers only where $f_4(x)=0$; RB reads the vanishing at all weights (witness bra); the barrier reading is unsupported: $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$, so $f_4$-growth follows from $W_3$-growth; calibration, not obstruction |
| S38646 Conj CG | **Correct with fixes** (conjecture) | well posed; CG is implied by capped TG$_{r_0}$ ($\rho_r\ge\chi(W_r\otimes\Psi)$); checks 1, 7, 8 need rewriting; $\iota_4=2$, $\iota_5\to\infty$ |
| S38647 CG $\Rightarrow$ TG$'$ | **Correct** | holds already for $m\ge m_0$ |

No card is Wrong, and there is no Gap.

Status recommendation:
- S38640, S38642, S38644, S38647 may go to `refereed`.
- S38641 and S38643 should be deprecated with `superseded_by: S38850` and `S38851` respectively; the new cards may go to `refereed` once a second reader confirms.
- S38645 may go to `refereed` after the Description fixes. Its "barrier" tag should become "calibration".
- S38646 stays `stated`.

## 3 Fixes

Statements are untouched, except through the two new cards.

1. **S38641** is superseded by **S38850**.
   - (d) now concludes for $m\ge\max(m_0,l)$ and takes the capped hypothesis; (c) states that $T$ is any spanning set of $W_m\otimes\Psi$.
   - Description: replace "arguments that use boundedly many units at once prove growth under a fixed-size W block … a proof must use $\omega(1)$ units" by "arguments whose maps factor through $\Pi_{B_l}$ prove the bound for $\rho_l(m;\Psi)\ge\chi(W_l\otimes\Psi)$, i.e. CG$_l$, which TG$_l$ implies; combining many restrictions on the same terms is not a statement about one $W_l\otimes\Psi$ (Theorem S)".
   - Cite S0350, S0366, S0368 (and S0339 for the prediction $\lambda(3)\ge\frac34$).
2. **S38643** is superseded by **S38851** ($c_t\ne0$ added). Description: "singleton fibres" becomes "a singleton fibre at every non-unit point (w.h.p. for $4\le|\Pi|\le2^{m/4}$)". The route file's §1.4(d) parenthesis gets the same fix.
3. **S38645 Description.**
   - (i) $\chi(f_4)=2$, via $f_4=\frac12(\sum_{\rm odd}|x\rangle-i\sum_{\rm odd}i^{|x|}|x\rangle)$ and $R_If_4=W_4$.
   - (ii) Replace "So the vanishing at weight 3 is not the W-specific input; a proof must use…" with: "Any $\mathfrak M_4$-proof of TG$'$ also bounds $\rho_4\le\chi(f_4\otimes\Psi)$, so it proves growth under $f_4$; since $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$, that growth follows from growth under $W_3$, and it is open even at $j=1$. A calibration, not a barrier; it would become one only if a state agreeing with $W_m$ on weights $\le4$ were near-absorbed by the tower, which would refute TG$_3$ there."
   - (iii) RB "only through $\langle\sigma|W_m\rangle\ne0$" becomes "through the anti-concentration of $\langle\sigma|W_m\rangle$, which uses the vanishing of $W_m$ at all weights; RB's maps are not in $\mathfrak M_4$ (witness §1.6)".
   - (iv) Tag `barrier` becomes `calibration`; add S0339, S0350 to `related`.
4. **S38646 Description.**
   - Check (1) becomes "at least as strong as TG$'$; converse unknown; implied by capped TG$_{r_0}$ since $\rho_{r}(m;\Psi)\ge\chi(W_{r}\otimes\Psi)$".
   - Check (7) is rewritten as in §1.7 ($\iota_4=2$, $\iota_5\to\infty$; bounded $\iota$ would not make CG wrong).
   - Check (8): add "implied by $\lambda(3)>\frac12$".
   - "S38250–S38252 read only weights $\le3$" becomes "S38251, S38252 and the $|x|\le3$ instances of S38250".
5. **S38640.** Add S38721 to `related`. In (b), read $\Theta=\sum c_tt$ (Description note).
6. **S38644 Description.** Add "for the $Z$-type twist representatives; other choices modulo $\mathrm{Stab}(s)$ change weight-$\ge2$ slices by term-dependent signs".
7. **Route file `02-entangled-regime.md`.** Apply 1–4 to:
   - the Status line (vi);
   - §1.2 Reading (2) and §1.3's closing sentence;
   - Lemma 6(c) ("Lemma C" only at $f_4(x)=0$), Remarks (1) and (3);
   - §1.7, and §2 "Why this is the property" (the "$r_0\ge5$ is needed unless $f_4$ grows the tower" sentence is logically right, but $f_4$-growth follows from TG$_4$);
   - the hand-back bullets for S38641 and S38645.
8. **Proposed for carding by the coordinator** (proved in this report, not carded here because the brief limits referee cards to corrected statements):
   - (R1) $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$, hence capped TG$_{r_0}\Rightarrow$ CG;
   - (R2) $\chi(f_4)=2$ and $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)\le2\chi(\Psi)$;
   - (R4) $\iota_5(m)\to\infty$ (Ramsey).

New cards in `cards-08/`:
- `S38850-W-tower-stall-is-hereditary-under-parity-and-restriction-and-fixed-block-growth-implies-TG-prime-for-m-at-least-l.md` (lemma, proved; supersedes S38641).
- `S38851-single-frame-decompositions-with-nonzero-coefficients-are-fibrewise-collide-at-every-non-unit-point-and-have-Schmidt-mass-m-over-2.md` (proposition, proved; supersedes S38643).

## Hand-back

Referee 08 of line 02 (round 59), file `attacks/round59-bk-star/08-referee-02.md`. Every proof re-derived by hand. No Wrong, no Gap; no Bash, numerics or 2-adic depth.
- **S38640 Correct.** It is consistent with S38721: S38721(i) is the sharper form, with no independence needed. Both say that at a stall no rank-preserving admissible map collapses $T$, so a stall-form collapse statement is TG$'$. Add S38721 to `related`.
- **S38641 Correct with fixes.**
  - Heredity is confirmed with the same $\delta$ and $\Delta$: kills $\le\Delta$, and $\le l\Delta$ incomplete terms in expectation.
  - $\lambda(3)$ identification right: TG$_3$ at $j=1\iff\lambda(3)>\frac12$ (S0350; predicted by S0339).
  - (d) "same constants" is unproved for $m_0<l$ (at $m=2$ TG$'$ fails while the hypothesis holds); superseded by S38850.
  - The heuristic "bounded-unit arguments prove TG$_l$" is false (Theorem S). Such arguments prove CG$_l$, which TG$_l$ implies.
- **S38642 Correct.** Fully twisted terms are unkillable by product bras even with $b^t\ne0$.
- **S38643 Correct with fixes.** (b) is false without $c_t\ne0$; superseded by S38851. "All fibres singletons w.h.p." is false; "a singleton fibre at every non-unit point" holds w.h.p. for $4\le|\Pi|\le2^{m/4}$.
- **S38644 Correct.** Tested at $m=3$; the scope is the $Z$-type twist representatives.
- **S38645 Correct with fixes.** The headline barrier is NOT established.
  - $\chi(f_4)=2$ exactly, and $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)$, so growth under $f_4$ follows from growth under $W_3$. That is the $\lambda(3)$ type of statement, not $T$-type absorption.
  - What transfers: Theorem F, Theorem S, S38254, S38255, and Lemma C only where $f_4(x)=0$.
  - RB reads the vanishing at all weights: an explicit bra kills $f_4$ but not $W_m$.
  - So the wall is a calibration (weight-$\le4$ proofs must prove $f_4$-growth, open even at $j=1$), not an obstruction.
- **S38646 Correct with fixes** (conjecture, well posed). $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$, so TG$_3\Rightarrow$TG$_{r_0}\Rightarrow$CG$\Rightarrow$TG$'$. Check (1) "strictly stronger" is unproved. Check (7) is wrong: bounded $\iota_r$ would not make CG wrong. $\iota_4=2$, and $\iota_5(m)\to\infty$ (PROVED here by Ramsey, useless rate).
- **S38647 Correct.** It holds already for $m\ge m_0$.
- Proposed for carding by the coordinator (proved in §1.6–1.7, not carded): R1 ($\rho_r\ge\chi(W_r\otimes\Psi)$), R2 ($\chi(f_4)=2$, sandwich), R4 ($\iota_5\to\infty$).

Cards in `attacks/round59-bk-star/cards-08/`:
- `S38850-W-tower-stall-is-hereditary-under-parity-and-restriction-and-fixed-block-growth-implies-TG-prime-for-m-at-least-l.md` (supersedes S38641)
- `S38851-single-frame-decompositions-with-nonzero-coefficients-are-fibrewise-collide-at-every-non-unit-point-and-have-Schmidt-mass-m-over-2.md` (supersedes S38643)

Ids S38852–S38879 unused.
