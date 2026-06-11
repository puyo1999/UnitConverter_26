# golden-master — CLI 출력 Golden Master (REFACTOR 안전망)

GREEN 이후 현재 동작을 **Golden Master(특성화 테스트)** 로 고정한다. REFACTOR 중 회귀를 즉시 감지한다.

---

## 호출 규칙

`/golden-master`만 입력해도 즉시 수행한다. **추가 입력·확인 질문을 하지 않는다.**  
Golden 기준은 `.cursorrules`, `docs/PRD.md`, `README.md` SSOT에서 자동 추출한다.

---

## Phase 선언 (필수)

**모든 답변의 첫 줄**에 아래 중 하나를 선언한다:

```
[Phase: GREEN — Golden Master]
```

또는 REFACTOR 직전이면:

```
[Phase: REFACTOR — Golden Master]
```

프로덕션 **동작 변경** 리팩터링은 하지 않는다. Golden은 **현재 green 동작의 스냅샷**이다.

---

## 작업 범위

| 허용 | 금지 |
|------|------|
| `tests/`에 golden/characterization 테스트 추가 | 프로덕션 동작 의도적 변경 |
| SSOT README 3줄을 golden expected로 사용 | FR-03~05·EXT 시나리오 golden 추가 |
| `pytest tests/test_converter.py -v` 실행 | assert 완화로 golden diff 숨기기 |
| golden diff 발생 시 **코드 회귀** vs **의도 변경** 구분 보고 | tests expected를 잘못된 출력에 맞추기 |

전제: In Scope pytest(TC-01~03, README 3줄)가 **이미 green**이어야 한다. red 상태면 `/green-minimal`을 먼저 안내하고 golden 작성은 하지 않는다.

---

## 절차

Golden Master 단계는 아래 순서로만 진행한다.

1. **Green 확인** — `pytest tests/test_converter.py -v` — In Scope 전부 PASS.
2. **Golden 정의** — SSOT 입력 `meter:2.5`에 대한 CLI stdout 3줄을 golden expected로 고정한다.
3. **테스트 추가** — `tests/test_converter.py`(또는 `tests/test_golden_master.py`)에 characterization 테스트를 작성한다. 이름 예: `test_golden_master_meter_2_5_cli_output`.
4. **pytest 실행** — golden 테스트 PASS 확인 (현재 출력과 SSOT 일치).
5. **Golden 보고** — golden 파일·expected·다음 REFACTOR 단계를 보고한다.

---

## Golden Expected (SSOT — 변경 금지)

입력 `meter:2.5`, CLI stdout (줄 단위):

```python
GOLDEN_METER_2_5_LINES = [
    "2.5 meter = 2.5 meter",
    "2.5 meter = 8.2 feet",
    "2.5 meter = 2.7 yard",
]
```

### pytest 예시

```python
def test_golden_master_meter_2_5_cli_output(capsys):
    """REFACTOR 안전망 — GREEN 당시 CLI 출력 고정 (characterization)."""
    run_cli("meter:2.5")
    captured = capsys.readouterr().out.strip().splitlines()

    assert captured == GOLDEN_METER_2_5_LINES, (
        "Golden Master diff — REFACTOR 중 회귀 또는 출력 형식 변경"
    )
```

### 실행

```bash
pytest tests/test_converter.py -v -k golden
```

---

## Golden diff 해석

| diff 원인 | 조치 |
|-----------|------|
| REFACTOR 중 실수 | 프로덕션 코드 되돌리기 — golden expected **수정 금지** |
| 의도적 동작 변경 (후속 세션) | PRD·README SSOT 먼저 갱신 → golden expected 갱신 |
| 반올림/포맷 버그 수정 | SSOT와 일치하도록 **코드** 수정 — golden은 SSOT mirror |

---

## Golden 보고 템플릿

```
## Golden Master 보고
- 전제: In Scope pytest green
- Golden 입력: meter:2.5
- Golden expected: README 3줄 SSOT
- 추가 테스트: [함수명·파일]
- pytest: golden PASS
- 다음 단계: /refactor-smell — 코드 냄새 분석 (동작 유지)
```

---

## 절대 금지

- red 상태에서 golden expected를 “현재 깨진 출력”에 맞추기
- golden FAIL을 assert 완화·skip으로 숨기기
- FR-03~05·EXT 시나리오를 세션 2 golden에 포함
- Golden을 OCP 리팩터 **대체**로 사용 (golden은 안전망, 최종 아키텍처 테스트 아님)
- 사용자에게 golden 입력·expected 확인 질문

---

## 참조

- Characterization: 레거시/ green 동작 스냅샷 후 REFACTOR
- GREEN: `.cursor/commands/green-minimal.md`
- SSOT: `.cursorrules`, `docs/PRD.md`, `README.md`
