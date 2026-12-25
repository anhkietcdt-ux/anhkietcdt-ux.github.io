---
title: "Epoxy Cure Oven – lò sấy đóng rắn underfill: đủ nhiệt, đủ thời gian, đều khắp magazine"
date: 2026-12-20
tags: [back-end, underfill, cure oven, epoxy, cure, profile nhiệt, void, cong vênh]
summary: Lò sấy đóng rắn underfill sau máy bơm keo - cấu tạo lò theo mẻ, đóng rắn là phản ứng hóa học cần đủ thời gian ở nhiệt độ, vì sao nhiệt trên strip trễ hơn nhiệt không khí, mức độ đóng rắn và Tg, void và thoát khí, recipe profile và nạp tải, đo đồng đều nhiệt, kiểm tra sau sấy, bảo dưỡng và lỗi thường gặp.
draft: false
---
Underfill sau khi bơm vẫn còn là chất lỏng. Nó chỉ thành lớp đỡ cứng, ôm chặt các bump và chia ứng suất giữa die và substrate sau khi được **sấy đóng rắn**. Việc đó diễn ra trong **Epoxy Cure Oven**: strip đi theo magazine từ unloader vào lò, sấy theo một profile nhiệt cố định, rồi mới sang [CSAM](/back-end/csam/) để soi void và tách lớp.

![Vị trí lò sấy trong line](h0-vi-tri-line.svg)

Cách bơm keo, kiểu van và đường bơm đã có ở bài [Máy bơm underfill](/back-end/underfill-dispenser/). Bài này tập trung vào phần sau đó: lò, profile và những gì xảy ra với keo trong lò. Bài viết theo nguyên lý chung của lò sấy theo mẻ dùng trong đóng gói bán dẫn và các datasheet underfill công khai, không theo một hãng lò cụ thể.

## 1. Lò làm gì trong một chu kỳ?

![Một mẻ sấy](h1-chu-ky.svg)

1. **Nạp magazine:** đúng số lượng, đúng vị trí kệ theo quy định, magazine đứng thẳng.
2. **Đóng cửa:** cửa khóa; lò có dùng N2 thì bắt đầu nạp khí để đuổi không khí.
3. **Tăng nhiệt:** theo tốc độ đã cài, không phải "bật max".
4. **Giữ nhiệt:** giữ ở nhiệt độ đóng rắn đủ thời gian quy định.
5. **Hạ nhiệt:** về mức an toàn để cầm magazine và để strip không bị sốc nhiệt.
6. **Lấy ra:** ghi số mẻ, giờ vào, giờ ra; chuyển sang công đoạn sau.

## 2. Cấu tạo

![Cấu tạo lò sấy theo mẻ](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Buồng lò, kệ | Chứa magazine | Kệ cong, khe đặt lệch làm magazine nghiêng |
| Điện trở gia nhiệt | Tạo nhiệt | Một thanh hỏng làm buồng có vùng lạnh; kiểm tra dòng từng nhóm |
| Quạt tuần hoàn, ống gió | Thổi khí nóng đều qua các tầng | Quạt yếu, cánh bám bẩn, khe thổi bị che làm nhiệt không đều |
| Cảm biến điều khiển | Đo nhiệt để bộ điều khiển giữ đúng nhiệt độ cài | Phải hiệu chuẩn định kỳ |
| Cảm biến quá nhiệt riêng | Cắt gia nhiệt khi vượt ngưỡng an toàn | Độc lập với cảm biến điều khiển; kiểm tra định kỳ |
| Cửa, gioăng, khóa | Giữ nhiệt và khí trong buồng | Gioăng chai làm rò nhiệt, rò N2 |
| Cổng N2, khí thải | Khí quyển trơ (nếu dùng), hút hơi thoát ra từ keo | Lưu lượng N2, ống thải bị đọng cặn |
| Bộ điều khiển | Lưu profile, ghi dữ liệu nhiệt theo mẻ | Phân quyền sửa profile; dữ liệu mẻ để truy vết |

**Các dòng lò khác nhau ở đâu:** lò theo mẻ (box oven) phổ biến nhất ở line nhỏ và vừa. Lò inline hoặc lò đứng nạp magazine tự động dùng khi sản lượng cao. Có lò dùng không khí, có lò dùng N2 để hạn chế oxy hóa bề mặt pad và substrate.

## 3. Nguyên lý

### 3.1 Đóng rắn là phản ứng hóa học: cần đủ thời gian ở nhiệt độ

Underfill là epoxy có chất độn. Khi nóng lên, các phân tử phản ứng với nhau thành mạng lưới, keo từ lỏng thành rắn. Phản ứng cần **cả nhiệt độ và thời gian**: nhiệt cao hơn thì nhanh hơn. Ví dụ một datasheet underfill flip chip công khai ghi sấy 30 phút ở 150 °C, hoặc 15 phút ở 165 °C. Một datasheet khác ghi 15 phút ở 165 °C, một datasheet nữa cho dải 7–20 phút ở 160–165 °C. Cách đọc các dòng khác của datasheet (Tg, work life, bảo quản): [Underfill epoxy](/material/underfill-epoxy/).

Con số trên datasheet là thời gian **vật liệu đã ở nhiệt độ đó**, không phải thời gian lò đã chạy. Có datasheet ghi rõ thời gian sấy tính từ lúc vật liệu đạt nhiệt độ mục tiêu, và phải tính thêm cho tốc độ tăng nhiệt của lò và cho chi tiết có khối nhiệt lớn.

### 3.2 Strip nóng chậm hơn không khí trong lò

![Nhiệt độ không khí và nhiệt độ trên strip](h3-profile.svg)

Không khí trong lò lên nhiệt nhanh, nhưng strip, magazine kim loại và cả chồng strip bên trong cần thời gian để nóng theo. Strip ở giữa magazine, ở tầng gần cửa hay xa quạt còn chậm hơn nữa. Vì vậy:

- Đo profile bằng **thermocouple gắn trên strip**, đặt ở những vị trí chậm nhất, không chỉ nhìn số trên bộ điều khiển.
- Thời gian giữ nhiệt phải tính từ lúc **strip chậm nhất** đạt nhiệt độ đóng rắn.
- Nạp nhiều magazine hơn bình thường làm strip nóng chậm hơn; profile đã đo với tải nhỏ có thể không còn đúng.

### 3.3 Mức độ đóng rắn và Tg

Đóng rắn chưa đủ thì keo mềm, nhiệt độ chuyển thủy tinh (Tg) thấp, keo không đỡ được bump khi chu kỳ nhiệt và dễ hút ẩm. Trong phòng thí nghiệm, mức độ đóng rắn thường được đo bằng **DSC** (nhiệt lượng quét vi sai): mẫu đã sấy mà còn tỏa nhiệt khi nung lại là còn phần chưa phản ứng. Một nghiên cứu công bố năm 2026 về underfill độn cao đã kết hợp DSC với mô hình động học để dự đoán mức chuyển hóa của keo theo profile lò, kể cả giai đoạn keo đã hóa thủy tinh (vitrification) và phản ứng chậm lại.

### 3.4 Void và thoát khí

Void trong underfill không chỉ sinh ra lúc bơm. Trong lò, ẩm trong substrate, dung môi hay chất bay hơi trong keo, và bọt khí bị kẹt đều có thể nở ra khi nóng. Tăng nhiệt quá nhanh làm keo đặc lại ở bề mặt trước khi khí kịp thoát. Tiêu chuẩn IPC J-STD-030A (underfill cấp bo mạch) có riêng các mục về lịch sấy, tốc độ gia nhiệt, hình thành void/thoát khí, xác nhận mức đóng rắn và lỗi đóng rắn chưa đủ (theo mục lục công khai).

### 3.5 Phản ứng tỏa nhiệt

Đóng rắn epoxy là phản ứng tỏa nhiệt. Với lượng keo lớn, nhiệt tỏa ra có thể làm nhiệt độ cục bộ vượt nhiệt độ lò. Một nghiên cứu năm 2004 đã tính nhiệt tỏa ra từ DSC, so với profile đo ở nhiệt độ sấy, và xét ảnh hưởng của nhiệt độ sấy, lượng keo; nhóm tác giả ghi nhận trường hợp bi hàn eutectic Pb-Sn bị chảy do nhiệt tỏa ra này. Với underfill của flip chip thường lượng keo nhỏ, nhưng cần nhớ khi đổi sang package lớn hoặc keo khác.

## 4. Recipe

### 4.1 Profile nhiệt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ đóng rắn | Theo datasheet của keo (ví dụ đã công bố: 150 °C hoặc 165 °C) | Lò phải giữ được trong dải sai lệch cho phép ở mọi vị trí |
| Thời gian giữ nhiệt | Thời gian datasheet + thời gian để strip chậm nhất đạt nhiệt | Đo bằng thermocouple trên strip để xác nhận |
| Tốc độ tăng nhiệt | Theo khuyến nghị của nhà cung cấp keo | Quá nhanh dễ sinh void, cong vênh |
| Hạ nhiệt | Về nhiệt độ an toàn trước khi mở cửa | Hạ quá nhanh làm strip cong do co ngót không đều |
| Dải cảnh báo | Lệch nhiệt độ, lệch thời gian so với cài đặt | Mẻ vượt dải phải được đánh giá, không cho qua tự động |

### 4.2 Nạp tải

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Số magazine mỗi mẻ | Bằng số đã dùng khi đo profile | Nạp nhiều hơn là profile không còn đúng |
| Vị trí trên kệ | Theo sơ đồ cố định | Chừa khe cho gió đi; không đặt sát vách, sát quạt |
| Hướng magazine | Đứng thẳng, strip nằm ngang | Magazine nghiêng làm keo còn lỏng chảy lệch |

### 4.3 Khí quyển

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| N2 (nếu dùng) | Lưu lượng và thời gian nạp trước khi tăng nhiệt theo quy định | Hết N2 giữa mẻ phải có cảnh báo |
| Khí thải | Mở theo thiết kế lò | Ống thải đọng cặn làm giảm lưu lượng |

### 4.4 Thời gian chờ

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Từ lúc bơm tới lúc vào lò | Trong thời gian sống của keo sau khi bơm (applied life) theo datasheet | Strip chờ quá lâu ở nhiệt độ phòng có thể hút ẩm, keo đổi tính chất |
| Từ lúc ra lò tới CSAM | Theo quy định của khách | Ghi giờ để truy vết |

!!! note "Quản lý recipe (gợi ý)"
    - Mỗi loại keo, mỗi loại sản phẩm một profile; ghi kèm số magazine và sơ đồ nạp đã dùng khi đo.
    - Khóa quyền sửa profile; mọi thay đổi phải đo lại profile có tải.
    - Lưu dữ liệu nhiệt độ theo từng mẻ, gắn với mã lot.
    - Khi đổi nhà cung cấp keo: đổi profile theo datasheet mới, đo lại, kiểm tra mức độ đóng rắn.

## 5. Đo profile và độ đồng đều nhiệt

![Ví dụ bản đồ nhiệt độ trong buồng có tải](h4-dong-deu.svg)

Một lò có thể giữ đúng nhiệt độ ở cảm biến điều khiển nhưng vẫn có góc lạnh, góc nóng. Cách kiểm tra:

1. Nạp lò **có tải** như sản xuất (magazine thật hoặc magazine giả cùng khối lượng).
2. Gắn thermocouple ở nhiều vị trí: trên, giữa, dưới; gần cửa, gần quạt; giữa magazine.
3. Chạy đúng profile sản xuất, ghi bằng bộ ghi nhiệt độ đã hiệu chuẩn.
4. So từng điểm với dải cho phép: thời gian ở nhiệt độ đóng rắn của **điểm chậm nhất** có đủ không, **điểm nóng nhất** có vượt không.
5. Lưu kết quả làm mốc; đo lại định kỳ và sau mọi lần sửa lò (thay quạt, thay điện trở, thay cảm biến).

## 6. Kiểm tra sau sấy

| Kiểm tra | Mục đích | Ghi chú |
|---|---|---|
| CSAM | Void, tách lớp trong underfill | Xem bài [CSAM](/back-end/csam/) |
| DSC trên mẫu | Mức độ đóng rắn | Thường làm ở phòng lab khi khởi động sản phẩm, đổi keo, hoặc có nghi vấn |
| Đo Tg | Keo đạt tính chất như datasheet | Tg thấp hơn nhiều so với datasheet là dấu hiệu đóng rắn chưa đủ |
| Đo cong vênh strip | Ứng suất do co ngót | Cong vênh lớn gây khó cho đúc khuôn, gắn bi |
| Soi fillet | Keo chảy lan, thiếu fillet | Soi kính hiển vi |

## 7. Bảo dưỡng

| Việc | Chu kỳ gợi ý (tham khảo) | Lưu ý |
|---|---|---|
| Kiểm tra quạt (tiếng, rung, dòng) | Hằng tuần | Quạt yếu là nguyên nhân hàng đầu của nhiệt không đều |
| Vệ sinh buồng, kệ, khe thổi | Hằng tháng | Cặn bay hơi từ keo bám dần |
| Kiểm tra gioăng cửa, khóa | Hằng tháng | Gioăng chai làm rò nhiệt |
| Kiểm tra ống thải, cổng N2 | Hằng tháng | Ống đọng cặn làm giảm lưu lượng |
| Hiệu chuẩn cảm biến điều khiển | Theo quy định đo lường nhà máy | Dùng thiết bị chuẩn đã hiệu chuẩn |
| Kiểm tra cảm biến cắt quá nhiệt | Định kỳ theo hướng dẫn hãng | Không nối tắt, không nâng ngưỡng |
| Đo đồng đều nhiệt có tải | Định kỳ và sau sửa chữa | Mục 5 |

!!! warning "An toàn"
    - Mở cửa khi lò còn nóng: đeo găng chịu nhiệt, đứng tránh luồng khí nóng thoát ra.
    - Không vô hiệu hóa cảm biến quá nhiệt hay khóa cửa để "chạy cho kịp".
    - Hơi thoát ra từ keo khi sấy có thể gây kích ứng; giữ hệ thống khí thải hoạt động.

## 8. Lỗi thường gặp

![Các lỗi hay gặp sau sấy](h5-loi.svg)

| Lỗi | Nguyên nhân hay gặp | Kiểm tra | Hướng xử lý |
|---|---|---|---|
| Keo chưa đóng rắn đủ (mềm, Tg thấp) | Thời gian giữ tính theo không khí; nạp quá tải; vùng lạnh | Đo profile có tải; DSC mẫu | Tăng thời gian giữ; giảm tải; sửa quạt, điện trở |
| Void trong underfill sau sấy | Strip ẩm; tăng nhiệt quá nhanh; bọt khí từ lúc bơm | CSAM; kiểm tra thời gian chờ, độ ẩm | Sấy khô strip trước nếu quy trình cho phép; giảm tốc độ tăng nhiệt; xem lại bơm |
| Strip cong | Nhiệt không đều; hạ nhiệt quá nhanh | Đo cong vênh theo vị trí trong lò | Sửa đồng đều nhiệt; hạ nhiệt chậm hơn |
| Keo chảy lan, fillet lệch | Magazine nghiêng; keo loãng ra lúc mới nóng | Xem vị trí magazine của strip lỗi | Sửa kệ; đặt magazine đứng thẳng |
| Keo đổi màu, sẫm | Quá nhiệt; điểm nóng | Đo profile, tìm điểm nóng | Sửa vùng nóng; kiểm tra cảm biến |
| Lò báo lệch nhiệt, không lên nhiệt | Điện trở hỏng; quạt; cảm biến; rơ le | Dòng từng nhóm điện trở; quạt | Thay linh kiện; hiệu chuẩn lại |
| Lò cắt quá nhiệt | Bộ điều khiển trôi; quạt dừng | Không reset ngay; tìm nguyên nhân | Sửa nguyên nhân rồi mới chạy lại |

## Tài liệu tham khảo

- Parker LORD, [CoolTherm ME-525 Technical Datasheet (cure schedule)](https://www.parker.com/content/dam/Parker-com/Literature/Assembly---Protection-Solutions-Division/Technical-Datasheets-(TDS)/Datasheet---CoolThermME-525_DS3737.pdf)
- Parker LORD, [Thermoset ME-588 Technical Datasheet (time-at-temperature)](https://www.parker.com/content/dam/Parker-com/Literature/Assembly---Protection-Solutions-Division/Technical-Datasheets-(TDS)/Datasheet---ThermosetME-588(EnglishUS)_DS4124.pdf)
- Henkel, [LOCTITE ECCOBOND FP4526](https://www.henkel-adhesives.com/th/en/product/underfills/loctite_eccobondfp4526.html)
- IPC, [J-STD-030A Selection and Application of Board Level Underfill Materials (preview)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+J-STD-030A-2014.pdf)
- NIST (Journal of Polymer Science, 2026), [Predicting Cure Evolution and Thermal Endurance of a Highly Filled Epoxy Underfill for Advanced Packaging](https://www.nist.gov/publications/predicting-cure-evolution-and-thermal-endurance-highly-filled-epoxy-underfill-advanced)
- ECTC 1996 (Carbin, Shi), [Advances in flip-chip underfill flow and cure rates](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........94645d37c1fe6ea33d362347a5bf6c97)
- IEEE Trans. Components and Packaging Technologies 27 (2004), Kwon, Jang, Paik (KAIST), [Exothermic reaction induced eutectic Pb-Sn solder ball melting in the underfill curing process](https://dspace.kaist.ac.kr/handle/10203/1240?mode=full)
