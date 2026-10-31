# Referee N87

Batch: S3346, S3347, S3442, S3460, S3562, S3625, S3629, S3690. Date 2026-10-30. Read-only pass, nothing run.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3346 | Minor | yes | All clauses follow from $\varpi$-residue parity on $T'(x)$. $\Omega$, $S_{\mathrm{sh}}$, $U_{\le m-1}$, $u_l$ are undefined; the pointer's reading (note) repairs them. |
| S3347 | Minor | yes | Sealed clauses differ from pointer's Theorem 3.3; the card's two-line Proof Summary proves them from S2240(1). Here $\tau_l$ means coefficient unit, clashing with the phase $\tau_l$. |
| S3442 | Minor | yes | Pointer Theorem 2.2 proves the bound. The card's own Proof section is false for large $s$; "constant 8 of S2384" is in no card; 12 is not in S2300. |
| S3460 | Wrong | no | Only the word "unique": the display alone does not determine the tuple $\hat q_{1j}$ (explicit $n=2$, $m=3$ example). All other mathematics stands. Deprecating with a one-word successor fits. |
| S3562 | Wrong | no | Part 2's explicit $\hat q_{1j}$ omits $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$; explicit $n=3$, $k=1$ decomposition has left side $0$, right side $-\frac{1+i}2$. Part 1 stands. |
| S3625 | Correct | yes | Every point of $\mathrm{Res}_3\cup\mathrm{Res}_4$ lies in a low triple flat or $\mathcal J$; S3624 and S3626 give the rest. |
| S3629 | Correct | yes | $G_j$ is cut from $F_0$ by $c_j+1$ affine equations; disjoint non-zero indicators are independent in $\mathrm{RM}(c_{\max}+1,d_0)$. |
| S3690 | Correct | yes | S2860(4) applied to $F$ gives $|F|\le2^{d_{12}-r_{12}}=2^{c-r_{12}}|B|$; then count. |

## Clauses that stand

**S3460.** Everything except the word "unique":

- Clause 1 in full, reading $\lambda_l$ as linear on $A_T$ as the pointer does. The tex asserts $r_{\lambda,\mathrm{rel}}\le\rho_T-1$ with no proof when the span runs over all of $T$; the repair is in the notes.
- Clause 2 in full.
- Clause 3: existence of the $\hat q_{1j}$ with the relation $\overline{\tau_{l_1}}\tau_{l_j}=(-1)^{\hat q_{1j}}\zeta_{1j}^*$, uniqueness for that relation (S3761), the display (S3762), and all the "In particular" claims.

**S3562.**

- Part 1 in full, with $R_k$ as defined in S3829.
- Part 2 with $\hat q_{1j}$ replaced by the function of S3761; that is S3763.
- Part 2 with the sealed $\hat q_{1j}$ at every $x$ with $\lambda_{l_1}(x)=\lambda_{l_1}(x_0)$, and on every stratum with $a=0$. This includes the final clause, values in $\{0,\pm1,\pm i\}$.

## `uses` corrections

- S3346: none.
- S3347: Proof Summary cites S3345 (status `stated`), which is not listed. Only its trivial clause 1 is needed, and that is immediate from S2240(1). Cite S2240(1) in the text; no edge needed.
- S3442: S2302 listed but not invoked for any sealed clause (its only role is a wrong citation for the diagonal L0-norm). S0001 is cited in the Statement but only `related`.
- S3460: S0047 and S2240 listed, never invoked in the Section 2 proofs.
- S3562: S2101, S2561, S2620, S2720, S2721 listed, never invoked in pointer Lemma 2.1. Not listed: S3829 for the definition of $R_k$; S3762 for the anchor formula; S3760 for the cell vocabulary. S3992 is about flats in a subcube, and S2722 is what bounds $\Lambda_k^{(\ge2)}(A_T)$.
- S3625, S3629, S3690: none.

## Notes

**S3346.** Reading used, from pointer section 1: $u_l=\tau_l$, $\Omega=\mathbb F_2^n\setminus U_{\le T_*}$, $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, $S_{\mathrm{sh}}=t^H_{\mathrm{sh}}-\mathbf 1_{\Lambda_k}$.

- With the plain shallow sum, the equality in clause 2 is off by $1$ on $\Lambda_k$. The membership is unaffected.
- $U_{\le m-1}$ occurs nowhere in the pointer. Whatever it means, it only enlarges the right side of an inclusion that already holds without it.
- The card's atom is modular, wider than the pointer's exact atom. $c_{l_j}(u_{l_j}-\zeta_ju_{l_1})\in\varpi^{-e_{\mathrm{sh}}}R$ covers that.
- The "automatic" lock holds at every $m$ with no depth floor: the same identity at $x\in\Omega_{T_m}^\circ\cap Q$ (S3694). The pointer's $\min_je_j\ge e_{\mathrm{sh}}+3$ is not needed.
- Residual points in clause 4 lie in $\Omega$ by the opening "for every $x\in\Omega\cap Q$". Off $\Omega$ the claim fails: add $\varpi^{-e}\mathbf 1-\varpi^{-e}\mathbf 1$ to the point decomposition and take a layer point.

**S3347.** At $x\in\Omega_{T(l_4)}^\circ\cap Q_{123}$, S2240(1) divided by $\tau_{l_1}(x)$ gives $\kappa_{123}+\omega c_{l_4}\in\varpi^{-e_{\mathrm{sh}}}R$ with $\omega$ a unit. So $v_\varpi(\kappa_{123})=-e_4$, and the sealed proviso is automatic. Subtracting two locks gives clause 2. For the 5-cell clause, read $\equiv$ modulo $\varpi^{e_*-e_{\mathrm{sh}}}$: a pure 5-cell point with those phases gives $\kappa_{123}\in\varpi^{-e_{\mathrm{sh}}}R$. Under clause 2's hypotheses $v_\varpi(\kappa_{123})=-e_*$, so such points do not exist. The pointer's Theorem 3.3 assumes $e_4\ge e_{\mathrm{sh}}+3$ and fixes one $\zeta_{14}$; the card needs neither.

**S3442.** Checked pointer Theorem 2.2 and tex Theorem chained-exponents (i): first-passage code cap $(2s)^{4r-6}$; terminal cap $2s\frac{4^{r-1}-1}3$ by near-orthogonality plus S2382's single-state bound; $B(t)\le\max(b_{\mathrm{term}},D+4B(t-r))$ at every support codimension; hence $\log_2b_s<(4r-6)L+2s/r\le4\sqrt2\sqrt{sL}-2L$ for $r_0>1$, that is $s\ge9$. For $s\le10$ use $\frac{4^s-1}3$.

- The card's `## Proof` is not this. It uses $4^{s-1}$ and needs $2s-2+(4r-6)L\le4\sqrt2\sqrt{sL}-1$, false at $s=100$ ($198$ against about $155$).
- Its Case 2 range "$2\le s\le6$" should be $2\le s\le8$.
- Normalization: the card's $\|g\|_2^2$ is $\sum_x|g(x)|^2$, as its $s=1$ case shows; the pointer's is $\mathbb E|g|^2$ with a normalized state. Mixing them fails by $2^n$.
- $\Lambda_{\mathrm{DC,fs}}$ is defined nowhere. Read as $\ell_1$ norm over $D\ket{+^n}$, the equality is a tautology (tex eq. for $A_v$), and $\chi_{\mathrm{diag}}=\mathrm{fs}$.

**S3460.** Counterexample to "unique". $n=2$, $k=1$, $T_*=0$, $A_1=A_2=A_3=\Lambda_1$, $\lambda_l=0$, $\tau_1=\tau_3=(-1)^{x_1}$, $\tau_2=1$, $(c_1,c_2,c_3)=(-1,1,1)$. The sum is $1$ on $\Lambda_1$. Take $T=H$, $a=0$, $x_0=(0,1)$, so $\eta_0=\zeta_{12}^*=\zeta_{13}^*=1$. At $x=(1,0)$ the display reads $-1=1-2(\hat q_{12}(x)+\hat q_{13}(x))$. So $(\hat q_{12},\hat q_{13})=(x_1,0)$ and $(0,x_1)$ both satisfy it, both of degree $\le1$ and vanishing at $x_0$; only the first satisfies the relation. Self-attack: non-minimal is legal. For distinct pieces, put $l_3$ on $\{x_3=0\}\subset\mathbb F_2^3$ and correct with point pieces at $000,110,001$; nothing changes. The pointer's uniqueness is for the relation, which the sealed text dropped.

Repair of $r_{\lambda,\mathrm{rel}}\le\rho_T-1$ ($\lambda_l$ linear). If $\ell_j=\lambda_{l_j}\oplus\lambda_{l_1}$, $j\in J$, are independent, a primitive $R$-relation among $\tau_{l_1},\tau_{l_j}$ ($j\in J$) reduces mod $\varpi^2$, where signs vanish. Comparing points whose parity vectors differ at $j$ gives $\varpi\mid b_j$; then mod $\varpi$ gives $\varpi\mid b_1$. Contradiction. With affine $\lambda_l$ and constants counted, $\tau_2=i\tau_1$ breaks the chain, so the linear reading is required.

**S3562.** Checked Part 1 by De Morgan, S2560(2), and S2722(1) and (3) with Vandermonde. For Part 2, on $A_{T,a}$, $\overline{\tau_{l_1}}\tau_{l_j}=\text{const}\cdot(-1)^{q_{l_j}\oplus q_{l_1}\oplus a_j\lambda_{l_1}}$, so the sealed formula drops a term. I derived this before opening S3761, whose Description agrees.

Counterexample. $n=3$, $k=1$, $T_*=1$, $A=\{x_3=0\}$, $c=\frac{1-i}2$:
$$\mathbf 1_{\Lambda_1}=c\,i^{x_1}\mathbf 1_A+c\,i^{x_2}\mathbf 1_A-(1-i)\mathbf 1_{\{000\}}-(1+i)\mathbf 1_{\{110\}}+\mathbf 1_{\{001\}}.$$
Values: $000$: $(1-i)-(1-i)=0$; $100$, $010$: $c(1+i)=1$; $110$: $2ic-(1+i)=0$; $001$: $1$. Here $H=\{l_1,l_2\}$, $\kappa_l=1$, $\lambda_{l_j}=x_j$, $q_{l_j}=0$, $U=\{000,110,001\}$, $\Omega_T^\circ=\{100,010\}$, all with $a_2=1$. With $x_0=100$, $x=010$: sealed $\hat q_{12}\equiv0$, so the left side is $0$; the right side is $\frac12(\bar i-1)=-\frac{1+i}2$.

Self-attack: re-basing at $x_0$ makes $a=0$ and the formula true, but the law is claimed for a fixed $\lambda$ across all strata, and $a\ne0$ only exists in such a representation. This one is S3760's, and the tex's linear normal form on $A\ni0$. Disclosure: one grep hit showed a line of this card's History after I had this counterexample.

**S3625.** $d\ge T_3+2$ is the only part of the hypothesis on $d$ used for the inequality; $d\ge T_4+3$ is unused but harmless. Second claim: each contributing $Q$ has $\dim A_Q\le T_4+3$ (S3626) and $\mathcal J\subseteq\bigcup_QA_Q$. I re-derived S3626 from $e\le e_{\mathrm{sh}}+4$ and $\dim A_{Q,a}\ge\dim A_Q-3$.

**S3629.** $G_j\subseteq F_0$ by S2940(3). One parity equation is new, since those inside $S$ hold on $F_0$. $c_j$ is meaningful only if $F_0\cap A_{l^{(j)}}\ne\emptyset$; otherwise $G_j=\emptyset$ and the first claim is vacuous.

**S3690.** Also checked the Description's $\mathbb F_2^4$ example: three planes, $10$ points, pairwise meeting at $0$.

## Flags outside the batch

- S2384's sealed text bounds $|g(x_0)|^2$ only; the $\Lambda_{\mathrm{fs}}$ terminal bound S3442 uses is in the tex theorem, not on that card.
- Tex proof of chained-exponents (i): "for $s\ge7$, $r_0\ge1$" is false ($r_0<1$ at $s=7$); harmless, since $s\le10$ is handled directly.
- S3563 reports $1573/1573$ for the nullvector law; the sealed $\hat q_{1j}$ fails at $a_j=1$, so check what its script computes.
- S3380(2) carries the same nullvector law per S3763; check its $\hat q_{1j}$.
- S3346 clause 4: "Open Problem 1 of Report 33" does not occur in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md`.
- Sealed headings of S3460 and S3562 still cite refuted S2622, S2981, S3182; their content lies in S2621, S3762, S3992.
