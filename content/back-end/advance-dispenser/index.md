---
title: "Advance Dispenser – máy bơm keo chính xác: giọt nhỏ, đúng chỗ, đếm được từng unit"
date: 2026-12-20
tags: [back-end, dispenser, jetting, keo UV, huỳnh quang, hiệu chuẩn khối lượng, 6-DUV]
summary: Máy bơm keo chính xác trong line phụ Dispense & UV - cấu tạo đầu jet, camera, cảm biến độ cao và cân, chu trình tách giọt, keo có chất huỳnh quang để soi UV, recipe căn chỉnh và thông số jet, hiệu chuẩn khối lượng, phối hợp hai máy với UVA, bảo dưỡng van và các lỗi giọt keo hay gặp.
draft: false
---
Trong line phụ **6-DUV (Dispense & UV)**, carrier đi từ loader qua **hai máy dispenser** nối tiếp, mỗi máy bơm keo lên từng unit theo chương trình. Ngay sau đó máy [UVA](/back-end/uva/) chụp dưới đèn UV, đọc mã 2D từng unit và kiểm tra keo. Hai máy dispenser này thường được gọi là **Advance Dispenser**: máy bơm keo chính xác, giọt nhỏ, có camera căn theo từng unit.

![Vị trí máy dispenser trong line 6-DUV](h0-vi-tri-line.svg)

Kiến thức chung về các kiểu van (thời gian–áp suất, vít tải, piston, jet), cách keo chảy và cách hiệu chuẩn lượng keo đã có ở bài [Máy bơm underfill](/back-end/underfill-dispenser/). Bài này tập trung vào những gì riêng của máy bơm keo chính xác: **bơm không tiếp xúc (jetting)**, keo có chất huỳnh quang để soi UV, cân hiệu chuẩn từng giọt, và phối hợp với máy soi phía sau. Bài viết theo nguyên lý chung và tài liệu công khai, không theo một hãng máy cụ thể; vai trò hai máy trong line thật (mỗi máy một phần đường keo hay mỗi máy một loại keo) tùy cấu hình của từng nhà máy.

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ bơm keo](h1-chu-ky.svg)

1. **Nhận carrier:** băng tải đưa carrier vào, stopper chặn, kẹp giữ.
2. **Căn chỉnh:** camera tìm fiducial của carrier và từng unit, tính vị trí thật của mỗi điểm bơm.
3. **Đo độ cao:** cảm biến laser đo bề mặt unit để giữ đúng khoảng cách từ vòi tới bề mặt.
4. **Bơm keo:** đầu bơm chạy theo đường trong recipe, bắn từng giọt hoặc rải thành đường.
5. **Kiểm tra định kỳ:** sau một số unit hoặc một khoảng thời gian, đầu bơm bắn vào cân để kiểm tra khối lượng, hoặc camera chụp lại kết quả.
6. **Chuyển đi:** carrier sang máy thứ hai hoặc sang UVA.

## 2. Cấu tạo

![Cấu tạo máy bơm keo chính xác](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Ống keo (syringe) và bộ gia nhiệt | Chứa keo, giữ keo ở nhiệt độ ổn định | Nhiệt độ thay đổi là độ nhớt thay đổi, giọt to nhỏ theo |
| Van jet | Bắn từng giọt keo không chạm unit | Đế van, kim, vòi mòn hoặc bám keo |
| Camera căn chỉnh | Tìm fiducial, tìm unit | Ánh sáng, lấy nét, hiệu chuẩn offset camera–vòi |
| Cảm biến độ cao (laser) | Đo bề mặt để giữ khoảng bay của giọt | Bề mặt bóng hoặc trong suốt làm đọc sai |
| Gantry X/Y/Z | Đưa đầu bơm theo đường | Tốc độ, gia tốc, độ rơ |
| Cân | Đo khối lượng giọt hoặc một số giọt | Cân phải đặt nơi không rung, không gió |
| Trạm làm sạch, xả keo | Lau vòi, xả keo cũ trước khi bơm | Đầy cốc xả, khăn lau hết |
| Băng tải, stopper, kẹp | Giữ carrier đúng vị trí | Carrier cong, kẹp không đều |

## 3. Nguyên lý

### 3.1 Bơm không tiếp xúc

![Chu trình tách giọt của van jet](h3-chu-trinh-jet.svg)

Van jet đẩy một lượng keo rất nhỏ qua vòi bằng một cú đóng nhanh của kim hoặc tappet. Giọt keo tự bay xuống bề mặt; vòi không chạm unit. Một số van dùng khí nén, một số dùng piezo. Theo các tài liệu sáng chế công khai, phần tử piezo phản ứng rất nhanh nhưng hành trình rất nhỏ, nên van piezo cần thêm cơ cấu khuếch đại hành trình.

Lợi ích của bơm không tiếp xúc:

- Không phải hạ, nâng trục Z cho mỗi điểm, nên nhanh hơn nhiều so với bơm bằng kim.
- Bơm được trên bề mặt không phẳng hoàn toàn, vì vòi không chạm bề mặt.
- Bơm sát linh kiện cao mà không va chạm.

Các tài liệu sáng chế về van jet liệt kê nhiều ứng dụng trong đóng gói bán dẫn: underfill, gia cố bi hàn, dam and fill, dán die, dán nắp, bơm keo tản nhiệt.

### 3.2 Keo có chất huỳnh quang: để UVA "nhìn thấy" keo

Nhiều loại keo dùng trong điện tử, kể cả keo đóng rắn bằng UV, được pha thêm chất huỳnh quang. Chất này hấp thụ tia UV-A (khoảng 365 nm) rồi phát ra ánh sáng nhìn thấy được. Theo một chuyên gia về keo, loại phổ biến nhất là chất làm trắng quang học: không màu dưới ánh sáng thường, dưới đèn UV phát ánh sáng xanh dương. Nhờ vậy, máy soi phía sau phân biệt rõ keo với nền và kiểm tra keo có đủ, đúng chỗ, đúng hình dạng không.

Hệ quả cho người làm máy:

- Đổi keo sang loại không có chất huỳnh quang, hoặc chất huỳnh quang khác màu, thì UVA phải dạy lại.
- Keo đóng rắn bằng UV nhạy với ánh sáng môi trường: dùng ống keo chắn sáng, che đầu bơm, không để keo lâu dưới đèn.

### 3.3 Từ giọt tới khối lượng

Mỗi giọt có một khối lượng gần như cố định nếu nhiệt độ, áp suất cấp keo, hành trình kim và thời gian mở van không đổi. Lượng keo cho một unit được tính bằng **số giọt × khối lượng một giọt**. Khi keo đặc dần theo thời gian (do bắt đầu phản ứng hoặc do nhiệt độ), khối lượng giọt giảm. Nhiều máy có vòng điều khiển kín: định kỳ bắn vào cân, rồi tự chỉnh áp suất, thời gian mở van hoặc hành trình để giữ khối lượng giọt, đúng như mô tả trong các tài liệu sáng chế về điều khiển kích thước giọt.

## 4. Recipe

### 4.1 Căn chỉnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Fiducial carrier | Hai điểm xa nhau | Fiducial bẩn, khắc mờ làm căn sai cả carrier |
| Căn từng unit | Bật khi unit có thể lệch trong carrier | Chậm hơn nhưng chính xác hơn |
| Offset camera – vòi | Hiệu chuẩn bằng cách bắn giọt rồi chụp lại | Làm lại sau khi thay van, thay vòi |
| Đo độ cao | Mỗi unit hoặc mỗi carrier | Bề mặt bóng có thể cần đổi điểm đo |

### 4.2 Thông số jet

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ keo, vòi | Theo khuyến nghị nhà cung cấp keo | Ổn định nhiệt quan trọng hơn con số tuyệt đối |
| Áp suất cấp keo | Mức thấp nhất cho giọt ổn định | Áp cao dễ sinh giọt vệ tinh |
| Thời gian mở, đóng van; hành trình kim | Theo thử nghiệm trên cân | Đổi một thông số là phải hiệu chuẩn lại khối lượng |
| Tần số bắn | Thấp lúc bắt đầu, tăng dần | Tần số cao quá thì keo không kịp nạp lại khoang |
| Khoảng bay (vòi tới bề mặt) | Đủ để giọt tách hẳn trước khi chạm | Xa quá thì giọt lệch, gần quá dễ dính vòi |

Ví dụ một dòng van jet piezo công khai có các cỡ vòi từ 150 µm tới 400 µm và làm việc với keo có độ nhớt rất rộng. Cỡ vòi chọn theo cỡ giọt cần có và độ nhớt keo.

### 4.3 Hình keo

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu: chấm hay đường | Theo yêu cầu sản phẩm | Đường keo bằng jet là chuỗi giọt chồng lên nhau |
| Khoảng cách giữa các giọt | Đủ để giọt liền thành đường | Thưa quá đường đứt; dày quá keo lan |
| Tốc độ đầu bơm khi rải đường | Khớp với tần số bắn | Tốc độ và tần số phải đi cùng nhau |
| Điểm bắt đầu, kết thúc | Tránh dồn keo ở đầu và cuối đường | Chỉnh trễ bắt đầu, dừng sớm |

### 4.4 Hiệu chuẩn khối lượng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Số giọt mỗi lần cân | Đủ nhiều để cân đọc chính xác | Một giọt quá nhẹ so với độ phân giải cân |
| Chu kỳ cân | Theo số unit hoặc thời gian | Rút ngắn khi keo gần hết thời gian sống |
| Dải cho phép, giới hạn tự chỉnh | Theo yêu cầu sản phẩm | Tự chỉnh chạm giới hạn mà vẫn lệch là có vấn đề thật (vòi tắc, keo hỏng) |

### 4.5 Vật liệu

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Bảo quản, rã đông | Theo datasheet keo | Bọt khí do rã đông vội là nguyên nhân thiếu chấm |
| Thời gian sống trên máy | Theo datasheet | Ghi giờ lắp ống keo |
| Che sáng (keo UV) | Ống chắn sáng, che đầu bơm | Keo đặc dần ở vòi nếu bị chiếu sáng |

!!! note "Quản lý recipe (gợi ý)"
    - Mỗi sản phẩm một chương trình, ghi kèm loại keo, cỡ vòi, nhiệt độ, khối lượng mục tiêu mỗi unit.
    - Hai máy trong line: ghi rõ máy nào làm phần nào, để khi UVA báo lỗi biết đúng máy cần chỉnh.
    - Khóa quyền sửa thông số jet; mỗi lần sửa phải hiệu chuẩn lại khối lượng và lưu kết quả.

## 5. Phối hợp với UVA và dữ liệu

![Vòng phản hồi từ UVA về hai máy dispenser](h4-phan-hoi.svg)

UVA đứng ngay sau hai máy dispenser, nên là "mắt" của chúng. Mỗi unit có mã 2D, nên có thể biết unit nào do máy nào, đầu bơm nào bơm, vào lúc nào.

- **Lệch vị trí có xu hướng** (dần dần về một hướng): kiểm tra offset camera–vòi, căn chỉnh fiducial ở đúng máy.
- **Thiếu keo, keo nhỏ dần theo thời gian:** keo đặc dần hoặc vòi bắt đầu tắc; xem kết quả cân gần nhất.
- **Lỗi chỉ ở một máy:** nhờ dữ liệu theo mã 2D, khoanh được máy và đầu bơm thay vì chỉnh cả hai.

## 6. Bảo dưỡng

| Việc | Chu kỳ gợi ý (tham khảo) | Lưu ý |
|---|---|---|
| Lau vòi, kiểm tra trạm làm sạch | Mỗi ca | Keo khô ở miệng vòi làm giọt lệch hướng |
| Xả keo khi bắt đầu, sau khi dừng lâu | Mỗi lần | Keo cũ ở vòi đặc hơn keo trong ống |
| Vệ sinh van khi thay keo hoặc khi giọt không ổn định | Theo nhu cầu | Dùng dung môi nhà cung cấp van khuyến nghị |
| Kiểm tra đế van, kim, vòi | Theo số chu kỳ bắn | Ví dụ một dòng van piezo công khai khuyên kiểm tra đế van sau mỗi 10 triệu chu kỳ; tuổi thọ phần tử piezo khoảng 100–350 triệu chu kỳ tùy tần số và nhiệt độ |
| Kiểm tra cân | Hằng ngày | Cân bằng quả chuẩn; tránh rung, gió |
| Hiệu chuẩn offset camera–vòi | Sau thay van, vòi, hoặc va chạm | Bắn giọt thử rồi chụp lại |
| Kiểm tra bộ gia nhiệt | Hằng tuần | Nhiệt độ thực khớp nhiệt độ cài |

## 7. Lỗi thường gặp

![Các lỗi giọt keo hay gặp](h5-loi.svg)

| Lỗi | Nguyên nhân hay gặp | Kiểm tra | Hướng xử lý |
|---|---|---|---|
| Giọt vệ tinh | Áp suất cao; khoảng bay xa; keo loãng do quá nhiệt | Chụp giọt thử | Giảm áp; chỉnh khoảng bay, nhiệt độ |
| Đuôi keo | Keo dai; đóng van chậm; vòi bẩn | Soi miệng vòi | Lau vòi; chỉnh thời gian đóng |
| Thiếu chấm | Vòi tắc; bọt khí trong keo; hết keo | Bắn thử vào cân | Xả keo, vệ sinh vòi; thay ống keo |
| Lệch vị trí | Offset camera–vòi; căn chỉnh sai; khoảng bay xa | Bắn giọt thử, đo lệch | Hiệu chuẩn offset; học lại fiducial |
| Giọt to nhỏ không đều | Nhiệt độ dao động; áp cấp keo dao động; keo đặc dần | Lịch sử cân | Ổn định nhiệt, áp; rút chu kỳ cân |
| Keo lan quá rộng | Quá nhiều giọt; bề mặt dễ thấm ướt | Đo khối lượng mỗi unit | Giảm số giọt hoặc khối lượng giọt; báo quy trình nếu bề mặt đổi |
| UVA báo thiếu keo nhưng keo có đủ | Keo mới không phát huỳnh quang như cũ | Soi dưới đèn UV cầm tay | Dạy lại UVA; xác nhận loại keo |

## Tài liệu tham khảo

- Nature Index, [Jet Dispensing Technologies in Microelectronic Packaging](https://www.nature.com/nature-index/topics/l4/jet-dispensing-technologies-in-microelectronic-packaging)
- USPTO, [Automatic piezo stroke adjustment (ứng dụng van jet trong đóng gói bán dẫn)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10646893)
- USPTO, [Piezoelectric jetting system and method with amplification mechanism](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11141755)
- EPO, [EP1958705 – điều khiển kích thước giọt bằng phản hồi](https://data.epo.org/publication-server/rest/v1.2/patents/EP1958705NWA2/document.pdf)
- Adhesives & Sealants Industry, [Dispensing Precision](https://www.adhesivesmag.com/articles/87131-dispensing-precision)
- Adhesives & Sealants Industry, [What technologies are involved in making adhesives that fluoresce under UV light?](https://www.adhesivesmag.com/articles/95863-what-technologies-are-involved-in-making-adhesives-that-fluoresce-under-ultraviolet-uv-light)
- Intertronics, [Fluorescence in adhesives and coatings](https://intertronics.co.uk/2023/10/fluorescence-in-adhesives-and-coatings/)
- Hoenle, [Monitoring Precise Dispensing](https://www.hoenle.com/products-solutions/applications/fluorescence/precise-dispensing/)
