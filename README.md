# Co-Lab 성과집 웹 전자책 뷰어

책장을 넘겨 보는 웹 뷰어입니다. PC는 펼침면, 휴대폰은 한 쪽씩 보입니다.
그대로 GitHub 저장소에 올리고 Pages를 켜면 `아이디.github.io/저장소명` 주소로 열립니다.

## 폴더 구성
| 파일 | 내용 |
|---|---|
| index.html | 뷰어 화면 (고칠 일 거의 없음) |
| book.js | 제목·쪽 수 |
| pages/p01~p44.webp | 화면용 쪽 이미지 (도련 없는 210×297, 가로 1000px) |
| pages/t01~t44.webp | 전체 쪽 보기용 섬네일 (가로 300px) |
| assets/page-flip.browser.js | 책장 넘김 라이브러리 (StPageFlip 2.0.7, MIT) |
| make_pages.py | 인쇄용 PDF → 위 쪽 이미지를 만드는 스크립트 |

## 완성본으로 바꾸는 법
1. 최종 인쇄용 PDF(214×301)를 준비합니다.
2. `python3 make_pages.py 인쇄용.pdf .` (필요: Python3, pypdf, Pillow, poppler의 pdftoppm)
   → pages/ 의 이미지가 새 파일로 바뀝니다.
3. 쪽 수가 44쪽이 아니면 book.js의 pageCount만 고칩니다.

## 내 PC에서 미리 보기
index.html을 더블클릭해도 열립니다. 안 열리면 이 폴더에서 `python -m http.server` 후 http://localhost:8000

## GitHub Pages
저장소에 이 폴더 내용을 그대로 올림 → Settings > Pages > Branch: main / (root) → 저장.
무료 계정은 공개 저장소여야 하고, 파일 하나가 100MB를 넘으면 안 됩니다.

## 저작권 · Copyright
© 2026 제주대학교 글로컬대학사업단 · Global Co-Lab. All rights reserved.
이 저장소의 쪽 이미지(글·사진·디자인)는 저작권법의 보호를 받으며, 허락 없이 복제·배포·재사용할 수 없습니다.
뷰어 코드(index.html)와 assets/page-flip.browser.js(StPageFlip, MIT)는 각 라이선스를 따릅니다.
문의 · Contact: paris23@jejunu.ac.kr
