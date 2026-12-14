> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

# ISTQB Certified Tester – Testing with Generative AI (CT-GenAI) Syllabus v1.1 – Bản dịch tiếng Việt

## Mục lục

1. Chương 1
2. Chương 2
3. Chương 3
4. Chương 4
5. Chương 5
6. Phụ lục A–E
7. Chỉ mục

---

# 1 Giới thiệu về AI tạo sinh trong kiểm thử phần mềm – 100 phút

**Thuật ngữ then chốt:** Không có

**Thuật ngữ then chốt riêng cho AI tạo sinh:** chatbot AI (AI chatbot), cửa sổ ngữ cảnh (context window), học sâu (deep learning), embedding, đặc trưng (feature), LLM nền tảng (foundation LLM), AI tạo sinh (generative AI), generative pre-trained transformer (GPT), LLM được tinh chỉnh theo chỉ dẫn (instruction-tuned LLM), mô hình ngôn ngữ lớn (large language model), học máy (machine learning), mô hình đa phương thức (multimodal model), LLM suy luận (reasoning LLM), AI biểu tượng (symbolic AI), tách token (tokenization), transformer (transformer).

**Mục tiêu học tập và mục tiêu thực hành (Hands-on) của Chương 1:**

## 1.1 Nền tảng và khái niệm chính của AI tạo sinh

- **GenAI-1.1.1 (K1)** Nhớ lại các loại AI: AI biểu tượng, học máy cổ điển, học sâu và AI tạo sinh.
- **GenAI-1.1.2 (K2)** Giải thích những điều cơ bản về AI tạo sinh và mô hình ngôn ngữ lớn.
- **HO-1.1.2 (H1)** Thực hành tách token và đánh giá số lượng token khi dùng LLM cho một tác vụ kiểm thử phần mềm.
- **GenAI-1.1.3 (K2)** Phân biệt LLM nền tảng, LLM được tinh chỉnh theo chỉ dẫn và LLM suy luận.
- **GenAI-1.1.4 (K2)** Viết và thực thi một prompt cho sẵn để giải quyết một tác vụ kiểm thử bằng mô hình LLM đa phương thức.
- **HO-1.1.4 (H1)** Viết và thực thi một prompt cho LLM đa phương thức, dùng cả đầu vào văn bản và hình ảnh, cho một tác vụ kiểm thử phần mềm.

## 1.2 Tận dụng AI tạo sinh trong kiểm thử phần mềm: nguyên tắc cốt lõi

- **GenAI-1.2.1 (K2)** Đưa ra ví dụ về các khả năng chính của LLM đối với tác vụ kiểm thử.
- **GenAI-1.2.2 (K2)** So sánh các mô hình tương tác khi dùng GenAI cho kiểm thử phần mềm.

---

## 1.1 Nền tảng và khái niệm chính của AI tạo sinh

Trí tuệ nhân tạo tạo sinh (GenAI) là một nhánh của trí tuệ nhân tạo, sử dụng các mô hình lớn đã được huấn luyện trước để tạo ra đầu ra giống do con người tạo, chẳng hạn văn bản, hình ảnh hoặc mã nguồn. Mô hình ngôn ngữ lớn (LLM) là các mô hình GenAI được huấn luyện trước trên tập dữ liệu văn bản lớn, nhờ đó chúng hiểu được ngữ cảnh và tạo ra phản hồi phù hợp với prompt của người dùng.

Các khái niệm cốt lõi bao gồm:

- **Tách token** (tokenization): chia văn bản thành các đơn vị nhỏ để xử lý hiệu quả.
- **Cửa sổ ngữ cảnh** (context window): giới hạn lượng thông tin được xét đến cùng lúc, nhằm giữ cho phản hồi liên quan.
- **Mô hình đa phương thức** (multimodal model): có thể xử lý nhiều loại dữ liệu như văn bản, hình ảnh và âm thanh, để tạo ra tương tác phong phú hơn.

Trong kiểm thử phần mềm, các LLM này có thể hỗ trợ nhiều tác vụ trong suốt quy trình kiểm thử, ví dụ: rà soát và cải thiện tiêu chí chấp nhận, sinh ca kiểm thử hoặc kịch bản kiểm thử, xác định khuyết tật tiềm ẩn, phân tích các mẫu khuyết tật, sinh dữ liệu kiểm thử tổng hợp, hoặc hỗ trợ tạo tài liệu.

### 1.1.1 Phổ AI: AI biểu tượng, học máy cổ điển, học sâu và AI tạo sinh

Trí tuệ nhân tạo (AI) là một lĩnh vực rộng, bao gồm nhiều loại công nghệ, mỗi loại có cách giải quyết vấn đề riêng, chẳng hạn AI biểu tượng, học máy cổ điển, học sâu và GenAI (cùng một số công nghệ khác nằm ngoài phạm vi của đề cương này):

- **AI biểu tượng** (symbolic AI) sử dụng hệ thống dựa trên luật để mô phỏng cách con người ra quyết định. Về bản chất, AI biểu tượng biểu diễn tri thức bằng các ký hiệu và luật logic.
- **Học máy cổ điển** (classical machine learning) là cách tiếp cận dựa trên dữ liệu, đòi hỏi chuẩn bị dữ liệu, chọn đặc trưng và huấn luyện mô hình. Nó có thể dùng cho các tác vụ như phân loại khuyết tật và dự đoán vấn đề phần mềm.
- **Học sâu** (deep learning) sử dụng các cấu trúc học máy gọi là mạng nơ-ron (neural network) để tự động học đặc trưng từ dữ liệu. Mô hình học sâu có thể tìm mẫu trong các tập dữ liệu rất lớn và phức tạp, như hình ảnh, video, âm thanh hoặc văn bản, mà người dùng không cần tự định nghĩa đặc trưng. Tuy vậy, trên thực tế vẫn có thể cần con người tham gia, ví dụ như gán nhãn dữ liệu, điều chỉnh mô hình hoặc kiểm chứng kết quả.
- **AI tạo sinh** (generative AI) sử dụng các kỹ thuật học sâu để tạo ra nội dung mới (văn bản, hình ảnh, mã nguồn) bằng cách học và bắt chước các mẫu có trong dữ liệu huấn luyện. Các mô hình như LLM có thể sinh văn bản, viết mã, và mô phỏng suy luận hoặc giải quyết vấn đề trong phạm vi dữ liệu huấn luyện của chúng.

Tóm lại, lĩnh vực AI đã phát triển theo nhiều hướng, mỗi hướng có điểm mạnh và hạn chế riêng. Lợi thế chính của GenAI trong kiểm thử phần mềm là nó sử dụng các mô hình đã huấn luyện sẵn, có thể áp dụng trực tiếp cho tác vụ kiểm thử mà không cần thêm giai đoạn huấn luyện. Tuy nhiên, cách làm này đi kèm một số rủi ro (xem Mục 3.1).

### 1.1.2 Những điều cơ bản về AI tạo sinh và LLM

Dựa trên mô hình học sâu transformer tạo sinh được huấn luyện trước (GPT), các LLM được huấn luyện trên tập dữ liệu rất lớn, bao gồm sách, bài báo và trang web. **Mô hình ngôn ngữ nhỏ** (SLM) là các mô hình gọn hơn LLM, có ít tham số hơn, được thiết kế để cung cấp giải pháp GenAI nhẹ và tập trung vào một việc cụ thể.

LLM có thể xử lý các sắc thái của ngôn ngữ và tạo ra nội dung mạch lạc. Hai khái niệm chính giúp LLM xử lý và sinh nội dung là **tách token** và **embedding**. Hai quá trình này chuyển ngôn ngữ thành dạng số để mô hình xử lý hiệu quả.

- **Tách token** trong mô hình ngôn ngữ là quá trình chia văn bản thành các đơn vị nhỏ hơn gọi là **token**. Một token có thể nhỏ như một ký tự hoặc lớn như một từ con (sub-word) hay một từ. Khi xử lý một câu, LLM trước hết tách câu thành các token để hiểu từng token riêng lẻ, đồng thời vẫn giữ được ngữ cảnh chung.
- **Embedding** là biểu diễn dạng số của token, mã hóa các quan hệ về ngữ nghĩa, cú pháp và ngữ cảnh ở dạng phù hợp cho mô hình GenAI xử lý. Mỗi token được chuyển thành một vector trong không gian nhiều chiều, nắm bắt thông tin tinh tế về nghĩa và cách dùng. Các token có nghĩa hoặc vai trò ngữ cảnh tương tự sẽ có embedding nằm gần nhau trong không gian này. Nhờ đó, LLM hiểu được quan hệ giữa các từ, giữ được ngữ cảnh, và tạo ra phản hồi mạch lạc, phù hợp với ngữ cảnh.

LLM sử dụng kiến trúc mạng nơ-ron gọi là **transformer**. Mô hình transformer giỏi các tác vụ ngôn ngữ vì xử lý được ngữ cảnh của các chuỗi văn bản dài và học được cách các token liên quan đến nhau. Khi **suy luận** (inference), LLM dự đoán token tiếp theo trong chuỗi, dựa trên các quan hệ đã học để tạo ra văn bản mạch lạc và phù hợp ngữ cảnh. Mô hình transformer có thể tạo ra văn bản mới có tính hợp lý về mặt thống kê, dựa trên dữ liệu huấn luyện và prompt. Nhưng **hợp lý không nhất thiết là đúng**.

> 📝 *Ghi chú dịch:* "plausible" được dịch là "hợp lý về mặt thống kê" thay vì "đáng tin", vì câu này nhấn mạnh việc văn bản nghe có vẻ đúng nhưng chưa chắc đúng. Đây là lý do cần kiểm chứng kết quả của LLM.

LLM thể hiện **hành vi không xác định** (non-deterministic), chủ yếu do bản chất xác suất của cơ chế suy luận và các thiết lập siêu tham số. Tính ngẫu nhiên này có thể làm đầu ra khác nhau ngay cả khi cùng một đầu vào được đưa vào nhiều lần.

Trong LLM, **cửa sổ ngữ cảnh** là lượng văn bản đứng trước, đo bằng token, mà mô hình có thể xem xét khi tạo phản hồi. Cửa sổ ngữ cảnh lớn hơn giúp mô hình giữ được tính mạch lạc trên các đoạn văn dài hơn, ví dụ khi phân tích các log kiểm thử lớn. Tuy nhiên, tăng số token trong cửa sổ ngữ cảnh cũng làm tăng độ phức tạp tính toán và thời gian xử lý mà mô hình cần để hoạt động hiệu quả.

**Mục tiêu thực hành HO-1.1.2 (H1):** Thực hành tách token và đánh giá số lượng token khi dùng LLM cho một tác vụ kiểm thử phần mềm.

Bài thực hành này giúp học viên phát triển hiểu biết thực tế về tách token và tác động của nó khi làm việc với LLM. Bài gồm hai phần chính:

- **Tách token:** dùng một bộ tách token (tokenizer) để chia một đoạn văn mẫu thành các token riêng lẻ. Quan sát kết quả để xem từ, dấu câu và cụm từ được biểu diễn như thế nào, và tìm ra các mẫu hoặc sắc thái trong cách tách.
- **Đánh giá số lượng token:** đo số token được tạo ra từ nhiều đầu vào văn bản khác nhau. Phân tích xem số lượng token ảnh hưởng thế nào đến hiệu năng mô hình, đặc biệt liên quan đến giới hạn của cửa sổ ngữ cảnh và hiệu quả xử lý.

Khi hoàn thành bài thực hành, học viên sẽ dự đoán tốt hơn cách các cấu trúc văn bản và độ dài đầu vào khác nhau ảnh hưởng đến tương tác với LLM.

### 1.1.3 LLM nền tảng, LLM được tinh chỉnh theo chỉ dẫn và LLM suy luận

LLM được phát triển qua các giai đoạn huấn luyện ngày càng chuyên biệt để nâng cao hiệu quả trên nhiều tác vụ. Các giai đoạn này tạo thành ba nhóm chính: **LLM nền tảng**, **LLM được tinh chỉnh theo chỉ dẫn** và **LLM suy luận**.

- **LLM nền tảng** (foundation LLM) là các mô hình đa dụng, được huấn luyện trên tập dữ liệu rất lớn và đa dạng, gồm văn bản, mã nguồn, hình ảnh và các phương thức khác. Việc huấn luyện trước sâu rộng giúp chúng hỗ trợ nhiều tác vụ trong các lĩnh vực như xử lý ngôn ngữ tự nhiên, thị giác máy tính và nhận dạng giọng nói. Dù mạnh mẽ và linh hoạt, mô hình nền tảng thường cần được điều chỉnh thêm để đáp ứng yêu cầu của từng tác vụ cụ thể.
- **LLM được tinh chỉnh theo chỉ dẫn** (instruction-tuned LLM) được tạo ra từ mô hình nền tảng, và được tinh chỉnh bằng các tập dữ liệu ghép prompt với phản hồi mong đợi. Giai đoạn này giúp mô hình bám sát chỉ dẫn của con người, nâng cao khả năng sử dụng trong thực tế. Quá trình tinh chỉnh tối ưu hóa việc bám sát tác vụ, tuân theo chỉ dẫn và tính mạch lạc của phản hồi, qua đó cải thiện khả năng hiểu và thực hiện đúng ý định của người dùng.
- **LLM suy luận** (reasoning LLM) mở rộng các mô hình được tinh chỉnh theo chỉ dẫn, bằng cách nhấn mạnh các năng lực nhận thức có cấu trúc như suy diễn logic, giải quyết vấn đề nhiều bước và suy luận theo chuỗi suy nghĩ (chain-of-thought reasoning). Các mô hình này được huấn luyện hoặc tinh chỉnh thêm trên những tác vụ được chọn lọc, đòi hỏi hiểu ngữ cảnh, các bước suy luận trung gian và tổng hợp thông tin phức tạp. Nhờ vậy, chúng phù hợp hơn với các tác vụ có tải nhận thức cao, kể cả trong các lĩnh vực kỹ thuật.

Trong các ứng dụng GenAI cho kiểm thử phần mềm, cả LLM được tinh chỉnh theo chỉ dẫn (đôi khi được gọi là LLM không suy luận) và LLM suy luận đều được sử dụng. Việc chọn loại nào phụ thuộc vào độ phức tạp và nhu cầu suy luận của tác vụ kiểm thử cụ thể.

### 1.1.4 LLM đa phương thức và mô hình thị giác–ngôn ngữ

LLM đa phương thức mở rộng mô hình transformer truyền thống để xử lý nhiều loại dữ liệu, gồm văn bản, hình ảnh, âm thanh và video. Các mô hình này được huấn luyện trên tập dữ liệu lớn và đa dạng, giúp chúng học được mối quan hệ giữa các loại dữ liệu khác nhau. Để xử lý nhiều phương thức, quá trình tách token được điều chỉnh cho từng loại dữ liệu; ví dụ, hình ảnh được chuyển thành embedding bằng các **mô hình thị giác–ngôn ngữ** (vision-language model) trước khi được đưa vào transformer.

Mô hình thị giác–ngôn ngữ, là một tập con của LLM đa phương thức, tích hợp thông tin hình ảnh và văn bản để thực hiện các tác vụ như chú thích ảnh (image captioning), trả lời câu hỏi về hình ảnh (visual question answering), và phân tích tính nhất quán giữa đầu vào văn bản và hình ảnh.

Trong kiểm thử phần mềm, LLM đa phương thức, đặc biệt là LLM được bổ sung mô hình thị giác–ngôn ngữ, mang lại nhiều cơ hội đáng kể. Chúng có thể phân tích các thành phần trực quan của ứng dụng, như ảnh chụp màn hình và wireframe giao diện, cùng với mô tả văn bản đi kèm như báo cáo khuyết tật hoặc câu chuyện người dùng (user story). Khả năng này giúp tester phát hiện chênh lệch giữa kết quả mong đợi và các thành phần hiển thị thực tế trên ảnh chụp màn hình. Ngoài ra, LLM được bổ sung mô hình thị giác–ngôn ngữ có thể sinh các ca kiểm thử thực tế, phong phú, kết hợp cả dữ liệu văn bản lẫn dấu hiệu trực quan, qua đó tăng độ bao phủ tổng thể.

**Mục tiêu thực hành HO-1.1.4 (H1):** Viết và thực thi một prompt cho sẵn để giải quyết một tác vụ kiểm thử, bằng LLM đa phương thức.

Bài tập này gồm việc viết và thực thi một prompt cho sẵn dành cho LLM đa phương thức, dùng cả đầu vào văn bản lẫn hình ảnh, để giải quyết một tác vụ kiểm thử theo hai bước:

- **Rà soát đầu vào:** xem lại prompt và dữ liệu đầu vào (văn bản và hình ảnh).
- **Thực thi prompt và kiểm chứng kết quả thực tế:** dùng LLM đa phương thức để nhập cả hình ảnh và văn bản, rồi kiểm tra phản hồi của mô hình.

Bài tập minh họa cách dùng LLM đa phương thức cho các tác vụ có cả đầu vào văn bản và hình ảnh trong ca sử dụng kiểm thử phần mềm, bao gồm việc nhận ra lợi ích và những thách thức tiềm ẩn.

---

## 1.2 Tận dụng AI tạo sinh trong kiểm thử phần mềm: nguyên tắc cốt lõi

AI tạo sinh mang lại những khả năng mang tính chuyển đổi trong nhiều hoạt động kiểm thử. LLM làm tốt việc xử lý ngôn ngữ tự nhiên và mã nguồn, sinh văn bản và mã mạch lạc, trả lời câu hỏi, tóm tắt thông tin, dịch ngôn ngữ, và phân tích hình ảnh trong bối cảnh đa phương thức.

Người làm kiểm thử ở mọi vai trò đều có thể tận dụng GenAI theo hai cách bổ trợ cho nhau: thông qua **chatbot GenAI**, cung cấp phản hồi tức thì cho các câu hỏi; và thông qua **ứng dụng dựa trên LLM** được tích hợp vào các công cụ kiểm thử.

### 1.2.1 Các khả năng chính của LLM cho tác vụ kiểm thử

LLM có thể hiểu yêu cầu, đặc tả, ảnh chụp màn hình, mã nguồn, ca kiểm thử và báo cáo khuyết tật. Nhờ vậy, chúng là công cụ giúp làm rõ thông tin cần thiết trong suốt quy trình kiểm thử, cũng như sinh ra các thành phần của **testware** (sản phẩm kiểm thử). Dưới đây là một số khả năng chính của LLM liên quan đến kiểm thử phần mềm:

- **Phân tích và cải thiện yêu cầu:** LLM có thể giúp phân tích yêu cầu và các thành phần khác của cơ sở kiểm thử, bằng cách phát hiện chỗ mơ hồ, mâu thuẫn hoặc thiếu thông tin. Chúng có thể đặt ra những câu hỏi có ý nghĩa để làm rõ yêu cầu trong các buổi trao đổi với các bên liên quan.
- **Hỗ trợ tạo ca kiểm thử:** LLM có thể giúp sinh ca kiểm thử và đề xuất mục tiêu kiểm thử dựa trên yêu cầu hệ thống, câu chuyện người dùng hoặc bất kỳ thành phần nào khác của cơ sở kiểm thử.
- **Sinh test oracle:** LLM có thể giúp sinh kết quả mong đợi.
- **Sinh dữ liệu kiểm thử:** LLM có thể sinh tập dữ liệu, thiết lập giá trị biên và tạo các tổ hợp dữ liệu kiểm thử khác nhau.
- **Hỗ trợ tự động hóa kiểm thử:** LLM có thể sinh kịch bản kiểm thử từ mô tả ca kiểm thử, và cải thiện các kịch bản hiện có bằng cách đề xuất thay đổi và xác định kỹ thuật kiểm thử phù hợp.
- **Phân tích kết quả kiểm thử:** LLM có thể giúp phân tích kết quả bằng cách tóm tắt và phân loại các bất thường theo mức độ nghiêm trọng và mức độ ưu tiên.
- **Tạo testware:** LLM có thể giúp tạo các tài liệu như kế hoạch kiểm thử, báo cáo kiểm thử và báo cáo khuyết tật, đồng thời cập nhật chúng khi dự án thay đổi.

Các khả năng này cho thấy LLM có thể tác động đến nhiều khía cạnh của kiểm thử phần mềm, xuyên suốt toàn bộ quy trình kiểm thử.

### 1.2.2 Chatbot AI và ứng dụng kiểm thử dựa trên LLM

Chatbot AI và các ứng dụng kiểm thử dựa trên LLM đều có thể hỗ trợ người kiểm thử, dù khác nhau về chức năng, mức độ linh hoạt và cách tích hợp.

**Chatbot AI** cung cấp giao diện hội thoại thân thiện, cho phép người kiểm thử trao đổi trực tiếp với LLM. Kiểu tương tác bằng ngôn ngữ tự nhiên này cho phép người kiểm thử nhập câu hỏi, lệnh hoặc prompt, rồi nhận phản hồi tức thì và có nhận biết ngữ cảnh. Thông qua các kỹ thuật như chuỗi prompt (prompt chaining), người kiểm thử có thể tinh chỉnh đầu ra qua nhiều vòng. Vì vậy, chatbot đặc biệt hiệu quả với các tác vụ thường ngày, kiểm thử khám phá, và cả việc làm quen công việc cho tester mới, bằng cách cung cấp nhanh quyền truy cập vào kiến thức và thực hành kiểm thử.

Các chatbot AI này đặc biệt hữu ích trong những tình huống cần phản hồi nhanh, làm rõ khái niệm kiểm thử, hoặc khám phá động các yêu cầu và ca kiểm thử tiềm năng. Giao diện trực quan giúp chúng dễ tiếp cận ngay cả với các bên liên quan không chuyên về kỹ thuật, từ đó mở rộng đối tượng người dùng và khuyến khích áp dụng rộng rãi hơn.

**Ứng dụng kiểm thử dựa trên LLM** (LLM-powered testing applications) thì ngược lại. Đó là việc tích hợp khả năng của LLM thông qua API để thực hiện các tác vụ kiểm thử được định nghĩa rõ ràng và thường được tự động hóa. Các ứng dụng này mang lại khả năng tùy biến và mở rộng cao hơn, cho phép tổ chức và nhà cung cấp công cụ nhúng GenAI vào các framework kiểm thử hiện có. Nhờ đó, có thể tự động hóa những việc lặp lại hoặc phức tạp như sinh ca kiểm thử, phân tích khuyết tật hoặc tổng hợp dữ liệu kiểm thử. Trong các triển khai nâng cao hơn, tổ chức có thể tạo ra **AI agent** (tác tử AI) được thiết kế riêng để đảm nhận những vai trò kiểm thử nhất định (xem Chương 4).

Dù người kiểm thử tương tác với LLM bằng cách nào, qua chatbot hay ứng dụng tích hợp, việc triển khai GenAI thành công trong kiểm thử đều đòi hỏi **kỹ thuật prompt** tốt (xem Chương 2). Các prompt được thiết kế cẩn thận và chỉ dẫn rõ ràng, cụ thể là điều cần thiết để tăng khả năng đầu ra do LLM tạo ra chính xác, phù hợp và đúng với mục tiêu kiểm thử. Cách làm này giúp tối đa hóa giá trị mà GenAI mang lại, và hỗ trợ ổn định, đáng tin cậy hơn cho nhiều hoạt động kiểm thử.


---

# 2 Kỹ thuật prompt để kiểm thử phần mềm hiệu quả – 365 phút

**Thuật ngữ then chốt:** tiêu chí chấp nhận (acceptance criteria), kịch bản kiểm thử (test script), ca kiểm thử (test case), điều kiện kiểm thử (test condition), dữ liệu kiểm thử (test data), thiết kế kiểm thử (test design), báo cáo kiểm thử (test report)

**Thuật ngữ then chốt riêng cho AI tạo sinh:** prompt few-shot (few-shot prompting), meta prompting, xử lý ngôn ngữ tự nhiên (NLP), prompt one-shot (one-shot prompting), prompt (prompt), chuỗi prompt (prompt chaining), kỹ thuật prompt (prompt engineering), system prompt (system prompt), user prompt (user prompt), prompt zero-shot (zero-shot prompting)

**Mục tiêu học tập và mục tiêu thực hành (Hands-on) của Chương 2:**

## 2.1 Phát triển prompt hiệu quả

- **GenAI-2.1.1 (K2)** Đưa ra ví dụ về cấu trúc của prompt dùng trong AI tạo sinh cho kiểm thử phần mềm.
- **HO-2.1.1 (H0)** Quan sát một số prompt cho sẵn dùng cho tác vụ kiểm thử phần mềm, xác định trong mỗi prompt các thành phần: vai trò, ngữ cảnh, chỉ dẫn, dữ liệu đầu vào, ràng buộc và định dạng đầu ra.
- **GenAI-2.1.2 (K2)** Phân biệt các kỹ thuật prompt cốt lõi cho kiểm thử phần mềm.
- **HO-2.1.2a (H0)** Quan sát các minh họa về chuỗi prompt, prompt few-shot và meta prompting áp dụng cho tác vụ kiểm thử phần mềm.
- **HO-2.1.2b (H1)** Xác định các kỹ thuật kỹ thuật prompt nào được sử dụng trong các ví dụ cho sẵn.
- **GenAI-2.1.3 (K2)** Phân biệt system prompt và user prompt.

## 2.2 Áp dụng kỹ thuật prompt vào tác vụ kiểm thử phần mềm

- **GenAI-2.2.1 (K3)** Áp dụng AI tạo sinh vào các tác vụ phân tích kiểm thử.
- **HO-2.2.1a (H2)** Thực hành viết prompt đa phương thức để sinh tiêu chí chấp nhận cho một câu chuyện người dùng dựa trên wireframe GUI.
- **HO-2.2.1b (H2)** Thực hành chuỗi prompt và kiểm chứng bởi con người để phân tích dần một câu chuyện người dùng cho sẵn và tinh chỉnh tiêu chí chấp nhận.
- **GenAI-2.2.2 (K3)** Áp dụng AI tạo sinh vào các tác vụ thiết kế kiểm thử và triển khai kiểm thử.
- **HO-2.2.2a (H2)** Thực hành sinh ca kiểm thử chức năng từ câu chuyện người dùng bằng AI tạo sinh, dùng chuỗi prompt, prompt có cấu trúc và meta prompting.
- **HO-2.2.2b (H2)** Dùng kỹ thuật prompt few-shot để sinh điều kiện kiểm thử và ca kiểm thử theo kiểu Gherkin từ câu chuyện người dùng.
- **HO-2.2.2c (H2)** Dùng chuỗi prompt để ưu tiên các ca kiểm thử trong một bộ kiểm thử cho sẵn, có tính đến mức ưu tiên và các phụ thuộc cụ thể.
- **GenAI-2.2.3 (K3)** Áp dụng AI tạo sinh vào kiểm thử hồi quy tự động.
- **HO-2.2.3a (H2)** Thực hành prompt few-shot để tạo và quản lý kịch bản kiểm thử hướng từ khóa (keyword-driven).
- **HO-2.2.3b (H2)** Thực hành viết prompt có cấu trúc để phân tích báo cáo kiểm thử trong bối cảnh kiểm thử hồi quy.
- **GenAI-2.2.4 (K3)** Áp dụng AI tạo sinh vào giám sát kiểm thử và kiểm soát kiểm thử.
- **HO-2.2.4 (H0)** Quan sát các chỉ số giám sát kiểm thử do AI tạo sinh chuẩn bị từ dữ liệu kiểm thử.
- **GenAI-2.2.5 (K3)** Chọn và áp dụng kỹ thuật prompt phù hợp với bối cảnh và tác vụ kiểm thử cho trước.
- **HO-2.2.5 (H1)** Chọn và áp dụng kỹ thuật prompt phù hợp với bối cảnh cho một tác vụ kiểm thử cho trước.

## 2.3 Đánh giá kết quả AI tạo sinh và tinh chỉnh prompt cho tác vụ kiểm thử phần mềm

- **GenAI-2.3.1 (K2)** Hiểu các chỉ số đánh giá kết quả của AI tạo sinh trên tác vụ kiểm thử.
- **HO-2.3.1 (H0)** Quan sát cách dùng các chỉ số để đánh giá kết quả của AI tạo sinh trên một tác vụ kiểm thử.
- **GenAI-2.3.2 (K2)** Đưa ra ví dụ về các kỹ thuật đánh giá và tinh chỉnh prompt lặp đi lặp lại.
- **HO-2.3.2 (H1)** Đánh giá và tối ưu hóa một prompt cho một tác vụ kiểm thử cho trước.

---

## 2.1 Phát triển prompt hiệu quả

Thiết kế prompt hiệu quả làm tăng khả năng công cụ AI tạo sinh thực hiện tác vụ kiểm thử phần mềm một cách chính xác và hiệu quả, và giúp tester nhận được kết quả hữu ích từ LLM. Một prompt có cấu trúc gồm nhiều thành phần khác nhau (xem mục 2.1.1). Mỗi thành phần góp phần làm prompt rõ ràng và chính xác hơn, từ đó truyền đạt hiệu quả yêu cầu và kỳ vọng tới LLM.

Nhiều kỹ thuật prompt giúp nâng cao hiệu quả của prompt trong kiểm thử phần mềm. Các kỹ thuật như chuỗi prompt, prompt few-shot và meta prompting giúp giải quyết những thách thức kiểm thử phức tạp (xem mục 2.1.2).

Việc kết hợp prompt có cấu trúc (xem mục 2.1.1) với các kỹ thuật prompt cốt lõi nhằm đạt kết quả tốt khi truy vấn LLM cho các tác vụ kiểm thử phần mềm (xem mục 2.1.3).

### 2.1.1 Cấu trúc prompt cho AI tạo sinh trong kiểm thử phần mềm

Một prompt có cấu trúc dành cho kiểm thử phần mềm thường gồm sáu thành phần:

- **Vai trò** (role): xác định góc nhìn hoặc vai (persona) mà mô hình GenAI nên đảm nhận khi tạo phản hồi. Việc chỉ định vai trò giúp LLM xác định trách nhiệm của mình và chọn giọng điệu hoặc cách tiếp cận phù hợp, chẳng hạn đóng vai một tester, trưởng nhóm kiểm thử hoặc kỹ sư tự động hóa kiểm thử.
- **Ngữ cảnh** (context): cung cấp thông tin nền mà mô hình GenAI cần để xác định các điều kiện kiểm thử. Bao gồm chi tiết về đối tượng kiểm thử, chức năng cụ thể cần kiểm thử, và mọi thông tin ngữ cảnh liên quan khác.
- **Chỉ dẫn** (instruction): các yêu cầu được đưa ra cho GenAI, mô tả tác vụ cụ thể cần thực hiện. Chỉ dẫn rõ ràng, mang tính mệnh lệnh và súc tích sẽ bao gồm mô tả tác vụ và mọi yêu cầu liên quan đến tác vụ đó.
- **Dữ liệu đầu vào** (input data): mọi thông tin cần thiết để thực hiện tác vụ, như câu chuyện người dùng, tiêu chí chấp nhận, ảnh chụp màn hình, mã nguồn, ca kiểm thử hiện có hoặc ví dụ đầu ra. Cung cấp dữ liệu đầu vào chi tiết và có cấu trúc giúp LLM tạo ra kết quả chính xác hơn và nhận biết đúng ngữ cảnh hơn.
- **Ràng buộc** (constraints): mô tả các hạn chế hoặc lưu ý đặc biệt mà LLM phải tuân theo. Ràng buộc giúp xác định cách áp dụng chỉ dẫn lên dữ liệu đầu vào.
- **Định dạng đầu ra** (output format): mô tả định dạng, cấu trúc hoặc đặc điểm mong đợi của phản hồi. Các chỉ dẫn này giúp định hình đầu ra của LLM.

Các thành phần này tạo thành cấu trúc cơ bản của prompt. Cấu trúc này nên được kết hợp với việc áp dụng các kỹ thuật prompt (xem mục 2.1.2), tùy thuộc vào tác vụ cần thực hiện và LLM được sử dụng.

**Mục tiêu thực hành HO-2.1.1 (H0):** Quan sát và phân tích các thành phần của prompt.

Trong một buổi trình diễn, một số prompt có cấu trúc được thử nghiệm trên chatbot AI, mỗi prompt được điều chỉnh cho một tác vụ kiểm thử phần mềm cụ thể. Các prompt này theo định dạng có cấu trúc gồm sáu thành phần chính: vai trò, ngữ cảnh, chỉ dẫn, dữ liệu đầu vào, ràng buộc và định dạng đầu ra. Buổi trình diễn nhằm hỗ trợ việc quan sát và phân tích các prompt có cấu trúc này, làm nổi bật cách mỗi thành phần góp phần cung cấp thông tin chính xác, phù hợp và có thể hành động được cho LLM trong một tác vụ kiểm thử phần mềm.

### 2.1.2 Các kỹ thuật prompt cốt lõi cho kiểm thử phần mềm

Trong những năm gần đây, nhiều kỹ thuật prompt cho LLM đã được đề xuất cho các trường hợp sử dụng AI tạo sinh khác nhau (Schulhoff 2024). Trong số đó, ba kỹ thuật prompt cốt lõi thường được dùng cho các tác vụ kiểm thử với AI tạo sinh, kết hợp với cấu trúc prompt sáu thành phần đã mô tả ở trên (xem mục 2.1.1): **chuỗi prompt**, **prompt few-shot** và **meta prompting**.

- **Chuỗi prompt** (prompt chaining) là chia một tác vụ thành một chuỗi các bước trung gian (nhiều prompt). Kết quả của mỗi bước được kiểm tra và tinh chỉnh, thủ công hoặc tự động, trước khi chuyển sang bước tiếp theo. Cách làm này giúp đạt độ chính xác cao hơn, vì mỗi phản hồi cung cấp thông tin cho prompt kế tiếp. Chuỗi prompt đặc biệt hữu ích trong các quy trình kiểm thử có tác vụ phức tạp, cần phân rã thành các tác vụ con và kiểm tra có hệ thống các đầu ra trung gian của LLM. Kỹ thuật này cũng cho phép tương tác động trong quy trình kiểm thử.
- **Prompt few-shot** (few-shot prompting) là cung cấp cho LLM các ví dụ ngay trong prompt. Trong khi **prompt zero-shot** (không có ví dụ) dựa vào kiến thức sẵn có của mô hình để tạo phản hồi, **prompt one-shot** cung cấp một ví dụ để minh họa kết quả mong đợi cho một đầu vào nhất định. Prompt few-shot chứa nhiều hơn một ví dụ (vài ví dụ) để củng cố thêm hành vi phản hồi mong muốn của mô hình.
  Kỹ thuật này giúp định hướng mô hình bằng một tham chiếu rõ ràng, đảm bảo kết quả nhất quán và đúng với kỳ vọng. Prompt few-shot đặc biệt hiệu quả với những tác vụ mà các ví dụ có thể minh họa hành vi cần thiết, cho phép mô hình khái quát hóa tốt và tạo ra kết quả đáng tin cậy.
- **Meta prompting** tận dụng khả năng của AI trong việc tự sinh hoặc tinh chỉnh prompt của chính nó. Trong một vòng lặp lặp đi lặp lại, LLM có thể sinh ra các prompt để tester đánh giá và tinh chỉnh. Cách này tối ưu chất lượng prompt nhờ tận dụng kiến thức của LLM về các prompt được tối ưu hóa. Meta prompting đặc biệt có lợi khi hiệu quả và tối ưu prompt là yếu tố quan trọng, vì nó giảm công sức thủ công cần thiết để thiết kế prompt hiệu quả. Một lợi ích khác của meta prompting là: nếu tester chưa biết cách viết một prompt hiệu quả, họ có thể cộng tác với LLM để cùng xây dựng prompt đó. Đây là một hình thức **kết hợp làm việc theo cặp** (pairing) với công cụ GenAI, trong đó tester và AI cùng làm việc tương tác để đạt một mục tiêu chung. Khái niệm pairing này cho thấy một cách cộng tác mới với công cụ AI, giúp nâng cao cả năng suất lẫn việc học, không chỉ trong kỹ thuật prompt mà còn trong lập trình theo cặp (pair programming) và kiểm thử theo cặp (pair testing).

> 📝 *Ghi chú dịch:* "Pairing" được dịch là "kết hợp làm việc theo cặp" và giữ nguyên tiếng Anh trong ngoặc, vì đây là thuật ngữ mang nghĩa đặc thù trong cộng đồng phát triển phần mềm. Không nên dịch thành "ghép đôi", dễ gây hiểu nhầm là ghép nối dữ liệu.

Các kỹ thuật prompt này có thể được kết hợp hiệu quả để cải thiện kết quả của LLM (xem mục 2.2.5).

**Mục tiêu thực hành HO-2.1.2a (H0):** Quan sát và thảo luận về chuỗi prompt, prompt few-shot và meta prompting trong các tác vụ kiểm thử phần mềm.

Người tham gia sẽ thực hành chuỗi prompt, prompt few-shot và meta prompting trên chatbot AI, mỗi kỹ thuật áp dụng cho một tác vụ kiểm thử phần mềm cụ thể. Buổi trình diễn nhằm khám phá và thảo luận các kỹ thuật prompt này trong bối cảnh kiểm thử phần mềm, nhấn mạnh cách mỗi kỹ thuật góp phần vào độ chính xác và tính đầy đủ của đầu ra LLM.

**Mục tiêu thực hành HO-2.1.2b (H1):** Xác định kỹ thuật prompt trong các ví dụ cho sẵn.

Người tham gia đọc một tập các ví dụ prompt liên quan đến kiểm thử phần mềm để xác định các kỹ thuật prompt cốt lõi được áp dụng. Trọng tâm là nhận biết các kỹ thuật như chuỗi prompt, prompt one-shot và meta prompting, đồng thời làm rõ đặc điểm riêng và ứng dụng thực tế của từng kỹ thuật.

Hoạt động này nhằm giúp người tham gia hiểu sâu hơn cách các kỹ thuật prompt khác nhau nâng cao hiệu quả sử dụng AI tạo sinh trong kiểm thử phần mềm.

### 2.1.3 System prompt và user prompt

System prompt và user prompt phục vụ những mục đích khác nhau trong tương tác với LLM, mỗi loại đóng một vai trò riêng trong việc định hình cuộc hội thoại. **System prompt** thường do nhà phát triển hoặc tester định nghĩa, nhằm hướng dẫn hành vi tổng thể của LLM, và trong hầu hết giao diện, người dùng chatbot không nhìn thấy hoặc không chỉnh sửa được.

System prompt hoạt động như một bộ lệnh được định sẵn, xác định hành vi, tính cách và các tham số vận hành của LLM. **Tham số vận hành** quyết định cách LLM phản hồi, ví dụ dùng giọng điệu trang trọng, giữ câu trả lời ngắn gọn, tuân theo các quy tắc đặc thù của lĩnh vực, hoặc tránh một số hành vi nhất định. System prompt đặt ra các quy tắc cho toàn bộ cuộc hội thoại. Nó có thể chứa một phần của prompt có cấu trúc, như vai trò, ngữ cảnh và ràng buộc.

System prompt giữ nguyên trong suốt phiên tương tác và thiết lập khuôn khổ nền tảng cho cách LLM phản hồi. Ví dụ, một system prompt có thể là:

```
You are a professional software testing assistant. Always respond clearly, use formal language, and focus on ISTQB-aligned practices. Avoid speculation and cite testing principles when relevant.
```

Trong khi đó, **user prompt** là đầu vào hoặc câu hỏi thực tế từ người dùng chatbot. User prompt thay đổi theo từng lượt tương tác và có thể bao gồm các chỉ dẫn, câu hỏi hoặc tác vụ cụ thể mà người dùng muốn LLM giải quyết. Khác với system prompt, user prompt hiển thị trực tiếp và tạo thành ngữ cảnh tức thời cho mỗi phản hồi. Ví dụ, một user prompt có thể là:

```
List the key differences between black-box and white-box testing with examples.
```

Cách sử dụng thông thường là thiết lập system prompt một lần khi bắt đầu cuộc hội thoại, sau đó gửi các user prompt liên tiếp cho mỗi lượt tương tác. LLM tạo phản hồi bằng cách xét đồng thời system prompt không thay đổi và user prompt hiện tại. Để triển khai hiệu quả, system prompt cần rõ ràng và cụ thể về vai trò của LLM cũng như các ràng buộc có thể có. Nó cũng có thể chứa ngữ cảnh và chỉ dẫn chung, ví dụ về định dạng đầu ra mong đợi.

> 📝 *Ghi chú dịch:* Hai ví dụ prompt bằng tiếng Anh được giữ nguyên, vì dịch đi có thể làm thay đổi hành vi của mô hình. Phần giải thích xung quanh được dịch sang tiếng Việt.

User prompt cần tập trung và có cấu trúc tốt, bao gồm các chỉ dẫn rõ ràng cũng như ngữ cảnh liên quan và chỉ dẫn về định dạng đầu ra.

## 2.2 Áp dụng kỹ thuật prompt vào tác vụ kiểm thử phần mềm

Áp dụng kỹ thuật prompt vào kiểm thử phần mềm giúp AI tạo sinh hỗ trợ các tác vụ kiểm thử như phân tích kiểm thử, thiết kế kiểm thử, tự động hóa kiểm thử, ưu tiên ca kiểm thử, phát hiện khuyết tật, phân tích độ bao phủ, và giám sát cũng như kiểm soát kiểm thử. Bằng cách sử dụng và kết hợp các kỹ thuật như chuỗi prompt, prompt few-shot và meta prompting, nhóm có thể điều chỉnh prompt theo đúng mục tiêu kiểm thử, làm cho đầu ra chính xác, phù hợp và hiệu quả hơn. Đầu vào chất lượng cao là yếu tố then chốt để có kết quả AI tạo sinh có giá trị.

### 2.2.1 Phân tích kiểm thử với AI tạo sinh

AI tạo sinh có thể hỗ trợ phân tích kiểm thử bằng cách sinh và ưu tiên các điều kiện kiểm thử, phát hiện khuyết tật trong cơ sở kiểm thử, và cung cấp phân tích độ bao phủ. Dữ liệu đầu vào bao gồm yêu cầu, câu chuyện người dùng, đặc tả kỹ thuật, wireframe GUI và các thông tin liên quan khác. Đầu ra là các sản phẩm công việc phân tích kiểm thử điển hình, chẳng hạn các điều kiện kiểm thử đã được ưu tiên (ví dụ: tiêu chí chấp nhận).

Dưới đây là một số tác vụ phân tích kiểm thử điển hình có thể được AI tạo sinh hỗ trợ:

- **Phát hiện khuyết tật tiềm ẩn trong cơ sở kiểm thử:** AI tạo sinh có thể phân tích cơ sở kiểm thử để tìm mâu thuẫn, chỗ mơ hồ hoặc thông tin chưa đầy đủ có thể dẫn đến khuyết tật. Bằng cách so sánh các mẫu yêu cầu tương tự hoặc áp dụng kiến thức từ các báo cáo khuyết tật trước đó, LLM có thể đánh dấu các bất thường tiềm ẩn và đề xuất cải thiện.
- **Sinh điều kiện kiểm thử dựa trên cơ sở kiểm thử, ví dụ từ yêu cầu hoặc câu chuyện người dùng:** LLM có thể phân tích yêu cầu và câu chuyện người dùng để sinh điều kiện kiểm thử. Nhờ xử lý ngôn ngữ tự nhiên, chúng có thể hiểu ý nghĩa của yêu cầu và chia nhỏ thành các phát biểu có thể đo lường và kiểm thử được. Điều này giúp chuyển yêu cầu thành các điều kiện kiểm thử cụ thể.
- **Ưu tiên điều kiện kiểm thử theo mức rủi ro:** Với thông tin về khả năng xảy ra và tác động của lỗi đối với từng điều kiện kiểm thử, LLM có thể giúp ưu tiên nỗ lực kiểm thử. Bằng cách xem xét các yếu tố như tuân thủ quy định, các tính năng hướng người dùng (ví dụ chức năng đăng nhập hoặc xử lý thanh toán) và dữ liệu khuyết tật lịch sử, LLM có thể đề xuất mức ưu tiên.
- **Hỗ trợ phân tích độ bao phủ:** Bằng cách ánh xạ yêu cầu và câu chuyện người dùng với các điều kiện kiểm thử, LLM có thể phân tích độ bao phủ để xác định xem mọi khía cạnh của cơ sở kiểm thử đã được bao phủ hay chưa. Điều này đặc biệt hữu ích với các dự án có yêu cầu phức tạp, nơi các khoảng trống về độ bao phủ có thể dẫn đến khuyết tật lọt qua (escaped defects).
- **Đề xuất kỹ thuật kiểm thử:** AI tạo sinh có thể đề xuất các kỹ thuật kiểm thử phù hợp (ví dụ phân tích giá trị biên, phân vùng tương đương) dựa trên loại yêu cầu hoặc câu chuyện người dùng đang được kiểm thử. Điều này giúp tester áp dụng kỹ thuật hiệu quả nhất cho từng điều kiện kiểm thử cụ thể.

Chất lượng và mức độ liên quan của đầu vào cung cấp cho LLM, so với tác vụ cần hoàn thành, ảnh hưởng trực tiếp đến độ chính xác và độ chuẩn xác của đầu ra do LLM tạo ra.

**Mục tiêu thực hành HO-2.2.1a (H2):** Thực hành viết prompt đa phương thức có cấu trúc để sinh tiêu chí chấp nhận cho một câu chuyện người dùng dựa trên wireframe GUI.

Đây là bài tập thực hành viết prompt có cấu trúc với đầu vào đa phương thức (văn bản và hình ảnh). Mục tiêu là sinh ra tiêu chí chấp nhận chất lượng cao (tức là được viết rõ ràng, đúng cấu trúc và đầy đủ) từ một câu chuyện người dùng và một wireframe GUI. Có thể thêm các thành phần văn bản khác để cung cấp ngữ cảnh, chẳng hạn ràng buộc trên các trường nhập liệu hoặc quy tắc nghiệp vụ cần áp dụng khi xử lý dữ liệu.

Kết quả từ LLM được so sánh để đánh giá tác động của các cách diễn đạt khác nhau của prompt có cấu trúc (vai trò, ngữ cảnh, chỉ dẫn, dữ liệu đầu vào dạng văn bản và hình ảnh, ràng buộc và định dạng đầu ra) đối với một tác vụ phân tích kiểm thử. Bài tập này giúp có kinh nghiệm thực tế về tầm quan trọng của việc cấu trúc prompt, vai trò của chỉ dẫn chính xác, và tầm quan trọng của cả dữ liệu ngữ cảnh dạng văn bản lẫn hình ảnh để thu được kết quả chính xác và liên quan từ LLM.

**Mục tiêu thực hành HO-2.2.1b (H2):** Thực hành chuỗi prompt và kiểm chứng bởi con người để phân tích dần một câu chuyện người dùng cho sẵn và tinh chỉnh tiêu chí chấp nhận.

Đây là bài tập sử dụng chuỗi prompt để phân tích một câu chuyện người dùng cho sẵn và tinh chỉnh tiêu chí chấp nhận, lần lượt theo các bước: trước hết xác định chỗ mơ hồ, sau đó đánh giá khả năng kiểm thử được, và cuối cùng đánh giá tính đầy đủ. Bài tập khuyến khích cách tiếp cận từng bước, tinh chỉnh việc phân tích ở mỗi bước để bảo đảm tiêu chí chấp nhận được viết rõ ràng và có thể hành động để đạt mục tiêu kiểm thử. Ở mỗi bước, kết quả của LLM được kiểm chứng và sửa lại thủ công khi cần, hoặc thông qua một quy trình chuỗi prompt với LLM. Nhờ vậy, giai đoạn tiếp theo sử dụng kết quả đã làm sạch của giai đoạn trước để giải quyết một khía cạnh khác trong việc cải thiện tiêu chí chấp nhận.

Bài tập này mang lại kinh nghiệm thực tế về lợi ích của việc chia nhỏ một tác vụ phức tạp thành các tác vụ con, kết hợp với kiểm chứng bởi con người đối với kết quả của từng giai đoạn.

### 2.2.2 Thiết kế kiểm thử và triển khai kiểm thử với AI tạo sinh

Như đã mô tả trong [ISTQB_CTFL_SYL], thiết kế kiểm thử bao gồm việc xây dựng và tinh chỉnh các điều kiện kiểm thử, sau đó chuyển chúng thành ca kiểm thử và các sản phẩm kiểm thử khác. Triển khai kiểm thử là việc tạo ra hoặc thu thập các sản phẩm kiểm thử cần thiết để thực hiện kiểm thử.

Cả kiểm thử thủ công lẫn kịch bản kiểm thử tự động đều có thể được tạo, ưu tiên và sắp xếp trong lịch thực thi kiểm thử với sự hỗ trợ của AI tạo sinh. AI tạo sinh có thể hỗ trợ đáng kể nhóm hoạt động kiểm thử này bằng cách giúp tạo và đánh giá nhiều loại sản phẩm kiểm thử, bao gồm ca kiểm thử, dữ liệu kiểm thử, kịch bản kiểm thử và môi trường kiểm thử.

Dưới đây là một số tác vụ thiết kế kiểm thử và triển khai kiểm thử điển hình có thể được AI tạo sinh hỗ trợ:

- **Sinh ca kiểm thử:** Xử lý ngôn ngữ tự nhiên cho phép AI tạo sinh soạn thảo ca kiểm thử dựa trên yêu cầu chức năng và phi chức năng. Khi được cung cấp thông tin phù hợp, LLM có thể đề xuất tiền điều kiện và dữ liệu đầu vào, kết quả mong đợi, và tiêu chí độ bao phủ, từ đó tạo ra các ca kiểm thử đáp ứng nhiều mục tiêu kiểm thử khác nhau, từ xác minh chức năng cơ bản đến kiểm thử đầu cuối (end-to-end) phức tạp.
- **Tổng hợp dữ liệu kiểm thử:** AI tạo sinh có thể tạo dữ liệu kiểm thử tổng hợp đại diện, bảo toàn quyền riêng tư dữ liệu, giống dữ liệu thực tế (production), bao phủ các tình huống cực đoan và nhiều điều kiện kiểm thử khác nhau. Dữ liệu kiểm thử tổng hợp này có thể dùng cho kiểm thử chức năng và phi chức năng. Dữ liệu do AI tạo ra có thể được điều chỉnh theo yêu cầu ứng dụng, mô phỏng các kịch bản thực tế mà không làm lộ thông tin nhạy cảm.
- **Sinh kịch bản kiểm thử tự động:** AI tạo sinh có thể tạo quy trình kiểm thử thủ công và kịch bản kiểm thử tự động từ các ca kiểm thử có cấu trúc, diễn giải các bước kiểm thử và chuyển thành mã nguồn tương thích với nhiều framework tự động hóa kiểm thử khác nhau. Các kịch bản này có thể được cập nhật hoặc mở rộng khi có yêu cầu mới.
- **Lập lịch và ưu tiên thực thi kiểm thử:** AI tạo sinh có thể phân tích các ca kiểm thử và mối phụ thuộc giữa chúng, tối ưu lịch thực thi kiểm thử dựa trên mức ưu tiên, rủi ro liên quan, tài nguyên sẵn có và mục tiêu kiểm thử.

**Mục tiêu thực hành HO-2.2.2a (H2):** Thực hành sinh ca kiểm thử chức năng từ câu chuyện người dùng bằng AI, dùng chuỗi prompt, prompt có cấu trúc và meta prompting.

Bài tập này tập trung phát triển ca kiểm thử chức năng từ câu chuyện người dùng với AI tạo sinh, sử dụng chuỗi prompt, prompt có cấu trúc và meta prompting để bảo đảm độ bao phủ toàn diện. Bước đầu tiên là viết một prompt yêu cầu AI sinh các ca kiểm thử chức năng dựa trên tiêu chí chấp nhận cho sẵn, theo một định dạng đầu ra cụ thể. Bước thứ hai là kiểm tra tính đầy đủ của các ca kiểm thử đã sinh: prompt yêu cầu AI tạo một bảng tóm tắt độ bao phủ, để xác minh rằng mỗi tiêu chí chấp nhận đều được bao phủ. Bước cuối cùng là viết một meta-prompt hỗ trợ việc tạo các quy trình kiểm thử đầu cuối. Meta-prompt này giúp tinh chỉnh prompt để sinh ra các kiểm thử đầu cuối đầy đủ, khuyến khích cải tiến lặp đi lặp lại để tối đa hóa hiệu quả.

Bài tập giúp hiểu sâu hơn về việc dùng LLM để sinh ca kiểm thử, kiểm chứng độ bao phủ và kiểm thử đầu cuối.

**Mục tiêu thực hành HO-2.2.2b (H2):** Dùng kỹ thuật prompt few-shot để sinh điều kiện kiểm thử và ca kiểm thử theo kiểu Gherkin từ câu chuyện người dùng.

Bài tập này sử dụng prompt few-shot để sinh các ca kiểm thử theo kiểu Gherkin từ những câu chuyện người dùng cho sẵn. Bắt đầu bằng việc xem lại các ví dụ định nghĩa sẵn và cú pháp Gherkin, bước 1 là chọn *n* ví dụ để đưa vào prompt, mỗi ví dụ gồm một câu chuyện người dùng, các điều kiện kiểm thử và ca kiểm thử mong đợi theo dạng given–when–then để làm mẫu cho kết quả mong đợi. Prompt này sau đó được áp dụng cho một câu chuyện người dùng mới, sinh ra các kịch bản Gherkin phản ánh đúng các điều kiện kiểm thử ban đầu. Nếu kết quả chưa chính xác, cần tinh chỉnh prompt hoặc các ví dụ.

Bài tập giúp có kinh nghiệm áp dụng kỹ thuật prompt few-shot vào các tác vụ thiết kế và triển khai kiểm thử thực tế.

**Mục tiêu thực hành HO-2.2.2c (H2):** Dùng chuỗi prompt để ưu tiên các ca kiểm thử trong một bộ kiểm thử cho sẵn, có tính đến mức ưu tiên và các phụ thuộc cụ thể.

Bài tập này sử dụng AI tạo sinh để cải thiện việc ưu tiên ca kiểm thử trong một bộ kiểm thử cho sẵn, cùng với phân tích rủi ro và các phụ thuộc giữa các ca kiểm thử. Buổi học bắt đầu bằng phần tổng quan về các cách tiếp cận kiểm thử khác nhau, như dựa trên rủi ro, dựa trên độ bao phủ và dựa trên yêu cầu, rồi xem lại bộ kiểm thử đã cho. Sau đó, người tham gia viết prompt để sinh các kế hoạch ưu tiên có thể hành động cho nhiều chiến lược ưu tiên kiểm thử khác nhau. Kết quả của LLM dựa trên prompt và dữ liệu đầu vào cho sẵn cần được kiểm chứng thủ công để phát hiện lỗi trong lập luận của LLM.

Mục tiêu bài tập là thử nghiệm AI tạo sinh trên các tác vụ kiểm thử đòi hỏi khả năng suy luận đa tiêu chí (ở đây là nhiều rủi ro và phụ thuộc cần xem xét khi ưu tiên ca kiểm thử).

### 2.2.3 Kiểm thử hồi quy tự động với AI tạo sinh

Khi mỗi vòng lặp hoặc bản phát hành mới hoàn tất, số ca kiểm thử hồi quy cần chạy thường tăng lên, khiến chúng trở thành ứng viên lý tưởng cho tự động hóa, đặc biệt trong các quy trình tích hợp liên tục / phân phối liên tục (CI/CD) vì tần suất thực thi cao. AI tạo sinh có thể làm cho quy trình này hiệu quả hơn bằng cách hỗ trợ tạo, bảo trì và tối ưu các bộ kiểm thử hồi quy tự động. Bằng cách thích ứng động với các thay đổi của mã nguồn và thực hiện **phân tích tác động** (impact analysis), AI tạo sinh có thể xác định những khu vực phần mềm có khả năng bị ảnh hưởng nhiều nhất bởi các thay đổi gần đây, từ đó tập trung nỗ lực kiểm thử hồi quy vào nơi cần thiết nhất.

Dưới đây là một số hoạt động kiểm thử hồi quy tự động và báo cáo kiểm thử điển hình có thể được hỗ trợ bằng prompt AI tạo sinh:

- **Triển khai kịch bản kiểm thử tự động theo hướng từ khóa:** LLM có thể được dùng để triển khai kịch bản kiểm thử dựa trên các framework tự động hóa theo từ khóa, trong đó các từ khóa định nghĩa sẵn đại diện cho các bước kiểm thử thông dụng. AI tạo sinh có thể ánh xạ các từ khóa này với ca kiểm thử cụ thể, sinh kịch bản kiểm thử và hỗ trợ tester và kỹ sư tự động hóa kiểm thử trong công việc.
- **Phân tích tác động và tối ưu kiểm thử:** AI tạo sinh có thể được dùng để phân tích thay đổi mã nguồn nhằm xác định các khu vực rủi ro cao, từ đó cho phép kiểm thử hồi quy có mục tiêu ở nơi cần thiết nhất.
- **Kiểm thử tự phục hồi và thích ứng** (self-healing và adaptive tests): AI tạo sinh có thể được dùng để tự động điều chỉnh kịch bản kiểm thử, xử lý các thay đổi nhỏ về GUI hoặc API, tránh những lỗi thất bại không cần thiết do thay đổi nhỏ và giữ cho bộ kiểm thử ổn định theo thời gian.
- **Báo cáo kiểm thử tự động và thông tin chi tiết:** AI tạo sinh cho phép tạo báo cáo kiểm thử chi tiết, kịp thời, với các chỉ số thành công, lỗi thất bại và thông tin then chốt. Nó cung cấp cho các bên liên quan bảng điều khiển làm nổi bật xu hướng kiểm thử và đưa ra các dự báo về những điểm có khả năng thất bại.
- **Cải thiện báo cáo khuyết tật và phân tích nguyên nhân gốc:** AI tạo sinh có thể hỗ trợ việc tự động tổng hợp các báo cáo khuyết tật đầy đủ, kèm theo nhật ký kiểm thử, ảnh chụp màn hình và dữ liệu môi trường kiểm thử.

Các hoạt động này có thể áp dụng cho nhiều loại kiểm thử hồi quy, bao gồm kiểm thử hồi quy chức năng và phi chức năng. Tuy nhiên, người kiểm thử phải nhận thức rằng AI tạo sinh có thể mắc lỗi. Do đó, đầu ra do AI tạo ra cần được kiểm tra cẩn thận, tùy theo rủi ro liên quan (xem chương 3). Ngoài ra, AI tạo sinh có thể hỗ trợ các kiểm thử hồi quy tự động GUI và API đầu cuối, mỗi loại có những thách thức và giải pháp riêng. Kiểm thử GUI thường trở nên không ổn định do giao diện người dùng thay đổi liên tục. AI tạo sinh có thể tự động thích ứng kịch bản kiểm thử để xử lý các thay đổi như bộ định vị động (dynamic locator) và thay đổi trong tương tác, giảm nhu cầu can thiệp thủ công. Kiểm thử hồi quy API gặp các thách thức như thay đổi định dạng yêu cầu/phản hồi, endpoint và cơ chế xác thực. AI tạo sinh có thể tự động điều chỉnh kịch bản kiểm thử theo đặc tả API đang phát triển và sinh dữ liệu kiểm thử đa dạng, giữ độ bao phủ toàn diện và giảm nhu cầu cập nhật thủ công.

**Mục tiêu thực hành HO-2.2.3a (H2):** Thực hành prompt few-shot để tạo và quản lý kịch bản kiểm thử hướng từ khóa.

Bài tập tập trung vào việc phát triển và tự động hóa kịch bản kiểm thử cho một ứng dụng web cho sẵn, dùng một framework tự động hóa kiểm thử GUI. Bài tập gồm hai phần chính: tự động hóa kiểm thử và gỡ lỗi kịch bản kiểm thử. Phần đầu hướng dẫn cách tạo tài liệu cho thư viện từ khóa, sinh kịch bản kiểm thử ban đầu, để AI kiểm chứng các kịch bản đó, rồi mở rộng độ bao phủ bằng các kịch bản bổ sung. Phần thứ hai nhấn mạnh việc hỗ trợ gỡ lỗi, sử dụng system prompt để tạo một trợ lý AI có thể kiểm tra và sửa các kịch bản kiểm thử.

Bài tập kết hợp kiểm thử tự động truyền thống với kiểm chứng có sự hỗ trợ của AI, minh họa cách prompt few-shot có thể được áp dụng hiệu quả để tạo, bảo trì và gỡ lỗi các kịch bản kiểm thử hướng từ khóa.

**Mục tiêu thực hành HO-2.2.3b (H2):** Thực hành viết prompt có cấu trúc để phân tích báo cáo kiểm thử trong bối cảnh kiểm thử hồi quy.

Bài tập minh họa một cách tiếp cận có phương pháp để phân tích báo cáo kiểm thử hồi quy bằng prompt có cấu trúc. Quy trình bắt đầu bằng việc phân tích kết quả kiểm thử đã cho và so sánh với đặc tả kiểm thử. Sau đó tiến tới nhóm các khuyết tật tương tự, duy trì danh sách các bất thường đã biết, và đối chiếu chéo các phát hiện. Mỗi bước được liên kết với bước tiếp theo trong cùng một cuộc hội thoại với LLM.

Cách tiếp cận từng bước cho thấy prompt có cấu trúc có thể biến kết quả kiểm thử hồi quy và nhật ký kiểm thử thành thông tin có thể hành động, từ đó hỗ trợ phân tích báo cáo kiểm thử hiệu quả trong bối cảnh kiểm thử hồi quy.

### 2.2.4 Giám sát kiểm thử và kiểm soát kiểm thử với AI tạo sinh

Các tác vụ giám sát kiểm thử đòi hỏi truy xuất lượng lớn dữ liệu (đôi khi không có cấu trúc), thường đã có sẵn trong các công cụ quản lý kiểm thử. AI tạo sinh có thể giúp phân tích và tổng hợp các dữ liệu này.

AI tạo sinh hỗ trợ nhiều tác vụ giám sát và kiểm soát kiểm thử, bao gồm:

- **Giám sát kiểm thử và phân tích chỉ số:** AI tạo sinh có thể hỗ trợ tự động hóa việc giám sát kiểm thử, cũng như phân tích xu hướng để dự báo rủi ro tiềm ẩn và cảnh báo nhóm khi có sai lệch so với kế hoạch. Điều này giúp nhóm nắm bắt thông tin và có hành động phù hợp để duy trì tiêu chuẩn chất lượng.
- **Kiểm soát kiểm thử:** AI tạo sinh có thể hỗ trợ kiểm soát kiểm thử bằng cách đưa ra thông tin chi tiết để ưu tiên lại các ca kiểm thử, điều chỉnh lịch kiểm thử và phân bổ lại tài nguyên khi cần. Điều này giúp việc kiểm thử linh hoạt và tập trung vào các khu vực ưu tiên cao.
- **Thông tin hoàn thành kiểm thử và học liên tục:** AI tạo sinh có thể hỗ trợ bằng cách tạo báo cáo hoàn thành kiểm thử, làm nổi bật các thành công và bài học kinh nghiệm. Điều này giúp nhóm cải thiện chiến lược kiểm thử và nâng cao các quy trình kiểm thử trong tương lai.
- **Nâng cao trực quan hóa và báo cáo chỉ số kiểm thử:** AI tạo sinh có thể hỗ trợ tạo bảng điều khiển động và tóm tắt bằng ngôn ngữ tự nhiên, bảo đảm mọi bên liên quan đều tiếp cận được các chỉ số liên quan. Điều này cung cấp thông tin cần thiết để ra quyết định nhanh và có cái nhìn rõ ràng về tiến độ kiểm thử.

**Mục tiêu thực hành HO-2.2.4 (H0):** Quan sát các chỉ số giám sát kiểm thử do AI chuẩn bị từ dữ liệu kiểm thử.

Buổi trình diễn này minh họa cách AI tạo sinh hỗ trợ nhóm kiểm thử chuyển dữ liệu kiểm thử thành các chỉ số giám sát có thể hành động, từ đó tạo điều kiện cho việc ra quyết định có căn cứ. Bắt đầu từ dữ liệu kiểm thử được trích xuất từ các công cụ kiểm thử, một LLM xử lý dữ liệu để sinh các chỉ số chính như tiến độ kiểm thử, xu hướng khuyết tật hoặc độ bao phủ, đồng thời làm nổi bật các rủi ro tiềm ẩn. Các chỉ số do AI tạo ra sau đó có thể được hiển thị trên bảng điều khiển và tóm tắt bằng ngôn ngữ tự nhiên để mọi bên liên quan dễ hiểu.

Buổi trình diễn cho thấy cách AI tạo sinh biến dữ liệu kiểm thử thành thông tin thực tiễn, giúp nhóm kiểm thử theo dõi tiến độ, quản lý chất lượng và thích ứng nhanh với các thay đổi.

### 2.2.5 Lựa chọn kỹ thuật prompt cho kiểm thử phần mềm

Bảng sau đây cho thấy mức độ phù hợp của ba kỹ thuật prompt được nêu ở mục 2.1.2 theo đặc điểm của tác vụ kiểm thử.

| Kỹ thuật prompt | Trường hợp sử dụng khuyến nghị | Đặc điểm chính và ứng dụng |
|---|---|---|
| Chuỗi prompt | Tác vụ phức tạp đòi hỏi độ chính xác, có kiểm chứng bởi con người ở mỗi bước | Chia tác vụ thành các bước nhỏ hơn, hữu ích cho phân tích kiểm thử, thiết kế kiểm thử và tự động hóa kiểm thử, trong đó mỗi bước kiểm thử được kiểm tra về tính đúng đắn chức năng. |
| Prompt few-shot | Tác vụ lặp lại hoặc có định dạng đầu ra cụ thể/bị ràng buộc | Cung cấp ví dụ cho GenAI để sinh nội dung lặp lại theo một khuôn mẫu cụ thể, ví dụ ca kiểm thử theo kiểu Gherkin (theo kịch bản), kiểm thử theo hướng từ khóa, hoặc báo cáo kiểm thử với định dạng đầu ra cụ thể. |
| Meta prompting | Tác vụ linh hoạt, động, hữu ích khi soạn prompt cho tác vụ mới | Mô tả chung về mục tiêu và tác vụ cần thực hiện, giúp LLM tạo ra prompt. Hữu ích cho mọi loại tác vụ phức tạp, như phân tích báo cáo kiểm thử và phát hiện bất thường. |

Thậm chí có thể dùng nhiều kỹ thuật cho một trường hợp sử dụng. Ví dụ, meta prompting có thể được dùng để tạo prompt ban đầu. Prompt được sinh ra này có thể chứa các ví dụ cần điều chỉnh và có thể được bổ sung (few-shot prompting). Cuối cùng, có thể hữu ích khi chia tác vụ thành các tác vụ con nhỏ hơn để kiểm chứng các bước trung gian (chuỗi prompt).

**Mục tiêu thực hành HO-2.2.5 (H1):** Chọn và áp dụng kỹ thuật prompt phù hợp với bối cảnh cho các tác vụ kiểm thử cho trước.

Bài tập này tập trung vào việc chọn kỹ thuật prompt phù hợp cho các tác vụ kiểm thử khác nhau. Người tham gia được giao nhiều tác vụ kiểm thử với các thách thức khác nhau. Với mỗi tác vụ, người tham gia cần đánh giá đặc điểm của tác vụ, xem tác vụ đòi hỏi độ chính xác hay cấu trúc lặp lại, rồi đề xuất (các) kỹ thuật prompt phù hợp nhất với bối cảnh và đáp ứng nhu cầu cụ thể của tác vụ. Các lựa chọn được thảo luận trong nhóm.

Bài tập nhằm làm sâu thêm hiểu biết về cách các kỹ thuật prompt khác nhau có thể được sử dụng hiệu quả trong các công việc kiểm thử thực tế.

## 2.3 Đánh giá kết quả AI tạo sinh và tinh chỉnh prompt cho tác vụ kiểm thử phần mềm

Đánh giá hiệu quả của AI tạo sinh trong kiểm thử phần mềm đòi hỏi một bộ chỉ số rõ ràng để đo chất lượng, mức độ liên quan và hiệu quả của đầu ra được sinh ra. Các chỉ số này, dù mang tính tổng quát hay đặc thù cho tác vụ, đều giúp tối ưu hóa việc prompt LLM (Li 2024).

### 2.3.1 Chỉ số đánh giá kết quả AI tạo sinh trên tác vụ kiểm thử

Có một số chỉ số có thể dùng để đánh giá chất lượng và hiệu quả của kết quả AI tạo sinh trên một tác vụ kiểm thử:

| Chỉ số | Mô tả | Ví dụ |
|---|---|---|
| Độ chính xác (accuracy) | Đo mức độ đúng đắn tổng thể của đầu ra được sinh ra, so với các ca kiểm thử do chuyên gia viết, yêu cầu, hoặc các tiêu chuẩn khác. | Mức độ mà các ca kiểm thử được sinh ra bao phủ toàn bộ yêu cầu đã đặc tả. |
| Độ chuẩn xác (precision) | Đánh giá tính đúng đắn của đầu ra được sinh ra đối với một mục tiêu cụ thể. | Mức độ mà các ca kiểm thử được sinh ra xác định đúng các bất thường. |
| Độ phủ (recall) | Đo khả năng của mô hình trong việc xác định tất cả các trường hợp liên quan trong một tập dữ liệu. | Mức độ mà các ca kiểm thử được sinh ra bao phủ các lớp tương đương hợp lệ và không hợp lệ của một lớp dữ liệu. |
| Mức liên quan và phù hợp ngữ cảnh | Xác định xem đầu ra được sinh ra có áp dụng được và phù hợp với bối cảnh cho trước hay không. | Mức độ mà các ca kiểm thử được sinh ra nhất quán với cơ sở kiểm thử và tích hợp các yêu cầu đặc thù của lĩnh vực. |
| Tính đa dạng | Cho phép bao phủ nhiều loại đầu vào và tình huống khác nhau, tránh lặp lại. | Mức độ mà các ca kiểm thử được sinh ra bao phủ nhiều hành vi người dùng khác nhau và khám phá các trường hợp biên. |
| Tỷ lệ thực thi thành công | Đo tỷ lệ các sản phẩm kiểm thử được sinh ra có thể thực thi thành công như vậy trong môi trường kiểm thử. | Xác định bao nhiêu kịch bản kiểm thử được sinh ra có thể thực thi mà không gặp lỗi cú pháp hoặc vấn đề định dạng đầu ra trong môi trường kiểm thử. |
| Hiệu quả thời gian | Đánh giá thời gian tiết kiệm được so với nỗ lực kiểm thử thủ công. | Thời gian AI cần để sinh ca kiểm thử so với thời gian con người cần để tự tạo các kiểm thử tương đương. |

> 📝 *Ghi chú dịch:* Ba chỉ số "accuracy", "precision" và "recall" có cách gọi tiếng Việt khác nhau trong các tài liệu. Ở đây dùng "độ chính xác", "độ chuẩn xác" và "độ phủ", kèm tiếng Anh trong ngoặc để tránh nhầm lẫn. Cần chú ý "độ phủ (recall)" khác với "độ bao phủ kiểm thử" (test coverage) trong kiểm thử phần mềm.

Ngoài các chỉ số tổng quát này, có thể xây dựng thêm các chỉ số đặc thù cho tác vụ để đánh giá mức độ hỗ trợ của AI tạo sinh đối với từng hoạt động kiểm thử cụ thể.

Để đánh giá các chỉ số này một cách hiệu quả, tester có thể thực hiện rà soát thủ công hoặc tự động hóa bằng cách so sánh đầu ra của LLM với một tham chiếu được định nghĩa trước. Do bản chất không xác định (non-deterministic) của AI tạo sinh, các chỉ số phải dựa trên dữ liệu có ý nghĩa thống kê.

**Mục tiêu thực hành HO-2.3.1 (H0):** Quan sát cách dùng chỉ số để đánh giá kết quả AI tạo sinh trên một tác vụ kiểm thử.

Trong một buổi trình diễn trên một tác vụ kiểm thử cho sẵn, các chỉ số đánh giá kết quả AI tạo sinh được điều chỉnh theo tác vụ sẽ được trình bày, cùng với việc áp dụng cụ thể các chỉ số này vào kết quả của LLM trên tác vụ đó. Buổi trình diễn cho thấy tầm quan trọng của các chỉ số đánh giá trong việc củng cố niềm tin vào kết quả của AI tạo sinh trong kiểm thử phần mềm.

### 2.3.2 Kỹ thuật đánh giá và tinh chỉnh prompt lặp đi lặp lại

Dựa trên các chỉ số đã trình bày ở trên, có thể áp dụng các kỹ thuật cụ thể để đánh giá và tinh chỉnh prompt nhằm cải thiện kết quả AI:

- **Sửa đổi prompt lặp đi lặp lại:** Bắt đầu với một prompt cơ sở và sửa đổi lặp đi lặp lại dựa trên kết quả thực tế, dần bổ sung thêm ngữ cảnh hoặc điều chỉnh cách diễn đạt (ví dụ về thuật ngữ) để tăng tính cụ thể và mức độ liên quan.
- **Kiểm thử A/B cho prompt:** Tạo nhiều phiên bản của prompt và đánh giá phiên bản nào cho kết quả tốt hơn dựa trên các chỉ số đã định nghĩa trước. Cách này giúp xác định cách diễn đạt hoặc cấu trúc prompt nào cho kết quả chính xác và phù hợp nhất.
- **Phân tích đầu ra:** Kiểm tra đầu ra do AI tạo ra để tìm các chỗ không chính xác hoặc mâu thuẫn, ví dụ so với cơ sở kiểm thử. Hiểu được các loại lỗi và sự mâu thuẫn có thể giúp tinh chỉnh prompt để tránh những lỗi tương tự trong các vòng lặp sau.
- **Thu thập phản hồi người dùng:** Thu thập ý kiến của tester về mức độ hữu ích và rõ ràng của đầu ra, ví dụ về mức độ chi tiết của các ca kiểm thử được sinh ra. Phân tích các ý kiến này và dùng chúng để tinh chỉnh prompt sao cho phù hợp hơn với nhu cầu kiểm thử thực tế.
- **Điều chỉnh độ dài và mức độ cụ thể của prompt:** Thử nghiệm các độ dài và mức độ chi tiết khác nhau của prompt. Đôi khi thêm ngữ cảnh giúp cải thiện chất lượng phản hồi; trong các trường hợp khác, prompt ngắn hơn có thể cho khả năng khái quát hóa tốt hơn.

Nhờ các kỹ thuật này, nhóm kiểm thử có thể tổ chức các buổi đánh giá và tối ưu prompt để liên tục cải tiến prompt AI tạo sinh. Việc chia sẻ thực hành trong nhóm kiểm thử hoặc trong toàn tổ chức không chỉ giúp chuẩn hóa kỹ thuật prompt và duy trì chất lượng ổn định, mà còn thúc đẩy văn hóa học hỏi và cải tiến lặp đi lặp lại. Cách cộng tác này góp phần phát triển các phương pháp kiểm thử với AI tạo sinh, cho phép nhóm kiểm thử tận dụng kinh nghiệm chung, tránh lặp lại lỗi cũ và sử dụng công cụ GenAI hiệu quả hơn theo thời gian, ví dụ bằng cách chia sẻ thư viện prompt.

**Mục tiêu thực hành HO-2.3.2 (H1):** Đánh giá và tối ưu hóa một prompt cho một tác vụ kiểm thử cho trước.

Bài tập này tập trung vào áp dụng các kỹ thuật tối ưu prompt cho một tác vụ kiểm thử cho trước. Người tham gia bắt đầu với một prompt ban đầu và tinh chỉnh lặp đi lặp lại để cải thiện kết quả do AI sinh ra. Họ sử dụng các kỹ thuật như kiểm thử A/B và kiểm chứng bởi con người để đánh giá và nâng cao chất lượng prompt. Mục tiêu là để người tham gia trải nghiệm việc tinh chỉnh lặp đi lặp lại dẫn đến việc sinh ca kiểm thử hiệu quả hơn và phù hợp ngữ cảnh hơn.

Khi hoàn thành bài tập, người tham gia sẽ đã thực hiện nhiều vòng tinh chỉnh prompt và đánh giá từng vòng bằng các chỉ số đã thảo luận, nhằm nâng cao chất lượng đầu ra của AI.


---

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


---

# 4 Hạ tầng kiểm thử dựa trên LLM cho kiểm thử phần mềm – 110 phút

**Thuật ngữ then chốt:** hạ tầng kiểm thử (test infrastructure)

**Thuật ngữ then chốt riêng cho AI tạo sinh:** tinh chỉnh (fine-tuning), tác tử dựa trên LLM (LLM-powered agent), LLMOps (Large Language Model Operations), sinh tăng cường truy xuất (retrieval-augmented generation), cơ sở dữ liệu vector (vector database)

**Mục tiêu học tập và mục tiêu thực hành (Hands-on) của Chương 4:**

## 4.1 Các hướng tiếp cận kiến trúc cho hạ tầng kiểm thử dựa trên LLM

- **GenAI-4.1.1 (K2)** Giải thích các thành phần và khái niệm kiến trúc chính của hạ tầng kiểm thử dựa trên LLM.
- **GenAI-4.1.2 (K2)** Tóm tắt sinh tăng cường truy xuất (RAG).
- **HO-4.1.2 (H1)** Thử nghiệm RAG cho một tác vụ kiểm thử cho sẵn.
- **GenAI-4.1.3 (K2)** Giải thích vai trò và cách ứng dụng của tác tử dựa trên LLM trong việc tự động hóa quy trình kiểm thử.
- **HO-4.1.3 (H0)** Quan sát cách một tác tử dựa trên LLM hỗ trợ tự động hóa một tác vụ kiểm thử lặp lại.

## 4.2 Tinh chỉnh và LLMOps: đưa AI tạo sinh vào vận hành cho kiểm thử phần mềm

- **GenAI-4.2.1 (K2)** Giải thích việc tinh chỉnh mô hình ngôn ngữ cho các tác vụ kiểm thử cụ thể.
- **HO-4.2.1 (H0)** Quan sát một ví dụ về quy trình tinh chỉnh cho một tác vụ kiểm thử và một mô hình ngôn ngữ cho sẵn.
- **GenAI-4.2.2 (K2)** Giải thích LLMOps và vai trò của nó trong việc triển khai và quản lý LLM cho các tác vụ kiểm thử.

---

## 4.1 Các hướng tiếp cận kiến trúc cho hạ tầng kiểm thử dựa trên LLM

Chatbot AI và các công cụ kiểm thử dựa trên LLM là hai loại hạ tầng kiểm thử sử dụng LLM (xem mục 1.2.2).

Ngoài kiến trúc cơ bản của hạ tầng kiểm thử dựa trên LLM (xem mục 4.1.1), **RAG** (xem mục 4.1.2) và kiến trúc **tác tử dựa trên LLM** (xem mục 4.1.3) mở rộng thêm chức năng và tính hữu ích của việc dùng LLM trong kiểm thử phần mềm.

### 4.1.1 Các thành phần và khái niệm kiến trúc chính của hạ tầng kiểm thử dựa trên LLM

Hạ tầng kiểm thử dựa trên LLM là một hệ thống tích hợp LLM vào quy trình kiểm thử để tăng cường tự động hóa, suy luận và ra quyết định. Khác với chatbot AI truyền thống, chủ yếu tập trung vào tương tác hội thoại, một công cụ kiểm thử dựa trên LLM được thiết kế để hỗ trợ kiểm thử phần mềm bằng cách xử lý các câu hỏi liên quan đến kiểm thử, phân tích yêu cầu, sinh ca kiểm thử và đánh giá đầu ra.

Kiến trúc điển hình của hạ tầng kiểm thử dựa trên LLM theo thiết kế nhiều thành phần, giúp tương tác với LLM an toàn và hiệu quả. Kiến trúc gồm các thành phần front-end và back-end, cùng với nguồn dữ liệu bên ngoài và một LLM được tích hợp:

- **Front-end** là giao diện người dùng, nơi tester tương tác với hệ thống bằng cách nhập câu hỏi hoặc lệnh.
- **Back-end** xử lý đầu vào của người dùng và quản lý các chức năng quan trọng như xác thực, truy xuất dữ liệu, chuẩn bị prompt và tương tác với LLM.
- **LLM** có thể được lưu trữ như một dịch vụ bên thứ ba (truy cập qua API) hoặc là một mô hình tự phát triển trong nội bộ tổ chức, và sinh phản hồi dựa trên các prompt có cấu trúc.

Kiến trúc này vượt ra ngoài mô hình client–server truyền thống bằng cách bổ sung các thành phần xử lý thông minh, như LLM và back-end đa nguồn dữ liệu:

1. LLM không chỉ là một máy chủ, mà là một thành phần xử lý thông minh, diễn giải và suy luận dựa trên testware.
2. Khác với chatbot dựa trên luật, vốn chỉ trả lời theo kịch bản có sẵn, hạ tầng kiểm thử dựa trên LLM sinh ra các thông tin kiểm thử một cách động từ ngữ cảnh, như yêu cầu, mã nguồn hoặc kết quả kiểm thử.
3. Back-end tích hợp nhiều nguồn dữ liệu, ví dụ:
   - Cơ sở dữ liệu quan hệ (cho dữ liệu có cấu trúc dùng trong kiểm thử, như ca kiểm thử).
   - Cơ sở dữ liệu vector (để truy xuất theo ngữ nghĩa các nội dung liên quan, dùng embedding; xem mục 4.1.2).
4. Back-end tăng cường đầu ra thô của LLM thông qua xử lý hậu kỳ (post-processing), bảo đảm phản hồi phù hợp với các điều kiện kiểm thử của quy trình trước khi hiển thị cho front-end.

### 4.1.2 Sinh tăng cường truy xuất (RAG)

**Sinh tăng cường truy xuất** (Retrieval-Augmented Generation – RAG) nâng cao chất lượng LLM bằng cách đưa thêm các nguồn dữ liệu bổ sung vào quá trình sinh phản hồi (Zhao 2024), từ đó tăng mức độ liên quan và độ chính xác của đầu ra.

RAG kết hợp hệ thống truy xuất với mô hình ngôn ngữ để sinh phản hồi nhận biết ngữ cảnh. Trong giai đoạn tiền xử lý, các tài liệu lớn được chia thành những đoạn nhỏ hơn (ví dụ 256–512 token) để bảo đảm việc truy xuất tập trung và tương thích với cửa sổ ngữ cảnh của mô hình. Mỗi đoạn được làm sạch, xử lý và mã hóa thành một vector nhiều chiều (embedding) bằng các mô hình đã huấn luyện trước. Các embedding này có thể được lưu trong cơ sở dữ liệu vector, cho phép truy xuất hiệu quả dựa trên độ tương đồng khi chạy (suy luận). Truy vấn của người dùng được mã hóa, các đoạn liên quan được truy xuất dựa trên độ tương đồng ngữ nghĩa, và những đoạn này được dùng làm ngữ cảnh để mô hình ngôn ngữ sinh ra một phản hồi có căn cứ (grounded).

> 📝 *Ghi chú dịch:* "Chunk" được dịch là "đoạn nhỏ" và "grounded response" là "phản hồi có căn cứ". Đây là cách diễn đạt đề xuất để dễ hiểu, không phải thuật ngữ đã chuẩn hóa. Khi gặp thuật ngữ này trong tài liệu khác, bạn có thể giữ tiếng Anh trong ngoặc để đối chiếu.

Một phản hồi phù hợp (relevant response) về cơ bản là đầu ra của mô hình ngôn ngữ, có gốc rễ sâu trong thông tin liên quan, chính xác và phù hợp với ngữ cảnh được thu thập qua bước truy xuất. Điều này bảo đảm phản hồi không chỉ dựa vào kiến thức sẵn có từ quá trình huấn luyện của mô hình, mà còn được bổ sung bằng dữ liệu chính xác liên quan đến prompt. Sự kết hợp giữa truy xuất và sinh nội dung này nâng cao độ chính xác và mức độ liên quan của phản hồi, khiến chúng đáng tin cậy và giàu thông tin hơn cho người dùng.

Trong giai đoạn xử lý prompt của người dùng, hệ thống RAG hoạt động theo quy trình hai bước:

1. **Truy xuất:** Với một truy vấn của người dùng, hệ thống lấy ra thông tin liên quan từ cơ sở dữ liệu vector đã tạo trước đó. Việc truy xuất thường dựa trên độ tương đồng ngữ nghĩa giữa embedding của prompt và embedding của các đoạn nhỏ.
2. **Sinh nội dung:** Thông tin được truy xuất sau đó được đưa vào LLM, và LLM sinh phản hồi kết hợp kiến thức sẵn có với dữ liệu mới thu được, cho ra đầu ra chính xác và phù hợp ngữ cảnh hơn.

Trong kiểm thử phần mềm, RAG cho phép hạ tầng kiểm thử dựa trên LLM truy cập các nguồn dữ liệu của doanh nghiệp như cơ sở dữ liệu, tài liệu và kho mã nguồn, để lấy thông tin ngữ cảnh theo thời gian thực. Nhờ đó, các tác vụ như phân tích kiểm thử hoặc thiết kế kiểm thử được bám sát các đặc tả, yêu cầu và dữ liệu kiểm thử hiện có mới nhất.

**Mục tiêu thực hành HO-4.1.2 (H1):** Thử nghiệm sinh tăng cường truy xuất (RAG) cho một tác vụ kiểm thử cho sẵn.

Bài tập thực hành này tập trung vào việc áp dụng kỹ thuật RAG cho một tác vụ kiểm thử cho sẵn. Người tham gia sẽ thử nghiệm một hệ thống RAG bằng cách đưa tài liệu vào và quan sát cách hệ thống sinh câu trả lời chính xác hơn hoặc kém chính xác hơn dựa trên thông tin phức tạp. Người tham gia sẽ so sánh đầu ra của LLM khi có và không có RAG đối với tác vụ kiểm thử đã cho. Bài tập nhằm xác định điểm mạnh và hạn chế của hệ thống RAG khi xử lý các loại tác vụ kiểm thử khác nhau.

Bằng cách xem xét dữ liệu được truy xuất và các kết quả được sinh ra, người tham gia sẽ hiểu được vai trò của RAG trong việc nâng cao các quy trình kiểm thử dựa trên LLM.

### 4.1.3 Vai trò của tác tử dựa trên LLM trong tự động hóa quy trình kiểm thử

**Tác tử dựa trên LLM** (LLM-powered agent) (Wang 2024) là các ứng dụng AI tạo sinh chuyên biệt, được vận hành bởi LLM và được thiết kế để xử lý bán tự trị hoặc tự trị các tác vụ đã định nghĩa. Về cốt lõi, các tác tử này dựa vào LLM để hiểu và tạo ngôn ngữ tự nhiên, kết hợp với khả năng xử lý chỉ dẫn, truy xuất ngữ cảnh và thực hiện các hành động thông minh.

Khác với chatbot AI truyền thống chỉ tập trung vào trao đổi hỏi–đáp, tác tử dựa trên LLM có thể thực hiện tác vụ hoặc "hành động" bằng cách gọi một tập hàm định nghĩa sẵn, thường được gọi là "công cụ" (tools). Khả năng này cho phép chúng tương tác và thao tác với các hệ thống bên ngoài, khiến chúng rất linh hoạt trong việc thực thi tác vụ. Mức độ tự trị của tác tử dựa trên LLM có thể khác nhau:

- **Tác tử tự trị** (autonomous agent) hoạt động độc lập, thực hiện tác vụ với sự can thiệp tối thiểu của con người, dựa trên các quy tắc định nghĩa sẵn, học tăng cường (reinforcement learning) và các vòng phản hồi thích ứng.
- **Tác tử bán tự trị** (semi-autonomous agent) thực hiện tác vụ với sự giám sát định kỳ của con người, để bảo đảm đầu ra đáp ứng mục tiêu do người dùng xác định.

Kiến trúc đa tác tử (multi-agent) là một hệ thống cộng tác trong đó nhiều tác tử, mỗi tác tử có vai trò chuyên biệt, giao tiếp và phối hợp với nhau để giải quyết các bài toán phức tạp hiệu quả hơn so với một tác tử đơn lẻ. Sự phối hợp giữa nhiều tác tử AI này được gọi là **điều phối** (orchestration). Nhờ đó, các tác tử dựa trên LLM có thể tự động hóa tác vụ kiểm thử bằng cách mô phỏng lập luận và ra quyết định của con người.

Trong các công cụ kiểm thử hiện đại, tác tử dựa trên LLM thường được đưa đến người dùng thông qua các trợ lý AI được tích hợp vào quy trình kiểm thử. Các trợ lý này có thể tự động hóa hoạt động kiểm thử trên toàn bộ vòng đời kiểm thử, bằng cách chuyển câu chuyện người dùng hoặc yêu cầu thành các sản phẩm kiểm thử (artefact). Điều này bao gồm phân tích kiểm thử, thiết kế kiểm thử, triển khai kiểm thử, thực thi kiểm thử và báo cáo kiểm thử theo kiểu bán tự trị. Nhờ đó, quy trình tự động hóa được liền mạch từ đầu đến cuối, giảm công sức thủ công và rút ngắn các vòng phản hồi. Đồng thời, việc tự động hóa kiểm thử chuyển từ thực thi dựa trên kịch bản sang **tự động hóa kiểm thử theo mục tiêu, dựa trên tác tử** (goal-driven, agent-based test automation).

Tuy nhiên, các tác tử này gặp cùng những vấn đề về ảo giác, lỗi suy luận và thiên lệch đã nêu khi dùng LLM (xem mục 3.1). Chúng có thể đưa ra kết quả sai hoặc gây hiểu lầm, làm suy giảm độ tin cậy của quy trình kiểm thử tự động. Những rủi ro này có thể được giảm thiểu bằng cách triển khai các quy trình kiểm chứng tự động đối với kết quả của tác tử, hoặc dùng tác tử bán tự trị cho các tác vụ quan trọng.

**Mục tiêu thực hành HO-4.1.3 (H0):** Quan sát cách một tác tử dựa trên LLM hỗ trợ tự động hóa một tác vụ kiểm thử lặp lại.

Buổi trình diễn tập trung vào một tác vụ kiểm thử do tác tử dựa trên LLM thực hiện. Dữ liệu đầu vào được truyền cho tác tử, hành vi của nó và kết quả các hành động sẽ được trình bày để minh họa các khía cạnh khác nhau của việc tích hợp giải pháp dựa trên tác tử vào quy trình kiểm thử.

Buổi trình diễn này cho thấy một ví dụ cụ thể về tác tử dựa trên LLM trong bối cảnh một tác vụ kiểm thử.

## 4.2 Tinh chỉnh và LLMOps: đưa AI tạo sinh vào vận hành cho kiểm thử phần mềm

Hai thực hành chính để đưa hạ tầng kiểm thử dựa trên LLM vào vận hành là tinh chỉnh LLM và quản lý quy trình vận hành thông qua LLMOps (Mailach 2024).

### 4.2.1 Tinh chỉnh LLM cho tác vụ kiểm thử

**Tinh chỉnh** (fine-tuning) điều chỉnh một mô hình ngôn ngữ đã huấn luyện trước, như LLM hoặc mô hình ngôn ngữ nhỏ (SLM, xem mục 1.1.2), để thực hiện các tác vụ cụ thể hoặc để làm cho mô hình phù hợp với các lĩnh vực riêng (Parthasarathy 2024). Quá trình này bao gồm việc huấn luyện thêm mô hình trên một tập dữ liệu có mục tiêu, để mô hình học được tri thức và các sắc thái riêng của lĩnh vực. Nhờ tinh chỉnh, hiệu năng của mô hình được nâng cao cho các ứng dụng chuyên biệt, khiến mô hình chính xác và phù hợp hơn với trường hợp sử dụng đã định.

Trên thực tế, tinh chỉnh phù hợp để trang bị cho các LLM đa dụng những khả năng suy luận chuyên biệt liên quan đến một lĩnh vực cụ thể, hoặc để làm quen với thuật ngữ riêng của lĩnh vực đó. Tinh chỉnh cũng có thể áp dụng cho các mô hình nhỏ hơn, gọi là SLM, vốn ít tốn tài nguyên hơn. Khi tinh chỉnh một SLM, có thể đạt hiệu năng cao hơn cho các tác vụ cụ thể mà không cần chi phí tính toán lớn như đối với LLM. Sự so sánh này cho thấy tính linh hoạt và hiệu quả khi sử dụng cả LLM lẫn SLM, tùy thuộc vào yêu cầu cụ thể của tác vụ.

Ví dụ, trong kiểm thử phần mềm, tinh chỉnh có thể giúp một LLM hoặc SLM sinh ca kiểm thử từ câu chuyện người dùng theo định dạng đầu ra phù hợp với bối cảnh của tổ chức. Bằng cách huấn luyện mô hình trên các câu chuyện người dùng và ca kiểm thử tương ứng của tổ chức, mô hình sẽ bám sát quy trình kiểm thử và thuật ngữ riêng của tổ chức.

Tinh chỉnh một mô hình GenAI cho kiểm thử phần mềm gặp một số thách thức:

- Tránh kết quả thiên lệch hoặc không chính xác bằng cách bảo đảm sử dụng tập dữ liệu huấn luyện chất lượng cao, phù hợp với tác vụ.
- Giảm thiểu hiện tượng **quá khớp** (overfitting), tức mô hình trở nên quá chuyên biệt với dữ liệu huấn luyện và làm giảm hiệu năng trên dữ liệu mới, chưa từng thấy, nhờ đó duy trì khả năng khái quát hóa trong nhiều tình huống khác nhau.
- Xử lý **tính không minh bạch** (opacity), tức thiếu sự rõ ràng về cách LLM đưa ra quyết định hoặc tạo đầu ra, làm việc gỡ lỗi và kiểm chứng trở nên khó khăn.
- Quản lý tài nguyên tính toán đáng kể cần cho quá trình tinh chỉnh (đối với LLM).

**Mục tiêu thực hành HO-4.2.1 (H0):** Quan sát một ví dụ về quy trình tinh chỉnh cho một tác vụ kiểm thử và một LLM/SLM cho sẵn.

Buổi trình diễn này cho thấy các bước khác nhau khi tinh chỉnh một LLM cho một tác vụ kiểm thử cho sẵn. Quy trình bắt đầu bằng việc chọn một LLM hoặc SLM phù hợp. Tiếp theo, một tập dữ liệu được điều chỉnh riêng cho tác vụ kiểm thử được trình bày. Sau đó, một giải pháp mẫu cho quy trình tinh chỉnh được trình bày (ví dụ một framework học máy). Cuối cùng, một prompt được gửi đến mô hình đã tinh chỉnh, và chất lượng đầu ra sinh ra được thảo luận.

Buổi trình diễn quy trình tinh chỉnh LLM/SLM cho một tác vụ kiểm thử cho thấy một số khía cạnh then chốt của quy trình này, đặc biệt là chất lượng dữ liệu huấn luyện.

### 4.2.2 LLMOps khi triển khai và quản lý LLM cho kiểm thử phần mềm

**LLMOps** (Large Language Model Operations) là tập hợp các thực hành, công cụ và quy trình được thiết kế để tối ưu việc phát triển, triển khai và bảo trì LLM trong môi trường vận hành thực tế (Sinha 2024).

Việc sử dụng AI tạo sinh trong quy trình kiểm thử của tổ chức có thể được thực hiện theo nhiều cách khác nhau, và các cách này sẽ ảnh hưởng đến những quyết định LLMOps cần đưa ra. Dưới đây là ba cách tiếp cận khả thi:

- **Dùng chatbot AI:** Các cân nhắc chính với cách tiếp cận này bao gồm quản lý rủi ro về quyền riêng tư và bảo mật dữ liệu, đồng thời tối ưu chi phí. Tổ chức có thể dùng nền tảng LLM như dịch vụ (LLM-as-a-Service) nếu được nhà cung cấp đảm bảo đầy đủ, hoặc triển khai hạ tầng nội bộ dùng LLM mã nguồn mở để kiểm soát tốt hơn. Việc đánh giá kỹ các cam kết của nhà cung cấp hoặc năng lực nội bộ là rất quan trọng để giảm thiểu rủi ro về quyền riêng tư và bảo mật dữ liệu (xem mục 3.2), đồng thời bảo đảm hiệu quả vận hành.
- **Dùng công cụ kiểm thử có khả năng AI tạo sinh:** Cách tiếp cận này có những cân nhắc tương tự chatbot AI, như quyền riêng tư dữ liệu, bảo mật và chi phí vận hành. Ngoài ra, tổ chức phải đánh giá các cam kết về bảo mật dữ liệu và hiệu năng do nhà cung cấp công cụ đưa ra. Các công cụ kiểm thử này thường bổ sung cho quy trình kiểm thử hiện có, do đó cần phân tích chi phí–lợi ích và đánh giá rủi ro kỹ lưỡng.
- **Tự phát triển công cụ kiểm thử dựa trên AI tạo sinh trong nội bộ:** Cách tiếp cận này nhấn mạnh việc kiểm soát toàn diện các rủi ro về quyền riêng tư và bảo mật dữ liệu, cũng như lập kế hoạch cẩn thận cho việc sử dụng tài nguyên AI, như tài nguyên tính toán, lưu trữ dữ liệu và đào tạo nhân sự. Tổ chức cũng phải thiết lập các quy trình có cấu trúc để kiểm chứng và bảo trì các phát triển đặc thù cho AI tạo sinh. Việc tự phát triển giải pháp nội bộ đòi hỏi chuyên môn trong triển khai và vận hành hạ tầng kiểm thử dựa trên LLM.

Các cách tiếp cận này không loại trừ lẫn nhau, vì một tổ chức có thể dùng chatbot AI cho một số tác vụ và phát triển công cụ riêng cho các tác vụ khác. Do đó, chúng có thể được triển khai đồng thời tùy theo các hoạt động kiểm thử cụ thể. Hơn nữa, chúng có thể kết hợp thêm các công nghệ khác, như RAG và tinh chỉnh LLM/SLM, để nâng cao hiệu quả và khả năng thích ứng của quy trình kiểm thử với AI tạo sinh.


---

# 5 Triển khai và tích hợp AI tạo sinh trong tổ chức kiểm thử – 80 phút

**Thuật ngữ then chốt:** Không có

**Thuật ngữ then chốt riêng cho AI tạo sinh:** Shadow AI (AI không được phê duyệt)

**Mục tiêu học tập và mục tiêu thực hành (Hands-on) của Chương 5:**

## 5.1 Lộ trình áp dụng AI tạo sinh trong kiểm thử phần mềm

- **GenAI-5.1.1 (K1)** Nhớ lại các rủi ro của Shadow AI.
- **GenAI-5.1.2 (K2)** Giải thích các khía cạnh chính cần xem xét khi xác định chiến lược AI tạo sinh cho kiểm thử phần mềm.
- **GenAI-5.1.3 (K2)** Tóm tắt các tiêu chí chính để chọn LLM/SLM cho các tác vụ kiểm thử phần mềm trong một bối cảnh cho trước.
- **HO-5.1.3 (H1)** Ước tính chi phí định kỳ khi sử dụng AI tạo sinh cho một tác vụ kiểm thử cho sẵn.
- **GenAI-5.1.4 (K1)** Nhớ lại các giai đoạn chính khi áp dụng AI tạo sinh trong một tổ chức kiểm thử.

## 5.2 Quản lý thay đổi khi áp dụng AI tạo sinh cho kiểm thử phần mềm

- **GenAI-5.2.1 (K2)** Giải thích các kỹ năng và lĩnh vực kiến thức thiết yếu mà tester cần có để làm việc hiệu quả với AI tạo sinh trong quy trình kiểm thử.
- **GenAI-5.2.2 (K1)** Nhớ lại các chiến lược phát triển năng lực AI trong các nhóm kiểm thử, nhằm hỗ trợ việc áp dụng AI tạo sinh vào các hoạt động kiểm thử.
- **GenAI-5.2.3 (K1)** Nhận biết cách quy trình và trách nhiệm kiểm thử thay đổi trong một tổ chức kiểm thử khi áp dụng AI tạo sinh.

---

## 5.1 Lộ trình áp dụng AI tạo sinh trong kiểm thử phần mềm

Một chiến lược kiểm thử với AI tạo sinh cần xem xét kỹ các khía cạnh then chốt như mục tiêu kiểm thử cần đạt, việc lựa chọn LLM phù hợp, các vấn đề về dữ liệu đầu vào dùng để viết prompt, và việc tuân thủ các tiêu chuẩn và quy định về AI. Dựa trên chiến lược này, tổ chức có thể xây dựng lộ trình và theo dõi tiến độ tích hợp AI tạo sinh vào quy trình kiểm thử.

### 5.1.1 Rủi ro của Shadow AI

Shadow AI có thể dẫn đến rủi ro về bảo mật, tuân thủ và quyền riêng tư dữ liệu:

- **Điểm yếu về bảo mật thông tin và quyền riêng tư dữ liệu:** Các công cụ AI cá nhân có thể thiếu cơ chế bảo mật vững chắc, dẫn đến nguy cơ vi phạm dữ liệu.
- **Vấn đề tuân thủ và pháp lý:** Dùng công cụ AI chưa được phê duyệt có thể dẫn đến việc không tuân thủ các tiêu chuẩn và quy định của ngành (xem mục 3.4.1), và có thể kéo theo hệ quả pháp lý.
- **Quyền sở hữu trí tuệ chưa rõ ràng:** Việc dùng công cụ AI có điều khoản cấp phép không rõ ràng có thể khiến người dùng LLM đối mặt với tranh chấp sở hữu trí tuệ, đặc biệt nếu dữ liệu có bản quyền được xử lý mà không có sự cho phép phù hợp.

Một chiến lược và các bước triển khai, tích hợp AI tạo sinh có thể giúp tổ chức kiểm thử tránh được rủi ro Shadow AI.

### 5.1.2 Các khía cạnh chính của chiến lược AI tạo sinh trong kiểm thử phần mềm

Để triển khai thành công chiến lược AI tạo sinh trong kiểm thử, tổ chức phải xem xét cẩn thận nhiều yếu tố then chốt nhằm bảo đảm tích hợp suôn sẻ và đạt kết quả tối ưu. Việc này bắt đầu bằng việc xác định các mục tiêu kiểm thử có thể đo lường đối với AI tạo sinh, chẳng hạn tăng năng suất kiểm thử, rút ngắn chu kỳ kiểm thử và cải thiện chất lượng kiểm thử. Việc chọn đúng LLM là yếu tố quan trọng (xem mục 5.1.3) và phải phù hợp với các mục tiêu kiểm thử này, đồng thời bảo đảm tương thích với hạ tầng kiểm thử hiện có và đáp ứng yêu cầu về khả năng mở rộng của hệ thống.

Chất lượng dữ liệu đóng vai trò then chốt, vì hiệu quả của kiểm thử dựa trên LLM phụ thuộc vào dữ liệu đầu vào chính xác và phù hợp, được bảo vệ bởi các quy trình bảo mật vững chắc. Vì vậy, duy trì chất lượng cao cho dữ liệu đầu vào là yếu tố quan trọng để đạt được kết quả đáng tin cậy.

Cần cung cấp các chương trình đào tạo toàn diện để bảo đảm các nhóm kiểm thử có đủ kỹ năng kỹ thuật và đạo đức cần thiết để sử dụng công cụ AI tạo sinh hiệu quả. Ngoài đào tạo, cần thu thập các chỉ số cụ thể để đo lường hiệu quả của kết quả AI tạo sinh (xem mục 2.3.1).

Để bảo đảm tuân thủ các tiêu chuẩn quy định và các hướng dẫn về đạo đức, tổ chức nên thiết lập các hướng dẫn quy trình cho việc sử dụng AI tạo sinh, bao gồm: quy tắc sử dụng dữ liệu nhạy cảm; nghĩa vụ minh bạch (ví dụ: nội dung nào được tạo bằng AI tạo sinh); và các **cổng chất lượng** (quality gates) có rà soát testware được sinh ra.

### 5.1.3 Lựa chọn LLM/SLM cho các tác vụ kiểm thử phần mềm

Có rất nhiều LLM/SLM, mỗi mô hình có khả năng chức năng khác nhau (ví dụ: đầu vào đa phương thức, năng lực suy luận), đặc điểm kỹ thuật khác nhau (ví dụ: kích thước cửa sổ ngữ cảnh) và loại giấy phép khác nhau (ví dụ: thương mại so với mã nguồn mở). Dù có nhiều bộ đánh giá chuẩn (benchmark) để đánh giá LLM/SLM cho các tác vụ như xử lý ngôn ngữ tự nhiên, sinh mã hay phân tích hình ảnh, chỉ một số ít được thiết kế riêng cho tác vụ kiểm thử phần mềm (Wenhan 2024). Vì vậy, việc chọn LLM/SLM cho tác vụ kiểm thử đòi hỏi cân nhắc kỹ lưỡng theo nhiều tiêu chí then chốt:

- **Hiệu năng của mô hình:** Đánh giá hiệu năng của mô hình đối với các tác vụ kiểm thử mục tiêu, so với bộ đánh giá chuẩn của tổ chức, sử dụng các chỉ số như những chỉ số đã trình bày trong mục 2.3.1.
- **Khả năng tinh chỉnh:** Đánh giá xem có thể và có hữu ích không khi tinh chỉnh mô hình ngôn ngữ (LLM hoặc SLM) bằng dữ liệu đặc thù lĩnh vực để cải thiện hiệu năng cho một trường hợp sử dụng cụ thể, tăng độ chính xác và mức độ liên quan trong các ngữ cảnh chuyên biệt.
- **Chi phí định kỳ:** Cân nhắc chi phí định kỳ khi dùng LLM/SLM, bao gồm phí cấp phép và chi phí vận hành, để bảo đảm phù hợp với ngân sách của tổ chức cho các tác vụ kiểm thử mục tiêu.
- **Cộng đồng và hỗ trợ:** Chọn các mô hình có cộng đồng hỗ trợ tích cực và tài liệu chi tiết, để hỗ trợ việc triển khai và xử lý sự cố.

Bằng cách đánh giá cẩn thận các tiêu chí này, các tổ chức kiểm thử có thể chọn một hoặc nhiều LLM/SLM đáp ứng nhu cầu cụ thể và các ràng buộc của tổ chức.

**Mục tiêu thực hành HO-5.1.3 (H1):** Ước tính chi phí định kỳ khi sử dụng AI tạo sinh cho một tác vụ kiểm thử cho sẵn.

Bài tập này tập trung vào việc ước tính chi phí định kỳ khi dùng AI tạo sinh cho một tác vụ kiểm thử cụ thể, dựa trên nhiều giả định khác nhau. Các yếu tố này bao gồm số lượng token của dữ liệu đầu vào và đầu ra, các prompt được sử dụng và tần suất thực hiện tác vụ. Mô hình giá của một số nhà cung cấp LLM/SLM sẽ được tìm hiểu và so sánh, bao gồm ít nhất một giải pháp thương mại và một mô hình mã nguồn mở có giấy phép.

Bài tập này giúp người tham gia tính toán và thử nghiệm chi phí định kỳ của AI tạo sinh trong các điều kiện kiểm thử thực tế, từ đó hiểu được những hệ quả tài chính của các cách tiếp cận và nhà cung cấp khác nhau.

### 5.1.4 Các giai đoạn khi áp dụng AI tạo sinh trong kiểm thử phần mềm

Việc áp dụng AI tạo sinh trong một tổ chức kiểm thử gồm ba giai đoạn chính:

1. **Khám phá:** Giai đoạn đầu tập trung vào nâng cao nhận thức và xây dựng năng lực. Các hoạt động bao gồm đào tạo nhóm kiểm thử về khái niệm AI tạo sinh, cấp quyền truy cập vào LLM/SLM, và thử nghiệm các trường hợp sử dụng ban đầu để tester làm quen và xây dựng sự tự tin.
2. **Khởi động và xác định cách sử dụng:** Khi đã có hiểu biết cơ bản, giai đoạn thứ hai tập trung vào việc xác định và ưu tiên các trường hợp sử dụng AI tạo sinh thiết thực trong kiểm thử phần mềm. Giai đoạn này bao gồm đánh giá hạ tầng kiểm thử dựa trên LLM, phát triển chuyên môn và bảo đảm phù hợp với nhu cầu của tổ chức (xem [ISTQB_CTFL_SYL] mục 6).
3. **Sử dụng và lặp lại cải tiến:** Ở giai đoạn nâng cao này, tổ chức tích hợp đầy đủ AI tạo sinh vào quy trình kiểm thử. Việc theo dõi liên tục tiến độ áp dụng AI tạo sinh cho kiểm thử và các công cụ liên quan được duy trì, cùng với đo lường và quản lý quá trình chuyển đổi, để bảo đảm lợi ích bền vững và khả năng mở rộng.

Các giai đoạn này có thể diễn ra song song cho các trường hợp sử dụng khác nhau. Ví dụ, phân tích báo cáo kiểm thử có thể đã đi xa hơn trên lộ trình, trong khi tự động hóa kiểm thử vẫn ở giai đoạn đầu. Đồng thời, cũng cần nhận diện và xử lý sớm những lo ngại như nỗi sợ bị thay thế việc làm, vì điều này có thể ảnh hưởng đến mức độ chấp nhận và tinh thần của nhóm.

## 5.2 Quản lý thay đổi khi áp dụng AI tạo sinh cho kiểm thử phần mềm

Việc triển khai thành công AI tạo sinh trong một tổ chức kiểm thử đòi hỏi một cách tiếp cận có cấu trúc đối với quy trình quản lý thay đổi. Các khía cạnh then chốt bao gồm xây dựng các kỹ năng AI tạo sinh thiết yếu và thay đổi các vai trò kiểm thử truyền thống để thích ứng với quy trình kiểm thử có AI hỗ trợ. Sự chuyển đổi này bao gồm cả kỹ năng kỹ thuật lẫn các khía cạnh tổ chức.

### 5.2.1 Kỹ năng và kiến thức thiết yếu để kiểm thử với AI tạo sinh

Để tích hợp AI tạo sinh vào kiểm thử thành công, cần nắm vững các kỹ thuật kỹ thuật prompt, hiểu cửa sổ ngữ cảnh của mô hình, và phát triển các phương pháp rà soát kiểm thử. Tester phải kết hợp chuyên môn về lĩnh vực và kiểm thử với kỹ năng AI để đánh giá kiểm thử do LLM điều khiển trong các tác vụ như sinh ca kiểm thử, phân tích báo cáo khuyết tật và sinh dữ liệu kiểm thử.

Các năng lực then chốt bao gồm đánh giá khả năng của LLM, hiểu các kỹ thuật tinh chỉnh prompt, và đánh giá testware do AI tạo sinh. Kiến thức thiết yếu bao gồm hiểu các rủi ro vốn có của AI tạo sinh, cùng nhận thức về các chiến lược giảm thiểu phổ biến. Tester cần hiểu các hệ quả về bảo mật dữ liệu khi chia sẻ testware với LLM, thực hiện **làm sạch dữ liệu** (data sanitization, tức là loại bỏ hoặc che giấu thông tin nhạy cảm, cá nhân hoặc bí mật), và tuân theo các thực hành kỹ thuật prompt bảo toàn quyền riêng tư dữ liệu. Về môi trường, cần tối ưu việc chọn mô hình và cách sử dụng để giảm chi phí tính toán, chọn mô hình có kích thước phù hợp với tác vụ kiểm thử, và cân bằng lợi ích của tự động hóa bằng AI tạo sinh với tác động đến chi phí và mức tiêu thụ năng lượng.

> 📝 *Ghi chú dịch:* "Right-sized models" được dịch là "mô hình có kích thước phù hợp", nghĩa là không quá lớn so với nhu cầu. Thuật ngữ này không phổ biến trong tiếng Việt nên bạn có thể giữ tiếng Anh trong ngoặc để đối chiếu.

### 5.2.2 Xây dựng năng lực AI tạo sinh trong các nhóm kiểm thử

Cách tiếp cận thực hành là yếu tố thiết yếu để đào tạo chiến lược các nhóm kiểm thử về AI tạo sinh. Điều này bao gồm thực hành với nhiều LLM/SLM khác nhau, theo các lộ trình học tập có cấu trúc, và dần phát triển kiến thức thông qua chia sẻ trong tổ chức. Trọng tâm đào tạo là xây dựng kỹ năng thực tế thông qua các bài tập có hướng dẫn, học hỏi lẫn nhau giữa đồng nghiệp, và dần tích hợp AI vào công việc kiểm thử hằng ngày.

Các thành viên trong nhóm kiểm thử tiến từ việc thành thạo cách viết prompt cơ bản đến việc dùng các kỹ thuật tập trung hơn, chẳng hạn **prompt đặc thù cho kiểm thử** (test-specific prompts). Một **mẫu prompt** (prompt pattern) là khuôn mẫu có thể tái sử dụng để viết prompt hiệu quả, giúp định hướng AI tạo sinh đến các kết quả nhất quán và đáng tin cậy. Các **cộng đồng thực hành** (communities of practice) nội bộ hỗ trợ việc chia sẻ kiến thức liên tục, với các buổi họp định kỳ để làm nổi bật những ứng dụng AI tạo sinh thành công, thảo luận các thách thức và tinh chỉnh các thực hành tốt nhất. Các cộng đồng này thúc đẩy cải tiến liên tục bằng cách chia sẻ thư viện mẫu prompt và ghi lại bài học kinh nghiệm về AI tạo sinh cho việc triển khai kiểm thử qua các dự án và lĩnh vực khác nhau.

### 5.2.3 Thay đổi quy trình kiểm thử trong các tổ chức kiểm thử có AI hỗ trợ

Việc tích hợp AI tạo sinh làm thay đổi quy trình kiểm thử truyền thống của tester và trưởng nhóm kiểm thử trong tổ chức.

Tester chuyển từ chuyên gia thiết kế và thực thi kiểm thử thành **chuyên gia kiểm thử có AI hỗ trợ**, kết hợp chuyên môn về kỹ thuật kiểm thử với kỹ năng hướng dẫn và kiểm chứng testware do AI sinh ra. Nhiệm vụ của họ mở rộng để bao gồm rà soát toàn bộ đầu ra dựa trên AI, tinh chỉnh prompt, và duy trì các thư viện prompt đặc thù cho kiểm thử.

Trách nhiệm của trưởng nhóm kiểm thử được cập nhật để bao gồm việc xây dựng chiến lược kiểm thử dựa trên AI, quản lý rủi ro dựa trên AI, và giám sát và kiểm soát các quy trình kiểm thử dựa trên AI. Trưởng nhóm tập trung vào việc cân bằng năng lực của con người và AI, thiết lập các khuôn khổ quản trị AI (AI governance) cho từng trường hợp sử dụng, và bảo đảm đội ngũ kiểm thử vừa giữ được các năng lực kiểm thử truyền thống, vừa có năng lực AI (AI literacy). Trưởng nhóm không chỉ lãnh đạo tester là con người mà còn phải phối hợp với các tác tử kiểm thử được hỗ trợ bởi GenAI, do đó cần các kỹ năng quản lý mới để điều hành các nhóm lai gồm người và công cụ GenAI.

## 6 Tài liệu tham khảo

### Tiêu chuẩn

- ISO/IEC 42001:2023 (2023), Information technology — Artificial intelligence — Management system
- ISO/IEC 23053:2022 (2022), Framework for Artificial Intelligence (AI) Systems Using Machine Learning (ML)

### Tài liệu ISTQB®

- [ISTQB_CTFL_SYL] ISTQB® Foundation Level Syllabus v4.0, 2023

### Tham chiếu thuật ngữ

> Mục này giữ nguyên tiếng Anh theo quy tắc của skill, vì là danh mục tài liệu tham khảo. Thuật ngữ kiểm thử được tra cứu tại ISTQB® Glossary (glossary.istqb.org).


---

# Phụ lục

Bản này gồm các Phụ lục A, B, C, D và E. Mục Index (chỉ mục theo số trang) không được dịch, vì các số trang tham chiếu đến bản tiếng Anh và sẽ không khớp với bản dịch.

---

## 7 Phụ lục A – Mục tiêu học tập và mức độ nhận thức

Mục tiêu học tập cụ thể áp dụng cho đề cương này được nêu ở đầu mỗi chương. Mỗi chủ đề trong đề cương sẽ được kiểm tra theo mục tiêu học tập tương ứng.

Mỗi mục tiêu học tập bắt đầu bằng một động từ hành động, tương ứng với mức độ nhận thức của kiến thức như dưới đây.

### K1: Ghi nhớ (Remember)

Thí sinh sẽ ghi nhớ, nhận biết và gợi lại một thuật ngữ hoặc khái niệm.

**Động từ hành động:** nhớ lại (recall), nhận biết (recognize).

**Ví dụ:**
- Nhớ lại các khái niệm của tháp kiểm thử (test pyramid).
- Nhận biết các mục tiêu kiểm thử điển hình.

### K2: Hiểu (Understand)

Thí sinh có thể chọn các lý do hoặc giải thích cho những phát biểu liên quan đến chủ đề, đồng thời có thể tóm tắt, so sánh, phân loại và đưa ra ví dụ cho khái niệm kiểm thử.

**Động từ hành động:** phân loại (classify), so sánh (compare), phân biệt (differentiate, distinguish), giải thích (explain), đưa ra ví dụ (give examples), diễn giải (interpret), tóm tắt (summarize).

| Ví dụ | Ghi chú |
|---|---|
| Phân loại các công cụ kiểm thử theo mục đích và các hoạt động kiểm thử mà chúng hỗ trợ. | |
| So sánh các mức kiểm thử khác nhau. | Có thể dùng để tìm điểm giống nhau, khác nhau, hoặc cả hai. |
| Phân biệt kiểm thử với gỡ lỗi (debugging). | Tìm sự khác biệt giữa các khái niệm. |
| Phân biệt rủi ro dự án với rủi ro sản phẩm. | Cho phép phân loại riêng biệt hai (hoặc nhiều) khái niệm. |
| Giải thích tác động của bối cảnh lên quy trình kiểm thử. | |
| Đưa ra ví dụ về lý do tại sao kiểm thử là cần thiết. | |
| Suy ra nguyên nhân gốc của khuyết tật từ một hồ sơ lỗi thất bại cho trước. | |
| Tóm tắt các hoạt động của quy trình rà soát sản phẩm công việc. | |

### K3: Áp dụng (Apply)

Thí sinh có thể thực hiện một quy trình khi gặp tác vụ quen thuộc, hoặc chọn đúng quy trình và áp dụng vào một ngữ cảnh cho trước.

**Động từ hành động:** áp dụng (apply), triển khai (implement), chuẩn bị (prepare), sử dụng (use).

| Ví dụ | Ghi chú |
|---|---|
| Áp dụng phân tích giá trị biên để suy ra ca kiểm thử từ các yêu cầu cho trước. | Nên đề cập đến một quy trình, kỹ thuật hoặc tiến trình cụ thể. |
| Triển khai các phương pháp thu thập chỉ số để đáp ứng yêu cầu kỹ thuật và quản lý. | |
| Chuẩn bị các kiểm thử khả năng cài đặt (installability) cho ứng dụng di động. | |
| Sử dụng truy xuất nguồn gốc (traceability) để theo dõi tiến độ kiểm thử về mức độ đầy đủ và nhất quán với mục tiêu kiểm thử, chiến lược kiểm thử và kế hoạch kiểm thử. | Có thể dùng trong mục tiêu học tập yêu cầu thí sinh biết sử dụng một kỹ thuật hoặc quy trình. Tương tự như "áp dụng". |

**Tài liệu tham khảo (cho các mức độ nhận thức của mục tiêu học tập):** Anderson, L. W. và Krathwohl, D. R. (biên tập) (2001), *A Taxonomy for Learning, Teaching, and Assessing: A Revision of Bloom's Taxonomy of Educational Objectives*, Allyn & Bacon. (Tên sách giữ nguyên tiếng Anh theo quy tắc của skill.)

---

## 8 Phụ lục B – Ma trận truy vết kết quả kinh doanh và mục tiêu học tập

Mục này liệt kê sự truy vết giữa các kết quả kinh doanh (Business Outcomes – BO) và mục tiêu học tập (Learning Objectives – LO) của chứng chỉ Certified Tester Testing with Generative AI. Mục thực hành (HO) không được liệt kê trong bảng này, vì mỗi HO gắn với đúng một LO. Truy vết giữa HO và BO đi qua LO mà HO đó gắn vào.

### 8.1 Kết quả kinh doanh

| Mã | Kết quả kinh doanh | Số LO liên quan |
|---|---|---|
| GenAI-BO1 | Hiểu các khái niệm nền tảng, khả năng và giới hạn của AI tạo sinh. | 8 |
| GenAI-BO2 | Phát triển kỹ năng thực hành viết prompt cho LLM trong kiểm thử phần mềm. | 10 |
| GenAI-BO3 | Hiểu rõ rủi ro và biện pháp giảm thiểu khi dùng AI tạo sinh trong kiểm thử phần mềm. | 11 |
| GenAI-BO4 | Hiểu rõ các ứng dụng của giải pháp AI tạo sinh trong kiểm thử phần mềm. | 19 |
| GenAI-BO5 | Đóng góp hiệu quả vào việc xác định và triển khai chiến lược và lộ trình AI tạo sinh cho kiểm thử phần mềm trong tổ chức. | 13 |

### 8.2 Ma trận LO – BO

Dấu X đánh dấu LO có liên quan đến BO tương ứng. Cột "Số LO liên quan" ở trên là số lượng LO trong mỗi cột.

| LO | Mục tiêu học tập | K | BO1 | BO2 | BO3 | BO4 | BO5 |
|---|---|---|---|---|---|---|---|
| **1 Giới thiệu về AI tạo sinh trong kiểm thử phần mềm** | | | | | | | |
| 1.1.1 | Nhớ lại các loại AI: AI biểu tượng, học máy cổ điển, học sâu và AI tạo sinh. | K1 | X | | | | |
| 1.1.2 | Giải thích những điều cơ bản về AI tạo sinh và mô hình ngôn ngữ lớn. | K2 | X | | | | |
| 1.1.3 | Phân biệt LLM nền tảng, LLM được tinh chỉnh theo chỉ dẫn và LLM suy luận. | K2 | X | | | | |
| 1.1.4 | Tóm tắt các nguyên tắc cơ bản của LLM đa phương thức và mô hình thị giác–ngôn ngữ. | K2 | X | | | | |
| 1.2.1 | Đưa ra ví dụ về khả năng của LLM đối với các tác vụ kiểm thử. | K2 | X | | | X | |
| 1.2.2 | So sánh các mô hình tương tác khi dùng AI tạo sinh trong kiểm thử phần mềm. | K2 | X | | | X | |
| **2 Kỹ thuật prompt để kiểm thử phần mềm hiệu quả** | | | | | | | |
| 2.1.1 | Đưa ra ví dụ về cấu trúc của prompt dùng trong AI tạo sinh cho kiểm thử phần mềm. | K2 | | X | | | |
| 2.1.2 | Phân biệt các kỹ thuật prompt cốt lõi cho kiểm thử phần mềm. | K2 | | X | | | |
| 2.1.3 | Phân biệt system prompt và user prompt. | K2 | | X | | | |
| 2.2.1 | Áp dụng AI tạo sinh vào các tác vụ phân tích kiểm thử. | K3 | | X | | | |
| 2.2.2 | Áp dụng AI tạo sinh vào các tác vụ thiết kế và triển khai kiểm thử. | K3 | | X | | | |
| 2.2.3 | Áp dụng AI tạo sinh vào kiểm thử hồi quy tự động. | K3 | | X | | | |
| 2.2.4 | Áp dụng AI tạo sinh vào giám sát và kiểm soát kiểm thử. | K3 | | X | | | |
| 2.2.5 | Chọn và áp dụng kỹ thuật prompt phù hợp cho một bối cảnh và tác vụ kiểm thử cho trước. | K3 | | X | | X | |
| 2.3.1 | Hiểu các chỉ số đánh giá kết quả AI tạo sinh trên tác vụ kiểm thử. | K2 | | X | X | X | |
| 2.3.2 | Đưa ra ví dụ về kỹ thuật đánh giá và tinh chỉnh prompt lặp đi lặp lại. | K2 | | X | X | X | |
| **3 Quản lý rủi ro của AI tạo sinh trong kiểm thử phần mềm** | | | | | | | |
| 3.1.1 | Nhớ lại định nghĩa của ảo giác, lỗi suy luận và thiên lệch trong hệ thống AI tạo sinh. | K1 | X | | X | X | |
| 3.1.2 | Xác định ảo giác, lỗi suy luận và thiên lệch trong đầu ra của LLM. | K3 | | | X | X | |
| 3.1.3 | Tóm tắt các kỹ thuật giảm thiểu ảo giác, lỗi suy luận và thiên lệch trong tác vụ kiểm thử phần mềm. | K2 | | | X | X | |
| 3.1.4 | Nhớ lại các kỹ thuật giảm thiểu hành vi không xác định của LLM. | K1 | X | | X | X | |
| 3.2.1 | Giải thích các rủi ro chính về quyền riêng tư dữ liệu và bảo mật khi dùng AI tạo sinh trong kiểm thử phần mềm. | K2 | | | X | X | |
| 3.2.2 | Đưa ra ví dụ về lỗ hổng và rủi ro quyền riêng tư dữ liệu khi dùng AI tạo sinh trong kiểm thử phần mềm. | K2 | | | X | X | |
| 3.2.3 | Tóm tắt các chiến lược giảm thiểu nhằm bảo vệ quyền riêng tư dữ liệu và tăng cường bảo mật. | K2 | | | X | X | |
| 3.3.1 | Giải thích tác động của đặc điểm tác vụ và cách dùng mô hình lên mức tiêu thụ năng lượng của AI tạo sinh. | K2 | | | X | X | |
| 3.4.1 | Nhớ lại các ví dụ về quy định, tiêu chuẩn và khung thực hành tốt nhất về AI liên quan đến AI tạo sinh trong kiểm thử phần mềm. | K1 | | | X | X | X |
| **4 Hạ tầng kiểm thử dựa trên LLM cho kiểm thử phần mềm** | | | | | | | |
| 4.1.1 | Giải thích các thành phần và khái niệm kiến trúc chính của hạ tầng kiểm thử dựa trên LLM. | K2 | | | | X | X |
| 4.1.2 | Tóm tắt sinh tăng cường truy xuất (RAG). | K2 | | | | X | X |
| 4.1.3 | Giải thích vai trò và cách ứng dụng của tác tử dựa trên LLM trong tự động hóa quy trình kiểm thử. | K2 | | | | X | X |
| 4.2.1 | Giải thích việc tinh chỉnh mô hình ngôn ngữ cho các tác vụ kiểm thử cụ thể. | K2 | | | | X | X |
| 4.2.2 | Giải thích LLMOps và vai trò của nó trong triển khai và quản lý LLM cho các tác vụ kiểm thử. | K2 | | | | X | X |
| **5 Triển khai và tích hợp AI tạo sinh trong tổ chức kiểm thử** | | | | | | | |
| 5.1.1 | Nhớ lại các rủi ro của Shadow AI. | K1 | | | | | X |
| 5.1.2 | Giải thích các khía cạnh chính cần xem xét khi xác định chiến lược AI tạo sinh cho kiểm thử phần mềm. | K2 | | | | | X |
| 5.1.3 | Tóm tắt các tiêu chí chính để chọn LLM/SLM cho tác vụ kiểm thử trong một bối cảnh cho trước. | K2 | | | | | X |
| 5.1.4 | Nhớ lại các giai đoạn chính khi áp dụng AI tạo sinh trong một tổ chức kiểm thử. | K1 | | | | | X |
| 5.2.1 | Giải thích các kỹ năng và lĩnh vực kiến thức thiết yếu mà tester cần có để làm việc hiệu quả với AI tạo sinh. | K2 | | | | | X |
| 5.2.2 | Nhớ lại các chiến lược phát triển năng lực AI trong nhóm kiểm thử để hỗ trợ việc áp dụng AI tạo sinh. | K1 | | | | | X |
| 5.2.3 | Nhận biết cách quy trình và trách nhiệm kiểm thử thay đổi trong tổ chức khi áp dụng AI tạo sinh cho kiểm thử. | K1 | | | | | X |

> 📝 *Ghi chú dịch:* Bảng trên dịch lại mục tiêu học tập theo cách diễn đạt của Phụ lục B, có thể khác đôi chút so với cách dịch trong từng chương. Khi cần chính xác tuyệt đối, hãy đối chiếu với bản gốc.

---

## 9 Phụ lục C – Ghi chú phát hành

Phiên bản hiện tại là V1.1. Ghi chú phát hành cho phiên bản đầu tiên có thể được tải xuống (theo bản gốc).

---

## 10 Phụ lục D – Thuật ngữ riêng về AI tạo sinh

| Thuật ngữ | Định nghĩa |
|---|---|
| AI chatbot (chatbot AI) | Một tác nhân hội thoại sử dụng LLM để xử lý câu hỏi và tạo phản hồi giống con người, cho phép tương tác qua lại với người dùng. |
| Cửa sổ ngữ cảnh (context window) | Phạm vi văn bản, đo bằng token, mà mô hình ngôn ngữ xem xét khi tạo phản hồi, ảnh hưởng đến mức độ liên quan và tính mạch lạc của đầu ra. |
| Học sâu (deep learning) | Học máy sử dụng mạng nơ-ron nhiều lớp. |
| Embedding | Kỹ thuật biểu diễn token dưới dạng vector dày trong một không gian liên tục, được học trong quá trình huấn luyện để nắm bắt các quan hệ ngữ nghĩa, cú pháp và ngữ cảnh. |
| Đặc trưng (feature) | Một thuộc tính đo được riêng lẻ của dữ liệu đầu vào, được thuật toán học máy dùng để huấn luyện và được mô hình học máy dùng để dự đoán. |
| Prompt few-shot (few-shot prompting) | Kỹ thuật trong đó mô hình được cung cấp vài ví dụ ngay trong prompt để hướng dẫn cách sinh phản hồi phù hợp. |
| Tinh chỉnh (fine-tuning) | Quá trình học có giám sát, dùng tập dữ liệu gồm các ví dụ có nhãn để cập nhật trọng số của LLM, làm cho mô hình thích nghi với một tác vụ hoặc lĩnh vực cụ thể. |
| LLM nền tảng (foundation LLM; đồng nghĩa: base LLM) | Mô hình đa dụng được huấn luyện trước trên dữ liệu văn bản rộng, có khả năng dự đoán từ tiếp theo dựa trên các mẫu ngôn ngữ đã học. |
| AI tạo sinh (Generative AI – GenAI) | Loại hệ thống trí tuệ nhân tạo sử dụng mô hình học máy để tạo ra nội dung (mới) giống với nội dung do con người tạo ra. |
| GPT (generative pre-trained transformer) | Mô hình học sâu dựa trên transformer, được huấn luyện trước trên lượng lớn dữ liệu văn bản để hiểu và sinh văn bản giống con người. |
| Ảo giác (hallucination) | Thông tin sai do LLM tạo ra. |
| LLM được tinh chỉnh theo chỉ dẫn (instruction-tuned LLM) | LLM nền tảng được huấn luyện để làm theo chỉ dẫn, thường được tăng cường bằng phản hồi để khuyến khích đưa ra câu trả lời đúng. |
| Mô hình ngôn ngữ lớn (large language model – LLM) | Chương trình máy tính sử dụng tập dữ liệu ngôn ngữ rất lớn để hiểu và tạo văn bản một cách tương tự con người. |
| Tác tử dựa trên LLM (LLM-powered agent) | Ứng dụng tích hợp khả năng suy luận, ra quyết định và bộ nhớ của LLM, sử dụng các công cụ để thực hiện tác vụ. |
| LLMOps | Các thực hành, công cụ và quy trình nhằm triển khai, giám sát và bảo trì LLM trong môi trường vận hành thực tế. |
| Học máy (machine learning – ML) | Quá trình sử dụng kỹ thuật tính toán để giúp hệ thống học từ dữ liệu hoặc kinh nghiệm (ISO/IEC TR 29119-11). |
| Meta prompting | Việc soạn các chỉ dẫn ở cấp cao hơn, dùng để sinh ra prompt cụ thể nhằm khám phá hoặc tự động hóa khả năng của mô hình. |
| Mô hình đa phương thức (multimodal model) | Mô hình GenAI có khả năng xử lý và sinh nội dung trên nhiều loại dữ liệu, như văn bản, hình ảnh và âm thanh. |
| Xử lý ngôn ngữ tự nhiên (natural language processing – NLP) | Việc máy tính xử lý dữ liệu được mã hóa bằng ngôn ngữ tự nhiên để truy xuất thông tin và biểu diễn tri thức. |
| Prompt one-shot (one-shot prompting) | Kỹ thuật viết prompt trong đó prompt chứa một ví dụ để hướng dẫn phản hồi của LLM. |
| Prompt (prompt) | Đầu vào bằng ngôn ngữ tự nhiên được cung cấp để gợi ra phản hồi cụ thể từ AI tạo sinh và LLM. |
| Chuỗi prompt (prompt chaining) | Kỹ thuật dùng đầu ra của một prompt làm đầu vào cho prompt khác, tạo thành một chuỗi prompt. |
| Kỹ thuật prompt (prompt engineering) | Quá trình thiết kế và tinh chỉnh các prompt đầu vào để hướng dẫn LLM tạo ra đầu ra mong muốn. |
| LLM suy luận (reasoning LLM) | LLM được xây dựng trên các mô hình được tinh chỉnh theo chỉ dẫn, nhằm cải thiện khả năng mô phỏng quá trình suy luận giống con người. |
| RAG (retrieval-augmented generation) | Kỹ thuật kết hợp khả năng của LLM với bộ truy xuất để lấy dữ liệu liên quan, nhằm sinh phản hồi chính xác và phù hợp ngữ cảnh. |
| Shadow AI | Việc sử dụng công cụ hoặc hệ thống AI tạo sinh trong một tổ chức mà không có sự phê duyệt hoặc giám sát chính thức. |
| SLM (small language model) | Mô hình ngôn ngữ được thiết kế và huấn luyện có chủ đích để nhỏ gọn, cân bằng giữa hiệu quả và khả năng hiểu ngôn ngữ cho một tác vụ cụ thể. |
| Symbolic AI (AI biểu tượng) | Cách tiếp cận AI dùng ký hiệu, luật và tri thức có cấu trúc để mô hình hóa suy luận. |
| System prompt | Tập chỉ dẫn được định sẵn, thường ẩn với người dùng chatbot, thiết lập ổn định bối cảnh, giọng điệu và giới hạn cho phản hồi của LLM và định hướng hành vi trong suốt các tương tác. |
| Temperature | Tham số điều khiển mức độ ngẫu nhiên hoặc tính sáng tạo trong đầu ra của LLM. |
| Tách token (tokenization) | Quá trình chia văn bản thành các đơn vị nhỏ hơn để mô hình ngôn ngữ xử lý. |
| Transformer | Kiến trúc mô hình học sâu sử dụng cơ chế tự chú ý (self-attention) để nắm bắt các phụ thuộc xa trong chuỗi đầu vào. |
| User prompt | Chỉ dẫn hoặc truy vấn do người dùng nhập vào LLM, nhằm hướng dẫn phản hồi để thực hiện một tác vụ cụ thể hoặc cung cấp thông tin mong muốn. |
| Cơ sở dữ liệu vector (vector database) | Cơ sở dữ liệu được tối ưu để lưu trữ và truy vấn các biểu diễn vector nhiều chiều của dữ liệu. |
| Mô hình thị giác–ngôn ngữ (vision-language model) | Hệ thống GenAI xử lý đồng thời dữ liệu thị giác và văn bản để thực hiện tác vụ, bằng cách liên kết và sinh nội dung trên cả hai phương thức. |
| Prompt zero-shot (zero-shot prompting) | Kỹ thuật viết prompt không có ví dụ, dựa vào kiến thức sẵn có của mô hình để tạo phản hồi. |

---

## 11 Phụ lục E – Nhãn hiệu

ISTQB® là nhãn hiệu đã đăng ký của International Software Testing Qualifications Board.


---

# 12 Chỉ mục (Index)

Tất cả thuật ngữ kiểm thử được định nghĩa trong ISTQB® Glossary (http://glossary.istqb.org/).

> 📝 *Lưu ý:* Cột "Số trang (bản gốc)" giữ nguyên số trang của bản tiếng Anh, để bạn tra cứu đối chiếu. Các số này sẽ không khớp với bản tiếng Việt. Thuật ngữ được sắp xếp theo thứ tự bảng chữ cái tiếng Anh, như bản gốc.

| Thuật ngữ (tiếng Anh) | Tiếng Việt | Số trang (bản gốc) |
|---|---|---|
| acceptance criteria | tiêu chí chấp nhận | 14, 19, 21, 24, 25, 26, 34 |
| AI chatbot | chatbot AI | 11, 13, 21, 23, 43, 47 |
| biases | thiên lệch | 11, 33, 34, 35, 36, 45, 60 |
| chatbots | chatbot | 17, 45, 47 |
| context window | cửa sổ ngữ cảnh | 13, 15, 44, 50 |
| data privacy | quyền riêng tư dữ liệu | 11, 26, 33, 37, 38, 39, 40, 47, 49, 51, 61 |
| deep learning | học sâu | 13, 14, 58, 65 |
| embedding | embedding | 13, 44 |
| feature | đặc trưng | 13, 14 |
| few-shot prompting | prompt few-shot | 19, 20, 21, 22, 23, 24, 26, 28 |
| fine-tuning | tinh chỉnh | 42, 45, 46, 47, 54, 62 |
| foundation LLM | LLM nền tảng | 13, 65 |
| GenAI | GenAI | 1, 3, 8, 9, 10, 11, 12, 13, 14, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 45, 46, 47, 48, 49, 50, 51, 52, 57, 58, 59, 60, 61, 62, 63, 65, 66 |
| generative AI | AI tạo sinh | 8, 9, 11, 13, 19, 20, 31, 33, 34, 40, 47, 48, 54, 59, 63 |
| generative pre-trained transformer | GPT (transformer tạo sinh được huấn luyện trước) | 13, 14 |
| hallucination | ảo giác | 33 |
| large language model | mô hình ngôn ngữ lớn | 13 |
| LLM | LLM | 11, 13, 15, 17, 18, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 33, 34, 35, 36, 37, 38, 42, 43, 44, 45, 46, 47, 49, 50, 51, 53, 54, 58, 61, 62, 65, 66, 67 |
| LLMOps | LLMOps | 12, 42, 45, 47, 54, 62, 66 |
| LLMs | các LLM | 11, 12, 13, 14, 15, 16, 17, 18, 21, 23, 24, 26, 27, 29, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 58, 60, 65, 66 |
| machine learning | học máy | 13, 14, 58 |
| meta prompting | meta prompting | 19, 21, 22, 23, 24, 26, 29 |
| multimodal model | mô hình đa phương thức | 13 |
| natural language processing | xử lý ngôn ngữ tự nhiên | 19, 24, 50 |
| one-shot prompting | prompt one-shot | 19 |
| prompt | prompt (lệnh nhắc) | 11, 13, 15, 17, 19, 20, 21, 22, 23, 24, 25, 26, 27, 31, 32, 35, 36, 43, 44, 51, 52, 65, 66, 67 |
| prompt chaining | chuỗi prompt | 19, 21, 22, 23, 24, 25, 26, 36 |
| prompt engineering | kỹ thuật prompt | 11, 19, 20, 21, 23, 24, 51 |
| RAG | RAG | 44, 47, 66 |
| reasoning | suy luận | 11, 13, 14, 27, 33, 34, 35, 36, 40, 43, 45, 46, 50, 58, 60, 65, 66 |
| Retrieval-Augmented Generation | sinh tăng cường truy xuất | 11, 36, 42, 43, 44, 48, 62, 66 |
| security | bảo mật | 11, 33, 37, 38, 39, 40, 47, 49, 51, 61 |
| shadow AI | Shadow AI | 48 |
| SLMs | SLM (mô hình ngôn ngữ nhỏ) | 14, 46, 47, 48, 50, 51 |
| symbolic AI | AI biểu tượng | 13, 14, 58 |
| system prompt | system prompt | 19, 23 |
| System prompts | system prompt (số nhiều) | 23 |
| temperature | temperature | 33, 36 |
| test automation | tự động hóa kiểm thử | 8, 19, 21, 24, 27, 28, 29, 51 |
| test case | ca kiểm thử | 18, 19, 24, 26, 27, 29, 32, 34, 51 |
| test condition | điều kiện kiểm thử | 19, 24, 30 |
| test data | dữ liệu kiểm thử | 14, 17, 19, 20, 25, 26, 28, 29, 34, 43, 44, 51, 60 |
| test design | thiết kế kiểm thử | 18, 19, 24, 25, 26, 29, 44, 52, 59 |
| test infrastructure | hạ tầng kiểm thử | 37, 42, 43, 44, 45, 47, 49, 51, 62, 63 |
| test report | báo cáo kiểm thử | 19, 20, 28, 51 |
| tokenization | tách token | 11, 13, 14, 15, 16, 67 |
| tokens | token | 15, 44, 50, 65 |
| transformer | transformer | 13, 15, 16, 34, 65 |
| user prompt | user prompt | 19, 23 |
| user prompts | user prompt (số nhiều) | 14, 19, 23, 59 |
| vector database | cơ sở dữ liệu vector | 42 |
| Vision-language models | mô hình thị giác–ngôn ngữ | 16 |
| vulnerability | lỗ hổng | 33, 38 |
| zero-shot prompting | prompt zero-shot | 19 |

