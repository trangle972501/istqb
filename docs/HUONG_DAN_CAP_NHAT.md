# Hướng dẫn cập nhật nội dung website ISTQB

Tài liệu này dành cho việc **thêm/sửa nội dung** (đề thi thử, bài học, bản dịch tiếng Việt) và **làm mới website** sau khi sửa.

## 1. Cấu trúc nội dung

```
content/
  courses.json                 # thông tin khóa học (tên, mô tả, mã, phiên bản)
  source/                      # văn bản tiếng Anh trích từ PDF đề cương (tạo bằng extract_pdf.py)
  ct-genai/                    # mỗi khóa có cùng cấu trúc
    practice-quiz/             # thực hành và quiz của từng mục tiêu học tập
    mock-exam/
      quizz-en.json            # NGUỒN đề thi thử (tiếng Anh)
      vi/part-*.json           # BẢN DỊCH tiếng Việt của đề thi
      images/                  # ảnh dùng trong câu hỏi (nếu có)
  ct-ai/   ...                 # giống ct-genai, có thêm translation/ (bản dịch bài học, tiêu đề)
  ctfl/    ...                 # giống ct-ai
AI/<khóa>/                     # PDF gốc; AI/ct-genai/vi/ chứa bản dịch markdown của CT-GenAI
scripts/
  extract_pdf.py               # PDF -> văn bản
  build_content.py             # văn bản + JSON -> data/courses.js
  update_content.py            # kiểm tra nguồn, đồng bộ bản dịch, build lại (script chính)
data/courses.js                # file được sinh tự động, KHÔNG sửa tay
```

Quy tắc chung: **chỉ sửa file nguồn** (`quizz-en.json`, `translation/`, `content/source/`, `courses.json`). `data/courses.js` luôn được build lại.

## 2. Cài đặt một lần

Cần Python 3.9 trở lên. Script cập nhật không cần thư viện ngoài.

Chỉ khi cần trích văn bản từ PDF mới cần cài `pypdf`:

```bash
pip install pypdf
```

## 3. Lệnh chính: `update_content.py`

Chạy từ thư mục gốc của repo:

```bash
python3 scripts/update_content.py
```

Lệnh này làm 5 việc theo thứ tự:

1. **Kiểm tra file nguồn đề thi:** id có bị trùng không, đáp án có nằm trong các lựa chọn không, giải thích có khớp với đáp án không, ảnh có tồn tại không.
2. **Kiểm tra bản dịch tiếng Việt:** nhãn đáp án (A/B/C, 1/2/3, a)) phải khớp với bản gốc. Bản dịch không khớp sẽ bị bỏ qua, hiển thị tiếng Anh.
3. **Gắn dấu vân tay:** bản dịch đã kiểm tra được gắn mã băm của câu hỏi gốc (`"src"`). Nhờ đó, nếu sau này bạn sửa câu hỏi tiếng Anh, bản dịch cũ được phát hiện là **lỗi thời**.
4. **Bài học:** với CT-AI và CTFL, kiểm tra `content/<khóa>/translation/ch*.json`. Mỗi mục tiêu học tập có dấu vân tay của nội dung tiếng Anh (tiêu đề, nội dung bài, mục tiêu, thực hành). Bản dịch chưa có dấu vân tay được gắn tự động; bản dịch có dấu vân tay khác với nội dung tiếng Anh hiện tại được báo là **lỗi thời**.
5. **Báo cáo:** số câu đã dịch và đang đúng, số câu thiếu bản dịch, số câu lỗi thời; với bài học, số mục tiêu đã dịch, lỗi thời, thiếu.
6. **Build lại** `data/courses.js`.

Chỉ kiểm tra một khóa:

```bash
python3 scripts/update_content.py --course ctfl
```

### Dịch tự động bằng Claude API

Khi có câu thiếu hoặc lỗi thời, thêm `--translate`:

```bash
export ANTHROPIC_API_KEY="..."          # khóa API của bạn; KHÔNG ghi khóa vào file trong repo
python3 scripts/update_content.py --translate
```

- Script gửi các câu thiếu/lỗi thời theo lô 10 câu, nhận JSON và **kiểm tra** trước khi ghi.
- Bản dịch mới được ghi vào `content/<khóa>/mock-exam/vi/part-auto-<thời gian>.json`.
- Mô hình mặc định là `claude-sonnet-5-6`. Đổi bằng `--model <tên>` hoặc biến `ISTQB_TRANSLATE_MODEL`.
- Nếu một lô lỗi, các câu của lô đó vẫn hiển thị tiếng Anh; chạy lại lệnh là đủ.

Lưu ý: **nên xem lại bản dịch tự động** trước khi dùng cho học viên, đặc biệt các câu có bảng, công thức hoặc đáp án ngắn.

### Dịch thủ công bằng Claude Code

Nếu không dùng API, mở Claude Code trong thư mục repo và nhờ dịch, ví dụ:

> Dịch các câu trong `content/ctfl/mock-exam/quizz-en.json` mà chưa có trong `content/ctfl/mock-exam/vi/` sang tiếng Việt, theo đúng định dạng của các file `vi/part-*.json` hiện có. Sau đó chạy `python3 scripts/update_content.py`.

## 4. Các tình huống thường gặp

### A. Thêm đề thi thử cho một khóa
1. Đặt file câu hỏi vào `content/<khóa>/mock-exam/quizz-en.json`, đúng định dạng (xem mục 5).
2. Nếu có ảnh, đặt vào `content/<khóa>/mock-exam/images/` và ghi đường dẫn trong `"images"` của câu hỏi.
3. Chạy `python3 scripts/update_content.py --translate`.
4. Đề sẽ được chia tự động thành các đề 40 câu.

### B. Sửa nội dung một câu hỏi tiếng Anh
1. Sửa câu trong `quizz-en.json`.
2. Chạy `python3 scripts/update_content.py`. Script báo câu đó là "lỗi thời".
3. Chạy `python3 scripts/update_content.py --translate` để dịch lại, hoặc sửa tay file `vi/part-*.json`, rồi chạy lại lệnh đầu tiên.

Nếu bạn sửa bản dịch tiếng Việt tay, **không cần** xóa dấu vân tay; script chỉ kiểm tra nhãn và khóa giải thích.

### C. Đổi số thứ tự hoặc thêm câu ở giữa file
Không cần làm gì thêm. Số thứ tự hiển thị theo vị trí trong file. Tuy nhiên, **id của mỗi câu phải duy nhất**; script sẽ cảnh báo nếu trùng.

### D. Thay đổi đề cương (PDF) và bài học
1. Đặt PDF mới vào thư mục `AI/<khóa>/`.
2. Trích văn bản:
   ```bash
   python3 scripts/extract_pdf.py AI/ctfl-v4/<file>.pdf content/source/ctfl-v4.0.1-en.txt
   ```
3. Nếu tên file thay đổi, sửa `COURSE_SOURCES` trong `scripts/build_content.py`.
4. Chạy `python3 scripts/update_content.py`.

Sau khi trích lại PDF, chạy `python3 scripts/update_content.py`. Script báo các mục tiêu học tập có bản dịch lỗi thời (ví dụ `3.2.1`). Các mục này vẫn hiển thị tiếng Anh cho đến khi được dịch lại.

Lưu ý: script **chưa** tự dịch bài học. Dịch lại bằng Claude Code, ví dụ:

> Dịch lại các mục lỗi thời trong `content/ct-ai/translation/ch3.json` theo nội dung tiếng Anh hiện tại trong `content/source/ct-ai-v2.0-en.txt`, giữ nguyên định dạng `{title, objective, md}`. Sau đó chạy `python3 scripts/update_content.py`.

Sau khi sửa tay bản dịch bài học, **không** cần xóa `"src"`; chỉ cần đảm bảo mỗi mục có đủ `title`, `objective`, `md`.

Lưu ý: tiêu đề chương và mục (`titles.json`) **không** được kiểm tra lỗi thời.

### E. Sửa thông tin khóa học (tên, mô tả)
Sửa `content/courses.json`, rồi chạy `python3 scripts/update_content.py`. Lưu ý: script không ẩn/hiện khóa theo trạng thái; khóa nào có trong `COURSE_SOURCES` của `build_content.py` mới được đưa vào website.

## 5. Định dạng file đề thi

Mỗi câu hỏi là một object trong mảng JSON:

```json
{
  "id": "12",
  "question": "Câu hỏi (có thể có xuống dòng \\n và **đậm**)",
  "options": ["A. Đáp án một", "B. Đáp án hai", "C. Đáp án ba", "D. Đáp án bốn"],
  "answer": ["B. Đáp án hai"],
  "images": ["content/ctfl/mock-exam/images/12.png"],
  "explaination": {
    "A. Đáp án một": "Sai! Lý do ...",
    "B. Đáp án hai": "Đúng! Lý do ..."
  }
}
```

- `options`: 4 hoặc 5 lựa chọn, có nhãn đầu (A., 1., a)).
- `answer`: một hoặc nhiều đáp án, phải **giống hệt** một chuỗi trong `options`. Nhiều đáp án đúng thì người học phải chọn đủ.
- `explaination`: giải thích cho từng đáp án. Khóa nên là đúng chuỗi đáp án. Nếu khóa bị cắt bằng `...`, script vẫn ghép được theo phần đầu.
- `images`: không bắt buộc.

Bản dịch trong `vi/part-*.json` có cùng cấu trúc, nhưng `options` và khóa `explaination` là bản tiếng Việt, và nhãn đầu giữ nguyên.

## 6. Kiểm tra trên trình duyệt

```bash
python3 -m http.server 8000
```

Mở `http://127.0.0.1:8000` rồi kiểm tra khóa học và đề thi thử ở cả hai ngôn ngữ (nút VI/EN ở góc trên).

Trang vẫn đọc được qua `file://`, nhưng nên dùng máy chủ cục bộ để ảnh và đường dẫn hoạt động chắc chắn.

## 7. Lưu ý về bản quyền

Nội dung đề cương ISTQB® thuộc bản quyền của ISTQB. Bản dịch tiếng Việt là tài liệu học tập không chính thức. Đừng công khai toàn văn nội dung nếu không được phép.

## 8. Lưu ý về bảo mật

- Không ghi `ANTHROPIC_API_KEY` vào bất kỳ file nào trong repo. Dùng biến môi trường trong terminal.
- Không commit file `.env` hoặc file chứa khóa.
