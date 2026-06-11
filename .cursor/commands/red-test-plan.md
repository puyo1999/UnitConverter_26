# red-test-plan — TC 매트릭스·기대값 확정 (Align)

세션 2 In Scope(FR-01, FR-02, TC-01~03, README 3줄)에 대한 **테스트 계획만** 수립한다. 코드·테스트 파일은 수정하지 않는다.

---

## 호출 규칙

`/red-test-plan`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
SSOT(`.cursorrules`, `docs/PRD.md`, `README.md`)에서 Given·Then·Expected를 자동 추출한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래를 선언한다:

```
[Phase: RED — Align]
```

테스트 작성·pytest·프로덕션 수정으로 넘어가지 않는다. `/red-skeleton` 착수 전 **판정 기준 고정** 단계다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| SSOT 읽기·TC 매트릭스·기대값 표 작성 | `tests/`·프로덕션·`UnitConverter.py` 수정 |
| In Scope / Out of Scope 명시 | pytest 실행 |
| RED Align 보고 (채팅) | FR-03~05·EXT TC를 In Scope에 포함 |
| | GREEN·REFACTOR 단계 진입 |

세션 2 In Scope: **FR-01, FR-02**, README 예시 3줄 (TC-01~03).  
Out of Scope: FR-03~05, NFR-01~02, EXT-01~03 — 계획에 **포함하지 않는다**.

---

## 절차

Align 단계는 아래 순서로만 진행한다.

1. **SSOT 추출** — `.cursorrules`, `docs/PRD.md`, `README.md`에서 입력 형식·비율·반올림 규칙·README 예시 3줄을 읽는다.
2. **FR↔TC 매핑** — FR-01→TC-03, FR-02→TC-01·TC-02·README 3줄 CLI를 표로 연결한다.
3. **Expected 고정** — `meter:2.5` 기준 feet `8.2`, yard `2.7`, meter `2.5`, CLI 3줄 전문을 **변경 없이** 기록한다.
4. **실패 원인 분류 준비** — 각 TC 실패 시 `reason` 후보를 미리 정의한다: `기대값 불일치` | `반올림/출력 형식 불일치` | `변환 로직` | `파싱`.
5. **Align 보고** — 아래 템플릿으로 채팅에 보고한다. 파일 생성은 하지 않는다.

---

## SSOT 기대값 (고정)

입력 `meter:2.5` — **정확히 아래 3줄** (순서·형식·반올림):

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

| 항목 | 값 |
|------|-----|
| 비율 | `1 meter = 3.28084 feet`, `1 meter = 1.09361 yard` |
| 허브 | 모든 변환은 meter 경유 (feet↔yard 직접 비율 금지) |
| 반올림 | `round(x, 1)` — raw float 출력 금지 |
| 출력 좌변 | `{input_value} {input_unit} = {converted} {target_unit}` |

---

## 최소 테스트 매트릭스 (계획 출력 필수)

| TC ID | req_id | 입력 | 검증 대상 | Expected | 실패 시 reason (예) |
|-------|--------|------|-----------|----------|---------------------|
| TC-01 | FR-02 | `meter:2.5` | feet 변환 | `8.2` | 기대값 불일치 / 변환 로직 |
| TC-02 | FR-02 | `meter:2.5` | yard 변환 | `2.7` | 기대값 불일치 / 변환 로직 |
| TC-03 | FR-01 | `meter:2.5` | meter 동일 단위 | `2.5` | 기대값 불일치 / 파싱 |
| — | FR-02 | `meter:2.5` | CLI 3줄 | README 예시 전체 | 반올림/출력 형식 불일치 |

---

## test_converter() 계획 (스키마만)

`/red-skeleton`에서 구현할 집계 API 형태를 미리 고정한다:

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_cases": [
        {"req_id": "FR-02", "input": "meter:2.5", "reason": "기대값 불일치"}
    ]
}
```

| status | Align 단계 해석 |
|--------|-----------------|
| (미구현) | skeleton 작성 전 — Align 완료 조건 아님 |
| `fail` | skeleton 이후 RED 정상 목표 |
| `pass` | 테스트 약함 또는 이미 GREEN — assert 강화 필요 |

---

## Align 보고 템플릿

답변 마지막에 요약:

```
## RED Align 보고
- In Scope: FR-01, FR-02, TC-01~03, README 3줄
- Out of Scope: FR-03~05, NFR, EXT (계획 제외)
- Expected: feet 8.2, yard 2.7, meter 2.5, CLI 3줄 (README SSOT)
- 수정 파일: 없음 (코드·테스트 미수정)
- 다음 단계: /red-skeleton — tests/ 스켈레ton + 의도적 FAIL
```

---

## 절대 금지 (Align)

- 사용자에게 TC 범위·기대값 확인 질문
- FR-03~05 TC를 In Scope 계획에 포함
- 테스트·프로덕션 코드 선행 작성
- OCP 클래스·설정 파일을 계획에 선제 포함

---

## 참조

- SSOT: `.cursorrules`, `docs/PRD.md`, `README.md`
- 다음 Command: `.cursor/commands/red-skeleton.md`
- Skill: `.cursor/skills/magic-square-tdd/SKILL.md`
