# ISTQB Interactive Learning Lab

Website học ISTQB theo đúng cấu trúc đề cương:

**Khóa học → Chương → Mục → Mục tiêu học tập (LO) → Bài học → Thực hành → Quiz**

- Giao diện tiếng Việt / English (nút VI | EN trên thanh trên cùng).
- Có sẵn:
  - **ISTQB CT-GenAI v1.1**: 5 chương, 37 mục tiêu học tập, có bài học VI + EN, bài thực hành và quiz.
  - **ISTQB CTFL v4.0.1**: 6 chương, 64 mục tiêu học tập, bài học EN, bài thực hành và quiz EN.
  - **ISTQB CT-AI v2.0**: 7 chương, 42 mục tiêu học tập + 8 bài thực hành (H-level), bài học EN, bài thực hành và quiz EN.
- Nội dung CTFL và CT-AI hiện chỉ có tiếng Anh; ở chế độ VI, các phần này hiển thị tiếng Anh (nội dung và quiz).
- Tiến độ học được lưu trong trình duyệt (localStorage), không cần tài khoản.
- Không cần build: HTML/CSS/JavaScript thuần, chạy được trên GitHub Pages.

## Cấu trúc thư mục

```
index.html                 Trang chính (shell)
css/styles.css             Giao diện
js/app.js                  Ứng dụng (router, bài học, quiz, thực hành, tiến độ, i18n)
data/courses.js            Dữ liệu khóa học — SINH TỰ ĐỘNG, không sửa tay
content/courses.json       Danh sách khóa học (tên, mô tả, trạng thái)
content/source/            Văn bản tiếng Anh trích từ PDF
content/ct-genai/practice-quiz/ch1..ch5.json   Bài thực hành và quiz CT-GenAI (VI + EN)
content/ct-ai/practice-quiz/, content/ctfl/practice-quiz/   Bài thực hành và quiz (EN)
content/source/                 Văn bản tiếng Anh trích từ PDF của cả 3 khóa
scripts/extract_pdf.py     Trích văn bản tiếng Anh từ PDF
scripts/build_content.py   Ghép nguồn thành data/courses.js
AI/ct-genai/vi/            Bản dịch tiếng Việt của đề cương (nguồn bài học VI)
```

## Chạy thử trên máy

Mở trực tiếp `index.html` trong trình duyệt là được. Hoặc chạy máy chủ tĩnh:

```bash
cd /Users/trangle/Documents/learning/istqb
python3 -m http.server 8000
```

Rồi mở http://localhost:8000

## Đưa lên GitHub Pages

1. Đẩy repo lên GitHub (xem lưu ý bản quyền bên dưới).
2. Vào **Settings → Pages**.
3. Mục **Build and deployment**: Source = *Deploy from a branch*, Branch = `main`, thư mục = `/ (root)`.
4. Sau vài phút, trang có địa chỉ `https://<tên-người-dùng>.github.io/<tên-repo>/`.

File `.nojekyll` đã có sẵn để GitHub Pages phục vụ nguyên trạng.

## Thêm / cập nhật nội dung

Bài học được sinh từ đề cương; mỗi lần đổi nguồn hoặc nội dung quiz, chạy lại:

```bash
pip install pypdf                       # chỉ cần khi trích lại từ PDF
python3 scripts/extract_pdf.py ISTQB-CT-GenAI-Syllabus-v1.1.pdf content/source/ct-genai-v1.1-en.txt
python3 scripts/build_content.py        # tạo lại data/courses.js
```

Script sẽ cảnh báo nếu một mục tiêu học tập thiếu bài học hoặc thiếu quiz/thực hành.

### Quiz và thực hành

Mỗi mục tiêu học tập (ví dụ `1.1.2`) có trong thư mục `practice-quiz` của khóa tương ứng (`chN.json`):

```json
{
  "1.1.2": {
    "practice": {
      "vi": { "task": "…", "checklist": ["…", "…"] },
      "en": { "task": "…", "checklist": ["…", "…"] }
    },
    "quiz": {
      "vi": [ { "q": "…", "options": ["A", "B", "C", "D"], "answer": 1, "explain": "…" } ],
      "en": [ { "q": "…", "options": ["A", "B", "C", "D"], "answer": 1, "explain": "…" } ]
    }
  }
}
```

`answer` là chỉ số (0–3) của đáp án đúng. Đạt quiz khi trả lời đúng ít nhất một nửa số câu.

### Thêm khóa học mới (CTFL, CT-AI, …)

1. Thêm mục vào `content/courses.json` (đặt `"status": "available"` khi sẵn sàng).
2. Trích văn bản PDF của khóa đó (`scripts/extract_pdf.py`), rồi thêm một dòng vào `COURSE_SOURCES` trong `scripts/build_content.py` (tiền tố mã mục tiêu, ví dụ `FL`, `AI`).
3. Viết quiz/thực hành vào thư mục `content/<khóa>/practice-quiz/`.

## Lưu ý bản quyền

Nội dung đề cương là của **ISTQB®** (bản gốc tiếng Anh và bản dịch tiếng Việt trong repo đều ghi "© ISTQB®"). Bản dịch tiếng Việt là không chính thức, chỉ phục vụ học tập. Nếu đưa website lên GitHub Pages **công khai**, nên cân nhắc việc phân phối lại toàn văn đề cương; có thể giữ repo ở chế độ riêng tư, hoặc chỉ đưa lên phần nội dung tự viết (quiz, thực hành, giao diện).
