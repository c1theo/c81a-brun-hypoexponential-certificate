#!/usr/bin/env python3
"""
Hostile negative-control suite for C_81a (Brun's constant upper bound).
Tests 24 planted mathematical, parameter, external-input, and JSON-hygiene corruptions
against BOTH V1 (exact Fraction) and V2 (independent 128-bit integer).
Every single control MUST be strictly refused by BOTH verifiers.
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys
import tempfile
from fractions import Fraction as Q

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_c81a_v1 as v1
import verify_c81a_v2 as v2


def must_fail(fn, label: str) -> str:
    try:
        fn()
    except Exception as exc:
        return f"REFUSED ({type(exc).__name__}: {exc})"
    raise RuntimeError(f"NEGATIVE CONTROL UNEXPECTEDLY PASSED: {label}")


def main() -> int:
    cert_path = HERE.joinpath("c81a_certificate.json")
    base_cert = v1.v1_load_json_strict(cert_path)

    # List of (name, cert_mutator, ov_v1, ov_v2)
    cert_cases: list[tuple[str, object, dict | None, dict | None]] = [
        ("NC01_overtight_target_2075810", None, {"target_ub": Q(2075810, 10 ** 6)}, {"target_ub": (2075810, 10 ** 6)}),
        ("NC02_overtight_target_2075814", None, {"target_ub": Q(2075814, 10 ** 6)}, {"target_ub": (2075814, 10 ** 6)}),
        ("NC03_lambda_below_1", None, {"lam": Q(9, 10)}, {"lam": (9, 10)}),
        ("NC04_lambda_zero", None, {"lam": Q(0, 1)}, {"lam": (0, 1)}),
        ("NC05_lambda_negative", None, {"lam": Q(-2, 1)}, {"lam": (-2, 1)}),
        ("NC06_a_too_small_Hm_neg", None, {"a": Q(55, 100)}, {"a": (55, 100)}),
        ("NC07_a_at_half_boundary", None, {"a": Q(50, 100)}, {"a": (50, 100)}),
        ("NC08_a_above_1", None, {"a": Q(105, 100)}, {"a": (105, 100)}),
        ("NC09_t_too_small_z0", None, {"t": Q(4, 100)}, {"t": (4, 100)}),
        ("NC10_t_above_1", None, {"t": Q(11, 10)}, {"t": (11, 10)}),
        ("NC11_B0_ge_x0_r", None, {"B0": Q(230, 100), "x0_r": Q(227, 100)}, {"B0": (230, 100), "x0_r": (227, 100)}),
        ("NC12_x0_b_below_2", None, {"x0_b": Q(19, 10)}, {"x0_b": (19, 10)}),
        ("NC13_x0_r_below_2", None, {"x0_r": Q(19, 10)}, {"x0_r": (19, 10)}),
        ("NC14_x1_b_below_1", None, {"x1_b": Q(9, 10)}, {"x1_b": (9, 10)}),
        ("NC15_x1_r_below_1", None, {"x1_r": Q(9, 10)}, {"x1_r": (9, 10)}),
        ("NC16_understated_C_half_1", None, {"c_half1_override": Q(5, 10)}, {"c_half1_override": (5, 10)}),
        ("NC17_understated_C_half_2", None, {"c_half2_override": Q(5, 10)}, {"c_half2_override": (5, 10)}),
    ]

    def mut_brem(c: dict) -> dict:
        c["external_inputs"]["B_rem_upper"] = [184158000000000000000000, 10 ** 23]
        return c

    def mut_ctwin(c: dict) -> dict:
        c["external_inputs"]["C_twin_upper"] = [1320300, 10 ** 6]
        return c

    def mut_wheel(c: dict) -> dict:
        c["external_inputs"]["wheel_W"] = 15
        return c

    def mut_V(c: dict) -> dict:
        c["external_inputs"]["V"] = [43450, 1000]
        return c

    cert_cases.extend([
        ("NC18_understated_B_rem", mut_brem, None, None),
        ("NC19_understated_C_twin", mut_ctwin, None, None),
        ("NC20_corrupted_wheel_W", mut_wheel, None, None),
        ("NC21_tampered_V", mut_V, None, None),
    ])

    results: dict[str, dict[str, str]] = {}
    for name, mut, ov1, ov2 in cert_cases:
        c_copy = mut(copy.deepcopy(base_cert)) if mut is not None else base_cert
        r1 = must_fail(lambda cc=c_copy, o1=ov1: v1.v1_verify_certificate(cc, False, o1), f"V1:{name}")
        r2 = must_fail(lambda cc=c_copy, o2=ov2: v2.fx_verify_bundle(cc, False, o2), f"V2:{name}")
        results[name] = {"V1": r1, "V2": r2}

    # 3 strict JSON parsing negative controls (float literal, NaN, duplicate key)
    json_cases = [
        ("NC22_json_float_literal", '{"a": 1.5}'),
        ("NC23_json_nan_constant", '{"a": NaN}'),
        ("NC24_json_duplicate_key", '{"a": 1, "a": 2}'),
    ]
    with tempfile.TemporaryDirectory() as tmpdir:
        tdir = pathlib.Path(tmpdir)
        for name, payload in json_cases:
            fp = tdir.joinpath(f"{name}.json")
            fp.write_text(payload, encoding="utf-8")
            r1 = must_fail(lambda p=fp: v1.v1_load_json_strict(p), f"V1:{name}")
            r2 = must_fail(lambda p=fp: v2.fx_load_json_strict(p), f"V2:{name}")
            results[name] = {"V1": r1, "V2": r2}

    print(json.dumps({
        "status": "ALL_NEGATIVE_CONTROLS_REJECTED",
        "count": len(results),
        "results": results,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
