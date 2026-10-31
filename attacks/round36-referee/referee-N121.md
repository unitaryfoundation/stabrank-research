# Referee N121

Batch: S0304, S0307, S0320, S0330, S0335, S0362. Judged from the public pointers under `writeup/series/` only. No private file was opened, and no card History was read before these verdicts.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0304 | Correct | yes | Every clause rederived: restriction gives $\chi(D^m_k)\le\chi(D^{2m}_m)$, the layer sum bounds $S(m)$, [[S0302]] gives $4c_T$ and the equivalence, and $D^{2m}_m\in\mathrm{Sym}_{2m}$ gives $2c_{\mathrm{sym}}$. |
| S0307 | Correct | yes | Upper half: letter counts, parity columns, $(q-1)(m-h(m))$ Toffolis all check. Lower half: Pauli test and third-moment identity recomputed; the reduction to one qubit then feeds [[S0306]]. |
| S0320 | Correct | yes | Bipartite projection, three-part edge split, $K_{ab,ab}$ tiling and the remainder-star estimate all check; the sandwich and the $o(m^2)$ equivalence follow through [[S0309]]. |
| S0330 | Minor | yes | Basis, identity and $\Omega_p$ formulas recomputed by hand and true. Sealed text leaves $L_p$ undefined and says span for contained in the span; with $L_1=X,L_2=XZ,L_3=Z$ the lift holds. |
| S0335 | Correct | yes | Finite-union argument, the bound $m|\mathcal W_r|$ on exceptional $z$, and the $\mathbb Q(i)$-forms argument for transcendental $z$ all check, including the degenerate $U=0$. |
| S0362 | Correct | yes | Base values against $2.31,3.04,4,5.26$ plus $S(n+4)\le3S(n)$ give the uniform bound; all ten table entries recomputed, and they follow from [[S0330]] and [[S0333]] without the certificates. |

## 2. Clauses that stand

Not applicable: no card in this batch is below Minor.

## 3. `uses` corrections

- S0304: none.
- S0307: [[S0305]] is reached only through [[S0306]] (Note 1b, Theorem 3); harmless, keep. The proof rests on the stabilizer $3$-design theorem (Kueng and Gross; Webb; Zhu), which is cited in the note but missing from `proofs`: add a `literature:` pointer.
- S0320: add [[S0030]], invoked for the star ranks in the last paragraph of the proof of Theorem 4 (dispensable: $\chi(W_m)\le m$ suffices there). Add [[S0300]], the only card recording Note 0, Lemma 1 (Pauli projections do not increase $\chi$), invoked in Proposition 3.
- S0330: none.
- S0335: none.
- S0362: [[S0332]] is cited but dispensable; removing it stops this card inheriting a card whose only certificates are private. [[S0335]] is cited (trivial direction, $\chi(\psi)\le S(n)$), which is immediate from [[S0300]] and also reachable through [[S0304]]: no change needed.

## 4. Notes

**S0304.**
- Restriction: pinning $m-k$ coordinates of $\delta_{2m,m}$ to $1$ and $k$ to $0$ leaves weight $k$ on the $m$ free coordinates, so $\delta_{m,k}$.
- $S(m)\le\sum_k\chi(D^m_k)$ is a union of decompositions, $m+1$ summands. $T^{\otimes m},\phi^{\otimes m}\in\mathrm{Sym}_m$.
- $4c_T$: $S(m)\le(m+1)\chi(T^{\otimes4m})$ by [[S0302]] and monotonicity of $\chi(T^{\otimes m})$ ([[S0300]]).
- Equivalence: forward $\chi(D^{2m}_m)\ge\chi(T^{\otimes m})/(m+1)$. Backward, for $t$ put $m=\lfloor(t+4)/8\rfloor$, so $8m-4\le t$ and $\chi(T^{\otimes t})\ge\chi(D^{2m}_m)\ge C2^{\epsilon(t-4)/8}$.
- Sandwich: lower side from the $(m+1)$ bound, upper side from $\chi(D^{2m}_m)\le S(2m)$ and $m^{-1}\log_2S(2m)\to2c_{\mathrm{sym}}$.
- I also rechecked the Toffoli exponent $-2ab+4abt$ and the full and half adder counts of Note 1, though [[S0302]] carries a Lean proof.

**S0307.**
- Parity: $\chi_U=1-2\pi_U$ makes $1,\pi_U$ a basis of functions on $\mathbb F_2^d$, so the $q-1$ parity weights with $\sum\mu_y=m$ determine $\mu$; the set identity for $L_\mu$ follows.
- Circuit: each register $R_U$ costs $m-h(m)$ Toffolis, and $R_U$ with all other non-digit fresh wires is erased by $(1+X)/2$. The output is $\delta_\mu\otimes\tau$. At $m=1$, $t=0$ and the bound is $\chi(\psi)\le q$.
- Count: $\mu\mapsto(\mu_y)_{y\ne0}$ is injective into $\{0,\dots,m\}^{q-1}$, giving $\binom{m+q-1}{q-1}\le(m+1)^{q-1}$.
- Moments: six permutations give $2p_a^2p_b+4p_ag$; $\kappa_n=N_n/(3D_3)$, with $\kappa_1,\kappa_2,\kappa_3=1/2,1,3$ from $N_n=6,60,1080$.
- Reduction: $p_a\ne p_b$, both positive, so the right side is nonzero; a zero or stabilizer $v_s$ kills its summand, so some $v_s$ is non-stabilizer.
- Lower bound: $\Pi^{\otimes m}$, then [[S0306]]. For $m<3$ it is trivial. I rechecked Note 1b too: the sector, $\Theta$, the AND circuit $V$, and $\Phi$.

**S0320.**
- Projection: both parities odd and total weight $2$ force $|x_A|=|x_B|=1$.
- $m=1$ of the upper bound: $\delta_{1,2}=0$, $\chi(0)=0$, and it reads $1\le1$.
- $c^*\le c^{**}/2$ is direct from [[S0309]] with $H=K_{a,b}$: $c^*_2\le\gamma(a,b)/(ab)$, and $c^*=c^*_2/2$ by [[S0301]].
- $c^*\ge c^{**}/4$ along $n=2m$, the limit existing by [[S0309]].
- Last sentence: left groups, right groups and two families of stars partition $E(K_{m,m})$; $\gamma(m,m)\le q^2\gamma(a,a)+a(m+1)$ checks, using $r<a$ and $2\lceil m/2\rceil\le m+1$.

**S0330.**
- Recomputed at each $\delta_{5,j}$: the coefficients are $1,x,x^2,x^3,x^4,x^5$, with $Xu=x|0\rangle+|1\rangle$, $XZu=-x|0\rangle+|1\rangle$, $Zu=|0\rangle-x|1\rangle$.
- $H^{\otimes5}VH|\epsilon\rangle=\frac14\sum_{|x|\equiv\epsilon}|x\rangle$, and $\binom w2$ is odd exactly at $w=2,3$, so $K_5e_1=e_2$, $K_5o_1=o_2$.
- Repair 1: $L_1=X,L_2=XZ,L_3=Z$, and for a tuple $p$, $L_p=\bigotimes_jL_{p_j}$, $\Omega_p=\bigotimes_j\Omega_{p_j}$ (Note 2e). The sealed text never defines these; the identity fixes them.
- Repair 2: "span $\mathrm{Sym}$" means contained in the span, as in [[S0300]] and in [[S0333]], whose $u_A,u_B$ are not symmetric. Read as equality the conclusion fails ($a=q=1$, $s=|00\rangle$: $o_1\otimes|0\rangle\notin\mathrm{Sym}_6$), but that is not the sealed meaning, so I record no counterexample.
- "Is a stabilizer state" means up to a nonzero scalar, here the factor $4$.

**S0335.**
- $r=S(U)-1$: every $W\cap U$ is proper, and a finite union of proper subspaces does not cover $U$. $r<S(U)\le N$, so $\mathcal W_r$ captures every decomposition of size at most $r$.
- Each $W$ holds at most $m$ curve points by Vandermonde, so at most $m|\mathcal W_r|$ exceptional $z$.
- Transcendental $z$: entries normalize to $\mathbb Z[i]$ by the canonical form, $W$ is cut out by $\mathbb Q(i)$-forms, and $\ell(\delta_{m,k})\in\mathbb Q(i)$, so every coefficient vanishes and $\mathrm{Sym}_m\subseteq W$.
- $U=0$: $S(U)=0=\chi(0)$ and the union is empty.

**S0362.**
- Bound: $S(1),\dots,S(4)=2,3,4,5$ against $2.309,3.039,4,5.264$. [[S0333]] states only $m\ge3$; $S(1)\le2$ and $S(2)\le3$ are immediate, and Note 2's proof covers $m\le5$.
- Step: $a=1,q=n-1$ in [[S0330]] gives $S(n+4)\le3S(n)$ for $n\ge1$.
- Table: $S(15..18)\le27\cdot(4,5,6,8)$, $S(19..22)\le81\cdot(4,5,6,8)$, $S(25)\le243\cdot6$, $S(30)\le729\cdot8$, which are the sealed values. No certificate enters.
- The rest: $c_{\mathrm{sym}}$ by the limit, $\chi(\psi)\le S(n)$ by definition, $n=2m$ for the middle layer, $c_T\le c_{\mathrm{sym}}$ by [[S0304]]. The sealed text claims no explicit sets, so the private pointer is not needed.

## 5. Flags outside the batch

- S0332: every value follows from [[S0330]] and [[S0333]], and $S(14)\le81$ is beaten: $S(14)\le9S(6)=72$. Its Description ("the certificates remain the base cases of the lift") is out of date. Sealed text unaffected.
- S0304, Description only: "the $(m+1)$ layers of $\mathrm{Sym}_{2m}$ restrict to the middle layer" is backwards; the $m+1$ layers of $\mathrm{Sym}_m$ are restrictions of $D^{2m}_m$.
- S0306, Description only: "with $k=\lfloor m/3\rfloor$" is not the note's choice, which is $k=\lceil(m-1)/2\rceil$ for $\chi(T^{\otimes m})\le2\chi(\psi^{\otimes3m})$.
