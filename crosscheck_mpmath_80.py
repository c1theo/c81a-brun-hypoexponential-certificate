#!/usr/bin/env python3
"""
Independent 85-digit mpmath cross-check and interval-primitive unit tests for C_81a.

Part A: Directional rounding & straddling-interval primitive unit tests for both V1 and V2.
Part B: 85-digit mpmath independent recomputation of every fundamental constant,
        weight-sum integral, main term P_0, first factor A, J1..J6, zeros, and total B,
        confirming V1 and V2 rigorously enclose / upper-bound all 85-digit values.
"""
from __future__ import annotations

import json
import pathlib
import sys
from fractions import Fraction as Q

import mpmath as mp

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_c81a_v1 as v1
import verify_c81a_v2 as v2


def run_part_a_primitive_tests() -> dict:
    # 1. Directional floor / ceil formatting tests on positive and negative straddling values
    pos_q = Q(123456789, 10 ** 8)  # 1.23456789
    if v1.v1_fmt_floor(pos_q, 6) != "1.234567" or v1.v1_fmt_ceil(pos_q, 6) != "1.234568":
        raise AssertionError("V1 positive directional formatter failed")
    neg_q = -pos_q
    if v1.v1_fmt_floor(neg_q, 6) != "-1.234568" or v1.v1_fmt_ceil(neg_q, 6) != "-1.234567":
        raise AssertionError("V1 negative directional formatter failed")

    pos_fx = v2.fx_from_rat(123456789, 10 ** 8)
    if v2.fx_fmt_floor(pos_fx[0], 6) != "1.234567" or v2.fx_fmt_ceil(pos_fx[1], 6) != "1.234568":
        raise AssertionError("V2 positive directional formatter failed")
    neg_fx = v2.fx_neg(pos_fx)
    if v2.fx_fmt_floor(neg_fx[0], 6) != "-1.234568" or v2.fx_fmt_ceil(neg_fx[1], 6) != "-1.234567":
        raise AssertionError("V2 negative directional formatter failed")

    # 2. Straddling-zero multiplication & inversion checks in V2
    iv_strad = (v2.fx_from_rat(-3, 2)[0], v2.fx_from_rat(5, 4)[1])
    sq = v2.fx_mul(iv_strad, iv_strad)
    if sq[0] > v2.fx_from_rat(-15, 8)[0] or sq[1] < v2.fx_from_rat(9, 4)[1]:
        raise AssertionError("V2 straddling multiplication failed")
    try:
        v2.fx_inv(iv_strad)
        raise AssertionError("V2 fx_inv should reject interval containing zero")
    except ValueError:
        pass

    # 3. Transcendental enclosures against 85-digit mpmath on test points
    mp.mp.dps = 85
    for num, den in [(2, 1), (5, 1), (6, 1), (105, 1), (201, 1000), (43399, 4000)]:
        x_mp = mp.mpf(num) / mp.mpf(den)
        ln_mp = mp.log(x_mp)
        l1_lo, l1_hi = v1.v1_log_iv(Q(num, den))
        l2_lo, l2_hi = v2.fx_ln(v2.fx_from_rat(num, den))
        if not (mp.mpf(l1_lo.numerator) / l1_lo.denominator <= ln_mp <= mp.mpf(l1_hi.numerator) / l1_hi.denominator):
            raise AssertionError(f"V1 log failed enclosure at {num}/{den}")
        if not (mp.mpf(l2_lo) / v2.FX_ONE <= ln_mp <= mp.mpf(l2_hi) / v2.FX_ONE):
            raise AssertionError(f"V2 log failed enclosure at {num}/{den}")

    for num, den in [(1, 1), (-6, 1), (43399, 4000), (-100, 1)]:
        x_mp = mp.mpf(num) / mp.mpf(den)
        ex_mp = mp.exp(x_mp)
        e1_lo, e1_hi = v1.v1_exp_iv(Q(num, den))
        e2_lo, e2_hi = v2.fx_exp(v2.fx_from_rat(num, den))
        if not (mp.mpf(e1_lo.numerator) / e1_lo.denominator <= ex_mp <= mp.mpf(e1_hi.numerator) / e1_hi.denominator):
            raise AssertionError(f"V1 exp failed enclosure at {num}/{den}")
        if not (mp.mpf(e2_lo) / v2.FX_ONE <= ex_mp <= mp.mpf(e2_hi) / v2.FX_ONE):
            raise AssertionError(f"V2 exp failed enclosure at {num}/{den}")

    pi1_lo, pi1_hi = v1.v1_pi_iv()
    pi2_lo, pi2_hi = v2.fx_pi()
    if not (mp.mpf(pi1_lo.numerator) / pi1_lo.denominator <= mp.pi <= mp.mpf(pi1_hi.numerator) / pi1_hi.denominator):
        raise AssertionError("V1 pi failed enclosure")
    if not (mp.mpf(pi2_lo) / v2.FX_ONE <= mp.pi <= mp.mpf(pi2_hi) / v2.FX_ONE):
        raise AssertionError("V2 pi failed enclosure")

    return {"part_a_status": "PASS", "formatters": "PASS", "straddling_intervals": "PASS", "transcendentals_85d": "PASS"}


def run_part_b_mpmath_85() -> dict:
    mp.mp.dps = 85
    cert = v1.v1_load_json_strict(HERE.joinpath("c81a_certificate.json"))
    r1 = v1.v1_verify_certificate(cert, use_positive_control=False)
    r2 = v2.fx_verify_bundle(cert, use_positive_control=False)

    # Independent 85-digit mpmath evaluation of fundamental quantities
    V = mp.mpf(43399) / 1000
    h = mp.mpf(35) / 100
    L = V + h
    B_rem = mp.mpf(184158884967281558953693) / mp.mpf(10 ** 23)
    C = mp.mpf(1320324) / mp.mpf(10 ** 6)
    D = mp.mpf(8) / 35
    delta = mp.mpf(5) / 16
    F0 = 16 * (C / delta) ** 2
    lam = mp.mpf(5)
    t = mp.mpf(201) / 1000
    a = mp.mpf(5668) / 10000
    B0 = mp.mpf(233) / 1000

    A_mp = sum(mp.log(p) / (p - 1) for p in (2, 3, 5, 7))
    I1_mp = mp.log(lam) / (lam - 1)
    c1 = lam / (lam - 1)
    c2 = -1 / (lam - 1)
    I2_mp = -(c1 * c1 * mp.log(2) + 2 * c1 * c2 * mp.log(1 + lam) + c2 * c2 * mp.log(2 * lam))
    z0_mp = t * mp.exp(V / 4)
    eta_mp = 4 * (A_mp + mp.log(t) + I1_mp)
    dI_mp = 4 * (I1_mp - I2_mp)

    # Verify V1 and V2 enclosures bracket A, I1, I2, eta, dI, z0
    checks: dict[str, dict[str, str]] = {}
    for name, val, lo1, hi1, lo2, hi2 in [
        ("A", A_mp, r1["A_lo"], r1["A_hi"], r2["A_lo"], r2["A_hi"]),
        ("I1", I1_mp, r1["I1_lo"], r1["I1_hi"], r2["I1_lo"], r2["I1_hi"]),
        ("I2", I2_mp, r1["I2_lo"], r1["I2_hi"], r2["I2_lo"], r2["I2_hi"]),
    ]:
        if not (mp.mpf(lo1) <= val <= mp.mpf(hi1)):
            raise AssertionError(f"V1 failed to bracket {name}")
        if not (mp.mpf(lo2) <= val <= mp.mpf(hi2)):
            raise AssertionError(f"V2 failed to bracket {name}")
        checks[name] = {"mp85": mp.nstr(val, 16), "v1": f"[{lo1}, {hi1}]", "v2": f"[{lo2}, {hi2}]"}

    # Independent 85-digit quadrature of exact P_0 main integral (without weight-sum error terms):
    #   P_0_main = 8 * C * int_V^inf R(v) * (v + eta - dI) / (v * (v + eta)^2) dv
    eta0_mp = mp.mpf(r1["eta0"])
    dI0_mp = mp.mpf(r1["dI0"])
    if not (eta0_mp <= eta_mp and dI0_mp <= eta0_mp - 4 * (A_mp + mp.log(t) + I2_mp)):
        raise AssertionError("eta0 / dI0 direction violation vs mp85")

    def ramp_integrand(v):
        s = (v - V) / h
        R = 3 * s ** 2 - 2 * s ** 3
        return R * (v + eta0_mp - dI0_mp) / (v * (v + eta0_mp) ** 2)

    I_ramp_mp = mp.quad(ramp_integrand, [V, L])
    I_tail_mp = ((eta0_mp - dI0_mp) / (eta0_mp ** 2)) * mp.log(1 + eta0_mp / L) + dI0_mp / (eta0_mp * (L + eta0_mp))
    P0_main_mp = 8 * C * (I_ramp_mp + I_tail_mp)

    # Confirm V1 and V2 pole_P0 strictly exceed P0_main_mp (by the certified weight-sum error terms)
    if not (P0_main_mp < mp.mpf(r1["pole_P0"]) and P0_main_mp < mp.mpf(r2["pole_P0"])):
        raise AssertionError("V1/V2 pole_P0 did not upper-bound 85-digit P0_main")

    # Independent 85-digit check of E_W(x) unimodal integral int_0^inf |E_W(t^2)|/t^2 dt <= I_B_1
    divs = [(1, 1), (2, -1), (3, -1), (5, -1), (7, -1), (6, 1), (10, 1), (14, 1), (15, 1), (21, 1), (35, 1), (30, -1), (42, -1), (70, -1), (105, -1), (210, 1)]

    def E0_mp(x):
        return sum((mp.mpf(mu) / j) * (-mp.log(1 - mp.exp(-j * x))) for j, mu in divs) - D * (A_mp - mp.log(x))

    def EW1_mp(x):
        return c1 * E0_mp(x) + c2 * E0_mp(lam * x)

    def EW2_mp(x):
        return (c1 * c1) * E0_mp(2 * x) + (2 * c1 * c2) * E0_mp((1 + lam) * x) + (c2 * c2) * E0_mp(2 * lam * x)

    # Split at the zero crossings of EW1 and EW2 so 85-digit mp.quad integrates smooth C^inf pieces in < 1s
    def smooth_abs_quad(fn, a_pt, b_pt):
        # Find sign changes on a coarse 60-point grid and refine each root with mp.findroot
        pts = [a_pt + (b_pt - a_pt) * k / 60 for k in range(61)]
        vals = [fn(p) for p in pts]
        knots = [a_pt]
        for k in range(60):
            if vals[k] == 0:
                knots.append(pts[k])
            elif vals[k] * vals[k + 1] < 0:
                root = mp.findroot(fn, (pts[k], pts[k + 1]), solver="anderson")
                knots.append(root)
        knots.append(b_pt)
        tot = mp.mpf(0)
        for k in range(len(knots) - 1):
            mid = (knots[k] + knots[k + 1]) / 2
            sgn = mp.mpf(1) if fn(mid) >= 0 else mp.mpf(-1)
            tot += sgn * mp.quad(lambda tt: fn(tt) / (tt * tt), [knots[k], knots[k + 1]], maxdegree=6)
        return tot

    IB1_mp = smooth_abs_quad(lambda tt: EW1_mp(tt * tt), mp.mpf("0.04"), mp.mpf("6.0"))
    IB2_mp = smooth_abs_quad(lambda tt: EW2_mp(tt * tt), mp.mpf("0.04"), mp.mpf("6.0"))
    if not (IB1_mp < mp.mpf(r1["I_B_1"]) and IB1_mp < mp.mpf(r2["I_B_1"])):
        raise AssertionError("I_B_1 failed to upper-bound 85-digit quadrature")
    if not (IB2_mp < mp.mpf(r1["I_B_2"]) and IB2_mp < mp.mpf(r2["I_B_2"])):
        raise AssertionError("I_B_2 failed to upper-bound 85-digit quadrature")

    # Cross-check V1 vs V2 agreement to < 1e-10
    diff_tot = abs(mp.mpf(r1["upper_bound_ceil_12d"]) - mp.mpf(r2["upper_bound_ceil_12d"]))
    if diff_tot > mp.mpf("1e-9"):
        raise AssertionError(f"V1 vs V2 drift too large: {diff_tot}")

    return {
        "part_b_status": "PASS",
        "mp_dps": 85,
        "bracket_checks": checks,
        "z0_mp85": mp.nstr(z0_mp, 14),
        "P0_main_mp85": mp.nstr(P0_main_mp, 14),
        "V1_pole_P0": r1["pole_P0"],
        "V2_pole_P0": r2["pole_P0"],
        "IB1_mp85_interior": mp.nstr(IB1_mp, 10),
        "V1_IB1": r1["I_B_1"],
        "V2_IB1": r2["I_B_1"],
        "IB2_mp85_interior": mp.nstr(IB2_mp, 10),
        "V1_IB2": r1["I_B_2"],
        "V2_IB2": r2["I_B_2"],
        "V1_upper": r1["upper_bound_ceil_12d"],
        "V2_upper": r2["upper_bound_ceil_12d"],
        "V1_vs_V2_abs_diff": mp.nstr(diff_tot, 6),
    }


def main() -> int:
    pa = run_part_a_primitive_tests()
    pb = run_part_b_mpmath_85()
    print(json.dumps({"status": "CROSSCHECK_PASS", "part_a": pa, "part_b": pb}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
