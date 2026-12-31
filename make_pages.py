# 사용법: python3 make_pages.py 인쇄용.pdf 출력폴더
# 인쇄용 PDF(도련 포함)에서 재단선(TrimBox) 안쪽만 잘라 웹용 쪽 이미지를 만듭니다.
import sys, os, subprocess, glob, tempfile, pypdf
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
os.makedirs(f"{out}/pages", exist_ok=True)
r = pypdf.PdfReader(src); w = pypdf.PdfWriter()
for p in r.pages:
    p.cropbox = p.trimbox; p.mediabox = p.trimbox; w.add_page(p)
tmp = tempfile.mkdtemp(); trim = f"{tmp}/trim.pdf"; w.write(trim)
subprocess.run(["pdftoppm", "-r", "200", "-jpeg", "-jpegopt", "quality=95", trim, f"{tmp}/p"], check=True)
files = sorted(glob.glob(f"{tmp}/p-*.jpg"))
for i, f in enumerate(files, 1):
    im = Image.open(f).convert("RGB")
    W = 1500  # 화면용 가로 크기(2026-12-31 사용자 요청으로 1000→1500)
    im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).save(f"{out}/pages/p{i:02d}.webp", quality=82, method=6)
    im.resize((300, round(im.height * 300 / im.width)), Image.LANCZOS).save(f"{out}/pages/t{i:02d}.webp", quality=70)  # 전체 쪽 보기 섬네일
print(len(files), "pages")
