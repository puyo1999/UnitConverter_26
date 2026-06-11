"""세션 2 In Scope: FR-01, FR-02 — TC-01~03, README 3줄 CLI."""

from __future__ import annotations

import io
from contextlib import redirect_stdout
from unittest.mock import patch

from app.input_parser import parse
from cli import main as cli_main
from domain.converter import convert
from domain.unit_registry import UnitRegistry

INPUT_METER = "meter:2.5"


def _format_one_decimal(value: float) -> str:
    return f"{round(value, 1):.1f}"


def _build_registry() -> UnitRegistry:
    return UnitRegistry()


def convert_length(input_str: str) -> dict[str, str]:
    unit, value = parse(input_str)
    registry = _build_registry()
    source = registry.get(unit)
    meter_value = source.to_meter(value)
    raw = convert(meter_value, registry)
    return {name: _format_one_decimal(val) for name, val in raw.items()}


def run_cli(input_str: str) -> None:
    with patch("builtins.input", return_value=input_str):
        cli_main()


def test_meter_to_feet_rounded_one_decimal():
    expected_feet = "8.2"

    result = convert_length(INPUT_METER)

    assert result["feet"] == expected_feet, (
        "TC-01: feet 반올림 불일치 — round(x, 1) 기준 8.2 기대"
    )


def test_meter_to_yard_rounded_one_decimal():
    expected_yard = "2.7"

    result = convert_length(INPUT_METER)

    assert result["yard"] == expected_yard, (
        "TC-02: yard 반올림 불일치 — round(x, 1) 기준 2.7 기대"
    )


def test_meter_to_meter_identity():
    expected_meter = "2.5"

    result = convert_length(INPUT_METER)

    assert result["meter"] == expected_meter, (
        "TC-03: meter 동일 단위 — 입력값 2.5 그대로 기대"
    )


def test_readme_example_three_lines(capsys):
    expected_lines = [
        "2.5 meter = 2.5 meter",
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]

    run_cli(INPUT_METER)
    captured = capsys.readouterr().out.strip().splitlines()

    assert captured == expected_lines, (
        "README 예시 3줄 불일치 — 순서·형식·반올림 확인"
    )


def _check_conversion(
    input_str: str,
    req_id: str,
    unit_key: str,
    expected: str,
    reason: str,
) -> list[dict[str, str]]:
    try:
        result = convert_length(input_str)
    except Exception:
        return [{"req_id": req_id, "input": input_str, "reason": reason}]
    if result.get(unit_key) != expected:
        return [{"req_id": req_id, "input": input_str, "reason": reason}]
    return []


def _check_cli_three_lines(input_str: str) -> list[dict[str, str]]:
    expected_lines = [
        "2.5 meter = 2.5 meter",
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]
    try:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            run_cli(input_str)
        captured = buffer.getvalue().strip().splitlines()
    except Exception:
        return [
            {
                "req_id": "FR-02",
                "input": input_str,
                "reason": "반올림/출력 형식 불일치",
            }
        ]
    if captured != expected_lines:
        return [
            {
                "req_id": "FR-02",
                "input": input_str,
                "reason": "반올림/출력 형식 불일치",
            }
        ]
    return []


def test_converter() -> dict:
    failed_cases: list[dict[str, str]] = []

    failed_cases.extend(
        _check_conversion(
            INPUT_METER, "FR-02", "feet", "8.2", "기대값 불일치"
        )
    )
    failed_cases.extend(
        _check_conversion(
            INPUT_METER, "FR-02", "yard", "2.7", "기대값 불일치"
        )
    )
    failed_cases.extend(
        _check_conversion(
            INPUT_METER, "FR-01", "meter", "2.5", "기대값 불일치"
        )
    )
    failed_cases.extend(_check_cli_three_lines(INPUT_METER))

    status = "pass" if not failed_cases else "fail"
    result = {"status": status, "failed_cases": failed_cases}
    assert status == "pass", failed_cases
    return result
