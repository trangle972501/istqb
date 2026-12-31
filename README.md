# ISTQB Interactive Learning Lab

Website học ISTQB theo đúng cấu trúc đề cương:

**Khóa học → Chương → Mục → Mục tiêu học tập (LO) → Bài học → Thực hành → Quiz**

- Giao diện tiếng Việt / English (nút VI | EN trên thanh trên cùng).
- Có sẵn:
  - **ISTQB CT-GenAI v1.1**: 5 chương, 37 mục tiêu học tập, bài học VI + EN, bài thực hành, quiz, 1 đề thi thử 40 câu.
  - **ISTQB CTFL v4.0.1**: 6 chương, 64 mục tiêu học tập, bài học VI + EN, bài thực hành, quiz, đề thi thử (42 câu, 2 đề).
  - **ISTQB CT-AI v2.0**: 7 chương, 42 mục tiêu học tập + 8 bài thực hành (H-level), bài học VI + EN, bài thực hành, quiz, đề thi thử (291 câu, 8 đề).
- Mỗi khóa học có **đề thi thử** riêng: chia thành các đề 40 câu, chấm ngay từng câu, có bảng tổng kết đúng/sai và nút làm lại.
- Lưu ý: bản dịch tiếng Việt là không chính thức; bản tiếng Anh của đề cương ISTQB là bản gốc.
- Tiến độ học được lưu trong trình duyệt (localStorage), không cần tài khoản.
- Không cần build: HTML/CSS/JavaScript thuần, chạy được trên GitHub Pages.

## Cấu trúc thư mục

```
index.html                 Trang chính (shell)
css/styles.css             Giao diện
js/app.js                  Ứng dụng (router, bài học, quiz, thực hành, tiến độ, i18n)
data/courses.js            Dữ liệu khóa học — SINH TỰ ĐỘNG, không sửa tay
content/courses.json       Danh sách khóa học (tên, mô tả, trạng thái)
content/source/            Văn bản tiếng Anh trích từ PDF của cả 3 khóa
content/<khóa>/practice-quiz/   Bài thực hành và quiz (VI + EN)
content/<khóa>/translation/     Bản dịch tiếng Việt của bài học và tiêu đề (CT-AI, CTFL)
content/<khóa>/mock-exam/       Đề thi thử: quizz-en.json (câu hỏi EN), vi/part-*.json (bản VI), images/ (ảnh câu hỏi)
scripts/extract_pdf.py     Trích văn bản tiếng Anh từ PDF
scripts/build_content.py   Ghép nguồn thành data/courses.js
scripts/update_content.py  Kiểm tra nguồn, đồng bộ bản dịch, build lại (lệnh chính)
docs/HUONG_DAN_CAP_NHAT.md Hướng dẫn cập nhật nội dung và dịch (tiếng Việt)
AI/ct-genai/vi/            Bản dịch tiếng Việt của đề cương CT-GenAI (nguồn bài học VI của khóa này)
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

Sau mỗi lần sửa file nguồn (đề thi, quiz, bản dịch), chạy:

```bash
python3 scripts/update_content.py       # kiểm tra, đồng bộ bản dịch, build lại data/courses.js
```

Thêm `--translate` (cần biến môi trường `ANTHROPIC_API_KEY`) để tự dịch các câu còn thiếu hoặc đã lỗi thời. Chi tiết và các tình huống thường gặp: [docs/HUONG_DAN_CAP_NHAT.md](docs/HUONG_DAN_CAP_NHAT.md).

Chỉ cần trích lại từ PDF khi đề cương thay đổi:

```bash
pip install pypdf                       # chỉ cần khi trích lại từ PDF
python3 scripts/extract_pdf.py ISTQB-CT-GenAI-Syllabus-v1.1.pdf content/source/ct-genai-v1.1-en.txt
```

Script build sẽ cảnh báo nếu một mục tiêu học tập không có nội dung riêng. Hiện 7 mục tiêu CT-GenAI (1.3.1, 2.3.1, 4.1.1, 5.4.1, 5.5.1, 6.1.1, 6.2.1) có cảnh báo này nhưng vẫn có bài học, lấy từ phần giới thiệu của mục.

### Đề thi thử

Mỗi khóa có thư mục `mock-exam/`:
- `quizz-en.json`: nguồn câu hỏi tiếng Anh. Build chia thành các đề 40 câu.
- `vi/part-*.json`: bản dịch tiếng Việt. Mỗi câu có `explaination` là object khóa theo từng đáp án.
- `images/`: ảnh đính kèm câu hỏi (ghi đường dẫn trong `"images"` của câu).

Khi làm bài, mỗi câu được chấm ngay; với câu nhiều đáp án đúng, bấm "Kiểm tra câu này". Kết thúc, trang hiển thị tổng số câu đúng/sai và các câu sai.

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

1. Thêm mục vào `content/courses.json`.
2. Trích văn bản PDF của khóa đó (`scripts/extract_pdf.py`), rồi thêm một mục vào `COURSE_SOURCES` trong `scripts/build_content.py` (tiền tố mã mục tiêu, ví dụ `FL`, `AI`; thư mục `translation/` và `mock-exam/` nếu có).
3. Viết quiz/thực hành vào `content/<khóa>/practice-quiz/`, đề thi thử vào `content/<khóa>/mock-exam/`.
4. Chạy `python3 scripts/update_content.py`.

## Lưu ý bản quyền

Nội dung đề cương là của **ISTQB®** (bản gốc tiếng Anh và bản dịch tiếng Việt trong repo đều ghi "© ISTQB®"). Bản dịch tiếng Việt là không chính thức, chỉ phục vụ học tập. Nếu đưa website lên GitHub Pages **công khai**, nên cân nhắc việc phân phối lại toàn văn đề cương; có thể giữ repo ở chế độ riêng tư, hoặc chỉ đưa lên phần nội dung tự viết (quiz, thực hành, giao diện).
