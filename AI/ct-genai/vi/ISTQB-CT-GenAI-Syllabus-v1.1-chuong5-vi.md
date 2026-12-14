> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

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
