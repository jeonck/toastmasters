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
6. **표현 은행 — 누락 방지 절차(순서대로, 건너뛰지 않는다):**
   1. **범위는 넓게.** 사용자의 목적은 "훌륭한 표현·원어민 표현 관리"이고 학습자가 놓치기 쉬운 것 전부다: 구동사·숙어·연어(collocation)·관용 표현·구어체 뉘앙스·**모임 용어**(presiding officer, call to order …)·평소 안 쓰는 단어(lapse, endorse, accost …)·**STT 오기 복원**(cruise→cruse, a cost→accosted). "훔칠 만한 멋진 문장"만 고르지 않는다.
   2. **기계적 전수 훑기.** `python3 tools/sweep.py input/script.txt` 를 돌리고, 표시된 **모든 줄**을 처리한다. 그다음 스크립트를 **한 번 더 처음부터 끝까지 직접** 읽는다(스윕이 못 잡는 `split a cab` 같은 연어가 있다). 기억이나 인상에 의존해 "하이라이트"를 고르지 않는다.
   3. **후보 장부.** 채택할 것은 `input/candidates.txt`(한 줄에 하나), 뺄 것은 `input/skipped.txt`(`표현 | 이유`)에 적는다. 장부에 없는 판단은 없다.
   4. **개인정보는 표현을 빼는 이유가 아니다.** 표현은 살리고 예문만 익명화·일반화한다(예: LinkedIn 추천 → "Several colleagues endorsed him…"). 뺄 수 있는 것은 오직 언어적 가치가 없는 것뿐.
   5. **양:** 보통 한 모임 **35~45개**. 20개 안팎이면 훑기가 부족했다는 신호이니 다시 본다.
   6. 사용자가 표현 목록을 따로 주면 현재 `expressions:`와 대조해 빠진 것만 추가하고, 이미 있는 것은 "있음"으로 알리며, 목록의 부정확한 설명(예: *That said and done*)은 짚어 준다.
   7. 유형은 native|great|upgrade|grammar|term. 예문은 스크립트에서 군더더기를 걷어낸 문장. 비원어민 화자의 실수는 **개인에게 귀속시키지 말고** `by` 없이 grammar/upgrade로.
7. **검증:** `hugo` → `python3 tests/check_site.py` → `python3 tests/check_privacy.py` → `python3 tests/check_coverage.py content/meetings/<폴더>` 모두 통과해야 커밋. (커버리지 검사는 `input/candidates.txt`가 있을 때만 동작한다.)
8. 사용자에게 알린다: 추정한 날짜, 일반화·삭제한 개인 정보, 표현 개수, **뺀 후보와 이유**.

## 기타
- Hugo 0.170.0. 빌드 결과 `public/`은 커밋하지 않는다.
- 커밋 전 훅: `git config core.hooksPath .githooks`.
