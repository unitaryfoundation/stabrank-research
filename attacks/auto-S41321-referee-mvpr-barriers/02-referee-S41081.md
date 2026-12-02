# Referee report: S41081

Card: `ledger/cards/S41081-continuous-norm-and-code-merging-barriers-for-mod-r-point-rank-corrected.md`
Proof sources: `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` (Prop. 1.6), `attacks/round62-dicke-beyond-32-25/18-referee-14.md` (Sec. 2.6).

Cards read (Statements): S0001, S0004, S0030, S0040, S2300, S40689, S40800 (and S40803's title).
Proof read: file 14, Section 1.4 (Proposition 1.6, first carded as S40925); file 18, Section 2.6.

## Clause (a)

1. **$\chi(\Psi_\varepsilon)\ge 2r$.** $W_{4r+2}=\varepsilon^{-1}(\Psi_\varepsilon-|0^{4r+2}\rangle)$, so
   $\chi(W_{4r+2})\le\chi(\Psi_\varepsilon)+1$. Scaling does not change $\chi$, and S0030 at $n=4r+2\ge 1$
   gives $\chi(W_{4r+2})=2r+1$. Hence $\chi(\Psi_\varepsilon)\ge 2r$ for every $\varepsilon>0$. Correct.
2. **Distance.** $\delta_{0^w}\otimes\Psi_\varepsilon=\delta_{0^w}\otimes|0^{4r+2}\rangle+\varepsilon\,\delta_{0^w}\otimes W_{4r+2}$.
   The second summand is orthogonal to the first, and $\|W_{4r+2}\|_2=\sqrt{4r+2}$ for the
   unnormalized indicator. The distance to the line is exactly $\varepsilon\sqrt{4r+2}$. Correct, and the
   card makes "unnormalized" explicit, as it must be for this constant.
3. **Approximate rank.** By S0040, $\chi_{\varepsilon'}(\psi)=\min\{M\ge1:\mathrm{cap}_M(\psi)\ge 1-\varepsilon'^2\}$.
   $\mathrm{cap}_1(\hat\Psi_\varepsilon)\ge|\langle 0^{4r+2}|\hat\Psi_\varepsilon\rangle|^2=1/(1+(4r+2)\varepsilon^2)$, which is
   $\ge 1-\varepsilon'^2$ once $\varepsilon^2\le\varepsilon'^2/((4r+2)(1-\varepsilon'^2))$ (any $\varepsilon$ if $\varepsilon'\ge1$).
   So $\chi_{\varepsilon'}(\hat\Psi_\varepsilon)=1\le r$ for $\varepsilon\le\varepsilon_0(\varepsilon',r)$. Correct; the order of quantifiers
   ("for every $\varepsilon'$, once $\varepsilon$ is small enough") is the one proved.
4. **"$1\le r$ middle term, $|S_F|=0$".** The approximant $\delta_{0^w}\otimes|0^{4r+2}\rangle$ is one stabilizer
   state on $F\cup R$ with $\dim\pi_F(\mathrm{supp})=0$. Correct.
5. **Barrier sentence.** What is proved: for every $r\ge1$ and every fixed $\varepsilon'>0$ there is $\Psi$ with
   $\chi(\Psi)\ge 2r$ and $\chi_{\varepsilon'}(\hat\Psi)\le r$. So the conclusion "$\chi_{\varepsilon'}(\hat\Psi)\le r$" never
   contradicts the hypothesis "$\chi(\Psi)\ge 2r$", and a mechanism whose only contradiction is that one
   cannot give any lower bound on $|S_F|$. If $\varepsilon'$ were allowed to depend on $\Psi$ (below its
   distance to rank-$r$ vectors), the example would not apply. The parenthetical "without
   target-specific approximate-rank lower bounds on $\Psi$" excludes exactly that case, so the sentence
   says no more than the example shows. Note: for this $\Psi_\varepsilon$, S40920(a)-type exact arguments
   still force $|S_F|\ge r+\lceil d/2\rceil$, which is why the barrier only covers approximation-only
   mechanisms, as stated.

Verdict on (a): Correct.

## Clause (b), operator bound

Re-derived. Let $H$ be the signed stabilizer group of $\mathcal C_a$ and $U:=X_F(H)\le\mathbb F_2^w$ (a subspace,
since $X$-parts of a group form a subspace). For $u\in U$ pick $P_u=\sigma X_F^uZ_F^{z}\otimes Q_R\in H$.
For $v\in\mathcal C_a$, $P_uv=v$ gives $v(x+u,\cdot)=\pm\sigma'(-1)^{z\cdot x}Q_R\,v(x,\cdot)$, so
$\|v(x+u,\cdot)\|_2=\|v(x,\cdot)\|_2$ ($Q_R$ unitary). Hence $\|v(x,\cdot)\|^2=2^{-\dim U}\|v|_{x+U}\|^2$.
Every $|w\rangle\in\mathcal S_{\mathrm{small}}$ is supported on $P_{\mathrm{small}}\times\mathbb F_2^{n_R}$ with
$|P_{\mathrm{small}}|\le\sum_s|\pi_F(\mathrm{supp}\,s)|\le r2^B$. Cauchy–Schwarz:
$|\langle w|v\rangle|^2\le\|w\|^2\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|^2\le\|w\|^2\,|P_{\mathrm{small}}|\,2^{-\dim U}\|v\|^2\le r2^{B-d_{\mathrm{eff}}}\|w\|^2\|v\|^2$.
(The coset bookkeeping is: $\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|^2=\sum_C|P_{\mathrm{small}}\cap C|2^{-\dim U}\|v|_C\|^2$ and
$|P_{\mathrm{small}}\cap C|\le|P_{\mathrm{small}}|$.) Taking sup over unit $w\in\mathcal S_{\mathrm{small}}$ and $v=P_{\mathcal C_a}x$ gives
$\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal C_a}\|_{\mathrm{op}}\le\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$.
Edge cases: duplicates in $S_{\mathrm{small}}$, $n_R=0$, $U=0$ (bound then $\ge1$, trivially true) all fine.
Small check: $w=1$, $n_R=0$, $\mathcal C_a=\mathbb C|+\rangle$ ($U=\mathbb F_2$, $d_{\mathrm{eff}}=1$), $S_{\mathrm{small}}=\{|0\rangle\}$
($r=1,B=0$): $\|\Pi P\|=|\langle 0|+\rangle|=2^{-1/2}=\sqrt1\,2^{(0-1)/2}$, so the bound is attained. Correct.

## Clause (b), R^3 example

$u_1,u_2,u_3$ are unit vectors; $\langle u_1|u_3\rangle=0$; $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$ (such $\theta$
exist: $\theta\in(0,\arcsin\frac15]$); and
$\cot\theta(1,0,0)-\csc\theta(\cos\theta,0,-\sin\theta)-(0,0,1)=(\cot\theta-\cot\theta,\,0,\,1-1)=0$. Correct.

Scope of the "does NOT bound" sentence. With $\mathcal S_{\mathrm{small}}=\mathrm{span}\,u_1$, $\mathcal A_{\mathrm{mid}}=\mathrm{span}\,u_2$,
$\mathcal A_{\mathrm{fat}}=\mathrm{span}\,u_3$, both norm inequalities hold ($0\le\epsilon$, $\sin\theta\le\frac15$), and adding
$\lambda(\cot\theta u_1-\csc\theta u_2-u_3)=0$ to any decomposition leaves the sum unchanged while
$\|v_{\mathrm{fat}}\|$ changes by $|\lambda|$; so the two inequalities by themselves imply no bound on $\|v_{\mathrm{fat}}\|$ in
terms of the total. That is what the sentence asserts ("bounding X and Y does NOT bound Z"), and the
example proves it. It does not show that an actual S2300 merging of stabilizer clusters realizes
this configuration; I checked that the naive realization with 1-dimensional codes is impossible
(a stabilizer state in the span of two orthogonal stabilizer states has overlap $0$, $2^{-1/2}$ or $1$
with each, never in $(0,\frac15]$), so a realization would need larger codes. The Statement does not
claim a realization, so this is a remark, not a defect. The undefined symbols $P_{\mathcal A_{\mathrm{mid}}}$,
$P_{\mathcal A_{\mathrm{fat}}}$ (projectors onto the merged mid/fat code spans) are only used in this
abstract sentence, so the abstract reading is the operative one.

Verdict on (b): Correct.

## Clause (c)

Notation: $L:=\log_2(2a)$, $S:=\sqrt{32KL}$, $s=\lfloor S\rfloor$, $q=\lceil(D^*+1)/s\rceil$.

1. **$q+1\le K$.** $S\ge\sqrt{32\cdot4\cdot3}=\sqrt{384}>19.5$, so $s\ge19$. $q<(D^*+1)/s+1\le(a-1)/19+1\le(K-1)/19+1$,
   and $(K-1)/19+2\le K$ iff $18K\ge37$, true for $K\ge4$. So $q+1<K$, in particular $q+1\le K$ and at
   least one term sits at $a-1$. Also $q\ge1$. Correct.
2. **Profile well-formed.** $(q-1)<(D^*+1)/s$ gives $d_{(q)}=(q-1)s\le D^*$; $d_{(q+1)}=D^*+1\le a-1$; the
   sequence is nondecreasing, in $[0,a-1]$, and has $K-q-1$ entries equal to $a-1$. Correct.
3. **Which $r$ are constrained.** $d_{(r)}\le D^*$ iff $r\le q$ ($d_{(q+1)}=D^*+1$, and $a-1>D^*$ since
   $D^*\le a-2$). Gaps: $s$ for $r\le q-1$; $D^*+1-(q-1)s\le s$ for $r=q$ (as $D^*+1\le qs$).
4. **Gap inequalities.** For $r\le q$:
   $S-\sqrt{32(K-r)L}=\sqrt{32L}\,r/(\sqrt K+\sqrt{K-r})\le\sqrt{32L}\,q/(\sqrt K(1+\sqrt{1-q/K}))$.
   Now $q/K<1/19+1/K\le 1/19+1/4<1/2$, so the denominator exceeds $\sqrt K(1+1/\sqrt2)$; and
   $\sqrt{32L}\,q<\sqrt{32L}(a-1)/s+\sqrt{32L}\le\sqrt K\cdot\frac{S}{s}+\sqrt{32L}$ (using $a-1<K$), with
   $S/s<S/(S-1)\le19.6/18.6<1.055$ and $\sqrt{32L/K}\le\sqrt{32\log_2(2K)/K}\le\sqrt{24}$ ($L\le\log_2(2K)$, and
   $\log_2(2K)/K$ decreases for $K\ge2$). So the difference is $<(1.055+4.899)/1.707<3.49<8\le2\log_2(2K)+2$.
   Hence $s\le S<\sqrt{32(K-r)L}+2\log_2(2K)+2$ for every constrained $r$. And $d_{(1)}=0$ satisfies the
   first inequality. This matches file 18's derivation (its "$20/19$" is my $S/s$ bound). Correct.
5. **Numerical spot checks.** $a=K=4$, $D^*=2$: $s=19$, $q=1$, profile $(0,3,3,3)$, only $r=1$
   constrained, gap $3$. $a=K=10^6$, $D^*=a-2$: $L\approx20.93$, $S\approx25880$, $q=39$,
   $S-\sqrt{32(K-39)L}\approx0.5$. Layer-2 example of file 18 ($a=10^6$, $K=10^{7.2}$, $D^*=31547$):
   $S\approx1.03\times10^5$, $q=1$, profile $(0,\,31548,\,a-1,\dots)$, fine. All consistent.
6. **One-dimensional $V$.** $V=\mathrm{span}\{1^a\}$ has $C(V)=[a]$, so $|C(V)|=a\ge a-1$. Correct.

7. **The closing sentence "Thus [[S40689]] alone does not bound average coordinate support".**
   This is the part I cannot accept as proved. S40689 has two layers: its main inequality
   ($|\{t:\dim P_t>D_1\}|\ge E'(w,w-d)$ for every admissible empty shell) and the "in particular"
   consecutive-gap law, which is the lossy consequence obtained by inserting only the known lower
   bound $E'\ge E_\infty(d)\ge d^2/(32\log_2(2d))$. The card checks the profile only against the gap
   law. Inside its ladder the shells $((r-1)s,\,rs-1]$ are empty, have $\Delta=s-1$,
   $d\approx S-3\log_2K$, and only $K-r\le K$ fat terms; the main inequality then needs
   $K-r\ge E'(w,w-d)$ with $d\approx\sqrt{32K\log_2(2a)}$. $E'$ and $E_\infty$ are not known to be that
   small. For instance, if $E_\infty(d)\ge d^2/(10\log_2(2d))$ (an open possibility; nothing in the cards
   I read excludes it, and file 18 notes the known constructions all have $K\ge d^2$), then at $K=a$
   and large $a$ the requirement fails: $d^2\approx32K\log_2(2K)$ and $\log_2(2d)\approx\frac12\log_2K$
   give $E\approx6.4K>K$. So the step-$s$ profile is not shown to be compatible with S40689 as a theorem,
   and "S40689 alone does not bound ..." does not follow from it. The one-dimensional example does not
   close this either: the card builds no configuration with the dimension and $|I_t^A|$ data of S40689
   that has large coordinate support.
   The non-implication is very likely true, and the repair is short. Either (i) weaken the sentence
   to "the consecutive-gap law of [[S40689]] alone does not bound ...", or (ii) use the step-1
   ladder $d_{(j)}=j-1$ ($1\le j\le D^*+2$), $d_{(j)}=a-1$ ($j>D^*+2$). There every admissible shell has
   $D_0\le D^*$, and $D_0+1\le D^*+1$ is an occupied dimension, so the main inequality holds
   vacuously. The gap law holds with gaps $1$, and when $K\ge2a$ at least $K/2$ terms have
   $P_t=O_A$, which has coordinate support $A$. (One would still need to assign $|I_t^A|$ and $g$ so
   that $D^*$ is the S40689 threshold. The card already treats $D^*$ as a free parameter, so this
   matches its own level of abstraction.)

Verdict on (c): every displayed arithmetic claim is Correct. The final non-implication sentence has a Gap.

## Summary

- (a): Correct, constants exact ($\varepsilon\sqrt{4r+2}$ for the unnormalized indicator, $\chi\ge 2r$ via S0030,
  $\chi_{\varepsilon'}=1$ via S0040). The barrier sentence is limited to approximation-only mechanisms, and
  the example proves exactly that.
- (b): Correct. The operator bound is re-derived and is attained in a 1-qubit case. The $\mathbb R^3$
  identity is exact. The "does NOT bound" sentence is an abstract non-implication about the two norm
  inequalities, which the example proves. No realization by actual S2300 clusters is claimed, and none
  is given.
- (c): Every arithmetic claim is correct: $q+1\le K$, the bridge profile, all gap-law inequalities with
  margin $3.49<8$, and $|C(\mathrm{span}\{1^a\})|=a$. The closing "Thus S40689 alone does not bound
  average coordinate support" is not established: the profile is checked against S40689's lossy
  gap-law corollary only, not its main $E'(w,w-d)$ inequality, which could fail for the step-$s$
  ladder if $E_\infty(d)$ is of order $d^2/\log d$ with a constant larger than $1/32$. Fix: say
  "the consecutive-gap law of S40689", or switch to the step-1 ladder (main inequality then vacuous,
  $\ge K/2$ terms equal to $O_A$ when $K\ge 2a$).

Verdict: Gap (clause (c), final sentence: the non-implication for S40689 as a whole is inferred from a profile checked only against its consecutive-gap corollary, not its main E'(w,w-d) inequality)
