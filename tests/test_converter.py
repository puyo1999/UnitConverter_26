"""세션 2 In Scope: FR-01, FR-02 — AC-1~AC-4, TC-01~03, README 3줄 CLI."""

from __future__ import annotations

import io
import math
from contextlib import redirect_stdout
from unittest.mock import patch

from app.input_parser import parse
from cli import main as cli_main
from domain.converter import convert
from domain.unit_registry import UnitRegistry

# --- SSOT (README · PRD AC-1) ---

INPUT_METER = "meter:2.5"

EXPECTED_UNIT = "meter"
EXPECTED_VALUE = 2.5

EXPECTED_FEET_RAW = 8.2021
EXPECTED_YARD_RAW = 2.7340
RAW_TOLERANCE = 0.0001

EXPECTED_METER_ROUNDED = "2.5"
EXPECTED_FEET_ROUNDED = "8.2"
EXPECTED_YARD_ROUNDED = "2.7"

EXPECTED_README_LINES = [
    "2.5 meter = 2.5 meter",
    "2.5 meter = 8.2 feet",
    "2.5 meter = 2.7 yard",
]

RAW_FLOAT_FORBIDDEN_SUBSTRINGS = ("8.2021", "8.202099", "2.7340", "2.734025")


# --- 테스트 헬퍼 (프로덕션 import만, 구현 없음) ---


def _format_one_decimal(value: float) -> str:
    return f"{round(value, 1):.1f}"


def _build_registry() -> UnitRegistry:
    return UnitRegistry()


def convert_length_raw(input_str: str) -> dict[str, float]:
    """AC-1: 반올림 전 변환값 (feet≈8.2021, yard≈2.7340)."""
    unit, value = parse(input_str)
    registry = _build_registry()
    source = registry.get(unit)
    meter_value = source.to_meter(value)
    return convert(meter_value, registry)


def convert_length(input_str: str) -> dict[str, str]:
    """TC-01~03: 소수 1자리 반올림 문자열."""
    raw = convert_length_raw(input_str)
    return {name: _format_one_decimal(val) for name, val in raw.items()}


def run_cli(input_str: str) -> None:
    with patch("builtins.input", return_value=input_str):
        cli_main()


def capture_cli_lines(input_str: str) -> list[str]:
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        run_cli(input_str)
    return buffer.getvalue().strip().splitlines()


# --- 집계용 검증 헬퍼 (test_converter) ---


def _failed(
    req_id: str, input_str: str, reason: str
) -> list[dict[str, str]]:
    return [{"req_id": req_id, "input": input_str, "reason": reason}]


def _check_parse(input_str: str) -> list[dict[str, str]]:
    try:
        unit, value = parse(input_str)
    except Exception:
        return _failed("FR-01", input_str, "파싱")
    if unit != EXPECTED_UNIT or value != EXPECTED_VALUE:
        return _failed("FR-01", input_str, "파싱")
    return []


def _check_conversion_raw(
    input_str: str,
    unit_key: str,
    expected_raw: float,
    req_id: str = "FR-02",
) -> list[dict[str, str]]:
    try:
        result = convert_length_raw(input_str)
    except Exception:
        return _failed(req_id, input_str, "변환 로직")
    actual = result.get(unit_key)
    if actual is None or not math.isclose(
        actual, expected_raw, rel_tol=0, abs_tol=RAW_TOLERANCE
    ):
        return _failed(req_id, input_str, "변환 로직")
    return []


def _check_conversion_rounded(
    input_str: str,
    req_id: str,
    unit_key: str,
    expected: str,
) -> list[dict[str, str]]:
    try:
        result = convert_length(input_str)
    except Exception:
        return _failed(req_id, input_str, "기대값 불일치")
    if result.get(unit_key) != expected:
        return _failed(req_id, input_str, "기대값 불일치")
    return []


def _check_cli_three_lines(input_str: str) -> list[dict[str, str]]:
    try:
        captured = capture_cli_lines(input_str)
    except Exception:
        return _failed("FR-02", input_str, "반올림/출력 형식 불일치")
    if captured != EXPECTED_README_LINES:
        return _failed("FR-02", input_str, "반올림/출력 형식 불일치")
    return []


def _check_no_raw_float_in_cli(input_str: str) -> list[dict[str, str]]:
    try:
        lines = capture_cli_lines(input_str)
        output = "\n".join(lines)
    except Exception:
        return _failed("FR-02", input_str, "반올림/출력 형식 불일치")
    if not output.strip():
        return _failed("FR-02", input_str, "반올림/출력 형식 불일치")
    for forbidden in RAW_FLOAT_FORBIDDEN_SUBSTRINGS:
        if forbidden in output:
            return _failed("FR-02", input_str, "반올림/출력 형식 불일치")
    return []


# --- AC-1 · FR-01 파싱 ---


def test_parse_meter_input():
    unit, value = parse(INPUT_METER)

    assert unit == EXPECTED_UNIT, "AC-1/FR-01: unit=meter 기대"
    assert value == EXPECTED_VALUE, "AC-1/FR-01: value=2.5 기대"


# --- AC-1 · FR-02 반올림 전 변환 ---


def test_meter_to_feet_raw_conversion():
    result = convert_length_raw(INPUT_METER)

    assert math.isclose(
        result["feet"], EXPECTED_FEET_RAW, rel_tol=0, abs_tol=RAW_TOLERANCE
    ), "AC-1: feet≈8.2021 (반올림 전) 기대"


def test_meter_to_yard_raw_conversion():
    result = convert_length_raw(INPUT_METER)

    assert math.isclose(
        result["yard"], EXPECTED_YARD_RAW, rel_tol=0, abs_tol=RAW_TOLERANCE
    ), "AC-1: yard≈2.7340 (반올림 전) 기대"


# --- TC-01~03 · 반올림 1자리 ---


def test_meter_to_feet_rounded_one_decimal():
    result = convert_length(INPUT_METER)

    assert result["feet"] == EXPECTED_FEET_ROUNDED, (
        "TC-01: feet 반올림 불일치 — round(x, 1) 기준 8.2 기대"
    )


def test_meter_to_yard_rounded_one_decimal():
    result = convert_length(INPUT_METER)

    assert result["yard"] == EXPECTED_YARD_ROUNDED, (
        "TC-02: yard 반올림 불일치 — round(x, 1) 기준 2.7 기대"
    )


def test_meter_to_meter_identity():
    result = convert_length(INPUT_METER)

    assert result["meter"] == EXPECTED_METER_ROUNDED, (
        "TC-03: meter 동일 단위 — 입력값 2.5 그대로 기대"
    )


# --- AC-1 · CLI 출력 ---


def test_readme_example_three_lines(capsys):
    run_cli(INPUT_METER)
    captured = capsys.readouterr().out.strip().splitlines()

    assert captured == EXPECTED_README_LINES, (
        "AC-1: README 예시 3줄 불일치 — 순서·형식·반올림 확인"
    )


def test_cli_no_raw_float_output(capsys):
    run_cli(INPUT_METER)
    output = capsys.readouterr().out

    assert output.strip(), "AC-1: CLI 출력이 비어 있음"
    for forbidden in RAW_FLOAT_FORBIDDEN_SUBSTRINGS:
        assert forbidden not in output, (
            f"AC-1: raw float '{forbidden}' 형태 출력 금지"
        )


# --- AC-3 · 집계 API (FR-03~05·EXT 미포함) ---


def test_converter() -> dict:
    failed_cases: list[dict[str, str]] = []

    failed_cases.extend(_check_parse(INPUT_METER))
    failed_cases.extend(
        _check_conversion_raw(INPUT_METER, "feet", EXPECTED_FEET_RAW)
    )
    failed_cases.extend(
        _check_conversion_raw(INPUT_METER, "yard", EXPECTED_YARD_RAW)
    )
    failed_cases.extend(
        _check_conversion_rounded(
            INPUT_METER, "FR-02", "feet", EXPECTED_FEET_ROUNDED
        )
    )
    failed_cases.extend(
        _check_conversion_rounded(
            INPUT_METER, "FR-02", "yard", EXPECTED_YARD_ROUNDED
        )
    )
    failed_cases.extend(
        _check_conversion_rounded(
            INPUT_METER, "FR-01", "meter", EXPECTED_METER_ROUNDED
        )
    )
    failed_cases.extend(_check_cli_three_lines(INPUT_METER))
    failed_cases.extend(_check_no_raw_float_in_cli(INPUT_METER))

    status = "pass" if not failed_cases else "fail"
    result = {"status": status, "failed_cases": failed_cases}
    assert status == "pass", failed_cases
    return result
