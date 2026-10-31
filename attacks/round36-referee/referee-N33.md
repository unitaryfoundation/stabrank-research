# Referee N33 (round 36, new cards)

Date 2026-10-30. Referee: N33.

Cards: S3973, S3977, S4026, S4030, S4040, S4080, S4081, S4117.

Independence. All eight verdicts below were written from the sealed Statement, the route or note, and the `uses` cards, before any referee file was opened. Reading a card file showed its short creation lines in History; I read no referee verdict there. Referee files that are proof pointers (X2, X4, N01, N05) were opened only after this table was on disk, and section 6 records what they changed.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3973 | Correct | yes | Chain: $S=T$; $S=T_{\mathrm{red}}$ by S3971(3); $\mathcal W_{\mathrm{phan}}\subseteq\mathrm{Rel}$ gives $\rho_T(F)\le|T|-\dim\mathcal W_{\mathrm{phan}}$. Zero criterion: $F\ne\emptyset$ forces $\rho_S(F)=0\iff S=\emptyset$. |
| S3977 | Correct | yes | $\rho=1$: unit times nonzero constant. $\rho=2$: $\psi$ non-constant, zeros are one level set of $\psi$; split on $\lambda$ non-constant or constant, Reed-Muller degree 2 gives $2^{d-2}$. |
| S4026 | Correct | yes | $\zeta_{12}=-1$ under normalization, S4080(2) gives anti-alignment; identity is algebra; strict ultrametric with $c_{l_3}\tau_{l_3}$ at $x$ gives $v_\varpi(c_{l_1}-c_{l_2})=-e_3$. |
| S4030 | Correct | yes | S2621(2) minus two quarter-terms; union bound; averaging; flat-closure gives codim $\ge1$. Case $L=\emptyset$ checked. |
| S4040 | Correct | yes | Off the right side every active piece is high and every active deep piece is full-support, so $g_{\mathrm{full},F}^{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)-\text{shallow sum}$. |
| S4080 | Correct | yes | Clauses 0-5 recomputed from S2240(1), S2400(1); exponent $(1+s)/2$ in 4(b) confirmed by $(1-si)/(1+i)$; $e_3=e_{\mathrm{sh}}+1$ case of clause 3 holds since $e_1-e_{\mathrm{sh}}=3$. |
| S4081 | Correct | yes | Full table of $\alpha$ recomputed: $\delta=2$ gives $(e_1,e_3)=(2,0),(3,1),(4,2),(1,-1)$; $\delta=1$ gives $(1,0),(2,1),(3,2)$. Matches sealed range and caps. |
| S4117 | Correct | yes | Clause 1 direct from S2342(2) at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ plus S2240(2); clause 2 by containment; clause 3 is S4060 with $e=e_{\mathrm{cut}}+2$, whose $T$ equals sealed $T_*$. |

## 2. Clauses that stand

No card is below Minor: every clause of every card stands.

## 3. `uses` corrections

| id | invoked but not listed | listed but never invoked |
|---|---|---|
| S3973 | none | none |
| S3977 | none | none |
| S4026 | none | none |
| S4030 | none | none |
| S4040 | none | S2880: no conclusion of it is used; it supplies setting only, which S3797 already carries in its own `uses`. S0001: notation only. Harmless; drop S2880 if the coordinator wants the edge exact. |
| S4080 | none | none |
| S4081 | none | none |
| S4117 | none | S4080: no step of the proof reaches it. Clause 1 needs S2342(2) and S2240(2); edges are deep 2-cells at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$; the 3-cell bullet has its hierarchy as a hypothesis. |

## 4. Notes

**S3973.**
1. Third term: the route's RREF step is right, and shorter still, $\mathcal W_{\mathrm{phan}}\subseteq\mathrm{Rel}(T,F)$ and $\dim\mathrm{Rel}(T,F)=|T|-\rho_T(F)$ give $\rho_T(F)\le|T|-\dim\mathcal W_{\mathrm{phan}}$, so the third term is not below the first.
2. $T_{\mathrm{red}}=\emptyset$: $\rho_\emptyset(F)=0$ by S3970, and the chain reads $\rho_{\mathrm{eff}}=0$, consistent with $g_T^H|_F\equiv0$.
3. The route's proof never writes out the zero criterion; the card's Description does, and it is two lines. $\tau_l|_F$ has no zero and $F\ne\emptyset$, so $\rho_S(F)=0\iff S=\emptyset$, whose span is $\{0\}$. The second equivalence is the definition of Rel.
4. The false inclusion $I_F(T)\subseteq T_{\mathrm{red}}$ of the same route theorem is not in this card.

**S3977.**
1. $\rho=2$ forces $d\ge1$. At $d=1$ the bound reads $\ge\frac12$, and one point of non-vanishing exists, since $\psi$ is non-constant.
2. $\lambda$ non-constant: $\psi\in\{\pm\omega\}$ on one hyperplane and $\{\pm i\omega\}$ on the other, so $\{\psi=\zeta\}$ lies in one, and the other has $2^{d-1}$ points.
3. $\lambda$ constant: $\{\psi\ne\zeta\}$ is the support of $q\oplus b$, non-zero of degree $\le2$, or all of $F$ if $\zeta\notin\{\pm\omega'\}$.
4. $-\hat c_1/\hat c_2\in\mu_4\iff\hat c_2/\hat c_1\in\mu_4$, so the sealed exception is the right one.
5. S3972 reread: a zero coefficient would give a smaller minimiser. Its proof holds, and only $I$ and non-zero $\hat c$ are used here.

**S4026.**
1. Under normalization $u_1\equiv u_2\equiv1\pmod{\varpi^3}$, so $\zeta_{12}=-1$. S4080(2) applies: $e_1\ge e_{\mathrm{sh}}+4$.
2. $(c_{l_1}-c_{l_2})\tau_{l_1}(x)+c_{l_3}\tau_{l_3}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ by S2240(1) and $-e_3<-e_{\mathrm{sh}}$; one point suffices, and the hypothesis gives one.
3. $K$ is undefined in the sealed chain S2400, S2401, S4026 (route 06 section 1.1 has $K=\mathbb Q(i)$). The identity holds for every complex $c_0$, so no reading fails.
4. The sealed setting cites refuted S2401: only its first sentence, repeated in S4080, and `uses` has S4080. No change needed.
5. Description's count $\lfloor\delta/3\rfloor$ checked at $\delta=3,5,6$; it is not sealed.

**S4030.**
1. $L\ne\emptyset$: $\lceil\log_2(4|L|)\rceil\ge\log_2(4|L|)$ gives $|L|2^{T_*}\le\frac142^{d-3(m-1)}$. $L=\emptyset$: the term is $0$ and the conclusion is stronger. Strictness comes from $D_k(d)<\frac142^{d-3(m-1)}$.
2. $U_T^H\ne\emptyset$, so $H\setminus T\ne\emptyset$ and $\log_2|H\setminus T|$ is defined.
3. $A_T\cap A_l=\emptyset$ contributes $0$ (codim $\infty$). The convention is not sealed, but a non-negative value keeps the sum bound, and the partner is found among the non-empty terms, so it has finite codimension.
4. $A_{T'_l}=A_T\cap A_l$: $T\cup\{l\}\subseteq T'_l$ gives $\subseteq$, the definition of closure gives $\supseteq$.
5. Upper end: $3(m-1)+1=3m-2$ and $|H\setminus T|\le M$.
6. A $T$ with $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$ is automatically flat-closed, so the parenthesis is consistent.

**S4040.**
1. At $x$ off the right side, an active $l$ with $\dim(A_l\cap F)\le T_*$ is in $L(F)$, excluded; so all active $l$ have $\dim A_l>T_*$, that is, $l\in H$.
2. An active deep $l$ not in $F_{\mathrm{full}}^{\mathrm{deep}}(F)$ is then in $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, excluded. Every $l\in F_{\mathrm{full}}^{\mathrm{deep}}(F)$ is active on $F$.
3. So $\mathbf 1_{\Lambda_k}(x)=g_{\mathrm{full},F}^{\mathrm{deep}}(x)+\sum_{\text{shallow active}}c_l\tau_l(x)$, and shallow means $e_l\le e_{\mathrm{sh}}$. Route line 216 is this proof.
4. Neither $\dim F>T_*$ nor the value of $T_*$ is used beyond the notation of S3797, and neither is the normalization.

**S4080.**
1. Clause 0: $u_2\zeta_{12}\equiv-u_1\pmod{\varpi^3}$; the three valuations follow from $v_\varpi(2)=2$, $v_\varpi(1\mp i)=1$. This profile is all that clauses 2 to 4(a) need.
2. Clause 2: $\delta\ge3$ gives $e_1\ge e_{\mathrm{sh}}+4$, both other terms lie in $\varpi^3R$, and only $\omega=\zeta_{12}$ has valuation $\ge3$.
3. Clause 3 at $e_3=e_{\mathrm{sh}}+1$: $e_1-e_{\mathrm{sh}}=3$, and $\varpi^2u_3\omega_{13}$ has exact valuation $2$, so the sum has valuation exactly $2$.
4. Clause 4(b): $u_1(1-si)+\varpi u_3\omega_{13}\equiv0\pmod{\varpi^3}$; $(1-si)/(1+i)=-i\equiv i$ at $s=1$ and $1$ at $s=-1$, which is $i^{(1+s)/2}$.
5. Local test at $s=1$: $u_1=1$, $u_2=-i$, $\zeta_{12}=-i$, $\omega_{12}=1$, $u_3=1$, $\omega_{13}=i$: $1-i+(1+i)i=0$; sealed form gives $i+i=2i\equiv0$, while exponent $(1-s)/2$ would give $1+i\not\equiv0$.
6. N01's example, $s=-1$: $\zeta_{12}=i$, $\omega_{12}=\omega_{13}=1$, $u_3=-1$; sealed form gives $1+\kappa_3\in\{0,2\}\equiv0$.
7. $\kappa_j$ is fixed only up to sign modulo $\varpi^2$; the clause holds for either choice, since $2\equiv0$.
8. Containments: a point of $A_{123}\setminus\mathcal X$ has deep active set exactly $T$, so it is in the cell. Clause 5 is read off clauses 2 to 4(a).

**S4081.**
1. Clause 1: $z_j=\varpi^{e_1}c_{l_j}\tau_{l_j}(x_0)$ sum to $0$; the count of units among them is even, so it is $2$, and $v_\varpi(z_1+z_2)=v_\varpi(z_3)=\delta$.
2. Clause 2: $c_{l_1}\tau_{l_1}(x_0)(1-\eta)=-c_{l_3}\tau_{l_3}(x_0)\ne0$ with $\eta\in\mu_4\setminus\{1\}$, so $\delta=v_\varpi(1-\eta)$. At $\delta=2$ every outside-layer cell point gives the same $\eta=-1$, and the fixed ratio $c_{l_3}/c_{l_1}$ fixes $\omega_{13}$.
3. Clause 3: $\alpha=(1-\eta')-\beta\xi$, $\beta\in\{2,1-s_0i\}$, $\xi\in\mu_4$, $e_1=v_\varpi(\alpha)$, $\alpha\ne0$.
4. $\delta=2$: $\eta'=1$ gives $v=2$; $\eta'=-1$ gives $\alpha=2(1-\xi)$, $v\in\{3,4\}$ ($\xi=1$ excluded); $\eta'=\pm i$ gives $v=1$.
5. $\delta=1$: $\eta'=\pm1$ gives $v=1$; $\eta'=\pm i$ gives $\alpha=a-\beta\xi$ with $a,\beta\xi\in\{\pm1\pm i\}$, $\beta\xi\ne a$, so $v\in\{2,3\}$.
6. N01's example ($c_1=\frac{-1+i}2$, $c_3=1-i$): $e_1=1$, $e_3=-1$, and $c_3=-2c_1$ agrees with clause 2. The sealed range contains it.

**S4117.**
1. Clause 1, direct. Put $e_{\mathrm{sh}}=e_{\mathrm{cut}}$. An edge is a non-empty deep 2-cell, so S2342(2) gives equal depth, $\tau_{l_2}=-\tau_{l_1}$ on it, and difference in $\varpi^{-e_{\mathrm{cut}}}R$. Paths give $\tilde c_l\in\varpi^{-e_{\mathrm{cut}}}R$ on a component.
2. At $x$ off $U_{\le T_*}\cup\mathrm{Ov}_3$: deep active set has size $0$ or $2$ (S2240(2)). Size $2$ with one piece in $H_{\ge e_{\mathrm{cut}}+3}$ forces both there (equal depth), so they form an edge and $c_{\mathrm{root}}(\tau_{l_1}+\tau_{l_2})=0$. Otherwise no touched piece is active.
3. Clause 2: each cell is off $U_{\le T_*}\cup\mathrm{Ov}_3(H_{\ge e_{\mathrm{cut}}+1})$. Last bullet: S4081(3) gives $e_3\le2$, so $l_3\notin H_{\ge3}$.
4. Clause 3: S4060 with $e=e_{\mathrm{cut}}+2$ has $T=a_N-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil=T_*$, and $\dim A_l>T_*$ on $H$. Off $U_{\le T_*}\cup E_{\mathrm{ov}}$ a point is off $\mathrm{Ov}_3$.
5. $e_j$ in clause 2 is not defined in the sealed text; read $e_j=-v_\varpi(c_{l_j})$ as in S4081. $\mathrm{Ov}_3$, $h$, $\varpi$, $R$ come from cards in `uses`. No effect.
6. Parenthetical route: S2640 assumes all of $H_{\mathrm{deep}}$ normalized, the card only $H_{\ge e_{\mathrm{cut}}+3}$. Normalizing the rest changes no valuation, and those pieces are untouched.
7. $c_l=0$ is allowed by the sealed text; such $l$ lies in every $H_{\le m}$, with $\tilde c_l=0$. No step is affected.

## 5. Flags outside the batch

- W2-L note, section S4026-S4028, cites S2401(2), (3), (4) by number. S2401 is refuted only in its clause 4 second bullet, so those steps run; re-point to S4080 if the note is edited.
- S4117's Description says "S2401, S2402 are now S4080, S4081", but only S4081 is used; see section 3.
- Route 44 Theorem 1.2(2), first bullet, still states $I_F(T)\subseteq T_{\mathrm{red}}$ inside the file that S3973 points at; S3972 records it as false.

## 6. Pointer referee files

Opened after the table above was written, because the list names them as proof pointers: N01 (all), N05 (all), X2 (S2883 section), X4 (S2622 section).

- N01 agrees with my S4080 clause 3 at $e_3=e_{\mathrm{sh}}+1$, exponent $(1+s)/2$, and the $\alpha$ table of S4081.
- N05 agrees with my S4117 clause 3. Its list of cards invoked by S2643 has no S2401, which agrees with dropping S4080.
- X2 and X4 agree on S4040 and S4030.

No verdict changed. I did not open R17, R18, route 47, or any other referee file in `attacks/round36-referee/`.
