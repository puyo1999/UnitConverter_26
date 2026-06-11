# TDD RED — test_converter 전용

`test_converter` RED 단계만 수행한다. 실패하는 테스트를 작성하고, pytest로 RED를 확인한 뒤 보고한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래를 선언한다:

```
[Phase: RED]
```

GREEN·REFACTOR 단계로 넘어가지 않는다. 프로덕션 코드 수정 요청이 와도 RED 범위를 벗어나 거부한다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| `tests/` 내부 파일만 수정 | `domain/`, `app/`, `infrastructure/`, `UnitConverter.py` 등 프로덕션 코드 |
| | `src/` 및 그 하위 모든 파일 |
| | assert 완화, `pytest.skip`, `pytest.xfail`, 테스트 삭제로 통과 우회 |

세션 2 In Scope: **FR-01, FR-02**, README 예시 3줄 출력 (TC-01~03).  
Out of Scope: FR-03~05, EXT — RED 테스트에 **포함하지 않는다**.

---

## 절차

RED 단계는 아래 순서로만 진행한다.

1. **기대값 확정** — `README.md`·`docs/PRD.md`·`.cursorrules`에서 Given·Then·TC ID(FR-01, FR-02, TC-01~03)를 추출한다.
2. **테스트 작성** — `tests/test_converter.py`에 pytest·`test_converter()`를 작성한다. 프로덕션 코드는 건드리지 않는다.
3. **pytest 실행** — `pytest tests/test_converter.py -v`로 실행하고, In Scope TC가 **의도적으로 FAIL**인지 확인한다.
4. **보고** — `test_converter()` 반환값과 실패 건수를 RED 보고 템플릿으로 정리한다.

실패 원인이 **반올림/출력 형식** vs **변환 로직**으로 구분되도록 `req_id`·TC ID·assert 메시지를 명시한다.

---

## pytest 예시

### TC-01 · feet 변환 (FR-02)

```python
def test_meter_to_feet_rounded_one_decimal():
    input_str = "meter:2.5"
    expected_feet = "8.2"

    result = convert_length(input_str)  # GREEN 전까지 NotImplementedError 등 허용

    assert result["feet"] == expected_feet, (
        "TC-01: feet 반올림 불일치 — round(x, 1) 기준 8.2 기대"
    )
```

### TC-02 · yard 변환 (FR-02)

```python
def test_meter_to_yard_rounded_one_decimal():
    input_str = "meter:2.5"
    expected_yard = "2.7"

    result = convert_length(input_str)

    assert result["yard"] == expected_yard, (
        "TC-02: yard 반올림 불일치 — round(x, 1) 기준 2.7 기대"
    )
```

### TC-03 · 동일 단위 (FR-01 + FR-02)

```python
def test_meter_to_meter_identity():
    input_str = "meter:2.5"
    expected_meter = "2.5"

    result = convert_length(input_str)

    assert result["meter"] == expected_meter, (
        "TC-03: meter 동일 단위 — 입력값 2.5 그대로 기대"
    )
```

### README 예시 3줄 CLI 출력

```python
def test_readme_example_three_lines(capsys):
    input_str = "meter:2.5"
    expected_lines = [
        "2.5 meter = 2.5 meter",
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]

    run_cli(input_str)
    captured = capsys.readouterr().out.strip().splitlines()

    assert captured == expected_lines, (
        "README 예시 3줄 불일치 — 순서·형식·반올림 확인"
    )
```

### 실행

```bash
pytest tests/test_converter.py -v
```

RED 확인: **의도한 TC가 FAIL** 이어야 한다. 전부 PASS면 테스트가 약하거나 이미 구현된 상태 — assert를 강화하거나 누락 TC를 추가한다.

---

## test_converter() 보고 형식

`tests/test_converter.py`에 `test_converter() -> dict`를 제공하고, RED 단계 종료 시 아래 구조로 보고한다.

```python
def test_converter() -> dict:
    failed_cases = []
    # ... TC 실행, 실패 시 failed_cases에 append ...

    if not implemented:
        return {"status": "incomplete", "failed_cases": failed_cases}

    status = "pass" if not failed_cases else "fail"
    return {"status": status, "failed_cases": failed_cases}
```

### 반환 스키마

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_cases": [
        {
            "req_id": "FR-02",       # 요구사항 ID
            "input": "meter:2.5",    # 실패를 유발한 입력
            "reason": "기대값 불일치"  # 음수 거부 | 형식 오류 | 미지 단위 | 기대값 불일치 | ...
        },
        ...
    ]
}
```

| status | 의미 |
|--------|------|
| `pass` | 세션 2 In Scope TC 전부 통과 |
| `fail` | 하나 이상 실패 (RED 단계에서는 **정상**) |
| `incomplete` | 테스트·헬퍼 미구현 |

### RED 단계 보고 템플릿

답변 마지막에 요약:

```
## RED 보고
- pytest: N failed, M passed
- test_converter(): { "status": "fail", "failed_cases": [...] }
- 수정 파일: tests/test_converter.py (only)
- 다음 단계: GREEN — 프로덕션 최소 구현
```

---

## 절대 금지 (RED)

- 프로덕션 코드·`src/` 수정으로 FAIL을 PASS로 바꾸기
- `assert expected == actual or True` 등 assert 완화
- `@pytest.mark.skip`, `@pytest.mark.xfail` 로 우회
- 실패 TC 삭제·주석 처리
- FR-03~05(미지 단위·음수·형식 오류) TC 추가로 세션 2 완료 블로킹

---

## 참조

- 판정 기준: `docs/PRD.md`, `.cursorrules` README 예시·최소 테스트 매트릭스
- 기대 출력 (`meter:2.5`):
  ```
  2.5 meter = 2.5 meter
  2.5 meter = 8.2 feet
  2.5 meter = 2.7 yard
  ```
