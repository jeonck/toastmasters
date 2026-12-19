---
title: "About this site"
title_ko: "이 사이트에 대해"
description: "What it is, and how to add a new meeting."
description_ko: "무엇을 위한 사이트인지, 새 모임을 어떻게 추가하는지."
---

{{% en %}}
## What this is

A personal notebook for our biweekly Friday Toastmasters meetings on Zoom. Each meeting has a table-topic or speech theme, and roles are shared out — Toastmaster, Grammarian, Evaluators and so on. Here I keep what was said, what was good, and the phrases I want to start using myself.

## Add a meeting

```sh
hugo new meetings/2026-01-02-new-year-goals
```

Fill in the front matter (roles, speakers, expressions) and write the notes under the English and Korean blocks. Run `hugo server` to preview, `hugo` to build `public/` (GitHub Actions deploys on every push to main).

## Two languages, one file

Wrap text in `{{</* en */>}}` … `{{</* /en */>}}` and the Korean twin in `ko`. The **EN / 한** switch in the header shows one language at a time and remembers your choice.

## Privacy

This site is public. Members appear only as aliases such as "Member A" — no real names, contact details, workplaces or Zoom links. Personal stories are generalised; only the language is kept. `python3 tests/check_privacy.py` enforces the mechanical rules before every commit.
{{% /en %}}

{{% ko %}}
## 무엇인가요

격주 금요일 줌으로 모이는 토스트마스터즈 모임의 개인 노트입니다. 모임마다 테이블토픽이나 스피치 주제가 있고, 마스터·그래머리안·평가자 같은 역할을 나눕니다. 무슨 말이 오갔는지, 무엇이 좋았는지, 내가 쓰고 싶은 표현을 이곳에 모읍니다.

## 모임 추가하기

```sh
hugo new meetings/2026-01-02-new-year-goals
```

front matter(역할, 발표자, 표현)를 채우고, 영어 블록과 한글 블록에 노트를 적습니다. `hugo server`로 미리 보고, `hugo`로 `public/`을 만듭니다(배포는 푸시하면 GitHub Actions가 자동으로 합니다).

## 한 파일, 두 언어

영어 글은 `{{</* en */>}}` … `{{</* /en */>}}`, 한글 짝은 `ko`로 감쌉니다. 헤더의 **EN / 한** 버튼이 한 번에 한 언어만 보여 주고, 선택을 기억합니다.

## 개인정보

이 사이트는 공개입니다. 회원은 "Member A" 같은 별칭으로만 등장하며, 실명·연락처·직장·줌 링크는 올리지 않습니다. 개인 사연은 일반화하고 표현만 남깁니다. `python3 tests/check_privacy.py`가 커밋 전에 기계적인 규칙을 검사합니다.
{{% /ko %}}
