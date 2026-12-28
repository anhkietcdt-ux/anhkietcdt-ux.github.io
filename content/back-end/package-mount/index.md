---
title: "Package mount – dán strip lên tape và ring frame trước khi cắt"
date: 2026-12-17
tags: [back-end, package mount, tape, ring frame, UV tape, dicing]
summary: Máy dán strip đã khắc lên tape căng trên ring frame để giữ từng package khi cắt và sau khi cắt. Bài nói về chu kỳ, cấu tạo, tape UV, recipe, các lỗi dán và bảo dưỡng.
draft: false
---
Sau khi khắc laser, strip còn một bước chuẩn bị trước khi được cắt thành từng package: **dán lên tape căng trên ring frame** (khung vòng, thường bằng thép không gỉ). Khi cắt, lưỡi cắt đi xuyên qua strip nhưng chỉ cắt vào tape một ít. Các package rời nhau nhưng vẫn nằm yên trên tape, cùng khung đi tiếp sang rửa, sấy, kiểm tra và gắp ra.

![Vị trí package mount trong line](h0-vi-tri-line.svg)

Đây là công đoạn ngắn và ít được chú ý. Nhưng một bọt khí dưới strip hay một chỗ tape nhăn có thể làm package bị bay, cắt lệch hoặc mẻ cạnh ở bước dicing. Sau bước này là [dicing](/back-end/dicing/). Bài được viết từ nguồn công khai và nguyên lý chung của máy dán tape (tape mounter); các con số chỉ để định hướng.

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ dán](h1-chu-ky.svg)

1. **Nạp ring frame** sạch từ cassette lên bàn.
2. **Nạp strip** lên bàn hút, đúng hướng và đúng mặt (mặt nào dán xuống tape là theo quy định của sản phẩm).
3. **Căn vị trí:** strip phải nằm giữa khung, song song với cạnh khung, để máy dicing nhận đúng đường cắt.
4. **Dán tape:** tape được kéo căng phủ lên khung và strip; con lăn ép chạy **từ một đầu sang đầu kia** để đẩy không khí ra.
5. **Cắt tape:** dao chạy vòng theo mép ngoài khung, cắt bỏ phần tape thừa.
6. **Kiểm tra và xuất:** kiểm bọt, nhăn, lệch, rồi đưa khung vào cassette cho máy dicing.

Một số dây chuyền không dùng tape mà giữ strip trên **bàn hút có jig riêng** cho từng kích thước package. Theo một bài trên Chip Scale Review về cắt QFN, cách không tape đã phổ biến trong sản xuất hàng loạt, và giới hạn chính của nó là khả năng giữ chặt package chỉ bằng chân không. Cách này không tốn tape nhưng cần jig riêng cho mỗi sản phẩm. Package nhỏ dễ xê dịch khi cắt thì tape vẫn là lựa chọn thực tế.

## 2. Cấu tạo máy

![Cấu tạo máy dán tape](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Cuộn tape + trục thu liner | Cấp tape, bóc lớp giấy bảo vệ (liner) | Lực căng tape; tape lệch cuộn; liner kẹt |
| Con lăn ép | Ép tape lên khung và strip | Bề mặt con lăn có bụi, vết lõm; lực ép, tốc độ lăn |
| Bàn hút (có thể gia nhiệt) | Giữ strip phẳng, đúng vị trí; gia nhiệt giúp keo bám tốt hơn | Lỗ hút tắc; nhiệt độ thực tế lệch cài đặt |
| Chốt định vị khung | Giữ ring frame đúng tâm | Khung cong, mòn chốt |
| Dao cắt tape | Cắt tape theo mép khung | Lưỡi cùn làm mép tape xơ, rách |
| Cassette khung | Chứa khung vào và ra | Khung đặt ngược, kẹt trong cassette |
| Bộ chiếu UV (máy riêng hoặc tích hợp) | Giảm độ bám của tape sau khi cắt | Đèn yếu dần theo giờ |

## 3. Nguyên lý: tape UV

![Tape trước và sau khi chiếu UV](h3-tape.svg)

Tape dùng cho cắt tách thường gồm một **màng nền** (polyolefin, PVC, PET…) và một **lớp keo** acrylic nhạy UV. Trước khi chiếu UV, keo bám chắc để giữ package khi lưỡi cắt quay nhanh và nước phun áp lực. Sau khi cắt, tape được chiếu UV từ mặt dưới: keo bị khâu mạch (đóng rắn), giảm độ dính, và package được gắp ra dễ dàng mà không bị kéo cong hoặc dính keo.

Hai điều rút ra cho việc chọn và dùng tape:

- **Độ bám chọn theo kích thước package.** Package càng nhỏ, diện tích dán càng ít, càng cần keo bám mạnh để không bị bay khi cắt. Nhưng bám quá mạnh thì sau UV vẫn khó gắp.
- **Tape thường dày khoảng 0,1–0,2 mm** (theo một tài liệu công khai về cắt QFN). Độ dày này ảnh hưởng trực tiếp tới việc đặt chiều sâu cắt ở máy dicing.

Với package có bi hàn, mặt tiếp xúc với tape không phẳng. Chọn loại tape và lực ép theo khuyến nghị của nhà cung cấp tape cho đúng bề mặt đó; tape không ôm kín sẽ để lại khe khí giữa các bi.

## 4. Recipe

### 4.1 Tape

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại tape | Theo spec sản phẩm (UV hoặc không UV, độ bám) | Đổi nhà cung cấp tape là phải đánh giá lại cả dicing và gắp |
| Lực căng tape | Theo khuyến nghị máy và tape | Căng ít thì tape chùng, cắt xong package xô lệch; căng nhiều thì tape co kéo khung |
| Hạn dùng, bảo quản | Theo datasheet tape | Tape UV cần tránh ánh sáng có thành phần UV khi bảo quản; để lâu hoặc quá hạn thì đánh giá lại độ bám trước khi dùng |

### 4.2 Dán

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lực ép con lăn | Theo khuyến nghị máy | Ép yếu thì còn bọt; ép mạnh có thể làm cong strip mỏng |
| Tốc độ lăn | Chậm vừa phải | Lăn nhanh dễ nhốt khí |
| Nhiệt bàn (nếu có) | Theo datasheet tape | Ấm giúp keo chảy vào khe; nóng quá thì keo bám quá mạnh, khó gắp |
| Vị trí strip trong khung | Đúng tâm, song song cạnh khung | Lệch nhiều thì camera dicing phải bù góc lớn hoặc không nhận được |

### 4.3 Cắt tape và UV

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Đường cắt tape | Theo mép ngoài khung | Tape thừa lòi ra ngoài khung dễ kẹt cassette |
| Liều UV (nếu tích hợp) | Theo datasheet tape | Liều thiếu: package dính, khó gắp; liều vượt mức datasheet không làm tape dễ gắp hơn, chỉ tốn tuổi đèn và thời gian |
| Thời gian chờ sau khi dán | Theo datasheet tape và quy định nhà máy | Theo một nghiên cứu về tape cắt tách, độ bám trước UV tăng dần theo thời gian chờ, và phần lớn nhà sản xuất tape quy định thời gian chờ dưới 5 ngày. Khung để quá lâu trước khi cắt và gắp có thể khó gắp |

!!! note "Quản lý recipe (gợi ý)"
    Gắn recipe dán với mã tape cụ thể chứ không chỉ với sản phẩm. Ghi lô tape vào dữ liệu khung để khi có lỗi bay package ở dicing có thể truy ngược về lô tape.

## 5. Các lỗi dán thường gặp

![Lỗi dán](h4-loi-dan.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Bọt khí dưới strip | Lăn nhanh; lực ép thấp; strip cong; bề mặt bụi | Giảm tốc độ, tăng lực ép vừa đủ; lau bàn và con lăn; kiểm độ phẳng strip |
| Tape nhăn | Lực căng không đều; tape lệch cuộn | Chỉnh căng tape, kiểm trục cuộn |
| Strip lệch tâm hoặc xiên trong khung | Chốt định vị mòn; đặt strip sai | Kiểm chốt và căn chỉnh; kiểm camera nếu máy có |
| Tape chùng sau khi dán | Căng thiếu; khung cong | Kiểm lực căng; loại khung cong |
| Bụi, mảnh vụn kẹt dưới tape | Môi trường, khung bẩn | Vệ sinh khung và bàn; kiểm khu vực đặt khung |
| Package bay khi dicing | Bọt khí dưới đúng package đó; tape bám yếu; tape quá hạn | Kiểm vị trí bọt so với package bay; kiểm lô và hạn tape |
| Package khó gắp sau UV | Liều UV thiếu; nhiệt bàn cao; tape không đúng loại | Đo cường độ đèn UV; giảm nhiệt; kiểm mã tape |
| Mép tape xơ, rách | Dao cùn | Thay lưỡi dao |

!!! warning "Bọt khí nhỏ cũng là lỗi"
    Bọt khí nằm ngay dưới một package làm package đó gần như không có gì giữ khi bị cắt rời. Khi dicing báo package bay ở cùng một vị trí trên nhiều khung, kiểm cách dán ở máy mount trước, rồi mới nghĩ đến máy dicing.

## 6. Bảo dưỡng

![Bảo dưỡng](h5-bao-duong.svg)

Ngoài các mục trong hình, ring frame tái sử dụng cần được làm sạch keo tape cũ và kiểm cong vênh trước khi dùng lại. Khung cong là nguyên nhân phổ biến của tape chùng và kẹt cassette. Nếu máy có bộ chiếu UV, đo cường độ đèn định kỳ bằng máy đo UV thay vì chỉ dựa vào số giờ đèn.

!!! warning "An toàn khi bảo dưỡng"
    Thay lưỡi dao cắt tape và vệ sinh con lăn chỉ làm khi máy đã dừng và cô lập năng lượng (LOTO, xả khí nén). Không bypass interlock cửa của bộ chiếu UV và không nhìn trực tiếp vào đèn; tia UV gây hại cho mắt và da.

!!! note "Đọc thêm"
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/)

## Tài liệu tham khảo

- Chip Scale Review / ADT, [Singulation of QFN/MLP Packages](https://www.adt-co.com/wp-content/uploads/2023/06/QFN-Singulation-CSR.pdf) (tape và cách giữ strip khi cắt)
- USPTO, [System and method for ring frame cleaning and inspection (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11764097)
- USPTO, [Method of thinning a semiconductor wafer using a film frame (patent, mô tả tape UV)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8084335)
- Fulton và cộng sự, [A Study of Integrated Circuit Dicing Tape When Used in a Plasma Dicing Environment](https://cronfa.swan.ac.uk/Record/cronfa53280/Download/53280__16918__7d7d6505cca14327ab7dc8ff43ba3092.pdf)
