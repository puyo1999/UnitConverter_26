"""U-IN-03 — boundary UI Track: 음수 입력 거부 (FR-04)."""

import pytest


def test_u_in_03_check_input():
    # Given: 음수 입력
    string_s1 = "meter:-1"
    # When: check_input(string_s1) 호출
    # Then: 음수 거부
    pytest.fail("RED: U-IN-03 — 구현 없음, 의도적 실패")
