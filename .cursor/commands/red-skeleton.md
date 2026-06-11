# red-skeleton — tests/ RED 스켈레ton + 의도적 FAIL

`/red-test-plan`에서 고정한 TC 매트릭스를 바탕으로 `tests/test_converter.py`에 **스켈레ton·실패 테스트**를 작성하고 pytest로 RED를 확인한다.

---

## 호출 규칙

`/red-skeleton`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
기대값·범위는 `.cursorrules`, `docs/PRD.md`, `README.md`에서 자동 추출한다.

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
| pytest 헬퍼·스켈레ton·assert 작성 | assert 완화, `pytest.skip`, `pytest.xfail`, 테스트 삭제 |
| `pytest tests/test_converter.py -v` 실행 | FR-03~05·EXT TC 추가 |

세션 2 In Scope: **FR-01, FR-02**, README 예시 3줄 (TC-01~03).  
Out of Scope: FR-03~05, EXT — RED 테스트에 **포함하지 않는다**.

---

## 절차

RED skeleton 단계는 아래 순서로만 진행한다.

1. **Align 확인** — TC-01~03·README 3줄 Expected가 SSOT와 일치하는지 내부 확인 (질문 없이).
2. **스켈레ton 작성** — `tests/test_converter.py`에 아래를 포함한다:
   - `test_converter() -> dict` (집계·보고 API)
   - TC-01~03 pytest 함수
   - README 3줄 CLI 테스트 (`capsys` 등)
   - 프로덕션 import 헬퍼 (`parse`, `convert`, `run_cli` 등 — 호출만, 구현 없음)
3. **pytest 실행** — `pytest tests/test_converter.py -v`로 In Scope TC가 **의도적으로 FAIL**인지 확인한다.
4. **RED 보고** — `test_converter()` 반환값과 실패 건수를 템플릿으로 정리한다.

실패 원인이 **반올림/출력 형식** vs **변환 로직·파싱**으로 구분되도록 `req_id`·TC ID·assert 메시지를 명시한다.

---

## 스켈레ton 필수 구성

```python
# tests/test_converter.py — 최소 골격 (Expected는 SSOT 고정)

def test_meter_to_feet_rounded_one_decimal():
    ...

def test_meter_to_yard_rounded_one_decimal():
    ...

def test_meter_to_meter_identity():
    ...

def test_readme_example_three_lines(capsys):
    expected_lines = [
        "2.5 meter = 2.5 meter",
        "2.5 meter = 8.2 feet",
        "2.5 meter = 2.7 yard",
    ]
    ...

def test_converter() -> dict:
    failed_cases = []
    ...
    status = "pass" if not failed_cases else "fail"
    return {"status": status, "failed_cases": failed_cases}
```

---

## pytest 예시

### TC-01 · feet 변환 (FR-02)

```python
def test_meter_to_feet_rounded_one_decimal():
    input_str = "meter:2.5"
    expected_feet = "8.2"

    result = convert_length(input_str)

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

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_cases": [
        {
            "req_id": "FR-02",
            "input": "meter:2.5",
            "reason": "기대값 불일치"
        }
    ]
}
```

| status | RED 단계 해석 |
|--------|---------------|
| `fail` | **정상** — `/green-minimal` 착수 신호 |
| `pass` | 이미 구현됨 또는 테스트 약함 |
| `incomplete` | 스켈레ton·헬퍼 미구현 |

### RED 보고 템플릿

```
## RED 보고
- pytest: N failed, M passed
- test_converter(): { "status": "fail", "failed_cases": [...] }
- 수정 파일: tests/test_converter.py (only)
- 다음 단계: /green-minimal — 프로덕션 최소 구현
```

---

## 절대 금지 (RED)

- 프로덕션 코드 수정으로 FAIL을 PASS로 바꾸기
- assert 완화, skip/xfail, TC 삭제
- FR-03~05 TC 추가로 세션 2 완료 블로킹
- 사용자에게 기대값·범위 확인 질문

---

## 참조

- Align: `.cursor/commands/red-test-plan.md`
- SSOT: `docs/PRD.md`, `.cursorrules`, `README.md`
- 기대 출력 (`meter:2.5`): README 3줄 SSOT
