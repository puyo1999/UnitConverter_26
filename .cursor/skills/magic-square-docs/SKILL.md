---
name: magic-square-docs
description: >-
  UnitConverter_26 ARRR 실습 세션 문서화. Report·Transcript·Checklist를 export-session 규칙과
  magic-square 템플릿으로 생성한다. /export-session 또는 세션 회고 Export 시 사용.
---

# Magic Square Docs — 세션 문서화

ARRR TDD 실습 세션의 **Report · Transcript · Checklist**를 일관된 형식으로 생성한다.  
`/export-session` Command와 함께 사용하며, 번호 규칙·톤은 `export-session.md`를 따른다.

---

## 언제 사용하는가

- ARRR Command 한 사이클(Align → Red → Green → Refactor) 종료 후
- 사용자가 Report/Prompting Export 요청 시
- `/export-session` 호출 시 — 본 Skill의 템플릿으로 내용을 채운다

---

## 번호 규칙 (export-session SSOT)

1. `Report/`와 `Prompting/`의 기존 `NN.*` 파일 확인
2. 가장 큰 번호 + 1 (2자리: `01`, `02`, …)
3. 기존 파일 **덮어쓰기 금지**

---

## 생성 파일 (세트)

| 파일 | 설명 |
|------|------|
| `Report/NN.REPORT.md` | 세션 요약 (템플릿: `templates/REPORT.template.md`) |
| `Prompting/NN.Export-Transcript.md` | 대화 전문 (템플릿: `templates/TRANSCRIPT.template.md`) |
| `Report/NN.CHECKLIST.md` | ARRR·Test Loop 체크리스트 (템플릿: `templates/CHECKLIST.template.md`) |

> `/export-session`은 Report + Transcript 2종 필수. Checklist는 ARRR 실습 회고용 **추가** 산출물이다.

---

## 절차

1. `Report/`, `Prompting/`에서 다음 `NN` 결정
2. 대화·Command 실행 결과·pytest 상태(언급된 경우) 수집
3. 템플릿 placeholder를 치환해 **3파일 직접 생성**
4. 생성 경로·번호·한 줄 요약 보고

---

## ARRR 메타 (Report·Checklist 공통)

| 항목 | 값 예 |
|------|-------|
| 프로젝트 | UnitConverter_26 |
| 세션 | 2 — ARRR Test Loop |
| In Scope | FR-01, FR-02, TC-01~03, README 3줄 |
| Out of Scope | FR-03~05, NFR, EXT |
| SSOT | `.cursorrules`, `docs/PRD.md`, `README.md` |

---

## Command ↔ Phase 기록

Export 시 사용한 Command를 표로 남긴다:

| Command | Phase | 결과 키워드 |
|---------|-------|-------------|
| `/red-test-plan` | Align | TC 매트릭스 확정 |
| `/red-skeleton` | RED | pytest FAIL |
| `/green-minimal` | GREEN | pytest PASS |
| `/golden-master` | Golden | CLI 스냅샷 |
| `/refactor-smell` | REFACTOR | smell 목록 |
| `/refactor-safe` | REFACTOR | green 유지 diff |

---

## test_converter() 기록 형식

Report·Checklist에 pytest 집계가 있으면:

```python
{"status": "fail"|"pass"|"incomplete", "failed_cases": [...]}
```

RED: `fail` 정상 · GREEN/REFACTOR: `pass` · 미구현: `incomplete`

---

## 금지

- 번호 없이 `REPORT.md` 단독 저장
- Report만 만들고 Transcript 생략 (또는 그 반대)
- 기존 `01~NN` 파일 덮어쓰기
- Out of Scope(FR-03~05)를 세션 2 완료 조건으로 기록

---

## 템플릿 경로

| 용도 | 파일 |
|------|------|
| Report | `.cursor/skills/magic-square-docs/templates/REPORT.template.md` |
| Transcript | `.cursor/skills/magic-square-docs/templates/TRANSCRIPT.template.md` |
| Checklist | `.cursor/skills/magic-square-docs/templates/CHECKLIST.template.md` |

---

## 관련 Command·Skill

- Export: `.cursor/commands/export-session.md`
- TDD: `.cursor/skills/magic-square-tdd/SKILL.md`
- SSOT: `.cursorrules`, `docs/PRD.md`
