# 프로젝트: {프로젝트명}

## 기술 스택
- 언어: {예: TypeScript, Python, Java}
- 런타임/플랫폼: {예: Node.js, CPython, JVM}
- 프레임워크: {예: Next.js, FastAPI, Spring Boot, 없음}
- 패키지/빌드 도구: {예: npm, uv, Gradle}
- 데이터 저장소: {해당 시 기재}
- UI/스타일링: {해당 시 기재, UI가 없으면 없음}

## 아키텍처 규칙
- CRITICAL: {선택한 스택과 아키텍처에서 절대 지켜야 할 규칙 1}
- CRITICAL: {선택한 스택과 아키텍처에서 절대 지켜야 할 규칙 2}
- {일반 디렉터리, 의존성 방향, 모듈 경계 규칙}

## 개발 프로세스
- CRITICAL: 새 기능 구현 시 반드시 테스트를 먼저 작성하고, 테스트가 통과하는 구현을 작성할 것 (TDD)
- 커밋 메시지는 conventional commits 형식을 따를 것 (feat:, fix:, docs:, refactor:)

## 명령어
{개발 서버 명령 또는 해당 없음}  # 로컬 실행
{빌드 명령 또는 해당 없음}       # 컴파일/패키징
{린트 명령 또는 해당 없음}       # 정적 검사
{테스트 명령 또는 해당 없음}     # 자동 테스트

## 자동 검증 설정
- `.codex/project-checks.json`에는 위 명령 중 작업 종료 시 반드시 통과해야 하는 검증 명령만 같은 내용으로 등록할 것
- 스택을 정하기 전에는 `checks`를 빈 배열로 유지할 것
- Harness의 Acceptance Criteria와 Review는 이 문서와 `.codex/project-checks.json`에 정의된 실제 명령을 사용하고 특정 언어나 패키지 관리자를 가정하지 말 것

```json
{
  "checks": [
    { "name": "lint", "command": "{Unix 계열 명령}", "commandWindows": "{선택 사항: Windows 명령}" },
    { "name": "test", "command": "{테스트 명령}" }
  ]
}
```
