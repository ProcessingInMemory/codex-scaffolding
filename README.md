# Codex Project Scaffold

기술 스택을 정하기 전에 사용할 수 있는 Codex 협업 개발 스캐폴딩이다. Node.js, Python, Java 또는 혼합 스택의 앱과 서비스에 맞춰 프로젝트 규칙, 설계 문서, 자동 검증 명령을 채운 뒤 사용한다.

## 포함된 기능

- `AGENTS.md`: 모든 작업에 적용할 기술 스택과 개발 규칙
- `docs/`: PRD, 아키텍처, ADR, 선택적 UI 가이드 템플릿
- `.agents/skills/todo-plan`: TODO 검토, 계획 피드백, 승인된 작업 실행
- `.agents/skills/harness`: 중대형 작업의 단계별 계획과 독립 실행
- `.agents/skills/review`: 프로젝트 규칙과 검증 결과 기반 리뷰
- `.codex/hooks.json`: 위험 명령 검사와 프로젝트별 종료 검증
- `scripts/execute.py`: Harness phase 순차 실행기

상세한 구조와 실행 원리는 [desc.md](desc.md)를 참고한다.

## 필수 도구

- Git
- Python 3.10 이상: Codex hook과 Harness 실행기에 사용
- Codex CLI: Harness의 `codex exec` 실행에 사용
- 선택한 애플리케이션 스택의 런타임과 빌드 도구

Harness 실행기 테스트까지 수행하려면 개발 의존성을 설치한다.

```bash
python -m pip install -r requirements-dev.txt
```

## 새 프로젝트 시작

1. GitHub에서 이 저장소를 Template repository로 설정하고 `Use this template`로 새 저장소를 만든다.
2. `AGENTS.md`의 프로젝트명, 기술 스택, 아키텍처 규칙과 명령을 실제 값으로 교체한다.
3. `docs/PRD.md`, `docs/ARCHITECTURE.md`, `docs/ADR.md`를 작성한다.
4. UI가 없는 프로젝트는 `docs/UI_GUIDE.md`를 삭제하거나 Harness phase의 `documents`에서 제외한다.
5. `.codex/project-checks.json`에 실제 lint, build/compile, test 명령을 등록한다.
6. `TODO.md`의 초기 설정 항목을 완료하고 첫 작업을 추가한다.
7. 초기 설정을 commit한 뒤 개발을 시작한다.

자리표시자가 남아 있는 상태에서는 Harness나 구현 작업을 시작하지 않는다.

## 프로젝트 검증 설정

`.codex/project-checks.json`의 명령은 배열 순서대로 실행된다. 현재는 스택 미정 상태이므로 비어 있으며, 빈 설정은 성공적으로 건너뛴다.

Python 예시:

```json
{
  "checks": [
    { "name": "lint", "command": "uv run ruff check ." },
    { "name": "test", "command": "uv run pytest" }
  ]
}
```

Node.js 예시:

```json
{
  "checks": [
    { "name": "lint", "command": "npm run lint" },
    { "name": "build", "command": "npm run build" },
    { "name": "test", "command": "npm test" }
  ]
}
```

Java/Gradle 예시:

```json
{
  "checks": [
    {
      "name": "build-and-test",
      "command": "./gradlew build",
      "commandWindows": "gradlew.bat build"
    }
  ]
}
```

## 작업 흐름

간단한 작업은 `TODO.md`와 `PLAN.md`를 사용한다.

```text
todo-check -> PLAN.md 초안
plan-check -> 사용자 피드백 반영
plan-run   -> 승인된 계획 실행 및 검증된 TODO 체크
```

여러 모듈을 순차적으로 구현하는 작업은 `$harness`를 사용한다. 생성된 phase 계획을 먼저 commit해야 하며, `scripts/execute.py`는 dirty worktree에서 실행을 거부한다.

```bash
python scripts/execute.py <task-name>
```

각 phase의 `index.json`에는 공통으로 읽을 문서만 지정한다.

```json
{
  "project": "Example",
  "phase": "feature-name",
  "documents": [
    "docs/PRD.md",
    "docs/ARCHITECTURE.md",
    "docs/ADR.md"
  ],
  "steps": []
}
```

## 스캐폴딩 검증

외부 패키지 없이 실행 가능한 안전성 테스트:

```bash
python -m unittest scripts.test_project_checks scripts.test_execute_safety
```

Harness 전체 테스트:

```bash
python -m pytest scripts/test_execute.py
```

프로젝트를 공개 배포한다면 목적에 맞는 `LICENSE`를 별도로 선택해 추가한다.
