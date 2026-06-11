"""U-OUT-01 — boundary UI Track: 정상 입력 CLI 3줄 이상 출력 (FR-02)."""

import pytest


def test_u_out_01_cli_output():
    # Given: meter:2.5
    string_s1 = "meter:2.5"
    # When: run_cli(string_s1) 호출
    # Then: 3줄 이상 출력 (스켈레톤)
    pytest.fail("RED: U-OUT-01 — 구현 없음, 의도적 실패")
