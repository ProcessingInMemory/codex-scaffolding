# Status

completed

# Items

- [ ] 현재 scaffolding 구조를 깃허브에 등록해서 다른 컴퓨터에서도 사용할 수 있게 할거야. 배포하기에 손색이 없는지 확인해봐
  - **변경:**
    1. 현재 untracked 상태인 스캐폴딩 핵심 파일 전체를 Git 추적 대상으로 추가한다.
    2. `TODO.md`와 `plan.md`를 새 프로젝트에서 바로 사용할 수 있는 초기 상태로 정리한다.
  - **유지:**
    1. `AGENTS.md`의 새 기능 TDD 규칙을 유지한다.
    2. Harness, hook, `scripts/`와 기존 테스트 68개를 유지한다.
  - **제외:**
    1. 개인용이므로 `LICENSE`를 추가하지 않는다.
    2. 개인용이므로 GitHub Actions CI를 추가하지 않는다.
  - **검증:**
    1. `python -m pytest`
    2. `git diff --check`
    3. `git status --short`
  - **결과:**
    1. 전체 스캐폴딩 파일을 Git 배포 대상으로 준비했다.
    2. `python -m pytest`: 68 passed
    3. `git diff --check`: passed
    4. TODO 항목을 완료 처리했다.
