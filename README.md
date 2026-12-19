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
hugo                                 # docs/ 생성 (GitHub Pages: main:/docs)
python3 tests/check_site.py          # 빌드 결과 점검
```

**두 언어 작성법:** 본문은 `{{% en %}} … {{% /en %}}` 와 `{{% ko %}} … {{% /ko %}}` 블록으로, 제목·설명은 `title`/`title_ko`, `description`/`description_ko` 로 씁니다. 표현은 front matter의 `expressions:` 에 적으면 표현 은행에 자동으로 모입니다. 기본 언어를 영어로 바꾸려면 `baseof.html` 과 `static/lang.js` 의 `'ko'` 기본값을 `'en'` 으로 바꾸세요.

`meetings/2026-12-18-sample-meeting` 은 예시(`sample: true`)이니 실제 기록을 쌓은 뒤 삭제하세요.
