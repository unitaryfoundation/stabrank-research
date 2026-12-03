# Referee report on S45020 (Lemma 1 of 01-product-floor.md)

Fresh-context referee, 2026-12-03. Every step re-derived; no claim of the proof file taken on trust.

## Statement checked

For nonzero letters $a_{ij}\in V_j$ (finite-dimensional complex spaces, no condition on the letters within a factor), if $\phi_i=\bigotimes_ja_{ij}$, $i=1,\dots,k$, are linearly independent, some $B\subseteq[N]$ with $|B|\le k-1$ has $a_1^B,\dots,a_k^B$ linearly independent; and $k-1$ cannot be lowered. The proof uses no inner product, so the Statement's "vector spaces" (the proof file's Notation says inner product spaces) is harmless.

## Step-by-step check

**Step 1, identity (1).** Under $V_{B\cup\{j\}}=V_B\otimes V_j$, $A_{B\cup\{j\}}c=\sum_ic_i\,a_i^B\otimes a_{ij}$. Applying $\mathrm{id}_{V_B}\otimes w$ gives $\sum_ic_iw(a_{ij})a_i^B=A_B(D^{(j)}_wc)$. So $c\in R(B\cup\{j\})$ implies $D^{(j)}_wc\in R(B)$. Correct for every $w\in V_j^*$, including $B=\emptyset$ (then $A_\emptyset c=\sum_ic_i$).

**Step 2, generic functional and monotonicity.** For $a_{ij}\ne0$ the annihilator $\{w:w(a_{ij})=0\}$ is a hyperplane of $V_j^*$. A vector space over an infinite field is not a finite union of proper subspaces, so $w^0_j$ with $w^0_j(a_{ij})\ne0$ for all $i$ exists and $D^{(j)}_{w^0_j}$ is invertible. Then (1) gives an injection $R(B\cup\{j\})\to R(B)$, so $r(B\cup\{j\})\ge r(B)$. Correct.

**Step 3, stalled set.** Assume $r(B)<k$ and $r(B\cup\{j\})=r(B)$ for every $j\notin B$.
- $X_j=R(B\cup\{j\})$ has $\dim X_j=k-r(B\cup\{j\})=\dim R(B)$. The invertible $D^{(j)}_{w^0_j}$ maps $X_j$ into $R(B)$ with the same dimension, so $D^{(j)}_{w^0_j}X_j=R(B)$. Checked.
- Hence $X_j=(D^{(j)}_{w^0_j})^{-1}R(B)$, and (1) for arbitrary $w$ reads $D^{(j)}_w(D^{(j)}_{w^0_j})^{-1}R(B)\subseteq R(B)$, i.e. $M^{(j)}_wR(B)\subseteq R(B)$. Checked; this uses the stall hypothesis separately for each $j\notin B$, which is what is assumed.
- $J=[N]\setminus B\ne\emptyset$ because $r([N])=k>r(B)$ (independence of the $\phi_i$). Checked.
- Iterated contraction: $(\mathrm{id}_{V_B}\otimes w_1\otimes\cdots\otimes w_p)(A_{[N]}c)=\sum_ic_i\prod_tw_t(a_{ij_t})\,a_i^B=A_B(\prod_tD^{(j_t)}_{w_t}c)$, by direct expansion. Since $D^{(j_t)}_{w_t}=M^{(j_t)}_{w_t}D^{(j_t)}_{w^0_{j_t}}$ and all these matrices are diagonal, hence commute, $\prod_tD^{(j_t)}_{w_t}=(\prod_tM^{(j_t)}_{w_t})E$. Checked.
- For $c\in Y=E^{-1}R(B)$, $Ec\in R(B)$, and each $M$ preserves $R(B)$, so $(\prod_tM)Ec\in R(B)$ and $A_B$ kills it. Checked.
- Pure tensors $w_1\otimes\cdots\otimes w_p$ span $(V_J)^*\cong\bigotimes_tV_{j_t}^*$ (finite dimensions). If $x\in V_B\otimes V_J$ satisfies $(\mathrm{id}\otimes\psi)x=0$ for all $\psi\in V_J^*$, write $x=\sum_\alpha e_\alpha\otimes y_\alpha$ over a basis $e_\alpha$ of $V_B$; then $\psi(y_\alpha)=0$ for all $\psi$, so every $y_\alpha=0$ and $x=0$. Checked.
- So $Y\subseteq R([N])$ with $\dim Y=\dim R(B)=k-r(B)>0$, contradicting $R([N])=0$. Correct.

**Step 4, greedy count.** $A_\emptyset c=\sum_ic_i$ is a nonzero functional on $\mathbb C^k$ ($k\ge1$), so $r(\emptyset)=1$. While $r(B_t)<k$, Step 3 provides $j\notin B_t$ with $r(B_t\cup\{j\})\ne r(B_t)$, hence $\ge r(B_t)+1$ by Step 2. Each step adds one factor and raises $r$ by at least one, so $r=k$ is reached after at most $k-1$ steps, giving $|B|\le k-1$. For $k=1$ the set $B=\emptyset$ works, since $a_1^\emptyset=1\ne0$. Correct.

**Sharpness.** On $N=k-1$ qubits take $|0^{k-1}\rangle$ and $e_t$ (a single $1$ at qubit $t$), $t=1,\dots,k-1$: $k$ distinct computational basis vectors, hence independent. If $B$ is a proper subset of the qubits, pick a dropped qubit $t$; then $e_t^B=|0\rangle^{\otimes B}=(0^{k-1})^B$, two equal vectors in the list, so the restriction is dependent. Hence the only good $B$ is $[k-1]$, of size $k-1$. This holds for every $k\ge2$ (and trivially for $k=1$, $N=0$). So "cannot be lowered" holds for every $k$. Correct.

## Attempts to break it

- **$k=2$.** Two independent product vectors cannot be parallel in every factor (else $\phi_1\parallel\phi_2$), and a factor where they are not parallel is a valid $B$ of size $1$. Agrees.
- **Dependent letters, $k=3$.** $|000\rangle,|111\rangle,|{+}{+}{+}\rangle$: every single factor has letters $|0\rangle,|1\rangle,|{+}\rangle$ of rank $2$; the pair $\{1,2\}$ gives $|00\rangle,|11\rangle,|{+}{+}\rangle$, rank $3$. $|B|=2=k-1$. Agrees.
- **Repeated letters (a factor that never helps).** $|000\rangle,|001\rangle,|01{+}\rangle$: factor 1 has one repeated letter (stall, $r=1$); factor 2 gives rank 2, factor 3 rank 2; $\{2,3\}$ gives $|00\rangle,|01\rangle,|1{+}\rangle$, rank 3. Agrees.
- **Dependent letters, $k=4$, $N=4$, tight case.** $|0000\rangle,|{+}{+}{+}{+}\rangle,|1111\rangle,|{-}{-}{-}{-}\rangle$ are independent. On any two factors $|{+}{+}\rangle+|{-}{-}\rangle=|00\rangle+|11\rangle$, so the rank is $3$; on any three factors the even and odd parts of $|{+}{+}{+}\rangle\pm|{-}{-}{-}\rangle$ separate and the rank is $4$. So $k-1=3$ factors are needed and suffice; Step 3 correctly predicts that a stalled pair $B$ cannot stall at every outside factor. Agrees.
- **Infinite field.** The only place the field matters is the generic functional of Step 2; over $\mathbb C$ it exists. (Over $\mathbb F_2$ the step could fail, but the Statement is over $\mathbb C$.)
- **Hidden hypotheses.** None found: no inner product, no normalisation, no independence of letters, no bound on $\dim V_j$, and $N$ arbitrary (for $N=0$ independence forces $k\le1$).

## Remarks (optional)

1. The proof file's Notation calls the $V_j$ inner product spaces; the Statement says vector spaces. The proof never uses an inner product, so the Statement as worded is the one proved.
2. The sharpness sentence in the proof file says "any proper subset"; this covers all sets of size $<k-1$, as the Statement needs.

Verdict: Correct
