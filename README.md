
## Unit Converter (Python)
![unit-converter](./unit-converter.jpg)
### Overview
- 사용자가 입력한 길이(`단위:값`)를 기반으로, 해당 값을 다른 모든 단위로 변환해 출력하는 프로그램.
- 새로운 단위를 추가할 때 기존 코드의 변경이 최소화되도록 설계한다.
- 각 단위 변환 로직은 테스트 코드로 검증한다.

### 가상환경 설정 및 실행
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
venv\Scripts\activate

# 가상환경 활성화 (macOS/Linux)
source venv/bin/activate

# 개발 의존성 (pytest)
pip install -e ".[dev]"

# 실행
python UnitConverter.py

# 가상환경 비활성화
deactivate
```

### 기본 요구사항
1. 사용자 입력 예시:
   ```
   meter:2.5
   ```
   → 출력 (SSOT — 소수 1자리 반올림):
   ```
   2.5 meter = 2.5 meter
   2.5 meter = 8.2 feet
   2.5 meter = 2.7 yard
   ```

2. 현재 지원 단위:
   - meter
   - feet
   - yard

3. 새로운 단위가 추가될 때도 기존 코드의 변경이 최소화되도록 할 것.

4. 각 단위 간 변환이 정확히 계산되도록 테스트 코드를 작성할 것.

### 비즈니스 로직
- `1 meter = 3.28084 feet`
- `1 meter = 1.09361 yard`
- feet/yard 간의 비율은 meter 기반으로 계산 (직접 비율 하드코딩 금지).

### 품질 요구사항
- OCP를 만족하는 설계
- SRP를 만족하는 클래스 구성
- 입력 값 검증 (음수, 잘못된 형식, 없는 단위)

### 추가 요구사항
- **설정 외부화**
   - 변환 비율을 외부 설정 파일(JSON/YAML)에서 로드
- **동적으로 단위와 비율을 등록할 수 있도록 한다**
   - 사용자 입력으로 `1 cubit = 0.4572 meter`를 등록하고 사용 가능
- **출력 포맷 선택 기능** 
   - JSON / CSV / 표 형태 출력

---

## 현재 진행 상황 (TDD · ARRR)

**단계:** RED (의도적 실패) — `/green-minimal` 대기  
**세션 2 In Scope:** FR-01, FR-02, README 예시 3줄 (TC-01~03)  
**세션 2 Out of Scope:** FR-03~05, NFR-01~02, EXT-01~03

| ARRR | Command | 상태 |
|------|---------|------|
| Align | `/red-test-plan` | 완료 — Entity·Boundary TC 매트릭스 확정 |
| Red | `/red-skeleton` | 완료 — tests/ 스켈레톤 + 의도적 FAIL |
| Run | `/green-minimal` | 미수행 |
| Refactor | `/golden-master` 등 | 미수행 |

상세 보고: `docs/PRD.md`, `Report/05.REPORT.md`

### 프로젝트 구조

```
UnitConverter_26/
├── UnitConverter.py      # CLI 진입점
├── app/                  # Parser 등 애플리케이션 계층
├── cli/                  # CLI 출력
├── domain/               # LengthUnit, UnitRegistry, Converter
├── tests/
│   ├── test_converter.py # 세션 2 통합 TC (AC-1~4, TC-01~03, CLI 3줄)
│   ├── test_cli.py
│   ├── entity/           # Entity Logic Track (B)
│   └── boundary/         # Boundary UI Track (A)
├── docs/PRD.md
└── README.md             # 본 문서 (SSOT 출력 예시)
```

### 테스트 실행

```bash
# 세션 2 통합 TC (현재 RED — 9건 FAIL 예상)
python -m pytest tests/test_converter.py -v

# Entity Logic Track (RED 스켈레톤 — 3건 FAIL)
python -m pytest tests/entity/ -v

# Boundary UI Track (RED 스켈레톤 — 4건 FAIL)
python -m pytest tests/boundary/ -v

# 전체 tests
python -m pytest tests/ -v
```

### 테스트 구조

#### 통합 — `tests/test_converter.py` (세션 2 SSOT)

| 구분 | 테스트 | req_id | 검증 |
|------|--------|--------|------|
| 파싱 | `test_parse_meter_input` | FR-01 | `meter:2.5` → unit, value |
| raw 변환 | `test_meter_to_feet_raw_conversion` | FR-02 | feet ≈ 8.2021 |
| raw 변환 | `test_meter_to_yard_raw_conversion` | FR-02 | yard ≈ 2.7340 |
| TC-01 | `test_meter_to_feet_rounded_one_decimal` | FR-02 | feet `8.2` |
| TC-02 | `test_meter_to_yard_rounded_one_decimal` | FR-02 | yard `2.7` |
| TC-03 | `test_meter_to_meter_identity` | FR-01 | meter `2.5` |
| CLI | `test_readme_example_three_lines` | FR-02 | README 3줄 전문 |
| CLI | `test_cli_no_raw_float_output` | FR-02 | raw float 출력 금지 |
| 집계 | `test_converter()` | — | `status` / `failed_cases` API |

#### Entity Logic Track — `tests/entity/`

| Test ID | 파일 | Given | When | Then (GREEN 기대) |
|---------|------|-------|------|-------------------|
| D-CNV-01 | `test_d_cnv_01.py` | `feet:1` | `convert_to_meter` | 0.3048 m |
| D-CNV-02 | `test_d_cnv_02.py` | `meter:2.5` | `convert_all` | 8.20210 ft (5자리) |
| D-CNV-03 | `test_d_cnv_03.py` | `feet:1` | `convert_all` | yard, meter 허브 경유 일치 |

RED 단계: 각 TC는 `pytest.fail("RED: … — 구현 없음, 의도적 실패")`로 종료.

#### Boundary UI Track — `tests/boundary/`

| Test ID | 파일 | Given | When | Then (GREEN 기대) |
|---------|------|-------|------|-------------------|
| U-IN-01 | `test_u_in_01.py` | `""` (빈 입력) | `check_input` | 형식 오류 메시지 |
| U-IN-02 | `test_u_in_02.py` | `"meter"` | `check_input` | 형식 오류 |
| U-IN-03 | `test_u_in_03.py` | `"meter:-1"` | `check_input` | 음수 거부 |
| U-OUT-01 | `test_u_out_01.py` | `"meter:2.5"` | `run_cli` | 3줄 이상 출력 (스켈레톤) |

> U-IN TC는 FR-04·FR-05(후속 세션) 경계 검증용이다. 세션 2 기본 In Scope와 별도 Track으로 관리한다.

### test_converter() 집계 API

```python
{
    "status": "pass" | "fail" | "incomplete",
    "failed_cases": [
        {"req_id": "FR-02", "input": "meter:2.5", "reason": "기대값 불일치"}
    ]
}
```

---

## 생성형AI를 활용한 Activities (6 시간)

1. 문제 코드 및 기본 요구사항 분석 (0.5시간)
   - 기본 코드구조, 로직 이해
2. 기본 요구사항 및 품질 요구사항 구현 (2시간)
   - OCP를 만족하는 인터페이스 구현 
   - SRP를 만족하도록 클래스 구현 
   - 입력값 검증을 위한 구현
3. TC 구현 (0.5시간)
   - 단위변환 기능 검증 및 입력 값 검증 TC 작성 
4. 추가 요구사항 구현 (2시간)
   - 3개 요구사항 구현 및 TC 작성 
5. 회고 및 발표 (1시간)
   - 실습 목표와 달성도
   - AI를 어떻게 활용했나? 도움이 된 순간과 한계는?
   - TC를 추가보면서 개선에 미친 영향, TC 작성 팁
   - 클린코드와 리팩토링에서 느낀 장점과 어려운점
