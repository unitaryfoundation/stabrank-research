# Round 37 referee batch R10

Cards S2482, S2487, S3803, S3804. Judged independently: no card History and no referee file was read. Proof pointers read: `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, `attacks/round35-repair/W2-B-note.md` N1, `literature/2610.06819v1.pdf` pp. 11-13.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2482 | Wrong | no | Card drops the route's orthogonality. $\tau,-\tau$ are distinct characters: with $k=1$, $|T|=3$, clause 1's identity fails and its bound gives $\epsilon_T\le2$ against true $3$. End bound with $d_{\min(q,m)}$ is also unproved for $m<q$. |
| S2487 | Minor | yes | Clause 1 holds with $r_{j,l}$ the rank of the polar form of the $\mathbb Z_4$-valued phase $\overline{\tau_j}\tau_l$; $q_j$ is undefined, and I supply the Gauss sum. Clause 2 is Lemma 3.3's proof with $K=k_{\mathrm{low}}$. |
| S3803 | Correct | yes | Termwise bound on the identity S3802; strictness from $F\cap\Omega_T\ne\emptyset$ and $|T|<\mu$; Markov for the count. Every clause checked. |
| S3804 | Correct | yes | Disjointness by counting; direction clause by note N1; $|T(x)|-|T|=1$ off $\Omega_T$ gives the equality via S3802 with $F=F_*$; codimensions by S3801 and sum $<1$. |

## 2. Clauses that stand

**S2482.** As sealed:

- Clause 1: the block-diagonalization $G_SV_\psi=V_\psi(2^{k-c}G_\psi)$ and the cancellation of $2^{k-c}$. Neither needs orthogonality.
- Clause 2, whole. Separation by $U_0$ forces distinct linear parts, so orthogonality is automatic.
- Clause 4, whole, reading general position as $\bigcap_iS_i\ne\emptyset$, which "$\mathrm{codim}_F$" presupposes.
- Clause 3: the eigenvalues of $2^cI_2-G_\psi$.

After adding the hypothesis $\sum_{x\in F}\tau_{j_1}(x)\tau_{j_2}(x)=2^k\delta_{j_1,j_2}$ (the route's parenthetical):

- Clause 1: the identity for $2^kc_{T_\psi}$.
- Clause 1: the end bound with $d_q$ in place of $d_{\min(q,m)}$, which is the sealed bound when every non-empty $T_\psi$ has $m(\psi)\ge q$.
- Clause 3: $m_\pm\le2^{c-1}$ and the bound, by the repair in the notes.

Not proved even then: clause 1's end bound with $d_{m(\psi)}$ when $1<m(\psi)<q$.

## 3. `uses` corrections

- S2482: listed, never invoked: S0423, S2220 (S2220 is generalized, not cited in the proof). Add nothing: the Woodbury identity is S4192(2), already listed.
- S2487: invoked, not listed: S2300 (Sinha-Lovitz Lemmas 3.2, 3.3 are its clauses 2, 3). Listed, never invoked: S2486 (only the name $S_{\mathrm{low}}(T)$; the card fixes its own index set).
- S3803: none.
- S3804: none.

## 4. Notes

**S2482.**

1. Counterexample, $n=3$: $s_1=\mathbf 1$, $s_2=i^{x_2+3x_3}(-1)^{x_1}$, $s_3=-i^{3x_2+x_3}(-1)^{x_1}$ on $\mathbb F_2^3$, plus the point states at $100,110,101,011,111$. These eight states are a basis of $\mathbb Q(i)^8$, so $L_V=R^8$. $T=\{1,2,3\}$, $A_T=\mathbb F_2^3$, $\Omega_T=\{b=000,\ p=010,\ r=001\}$.
2. Take $F=\{a=100,\ b\}$, $k=1$, $S=\{a\}$, $U_0=0$, $c=q=1$. The values $(\tau_j(a),\tau_j(b))$ are $(1,1),(-1,1),(1,-1)$: pairwise distinct affine $\pm1$-characters. $T_\psi=T$, $m=3$, $A_\psi=(1,-1,1)$, $G_\psi=3$, $2^c-G_\psi=-1\ne0$. All hypotheses hold.
3. Identity fails: $c=(0,1,0)$ gives $y(b)=1$, $\hat y_0=(1,1,-1)$, left side $(0,2,0)$, right side $(1,1,-1)+(1,-1,1)=(2,0,0)$. Bound fails: sealed $\epsilon_T\le2+v_\varpi(1)=2$. But $N_T=\begin{pmatrix}1&1&-1\\1&i&i\\1&-i&-i\end{pmatrix}$ has $\det=4i$ and all entries $\equiv1\bmod\varpi$, so its invariants have $v_\varpi=0,1,3$, and $\epsilon_T(V)=\epsilon_T=3$ since $L_V=R^8$.
4. Attack on it: the only escape is to read "distinct" as "distinct up to sign". The sealed text does not say so, the route's orthogonality parenthetical was dropped, S4192(2) (the identity's source) assumes it explicitly, and S2220(3) writes "pairwise distinct ... up to sign" when it means that.
5. With orthogonality: $\hat y_0=(2^kI-M_S^\top M_S)c$ is block-diagonal with blocks $2^{k-c}C_\psi$, $C_\psi=2^cI_m-A_\psi^\top A_\psi$. So $\epsilon_T\le2(k-c)+\max_\psi v_\varpi(d_m(C_\psi))$ and, from the route's identity, $\epsilon_T\le2k+\max_\psi v_\varpi(d_q(2^cI_q-G_\psi))$. I re-derived the spectral resolution and the identity; they are right.
6. Gap for $m<q$: the route's reason, that $A_\psi^\top(\cdot)^{-1}A_\psi$ has rank $\le\min(q,m)$, bounds a rank and says nothing about denominators. Test case $k=c\ge4$, $T=\{1,(-1)^{x_i}\}$, $m=c+1$, $|\Omega_T|=m$: there $v_2(d_m(2^cI_q-G))=2$, so the sealed bound would say every $m\times m$ $\pm1$ matrix ($m\ge5$) has last invariant with $v_2\le m+1$. I found neither a proof nor a counterexample under orthogonality; by Hadamard's bound a counterexample here needs $m\ge16$.
7. Clause 3: the route gives only eigenvalues, and clause 1 then yields $+4$, not $+2$. Repair: normalise $\tau_j(x_1)=1$ on $T_\psi$, so $A^\top A=2J_{m_+}\oplus2J_{m_-}$ and $C^{-1}=2^{-c}(I+J/(2^{c-1}-m_\sigma))$ on each block, giving $\epsilon_T\le2k+2\max v_2(2^{c-1}-m_\sigma)$, stronger than sealed. $m_\sigma\le2^{c-1}$ holds because the linear parts lie in one coset of $(U_0+\langle x_1+x_2\rangle)^\perp$.
8. Clause 2 checked directly: separation gives $\sum_{x\in S}\tau_j\tau_{j'}=q2^{k-c}\delta_{jj'}$, so $2^{k-c}(2^c-q)c_j=(\hat y_0)_j$. `scripts/r31_10_kraft_slicing_verify.py` tests only separated cases (clauses 2, 4), never clause 1's bound or clause 3.

**S2487.**

1. Trace: $\mathrm{Tr}(\Pi_{A_T}\Pi_{A_l})=|B_l|$, immediate.
2. Gauss sum, which the route calls standard. On $B_l=x_0+W$ write $\overline{\tau_j}\tau_l=\gamma i^{Q}$ and $\beta(w,w')=\frac12(Q(w+w')-Q(w)-Q(w'))\bmod2$, of rank $r$. A non-zero sum forces $Q$ trivial on $\mathrm{rad}\,\beta$, and squaring on $W/\mathrm{rad}\,\beta$ gives modulus $2^{r/2}$. So $|\sum_W|=2^{\dim W-r/2}$ and $\eta_{j,l}=2^{-(c_l+r)/2}$.
3. Reading of the sealed text: $q_j$ is undefined there. "$\overline{\tau_j}\tau_l$ ... with polar bilinear rank" and the minus sign fit $\tau_j=\gamma_ji^{q_j}$ with $q_j$ $\mathbb Z_4$-valued, and then the clause holds. If $q_j$ is the $\mathbb F_2$-part of $\kappa i^{\lambda}(-1)^{q}$ (route §4.2), it fails: $A_T=\mathbb F_2^2$, $\tau_j=1$, $A_l=\{x_2=0\}$, $\tau_l=i^{x_1}$ has $\eta=\frac12$ and common code dimension $4$, not $2^{-1/2}$ and $2$. A successor should define $r_{j,l}$ as above.
4. Code $\mathcal C_{j,l}$: S2300(2) with $d_1=d_2=1$ and $\|P_1P_2\|_{\mathrm{op}}=\eta$; the dimension is exactly $\eta^{-2}$.
5. Clause 2 uses more than Lemma 3.3's statement: the dimension $(2K)^{4r-6}$, the cluster data and the constant $(2K)^{2r-3}$ are in its proof (p. 12) and S2300's Description. Checked with $K=t=k_{\mathrm{low}}$. The procedure is index-based and ignores the $a_l$, so duplicate states and $|v_{\mathrm{low}}\rangle=0$ are covered. $\xi=\Lambda_S^2$ as in S2300.

**S3803.** $\sum_l\mathbf 1_{B_l\cap F}(x)=|T(x)|-|T|\le\mu-|T|$ on $F\setminus\Omega_T$, and S3802 gives the first bound. Strictness uses $F\cap\Omega_T\ne\emptyset$ and $|T|<\mu$. The count reads $B_l\cap F\ne\emptyset$ by convention, and each counted $l$ contributes at least $2^{-c_*}$. Edge cases $|F|=1$ and $|T|=\mu$ pass.

**S3804.** N1 is right: $p+q=u+w$ gives $p+u=q+w\in P\cap Q$. A point of $F_*\setminus\Omega_T\subseteq A_T$ has $T(x)\supsetneq T$, so $|T(x)|=\mu$. $F_*\cap\Omega_T=\Omega_T\ne\emptyset$ makes the sum $<1$, so four codimension-2 punctures are impossible. $l_1\ne l_2$ with equal flats is excluded by the same count.

## 5. Flags outside the batch

- S2220 (refereed): "pairwise distinct on $F$" has the same dropped orthogonality; with $\tau,-\tau\in T$ and $c\ge2$, clause 2's "full column rank" fails literally, unless "single affine-phase ray" excludes it. Not chased.
- `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Theorem 2.1 is stated with orthogonality, but its end bound carries the same $d_{\min(q,m)}$ gap; a card citing that bound should cite $C_\psi$ instead.
