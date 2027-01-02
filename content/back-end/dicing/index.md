---
title: "Dicing – cắt strip thành từng package: lưỡi cắt, nước và từng micromet"
date: 2026-12-17
tags: [back-end, dicing, singulation, lưỡi cắt, CO2, DI water]
summary: Máy cắt tách (dicing saw) trên line back-end - chu kỳ, cấu tạo spindle và lưỡi cắt, cắt qua EMC và substrate, nước DI có CO2 chống tĩnh điện, recipe, mòn lưỡi, lỗi cạnh và bảo dưỡng.
draft: false
---
Dicing (hay singulation) là bước tách strip thành từng package. Lưỡi cắt kim cương mỏng quay rất nhanh, chạy dọc các đường cắt giữa các unit, cắt xuyên qua EMC và substrate, rồi cắt vào tape bên dưới một chút. Sau khi cắt xong hai hướng, các package nằm rời nhưng vẫn dính trên tape và ring frame từ bước [package mount](/back-end/package-mount/).

![Vị trí dicing trong line](h0-vi-tri-line.svg)

Cạnh package sau khi cắt là cạnh khách hàng nhìn thấy và đo. Mẻ cạnh, ba via kim loại, kích thước lệch vài chục micromet đều có thể làm hỏng lô hàng. Bài được viết từ nguồn công khai và nguyên lý chung của máy cắt bằng lưỡi; con số chỉ để định hướng.

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ cắt](h1-chu-ky.svg)

1. **Nạp khung** từ cassette lên bàn hút (chuck table).
2. **Căn chỉnh:** camera tìm dấu căn hoặc đường cắt, máy tính góc xoay và vị trí từng đường.
3. **Cắt kênh 1:** lưỡi cắt lần lượt từng đường theo một hướng. Bàn mang strip chạy qua dưới lưỡi.
4. **Xoay bàn 90°.**
5. **Cắt kênh 2:** cắt hết các đường theo hướng còn lại.
6. **Rửa và sấy** trên bàn quay (spinner): phun nước rửa bụi cắt, thổi khí cho khô.
7. **Xuất khung** vào cassette, sang chiếu UV, kiểm tra và gắp.

## 2. Cấu tạo máy

![Cấu tạo máy cắt](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Spindle | Quay lưỡi cắt ở tốc độ cao (hàng chục nghìn vòng/phút) | Rung, nhiệt, tiếng lạ; bụi nước vào ổ; độ đảo của flange (xem [bài đo độ đảo](/ghi-chep/do-dao-dong-truc/)) |
| Lưỡi cắt (blade) | Lưỡi mỏng có hạt kim cương trong chất kết dính (resin, kim loại thiêu kết, niken) | Mòn, mẻ, lắp lệch; mỗi loại vật liệu cần một loại lưỡi |
| Vòi phun nước | Làm mát lưỡi, cuốn bụi cắt đi | Vòi tắc, lệch hướng làm lưỡi nóng và cạnh xấu |
| Bàn hút (chuck table) | Giữ khung phẳng, xoay 90° | Chân không yếu; bề mặt bàn có cặn |
| Camera căn chỉnh | Tìm đường cắt, kiểm vết cắt sau khi cắt | Đèn, tiêu cự, dấu căn mờ |
| Đo chiều cao lưỡi | Xác định vị trí mép lưỡi để đặt độ sâu cắt chính xác (có máy đo không tiếp xúc bằng cảm biến quang) | Đo sai là cắt đứt tape hoặc không cắt hết |
| Bộ CO2 | Hòa CO2 vào nước DI để giảm điện trở nước | Điện trở trôi ra ngoài dải cài đặt |
| Bàn quay rửa, sấy | Rửa sạch bụi cắt, sấy khô | Bụi còn bám trên package |
| Hệ thu hồi nước | Lọc nước đã dùng để tái sử dụng | Lọc tắc, chất lượng nước giảm |

## 3. Nguyên lý

### 3.1 Cắt qua nhiều lớp vật liệu

![Mặt cắt khi cắt](h3-mat-cat.svg)

Một strip flip chip có nhiều lớp với độ cứng khác hẳn nhau: EMC chứa nhiều hạt silica, substrate hữu cơ có lớp đồng, và đôi khi có kim loại lộ ra ở đường cắt. Lưỡi cắt phải đi qua tất cả. Mỗi lớp gây ra một loại lỗi riêng:

- **EMC:** hạt độn silica trong EMC có thể lớn tới vài chục micromet. Hạt bật ra tạo hố, mép bị mẻ. Hạt càng to thì vết mẻ càng lớn.
- **Kim loại (đồng, lớp mạ):** kim loại dẻo, bị lưỡi kéo dài thay vì cắt đứt, tạo ba via và vệt kim loại quệt sang hai bên (smearing).
- **Tape:** lưỡi chỉ cắt vào tape một phần. Cắt đứt tape thì package rơi; cắt không tới tape thì package chưa rời hẳn.

Đối với package có khung dẫn kim loại (như QFN), thiết kế đường cắt sao cho lưỡi phải ăn qua ít kim loại nhất giúp giảm tải cho lưỡi và giảm ba via.

### 3.2 Lưỡi cắt

| Loại kết dính | Đặc điểm | Hay dùng cho |
|---|---|---|
| Resin | Mòn đều theo bán kính, tự lộ hạt kim cương mới nên giữ biên dạng vết cắt ổn định | Phổ biến nhất cho cắt package |
| Kim loại thiêu kết | Cứng, mòn bán kính chậm hơn nhưng mòn cạnh bên, làm kích thước package thay đổi; ba via lớn hơn | Vật liệu cứng, cần tuổi thọ dài |
| Niken (electroformed) | Mỏng, sắc | Thường dùng cắt wafer silicon |

Theo một bài công khai về cắt QFN (Chip Scale Review), lưỡi resin cho QFN chuẩn dày khoảng 0,2–0,5 mm với hạt kim cương khoảng 45–88 µm; lưỡi thiêu kết dùng hạt mịn hơn (khoảng 35–53 µm). Cũng theo bài này, lưỡi QFN thời đầu chỉ chạy được khoảng 200–300 m ở tốc độ tiến khoảng 5 mm/s; nay đã có nơi cắt QFN hàng loạt ở tốc độ tiến tới 100 mm/s với tuổi thọ lưỡi khoảng 2.000 m. Nhiều khách yêu cầu ba via không quá khoảng 0,020–0,030 mm theo cả X, Y và Z. Đây là số của QFN khung đồng; strip substrate hữu cơ có thể khác, phải lấy theo khuyến nghị nhà cung cấp lưỡi.

### 3.3 Nước cắt và tĩnh điện

![Nước DI có CO2](h5-co2.svg)

Nước DI dùng để cắt có điện trở rất cao (khoảng 18 MΩ·cm), gần như cách điện. Phôi bị tích điện theo ba đường: ma sát khi gia công và rửa, nước DI phun lên bề mặt, và khi nhấc phôi khỏi bàn (điện tích tách). Theo technical review của một hãng máy cắt lớn, phần lớn điện tích sinh ra ở bàn quay rửa, sấy. Điện tích có thể gây phóng tĩnh điện (ESD) làm hỏng linh kiện và hút bụi bám lại. Cách phổ biến là **hòa CO2 vào nước** để giảm điện trở, kèm ion hóa khí (ionizer) và nhấc phôi chậm lại.

Cũng theo tài liệu của hãng đó, điện trở nước càng thấp thì điện tích trên phôi càng giảm nhưng lưỡi mòn nhanh hơn: ở 0,5 MΩ·cm độ mòn không khác nhiều so với nước DI, còn ở 0,1 MΩ·cm lưỡi mòn khoảng 1,5 lần so với ở 0,5 MΩ·cm. Vì vậy dải cài đặt tiêu chuẩn của bộ CO2 là 0,5–1,0 MΩ·cm. Lưu ý thử nghiệm này làm trên lưỡi hub kết dính niken khi cắt wafer silicon; lưỡi resin cắt package có thể phản ứng khác, nên khi hạ điện trở nước nên theo dõi thêm độ mòn lưỡi thực tế.

Đây là lý do trên bản đồ quy trình có hai trạm phụ trợ đi kèm máy cắt: bộ bơm CO2 và hệ tái chế nước (xem bài [Hệ thống phụ trợ cho dicing](/back-end/tien-ich/)).

## 4. Recipe

### 4.1 Lưỡi và spindle

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại lưỡi | Resin cho EMC + substrate; theo khuyến nghị nhà cung cấp lưỡi | Đổi loại lưỡi là phải đánh giá lại chất lượng cạnh |
| Độ dày lưỡi (kerf) | Nhỏ hơn bề rộng đường cắt thiết kế, còn dư cho sai lệch vị trí | Lưỡi dày hơn đường cắt là cắt vào mép package |
| Độ lộ lưỡi (exposure) | Đủ cắt hết bề dày strip + một phần tape, cộng thêm dư mòn | Lộ quá nhiều thì lưỡi rung, dễ vỡ |
| Tốc độ spindle | Phần thấp trong dải khuyến nghị của lưỡi cho package có kim loại | Nhanh hơn không phải lúc nào cũng tốt hơn: nhiệt tăng |

### 4.2 Cắt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ tiến (feed) | Tham khảo tới khoảng 100 mm/s cho package; thấp hơn khi có nhiều kim loại | Tăng tốc là tăng tải lưỡi, mẻ và ba via tăng |
| Độ sâu cắt vào tape | Một phần độ dày tape (tape thường 0,1–0,2 mm); một tài liệu troubleshooting của hãng lưỡi khuyên cắt vào tape tối thiểu khoảng 0,001" (~25 µm) để giảm mẻ mặt dưới | Phải tính theo chiều cao lưỡi đo được, không theo số danh nghĩa |
| Thứ tự cắt | Kênh có nhiều kim loại cắt trước hoặc sau tùy kinh nghiệm quy trình | Đổi thứ tự có thể đổi chất lượng góc package |
| Bù mòn lưỡi | Đo lại chiều cao lưỡi sau một số đường cắt | Không bù thì càng về sau càng cắt nông |

### 4.3 Nước và rửa

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lưu lượng nước vòi | Theo khuyến nghị máy | Thiếu nước: lưỡi nóng, cạnh cháy, kim loại chảy |
| Điện trở nước (CO2) | Theo spec nhà máy, ví dụ dải 0,5–1,0 MΩ·cm | Ghi log liên tục; trôi ra ngoài dải là dừng |
| Nhiệt độ nước | Với lớp mạ thiếc, một nguồn gợi ý lưỡi mềm hơn, tốc độ spindle thấp trong dải, và có trường hợp làm lạnh nước xuống khoảng 12 °C | Thiếc mạ mờ nóng chảy ở khoảng 232 °C, dễ chảy khi cắt nóng |
| Rửa, sấy | Đủ sạch bụi cắt, khô hoàn toàn | Bụi silica còn bám là lỗi ngoại quan |

!!! note "Quản lý recipe (gợi ý)"
    Gắn mỗi recipe với mã lưỡi và mã tape. Ghi chiều dài đã cắt của lưỡi đang lắp, và đặt giới hạn thay lưỡi theo chiều dài cắt chứ không chỉ theo cảm quan. Mỗi lần thay lưỡi, cắt mẫu kiểm và đo cạnh trước khi chạy hàng.

## 5. Mòn lưỡi và chiều cao lưỡi

![Mòn lưỡi](h6-mon-luoi.svg)

Lưỡi resin mòn dần theo bán kính. Đường kính nhỏ lại thì mép lưỡi không còn xuống tới độ sâu cũ, và vết cắt nông dần. Vì vậy máy có chức năng **đo chiều cao lưỡi** (bằng cảm biến quang hoặc tiếp xúc) để biết chính xác mép lưỡi đang ở đâu và tự bù.

Lưỡi mới hoặc lưỡi bị đóng cạnh cần được **mài sửa (dressing)** trên tấm mài để lộ hạt kim cương mới trước khi cắt hàng. Cạnh package xấu dần dù chưa tới giới hạn chiều dài cắt thường là dấu hiệu lưỡi bị đóng cạnh, cần dressing hoặc thay.

## 6. Lỗi cạnh và lỗi cắt thường gặp

![Lỗi cạnh](h4-loi-canh.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Mẻ cạnh (chipping) | Lưỡi cùn hoặc đóng cạnh; hạt kim cương quá thô; tốc độ tiến cao; rung spindle | Dressing hoặc thay lưỡi; giảm tốc độ tiến; kiểm rung |
| Ba via kim loại | Lưỡi quá cứng; tốc độ tiến cao; nhiều kim loại ở đường cắt; tape mềm | Đổi lưỡi resin; giảm tốc độ tiến; tối ưu nước cắt; xem lại thứ tự cắt và loại tape |
| Kim loại quệt sang bên (smearing) | Lưỡi nóng; thiếu nước | Kiểm vòi và lưu lượng nước; kiểm nhiệt nước |
| Lệch đường cắt, vết cắt không thẳng | Căn chỉnh sai; strip co giãn; dấu căn mờ; spindle không vuông góc với trục X; flange đảo hoặc hỏng | Kiểm camera và đèn; dùng căn chỉnh nhiều điểm; kiểm độ đảo flange; giảm tốc độ tiến, giảm độ lộ lưỡi |
| Kích thước package thay đổi | Lưỡi mòn cạnh bên; lắp lưỡi đảo | Đo kerf định kỳ; kiểm lắp lưỡi |
| Cắt không hết, package dính | Chiều cao lưỡi đo sai; lưỡi mòn chưa bù | Đo lại chiều cao lưỡi; kiểm chức năng bù |
| Cắt đứt tape, package rơi | Độ sâu đặt quá lớn; tape mỏng hơn dự kiến | Kiểm recipe và mã tape |
| Package bay khi cắt | Bọt khí dưới tape; tape bám yếu; chân không yếu; áp lực nước quá cao đẩy unit | Kiểm dán ở máy mount; kiểm chân không bàn; chỉnh áp lực, hướng vòi; giảm tốc spindle và tốc độ tiến |
| Tách lớp ở cạnh | Lực cắt và nhiệt lớn; vật liệu yếu | Giảm tốc; kiểm nước; báo quality để đánh giá vật liệu |
| Lưỡi vỡ | Lộ lưỡi quá nhiều; va chạm; lắp sai; flange mòn, có cặn | Kiểm lắp và tình trạng flange; kiểm chương trình chuyển động; giữ độ sâu cắt vào tape tối thiểu |

!!! warning "Lưỡi cắt quay nhanh là nguy hiểm thật"
    Không mở nắp che khi spindle còn quay. Thay lưỡi chỉ khi spindle đã dừng hẳn, theo quy trình của hãng, và đúng cách lắp để lưỡi không đảo; không bẻ cong lưỡi, không ép flange khi lắp. Mảnh lưỡi vỡ có thể văng ra với tốc độ cao.

    - Vệ sinh vòi phun, bàn hút, spinner: LOTO nguồn điện, xả khí nén và chân không theo quy trình của nhà máy trước khi đưa tay vào vùng làm việc.
    - Không bypass công tắc cửa, nắp che hay cảm biến vỡ lưỡi để chạy thử; cần chạy khi mở nắp thì chỉ dùng chế độ bảo trì của máy, có người giám sát.
    - Bình CO2 phải được cố định chống đổ; thay bình theo hướng dẫn an toàn khí nén của nhà máy.

## 7. Bảo dưỡng

![Bảo dưỡng](h7-bao-duong.svg)

Hai trạm phụ trợ cũng cần được bảo dưỡng cùng máy cắt: bộ CO2 (bình khí, cảm biến điện trở) và hệ thu hồi nước (lọc, chất lượng nước tái sử dụng). Điện trở nước trôi hay chất lượng nước giảm thường biểu hiện ở máy cắt trước tiên.

!!! note "Đọc thêm"
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/)
    - [Kiểm tra độ đảo và độ đồng trục: spindle, flange và lưỡi](/ghi-chep/do-dao-dong-truc/)
    - [Wafer Dicing – cắt wafer thành die bằng lưỡi, laser và stealth dicing](/back-end/wafer-dicing/) – cắt wafer, khác cắt strip

## Tài liệu tham khảo

- Chip Scale Review / ADT, [Singulation of QFN/MLP Packages](https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf)
- ADT, [QFN Singulation (slides)](https://wiki.nanofab.ucsb.edu/w/images/a/a2/ADT-QNF-Singulation.pdf)
- DISCO, [Resistivity Control of Cutting Water with CO2 Injector and Hub Blade Wear (Technical Review)](https://www-hq.disco.co.jp/eg/solution/technical_review/doc/TR21-01_Resistivity%20Control%20of%20Cutting%20Water%20with%20CO2%20Injector%20and%20Hub%20Blade%20Wear_20210906.pdf)
- DISCO, [CO2 Injector](https://disco.co.jp/eg/products/accessory/co2.html)
- DISCO, [Wafer ESD in dicing saws and the effect of the countermeasure (Technical Review TR16-02)](https://disco.co.jp/eg/solution/technical_review/doc/TR16-02_Wafer%20ESD%20in%20dicing%20saws%20and%20the%20effect%20of%20the%20countermeasure_20160610.pdf)
- ADT, [Troubleshooting (slides)](https://wiki.nanofab.ucsb.edu/w/images/6/6b/ADT-Troubleshooting.pdf)
- USPTO, [Method and apparatus for high speed singulation (patent)](https://patents.google.com/patent/US7572168)
- USPTO, [Apparatus and method to reduce and control resistivity of deionized water (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10294132)
