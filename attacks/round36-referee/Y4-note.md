# Y4 note: proofs for S4202

Round 36, second step. Date 2026-10-30. Everything else in Y4's cards is already proved in a repository file. Notation of S0100 and S2323: $R=\mathbb Z[i]_{(\varpi)}$, $v=v_\varpi$.

## N1. Clause 2 of S4202

Fix $W$ of dimension $d$. Each $\hat\tau_{j,W}$ is a Clifford phase on the flat $\mathbb F_2^d$ (clause 1). Choose among them a basis of $V_W$, of size $m\ge1$.

$F_{B,k}$ has values in $\mathbb Z[i]$, so $t:=F_{B,k}|_W\in V_W\cap R^{2^d}=L_{V_W}$.

By S0100, $\varpi^{a_{\max}(V_W)}L_{V_W}\subseteq L_S(V_W)$, so $\varpi^{a_{\max}(V_W)}t\in L_S(V_W)$. By S0101, $e^{\min}(V_W,t)\le a_{\max}(V_W)$.

If $m\ge2$, S0420 on the flat $\mathbb F_2^d$ gives $a_{\max}(V_W)\le m\log_2m-(m-2)\le m\log_2m$. If $m=1$, write $V_W=\mathbb Q(i)\hat\tau$. The entries of $\hat\tau$ are units, so $L_{V_W}=R\hat\tau=L_S(V_W)$ and $a_{\max}=0=1\cdot\log_21$. Since $x\log_2x$ is nondecreasing on the positive integers and $m\le M'$, the bound $M'\log_2M'$ follows.

Under S2107, $a_{\max}(V_W)\le2\lceil\log_2m\rceil\le2\lceil\log_2M'\rceil$.

The stabilizer basis attaining $e^{\min}$ need not consist of the $\hat\tau_{j,W}$, nor of full-support states: $V_W$ may hold other rays. So clause 2 says nothing about the coefficients $\tilde c_j$.

$L=1$ and zero disparity are clause 1.

## N2. Clause 3 of S4202

Let the $\hat\tau_j$ be independent on $\mathbb F_2^n$.

Case $M'=1$: $\tilde c_1\hat\tau_1=F_{B,k}$ with $\hat\tau_1$ unit-valued and $F_{B,k}$ integral, so $v(\tilde c_1)\ge0$, and $-\min_jv(\tilde c_j)\le0=M'\log_2M'$.

Case $M'\ge2$: let $\mathcal N$ be the $2^n\times M'$ matrix with entries $\overline{\hat\tau_1(z)}\,\hat\tau_l(z)\in\mu_4$. Its distinct rows are the atom-value matrix of S0420. Independence gives rank $M'$, so there is a nonsingular $M'\times M'$ row-submatrix $N'$. Multiplying the relation by the unit-valued $\overline{\hat\tau_1}$ gives $\mathcal N\tilde c=\overline{\hat\tau_1}F_{B,k}\in R^{2^n}$, so $N'\tilde c=y$ with $y\in R^{M'}$.

Smith form over the DVR $R$: $N'=P\,\mathrm{diag}(d_1,\dots,d_{M'})\,Q$ with $P,Q\in GL_{M'}(R)$, $d_1|\cdots|d_{M'}$. Then $\tilde c=Q^{-1}\mathrm{diag}(d_l^{-1})P^{-1}y$, so $v(\tilde c_j)\ge-v(d_{M'})$ for every $j$.

S0420's display gives $v(d_{M'}(N'))\le v(\det N')-(M'-2)$. Here $\det N'\in\mathbb Z[i]\setminus\{0\}$, $|\det N'|^2\le M'^{M'}$ by Hadamard, and $2^{v(z)}$ divides $|z|^2$ for nonzero $z\in\mathbb Z[i]$, so $v(\det N')\le M'\log_2M'$.

Hence $-\min_jv(\tilde c_j)\le M'\log_2M'-(M'-2)\le M'\log_2M'$. With $M'\le2M-1$ this gives the last inequality.

The relation on $W$ is the level-$n$ relation multiplied by $\alpha$ and restricted pointwise. Its coefficients do not depend on $W$, and $\min_jv(\beta_j)=0$ by the choice of $\alpha$.

Only S0420's sealed display and Hadamard are used; the inequality $v(\tilde c_j)\ge-v(d_{M'})$ is the Smith form above, so the "proof of S0420" that N45 mentions is not needed.

## N3. S3513 and S3519

S3513's route (line 591) applies $2^{-d}H_u^{\otimes d}$ to $F_{B,k}|_W=\sum_j\tilde c_j\hat\tau_{j,W}$: the restriction of the level-$n$ relation, with the same coefficients. Sealed clauses 1 to 3 of S3513 use clause 1 of S4202 and a Gauss sum. No depth bound is sealed there. The cleared relation with $v(\alpha)\le D_{\mathrm{fs}}(M')$ is in route Theorem 5.2(3), not in the card. So S3513 stands as sealed, and N45's flag on S3513(3) does not touch it.

S3519 is `stated`, its proof withdrawn. Its clause 1 repeats the bound; the true reading is S4202 clauses 2 and 3.
