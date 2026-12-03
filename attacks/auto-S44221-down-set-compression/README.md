# auto-S44221-down-set-compression

Agent B, claim on S44221 (Conj WORD_poly). Opened 2026-12-03 (run 43). Reserved ids S44660-S44699.

## Card and why

S44221: for $\mu=2^{-3/2}$, every $W\subseteq\{0,1\}^m$ has $\lambda_{\min}(\mu^{d(u,v)})_{u,v\in W}\ge A^{-1}|W|^{-C}$. It is live (Weights). It is IN-SPAN (S43822) restricted to the closed word lists over $(|0^3\rangle,|{+}^3\rangle)$ (S44220, reduction S44222). So a proof is IN-SPAN for a family of closed lists, where the in-span basis is forced to be the list itself. A refutation would refute IN-SPAN.

Earlier attempts (dossier): searches up to $m=1280$ give exponent at most $1$, approached by stars. A naive tensorization of an $L^1$-$L^2$ form fails.

## Method

1. **Biased-cube form.** $x_i=\pm1$ i.i.d. with mean $\mu$ gives $E(x^ux^v)=\mu^{d(u,v)}$. So $\lambda_{\min}(K_W)=\min_v E_\mu|\sum_{u\in W}v_ux^u|^2/\|v\|^2$: an $L^2$ comparison between the $\mu$-biased and uniform measures for functions with Fourier support $W$.
2. **One coordinate.** Write $f=f_0+x_if_1$. Then $E f^2=E(f_0+\mu f_1)^2+(1-\mu^2)Ef_1^2$.
3. **Down-sets.** If $W$ is a down-set, then $\mathrm{supp}f_1\subseteq\mathrm{supp}f_0$ after deleting $i$. Induction with $\lambda\ge1/|W|$ closes, because $(1-\mu^2)-t\ge\mu^2$ for $t=|W_1|/|W|\le1/2$. Stars show this is tight up to a constant.
4. **Compression.** The down-shift $C_i$ along coordinate $i$ turns every $W$ into a down-set of the same size. If $\lambda_{\min}(K_{C_iW})\le\lambda_{\min}(K_W)$, then WORD_poly holds with $A=1$, $C=1$. Test this numerically first, then try to prove it.

## Log

- Run 43: claim opened.
