# Toastmasters Notes — 작업 규칙

공개 Hugo 사이트(EN/한 토글). 격주 금요일 줌 모임의 기록과 표현 은행. 푸시하면 GitHub Actions(`pages.yml`)가 개인정보 검사 → 빌드 → 배포한다.

## 사용자가 모임 스크립트를 주면 (영어가 기준, 한글은 번역본)

1. **원본은 절대 저장소에 넣지 않는다.** 필요하면 `input/`(gitignore)에만 둔다. 전체 대본을 페이지에 싣지 않고, 구성한 요약과 짧은 발췌만 쓴다.
2. **먼저 `input/blocklist.txt`를 만든다/갱신한다.** 스크립트에 나온 실명·성·지명·단체명·클럽명·회사명을 한 줄씩. (`tests/check_privacy.py`가 본문 어디서든 잡는다.)
3. **익명화:** 사람은 모임 안에서 등장 순서대로 `Member A, B, C…`(front matter) 또는 역할명(`Toastmaster` 등, 표현의 `by:`)으로만. 대응표는 어디에도 저장하지 않는다. 본문에서도 "the Toastmaster", "a speaker"처럼 쓴다.
4. **개인 사연은 일반화:** 가족·직장·구직·건강·종교·출신·거주지·반려동물 이름 등은 빼거나 "a travel mishap solved by a kind stranger" 수준으로. 표현(언어)만 남긴다. 줌 링크·ID·비밀번호·연락처 금지.
5. **페이지 만들기:** `hugo new meetings/YYYY-MM-DD-slug` 후 아래 구성으로 채운다. 날짜가 스크립트에 없으면 추정하고 사용자에게 알린다. 영어 블록이 기준이고 한글 블록은 같은 내용의 번역.
   - front matter: `title/title_ko`, `description/description_ko`, `formats`, `theme`, `word_of_the_day`, `roles`, `speakers`, `expressions`
   - 본문 섹션(영어/한글 쌍): At a glance · Running order(표) · Theme thought · Role explanations · Prepared speech(구조·핵심) · Evaluation(commend–recommend–commend) · Table Topics(질문/요지 표, 시간) · Grammarian's report · Club business
6. **표현 은행:** 스크립트를 **처음부터 끝까지 한 줄씩 훑어** 구동사·숙어·연어·관용 표현·구어체 뉘앙스·모임 용어·STT 오기(예: cruise→cruse)를 빠짐없이 후보로 뽑은 뒤 추린다. 한 모임에 보통 **35~45개**. 사용자가 표현 목록을 따로 주면 현재 `expressions:`와 대조해 빠진 것만 추가하고, 이미 있는 것·사용자 목록의 부정확한 설명(예: *That said and done*)은 짚어 준다. 유형은 native|great|upgrade|grammar|term(모임 용어). 예문은 스크립트에서 군더더기를 걷어낸 문장, 개인정보 없는 것만. 비원어민 화자의 실수는 **개인에게 귀속시키지 말고** `by` 없이 grammar/upgrade로.
7. **검증:** `hugo` → `python3 tests/check_site.py` → `python3 tests/check_privacy.py` 모두 통과해야 커밋.
8. 사용자에게 알린다: 추정한 날짜, 일반화·삭제한 개인 정보, 표현 개수.

## 기타
- Hugo 0.170.0. 빌드 결과 `public/`은 커밋하지 않는다.
- 커밋 전 훅: `git config core.hooksPath .githooks`.
