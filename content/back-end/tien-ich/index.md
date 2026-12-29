---
title: "Dicing Utilities – bộ bơm CO2 và hệ tái chế nước"
date: 2026-12-18
tags: [back-end, tiện ích, CO2 injector, DI water, tái chế nước, dicing]
summary: Hai trạm phụ trợ đứng cạnh máy dicing - bộ bơm CO2 giữ điện trở nước cắt ổn định để chống tĩnh điện, và hệ tái chế nước lọc nước thải để dùng lại. Nguyên lý, cấu tạo, thông số, bảo dưỡng và lỗi thường gặp.
draft: false
---
Trên bản đồ quy trình, cạnh máy [dicing](/back-end/dicing/) có hai trạm không chạm vào sản phẩm: **bộ bơm CO2 (CO2 injector)** và **hệ tái chế nước (water recycling system)**. Chúng không cắt, không gắn, không kiểm tra gì cả, nhưng lo cho nước cắt. Nước cắt sai điện trở là sản phẩm có thể bị phóng tĩnh điện. Nước bẩn hay nóng là lưỡi cắt làm việc kém, bụi bám lên package.

![Vị trí hệ thống phụ trợ](h0-vi-tri-line.svg)

Bài viết từ nguồn công khai và nguyên lý chung; mỗi hãng và mỗi nhà máy bố trí khác nhau.

## 1. Vòng đi của nước cắt

![Vòng nước](h1-vong-nuoc.svg)

1. **Nước DI** từ hệ thống nhà máy (hoặc từ bể nước tái chế) có điện trở rất cao.
2. **Bộ CO2** hòa CO2 vào để hạ điện trở về mức cài đặt.
3. **Máy dicing** dùng nước để làm mát lưỡi, cuốn bụi cắt và rửa.
4. **Nước thải** chứa bụi EMC, silica, kim loại, được thu lại.
5. **Lọc** giữ lại bụi cắt: lọc thô bỏ hạt lớn, rồi màng lọc mịn (siêu lọc UF, màng ống lọc dòng ngang) hoặc lõi lọc chặn thay định kỳ, tùy hệ.
6. **Xử lý tinh** (RO, nhựa trao đổi ion, đèn UV tùy hệ) đưa chất lượng nước về gần DI.
7. **Bể nước sạch**, thường có làm lạnh, cấp lại cho máy.

Một hệ tái chế có thể không đi đủ các bước trên. Có hệ chỉ lọc rồi dùng lại cho một phần nhu cầu, có hệ khép kín gần hoàn toàn. Ví dụ, một bộ tái chế nhỏ đặt cạnh máy cắt được hãng mô tả gồm lõi lọc chặn bỏ mảnh silicon, đèn UV phân hủy chất hữu cơ, nhựa trao đổi ion và bộ làm lạnh/gia nhiệt; hãng ghi tỷ lệ tái chế thực tế tối đa khoảng 99,5% vì khoảng 0,5% nước bay hơi trong lúc cắt.

## 2. Bộ bơm CO2

### 2.1 Vì sao cần

Nước DI là chất lỏng gần như cách điện, nên không dẫn được điện tích sinh ra khi nước phun áp lực lên bề mặt cách điện trong lúc cắt. Điện tích tích tụ có thể gây phóng tĩnh điện làm hỏng linh kiện và hút bụi bám lên bề mặt. Hòa CO2 vào nước tạo ra ion, làm điện trở giảm để điện tích thoát đi.

### 2.2 Cấu tạo

![Cấu tạo bộ bơm CO2](h2-co2-injector.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Bình CO2 + van điều chỉnh | Cấp khí ở áp ổn định | Bình gần hết thì áp tụt, điện trở trôi lên |
| Bộ hòa tan (màng sợi rỗng, bình sục hoặc bộ trộn nhiều cấp) | Hòa CO2 vào nước | Màng bẩn, nghẹt làm hòa tan kém |
| Cảm biến điện trở | Đo điện trở nước ra | Cảm biến bẩn hay lệch là cả vòng điều khiển sai |
| Bộ điều khiển | So với giá trị đặt, chỉnh lượng CO2 (PID), ghi log, báo động | Thông số điều khiển, giới hạn báo động |
| Đường nước vào, ra | Nối với nước DI và máy dicing | Rò rỉ, bọt khí trong đường ống |

Có hai cách hòa CO2 phổ biến trong tài liệu công khai. Cách thứ nhất cho CO2 có áp đi qua màng sợi rỗng, khí hòa vào nước đang chảy trong ống. Cách thứ hai dùng bình chứa: khí sục từ đáy lên qua nước, cảm biến đo điện trở điều khiển van khí, mở khi điện trở cao hơn giá trị đặt và đóng khi thấp hơn. Hai sáng chế dẫn ở cuối bài mô tả hai cách này cho nước rửa wafer, không riêng cho máy cắt. Trang sản phẩm của một hãng máy cắt chỉ ghi bộ của họ trộn CO2 theo hai cấp và điều khiển phản hồi theo cảm biến điện trở.

Cái khó của máy dicing là **lưu lượng nước thay đổi liên tục**: bật tắt vòi khi bắt đầu và kết thúc cắt, đổi vòi khi rửa. Bộ CO2 tốt phải giữ điện trở ổn định trong lúc lưu lượng thay đổi; trang sản phẩm nói trên ghi điện trở dao động mạnh nhất đúng lúc bật hoặc tắt nước cắt. Điện trở của nước cũng thay đổi theo nhiệt độ, nên thông số của bộ CO2 thường đi kèm dải nhiệt độ nước cấp (ví dụ 20–25 °C) và dải lưu lượng (ví dụ 3–15 L/phút) mà ở đó độ ổn định được cam kết.

### 2.3 Chọn giá trị đặt

![Điện trở và lượng CO2](h3-dien-tro.svg)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Điện trở đặt | Theo spec nhà máy; một hãng máy cắt lớn dùng dải tiêu chuẩn khoảng 0,5–1,0 MΩ·cm, sai số ±10% so với giá trị đặt (có bản dải thấp 0,2–0,6 MΩ·cm); một hãng khác cũng ghi dải đặt 0,5–1 MΩ | Thấp hơn nữa thì tĩnh điện giảm thêm nhưng lưỡi mòn nhanh hơn: technical review của hãng ghi ở 0,1 MΩ·cm lưỡi mòn khoảng 1,5 lần so với nước DI (thử trên lưỡi kết dính Ni cắt wafer Si) |
| Giới hạn báo động trên, dưới | Quanh giá trị đặt | Đặt rộng quá thì không phát hiện được trôi |
| Ghi log | Theo mỗi lot hoặc mỗi lần cắt | Log là bằng chứng khi khách hỏi về ESD |
| Áp khí CO2 | Theo khuyến nghị thiết bị | Áp tụt thường là dấu hiệu bình sắp hết |

## 3. Hệ tái chế nước

### 3.1 Vì sao cần

Mỗi máy cắt dùng nước liên tục. Dải lưu lượng mà các bộ CO2 cho máy cắt được thiết kế để phục vụ là khoảng 3–15 L/phút (một hãng) và 3–10 hoặc 7–20 L/phút (một hãng khác). **Ví dụ minh họa:** nếu một máy dùng 10 L/phút thì một ca 8 giờ là 10 × 480 ≈ 4.800 lít, tức vài nghìn lít mỗi máy mỗi ca. Nước DI tốn tiền làm ra, và nước thải chứa bụi cắt cũng tốn tiền xử lý. Hệ tái chế lọc nước thải để dùng lại cho máy, giảm cả hai chi phí. Ngoài tiết kiệm, nước tái chế có làm lạnh còn giữ **nhiệt độ nước ổn định**, điều mà nước lấy thẳng từ đường ống nhà máy không phải lúc nào cũng có.

### 3.2 Siêu lọc

![Siêu lọc](h4-uf.svg)

Bụi cắt rất mịn: technical review của một hãng máy cắt ghi mảnh silicon trong nước thải máy cắt thường nhỏ hơn 0,5 µm. Vì vậy hệ tái chế tập trung thường dùng màng lọc mịn, như hệ lọc nước thải mài và cắt mô tả trên WWD Magazine dùng màng ống 0,05 µm chạy kiểu lọc dòng chảy ngang, rồi đưa qua RO để bỏ silica trước khi trả lại làm nước DI. Trong kiểu lọc dòng chảy ngang, nước bẩn chảy dọc bề mặt màng, nước sạch thấm qua màng, còn bụi bị giữ lại và được dòng chảy cuốn đi, giúp màng lâu tắc hơn. Màng vẫn bẩn dần theo thời gian và cần rửa ngược hoặc rửa hóa chất theo hướng dẫn của hãng. Bộ tái chế nhỏ đặt cạnh máy thì có thể dùng lõi lọc chặn và thay lõi định kỳ (hãng nêu ví dụ một lõi cho một máy cắt dùng được khoảng một tháng). Một sáng chế cũ còn mô tả cách dùng chính lớp bụi cắt đọng trên màng làm lớp lọc thứ hai, mịn hơn, và làm sạch lớp này bằng bọt khí hoặc dòng nước.

### 3.3 Thông số theo dõi

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Chênh áp qua lọc thô và màng UF | Theo hướng dẫn hãng | Tăng dần là lọc đang tắc; tăng đột ngột là có sự cố |
| Lưu lượng nước sạch | Đủ cho các máy đang chạy | Thiếu nước thì máy cắt báo lỗi hoặc dùng nước dự phòng |
| Chất lượng nước tái chế (điện trở, độ đục) | Theo spec nhà máy | Nước kém làm bụi bám lên package sau rửa |
| Nhiệt độ nước ra | Theo giá trị đặt | Nước nóng làm lưỡi cắt và kim loại nóng thêm |
| Mức bể | Có báo động mức thấp, mức cao | Tràn bể là sự cố an toàn điện |

!!! note "Quản lý thông số (gợi ý)"
    Ghi điện trở nước cắt, nhiệt độ nước và chênh áp lọc vào cùng một bảng theo ngày. Khi máy dicing có lỗi cạnh hay bụi bám, mở bảng này trước, vì nhiều lỗi ở máy cắt bắt nguồn từ nước.

## 4. Bảo dưỡng

![Bảo dưỡng](h5-bao-duong.svg)

!!! warning "Khí CO2 và nước gần điện"
    CO2 nặng hơn không khí và có thể tích tụ ở chỗ thấp, kín. Bình khí phải được cố định, đặt nơi thoáng; thay bình theo quy định của nhà máy, đóng van bình và xả áp đường khí trước khi tháo đầu nối. Hệ tái chế có bơm, bể nước và điện đặt gần nhau: kiểm rò rỉ thường xuyên, làm LOTO (cắt và khóa điện, treo thẻ) trước khi mở tủ điện hay tháo bơm, xả áp đường nước trước khi mở vỏ lọc. Không bypass báo động mức bể, cảm biến rò hay báo động điện trở để máy cắt chạy tiếp: báo động điện trở bị bỏ qua là sản phẩm được cắt bằng nước không kiểm soát tĩnh điện. Thay nhựa trao đổi ion và đèn UV theo SDS và hướng dẫn hãng (đèn UV không nhìn trực tiếp khi đang sáng).

## 5. Lỗi thường gặp

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Điện trở nước cao hơn giá trị đặt | Hết hoặc sắp hết CO2; van kẹt; màng nghẹt | Kiểm áp bình, van; vệ sinh hoặc thay bộ hòa tan |
| Điện trở thấp hơn giá trị đặt | Van CO2 không đóng; cảm biến lệch | Kiểm van; hiệu chuẩn cảm biến bằng máy đo chuẩn |
| Điện trở dao động khi bắt đầu, kết thúc cắt | Đáp ứng điều khiển chậm với thay đổi lưu lượng | Xem log theo thời điểm; chỉnh thông số điều khiển theo hướng dẫn hãng |
| Có bọt khí trong nước cắt | CO2 không hòa tan hết | Kiểm áp khí và bộ hòa tan |
| Lưu lượng nước tái chế giảm | Lọc thô hoặc màng UF tắc; bơm yếu | Xem chênh áp; thay lọc; rửa màng; kiểm bơm |
| Nước tái chế đục, bụi bám lên package | Màng hỏng; bypass mở | Kiểm màng; kiểm van bypass |
| Nhiệt độ nước ra cao | Bộ làm lạnh lỗi, trao đổi nhiệt bẩn | Kiểm bộ làm lạnh |
| Rò nước, báo động mức bể | Đường ống, van phao | Cắt điện, khoanh vùng rò, xử lý |

!!! note "Đọc thêm"
    - [Dicing](/back-end/dicing/) · [Package Mount](/back-end/package-mount/)
    - [Vật tư cắt tách](/material/vat-tu-cat-tach/)

## Tài liệu tham khảo

- DISCO, [CO2 Injector](https://disco.co.jp/eg/products/accessory/co2.html)
- DISCO, [Resistivity Control of Cutting Water with CO2 Injector and Hub Blade Wear (Technical Review)](https://www-hq.disco.co.jp/eg/solution/technical_review/doc/TR21-01_Resistivity%20Control%20of%20Cutting%20Water%20with%20CO2%20Injector%20and%20Hub%20Blade%20Wear_20210906.pdf)
- DISCO, [Usefulness of the ultra-compact deionized water recycling unit for dicing saws (Technical Review)](https://athqga01.disco.co.jp/eg/solution/technical_review/doc/TR16-07_Usefulness%20of%20the%20ultra-compact%20deionized%20water%20recycling%20unit%20for%20dicing%20saws_20160610.pdf)
- ADT, [CO2 Injector (CO2 Bubbler) 947, AB-47](https://www.adt-co.com/dicing_peripherals/co2-injector-co2-bubbler-947/)
- USPTO, [Apparatus and method to reduce and control resistivity of deionized water (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10294132)
- USPTO, [Substrate liquid processing method and apparatus (patent, hòa CO2 bằng màng sợi rỗng)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10242889)
- WWD Magazine, [Backgrinding Wastewater Filtration](https://www.wwdmag.com/wastewater-treatment/article/10930488/backgrinding-wastewater-filtration)
- USPTO, [Method of fabricating a semiconductor device (patent, hệ lọc nước dicing)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6299513)
