---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
title_ko: ""
date: {{ .Date }}
description: ""
description_ko: ""
formats: [table-topics, prepared-speech]   # table-topics | prepared-speech
theme: ""
theme_ko: ""
word_of_the_day:
  word: ""
  meaning: ""
  meaning_ko: ""
  example: ""
roles:
  toastmaster: ""
  table_topics_master: ""
  general_evaluator: ""
  evaluators: []
  grammarian: ""
  ah_counter: ""
  timer: ""
speakers: []
#  - { name: "", title: "", title_ko: "", minutes: "", evaluator: "" }
expressions: []
#  - type: native            # native | great | upgrade | grammar
#    phrase: ""
#    meaning: ""
#    meaning_ko: ""
#    example: ""
#    example_ko: ""
#    note: ""
#    note_ko: ""
#    by: ""                  # who said it
---
# PRIVACY (public site): use only aliases listed in data/people.yaml for every name below.
# No real names, contacts, workplaces or Zoom links. Generalise personal stories.

{{ "{{% en %}}" }}
## Table Topics

- **Question / answered by / takeaway:**

## Prepared speeches

- **Speaker – title:**
  - What worked:
  - Evaluator's feedback:

## Grammarian's report

## Ah-Counter & Timer

## My own speaking — what I said, and a better version
{{ "{{% /en %}}" }}

{{ "{{% ko %}}" }}
## 테이블토픽

- **질문 / 답변자 / 배운 점:**

## 준비 스피치

- **발표자 – 제목:**
  - 좋았던 점:
  - 평가자 피드백:

## 그래머리안 보고

## 군더더기 말 카운터 · 타임키퍼

## 내 발표 — 내가 한 말, 그리고 더 나은 표현
{{ "{{% /ko %}}" }}
