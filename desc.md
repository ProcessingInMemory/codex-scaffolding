# 프로젝트 구조와 Codex 동작 방식

## 1. 이 저장소는 무엇인가?

현재 저장소는 넓은 의미에서 **프로젝트 스캐폴딩(scaffolding)** 이다. 스캐폴딩은 프로젝트를 시작할 때 반복적으로 필요한 폴더, 설정, 문서, 자동화를 미리 준비한 골격을 뜻한다.

다만 이 저장소에는 아직 애플리케이션 소스, 의존성 명세, 빌드 설정 같은 실제 구현 구성이 없다. 현재 준비된 것은 개발 규칙, 설계 문서, Codex 작업 절차와 자동화이므로, 더 정확하게는 **AI 협업 개발 워크플로 스캐폴딩**이다.

- 스캐폴딩: 프로젝트를 시작하기 위한 전체 골격
- 보일러플레이트: 여러 프로젝트에서 반복해서 사용하는 코드나 설정
- 현재 저장소: 애플리케이션 구현 전에 개발 방식과 AI 작업 환경을 먼저 정의한 템플릿

## 2. 먼저 알아야 할 용어

### Agent란?

Agent(에이전트)는 사용자의 목표를 받아서 필요한 작업을 스스로 나누고, 파일을 읽고, 명령을 실행하고, 코드를 수정하고, 결과를 검증하는 실행 주체다.

현재 대화에서 작업을 수행하는 Codex가 에이전트다. 단순히 답변만 생성하는 모델과 달리 다음 요소를 함께 사용한다.

- 모델: 요청과 코드를 이해하고 다음 행동을 판단
- 지침: 시스템 지침, `AGENTS.md`, 선택된 skill의 작업 규칙
- 컨텍스트: 대화 내용과 읽은 파일
- 도구: 파일 읽기와 수정, 터미널 명령, 테스트 실행 등
- 실행 루프: 탐색, 판단, 수정, 검증을 목표가 완료될 때까지 반복

`.agents/`는 여러 에이전트 인스턴스를 저장하는 폴더가 아니다. **Codex 같은 에이전트가 사용할 수 있는 작업 능력과 절차**를 저장하는 폴더다.

### Skill이란?

Skill은 특정 종류의 작업을 수행하는 재사용 가능한 작업 매뉴얼이다. 지침을 담은 `SKILL.md`와 필요에 따라 참고 문서, 스크립트, UI 메타데이터를 함께 묶을 수 있다.

예를 들어 이 저장소에는 다음 skill이 있다.

- `harness`: 큰 작업을 phase와 step으로 나누어 계획하고 실행하는 절차
- `review`: 변경 사항을 아키텍처, 테스트, 빌드 규칙에 따라 리뷰하는 절차
- `todo-plan`: `TODO.md`를 계획으로 가공하고 피드백 반영 후 승인된 작업을 실행하는 절차

Codex는 시작할 때 skill의 이름과 설명을 발견한다. 이후 다음 두 방식으로 skill을 활성화한다.

1. 명시적 활성화: 사용자가 `$harness`, `$review`, `$todo-plan`처럼 직접 지정
2. 암시적 활성화: 요청 내용이 skill의 `description`과 일치한다고 Codex가 판단

전체 `SKILL.md`는 skill이 실제로 선택되었을 때 읽는다. 따라서 skill 설명이 모호하거나 요청과 맞지 않으면 자동 선택되지 않을 수 있다.

### Hook이란?

Hook은 Codex 실행 과정의 특정 시점에 자동으로 호출되는 프로그램이다. 에이전트가 매번 실행 여부를 판단하는 작업 매뉴얼과 달리, 조건이 맞으면 설정에 따라 기계적으로 실행되는 생명주기 자동화다.

예를 들면 다음 시점에 hook을 연결할 수 있다.

- `PreToolUse`: 도구나 셸 명령을 실행하기 전
- `PostToolUse`: 도구 실행 후
- `Stop`: 에이전트의 한 작업 턴이 끝날 때
- `SessionStart`: Codex 세션을 시작할 때

이 저장소에서는 위험한 명령을 검사하고, 작업 종료 시 lint, build, test를 실행하는 용도로 사용한다.

프로젝트 hook은 해당 저장소가 Codex에서 신뢰된 프로젝트여야 로드된다. 또한 새로운 명령 hook이나 내용이 변경된 hook은 Codex에서 정의를 검토하고 신뢰해야 실행된다.

## 3. 현재 디렉터리 구조

```text
practice/
|-- .agents/
|   `-- skills/
|       |-- harness/
|       |   |-- SKILL.md
|       |   `-- agents/openai.yaml
|       |-- review/
|       |   |-- SKILL.md
|       |   `-- agents/openai.yaml
|       `-- todo-plan/
|           |-- SKILL.md
|           `-- agents/openai.yaml
|-- .codex/
|   |-- hooks.json
|   |-- project-checks.json
|   `-- hooks/
|       |-- pre_tool_use_policy.py
|       `-- run_project_checks.py
|-- docs/
|   |-- PRD.md
|   |-- ARCHITECTURE.md
|   |-- ADR.md
|   `-- UI_GUIDE.md
|-- scripts/
|   |-- execute.py
|   |-- test_execute.py
|   |-- test_execute_safety.py
|   `-- test_project_checks.py
|-- .gitignore
|-- AGENTS.md
|-- README.md
|-- TODO.md
|-- requirements-dev.txt
`-- desc.md
```

`.git/`은 Git 내부 메타데이터이므로 프로젝트 설계 구조에서는 제외한다. 질문의 `.cdex`는 실제 폴더명인 `.codex`를 의미하는 것으로 본다.

## 4. 각 구성 요소의 역할

### `AGENTS.md`: 항상 적용할 프로젝트 규칙

Codex가 이 저장소에서 작업할 때 따라야 할 지속적인 규칙을 정의한다.

- 기술 스택과 아키텍처 제약
- 테스트 우선 개발 같은 개발 방식
- 커밋 메시지 규칙
- 개발, 빌드, 린트, 테스트 명령어

Codex는 실행을 시작할 때 프로젝트 루트부터 현재 작업 디렉터리까지 `AGENTS.md`를 자동 탐색하고 읽는다. 따라서 **모든 작업에 반드시 적용할 내용**은 여기에 두는 것이 적절하다.

현재 파일은 `{프로젝트명}`, `{프레임워크}` 같은 자리표시자가 남아 있는 템플릿 상태다. 실제 값으로 바꾸기 전에는 구체적인 기술 규칙으로서의 효과가 제한적이다.

### `.agents/`: 선택 가능한 작업 절차

`.agents/skills/`는 이 저장소에서 Codex가 사용할 수 있는 프로젝트 전용 skill을 보관한다.

- `SKILL.md`: 언제 사용할 skill인지 설명하고 실제 수행 절차를 정의
- `agents/openai.yaml`: 화면 표시 이름, 짧은 설명, 기본 프롬프트 같은 메타데이터

Codex는 현재 작업 디렉터리에서 저장소 루트까지의 `.agents/skills`를 자동 탐색한다. 그러나 발견된 모든 skill을 매 작업마다 실행하지는 않는다. 사용자가 직접 지정하거나 요청과 설명이 일치할 때만 해당 `SKILL.md`를 읽고 적용한다.

현재 `harness`는 계획 작성, phase 실행, 실패 복구 요청에 적합하고, `review`는 변경 사항 리뷰 요청에 적합하다. 일반적인 기능 구현 요청에는 둘 중 어느 것도 자동 활성화되지 않을 수 있다.

### `.codex/`: Codex 실행 설정과 강제 자동화

`.codex/`는 Codex 자체의 프로젝트별 실행 설정을 보관한다. 현재는 hook 정의와 프로젝트 검증 명령 설정이 있다.

- `PreToolUse`: 셸 명령 실행 전에 `pre_tool_use_policy.py` 호출
- 위험 명령 차단: `rm -rf`, `git reset --hard`, 강제 push, `DROP TABLE` 패턴 검사
- `Stop`: 작업 턴 종료 시 `run_project_checks.py`를 호출해 현재 스택에 등록된 검증 명령 실행
- `project-checks.json`: 언어나 패키지 관리자에 관계없이 lint, build, test 등 필수 검증 명령을 순서대로 등록

프로젝트가 신뢰되어 있고 hook 정의도 승인되었다면 Codex가 `.codex/hooks.json`을 자동 발견하고 조건에 따라 실행한다. 사용자가 작업마다 hook을 지정할 필요는 없다.

현재는 기술 스택이 정해지지 않아 `project-checks.json`의 `checks`가 비어 있다. 이 상태에서 `Stop` hook은 성공적으로 검사를 건너뛰며, 프로젝트 스택을 선택하고 실제 명령을 등록한 뒤 품질 게이트로 동작한다.

### `docs/`: 제품과 설계의 기준 문서

`docs/`는 무엇을 만들고 어떻게 설계할지 기록하는 문서 공간이다.

- `PRD.md`: 제품 목표, 사용자, 핵심 기능, MVP 범위
- `ARCHITECTURE.md`: 디렉터리 구조, 패턴, 데이터 흐름, 상태 관리
- `ADR.md`: 기술 선택, 선택 이유, 트레이드오프
- `UI_GUIDE.md`: 디자인 원칙, 색상, 컴포넌트, 레이아웃 규칙

이 문서들은 중요한 컨텍스트지만, **`docs/`에 있다는 이유만으로 Codex가 매번 모든 파일을 자동으로 읽지는 않는다.** 현재는 다음 경로로 참조된다.

- `harness` skill이 phase를 설계할 때 관련 문서를 읽도록 지시
- `review` skill이 변경 사항을 검토하기 전에 문서를 읽도록 지시
- `scripts/execute.py`가 phase index의 `documents`에 지정된 문서만 읽어 각 step의 프롬프트에 주입

일반 기능 구현에서도 항상 읽게 하려면 `AGENTS.md`에 구현 전 필수 문서와 읽는 조건을 명시해야 한다. 현재 문서들은 대부분 자리표시자가 남은 템플릿이므로 실제 프로젝트 결정으로 채워야 효과가 있다.

### `scripts/`: 직접 실행 가능한 결정적 자동화

`scripts/`에는 사람이 실행하거나 skill과 hook이 호출할 수 있는 프로그램을 둔다.

- `execute.py`: phase의 step을 Codex로 순차 실행하고, 최대 3회 재시도하며, 상태 기록과 Git 커밋을 자동화
- `test_execute.py`: `execute.py`의 상태 처리, 프롬프트 구성, Git 동작 등을 검증하는 pytest 테스트
- `test_execute_safety.py`: dirty worktree 차단과 phase별 문서 선택을 표준 라이브러리로 검증
- `test_project_checks.py`: 스택별 검증 명령 실행기를 표준 라이브러리로 검증

스크립트는 폴더에 존재하는 것만으로 자동 실행되지 않는다. 사용자, Codex, skill 또는 hook 중 하나가 실행 명령을 호출해야 한다.

현재 `execute.py`는 `harness` skill의 실행 절차에 연결되어 있다. 따라서 Harness 실행 요청에는 사용될 수 있지만, 일반적인 코드 수정 요청마다 자동 실행되지는 않는다.

### `.gitignore`: Git 추적 제외 규칙

Node.js, Python, Java/JVM의 대표적인 빌드 산출물과 의존성 폴더, 로컬 설정, Harness 실행 결과처럼 저장소에 커밋하지 않을 파일을 정의한다.

## 5. Codex가 자동으로 참조하는 범위

| 구성 요소               | 자동 발견 | 자동으로 전체 내용 적용/실행 | 조건                                                 |
| ------------------- | ----- | ---------------- | -------------------------------------------------- |
| `AGENTS.md`         | 예     | 예                | Codex 실행 또는 세션 시작 시 읽음                             |
| `.agents/skills`    | 예     | 아니요              | 이름과 설명을 먼저 발견하고, 명시 또는 암시적으로 활성화될 때 `SKILL.md`를 읽음 |
| `.codex/hooks.json` | 예     | 조건부 실행           | 프로젝트와 hook이 신뢰되어야 하며 이벤트와 matcher가 일치해야 함          |
| `docs/*.md`         | 아니요   | 아니요              | `AGENTS.md`, skill, 프롬프트 또는 스크립트가 읽도록 연결해야 함       |
| `scripts/*`         | 아니요   | 아니요              | 사용자, 에이전트, skill 또는 hook이 명령으로 실행해야 함              |

결론적으로 사용자가 매번 모든 파일을 직접 지정할 필요는 없지만, 템플릿을 두는 것만으로 모든 내용이 자동 적용되는 것도 아니다.

## 6. 실제 요청 시 동작 예시

### 예시 A: "로그인 기능을 구현해줘"

1. Codex는 `AGENTS.md`를 자동으로 적용한다.
2. `.agents/skills`의 이름과 설명은 알고 있지만, 현재 skill 설명상 `harness`나 `review`를 반드시 선택한다는 보장은 없다.
3. skill이 선택되지 않으면 `docs/` 전체를 자동으로 읽지 않을 수 있다.
4. 셸 도구 사용 시 신뢰된 `PreToolUse` hook이 명령을 검사한다.
5. 작업 턴 종료 시 신뢰된 `Stop` hook이 `project-checks.json`에 등록된 현재 프로젝트 검증 명령을 실행한다.
6. `scripts/execute.py`는 자동 실행되지 않는다.

### 예시 B: "$harness로 로그인 기능 구현 계획을 만들어줘"

1. `harness` skill을 명시적으로 활성화한다.
2. Codex가 `harness/SKILL.md` 전체를 읽는다.
3. skill 지침에 따라 `AGENTS.md`와 `docs/`의 설계 문서를 확인한다.
4. 승인된 계획을 `phases/` 아래의 phase와 step 파일로 만든다.
5. 실행까지 요청하면 `scripts/execute.py`를 사용할 수 있다.

### 예시 C: "현재 변경 사항을 리뷰해줘"

1. 요청이 `review` skill 설명과 일치하므로 Codex가 암시적으로 선택할 수 있다.
2. 선택되면 `review/SKILL.md` 지침에 따라 `AGENTS.md`, `ARCHITECTURE.md`, `ADR.md`를 읽는다.
3. 변경 파일, 테스트, 빌드 결과를 기준으로 리뷰한다.

암시적 선택은 모델의 작업 분류에 의존한다. 반드시 특정 절차를 사용해야 하는 중요한 작업이라면 `$review`, `$harness`처럼 명시하는 것이 가장 확실하다.

## 7. 템플릿이 실제로 효과를 가지게 만드는 기준

각 정보는 적용 범위에 맞는 위치에 둬야 한다.

| 원하는 효과                    | 적합한 위치                           |
| ------------------------- | -------------------------------- |
| 모든 작업에서 반드시 지킬 규칙         | `AGENTS.md`                      |
| 특정 작업 종류에서 사용할 절차         | `.agents/skills/<name>/SKILL.md` |
| 명령 실행 전 차단이나 종료 후 테스트를 강제 | `.codex/hooks.json`과 hook 스크립트   |
| 제품 요구사항과 설계 결정의 원문        | `docs/`                          |
| 반복 작업을 동일한 방식으로 실행        | `scripts/`                       |

예를 들어 모든 기능 구현 전에 `PRD.md`, `ARCHITECTURE.md`, `ADR.md`를 반드시 읽어야 한다면 그 요구를 `AGENTS.md`에 명시해야 한다. 반대로 리뷰할 때만 필요한 체크리스트는 `review` skill에 두는 것이 적절하다.

현재 구조에서는 다음 사항을 특히 주의해야 한다.

- `AGENTS.md`와 `docs/`의 자리표시자를 실제 프로젝트 내용으로 교체해야 한다.
- 일반 구현 요청에도 설계 문서를 항상 적용하려면 `AGENTS.md`에서 참조 규칙을 추가해야 한다.
- skill의 자동 선택률을 높이려면 `description`에 사용 시점과 제외 범위를 명확히 적어야 한다.
- hook은 프로젝트 신뢰와 hook 승인이 완료되었는지 `/hooks`에서 확인해야 한다.
- 기술 스택을 선택한 뒤 `AGENTS.md`, `docs/ADR.md`, `.codex/project-checks.json`의 도구와 명령을 서로 일치시켜야 한다.

## 8. Harness를 처음부터 끝까지 활용하는 예시

이 절은 "할 일 관리 앱에 로그인 기능을 추가한다"는 예시로 현재 스캐폴딩이 최종적으로 어떻게 연결되는지 설명한다.

### 8.1 사전 준비

Harness 실행 전에 다음 조건이 갖춰져 있어야 한다.

- Codex CLI의 `codex exec` 명령을 사용할 수 있어야 한다.
- Git 저장소여야 하며 phase 계획까지 commit되어 `git status --short`가 비어 있어야 한다.
- `AGENTS.md`와 phase에서 사용할 설계 문서의 자리표시자를 실제 프로젝트 내용으로 바꿔야 한다.
- 각 step의 Acceptance Criteria에서 실행할 lint, build/compile, test 등의 명령이 실제로 존재해야 한다.
- `test_execute.py`를 실행하려면 Python과 pytest가 설치되어 있어야 한다.

`execute.py`는 시작 시 dirty worktree를 거부한 뒤 step 완료 시 변경사항을 커밋한다. Harness 실행 중 같은 worktree에서 별도 작업을 병행하지 말고, 병행 작업이 필요하면 Git worktree를 분리한다.

### 8.2 제품과 개발 규칙 작성

먼저 다음 파일을 실제 프로젝트에 맞게 채운다.

```text
AGENTS.md             공통 기술 스택, 금지 규칙, 검증 명령
docs/PRD.md           로그인 기능의 사용자 가치와 범위
docs/ARCHITECTURE.md  인증 모듈의 위치와 데이터 흐름
docs/ADR.md           세션 또는 토큰 방식의 선택 이유
docs/UI_GUIDE.md      로그인 화면의 UI 규칙
```

이 문서들은 단순 참고 자료로 끝나지 않는다. `execute.py`가 매 step을 실행할 때 `AGENTS.md`와 phase index의 `documents`에 선택된 문서를 읽어 Codex 프롬프트에 가드레일로 주입한다.

### 8.3 Harness 계획 요청

사용자는 Codex에 다음과 같이 요청할 수 있다.

```text
$harness로 로그인 기능 구현 계획을 만들어줘.
먼저 계획만 제시하고 파일은 내가 승인한 뒤 생성해줘.
```

Codex는 `harness/SKILL.md`를 읽고 문서를 탐색한 뒤 다음과 같이 작업을 작은 step으로 나눈다.

```text
Step 0: auth-types       인증 타입과 인터페이스
Step 1: auth-service     인증 서비스와 단위 테스트
Step 2: auth-api         로그인 API와 통합 테스트
Step 3: login-ui         로그인 화면과 UI 테스트
```

사용자가 계획을 승인하면 Codex가 다음 파일을 생성한다.

```text
phases/
|-- index.json
`-- login/
    |-- index.json
    |-- step0.md
    |-- step1.md
    |-- step2.md
    `-- step3.md
```

### 8.4 생성되는 phase 파일 예시

최상위 `phases/index.json`은 여러 작업의 전체 상태를 관리한다.

```json
{
  "phases": [
    { "dir": "login", "status": "pending" }
  ]
}
```

`phases/login/index.json`은 로그인 작업의 step 상태를 관리한다.

```json
{
  "project": "Todo App",
  "phase": "login",
  "documents": [
    "docs/PRD.md",
    "docs/ARCHITECTURE.md",
    "docs/ADR.md",
    "docs/UI_GUIDE.md"
  ],
  "steps": [
    { "step": 0, "name": "auth-types", "status": "pending" },
    { "step": 1, "name": "auth-service", "status": "pending" },
    { "step": 2, "name": "auth-api", "status": "pending" },
    { "step": 3, "name": "login-ui", "status": "pending" }
  ]
}
```

각 `stepN.md`는 새로운 Codex 세션 하나가 독립적으로 수행할 작업 명세다. 예를 들어 `step1.md`는 다음처럼 작성한다.

````markdown
# Step 1: auth-service

## 읽어야 할 파일

- `/docs/ARCHITECTURE.md`
- `/docs/ADR.md`
- `/src/types/auth.ts`
- `/src/services/auth.test.ts`

## 작업

테스트를 먼저 작성한 뒤 `AuthService`를 구현하라.
외부 인증 공급자 호출은 `src/services/` 밖에서 수행하지 마라.

## Acceptance Criteria

```bash
{선택한 스택의 인증 테스트 명령}
{선택한 스택의 빌드 또는 컴파일 명령}
```

## 검증 절차

AC가 통과하면 `phases/login/index.json`의 step 1을 `completed`로 바꾸고
다음 step에 필요한 파일과 결정을 `summary`에 기록하라.

## 금지사항

- UI 컴포넌트를 수정하지 마라. 이 step은 서비스 계층만 담당한다.
- 기존 테스트를 삭제하거나 건너뛰지 마라.
````

실제 step 파일에는 성공, 실패, 사용자 개입 필요 시 `index.json`을 어떻게 갱신할지도 포함해야 한다.

### 8.5 `test_execute.py`로 실행기 검증

`test_execute.py`는 로그인 기능이나 앱을 테스트하는 파일이 아니다. **Harness 실행기인 `execute.py` 자체가 예상대로 동작하는지** 확인한다.

검증 대상은 다음과 같다.

- KST 타임스탬프와 JSON 읽기/쓰기
- `AGENTS.md`와 phase에서 선택한 문서의 가드레일 로딩
- 이전 step의 `summary` 누적
- 브랜치 생성과 2단계 커밋 처리
- `codex exec` 호출 인자와 결과 JSON 저장
- error와 blocked 상태 처리

처음 가져온 스크립트가 현재 Python 환경에서 정상인지 확인하거나 `execute.py`를 수정한 뒤 다음 명령을 실행한다.

```powershell
python -m pytest scripts/test_execute.py
```

macOS나 Linux에서 환경에 따라 다음 명령을 사용할 수도 있다.

```bash
python3 -m pytest scripts/test_execute.py
```

이 테스트는 Git과 Codex 호출 대부분을 mock으로 대체하므로 실제 phase를 구현하지 않는다. 테스트가 통과해도 실제 프로젝트 명령, Codex CLI 인증, hook 신뢰 상태까지 보장하는 것은 아니다.

### 8.6 `execute.py`로 phase 실행

준비된 로그인 phase를 순차 실행한다.

```powershell
python scripts/execute.py login
```

실행과 원격 push까지 자동화하려면 다음 명령을 사용한다.

```powershell
python scripts/execute.py login --push
```

`--push`는 모든 step이 완료된 뒤 `origin/feat-login`으로 push하므로 원격 저장소와 권한이 준비된 경우에만 사용한다.

실행기는 내부적으로 다음 순서를 수행한다.

1. `phases/login/index.json`이 존재하는지 확인한다.
2. error 또는 blocked 상태가 남아 있으면 실행을 중단한다.
3. `feat-login` 브랜치를 생성하거나 기존 브랜치로 이동한다.
4. `AGENTS.md`와 phase index의 `documents`에 지정된 문서를 읽어 공통 가드레일을 만든다.
5. 첫 번째 `pending` step을 찾는다.
6. `stepN.md`, 공통 가드레일, 이전 step의 `summary`를 하나의 프롬프트로 합친다.
7. `codex exec --sandbox workspace-write --json -`를 별도 subprocess로 실행한다.
8. Codex가 코드를 수정하고 AC를 실행한 뒤 step 상태와 `summary`를 기록한다.
9. 성공하면 코드 변경과 phase 메타데이터를 커밋하고 다음 step으로 진행한다.
10. 실패하면 이전 오류를 다음 Codex 프롬프트에 포함해 최대 3회 다시 실행한다.
11. 모든 step이 끝나면 phase와 최상위 index를 `completed`로 갱신한다.

구조적으로는 다음과 같이 별도의 Codex 세션이 순차 실행된다.

```text
execute.py
  |-- step 0 -> codex exec 프로세스 시작 -> 종료
  |-- step 1 -> 새로운 codex exec 프로세스 시작 -> 종료
  |-- step 2 -> 새로운 codex exec 프로세스 시작 -> 종료
  `-- step 3 -> 새로운 codex exec 프로세스 시작 -> 종료
```

각 프로세스는 이전 대화 내용을 직접 공유하지 않는다. 대신 저장소에 반영된 코드, 문서, `AGENTS.md`, 이전 step의 `summary`를 통해 문맥을 이어받는다.

프로젝트와 hook이 신뢰된 상태라면 각 `codex exec` 실행에서도 `.codex/hooks.json`이 적용될 수 있다. `PreToolUse` hook은 위험한 셸 명령을 검사하고, `Stop` hook은 설정된 프로젝트 품질 검사를 실행한다. 다만 step 자체의 AC 검증과 hook 검증은 중복될 수 있다.

### 8.7 성공 후 결과

정상 완료되면 대략 다음 결과가 남는다.

```text
feat-login 브랜치
|-- 실제 애플리케이션 코드와 테스트
|-- step별 feat 커밋
|-- step 상태와 출력에 대한 chore 커밋
|-- phases/login/index.json의 summary와 타임스탬프
`-- phases/index.json의 completed 상태
```

각 step의 원시 `codex exec` 결과는 `phases/login/stepN-output.json`에 저장되며 `.gitignore` 규칙에 따라 보통 Git에는 포함되지 않는다.

### 8.8 실패와 중단 복구

세 번의 재시도 후에도 실패하면 step은 `error`가 되고 실행이 중단된다. 오류를 해결한 뒤 해당 step을 다음처럼 되돌리고 다시 실행한다.

```json
{ "step": 2, "name": "auth-api", "status": "pending" }
```

이때 기존 `error_message`와 `failed_at`도 정리하는 것이 좋다.

API 키, 외부 인증, 수동 설정처럼 사용자 작업이 필요하면 `blocked`로 중단된다. 원인을 해결한 뒤 `blocked_reason`과 `blocked_at`을 제거하고 상태를 `pending`으로 바꾼 다음 같은 명령을 다시 실행한다.

```powershell
python scripts/execute.py login
```

완료된 step은 건너뛰고 첫 번째 `pending` step부터 재개된다.

### 8.9 언제 이 전체 흐름을 사용하는가?

Harness는 다음과 같은 작업에 적합하다.

- 여러 모듈을 순서대로 구현해야 하는 중대형 기능
- 각 단계가 독립적으로 테스트되고 커밋되어야 하는 작업
- 장시간 또는 무인 Codex 실행이 필요한 작업
- 실패 이력과 진행 상태를 파일로 남겨야 하는 팀 작업

간단한 버그 수정이나 작은 UI 변경에는 사용하지 않아도 된다. 그런 작업은 현재 대화의 Codex에게 직접 구현을 요청하고 테스트하는 편이 더 단순하다. `execute.py`와 `test_execute.py`는 바이브코딩의 필수 요소가 아니라, **단계형 자동 실행이 필요할 때 선택하는 고급 도구**다.

## 9. 전체 동작 흐름

```text
사용자 요청
    |
    v
Codex Agent
    |-- AGENTS.md 자동 적용
    |-- .agents/skills의 설명에서 적합한 skill 선택
    |       `-- 선택된 SKILL.md가 docs/와 scripts/ 사용 절차를 지시
    |-- 파일 수정 및 명령 실행
    |       `-- .codex의 신뢰된 hook이 실행 전후 정책 강제
    `-- 테스트와 결과 검증
```

Harness workflow를 사용하는 경우에는 다음 흐름이 추가된다.

```text
AGENTS.md + phase index의 documents
        |
        v
.agents/skills/harness
        |
        v
phases/<task>/stepN.md 생성
        |
        v
scripts/execute.py가 Codex step을 순차 실행
        |
        v
.codex/hooks가 명령 안전성과 종료 검증 수행
```

`phases/`는 현재 존재하지 않으며 Harness 계획을 만들 때 생성된다. 실제 구현을 시작하면 선택한 스택에 맞는 소스 디렉터리, 의존성 명세, 프레임워크 설정과 테스트 구성도 추가되어야 한다.

## 10. 공식 참고 문서

- [Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Agent Skills](https://developers.openai.com/codex/skills)
- [Hooks](https://developers.openai.com/codex/hooks)
- [Advanced Configuration](https://developers.openai.com/codex/config-advanced)
