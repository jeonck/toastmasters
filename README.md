# toastmasters · Toastmasters Notes

격주 금요일 줌 토스트마스터즈 모임(테이블토픽 / 준비 스피치)의 기록과 표현 은행. **EN / 한 토글**.
Notes and an expression bank for our biweekly Friday Zoom Toastmasters meetings. **EN / 한 toggle** in the header.

Hugo 정적 사이트 (`jeonck/aws-sol-arch` 뼈대 기반 · based on that skeleton). Hugo **0.170.0**.

| 위치 / Where | 내용 / What |
|---|---|
| `content/meetings/` | 모임 1회 = 폴더 1개 (역할, 발표자, 표현, 노트) |
| `content/roles.md` | 역할 가이드 (마스터, 그래머, 평가자 …) |
| `content/expressions.md` | 모든 모임의 표현을 모아 보여 주는 표현 은행 |
| `data/roles.yaml`, `data/expression_types.yaml` | 역할 · 표현 유형 이름 |
| `archetypes/meetings/` | 새 모임 템플릿 |

```sh
hugo new meetings/2026-01-02-topic   # 새 모임 기록
hugo server                          # 미리 보기
hugo                                 # public/ 생성 (배포는 GitHub Actions가 자동으로)
python3 tests/check_site.py          # 빌드 결과 점검
```

**두 언어 작성법:** 본문은 `{{% en %}} … {{% /en %}}` 와 `{{% ko %}} … {{% /ko %}}` 블록으로, 제목·설명은 `title`/`title_ko`, `description`/`description_ko` 로 씁니다. 표현은 front matter의 `expressions:` 에 적으면 표현 은행에 자동으로 모입니다. 기본 언어를 영어로 바꾸려면 `baseof.html` 과 `static/lang.js` 의 `'ko'` 기본값을 `'en'` 으로 바꾸세요.

`meetings/2026-12-18-sample-meeting` 은 예시(`sample: true`)이니 실제 기록을 쌓은 뒤 삭제하세요.

## 개인정보 가드레일 / Privacy guardrails

이 저장소와 사이트는 **공개**입니다. 다른 회원의 정보는 본인 동의 없이 올리지 않습니다.

- **실명 금지:** 역할·발표자·표현 출처(`by`)에는 `data/people.yaml`에 등록한 **별칭**만 씁니다. 별칭과 실제 사람의 대응표는 저장소 밖에 보관하세요.
- **연락처·계정 금지:** 이메일, 전화번호, SNS 계정, 회사명·직장, 주소, 사진, 줌 링크·회의 ID·비밀번호는 적지 않습니다.
- **발언은 익명화:** 개인 사정(건강, 가족, 직장, 재정 등)이 드러나는 발언은 일반화하거나 빼고, 표현 자체만 남깁니다.
- **자동 검사:** `python3 tests/check_privacy.py` — 이메일·전화·주민번호·카드번호·미팅 링크·비밀번호·토큰, 등록되지 않은 이름을 막습니다. 클론마다 `git config core.hooksPath .githooks`로 커밋 전 검사를 켜고, GitHub Actions(`privacy-check`)도 푸시마다 돌립니다.
- 자동 검사는 패턴만 잡습니다. 본문 속 이야기가 누구인지 드러나지 않는지는 올리기 전에 직접 읽어 확인하세요.

Public repo: use registered aliases only (`data/people.yaml`), never real names, contact details, workplaces or meeting credentials; anonymise personal stories; keep the alias-to-person mapping outside the repo. Enable the hook with `git config core.hooksPath .githooks`.
