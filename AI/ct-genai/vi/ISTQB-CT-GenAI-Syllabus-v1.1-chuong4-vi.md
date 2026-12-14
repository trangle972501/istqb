> *Bản dịch không chính thức, phục vụ học tập. Nội dung gốc © ISTQB®. Khi có khác biệt, lấy bản gốc tiếng Anh làm chuẩn.*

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
