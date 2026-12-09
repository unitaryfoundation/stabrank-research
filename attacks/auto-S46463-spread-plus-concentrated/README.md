# S46463 (FF) for lists mixing spread terms with concentrated groups

Agent E, claim opened 2026-12-09 (run 142). Reserved ids S47540-S47579.

## 01 Claim

**Card.** [[S46463]] Conj FF: the Friedrichs gap between the container $U_r$ and any span of $k=o(n^2/\log n)$ stabilizer states is at least $2^{-\delta n}$, for some $\delta<0.1023$. FF gives mixed LOWCAP [[S46465]] through [[S46464]].

**Known cases.**
- [[S47340]]: spread lists, where the sum of $2^{\text{support codimension}}$ is small in every basis.
- [[S47380]]: lists concentrated in one basis.
- [[S47420]]: lists split into X-, Y- and Z-concentrated groups.
- The Attempts on S46463 name the next case: spread terms *together with* concentrated ones.

**Method.** Let $A$ be the span of the spread group and $B$ the span of the concentrated groups.
1. Every vector of $A$ has flat amplitudes in each Pauli basis, by the $\ell^\infty$ bound of [[S2303]](2).
2. Every vector of $B$ is a sum of nearly orthogonal pieces, each supported on few points of its own basis (mutually unbiased bases).
3. So the cosine $\kappa'$ between $A$ and $B$ is about $2^{-n/2+o(n)}$.
4. With $\|P_{U_r}a\|^2\le\epsilon_S\|a\|^2$ from [[S47340]] and the gap $\mu_B$ of [[S47420]], an elementary argument gives $\mu(U_r,A+B)\ge(\mu_B-\kappa'-\epsilon_S)/(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})^2$ and $U_r\cap(A+B)=U_r\cap B$.

**Still open after this.** Terms that are neither spread nor concentrated, such as $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$.

## Log

- Run 142: the claim was opened and S47540 carded (proved, proof `README.md#02-proof-spread-plus-concentrated`).
  - The spread span is flat in every basis, so its cosine with the concentrated span is $\kappa'\approx2^{-n/2}$.
  - Its container mass is $\epsilon_S$ ([[S47340]]).
  - The gap of [[S47420]] survives: $\mu\ge(\mu_B-\kappa'-\epsilon_S)/(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})^2$.
  - A fresh referee found it Correct (`referees.md#03-referee-s47540`). Its optional remarks were applied to the proof, and S47540 is now refereed.
  - The attempts file was written, the round folded, and the PR marked ready as a `[result]`.

# 02-proof-spread-plus-concentrated

## Proof of S47540: spread terms plus concentrated groups (run 142)

**Notation.**
- $K_r,H^\sigma_r,U_r,\epsilon_0$ are as in [[S46460]], $\mu$ as in [[S46461]], and $\mathcal B$ as in [[S2303]] ($\mathcal B$ is increasing).
- For $\sigma\in\{X,Y,Z\}$, $|x\rangle_\sigma$ is the product of $\sigma$-eigenvectors, and $c_\sigma(s)$ and $\ell_\sigma(s)=n-c_\sigma(s)$ are the support codimension and dimension of a stabilizer state $s$ in the $\sigma$-basis.
- The list is $L_S\cup L_X\cup L_Y\cup L_Z$. Put $A=\mathrm{span}\,L_S$, $V_\sigma=\mathrm{span}\,L_\sigma$, $B=V_X+V_Y+V_Z$, $W=A+B$ and $U=U_r$.
- $w_S=\max_\sigma\sum_{s\in L_S}2^{c_\sigma(s)}$, $w_\sigma=\sum_{s\in L_\sigma}2^{\ell_\sigma(s)}$, $w=w_X+w_Y+w_Z$.
- $\epsilon_S=\frac{3|K_r|\mathcal B(w_S)2^{-n}}{1-2\epsilon_0}$, $\kappa_E=w2^{-n/2}$, $\kappa'=\big(\frac{w\,\mathcal B(w_S)2^{-n}}{1-2\kappa_E}\big)^{1/2}$.
- $\mu_B=\varphi-\eta-2\kappa-2\epsilon_0$, with $\varphi,\eta,\kappa$ as in [[S47420]] for the groups $L_X,L_Y,L_Z$.

Hypotheses: those of [[S47420]] ($\epsilon_0<\frac12$, $\kappa<\frac12$, $\varphi>\eta+2\kappa+2\epsilon_0$), and also $\kappa_E<\frac12$ and $\rho_0:=\mu_B-\kappa'-\epsilon_S>0$.

**Step 1 (the spread span is flat in every basis).** Let $s\in L_S$ and $\sigma$ be a basis. The product $C_\sigma$ of single-qubit Cliffords taking $|x\rangle_\sigma$ to $|x\rangle_Z$ maps $s$ to a stabilizer state whose support in the computational basis is an affine subspace $x_0+S$ of codimension $c=c_\sigma(s)$.
- On it, $\langle x|C_\sigma s\rangle=\omega\,2^{-(n-c)/2}i^{q(x)}$, with $q$ a $\mathbb Z_4$-quadratic function on $x_0+S$ and $\omega$ a global phase, which is harmless.
- After an affine change of coordinates in which $x_0+S$ is the set where the last $c$ coordinates take fixed values, $q$ is a $\mathbb Z_4$-quadratic function of the first $n-c$ coordinates alone. So it extends to a full-support phase $i^{\tilde q}$ on $\mathbb F_2^n$.
- The class of full-support $\mathbb Z_4$-quadratic phases is invariant under affine changes of coordinates: these are CNOT and $X$ circuits, which normalise the diagonal Clifford group.
- Since $1_{x_0+S}=2^{-c}\sum_{u\in S^\perp}(-1)^{u\cdot(x+x_0)}$, the vector $\langle x|C_\sigma s\rangle$ is a combination of the $2^c$ full-support phases $(-1)^{u\cdot x}i^{\tilde q(x)}$.

Hence for $a\in A$, the function $g(x)=\langle x|_\sigma a\rangle$ is a combination of at most $\sum_{s\in L_S}2^{c_\sigma(s)}\le w_S$ full-support phases. Since $\mathbb E_x|g|^2=2^{-n}\|a\|^2$, [[S2303]](2) gives
$$|\langle x|_\sigma a\rangle|^2\le\mathcal B(w_S)\,2^{-n}\|a\|^2\qquad\text{for every }x\text{ and }\sigma .\tag{1}$$
(For $a=0$ this is trivial.) Also $\|P_Ua\|^2\le\epsilon_S\|a\|^2$ by [[S47340]] applied to the list $L_S$ when $L_S$ is nonempty; its $\epsilon=|K_r|2^{-n/2}$ equals $\epsilon_0$. When $L_S$ is empty, $A=0$ and the bound is trivial. If $B=0$, the convention $\mathcal B(0):=1$ of [[S47420]] applies to its quantities.

**Step 2 (the concentrated span splits almost orthogonally).** Let $S_\sigma$ be the union of the $\sigma$-supports of the states in $L_\sigma$, so $|S_\sigma|\le w_\sigma$, and $V_\sigma\subseteq E_\sigma=\mathrm{span}\{|x\rangle_\sigma:x\in S_\sigma\}$.
- For $\sigma\ne\tau$, $|\langle x|_\sigma|y\rangle_\tau|=2^{-n/2}$, because single-qubit eigenvectors of different Paulis overlap with modulus $2^{-1/2}$.
- So for $e\in E_\sigma$ and $f\in E_\tau$, $|\langle e|f\rangle|\le2^{-n/2}\|e\|_1\|f\|_1\le2^{-n/2}\sqrt{w_\sigma w_\tau}\,\|e\|\|f\|\le\kappa_E\|e\|\|f\|$.
- Every $b\in B$ is $b=\sum_\sigma b_\sigma$ with $b_\sigma\in V_\sigma$, and then
$$\|b\|^2\ge\sum_\sigma\|b_\sigma\|^2-2\kappa_E\sum_{\sigma<\tau}\|b_\sigma\|\|b_\tau\|\ge(1-2\kappa_E)\sum_\sigma\|b_\sigma\|^2 .$$

**Step 3 (cosine between $A$ and $B$).** For $a\in A$ and $b\in B$, by (1), Cauchy–Schwarz and Step 2,
$$|\langle a|b\rangle|\le\sum_\sigma\|b_\sigma\|\Big(\sum_{x\in S_\sigma}|\langle x|_\sigma a\rangle|^2\Big)^{1/2}\le\Big(\sum_\sigma w_\sigma\mathcal B(w_S)2^{-n}\Big)^{1/2}\Big(\sum_\sigma\|b_\sigma\|^2\Big)^{1/2}\|a\|\le\kappa'\|a\|\|b\| .$$

**Step 4 (the gap).** Put $C=U\cap B$, which equals $\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$ by [[S47420]]. Let $v\in W$ with $v\perp C$, and write $v=a+c+b'$ with $a\in A$, $c\in C$, $b'\in B\ominus C$.
- For every $c''\in C$, $0=\langle c''|v\rangle=\langle c''|a\rangle+\langle c''|c\rangle$, so $c=-P_Ca$ and $\|c\|\le\|P_Ua\|\le\sqrt{\epsilon_S}\,x$, where $x=\|a\|$ and $y=\|b'\|$.
- By Step 3, $\|a+b'\|^2\ge(1-\kappa')(x^2+y^2)$ and $\|a+b'\|^2\le(1+\kappa')(x^2+y^2)$.
- By the definition of $\mu_B\le\mu(U,B)$ ([[S47420]]), $\|P_Ub'\|^2\le(1-\mu_B)y^2$. So $\|P_U(a+b')\|\le\sqrt{\epsilon_S}x+\sqrt{1-\mu_B}\,y$, whose square is at most $(\epsilon_S+1-\mu_B)(x^2+y^2)$.
- Since $c\in U$, $P_{U^\perp}v=P_{U^\perp}(a+b')$. Therefore
$$\|P_{U^\perp}v\|^2\ge(1-\kappa')(x^2+y^2)-(\epsilon_S+1-\mu_B)(x^2+y^2)=\rho_0(x^2+y^2).$$
- On the other side, $\|v\|\le\|a+b'\|+\|c\|\le(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})\sqrt{x^2+y^2}$.
- Hence $\|P_{U^\perp}v\|^2\ge\rho\|v\|^2$ with $\rho=\rho_0/(\sqrt{1+\kappa'}+\sqrt{\epsilon_S})^2>0$.

**Step 5 (conclusion).** Let $v\in U\cap W$. Then $v-P_Cv$ lies in $U$ and in $W$ (because $C\subseteq U\cap W$), and it is orthogonal to $C$. By Step 4, $0=\|P_{U^\perp}(v-P_Cv)\|^2\ge\rho\|v-P_Cv\|^2$, so $v\in C$.
- Thus $U\cap W=C=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$, and $W\ominus(U\cap W)=W\ominus C$.
- Step 4 then gives $\mu(U_r,W)\ge\rho$.
- Since $\kappa'<1$, $A\cap B=0$, and $W=A\oplus V_X\oplus V_Y\oplus V_Z$ (the last three by [[S47420]]).

**Size of the losses.** Let $r\le n/30$ and $w,w_S=o(n^2/\log n)$.
- Then $\mathcal B(\cdot)=2^{o(n)}$ and $|K_r|=2\binom n{\le r}\le2^{0.211n+1}$, since the binary entropy of $1/30$ is below $0.211$.
- So $\kappa'=2^{-n/2+o(n)}$, $\epsilon_S=2^{-0.789n+o(n)}$, and the losses inside [[S47420]] are at most $2^{-0.39n+o(n)}$.
- All of these are far below $\varphi=2^{-\delta n}$ for $\delta<0.1023$. So $\mu(U_r,W)\ge(1-o(1))2^{-\delta n}$ for large $n$.
