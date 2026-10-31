# Referee N97

Round 36, batch N97. Cards S3500, S3501, S3504, S3505, S3506, S3507, S3508, S3510. Proof pointer for all: `attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md`, Sections 1, 3, 4. Each verdict was reached before reading any History or referee file.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3500 | Correct | yes | $a\cdot Ba=0$ on Alt; $E^{(j_0,l)}a=e_l+a_le_{j_0}$ gives $n-1$ independent vectors in $a^\perp$; fibres of a surjective linear map are equal. |
| S3501 | Overclaimed | no | Claim 3 omits the hypothesis that the Dicke state lies in the span of the $s_l$, and $k$ is unbound. The route proves only the span of the $H^{\otimes n}D_Bs_l$. Claims 1, 2 and the inequality hold. |
| S3504 | Correct | yes | Averaging gives $\mathbf{1}[x_J=\mathbf{1}_J]$; $q_B$ splits with cross term $2\,\mathbf{1}_J^TBy$. All three claims rechecked, including $r=k$, $r>k$, $r=n$. |
| S3505 | Correct | yes | Factorisation over $K_J\oplus W_J$, indicator on $K_J^\perp=\mathrm{col}(M_{J,J})$, Gauss modulus $2^{\rho_J/2}$ and phase in $\mu_8$ all rechecked; codimension is the rank of $M_{J,\bar J}$ modulo $\mathrm{col}(M_{J,J})$. |
| S3506 | Minor | yes | Evaluation at $z=0$ and the norm argument are right. The second half of Claim 3 needs the scope $[z^J]\hat\tau\ne0$ inherited from Claim 2; the route states it, the card leaves it to "In particular". |
| S3507 | Minor | yes | Formula rechecked by completing the square, also for $t_l>0$. Claim 2's "non-degenerate quadratic form" must mean $(Q_l+B)$ on $\widetilde U_l$, not $Q_l$. |
| S3508 | Correct | yes | $A_l$ is a disjoint union of the subflats, so $H_u^{\otimes n}D_Bs_l=\sum_\kappa\hat\tau_{l,\kappa}$, and the $\kappa$ factors are global phase times $(-1)^{z\cdot\kappa}$. Counting is then immediate. |
| S3510 | Correct | yes | Duality on $\mathcal Z_0$ gives $z^T(M^{(1)}-M^{(2)})z'=u_1^T(Q_2-Q_1)u_2'$ with $u_1,u_2'\in W$; rank at most $r_{12}+2\,\mathrm{codim}\,\mathcal Z_0$. Full-rank case is the inverse-difference identity. |

## Clauses that stand

**S3501.** Claim 1. Claim 2, reading $Q_0$ as any symmetric matrix with $Q_0a\in b(a)+U^\perp$ on $U$. In Claim 3: the inequality $\sum_l2^{t(H^{\otimes n}D_B|s_l\rangle)}\le2M+M_{\mathrm{real}}-1\le3M-1$; the statement that the $H^{\otimes n}D_B|s_l\rangle$ lie in the span of that many full-support stabilizer states; $F_{B,k}(z)\in\mathbb Z$ for $B\in\mathrm{Alt}_n(\mathbb F_2)$; and the Dicke embedding under the added hypothesis $|D^n_k\rangle\in\mathrm{span}\{|s_l\rangle\}$.

## `uses` corrections

- S3500: none.
- S3501: S2321 is listed but never invoked: $\mathrm{Alt}_n$ needs S3500, and the count $2^t=1+\sum\mathbf 1[Ba=b]$ is in S2322's Description, which is in `uses`. Add S3502 if the Dicke clause is kept, for $F_{B,k}$.
- S3504: none. The route credits S2320 for the splitting of $q_B$; it is not there, and it is elementary.
- S3505: none.
- S3506: none. S1481 is context only.
- S3507: none. S2322 supplies only $D_B$ and $t$.
- S3508: none. S2324 supports only the parenthetical comparison.
- S3510: none.

## Notes

**S3500.** Every step checks. Also $a\cdot(e_l+a_le_{j_0})=a_l+a_l=0$, so the vectors do lie in $a^\perp$.

**S3501.** Checked: $D_BX^aD_B^\dagger\propto X^aZ^{Ba}$ since $q_B(x\oplus a)-q_B(x)=q_B(a)+2x^TBa$, so $2^t=\#\{[a,b]\in S_0:Ba=b\}$; only $a=b=0$ survives with $a=0$. Linearity of $f$ also follows from commutation, $a\cdot b'+a'\cdot b=0$. Both case counts and the strict inequality check. $n=1$ is outside S3500 but trivial ($\mathrm{Alt}_1=0$; the formula holds).
Defect: sealed Claim 3 says "for any $M$ stabilizer states ... embedding $H^{\otimes n}D_B|D^n_k\rangle$". Nothing ties the Dicke state to the $s_l$, $k$ is never quantified, and route Theorem 1.2 has no such clause. If $k$ is read universally the clause fails: $n=5$, $k=1$, $M=1$, $|s_1\rangle=|0^5\rangle$, $M_{\mathrm{real}}=1$ would put $H^{\otimes 5}D_B|W_5\rangle$ in a span of 2 stabilizer states, so $\chi(W_5)\le2$ by Clifford invariance, against $\chi(W_5)=3$ (S0030).
I do not record Wrong: with $k$ unbound the clause has no complete reading, that reading is one nobody intends, and the proof is not at fault. Under README rules this is `deprecated`, not `refuted`. One-line fix: add "if $|D^n_k\rangle\in\mathrm{span}\{|s_l\rangle\}$". The clause is then immediate from $H^{\otimes n}D_B|D^n_k\rangle=\sum_lc_lH^{\otimes n}D_B|s_l\rangle$.

**S3504.** Checked $q_B(x\oplus y)\equiv q_B(x)+q_B(y)+2x^TBy$ directly from $x\oplus y=x+y-2x\circ y$. $\Delta_J$ and $q_B$ are defined only in the route; the meaning is unambiguous.

**S3505.** Checked by hand on $n=2$, $\phi=2z_1z_2$, $J=\{1\}$: $\rho_J=0$, $R_J=1$, support $z_2=1$, modulus 1. $\nu_J$ is defined only modulo $K_J^\perp$, which is harmless since the test is membership in $\mathrm{col}(M_{J,J})=K_J^\perp$. "Single stabilizer state" is also immediate because $\Pi_J^{(-)}$ is a product of Pauli projectors. The block classification (1-dimensional $\langle1\rangle$, 2-dimensional alternating) confirms $\mu_8$; the linear term is absorbed by a shift.

**S3506.** Checked on $n=1$ for $\phi\in\{0,2z,z\}$: coefficients $0,-2,i-1$, valuations $\infty,2,1$, as predicted. The first half of Claim 3 holds unconditionally. Second half, read alone with $v_\varpi(0)=\infty$, fails for $n=2$, $\phi(z)=z_2$, $M=\mathrm{diag}(0,1)$, $J=\{1,2\}$: $[z^J]\hat\tau=i-1-i+1=0$ with $M_{J,J}\ne0$. Route Corollary 3.3 has "and $[z^J]\hat\tau\ne0$". Claim 3 opens "In particular" after Claim 2's "Whenever $[z^J]\hat\tau\ne0$", so I read the scope as inherited and record Minor. Repair: append "and $[z^J]\hat\tau\ne0$". No user may infer non-vanishing from $M_{J,J}\ne0$.

**S3507.** With $A=G^T(Q+B)G$, $\chi(v)=\tilde\psi(Gv)$ and $c=A^{-1}G^Tz$, the shift $v\mapsto v\oplus c$ gives $\sum_vi^{\chi(v)}(-1)^{(G^Tz)\cdot v}=i^{-\chi(c)}\sum_vi^{\chi(v)}$, so the bilinear form is $GA^{-1}G^T$, diagonal included. Hand checks at $t=1$: $n=2$, $\phi=0$, $B=e_1e_1^T$, with $\widetilde U=\langle e_1\rangle$ and with $\langle e_1+e_2\rangle$, match the formula. $M^{(l)}$ depends on the chosen complement, which the card allows. Claim 2 read with $Q_l$ fails for $n=1$, $Q=0$, $B=[1]$, so it must be read with $Q_l+B$, as the route says. Script Test 5 tests only $t_l=0$ and never compares the formula with an actual Walsh transform; the hand proof carries the card.

**S3508.** The bound needs the $\tau_j$ to be the subflat states of S3507, which is one valid form of S2322's "expansion in characters", and the card names them $\tau_{l,\kappa}$ with $G_l$. $M^{(j)}$ means the form of the piece containing $j$, with $j=1$ in piece $l=1$.

**S3510.** For $w\in\widetilde U_l$, $w^T(Q_l+B)M^{(l)}z=w^Tz$ follows from $M^{(l)}=G_lA_l^{-1}G_l^T$. The preimage of $W$ under $M^{(l)}$ has codimension exactly $\tilde d_l-d_{12}$ because $\mathrm{im}\,M^{(l)}=\widetilde U_l$. The form on $\mathcal Z_0\times\mathcal Z_0$ factors through $(Q_2-Q_1)|_W$. The route's first attempts are abandoned; the final block is complete. Sanity case $W=\widetilde U_1=\widetilde U_2$ gives $r_{12}$, as it should. "Invariant under every $B$" applies to those $B$ meeting the hypothesis $\widetilde U_1=\widetilde U_2=\mathbb F_2^n$.

## Flags outside the batch

- S3515 Claim 3 restates S3506 Claim 3: check that it keeps the scope $[z^J]\hat\tau\ne0$.
- S3516, S3519, S3747 list S3501 in `uses`: if S3501 gets a successor, they need re-pointing.
- Route line 43: "0 if $\mathrm{diag}(M_{J,J})\notin\mathrm{col}(M_{J,J})$" never fires, since the diagonal of a symmetric $\mathbb F_2$ matrix lies in its column space. Card S3505 has the right test.
- Route Section 3.2 credits S2320 for a splitting identity that S2320 does not contain.
- Script Test 3 covers only $|+^n\rangle$; Case B of S3501 has no run behind it, only the hand proof.
