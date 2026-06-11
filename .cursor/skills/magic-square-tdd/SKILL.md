---
name: magic-square-tdd
description: >-
  UnitConverter_26 ARRR TDD Magic Square 워크플로. Align(red-test-plan) → Red(red-skeleton)
  → Run(green-minimal) → Refactor(golden-master, refactor-smell, refactor-safe) 순서와
  Phase·범위·SSOT를 강제한다. TDD Command 호출 시 사용.
---

# Magic Square TDD — UnitConverter_26 ARRR

UnitConverter 세션 2 Test Loop를 **6 Command + SSOT**로 고정하는 Skill이다.  
각 Command는 **슬래시명만**으로 호출하며 추가 질문 없이 `.cursorrules`·`docs/PRD.md`·`README.md`를 따른다.

---

## ARRR ↔ Command 매핑

| ARRR | Phase | Command | 산출 |
|------|-------|---------|------|
| **A**lign | RED — Align | `/red-test-plan` | TC 매트릭스·Expected (코드 미수정) |
| **R**ed | RED | `/red-skeleton` | `tests/` 스켈레ton + 의도적 FAIL |
| **R**un (Green) | GREEN | `/green-minimal` | 프로덕션 최소 구현 → pytest PASS |
| **R**efactor | REFACTOR | `/golden-master` | CLI Golden Master (안전망) |
| **R**efactor | REFACTOR | `/refactor-smell` | 냄새 분석 (수정 없음) |
| **R**efactor | REFACTOR | `/refactor-safe` | smell 1건씩, green 유지 |

> 기존 `/tdd-red`는 `/red-skeleton`과 동등 RED 실행용으로 유지 가능. ARRR 실습 권장 순서는 **plan → skeleton**이다.

---

## Magic Square (3×3)

행 = TDD Phase, 열 = 활동 유형.

|  | Plan / Align | Execute | Guard |
|--|--------------|---------|-------|
| **RED** | `/red-test-plan` | `/red-skeleton` | Out of Scope 금지 (FR-03~05) |
| **GREEN** | 최소 diff 체크리스트 (green-minimal 내) | `/green-minimal` | README SSOT 3줄 |
| **REFACTOR** | `/refactor-smell` | `/refactor-safe` | `/golden-master` |

---

## SSOT (Single Source of Truth)

판정·Expected는 **항상** 아래 순서로 읽는다:

1. `.cursorrules` — 세션 2 범위, README 3줄, `test_converter()` API
2. `docs/PRD.md` — FR/TC ID, 수용 기준, Test Loop
3. `README.md` — 변환 예시·비율

### 고정 Expected (`meter:2.5`)

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

| TC | req_id | Expected |
|----|--------|----------|
| TC-01 | FR-02 | feet `8.2` |
| TC-02 | FR-02 | yard `2.7` |
| TC-03 | FR-01 | meter `2.5` |

---

## In Scope / Out of Scope

### In Scope (세션 2)

- FR-01, FR-02
- TC-01~03, README 3줄 pytest
- `test_converter() -> dict`
- `python UnitConverter.py` 실행

### Out of Scope (기록만 — 구현·pytest 제외)

- FR-03~05 (미지 단위, 음수, 형식 오류)
- NFR-01~02 (OCP/SRP 전체 분리)
- EXT-01~03 (설정, 동적 등록, `--format`)

**절대 금지:** assert 완화, skip/xfail, TC 삭제, Out of Scope TC로 세션 2 블로킹.

---

## 권장 실행 순서

```
/red-test-plan
  → /red-skeleton          (pytest FAIL = RED 완료)
  → /green-minimal         (pytest PASS = GREEN 완료)
  → /golden-master         (선택, REFACTOR 안전망)
  → /refactor-smell        (분석만)
  → /refactor-safe         (smell 1건, green 유지, 반복)
```

Phase 선언 — **모든 Command 답변 첫 줄**:

- Align: `[Phase: RED — Align]`
- Red: `[Phase: RED]`
- Green: `[Phase: GREEN]`
- Golden: `[Phase: GREEN — Golden Master]` 또는 `[Phase: REFACTOR — Golden Master]`
- Smell: `[Phase: REFACTOR — Smell Analysis]`
- Safe: `[Phase: REFACTOR]`

---

## test_converter() API

`tests/test_converter.py`에 제공:

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_cases": [
        {"req_id": "FR-02", "input": "meter:2.5", "reason": "기대값 불일치"}
    ]
}
```

| status | 해석 |
|--------|------|
| `fail` | RED 정상 |
| `pass` | GREEN/REFACTOR 전제 |
| `incomplete` | skeleton 미완 |

`reason` 예: `음수 거부` | `형식 오류` | `미지 단위` | `기대값 불일치` | `반올림/출력 형식 불일치`

---

## Command 파일 위치

| Command | 경로 |
|---------|------|
| red-test-plan | `.cursor/commands/red-test-plan.md` |
| red-skeleton | `.cursor/commands/red-skeleton.md` |
| green-minimal | `.cursor/commands/green-minimal.md` |
| golden-master | `.cursor/commands/golden-master.md` |
| refactor-smell | `.cursor/commands/refactor-smell.md` |
| refactor-safe | `.cursor/commands/refactor-safe.md` |
| (legacy RED) | `.cursor/commands/tdd-red.md` |

---

## 문서화 Skill

세션 Export·체크리스트는 **magic-square-docs** Skill과 `/export-session` Command를 사용한다.

- Skill: `.cursor/skills/magic-square-docs/SKILL.md`
- 템플릿: `.cursor/skills/magic-square-docs/templates/`

---

## 호출 규칙 (전 Command 공통)

- 슬래시명 **만** 입력 — 추가 입력·확인 **질문 금지**
- SSOT에서 기대값·범위 자동 추출
- 세션 2 범위 밖 기능 선제 구현 금지
- Git commit·브랜치는 사용자 명시 요청 시에만 (`.cursorrules`)
