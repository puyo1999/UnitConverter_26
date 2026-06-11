# UnitConverter_26 — ARRR Test Loop Checklist ({NN})

| 항목 | 내용 |
|------|------|
| **프로젝트** | UnitConverter_26 |
| **세션** | 2 — ARRR Magic Square |
| **작성일** | {YYYY-MM-DD} |
| **관련 Report** | `Report/{NN}.REPORT.md` |

---

## A — Align (`/red-test-plan`)

- [ ] `.cursorrules`·`docs/PRD.md`·`README.md`에서 Expected 추출
- [ ] TC-01~03 ↔ FR-01/FR-02 매핑 표 작성
- [ ] README 3줄 SSOT 기록 (feet `8.2`, yard `2.7`, meter `2.5`)
- [ ] Out of Scope 명시 (FR-03~05, NFR, EXT)
- [ ] 코드·테스트 **미수정** 확인

---

## R — Red (`/red-skeleton`)

- [ ] `tests/test_converter.py` 스켈레ton 작성
- [ ] TC-01, TC-02, TC-03, README 3줄 CLI 테스트
- [ ] `test_converter() -> dict` 포함
- [ ] `pytest tests/test_converter.py -v` — 의도적 **FAIL**
- [ ] `failed_cases`에 `req_id`·`input`·`reason` 기록
- [ ] FR-03~05 TC **미포함**
- [ ] 프로덕션 코드 **미수정**

---

## R — Run / Green (`/green-minimal`)

- [ ] meter 허브 변환 (3.28084, 1.09361)
- [ ] `round(x, 1)` 반올림 — raw float 출력 없음
- [ ] CLI 형식 `{input} {unit} = {converted} {target}`
- [ ] README 3줄 출력 일치
- [ ] `pytest` In Scope **전부 PASS**
- [ ] `test_converter()` `status: "pass"`
- [ ] OCP Registry·`units.json`·`--format` **미추가**
- [ ] FR-03~05 검증 **미구현**

---

## R — Refactor

### Golden Master (`/golden-master`) — 선택

- [ ] GREEN 전제 확인
- [ ] `meter:2.5` CLI golden 테스트 추가
- [ ] golden expected = README SSOT 3줄
- [ ] golden pytest PASS

### Smell Analysis (`/refactor-smell`)

- [ ] pytest green 전제
- [ ] 코드·test smell 목록 (P0/P1)
- [ ] **코드 diff 없음**

### Safe Refactor (`/refactor-safe`)

- [ ] smell **1건**만 적용
- [ ] 매 수정 후 pytest green
- [ ] golden green 유지 (있는 경우)
- [ ] FAIL 시 revert
- [ ] 세션 2 최소 diff 유지

---

## SSOT 검증

| 입력 | Expected |
|------|----------|
| `meter:2.5` → feet | `8.2` |
| `meter:2.5` → yard | `2.7` |
| `meter:2.5` → meter | `2.5` |
| CLI 3줄 | README SSOT 전문 |

---

## 절대 금지 (전 Phase)

- [ ] assert 완화·skip/xfail·TC 삭제 없음
- [ ] Out of Scope로 세션 2 블로킹 없음
- [ ] 슬래시 Command 추가 질문 없이 수행

---

## 세션 완료 조건

- [ ] In Scope pytest **전부 green**
- [ ] README 예시 = 코드 = 테스트 일치
- [ ] Report + Transcript Export (`/export-session` 또는 magic-square-docs)
- [ ] 후속 세션(FR-03~05, NFR, EXT)은 **기록만**

---

*본 문서는 Report/{NN}.CHECKLIST.md — UnitConverter_26 ARRR Checklist입니다.*
