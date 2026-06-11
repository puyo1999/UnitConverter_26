# green-minimal — 프로덕션 최소 구현 (GREEN)

RED skeleton pytest가 **전부 PASS** 되도록, 세션 2 In Scope(FR-01, FR-02, README 3줄)만 **최소 diff**로 구현한다.

---

## 호출 규칙

`/green-minimal`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
판정 기준·범위는 `.cursorrules`, `docs/PRD.md`, `README.md`에서 자동 추출한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래를 선언한다:

```
[Phase: GREEN]
```

REFACTOR·OCP 선제 리팩터링으로 넘어가지 않는다. 테스트가 green이 아니면 GREEN을 계속한다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| 프로덕션 코드 최소 수정 (`UnitConverter.py`, `app/`, `domain/`, `cli.py` 등) | `tests/` assert·expected 변경 |
| `round(x, 1)` 반올림·README 3줄 출력 형식 수정 | OCP Registry·Parser 분리 등 NFR 선제 구현 |
| meter 허브 변환 (3.28084, 1.09361) | `units.json`, `--format`, 동적 등록 (EXT) |
| `pytest tests/test_converter.py -v` 실행 | FR-03~05 입력 검증 구현 |
| | assert 완화, skip/xfail로 통과 우회 |

세션 2 In Scope: **FR-01, FR-02**, README 예시 3줄.  
Out of Scope: FR-03~05, NFR-01~02, EXT — **구현하지 않는다**.

---

## 절차

GREEN 단계는 아래 순서로만 진행한다.

1. **RED 상태 확인** — `pytest tests/test_converter.py -v`로 현재 FAIL 목록을 파악한다. 이미 전부 PASS면 GREEN 완료로 보고하고 종료한다.
2. **최소 구현** — FAIL 원인별로 **가장 작은** 수정만 적용한다:
   - 파싱: `단위:값` → `value`, `unit` (FR-01)
   - 변환: meter 허브, feet/yard 비율 (FR-02)
   - 출력: `{input} {unit} = {converted} {target}`, `round(x, 1)` (FR-02.5~6)
3. **pytest 재실행** — In Scope TC **전부 PASS**까지 반복한다.
4. **GREEN 보고** — `test_converter()` `status: "pass"`, pytest 결과, 수정 파일 목록을 보고한다.

우선순위: **출력/반올림** → **변환 로직** → **파싱**. 한 번에 하나의 FAIL 군만 수정한다.

---

## 최소 구현 체크리스트

| 항목 | Must | 금지 |
|------|------|------|
| 입력 파싱 `meter:2.5` | value=2.5, unit=meter | FR-03~05 검증 로직 |
| feet | `round(meter * 3.28084, 1)` → `8.2` | feet↔yard 직접 비율 |
| yard | `round(meter * 1.09361, 1)` → `2.7` | raw float stdout |
| CLI 3줄 | README SSOT 순서·형식 | 3줄 초과·미만 출력 |
| 실행 | `python UnitConverter.py` 동작 | 불필요한 새 패키지·설정 파일 |

---

## SSOT 기대 출력 (PASS 조건)

입력 `meter:2.5`:

```
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

---

## GREEN 보고 템플릿

```
## GREEN 보고
- pytest: N passed, 0 failed (In Scope 전부)
- test_converter(): { "status": "pass", "failed_cases": [] }
- 수정 파일: [프로덕션 파일 목록]
- diff 원칙: README 예시 green에 필요한 최소 변경만
- 다음 단계: /golden-master — REFACTOR 전 출력 고정 (선택) → /refactor-smell
```

---

## 절대 금지 (GREEN)

- 테스트 expected·assert 수정으로 PASS 만들기
- OCP/SRP 클래스 분리·`units.json`·`--format` 선제 추가
- FR-03~05 예외 처리 구현
- “미래를 위해” 추상화·인터페이스 추가
- 사용자에게 구현 방식 확인 질문

---

## 참조

- RED: `.cursor/commands/red-skeleton.md`
- SSOT: `.cursorrules`, `docs/PRD.md`, `README.md`
- Test Loop: PRD §9 — FAIL → 출력/반올림만 최소 수정 → PASS
