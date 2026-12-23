---
title: "Quy trình xử lý sự cố cho FSE: từ lúc nhận cuộc gọi đến lúc đóng ticket"
date: 2026-12-17
tags: [troubleshooting, FSE, Is/Is-Not, LOTO, root cause, service report]
summary: Khung 7 bước dùng chung cho mọi máy trên line back-end - an toàn, thu thập thông tin, khoanh vùng Is/Is-Not, tách lỗi máy / vật liệu / recipe / người, thử từng biến, xác nhận bằng dữ liệu, khóa lại và ghi chép.
draft: false
---
Mỗi bài "xử lý lỗi" theo máy trên site này (ví dụ [Xử lý lỗi máy in kem](/ghi-chep/xu-ly-loi-printer/)) trả lời câu hỏi *lỗi này của máy này do đâu*. Bài này đứng phía trên: **cách suy nghĩ khi gặp một sự cố bất kỳ**, kể cả với máy mình chưa từng thấy. Các bài theo máy sẽ link về đây cho phần chung. Phần kỹ thuật dùng chung cho mọi máy (lớp cơ khí, I/O, PLC, PC, truyền thông) nằm ở bài [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).

Khi đến site, khách cần line chạy lại càng sớm càng tốt. Chính áp lực đó khiến người ta hay đoán, đổi vài thứ cùng lúc, thấy chạy được là về. Lỗi thường quay lại sau vài ngày, và lúc đó không ai biết lần trước thực sự đã sửa cái gì. Khung dưới đây giúp tránh vòng lặp này mà không làm chậm hơn bao nhiêu.

![Khung 7 bước](t0-khung-7-buoc.svg)

## 0. An toàn trước, kể cả khi đang gấp

Phần lớn máy trên line back-end có nhiều nguồn năng lượng cùng lúc: điện, khí nén, chân không, trục nâng hạ có thể rơi, lò đang nóng, hóa chất, nguồn laser hoặc UV. Trước khi thò tay vào bất cứ đâu, cô lập hết các nguồn có liên quan.

![Các nguồn năng lượng cần cô lập](t1-nang-luong.svg)

Theo chuẩn kiểm soát năng lượng nguy hiểm của OSHA (29 CFR 1910.147), trình tự cơ bản là: chuẩn bị, tắt máy, cô lập từng nguồn, gắn khóa hoặc thẻ, xử lý năng lượng còn tích trữ, rồi **kiểm tra lại là máy thật sự không khởi động được** trước khi làm. OSHA cũng nói rõ nút nhấn, công tắc chọn chế độ và các thiết bị trong mạch điều khiển không được tính là thiết bị cô lập năng lượng. Nói cách khác: bấm Stop hay đập EMG rồi chui vào máy là không an toàn.

| Nguồn | Cô lập thế nào | Hay bị quên |
|---|---|---|
| Điện | Cắt CB/ELCB của máy, khóa và treo thẻ | Tụ trong driver, nguồn UPS của PC |
| Khí nén, chân không | Đóng van tổng, xả áp trong ống | Xy lanh vẫn còn khí, bật ra khi tháo ống |
| Cơ năng | Hạ trục Z về đáy hoặc chèn chặn | Trục có phanh: mất điện thì phanh giữ, nhả phanh bằng tay thì rơi |
| Nhiệt | Tắt heater, chờ nguội, đo nhiệt | Lò reflow, lò cure nguội rất chậm |
| Hóa chất, nước | Đóng van, xả, mang PPE | Đường ống vẫn đầy dung dịch |
| Laser, UV, X-ray | Khóa nguồn phát, giữ nguyên che chắn và khóa liên động | Không bao giờ bypass interlock để "xem cho rõ" |

!!! warning "Quy định của nhà máy khách đứng trên hết"
    Mỗi nhà máy có quy trình LOTO, giấy phép làm việc và quy định PPE riêng. Hỏi và làm theo quy định đó trước khi bắt đầu. Phần trên chỉ là khung chung.

## 1. Thu thập thông tin (đừng bỏ qua 10 phút này)

Trước khi mở máy, hỏi người vận hành và kỹ sư line, đồng thời tự xem log. Chép lại ngay, đừng nhớ trong đầu.

| Câu hỏi | Vì sao cần |
|---|---|
| Alarm hay triệu chứng chính xác là gì? Chụp màn hình, chụp ảnh lỗi trên sản phẩm. | "Máy bị kẹt" có thể là năm lỗi khác nhau |
| Bắt đầu từ khi nào? Lần cuối chạy tốt là khi nào? | Giới hạn khoảng thời gian để tìm thay đổi |
| Tần suất: liên tục, từng đợt, hay một lần? | Lỗi liên tục dễ tìm; lỗi chập chờn cần thu thập dữ liệu lâu hơn |
| Model, lot, recipe nào đang chạy? | Lỗi theo model thường là recipe hoặc vật liệu |
| **Gần đây có gì thay đổi?** PM, thay linh kiện, sửa recipe, lot vật liệu mới, đổi ca, di chuyển máy, mất điện | Đây thường là câu hỏi có giá trị nhất |
| Ai đã làm gì để xử lý trước khi mình đến? | Người trước có thể đã đổi thông số hoặc gây thêm lỗi |
| Máy cùng loại khác có bị không? | Phân biệt lỗi riêng một máy với lỗi chung |

## 2. Khoanh vùng bằng Is / Is-Not

Công cụ này đến từ phương pháp phân tích vấn đề của Kepner-Tregoe. Ý tưởng: mô tả vấn đề theo bốn chiều (cái gì, ở đâu, khi nào, bao nhiêu), mỗi chiều ghi cả chỗ **có** lỗi và chỗ **lẽ ra cũng có thể lỗi nhưng lại không**. Sau đó tìm điểm khác biệt giữa hai cột, và thay đổi nào xảy ra quanh thời điểm lỗi bắt đầu. Nguyên nhân thật phải giải thích được cả cột có lỗi lẫn cột không có lỗi.

![Ví dụ bảng Is / Is-Not](t2-is-is-not.svg)

Phần dễ làm sơ sài nhất là cột "không là". Đây cũng là cột loại được nhiều giả thuyết nhất. Ví dụ trong hình (minh họa): lỗi chỉ xảy ra ở chỗ giao giữa hai máy, chỉ với một model, chỉ từ đêm qua. Từ đó có thể gạt bỏ cơ cấu bên trong máy, và tập trung vào chiều cao và độ rộng của hai máy, độ cong của strip model đó, và những gì đã thay đổi trong đêm.

| Chiều | Là | Không là (so sánh với) |
|---|---|---|
| Cái gì | Lỗi gì, trên sản phẩm nào, alarm nào | Lỗi tương tự nhưng không xảy ra; sản phẩm khác cùng chạy |
| Ở đâu | Máy nào, lane nào, vị trí nào trên strip, unit nào | Máy, lane, vị trí khác |
| Khi nào | Lần đầu, theo ca, theo giờ, sau thao tác gì | Những lúc không bị |
| Bao nhiêu | Tỷ lệ, xu hướng tăng hay ổn định | Mức bình thường trước đây |

## 3. Tách bốn nguồn: máy, vật liệu, recipe, người

![Tách nguồn lỗi](t3-tach-nguon.svg)

Ở line back-end, mỗi lỗi gần như luôn rơi vào một trong bốn nhóm. Một vài phép thử nhanh giúp tách chúng ra:

| Nghi ngờ | Phép thử nhanh | Đọc kết quả |
|---|---|---|
| Máy | Chạy mẫu chuẩn (golden sample) hoặc mẫu kiểm tra của máy; đổi sang lane hoặc máy cùng loại | Máy khác chạy tốt với cùng vật liệu → lỗi ở máy |
| Vật liệu | Đổi lot strip, kem, keo, bi hàn; so với lot cũ đã chạy tốt | Đổi lot hết lỗi → vật liệu; báo cho quality |
| Recipe | So recipe đang chạy với bản đã duyệt; xem ai sửa, sửa gì, khi nào | Có thay đổi không được duyệt → khôi phục và xác nhận lại |
| Người, thao tác | Hỏi ca khác; quan sát thao tác thay vật tư, nạp magazine, chọn model | Chỉ một ca bị → thao tác hoặc đào tạo |

Nếu là lỗi vật liệu hoặc thao tác, FSE vẫn cần ghi lại bằng chứng rõ ràng. Kết luận "không phải lỗi máy" mà không có dữ liệu sẽ bị hỏi lại.

## 4. Thử giả thuyết: nhanh trước, một biến mỗi lần

Khi đã có vài giả thuyết, sắp xếp phép thử theo **chi phí và thời gian**, từ rẻ đến đắt, trừ khi một giả thuyết đắt nhưng có xác suất cao hơn hẳn.

![Thứ tự kiểm tra](t4-thu-tu-kiem-tra.svg)

Quy tắc thứ hai: **mỗi lần chỉ đổi một thứ**, ghi lại, xem kết quả, rồi mới đổi tiếp. Nếu thay đổi không có tác dụng thì **trả lại như cũ** trước khi thử cái tiếp theo.

![Một biến mỗi lần](t5-mot-bien.svg)

!!! warning "Sai lầm hay gặp"
    - Đổi ba thông số cùng lúc, thấy hết lỗi nhưng không biết cái nào có tác dụng.
    - Giữ lại các thay đổi không có tác dụng. Recipe "trôi" dần khỏi bản đã duyệt và vài tháng sau không ai giải thích được.
    - Reset alarm liên tục cho máy chạy. Alarm lặp lại là máy đang báo một nguyên nhân chưa được xử lý.
    - Thay linh kiện đắt tiền trước khi lau cảm biến và kiểm khí nén.

## 5. Xác nhận bằng dữ liệu

![Xác nhận trước và sau](t6-xac-nhan.svg)

"Chạy thử được rồi" chưa phải là bằng chứng. Xác nhận nghĩa là:

- **Cùng chỉ số** đã dùng để mô tả lỗi lúc đầu: tỷ lệ lỗi AOI, dữ liệu SPI, ảnh CSAM, số lần kẹt mỗi ca.
- **Cùng điều kiện:** cùng model, cùng vật liệu, cùng lane.
- **Đủ dài:** với lỗi xảy ra 1/50 strip, chạy 20 strip không lỗi chưa nói lên được gì. Theo dõi tới khi số mẫu đủ lớn so với tần suất lỗi ban đầu, và theo dõi lot đầu tiên sau khi sửa.
- **Bật lại lỗi** (khi an toàn và khách đồng ý): trả nguyên nhân nghi ngờ về như cũ, nếu lỗi quay lại thì nguyên nhân đã được chứng minh. Bước này đặc biệt có giá trị với lỗi chập chờn.

## 6. Khóa lại và ghi chép

Sửa xong một lần chưa phải là xong. Phân biệt hai loại hành động:

| Loại | Ví dụ | Mục đích |
|---|---|---|
| Hành động tạm thời | Lau cảm biến, chỉnh lại độ rộng, cách ly lot nghi ngờ | Cho line chạy lại an toàn |
| Hành động triệt để | Thay đai đã giãn, thêm mục kiểm vào PM, khóa quyền sửa recipe, cập nhật SOP | Lỗi không quay lại |

Để tìm hành động triệt để, hỏi "tại sao" thêm vài lần từ nguyên nhân trực tiếp. Ví dụ minh họa: strip kẹt → ray băng tải xiên → đai đồng bộ hai vít me trượt răng → đai chùng → PM không có mục kiểm đai này. Hành động triệt để là thêm mục kiểm đai vào PM, không chỉ chỉnh lại ray.

Cuối cùng là service report. Tối thiểu cần có:

- Triệu chứng, kèm số liệu và ảnh.
- Bảng Is / Is-Not tóm tắt.
- Các giả thuyết đã thử và kết quả từng cái, kể cả những cái không đúng.
- Nguyên nhân gốc và bằng chứng.
- Hành động tạm thời và hành động triệt để, kèm người phụ trách và thời hạn.
- Dữ liệu trước và sau khi sửa.
- Linh kiện đã thay, thông số đã đổi (giá trị cũ và mới).

## 7. Checklist bỏ túi

1. Đã làm LOTO theo quy định nhà máy và **thử lại** là máy không khởi động được chưa?
2. Đã chụp alarm, ảnh lỗi, ghi model, lot, recipe, thời điểm bắt đầu chưa?
3. Đã hỏi "gần đây thay đổi gì" với cả vận hành, kỹ thuật line và quality chưa?
4. Bảng Is / Is-Not đã có cột "không là" cụ thể chưa?
5. Đã tách thử máy, vật liệu, recipe, người bằng ít nhất một phép thử chưa?
6. Mỗi lần chỉ đổi một thứ, có ghi lại, có trả lại cái vô ích không?
7. Xác nhận bằng đúng chỉ số ban đầu, đủ số mẫu chưa?
8. Có hành động triệt để (PM, SOP, quyền sửa recipe) chứ không chỉ hành động tạm thời?
9. Service report có đủ dữ liệu trước và sau chưa?

!!! note "Đọc thêm"
    - [Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai](/chat-luong/quan-ly-thay-doi/)

## Tài liệu tham khảo

- OSHA, [29 CFR 1910.147 – The control of hazardous energy (lockout/tagout)](https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147)
- OSHA, [Lockout/Tagout eTool – Application of Energy Control](https://www.osha.gov/etools/lockout-tagout/tutorial/application-energy-control)
- OSHA, [Typical Minimal Lockout Procedure (Appendix A to 1910.147)](https://www.osha.gov/index%2Ephp/laws-regs/regulations/standardnumber/1910/1910.147AppA)
- Umbrex, [Kepner-Tregoe Problem Analysis](https://umbrex.com/resources/frameworks/problem-solving-frameworks/kepner-tregoe-problem-analysis/)
- AHRQ, [Kepner-Tregoe Matrix (Is-Is Not Matrix)](https://digital.ahrq.gov/health-it-tools-and-resources/evaluation-resources/workflow-assessment-health-it-toolkit/all-workflow-tools/kepner-tregoe-matrix)
- Rework, [Kepner-Tregoe Method: Rational Problem Solving and Decision Analysis](https://resources.rework.com/libraries/process-management/kepner-tregoe-method)
