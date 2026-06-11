# Transcript — {세션_주제}

**프로젝트:** UnitConverter_26  
**세션 ID:** `{session_id_또는_생략}`  
**주제:** {세션_주제}  
**Export 일시:** {YYYY-MM-DD}

_Exported on {YYYY-MM-DD} from Cursor_

---

## Turn 1 — 사용자

```
{사용자_메시지_전문}
```

## Turn 1 — Cursor

**Phase:** {Phase_선언}

**행동:**
- {수행_작업_불릿}

**결과 요약:**
- {pytest_결과_또는_산출물}
- {test_converter_status}
- {수정_파일}

---

## Turn 2 — 사용자

```
{사용자_메시지_전문}
```

## Turn 2 — Cursor

**Phase:** {Phase_선언}

**행동:**
- ...

**결과 요약:**
- ...

---

## 핵심 Command 패턴

| Command | Phase | 트리거 예 |
|---------|-------|-----------|
| `/red-test-plan` | Align | TC 매트릭스만, 코드 미수정 |
| `/red-skeleton` | RED | tests/ only, pytest FAIL |
| `/green-minimal` | GREEN | 최소 프로덕션, pytest PASS |
| `/golden-master` | Golden | CLI 3줄 스냅샷 |
| `/refactor-smell` | REFACTOR | 분석만 |
| `/refactor-safe` | REFACTOR | smell 1건, green 유지 |

---

## 생성·수정 파일

| 파일 | 작업 |
|------|------|
| `{경로}` | {생성/수정/미수정} |

---

## SSOT 참조

- `.cursorrules`, `docs/PRD.md`, `README.md`
- In Scope: FR-01, FR-02, TC-01~03, README 3줄

*본 문서는 Prompting/{NN}.Export-Transcript.md — UnitConverter_26 ARRR 세션 Transcript입니다.*
