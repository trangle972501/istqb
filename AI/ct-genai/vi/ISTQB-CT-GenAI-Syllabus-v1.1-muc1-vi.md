> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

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
