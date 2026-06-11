"""D-CNV-01 — entity Logic Track: feet → meter 변환 (FR-01)."""

import pytest


def test_d_cnv_01_to_meter():
    # Given: 1 feet
    string_s1 = "feet:1"
    # When: convert_to_meter(string_s1) 호출
    # Then: 0.3048 m 반환
    pytest.fail("RED: D-CNV-01 — 구현 없음, 의도적 실패")
