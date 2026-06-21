---
name: review
description: Review repository changes against AGENTS.md, architecture documents, ADRs, tests, and build expectations. Use when the user asks to review changes, check implementation quality, verify Harness phase output, or inspect compliance with project rules.
---

# Review

이 프로젝트의 변경 사항을 리뷰하라.

먼저 다음 문서들을 읽어라:

- `/AGENTS.md`
- `/.codex/project-checks.json`
- `/docs/ARCHITECTURE.md`
- `/docs/ADR.md`

그런 다음 변경된 파일들을 확인하고, 아래 체크리스트로 검증하라:

## 체크리스트

1. **아키텍처 준수**: ARCHITECTURE.md에 정의된 디렉토리 구조를 따르고 있는가?
2. **기술 스택 준수**: ADR에 정의된 기술 선택을 벗어나지 않았는가?
3. **테스트 존재**: 새로운 기능에 대한 테스트가 작성되어 있는가?
4. **CRITICAL 규칙**: AGENTS.md의 CRITICAL 규칙을 위반하지 않았는가?
5. **검증 명령 구성**: 선택한 스택에 필요한 lint, build, test 명령이 `AGENTS.md`와 `.codex/project-checks.json`에 일관되게 정의되어 있는가?
6. **검증 통과**: 정의된 실제 검증 명령이 에러 없이 통과하는가? 해당하지 않는 검증 종류는 강제하지 않는다.

## 출력 형식

| 항목 | 결과 | 비고 |
|------|------|------|
| 아키텍처 준수 | OK/FAIL | {상세} |
| 기술 스택 준수 | OK/FAIL | {상세} |
| 테스트 존재 | OK/FAIL | {상세} |
| CRITICAL 규칙 | OK/FAIL | {상세} |
| 검증 명령 구성 | OK/FAIL/N/A | {상세} |
| 검증 통과 | OK/FAIL/N/A | {실행한 명령과 결과} |

위반 사항이 있으면 수정 방안을 구체적으로 제시하라.
검증 명령이 아직 설정되지 않은 스캐폴딩 상태를 통과로 간주하지 말고 `N/A`와 설정 필요 사유를 기록하라.
