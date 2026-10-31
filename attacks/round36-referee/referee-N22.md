# Referee N22 (round 36, new cards)

Date 2026-10-30. Batch: S4011, S4015, S4017, S4019, S4020. Proof pointers: `attacks/round35-repair/W2-L-note.md`, sections 0, s4011, s4015, s4017, s4019, s4020; route 46 Theorems 3.1 and 4.2 (`attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`) read as second pointers.

Procedure note. I opened no referee file and no author's report, and judged from the Statement and the note. Reading each card whole did put its History on screen before the verdict. On these five cards it holds only re-pointing lines (Z1, Z2, Z5, Z7), no verdict. The History of `uses` cards S2781, S2820, S2400, S2621 was also on screen, with N-referee verdicts on those cards; I re-derived what I rely on from S2781 and did not rely on those verdicts.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4011 | Correct | yes | Three ranges of $m$ checked; S2781(2),(3), S2303(2) say what is cited; support inclusion follows from S2621(1); $\tilde r_\lambda\le\rho-1\le m-1$ gives $b^*(T,F)\le b^*(m)$. |
| S4015 | Correct | yes | Pivot coordinates vary on $F$, so avoid the $r_1(T)$ one-coordinates; injection into the radius $k-r_1$ ball; union bound, cell exponent and monotonicity of $d^+$ re-derived. |
| S4017 | Correct | yes | Hierarchy, parity and the three mod $\varpi^3$ cases recomputed from (F1), (F2); $\Phi_{123}$ matches in each; (A) is RM distance, (B) follows from $\Phi_{123}|_F\equiv0$ and the lock. |
| S4019 | Correct | yes | Top multiplicity is even, so 2 or 4, giving exactly I, II, III; each lock recomputed mod $\varpi^2$ at $\Omega_T^\circ$ and extended by affinity; type III $e=1$ non-vanishing follows on the hull. |
| S4020 | Correct | yes | All constants of $\Phi_T$ recomputed by case, with small numeric checks; (B) bits verified; the second linear lock at $\delta\ge2$ re-derived, giving degree 5. |

## 2. Clauses that stand

Every card is Correct: all clauses stand.

## 3. `uses` corrections

- S4011: nothing wrong. S2303, S2781, S4010 are all invoked. S2621(1) is invoked in substance ($g_T^H=\mathbf 1_{\Lambda_k}$ on $F\setminus\mathcal P_T$), reached through S4010; adding it is optional.
- S4015: S4090(1) carries the bound. S2820 is listed and cited, but the note's argument is the direct pivot count and does not need S2820(3); removable, harmless.
- S4017: S4080 is listed but not invoked by the note: section 0 derives $e_1=e_2>e_3$ directly from (0.1). Removable. Its citation of S2784(2) is an aside.
- S4019: S2400 is listed but not invoked: section 0 proves the multiplicity directly and only compares with S2400, S2401(1), S2683. Removable.
- S4020: nothing wrong. S4010, S4019 are both invoked.
- S4017, S4020: Reed-Muller minimum distance is invoked in (A). It is classical and no card states it; I grepped `ledger/INDEX.md` and the card titles.

## 4. Notes

**S4011.** $m=1$: $c\tau$ is nowhere zero. $m=2$: if $g|_F$ takes both a zero and a non-zero value, the zero set is one relative-phase atom: a subset of a hyperplane if $\tilde\lambda$ varies, a quadric $\{\tilde q=\beta\}$ if not, so density at most $\frac34$. $m\ge3$: $P_T^{\ne0}|_F$ is a sum of atom indicators of degree at most $2(\rho-1)+\tilde r_\lambda$, then RM distance; or $g|_F$ is a combination of $\rho$ $\mathbb Z_4$-quadratic phases, then S2303(2), whose statement I took as sealed. A point of $F\setminus\mathcal P_T$ lies in $C_T^H\setminus U_{\le T_*}$, which gives the cell exponent. $b^*(T,F)$ depends on the basis (flag 1), but the clause holds for every choice.

**S4015.** $\pi_I|_F$ is a bijection, so each pivot coordinate takes both values and is not constant $1$. Thus $y\in F\cap\Lambda_k$ has pivot weight at most $k-r_1(T)$; $r_1(T)\le k$ since $x_0$ has weight $k$. Union bound over $(H\setminus T)\cup L$, then the definition of cell exponent ($F\subseteq F_*(T)\subseteq A_T$). $D_j(d+1)=D_j(d)+D_{j-1}(d)\le2D_j(d)$ gives the threshold for every $d'\ge d^+$. Corner $r_1=k$: $F_*(T)=\{x_0\}$, $d'=0$, fine.

**S4017.** (F1) checked on all four values of $(a,q)$: the two cases with $a=1$ differ from the truth by $-2\varpi$, valuation 3. $\tilde\lambda$, $\tilde q$ are the unique bits of $i^a(-1)^q$; the constant of S2781(1) is absorbed by $i\cdot i^{a}=i^{a\oplus1}(-1)^{a}$, so $\deg\tilde q\le2$ survives. Modulo $\varpi^3$ at a zero: $\delta=1$ gives $q_2\oplus a_3=0$; $\delta=2$ gives $q_2=0$; $\delta\ge3$ gives $q_2=1$. Checks with $r_j=0$, $e=(2,2,1)$: $(\rho_2,\rho_3)=(i,-1)$ and $(-i,i)$ both have $\Phi_{123}=0$. Degree 3 in (B) is the atom indicator $(1\oplus a_3\oplus\alpha)(1\oplus q_3\oplus\beta)$. (A) at $\dim F\le1$ is immediate.

**S4019.** At $x\in\Omega_T^\circ$ the left of (0.1) has valuation $e_1$, or $e$ in III. I: $e_3\ge2$, $e_1\ge3$, $\delta_4\ge2$. II: $\varpi^\delta(\rho_3+\rho_4)\in\varpi^2R$. III: $\sum_j\rho_j\equiv(a_2+a_3+a_4)\varpi$ modulo $\varpi^2$, and the left side is $\mathbf 1_{e=1}\varpi$. The relations are affine, so they hold on $F_*(T)$. In III at $e=1$ the relation at $y$ gives $\varpi\overline{\tau_{l_1}}g_T^H(y)\equiv\varpi$, so $g_T^H(y)\ne0$. Example: $\rho=(1,i,1,-1)$ has parity 1.

**S4020.** I: $\delta=1$ gives $q_2\oplus a_3\oplus\mathbf 1_{\delta_4=2}$; $\delta=2$ has $\delta_4\ge3$ and gives $q_2$; $\delta\ge3$ gives $q_2\oplus1$. II: $(1\oplus q_2)\varpi^2+\mathbf 1_{\delta=1}(a_3\oplus a_4)\varpi^2$ for all $\delta\ge1$. III, $e\ge2$: $(a_2+a_3+a_4)\varpi\in\{0,2\varpi\}$ dies, leaving $q_2\oplus q_3\oplus q_4$.
Checks, $r_j=0$, listing $(\rho_2,\rho_3,\rho_4)$ at an exact zero of (0.1): $e=(3,3,2,1)$, $(i,i,-1)$; $e=(2,2,1,1)$, $(1,-1,i)$ and $(-1,1,-1)$; $e=(4,4,2,1)$, $(1,-1,1)$; type III, $(1,-1,-1)$ and $(i,-1,-i)$. All give $\Phi_T=0$.
Second lock: $e_1\ge3$ at $\delta\ge2$ forces $\rho_2=\epsilon$ on $\Omega_T^\circ$, so $w$ is a constant. I: $w\in R^\times$ and $a_3$ is fixed modulo $\varpi^2$. II: $w\in\varpi R$ and $a_3\oplus a_4$ is fixed. With $a_2$, $q_2$ constant on $F$ this leaves one affine bit and $(q_3,q_4)$.

## 5. Flags outside the batch

1. S2781, S4010 item 3: $\tilde r_\lambda(T,F)$, hence $b^*(T,F)$, depends on the chosen basis. On a line, $\tau=(1,(-1)^x,i^x)$ has $\rho=2$, with $\tilde r_\lambda=0$ for basis $\{1,(-1)^x\}$ and $1$ for $\{1,i^x\}$. All bounds hold for each choice; a user quoting a value must fix one.
2. S4010 item 5 cites S2781(1) for every $l_j\in T$ on $A_T$ without the constant $\tilde\kappa_l$; S2781(1) covers basis elements only. Harmless: it follows from the form in S3760 and the absorption identity in the S4017 note.
