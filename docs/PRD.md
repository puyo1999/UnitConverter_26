# PRD — UnitConverter (세션 2 범위)

**버전:** 0.1 (Mom Test 기반)  
**상태:** Draft  
**기반 문서:** `Report/02.UnitConverter_ProblemDefinition_Report.md`  
**원본 실습 README:** `README.md` (전체 실습 목표; 본 PRD는 **세션 2 범위**만 정의)

---

## 1. 배경

`UnitConverter.py`는 길이 단위(`meter`, `feet`, `yard`)를 `단위:값` 형식으로 입력받아 변환 결과를 CLI에 출력하는 프로그램이다.

Mom Test 인터뷰 결과, 개발자의 실제 Pain Point는 “확장 가능한 아키텍처”가 아니라 **README 예시와 실행 결과의 불일치**, **문서·코드·테스트 간 동기화 실패**, **TC 작성 전 판정 기준 부재**였다.

본 PRD는 README의 장기 목표(OCP, 설정 외부화 등)와 구분하여, **세션 2에서 달성할 최소 범위**만 정의한다.

---

## 2. 문제 정의

### 진짜 문제 (한 문장)

터미널에서 **당장 돌아가는 길이 변환 결과**를 README·계산기 기준으로 **맞는지 판단하기 어렵고**, 문서·코드·설정·테스트가 **서로 어긋난 뒤에야** 고치느라 시간과 스트레스가 더 든다.

### 주제 (한 문장)

**README 예시와 같은 변환 결과인지 터미널에서 바로 판정할 수 있게 하고, 테스트·문서·코드가 어긋나기 전에 “맞음/틀림”을 고정한다.**

---

## 3. R-G-I-O

| 항목 | 정의 |
|------|------|
| **Role** | `UnitConverter.py`를 실행해 README와 결과를 대조하는 주니어~미들 Python 개발자 |
| **Goal** | README 예시와 동일한 판정 기준을 세우고, TC 작성 전에 통과/실패를 고정 |
| **Input** | `단위:값` 문자열 (예: `meter:2.5`), 변환 비율 상수 |
| **Output** | README 형식의 반올림 CLI 출력, README 기준 pytest 결과 |

---

## 4. 범위

### In Scope (세션 2)

- 길이 단위 3종: `meter`, `feet`, `yard`
- 입력 형식: `단위:값` (예: `meter:2.5`)
- meter 기준 허브 변환
- CLI 출력: 입력 단위 기준으로 **모든 지원 단위**로 변환한 결과 3줄
- 출력 **소수 1자리 반올림** (README 예시와 동일)
- README 예시 기준 **자동화 테스트** (pytest)
- AI 가드 산출물: **Rule**, **Command**, **(선택) Skill**, **Test Loop** 정의

### Out of Scope (세션 2 — 명시적 제외)

세션 2는 아래 요구사항 중 **FR-01, FR-02**(및 README 반올림 출력)만 구현·검증 대상으로 한다. 나머지는 요구사항으로 정의하되 후속 세션에서 다룬다.

| ID | 비고 |
|----|------|
| FR-03, FR-04, FR-05 | 입력 검증 — 후속 세션 |
| NFR-01, NFR-02 | OCP/SRP 아키텍처 — 후속 세션 |
| EXT-01 ~ EXT-03 | 확장 기능 — 후속 세션 (P1) |
| — | PRD↔TC 추적 매트릭스 (Test Loop green 이후) |

---

## 5. 기능 요구사항 (FR)

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| FR-01 | `meter:2.5` 파싱 | 유효 문자열 | `value=2.5`, `unit=meter` | P0 |
| FR-02 | 전 단위 출력 | `meter:2.5` | `feet≈8.2021`, `yard≈2.7340` (CLI는 소수 1자리 반올림: `8.2`, `2.7`) | P0 |
| FR-03 | 미지 단위 | `cubit:1` (미등록) | 명확한 오류 | P0 |
| FR-04 | 음수 | `meter:-1` | 거부 / 예외 | P0 |
| FR-05 | 잘못된 형식 | `meter` / `abc` | 형식 오류 | P0 |

### FR 상세 (세션 2 구현 기준)

**FR-01 · 입력 파싱**

| ID | 요구사항 | 우선순위 |
|----|----------|----------|
| FR-01.1 | 사용자는 `단위:값` 형식으로 입력한다 (예: `meter:2.5`) | Must |
| FR-01.2 | 파싱 결과로 숫자 `value`와 문자열 `unit`을 분리한다 | Must |

**FR-02 · 변환 및 출력**

| ID | 요구사항 | 우선순위 |
|----|----------|----------|
| FR-02.1 | `1 meter = 3.28084 feet` | Must |
| FR-02.2 | `1 meter = 1.09361 yard` | Must |
| FR-02.3 | feet/yard 입력 시 meter 허브를 거쳐 다른 단위로 변환한다 | Must |
| FR-02.4 | 입력 단위 기준으로 **모든 지원 단위**로 변환 결과를 출력한다 | Must |
| FR-02.5 | 출력 형식: `{value} {unit} = {converted} {target_unit}` | Must |
| FR-02.6 | 변환 결과는 **소수점 1자리 반올림**하여 표시한다 | Must |

**README 예시 (Single Source of Truth):**

```
입력: meter:2.5

출력:
2.5 meter = 2.5 meter
2.5 meter = 8.2 feet
2.5 meter = 2.7 yard
```

> meter 행은 입력값 그대로 표시한다. feet/yard는 반올림 1자리. FR-02 Then의 `8.2021`/`2.7340`은 반올림 전 계산값이다.

**FR-03 ~ FR-05 · 입력 검증 (후속 세션)**

| ID | 요구사항 | 우선순위 |
|----|----------|----------|
| FR-03.1 | 지원하지 않는 단위면 명확한 오류 메시지를 출력하고 종료한다 | Must |
| FR-04.1 | 음수 값이면 거부하거나 예외를 발생시킨다 | Must |
| FR-05.1 | 콜론(`:`)이 없거나 값이 숫자가 아니면 형식 오류를 출력하고 종료한다 | Must |

### FR-TEST · 테스트 (세션 2)

| ID | 요구사항 | 우선순위 |
|----|----------|----------|
| FR-T.1 | README 예시를 expected value로 하는 pytest를 작성한다 | Must |
| FR-T.2 | 테스트 실패 시 원인이 “반올림/출력 형식” vs “변환 로직” 중 어디인지 구분 가능해야 한다 | Should |
| FR-T.3 | EXT 및 미구현 FR(03~05)은 이번 테스트 범위에 포함하지 않는다 | Must |

---

## 6. 비기능 요구사항 (NFR)

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| NFR-01 | OCP (Open-Closed Principle) | `inch` 추가 | 기존 변환기 코드 비수정 | P0 |
| NFR-02 | SRP (Single Responsibility Principle) | — | Parser / Registry / Converter / Printer 분리 | P0 |

### NFR 상세 (세션 2 운영 기준)

| ID | 요구사항 | 세션 |
|----|----------|------|
| NFR-S2-1 | `python UnitConverter.py` 한 명령으로 터미널에서 즉시 실행 가능 | 2 |
| NFR-S2-2 | 세션 2 코드 변경은 **최소 diff** 원칙 (불필요한 클래스·설정 파일 추가 금지) | 2 |
| NFR-S2-3 | README 예시가 코드·테스트·AI Rule의 **단일 기준** | 2 |

> NFR-01, NFR-02는 후속 세션에서 OCP/SRP 리팩터링 시 검증한다.

---

## 7. 확장 요구사항 (EXT)

| ID | 요구사항 | Given | Then | P |
|----|----------|-------|------|---|
| EXT-01 | 설정 파일 | `units.json` | 비율 로드 | P1 |
| EXT-02 | 동적 등록 | `1 cubit = 0.4572 m` | 즉시 변환 가능 | P1 |
| EXT-03 | 출력 포맷 | `--format` | json / csv / table 포맷별 검증 | P1 |

---

## 8. 수용 기준 (Acceptance Criteria)

### AC-1 — FR-01, FR-02 (README 예시 일치)

- **Given** 입력 `meter:2.5` (FR-01)
- **When** 프로그램 실행
- **Then** `value=2.5`, `unit=meter` 파싱 및 `feet≈8.2021`, `yard≈2.7340` 변환
- **And** CLI 출력에 `2.5 meter = 8.2 feet`, `2.5 meter = 2.7 yard` 포함 (반올림 1자리)
- **And** raw float (`8.202099...`) 형태 출력 없음

### AC-2 — 최소 구현 유지 (증거 2 연결)

- **Given** 세션 2 구현
- **When** README 예시 pytest 실행
- **Then** green 달성에 필요한 변경만 존재 (OCP 클래스·설정 파일 추가 없이 가능)

### AC-3 — Test Loop 명확성

- **Given** README 기준 pytest (FR-T.1)
- **When** `pytest` 실행
- **Then** pass/fail이 명확하고, FR-03~05·EXT 항목 실패로 세션 2가 블로킹되지 않음 (FR-T.3)

### AC-4 — Test Loop 종료

- README 연동 최소 케이스 pytest **전부 green**
- Rule/Command에 Out of Scope 금지 규칙 반영

---

## 9. Test Loop

```
1. README 예시에서 expected 값 추출
2. pytest 작성 (round 1자리)
3. FAIL → 출력/반올림만 수정 (최소 diff)
4. PASS → 세션 2 완료
```

### 최소 테스트 매트릭스

| 테스트 ID | 입력 | 검증 대상 | Expected (README) |
|-----------|------|-----------|-------------------|
| TC-01 | `meter:2.5` | feet 변환 | `8.2` |
| TC-02 | `meter:2.5` | yard 변환 | `2.7` |
| TC-03 | `meter:2.5` | meter (동일 단위) | `2.5` |

---

## 10. AI 가드 (세션 2 산출물)

| 계층 | 산출물 | 목적 |
|------|--------|------|
| Rule | `.cursor/rules/readme-first-unit-converter.mdc` | README 우선, 확장 제안 금지 |
| Command | `/verify-readme` | 예시 추출 → 실행 비교 → pytest 보고 |
| Skill (선택) | `verify-unit-converter-readme/SKILL.md` | 검증 절차 반복 가능화 |
| Test Loop | pytest + 수정 루프 | pass/fail 고정 |

---

## 11. 후속 세션 (본 PRD 범위 외)

Test Loop green 이후 별도 PRD 버전으로 다룬다. 요구사항 ID 기준:

| 구분 | ID | 내용 |
|------|-----|------|
| FR | FR-03 ~ FR-05 | 미지 단위·음수·형식 오류 검증 |
| NFR | NFR-01, NFR-02 | OCP/SRP — Parser·Registry·Converter·Printer 분리 |
| EXT | EXT-01 | `units.json` 등 설정 파일에서 비율 로드 |
| EXT | EXT-02 | `1 cubit = 0.4572 m` 등 동적 단위 등록 |
| EXT | EXT-03 | `--format` json / csv / table 출력 |
| — | — | PRD↔TC 추적 가능성 |

---

## 12. 참고

- Mom Test 인터뷰: `Report/01. MomTest 인터뷰 보고서.md`
- 문제 정의: `Report/02.UnitConverter_ProblemDefinition_Report.md`
- 현재 구현: `UnitConverter.py`
- 실습 전체 개요: `README.md`
