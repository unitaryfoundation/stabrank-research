# Referee N29 (Round 36)

Batch: S3808, S3809, S3815. Proof pointers: `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` (Sections 1-2) and `attacks/round35-repair/W2-B-note.md` (N3). No referee file was opened. Notation: $v=v_\varpi$, $\tilde c=c_i\zeta_{ij}+c_j$, $\omega=\tau_k/\tau_j$.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3808 | Correct | yes | All three clauses re-derived from the cell equation, Lemma 2.1 and S2500. Clause 3 is existential, which is what the proof gives; "exactly two values" would fail at $e_k=2$. |
| S3809 | Correct | yes | (a), (b), (c) contradict S3808(1), (2), (3), and $\Theta_{ij}(T)\ne\emptyset$ gives one atom. The last sentence is S2501(3), re-derived. |
| S3815 | Wrong | no | Regime II fails: $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1+x_2}$, $s_3=\mathbf 1_{x_2=0}i^{x_1}$, $c=(\frac i2,\frac i2,1-i)$, $t=\mathbf 1_{x_2=0}$ has $e_k=-1$, $-v(\tilde c)=0$. Cause: S2122(2c) is false. |

## 2. Clauses that stand

**S3815.**

- The exhaustive split: $|\Theta_{ij}(T)|=1$ gives I or II, and $|\Theta_{ij}(T)|\ge2$ gives III ($e_k\ge1$) or IV ($e_k\le0$).
- Regime I in full. Regime III in full, including both formulas. Regime IV in full.
- The final "In particular" sentence in full, by the direct argument in the notes.
- Regime II: only the opening, $\tau_i/\tau_j$ constant and $\tau_k/\tau_j$ not. Both sealed conclusions fail. What is true:
  - $c_k=0$ or $e_k\in\{-1,0,1,2\}$; in particular $e_k\le2$.
  - If $\tilde c\ne0\ne c_k$, then $(-v(\tilde c),e_k)\in\{(2,2),(1,1),(0,-1),(-1,0)\}$.
  - If $\tilde c=0\ne c_k$, then $c_k\in\mu_4$, $e_k=0$, $t\equiv1$ on $\Omega_T$ and $\tau_k$ is constant there.
  - So $-v(\tilde c)=e_k$ holds exactly when $e_k\ge1$ (S2501(3)), and then $e_k\in\{1,2\}$. With $e_k\le0$ one only has $\tilde c\in R$.

## 3. `uses` corrections

- **S3808:** none. S0100 and S2120 supply notation only; S2500 is invoked.
- **S3809:** none. S3808 and S2501(3) are invoked; S2500, S0100 and S2120 come with the setting.
- **S3815:**
  - S0001 and S2100 are listed but never invoked.
  - S2122 is invoked, and the clause used is false. A successor should drop S2122; the direct argument in the notes needs nothing from it.
  - S2121 is cited for the one-term sum on $S_\pm$, and in the note for the case $\tilde c=0$. Neither set is a private cell, so its sealed hypothesis does not apply. The step is one line and needs no citation.
  - Nothing invoked is missing.

## 4. Notes

**S3808.**

- Clause 1: $A_r=-c_k\omega_r+t(x_r)\tau_j(x_r)^{-1}$, so $v(A_r)\ge-\max(e_k,0)$, and $A_1-A_2=c_i(\zeta_1-\zeta_2)$. Here $v(\zeta_1-\zeta_2)\in\{1,2\}$.
- Clause 2: $e_k\ge1$ gives $v(A_r)=-e_k$ exactly. Lemma 2.1 and $e_i>e_k$ force $v(\zeta_1-\zeta_2)=2$. Three atoms would give $\zeta_3=-\zeta_1=\zeta_2$.
- Clause 3: $2c_j=A_1+A_2$ has valuation $1-e_k$. If $\omega_2=\pm\omega_1$ the right side has valuation at least $\min(2-e_k,0)>1-e_k$.
- $c_k=0$ ($e_k=-\infty$) is covered by clause 1. Linear independence is not used.
- Reading of clause 3: $\tau_i=(-1)^{x_1}$, $\tau_j=1$, $\tau_k=i^{x_1}(-1)^{x_2}$, $c=(\frac{1+i}4,\frac{1-i}4,\frac12)$ gives $t=(1,0,0,-i)$ on $00,01,10,11$, depths $(3,3,2)$, and $\omega$ takes four values. So "two values" means "there are two". The proof gives ratio $\pm i$ for every pair $x_1\in S_+$, $x_2\in S_-$.

**S3809.**

- "The setting of S3808" must exclude the supposition $\zeta_1\ne\zeta_2$, since the conclusion denies it. That is the only sensible reading.
- Final sentence, directly: $\tilde c\tau_j(x)=t(x)-c_k\tau_k(x)$ has valuation $-e_k$ if $e_k\ge1$, and lies in $R$ if $e_k\le0$.
- Route 11 states the real-phase case with $e_k\ge1$, which is false; the card's $e_k\ge2$ matches the derivation. The Description's example at $e_k=1$ checks: $t=(1,0,i,i-1)$ on $00,10,01,11$, depths $(2,2,1)$.
- The Remark checks: rational coefficients make depths even, so $e_i>e_k$ gives $e_i\ge e_k+2$.

**S3815.**

- **E1.** The table's example: $t(00)=\frac i2+\frac i2+1-i=1$, $t(10)=-i+(1-i)i=1$, $t(01)=t(11)=0$. On $\Omega_{\{1,2,3\}}=\{00,10\}$, $\tau_1/\tau_2\equiv1$ and $\omega=(1,-i)$, so $\rho_T=2$ and only Regime II can apply. Depths $(2,2,-1)$; $\tilde c=i$. Both conclusions fail. The tuple is linearly independent: $x_2=1$ forces equal coefficients on $s_1,s_2$, then $x_2=0$ gives $(1+i)\gamma=0$.
- **E2,** failure inside $\{0,1,2\}$: $s_1=i^{x_1}$, $s_2=i^{x_1}(-1)^{x_2}$, $s_3=\mathbf 1_{x_2=0}(-1)^{x_1}$, $c=(\frac{1-i}2,\frac{1-i}2,i)$, $t=\mathbf 1_{x_2=0}$, depths $(1,1,0)$, $\tilde c=1-i$, so $-v(\tilde c)=-1\ne0$. Also independent.
- **Cause.** N3 applies S2122(2) when $\tilde c\ne0\ne c_k$. Route 23, line 104, simplifies Cramer's rule wrongly: $\alpha=-1$, $\beta=i$ gives $b_1=\frac{1-i}{-1-i}=i$ and $b_2=\frac{-2}{-1-i}=1-i$, not $\{-1+i,2-i\}$, and these valuations differ.
- **True list.** Let $\omega_1\ne\omega_2$ be values of $\omega$ and $u_r=\tilde c+c_k\omega_r\in\{0\}\cup\mu_4$; then $u_1\ne u_2$ since $c_k\ne0$, and $c_k=\frac{u_1-u_2}{\omega_1-\omega_2}$, $\tilde c=\frac{\omega_1u_2-\omega_2u_1}{\omega_1-\omega_2}$. For $\omega_2=-\omega_1$: a zero $u_r$ gives $(v(\tilde c),v(c_k))=(-2,-2)$, and $u_2=\pm iu_1$ gives $(-1,-1)$. For $\omega_2=\pm i\omega_1$: a zero $u_r$ gives $(-1,-1)$, $u_2=-u_1$ gives $(0,1)$, and $u_2/u_1=-\omega_2/\omega_1$ gives $(1,0)$. Cases $\tilde c=0$ or $c_k=0$ are excluded.
- **"In particular".** If $e_k\ge3$ and $\omega$ is non-constant, then $v(c_k)=v(u_1-u_2)-v(\omega_1-\omega_2)\ge-2$, a contradiction. So $\rho_T=1$, and S3809(b) or (c) gives $|\Theta_{ij}(T)|=1$.
- **Regime III.** For $x,x'\in S_\pm$, $c_k(\omega(x)-\omega(x'))\in R$ forces $\omega$ constant at $e_k\ge3$. S3808(3) gives $\omega_-=\pm i\omega_+$. Then $\eta_\pm=\pm c_i\zeta_1+c_j+c_k\omega_\pm$, and half sum and half difference are the sealed formulas, signs included.
- **Regime I.** $t=\eta\tau_j$ on $\Omega_T$, so $\eta=0$ or $t\equiv1$ and $\eta=\tau_j^{-1}$.

## 5. Flags outside the batch

- S2122 (refereed, priority high): (2c) and "$v(b_1)=v(b_2)\in\{0,-1,-2\}$" are false. $n=1$, $s_1=(-1)^x$, $s_2=i^x$, $b=(i,1-i)$, $t=\mathbf 1$, independent, rank 2, valuations $(0,1)$. The sealed pair $(-1\pm i,2\mp i)$ is not in $(R^\times)^2$, since $-1\pm i\in\varpi R$, and it never arises: $b_1+b_2\zeta\in\mu_4$ for only one $\zeta$. Depth at most 2 survives.
- Route 23 line 91, "no piece with $v(b_l)>0$ can participate", is false by the same example.
- S3815 is cited by S2505, S2507, S2509, S2510: check whether any uses the valuation tie or $e_k\ge0$ in Regime II.
- Users of S2122 relying on tied valuations at depth 0 or on $v(b_l)\le0$: S2124, S2126, S2130, S2201, S2203, S2204, S2205, S2243, S2401, S2402, S2405, S4080, S4081, S4082, not checked.
