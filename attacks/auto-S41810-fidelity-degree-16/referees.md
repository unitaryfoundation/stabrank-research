# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## 02 Referee: S43061 and S43062

Fresh-context referee, 2026-12-02. Proof read: `README.md`, section "# 01-fidelity-degree-16".

### Inputs checked

- [[S0001]]: $\chi$ is the least number of stabilizer states in a decomposition; $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, Bloch vector $(1/\sqrt2,1/\sqrt2,0)$. Submultiplicativity $\chi(a\otimes b)\le\chi(a)\chi(b)$ follows since a tensor product of stabilizer states is a stabilizer state.
- [[S0040]]: $F(\psi)=\mathrm{cap}_1(\psi)=\max_\phi\|P_{\{\phi\}}\psi\|^2=\max_\phi|\langle\phi|\psi\rangle|^2$ over single stabilizer states, for unit $\psi$. This is the $F_S$ of the README. Confirmed.
- [[S4550]]: for an abelian group $H$ of signed Hermitian Paulis with $-I\notin H$, $|H|=2^\ell$, $\|P_HT^{\otimes n}\|^2\le\cos^{2\ell}(\pi/8)$. At $\ell=n$, $P_H$ is the rank-one projector onto the stabilizer state of $H$, and every $n$-qubit stabilizer state is of this form (its stabilizer group has order $2^n$, consists of $\pm$ Hermitian Paulis and excludes $-I$). So $F(T^{\otimes n})\le\cos^{2n}(\pi/8)$ for every $n$, as used. For the $T$ of [[S0001]], $F_\phi=\frac12(1+\frac1{\sqrt2})=\cos^2\frac\pi8$, which the card states explicitly.
- [[S2301]]: $\xi=\Lambda_S^2$. The card's Statement does not define $\Lambda_S$ in words, but it is the minimal $\ell_1$ norm of coefficients over decompositions into (unit) stabilizer states, which is what Lemma 1 needs; [[S42122]] cites the same card, so the two are consistent. The minimum is attained (finite dictionary, linear program), and Lemma 1 handles an infimum anyway.
- [[S42122]]: nonzero $v$, $\chi(v)\le k$ gives $\xi(v)\le Ak^{16}\|v\|^2$, $A\ge1$, all $n\ge1$.
- [[S42123]]: same exponent $\kappa=\theta/16$ and the same tensor-power removal of $A$. Refereed twice.
- [[S41810]]: $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$. NOTE: in this worktree the card is `deprecated`, `superseded_by: S43103` (answered on 2026-12-02 from Liu-Zhou, resting on the unchecked import [[S43101]]); the successor goal is [[S43105]] ($c_T\ge0.07$). See the last section.

Constants. $\cos^2\frac\pi8=\frac{2+\sqrt2}4$, so $1/\cos^2\frac\pi8=\frac4{2+\sqrt2}=4-2\sqrt2=1.1715729$, $\theta=\ln(1.1715729)/\ln2=0.158353/0.693147=0.2284467$, $\theta/16=0.0142779>0.014=7/500$. Threshold $\theta/0.014=16.3176$. All as stated.

### S43061 (FID-16 gives c_T >= 0.014)

Step 1. [[S4550]] at $\ell=n$ gives $F(T^{\otimes n})\le2^{-\theta n}$ (checked above; hypotheses of S4550 met by every stabilizer state).

Step 2. $T^{\otimes n}$ is a unit vector, so [[S43060]] applies: $A^{-1}\chi^{-16}\le F\le2^{-\theta n}$, hence $\chi(T^{\otimes n})^{16}\ge A^{-1}2^{\theta n}$, i.e. $\chi\ge A^{-1/16}2^{\theta n/16}$. Correct.

Step 3 (removing $A$). If $\chi(T^{\otimes n_0})<2^{\theta n_0/16}$ write it as $2^{(\theta/16-\eta)n_0}$, $\eta>0$ (finite since $\chi\ge1$). Submultiplicativity gives $\chi(T^{\otimes mn_0})\le2^{(\theta/16-\eta)mn_0}$; Step 2 at $mn_0$ gives $\ge A^{-1/16}2^{\theta mn_0/16}$; contradiction once $\eta mn_0>\frac{\log_2A}{16}$. Hence $\chi(T^{\otimes n})\ge2^{\theta n/16}\ge2^{7n/500}$ for every $n\ge1$. Correct; identical in form to the refereed step of [[S42123]].

Statement vs proof: the Statement ("Assume S43060; then $\chi(T^{\otimes n})\ge2^{7n/500}$ for all $n\ge1$") is exactly what is proved, in fact with the stronger constant $\theta/16$. The `uses` list is adequate (submultiplicativity is elementary from [[S0001]]).

Minor remarks (no fix to the Statement needed):
- The Description and title call S41810 "the exact goal"; in this worktree S41810 is deprecated and answered (see last section). Suggest rewording the title to "gives chi(T^n) >= 2^(7n/500)" and saying in the Description that the value of the card is a route to $7/500$ that does not rest on [[S43101]].

### S43062 (rank-extent degree 16 implies FID-16)

Lemma 1. For unit $v=\sum_ic_i\phi_i$ with unit stabilizer $\phi_i$: $1=\langle v|v\rangle=\sum_ic_i\langle v|\phi_i\rangle$, so $1=|\sum_ic_i\langle v|\phi_i\rangle|\le\sum_i|c_i||\langle\phi_i|v\rangle|\le(\sum_i|c_i|)\sqrt{F(v)}$. Squaring and minimising, $1\le\xi(v)F(v)$. Correct. (The README writes "$1=\sum\ldots\le$"; since the sum equals the real number 1 this is fine, but inserting the modulus is cleaner.) The same inequality is recorded in [[S41480]](3) ($F_S\ge\xi^{-1}$), which could be cited as well.

Proposition 3. Unit $v$ is nonzero; take $k=\chi(v)\ge1$ in [[S42122]]: $\xi(v)\le A\chi(v)^{16}\|v\|^2=A\chi(v)^{16}$. Then $F(v)\ge1/\xi(v)\ge A^{-1}\chi(v)^{-16}$, with the same $A\ge1$, for every $n\ge1$. This is [[S43060]] verbatim. Correct.

Normalisation: [[S42122]] is homogeneous ($\xi$ scales as $\|v\|^2$), so restricting to unit vectors loses nothing; [[S43060]] is stated for unit vectors only, where $F$ of [[S0040]] is defined. Consistent.

Statement vs proof: "Assume S42122 with constant $A$; then S43060 holds with the same constant $A$" is exactly what is proved. No fixes needed.

### S43060 Description and "Where it sits"

The Statement of [[S43060]] is consistent with both reductions (unit vectors, $A\ge1$, all $n\ge1$, $F$ of [[S0040]], $\chi$ of [[S0001]]).

Checked and correct:
- "Degree $D$ gives $c_T\ge\theta/D$, above 0.014 exactly when $D<16.317$; 16 is the largest integer": $\theta/0.014=16.3176$. Correct.
- "$\Psi_2\ge F^4$ ([[S41400]](4))": S41400(4) states $F_S^{2q}\le\Psi_q$, so at $q=2$ yes. A fidelity bound $F\ge A^{-1}\chi^{-29/4}$ gives $\Psi_2\ge A^{-4}\chi^{-29}$, i.e. [[S42219]]. Correct. Conversely FID_16 gives only Renyi degree 64 (as [[S42219]]'s own Description says for S42122), and the inverse-theorem direction (pending S43020, not checkable here) loses an inexplicit factor $C_0\ge\frac14$. "Not known to be comparable" is a fair summary.
- "Kerdock multiplexer of [[S41480]](1) has $F\le\frac1s+2^{-m}$ at rank $s$": S41480(1) gives $\chi(f_{k,m})\le s=2^k$ and $F_S\le\frac1s+2^{-m}$ for every $m\ge k$. With $D<1$, $A^{-1}s^{-D}\le A^{-1}\chi^{-D}\le\frac1s+2^{-m}$ fails for large $s$ and $m$. So "no degree below 1" is correct.
- "FID_poly reaches S41800 via S42221": the direction FID_16 $\Rightarrow$ [[S42221]] needs nothing from PR 97, only $\Psi_2\ge F^4$ (degree $C=64$). Then [[S42223]] (refereed) $\to$ [[S41583]] $\to$ [[S41584]] (refereed) $\to$ [[S41800]].

Misleading or stale:
1. The goal has moved. In this worktree [[S41810]] is `deprecated`, superseded by [[S43103]] ($c_T>0.0656$, effective status proved, resting on the unchecked import [[S43101]]); the successor goal is [[S43105]] ($c_T\ge0.07$). The README "Card" section ("S41810 (goal)"), the title of [[S43061]] ("the exact goal S41810") and the first sentence of the [[S43060]] Description present S41810 as the live exact goal. They should say that S43061 gives an alternative route to $7/500$ independent of [[S43101]], and that for [[S43105]] a fidelity bound would need degree $D\le\theta/0.07=3.26$ (the Kerdock floor is 1).
2. The goal-relevant consequence is missing from the cards. FID_16 implies [[S42221]] by [[S41400]](4) alone, and [[S42221]] reaches the live goal [[S41800]] through refereed reductions. A reduction card "S43060 $\Rightarrow$ S42221" (one line, Proposition: $\Psi_2\ge F^4\ge A^{-4}\chi^{-64}$) would put S43060 on a chain to a live goal; as filed, S43060's only outgoing reduction ends at a deprecated card. The README mentions the link only through PR 97, which is unnecessary for this direction.
3. "No known family needs a fidelity degree above 1" (README, Calibration) should be checked against [[S42214]]: $v_*=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$ has rank 2 and normalised $F=\frac5{12}=1/\xi$. If $F$ is multiplicative on its tensor powers, the fidelity degree is at least $\log_2\frac{12}5=1.263$. Multiplicativity of $\xi$ on $\le3$-qubit states is cited in S42214 from Bravyi et al. (arXiv:1808.00128); my recollection is that the same paper proves multiplicativity of the stabilizer fidelity for $\le3$-qubit states on the way, but I could not check this here. Either way S42214 is the natural candidate and should be named instead of (or besides) S41480(2). This doesn't affect any card's Statement; the Description of S43060 only claims "no degree below 1", which is true.
4. "FID_16 is weaker than S42122" (README and S43060): what is proved is "implied by". "Not stronger" or "implied by, converse unknown" is more accurate.
5. Minor: [[S43062]] cites [[S42135]] for the $F\ge1/\xi$ step; [[S41480]](3) states it too and is refereed; either is fine.

### Verdicts

- S43061: Correct (wording suggestions only: the title and Description treat the deprecated S41810 as the live goal).
- S43062: Correct.

Verdicts: S43061 Correct; S43062 Correct

# 03-referee-s43063

## Referee report on S43063 (FID-16 implies SRE-poly)

Referee: fresh-context referee, 2026-12-02. Not the prover (agent D).

### 1. Cards read

S43063, S43060, S42221, S0040, S41400 (clause 4), S2305 (where S41400(4) takes $F_S$ from),
`ledger/dossiers/dossier-S42221.md`, and `README.md` section "# 01-fidelity-degree-16",
Proposition 4 and the notation paragraph.

### 2. Same F in S43060 and S41400(4)

- S43060 uses $F$ of S0040: $F(\psi)=\mathrm{cap}_1(\psi)=\max_\phi\|P_{\{\phi\}}\psi\|^2=\max_\phi|\langle\phi|\psi\rangle|^2$
  over stabilizer states $\phi$ (squared overlap).
- S41400(4) writes $F_S$ and its Description says clause (4) uses the fidelity of S2305.
  S2305 lists S0040 in `uses` and works with $\mathrm{cap}_k\le\mathcal S(k)F_S$; its proof
  step $\|P_V\phi\|^2=|\langle\phi,v\rangle|^2\le F_S(\phi)\xi(v)$ and the case $k=1$ fix
  $F_S=\mathrm{cap}_1$, the squared overlap; so does $F_S(T^{\otimes n})=\gamma^n$, $\gamma=\cos^2(\pi/8)$.
- The README notation defines $F_S(v)=\max_\phi|\langle\phi|v\rangle|^2$ explicitly.
So $F$ (S43060) $=F_S$ (S41400(4)), same normalisation (squared, not the amplitude).

### 3. Psi_2 >= F^4 for every unit vector

S41400(4) states $F_S(f)^{2q}\le\Psi_q(f)$ for every real $q\ge1$ and every unit $f$; at $q=2$
this is $F_S^4\le\Psi_2$, with $\Psi_2=2^{-n}\sum_{a,b}|\langle f|P_{a,b}|f\rangle|^4$.
Independent check: let $\phi$ attain $F_S(f)$, with stabilizer group $G=\{\sigma_PP\}$ of order
$2^n$. Then $|\phi\rangle\langle\phi|=2^{-n}\sum_{P\in G}\sigma_PP$, so
$F_S=2^{-n}\sum_{P\in G}\sigma_P\langle f|P|f\rangle\le2^{-n}\sum_{P\in G}|\langle f|P|f\rangle|
\le\big(2^{-n}\sum_{P\in G}|\langle f|P|f\rangle|^4\big)^{1/4}\le\Psi_2^{1/4}$
(power mean on $2^n$ terms, then add the remaining $4^n-2^n$ nonnegative terms).
The signs $\sigma_P$ and the phases $i^{a\cdot b}$ disappear under absolute values. Holds for
every unit vector and every $n$, as used.

### 4. Constants

FID_16: $F_S(v)\ge A^{-1}\chi(v)^{-16}$ with $A\ge1$. Both sides are positive ($\chi(v)\ge1$ for
$v\ne0$), so raising to the fourth power preserves the inequality:
$\Psi_2(v)\ge F_S(v)^4\ge A^{-4}\chi(v)^{-64}$. Constants $A'=A^4\ge1$ and $C=64>0$. Correct.

### 5. Statement answers S42221 as posed

S42221 asks for $A\ge1$, $C>0$ with $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for every unit
$f\in(\mathbb C^2)^{\otimes n}$ and every $n\ge1$, with $\Psi_2$ of S41400 and $\chi$ of S0001.
S43063's Statement gives exactly this with $A^4$ (which is $\ge1$) in place of $A$ and $C=64$,
same quantifiers (unit vectors, every $n$), same $\Psi_2$ and $\chi$. S43060 quantifies over the
same class (unit vectors, every $n\ge1$). The hypothesis and conclusion match the cards.

### 6. Chain S42221 -> S41800

`dossier-S42221.md` ("Chains to the goal") lists:
- 2 hops: S42223 (refereed) -> S41583; S41584 (refereed) -> S41800.
- 3 hops: S42223 (refereed) -> S41583; S42083 (refereed) -> S42080; S42081 (refereed) -> S41800.
Every link is refereed, so the Description's claim ("through S42223 and the refereed chain
from S41583 to S41800") is accurate. With S43063 proved, S43060 sits on a chain to S41800 whose
only unrefereed link is S43063 itself. The dossier also lists S43060 among "Open cards that
would settle it".

### 7. Remarks (no change required)

- The card writes $F$ and S41400(4) writes $F_S$; Section 2 shows they coincide. A reader
  would be helped by one clause "$F=F_S$ of S41400(4)" in the Description, optional.
- The proof is a one-line composition of a refereed clause and the hypothesis; nothing in it
  depends on the degree 16 beyond the arithmetic $4\cdot16=64$.

### 8. Verdict

Every step checks: same fidelity, $\Psi_2\ge F^4$ holds for every unit vector (verified
independently), constants $A^4$ and $64$ are right, and the Statement answers S42221 in the
form posed. The goal chain claimed in the Description is in the dossier with refereed links.

Verdict: S43063 Correct
