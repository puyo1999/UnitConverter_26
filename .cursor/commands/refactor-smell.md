# refactor-smell — 코드·테스트 냄새 분석 (REFACTOR 준비)

GREEN(+ Golden Master) 상태에서 **동작을 바꾸지 않고** 코드·테스트 냄새만 식별한다. 수정은 `/refactor-safe`에서 수행한다.

---

## 호출 규칙

`/refactor-smell`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
분석 범위·NFR 목표는 `.cursorrules`, `docs/PRD.md`에서 자동 추출한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래를 선언한다:

```
[Phase: REFACTOR — Smell Analysis]
```

이 Command에서는 **프로덕션·테스트 코드를 수정하지 않는다.** 분석 보고만 한다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| `UnitConverter.py`, `app/`, `domain/`, `tests/` **읽기** | 코드 수정 (리팩터 적용) |
| 냄새 목록·우선순위·NFR 매핑 보고 | FR-03~05·EXT 기능 추가 |
| test smell (중복 assert, 거대 테스트 등) 식별 | pytest expected 변경 |
| | assert 완화·skip/xfail 제안 |

전제: In Scope pytest **green**. red면 `/green-minimal` 안내 후 분석 중단.

세션 2: NFR-01(OCP)·NFR-02(SRP)는 **후속 세션 목표**로 smell에 **기록만** 하고, 세션 2에서 강제 구현하지 않는다.

---

## 절차

Smell Analysis 단계는 아래 순서로만 진행한다.

1. **Green 확인** — `pytest tests/test_converter.py -v` (내부 확인, red면 중단 보고).
2. **코드 스캔** — `UnitConverter.py`, `app/`, `domain/`, `cli.py`에서 아래 냄새 후보를 찾는다.
3. **테스트 스캔** — `tests/test_converter.py`에서 test smell을 찾는다.
4. **우선순위** — 세션 2 범위 내 **안전·가치** 기준으로 P0/P1/P2 분류한다.
5. **Smell 보고** — 템플릿으로 채팅에 보고한다. **코드 diff 없음.**

---

## UnitConverter 냄새 체크리스트

### 코드 smell (프로덕션)

| smell | 징후 | NFR 연결 | 세션 2 |
|-------|------|----------|--------|
| Long function | `main()`·변환+출력 한 함수 | SRP | P1 기록 |
| Duplicated conversion | feet/yard 계산 copy-paste | DRY | P0 후보 |
| Magic numbers | `3.28084` 하드코딩 산재 | OCP/EXT-01 | P1 기록 |
| God file | `UnitConverter.py`에 전부 | SRP | P1 기록 |
| Raw float 출력 | `str(float)` 직접 출력 | README SSOT | P0 (green 전) |
| if-elif 단위 체인 | 단위 추가 시 분기 증가 | OCP | 후속 세션 |
| 파싱+변환 혼재 | parse와 convert 한 모듈 | SRP | 후속 세션 |

### test smell

| smell | 징후 | 권장 (refactor-safe) |
|-------|------|----------------------|
| Duplicate arrange | TC-01~03 동일 input_str | fixture `meter_2_5` |
| Assertion roulette | 한 테스트에 다중 unrelated assert | 테스트 분리 |
| Mystery guest | `convert_length` 출처 불명 | import 명시·docstring |
| Golden 중복 | README 3줄 assert + golden 동일 | 공유 상수 `EXPECTED_README_LINES` |

---

## Smell 보고 템플릿

```
## REFACTOR Smell 보고
- 전제: pytest green (N passed)
- P0 (세션 2 안전 리팩터 후보): [목록]
- P1 (후속 세션 NFR): [OCP/SRP 항목 — 기록만]
- Test smell: [목록]
- 수정 파일: 없음 (분석만)
- 다음 단계: /refactor-safe — P0 항목 1건씩, pytest green 유지
```

각 smell 항목 형식:

```
| # | 위치 | smell | 제안 리팩터 | NFR |
|---|------|-------|-------------|-----|
| 1 | cli.py:42 | Duplicated conversion | extract convert_to_feet | — |
```

---

## 절대 금지 (Smell Analysis)

- 분석 단계에서 코드 수정
- FR-03~05·EXT를 “리팩터” 명목으로 선제 구현
- green 깨진 상태에서 smell 작업 계속
- 사용자에게 smell 우선순위 확인 질문
- OCP 전체 아키텍처를 세션 2에서 한 번에 제안·구현

---

## 참조

- NFR: `docs/PRD.md` §6 — Parser / Registry / Converter / Printer (후속)
- 적용: `.cursor/commands/refactor-safe.md`
- Golden: `.cursor/commands/golden-master.md`
- SSOT: `.cursorrules`
