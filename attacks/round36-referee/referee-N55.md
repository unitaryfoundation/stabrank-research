# Referee N55 (round 36)

Cards S0586, S0823, S0831, S0980, S0988, S1620, S1622, S1680. Each verdict was written after reading the Statement and proof pointer only, without any History section or earlier referee file. No scripts run (Bash blocked); all checks are by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0586 | Correct | yes | Lemma 4.2 proves every clause: $\rho$ is injective by rank count, $\rho(L_S(V))\subseteq L_S(\rho(V))$, Nakayama both sides; slice is $F=\{x_n=0\}$. |
| S0823 | Minor | yes | Route's case (ii) mishandles constant $\lambda\ne0$ (there $L_V\ne L_B+Ru$); [[S4181]](iii) with $\gamma\in\mu_4$ repairs it. Count $r+4$ and the formula for $u$ check. |
| S0831 | Correct | yes | $e\le C_0(k+1)\log_2(2n)+1$, [[S0740]] at $T=\lceil\frac k2(e+3)\rceil+a_N$, exponent arithmetic and transfer all check. |
| S0980 | Correct | yes | Signature reading, atom list, freeness below top, and the top flatness criterion re-derived, including all half-rank cases. |
| S0988 | Correct | yes | $2=-i\varpi^2$, Lucas $c/2\equiv\binom c2$ for even $c$, [[S0821]](ii),(iii); each clause one line. |
| S1620 | Correct | yes | Direct inversion of [[S0620]]; all four clean-form estimates and the asymptotics check; bound holds even at $n=k$. |
| S1622 | Correct | yes | Digit computation mod $\pi^4$ redone independently; digits 0 to 3, carry from digit 2 is zero, consequence follows termwise. |
| S1680 | Correct | yes | Both directions of (1), the $\mu_4$ scalar argument, iterated slice claim, congruence and $B_z$ all check. |

## 2. Clauses that stand

No card is below Minor, so every clause of every card stands.

## 3. `uses` corrections

- S0586: none.
- S0823: S0101 is listed but not invoked ($L_V\subseteq L_S(V')$ is explicit generators). The pointer cites S0110, whose slip is why [[S4181]] is the right entry; already listed.
- S0831: S0041 is invoked ($\mathbf 1_{\Lambda_k}$, $D_k$) but not listed; harmless, it comes through S0740. S0828 is correctly in `assumes`, not `uses`.
- S0980: none.
- S0988: none.
- S1620: none.
- S1622: none. The sealed text names refuted S0346 for the normal form; S4200 in `uses` is the right carrier. The proof re-derives (0) to (2) itself.
- S1680: S1540 is listed but invoked for notation only ($\Phi_\varphi$ is S1320's $\Phi$). S0100's unit-entry convention is used ("$r_l$ has $\mu_4$ entries") but not listed; reachable through S1320.

## 4. Notes

**S0586.** $\dim\rho(V)\ge\chi(t|_F)$ because a stabilizer basis of $\rho(V)$ is a decomposition of $t|_F$. Generators map to unit multiples of generators or $0$, and $\rho(s)$ has entries in $\{0\}\cup\mu_4$ on $A\cap F$, so the ray representative differs by $\mu_4$. $t$ integral gives $t\in L_V$ and $t|_F\in L_{\rho(V)}$, so [[S0101]] applies on both sides. Affine bijections preserve flats and Clifford phases. $t=0$ is trivial.

**S0823.** Cases of [[S4181]], with $s_1=\tau_1\mathbf 1_A$. (i), (iv): $V'=V$. (iii), $\lambda$ constant included: $L_V=Rs_1\oplus R\tau_1\mathbf 1_{\{q=1\}}$, ladder $\le r+1$ states, $\dim V'\le r+3$. (ii), $\lambda$ non-constant: $L_V=L_B+Ru$, $u=\tau_1(1-\omega)/\varpi$. Formula for $u$ checked at the four values $(\lambda,q)$: $0$, $1-i$, $-i$, $1$. $\tau_1i^\lambda$ is a Clifford phase. Cost $1+(r+1)$, total $\le r+4$, $r\le\lfloor\dim A/2\rfloor$. **The slip:** for $\omega=i(-1)^q$ route Cor B5.2 (and the Description) says $L_V=L_B+Ru$, but there $u\equiv\varpi\cdot$unit$\cdot\tau_1\mathbf 1_{\{q=1\}}$ modulo $L_B$, so $L_B+Ru$ has index $\varpi$ in $L_V$. Repair: rescale $s_2$ by $-i$ and use (iii). Bound unchanged.

**S0831.** $M\le\binom nk\le n^k$ gives $2nM\le(2n)^{k+1}$. With $T$ as above, $\frac2k(T+1-a_N)-3\ge e+\frac2k$, so S0740's span form applies to $V'$ (Nakayama gives $e^{\min}(V',t)\le e$). For large $n$, $D_{k-1}(n)\le\frac12(n/k)^k$, so $\frac12(n/k)^k\le K(T+1)^k$ with $T+1=O_{k,C_0}(\log n)$. $K\le(nM)^C$ gives the display, with constant depending on $k,C,C_0$ only. For any $\alpha$ take $k>C(1+\alpha)$ and use [[S0303]]; $\alpha=3$ gives S0023 (its exact form; the approximate variant in S0023 is not claimed).

**S0980.** Atoms do not depend on the basis or on independence of the pieces: equal signature means all of $V$ agrees at the two points. At $(x,k)$ the nonzero pieces are $u'^k_a$ (and $u^0_a$), $B^{k-1}_j$, and $B^k_{j'}$ iff $k<L$, $x\in Z_k$. $\epsilon_k=e_j$ on $E$, so $Z_k\cap E$ is a level set. Top: for $C$ a flat union of atoms, $C\cap(E\times L)$ is $N$ or $E\times L$, so non-flat $N$ is free iff the other top atom is flat. Half-rank 0: both flat. Half-rank 1 unbalanced: small set is a codimension-2 flat. Half-rank 1 balanced: a hyperplane on which $q$ is constant forces $\mathrm{dir}H=\ker\lambda$, $\lambda\in\{\ell_1,\ell_2,\ell_1+\ell_2\}$, and $q|_H$ non-constant, checked in all three. Half-rank $\ge2$: sizes not powers of $2$, or isotropic dimension $d-r<d-1$. Description only (unsealed): "four at level 0" should be three; multiplicity is $\le3$ in S0562.

**S0988.** Example check: $A_1=A_2=\mathbb F_2^n$ gives $c/2=\mathbf 1$, $e_2=\mathbf 1$, $\rho_2=1=\chi_R$. Repeated flats are handled, since $\binom{c(x)}2$ counts position pairs. $\rho_2(e_2)\le\binom K2$: each term is a flat or empty.

**S1620.** Rank-attaining $V$ with $e'=e^{\min}(V,\mathbf 1_{\Lambda_k})\le e$ exists by definition, $\dim V=\chi$ by scaling. $D_k(T)\le\binom{T+k}k\le(T+k)^k/k!$; $N\ge(n-k+1)^k/k!$; $a_N\le k\log_2n$ since $\lceil x-1\rceil<x$ with $k!\ge2$. Even without integrality of $e$: $T_e+k<a_N+\frac k2(e+3)+k\le k(\log_2n+\frac{e+5}2)$. $T_e\ge2$, including $N=1$. Asymptotics: ceiling negligible as the term tends to infinity. Evidence values recomputed by hand at $k=3$, $e=2$: $n=100$: $N=161700$, $T=25$, $D_3=2626$, gives $62$; $n=1000$: $T=35$, $D_3=7176$, gives $23156$. Script's $a$, $T$, ceiling match the Statement.

**S1622.** Checked $s'$ gives $1,i,-1,-i$ on the four cells. $i\equiv1+\pi+\pi^2\pmod{\pi^3}$, $2=\pi^2-\pi^3$. Digit 2 coefficient $c_2=\alpha+h_0+q_0+h_1+a_2$, digit 3 coefficient $c_3=\alpha+h_0+\beta+q_0+h_1+p_0+e_0+q_1+h_2+a_3$; $\pi^2c_2\equiv0\pmod{\pi^4}$ when $c_2$ is even; subtract. $\alpha\equiv\binom{m_0}2$, $\beta\equiv\binom{h_0+a_1}2$ give the two $e_2$ terms by position pairs, matching (L2) of S4200. $H_k\subseteq A_k$ gives $a_2+h_2\equiv\#\{x\in A_k\setminus H_k\}$. Consequence: $\mathbf 1_{H_i\cap Q_i}\in\mathrm{Quad}(H_i)$ since bit 1 of a Clifford phase is quadratic; $A_k\setminus H_k$ is a flat or empty. Script digit extraction and `predicted` agree with this.

**S1680.** $W$ is $2^{k/2}$ times a Clifford, since $\mathrm{diag}\,\varphi$ is Clifford for full-support $\varphi$. Forward: $W\tilde s_l=\lambda s''$; on $\mathrm{supp}\,r_l$, $\sigma_l/\lambda\in\mu_4$, so $s'_l=(\lambda/\sigma_l)s''$ works; independence gives $\gamma_l\sigma_l=x_l$, zero allowed. Backward: $W^{-1}s'_l=\nu_l\tilde s_l$, $\sigma_l=\nu_l^{-1}$, $\gamma_l=x_l\nu_l$. Slices: S0373(2) is one qubit; induct on $k$, using $u(\cdot,0)=r_l\ne0$ and that a Pauli on ancillas shifts $z'$ and adds a sign. $b_z-c=-2\sum_{z\cdot y=1}\varphi(y)\tilde t(\cdot,y)$ is in $2\mathbb Z[i]^{2^n}$.

## 5. Flags outside the batch

- `attacks/round29-depth/11-enlargement.md` Cor B5.2 and S0823's Description still state the constant-$\lambda$ case wrongly; any other reader of that case should use [[S4181]](iii).
- S0980's Description says "four at level 0"; a level-0 point sees at most three pieces.
