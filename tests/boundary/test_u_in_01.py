"""U-IN-01 — boundary UI Track: 빈 입력 형식 오류 (FR-05)."""

import pytest


def test_u_in_01_check_input():
    # Given: 빈 입력
    string_s1 = ""
    # When: check_input(string_s1) 호출
    # Then: 형식 오류 메시지
    pytest.fail("RED: U-IN-01 — 구현 없음, 의도적 실패")
