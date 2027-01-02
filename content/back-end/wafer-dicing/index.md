---
title: "Wafer Dicing – cắt wafer thành die bằng lưỡi, laser và stealth dicing"
date: 2027-01-03
tags: [wafer dicing, die singulation, blade dicing, stealth dicing, laser grooving, plasma dicing, low-k, chipping, back-end]
summary: Wafer dicing tách wafer đã mài thành từng die mà vẫn giữ die trên tape và ring frame. Bài này đi qua chu kỳ máy cắt lưỡi, street, kerf và hai loại mẻ mép, các kiểu cắt single, step, bevel, laser grooving cho low-k, laser ablation, stealth dicing và plasma dicing, thông số quan trọng, lỗi thường gặp và những gì FSE ở line chip attach cần soi trên die trước khi chỉnh máy gắp.
draft: false
---
Sau [Back Grinding](/back-end/back-grinding/), wafer mỏng được dán lên dicing tape căng trên ring frame. Bước kế tiếp là **wafer dicing** (còn gọi die singulation): cắt wafer theo các dải trống giữa các die để mỗi die thành một mảnh riêng, nhưng vẫn nằm đúng chỗ trên tape để máy gắp lấy ra theo [wafer map](/back-end/wafer-map/).

Bài này khác bài [Dicing](/back-end/dicing/) trên site. Bài đó nói về cắt **strip đã đóng gói** (EMC + substrate) thành từng package ở cuối line. Ở đây vật liệu là **wafer silicon** với lớp mạch mỏng và giòn ở mặt trên, nên lỗi chính là mẻ mép, bong lớp mạch và độ bền die.

![Vị trí của wafer dicing trong chuỗi](w0-vi-tri.svg)

Có bốn họ phương pháp: cắt bằng **lưỡi kim cương**, cắt bằng **laser đốt bay vật liệu** (ablation), **stealth dicing** (laser tạo lớp biến tính bên trong rồi giãn tape) và **plasma dicing** (khắc khô qua mask). Lưỡi vẫn là cách phổ biến nhất; ba cách còn lại xuất hiện khi wafer quá mỏng, lớp mạch quá yếu, hoặc street quá hẹp. Mô tả dưới đây ở mức nguyên lý chung của loại máy, không theo một hãng.

## 1. Một chu kỳ cắt wafer bằng lưỡi

1. **Nạp frame.** Cassette chứa các ring frame đã dán wafer. Tay gắp kéo frame ra, đưa lên chuck table; chuck gốm xốp hút chân không qua tape.
2. **Căn chỉnh.** Camera tìm mẫu nhận dạng trên wafer, máy xoay bàn để street song song trục cắt, rồi tính vị trí từng đường theo bước die (index).
3. **Cắt kênh 1.** Lưỡi quay nhanh, hạ tới độ sâu cắt; bàn chạy qua dưới lưỡi theo từng street. Vòi phun nước làm mát lưỡi và cuốn mạt Si.
4. **Kerf check.** Sau một số đường, camera soi vết cắt: vị trí so với tâm street, bề rộng kerf, mẻ mép. Máy có thể tự bù lệch vị trí.
5. **Xoay bàn 90°, cắt kênh 2.**
6. **Rửa và quay khô** trên spinner.
7. **Trả frame** về cassette. Nếu là tape UV, frame đi sang bộ chiếu UV trước khi gắp.

Theo Wikipedia, lưỡi cắt wafer quay khoảng 30.000 vòng/phút và được làm mát bằng nước DI; street thường rộng khoảng 75 µm. Trang Dicing saw ghi lưỡi cắt wafer Si dày khoảng 20–35 µm (trang đó chưa dẫn nguồn cho con số này). Đây là cỡ số để hình dung, không phải giá trị cài đặt cho một sản phẩm.

## 2. Cấu tạo

| Khối | Bộ phận | Việc nó làm | Hay hỏng hoặc lệch ở đâu |
|---|---|---|---|
| Nạp, tháo | Cassette, tay gắp frame | Đưa frame ra vào | Frame cong kẹt ray, tape chùng chạm mép |
| Chuck table | Mặt gốm xốp hút chân không | Giữ tape và wafer phẳng | Lỗ xốp bít, mặt chuck có mạt Si làm wafer cấn |
| Spindle | Trục quay lưỡi tốc độ cao | Quay lưỡi, ăn xuống theo Z | Rung, nóng, độ đảo của flange |
| Lưỡi và flange | Lưỡi mỏng (thường có hub khi cắt wafer), flange kẹp | Cắt | Mòn, mẻ lưỡi, lắp lệch, flange bẩn |
| Đo chiều cao lưỡi | Cảm biến tiếp xúc hoặc quang | Biết mép lưỡi đang ở đâu để đặt độ sâu cắt | Đo sai thì cắt đứt tape hoặc cắt không hết |
| Vòi nước | Vòi làm mát lưỡi, vòi phun vùng cắt | Làm mát, cuốn mạt | Tắc, lệch hướng làm lưỡi rung và mẻ tăng |
| Camera | Camera căn chỉnh, kerf check | Tìm street, soi vết cắt | Đèn, nét, nhận nhầm rãnh laser với kerf |
| Nước cắt | Nước DI, bộ hòa CO2 | Giảm tĩnh điện trên wafer | Điện trở nước trôi khỏi dải |
| Rửa | Spinner | Rửa mạt Si, quay khô | Mạt Si còn bám trên bump |
| Máy hai spindle | Hai trục Z1, Z2 đối diện | Cắt hai đường cùng lúc, hoặc step cut | Hai lưỡi lệch tâm nhau |

Máy laser grooving, laser ablation và stealth dicing thay spindle bằng đầu laser và hệ quang, thêm bộ phủ và rửa lớp bảo vệ (với ablation) hoặc máy giãn tape đi kèm (với stealth). Phần nước cắt, CO2 và điện trở nước đã có trong bài [Dicing](/back-end/dicing/), mục 3.3, và bài [Vật tư cắt tách](/material/vat-tu-cat-tach/), mục 5; phần lưỡi, tape và ring frame ở các mục 2–4 của bài vật tư.

## 3. Street, kerf và mẻ mép

![Street, kerf và hai loại mẻ mép](w1-street-kerf.svg)

Bốn khái niệm phải tách rõ khi đọc spec hay báo cáo lỗi:

- **Street** (scribe line): dải trống giữa hai die, chừa sẵn từ thiết kế cho đường cắt. Trong street thường có TEG (cấu trúc đo kiểm của fab) và dấu căn chỉnh.
- **Kerf**: vết vật liệu bị lưỡi hay laser lấy đi. Kerf phải nằm gọn trong street, còn dư cho sai lệch vị trí và mẻ mép.
- **Mẻ mặt trên** (front-side/top-side chipping): mẻ ở mép trên, phía có mạch. Seal ring là vành bảo vệ bao quanh mạch, nên mẻ lan tới gần seal ring đáng lo hơn mẻ nằm gọn trong street.
- **Mẻ mặt sau** (backside chipping): mẻ ở mép dưới, sát tape. Không nhìn thấy khi soi từ trên; phải lật die hoặc soi qua tape.

Một tài liệu xử lý sự cố của một nhà sản xuất máy cắt (lưu trên trang nanofab của UCSB) tách nguyên nhân hai loại mẻ khá rõ. Mẻ mặt trên đến từ hạt kim cương thô, nồng độ hạt, rung lưỡi hoặc spindle, die xê dịch trên tape và dòng nước. Mẻ mặt sau đến từ bán kính mép lưỡi và rung do nước; cách xử lý được nêu là cắt vào tape ít nhất 0,001 inch (khoảng 25 µm), dùng lưỡi mỏng nhất có thể, giảm và chỉnh lại dòng nước.

Cũng tài liệu đó có một mẹo khoanh vùng đáng nhớ: nếu mẻ nhiều ở **một bên** kerf, tháo lưỡi, lắp lại xoay 180° trên flange. Mẻ vẫn ở bên cũ thì nguyên nhân không nằm ở lưỡi mà ở vòi nước, cách dán tape hoặc độ vuông góc giữa spindle và trục X. Kerf **rộng hơn bề dày lưỡi** thường do spindle không vuông góc với trục X hoặc độ đảo trục của chỗ lắp lưỡi; xem bài [đo độ đảo và độ đồng trục](/ghi-chep/do-dao-dong-truc/).

## 4. Các cách cắt bằng lưỡi

![Bốn cách cắt wafer bằng lưỡi](w2-cach-cat.svg)

Theo trang tổng quan phương pháp cắt của một nhà sản xuất máy:

| Cách cắt | Làm thế nào | Dùng khi |
|---|---|---|
| Full cut | Cắt hết chiều dày wafer, ăn vào tape | Cách cơ bản, máy nào cũng làm được |
| Half cut | Cắt rãnh tới giữa chiều dày | Bước đầu của DBG (cắt trước, mài sau) |
| Dual cut | Máy hai spindle cắt hai đường cùng lúc | Tăng năng suất |
| Step cut | Hai lưỡi, một lưỡi cắt nông phần lớp mạch, lưỡi kia cắt phần Si bên dưới | Mỗi lưỡi tối ưu cho một lớp, chất lượng mép tốt hơn |
| Bevel cut | Biến thể của step cut, lưỡi đầu có mép chữ V | Vát mép die ngay khi cắt, tăng độ bền die |

### 4.1 Wafer mỏng: mẻ mặt sau tăng

Một trang ứng dụng của một nhà sản xuất máy cắt cho thấy mẻ mặt sau có xu hướng tăng khi wafer càng mỏng. Họ thử trên wafer dày 25 µm đã dry polish: lưỡi hạt #2000 (cỡ thường dùng cho wafer dày chuẩn) để lại mẻ mặt sau lớn, còn lưỡi #4800 (hạt mịn hơn nhiều) giảm mẻ rõ rệt. Đổi lại:

- Lưỡi hạt rất mịn cắt với lực nhỏ, nên lớp màng và TEG trên mặt wafer dễ làm **đóng lưỡi** (clogging), rồi đóng lưỡi lại làm mẻ mặt sau xấu đi. Step cut thường giải quyết được chuyện này.
- Với wafer mỏng, lượng vật liệu bị bóc quá ít nên tải lên lưỡi thấp, lưỡi mất khả năng tự lộ hạt mới. Nhà sản xuất đó khuyên nâng tải bằng cách chỉnh điều kiện cắt (ví dụ tốc độ bàn) để giữ tải ổn định.
- Khi step cut, lưỡi Z2 có thể chạm màng hay TEG và hỏng mép, rồi gây mẻ mặt sau. Vì vậy có chức năng kerf check chỉ cho Z2 cắt một đoạn ngắn rồi đo.

Cỡ hạt, tốc độ bàn và tốc độ spindle liên quan chặt với nhau; đổi một thông số thì phải xem lại hai thông số kia. Quy tắc chung cho lưỡi: hạt mịn hơn thì mép đẹp hơn nhưng dễ đóng lưỡi; chất kết dính mềm hơn thì tự lộ hạt nhanh nhưng mòn nhanh (xem bảng trong bài [Vật tư cắt tách](/material/vat-tu-cat-tach/), mục 4).

### 4.2 Low-k và street nhiều kim loại: laser grooving trước, lưỡi sau

Chip logic đời mới dùng lớp điện môi **low-k** giữa các lớp dây đồng. Lớp này có độ bền cơ học thấp; theo trang ứng dụng của một nhà sản xuất máy, cắt lưỡi thông thường dễ làm **bong lớp low-k**. Cách làm phổ biến là dùng laser bóc lớp mạch trong street trước, rồi mới cắt lưỡi:

- Laser tạo **hai rãnh** dọc hai mép kerf (kiểu π, theo sau là step cut) hoặc một rãnh rộng (kiểu ω, theo sau là cắt một lần), bóc hết lớp mạch và low-k ở chỗ lưỡi sẽ đi qua.
- Lưỡi sau đó chỉ cắt Si, không còn chạm lớp yếu ở mép.
- Camera kerf check thông thường đôi khi nhận nhầm rãnh laser với kerf; nhà sản xuất đó có riêng chức năng nhận dạng rãnh laser.

Laser grooving không tự động hết lỗi. Một bài tại hội nghị IEMT 2014 của một nhóm kỹ sư WLCSP ở Malaysia ghi nhận: cắt lưỡi gây bong và mẻ ở TEG low-k và lớp silicon nitride; còn laser grooving có thể gây bong lớp, và vách rãnh laser có lỗ rỗng, giòn do vật liệu nóng chảy đông lại (recast). Kết quả họ công bố sau khi tối ưu:

| Thay đổi | Trước | Sau |
|---|---|---|
| Đổi thấu kính phân cực thẳng sang phân cực tròn | Bong lớp 1050 PPM | 249 PPM |
| Chỉnh kiểu tia (hai lượt tia hẹp, một lượt tia rộng) | Độ sâu lỗ rỗng ở vách khoảng 32 µm | Khoảng 21 µm |
| Tối ưu chung | Bong, mẻ mặt trên (top 3 lỗi AOI) 3500 PPM | Dưới 1000 PPM |
| Lưỡi nồng độ kim cương thấp hơn | Lưỡi mòn ít, dễ đóng lưỡi | Lưỡi mòn nhiều hơn nhưng đều, ít phải dressing thêm |

Đây là số của một sản phẩm trong một nhà máy, chỉ cho thấy hướng chỉnh và cỡ cải thiện.

## 5. Laser ablation: cắt hết bằng laser

Laser ablation dùng xung laser làm nóng chảy và bay hơi vật liệu dọc street; với wafer mỏng có thể cắt hết chiều dày (full cut). Mạt vật liệu bay lên có thể rơi lại trên mặt mạch, nên mặt wafer được phủ trước một lớp bảo vệ tan trong nước (PVA), rửa đi cùng mạt bằng nước DI sau khi cắt.

Một bài kỹ thuật năm 2024 trên Semiconductor Engineering so sánh laser ablation với cắt lưỡi trên wafer 50 µm (có thử thêm 30 µm và 75 µm), cho rằng cắt lưỡi đang gần giới hạn ở khoảng 50 µm:

| Chỉ tiêu | Lưỡi | Laser ablation |
|---|---|---|
| Kerf | 27 µm | 15,4 µm |
| Mẻ mặt trên | 6,2 µm | 2,3 µm |
| Mẻ mặt dưới | 24,3 µm | 13,8 µm |
| Thời gian mỗi wafer | Khoảng 25 phút | 3–5 phút |
| Độ bền mặt trên (uốn 3 điểm) | 829 MPa | 159 MPa chưa tối ưu, 290 MPa đã tối ưu |
| Độ bền mặt dưới | 824 MPa | 429 MPa chưa tối ưu, 877 MPa đã tối ưu |
| Chi phí vận hành | Mốc so sánh | Khoảng 2–3 lần (tape, PVA, hao mòn đầu laser) |

Điểm đáng chú ý là **độ bền mặt trên** của die cắt laser thấp hơn nhiều so với cắt lưỡi, kể cả sau khi tối ưu. Bài đó mô tả lớp Si đa tinh thể và vô định hình đông lại ở vách die, vảy đông lớn khi tốc độ bàn chậm, và vết cháy trên wafer 30 µm; vết cháy giảm khi chỉnh thời gian và tốc độ quay lúc phủ PVA.

Độ dài xung ảnh hưởng mạnh. Một nghiên cứu năm 2017 trên Applied Physics A về cắt wafer Si mỏng bằng laser xung cực ngắn cho thấy, ở phần kết quả, độ bền mặt trước của die cắt bằng laser nano giây chỉ khoảng 390 MPa, laser femto giây khoảng 930 MPa, còn cưa lưỡi khoảng 1130 MPa. Nhóm tác giả cũng nêu lưỡi khó tự mài sắc khi wafer từ khoảng 100 µm trở xuống.

## 6. Stealth dicing: tạo lớp biến tính bên trong, rồi giãn tape

![Ba bước của stealth dicing](w3-stealth.svg)

Nguyên lý theo trang công nghệ của nhà sản xuất nguồn laser cho phương pháp này:

1. Chiếu laser có **bước sóng xuyên qua vật liệu**, hội tụ **bên trong** wafer, tạo một lớp biến tính gọi là lớp SD. Wikipedia ghi laser xung Nd:YAG 1064 nm, vùng khuyết tật rộng khoảng 10 µm, tần số khoảng 100 kHz, wafer chạy khoảng 1 m/s.
2. Vết nứt lan từ lớp SD về phía hai mặt wafer. Wafer dày cần nhiều lớp SD chồng theo chiều dày để các vết nứt nối nhau.
3. **Giãn tape** đều ra mọi phía. Lực kéo làm vết nứt chạy hết ra hai mặt và die tách ra.

Lớp SD có bốn kiểu: vết nứt không ra mặt nào, ra mặt trên (half-cut), ra mặt dưới, hoặc ra cả hai (full-cut). Điều kiện tối ưu phụ thuộc chiều dày wafer, hình dạng die và việc có màng kim loại hay không.

Nhà sản xuất nêu các ưu điểm: quá trình khô hoàn toàn, **không mất kerf**, không mẻ, độ bền uốn cao. Nhà sản xuất gắn việc không mất kerf với tăng số die tốt trên wafer. Wikipedia cũng ghi phương pháp này không cần chất làm mát, ít mạt và mất kerf ít hơn cưa.

Giới hạn thì các nguồn độc lập nói rõ hơn:

- **Độ sâu hội tụ phải đúng.** Một phân tích năm 2008 trên wafer 50 µm cho thấy hội tụ quá nông thì laser bị hấp thụ cả ở bề mặt khi sóng xung nhiệt lan tới, tạo lớp biến tính kèm đốt bề mặt; hội tụ ngay bề mặt thì đốt mạnh, sinh mạt và ảnh hưởng nhiệt tới mạch.
- **Kim loại trong street cản laser.** Một sáng chế về stealth dicing mô tả: pad TEG và dấu căn trong street chặn tia chiếu từ mặt trước nên lớp biến tính không hình thành đúng; độ bền không đều làm vết nứt đi vòng qua pad, đường cắt lượn; kim loại bị xé có thể để lại **sợi dẫn điện** ở mép, gây chập. Cách của sáng chế là gom TEG và dấu căn về một bên street và chiếu laser từ mặt sau.
- **Vách die có lỗ rỗng nhỏ.** Nghiên cứu năm 2023 trên Micro and Nano Systems Letters (cùng nghiên cứu đã dẫn ở bài Back Grinding) đo lỗ rỗng khoảng 1 µm, bước 3 µm dọc lớp SD, và độ bền uốn ba điểm của die SDBG chỉ khoảng 290–350 MPa, thấp hơn cắt lưỡi và plasma trong cùng thí nghiệm.
- **Die attach film (DAF) phải tách riêng.** Lớp SD chỉ tách Si; DAF dán mặt sau vẫn liền. Một bài IMAPS 2022 của một nhà sản xuất tape mô tả quy trình SDBG: tạo lớp SD, mài, dán tape có DAF, bóc tape mài, **giãn ở nhiệt độ thấp** (−15 °C trong thử nghiệm) để DAF đứt theo die, rồi co nhiệt để tape lấy lại độ căng ở vành ngoài. Với tape cũ, tape không căng lại sau co nhiệt, khe giữa die chỉ còn khoảng 2 µm và DAF tách không hết; tape cải tiến giữ được khe khoảng 35 µm.

Khi wafer phải mỏng dưới khoảng 50 µm, stealth dicing thường được làm **trước** khi mài (SDBG); trình tự đó đã có trong bài [Back Grinding](/back-end/back-grinding/), mục 6.

## 7. Plasma dicing: khắc mọi street cùng lúc

Plasma dicing khắc khô Si trong street bằng plasma gốc flo. Một trang giải đáp về tách die của một nhà sản xuất thiết bị plasma mô tả trình tự: phủ và nung photoresist, mở ra ở street; khắc street bằng DRIE; bóc mask; làm sạch. Trong nghiên cứu năm 2023 nói trên, nhóm tác giả phủ khoảng 15 µm photoresist, khắc theo kiểu Bosch (xen kẽ bước khắc và bước phủ thụ động nên vách có dạng vỏ sò), rồi mài mặt sau để tách die (PDBG).

Theo một bài tổng quan năm 2022 của một nhà sản xuất thiết bị khắc:

- Không có hư hại cơ học hay vùng ảnh hưởng nhiệt, nên die **bền hơn** die cắt lưỡi hay laser. Trong nghiên cứu 2023, die 100 µm cắt plasma đạt khoảng 1584 MPa so với 1023 MPa của cắt lưỡi.
- Mọi street được khắc **song song**, không phải cắt từng đường; vượt qua một ngưỡng kích thước die và chiều dày wafer thì nhanh hơn các cách khác.
- Street hẹp hơn vì không bị giới hạn bởi bề dày lưỡi hay cỡ điểm laser; die không bắt buộc phải là hình chữ nhật.
- Chỉ sinh sản phẩm phụ dạng khí nên mặt wafer sạch, có lợi cho hybrid bonding.

Đổi lại là thêm bước quang khắc và làm sạch (xem bài [Photolithography](/back-end/quang-khac/) để hiểu bước phủ resist, phơi sáng). Các nguồn ở trên không nêu cụ thể cách xử lý TEG, kim loại trong street hay kim loại mặt sau khi cắt plasma; gặp sản phẩm cắt plasma thì hỏi kỹ sư quy trình bên khách.

## 8. So sánh bốn phương pháp

![Mép die sau bốn phương pháp](w4-mep-cat.svg)

| | Lưỡi | Laser ablation | Stealth | Plasma |
|---|---|---|---|---|
| Lấy vật liệu bằng | Hạt kim cương cào | Nóng chảy, bay hơi | Không lấy, tạo lớp biến tính rồi tách | Khắc hóa học khô |
| Kerf | Theo bề dày lưỡi | Hẹp hơn lưỡi | Gần như bằng không | Theo mở mask, có thể rất hẹp |
| Nước | Có, nước DI và CO2 | Rửa lớp PVA | Không | Không (có bước làm sạch) |
| Dấu trên mép die | Mẻ trên, mẻ dưới, vết cắt | Lớp đông lại, vết cháy | Lớp SD có lỗ rỗng | Vách vỏ sò |
| Điểm yếu chính | Wafer mỏng, low-k | Độ bền mặt trên, chi phí | Kim loại trong street, DAF | Thêm bước mask |
| FSE ở line sau cần soi | Mẻ mặt sau, mạt Si trên bump | Mạt đông, cặn PVA | Die chưa tách hết, sợi kim loại ở mép | Cặn resist |

Các số độ bền ở mục 5–7 đến từ những thí nghiệm khác nhau, chiều dày và cách đo khác nhau, nên **không so trực tiếp số của nguồn này với nguồn kia**; chỉ so trong cùng một nghiên cứu.

## 9. Thông số quan trọng

| Thông số | Ý nghĩa | Ảnh hưởng tới line sau |
|---|---|---|
| Vị trí kerf so với tâm street | Lệch bao nhiêu µm | Cắt lẹm vào seal ring, die lệch tâm so với map |
| Bề rộng kerf | So với bề dày lưỡi hay spec | Kerf rộng bất thường là dấu hiệu rung, lệch trục |
| Mẻ mặt trên, mặt sau | Kích thước mẻ lớn nhất, khoảng cách tới seal ring | Nứt die khi gắp, khi reflow, khi chịu nhiệt |
| Độ sâu cắt vào tape | Ăn vào tape bao nhiêu | Cắt không hết thì die dính nhau; cắt đứt tape thì die bay |
| Độ bền die | Đo bằng uốn ba điểm hoặc tương đương | Die nứt khi ejector đẩy |
| Độ sạch | Mạt Si, mạt đông laser, cặn PVA, cặn resist | Non-wet ở bump, hạt dưới die |
| Khe giữa die sau giãn (stealth) | Die đã tách hết chưa | Gắp kéo theo die bên cạnh, DAF dính liền |
| Tĩnh điện | Điện trở nước cắt | Hỏng mạch nhạy ESD, bụi bám |

## 10. Lỗi thường gặp và cách khoanh vùng

Bảng dưới tổng hợp từ tài liệu xử lý sự cố ở mục 3 và các nguồn ở trên, viết lại ở mức nguyên lý chung:

| Hiện tượng | Nguyên nhân có thể | Kiểm gì trước | Xử lý |
|---|---|---|---|
| Mẻ mặt trên tăng | Hạt thô, lưỡi mòn hoặc đóng lưỡi, rung flange, vòi nước lệch, die xê dịch trên tape | Lịch sử thay lưỡi và dressing; soi flange; vị trí vòi | Dressing hoặc thay lưỡi; làm sạch flange; chỉnh vòi; xem độ bám tape |
| Mẻ mặt sau tăng | Cắt chưa đủ sâu vào tape, lưỡi dày, mép lưỡi tròn, rung do nước, wafer mỏng hơn lô trước | Độ sâu cắt thực tế; chiều dày wafer trên phiếu lô | Kiểm chiều cao lưỡi, độ sâu cắt; báo kỹ sư quy trình nếu cần đổi lưỡi hạt mịn hoặc step cut |
| Mẻ nhiều ở một bên kerf | Vòi nước, tape, spindle không vuông góc trục X | Lắp lưỡi xoay 180°: mẻ có đổi bên không | Lỗi không theo lưỡi thì kiểm vòi, tape, độ vuông góc |
| Kerf rộng hơn bề dày lưỡi | Spindle lệch góc, độ đảo chỗ lắp lưỡi | Đo độ đảo flange; soi kerf ở nhiều vị trí | Làm sạch, lắp lại flange; báo kỹ sư hãng nếu trục lệch |
| Đường cắt không thẳng, lượn | Tỉ lệ độ lộ lưỡi trên bề dày lưỡi lớn, tải quá cao, flange hỏng | Độ lộ lưỡi; tốc độ bàn | Giảm độ lộ lưỡi, giảm tốc độ bàn theo khuyến cáo |
| Lưỡi mòn nhanh hoặc vỡ lưỡi | Chất kết dính mềm, tốc độ bàn cao, flange hỏng, cắt không đủ sâu vào tape | Tốc độ bàn; tình trạng flange | Về công thức khuyến cáo; thay flange hỏng |
| Die bay khỏi tape | Tape bám yếu, nước áp lực cao, die nhỏ | Loại tape, thời gian từ dán tới cắt | Đổi tape bám chặt hơn theo spec; chỉnh nước |
| Bong lớp mạch ở mép (low-k) | Lưỡi chạm trực tiếp lớp low-k; rãnh laser lệch, không đủ rộng | Soi mép dưới kính hiển vi; ảnh kerf check | Báo kỹ sư quy trình xem laser grooving; kiểm nhận dạng rãnh |
| Kerf check báo lệch giả | Camera nhận nhầm rãnh laser với kerf | Ảnh kerf check | Dùng đúng chế độ nhận dạng rãnh laser |
| Mạt đông, vết cháy (laser) | Lớp PVA mỏng, phủ không đều; tốc độ bàn chậm | Điều kiện phủ; soi sau rửa | Theo khuyến cáo phủ và công suất của hãng |
| Die chưa tách sau giãn (stealth) | Lớp SD không hình thành ở chỗ có kim loại; tape không đủ căng; DAF chưa đứt | Soi đường cắt qua chỗ có TEG; khe giữa die | Báo kỹ sư quy trình; kiểm nhiệt độ và hành trình giãn |
| Sợi kim loại ở mép die | Kim loại trong street bị xé thay vì bị cắt | Soi mép ở vị trí TEG | Báo kỹ sư quy trình; nguy cơ chập |

Câu hỏi khoanh vùng nhanh nhất với máy cắt wafer thường là: **lỗi đi theo lưỡi (spindle nào, lưỡi mới hay cũ), theo vị trí trên wafer (tâm, mép, gần TEG), hay theo lô wafer (chiều dày, loại tape)**. Cách tách theo vị trí, thời gian và máy ở bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

## 11. Áp dụng cho FSE ở line chip attach

Ở line flip chip, wafer tới Wafer Feeder của [Flip Chip Mounter](/back-end/flip-chip-mounter/) đã cắt xong. Nhiều lỗi ở mounter thật ra bắt đầu từ bước cắt:

| Dấu hiệu ở line mình | Có thể bắt nguồn từ dicing khi | Cách kiểm |
|---|---|---|
| Die nứt khi ejector đẩy, tăng ở một lô | Mẻ mặt sau lớn, hoặc lô đó đổi phương pháp cắt | Lật vài die, soi mép mặt sau; hỏi lô đó cắt bằng gì |
| Gắp một die kéo theo die bên cạnh | Die chưa tách hết (stealth chưa giãn đủ, cắt chưa hết chiều dày), DAF liền | Soi khe giữa die dưới kính hiển vi, nhất là ở vùng gần TEG |
| Camera nhận dạng die lỗi ở vài hàng | Kerf lệch làm cạnh die lệch, mạt Si trên mặt die | So vị trí lỗi với một street cụ thể |
| Non-wet, hạt lạ ở bump | Mạt Si, mạt đông laser hoặc cặn PVA không rửa hết | Soi bump dưới kính hiển vi trước khi gắn |
| Die bị thiếu hoặc sai so với map | Die bay khi cắt; map không khớp gốc tọa độ | Đối chiếu vị trí trống với map; xem bài [wafer map](/back-end/wafer-map/) |
| Chập điện sau gắn ở die mép TEG | Sợi kim loại ở mép die | Soi mép die ở vị trí có TEG |

Checklist khi nhận wafer đã cắt cho sản phẩm mới hoặc khi đổi nguồn:

- Phương pháp cắt là gì (lưỡi, step cut, laser grooving + lưỡi, laser, stealth, plasma), có đổi so với lô đã chạy ổn không.
- Có DAF ở mặt sau không; nếu có, DAF đã tách theo die chưa.
- Tape UV hay không UV; đã chiếu UV chưa, chiếu lúc nào (bài [Vật tư cắt tách](/material/vat-tu-cat-tach/), mục 2).
- Soi vài die ở tâm và ở mép wafer, cả mặt trên và mặt sau: mẻ mép so với spec của khách, khoảng cách tới seal ring.
- Với wafer stealth dicing: khe giữa die đều, không có vùng die còn dính nhau, tape ở vành ngoài còn căng.
- Bump sạch, không có mạt hay cặn ở chân bump.
- Chạy lại thử tách die khi đổi phương pháp cắt hoặc chiều dày, như bài [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) đã nhắc.

Khi gặp nứt hoặc mẻ die lặp lại, ba câu hỏi nên đặt cho bên cắt hoặc khách trước khi chỉnh ejector:

1. Lô lỗi cắt bằng phương pháp nào, máy nào, spindle nào, lưỡi đã cắt được bao lâu?
2. Kết quả soi mẻ mặt sau của lô đó (không chỉ mặt trên) là bao nhiêu so với spec?
3. Lô lỗi có đổi tape, đổi chiều dày wafer hay đổi điều kiện cắt không?

!!! warning "An toàn khi làm việc gần máy cắt wafer"
    Lưỡi quay hàng chục nghìn vòng/phút, có nước và điện trong cùng khoang, bàn và tay gắp chuyển động tự động. Chỉ thao tác theo quy trình của khách và của hãng: khóa năng lượng (LOTO) trước khi mở nắp khoang cắt hay thay lưỡi, chờ spindle dừng hẳn, không bypass interlock nắp. Máy laser grooving, ablation và stealth có nguồn laser công suất cao bên trong vỏ che: không mở vỏ hay tháo tấm che quang khi chưa khóa năng lượng, không nhìn vào đường tia. Lưỡi mới và lưỡi gãy rất sắc: cầm bằng hộp hoặc dụng cụ, không dùng tay trần.

## 12. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Việc định kỳ | Vì sao |
|---|---|---|
| Lưỡi | Theo dõi độ mòn và số mét cắt; dressing khi đóng lưỡi hoặc sau khi thay | Lưỡi đóng hoặc mòn là nguyên nhân mẻ hàng đầu |
| Flange, chỗ lắp lưỡi | Làm sạch, kiểm độ đảo khi thay lưỡi | Flange bẩn làm lưỡi rung, mẻ một bên |
| Đo chiều cao lưỡi | Kiểm đo chiều cao sau khi thay lưỡi, lau cảm biến | Sai chiều cao là sai độ sâu cắt cả lô |
| Vòi nước | Kiểm hướng, thông tắc, lưu lượng | Vòi lệch làm lưỡi nóng và rung |
| Chuck table | Vệ sinh mặt gốm xốp, kiểm chân không | Mạt Si dưới tape làm wafer cấn, nứt |
| Camera | Lau ống kính, kiểm đèn, kiểm nhận dạng kerf | Kerf check sai thì bù vị trí sai |
| Nước cắt | Điện trở nước, bộ CO2, lọc | Xem bài [Dicing Utilities](/back-end/tien-ich/) |
| Đầu laser (máy laser) | Lau cửa sổ quang, kiểm công suất ra | Bẩn quang làm giảm năng lượng tới wafer |
| Bộ phủ PVA (máy ablation) | Vệ sinh đầu phủ, kiểm độ dày lớp phủ | Lớp phủ mỏng thì mạt bám lên mạch |
| Máy giãn tape (stealth) | Kiểm nhiệt độ bàn lạnh, hành trình nâng, bộ co nhiệt | Giãn không đủ thì die chưa tách |

Chu kỳ cụ thể theo khuyến cáo của hãng máy và quy định của khách.

## 13. Liên hệ với các công đoạn khác

- **Wafer Sort và wafer map.** Map do wafer sort tạo phải đi theo wafer qua bước cắt mà không đổi hướng hay gốc tọa độ. Die bay khi cắt phải được ghi lại để máy gắp không đi tìm die không còn ở đó.
- **Back Grinding.** Cắt sau mài, DBG hay SDBG quyết định chung độ bền die và độ mẻ mặt sau.
- **Flip Chip Mounter.** Mẻ mặt sau, khe giữa die, DAF và độ sạch bump quyết định thông số ejector và tỉ lệ nhặt hụt.
- **Dicing package.** Cùng nguyên lý lưỡi kim cương và nước CO2 với bài [Dicing](/back-end/dicing/), nhưng vật liệu, lưỡi và kiểu lỗi khác hẳn.

!!! note "Đọc thêm"
    - [Back Grinding – mài mỏng wafer, dán tape bảo vệ và giảm ứng suất](/back-end/back-grinding/) – DBG và SDBG, độ bền die
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/) – lưỡi, tape UV, nước cắt
    - [Dicing – cắt strip thành từng package](/back-end/dicing/) – cắt package ở cuối line
    - [Wafer map – đọc bản đồ die, từ file đến hình mẫu lỗi](/back-end/wafer-map/)
    - [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) – khi die nứt lúc tách khỏi băng
    - [Kiểm tra độ đảo và độ đồng trục: từ đồng hồ so đến spindle máy dicing](/ghi-chep/do-dao-dong-truc/)

## Tài liệu tham khảo

- Wikipedia, [Die singulation](https://en.wikipedia.org/wiki/Die_singulation)
- Wikipedia, [Dicing saw](https://en.wikipedia.org/wiki/Dicing_saw)
- DISCO, [Dicing methods (basic)](https://disco.co.jp/eg/solution/library/dicing/basic.html)
- DISCO, [Dicing thin wafers](https://disco.co.jp/eg/solution/apexp/dicing/dicing_thin.html)
- DISCO, [Low-k film removal by laser grooving](https://disco.co.jp/eg/solution/library/laser/low_k.html)
- DISCO, [Laser grooving kerf check](https://disco.co.jp/eg/solution/library/dicing/laser_grooving.html)
- UCSB Nanofab (tài liệu của ADT), [Dicing Troubleshooting](https://wiki.nanofab.ucsb.edu/w/images/6/6b/ADT-Troubleshooting.pdf)
- UCSB Nanofab (tài liệu của ADT), [Dicing Blade Seminar, Part 1](https://wiki.nanofab.ucsb.edu/w/images/f/f0/ADT-Blade-Part1.pdf)
- IEMT 2014, L. K. Meng, Y. T. Chee, Y. Prasetyo, [Methodology to Improve the Die Singulation Quality for Low-k and High TEG Saw Street Wafer](https://ewh.ieee.org/r10/malaysia/cpmt/IEMT2014/Technical%20Paper/oral%20paper/IEMT2014-P033.pdf)
- Semiconductor Engineering, [Laser Ablation Dicing Revolutionizes Ultra-Thin Wafer Saws Beyond The Capability Of Blade Dicing](https://semiengineering.com/laser-ablation-dicing-revolutionizes-ultra-thin-wafer-saws-beyond-the-capability-of-blade-dicing)
- Applied Physics A, M. Domke và cộng sự, [Ultrafast-laser dicing of thin silicon wafers: strategies to improve front- and backside breaking strength](https://link.springer.com/article/10.1007/s00339-017-1374-7)
- Hamamatsu Photonics, [Stealth dicing technology](https://www.hamamatsu.com/eu/en/product/lasers/laser-related-products/stealth-dicing-technology.html)
- Journal of Advanced Mechanical Design, Systems, and Manufacturing, E. Ohmura và cộng sự, [Analysis of Processing Mechanism in Stealth Dicing of Ultra Thin Silicon Wafer](https://www.jstage.jst.go.jp/article/jamdsm/2/4/2_4_540/_article/-char/en)
- Justia Patents, US7892949, [Semiconductor device manufacturing method comprising a metal pattern and laser modified regions in a cutting region](https://patents.justia.com/patent/7892949)
- IMAPS 2022, W. Iwaya và cộng sự, [Development of all new structure of Dicing Die Attach Film (DDAF) for Stealth Dicing and Cool Expansion processes](https://imapsource.org/api/v1/articles/74636-development-of-all-new-structure-of-dicing-die-attach-film-ddaf-for-stealth-dicing-and-cool-expansion-processes.pdf)
- Micro and Nano Systems Letters, K. Kim và cộng sự, [Plasma dicing before grinding process for highly reliable singulation of low-profile and large die sizes in advanced packages](https://link.springer.com/article/10.1186/s40486-023-00183-w)
- Semiconductor Engineering (KLA), [Plasma Dicing 101: The Basics](https://semiengineering.com/plasma-dicing-101-the-basics/)
- CORIAL (Plasma-Therm), [Wafer Singulation FAQ](https://corial.plasmatherm.com/en/blog/wafer-singulation-faq)
