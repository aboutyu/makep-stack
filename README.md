# makep-stack

이것저것 발췌해서 만든 하네스 잡스킬. **버전 0.1.3**, 플러그인 이름은 **makep**입니다.

pstack의 근거 중심 조사, 데이터 구조 우선 설계, 최소 변경, 행동 중심 검증을 바탕으로
Claude Code와 Codex에서 사용하는 개발 플레이북입니다. 두 도구가 같은 스킬 파일을 읽습니다.
원본 pstack 전체 기능을 포함하지 않으며 자동 병합·배포·전역 모델 설정은 추가하지 않습니다.
실행 대상 프로젝트의 정책과 역할 분담을 따릅니다.

## 공통 규칙

- 지침 파일, 테스트 실행 범위, 주석 규칙, 완료 보고 항목은 대상 프로젝트 정책이 우선합니다.
  아래는 프로젝트가 정하지 않았을 때의 기본값입니다.
- 에이전트는 작업과 연관된 테스트 코드만 실행합니다. 추가 검증이 필요하면 이유와
  실행 명령을 제공하고 작업자가 터미널에서 직접 실행하도록 요청합니다.
  구현·검증 역할이 나뉜 프로젝트에서는 검증 담당이 전체 스위트를 실행합니다.
- 코드 주석과 docstring에는 코드만으로 드러나지 않는 이유(WHY)만 짧게 씁니다.
  변경 히스토리나 파라미터 설명은 작성하지 않습니다.

모든 플레이북이 [공통 워크플로우](plugins/makep/workflow.md)를 통해 이 규칙을 적용합니다.

## 플레이북

| 이름 | 하는 일 | Claude Code 명령 |
|---|---|---|
| run | 요청에 맞는 절차 선택 | `/makep:run` |
| investigate | 읽기 전용 조사·설명·리뷰 | `/makep:investigate` |
| bugfix | 재현·원인 분석·최소 수정·회귀 검증 | `/makep:bugfix` |
| feature | 데이터와 API 계약 설계 후 구현 | `/makep:feature` |
| refactor | 외부 동작을 유지하는 구조 개선 | `/makep:refactor` |
| perf | 기준값·병목·동일 조건 전후 측정 | `/makep:perf` |
| evals | 에이전트 품질·도구·권한·복구·회귀 검증 | `/makep:evals` |

## GitHub에서 설치

배포 저장소는 [aboutyu/makep-stack](https://github.com/aboutyu/makep-stack)입니다.
아래 명령은 GitHub에 올라간 내용을 설치하므로 새 플레이북은 해당 변경을 커밋·push한 뒤에
사용할 수 있습니다. 이 패키지를 수정하는 것만으로 원격 저장소가 갱신되지는 않습니다.

GitHub 설치는 master를 따라가므로 업데이트하면 새 규칙이 검토 없이 들어옵니다. 업데이트 전에
[CHANGELOG](CHANGELOG.md)에서 바뀐 규칙을 확인하세요. 릴리스마다 `v<버전>` 태그를 붙입니다.

### Claude Code

사용할 프로젝트 디렉터리에서 실행합니다.

```bash
claude plugin marketplace add aboutyu/makep-stack
claude plugin install makep@makep-stack --scope project
```

marketplace 출처는 사용자 설정에 등록되며 플러그인은 `--scope project`로 현재 프로젝트에
활성화합니다. 설치 후 새 세션에서 호출합니다.

```text
/makep:run 요청에 맞는 작업 절차를 골라 진행해줘
/makep:bugfix 로그인 실패 후 화면이 멈추는 문제를 수정해줘
/makep:evals 이 RAG 에이전트의 근거 정확성과 도구 실패 복구를 검증해줘
```

자동 선택 진입점은 `/makep:run`입니다. `/makep` 단독 명령은 설치하지 않습니다.
run은 요청 성격에 따라 플레이북을 고르고 시작할 때 고른 플레이북을 알립니다.
커밋·푸시, 서비스 실행·중지, 짧은 질문처럼 코드를 바꾸지 않는 작업은 절차 없이 처리합니다.

### Codex

`plugin` 명령을 지원하는 Codex CLI에서 실행합니다.

```bash
codex plugin marketplace add aboutyu/makep-stack
codex plugin add makep@makep-stack
codex plugin list --marketplace makep-stack --json
```

이 명령은 사용자 설정에 marketplace를 등록하고 플러그인 캐시에 설치합니다.
설치 후 새 세션에서 makep의 스킬을 선택하거나 이름을 명시해 요청합니다.
Claude의 `/makep:*` 슬래시 문법이 Codex에서도 동일하다고 가정하지 않습니다.

```text
makep 플러그인의 evals 스킬로 이 에이전트의 작업 성공률과 권한 준수를 검증해줘.
```

### evals 사용

평가할 에이전트와 목표를 함께 전달합니다. 실행 진입점·기존 평가 데이터·비교할 버전이
있으면 함께 지정하세요. evals는 기존 평가 체계를 재사용하고 다음을 점검합니다.

- 실제 작업 완료, 답변·인용의 근거, 도구 선택과 인자.
- 권한·데이터 격리, 문서나 도구 출력의 지시문 공격.
- 도구 오류·timeout·취소·재시도·재개 시 상태와 부작용.
- 반복 실행의 일관성, 지연·호출 수·토큰·비용, 변경 전후 회귀.

평가 기준과 실행 예산을 먼저 정하고 케이스별 증거로 판정합니다. 코드·프롬프트를
자동 수정하지 않으며, 실행 환경이 없으면 평가 계획과 미검증 항목을 보고합니다.
구체적인 절차는 [evals 스킬](plugins/makep/skills/evals/SKILL.md)에 있습니다.

## 구조와 확장

```text
.claude-plugin/marketplace.json       # Claude 설치 카탈로그
.agents/plugins/marketplace.json      # Codex 설치 카탈로그
plugins/makep/
  plugin.json                         # portable manifest
  .claude-plugin/plugin.json           # Claude manifest
  .codex-plugin/plugin.json            # Codex 호환 manifest
  skills/<playbook>/SKILL.md           # 양쪽 도구가 공유하는 플레이북
  workflow.md                         # 공통 절차·정책 경계
  upstream.md                         # 출처와 이식 범위
  LICENSE, LICENSE.pstack              # 배포에 포함되는 라이선스
scripts/validate.py                    # 외부 의존성 없는 패키지 검사
```

새 플레이북은 `plugins/makep/skills/<이름>/SKILL.md`에 추가합니다. 폴더와 frontmatter의
`name`을 일치시키고 `../../workflow.md`를 참조하세요. 호스트별 사본을 만들지 않습니다.
버전을 올릴 때는 세 manifest와 Claude 카탈로그의 버전을 함께 갱신하고,
[CHANGELOG](CHANGELOG.md)에 바뀐 규칙을 적은 뒤 master에 병합된 커밋에 `v<버전>` 태그를 붙입니다.
설치 캐시는 원본 파일 변경만으로 즉시 갱신되지 않을 수 있으므로 출처 갱신·재설치 후
새 세션에서 확인하세요.

## 검증

```bash
python3 scripts/validate.py
claude plugin validate ./plugins/makep --strict
claude plugin validate ./.claude-plugin/marketplace.json --strict
```

첫 명령은 버전·카탈로그 연결·스킬 메타데이터·패키지 내부 상대 참조·라이선스를 확인합니다.
실제 모델 응답 품질은 이 검사로 검증되지 않습니다. 사용자 환경을 변경하지 않는 설치 검증은
별도 임시 설정 디렉터리에서 진행합니다.

0.1.0 검증 결과 (2026-12-05):

- evals를 포함한 7개 스킬의 패키지 검사와 Claude plugin·marketplace strict 검증 통과.
- Codex CLI 0.173.0의 임시 설정에서 로컬 marketplace 등록·0.1.0 설치·목록 확인 통과.
- Claude Code의 임시 설정·임시 Git 프로젝트에서 `--scope project` 설치와 활성화 확인 통과.
- 양쪽 설치 캐시의 스킬에서 공통 workflow.md 상대 경로가 연결됨을 확인.
- 실제 모델 호출·플레이북의 행동 검증·GitHub 원격 설치는 미실행.

Claude 카탈로그 제출용 아이콘 없음 안내는 남아 있습니다. 로컬 설치 검증에는 영향을
주지 않으며 공개 디렉터리에 제출하려면 해당 배포 요건을 별도로 확인해야 합니다.

## 출처

- [pstack 원본 및 변경 범위](plugins/makep/upstream.md)
- [Claude Code 플러그인 문서](https://code.claude.com/docs/en/plugins/create)
- [OpenAI 플러그인 패키징 문서](https://developers.openai.com/plugins/build/plugins)
- [makep MIT 라이선스](LICENSE), [pstack MIT 라이선스](plugins/makep/LICENSE.pstack)
