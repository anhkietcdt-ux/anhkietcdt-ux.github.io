---
title: "Bản đồ vật tư và facility theo từng công đoạn back-end"
date: 2026-12-21
tags: [material, vật tư tiêu hao, facility, N2, CDA, DI water, bảo quản, flip chip, back-end]
summary: Mỗi công đoạn của line flip chip cần gì ngoài cái máy - vật tư tiêu hao, phụ tùng thay theo chu kỳ, khí, nước, khí thải, tủ đông, tủ khô. Bài đi lần lượt 12 công đoạn theo Product Flow, mỗi công đoạn một bảng, kèm các yêu cầu facility chung của cả line.
draft: false
order: 1
---
Một cái máy đã buyoff xong vẫn chưa chạy được hàng nếu thiếu thứ đi kèm: kem hàn chưa rã đông, nitơ chưa đủ sạch, nước DI chưa đạt điện trở, tủ đông chưa có báo động. Rất nhiều lỗi "của máy" trên line thực ra bắt đầu từ vật tư hoặc facility.

Bài này là **bản đồ tổng**: đi theo [Product Flow](/back-end/) của line flip chip, mỗi công đoạn ghi rõ phải chuẩn bị gì. Các vật liệu quan trọng có bài chuyên sâu riêng trong mục Material.

Bài viết theo nguyên lý chung, **không theo vật liệu hay máy của một hãng cụ thể**. Con số trong bài là ví dụ lấy từ datasheet và tài liệu công khai. Khi chạy thật, luôn lấy theo datasheet của đúng vật liệu, spec của khách hàng và hướng dẫn của hãng máy.

## 1. Bốn nhóm cần chuẩn bị

![Bốn nhóm cần chuẩn bị cho một công đoạn](m1-bon-nhom.svg)

| Nhóm | Là gì | Ai thường quản lý |
|---|---|---|
| **Vật tư tiêu hao** | Đi vào sản phẩm hoặc mất đi theo từng strip: kem hàn, flux, keo, EMC, bi hàn, tape | Kỹ sư process, kho vật tư |
| **Thay theo chu kỳ** | Mòn theo số lần, giờ chạy hoặc mét cắt: stencil, lưỡi gạt, nozzle, kim bơm, lưỡi cắt, lọc | Kỹ sư thiết bị, FSE |
| **Facility** | Nhà máy cấp tới đầu vào của máy: điện, N2, CDA, chân không, nước DI, nước làm mát, khí thải | Bộ phận facility |
| **Bảo quản và thời gian** | Điều kiện trước khi dùng: tủ đông, tủ lạnh, tủ khô, thời gian rã đông, hạn dùng sau khi mở | Kho, process, sản xuất |

Nhóm thứ tư hay bị bỏ sót nhất vì nó nằm ngoài máy, ngoài phòng sạch và không có alarm trên màn hình. Nhưng vật liệu hỏng từ tủ lạnh thì máy chỉnh thế nào cũng không cứu được.

## 2. Ma trận tổng

![Mỗi công đoạn cần nhóm vật tư và facility nào](m0-ma-tran.svg)

Cột "hạn dùng theo giờ" là những vật liệu có **đồng hồ chạy** từ lúc lấy ra khỏi bao bì hay tủ lạnh: kem hàn trên stencil, underfill sau rã đông, EMC sau rã đông, substrate sau khi mở túi chống ẩm. Đây là chỗ cần nhãn ghi giờ và người chịu trách nhiệm.

## 3. Từng công đoạn

### 3.1 Bare Substrate – nhận và chuẩn bị substrate

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư | Strip substrate đúng mã, đúng lô | Substrate là vật liệu hữu cơ, hút ẩm |
| Bảo quản | Túi chống ẩm (MBB) có hút ẩm và thẻ chỉ thị độ ẩm; tủ khô sau khi mở | Theo IPC/JEDEC J-STD-033, bảo quản trong tủ khô ≤ 5% RH được coi tương đương với túi kín |
| Xử lý | Sấy (bake) khi quá thời gian ngoài môi trường hoặc thẻ ẩm báo đỏ | J-STD-033 có nhiều mức sấy (125 °C, 90 °C, 40 °C ở ≤ 5% RH); thời gian theo độ dày và mức MSL. Với substrate, lấy theo spec của nhà cung cấp substrate |
| Facility | Tủ khô hoặc tủ N2; lò sấy có ghi nhiệt độ | Sấy quá lâu ở nhiệt độ cao có thể làm bề mặt pad kém hàn |

Hơi ẩm trong substrate là nguồn gây void và bong lớp ở reflow, underfill cure và molding. Vì vậy công đoạn đầu line ảnh hưởng tới lỗi ở cuối line.

### 3.2 Solder Paste Printing

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Kem hàn đúng hợp kim và cỡ hạt; giấy lau stencil; dung môi lau | Cỡ hạt chọn theo độ mở nhỏ nhất của stencil |
| Thay theo chu kỳ | Stencil (theo số lần in, kiểm tra căng lưới); lưỡi gạt; giấy lau dạng cuộn | Lưỡi gạt mẻ, cong gây in thiếu theo vệt |
| Bảo quản | Tủ lạnh, thường dưới 10 °C (một datasheet ghi 3–8 °C); rã đông tự nhiên ít nhất 2 giờ, hũ lớn 4 giờ trở lên, không mở nắp khi còn lạnh | Xem [Kem hàn và flux](/material/kem-han-flux/) và [Printer](/back-end/printer/) |
| Môi trường | Nhiệt độ và độ ẩm phòng ổn định | Một datasheet ghi thời gian sống trên stencil hơn 8 giờ ở 30–45% RH, nhưng chỉ khoảng 4 giờ ở 45–75% RH |
| Facility | CDA cho kẹp, xi lanh; chân không bàn giữ strip | CDA có hơi nước, dầu làm bẩn stencil và bề mặt in |

### 3.3 Flip Chip Attach

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Flux nhúng (dip flux) đúng loại cho bump và cách rửa; wafer đã cắt trên tape và khung | Flux no-clean dùng quá nhiều vẫn để lại cặn |
| Thay theo chu kỳ | Nozzle, collet gắp die; kim đẩy (ejector needle); dao gạt khay flux | Kim đẩy mòn hoặc cong làm nứt die khi tách |
| Bảo quản | Wafer có bump trong tủ N2 hoặc tủ khô, tránh oxy hóa mũ hàn; flux theo datasheet | Lỗi non-wet tăng dần theo thời gian wafer nằm chờ là dấu hiệu oxy hóa (xem [Wafer Bumping](/back-end/bumping/)) |
| Hạn dùng theo giờ | Flux trên khay khô dần | Thay theo giờ, không chỉ châm thêm |
| Facility | CDA, chân không ổn định | Chân không yếu làm rơi die, đặt lệch |

### 3.4 Reflow

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Facility chính | **Nitơ** đủ lưu lượng và đủ sạch | Ví dụ đã công bố: O2 trong lò dưới 40–50 ppm cho bump trụ đồng (xem [Reflow Oven](/back-end/reflow-oven/)) |
| Facility | Hút khí thải (khói flux); nước làm mát nếu lò dùng | Ống thải đọng flux làm giảm lưu lượng hút |
| Thay theo chu kỳ | Bộ thu flux, lọc; dụng cụ đo profile (board đo, thermocouple) | Bộ thu flux đầy làm flux nhỏ giọt lên strip |
| Kiểm tra | Máy đo O2 trong lò; lưu lượng N2 | Mở cửa bảo dưỡng xong phải chờ O2 về ngưỡng |

![Độ tinh khiết N2 và O2 còn lại](m2-n2-o2.svg)

Nguồn N2 thường được ghi theo độ tinh khiết. Một nhà sản xuất máy tạo nitơ ghi quy đổi: 99,9% tương ứng 1.000 ppm O2, 99,99% là 100 ppm, 99,999% là 10 ppm. Nếu lò cần dưới 50 ppm thì nguồn 99,99% là không đủ, dù lưu lượng có lớn tới đâu.

### 3.5 Deflux

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Dung dịch rửa đúng loại flux; hóa chất bù nồng độ | Theo dõi nồng độ định kỳ; dung dịch cũ rửa kém dù máy vẫn chạy |
| Facility chính | **Nước DI** cho tráng cuối; theo dõi điện trở suất | Không có chuẩn chung; ý kiến chuyên gia dao động từ khoảng 1 MΩ·cm tối thiểu tới khoảng 18 MΩ·cm với hệ thống mới (xem [Deflux](/back-end/deflux/)) |
| Facility | Hút khí thải (hơi hóa chất); thoát nước thải hóa chất; CDA cho dao gió sấy | Nước thải có hóa chất phải về đúng đường xử lý |
| Thay theo chu kỳ | Hạt nhựa trao đổi ion, lọc nước, lọc dung dịch | Điện trở nước tụt là dấu hiệu cần thay hạt nhựa |

### 3.6 Underfill & Cure

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Underfill dạng syringe | Một datasheet: bảo quản -40 °C, 274 ngày; dùng trong 24 giờ ở 25 °C sau rã đông; không đông lại |
| Bảo quản | **Tủ đông -40 °C** có báo động và ghi nhiệt độ; khu rã đông | Xem bài [Underfill epoxy](/material/underfill-epoxy/) |
| Thay theo chu kỳ | Kim bơm hoặc chi tiết van jet; ống nối; vật tư vệ sinh van | Keo đóng rắn trong van nếu để máy nóng lâu không bơm |
| Facility | CDA ổn định cho van; chân không và nhiệt bàn; lò cure có hút khí thải, có thể dùng N2 | Áp CDA dao động làm lượng keo dao động |

### 3.7 Molding

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | EMC dạng viên (hoặc bột, hạt tùy kiểu máy); film tách khuôn nếu dùng | EMC đúng mã theo BOM; ghi lô vào dữ liệu đúc |
| Bảo quản | Tủ lạnh cho EMC; rã đông trong túi kín trước khi mở | Một nghiên cứu ghi EMC trữ ở khoảng 5 °C rồi để ở nhiệt độ phòng một thời gian (floor life) trước khi đúc |
| Hạn dùng theo giờ | Floor life sau rã đông | Một nghiên cứu thấy 16 giờ rã đông đã đủ để EMC về nhiệt độ phòng (23 ± 3 °C) và floor life có thể kéo dài tới 48 giờ cho trường hợp của họ; phải tự xác nhận cho vật liệu của mình |
| Thay theo chu kỳ | Vật liệu làm sạch khuôn (tấm hoặc viên melamine), chất phục hồi tách khuôn | Làm sạch theo số shot; vết ố trên khuôn gây dính và lỗi ngoại quan |
| Facility | Chân không khuôn; hút khí thải; điện công suất lớn cho gia nhiệt | Xem [Molding](/back-end/molding/) |

### 3.8 Ball Attach

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Bi hàn đúng hợp kim và đường kính; flux gắn bi | Flux rửa nước hoặc no-clean; đổi loại là đổi cả bước rửa phía sau |
| Bảo quản | Bi hàn trong lọ kín, không lắc; tủ N2 hoặc tủ khô | Một datasheet ghi hạn dùng 1 năm khi bảo quản trong lọ kín chống tĩnh điện, không bị xóc |
| Thay theo chu kỳ | Đầu pin chấm flux hoặc stencil flux; mặt nạ đặt bi (ball mask); nozzle | Lỗ mask bẩn làm thiếu bi, thừa bi |
| Facility | N2 cho reflow bi; CDA; hút khí thải; nước DI nếu có bước rửa flux | Xem [Ball Mounter](/back-end/ball-mounter/) |

### 3.9 Laser Marking

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư | Gần như không có vật tư đi vào sản phẩm | |
| Thay theo chu kỳ | Lọc của hệ hút khói; kính bảo vệ thấu kính | Lọc tắc thì khói bám lên kính, dấu mờ dần |
| Facility | **Hút khói và bụi** khi khắc EMC; điện; nước làm mát nếu nguồn laser cần | Thay lọc mang găng và khẩu trang (xem [Laser mark](/back-end/laser-mark/)) |

### 3.10 Tape Mount

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư tiêu hao | Tape cắt tách (UV hoặc không UV) đúng độ bám | Đổi nhà cung cấp tape phải đánh giá lại cả dicing và gắp |
| Thay theo chu kỳ | Ring frame (vệ sinh, kiểm cong vênh); dao cắt tape; đèn UV | Ring frame cong làm lệch khi cắt |
| Bảo quản | Theo datasheet tape; tránh ánh sáng | Tape UV để lâu ngoài sáng hoặc quá hạn có thể giảm độ bám |
| Facility | CDA, chân không bàn dán | Xem [Package mount](/back-end/package-mount/) |

### 3.11 Dicing

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Thay theo chu kỳ | **Lưỡi cắt** đúng loại chất kết dính và cỡ hạt kim cương cho vật liệu strip | Thay theo chiều dài cắt; cắt mẫu kiểm sau mỗi lần thay lưỡi |
| Vật tư tiêu hao | **CO2** (bình hoặc nguồn tổng) cho bộ bơm CO2; lọc của hệ tái chế nước | Hết CO2 thì điện trở nước tăng, tĩnh điện tăng |
| Facility chính | **Nước DI** có CO2, điện trở theo spec (ví dụ dải 0,5–1,0 MΩ·cm); nước làm mát | Ghi log liên tục; trôi ra ngoài dải là dừng (xem [Dicing Utilities](/back-end/tien-ich/)) |
| Facility | CDA khô, sạch cho spindle khí; chân không bàn; thoát nước có bùn cắt | CDA ẩm hoặc có dầu làm hỏng spindle |

### 3.12 Final Inspection và đóng gói

| Nhóm | Cần chuẩn bị | Lưu ý |
|---|---|---|
| Vật tư | Khay (tray) hoặc tape and reel; túi chống ẩm, gói hút ẩm, thẻ chỉ thị độ ẩm | Theo J-STD-033 cho linh kiện nhạy ẩm |
| Bảo quản | Tủ khô cho hàng chờ đóng túi | Đồng hồ floor life của package bắt đầu chạy khi ra khỏi môi trường khô |
| Facility | CDA cho máy hàn túi chân không; ESD cho khu vực | |

## 4. Facility chung cho cả line

| Hạng mục | Yêu cầu thường gặp | Ghi chú |
|---|---|---|
| **Phòng sạch** | Đóng gói, lắp ráp và test thường làm trong phòng sạch ISO 7 hoặc ISO 8 | Fab front-end cần sạch hơn nhiều (ISO 4–6) |
| **Nhiệt độ, độ ẩm** | Ổn định; độ ẩm ảnh hưởng thẳng tới kem hàn và vật liệu hút ẩm | Ghi log liên tục, có báo động |
| **CDA** | Khô, không dầu, không bụi | ISO 8573-1 phân loại khí nén theo hạt, nước, dầu; ngành bán dẫn thường đòi mức cao nhất (Class 0) cho cả ba |
| **N2** | Độ tinh khiết theo nhu cầu O2 của lò | Nguồn bình, bồn lỏng hoặc máy tạo N2 tại chỗ |
| **Nước DI** | Điện trở suất theo từng điểm dùng | Deflux cần nước rất sạch; dicing cần nước có CO2 để giảm điện trở |
| **Khí thải** | Hút cho reflow, deflux, cure, molding, laser, ball attach | Có đo lưu lượng hoặc áp âm tại máy |
| **ESD** | Sàn, bàn, vòng đeo tay, quần áo theo chương trình ESD của nhà máy | Nước DI cắt không có CO2 cũng là nguồn tĩnh điện |
| **Điện** | Ổn định; UPS cho tủ đông, máy tính điều khiển | Mất điện tủ đông -40 °C nhiều giờ là mất cả lô underfill |

!!! tip "Con số CDA cụ thể"
    Theo một nhà sản xuất máy nén khí, ISO 8573-1 ghi chất lượng khí nén bằng ba chữ số: hạt, nước, dầu. Ví dụ Class 1.2.1 nghĩa là hạt class 1, nước class 2 (điểm sương áp suất −40 °C), dầu class 1. Máy sấy kiểu lạnh chỉ tới khoảng +3 °C điểm sương; muốn −40 °C phải dùng máy sấy hấp phụ. Luôn lấy yêu cầu CDA từ tài liệu lắp đặt của hãng máy.

## 5. Checklist cho FSE khi lắp máy hoặc mở line

**Trước khi đưa máy vào:**

- Đối chiếu bảng yêu cầu utility của hãng máy với điểm cấp của nhà máy: áp, lưu lượng, cỡ ống, kiểu đầu nối của CDA, N2, chân không, nước, khí thải, điện.
- Đo thực tế tại đầu vào máy, không tin số ở trạm tổng: áp CDA khi các máy khác cùng chạy, điểm sương, O2 của N2, điện trở nước DI.
- Hỏi trước nhà máy có tủ đông, tủ lạnh, tủ khô, tủ N2 đủ chỗ cho vật tư của công đoạn chưa.

**Khi chạy thử và buyoff:**

- Dùng đúng vật tư sản xuất, đúng lô, đã bảo quản đúng. Buyoff bằng vật tư sai điều kiện thì con số [Cpk](/chat-luong/cpk-buyoff-may/) không có ý nghĩa.
- Ghi lô vật tư vào báo cáo buyoff.

**Khi xử lý lỗi:**

- Hỏi về vật tư trước khi đụng vào máy: lô mới không, rã đông bao lâu, mở bao lâu, đổi nhà cung cấp không.
- Tách lỗi theo lô vật tư và theo thời gian vật tư nằm ngoài tủ. Lỗi tăng dần theo giờ trong ca thường là vật tư hết hạn dùng, không phải máy trôi.

!!! note "Đọc thêm"
    - [Underfill epoxy: từ tủ đông -40 °C tới lò cure](/material/underfill-epoxy/)
    - [Kem hàn và flux trên line flip chip](/material/kem-han-flux/)
    - [EMC: bảo quản lạnh, rã đông, floor life, gel time và spiral flow](/material/emc/)
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/)
    - [Facility: nitơ và khí nén sạch khô (CDA) cho line back-end](/material/n2-cda/)
    - [Back-end Process Map](/back-end/)
    - [Chi phí trọn đời của máy](/kinh-te/tco-bao-tri/)

## Tài liệu tham khảo

- IPC/JEDEC, [J-STD-033D – Handling, Packing, Shipping and Use of Moisture/Reflow Sensitive Devices (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_J-STD-033D.pdf)
- Circuitnet, [Expert panel: bảo quản trong tủ khô ≤ 5% RH theo J-STD-033D](https://www.circuitnet.com/experts/89051.html)
- Cofactr, [MSL Baking Requirements: When and How to Bake Electronic Components](https://www.cofactr.com/articles/msl-baking-requirements-when-and-how-to-bake-electronic-components)
- Indium Corporation, [Solder Paste Storage and Handling Guidelines](https://documents.indium.com/qdynamo/download.php?docid=2703)
- Amtech, [TDS 4300](https://cdn.shopify.com/s/files/1/0623/1369/3434/files/TDS_4300_Rev_81816_inv_3.pdf) (thời gian sống trên stencil theo độ ẩm)
- Henkel, [LOCTITE ECCOBOND UF 3912 – Technical Data Sheet](https://www.mouser.com/datasheet/2/773/ECCOBOND_UF_3912_EN-2328217.pdf)
- Siam Physics Congress 2016, [Effect of Epoxy Molding Compound Floor Life to Reliability Performance for IC Package](https://indico.cern.ch/event/478090/contributions/2137595/contribution.pdf)
- Journal of Engineering Research and Reports (2021), [Expanded Usage Window of Molding Compound to Reduce Material Wastage in Manufacturing Line](https://www.sciencegate.app/document/10.9734/jerr/2021/v20i217266)
- Amtech, [BGA Solder Spheres – TDS](https://cdn.shopify.com/s/files/1/0623/1369/3434/files/TDS_BGA_Solder_Spheres_Rev_042122.pdf) (bảo quản, hạn dùng)
- Indium Corporation, [Sphere Re-qualification](https://www.indium.com/blog/sphere-re-qualification/)
- BERG Kompressoren (DirectIndustry), [Dry nitrogen generator – quy đổi độ tinh khiết sang ppm O2](https://www.directindustry.com/prod/berg-kompressoren-gmbh/product-4603099-2860275.html)
- Atlas Copco, [Compressed air quality and ISO 8573-1](https://www.atlascopco.com/en-ph/compressors/wiki/compressed-air-articles/compressed-air-quality)
- Atlas Copco, [CDA – Clean dry air for semiconductor industry](https://atlascopco.com/en-us/compressors/wiki/compressed-air-articles/cda-clean-dry-air-semiconductor-industry)
- Connect 2 Cleanrooms, [Electronics and semiconductor cleanrooms](https://connect2cleanrooms.com/cleanroom-sectors/electronics-semiconductor-cleanrooms/)
- Circuitnet, [Expert panel: điện trở suất nước DI khi rửa bo mạch](https://www.circuitnet.com/experts/59891.html)
- DISCO, [Resistivity Control of Cutting Water with CO2 Injector and Hub Blade Wear (Technical Review)](https://www-hq.disco.co.jp/eg/solution/technical_review/doc/TR21-01_Resistivity%20Control%20of%20Cutting%20Water%20with%20CO2%20Injector%20and%20Hub%20Blade%20Wear_20210906.pdf)
- CAPLINQ, [Melamine Mold Cleaners](https://www.caplinq.com/melamine-cleaning-compounds.html)
