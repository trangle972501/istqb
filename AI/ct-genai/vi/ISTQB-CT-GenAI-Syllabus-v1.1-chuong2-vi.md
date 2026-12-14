> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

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
