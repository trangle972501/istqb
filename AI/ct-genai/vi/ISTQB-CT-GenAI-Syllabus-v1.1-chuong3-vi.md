> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

# 3 Quản lý rủi ro của AI tạo sinh trong kiểm thử phần mềm – 160 phút

**Thuật ngữ then chốt:** bảo mật (security), lỗ hổng (vulnerability), quyền riêng tư dữ liệu (data privacy)

**Thuật ngữ then chốt riêng cho AI tạo sinh:** ảo giác (hallucination), temperature (nhiệt độ), lỗi suy luận (reasoning error), thiên lệch (bias), thao túng ngữ cảnh (context manipulation)

**Mục tiêu học tập và mục tiêu thực hành (Hands-on) của Chương 3:**

## 3.1 Ảo giác, lỗi suy luận và thiên lệch

- **GenAI-3.1.1 (K1)** Nhớ lại định nghĩa của ảo giác, lỗi suy luận và thiên lệch trong các hệ thống AI tạo sinh.
- **GenAI-3.1.2 (K3)** Xác định ảo giác, lỗi suy luận và thiên lệch trong đầu ra của LLM.
- **HO-3.1.2a (H1)** Thử nghiệm ảo giác khi kiểm thử với AI tạo sinh.
- **HO-3.1.2b (H1)** Thử nghiệm lỗi suy luận khi kiểm thử với AI tạo sinh.
- **GenAI-3.1.3 (K2)** Tóm tắt các kỹ thuật giảm thiểu ảo giác, lỗi suy luận và thiên lệch của AI tạo sinh trong các tác vụ kiểm thử phần mềm.
- **GenAI-3.1.4 (K1)** Nhớ lại các kỹ thuật giảm thiểu hành vi không xác định (non-deterministic) của LLM.

## 3.2 Rủi ro về quyền riêng tư dữ liệu và bảo mật khi dùng AI tạo sinh trong kiểm thử phần mềm

- **GenAI-3.2.1 (K2)** Giải thích các rủi ro chính về quyền riêng tư dữ liệu và bảo mật khi sử dụng AI tạo sinh trong kiểm thử phần mềm.
- **GenAI-3.2.2 (K2)** Đưa ra ví dụ về các lỗ hổng và rủi ro quyền riêng tư dữ liệu khi sử dụng AI tạo sinh trong kiểm thử phần mềm.
- **GenAI-3.2.3 (K2)** Tóm tắt các chiến lược giảm thiểu nhằm bảo vệ quyền riêng tư dữ liệu và tăng cường bảo mật trong AI tạo sinh cho kiểm thử phần mềm.
- **HO-3.2.3 (H0)** Nhận diện các rủi ro quyền riêng tư dữ liệu và bảo mật trong một tình huống nghiên cứu cho sẵn về AI tạo sinh dùng cho kiểm thử.

## 3.3 Mức tiêu thụ năng lượng và tác động môi trường của AI tạo sinh trong kiểm thử phần mềm

- **GenAI-3.3.1 (K2)** Giải thích tác động của đặc điểm tác vụ và cách sử dụng mô hình lên mức tiêu thụ năng lượng của AI tạo sinh trong kiểm thử phần mềm.
- **HO-3.3.1 (H1)** Dùng một trình mô phỏng để tính năng lượng và lượng phát thải CO₂ cho các tác vụ kiểm thử cho sẵn với AI tạo sinh.

## 3.4 Quy định, tiêu chuẩn và khung thực hành tốt nhất về AI

- **GenAI-3.4.1 (K1)** Nhớ lại các ví dụ về quy định, tiêu chuẩn và khung thực hành tốt nhất về AI liên quan đến AI tạo sinh trong kiểm thử phần mềm.

---

## 3.1 Ảo giác, lỗi suy luận và thiên lệch

Các hệ thống AI tạo sinh, đặc biệt là LLM, dễ mắc một số khuyết tật nhất định, bao gồm ảo giác, lỗi suy luận và thiên lệch. Những khuyết tật này làm giảm chất lượng đầu ra của AI tạo sinh cho các tác vụ kiểm thử, khiến testware được sinh ra không đáp ứng kỳ vọng của tester. Tester cần phát hiện ảo giác, lỗi suy luận và thiên lệch trong đầu ra của LLM, đồng thời phải áp dụng các biện pháp để giảm thiểu rủi ro này.

Hành vi không xác định của LLM (xem mục 1.1.2) khiến các khuyết tật này khó sửa triệt để. Một khuyết tật có vẻ đã được khắc phục với một đầu ra của LLM, nhưng có thể xuất hiện lại trong một cuộc hội thoại khác với cùng LLM đó.

### 3.1.1 Ảo giác, lỗi suy luận và thiên lệch trong AI tạo sinh

**Ảo giác** xảy ra khi LLM tạo ra đầu ra có vẻ sai về mặt sự thật hoặc không liên quan đến tác vụ được giao. Trong kiểm thử phần mềm, ảo giác có thể biểu hiện dưới dạng LLM tạo ra các ca kiểm thử hư cấu hoặc không liên quan, sinh ra kịch bản kiểm thử sai hoặc không hoạt động, hay đề xuất ca kiểm thử để xác minh các tiêu chí chấp nhận không tồn tại. Điều này có thể làm tester hiểu sai và làm mất tính hợp lệ của kết quả kiểm thử.

**Lỗi suy luận** xảy ra khi LLM hiểu sai các cấu trúc logic, như quan hệ nhân quả, logic điều kiện hoặc quy trình giải quyết vấn đề từng bước, dẫn đến kết luận không đúng. Khác với con người, LLM không thực sự có khả năng suy luận logic; chúng dựa vào so khớp mẫu, và điều này có thể dẫn đến lập luận sai khi thực hiện các tác vụ như suy luận toán học (Mirzadeh 2024). Lập kế hoạch kiểm thử và ưu tiên ca kiểm thử là những ví dụ về tác vụ kiểm thử đòi hỏi suy luận logic, nơi LLM có thể mắc lỗi suy luận.

**Thiên lệch** của LLM (Gallegos 2024) bắt nguồn từ dữ liệu mà mô hình được huấn luyện. Những thiên lệch này có thể khiến đầu ra ưu tiên một số loại thông tin, cách tiếp cận hoặc giả định nhất định. Ví dụ, một LLM được huấn luyện chủ yếu trên dữ liệu tiếng Anh có thể đại diện chưa đủ cho các góc nhìn không dùng tiếng Anh. Trong kiểm thử phần mềm, thiên lệch có thể ảnh hưởng đến phản hồi của LLM khi, chẳng hạn, sinh dữ liệu kiểm thử hoặc tinh chỉnh tiêu chí chấp nhận cho ca kiểm thử.

Ảo giác, lỗi suy luận và thiên lệch trong đầu ra của AI tạo sinh xuất phát từ bản chất dữ liệu huấn luyện và những giới hạn vốn có của mô hình transformer (xem Chương 1). Nhận diện và xử lý những thách thức này giúp nâng cao chất lượng kết quả AI tạo sinh trong quy trình kiểm thử.

### 3.1.2 Nhận diện ảo giác, lỗi suy luận và thiên lệch trong đầu ra của LLM

Để tích hợp hiệu quả hệ thống AI tạo sinh vào kiểm thử phần mềm, cần có khả năng phát hiện ảo giác, lỗi suy luận và thiên lệch trong đầu ra của LLM. Tùy loại vấn đề, có thể áp dụng các cách tiếp cận phát hiện khác nhau. Dưới đây là các cách tiếp cận phổ biến, được thực hiện qua rà soát hoặc kết hợp rà soát với kiểm chứng tự động:

**Phát hiện ảo giác:**

- **Đối chiếu chéo:** So sánh đầu ra do AI tạo ra với tài liệu hiện có, yêu cầu và hành vi đã biết của hệ thống. Các công cụ tự động có thể giúp đối chiếu đầu ra với nguồn dữ liệu đã được thiết lập để đánh dấu các điểm không khớp.
- **Tham vấn chuyên gia miền:** Nhờ các chuyên gia trong lĩnh vực xác thực tính chính xác của nội dung được sinh ra. Chuyên môn của họ rất cần thiết để nắm bắt những nhận định tinh tế mà hệ thống tự động có thể bỏ sót.
- **Kiểm tra tính nhất quán:** Xác minh rằng các đầu ra được sinh ra nhất quán với nhau và với thông tin đã biết. Hệ thống tự động có thể giúp nhận ra các mẫu và đánh dấu những mâu thuẫn.

**Phát hiện lỗi suy luận:**

- **Kiểm chứng logic:** Đánh giá luồng logic (ví dụ: tính nhất quán, mạch lạc và cấu trúc lập luận trong văn bản được sinh ra) của nội dung do AI tạo ra, để bảo đảm tính mạch lạc và đúng đắn qua các vòng rà soát. Công cụ tự động có thể hỗ trợ, nhưng các trường hợp phức tạp có thể cần phán đoán của con người.
- **Kiểm thử đầu ra:** Ví dụ, chạy các ca kiểm thử hoặc kịch bản kiểm thử đã sinh ra trên đối tượng kiểm thử để xác minh kết quả. Việc này có thể được tự động hóa một phần hoặc toàn bộ, tùy loại testware được sinh ra.

**Phát hiện thiên lệch:**

- Rà soát xem testware được sinh ra (ví dụ mã kiểm thử hoặc dữ liệu kiểm thử tổng hợp) có thể hiện công bằng và chính xác chiến lược kiểm thử cùng các yêu cầu về độ bao phủ đã định nghĩa hay không.
- Đánh giá các thiên lệch liên quan đến loại kiểm thử, chẳng hạn kiểm thử phi chức năng bị thiếu đại diện trong đầu ra của LLM.

Cách triển khai cụ thể các phương pháp phát hiện này phụ thuộc vào mức rủi ro ước tính của ảo giác, lỗi suy luận hoặc thiên lệch trong tác vụ kiểm thử đang thực hiện với AI tạo sinh.

**Mục tiêu thực hành HO-3.1.2a (H1):** Thử nghiệm ảo giác của AI tạo sinh liên quan đến một tác vụ kiểm thử phần mềm.

Bài tập này tập trung vào việc thử nghiệm các ví dụ về ảo giác của AI tạo sinh liên quan đến kiến thức nền tảng về kiểm thử phần mềm. Người tham gia sẽ thử đặt ít nhất hai LLM vào một tình huống mà LLM bịa ra các yếu tố không liên quan, ví dụ thêm các tiêu chí không tồn tại trong dữ liệu ngữ cảnh đã cho. Các biến thể khác nhau của prompt được thử để kiểm tra ảnh hưởng của cách viết prompt đến ảo giác.

Bài tập giúp tăng cường hiểu biết về cách nhận diện ảo giác của AI tạo sinh trong kiểm thử phần mềm.

**Mục tiêu thực hành HO-3.1.2b (H1):** Thử nghiệm lỗi suy luận của AI tạo sinh trong một tác vụ lập kế hoạch kiểm thử.

Bài tập này trình bày một ví dụ về lỗi suy luận của AI tạo sinh. Bài toán được chọn thuộc lĩnh vực lập kế hoạch kiểm thử, chẳng hạn ước lượng nỗ lực kiểm thử và ưu tiên ca kiểm thử (xem [ISTQB_CTFL] - Chương 5). Dữ liệu đầu vào được thiết kế với mức độ phức tạp nhất định, đòi hỏi kỹ năng giải quyết vấn đề và làm nổi bật những giới hạn của LLM đối với mục đích này. Kết quả của LLM sẽ được so sánh với kết quả chính xác cần đạt được. Ba loại mô hình sẽ được thử nghiệm (LLM, SLM và mô hình suy luận), và các biến thể của prompt được dùng để thử cải thiện kết quả.

Bài tập giúp tăng cường hiểu biết về cách nhận diện lỗi suy luận của AI tạo sinh trong các tác vụ kiểm thử phần mềm đòi hỏi khả năng giải quyết vấn đề logic.

### 3.1.3 Các kỹ thuật giảm thiểu ảo giác, lỗi suy luận và thiên lệch trong tác vụ kiểm thử phần mềm

Để giảm thiểu những kết quả không mong muốn của AI tạo sinh trong kiểm thử phần mềm, có thể áp dụng nhiều chiến lược nhằm giảm ảo giác, lỗi suy luận và thiên lệch. Các vấn đề này dễ xảy ra hơn khi prompt không được thiết kế đúng cách (xem Chương 2) hoặc khi thiếu dữ liệu đầu vào ngữ cảnh liên quan cho một tác vụ kiểm thử. Các kỹ thuật chính để giảm thiểu rủi ro liên quan đến ảo giác, lỗi suy luận và thiên lệch bao gồm:

- **Cung cấp đầy đủ ngữ cảnh:** Bảo đảm prompt chứa mọi thông tin liên quan (xem mục 2.1.1), cung cấp ngữ cảnh toàn diện để hướng dẫn AI tạo ra kết quả chính xác.
- **Chia prompt thành các phần dễ quản lý:** Tách prompt phức tạp thành các bước nhỏ hơn bằng kỹ thuật chuỗi prompt (xem mục 2.1.2), và kiểm tra có hệ thống từng đầu ra trước khi chuyển sang bước tiếp theo. Cách tiếp cận từng bước này có thể giúp phát hiện sớm lỗi suy luận trong quá trình sinh.
- **Dùng định dạng dữ liệu rõ ràng, có thể diễn giải:** Tránh các định dạng có thể mơ hồ hoặc khó để AI tạo sinh diễn giải. Định dạng có cấu trúc và đơn giản giúp mô hình tập trung vào những khía cạnh cốt lõi của tác vụ.
- **Chọn mô hình GenAI phù hợp với tác vụ:** Dùng một LLM được huấn luyện đặc biệt cho tác vụ đang thực hiện (xem mục 5.1.3).
- **So sánh kết quả giữa nhiều mô hình:** Khi phù hợp, đánh giá prompt bằng nhiều LLM và so sánh đầu ra giúp phát hiện lỗi đầu ra và chọn kết quả đáng tin cậy nhất.

Chương 4 giới thiệu hai kỹ thuật bổ trợ nhau để cải thiện kết quả của LLM: **Retrieval-Augmented Generation (RAG)** và **tinh chỉnh (fine-tuning)**.

### 3.1.4 Giảm thiểu hành vi không xác định của LLM

Hành vi không xác định vốn có của LLM (Shuyin 2023) có thể dẫn đến sự khác biệt trong đầu ra, ngay cả khi cùng một đầu vào được cung cấp. Điều này phát sinh từ các quá trình lấy mẫu xác suất được sử dụng trong suy luận. Do đó, việc đạt được kết quả nhất quán và có thể tái lập khi dùng LLM có thể khó khăn, đặc biệt với các đầu ra dài, làm tăng rủi ro về sự biến thiên.

Dù không thể bảo đảm tái lập hoàn toàn, một số chiến lược có thể giúp giảm mức biến thiên:

- **Điều chỉnh tham số temperature của LLM:** Giảm temperature trong quá trình sinh phản hồi (suy luận) làm thu hẹp phân phối xác suất, giảm tính ngẫu nhiên và cho đầu ra nhất quán hơn. Tuy nhiên, cách này cũng hạn chế tính sáng tạo và đa dạng của phản hồi, khiến đầu ra dễ lặp lại hoặc quá cố định.
- **Thiết lập random seed:** Một số triển khai LLM cho phép đặt giá trị seed cho bộ sinh số ngẫu nhiên, bảo đảm cùng một chuỗi số giả ngẫu nhiên (tức là giá trị ngẫu nhiên có tính xác định) được sử dụng, từ đó cải thiện khả năng tái lập.

Giảm rủi ro ảo giác và lỗi suy luận trong đầu ra của LLM đòi hỏi xử lý hành vi không xác định này, ví dụ bằng cách tự động hóa một số khía cạnh của kiểm chứng đầu ra để bảo đảm quy trình đánh giá có cấu trúc và nhất quán.

## 3.2 Rủi ro về quyền riêng tư dữ liệu và bảo mật khi dùng AI tạo sinh trong kiểm thử phần mềm

AI tạo sinh trong kiểm thử kéo theo các rủi ro liên quan đến quyền riêng tư dữ liệu và bảo mật, do việc xử lý thông tin nhạy cảm và các lỗ hổng tiềm ẩn trong hạ tầng kiểm thử dựa trên LLM. Bảo vệ dữ liệu chặt chẽ là yếu tố thiết yếu để ngăn ngừa vi phạm, truy cập trái phép và lộ dữ liệu bí mật.

### 3.2.1 Rủi ro về quyền riêng tư dữ liệu và bảo mật khi sử dụng AI tạo sinh

AI tạo sinh có thể xử lý lượng lớn dữ liệu, trong đó có thể chứa thông tin nhạy cảm hoặc thông tin định danh cá nhân. Điều này đặt ra các mối lo ngại sau về quyền riêng tư dữ liệu:

- **Lộ dữ liệu ngoài ý muốn:** Mô hình AI tạo sinh có thể tạo ra đầu ra vô tình tiết lộ thông tin nhạy cảm.
- **Thiếu kiểm soát việc sử dụng dữ liệu:** Công cụ AI tạo sinh có thể lưu trữ và xử lý dữ liệu nhạy cảm mà không có sự đồng ý hoặc kiểm soát rõ ràng của người dùng. Điều này có thể dẫn đến lạm dụng hoặc truy cập trái phép.
- **Rủi ro tuân thủ:** Sử dụng công cụ AI tạo sinh mà không tuân thủ các quy định bảo vệ dữ liệu, chẳng hạn Quy định chung về bảo vệ dữ liệu (GDPR, Regulation (EU) 2016/679) của Liên minh châu Âu, có thể dẫn đến tranh chấp pháp lý.

Ngoài ra, khi kiểm thử với AI tạo sinh còn phát sinh các rủi ro bảo mật cụ thể, chẳng hạn:

- Hạ tầng kiểm thử dựa trên LLM có thể dễ bị tấn công bảo mật, như vi phạm dữ liệu hoặc truy cập trái phép.
- Kẻ xấu có thể khai thác lỗ hổng của LLM, như các cuộc tấn công thao túng (xem mục 3.2.2), để thay đổi hành vi của mô hình hoặc trích xuất thông tin nhạy cảm.
- Kẻ tấn công có thể cố ý đưa dữ liệu đầu vào độc hại để đánh lừa LLM, làm ảnh hưởng đến độ chính xác hoặc bảo mật của mô hình.

### 3.2.2 Quyền riêng tư dữ liệu và lỗ hổng trong các quy trình và công cụ kiểm thử dùng AI tạo sinh

Bảng sau đây đưa ra một số ví dụ về các vector tấn công trong quy trình và công cụ kiểm thử dùng AI tạo sinh.

| Vector tấn công | Mô tả | Ví dụ |
|---|---|---|
| Thao túng ngữ cảnh (Context manipulation) | Gửi các yêu cầu được thiết kế để trích xuất dữ liệu huấn luyện bí mật. | Làm đầy cửa sổ ngữ cảnh của LLM bằng các prompt rất dài để làm quá tải "bộ nhớ" của AI, khiến nó có thể để lộ các đoạn ngẫu nhiên trong dữ liệu huấn luyện và có khả năng làm lộ thông tin nhạy cảm. |
| Thao túng yêu cầu (Request manipulation) | Đưa vào dữ liệu làm sai lệch đầu ra của AI. | Hình ảnh đánh lừa AI chuyển sang một ngữ cảnh khác, từ đó gây ra ảo giác, ví dụ trong các tiêu chí chấp nhận. |
| Đầu độc dữ liệu (Data poisoning) | Thao túng dữ liệu huấn luyện. | Cung cấp đánh giá giả mạo khi chấm điểm kết quả của một báo cáo kiểm thử do AI tạo ra. |
| Sinh mã độc (Malicious code generation) | Thao túng LLM để sinh ra cửa hậu (ví dụ: lệnh gọi bên ngoài) trong quá trình sử dụng. | Sinh mã để mở một kênh liên lạc với một địa chỉ IP độc hại cụ thể. |

### 3.2.3 Chiến lược giảm thiểu để bảo vệ quyền riêng tư dữ liệu và tăng cường bảo mật khi kiểm thử với AI tạo sinh

Khi AI tạo sinh trở nên phổ biến, cùng với những rủi ro vốn có, các quy định và tiêu chuẩn đang dần ra đời để giảm thiểu chúng (xem mục 3.4.1).

Các quy định bảo vệ dữ liệu như GDPR không cấm trực tiếp việc ứng dụng AI tạo sinh, nhưng đưa ra các biện pháp bảo vệ có thể giới hạn những gì có thể làm, đặc biệt liên quan đến tính hợp pháp và giới hạn mục đích thu thập, xử lý và lưu trữ dữ liệu.

Để giảm thiểu các rủi ro này, tổ chức nên triển khai các biện pháp bảo vệ quyền riêng tư dữ liệu chặt chẽ, bao gồm:

- **Tối thiểu hóa dữ liệu** (data minimization): tránh xử lý dữ liệu nhạy cảm trừ khi được pháp luật cho phép, và chỉ dùng lượng dữ liệu không nhạy cảm cần thiết khi kiểm thử với AI tạo sinh, để giảm rủi ro về quyền riêng tư.
- **Ẩn danh hóa và giả danh hóa dữ liệu** (data anonymization and pseudonymization): che giấu hoặc thay thế thông tin nhạy cảm bằng dữ liệu không thể nhận dạng.
- **Lưu trữ và truyền dữ liệu an toàn:** triển khai mã hóa mạnh và kiểm soát truy cập chặt chẽ.
- **Đào tạo nguồn nhân lực:** tổ chức cần thiết lập các chương trình đào tạo và chính sách rõ ràng để bảo đảm sử dụng công cụ AI tạo sinh có trách nhiệm, thúc đẩy thực hành có đạo đức và giảm thiểu rủi ro tiềm ẩn.

Có thể xem xét thêm các chiến lược giảm thiểu bổ sung khi triển khai AI tạo sinh cho kiểm thử:

- **Rà soát có hệ thống đầu ra được sinh ra:** đánh giá của con người là yếu tố thiết yếu để bảo đảm chất lượng và độ chính xác của các tác vụ kiểm thử dùng AI tạo sinh.
- **Đánh giá bằng cách so sánh với một LLM khác:** dùng nhiều LLM cho cùng một tác vụ và so sánh các phản hồi để đánh giá đầu ra.
- **Lựa chọn môi trường vận hành an toàn:** tùy mức độ bảo mật cần thiết, tổ chức có thể chọn các giải pháp an toàn khác nhau: dùng dịch vụ thương mại an toàn từ nhà cung cấp LLM, vận hành LLM trong một đám mây an toàn, hoặc cài đặt LLM trong hạ tầng của chính tổ chức.
- **Kiểm toán bảo mật và đánh giá lỗ hổng định kỳ:** xác định và khắc phục các điểm yếu trong hệ thống AI tạo sinh.
- **Cập nhật thường xuyên các thực hành bảo mật tốt nhất:** theo dõi các hướng dẫn và công nghệ bảo mật mới nhất.

Các chiến lược này thường bổ sung cho nhau, và cần kết hợp nhiều chiến lược để bảo đảm an toàn dữ liệu khi sử dụng AI tạo sinh. Rất khuyến nghị tham gia các chuyên gia như kỹ sư bảo mật cao cấp, cố vấn pháp lý, Giám đốc công nghệ (CTO) hoặc Giám đốc an ninh thông tin (CISO), nếu tổ chức có các vị trí này.

**Mục tiêu thực hành HO-3.2.3 (H0):** Nhận diện rủi ro quyền riêng tư dữ liệu và bảo mật trong một tình huống nghiên cứu cho sẵn về AI tạo sinh dùng cho kiểm thử.

Buổi trình diễn này minh họa cách rủi ro quyền riêng tư dữ liệu và bảo mật có thể phát sinh khi dùng AI tạo sinh trong kiểm thử phần mềm. Người tham gia sẽ khám phá các tình huống nghiên cứu để nhận diện những mối đe dọa tiềm ẩn, như lỗ hổng của mô hình, truy cập dữ liệu trái phép, hoặc sử dụng sai đầu ra được sinh ra. Họ cũng sẽ tìm hiểu các chiến lược giảm thiểu, bao gồm xử lý dữ liệu an toàn, kiểm soát truy cập chặt chẽ và các thực hành giám sát AI, đồng thời suy ngẫm về các hệ quả đạo đức và thực tiễn.

Khi kết thúc, người tham gia sẽ hiểu các nguyên tắc quyền riêng tư dữ liệu và biết cách nhận diện, xử lý các rủi ro bảo mật trong các điều kiện kiểm thử với AI tạo sinh.

## 3.3 Mức tiêu thụ năng lượng và tác động môi trường của AI tạo sinh trong kiểm thử phần mềm

Các nghiên cứu như (Luccioni 2024a) cho thấy việc huấn luyện và xử lý LLM đòi hỏi sử dụng cường độ cao một số lượng lớn tài nguyên tính toán chuyên dụng. LLM được cung cấp dưới dạng dịch vụ trên web, và việc sử dụng chúng làm tăng tải cho thiết bị, mạng và trung tâm dữ liệu, dẫn đến mức tiêu thụ năng lượng cao hơn.

### 3.3.1 Tác động của việc sử dụng AI tạo sinh đến mức tiêu thụ năng lượng và phát thải CO₂

Không nên đánh giá thấp tác động môi trường của AI tạo sinh, vì mức tiêu thụ năng lượng tăng mạnh khi việc sử dụng gia tăng. Độ phức tạp của tác vụ và tài nguyên tính toán cần thiết ảnh hưởng đến mức tiêu thụ năng lượng. Ví dụ, tạo một ảnh bằng một mô hình AI mạnh có thể tiêu tốn năng lượng bằng việc sạc đầy một chiếc điện thoại thông minh, trong khi tạo văn bản chỉ tiêu tốn một phần nhỏ dung lượng pin (Heikkilä 2023).

Dù khó có được dữ liệu chính xác về tác động môi trường của AI tạo sinh (Luccioni 2024b), có thể thấy rõ rằng các hoạt động tiêu tốn nhiều năng lượng này cộng dồn góp phần đáng kể vào phát thải CO₂ (Berthelot 2024). Mỗi lần tìm kiếm hay tạo văn bản có thể có vẻ nhỏ, nhưng tác động tích lũy từ hàng triệu người dùng trên toàn thế giới gây ra áp lực môi trường đáng kể.

Áp dụng các thực hành tốt, chẳng hạn hạn chế các lượt tương tác không cần thiết với mô hình, là yếu tố then chốt để giảm thiểu rủi ro môi trường do AI tạo sinh gây ra.

**Mục tiêu thực hành HO-3.3.1 (H1):** Dùng một trình mô phỏng để tính năng lượng và lượng phát thải CO₂ cho các tác vụ kiểm thử cho sẵn với AI tạo sinh.

Bài tập này tập trung đánh giá mức tiêu thụ năng lượng và lượng phát thải CO₂ tương ứng của nhiều tác vụ AI tạo sinh khác nhau trong kiểm thử phần mềm. Người tham gia sẽ dùng mô phỏng để tính các chỉ số này, và xem xét cách các đặc điểm tác vụ khác nhau và cách sử dụng mô hình ảnh hưởng đến tác động môi trường.

Khi quan sát các yếu tố khác nhau ảnh hưởng đến mức tiêu thụ năng lượng và phát thải như thế nào, người tham gia sẽ hiểu được những yếu tố chi phối mức tiêu thụ năng lượng của LLM.

## 3.4 Quy định, tiêu chuẩn và khung thực hành tốt nhất về AI

AI tạo sinh đang thay đổi ngành kiểm thử phần mềm bằng cách hỗ trợ tester trong nhiều tác vụ kiểm thử (xem Chương 2). Tuy nhiên, những cơ hội này cũng mang lại rủi ro đáng kể, như lỗi suy luận, quyền riêng tư dữ liệu, lỗ hổng bảo mật và tác động môi trường (xem các mục 3.1, 3.2 và 3.3). Để giải quyết các rủi ro này, cần xem xét các quy định, tiêu chuẩn và khung thực hành tốt nhất chung về AI.

### 3.4.1 Quy định, tiêu chuẩn và khung áp dụng cho AI tạo sinh trong kiểm thử phần mềm

Dưới đây là tổng quan các hướng dẫn chính liên quan đến việc sử dụng AI tạo sinh trong kiểm thử phần mềm:

| Tên / Loại | Mô tả | Ứng dụng trong kiểm thử phần mềm |
|---|---|---|
| ISO/IEC 42001:2023 – Information technology – Artificial intelligence – Management system. Loại: Tiêu chuẩn | Quy định các yêu cầu để quản lý hệ thống AI trong một tổ chức. | Thúc đẩy việc AI tạo sinh trong kiểm thử tuân theo các thực hành được khuyến nghị, tăng tính nhất quán và độ tin cậy. |
| ISO/IEC 23053:2022 – Framework for Artificial Intelligence (AI) Systems Using Machine Learning. Loại: Tiêu chuẩn | Cung cấp khung cho các quy trình vòng đời của hệ thống AI, nhấn mạnh an toàn và minh bạch. | Cung cấp khung cho chất lượng dữ liệu, tính minh bạch và an toàn khi dùng AI tạo sinh cho kiểm thử. |
| EU AI Act. Loại: Quy định | Thiết lập khung pháp lý giải quyết các rủi ro của AI, phân loại ứng dụng theo mức độ rủi ro. Nguồn: (AI Act 2024) | Yêu cầu tuân thủ về tính minh bạch, trách nhiệm giải trình và giảm thiểu thiên lệch đối với AI tạo sinh dùng trong kiểm thử. |
| NIST AI Risk Management Framework (Hoa Kỳ). Loại: Khung | Cung cấp hướng dẫn quản lý rủi ro AI, tập trung vào công bằng, minh bạch và bảo mật. Nguồn: (NIST AI RMF 1.0) | Hỗ trợ tính công bằng và giảm rủi ro cho AI tạo sinh, giúp tránh kết quả kiểm thử bị thiên lệch. |

Khi công nghệ AI và các khung pháp lý liên quan tiếp tục phát triển, các tổ chức kiểm thử cần thường xuyên cập nhật thông tin về những thay đổi trong quy định, tiêu chuẩn, luật quốc gia và các khung thực hành tốt nhất, chẳng hạn như những khung trong bảng trên.
