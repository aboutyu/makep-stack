# 출처와 이식 범위

pstack 전체 플러그인의 복제본이 아니라 핵심 엔지니어링 절차의 이식이다.

- 원본: https://github.com/cursor/plugins/tree/main/pstack
- 기준 커밋: `ee0b0d82edfc0b352f78943a4703b7866d0f98e6`
- 참고: poteto-mode 및 investigation/bug-fix/feature/perf-issue 플레이북, architect, interrogate, tdd, Claude Code 어댑터.
- 원본 저작권: Copyright (c) 2026 Lauren Tan. [원본 MIT 라이선스](LICENSE.pstack).
- makep 변경분: [MIT 라이선스](LICENSE).

근거 중심 조사, 데이터 구조 우선 설계, 작은 검증 단위, 행동 중심 테스트를 적용했다.
자동 PR·병합·배포·외부 메시지, 전역 모델 설정, Cursor 전용 자동화는 포함하지 않는다.
두 호스트가 동일한 skills/와 workflow.md를 사용하며 실행 대상 프로젝트의 역할·DB·테스트
정책을 따른다. ai_paper_work의 특정 경로와 역할을 다른 프로젝트에 강제하지 않는다.

갱신 시 원본 diff를 확인하고 필요한 절차만 이식한 뒤 기준 커밋과 변경 범위를 갱신한다.
버전 변경은 portable·Claude·Codex manifest 및 Claude marketplace 항목을 함께 수정한다.
검증 명령과 설치 방법은 저장소 루트 README.md를 참고한다.

에이전트 검증용 `evals`는 makep에서 추가한 플레이북이다. 평가 계약, 행동 중심 케이스,
격리 실행, 결정적 검사와 정성 평가의 분리, trace 기반 판정과 회귀 보고를 다룬다.
원본 pstack의 eval 플레이북을 그대로 이식했다고 주장하지 않는다.
