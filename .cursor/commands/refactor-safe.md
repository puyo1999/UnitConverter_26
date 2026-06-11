# refactor-safe — 동작 유지 리팩터 (REFACTOR 실행)

`/refactor-smell`에서 식별한 **P0 smell 1건**만 적용한다. 매 변경 후 pytest·golden이 **green**인지 확인한다.

---

## 호출 규칙

`/refactor-safe`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
리팩터 대상·범위는 `.cursorrules`, `docs/PRD.md`, smell 분석 결과(없으면 코드 스캔)에서 자동 결정한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래를 선언한다:

```
[Phase: REFACTOR]
```

RED·GREEN(기능 추가)으로 넘어가지 않는다. 테스트가 red면 **즉시 revert**하고 REFACTOR를 중단한다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| 구조 개선 (extract function, rename, 상수 추출) | 동작·출력·반올림 변경 |
| test fixture·공유 상수로 test smell 제거 | `tests/` expected·SSOT 값 변경 |
| **한 번에 smell 1건**만 수정 | OCP Registry 전체 도입 (세션 2) |
| 매 수정 후 `pytest tests/test_converter.py -v` | FR-03~05·EXT 기능 추가 |
| golden master 테스트 green 유지 | assert 완화, skip/xfail |

전제: In Scope + golden pytest **전부 green** 시작.

세션 2: **최소 diff** — green 달성에 불필요한 클래스·설정 파일 추가 금지 (`.cursorrules` NFR-S2-2).

---

## 절차

Safe Refactor 단계는 아래 순서로만 진행한다.

1. **Green 확인** — `pytest tests/test_converter.py -v` — 시작 전 전부 PASS.
2. **Smell 1건 선택** — smell 보고 없으면 내부 스캔으로 P0 1건 선택 (예: 중복 변환식, magic number 상수화, test fixture).
3. **단일 리팩터 적용** — extract / rename / constant extract / fixture 중 **하나**.
4. **pytest 재실행** — FAIL 시 **즉시 revert** — 동작 변경으로 간주.
5. **REFACTOR 보고** — 적용 smell, 수정 파일, pytest 결과, 남은 smell을 보고한다.

---

## 세션 2 허용 리팩터 예시

| 리팩터 | Before | After | 금지 |
|--------|--------|-------|------|
| Extract constant | `3.28084` 인라인 | `METER_TO_FEET = 3.28084` | Registry 클래스 |
| Extract function | inline feet 계산 | `def to_feet(meters): ...` | 새 패키지 레이어 |
| Test fixture | `input_str = "meter:2.5"` ×3 | `@pytest.fixture def meter_2_5(): ...` | expected 값 변경 |
| Shared golden constant | 3줄 list 중복 | `EXPECTED_README_LINES` | README SSOT 값 변경 |

---

## 세션 2 금지 리팩터 (후속 세션)

- `UnitRegistry` + OCP 등록 체계 (NFR-01)
- Parser / Converter / Printer 파일 분리 (NFR-02) — **세션 2 green 직후 일괄 적용 금지**
- `units.json`, `--format`, cubit 동적 등록 (EXT)

---

## REFACTOR 보고 템플릿

```
## REFACTOR 보고
- 적용 smell: [1건 설명]
- 수정 파일: [목록]
- pytest: N passed (In Scope + golden)
- test_converter(): status pass
- revert 여부: 없음 / [FAIL로 revert함]
- 남은 P0: [목록 또는 없음]
- 다음 단계: P0 남음 → /refactor-safe 반복 | 완료 → 세션 2 Test Loop 종료
```

---

## 절대 금지 (REFACTOR)

- pytest red 상태에서 “조금 더” 리팩터
- 한 턴에 smell 여러 건 동시 적용
- 출력 형식·반올림·변환 결과 변경
- 테스트 expected를 새 동작에 맞게 수정
- OCP/SRP 전체 아키텍처를 REFACTOR 명목으로 세션 2에 도입
- 사용자에게 리팩터 항목 선택 질문

---

## 참조

- Smell: `.cursor/commands/refactor-smell.md`
- Golden: `.cursor/commands/golden-master.md`
- SSOT: `.cursorrules`, `docs/PRD.md`
- Test Loop 종료: In Scope pytest 전부 green + 최소 diff 유지
