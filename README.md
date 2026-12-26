# Exact Certificate for Brun's Constant Upper Bound ($C_{81a} < 2.075815$)

Machine-verifiable, zero-float proof and dual independent certificate suite establishing the strict upper bound on Brun's constant (`teorth/optimizationproblems` constant `81a`):

$$
C_{81a} < \frac{415163}{200000} = 2.075815 \qquad (\text{certified enclosure } \le 2.075814702579)
$$

on the exact same external basis as `[Gu2026]`, `[Tir2026-81a]`, `[NW2026-81aU]`, and `[Tir2026-81a-v2]` (`[OAI26e]` zero theorem for $\zeta$ and primitive Dirichlet $L$-functions, `[PT2018]` twin-prime constant $C < 1.320324$ and prefix $B(4 \cdot 10^{18}) \le 1.840518$, and Chaffin's corrected block counts up to $10^{19}$ giving $B_{\mathrm{rem}} \le 184158884967281558953693/10^{23}$ at $V = 43.399, h = 0.35$).

## Comparison Against Prior Records

| Reference | Upper Bound | Gain of This Certificate |
| --- | --- | --- |
| `[Gu2026]` | `2.076423*` (certified `2.076422014`) | `-6.08e-4` |
| `[Tir2026-81a]` | `2.076299*` (certified `2.0762963712`) | `-4.84e-4` |
| `[NW2026-81aU]` | `2.076091*` | `-2.76e-4` |
| `[Tir2026-81a-v2]` | `2.076042*` (certified `2.0760415264`) | `-2.27e-4` (`4.6x` larger than v2's gain) |
| **This certificate** | **`415163/200000 = 2.075815`** (certified `2.075814702579`) | **First certified bound `< 2.076`** |

## Key Mathematical Contributions

1. **Hypoexponential Survival Sieve Weight ($W_5$):** Replaces Gu's single-exponential weight $e^{-d/z}$ with the strictly positive, strictly decreasing, strictly log-concave survival function of $\mathrm{Exp}(1) + \mathrm{Exp}(5)$:
   $$
   W_5(x) = \frac{5 e^{-x} - e^{-5x}}{4}, \qquad W_5(0) = 1, \quad W'_5(0) = 0, \quad 0 < W_5(x) \le 1.
   $$
   This raises the main-term effective logarithmic shift $\Delta_{\mathrm{eff}} = 2 I_1 - I_2$ from $\log 2 \approx 0.6931$ to $0.9118$, while preserving local matrix PSD, Gamma-pole nonpositivity, and exact log-concavity of every 1D basis factor.
2. **Exact Reciprocal Density $F(v)$:** Uses $F(v) = (1 + \epsilon E_v)/(v(v + \eta_0)^2)$ directly in $P_0$ via exact partial fractions on $[V + h, \infty)$ and a certified $64$-panel monotone Riemann upper bound on $[V, V + h]$, while keeping $F(v) \le (1 + \epsilon)/(v + c)^3$ inside $\mathcal{B}$.
3. **Direct Signed $z^{-1/2}$ Weight-Sum Error Theorem with Small-Prime Split:** Encloses $E_{W_5}(x)$ and $E_{W_5^2}(x)$ directly as signed linear combinations of $E_0(\lambda_j x)$ and splits out the $21$ prime singletons $p \in [11, 97]$ in the linear and remainder sums.
4. **Exact Log-Concave 1D Discrepancy:** Bounds every double sum in $J_1, \dots, J_4$ via term-by-term 1D layer-cake inequalities on proven log-concave factors $\{W_5, U_5, S_5, T_5\}$ with exact mod-$210$ discrepancy $J_0 = 106/35$.

## Independent Zero-Float Verification

Run all verification gates from this directory (Python 3 standard library only for V1, V2, AST audit, and negative controls):

```bash
python3 -B -O -I -S verify_c81a_v1.py
python3 -B -O -I -S verify_c81a_v2.py
python3 -B -O -I -S audit_verifiers_ast.py
python3 -B -O -I -S test_negative_controls.py
python3 -B crosscheck_mpmath_80.py
```

- **V1 (`verify_c81a_v1.py`):** Exact `fractions.Fraction` intervals (`atanh` log + Machin $\pi$), certifies `2.075814702579 < 2.075815` (and positive control `2.075990923004 < 2.076042`).
- **V2 (`verify_c81a_v2.py`):** 100% independent pure-integer $2^{128}$ binary fixed-point intervals (**NO `fractions` import**, $4\times$ square-root reduction + alternating $\log(1+u)$ + Stormer $\pi$, `0` shared helper names outside `main`), certifies `2.075814702560 < 2.075815` (and positive control `2.075990922984 < 2.076042`).
- **AST Audit (`audit_verifiers_ast.py`):** Confirms `0` float literals, `0` `ast.Div` (`/`), `0` `assert` statements, `0` forbidden imports/calls, `0` shared helper definitions outside `main`, and LF-only cleanroom hygiene.
- **Negative Controls (`test_negative_controls.py`):** All `24/24` hostile planted-error and JSON-tampering controls strictly refused by BOTH V1 and V2.
- **85-Digit Cross-Check (`crosscheck_mpmath_80.py`):** Confirms directional rounding primitives, straddling-interval safety, and 85-digit `mpmath` enclosure of all constants, integrals, and final bounds.

## Files

- `c81a_certificate.json`: Exact rational parameters, external inputs, target bound, and positive control.
- `PROOF.md`: Complete self-contained mathematical proof.
- `verify_c81a_v1.py`: Primary exact-rational verifier (`fractions.Fraction`).
- `verify_c81a_v2.py`: Independent pure-integer $2^{128}$ binary fixed-point verifier (no `fractions`).
- `audit_verifiers_ast.py`: AST and cleanroom hygiene auditor.
- `test_negative_controls.py`: 24-case hostile negative-control suite against both V1 and V2.
- `crosscheck_mpmath_80.py`: Part A primitive unit tests + Part B 85-digit `mpmath` cross-check.
- `SHA256SUMS.txt`: Cryptographic SHA-256 manifest of all files.
- `CITATION.cff` and `LICENSE`: Citation metadata and MIT license.
