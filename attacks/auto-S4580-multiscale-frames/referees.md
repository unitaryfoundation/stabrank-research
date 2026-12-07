# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46540

## Referee report: proposed S46540 (Lemmas 1-3 and the consequence for the S45860 recursion)

Independent referee, 2026-12-07. Source: `README.md#01-agent-multiscale`, Sections 0, 1 and 7. I did not write the proofs. Cards read: S4490, S4540, S4547, S44940, S45860 (card and proof file `attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames`), S3505, S42821, S46060. S45300 and S44620 were checked only through their use in the S45860 proof file (tools (E), (O)) and the S44940 Description.

### Conventions (Section 0)

- Class convention $\phi(x+y)=\phi(x)\phi(y)(-1)^{x^TBy}$ agrees with S4490. A real phase $(-1)^{q}$ has $B_{kk}=0$ (put $x=y=e_k$, $\phi(e_k)=\pm1$), so its class is alternating. Correct.
- Multiplication by a phase $\phi_0$ of class $B_0$: $X^y(\phi_0f)=\phi_0(y)Z^{B_0y}\phi_0X^yf$, so the symplectic action is $(y,w)\mapsto(y,w+B_0y)$, which fixes $Z=\{(0,z)\}$ setwise. Both maps are unitary for $\mathbb E\bar fg$ and permute the phases up to scalars. Checked.
- Phase iff $L\cap Z=0$: the support of a stabilizer state is a coset of codimension $\dim(L\cap Z)$. Standard; consistent with S44940.

### Lemma 1 (phase-preserving encoding)

- $K\cap Z=0$ makes the $X$-projection injective on $K$, so $K=\{(y,Cy):y\in Y\}$, and isotropy gives $y\cdot Cy'=y'\cdot Cy$. Checked.
- The extension $\beta$ is well defined: on $Y\times Y$ the two definitions agree by isotropy, and the mixed entries are defined once and made symmetric. For basis vectors $y_l$, $\beta(y_l,y_i)=y_l\cdot Cy_i$ ($i\le d$), so $By_i=Cy_i$. Checked. The diagonal of $B$ may be nonzero; that is allowed (class of an $i^{x_k}$ factor), and the stated explicit $\phi_B$ has class $B$.
- $\bar\phi_B$ has class $B$ as well ($-B=B$ over $\mathbb F_2$), and sends $(y,Cy)\mapsto(y,0)$. A linear change moves $Y$ to $Y_0$. The joint eigenspace of a signed copy of $\{(y,0):y\in Y_0\}$ is $\{f:f(x+y)=\chi(y)f(x)\}$ for a character $\chi$, i.e. $f=g\otimes(-1)^{w\cdot x''}$. $J_0$ is an isometry onto it, and $g\otimes\chi$ is a unimodular quadratic phase iff $g$ is (restriction to $x''=0$; product). Checked.
- "J is the encoding (E) of S45300": (E) as quoted in the S45860 proof file maps the sector onto $(\mathbb C^2)^{\otimes(m-d)}\otimes|0^d\rangle$; the agent's $J$ lands on logical $\otimes$ a character on the last $d$ bits, i.e. differs from that normal form by a fixed Clifford on the $d$ ancilla qubits. All properties used (stabilizer to stabilizer, Lagrangians in $K^\perp/K$, $D$ and pairing ranks preserved) hold for any Clifford encoding of the sector, so nothing depends on this. Wording fix: "a Clifford encoding of the kind (E)".

### Lemma 2 (projection of a phase)

- $p\notin L_y=\{(u,Eu)\}$ iff $Ea\ne b$. As $L_y$ is Lagrangian, $p$ anticommutes with some stabilizer, so by S45860 Lemma 1(1) $\Pi_\pm y=y_\pm/\sqrt2$ with Lagrangian $M=(L_y\cap p^\perp)+\langle p\rangle$.
- A vector of $M$ in $Z$: $(u,Eu)+\epsilon(a,b)$ with $u=\epsilon a$. For $\epsilon=1$ it is $(0,Ea+b)\ne0$, and it lies in $M$ iff $(a,Ea)\in p^\perp$, i.e. $a\cdot b+a^TEa=a\cdot(Ea+b)=0$. So $\Pi_\pm y$ is a phase iff $a\cdot(Ea+b)=1$. Checked, both signs.
- $a^TFa=\sum_iF_{ii}a_i$ for symmetric $F$ over $\mathbb F_2$; with $b=E_ha$ this gives $\mathrm{diag}(E+E_h)\cdot a=1$. Checked.
- Sanity check against S3505 with $J=\{j\}$ ($p=(e_j,0)$, $\Pi^{(-)}=\frac{I-X_j}2$): the support codimension there is $t=R_J-\rho_J$, which is $0$ iff $M_{jj}=1$ (row nonzero, i.e. $Ea\ne b$). Lemma 2 gives $E_{jj}=1$. Agreement.

### Lemma 3 (pairing rank)

- On $Y_Q$ all $E\in Q$ agree, so $K_Q=\{(y,E_qy):y\in Y_Q\}$ for any $q\in Q$. $\omega((y,E_qy),(y',E_{q'}y'))=y^TE_{q'}y'+y^TE_qy'$ by symmetry of $E_q$. The rank of a restricted form is at most the rank of the form. Checked. For $Q=\{B\}$, $Q'=\{B'\}$ it recovers $D(L_B,L_{B'})=\mathrm{rank}(B+B')$ of S44940, since $a(\Lambda,\Lambda')=D(\Lambda,\Lambda')$ for Lagrangians.

### Consequence for the S45860 recursion

Checked against the proof file: (L1) returns the list; (L2) returns an orthonormal basis of the logical space, which may be taken to be the characters, phases after encoding by Lemma 1; (F) and (G) encode along $K=\bigcap\mathcal L(Y)$, resp. $K_{Q_j}$, which lie in a phase Lagrangian and so meet $Z$ only in $0$; by induction every logical list is a list of phases. (S): its code spaces are $\langle p\rangle$-sectors with $\langle p\rangle\cap Z=0$, so the encoding is phase-safe and only the projected states can fail, exactly as Lemma 2 says. For a list of real phases the heavy $p$ lies in a real (alternating) Lagrangian, so every state not fixed by $p$ projects to a non-phase. Correct.

### Errors or gaps

None in the mathematics. Fixes for the card (not to the proofs):
1. Lemma 1: say "a Clifford encoding of the kind (E)" rather than "the encoding (E)" (see above).
2. Add S3505 to `related` (or `uses`): Lemma 2 is its case $|J|=1$ transported by a phase-preserving map.

### Novelty

- Lemma 1: not a card. S44940 identifies phases with Lagrangians $L_B$ but never encodes; S45300/S45860 encode stabilizer states with no phase claim. New, though elementary.
- Lemma 2: not a card in this form, but its content for $X$-type Paulis is S3505 with $|J|=1$ (S45860 Lemma 1(1) plus S3505 after the map $f\mapsto\bar\phi_0f\circ A$). Should cite S3505. The real-phase corollary is the support-codimension phenomenon recorded in S41161 (not re-read by me either).
- Lemma 3: a one-line computation generalising $D=\mathrm{rank}(B+B')$ of S44940 to intersections. Not a card.
- S4490 contains only the class convention; no overlap.

Verdict: Correct

# 03-referee-s46541

## Referee report: proposed S46541 (Theorem A, variable-radius centre frames)

Independent referee, 2026-12-07. Source: `README.md#01-agent-multiscale`, Sections 0 and 2. Cards read: S4540 ($\lambda^*$), S4547 ($\tau$), S44940, S45860 (card and proof file, tool (Gersh)), S44620 and S45420 as quoted there.

### Statement as I read it

Phases $y_1,\dots,y_k$; distinct classes $C_1,\dots,C_q$, $\Lambda_j=L_{C_j}$; assignment $c$; $U_j$ the union of the expansion supports in $\mathcal B(\Lambda_j)$ of the $y_i$ with $c(i)=j$; $N_j=|U_j|$; $D_{jj'}=\mathrm{rank}(C_j+C_{j'})$; $\rho_j$ as displayed. If $\rho_j\le\eta<1$ for all $j$, then $U=\bigcup U_j$ consists of phases, spans every $y_i$, has Gram spectrum in $[1-\eta,1+\eta]$, and $\tau(\mathrm{span}\{y_i\})\le(1-\eta)^{-1}\sum_i2^{d_i}$.

### Checked

1. **Phases.** $\mathcal B(L_C)=\{\phi_C(-1)^{u\cdot x}\}$: the $2^n$ functions are phases of class $C$, orthonormal for $\mathbb E\bar fg$, and every state with Lagrangian $L_C$ is one of them up to a scalar (S44940, second bullet; directly: the ratio $r$ of two phases of class $C$ satisfies $r(x+y)=r(x)r(y)$, so $r=\pm1$-valued character). So each $U_j$ is an orthonormal list of phases.
2. **Expansion count.** All vectors of $\mathcal B(\Lambda_j)$ share the Lagrangian $\Lambda_j$, so by S44620(1) each coefficient of $y_i$ has modulus $0$ or $2^{-d_i/2}$, $d_i=D(L_{y_i},\Lambda_j)=\mathrm{rank}(E_{y_i}+C_j)$ (S44940). Parseval forces exactly $2^{d_i}$ nonzero coefficients. Hence $y_i\in\mathrm{span}\,U_{c(i)}$ and $N_j\le\sum_{c(i)=j}2^{d_i}$.
3. **Cross overlaps.** For $u\in U_j$, $u'\in U_{j'}$, $j\ne j'$: $D(L_u,L_{u'})=D(\Lambda_j,\Lambda_{j'})=D_{jj'}\ge1$, so $|\langle u,u'\rangle|\in\{0,2^{-D_{jj'}/2}\}$. The number of nonzero entries in a row of $G_{jj'}$ is at most $\min(N_{j'},2^{D_{jj'}})$ (the expansion of $u$ in $\mathcal B(\Lambda_{j'})$ has exactly $2^{D_{jj'}}$ terms), and in a column at most $\min(N_j,2^{D_{jj'}})$.
4. **Schur test.** $\|G_{jj'}\|\le\sqrt{(\max\text{row sum})(\max\text{column sum})}\le\sqrt{\min(N_j,2^D)\min(N_{j'},2^D)}\,2^{-D/2}$. This is exactly the $j'$-term of $\rho_j$. Checked.
5. **Block Gershgorin.** Diagonal blocks are identities (item 1). (Gersh) of the S45860 proof file, whose short proof I rechecked (take the block maximising $\|x_j\|$), puts every eigenvalue in $\bigcup_j[1-\rho_j,1+\rho_j]\subseteq[1-\eta,1+\eta]$. Checked.
6. **Admissibility for $\tau$ (S4547).** $\tau(V)=\min\dim W/\lambda^*(W)$ over $W\supseteq V$ with a basis of phases, $\lambda^*(W)$ the largest least Gram eigenvalue over phase bases of $W$ (S4540). Since $\eta<1$ the Gram matrix of $U$ is positive definite, so $U$ is linearly independent and is a phase basis of $W:=\mathrm{span}\,U\supseteq V$. Then $\lambda^*(W)\ge\lambda_{\min}(G(U))\ge1-\eta$ and $\dim W=|U|\le\sum_jN_j\le\sum_i2^{d_i}$. So $\tau(V)\le|U|/(1-\eta)\le(1-\eta)^{-1}\sum_i2^{d_i}$. The superspace is allowed by the definition; nothing requires $W=V$. Checked.
7. **Edge cases.** A centre with no assigned state has $N_j=0$ and contributes $0$ to every $\rho$; distinct classes give disjoint ray sets $U_j$, so $U$ has no repeated rays. $U_j$ may be any superset of the expansion supports inside $\mathcal B(\Lambda_j)$ with $N_j=|U_j|$; the Gram bound is unchanged (only the final size bound $\sum_i2^{d_i}$ uses the exact supports).

### Errors or gaps

None. Minor card fixes:
1. `uses` should include S44940 (for $D(L_B,L_{B'})=\mathrm{rank}(B+B')$ and for the identification of $\mathcal B(L_C)$ with phases), and S4540 is reached through S4547.
2. The sentence "SC (S46501, PR 193) is the case of one radius $R$ and $\eta=\frac12$" is outside the theorem. I could not check it: S46501 is not a card in this worktree as far as I could reach (no directory listing available to me). It should stay in the Description, not the Statement.

### Novelty

The ingredients (overlaps $0$ or $2^{-D/2}$, block Gershgorin, Schur) are S44620 and S45860. The single-centre case is the thickening frame of S45420 read in phases (as S44940 did for S44860). The variable-radius, multi-centre form with the $\min(N,2^D)$ cutoff is not an existing card among S44620, S44940, S45420, S45860, S40640, S46060 or S4547. It is a modest but correct statement.

Verdict: Correct

# 04-referee-s46542

## Referee report: proposed S46542 (Theorem B and Corollary B1, the centre-frame barrier)

Independent referee, 2026-12-07. Source: `README.md#01-agent-multiscale`, Sections 2 (Remark) and 3. Cards read: S4461, S4540, S4547, S40640, S40641, S42821, S44940, S46060, the S39565 attempt lines (in the S4580 dossier), and my report `referees.md#03-referee-s46541` on Theorem A.

### Theorem B: checked

- Edge $ii'$ with $c(i)=j\ne j'=c(i')$: $D=D_{jj'}\ge1$ (distinct classes). $N_j\ge2^{d_i}$, $N_{j'}\ge2^{d_{i'}}$ because $U_j$ contains the full expansion support of $y_i$ (exactly $2^{d_i}$ vectors). Triangle inequality (S44620): $D\le d_i+D(L_{y_i},L_{y_{i'}})+d_{i'}\le d+\delta+d'$.
- The $j'$-term of $\rho_j$ is at least $2^{(\alpha+\beta-D)/2}$, $\alpha=\min(d,D)$, $\beta=\min(d',D)$. If $d,d'\le D$ it is $\ge2^{-\delta/2}$; if $d>D$ it is $2^{\beta/2}\ge1\ge2^{-\delta/2}$; symmetric. So $\rho_j\ge2^{-\delta/2}>\eta$, contradiction. Checked.
- Connectivity makes $c$ constant; then $U=U_1\subseteq\mathcal B(\Lambda_1)$, $|U|\ge2^{\max_id_i}$, and $\Delta\le d_i+d_{i'}$ for a diametral pair gives $\max d_i\ge\lceil\Delta/2\rceil$. Checked.

### Precise class of certificates covered

Theorem B is about one certificate: frames of the exact form of Theorem A (each $U_j$ contains the full expansion support in $\mathcal B(\Lambda_j)$ of every state assigned to $j$, every input assigned to one centre, centres phase Lagrangians $L_{C_j}$), certified by the quantity $\rho_j$ (Schur with the $\min(N,2^D)$ cutoffs, then block Gershgorin), with $\eta<2^{-\delta/2}$. It says nothing about:
1. the true Gram spectrum of a multi-centre frame (only the certificate fails);
2. frames that use centre-basis vectors but write an input across several centres. Example on the B1 chain: the orthonormal phase basis $e_0=1$, $e_k=\psi_{k-1}(-1)^{x_k}$ of S4461 has $e_k\in\mathcal B(L_{C_{k-1}})$, $C_{k-1}=\mathrm{diag}(1^{k-1}0^{n-k+1})$: one vector from each of $s$ centre bases, Gram $=I$, yet $\phi_j\in\mathrm{span}(e_0,\dots,e_j)$ is spread over $j+1$ centres. So the hypothesis "every input lies in the span of one $U_j$" in the Section 2 Remark is exactly what the barrier needs;
3. certificates with $\eta\in[2^{-\delta/2},1)$ (allowed by Theorem A). See the optional strengthening below.

The phrase in B1(1) "(in particular SC's $\eta=\frac12$, at any scale or combination of scales)" is supported only through the informal Remark of Section 2, which is not a theorem and itself restricts to frames of Theorem A form. SC (S46501, PR 193) is not reachable in this worktree, so I could not check that its certificate is $\rho_j\le\frac12$. **Required wording fix:** drop the parenthetical from the card, or replace it by "(including any multi-scale construction whose frame and certificate are of the form of Theorem A)". The card summary in Section 7 already omits it, so the fix is to keep it that way.

### Corollary B1: checked

- Classes: $i^{x}$ on one bit has $B=1$ ($x=y=1$: $1=i\cdot i\cdot(-1)^B$), so $\phi_j$ has class $\mathrm{diag}(1^j0^{n-j})$, $D(\phi_j,\phi_l)=|j-l|$ (S44940), the distance-one graph is a path, $\Delta=s-1$. (1) is Theorem B with $\delta=1$, $\eta<2^{-1/2}$. Checked.
- Toeplitz bound: $G_{jl}=\prod_{j<m\le l}\mathbb E\,i^{x_m}=\rho^{l-j}$, $\rho=\frac{1+i}2$, $|\rho|=2^{-1/2}$ (independent coordinates). Symbol $f=\mathrm{Re}\frac{1+z}{1-z}=\frac{1-|z|^2}{|1-z|^2}$, $z=\rho e^{i\theta}$, rechecked; $|1-z|\in[1-2^{-1/2},1+2^{-1/2}]$; $\frac{1/2}{(1+2^{-1/2})^2}=\frac1{3+2\sqrt2}=3-2\sqrt2$ and symmetrically $3+2\sqrt2$. Sign convention of $\hat v$ only reflects $\theta$. The list is then a phase basis of $V$ with $\lambda_{\min}\ge3-2\sqrt2$, so $\tau(V)\le(3+2\sqrt2)s$. Correct.
- Rotation-walk remark: $e^{i\pi/4}2^{-1/2}(1-i(-1)^{x})$ equals $1$ at $x=0$ and $i$ at $x=1$. Correct.

### Novelty and comparison

- **B1(2) is known and weaker than known.** $V=\mathrm{span}\{\phi_j\}$ is the span of the S4461 chain with $L=s-1$ ($\psi_k=(1+i)\psi_{k-1}-iB_k$, as in S42821), and S4461 gives the orthonormal phase basis $e_k$ above, so $\tau(V)=s$ exactly ($\tau\ge\dim V$ as $\lambda^*\le1$); S4547's Description already lists "chain of S4461, $\tau=s$". The Toeplitz spectrum is S46060 item 2 (geodesic rotation walk, all pairs geodesic) after conjugation by $\mathrm{diag}(e^{i\pi j/4})$. **Fix:** state B1(2) as $\tau(V)=s$ citing S4461, S4547, keep the Toeplitz bound as a remark citing S46060; add S4461, S46060, S44940 to `uses`/`related`. This makes the barrier sharper: $2^{\lceil(s-1)/2\rceil}$ against $\tau=s$.
- **S39565 side finding / S40641, S42821.** Consistent. The side finding is the same basis $\psi_k=\prod_{j\le k}i^{\ell_j}$ for compressed forms $\ell_j$ on $n<s$ bits; with $\ell_j=x_j$ the Gram is exactly the Toeplitz matrix above, and S42821 records $\lambda_{\min}\ge\frac34(3-2\sqrt2)$ for the compressed choice. On a compressed chain $\Delta\le n$, so Theorem B gives at most $2^{\lceil n/2\rceil}$ there; the exponential-in-$s$ loss needs $n\ge s-1$, as in B1.
- Theorem B is not a duplicate of S40640 (pairwise-overlap leaf tests on $\lambda_{\min}$, $\lambda^*$ of the list) or S40641; it is a barrier for a different certificate (centre frames). New as a card.

### Optional strengthening (verified)

For $\delta=1$ and any $\eta<1$: a centre with two neighbouring centres has $\rho_j\ge2\cdot2^{-1/2}>1$, so at most two centres are used. With two, write $a,b$ for the largest radii; $\rho<1$ forces $a,b<D$ and $a+b<D\le a+b+1$, and $\Delta\le2D-1$, so $|U|\ge2^{\max(a,b)}\ge2^{(\Delta-1)/4}$. On the chain, every Theorem-A certificate with $\eta<1$ costs $2^{(s-2)/4}$.

### Errors or gaps

No mathematical error. Card fixes: the B1(1) parenthetical (above); B1(2) as $\tau(V)=s$ with credit to S4461/S4547/S46060.

Verdict: Correct

# 05-referee-s46543

## Referee report: proposed S46543 (Theorem C, Proposition C1)

Referee: independent fresh-context agent (did not write the proofs), 2026-12-07. Source: `README.md#01-agent-multiscale`, Sections 0, 1, 4. Cited material read: the S45860 proof (`attacks/auto-S44101-heavy-splits/README.md#01-sqrt-frames`, Lemmas 1-4, "Merging at threshold $T$", "Depth", "Window"), the statements of [[S4547]], [[S4540]] (definition of $\lambda^*$), [[S44940]], [[S45220]], [[S45420]] and [[S45860]] (titles and statuses in `ledger/objects/object-S0001--conditioning.md`; all refereed).

### What was checked

**Section 0 conventions.** For a phase $\phi$ of class $B$, $(X^y\phi)(x)=\phi(x+y)=\phi(y)(-1)^{x^TBy}\phi(x)=\phi(y)(Z^{By}\phi)(x)$, so $L_\phi=\{(y,By)\}$. Phases of class $C$ are $\phi_C$ times characters, so $\mathcal B(L_C)$ consists of phases. The expansion count $2^d$ follows from [[S44620]](1) (overlaps $0$ or $2^{-d/2}$, squares summing to $1$). Multiplication by $\bar\phi_{B_0}$ shifts classes by $B_0$ (the conjugate has the same class, the cocycle being real), composition with invertible $A$ sends $B$ to $A^TBA$, both are $\mathbb E$-unitaries permuting phases up to unimodular scalars, so they preserve $\tau$ (Gram matrices change by a diagonal unitary conjugation). $\tau(V)\le\dim W/\lambda_{\min}(G(P))$ is the definition in S4547 with $\lambda^*$ of S4540 (largest least Gram eigenvalue over phase bases).

**Lemma 1.** $K\cap Z=0$ gives $K=\{(y,Cy):y\in Y\}$; isotropy is $y\cdot Cy'=Cy\cdot y'$, so the form $\beta$ is well defined and symmetric, and $By=Cy$ on $Y$ (pair with every basis vector). Multiplying by $\bar\phi_B$ sends $K$ to $\{(y,0)\}$; $A$ moves $Y$ to $Y_0$. The joint eigenspaces of signed $X^{Y_0}$ are $g(x')(-1)^{w\cdot x''}$, $J_0$ is an isometry, and phase-ness transfers both ways (product; restriction to $x''=0$). $J$ is a Clifford encoding, so it maps stabilizer states and Lagrangians as claimed and preserves $D$ and pairing ranks. Correct.

**Lemma 2.** $M=(L_y\cap p^\perp)+\langle p\rangle$; an element of $M\cap Z$ with $\epsilon=1$ is $(0,Ea+b)\ne0$, present iff $\omega((a,Ea),(a,b))=a\cdot b+a\cdot Ea=0$. Hence phase iff $a\cdot(Ea+b)=1$; with $b=E_ha$ this is $\sum_i(E+E_h)_{ii}a_i=1$. Correct. (Not used by Theorem C, only by the Consequence and Section 6.)

**Lemma 3.** $(y,w)\in L_E$ iff $w=Ey$, so $K_Q=\{(y,E_qy):y\in Y_Q\}$, and $\omega((y,E_qy),(y',E_{q'}y'))=y^T(E_q+E_{q'})y'$ by symmetry. Correct.

**Theorem C, phases.** At (F) and (G) the subspaces $K$, $K_{Q_j}$ are intersections of Lagrangians of logical phases, hence meet the logical $Z$ only in $0$, and Lemma 1 applies at the logical level. Leaves output $Y$ or a subset of $\mathcal B(L_C)$. By induction every output is a list of phases on the original $n$ bits. Correct.

**Size.** At (F) every $y$ contains $K$ in $L_y$; at (G) every $y\in Y_j$ contains $K_{Q_j}$; so each state is in exactly one part. A (TH) leaf returns at most $\sum_y2^{\mathrm{rank}(E_y+C)}\le|Y_\ell|2^d$ vectors ($D(L_y,L_C)=\mathrm{rank}(E_y+C)$ by S44940). Correct.

**Window.** Leaves are orthonormal ((L1): distinct rays with one Lagrangian are orthogonal; (TH): a subset of one orthonormal basis). (F): orthogonal sectors, hull. (G): the child frames are encoded into their sectors, so $U_j$ lies in $V_j$ as Lemma 4 of S45860 requires; Lemma 4 uses only the stopping rule $a\ge T$ between final classes and $\sum_js_j\le k$, $q\le k$. Depth: at (G), $K_{Q_j}\ne0$ gives $m'\le m-1$, and Lemma 2 of S45860 gives $m'=\mathrm{codim}K_{Q_j}\le(|Q_j|-1)T\le kT-T$, so $m'\le\lfloor kT\rfloor-1$; $d(Y)=\min(m,D^*)$ drops by at least $1$ at each (G) and does not grow at (F); at most $D^*=\lfloor kT\rfloor$ nodes (G) per path. With $T=10L+12$, $2^{T/2}=2048k^5\ge132k^{7/2}\ge3k^{5/2}T$ (as $T\le22L\le44k$), so $D^*\cdot\frac32k^{3/2}2^{-T/2}\le\frac12$, and the induction keeps $\beta\le\frac32$ at every (G). Window $[\frac12,\frac32]$, hence $U$ is independent and $\tau(\mathrm{span}\,Y)\le|U|/\frac12\le2k2^d$. Correct.

**Proposition C1.** Class of $i^{x_l}$ is $e_le_l^T$, so $E_j=\mathrm{diag}(1^j0^{n-j})$. (L1) fails ($s\ge2$ distinct classes). (TH) fails: $\mathrm{rank}(E_0+C)+\mathrm{rank}(C+E_{s-1})\ge s-1$ forces $2d\ge s-1$. (F) fails: $K=\{(y,0):y\in\ker E_{s-1}\}=0$. (G) fails: if $q\ge2$, with $Q\ni0$ and $i$ the least index outside $Q$, Lemma 3 at $(i-1,i)$ gives $a(K_Q,K_{Q'})\le1<T$, against the stopping rule. So $\mathrm{PF}_d$ reaches (X). Correct.

### Is "the procedure succeeds" a precise, checkable condition?

Yes, once two points the file leaves implicit are recorded. Both hold; I checked them.

1. **The merge partition does not depend on the run.** The file says "one fixed run per node". Only the final partition (not the tree) is used by $\mathrm{PF}_d$, and it is canonical: if $\tilde Q\supseteq Q$, $\tilde Q'\supseteq Q'$ then $K_{\tilde Q}\subseteq K_Q$, $K_{\tilde Q'}\subseteq K_{Q'}$, so $a(K_{\tilde Q},K_{\tilde Q'})\le a(K_Q,K_{Q'})$. By induction over the merges of one run, each of its classes lies inside a final class of any other run (a merge with $a<T$ of two classes sitting in distinct final classes of the other run would contradict that run's stopping rule). So two runs refine each other and coincide.
2. **Success does not depend on the encodings $J$.** Two choices of $J$ for one sector differ by a logical unitary that maps phases to phases and stabilizer states to stabilizer states, hence permutes phase Lagrangians (Lagrangians meeting $Z$ in $0$) and preserves $D$, intersections and pairing ranks. Each test, (L1) the number of Lagrangians, (TH) existence of a phase Lagrangian within $D\le d$ of all $L_y$, (F) $K\ne0$, (G) $q\ge2$, is invariant, so by induction so is failure.

So "$Y$ is $d$-decomposable" is a property of $(Y,k,d)$, decidable by a finite search (the (TH) test ranges over the finitely many classes on $m$ bits). Theorem C is also correct as written with arbitrary fixed choices, since its proof never uses uniqueness.

**Required wording for the card.** The statement must carry the parameters: decomposability depends on $k$ through $T=10\log_2(2k)+12$, and $\mathrm{PF}_d$ has no (L2) and no (S) step (Proposition C1 depends on this). The card statement should define $\mathrm{PF}_d$ in full (cases (L1), (TH), (F), (G), (X) with the merge rule of S45860), or cite the file section and state $T$ explicitly. It should also say that the merge partition is the unique final partition.

### Minor points (no effect on correctness)

- Lemma 1 says $J$ "is the encoding (E) of S45300 (Lemma 2)". It is *an* encoding of that type (a Clifford onto the sector). Any such encoding serves S45860, as point 2 above shows.
- Theorem C's last proof paragraph says the S45860 Depth argument "uses only its Lemmas 2 and 4 and that $K_{Q_j}\ne0$". This is accurate for (G). (F) needs only that $d$ does not grow, which is immediate.
- C1's "(and $T\ge2$)" is automatic, since $T\ge22$; what is used is $T>1$.
- `uses` for S46543 should include [[S44620]] (orthogonality at (L1), expansion count). [[S45300]] is used through Lemma 1 and S45860's (E).

### Novelty

- Not a duplicate. [[S45860]], [[S45300]] and [[S45420]] give *stabilizer* frames. A stabilizer frame does not bound $\tau$, which needs phase bases. The new content is phase safety (Lemma 1, a separate card S46540) and dropping the unsafe steps (S) and (L2).
- [[S44940]] covers phase lists with few classes. Theorem C covers lists with many classes provided they decompose at radius $d$, so it is not subsumed.
- C1 shows honestly that the class is restrictive: it misses the simplest chain, which [[S46544]](3) covers.
- Observation for the coordinator: one might widen the leaf (TH) to "within $d$ of a geodesic chain of classes", using S46544(3) or S40643 (see the S46544 report). This is not automatic. Lemma 4 needs a leaf window $[\alpha,\beta]$ with $\beta\le\frac32$. The superspace bases of S4545 and S40643 control only $\lambda_{\min}\ge\frac12$, and their $\lambda_{\max}$ was not checked here. So this is a possible strengthening, not a defect.

Verdict: Correct

# 06-referee-s46544

## Referee report: proposed S46544 (Proposition D)

Referee: independent fresh-context agent (did not write the proofs), 2026-12-07. Source: `README.md#01-agent-multiscale`, Sections 0 and 5. Cards read: [[S4545]], [[S4547]], [[S4540]] ($\lambda^*$), [[S45220]], [[S40643]]. Titles and statuses of [[S44940]], [[S45420]], [[S46180]] and [[S43300]] come from `ledger/objects/object-S0001--conditioning.md`. All cited cards are refereed.

### Definitions checked

- **$N_0$.** $r_0=\lceil2\log_2(2s)\rceil$, $N_0=(r_0-1)\binom s2$, verbatim as in S4545. In (3), $N_0(N)$ is the same expression with $s\to N$. Consistent.
- **Geodesic chain.** $\mathrm{rank}(C_0+C_r)=\sum_{i<r}\mathrm{rank}(C_i+C_{i+1})$. Since $D(L_C,L_{C'})=\mathrm{rank}(C+C')$ (S44940), this is exactly the geodesic condition of S45220 for the phase Lagrangians $L_{C_i}$. Well defined.
- **Alternating step.** "$S_i$ alternating (zero diagonal)". $S_i$ depends on the basis $M_i$, but the property does not. $x^TF_ix=(M_i^Tx)^TS_i(M_i^Tx)$ and $M_i^T$ is onto $\mathbb F_2^{r_i}$, so $S_i$ is alternating iff $F_i=C_i+C_{i+1}$ has zero diagonal. The card should state it in this intrinsic form. Steps with $r_i=0$ (a repeated class) give empty blocks and are harmless.

### Proof checked

**(1).** $f\mapsto(\bar\phi_{B_0}f)\circ A$ sends class $E$ to $A^T(E+B_0)A$. The conjugate phase has class $B_0$ because the cocycle $(-1)^{x^TB_0y}$ is real, and $(g\circ A)(x+y)=g(Ax)g(Ay)(-1)^{x^TA^TBAy}$. The map is an $\mathbb E$-unitary that maps phases onto phases up to unimodular scalars, with inverse of the same type. So $\tau$ is invariant: a phase basis of $W$ pulls back to a phase basis of the preimage with Gram matrix conjugated by a diagonal unitary.

A normalised phase $\psi$ of class $\mathrm{diag}(\delta)$ satisfies $\psi(x+e_k)=\psi(x)\psi(e_k)$ when $x_k=0$, since $x^T\mathrm{diag}(\delta)e_k=\delta_kx_k=0$. Hence $\psi=\prod_k\omega_k^{x_k}$. From $1=\psi(0)=\omega_k^2(-1)^{\delta_k}$ we get $\omega_k\in\mu_4$. These are exactly the product phases of S4545, and spans ignore scalars. S4545 gives $\dim W\le s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$ with Gram least eigenvalue $\ge\frac12$, so $\tau\le2s(1+N_0)^{\lfloor\log_{4/3}s\rfloor}$, and $\log_2$ of this is $O(\log^2s)$. Correct.

**(2).** $C_0+C_r=\sum_iF_i$, so $\sum r_i=\mathrm{rank}(C_0+C_r)\le\dim\sum_iI_i\le\sum r_i$, which forces a direct sum. With $M_i^+M_i=I_{r_i}$, $P_i=M_iM_i^+$ fixes $I_i$. So $P_iF_i=F_i$, and transposing gives $F_iP_i^T=F_i$. Hence $F_i=M_iS_iM_i^T$ with $S_i=M_i^+F_i(M_i^+)^T$ symmetric, and $\mathrm{rank}\,S_i\ge\mathrm{rank}\,F_i=r_i$, so $S_i$ is invertible. Put $A^T=\tilde M^{-1}$. Then $A^TM_i=E_i$ (the unit columns of block $i$), so $A^TF_iA=E_iS_iE_i^T$, and $A^T(C_j+C_0)A=\sum_{i<j}A^TF_iA=\bigoplus_{i<j}S_i\oplus0$. Correct.

Typo: the statement indexes the steps $i=0,\dots,r-1$ ($F_i=C_i+C_{i+1}$), while the proof writes $[M_1|\cdots|M_r]$. Use one indexing. Also, $r$ is overloaded: it is the chain length, while $r_0$ and $r_i$ denote other quantities. Rename the chain length.

**(3).** Each $y_i$ with $\mathrm{rank}(E_i+C_j)\le d$ has at most $2^d$ nonzero coefficients in $\mathcal B(L_{C_j})$, and these are phases of class $C_j$. The expanded list has $N'\le N=s2^d$ phases, all of chain classes, and its span contains $V$. By Albert's theorem, a nondegenerate non-alternating symmetric form over $\mathbb F_2$ has an orthogonal basis, and every scalar of $\mathbb F_2^\times$ is a square, so the form is congruent to $I$. With $Q=\bigoplus_iQ_i\oplus I$, $Q_i^TS_iQ_i=I_{r_i}$, every $(AQ)^T(C_j+C_0)(AQ)$ is diagonal. Part (1) then applies to the expanded list, and $\tau$ is monotone under inclusion ($W\supseteq V'\supseteq V$). The bound is increasing in $N$, and $N'=1$ is trivial. $\log_2$ of the bound is $O(\log^2N)=O((d+\log s)^2)$. Correct.

### Novelty and duplication

- **S45220.** It gives a general Clifford sending a geodesic stabilizer list to a product of $|0\rangle,|1\rangle,|\pm\rangle$. Such a Clifford destroys full support, so it says nothing about $\tau$. Part (2) is the phase-preserving refinement, with images block-diagonal rather than product, and the file credits S45220 for it. This is not a duplicate, but the card should list S45220 in `related`. The same holds for [[S45420]] and [[S46180]] (stabilizer frames for thickened and geodesic chains, not phase bases).
- **S4545.** Part (1) is S4545 transported by a phase-preserving change of variables. The transport is new but elementary. I found no carded duplicate among S4545, S40643, S43300, S45220, S45420 and S46180. My search covered only the conditioning-tag index, without grep.
- **S40643 closes the stated gap.** This is the main finding. The Remark of Section 5 says alternating steps need "a 2-bit-block analogue of S4545 with phase bases" and marks it a **Gap**. Section 6, attempts line 3 and the hand-back repeat that alternating steps are open. That analogue is already carded and refereed, as [[S40643]] (block-product phases in local codes, $\tau\le2s(1+(D_{\rm loc}-1)N_0)^m$, $m=\lfloor\log_{A/(A-1)}s\rfloor$). Argument:
  - An alternating nondegenerate form is congruent to $H^{\oplus r_i/2}$. After the congruence, every chain class is block-diagonal, with 1-bit blocks (entries in $\{0,1\}$) and 2-bit blocks (entries in $\{0,H\}$).
  - A normalised phase of block-diagonal class factors over the blocks. The same computation as in (1) applies: $x^TBx'=0$ for $x,x'$ supported on different blocks.
  - The letters are at most $4$ on a 1-bit block and at most $8$ on a 2-bit block: 4 characters for class $0$, and $(-1)^{x_1x_2}$ times 4 characters for class $H$. All of them lie in the trivial code of dimension at most $4$.
  - So S40643 with $A=8$ and $D_{\rm loc}=4$ gives $\tau(V)\le2N(1+3N_0(N))^{\lfloor\log_{8/7}N\rfloor}=2^{O((d+\log s)^2)}$ for every $d$-thickened geodesic phase chain, alternating steps included. In particular this covers the drifting alternating walk in its geodesic regime, which Section 6 calls "the gap of Section 5".

This does not make any part of Proposition D false. Before the card is built, the coordinator should do one of two things: widen (3) to all geodesic chains (citing S40643; the statement is immutable once built), or add a successor card. The coordinator should also drop "alternating steps are open" from the attempts line and from Section 6. The recommended test case stays open for $n=s^\beta$ with $\beta<1$, where the walk is not geodesic.

### Minor

- `uses` for S46544 should add [[S44620]] (expansion count) and S46540/Section 0 (phase-preserving maps). If (3) is widened, it should also add S40643.

Verdict: Correct
