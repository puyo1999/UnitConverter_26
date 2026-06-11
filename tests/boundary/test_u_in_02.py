"""U-IN-02 — boundary UI Track: 콜론 없는 입력 형식 오류 (FR-05)."""

import pytest


def test_u_in_02_check_input():
    # Given: 콜론 없는 입력
    string_s1 = "meter"
    # When: check_input(string_s1) 호출
    # Then: 형식 오류
    pytest.fail("RED: U-IN-02 — 구현 없음, 의도적 실패")
