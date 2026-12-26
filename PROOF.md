# Proof of the Upper Bound $C_{81a} < 415163 / 200000 = 2.075815$ for Brun's Constant

## 1. Main Theorem

Let $B_2 = C_{81a}$ denote Brun's constant, the sum of reciprocals of all twin prime pairs:
$$
C_{81a} = \sum_{\substack{p,\ p+2 \text{ both prime}}} \left(\frac{1}{p} + \frac{1}{p+2}\right),
$$
with both $(3, 5)$ and $(5, 7)$ counted once each.

**Theorem 1 (Hypoexponential Survival Sieve Bound).**
On the same external basis as `[Gu2026]`, `[Tir2026-81a]`, `[NW2026-81aU]`, and `[Tir2026-81a-v2]` (the zero theorem of `[OAI26e]` Theorem 1.1 and Corollary 1.2 for $\zeta(s)$ and all primitive Dirichlet $L$-functions; the twin-prime constant upper bound $C < 1.320324$ and prefix $B(4 \cdot 10^{18}) \le 1.840518$ from `[PT2018]`; and Chaffin's corrected twin-prime block counts on $[4 \cdot 10^{18}, 10^{19})$ giving $B_{\mathrm{rem}} \le 184158884967281558953693 / 10^{23}$ at cutoff $V = 43.399$ and cubic ramp width $h = 0.35$),
$$
C_{81a} < \frac{415163}{200000} = 2.075815.
$$
Our dual independent zero-float verifiers certify the exact upper bound
$$
C_{81a} \le 2.075814702579 < 2.075815,
$$
strictly improving `[Tir2026-81a-v2]` ($< 2.076042$, certified $2.0760415264$) by more than $2.268 \times 10^{-4}$ (and `[NW2026-81aU]` $2.076091$ by $> 2.76 \times 10^{-4}$, `[Tir2026-81a]` $2.076299$ by $> 4.84 \times 10^{-4}$, and `[Gu2026]` $2.076423$ by $> 6.08 \times 10^{-4}$). This is the first certified upper bound on Brun's constant below $2.076$.

## 2. Core Structural Innovation: Hypoexponential Survival Sieve Weights

In `[Gu2026]`, the twin-prime indicator above $v = \log n \ge V$ is majorized by a nonnegative quadratic form in local multiplicative character sums weighted by the single exponential $e^{-d/z}$ with $z = t e^{v/4}$. For a general real sieve weight $W(d/z)$ with $W(0) = 1$, the main-term efficiency is governed by the ratio
$$
\frac{G_2(z)}{G_1(z)^2}, \qquad G_1(z) = \sum_{d \in \mathcal{D}} \frac{W(d/z)}{\kappa(d)}, \qquad G_2(z) = \sum_{d \in \mathcal{D}} \frac{W(d/z)^2}{\kappa(d)},
$$
where $\mathcal{D}$ is the set of squarefree positive integers coprime to $210 = 2 \cdot 3 \cdot 5 \cdot 7$, $\kappa(d) = \prod_{p \mid d}(p - 2)$, $D = \varphi(210)/210 = 8/35$, $\delta = \prod_{p \mid 105} (p - 2)/(p - 1) = 5/16$, and $b = \delta / C$.

For any smooth decaying weight $W(x) = \sum_{j=1}^K c_j e^{-\lambda_j x}$ with $\sum_j c_j = 1$ and $\lambda_j \ge 1$:
$$
\frac{G_1(z)}{b} = \log z + A + I_1(W) + O(z^{-1/2}), \qquad \frac{G_2(z)}{b} = \log z + A + I_2(W) + O(z^{-1/2}),
$$
where $A = \sum_{p \mid 210} \frac{\log p}{p - 1}$,
$$
I_1(W) = -\sum_{j=1}^K c_j \log \lambda_j, \qquad I_2(W) = -\sum_{j, k=1}^K c_j c_k \log(\lambda_j + \lambda_k).
$$
Notice that the effective logarithmic shift in the main term $G_2(z)/G_1(z)^2 \approx (\log z + A + 2 I_1(W) - I_2(W))^{-1}$ is
$$
\Delta_{\mathrm{eff}}(W) = 2 I_1(W) - I_2(W) = \int_0^\infty \frac{2 W(x) - W(x)^2 - e^{-x}}{x}\,dx.
$$
Because $2 W - W^2 = 1 - (1 - W)^2$ stays close to $1$ whenever $W$ is flat near $x = 0$, a single exponential $e^{-x}$ ($\Delta_{\mathrm{eff}} = \log 2 \approx 0.6931$) is strictly suboptimal: its steep initial slope $W'(0) = -1$ wastes sieve support near small divisors.

We introduce the **two-parameter hypoexponential survival weight** ($\lambda > 1$):
$$
W_\lambda(x) := \frac{\lambda e^{-x} - e^{-\lambda x}}{\lambda - 1} = \mathbb{P}\!\left(E_1 + \frac{E_2}{\lambda} > x\right),
$$
the survival function of the sum of two independent exponential random variables $\mathrm{Exp}(1)$ and $\mathrm{Exp}(\lambda)$. At our chosen rational witness $\lambda = 5$,
$$
W_5(x) = \frac{5}{4} e^{-x} - \frac{1}{4} e^{-5x}, \qquad W_5(x)^2 = \frac{25}{16} e^{-2x} - \frac{10}{16} e^{-6x} + \frac{1}{16} e^{-10x}.
$$
We verify five elementary structural properties that make $W_\lambda(x)$ ($\lambda > 1$) drop cleanly into every step of the explicit-formula sieve:

1. **Unit normalization and strict monotonicity:** $W_\lambda(0) = 1$, $W'_\lambda(0) = 0$, and $W'_\lambda(x) = -\frac{\lambda}{\lambda - 1}(e^{-x} - e^{-\lambda x}) < 0$ for all $x > 0$. Hence $0 < W_\lambda(x) \le 1$ on $[0, \infty)$, and $U_\lambda(x) := -x W'_\lambda(x) = \frac{\lambda}{\lambda - 1} x (e^{-x} - e^{-\lambda x}) > 0$ on $(0, \infty)$.
2. **Exact logarithmic shifts:**
   $$
   I_1(W_\lambda) = \frac{\log \lambda}{\lambda - 1}, \qquad I_2(W_\lambda) = -\frac{\lambda^2 \log 2 - 2\lambda \log(\lambda + 1) + \log(2\lambda)}{(\lambda - 1)^2}.
   $$
   At $\lambda = 5$, $I_1(W_5) = \frac{1}{4}\log 5 \approx 0.402359$ and $I_2(W_5) \approx -0.107104$, raising $\Delta_{\mathrm{eff}}$ from $\log 2 \approx 0.6931$ to $2 I_1 - I_2 \approx 0.9118$.
3. **Strict log-concavity of $W_\lambda$ and $U_\lambda$:** Direct differentiation gives
   $$
   (\log W_\lambda)''(x) = -\frac{\lambda (\lambda - 1)^2 e^{-(\lambda + 1)x}}{(\lambda e^{-x} - e^{-\lambda x})^2} < 0,
   $$
   and $U_\lambda(x) = \frac{\lambda}{\lambda - 1} x e^{-x} (1 - e^{-(\lambda - 1)x})$ is a product of positive log-concave functions, so $(\log U_\lambda)''(x) < 0$ on $(0, \infty)$. Consequently every 1D monomial product $x^r f(x) g(x)$ with $r \ge 0$ and $f, g \in \{W_\lambda, U_\lambda, S_\lambda, T_\lambda\}$ (where $S_\lambda(x) = c_1 x^2 e^{-x}$ and $T_\lambda(x) = c_1 \lambda x^2 e^{-\lambda x}$ with $c_1 = \frac{\lambda}{\lambda - 1}$) is strictly log-concave on $(0, \infty)$ and therefore strictly unimodal on $[0, \infty)$.
4. **Pointwise exponential and ratio majorants:** For all $x \ge 0$,
   $$
   0 < W_\lambda(x) \le \min(1, c_1 e^{-x}), \qquad 0 \le U_\lambda(x) \le x W_\lambda(x) \le c_1 x e^{-x},
   $$
   since $\frac{U_\lambda(x)}{W_\lambda(x)} = x \frac{\lambda e^{-x} - \lambda e^{-\lambda x}}{\lambda e^{-x} - e^{-\lambda x}} < x$ for every $x > 0$ and $\lambda > 1$.
5. **Exact local matrix PSD and Gamma-pole nonpositivity:** Replacing $e^{-(d+e)/z}$ by $W_\lambda(d/z) W_\lambda(e/z)$ in `[Gu2026, Eq. (5)]` conjugates the positive semidefinite local character matrix by $\operatorname{diag}(W_\lambda(d/z))$, preserving positive semidefiniteness for every $N \ge 1$ and every $n$:
   $$
   S_{\tau, N}(n) \ge \delta \prod_{\ell \mid 105}\left(1 + \frac{T_\ell}{\ell - 2}\right)\left(\sum_{d \in \mathcal{D}_N} W_\lambda\!\left(\frac{d}{z}\right)\prod_{\ell \mid d}\frac{T_\ell}{\ell - 2}\right)^2 \ge 0.
   $$
   For primes $n, n - 2\tau$ with $v = \log n \ge V$, the prime-divisibility tail error is at most $2 c_1 (1 + z) e^{-(n - 2)/z} < 10^{-10} b E_v$ (certified explicitly since $(n - 2)/z > 10^{10} \gg 200$). In the explicit formula `[Gu2026, Section 3]`, since $0 < W_\lambda(x) \le 1$, for every finite truncation $N \ge 1$ and every $v \ge V$:
   $$
   G_{1, N}(z)^2 \ge W_\lambda(1/z) G_{1, N}(z) \ge W_\lambda(1/z) G_{2, N}(z) \ge (1 - 1/z_0) G_{2, N}(z) \ge 2\delta \, G_{2, N}(z)
   $$
   (as $1 - 1/z_0 > 0.9999 > 5/8 = 2\delta$), so the combined Gamma and negative-exponent pole terms remain nonpositive for all $N \ge 1$.

## 3. Direct $z^{-1/2}$ Weight-Sum Error Theorem with Small-Prime Split

For any finite linear combination $W(x) = \sum_{j=1}^K c_j e^{-\lambda_j x}$ with $\sum_j c_j = 1$ and $\lambda_j \ge 1$, define
$$
E_W(x) := \sum_{(n, 210) = 1} \frac{W(nx)}{n} - D(A + I_W - \log x) = \sum_{j=1}^K c_j E_0(\lambda_j x),
$$
where $E_0(u) = \sum_{(n, 210) = 1} \frac{e^{-nu}}{n} - D(A - \log u)$ and $I_W = -\sum_j c_j \log \lambda_j$. By Dirichlet convolution (`[Gu2026, Section 1]`),
$$
G_W(z) - b(\log z + A + I_W) = \sum_{k=1}^\infty c(k) E_W(k/z), \qquad \sum_{k=1}^\infty c(k) k^{-s} = \prod_{p > 7}\left(1 + \frac{2 p^{-s} - p^{-2s}}{p(p - 2)}\right).
$$
Factoring $|c(k)| \le (c_{\mathrm{lin}} * c_{\mathrm{sq}})(k)$ with $c_{\mathrm{lin}}(a) = \mu^2(a) 2^{\omega(a)}/(a \kappa(a))$ and $c_{\mathrm{sq}}(m^2) = \mu^2(m)/\prod_{p \mid m} p(p - 2)$ (supported on integers coprime to $210$), we apply the unimodal majorant method directly to the signed linear combination $E_W(x)$ (avoiding any triangle-inequality inflation across the $c_j$ terms):

1. On $(0, t_0^2]$ ($t_0 = 1/25$): $|E_0(u)| \le 5 u^2$ implies $|E_W(x)| \le C_{\mathrm{quad}} x^2$, where $C_{\mathrm{quad}} = 5 \sum_j |c_j| \lambda_j^2$.
2. On each panel $[t_i^2, t_{i+1}^2]$ covering $[t_0, t_{\mathrm{end}}]$ ($t_{\mathrm{end}} = 6$, step ratio $103/100$): we enclose each $E_0(\lambda_j x)$ as a **signed** interval via the intersection of monotonic $E_2(s) = \frac{1}{2}\log((s/2)\coth(s/2))$ inclusion-exclusion and $r(u) + \mathrm{tail}(u)$, then form the exact signed linear combination $\sum_j c_j [\mathrm{lo}_j, \mathrm{hi}_j]$ and raise $M_i / t_i^2$ to its least unimodal majorant $f_{\mathrm{uni}}(t)$ on $[0, \infty)$.
3. On $[t_{\mathrm{end}}, \infty)$: we verify $2\log(t_{\mathrm{end}}) > 1 + A + I_W$, ensuring $g(t) = (D(2\log t - A - I_W) + \varepsilon_{\mathrm{tail}})/t^2$ is strictly decreasing on $[6, \infty)$.
4. **Exact small-prime split ($P_{\mathrm{split}} = 100$):** In both the linear sum $m = 1, a > 1$ and the remainder sum $(a, d) \ne (1, 1)$ (where $Y = \sqrt{z}/(d\sqrt{a})$), the $21$ prime singletons $d = 1, a = p \in [11, 97]$ are disjoint terms of $S_{\mathrm{lin}}(3/4) - 1$ and $S_d(1/2) S_{\mathrm{lin}}(3/4) - 1$. Splitting them out and applying $|E_W(p/z)| \le C_{\mathrm{quad}} (p/z)^2$ and $\min(U/Y^2, W/Y^{1/2}) \le U p / z$ directly yields:
   $$
   \left|\frac{G_W(z)}{b} - \log z - A - I_W\right| \le C_{\mathrm{half}}(W; z_0) \, z^{-1/2} \qquad (z \ge z_0).
   $$
   At $W = W_5$ and $z_0 \ge 10355.775$, both verifiers certify $C_{\mathrm{half}}(W_5) \le 1.290655$ and $C_{\mathrm{half}}(W_5^2) \le 2.155976$, giving $E_v = e^{-(v - V)/8}$ and $\epsilon \le 0.0021871283$.

## 4. Exact Reciprocal Density $F(v)$ and Main Term $P_0$

Choose explicit rational constants $\eta_0 \le 4(A + \log t + I_1(W_5))$ and $dI_0 \le \eta_0 - 4(A + \log t + I_2(W_5))$, and define the exact reciprocal density
$$
F(v) := \frac{1 + \epsilon E_v}{v (v + \eta_0)^2} \qquad (v \ge V),
$$
instead of relaxing $v(v + \eta_0)^2$ to $(v + c)^3$ inside $P_0$. Letting $c \in \mathbb{Q}$ satisfy $v(v + \eta_0)^2 \ge (v + c)^3$ for all $v \ge V$ (so $F(v) \le (1 + \epsilon)/u^3$ with $u = v + c$ remains valid verbatim throughout the zero sum $\mathcal{B}$), and setting $g(v) := (v + \eta_0 - dI_0)/(v(v + \eta_0)^2)$:

1. Both verifiers check directly that $g'(v) < 0$ on $[V, L]$ ($L = V + h$). Since $R(v) = 3s^2 - 2s^3 \ge 0$ on $[V, L]$, partitioning $[V, L]$ into $M_{\mathrm{ramp}} = 64$ equal subintervals gives the exact upper bound
   $$
   \int_V^L R(v) g(v)\,dv \le \sum_{k=0}^{M_{\mathrm{ramp}}-1} g(v_k) \int_{v_k}^{v_{k+1}} R(v)\,dv.
   $$
2. On $[L, \infty)$, exact partial fractions give
   $$
   \int_L^\infty g(v)\,dv = \frac{\eta_0 - dI_0}{\eta_0^2}\log\!\left(1 + \frac{\eta_0}{L}\right) + \frac{dI_0}{\eta_0 (L + \eta_0)}.
   $$
3. Since $\eta_0 - dI_0 \le c$ (verified explicitly), $g(v) \le 1/u^2$ and $1/(v(v+\eta_0)^2) \le 1/u^3$ for all $v \ge V$, so the error terms are bounded by $\epsilon I_2 + \mathrm{err}_{G_2}(1 + \epsilon) I_3$ with $s_0 = 8/U$.
4. For the logarithmic derivative $\rho(v) = F'(v)/F(v) = -\frac{1}{v} - \frac{2}{v + \eta_0} + \frac{\epsilon E'_v}{1 + \epsilon E_v}$, since $v \ge V$ and $c < \eta_0$:
   $$
   \rho_{\min} := -\frac{1}{V} - \frac{2}{V + \eta_0} - \frac{\epsilon}{8} \le \rho(v) \le -\frac{3\alpha_\rho}{u}, \qquad \alpha_\rho := \frac{U}{V + \eta_0},
   $$
   and $0 < \rho'(v) \le \frac{1}{V^2} + \frac{2}{(V + \eta_0)^2} + \frac{\epsilon}{64} =: \rho'_{\max}$.

## 5. Zero Sum $\sqrt{\mathcal{A}\mathcal{B}}$ via Exact Log-Concave 1D Discrepancy

In the Cauchy-Schwarz split `[Gu2026, Section 4]`, we retain the exact same completely monotone (hence positive semidefinite) weight $w_{d+e} = (d + e + M)^{-2} u_{d+e}^{-3}$ as `[Gu2026]` and `[Tir2026-81a-v2]`, so the first factor $\mathcal{A}$ is completely unchanged.

For $g_{d, e}(v) = e^{-v/2} W_\lambda(d/z) W_\lambda(e/z) R(v) F(v)$ and $H_{d, e} = g'_{d, e} + a g_{d, e}$, writing $x_1 = d/z, x_2 = e/z$, $x = x_1 + x_2$, and $D_v = \frac{\partial}{\partial v} = -\frac{1}{4}(x_1 \partial_1 + x_2 \partial_2)$:
$$
H_{d, e}(v) = e^{-v/2} F(v)\Big[W_\lambda(x_1) W_\lambda(x_2) R'(v) + \big((a - \tfrac{1}{2} + \rho) W_\lambda(x_1) W_\lambda(x_2) + \tfrac{1}{4}(U_\lambda(x_1) W_\lambda(x_2) + W_\lambda(x_1) U_\lambda(x_2))\big) R(v)\Big] \ge 0.
$$
For $H'_{d, e}(v)$ in the archimedean term $J_4$, using $D_v^2(W_\lambda(x_1) W_\lambda(x_2)) = \frac{1}{16}(V_\lambda(x_1) W_\lambda(x_2) + 2 U_\lambda(x_1) U_\lambda(x_2) + W_\lambda(x_1) V_\lambda(x_2))$ with $V_\lambda(x) = -U_\lambda(x) + S_\lambda(x) - T_\lambda(x)$, the coefficient of $R(v)$ is bounded pointwise by the strictly nonnegative combination
$$
j_0 W_1 W_2 + j_1 (U_1 W_2 + W_1 U_2) + \tfrac{1}{8} U_1 U_2 + \tfrac{1}{16}\big((S_1 + T_1) W_2 + W_1 (S_2 + T_2)\big),
$$
where $j_0 = \max(|-\tfrac{1}{2}(a - \tfrac{1}{2})|, |(-\tfrac{1}{2} + \rho_{\min})(a - \tfrac{1}{2} + \rho_{\min})|) + \rho'_{\max}$ and $j_1 = \max(|4a - 5|, |4a - 5 + 8\rho_{\min}|)/16$.

Because every 1D product $\psi(x) = x^r f(x) g(x)$ ($f, g \in \{W_\lambda, U_\lambda, S_\lambda, T_\lambda\}$, $0 \le r \le 6$) is strictly log-concave and hence unimodal on $[0, \infty)$, the 1D layer-cake identity with exact mod-210 discrepancy $J_0 = 106/35$ gives, for every separable term independently in $d$ and $e$:
$$
\sum_{d \in \mathcal{D}} \psi(d/z) \le D z \left(\int_0^\infty \psi(x)\,dx + \frac{J_0}{D z_0}\sup_{x \ge 0} \psi(x)\right) =: D z \, \widehat{M}_{1D}(f, g; r).
$$
Multiplying the 1D bounds over $d$ and $e$ certifies $J_1, J_2, J_3, J_4$ with zero unverified discrepancy factors. For $J_5$ (prime terms), using $W_\lambda(x) \le c_1 e^{-x}$ and $U_\lambda(x) \le x W_\lambda(x)$ yields `[Gu2026, Eq. (25)]` scaled by $c_1^4$. For $J_6$ (conductor-1 pole), only the diagonal $d = e$ has conductor $1$ (with $x = 2d/z$), so $W_\lambda(d/z)^2 \le 1$ in the first integral and $W_\lambda(d/z)^2 \le c_1^2 e^{-2d/z} = c_1^2 e^{-x}$ in the second, yielding `[Gu2026, Eq. (26)]` scaled by $c_1^2$.

## 6. Certified Breakdown ($\lambda = 5$)

With $t = 201/1000$, $a = 5668/10000$, $B_0 = 233/1000$, $(x_{0,b}, x_{1,b}) = (313/100, 335/100)$, and $(x_{0,r}, x_{1,r}) = (227/100, 190/100)$:

| Component | V1 (Exact `Fraction`) | V2 (Pure-Int `2^128`) |
| --- | --- | --- |
| $B_{\mathrm{rem}}$ | `1.841588849673` | `1.841588849673` |
| Main term $P_0$ | `0.229199991007` | `0.229199991002` |
| First factor $\mathcal{A}$ | `0.00012603446952` | `0.00012603446952` |
| Second factor $\mathcal{B} = \sum_{i=1}^6 J_i$ | `0.00000039308802` | `0.00000039308801` |
| Zero sum $8\delta F_0 \sqrt{\mathcal{A}\mathcal{B}}$ | `0.005025861900` | `0.005025861886` |
| **Total upper bound** | **`2.075814702579`** | **`2.075814702560`** |
| **Certified target** | **`415163 / 200000 = 2.075815`** | **`2075815 / 1000000 = 2.075815`** |

Both verifiers also pass the single-exponential positive control ($\lambda = 1$, `[Tir2026-81a-v2]` parameters), certifying $2.075990923004 < 2.076042$, and refuse all $24/24$ hostile negative controls.
