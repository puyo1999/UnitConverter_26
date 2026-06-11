"""D-CNV-02 — entity Logic Track: meter → feet 전체 변환 (FR-02)."""

import pytest


def test_d_cnv_02_convert_all():
    # Given: 2.5 m
    string_s1 = "meter:2.5"
    # When: convert_all(string_s1) 호출
    # Then: 8.20210 ft (5자리) 반환
    pytest.fail("RED: D-CNV-02 — 구현 없음, 의도적 실패")
