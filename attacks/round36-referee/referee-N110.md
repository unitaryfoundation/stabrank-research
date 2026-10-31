# Referee N110: S3513, S3514, S3515, S3518

Round 36, batch N110. Proof pointer for all four: `attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md`, Theorems 5.2, 6.1, 6.2, 6.3. Verdicts were reached before reading any History or referee file. Every step below was re-derived by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3513 | Correct | yes | Clause 1 is character orthogonality. Restriction (S4202 clause 1) plus the Gauss sum give support $\nu\oplus\mathrm{col}(G^TMG)$, modulus $2^{-\rho/2}$; the norm argument gives values in $\varpi^{-\rho}\mu_4$. |
| S3514 | Minor | no | Both displays and both valuations hold. The parenthetical $(-2)^k=i^{2k}\varpi^{2k}$ is false unless $4\mid k$ ($k=1$: $-2\ne-2i$); the true identity is $(-2)^k=i^k\varpi^{2k}$. Nothing depends on it. |
| S3515 | Minor | yes | All three clauses follow from the ultrametric on the S3514 display and S3506(3). Only slip: $D_{\mathrm{fs}}(M')$ is defined in no card; that hypothesis is unused and need only be read as $\alpha\ne0$. |
| S3518 | Minor | yes | Cover and Kraft sum follow from S3504(2) and S3505(2); annihilation is constancy in $z_{\bar S}$. Only slip: "weight-$2^{k+1}$" needs $w\ne0$, since $L_{S,0}=0$, where annihilation is vacuous. |

## 2. Clauses that stand

- **S3514** (Minor, literal "no"): clause 1 stands whole. In clause 2 the display $\alpha(-2)^ki^{q_B(\mathbf 1_S)}=\sum_j\beta_j[z^S]\hat\tau_j$, the valuation $v_\varpi(\alpha)+2k$ of the left side, and the valuation $v_\varpi(\beta_j)+2k-\mathrm{rk}(M^{(j)}_{S,S})$ of each non-zero summand all stand. Only the parenthetical unit identity fails. S3515 and every other user need only the display and the valuations.

The other three cards hold in full.

## 3. `uses` corrections

- **S3513:** add S3505 (the Gauss evaluation of clause 3 is route Theorem 3.2 with $J=[d]$). Remove S0420 (the depth bound of route Theorem 5.2(3) is not in the sealed text). S2323 and S4202 stay; the sealed citation of deprecated S3512 needs only clause 1, which S4202 clause 1 repeats.
- **S3514:** S3513 is named in the sealed "or equivalently" but the proof does not need it; add it to `related`, not `uses`. S3502, S3504, S3506 are all invoked.
- **S3515:** S3502 is listed but reached only through S3514; it may be removed. S3506 and S3514 are invoked.
- **S3518:** S2323 is listed but never invoked: the decomposition is a hypothesis and the proof runs for any full-support relation; move it to `related`. S3504 and S3505 are invoked.

## 4. Notes

**S3513.** Write $\psi(u)=\phi_j(z_0\oplus Gu)$, $M_W=G^TM^{(j)}G$. Then $\psi(u\oplus v)=\psi(u)+\psi(v)-\psi(0)+2u^TM_Wv$. Split $\mathbb F_2^d=K\oplus W'$ with $K=\ker M_W$. On $K$, $\psi-\psi(0)=2\nu\cdot v$, so the sum over $K$ vanishes unless $y\oplus\nu\in K^\perp=\mathrm{col}(M_W)$, a flat of dimension $\rho$. Squaring the sum over $W'$ and using non-degeneracy gives modulus $2^{\rho/2}$, so $|\hat\sigma|=2^{-\rho/2}$ on the flat. Since $2^d\hat\sigma\in\mathbb Z[i]$ has norm $2^{2d-\rho}$ and $2^d$ is a unit times $\varpi^{2d}$, we get $\hat\sigma\in\varpi^{-\rho}\mu_4\subseteq\varpi^{-\rho}\mu_8$. The route's reference to Theorem 3.2 fixes the character $\mathbf 1_J$; a general $y$ is a linear twist that leaves $M_W$ unchanged. Checks: $n=d=1$, $\phi=z$: $\hat\sigma(0)=\varpi/2=i\varpi^{-1}$. $n=2$, $d=1$, $G=(1,1)^T$, $M=I$: $\rho=0$, $\hat\sigma=\delta_{y,1}$. "Instead of $n$ levels" is right; see the flags for the route's $2n$.

**S3514.** $\varpi^2=2i$, so $i^{2k}\varpi^{2k}=(-2i)^k=i^k(-2)^k$, which equals $(-2)^k$ only if $4\mid k$. I graded this Minor rather than Wrong because the identity is a side remark: taking $[z^S]$ of the relation and using S3502(2) gives the display with no use of it, and $v_\varpi(-2)=2$ is all the valuation claim needs. Literal "no" so the coordinator sees it; a one-word repair suffices. The valuation of $[z^S]\hat\tau_j$ was rechecked: modulus $2^{k-\rho/2}$, norm $2^{2k-\rho}$. The bilinear identity of S3505 forces $\phi_j(0)=0$, so S3506 applies. If $\alpha=0$ the clause reads $\infty=\infty$. Check: $n=2$, $k=1$, $B=0$, $\hat\tau_l=(-1)^{z_l}$, $S=\{1\}$: $-2=-2+0$.

**S3515.** $D$ finite gives $\alpha\ne0$, so the sum is non-zero with valuation $D+2k$. Clause 1: some non-zero summand has valuation at most $D+2k$. Clause 2: if the minimum is below $D+2k$, the number of summands attaining it is even (residue field $\mathbb F_2$), so at least two, and any two leading digits sum to $0$ mod $\varpi$. Clause 3: with $M_{S,S}=0$, $\phi(u)=2\nu\cdot u$ on $\mathbb F_2^S$ and $[z^S]\hat\tau=(-1)^k2^k\mathbf 1[\nu=\mathbf 1_S]$, both directions. It needs $\phi_j(0)=0$, forced as in S3514. The route states only one direction; S3506(3) supplies the converse. Check: $n=k=1$, $\varpi(-1)^z=i\cdot i^z+(-i)^z$: $D=1$, $\rho=1$ for both terms, both at valuation $-1<D$, and the sum is $-2\varpi$, of valuation $3=D+2k$. Hypothesis $D\le D_{\mathrm{fs}}(M')$: read as a restriction it is harmless; it could not be an assertion, since S4202 records that depth is unbounded for dependent terms.

**S3518.** $\Pi_S^{(-)}F_{B,k}(0,z_{\bar S})=i^{q_B(\mathbf 1_S)}$, a non-zero constant, by S3504(2). The support of $\Pi_S^{(-)}\hat\tau_j$ is $\mathbb F_2^S\times A_{j,S}$ with codimension as stated: the rank of $M_{S,\bar S}$ modulo $\mathrm{col}(M_{S,S})$ equals $\mathrm{rk}(M_{S,[n]})-\mathrm{rk}(M_{S,S})$. Hence the cover, and $\sum2^{-t_{j,S}}\ge1$ by counting. Clause 2 holds on all of $\mathbb F_2^n$, not only on $z_S=0$. For $w\ne0$ the $2^{k+1}$ evaluation points are distinct. I kept "yes" because the label is correct for every $w$ with content and the claims of the clause hold at $w=0$. $M$ in $M'\le2M-1$ is undefined in the card but plays no role.

## 5. Flags outside the batch

- Route 13, line 202 (proof of S3502) has the same slip, $-2=i^2\varpi^2$; the true identity is $-2=i\varpi^2$. The sealed S3502 does not carry it.
- Route 13 Executive Summary item 6 says the S3518 checks annihilate low-rank states while evaluating non-trivially on $F_{B,k}$. That is the reverse of Theorem 6.3(3) and of sealed S3518, where $L_{S,w}$ annihilates $F_{B,k}$. Do not cite the summary.
- Route 13 Theorem 5.2(3) says "instead of $2n$" and the Executive Summary says "$v_{\min}-2d$". Sealed S3513 ($n$ levels, $\rho\le d$) is the sharp form.
- S3519 clause 1 repeats, citing S3512, the subflat bound $D_{\mathrm{fs}}(M')\le M'\log_2M'$ that S4202 corrected, and it is the only other card using $D_{\mathrm{fs}}$.
