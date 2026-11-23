# Line 10: shared moves at the top of the window (round 59, wave 2)

Status: DONE. **No move of width $O(1)$ with kernel $\ge c_0g/m$ was found, and none is excluded; PBIL and TG$'$ are not proved.**
- PROVED:
  - PBIL's hypothesis can be weakened to a partial-block stall, $f(c)<(1+\eta)g$ (PBIL$_\eta$ $\Rightarrow$ TG$'$), so the stall toolkit holds at every stage.
  - Normal form: every width-two move is a twisted pair relation $\{v_{00}=\lambda Pv_{11}\}$, i.e. a pair-supported part plus the fixed space of a twisted slice transfer.
  - Unit-slice conservation: all restriction-type kernels share one budget, which is full for $W$ (parity choice) and empty for $T\otimes T$, and averages exactly the PBIL scale.
  - Group moves on $r$ block qubits aggregate at most $2^{r-1}-1$ R5 kill sets. Cluster certificates therefore need width $\ge\log_2(g/m^2)+O(\log\log)$ (and $\log_2(g/m)$ at the top of the window), and generator-wise certificates fail at every width.
- At the top of the window the only known lower bound on any move kernel is $1$ per stage.
- OPEN: PBIL$_\eta$ (smallest), SML$^{\rm loc}$ (bounded width).
- Ids S38980–S38986; S38987–S39019 unused. NORM-BASED only through certificate thresholds (S38986 item 5).

## 0 Inputs read

- Round 59: `00-brief-wave2.md`, `00-brief.md`, `README.md` (full); `05-referee-04.md` (full, §1.2 and §1.6 in detail); `01-linear-merge-law.md` (full); `07-referee-01.md` (full); `03-choice-of-decomposition.md` (full); `06-referee-03.md` §0–§1.4 (operator lemma fixes, kill form needs $Y^\Sigma_P$); first 40 lines of `04-calibration-adversary.md`.
- Cards in full: `cards-05/S38760`, `S38761`, `S38762`, `S38763`.
- Round 57: `02-increment-law.md` (full: Lemma D0, Theorem D, move lemma, SM, S37704); `06-referee-02b.md` (full: S37850–S37853; cumulative certificate cap S37853, kill bound S37852, $\Lambda(N)\ge24\sqrt N$); `README.md`.
- Ledger: `INDEX.md` rows 1–12 and 2500–2545; cards [[S35821]], [[S37384]] in full; `TEMPLATE.md`.
- Not read: the card files of S38190, S37382, S37383 and the round-58 files. S38190 (TG$'$) is used exactly as restated in S38763, S38726 and referee 05 §1.6; S37382 (closure) only through its INDEX title and S37853.
- Method: pure reasoning, hand computation only. No Bash, no code, no numerics, nothing 2-adic. NORM-BASED only where marked (through S37384/S37853 thresholds).

## 1 Claims

### 1.0 Setting and notation

- $\Psi=W_m^{\otimes j}$ on $R$, $g=\chi(\Psi)$; the partial block $C$ has $c$ qubits; $\Phi_c=\Psi\otimes W_c$, $f(c)=\chi(\Phi_c)$, $W_c=\sum_{a\in C}|e_a\rangle$ unnormalized. Lemma D0 (S37700): $f$ is nondecreasing, $f(c)\ge g$, $\Phi_c$ vanishes where $|x_C|\ge2$.
- A **move of width $r$** at $c$: a set $S\subseteq C$, $|S|=r$, and an admissible map $M$ from the qubits of $\Phi_c$ to those of $\Phi_{c-r}$ ($S$ removed) with $M\Phi_c=\kappa\,\Phi_{c-r}$, $\kappa\ne0$ (the class of S38762). For a span $V$: $\ker_V M=V\cap\ker M$. By LC (S38600) $\dim\ker_VM\le\dim V-f(c-r)$; on an optimal span this is $\le f(c)-f(c-r)\le\lceil r/2\rceil g$ (the last step: $W_c=W_{c-2}|00\rangle+|0\rangle(|01\rangle+|10\rangle)$, as in S37852).
- **Parity correction.** $\Pi^{\rm odd}_{D}=\frac12(I-Z^{\otimes D})$ for a set $D$ of qubits. It is a Pauli projection (admissible) and fixes $W_{|D|}$. If $\Pi^{\rm odd}_{C\setminus S}M'\Phi_c=\kappa\Phi_{c-r}$ for an admissible $M'$, then $M=\Pi^{\rm odd}_{C\setminus S}M'$ is a move, and $\ker_VM\supseteq\ker_VM'$.
- **Parity choice (PROVED).** $\Pi^{\rm odd}:=\prod_B\Pi^{\rm odd}_B$ over $B=C$ and the $j$ blocks of $\Psi$ fixes $\Phi_c$. By S38680(4) it maps every optimal span $V$ to an optimal span $\Pi^{\rm odd}V$, and $\ker_{\Pi^{\rm odd}V}M$ has the dimension of $\ker_V(M\Pi^{\rm odd})$. So WLOG every vector of $V$ is supported on odd weight in every block. Call such spans **parity-projected**.
- **Slices across a pair.** For $a\ne b\in C$, $C'=C\setminus\{a,b\}$, write $v=\sum_{x\in\mathbb F_2^2}|x\rangle_{ab}\otimes v_x$ and $s_x(v)=v_x$. For $\Phi_c$: $s_{00}\Phi_c=\Phi_{c-2}$, $s_{01}\Phi_c=s_{10}\Phi_c=\Psi\otimes|0^{C'}\rangle$, $s_{11}\Phi_c=0$.
- **Partial-block stall:** $f(c)<(1+\eta)g$; then $\Delta_c:=f(c)-g<\eta g$, and S38609(a) applies to $\Phi_c$ with the block $C$ (its proof uses only that $\langle e_i|_C\Phi_c=\Psi$): every move has $\dim\ker_VM\le\Delta_c$ on every optimal span.
- **Scales.** PBIL asks $c_0rg/m$; at the top of the window ($g\ge m^2$) this is $\ge c_0rm$, while $\Delta_c$ may be as large as $\eta g$. So PBIL is a *fine-scale* statement: a factor $\approx m$ below every stall cap.

### 1.1 The stall form PBIL$_\eta$ and the bounded-width law (PROVED reductions; cards S38980–S38983)

**Observation (PROVED).** The telescoping of S38763(a) applies PBIL only at partial blocks $b_i$ with $f(b_i)\le f(m)<(1+\delta)g$. So the hypothesis "$f(c)\le2g$" of PBIL can be replaced by "$f(c)<(1+\eta)g$" for any fixed $\eta\in(0,1]$.

**Conj PBIL$_\eta$ (S38980).** PBIL (S38761) with the hypothesis $f(c)\le2g$ replaced by $f(c)<(1+\eta)g$, with $\eta\in(0,1]$ existential like $c_0,\epsilon,m_0$.

**Theorem (S38981, PROVED).** (a) PBIL with $(c_0,\epsilon,m_0)$ implies PBIL$_\eta$ with the same constants and every $\eta\in(0,1]$. (b) PBIL$_\eta$ with $(c_0,\eta,\epsilon,m_0)$ implies TG$'$ (S38190) with $\delta=\min\{\eta,\frac{c_0}4\}$, the same $\epsilon$ and $m_0'=\max(m_0,4)$.
*Proof.* (a) $f(c)<(1+\eta)g\le2g$. (b) Take a window step with $K=f(m)<(1+\delta)g$. Every $c\le m$ has $f(c)\le K<(1+\eta)g$, so PBIL$_\eta$ applies at every $b_i\ge\frac m2+1$ of the chain $b_0=m$, $b_{i+1}=b_i-r_i$. At the first $b_s<\frac m2+1$: $g\le f(b_s)\le K-\frac{c_0g}m(m-b_s)<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0}4g$ for $m\ge4$, so $K>(1+\frac{c_0}4)g\ge(1+\delta)g$, a contradiction. Steps at or above the cap satisfy TG$'$ trivially. $\square$

What it buys: at every stage where PBIL$_\eta$ is invoked, the partial block is itself stalled, so the whole stall toolkit (S38609, S38683 with $\kappa_0=\Delta_c<\eta g$) is available at that stage, with a fresh optimal span.

**Conj SML$^{\rm loc}$ (S38982), the bounded-width move law.** SML$_\exists$ (S38762) at partial-block stalls with width at most $r_0(m)$: there are $c_0>0$, $\eta,\epsilon\in(0,1]$, $m_0$ and a function $2\le r_0(m)\le\frac m4$ such that for $m\ge m_0$, $j\ge1$ below the cap, and every $c\in[\frac m2+1,m]$ with $f(c)<(1+\eta)g$, some optimal decomposition $B$ of $\Phi_c$ and some move $M$ of width $r\le r_0(m)$ satisfy $|B|-\dim\mathrm{span}\{Mb\}\ge c_0rg/m$. The line's target is $r_0=O(1)$; §1.4 shows why $r_0\approx\log_2(g/m^2)$ is the natural width.

**Theorem (S38983, PROVED).** SML$^{\rm loc}$ $\Rightarrow$ PBIL$_\eta$ (same constants), hence TG$'$ by S38981. *Proof.* As S38763(b): the nonzero $Mb$ are stabilizer states spanning a space that contains $\kappa\Phi_{c-r}$, so $f(c-r)\le\dim\mathrm{span}\{Mb\}\le f(c)-c_0rg/m$, and $r\le r_0\le c-1$. $\square$

### 1.2 Moves of width two: a normal form (PROVED; card S38984)

Let $V$ be a parity-projected stabilizer span containing $\Phi_c$ ($c\ge3$), $a\ne b\in C$, $C'=C\setminus\{a,b\}$. For $v\in V$ the slices $v_{00},v_{11}$ are supported on odd $C'$-weight and $v_{01},v_{10}$ on even $C'$-weight. Put $V^{\ne}_{ab}=\{v\in V:v_{00}=v_{11}=0\}$ (vectors supported on $x_a\ne x_b$) and, for $\lambda\in\{0,\pm1,\pm i\}$ and a Pauli $P$ on $C'\cup R$,
$$K_{ab}(\lambda,P)=\{v\in V:\ v_{00}=\lambda Pv_{11}\}.$$

**Lemma 1.2.**
1. *(R5.)* Let $Q=\omega X_aX_bZ_a^{z_a}Z_b^{z_b}\otimes P$ be a Hermitian Pauli, $\lambda=\omega(-1)^{z_a+z_b}$, $M_Q=\langle00|_{ab}\frac12(I-Q)$. Then $M_Qv=\frac12(v_{00}-\lambda Pv_{11})$ for all $v$, $M_Q\Phi_c=\frac12\Phi_{c-2}$, and $\ker_VM_Q=K_{ab}(\lambda,P)$. If $P$ flips the parity of $C'$ or of a block of $R$, then $K_{ab}(\lambda,P)=V^{\ne}_{ab}$, and $M_Q$ followed by the odd-parity projection of the flipped blocks is a move with kernel $K_{ab}(0,\cdot)=\{v:v_{00}=0\}$.
2. *(Two-qubit bras.)* For a stabilizer bra $\beta$ on $\{a,b\}$ with $\beta(00)\ne0$, $M_\beta=\Pi^{\rm odd}_{C'}\langle\beta|_{ab}$ satisfies $M_\beta v=\bar\beta(00)v_{00}+\bar\beta(11)v_{11}$, $M_\beta\Phi_c=\bar\beta(00)\Phi_{c-2}$, and $\ker_VM_\beta=K_{ab}(\lambda,I)$ with $\lambda=-\bar\beta(11)/\bar\beta(00)\in\{0,\pm1,\pm i\}$.
3. *(Cliffords and symmetries.)* For a Clifford $U$ on $C'\cup R$: $\ker_V(UM_Q)=\ker_VM_Q$, and $M_QU=UM_{U^\dagger QU}$ with $U^\dagger QU$ again as in 1 (image $\frac12U\Phi_{c-2}$, of rank $f(c-2)$). Conjugation by CZ networks on $C$ and by permutations of $C$ maps the family $\{M_Q\}$ to itself (CZ$_{ab}$ sends $X_aX_b$ to $Y_aY_b$). So composing with Cliffords on $R$ (or $C'$) gives no move outside the family.
4. *(Dimension.)* With $U_{ab}=\{(v_{00},v_{11}):v\in V\}$ and $\Gamma_{\lambda P}=\{(\lambda Pw,w)\}$:
$$\dim K_{ab}(\lambda,P)=\dim V^{\ne}_{ab}+\dim(U_{ab}\cap\Gamma_{\lambda P})\ \le\ \dim V^{\ne}_{ab}+\dim\big(s_{00}V\cap P\,s_{11}V\big)\qquad(\lambda\ne0).$$
5. *(Transfer operator.)* If $s_{00}$ is injective on $V$, let $\Theta_{ab}=s_{11}\circ s_{00}^{-1}:s_{00}V\to s_{11}V$. Then $\dim K_{ab}(\lambda,P)=\dim\ker(I-\lambda P\Theta_{ab})$ on $s_{00}V$, and $\Theta_{ab}\Phi_{c-2}=0$. At a partial-block stall, $\dim\ker_Vs_{00}\le\Delta_c$, since $s_{00}=\langle00|_{ab}$ is a move.
6. *(Kills.)* For a stabilizer state $t$ put $t^{=}=\frac12(I+Z_aZ_b)t$, its part on $\{x_a=x_b\}$ (a stabilizer state or $0$). Then $M_Qt=0$ iff $Qt^{=}=t^{=}$.

*Proof.* Parity: $x_a+x_b$ is even on $\{00,11\}$ and odd on $\{01,10\}$, and $v$ is odd on $C$. (1) $X_aX_bZ_a^{z_a}Z_b^{z_b}|x\rangle=(-1)^{z\cdot x}|x+11\rangle$, so $(Qv)_{00}=\omega(-1)^{z_a+z_b}Pv_{11}$. $\Phi_c$ has $s_{11}\Phi_c=0$, which is Lemma D0(iv). If $P$ flips a parity, $v_{00}$ and $Pv_{11}$ lie in orthogonal parity sectors, so $v_{00}=\lambda Pv_{11}$ forces both to vanish; and $\Pi^{\rm odd}_{C'}$ discards $Pv_{11}$ when only $C'$-parity flips. (2) $\Pi^{\rm odd}_{C'}$ keeps the odd slices $v_{00},v_{11}$ and kills $v_{01},v_{10}$. The amplitudes of a two-qubit stabilizer state with $\beta(00)\ne0$ have ratios in $\{0,\pm1,\pm i\}$. (3) $U$ commutes with $\langle00|_{ab}$, and conjugation preserves Paulis and their $X$-parts on $a,b$. CZ networks and permutations of $C$ fix $\Phi_c$ (S38680(4)). (4) The map $v\mapsto(v_{00},v_{11})$ sends $K_{ab}$ onto $U_{ab}\cap\Gamma_{\lambda P}$ with kernel $V^{\ne}_{ab}$. A point $(\lambda Pw,w)$ of the intersection has $w\in s_{11}V$ and $\lambda Pw\in s_{00}V$, and $w$ determines it. (5) $U_{ab}$ is the graph of $\Theta_{ab}$; $s_{00}\Phi_c=\Phi_{c-2}$ and $s_{11}\Phi_c=0$. (6) $Q$ commutes with $Z_aZ_b$, so $\frac12(I-Q)t^{=}$ is supported on $\{x_a=x_b\}$. It lies in the $(-1)$-eigenspace of $Q$, so its slices satisfy $w_{00}=-\lambda Pw_{11}$: it vanishes iff its $00$-slice does. $\square$

**Reading.**
- Every width-two move in this class (one Pauli projection, a two-qubit stabilizer bra, parity corrections, Cliffords on $C'\cup R$) has kernel $K_{ab}(\lambda,P)$: a **twisted pair relation** between the unit-type slice $v_{00}$ (which carries the unit slices $e_d$, $d\in C'$) and the weight-$\ge3$ slice $v_{11}$ (points $e_a+e_b+y$).
- The kernel splits into a **pair-supported part** $V^{\ne}_{ab}$ and a **twisted overlap** of the slice spaces $s_{00}V$ and $Ps_{11}V$, the fixed space of $\lambda P\Theta_{ab}$.
- The W identities give $\Theta_{ab}$ one kernel vector, $\Phi_{c-2}$, and nothing on the rest of $s_{00}V$ (as in line 01 §1.4).
- A shared R5 move is one Pauli $Q$ fixing the $\{x_a=x_b\}$-parts of many terms (item 6), or a large fixed space of $\lambda P\Theta_{ab}$ from dependences.
- Validity uses the vanishing of $\Phi_c$ on the whole slice $x_{ab}=11$, i.e. at block weights $2,\dots,c$ (beyond the mod-4 wall); zero restrictions ($\lambda=0$) use no vanishing at all.

### 1.3 Budgets: restriction kernels and twisted overlaps (PROVED; card S38985)

Let $V$ be any stabilizer span containing $\Phi_c$. Put $u(v)=(\langle e_a|_Cv)_{a\in C}\in\bigoplus_{a\in C}\mathcal H_R$, $Z(V)=V\cap\ker u$, and for $\emptyset\ne S\subseteq C$
$$\mathrm{Loc}_S(V)=V\cap\ker\langle0^S|\quad(\text{vectors of }V\text{ vanishing on }\{x_S=0\}),\qquad B(V)=\dim\mathrm{Loc}_C(V)=\dim V-\dim\langle0^C|V.$$
$\langle0^S|$ is the zero restriction, a move of width $|S|$, so $\mathrm{Loc}_S$ is its kernel. Also $V^{\ne}_{ab}\subseteq\mathrm{Loc}_{\{a,b\}}=K_{ab}(0,\cdot)$.

**Proposition 1.3 (unit-slice conservation).**
1. $\mathrm{Loc}_S\subseteq\mathrm{Loc}_C$ and $u(\mathrm{Loc}_S)\subseteq\bigoplus_{a\in S}\mathcal H_R$.
2. For pairwise disjoint nonempty $S_1,\dots,S_p\subseteq C$:
$$\sum_i\dim u(\mathrm{Loc}_{S_i})\le\dim u(\mathrm{Loc}_C)\le B(V),\qquad \sum_i\dim\mathrm{Loc}_{S_i}\le B(V)+\sum_i\dim\big(\mathrm{Loc}_{S_i}\cap Z(V)\big).$$
3. $\dim Z(V)\le\dim V-g$; for an optimal span at a partial-block stall, $\le\Delta_c$.
4. (W.) If $V$ is optimal for $\Phi_c$, then $\Pi^{\rm odd}_CV$ is optimal and $B(\Pi^{\rm odd}_CV)=f(c)$.
5. (T.) If $\phi$ on $C$ has $\langle0^C|\phi\rangle\ne0$ and $\chi(\phi\otimes\Psi')=\chi(\Psi')$, then every optimal span of $\phi\otimes\Psi'$ has $B=0$. This holds for $T\otimes T$ across either qubit.

*Proof.* (1) The points $x_C=0$ and $x_C=e_a$ ($a\notin S$) have $x_S=0$, and vectors of $\mathrm{Loc}_S$ vanish there. (2) The spaces $u(\mathrm{Loc}_{S_i})$ lie in disjoint coordinate blocks, so their sum is direct and lies in $u(\mathrm{Loc}_C)$. Also $\dim u(\mathrm{Loc}_C)=B-\dim(\mathrm{Loc}_C\cap Z)$ and $\dim\mathrm{Loc}_{S_i}=\dim u(\mathrm{Loc}_{S_i})+\dim(\mathrm{Loc}_{S_i}\cap Z)$. (3) $Z(V)\subseteq\ker\langle e_1|_C$, and $\langle e_1|_C\Phi_c=\Psi$; apply LC (S38600). (4) $\Pi^{\rm odd}_C\Phi_c=\Phi_c$ (S38680(4)); odd vectors vanish at $x_C=0$. (5) $\langle0^C|$ maps $\phi\otimes\Psi'$ to $\langle0|\phi\rangle\Psi'$, so by LC it is injective on every optimal span. For $T\otimes T$, $\chi(T^{\otimes2})=\chi(T)=2$ and $\langle0|T\rangle=1$. $\square$

**Reading.**
- *One budget for all restriction-type kernels.* Zero restrictions of any width and the pair-supported parts $V^{\ne}_{ab}$ of R5 kernels all draw on $B(V)\le f(c)$. Over any partition of $C$ into parts of size $r$, their unit parts total at most $f(c)$: on average $\le rf(c)/c\le2(1+\eta)rg/m$ per part. This is exactly the PBIL scale. So the restriction mechanism is not excluded by its budget, but it needs **concentration**: one part must take a constant fraction of its average share.
- *Products saturate the budget.* For $V=V_\Psi\otimes\mathrm{span}\{|e_{a_i}\rangle+|e_{b_i}\rangle\}$ ($c$ even), $B=f(c)=\frac c2g$, each pair of the pairing has $\dim u(V^{\ne}_{a_ib_i})=g$, and the sum is $f(c)$, with equality in (2).
- *W against T.* The budget is full for W after the parity choice, and empty for $T\otimes T$. The mechanism uses exactly the stabilizer hyperplanes through $W$ (line 01 §1.4: $\langle x|_C$, $|x|\ne1$), now as moves; magic blocks have no such hyperplane.
- *What is not budgeted.* The twisted-overlap part $U_{ab}\cap\Gamma_{\lambda P}$ ($\lambda\ne0$) does not vanish at $x_C=0$ and has no conservation law that I could prove. It is the only width-two mechanism not tied to localization of $u(V)$.
- *Spread spans.* Nothing known excludes optimal spans whose unit image $u(V)$ contains no nonzero vector supported on $\le r_0$ coordinates. On such spans every zero restriction of width $\le r_0$ has kernel inside $Z(V)$ (by (1)), so these kernels are bounded by the higher-weight part $Z(V)\cap\mathrm{Loc}_S$, i.e. vectors vanishing on all unit slices.

### 1.4 Shared moves are Pauli groups; the smallest width (PROVED bookkeeping; card S38986)

**Forest group moves.** Let $S\subseteq C$, $|S|=r\ge2$, and $F$ a forest on $S$ with edge set $E$, $k=|E|\le r-1$. For $e=\{a,b\}\in E$ let $Q_e$ be Hermitian Paulis on $C\cup R$, pairwise commuting, whose $X$-part restricted to $S$ is $e_a+e_b$ (arbitrary on $C\setminus S$ and $R$). Let $\chi_e\in\{\pm1\}$, $G=\langle Q_e\rangle$ with the character $\chi(Q_e)=\chi_e$, $\Pi_G=\prod_e\frac12(I+\chi_eQ_e)$ and $M_G=\langle0^S|\Pi_G$. For $h\in G$ let $E_{-\chi(h)}(h)$ be the $(-\chi(h))$-eigenspace of $h$.

**Proposition 1.4.**
1. *(Validity.)* $G\cong\mathbb F_2^k$, $-I\notin G$, every $h\ne I$ in $G$ has at least two $X$-ones in $S$, and $M_G\Phi_c=2^{-k}\Phi_{c-r}$. So $M_G$ is a move of width $r$.
2. *(Aggregation.)* $\ker_VM_G=\{v\in V:\Pi_Gv\in\mathrm{Loc}_S\}\supseteq\sum_{h\in G\setminus\{I\}}\big(V\cap E_{-\chi(h)}(h)\big)$. A stabilizer state $t$ is killed iff some $h\in G$ has $ht=-\chi(h)t$, or $\Pi_Gt\ne0$ vanishes on $\{x_S=0\}$.
3. *(Kill bound.)* For an optimal decomposition $T$ of $\Phi_c$:
$$|\mathrm{Kill}_T(M_G)|\le\sum_{h\ne I}\big|\{t\in T:ht=-\chi(h)t\}\big|+\big|\{t\in T:0\ne\Pi_Gt\in\mathrm{Loc}_S\}\big|,$$
and each summand of the first sum is at most $f(c)-f(c-2)$.
4. *(Certificates.)* A single-Pauli cluster certificate (Lemma P [[S37381]] or Theorem CC [[S37384]]) names at most $c-1$ terms (S37853, per-stage cap (a)). Theorem CC names none besides its centre once $K>(c/96)^2$, $K$ the number of terms. Hence the Pauli-kills of $M_G$ that such certificates can certify number:
   - (a) at most $k(c-1)\le(r-1)(c-1)$ if only the generators $Q_e$ carry certificates;
   - (b) at most $(2^k-1)(c-1)\le(2^{r-1}-1)(c-1)$ if every element carries one;
   - (c) at most $2^{r-1}-1$ with Theorem CC certificates when $f(c)>(c/96)^2$, e.g. at the top of the window.
5. *(Smallest width.)* The demand of SML$^{\rm loc}$ at width $r$ is $c_0rg/m$. In case (a) it is met at no width once $g>\frac{m(c-1)}{c_0}$, in particular for $g\ge m^2/c_0$. This extends S37853 from R5 descents to all forest-group moves. In case (b) it needs $2^{r-1}-1\ge\frac{c_0rg}{m(c-1)}$, i.e.
$$r\ \ge\ r_*(g):=\log_2\frac{g}{m^2}+\log_2\log_2\frac{g}{m^2}+O_{c_0}(1),$$
and in case (c) it needs $r\ge\log_2\frac gm+O(\log\log m)$. Below the cap ($g<m^{2+\epsilon}$): $r_*\le\epsilon\log_2m+O(\log\log m)$, and case (c) needs about $(1+\epsilon)\log_2m$.

*Proof.* (1) Forest edge vectors are independent in $\mathbb F_2^S$, so a nonempty product of generators has nonzero $X$-part on $S$. That part is a sum of edge vectors, hence of even weight $\ge2$. In particular no nonidentity element is $\pm I$. Expand $\Pi_G=2^{-k}\sum_h\chi(h)h$. For $h\ne I$, $(h\Phi_c)$ on $\{x_S=0\}$ is a phase times $\Phi_c$ on $\{x_S=u_S\}$, $|u_S|\ge2$, which vanishes (Lemma D0(ii)). The $h=I$ term gives $\langle0^S|\Phi_c=\Phi_{c-r}$. (2) $\Pi_Gh=\chi(h)\Pi_G$, so $\Pi_G$ kills $E_{-\chi(h)}(h)$. For a stabilizer state $t$, $\Pi_Gt=0$ iff some $h\in G$ acts on $t$ as $-\chi(h)$. (3) Union bound over (2). For the last claim pick $a,b\in S$ in the $X$-support of $h$: $\langle00|_{ab}\frac12(I+\chi(h)h)$ is an R5 move (Lemma 1.2(1)) killing those terms, and kills $\le f(c)-f(c-2)$ by the move lemma (S37852(a)). (4) Lemma P needs $\pi_u-\mathrm{MST}-|N|\ge2$, so $|N|+1\le c-1$. Theorem CC with $k\ge1$ needs $\pi_u\ge4H_1+2$ with $H_1>\Lambda(K)\ge24\sqrt K$ ([[S36820]] as recorded by S37853), i.e. $c\ge\pi_u>96\sqrt K$. (5) Arithmetic: $(2^{r-1}-1)(c-1)\ge c_0rg/m$ with $c\le m$ forces $2^{r-1}\ge c_0rg/m^2$. $\square$

**Remarks.**
- *General abelian groups (SKETCH).* If $G$ is any abelian group of Paulis with $\langle0^S|\Pi_G\Phi_c\propto\Phi_{c-r}$, the $X$-parts of $G$ on $S$ form a subspace without weight-one vectors, so it has dimension $\le r-1$. The elements with zero $X$-part on $S$ must act on $\Phi_{c-r}$ by scalars. On a parity-projected span they reduce to sector selections on $S$, which add only restriction kills. So $2^{r-1}-1$ is also the number of Pauli classes in general.
- *Pair families are not moves.* The heuristic "one cluster per pair of $S$, $\binom r2$ clusters" (width $\approx g/m^2$) does not describe a move: cycles of pair Paulis produce elements with no $X$ on $S$, which must be symmetries. The group structure gives $2^{r-1}-1$ classes instead, which is more. So the certificate-limited answer is logarithmic, not polynomial.
- *What sharing means.* A move of width $r$ beats S37853 only through a **coherent Pauli group**: $2^{r-1}-1$ commuting Paulis, each fixing (with the right sign) many terms, or a large dependence among the projected terms. Item 3 shows that the Pauli part is a union of at most $2^{r-1}-1$ R5 kill sets. Nothing known produces even two certified clusters sharing one group at the top of the window, where (c) leaves one term per element.
- *NORM-BASED:* item 4 quotes the thresholds of S37381/S37384/S36820 (NORM-BASED cards); items 1–3, 5 are elementary.

### 1.5 What is and is not known at the fine scale; tests

**Known lower bounds on move kernels at the top of the window (PROVED bookkeeping).** At $g\ge m^2$ and $f(c)\le2g$, the only lower bound on $\dim\ker_VM$ for any move of width $\le r_0$ on any optimal span is $1$ per R5 stage. It comes from the centre $u$ with $\sigma_u\ge2$ ([[S38760]], case $k_N=0$, valid since $f(c)\le\frac{mg}2$). Theorem CC adds nothing, by 1.4(4)(c). The demand is $c_0rg/m\ge c_0rm$. The gap is a factor $\ge c_0m$ at every width $r_0=O(1)$.

**Upper bounds that do hold (PROVED).** Every move of width $r$ has $\dim\ker_VM\le f(c)-f(c-r)\le\lceil r/2\rceil g$ (LC, S37852), and $\le\Delta_c<\eta g$ at a partial-block stall (S38609(a)). None of these is below the fine scale $c_0rg/m$. So the stall toolkit can neither force nor forbid PBIL-scale kernels at a single stage. Only the telescoped statement constrains them: at a TG$'$ stall with $f(m)<(1+\delta)g$, every chain $m=b_0>b_1>\dots$ with steps of width $\le r_0$ has $\sum_i(f(b_i)-f(b_{i+1}))<\delta g$. Call $c$ *good* if some $r\le r_0$ has $f(c)-f(c-r)\ge c_0rg/m$. Pick good $c_1>c_2>\dots$ greedily with $c_{i+1}\le c_i-r_i$; the drops add, so fewer than $\frac{\delta m}{c_0}$ are picked, and every good $c$ lies within $r_0$ of a picked one. So all but $\frac{\delta r_0m}{c_0}$ partial blocks in $[\frac m2,m]$ are not good, and there every move of width $\le r_0$ on every optimal span has kernel $<c_0rg/m$ (LC). This is the S38721 tautology at the fine scale: a barrier "at stalls" is the contrapositive of the target, not evidence.

**Tests.**
- *Products must collapse.* Let $c$ be even and $V=V_\Psi\otimes\mathrm{span}\{|e_{a_i}\rangle+|e_{b_i}\rangle\}$ (pairing of $C$). Lemma 1.2 at $(a,b)=(a_1,b_1)$: $V^{\ne}_{ab}$ contains the $g$ pair terms. Every other term has $t_{11}=0$, so $s_{11}V=0$ and the overlap vanishes. Every $K_{ab}(\lambda,P)$ has dimension $g\gg c_0\cdot2g/m$: collapse, as required. Proposition 1.3 holds with equality. Proposition 1.4 with $G=\langle X_aX_b\rangle$ kills $g$ terms; the certificate cap of item 4 concerns certificates only, and products have uncertified fixed sets of size $g$. For odd $c$ the singleton term gives $\mathrm{Loc}_{\{z\}}\supseteq|e_z\rangle\otimes V_\Psi$ ($\dim g$).
- *$T\otimes T$ must not collapse.* Take block $C=$ qubit 1 and $\Psi'=T$. The optimal span is unique (S38608, referee 07). $\langle0|_1$ is good, so $B=0$ (Proposition 1.3(5)); no restriction-type kernel exists. Lemma 1.2 and Proposition 1.4 need two block qubits and the vanishing $s_{11}\Phi=0$. For magic blocks the analogous maps either kill $\Phi$ (the bra $\langle00|+i\langle11|$ kills $T\otimes T$) or keep the rank of $\Psi'$; by LC they are injective on optimal spans whenever $\chi(\Psi'\otimes T^{\otimes r})=\chi(\Psi')$ (S38680(1)). No claim of this file yields a kernel there.
- *Mod-4 imitator.* For $f_4=\sum_{|x|\equiv1(4)}|x\rangle$ on the block, zero restrictions are still valid ($f_4$ restricted to $x_S=0$ is $f_4$ on $c-r$ qubits). The R5 moves are not: $s_{11}f_4=\sum_{|y|\equiv3(4)}|y\rangle\ne0$. So the twisted-pair and group mechanisms read the vanishing at block weight $\ge5$ (S38645), while the restriction mechanism reads only the parity structure.

## 2 Obstruction

**No move of width $O(1)$ with kernel $\ge c_0g/m$ was found, and none is excluded.** What is settled:
- every width-two move of the natural class is a twisted pair relation $K_{ab}(\lambda,P)$ (Lemma 1.2);
- its restriction part is budgeted by unit-slice conservation, full for $W$ and empty for $T$ (Proposition 1.3);
- every wider move of the group type aggregates at most $2^{r-1}-1$ R5 kill sets (Proposition 1.4);
- certificate-based proofs need width $r\ge\log_2(g/m^2)+O(\log\log)$ with element-wise coherent certificates; with the certificates available at the top of the window they need $r\ge\log_2(g/m)+O(\log\log)$, and with generator-wise certificates no width works (1.4(5));
- no known stall consequence acts at the fine scale $c_0rg/m$ (§1.5).

### 2.1 Smallest open statement that finishes: PBIL$_\eta$ (S38980)

PBIL (S38761) with the hypothesis $f(c)\le2g$ replaced by $f(c)<(1+\eta)g$, $\eta\in(0,1]$ existential. PROVED: PBIL $\Rightarrow$ PBIL$_\eta$ $\Rightarrow$ TG$'$ $\Rightarrow$ S0023 (S38981, S38763, S38191).

Restatement checks.
1. *Not TG$'$ in disguise.* It constrains the shape of $f$ below every partially stalled block $c$; TG$'$ says nothing about $f(c)$ for $c<m$.
2. *Position.* It is vacuous at steps where $f(\lceil m/2\rceil+1)\ge(1+\eta)g$. So it lies between TG$'$ and the half-block growth $f(\lceil\frac m2\rceil+1)\ge(1+\eta)g$, and is weaker than PBIL.
3. *Witness check (wave 2, item 1).* It is a rank statement, not a witness. At a TG$'$ stall it must fail at some stage of every chain; that is how it proves TG$'$, as for PBIL. It is not a collapse witness at a stall.
4. *$T$-analogue.* Not asked: blocks $T^{\otimes b}$ have no partial-block structure with $\Phi_c$ vanishing off weight one.
5. *Gain.* Each stage where it is invoked is itself a partial-block stall, so S38609 and S38683 hold there with $\kappa_0=\Delta_c<\eta g$, for a fresh optimal span.

### 2.2 The line's target in its sharpest form: SML$^{\rm loc}$ (S38982), and what a proof must supply

SML$^{\rm loc}$ with $r_0=2$, through Lemma 1.2, becomes the **twisted pair relation law** for single-projection moves. At every partial-block stall $c\in[\frac m2+1,m]$, some parity-projected optimal span $V$ of $\Phi_c$, some pair $a\ne b\in C$ and some $(\lambda,P)$ satisfy
$$\dim\{v\in V:\ v_{00}=\lambda Pv_{11}\}\ \ge\ 2c_0g/m.$$
A proof must produce one of the following.
- (i) **Localization** ($\lambda=0$): a subspace of the unit image $u(V)$ supported on the two coordinates $a,b$, of dimension $\ge2c_0g/m$, lifting to vectors of $V$ that vanish on $\{x_{ab}=00\}$. This is budget-feasible (§1.3: average share $2f(c)/c$ per pair), but it needs concentration.
- (ii) **A twisted overlap**: a fixed space of $\lambda P\Theta_{ab}$ of that dimension. This is not budgeted; the W identities give $\Theta_{ab}$ only the kernel vector $\Phi_{c-2}$.
- For width $r$: a **coherent Pauli group** (1.4) whose $2^{r-1}-1$ eigenspace kernels aggregate to $c_0rg/m$.

Restatement checks for SML$^{\rm loc}$.
1. It implies PBIL$_\eta$ (S38983) and is stronger: width is bounded.
2. Not a witness at stalls in the excluded sense. At a single partial-block stall the demanded kernel $c_0rg/m$ is below the stall cap $\Delta_c$ once $c_0r_0<\eta m$, so the conclusion is not excluded at that stage.
3. Under product optimality it holds with $r=2$ at every $c\ge3$ (pair terms; the S37852 defect is avoided because $r=2$ is always allowed).
4. **Risk.** It can fail while PBIL$_\eta$ holds. If $f$ is flat over stretches longer than $r_0$ at slope $<c_0g/m$, PBIL$_\eta$ is met with large $r$ and SML$^{\rm loc}$ is not. No known bound excludes flat stretches: only $f(c-1)\le f(c)\le f(c-2)+g$ and $f(c+c')\le f(c)+f(c')$ are known. By 1.4(5) the natural width is $r_0(m)\approx\log_2(g/m^2)+O(\log\log m)\le\epsilon\log_2m$, not $O(1)$.

### 2.3 Precise barrier statements (what is proved, what is not)

- PROVED (certificate class, NORM-BASED thresholds): no combination of single-Pauli cluster certificates (S37381, S37384) proves SML$^{\rm loc}$ with $r_0=O(1)$ at steps with $g>2^{r_0}m^2/c_0$. Proofs certifying only generators fail at every width once $g\ge m^2/c_0$.
- PROVED: at the top of the window every lower bound on any move kernel known from rounds 56–59 is $O(1)$ per stage (§1.5).
- NOT proved: a span-level barrier "every move of width $O(1)$ on every collapse-free span has kernel $\le mg^{o(1)}$". At a TG$'$ stall this is the contrapositive of the target (§1.5). Without a stall, no model of an optimal span in the window exists to test it.

## Hand-back

Line 10 (shared moves), `attacks/round59-bk-star/10-shared-moves.md`. **No move of width $O(1)$ with kernel $\ge c_0g/m$ found, none excluded; PBIL/TG$'$ not proved.** No Bash, no numerics, nothing 2-adic.
- PROVED (S38981): PBIL $\Rightarrow$ PBIL$_\eta$ $\Rightarrow$ TG$'$ ($\delta=\min\{\eta,c_0/4\}$). PBIL$_\eta$ (S38980, OPEN, smallest finishing statement) assumes a partial-block stall $f(c)<(1+\eta)g$, so S38609/S38683 hold at each stage with $\kappa_0=\Delta_c$. Restatement-checked: per-stage rank law, not a witness.
- OPEN (S38982): SML$^{\rm loc}$, SML$_\exists$ with width $\le r_0(m)$ at partial-block stalls; PROVED $\Rightarrow$ PBIL$_\eta$ (S38983). Risk: it fails if $f$ has flat stretches longer than $r_0$; nothing known excludes them.
- PROVED (S38984): on parity-projected optimal spans (free by S38680(4)), every width-two move (R5, parity-corrected two-qubit bras, Cliffords on $C'\cup R$, CZ/permutation conjugates) has kernel $K_{ab}(\lambda,P)=\{v_{00}=\lambda Pv_{11}\}$ = pair-supported part $\oplus$ fixed space of $\lambda P\Theta_{ab}$, $\Theta_{ab}=s_{11}s_{00}^{-1}$. The W identities give $\Theta_{ab}$ one kernel vector ($\Phi_{c-2}$). R5 kills $t$ iff $Q$ fixes $t$'s $\{x_a=x_b\}$-part.
- PROVED (S38985): unit-slice conservation. Zero-restriction kernels on disjoint parts have unit parts in direct sum inside $V\cap\ker\langle0^C|$, which averages $rf(c)/c$ per part: exactly the PBIL scale, so the mechanism needs concentration, not budget. The budget is full for $W$ (parity projection) and empty for $T\otimes T$. Products saturate it.
- PROVED (S38986): forest group moves (commuting Paulis, forest $X$-patterns on $S$) are valid moves of width $r$, kernel $\supseteq$ sum of $2^{r-1}-1$ eigenspace kernels, kills $\le$ union of $\le2^{r-1}-1$ R5 kill sets. With single-Pauli cluster certificates ($\le c-1$ terms each; CC certifies only the centre once $K\ge(c/96)^2$, NORM-BASED):
  - generator-wise certificates fail at every width once $g\ge m^2/c_0$ (extends S37853);
  - element-wise certificates need $r\ge\log_2(g/m^2)+O(\log\log)$, and $\log_2(g/m)$ at the top of the window.
  - The "$\binom r2$ pair clusters, $r\sim g/m^2$" heuristic is not a move; the right answer is logarithmic width with a coherent Pauli group.
- Fine scale: at $g\ge m^2$ every known lower bound on a move kernel is $1$ per stage, and every stall cap is $\ge\Delta_c$. A span-level barrier at a TG$'$ stall is the contrapositive of the target (all but $\delta r_0m/c_0$ partial blocks are flat by telescoping).
- Tests: products collapse under every claim (pair terms in $V^{\ne}$, budget saturated); $T\otimes T$ has budget $0$ and no valid width-two move; zero restrictions are $f_4$-blind, while R5/group validity reads block weight $\ge5$.
- Cards in `attacks/round59-bk-star/cards-10/`: `S38980-Conj-PBIL-eta-partial-block-increment-law-at-partial-block-stalls.md`, `S38981-PBIL-implies-PBIL-eta-implies-TG-prime.md`, `S38982-Conj-SML-loc-bounded-width-move-law-at-partial-block-stalls.md`, `S38983-SML-loc-implies-PBIL-eta.md`, `S38984-width-two-moves-are-twisted-pair-relations-on-parity-projected-optimal-spans.md`, `S38985-unit-slice-conservation-restriction-kernels-share-one-budget-full-for-W-empty-for-T.md`, `S38986-forest-group-moves-aggregate-R5-kill-sets-and-certified-width-is-logarithmic.md`. Ids S38987–S39019 unused. No ledger edits.
