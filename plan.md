# Status

ready

# Items

- [ ] 내가 작업하는 환경은 codex, gemini, claude 모델들을 선택할 수 있는 환경이야. 이런 환경에서 범용적으로 사용할 수 있는 Agents.md, claude.md를 갖는 scaffolding을 갖추려면 어떻게 해야할까? 일단 project는 새로 만들어질 수 있고 다른 github에서 clone 될 수 있는데, 이 project들은 하위 항목으로 만들어져서 상위 항목에 있는 지시사항들 스킬, agents.md/claude.md 등을 참조하는 구조로 만들고 싶어 그리고 이 폴더를 그 뼈대로 해서 어디서 작업하든 이걸 clone해서 프로젝트들을 작업하고 싶어
  - **최종 구조:**

    ```text
    codex-scaffolding/
    ├── AGENTS.md                  # 공통 지침과 프로젝트 라우팅 규칙의 원본
    ├── CLAUDE.md                  # @AGENTS.md + Claude 전용 지침
    ├── GEMINI.md                  # @AGENTS.md + Gemini 전용 지침
    ├── .agents/skills/            # Codex·Gemini 공통 skill 원본
    ├── .claude/skills/            # 공통 skill의 Claude adapter
    ├── templates/project/         # .tmpl 원본으로 새 프로젝트 파일 생성
    ├── projects/                  # 새 프로젝트와 외부 Git 저장소
    └── scripts/                   # 프로젝트 생성·clone·동기화·Harness 실행
    ```

  - **운용 원칙:**
    1. Codex, Claude, Gemini 세션은 항상 `codex-scaffolding/`에서 시작한다.
    2. `AGENTS.md`에는 Codex·Claude Code·Gemini CLI가 공유할 공통 규칙과 대상 프로젝트 선택 절차만 둔다.
    3. 작업 전 `projects/<name>/`의 로컬 지침, README, 기술 스택과 검증 명령을 읽는다.
    4. 파일 수정, 테스트와 Git 명령은 반드시 선택한 하위 프로젝트를 working directory로 실행한다.
    5. 서로 다른 하위 프로젝트를 한 작업에서 동시에 수정하지 않는다.
    6. 하위 프로젝트의 로컬 지침이 공통 지침보다 구체적인 경우 로컬 지침을 우선한다.
    7. `projects/`의 하위 저장소는 상위 스캐폴딩 Git에서 추적하지 않는다.

  - **구현 계획:**
    1. 현재 프로젝트용 템플릿을 `templates/project/`로 이동하고, 값 치환이 필요한 파일에 `.tmpl` 확장자를 사용한다.
       - `AGENTS.md.tmpl`
       - `CLAUDE.md.tmpl`
       - `GEMINI.md.tmpl`
       - `docs/PRD.md.tmpl`, `docs/ARCHITECTURE.md.tmpl`, `docs/ADR.md.tmpl`, `docs/UI_GUIDE.md.tmpl`
       - `.codex/project-checks.json.tmpl`
    2. 루트 `AGENTS.md`를 workspace 공통 규칙과 하위 프로젝트 라우팅 규칙으로 교체한다.
    3. 루트에 `CLAUDE.md`와 `GEMINI.md`를 추가하고 각각 `AGENTS.md`를 import하도록 구성한다.
    4. `.agents/skills/`를 skill 단일 원본으로 유지하고 `.claude/skills/` adapter를 생성·검증하는 동기화 스크립트를 추가한다.
    5. `.gitignore`에 `projects/*`를 추가하고 빈 디렉터리 유지를 위한 `projects/.gitkeep`만 추적한다.
    6. 프로젝트 관리 스크립트에 다음 명령을 구현한다.
       - `new <name>`: `.tmpl` 변수 치환 후 확장자를 제거해 새 하위 프로젝트 생성
       - `clone <url> [name]`: 외부 Git 저장소를 `projects/` 아래에 clone
       - `sync <name>`: 기존 파일을 덮어쓰지 않고 누락된 adapter만 추가
       - `list`: 관리 중인 하위 프로젝트와 Git 상태 표시
    7. Codex 전용 Harness인 `scripts/execute.py`가 대상 프로젝트 경로를 명시적으로 받아 dirty check, 브랜치, commit과 `codex exec`를 해당 하위 Git 저장소에서 수행하도록 수정한다.
    8. 루트 README와 `desc.md`를 상위 세션 시작, 프로젝트 선택, 도구별 지침·skill 적용 범위에 맞게 갱신한다.

  - **안전 조건:**
    1. 프로젝트 관리 스크립트는 `projects/` 밖의 경로를 생성·수정하지 않는다.
    2. clone한 저장소의 기존 `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`와 skill을 자동 덮어쓰지 않는다.
    3. 상위 Git과 하위 Git의 stage, commit과 branch를 분리한다.
    4. Harness 실행 시 대상 프로젝트가 명시되지 않으면 중단한다.
    5. Claude adapter 생성은 반복 실행해도 동일한 결과를 내야 한다.
    6. 템플릿 변수는 `{{PROJECT_NAME}}`처럼 명확한 문법을 사용하고, 생성 후 미치환 변수가 남으면 실패해야 한다.

  - **검증:**
    1. 프로젝트 생성·clone·sync·경로 이탈 방지 테스트를 먼저 작성한다.
    2. 독립 Git 저장소 fixture로 상위와 하위 Git 작업이 섞이지 않는지 테스트한다.
    3. Harness가 지정된 하위 저장소에서만 branch와 commit을 수행하는지 테스트한다.
    4. `CLAUDE.md`, `GEMINI.md`와 Claude skill adapter가 공통 원본을 참조하는지 검사한다.
    5. `python -m pytest`와 `git diff --check`를 실행한다.

  - **지원 범위:**
    1. GPT 계열 작업은 Codex의 `AGENTS.md`, `.agents/skills`와 Codex 전용 Harness를 사용한다.
    2. Claude 작업은 Claude Code의 `CLAUDE.md`, `.claude/skills`를 사용한다.
    3. Gemini 작업은 Gemini CLI의 `GEMINI.md`, `.agents/skills`를 사용한다.
    4. Claude와 Gemini에는 phase 자동 실행기를 추가하지 않고 공통 지침·skill·하위 프로젝트 라우팅까지만 지원한다.

  - **제외 범위:** 모델 자동 선택, 임의의 다른 AI 도구 지원, Claude·Gemini용 Harness runner는 구현하지 않는다.
  - `F1` **템플릿 확장자**
    - **피드백:** 보통 템플릿 파일은 `.tmpl` 확장자로 관리하지 않나?
    - **답변:** 맞다. 최종 파일과 치환 전 원본을 구분해야 하는 현재 구조에서는 `.tmpl`이 명확하다. 단, 내용 치환 없이 그대로 복사하는 정적 파일에는 붙이지 않는다.
    - **결정:** 치환 대상 파일을 `.tmpl`로 명시하고 생성 시 확장자 제거와 미치환 변수 검증을 추가했다.
  - `F2` **지원 모델 범위**
    - **피드백:** 당장은 Claude, GPT, Gemini만 지원하면 된다.
    - **답변:** 세 모델의 공식 실행 도구만 대상으로 하면 현재 구조로 충분하며 범용 adapter나 runner 추상화는 필요 없다.
    - **결정:** Codex·Claude Code·Gemini CLI로 지원 범위를 고정하고 Harness는 Codex 전용으로 유지했다.
