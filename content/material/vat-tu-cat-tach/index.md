---
title: "Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2"
date: 2026-12-25
tags: [material, dicing, singulation, UV tape, ring frame, lưỡi cắt, CO2, DI water, back-end]
summary: Năm thứ vật tư quyết định chất lượng cạnh package ở công đoạn cắt tách. Bài giải thích cách đọc và chọn tape cắt tách (UV và không UV), quản lý ring frame tái sử dụng, chọn lưỡi theo chất kết dính, cỡ hạt và nồng độ kim cương, quản lý lưỡi theo mét cắt, giữ điện trở nước cắt bằng CO2, phụ gia nước cắt, và cách tách lỗi cắt do vật tư với lỗi do máy.
draft: false
order: 5
---
Ở công đoạn cắt tách, máy chỉ là một nửa câu chuyện. Nửa còn lại là vật tư: **tape** giữ package, **ring frame** giữ tape, **lưỡi cắt** ăn qua EMC và substrate, **nước cắt** làm mát và cuốn bụi, **CO2** giữ cho nước đó không gây tĩnh điện. Mỗi thứ có một "đồng hồ" riêng: tape tính bằng tháng trong kho và bằng ngày trên khung, lưỡi tính bằng mét đã cắt, nước tính bằng MΩ·cm. Khi một trong các đồng hồ này chạy sai, lỗi hiện ra ở cạnh package hoặc ở bước gắp, và rất dễ bị đổ cho máy.

Bài này nói về **vật tư**. Chu kỳ máy, recipe và cấu tạo xem ở [Package mount](/back-end/package-mount/), [Dicing](/back-end/dicing/) và [Dicing Utilities](/back-end/tien-ich/). Con số trong bài lấy từ datasheet, technical review và bài báo công khai, chỉ để minh họa. Khi chạy thật, luôn lấy theo datasheet của đúng mã vật tư và spec của nhà máy.

![Chuỗi vật tư cắt tách và đồng hồ của từng thứ](v0-chuoi-vat-tu.svg)

## 1. Tổng quan: vật tư nào, quản lý theo gì

| Vật tư | Dùng ở | Quản lý theo | Dấu hiệu sắp có vấn đề |
|---|---|---|---|
| Tape cắt tách | Package mount, dicing, UV, gắp | Hạn dùng của lô; thời gian chờ từ lúc dán tới lúc cắt và gắp | Package bay khi cắt; khó gắp sau UV; cặn keo dưới package |
| Ring frame | Package mount tới gắp | Sạch keo cũ, độ phẳng, đúng dạng khung của máy | Tape chùng, nhăn; kẹt cassette; lỗi căn chỉnh |
| Lưỡi cắt | Dicing | Mét đã cắt, số lần dressing, chiều cao lưỡi | Mẻ cạnh, bavia tăng dần; kích thước package trôi |
| Nước cắt (DI) | Dicing, rửa | Điện trở suất, nhiệt độ, độ sạch | Bụi bám sau rửa; cạnh cháy, kim loại quệt |
| CO2 | Bộ bơm CO2 | Áp bình, điện trở nước đạt giá trị đặt | Điện trở nước trôi lên |
| Đèn UV | Bộ chiếu UV | Liều thực tế (mJ/cm²), giờ đèn | Package dính, phải gắp mạnh |

## 2. Tape cắt tách

![Cấu tạo tape và độ bám trước, sau UV](v1-tape-uv.svg)

### 2.1 Cấu tạo

Tape cắt tách có ba lớp: **màng nền** (base film), **lớp keo dính** (thường là acrylic), và **liner** bảo vệ lớp keo, bóc ra khi dán. Màng nền hay gặp là PVC, polyolefin (PO), PET; một nghiên cứu về tape trong môi trường cắt plasma đã thử cả PO, PVC, PET, EVA và PEN, và gần như mọi mẫu đều dùng keo acrylic. Trong các thử nghiệm độ bền của nghiên cứu đó, tape màng PO chịu tốt nhất.

Ví dụ một datasheet tape cắt wafer thông thường: màng PVC dẻo dày 65 µm, keo acrylic 10 µm, tổng 75 µm, độ bám trên wafer silicon 1,2 N/20 mm, độ giãn dài 260%. Tape cho cắt **package** thường dày hơn: một bài công khai về cắt QFN ghi khoảng **0,1–0,2 mm** tùy ứng dụng. Độ dày tape đi thẳng vào recipe dicing, vì lưỡi chỉ được cắt vào tape một phần.

### 2.2 Tape UV và tape không UV

Tape UV có lớp keo chứa thành phần đóng rắn bằng tia UV. Trước UV, keo bám mạnh để giữ package khi lưỡi quay nhanh và nước phun áp lực. Sau khi chiếu UV từ mặt dưới, keo đóng rắn và gần như mất dính, package được gắp ra mà không bị kéo cong hay dính keo.

Mức thay đổi rất lớn. Hai ví dụ đã công bố:

| Tape | Trước UV | Sau UV | Nguồn |
|---|---|---|---|
| Tape A | 4,36 N/20 mm | 0,03 N/20 mm | Một trang sản phẩm tape UV (giá trị mẫu, không phải giá trị bảo đảm) |
| Tape B | 4.900 mN/25 mm | 80 mN/25 mm | Bảng tổng hợp các tape được thử trong một nghiên cứu về tape cắt (màng PO, keo nhạy UV) |

Tape không UV giữ một mức bám cố định. Nó đơn giản hơn (không cần bộ chiếu UV), nhưng phải chọn mức bám vừa đủ giữ package khi cắt mà vẫn gắp được. Với package nhỏ, diện tích dán ít, hai yêu cầu này kéo về hai phía ngược nhau; đó là lý do tape UV phổ biến ở cắt package nhỏ.

### 2.3 Chọn tape: những câu hỏi cần trả lời

- **Kích thước package.** Package càng nhỏ càng cần bám mạnh trước khi cắt. Package bay khi cắt thường là dấu hiệu bám chưa đủ cho kích thước đó.
- **Mặt dán xuống tape.** Mặt EMC phẳng dán dễ. Mặt có pad LGA hoặc bi hàn không phẳng: tape phải ôm được bề mặt đó, hỏi nhà cung cấp tape mã nào dành cho bề mặt này.
- **Độ dày tape** so với chiều sâu cắt: tape mỏng thì cửa sổ độ sâu hẹp.
- **Có cần giãn tape không.** Bước gắp có giãn tape (expand) để tách package thì độ giãn dài của màng nền là một dòng cần đọc trên datasheet.
- **Bộ chiếu UV của nhà máy** phát bước sóng nào, liều bao nhiêu: tape UV phải khớp với đèn.

Một số line không dùng tape mà giữ strip trên jig hút chân không riêng cho từng cỡ package. Theo bài về cắt QFN nói ở trên, cách này cần một jig cho mỗi kích thước, và tape vẫn là lựa chọn thực tế duy nhất cho package dễ xê dịch khi cắt.

### 2.4 Bảo quản và thời gian chờ

Tape không có chuỗi lạnh như [underfill](/material/underfill-epoxy/) hay [EMC](/material/emc/), nhưng vẫn có hai đồng hồ:

- **Hạn dùng trong kho.** Một datasheet ghi bảo quản 15–30 °C, độ ẩm 40–75% RH, trong bao bì gốc, tránh ánh nắng trực tiếp, bảo hành tối thiểu 6 tháng kể từ ngày giao. Trang hỏi đáp về bảo quản băng keo của cùng nhà sản xuất (viết cho băng keo hai mặt, không riêng tape cắt) cũng khuyên dùng trong 6 tháng sau khi nhận, cất trong hộp, nơi mát, tối, tránh nóng ẩm. Với tape UV, ánh sáng là chuyện thật: nghiên cứu về tape nói ở trên cho thấy ánh sáng phát ra từ plasma cũng làm keo UV đóng rắn dù không có đèn UV.
- **Thời gian chờ sau khi dán.** Cũng theo nghiên cứu đó, độ bám của tape tăng dần theo thời gian chờ sau khi dán, và phần lớn nhà sản xuất tape yêu cầu thời gian từ dán tới cắt, từ cắt tới gắp dưới 5 ngày. Khung đã dán nằm chờ lâu là khó gắp hơn, kể cả sau UV.

Gợi ý quản lý: ghi ngày dán lên khung hoặc vào dữ liệu lô, FIFO cho khung chờ cắt, và đặt giới hạn thời gian chờ theo datasheet của mã tape đang dùng.

### 2.5 Liều UV

Liều UV (mJ/cm²) bằng cường độ (mW/cm²) nhân thời gian chiếu (giây). Liều thiếu thì keo chưa nhả hết, package dính, phải tăng lực gắp. Một application note về đèn UV LED nêu thêm hai điều: đèn hồ quang phát cả hồng ngoại làm nóng phôi, và phần UV sóng ngắn tạo ozone, ozone kẹt giữa phôi và tape có thể chắn UV làm keo đóng rắn không hết. Đèn LED 365 nm tránh được cả hai.

Điều FSE cần nhớ: **cường độ đèn giảm theo giờ chạy**. Nếu recipe giữ thời gian chiếu cố định, liều thực tế giảm dần. Đo cường độ bằng máy đo UV (radiometer) theo lịch của nhà máy và chỉnh thời gian chiếu hoặc thay đèn theo kết quả đo, không theo cảm giác.

## 3. Ring frame

Ring frame là khung kim loại giữ tape căng phẳng từ lúc dán tới lúc gắp, thường bằng **thép không gỉ**. Một nhà cung cấp ghi khung thép không gỉ (có bản nhôm) dày 1,22 mm, khung cho wafer 200 mm có đường kính ngoài 296 mm và trong 250 mm, khung cho wafer 150 mm là 228 mm và 194 mm; hình dạng khung (vạt cạnh, rãnh định vị) theo thiết bị. Với wafer 300 mm, kích thước và cách đo khung được quy định trong tiêu chuẩn SEMI G74 (bản đầy đủ phải mua; bài chỉ nêu phạm vi).

Điều quan trọng ở hiện trường: **khung phải đúng dạng của máy**. Khung cùng cỡ wafer nhưng khác dạng vạt cạnh có thể vào cassette được nhưng không định vị đúng trên bàn.

Ring frame thường được tái sử dụng. Trước khi dùng lại, kiểm:

- **Keo tape cũ** đã sạch hết. Cặn keo làm tape mới bám không đều và làm bẩn bàn hút.
- **Độ phẳng.** Khung cong làm tape chùng, kẹt cassette, và làm strip lệch mặt phẳng khi cắt.
- **Bavia, vết lõm** ở mép trong và rãnh định vị.
- **Nhãn hoặc mã vạch** (nếu nhà máy dùng) còn đọc được.

Nhà máy nên có tiêu chí loại khung (cong quá mức cho phép, mép hỏng) và ghi rõ ai kiểm, kiểm bằng gì. Khung loại bỏ để riêng, không trả lại vào xe khung sạch.

## 4. Lưỡi cắt

### 4.1 Lưỡi được mô tả bằng những thông số nào

| Thông số | Ý nghĩa | Ảnh hưởng |
|---|---|---|
| Chất kết dính (bond) | Resin, kim loại thiêu kết, niken mạ điện | Kiểu mòn, khả năng tự lộ hạt mới, bavia |
| Cỡ hạt kim cương (grit) | Đường kính hạt, ghi bằng µm hoặc mesh | Hạt mịn: cạnh đẹp hơn; hạt thô: cắt nhanh, ít đóng cạnh |
| Nồng độ kim cương | Lượng hạt trong lớp cắt; theo một nhà sản xuất, nồng độ 100 tương đương 4,4 carat/cm³ | Ảnh hưởng tới độ mòn và mẻ |
| Độ cứng chất kết dính | Mềm hay cứng (thường ghi bằng chữ trong mã lưỡi) | Mềm: tự lộ hạt nhanh, mòn nhanh; cứng: bền nhưng dễ đóng cạnh |
| Bề dày | Quyết định kerf | Phải nhỏ hơn bề rộng đường cắt, còn dư cho sai lệch |
| Đường kính ngoài, lỗ trong | Khớp spindle và flange | Quyết định độ lộ lưỡi tối đa |
| Kiểu lắp | Có hub (lưỡi mạ trên đế nhôm) hoặc dạng vòng không hub, kẹp bằng flange | Hub giúp cầm và lắp lưỡi rất mỏng, hay gặp khi cắt wafer; lưỡi không hub kẹp bằng flange hay gặp ở lưỡi cắt package |

Mã lưỡi của mỗi nhà sản xuất gói các thông số này trong một chuỗi ký tự. Khi nhận lưỡi mới hoặc đổi nhà cung cấp, đối chiếu từng trường với spec của sản phẩm, không chỉ nhìn đường kính và bề dày.

### 4.2 Ba loại chất kết dính

![Hai kiểu mòn lưỡi và hệ quả](v2-luoi-mon.svg)

| Loại | Đặc điểm theo nguồn công khai | Hay gặp ở |
|---|---|---|
| Resin | Cắt được hầu hết vật liệu; mòn nhanh hơn niken và kim loại thiêu kết, mất biên dạng cạnh lưỡi sớm hơn; tự lộ hạt mới, không cần dressing dài | Phần lớn lưỡi cắt QFN và package EMC + substrate |
| Kim loại thiêu kết | Mòn ít hơn resin, giữ biên dạng cạnh lâu hơn nhiều; cần dressing lâu hơn resin; làm được lưỡi rất dày, mài phẳng (lapped) tới bề dày chính xác | Khi cần tuổi thọ dài; cắt package không tape |
| Niken mạ điện | Mòn rất ít; hạt chưa lộ khi mới, cần dressing dài; khi cắt tách package, mòn bán kính ít nên mòn cạnh bên | Cắt wafer silicon; một số trường hợp package |

Một hãng máy cắt nêu rõ vấn đề của lưỡi mạ điện khi cắt QFN: lưỡi mòn cạnh nhanh hơn mòn bán kính, mỏng dần theo thời gian, làm kích thước package ra ngoài spec. Hãng đó giới thiệu lưỡi resin loại mới mòn đều theo bán kính nên kích thước package giữ ổn định, nhưng lưỡi ngắn dần, nên máy phải đo chiều cao lưỡi và bù độ sâu cắt (xem [Dicing](/back-end/dicing/), mục 5).

### 4.3 Con số đã công bố cho lưỡi cắt QFN

Một bài trên Chip Scale Review về cắt QFN đưa bảng lưỡi tham khảo:

| Loại substrate | Chất kết dính | Bề dày lưỡi | Cỡ hạt |
|---|---|---|---|
| QFN thường, 0,8–1,2 mm | Resin | 0,20–0,51 mm | 45–88 µm |
| QFN thường, 0,8–1,2 mm | Kim loại thiêu kết (chỉ cắt không tape) | 0,20–0,51 mm | 40–53 µm |
| QFN mỏng, 0,4–0,6 mm | Resin | 0,20–0,30 mm | 45–53 µm |
| QFN mỏng, 0,4–0,6 mm | Kim loại thiêu kết | 0,20–0,30 mm | 35–45 µm |

Cũng theo bài đó, tuổi thọ lưỡi đã tăng từ khoảng 200–300 m chiều dài cắt (tốc độ tiến ban đầu khoảng 5 mm/s) lên khoảng 2.000 m ở tốc độ tới 100 mm/s. Một tài liệu khác của cùng hãng ghi tốc độ tiến phổ biến trong ngành là 20–70 mm/s, và lưỡi resin có thể mòn "vài chục micromet bán kính mỗi mét" substrate tùy thông số và vật liệu. Đây là số cho QFN khung đồng; strip flip chip trên substrate hữu cơ có nhiều lớp khác, phải lấy số theo khuyến nghị của nhà cung cấp lưỡi cho đúng vật liệu.

### 4.4 Chỉnh hướng nào khi gặp lỗi gì

Bảng xử lý sự cố công khai của một hãng lưỡi cho thấy các cần chỉnh đi theo hướng ngược nhau, nên mỗi thay đổi đều đánh đổi:

| Hiện tượng | Hướng chỉnh lưỡi | Đánh đổi |
|---|---|---|
| Mẻ cạnh mặt trên | Hạt mịn hơn, chất kết dính mềm hơn | Lưỡi mòn nhanh hơn |
| Lưỡi mòn quá nhanh | Hạt thô hơn, kết dính cứng hơn, nồng độ cao hơn | Dễ mẻ cạnh, dễ đóng cạnh |
| Lưỡi đóng cạnh (loading), cắt "cháy" | Dressing lại; hạt thô hơn, kết dính mềm hơn | Mòn nhanh hơn |
| Bavia trên kim loại mềm | Lưỡi lapped hoặc có rãnh, giảm tốc độ tiến, thêm phụ gia nước | Năng suất giảm |
| Vết cắt lệch, không vuông | Giảm độ lộ lưỡi so với bề dày, dùng lưỡi dày hơn | Kerf rộng hơn |
| Lưỡi vỡ | Giảm độ lộ lưỡi, kiểm flange, giữ độ sâu cắt vào tape đủ | Phải đổi recipe |

Vì vậy **đổi lưỡi là đổi quy trình**: chất lượng cạnh, kích thước, tuổi thọ và năng suất cùng thay đổi. Mọi lần đổi mã lưỡi hay nhà cung cấp lưỡi phải đi qua [quản lý thay đổi](/chat-luong/quan-ly-thay-doi/) và cắt đánh giá lại.

### 4.5 Quản lý lưỡi trên line

- **Đếm theo mét cắt.** Mỗi lưỡi đang lắp có bộ đếm chiều dài đã cắt; giới hạn thay lưỡi đặt theo mét (theo dữ liệu của chính line), không chỉ theo cảm quan.
- **Dressing khi lắp lưỡi mới.** Lưỡi mới cần lộ hạt kim cương trên tấm dressing trước khi cắt hàng. Một hãng máy có chức năng dressing xen kẽ trong lúc cắt, dùng tấm dressing đặt trên bàn phụ, để bù việc lưỡi đóng cạnh dần.
- **Đo chiều cao lưỡi sau khi lắp.** Có hai kiểu: tiếp xúc (lưỡi chạm bàn, nhận biết bằng dòng điện, không dùng được cho lưỡi không dẫn điện và có thể làm hỏng lưỡi) và không tiếp xúc (cảm biến truyền qua, lưỡi không chạm bàn, đo được trong lúc chạy).
- **Độ lộ lưỡi đủ nhưng không thừa.** Một phòng sạch đại học hướng dẫn cho cắt wafer: độ lộ phải lớn hơn chiều sâu cắt cộng 25 µm cắt vào tape, cộng thêm ít nhất 100 µm dự phòng. Lộ quá nhiều thì lưỡi rung, lệch và dễ vỡ.
- **Cắt mẫu kiểm** sau mỗi lần thay lưỡi: đo kerf, mẻ, bavia, kích thước package trước khi chạy hàng.
- **Ghi lô lưỡi và mét đã cắt** vào dữ liệu lô sản phẩm, để lỗi cạnh có thể truy về lưỡi.
- Lưỡi mới cất trong hộp, tránh va đập. Lưỡi đã rơi hoặc có vết mẻ nhìn thấy: không lắp.

!!! warning "Thay lưỡi an toàn"
    Chỉ mở nắp và thay lưỡi khi spindle đã dừng hẳn, theo quy trình của hãng máy. Lắp lưỡi đúng chiều, đúng flange, siết đúng cách để lưỡi không đảo. Lưỡi vỡ khi đang quay có thể văng mảnh.

## 5. Nước cắt, CO2 và phụ gia

![Điện trở nước cắt, tĩnh điện và độ mòn lưỡi](v3-dien-tro-co2.svg)

### 5.1 Vì sao không dùng thẳng nước DI

Nước DI có điện trở suất khoảng 18 MΩ·cm, gần như cách điện, nên điện tích sinh ra khi nước phun áp lực lên bề mặt cách điện không thoát đi được. Một technical review của một hãng máy cắt chỉ ra ba cơ chế tích điện: ma sát (khi rửa bằng nước DI và sấy bằng khí khô), phun nước, và tách phôi khỏi bàn. Phần lớn điện tích sinh ra ở **bàn quay rửa, sấy**. Trong thử nghiệm của họ, phôi tích điện khoảng 18 kV ở cấu hình tiêu chuẩn; có bộ CO2 và ion hóa thì đỉnh còn khoảng 6 kV; trong khi có trường hợp nhà sản xuất linh kiện yêu cầu giữ dưới vài trăm volt.

Hòa CO2 vào nước tạo ion, giảm điện trở để điện tích thoát đi. Một trang thông số bộ bơm CO2 ghi dải tiêu chuẩn 0,5–1,0 MΩ·cm, giữ trong ±10% giá trị đặt, và có bản điện trở thấp 0,2–0,6 MΩ·cm (giữ trong ±0,06 MΩ·cm).

### 5.2 Đánh đổi: tĩnh điện và mòn lưỡi

Thêm CO2 không miễn phí. Technical review của cùng hãng đo trên 13 wafer silicon dày 400 µm: ở 0,5 MΩ·cm lưỡi mòn 43 µm, không khác nhiều so với nước DI; ở 0,1 MΩ·cm lưỡi mòn 67 µm, khoảng 1,5 lần. Điện tích trên phôi giảm dần khi điện trở giảm. Vì vậy giá trị đặt là điểm cân bằng giữa ESD và tuổi thọ lưỡi, chọn theo spec của nhà máy, không phải "càng thấp càng tốt".

### 5.3 CO2: lượng dùng và an toàn

Lượng CO2 bộ bơm tiêu thụ khá nhỏ. Trang thông số nói trên ghi từ 1,20 g/giờ (6 L/phút nước, 1,0 MΩ·cm) tới 3,54 g/giờ (15 L/phút, 0,5 MΩ·cm) cho bản tiêu chuẩn, và tới 15,78 g/giờ (15 L/phút, 0,2 MΩ·cm) cho bản điện trở thấp. Nghĩa là muốn điện trở thấp hơn thì lượng CO2 tăng nhanh. Bộ bơm không kèm bình khí: nhà máy tự cấp bình hoặc nguồn tổng.

Ví dụ minh họa (giả định): một máy chạy liên tục ở mức 3,54 g/giờ dùng khoảng 85 g mỗi ngày. Con số này giúp ước lượng bình dùng được bao lâu theo dung lượng bình thật của nhà máy; nếu bình hết nhanh hơn nhiều so với ước lượng, nghi rò rỉ ở đường khí.

CO2 nặng hơn không khí, không màu, không mùi, có thể tích tụ ở chỗ thấp và kín. Cơ quan an toàn lao động Anh (HSE) ghi giới hạn tiếp xúc 5.000 ppm (trung bình 8 giờ) và 15.000 ppm (15 phút); triệu chứng khi nồng độ tăng là đau đầu, chóng mặt, lú lẫn, mất ý thức. Bình CO2 phải được cố định, đặt nơi thoáng, thay bình theo quy định của nhà máy.

### 5.4 Nhiệt độ và phụ gia nước cắt

- **Nhiệt độ.** Bộ bơm CO2 nói trên yêu cầu nước cấp 20–25 °C. Với QFN có chân mạ thiếc mờ, bài trên Chip Scale Review gợi ý làm lạnh nước tới khoảng 12 °C để giảm tải cho lưỡi; một tài liệu khác của cùng hãng dùng dung dịch phụ gia 5–10% làm lạnh tới 8 °C trong vòng lọc kín riêng thay cho nước.
- **Phụ gia.** Phụ gia nước cắt nhằm giảm bụi bám và chống ăn mòn pad. Một sáng chế mô tả nước DI không cuốn hết bụi silicon, còn tích điện, và gây ăn mòn nhôm ở pH trung tính; dung dịch trong sáng chế có chất hoạt động bề mặt và acid hữu cơ, pha loãng với nước DI tại máy khoảng 100:1 tới 1000:1. Một technical review khác thử một phụ gia ở nồng độ chỉ 0,03% và thấy giảm bụi bám, không thấy rỗ trên màng nhôm, không thấy bề mặt màng đồng bị nhám.

!!! note "Phụ gia là thay đổi quy trình"
    Thêm, bỏ hay đổi phụ gia nước cắt làm thay đổi chất lượng bề mặt, độ mòn lưỡi và có thể ảnh hưởng hệ tái chế nước và cảm biến điện trở. Chỉ làm khi khách đồng ý qua quy trình quản lý thay đổi, theo hướng dẫn của hãng máy và nhà cung cấp phụ gia.

Cách theo dõi bộ CO2 và hệ tái chế nước (cảm biến, lọc, chênh áp) xem ở [Dicing Utilities](/back-end/tien-ich/).

## 6. Lỗi trên line bắt nguồn từ vật tư

| Dấu hiệu | Nghi vật tư khi | Kiểm tra |
|---|---|---|
| Package bay khi cắt, rải rác | Tape bám chưa đủ cho cỡ package; tape quá hạn | Mã và lô tape; hạn dùng; thử khung dán bằng lô tape khác |
| Package bay ở cùng vị trí trên nhiều khung | Bọt khí khi dán, hoặc vị trí bàn hút | Xem cách dán ở [Package mount](/back-end/package-mount/) trước khi nghi tape |
| Khó gắp sau UV, tăng dần theo tuần | Cường độ đèn UV giảm | Đo cường độ đèn; so liều thực tế với datasheet tape |
| Khó gắp ở các khung chờ lâu | Thời gian chờ sau dán vượt giới hạn | Ngày dán trên khung; FIFO |
| Cặn keo dưới package | Liều UV quá thiếu; tape không hợp bề mặt | Liều UV; mã tape cho bề mặt có pad hoặc bi |
| Mẻ cạnh, bavia tăng dần rồi hết sau khi thay lưỡi | Lưỡi tới cuối tuổi thọ hoặc đóng cạnh | Mét đã cắt; lịch dressing; giới hạn thay lưỡi |
| Kích thước package to dần theo mét cắt | Lưỡi mòn cạnh, mỏng dần (thường với lưỡi niken mạ điện) | Đo kerf theo mét cắt; so với lưỡi resin |
| Mẻ cạnh ngay từ lưỡi mới | Lưỡi chưa dressing đủ; sai mã lưỡi | Mã lưỡi so với spec; quy trình dressing |
| Mẻ cạnh chỉ một bên kerf | Thường do vòi nước, lắp lưỡi, flange | Lắp lại lưỡi xoay 180°, kiểm vòi nước (bảng sự cố của một hãng lưỡi) |
| Bụi bám sau rửa, theo thời gian trong ngày | Nước tái chế kém; điện trở trôi lên khi CO2 sắp hết | Log điện trở nước, áp bình CO2, chênh áp lọc |
| Tape chùng, kẹt cassette | Ring frame cong hoặc sai dạng | Kiểm độ phẳng, dạng khung |

Nguyên tắc giống mọi vật tư: tách xem lỗi **đi theo lô vật tư, theo tuổi vật tư (mét cắt, ngày chờ, giờ đèn), hay theo vị trí trên máy**. Hai trường hợp đầu là vật tư; trường hợp cuối là máy (spindle, bàn hút, vòi nước, camera), xem [Dicing](/back-end/dicing/), mục 6.

## 7. Áp dụng cho FSE ở hiện trường

Khách báo mẻ cạnh, package bay hay khó gắp và hỏi "máy có vấn đề gì không". Trước khi chỉnh recipe, hỏi và xem:

1. **Lưỡi đang lắp đã cắt bao nhiêu mét?** Lỗi bắt đầu từ lúc nào so với lần thay lưỡi gần nhất?
2. **Mã lưỡi có đúng spec không?** Có đổi lô, đổi nhà cung cấp lưỡi gần đây không?
3. **Tape lô nào, dán ngày nào?** Khung lỗi có chờ lâu hơn khung tốt không?
4. **Lỗi ở vị trí cố định hay rải rác?** Cố định thường là máy hoặc cách dán; rải rác thường là vật tư hoặc điều kiện chung.
5. **Log điện trở nước và áp bình CO2** quanh thời điểm lỗi.
6. **Lần đo cường độ đèn UV gần nhất** và kết quả.

Khi lắp máy và buyoff:

- Xin khách **mã tape, mã lưỡi, spec điện trở nước** và datasheet của tape (hạn dùng, thời gian chờ, liều UV).
- Buyoff bằng lưỡi mới đã dressing, tape còn trong hạn, khung sạch và phẳng; ghi lô tape, lô lưỡi, mét đã cắt, điện trở nước vào báo cáo buyoff. Con số [Cpk](/chat-luong/cpk-buyoff-may/) đo bằng vật tư sai điều kiện thì không có ý nghĩa.
- Ghi lại tuổi thọ lưỡi thực tế đầu tiên trên sản phẩm của khách làm mốc đặt giới hạn thay lưỡi.

!!! warning "Không cứu vật tư bằng recipe"
    Giảm tốc độ tiến để che lưỡi đã quá tuổi, hay tăng lực gắp để bù tape không nhả, chỉ đẩy lỗi sang chỗ khác (năng suất giảm, package nứt, cặn keo). Vật tư quá tuổi thì thay. Thay đổi recipe phải qua quy trình [quản lý thay đổi](/chat-luong/quan-ly-thay-doi/) của khách.

## 8. Checklist nhanh

- Tape: đúng mã cho cỡ package và bề mặt dán; trong hạn; kho mát, tối, đúng độ ẩm; FIFO
- Khung đã dán: có ngày dán; thời gian chờ tới cắt và tới gắp trong giới hạn của datasheet
- Đèn UV: đo cường độ theo lịch; liều thực tế khớp datasheet tape
- Ring frame: sạch keo cũ, phẳng, không bavia, đúng dạng khung của máy
- Lưỡi: đúng mã (bond, grit, nồng độ, bề dày); dressing khi lắp mới; đo chiều cao lưỡi; cắt mẫu kiểm
- Lưỡi: bộ đếm mét cắt; giới hạn thay theo dữ liệu của line; lô lưỡi ghi vào dữ liệu lô
- Nước: điện trở trong dải đặt, có log; nhiệt độ ổn định; phụ gia (nếu có) đúng nồng độ đã duyệt
- CO2: bình cố định, nơi thoáng; theo dõi áp và mức tiêu thụ
- Lỗi cạnh: tách theo lô vật tư, tuổi vật tư, vị trí trên máy trước khi đụng recipe

!!! note "Đọc thêm"
    - [Dicing – cắt strip thành từng package](/back-end/dicing/)
    - [Wafer Dicing – cắt wafer thành die bằng lưỡi, laser và stealth dicing](/back-end/wafer-dicing/)
    - [Package mount – dán strip lên tape và ring frame](/back-end/package-mount/)
    - [Back Grinding – mài mỏng wafer, dán tape bảo vệ và giảm ứng suất](/back-end/back-grinding/)
    - [Dicing Utilities – bộ bơm CO2 và hệ tái chế nước](/back-end/tien-ich/)
    - [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/)
    - [Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai](/chat-luong/quan-ly-thay-doi/)

## Tài liệu tham khảo

- Chip Scale Review / ADT, [Singulation of QFN/MLP Packages](https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf) (độ dày tape, jig không tape, bảng lưỡi theo loại substrate, tuổi thọ lưỡi, nước làm lạnh 12 °C)
- ADT, [Package Singulation](https://www.adt-co.com/wp-content/uploads/2023/06/Package-Singulation-English-from-ICT-.pdf) (tốc độ tiến phổ biến, mòn lưỡi resin theo mét, dung dịch phụ gia làm lạnh)
- ADT, [Blade Part 1 (slides)](https://wiki.nanofab.ucsb.edu/w/images/f/f0/ADT-Blade-Part1.pdf) (đặc điểm lưỡi niken, resin, kim loại thiêu kết; dải cỡ hạt; dressing)
- ADT, [Troubleshooting (slides)](https://wiki.nanofab.ucsb.edu/w/images/6/6b/ADT-Troubleshooting.pdf) (hướng chỉnh lưỡi theo từng lỗi)
- DISCO, [Application processing examples – QFN](https://disco.co.jp/eg/solution/apexp/dicing/qfn.html) (lưỡi mạ điện mòn cạnh, lưỡi resin mòn đều)
- DISCO, [Application processing examples – Non-contact setup](https://disco.co.jp/eg/solution/apexp/dicing/setup.html) (đo chiều cao lưỡi tiếp xúc và không tiếp xúc)
- DISCO, [Application processing examples – Interval dressing](https://www.disco.co.jp/eg/solution/apexp/dicing/interval.html) (dressing xen kẽ, tấm dressing trên bàn phụ)
- DISCO, [CO2 Injector](https://disco.co.jp/eg/products/accessory/co2.html) (dải điện trở, lượng CO2 tiêu thụ, nhiệt độ nước cấp)
- DISCO, [Resistivity Control of Cutting Water with CO2 Injector and Hub Blade Wear (Technical Review)](https://www-hq.disco.co.jp/eg/solution/technical_review/doc/TR21-01_Resistivity%20Control%20of%20Cutting%20Water%20with%20CO2%20Injector%20and%20Hub%20Blade%20Wear_20210906.pdf)
- DISCO, [Wafer ESD in dicing saws and the effect of the countermeasure (Technical Review)](https://disco.co.jp/eg/solution/technical_review/doc/TR16-02_Wafer%20ESD%20in%20dicing%20saws%20and%20the%20effect%20of%20the%20countermeasure_20160610.pdf)
- DISCO, [StayClean: Anti-Particle and Anti-Corrosion Effects on Electrode Pads (Technical Review)](https://www-hq.disco.co.jp/eg/solution/technical_review/doc/TR23-02_StayClean%20Anti-Particle%20and%20Anti-Corrosion%20Effects%20on%20Electrode%20Pads_20230515.pdf)
- Asahi Diamond Industrial, [Blade information](https://www.cores.arizona.edu/sites/default/files/attachments-service/asahi_blade_information.pdf) (mã lưỡi, lưỡi có hub và dạng vòng)
- UKAM Industrial Superhard Tools, [Selecting dicing blades](https://www.ukam.com/selecting_dicing_blades.htm) (nồng độ 100 = 4,4 carat/cm³)
- University of Michigan LNF, [Dicing](https://lnf-wiki.eecs.umich.edu/wiki/Dicing) (bề dày lưỡi, độ lộ lưỡi)
- Nitto, [SWT 10+R datasheet](https://www.nitto.com/tw/zht/others/products/file/datasheet/NBE_SWT_10+R_EN.pdf) (cấu tạo tape, độ bám, điều kiện bảo quản)
- Nitto, [ELP WS-02T UV curable dicing tape](https://form.nitto.com/au/en/products/semicon/dicing023/index.jsp) (độ bám trước và sau UV)
- Nitto, [Handling precautions (FAQ)](https://form.nitto.com/us/en/faq/products/handling001.jsp) (bảo quản băng keo hai mặt, dùng trong 6 tháng)
- Fulton và cộng sự, Swansea University, [A Study of Integrated Circuit Dicing Tape When Used in a Plasma Dicing Environment](https://cronfa.swan.ac.uk/Record/cronfa53280/Download/53280__16918__7d7d6505cca14327ab7dc8ff43ba3092.pdf) (màng nền, keo acrylic, độ bám trước/sau UV, độ bám tăng theo thời gian chờ, giới hạn 5 ngày, ánh sáng plasma làm keo đóng rắn)
- Excelitas, [Semiconductor Wafer Adhesion Reduction (application note)](https://www.excelitas.com/sites/default/files/2020-05/OM_AppNote-Semiconductor%20Wafer%20Adhesion%20Reduction.pdf) (UV LED 365 nm, nhiệt và ozone của đèn hồ quang)
- Microworld, [Wafer film frame used for dicing (FF)](https://www.microworld.eu/wafer-film-frame-used-for-dicing-wafer-substrate-ff/) (vật liệu, bề dày và kích thước khung)
- SEMI, [SEMI G74 – Specification for Tape Frame for 300 mm Wafers (trang giới thiệu)](https://store-us.semi.org/products/g07400-semi-g74-specification-for-tape-frame-for-300-mm-wafers)
- USPTO, [Process for inhibiting corrosion and removing contaminant from a surface during wafer dicing (US 8580656)](https://patents.google.com/patent/US8580656)
- UK Health and Safety Executive, [General hazards of Carbon Dioxide](https://www.hse.gov.uk/coshh/basics/carbondioxide.htm)
