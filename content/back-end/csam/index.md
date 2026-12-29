---
title: "CSAM – soi rỗ và tách lớp underfill bằng siêu âm"
date: 2026-12-16
tags: [CSAM, siêu âm, underfill, void, delamination, flip chip, recipe]
summary: Máy kính hiển vi âm học quét (CSAM) làm gì sau khi sấy underfill, cấu tạo, vì sao siêu âm thấy được rỗ và tách lớp, A-scan, gate và C-scan, chọn tần số, recipe chi tiết, cách đọc ảnh, tránh ảnh giả và các lỗi hay gặp.
draft: false
---
Underfill đã được bơm và sấy đóng rắn. Nhìn từ ngoài, die trông hoàn hảo, nhưng bên dưới có thể còn rỗ khí, chỗ keo chưa lấp tới, hay chỗ keo bong khỏi die hoặc substrate. Camera và [X-ray](/back-end/x-ray/) đều khó thấy những lỗi này. Máy **CSAM** (kính hiển vi âm học quét, scanning acoustic microscope, chế độ C-scan) dùng sóng siêu âm để "nhìn" xuyên qua die và soi từng lớp bên trong.

![Vị trí CSAM trong line](h0-vi-tri-line.svg)

Siêu âm đặc biệt nhạy với **khe khí**: rỗ trong underfill, tách lớp (delamination), nứt. Đây đúng là những lỗi mà các bài trước (rửa flux, bơm underfill) cố tránh. Vì vậy ảnh CSAM là bằng chứng chính để xác nhận recipe của máy rửa flux và [máy bơm underfill](/back-end/underfill-dispenser/).

Bài này viết theo nguyên lý chung của **máy kính hiển vi âm học quét dùng trong đóng gói bán dẫn** (giấu tên hãng). Tên gọi "C-SAM" hay được dùng ở nhà máy cho loại máy này nói chung.

## 1. CSAM làm gì trong một chu kỳ?

![Chu kỳ quét](h1-chu-ky.svg)

1. **Nạp mẫu:** strip hoặc tray được đặt vào giá giữ, ngâm trong nước (hoặc được phun nước cục bộ ở vùng quét). Nước là môi trường truyền âm giữa đầu dò và mẫu, vì siêu âm tần số cao gần như không đi qua không khí.
2. **Định vị:** máy xác định vị trí strip và các unit cần quét.
3. **Lấy nét và đặt gate:** đầu dò bắn xung tại một điểm, máy hiển thị tín hiệu dội về theo thời gian (A-scan). Đầu dò được nâng hạ để tiêu điểm rơi đúng mặt phân cách cần soi, rồi đặt các cửa sổ thời gian (gate) bao quanh tiếng dội của mặt đó. Với sản phẩm đã có recipe, bước này được tự động lặp lại theo recipe.
4. **Quét:** đầu dò chạy zig-zag trên vùng quét, mỗi điểm bắn một xung và ghi tín hiệu.
5. **Dựng ảnh:** từ tín hiệu trong mỗi gate, máy dựng ảnh C-scan của từng lớp: chỗ dính tốt và chỗ có khe khí hiện khác nhau.
6. **Phân tích và phán định:** phần mềm tính diện tích rỗ, tách lớp, vị trí, so với tiêu chí trong recipe.
7. **Lấy mẫu ra và làm khô:** thổi khô hoặc sấy theo quy trình, rồi trả strip về line.

Tùy quy trình, CSAM có thể kiểm **mẫu theo lô** (khi xác nhận recipe, đầu ca, sau thay đổi) hoặc kiểm từng strip.

## 2. Cấu tạo máy

![Cấu tạo CSAM](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Đầu dò siêu âm (transducer) | Phát xung và nhận tiếng dội; thấu kính hội tụ chùm âm thành một điểm nhỏ | Mặt thấu kính trầy, bám bọt khí; đầu dò sai tần số so với recipe |
| Trục Z | Nâng hạ đầu dò để lấy nét | Lệch vị trí lấy nét làm ảnh mờ, tín hiệu yếu |
| Gantry X/Y | Quét đầu dò trên vùng mẫu, tốc độ cao | Rung, rơ, mòn làm ảnh sọc, lệch hàng |
| Bể nước, giá giữ mẫu | Ngâm mẫu, giữ mẫu phẳng và cố định | Mẫu nổi, cong, nghiêng; giá giữ có bọt khí bám |
| Hệ thống nước | Cấp nước sạch, lọc, khử khí, giữ nhiệt độ | Bọt khí, nước bẩn, nhiệt độ thay đổi |
| Pulser / receiver, bộ số hóa | Tạo xung, khuếch đại, số hóa tín hiệu | Gain quá cao làm bão hòa tín hiệu |
| PC và phần mềm | Đặt gate, dựng ảnh, phân tích, lưu dữ liệu | Ổ cứng đầy, phiên bản recipe |
| Bộ thổi khô / sấy | Làm khô mẫu sau khi quét | Nước đọng trên strip đi sang bước sau |

**Các dòng máy khác nhau ở đâu?**

- **Phản xạ (pulse-echo) hay xuyên qua (through-transmission):** phản xạ dùng một đầu dò, biết được lỗi ở lớp nào. Xuyên qua cần thêm đầu thu ở phía dưới, chỉ cho biết đường âm có bị chặn hay không, độ phân giải thấp hơn, nhưng hữu ích để sàng lọc nhanh. Nhiều máy có cả hai.
- **Ngâm cả mẫu hay phun nước cục bộ:** ngâm thì đơn giản; phun nước chỉ làm ướt vùng quét, hợp với máy tự động trong line.
- **Số đầu dò:** một đầu dò hay nhiều đầu quét song song để tăng năng suất.
- **Dải tần số đầu dò:** máy cho đóng gói tiên tiến dùng đầu dò tần số cao hơn để thấy rõ chi tiết nhỏ dưới die.
- **Tự động hay thủ công:** máy tự động có nạp tray/strip, nhận dạng, phân tích và phán định; máy phòng lab thường thao tác tay.

## 3. Nguyên lý

### 3.1 Âm dội lại ở mặt phân cách

![Trở kháng âm và tiếng dội](h3-tro-khang.svg)

Mỗi vật liệu có một **trở kháng âm** Z, bằng khối lượng riêng nhân với vận tốc âm trong vật liệu. Khi sóng âm đi từ vật liệu 1 sang vật liệu 2, một phần dội lại. Hệ số phản xạ biên độ là:

R = (Z2 − Z1) / (Z2 + Z1)

- Hai vật liệu có trở kháng gần nhau: dội ít, phần lớn âm đi tiếp.
- Đi từ vật liệu "cứng" (Z lớn) sang vật liệu "mềm" (Z nhỏ): R âm, tiếng dội **đảo pha**.
- Gặp khe khí: Z của không khí gần bằng 0, nên R gần bằng −1. Âm dội lại **gần như toàn bộ và đảo pha**.

Bảng dưới là giá trị trở kháng **điển hình, làm tròn**, tính từ khối lượng riêng và vận tốc âm thường gặp trong tài liệu vật liệu. Giá trị thật của underfill, mold compound phụ thuộc vật liệu và hàm lượng hạt độn.

| Vật liệu | Trở kháng âm điển hình (MRayl) |
|---|---|
| Không khí | ~0,0004 |
| Nước | ~1,5 |
| Epoxy không độn | ~3 |
| Silicon | ~20 |

Áp vào flip chip quét từ mặt lưng die (tính minh họa với các giá trị trên):

- **Mặt die / underfill:** từ silicon (~20) sang underfill (~3, cao hơn nếu nhiều hạt độn), R khoảng −0,7: chỗ dính tốt **đã đảo pha sẵn**. Từ silicon sang khe khí, R gần −1. Ở mặt này, rỗ khác chỗ dính tốt chủ yếu ở **biên độ** (dội mạnh hơn), không phải ở pha.
- **Mặt underfill / substrate:** hai vật liệu hữu cơ có trở kháng gần nhau nên chỗ dính tốt dội yếu. Khe khí ở đây cho tiếng dội mạnh và đảo pha, nên **pha** là dấu hiệu rõ.

Vì vậy cách đặt gate và cách phán định (theo biên độ hay theo pha) phải chọn riêng cho từng mặt phân cách, và xác nhận bằng mẫu chuẩn.

Một số điểm cần biết:

- Tiêu chuẩn IPC/JEDEC J-STD-035 khuyến nghị xem A-scan tại từng điểm bất thường để phân biệt lỗi thật với ảnh giả, và lưu ý có thể cần phân tích vật lý (ví dụ cắt mặt cắt) để xác nhận.
- Một báo cáo của Sandia National Laboratories lưu ý: tín hiệu dội từ tách lớp, rỗ hay nứt bị đảo pha, nhưng **lớp phủ trên die và bọt nước** cũng có thể gây đảo pha giả.
- Đảo pha không phân biệt được rỗ khí và tách lớp, vì cả hai đều là khe khí. Phải dựa vào hình dạng và vị trí.

### 3.2 A-scan, gate và C-scan

![A-scan, gate và C-scan](h4-a-scan-gate.svg)

- **A-scan:** tín hiệu tại một điểm theo thời gian. Mỗi đỉnh là tiếng dội của một mặt phân cách; thời gian tới đỉnh cho biết độ sâu (time of flight).
- **Gate:** cửa sổ thời gian bao quanh tiếng dội của mặt cần soi. Máy chỉ lấy biên độ và pha trong cửa sổ này để dựng ảnh.
- **C-scan:** ảnh mặt phẳng X–Y, mỗi pixel là giá trị trong gate tại một điểm quét. Đặt gate ở mặt die/underfill thì được ảnh mặt đó; đặt ở mặt underfill/substrate thì được ảnh mặt kia.
- **B-scan:** mặt cắt dọc X–Z hoặc Y–Z, hữu ích để xem lỗi nằm ở độ sâu nào.

Strip cong làm mặt cần soi nằm ở độ sâu khác nhau giữa các vùng. Gate cố định khi đó có thể "trượt" khỏi tiếng dội ở một số vùng, tạo ảnh giả. Nhiều máy có chức năng cho gate **bám theo tiếng dội mặt trên** (front surface follow) để bù cong vênh.

### 3.3 Tần số: độ phân giải hay độ xuyên sâu

![Tần số và kích thước điểm hội tụ](h5-tan-so.svg)

Tần số càng cao thì bước sóng càng ngắn, điểm hội tụ càng nhỏ, thấy được chi tiết càng nhỏ. Đổi lại, âm tần số cao bị vật liệu hấp thụ và tán xạ nhiều hơn nên xuyên kém hơn.

- J-STD-035 nêu đầu dò cho ảnh dưới bề mặt có tần số trung tâm khoảng **10–200 MHz**, và khuyên chọn **tần số cao nhất** mà vẫn cho tiếng dội rõ từ mặt cần soi.
- Để hình dung: vận tốc âm trong nước khoảng 1.480 m/s, nên bước sóng trong nước khoảng 30 µm ở 50 MHz và khoảng 6 µm ở 230 MHz (tính minh họa).
- Một nghiên cứu soi bump flip chip (pitch 254 µm) đã thử đầu dò 50, 100 và 230 MHz, và cho ảnh tốt nhất ở 230 MHz; điểm hội tụ của đầu dò 230 MHz là khoảng 32 µm. Nghiên cứu cũng ghi nhận vùng mép die bị tối, khó chẩn đoán bump ở mép.
- Một bài phân tích lỗi cho thấy: với mẫu flip chip đã đúc mold, X-ray thấy được chập mạch nhưng không thấy rỗ underfill; siêu âm quét qua lớp mold thì thấy. Mặt mold nhám và cong nên chưa dùng được đầu dò tần số cao; mài nhẹ bỏ lớp mold (một bước phá hủy) mới cho phép dùng đầu dò tần số cao hơn và ảnh rõ hơn nhiều.

Bài học cho flip chip trước khi đúc mold: quét từ **mặt lưng die** (silicon truyền âm tốt), dùng tần số cao nhất mà tín hiệu mặt die/underfill vẫn rõ. Sau khi đã đúc mold, lớp mold hấp thụ nhiều hơn, thường phải hạ tần số.

## 4. Recipe: chương trình quét

Recipe CSAM lưu cài đặt cho **một tổ hợp sản phẩm (die, substrate, underfill) + giai đoạn (trước hay sau mold) + đầu dò**. Recipe được xác nhận bằng **mẫu chuẩn** có lỗi và không có lỗi đã biết, theo đúng tinh thần của J-STD-035.

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

### 4.1 Mẫu và định vị

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu giữ mẫu (strip, tray) | Theo carrier của sản phẩm | Mẫu phải phẳng, không nổi, không rung khi đầu dò chạy |
| Mặt quét | Mặt lưng die với flip chip chưa mold | Lật mẫu sai mặt là lỗi thao tác hay gặp |
| Vùng quét, danh sách unit | Theo bản đồ strip | Quét dư biên quanh die để thấy cả fillet |
| Thời gian ngâm trước khi quét | Đủ để bọt khí bám bề mặt thoát hết | Quét ngay khi vừa ngâm dễ có bọt bám |

### 4.2 Đầu dò và lấy nét

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tần số đầu dò | Cao nhất mà tiếng dội mặt cần soi vẫn rõ; xem mục 3.3 | Ghi số serial đầu dò vào recipe để không lắp nhầm |
| Tiêu cự | Theo độ sâu mặt cần soi và chiều dày die | Tiêu cự ngắn cho điểm nhỏ nhưng khoảng làm việc hẹp |
| Vị trí Z (lấy nét) | Chỉnh để tiếng dội mặt cần soi đạt cực đại trên A-scan | Mẫu cong hoặc khác chiều dày phải lấy nét lại |
| Căn vuông góc | Đầu dò vuông góc với mặt mẫu để tiếng dội mặt trên cực đại | Mẫu nghiêng làm tín hiệu yếu dần về một phía |

### 4.3 Pulser và receiver

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Gain | Tiếng dội mặt cần soi ở vùng dính tốt nằm giữa thang đo | Gain cao làm bão hòa: vùng tách lớp và vùng dính tốt trông giống nhau |
| Bộ lọc tín hiệu | Theo dải tần đầu dò | Lọc sai làm mất chi tiết |
| Năng lượng xung | Theo hãng máy | Đổi năng lượng xung làm đổi cả biên độ ảnh |

### 4.4 Gate

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Gate mặt trên (front surface) | Bật bám theo tiếng dội mặt trên | Bù cho strip cong, chiều cao không đều |
| Gate mặt die / underfill | Bao quanh tiếng dội mặt này, đủ hẹp để không dính lớp khác | Gate rộng quá lẫn tiếng dội bump, mặt dưới |
| Gate mặt underfill / substrate | Tương tự, nếu cần soi mặt dưới | Tín hiệu yếu hơn, cần gain riêng |
| Phán theo biên độ hay theo pha | Chọn riêng cho từng mặt phân cách (xem mục 3.1) | Kiểm tra pha và biên độ trên A-scan tại vài điểm trước khi tin ảnh |

### 4.5 Quét

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Bước quét (pixel) | Nhỏ hơn kích thước lỗi nhỏ nhất cần thấy, cỡ điểm hội tụ | Bước nhỏ hơn điểm hội tụ không làm ảnh rõ hơn, chỉ chậm hơn |
| Tốc độ quét | Theo hãng máy và bước quét | Quá nhanh làm ảnh sọc, mất tín hiệu |
| Hướng quét | Cố định | Đổi hướng quét làm ảnh lệch hàng khi gantry có rơ |

### 4.6 Phân tích và phán định

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Ngưỡng tách vùng lỗi | Đặt từ ảnh mẫu chuẩn có lỗi và không lỗi | Ngưỡng chỉ đúng với gain và đầu dò lúc xác nhận |
| Vùng phân tích | Toàn bộ vùng dưới die, chia riêng vùng bump, vùng góc, fillet | Rỗ sát bump nguy hiểm hơn rỗ ở vùng trống |
| Tiêu chí | Theo spec sản phẩm và khách hàng | Ví dụ: tổng diện tích rỗ, rỗ lớn nhất, rỗ nối hai bump, tách lớp ở mặt die |
| Lưu dữ liệu | Ảnh C-scan, A-scan tại điểm nghi ngờ, thông số máy | J-STD-035 yêu cầu ghi lại ảnh và thông số máy cuối cùng |

### Ví dụ thông số đã công bố

| Hạng mục | Giá trị trong nguồn |
|---|---|
| Dải tần cho ảnh dưới bề mặt (J-STD-035) | 10–200 MHz; chọn tần số cao nhất còn cho tín hiệu rõ |
| Đầu dò dùng trong một hệ thống so sánh (Sandia) | 15, 25, 30, 35, 50, 75 MHz cho linh kiện đúc nhựa |
| Soi bump flip chip, pitch 254 µm (nghiên cứu 2013) | Thử 50, 100, 230 MHz; tốt nhất 230 MHz, điểm hội tụ khoảng 32 µm, nước khử ion làm môi trường |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – giai đoạn (trước/sau mold) – tần số đầu dò*.
    - Mỗi recipe gắn với bộ mẫu chuẩn: có mẫu không lỗi, mẫu rỗ, mẫu tách lớp đã xác nhận bằng mặt cắt.
    - Chạy mẫu chuẩn đầu ca hoặc sau khi thay đầu dò, thay nước, bảo dưỡng.
    - Không đổi gain để "ảnh đẹp hơn" mà không chạy lại mẫu chuẩn.
    - Lưu A-scan tại điểm nghi ngờ cùng ảnh C-scan để người khác kiểm tra lại được.

## 5. Đọc ảnh và tránh ảnh giả

Theo J-STD-035, mỗi điểm bất thường trên C-scan nên được kiểm tra bằng A-scan, và khi cần thì xác nhận bằng phân tích vật lý. Những ảnh giả hay gặp:

| Ảnh giả | Trông như thế nào | Cách nhận ra |
|---|---|---|
| Bọt khí trên bề mặt mẫu | Đốm tròn sáng, đảo pha, giống rỗ | Xuất hiện ở cả gate mặt trên; đổi vị trí khi lắc mẫu hoặc quét lại |
| Gain bão hòa | Vùng dính tốt cũng sáng như vùng lỗi | Đỉnh A-scan bị cắt phẳng; hạ gain thì khác biệt hiện ra |
| Mất nét | Ảnh mờ, viền lỗi nhòe, tín hiệu yếu | Tiếng dội không đạt cực đại trên A-scan |
| Gate trượt do cong vênh | Một vùng của strip tối hoặc sáng bất thường | Xem A-scan ở vùng đó: tiếng dội nằm ngoài gate |
| Viền tối ở mép die | Mép die tối, khó đọc | Hiệu ứng mép; quét dư biên, so với mẫu chuẩn |
| Lớp phủ trên die | Đảo pha giả | Đối chiếu với mẫu chuẩn và mặt cắt |

**Về tiêu chí.** Với đánh giá độ nhạy ẩm, J-STD-020 đánh giá tách lớp bằng cách so ảnh **trước khi ngâm ẩm và sau reflow**, tính theo phần trăm diện tích. Một báo cáo của NASA/JPL trích tiêu chí của J-STD-020D cho package khung dẫn kim loại, ví dụ: không có tách lớp ở mặt hoạt động của die, và thay đổi không quá 10% ở một số vùng. Tiêu chí cho flip chip có underfill và tiêu chí xuất xưởng của từng sản phẩm phải lấy từ tiêu chuẩn hiện hành và spec của khách hàng, không suy từ ví dụ này.

## 6. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Nước | Nhiều bọt, đục, ảnh có đốm ngẫu nhiên | Thay nước, lọc, khử khí; dùng nước khử ion theo khuyến cáo |
| Nhiệt độ nước | Vị trí lấy nét và gate trôi trong ca | Giữ nhiệt độ nước ổn định; vận tốc âm trong nước đổi theo nhiệt độ |
| Đầu dò | Tín hiệu mẫu chuẩn yếu dần, ảnh mờ | Kiểm tra mặt thấu kính, không chạm tay; so với số liệu mẫu chuẩn |
| Gantry X/Y | Ảnh sọc, lệch hàng giữa hai chiều quét | Kiểm tra rơ, dây đai, encoder |
| Giá giữ mẫu | Mẫu nổi, rung, nghiêng | Kiểm tra kẹp, hút, mặt đỡ |
| Bộ thổi khô | Strip ra còn ướt | Kiểm tra khí, vòi thổi, thời gian sấy |
| Bể và đường ống | Cặn, rêu, hạt bẩn | Vệ sinh theo lịch |

!!! warning "An toàn khi bảo dưỡng"
    - Dừng máy và LOTO (cắt điện, khóa, treo thẻ; xả khí nén nếu máy có kẹp, hút bằng khí) trước khi thò tay vào vùng gantry, bể nước hay tháo đầu dò. Máy có nước gần thiết bị điện: lau khô nước tràn, kiểm tra nắp che, dây cáp và ổ cắm trước khi cấp điện lại.
    - Không bypass công tắc cửa hay nắp che để quan sát gantry chạy. Cần chạy thử khi mở cửa thì dùng chế độ bảo dưỡng tốc độ thấp do hãng cung cấp, theo quy định an toàn của nhà máy.
    - Đầu dò và thấu kính dễ hỏng: tháo lắp theo hướng dẫn của hãng, không chạm tay vào mặt thấu kính, tránh va đầu dò vào mẫu hoặc thành bể khi jog trục Z.

## 7. Lỗi thường gặp và nguyên nhân

![Ảnh C-scan: lỗi underfill và ảnh giả](h7-loi.svg)

| Lỗi trên ảnh | Dấu hiệu | Nguyên nhân hay gặp ở quy trình | Hướng xử lý |
|---|---|---|---|
| Rỗ rải rác quanh bump | Nhiều đốm nhỏ sáng giữa các bump | Cặn flux, ẩm, bọt trong keo | Xem lại khâu rửa flux, bake, xả bọt keo |
| Rỗ ở góc xa cạnh bơm | Vùng sáng ở góc đối diện cạnh bơm | Thiếu keo, chờ chảy chưa đủ, substrate nguội | Xem lại lượng keo, nhiệt độ, thời gian chờ |
| Rỗ ở chỗ hai dòng keo gặp nhau | Đường hoặc đốm sáng chạy chéo | Bơm kiểu L không đều, sai thời điểm lượt sau | Chỉnh đường bơm, thời gian chờ |
| Tách lớp mặt die | Vùng lớn đảo pha ở gate mặt die | Mặt die bẩn, bám dính kém, ứng suất khi sấy | Kiểm tra bề mặt die, profile sấy |
| Tách lớp mặt substrate | Vùng đảo pha ở gate mặt dưới | Solder mask bẩn, cặn flux, ẩm | Kiểm tra rửa flux, bake substrate |
| Nứt | Đường mảnh sáng | Ứng suất cơ, nhiệt | Phân tích phá hủy để xác nhận |

!!! warning "Trước khi kết luận lỗi quy trình"
    Ảnh CSAM xấu đi đột ngột trên mọi sản phẩm cùng lúc thường là do **máy** (nước, đầu dò, gain, nhiệt độ nước), không phải do quy trình. Chạy lại mẫu chuẩn trước. Nếu mẫu chuẩn vẫn cho kết quả như lúc xác nhận, khi đó mới quay về điều tra máy rửa flux, máy bơm underfill và lò sấy.

!!! note "Xử lý sự cố"
    Khi chính máy có vấn đề (A-scan mất tín hiệu, đốm giả do bọt khí, vùng ảnh đen, ảnh răng cưa, không về gốc), xem sổ tay [Xử lý lỗi máy CSAM](/ghi-chep/xu-ly-loi-csam/).

## Tài liệu tham khảo

- IPC/JEDEC, [J-STD-035: Acoustic Microscopy for Nonhermetic Encapsulated Electronic Components](https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/Test%20Methods/jstd035.pdf) (bản 1999; dải tần, chế độ quét, mẫu chuẩn, ghi nhận kết quả)
- IPC, [J-STD-035A (mục lục)](https://www.ipc.org/TOC/J-STD-035A_TOC.pdf)
- NASA NEPP / JPL, [Analysis of Plastic Parts Package Delamination](https://nepp.nasa.gov/DocUploads/A5EF85E4-08E0-47D7-92134336169C72F6/CSAM_FINAL_REPORT.pdf) (nguyên lý, trích tiêu chí J-STD-020D)
- Sandia National Laboratories, [Transducer and System Dependency of Scanning Acoustic Microscope Images for Plastic Encapsulated Microelectronics](https://www.osti.gov/servlets/purl/1115026) (đảo pha, đảo pha giả do lớp phủ die và bọt nước)
- Sensors (2013), [Defect Inspection of Flip Chip Solder Bumps Using an Ultrasonic Transducer](https://pmc.ncbi.nlm.nih.gov/articles/PMC3892821/) (50/100/230 MHz, điểm hội tụ, hiệu ứng mép)
- Semiconductor Engineering, [Failure Analysis Of Electronic Devices Using Scanning Acoustic Microscopy](https://semiengineering.com/failure-analysis-of-electronic-devices-using-scanning-acoustic-microscopy) (hệ số phản xạ, rỗ underfill flip chip, so với X-ray)
- Wikipedia, [Scanning acoustic microscope](https://en.wikipedia.org/wiki/Scanning_acoustic_microscope) (môi trường nước, độ nhạy với khe khí, đảo pha)
