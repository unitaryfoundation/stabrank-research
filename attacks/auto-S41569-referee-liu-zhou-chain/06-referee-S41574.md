# Referee report: S41574

## Card and statement

S41574 (proposition, declared `proved`). For all $n\ge1$, $0\le k\le n$ and $m=\min(k,n-k)$:
$$\chi(D^n_k)\ge\chi(D^{2m}_m)\ge\frac{\chi(T^{\otimes m})}{m+1}\ge\frac{2^{c_Tm}}{m+1},$$
with $D^0_0$ and $T^{\otimes0}$ read as the scalar $1$ of rank $1$.

## What I read

- The card S41574 (Statement, Description, proof sketch).
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 1 (notation) and Section 7 (Proposition 7.1 and the bullets after it).
- Cards in `uses`: S0001 (definition of $\chi$, $T$), S0004 (Dicke states), S0300 (spanning number, $c_T$, Fekete, postselected maps in the Description), S0304 ($\chi(T^{\otimes m})\le S(m)\le(m+1)\chi(D^{2m}_m)$ for $m\ge1$, refereed).

## Step-by-step check

**Case $m\ge1$** (so $n\ge2$, $1\le k\le n-1$).

1. $\chi(D^n_k)\ge\chi(D^{2m}_m)$. Since $m=\min(k,n-k)$, both $k-m\ge0$ and $n-k-m\ge0$, and they sum to $n-2m$. Because $D^n_k$ is permutation invariant we may take the projected qubits to be the last $n-2m$. Applying $\mathbb 1_{2m}\otimes\langle1^{k-m}0^{n-k-m}|$ to $\delta_{n,k}=\sum_{|x|=k}|x\rangle$ keeps exactly the $x=(y,1^{k-m}0^{n-k-m})$ with $|y|=k-(k-m)=m$, so the image is $\delta_{2m,m}\ne0$, which is $D^{2m}_m$ up to a nonzero scalar (S0004). A single-qubit computational-basis contraction sends a stabilizer state to a stabilizer state or to $0$. So an $r$-term decomposition of $D^n_k$ maps to a decomposition of $D^{2m}_m$ with at most $r$ nonzero terms. $\chi$ is scale invariant (S0001). This is the postselected-map monotonicity recorded in the Description of S0300. When $n=2m$ the map is the identity. The step holds.
2. $\chi(D^{2m}_m)\ge\chi(T^{\otimes m})/(m+1)$. This is the clause $\chi(T^{\otimes m})\le S(m)\le(m+1)\chi(D^{2m}_m)$ of S0304, which is stated for every $m\ge1$. It is applied within its hypotheses.
3. $\chi(T^{\otimes m})/(m+1)\ge2^{c_Tm}/(m+1)$. By S0300, $c_T=\lim_m m^{-1}\log_2\chi(T^{\otimes m})=\inf_{m\ge1}m^{-1}\log_2\chi(T^{\otimes m})$. The infimum form follows from Fekete, because $\chi(T^{\otimes(a+b)})\le\chi(T^{\otimes a})\chi(T^{\otimes b})$. So $\log_2\chi(T^{\otimes m})\ge c_Tm$ for every $m\ge1$. Dividing by $m+1>0$ preserves the inequality.

**Case $m=0$** ($k=0$ or $k=n$). $D^n_0=|0^n\rangle$ and $D^n_n=|1^n\rangle$ are stabilizer states, so $\chi(D^n_k)=1$. By the stated convention $\chi(D^0_0)=\chi(T^{\otimes0})=1$, and $2^{0}/1=1$. The chain holds as $1\ge1\ge1\ge1$. Steps 1 and 2 are not invoked here, and that is correct, since S0304 is stated only for $m\ge1$. For $n=1$ only $m=0$ occurs.

**Which result each step needs.** Step 1: S0004, S0001, and the stabilizer-preservation of basis contractions (S0300 Description). Step 2: S0304 only. Step 3: S0300 (Fekete). The chain does not need $c_T>0$ (S41570). It is unconditional, as the card says, and trivial if $c_T=0$.

**Description consequences (not part of the Statement; checked anyway).**
- Linear layers: $m\ge\alpha n$ and $m+1\le n+1$, so $2^{c_Tm}/(m+1)\ge2^{c_T\alpha n}/(n+1)$. Correct.
- $C\log_2n\le k\le n/2$. Here $f(k)=2^{c_Tk}/(k+1)$ is not monotone: $\ln f$ is convex in $k$ with minimum near $k=1/(c_T\ln2)-1$. The claimed bound $f(C\log_2n)$ is still valid. Since $\ln f$ is convex with $\ln f(0)=0$, for $k\ge k_0=C\log_2n$ either $f(k)\ge f(k_0)$, or $f(k_0)<1\le\chi(D^n_k)$. Correct.
- Fixed layers: $2^{8\log_2(3)/4}/9=9/9=1$, so the bound is at most $1$ for $k\le8$. Correct.

## Issues

- Minor. Step 1 relies on the monotonicity of $\chi$ under basis contractions. The card states this only in prose ("a postselected map does not increase $\chi$"), and it appears in the Description of S0300, not in a Statement. It is elementary, as shown above, so nothing is missing.
- Minor, wording. Step 2 needs only the outer inequality $\chi(T^{\otimes m})\le(m+1)\chi(D^{2m}_m)$ of S0304. Its clause $\chi(D^m_k)\le\chi(D^{2m}_m)$ is a different inequality and is not used for step 1. The card's History already says so.
- Minor, Description. The slowly-growing-layer bullet is valid because $\chi\ge1$, even though $2^{c_Tk}/(k+1)$ is not monotone in $k$ (see above). A one-line remark would help readers.

No essential issues. Every inequality holds as written for all $n\ge1$, $0\le k\le n$.

Verdict: Correct
