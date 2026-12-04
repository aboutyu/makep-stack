---
name: feature
description: "makep 기능 구현 플레이북. 데이터 형태와 API 계약을 정한 뒤 구현한다. makep:feature 또는 makep feature 요청에 사용한다."
license: MIT
---

# makep:feature

[공통 워크플로우](../../workflow.md)를 읽고 시작 절차, 공통 작업 방식, 프로젝트 계약,
선택적 위임, 완료 보고를 적용한다. 절차 선택에서 **기능 구현** 절을 실행한다.

사용자가 명령과 함께 제공한 내용을 작업 대상으로 삼는다. 대상이 없으면 임의로 문제를
고르지 말고 필요한 대상을 묻는다. 현재 작업 프로젝트의 정책과 역할을 먼저 확인한다.
플러그인 설치·캐시 위치를 작업 프로젝트로 간주하지 않는다.

Claude Code에서는 `/makep:feature`으로 호출한다. Codex에서는 설치된 makep 플러그인의
`feature` 스킬을 선택하거나 명시적으로 해당 플레이북 사용을 요청한다.
