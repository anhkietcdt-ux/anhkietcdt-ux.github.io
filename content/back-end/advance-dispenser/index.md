---
title: "Advance Dispenser – máy bơm keo chính xác: giọt nhỏ, đúng chỗ, đếm được từng unit"
date: 2026-12-20
tags: [back-end, dispenser, jetting, keo UV, hiệu chuẩn khối lượng, 6-DUV]
summary: Máy bơm keo chính xác trong line phụ Dispense & UV - cấu tạo đầu jet, camera, cảm biến độ cao và cân, chu trình tách giọt, keo đóng rắn bằng UV, recipe căn chỉnh và thông số jet, hiệu chuẩn khối lượng, phối hợp hai máy với UVA, bảo dưỡng van và các lỗi giọt keo hay gặp.
draft: false
---
Trong line phụ **6-DUV (Dispense & UV)**, carrier đi từ loader qua **hai máy dispenser** nối tiếp, mỗi máy bơm keo lên từng unit theo chương trình. Ngay sau đó máy [UVA](/back-end/uva/) đọc mã 2D từng unit và chiếu UV để keo đóng rắn. Hai máy dispenser này thường được gọi là **Advance Dispenser**: máy bơm keo chính xác, giọt nhỏ, có camera căn theo từng unit.

![Vị trí máy dispenser trong line 6-DUV](h0-vi-tri-line.svg)

Kiến thức chung về các kiểu van (thời gian–áp suất, vít tải, piston, jet), cách keo chảy và cách hiệu chuẩn lượng keo đã có ở bài [Máy bơm underfill](/back-end/underfill-dispenser/). Bài này tập trung vào những gì riêng của máy bơm keo chính xác: **bơm không tiếp xúc (jetting)**, keo đóng rắn bằng UV, cân hiệu chuẩn từng giọt, và phối hợp với máy sấy UV phía sau. Bài viết theo nguyên lý chung và tài liệu công khai, không theo một hãng máy cụ thể; vai trò hai máy trong line thật (mỗi máy một phần đường keo hay mỗi máy một loại keo) tùy cấu hình của từng nhà máy.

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

Van jet đẩy một lượng keo rất nhỏ qua vòi bằng một cú đóng nhanh của kim hoặc tappet. Giọt keo tự bay xuống bề mặt; vòi không chạm unit. Một số van dùng khí nén, một số dùng piezo. Theo các tài liệu sáng chế công khai, phần tử piezo phản ứng rất nhanh nhưng hành trình rất nhỏ: ví dụ trong một sáng chế, khối piezo 7 × 7 × 36 mm chỉ dịch chuyển khoảng 36 µm, chưa đủ để bắn keo. Vì vậy van piezo cần thêm cơ cấu khuếch đại hành trình.

Lợi ích của bơm không tiếp xúc:

- Không phải hạ, nâng trục Z cho mỗi điểm, nên nhanh hơn nhiều so với bơm bằng kim.
- Bơm được trên bề mặt không phẳng hoàn toàn, vì vòi không chạm bề mặt.
- Bơm sát linh kiện cao mà không va chạm.

Các tài liệu sáng chế về van jet liệt kê nhiều ứng dụng trong đóng gói bán dẫn: underfill, gia cố bi hàn, dam and fill, dán die, dán nắp, bơm keo tản nhiệt.

### 3.2 Keo đóng rắn bằng UV: vì sao ngay sau là UVA

Keo trong line này được đóng rắn bằng tia UV ở máy [UVA](/back-end/uva/) ngay phía sau. Keo UV có chất khơi mào quang: hấp thụ tia UV ở dải bước sóng nhất định rồi khởi động phản ứng đông cứng. Cường độ, thời gian chiếu và cách đo được giải thích ở bài UVA.

Nhiều loại keo dùng trong điện tử, kể cả keo đóng rắn bằng UV, còn được pha thêm chất huỳnh quang. Theo một chuyên gia về keo, loại phổ biến nhất là chất làm trắng quang học: không màu dưới ánh sáng thường, dưới đèn UV phát ánh sáng xanh dương. Nhờ vậy, khi cần soi keo bằng mắt hay bằng máy kiểm tra, keo hiện rõ trên nền. Cũng theo chuyên gia đó, chất làm trắng quang học hấp thụ cùng dải với các chất khơi mào quang thông dụng, nên trong keo UV chỉ pha được một lượng giới hạn để không cản trở đóng rắn.

Hệ quả cho người làm máy:

- Keo UV nhạy với ánh sáng môi trường: dùng ống keo chắn sáng, che đầu bơm, không để keo lâu dưới đèn phòng.
- Keo vừa bơm còn lỏng cho tới khi qua UVA. Carrier phải chờ lâu giữa dispenser và UVA (máy sau dừng, buffer đầy) thì keo có thể chảy lan; thời gian chờ nên ổn định.
- Đổi loại keo thì kiểm tra lại với nhà cung cấp keo xem bước sóng đèn của UVA còn phù hợp không.

### 3.3 Từ giọt tới khối lượng

Mỗi giọt có một khối lượng gần như cố định nếu nhiệt độ, áp suất cấp keo, hành trình kim và thời gian mở van không đổi. Lượng keo cho một unit được tính bằng **số giọt × khối lượng một giọt**. Khi keo đặc dần theo thời gian (do bắt đầu phản ứng hoặc do nhiệt độ), khối lượng giọt giảm. Nhiều máy có vòng điều khiển kín: định kỳ bắn vào cân, so khối lượng đo được với giá trị đặt, rồi tự chỉnh để giữ khối lượng giọt. Một sáng chế về hệ thống jet không tiếp xúc mô tả việc chỉnh nhiệt độ vòi hoặc hành trình piston; máy khác có thể chỉnh thời gian mở van hay áp suất cấp keo, tùy thiết kế.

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

Ví dụ một dòng van jet piezo được giới thiệu trên tạp chí Adhesives & Sealants Industry có các cỡ vòi 150, 200, 300 và 400 µm, làm việc với keo từ 50 tới 500.000 cP (chia thành các bản cho keo loãng, vừa và đặc). Cỡ vòi chọn theo cỡ giọt cần có và độ nhớt keo.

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
    - Hai máy trong line: ghi rõ máy nào làm phần nào, để khi phát hiện lỗi keo biết đúng máy cần chỉnh.
    - Khóa quyền sửa thông số jet; mỗi lần sửa phải hiệu chuẩn lại khối lượng và lưu kết quả.

## 5. Phối hợp với UVA và dữ liệu

![Mã 2D nối mỗi unit với máy và đầu bơm](h4-phan-hoi.svg)

UVA đứng ngay sau hai máy dispenser: đọc mã 2D từng unit rồi sấy UV. Nhờ mã 2D, dữ liệu của dispenser và của UVA gắn được vào cùng một unit, nên khi một lỗi keo được phát hiện ở công đoạn sau, có thể lần ngược unit đó do máy nào, đầu bơm nào bơm, sấy ở lane nào, vào lúc nào.

- **Lệch vị trí có xu hướng** (dần dần về một hướng): kiểm tra offset camera–vòi, căn chỉnh fiducial ở đúng máy.
- **Thiếu keo, keo nhỏ dần theo thời gian:** keo đặc dần hoặc vòi bắt đầu tắc; xem kết quả cân gần nhất.
- **Lỗi chỉ ở một máy:** nhờ dữ liệu theo mã 2D, khoanh được máy và đầu bơm thay vì chỉnh cả hai.
- **Keo chưa cứng:** trước khi chỉnh lượng keo, kiểm tra UVA (cường độ UV, thời gian chiếu) theo bài [UVA](/back-end/uva/).

## 6. Bảo dưỡng

| Việc | Chu kỳ gợi ý (tham khảo) | Lưu ý |
|---|---|---|
| Lau vòi, kiểm tra trạm làm sạch | Mỗi ca | Keo khô ở miệng vòi làm giọt lệch hướng |
| Xả keo khi bắt đầu, sau khi dừng lâu | Mỗi lần | Keo cũ ở vòi đặc hơn keo trong ống |
| Vệ sinh van khi thay keo hoặc khi giọt không ổn định | Theo nhu cầu | Dùng dung môi nhà cung cấp van khuyến nghị |
| Kiểm tra đế van, kim, vòi | Theo số chu kỳ bắn | Ví dụ đã công bố (cùng dòng van piezo ở mục 4.2): kiểm tra đế van sau mỗi 10 triệu chu kỳ; tuổi thọ phần tử piezo khoảng 100–350 triệu chu kỳ tùy tần số bắn và nhiệt độ |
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
| Keo chưa cứng sau UVA | Lớp keo quá dày; keo sai loại hoặc hết hạn; hoặc UVA chiếu thiếu | Đo khối lượng keo; đo cường độ UV ở UVA | Chỉnh lượng keo; xác nhận loại keo; xử lý UVA theo bài của nó |

## Tài liệu tham khảo

- Nature Index, [Jet Dispensing Technologies in Microelectronic Packaging](https://www.nature.com/nature-index/topics/l4/jet-dispensing-technologies-in-microelectronic-packaging)
- Google Patents, [US10646893B2 – Automatic piezo stroke adjustment (ứng dụng van jet trong đóng gói bán dẫn)](https://patents.google.com/patent/US10646893)
- Google Patents, [US11141755B2 – Piezoelectric jetting system and method with amplification mechanism](https://patents.google.com/patent/US11141755)
- EPO, [EP1958705 – Viscous material noncontact jetting system (cân giọt, điều khiển kích thước giọt bằng phản hồi)](https://data.epo.org/publication-server/rest/v1.2/patents/EP1958705NWA2/document.pdf)
- Adhesives & Sealants Industry, [Dispensing Precision](https://www.adhesivesmag.com/articles/87131-dispensing-precision)
- Adhesives & Sealants Industry, [What technologies are involved in making adhesives that fluoresce under UV light?](https://www.adhesivesmag.com/articles/95863-what-technologies-are-involved-in-making-adhesives-that-fluoresce-under-ultraviolet-uv-light)
- Intertronics, [Fluorescence in adhesives and coatings](https://intertronics.co.uk/2023/10/fluorescence-in-adhesives-and-coatings/)
- Hoenle, [Monitoring Precise Dispensing](https://www.hoenle.com/products-solutions/applications/fluorescence/precise-dispensing/)
