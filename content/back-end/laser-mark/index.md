---
title: "Laser mark – khắc mã lên mặt mold: nông vừa đủ, rõ vừa đủ"
date: 2026-12-17
tags: [back-end, laser mark, EMC, galvo, f-theta, 2DID, truy xuất]
summary: Máy khắc laser trên line back-end làm gì, cấu tạo nguồn laser, gương galvo và thấu kính f-theta, cơ chế khắc trên EMC, chọn bước sóng theo độ dày mold, recipe, kiểm mã 2D, an toàn laser, bảo dưỡng và lỗi thường gặp.
draft: false
---
Sau khi [đúc khuôn](/back-end/molding/) và [gắn bi](/back-end/ball-mounter/), mỗi unit trên strip cần một dấu nhận dạng: logo, mã sản phẩm, mã lot, và ngày càng thường là một **mã 2D** để truy vết từng con chip. Dấu này được khắc bằng laser trực tiếp lên mặt [EMC](/material/emc/) (epoxy mold compound), khi các unit còn nằm chung trên strip, trước khi strip được dán lên khung và [cắt tách](/back-end/dicing/).

![Vị trí laser mark trong line](h0-vi-tri-line.svg)

Khắc laser nghe đơn giản, nhưng có hai giới hạn kéo về hai phía. Dấu phải **đủ rõ** để mắt người, camera kiểm tra và máy đọc mã ở khách hàng cuối đều đọc được. Nhưng nó cũng phải **đủ nông**: lớp mold phía trên die ngày càng mỏng, khắc quá tay là chạm tới die hoặc dây bên dưới.

Bài được viết từ các nguồn công khai ở cuối bài. Các con số chỉ để định hướng; thông số thật lấy theo hãng máy và spec của khách.

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ khắc](h1-chu-ky.svg)

1. **Nạp strip:** băng tải đưa strip vào, strip được giữ phẳng bằng kẹp hoặc hút chân không.
2. **Tìm vị trí:** camera chụp fiducial hoặc mép strip.
3. **Bù lệch:** máy tính độ lệch X, Y, góc xoay, và với dòng máy tốt hơn là cả độ co giãn của strip. Strip sau molding có thể cong và co lại một chút.
4. **Khắc:** gương galvo quét chùm laser qua từng unit theo nội dung đã lập trình (chữ, logo, mã 2D, số lot lấy từ hệ thống MES).
5. **Kiểm tra dấu:** camera sau khắc đọc mã 2D và so sánh ký tự (OCV, optical character verification). Unit nào không đạt bị ghi NG vào dữ liệu strip.
6. **Xuất strip** sang công đoạn sau, kèm bản đồ NG.

## 2. Cấu tạo máy

![Cấu tạo máy khắc laser](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Nguồn laser | Phát chùm xung. Loại thường gặp: fiber hoặc DPSS hồng ngoại gần, green (nhân đôi tần số, bước sóng còn một nửa) | Công suất tụt dần theo giờ chạy; nguồn fiber thường thay nguyên khối chứ ít khi sửa |
| Bộ mở rộng chùm | Làm to chùm trước khi vào galvo, giúp điểm hội tụ nhỏ hơn | Lệch trục làm điểm sáng méo |
| Đầu quét galvo | Hai gương quay quanh trục X và Y, lái chùm đi khắp vùng khắc | Gương bẩn; driver galvo trôi nhiệt khi chạy lâu |
| Thấu kính f-theta | Hội tụ chùm lên **mặt phẳng** làm việc; vị trí điểm sáng gần bằng f·θ, tuyến tính theo góc quay gương | Kính bảo vệ phía dưới bám khói và bụi EMC |
| Trục Z | Đưa đầu quét lên xuống để đặt tiêu cự đúng mặt EMC | Đổi độ dày package mà không chỉnh Z thì khắc mờ |
| Camera căn vị trí và camera kiểm tra | Đọc fiducial trước khi khắc; đọc mã và ký tự sau khi khắc | Đèn, độ sáng, calib tọa độ camera với tọa độ laser |
| Hút khói và lọc | Hút khói, bụi sinh ra khi EMC bị bóc | Lọc tắc thì khói bám lên kính, dấu mờ dần |
| Băng tải, bàn giữ | Giữ strip phẳng, đúng chỗ | Strip cong làm tiêu cự lệch theo vùng |
| Vỏ che, khóa liên động | Giữ tia laser bên trong máy | Không bao giờ bypass để quan sát |

**Đầu quét và thấu kính f-theta** là trái tim của máy. Gương galvo quay một góc thì điểm sáng di chuyển trên mặt phẳng làm việc. Thấu kính thường sẽ hội tụ chùm lên một mặt gần cầu, nên trên mặt phẳng làm việc càng ra mép trường quét điểm sáng càng to. Thấu kính quét của máy khắc giải quyết hai việc khác nhau: **trường phẳng** (flat-field) đưa điểm hội tụ về mặt phẳng để kích thước điểm sáng ổn định hơn trên cả trường quét, và **đặc tính f-theta** làm vị trí điểm sáng gần bằng tiêu cự nhân góc quay (f·θ), tức tuyến tính theo góc gương. Thấu kính f-theta dùng cho khắc thường được thiết kế đạt cả hai, nhưng ở mép trường quét điểm sáng vẫn có thể to hơn và méo hơn ở giữa một chút, nên vẫn cần hiệu chỉnh trường quét (mục 4.3).

Một số máy dùng một nguồn laser công suất lớn chia cho hai đầu quét để khắc hai vùng cùng lúc, tăng năng suất.

## 3. Nguyên lý: khắc trên EMC

![Khắc trên mold dày và mold mỏng](h3-nguyen-ly.svg)

EMC màu đen nhờ một lượng nhỏ muội carbon (carbon black) làm chất tạo màu, trong nền epoxy chứa nhiều chất độn silica (một sáng chế về EMC ghi chất độn từ 60 % khối lượng trở lên). Chùm laser hồng ngoại gần bị EMC hấp thụ tốt. Nhựa ở bề mặt bị bóc đi, biến lớp mold đen thành bột màu xám trắng. Dấu nhìn thấy được là nhờ **tương phản** giữa rãnh sáng và nền đen.

Độ sâu khắc thì phụ thuộc vào độ dày lớp mold phía trên die:

| Trường hợp | Độ sâu điển hình (theo tài liệu của một hãng laser và một sáng chế) | Laser hay dùng |
|---|---|---|
| Mold dày | khoảng 30–50 µm | Hồng ngoại gần (fiber hoặc DPSS, ví dụ Nd:YAG) |
| Mold mỏng (bộ nhớ xếp chồng nhiều die, package mỏng; lớp mold có thể dưới 100 µm) | khoảng 10 µm hoặc ít hơn | Green, do nền epoxy hấp thụ bước sóng này mạnh hơn nên khắc được nông mà vẫn rõ |

**Dạng chùm tia** cũng ảnh hưởng tới dấu. Chùm Gaussian (laser fiber thường cho dạng này) sáng mạnh ở giữa và yếu dần ra mép, nên mép nét chuyển dần và tâm nét khắc sâu hơn mép. Chùm flat-top có cường độ gần như đều trên cả tiết diện, cho mép nét sắc hơn; hãng laser giới thiệu dạng chùm này cho khắc nông vì không có tâm cường độ cao gây tổn thương nhiệt. Với mold mỏng, độ sâu đều hơn nghĩa là ít điểm khắc sâu bất thường, tức ít rủi ro chạm die hơn.

Laser còn được dùng ở nhiều chỗ khác trong back-end: khắc mặt sau wafer, khắc substrate, nắp kim loại, nắp ceramic. Mỗi vật liệu có bước sóng và cửa sổ thông số riêng. Bài này chỉ nói về khắc trên EMC của strip.

## 4. Recipe

### 4.1 Nội dung khắc

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nội dung | Logo, mã sản phẩm, mã lot, ngày tuần, mã 2D | Phần thay đổi theo lot phải lấy tự động từ hệ thống, không gõ tay |
| Font, chiều cao ký tự | Theo bản vẽ marking của khách | Ký tự quá nhỏ so với điểm sáng sẽ bị dính nét |
| Kích thước ô mã 2D | Theo spec của khách; ô càng nhỏ thì điểm sáng càng phải nhỏ | Theo một bài của hãng laser, ô mã trên substrate có thể nhỏ tới 125 µm, khi đó điểm sáng phải nhỏ hơn hẳn 100 µm |
| Vị trí trên unit | Theo bản vẽ, cách mép và cách vùng cắt | Dấu không được nằm trên đường cắt |
| Bản đồ unit | Theo layout strip | Unit đã bị đánh NG ở công đoạn trước có thể khắc ký hiệu riêng hoặc bỏ qua, tùy khách |

### 4.2 Thông số laser

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Công suất (hoặc dòng bơm) | Bắt đầu thấp, tăng dần tới khi đạt tương phản | Công suất thực tế tụt theo tuổi nguồn; đo định kỳ tại mặt khắc |
| Tần số xung | Theo khuyến nghị nguồn laser | Tần số cao: năng lượng mỗi xung thấp, nét mịn và nông. Tần số thấp: xung mạnh, nét sâu và thô |
| Tốc độ quét | Cân với công suất | Chậm quá thì cháy, khắc sâu; nhanh quá thì mờ |
| Số lần quét | 1, tăng khi cần sâu hơn | Quét nhiều lần dễ kiểm soát độ sâu hơn là tăng công suất |
| Khoảng cách đường tô (hatch) | Nhỏ hơn đường kính điểm sáng một chút | Rộng quá thì nét bị sọc; hẹp quá thì quá nhiệt |

### 4.3 Tiêu cự và căn chỉnh

![Tiêu cự và trường quét](h4-tieu-cu.svg)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ cao Z | Theo độ dày package + kết quả khắc mẫu bậc thang | Mỗi model có độ dày khác nhau thì Z khác nhau |
| Bù vị trí bằng camera | Bật cho mọi strip | Tắt bù là dấu lệch dần theo độ cong và co giãn của strip |
| Tỷ lệ, méo trường quét | Hiệu chỉnh khi lắp máy hoặc thay thấu kính | Khắc một hình vuông mẫu, đo kích thước thật, máy tính hệ số bù |
| Offset camera và laser | Hiệu chỉnh định kỳ | Sai offset là dấu lệch đều trên mọi unit |

### 4.4 Kiểm tra sau khắc

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Ngưỡng điểm mã 2D | Theo spec khách | Đọc được chưa chắc đã đạt điểm; khách thường yêu cầu một mức điểm tối thiểu |
| OCV ký tự | So với ảnh mẫu đã duyệt | Ảnh mẫu phải chụp trên dấu đạt, không lấy dấu đầu tiên vừa khắc |
| Xử lý unit lỗi | Ghi NG vào bản đồ strip | Không khắc lại lên unit đã khắc (dấu chồng) |

!!! note "Quản lý recipe (gợi ý)"
    Tách recipe thành hai phần: phần nội dung (theo sản phẩm, do kỹ sư sản phẩm duyệt) và phần thông số laser, Z (theo độ dày package, do kỹ sư thiết bị duyệt). Khi đổi lot EMC hoặc đổi nhà cung cấp EMC, khắc lại mẫu và đo độ sâu dù recipe không đổi, vì EMC khác nhau hấp thụ laser khác nhau.

## 5. Kiểm tra chất lượng dấu

### 5.1 Mã 2D

![Chấm điểm mã 2D](h6-ma-2d.svg)

Mã 2D khắc trực tiếp lên bề mặt sản phẩm gọi là DPM (direct part mark). Chất lượng mã được chấm theo phương pháp trong ISO/IEC 29158, dựa trên phương pháp chấm mã 2D của ISO/IEC 15415 và điều chỉnh cho mã khắc trực tiếp (cách chiếu sáng, các thông số đo). Các thông số FSE hay gặp trên báo cáo của máy kiểm tra:

- **Tương phản ô:** ô khắc và nền có đủ khác nhau không. Tụt khi công suất yếu, lệch tiêu cự, kính bẩn.
- **Độ đều của ô (modulation):** các ô sáng có sáng đều không. Tụt khi chùm không đều hoặc strip cong.
- **Hỏng mẫu cố định:** viền và các ô định vị của mã có bị khuyết không.
- **Kích thước ô:** ô bị phình khi năng lượng dư, các ô dính vào nhau.

### 5.2 Các lỗi dấu thường gặp

![Các lỗi dấu](h5-loi-mark.svg)

### 5.3 Độ sâu

Độ sâu không nhìn được bằng mắt. Đo bằng kính hiển vi đo sâu hoặc máy đo biên dạng trên mẫu, mỗi khi đổi recipe, đổi lot EMC, hoặc sau khi thay nguồn laser. Với package mold mỏng, có thể cần kiểm thêm bằng cắt mặt cắt (cross-section) để chắc chắn còn đủ lớp mold phía trên die; tần suất theo yêu cầu của khách.

## 6. An toàn laser

Nguồn laser dùng để khắc thường thuộc **Class 4** theo IEC 60825-1, mức nguy hiểm cao nhất: tia trực tiếp hay phản xạ đều có thể gây hại mắt, bỏng da và cháy. Máy hoàn chỉnh có thể được xếp **Class 1** vì nguồn Class 4 được đặt trong vỏ che kín có khóa liên động, với điều kiện vỏ che giữ được tia bên trong ở mọi trạng thái sử dụng bình thường. Hướng dẫn của cơ quan y tế Thụy Sĩ (FOPH) cũng nhấn mạnh chỉ máy khắc được che kín hoàn toàn mới xếp Class 1.

Điều đó có nghĩa là an toàn của người đứng cạnh máy phụ thuộc hoàn toàn vào vỏ che và khóa liên động:

- Không bypass khóa cửa để "xem tia khắc" hay để căn chỉnh.
- Khi bảo dưỡng cần mở vỏ có nguồn laser hoạt động: chỉ người được đào tạo, đúng kính bảo hộ cho đúng bước sóng, theo quy trình của hãng và nhà máy.
- Kính bảo hộ laser được định mức theo bước sóng (mật độ quang OD ghi trên kính): kính cho hồng ngoại thường không đủ bảo vệ với bước sóng green và ngược lại. Kiểm nhãn kính trước khi dùng.
- Khói khắc EMC có bụi mịn và sản phẩm phân hủy nhựa; khói khắc có thể chứa chất độc nên hút khói hiệu quả là bắt buộc (FOPH). Hệ hút khói phải chạy khi khắc; thay lọc theo quy định, mang găng và khẩu trang khi thay.

!!! warning "Tắt laser không có nghĩa là hết nguy hiểm"
    Làm LOTO cho cả nguồn laser và nguồn điện của máy theo quy trình. Phần chung về LOTO và cô lập năng lượng xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

## 7. Bảo dưỡng

![Bảo dưỡng](h7-bao-duong.svg)

| Việc | Vì sao | Dấu hiệu cần làm sớm |
|---|---|---|
| Lau kính bảo vệ và thấu kính bằng dung dịch, giấy lau quang học | Khói và bụi EMC bám lên kính, hấp thụ năng lượng | Dấu mờ dần, mờ không đều theo vùng |
| Thay lọc hút khói | Lọc tắc thì khói không được hút đi, bám lại vào kính và strip | Lưu lượng hút giảm, có vệt khói trên strip |
| Đo công suất laser tại mặt khắc | Nguồn laser yếu dần theo giờ chạy | Phải tăng công suất trong recipe mới đạt tương phản cũ |
| Kiểm tiêu cự bằng mẫu bậc thang Z | Xác định độ cao cho nét nhỏ và rõ nhất | Sau khi tháo lắp quang học, sau va chạm |
| Hiệu chỉnh tỷ lệ và méo trường quét | Giữ kích thước và vị trí đúng trên toàn vùng | Dấu đúng ở giữa nhưng lệch ở mép |
| Hiệu chỉnh offset camera và laser | Giữ dấu đúng vị trí trên unit | Mọi unit lệch cùng một hướng |
| Kiểm khóa liên động, EMG | An toàn | Định kỳ theo lịch an toàn |

## 8. Lỗi thường gặp

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Dấu mờ, tương phản thấp | Kính bẩn; lọc khói tắc; công suất tụt; lệch tiêu cự; lot EMC khác | Lau kính, kiểm hút khói, đo công suất, khắc mẫu Z; khắc thử trên mẫu EMC cũ để tách lỗi vật liệu |
| Dấu mờ ở một vùng của strip | Strip cong; bàn hút không đều; điểm sáng to ở mép trường quét | Kiểm độ phẳng strip và chân không; kiểm hiệu chỉnh trường quét |
| Cháy, quá sâu, mép nét nâu | Năng lượng dư; tốc độ chậm; quét nhiều lần | Giảm công suất hoặc tăng tốc độ; đo lại độ sâu |
| Dấu lệch vị trí | Camera nhận fiducial sai; offset camera-laser trôi; strip co giãn | Lau fiducial, kiểm đèn; hiệu chỉnh offset; bật bù co giãn |
| Lệch tăng dần khi chạy lâu | Trôi nhiệt của galvo | Hiệu chỉnh sau khi máy chạy ổn định nhiệt; báo hãng nếu vượt giới hạn |
| Mã 2D đọc được nhưng điểm thấp | Ô phình hoặc mờ; ánh sáng camera kiểm tra không đúng | Chỉnh năng lượng; kiểm đèn và góc chiếu của camera |
| Thiếu nét, đứt nét | Bụi, khói che tia; nguồn laser bỏ xung | Lau kính, kiểm hút khói; xem log nguồn laser |
| Khắc chồng | Strip đã khắc bị chạy lại | Kiểm dữ liệu strip và quy trình rework |
| Nội dung sai (lot, ngày) | Gõ tay; liên kết MES lỗi | Khóa nhập tay; kiểm giao tiếp với hệ thống |
| Laser không bắn, báo lỗi nguồn | Khóa liên động mở; nhiệt nguồn cao; mất làm mát | Kiểm cửa và khóa; kiểm quạt hoặc chiller; xem log nguồn |

!!! warning "Đừng tăng công suất để chữa mọi chuyện"
    Dấu mờ do kính bẩn mà tăng công suất thì sẽ khắc sâu hơn khi lau kính xong, và với mold mỏng điều đó có thể chạm die. Tìm nguyên nhân trước, rồi mới chỉnh recipe.

## Tài liệu tham khảo

- Semiconductor Digest (Solid State Technology), [Laser marking meets diverse challenges in fab and packaging](https://sst.semiconductor-digest.com/?p=73555)
- Coherent, [SmartProtect – Shallow Laser Marking for Memory Chips and Other Thin Substrates](https://www.coherent.com/resources/solution-brief/marking/machines-and-systems/laser-cutting/8/smartprotect-shallow-laser-marking-for-memory-chips-sb.pdf)
- Coherent, [Laser processing in semiconductor advanced packaging (back-end)](https://www.coherent.com/blog/semiconductors-beol.html)
- USPTO, [Semiconductor package and method for marking a semiconductor package (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12685179)
- USPTO, [Epoxy resin composition for semiconductor encapsulation, cured product thereof, and semiconductor device (US 8963344)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8963344) (chất độn silica, carbon black làm chất tạo màu)
- RP Photonics, [Scanning Lenses](https://rp-photonics.com/scanning_lenses.html)
- ISO, [ISO/IEC 29158:2025 – Bar code symbol quality test specification – Direct part mark (DPM)](https://www.iso.org/standard/87123.html)
- IEC, [IEC 60825-1 Safety of laser products (preview)](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec60825-1%7Bed3.0%7Db.pdf)
- Swiss Federal Office of Public Health (FOPH), [Material processing with lasers: laser engraving, laser welding, laser cutting, laser cleaning](https://www.bag.admin.ch/dam/en/sd-web/PdQu50QLo1Xz/2025_Faktenblatt-Materialbearbeitung%20mit%20Laser_EN.pdf)
