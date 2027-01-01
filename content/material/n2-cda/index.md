---
title: "Facility: nitơ và khí nén sạch khô (CDA) cho line back-end"
date: 2027-01-02
tags: [material, facility, N2, CDA, khí nén, ISO 8573-1, điểm sương, PSA, reflow, an toàn, back-end]
summary: Hai loại khí gần như máy nào trên line cũng dùng. Bài giải thích cách đọc cấp chất lượng khí nén theo ISO 8573-1, điểm sương áp suất khác điểm sương khí quyển thế nào, chuỗi máy nén, máy sấy, bộ lọc; độ tinh khiết N2 quy ra ppm O2, khác nhau giữa khí đóng chai và máy tạo N2, đánh đổi độ tinh khiết với lưu lượng của máy PSA; cách đo tại đầu vào máy, nguy cơ ngạt nitơ, và cách tách lỗi do khí với lỗi do máy.
draft: false
order: 6
---
Một máy trên line back-end thường chỉ cần vài đường cấp từ nhà máy, và hai trong số đó gần như máy nào cũng có: **CDA** (clean dry air, khí nén sạch và khô) cho xi lanh, van, đầu gắp, dao gió; **nitơ (N2)** cho lò reflow, lò gắn bi, tủ bảo quản. Hai đường khí này ít khi được FSE để ý vì chúng "luôn có sẵn". Nhưng khi chúng kém, lỗi hiện ra ở máy: xi lanh chậm, lượng keo trôi, spindle báo lỗi, O2 trong lò không xuống, mối hàn bị oxy hóa. Và người đầu tiên bị hỏi "máy bị gì" là FSE.

Bài này nói về **chất lượng khí và cách kiểm tra nó tại đầu vào máy**. Thiết kế trạm khí là việc của bộ phận facility. Bảng facility theo từng công đoạn xem ở [Bản đồ vật tư và facility](/material/ban-do-vat-tu/); cách xử lý O2 cao trong lò xem ở [Xử lý lỗi lò reflow](/ghi-chep/xu-ly-loi-reflow-oven/). Con số trong bài lấy từ datasheet, trang kỹ thuật và tài liệu an toàn công khai, chỉ để minh họa. Khi lắp máy, luôn lấy yêu cầu khí từ tài liệu lắp đặt của hãng máy và spec của nhà máy.

![Chuỗi cấp CDA và N2 từ trạm tới đầu vào máy](n0-chuoi-cap-khi.svg)

## 1. Tổng quan: khí nào, dùng ở đâu, hỏng gì

| Điểm dùng | Khí | Để làm gì | Khí kém thì thấy gì |
|---|---|---|---|
| Xi lanh kẹp, chặn, nâng (loader, buffer, conveyor, handler) | CDA | Cơ cấu chấp hành | Chậm, quá thời gian hành trình, báo thiếu áp |
| Van bơm keo kiểu thời gian – áp suất | CDA | Đẩy keo trong syringe | Lượng keo trôi khi áp dao động (xem [Underfill Dispenser](/back-end/underfill-dispenser/)) |
| Ejector tạo chân không, đầu gắp | CDA | Tạo chân không từ khí nén | Rơi die, đặt lệch khi áp tụt |
| Spindle ổ khí (nếu máy dùng) | CDA | Đỡ trục bằng màng khí | Báo lỗi áp; hỏng ổ nếu khí bẩn hoặc mất khí khi trục còn quay |
| Dao gió, thổi sấy | CDA | Thổi khô, thổi bụi | Vết nước, đốm dầu trên sản phẩm |
| Lò reflow, lò gắn bi | N2 | Giữ O2 thấp khi hàn | O2 cao, non-wet, oxy hóa bump và pad (xem [Reflow Oven](/back-end/reflow-oven/)) |
| Tủ N2 bảo quản | N2 | Giữ độ ẩm thấp, chống oxy hóa | Độ ẩm trong tủ không xuống sau khi mở cửa |
| Máy tạo N2 tại chỗ | CDA (làm khí đầu vào) | Tách N2 từ khí nén | CDA kém làm hỏng vật liệu hấp phụ, N2 ra kém |

Dòng cuối là điểm hay bị quên: **máy tạo N2 ăn CDA**. Một datasheet máy tạo N2 kiểu PSA yêu cầu khí vào đạt cấp 1.4.1 theo ISO 8573-1 (thêm bộ hấp phụ than hoạt tính), điểm sương áp suất không quá khoảng +3 °C, không có ozone. CDA kém thì cả hai đường khí cùng kém.

## 2. CDA: đọc chất lượng khí nén

### 2.1 ISO 8573-1: ba con số

ISO 8573-1 phân loại khí nén theo ba loại tạp chất: **hạt rắn, nước, dầu**. Cấp chất lượng viết thành ba chữ số theo đúng thứ tự đó. Ví dụ "1.4.1" nghĩa là hạt cấp 1, nước cấp 4, dầu cấp 1. Số càng nhỏ thì càng sạch. Các phần khác của bộ ISO 8573 (phần 2 đến 9) là phương pháp đo từng loại tạp chất: sol khí dầu, độ ẩm, hạt, hơi dầu, khí lạ, vi sinh, nước lỏng. Bản đầy đủ của tiêu chuẩn phải mua; dưới đây chỉ tóm ý từ trang công khai của các nhà sản xuất máy nén.

| Tạp chất | Đo bằng | Vài mốc theo trang công khai |
|---|---|---|
| Nước | Điểm sương áp suất (PDP) | Cấp 1: ≤ −70 °C; cấp 2: ≤ −40 °C; cấp 3: ≤ −20 °C; cấp 4: ≤ +3 °C; cấp 5: ≤ +7 °C; cấp 6: ≤ +10 °C |
| Dầu | Tổng dầu (sol khí, lỏng, hơi), mg/m³ | Cấp 1: ≤ 0,01 mg/m³ |
| Hạt | Số hạt theo dải kích thước trên mỗi m³ | Cấp 1 chặt nhất trong các cấp có số |

**Cấp 0** không phải "sạch tuyệt đối". Theo một nhà sản xuất máy nén, cấp 0 là mức chặt hơn cấp 1, với giới hạn do người dùng hoặc nhà sản xuất thiết bị tự đặt. Vì vậy ghi "CDA cấp 0" mà không kèm giới hạn cụ thể thì chưa đủ để kiểm tra. Cũng nhà sản xuất đó gắn cấp 0 về dầu với máy nén không dầu.

Với fab bán dẫn, cùng nhà sản xuất đó mô tả CDA là cấp 0 cho cả ba tạp chất, điểm sương áp suất dưới −70 °C, lọc tới 0,01 µm, dùng máy nén không dầu và máy sấy hấp phụ. Line back-end không phải lúc nào cũng cần mức đó ở mọi điểm dùng; con số phải lấy từ tài liệu lắp đặt của hãng máy. Ví dụ một nhà sản xuất spindle ổ khí (cho máy công cụ) ghi: lọc hạt dưới 1 µm, hơi dầu dưới 0,01 mg/m³ ở 20 °C, điểm sương dưới 7,5 °C ở áp làm việc.

### 2.2 Điểm sương áp suất và điểm sương khí quyển

![Điểm sương áp suất và điểm sương sau khi xả về 1 atm](n1-diem-suong.svg)

Nén khí lên làm áp suất hơi nước tăng theo, nên điểm sương cũng tăng. Vì vậy cùng một khí có hai con số:

- **Điểm sương áp suất (PDP)**: nhiệt độ mà hơi nước bắt đầu ngưng **ở áp suất trong ống**. Đây là con số quyết định ống có đọng nước hay không, và là con số ISO 8573-1 dùng.
- **Điểm sương khí quyển (ADP)**: nhiệt độ ngưng sau khi xả khí về áp suất khí quyển. Con số này luôn thấp hơn PDP.

Hai con số không được so trực tiếp với nhau. Tự tính theo công thức Sonntag (cách một nhà sản xuất cảm biến hướng dẫn quy đổi), ở 7 bar(g): PDP +3 °C tương ứng ADP khoảng −21 °C; PDP −40 °C tương ứng ADP khoảng −57 °C. Cũng theo cách tính đó, ADP −40 °C ứng với PDP khoảng −20 °C. Nghĩa là một đồng hồ đo đọc "−40 °C" có thể đang báo khí chỉ đạt cấp 3 thay vì cấp 2, nếu nó đo sau khi xả về khí quyển mà không quy đổi. Một nhà sản xuất cảm biến cũng lưu ý điều này: có máy đo ở áp suất quá trình, có máy đo sau khi xả, và số của loại thứ hai phải hiệu chỉnh nếu muốn ra PDP.

Đôi khi spec ghi độ ẩm bằng **ppm** (phần triệu theo thể tích). Một bảng quy đổi của một hãng khí cho các giá trị dưới đây. Bảng không ghi áp suất; tự tính theo công thức Sonntag ở 1 atm ra gần đúng các số này, nên hiểu là điểm sương ở áp suất khí quyển:

| Điểm sương (1 atm) | Hơi nước, ppm(v) |
|---|---|
| −20 °C | 1.020 |
| −40 °C | 128 |
| −50 °C | 39 |
| −60 °C | 10,5 |
| −70 °C | 2,54 |

Quan hệ không tuyến tính: mỗi 10 °C điểm sương thấp hơn là lượng hơi nước giảm vài lần.

Một lý do nữa để quan tâm: một nhà sản xuất máy nén lấy ví dụ khí có PDP +8 °C không đọng nước trong ống khi môi trường +25 °C, nhưng đọng khi ống đi qua chỗ +5 °C. Ống CDA đi gần đường nước lạnh, qua phòng lạnh, hay vào một khối được chiller làm mát trong máy là chỗ nên nghi khi thấy nước trong ống dù máy sấy báo bình thường. Ví dụ tự tính để hình dung độ ẩm đầu vào: không khí 30 °C, 75% RH có điểm sương khoảng 25 °C; máy nén hút vào lượng hơi nước đó và phải loại bỏ gần hết.

### 2.3 Chuỗi xử lý: máy nén, máy sấy, bộ lọc

Chuỗi thường gặp (hình đầu bài): máy nén → làm mát và tách nước → bình chứa (xả nước ngưng) → lọc trước → máy sấy → lọc sau → đường ống → lọc và điều áp tại điểm dùng. Bộ lọc giữ hạt và giọt lỏng, **không giữ hơi nước**; hơi nước chỉ được loại bằng máy sấy.

| Kiểu máy sấy | PDP đạt được (theo một nhà sản xuất máy nén) | Ghi chú |
|---|---|---|
| Sấy lạnh (refrigerated) | Khoảng +3 °C tới +7 °C | Phổ biến trong công nghiệp; không xuống dưới 0 °C được |
| Sấy hấp phụ không gia nhiệt (heatless) | −40 °C hoặc −70 °C | Dùng 16–25% lượng khí nén để tái sinh (purge) |
| Sấy hấp phụ có gia nhiệt | −40 °C hoặc −70 °C | Purge dưới 10% |
| Sấy màng | Khoảng −40 °C | Hợp cho điểm dùng, nhu cầu vừa phải |

Con số purge là điểm FSE nên biết khi nhà máy than "thiếu khí": máy sấy hấp phụ không gia nhiệt dùng một phần đáng kể lượng khí nén, nên công suất máy nén ghi trên nhãn không phải là lượng khí tới được line.

### 2.4 Áp suất và rò rỉ

Chất lượng khí đạt mà **áp không đủ khi cả line chạy** thì máy vẫn lỗi. Tờ thông tin về rò rỉ khí nén của một chương trình hiệu quả năng lượng (Mỹ) ghi: nhà máy bảo dưỡng kém có thể mất 20–30% công suất khí nén qua chỗ rò; chương trình dò và sửa chủ động giữ rò dưới 10%. Chỗ rò hay gặp: khớp nối nhanh, ống mềm, đầu nối, bộ điều áp, bẫy xả nước ngưng để mở, van khóa, ren ống. Cách dò tốt nhất theo tài liệu đó là máy dò siêu âm; nước xà phòng cũng được nhưng chậm.

Ở mức máy, các điểm làm sụt áp:

- **Lọc tại điểm dùng bị tắc**: chênh áp qua lọc tăng dần theo thời gian. Lọc có đồng hồ chênh áp hoặc chỉ thị thì ghi vào checklist PM.
- **Ống và khớp nối nhỏ hơn yêu cầu** của hãng máy. Ống vừa với lưu lượng trung bình có thể không đủ khi nhiều xi lanh cùng tác động.
- **Nhiều máy cùng lấy trên một nhánh**. Áp đo lúc máy đứng yên không nói gì về áp lúc cả line chạy.

## 3. N2: độ tinh khiết, nguồn và độ ẩm

### 3.1 Độ tinh khiết quy ra ppm O2

![O2 còn lại theo độ tinh khiết N2](n2-do-tinh-khiet-o2.svg)

Với **máy tạo N2**, một datasheet ghi rõ: hàm lượng N2 được tính bằng 100% trừ lượng O2 còn lại. Nên độ tinh khiết quy thẳng ra O2: 99,9% tương ứng ≤ 1.000 ppm O2; 99,99% là ≤ 100 ppm; 99,995% là ≤ 50 ppm; 99,999% là ≤ 10 ppm. Argon có sẵn trong không khí đi theo N2 và được tính vào phần "N2".

Với **khí đóng chai theo cấp**, tạp chất được chia ra nhiều loại và mỗi loại có giới hạn riêng. Ví dụ một datasheet của một hãng khí:

| Cấp | N2 (gồm khí hiếm) | O2 | H2O |
|---|---|---|---|
| 4.6 | ≥ 99,996% | ≤ 5 ppm | ≤ 5 ppm |
| 5.0 | ≥ 99,999% | ≤ 3 ppm | ≤ 3 ppm |

Tên cấp đọc theo số chữ số 9: 5.0 là năm số 9 (99,999%), 4.6 là bốn số 9 rồi số 6 (99,996%). Điều cần nhớ: **cùng ghi 99,999% nhưng khí chai cấp 5.0 có O2 ≤ 3 ppm, còn máy tạo N2 ở 99,999% là ≤ 10 ppm O2**. Khi spec của lò ghi "N2 99,999%", hỏi lại ý là O2 bao nhiêu ppm.

Điều thứ hai: **O2 trong lò luôn cao hơn O2 của nguồn**, vì khí ngoài lọt vào ở cửa vào, cửa ra, khe nắp. Các ví dụ đã công bố cho reflow bump nhắm O2 trong lò dưới 40–50 ppm (xem [Reflow Oven](/back-end/reflow-oven/), mục 3.3). Nguồn 99,99% (≈ 100 ppm O2) không thể đưa lò xuống dưới 50 ppm, dù tăng lưu lượng bao nhiêu.

### 3.2 Nguồn N2: chai, bồn lỏng, máy tạo tại chỗ

| Nguồn | Độ tinh khiết (theo một nhà sản xuất máy nén) | Điểm mạnh | Điểm cần để ý |
|---|---|---|---|
| Chai khí (khoảng 300 bar) | Theo cấp mua | Đơn giản, hợp khi dùng ít | Đắt khi dùng nhiều; phải có giàn chuyển chai; hết chai là hết khí |
| Bồn lỏng + bộ hóa hơi | Rất cao | Rẻ hơn chai khi dùng nhiều | Bay hơi khi không dùng (tới khoảng 1% lượng còn lại mỗi ngày); bộ hóa hơi có thể đóng băng khi tải cao; hợp đồng dài hạn |
| Máy tạo PSA (hấp phụ theo chu kỳ áp) | Tới khoảng 99,999% | Chỉnh được độ tinh khiết; không phụ thuộc xe bồn | Cần bình đệm cho tải đỉnh; độ tinh khiết cao tốn điện hơn; cần bảo dưỡng |
| Máy tạo màng | Khoảng 95–99,5% (cấu hình đặc biệt cao hơn) | Gọn, khởi động nhanh | Thường không đủ cho lò cần O2 vài chục ppm |

Nitơ lỏng ở −196 °C. Theo tài liệu an toàn của một trường đại học, 1 lít nitơ lỏng hóa hơi thành khoảng 696 lít khí, nên một bình lỏng đổ ra trong phòng kín là chuyện lớn (mục 5).

### 3.3 Máy tạo N2 PSA: độ tinh khiết đổi lấy lưu lượng

![Lưu lượng của máy tạo N2 PSA theo độ tinh khiết](n3-psa-luu-luong.svg)

Máy PSA cho N2 tinh khiết hơn bằng cách cho khí đi chậm hơn qua vật liệu hấp phụ, nên **lưu lượng giảm rất nhanh khi độ tinh khiết tăng**. Lấy bảng công suất công khai của một model PSA: nếu gọi lưu lượng ở 95% là 100%, thì ở 99% còn khoảng 54%, ở 99,99% còn khoảng 12%, ở 99,999% còn khoảng 8%.

Hệ quả ở hiện trường:

- Thêm một lò vào cùng máy tạo N2 có thể kéo độ tinh khiết xuống, vì máy phải ra nhiều khí hơn khả năng của nó ở độ tinh khiết đặt.
- O2 trong lò cao vào giờ nhiều lò cùng mở nắp, cùng khởi động, hay khi bình đệm cạn, là dấu hiệu nguồn thiếu lưu lượng, không phải lò rò.
- Facility tăng lưu lượng cho máy tạo mà không đổi độ tinh khiết đặt thì không làm được; hai thông số buộc vào nhau.

### 3.4 Độ ẩm trong N2

N2 cũng có độ ẩm. Một datasheet máy PSA ghi điểm sương N2 ra là −50 °C; khí chai cấp 5.0 ở trên có H2O ≤ 3 ppm (tương đương điểm sương khoảng −70 °C theo bảng ở mục 2.2). Với tủ N2 bảo quản linh kiện và wafer có bump, độ ẩm của N2 quan trọng ngang O2. Tủ N2 không xuống được độ ẩm đặt sau khi đóng cửa đủ lâu thì kiểm lưu lượng cấp, gioăng cửa, và điểm sương của nguồn, trước khi kết luận cảm biến tủ hỏng.

## 4. Đo tại đầu vào máy

Nguyên tắc chung với mọi facility: **đo tại đầu vào máy, lúc line đang chạy, và ghi lại**. Số ở trạm tổng không nói được chuyện gì xảy ra sau 100 m ống và 20 máy khác.

### 4.1 Áp và lưu lượng

- Đồng hồ áp ngay sau điều áp của máy, đọc lúc máy đang chạy chu kỳ nhiều tác động nhất, không chỉ lúc đứng yên.
- Nếu máy có công tắc áp báo thiếu khí: biết ngưỡng của nó theo tài liệu hãng, và so với áp thực tế để biết còn bao nhiêu dư.
- Đường N2 vào lò: ghi lưu lượng từng nhánh làm mốc lúc buyoff. Lưu lượng tăng dần qua các tháng mà O2 không đổi thường là có rò (xem [Xử lý lỗi lò reflow](/ghi-chep/xu-ly-loi-reflow-oven/), mục 2.3).

### 4.2 Điểm sương

- Dùng máy đo có dải phù hợp (máy đo cho −70 °C khác máy cho +3 °C). Một nhà sản xuất cảm biến lưu ý: với khí khô hơn dải đo, máy chỉ hiện số thấp nhất của dải, không phải số thật.
- Biết máy đo ở áp suất đường ống hay sau khi xả; quy đổi nếu cần (mục 2.2).
- **Không lắp đầu đo ở nhánh cụt** không có dòng khí; khí đứng yên ở nhánh cụt không đại diện cho khí đang chảy.
- Chờ số ổn định. Đầu đo vừa tiếp xúc không khí phòng cần thời gian để khô lại.

### 4.3 O2 trong N2 và trong lò

Hai kiểu cảm biến O2 hay gặp, mỗi kiểu có cách sai riêng (theo trang kỹ thuật của một nhà sản xuất cảm biến cho lò reflow và một nhà sản xuất máy phân tích):

| Kiểu | Điểm mạnh | Cách sai hay gặp |
|---|---|---|
| Zirconia | Phản hồi rất nhanh; gần như không tiêu hao | Hydrocarbon trong mẫu khí cháy trên đầu đo, ăn bớt O2, làm **số đọc thấp hơn thật**; có thể phải thêm bộ lọc mẫu, làm chậm phản hồi |
| Điện hóa | Không bị khí khác ảnh hưởng nhiều; rẻ khi thay | **Chậm xuống tới mức ppm**; sau khi tiếp xúc không khí cần thời gian hồi phục; tiêu hao theo thời gian |

Trong lò reflow, hơi dung môi và hơi flux là nghi phạm hợp lý cho trường hợp zirconia đọc thấp. Nếu số O2 đẹp mà lỗi oxy hóa vẫn có, đo lại bằng một máy đo khác, và đo dọc đường băng tải như trong bài xử lý lỗi lò. Với máy đo O2 môi trường (an toàn), tài liệu của một trường đại học ghi tuổi thọ cảm biến điện hóa khoảng 2 năm (có loại tới 3 năm), zirconia tới khoảng 10 năm tùy nhà sản xuất, và cần hiệu chuẩn, bảo dưỡng ít nhất mỗi năm.

### 4.4 Hạt và dầu

Đo hạt và dầu theo ISO 8573 cần thiết bị và quy trình riêng (phần 2, 4, 5 của bộ tiêu chuẩn), thường do facility hoặc dịch vụ bên ngoài làm. FSE ở hiện trường làm được mức đơn giản hơn: tháo lõi lọc tại điểm dùng để xem có ướt, có màu vàng nâu (dầu), có bụi đen; xem trong cốc lọc có nước đọng không. Lõi lọc ướt hay có dầu là bằng chứng đủ để yêu cầu facility kiểm trạm khí.

## 5. An toàn: nitơ không báo trước

![Mức O2 và ảnh hưởng tới cơ thể](n4-oxy-co-the.svg)

Nitơ không màu, không mùi. Bản tin an toàn của Ủy ban điều tra an toàn hóa chất Mỹ (CSB) ghi nhận 85 vụ ngạt nitơ tại nơi làm việc ở Mỹ từ 1992 tới 2002, làm 80 người chết và 50 người bị thương; phần lớn xảy ra trong hoặc quanh không gian hạn chế. Người bị ngạt không cảm thấy thiếu oxy, và có thể bất tỉnh sau một, hai hơi thở trong khí giàu nitơ. OSHA yêu cầu O2 nơi làm việc trong khoảng 19,5–23,5%.

Những chỗ trên line cần để ý:

- **Buồng lò, gầm lò, tủ N2** khi đang cấp nitơ. Không chui đầu vào. Khi phải làm việc trong buồng, khóa van N2 cấp vào và làm theo quy trình của hãng máy.
- **Phòng đặt chai, bồn lỏng, máy tạo N2**: phải thoáng. Nếu có máy đo O2 môi trường thì tôn trọng báo động của nó.
- **Rò N2 trong phòng nhỏ kín**. Ví dụ giả định, tự tính: phòng 30 m³ không thông gió, khí trộn đều, ống N2 rò 20 lít/phút thì khoảng 1,7 giờ O2 xuống 19,5% và khoảng 3,7 giờ xuống 18%. Chỗ thấp, kín, khí không trộn đều thì nhanh hơn.
- **Nitơ lỏng**: −196 °C gây bỏng lạnh; 1 lít lỏng thành khoảng 696 lít khí.
- **Không nhầm đường khí**. CSB khuyến nghị đầu nối khác nhau, không lắp lẫn được, nhãn và màu rõ ràng giữa N2 và khí thở. Trên line, nối nhầm N2 vào đường CDA (hay ngược lại) cũng là một kiểu lỗi có thật khi nhiều đầu nối giống nhau.

An toàn với khí nén:

- Trước khi tháo xi lanh, van, đầu gắp: LOTO, **đóng van và xả khí nén** còn trong máy, theo quy trình của nhà máy và hãng máy.
- Không dùng khí nén thổi bụi lên người hay quần áo.
- Không chạy spindle ổ khí khi chưa có khí. Một nhà sản xuất spindle ổ khí ghi rõ: không có khí thì ổ không có độ cứng, trục xoay nhẹ khi lắp đặt cũng có thể làm hỏng ổ, và khuyến nghị có công tắc áp bảo vệ cho mỗi spindle. Không bypass công tắc áp để chạy thử.

## 6. Lỗi trên line bắt nguồn từ khí

| Dấu hiệu trên máy | Nghi khí khi | Kiểm tra |
|---|---|---|
| Xi lanh quá thời gian, báo thiếu áp vào giờ cao điểm | Sụt áp đường ống khi nhiều máy cùng chạy | Áp tại đầu vào lúc line chạy; so với lúc đứng yên |
| Báo thiếu áp tăng dần theo tuần ở một máy | Lọc điểm dùng tắc | Chênh áp qua lọc; tình trạng lõi lọc |
| Lượng keo trôi theo giờ trong ca (van thời gian – áp suất) | Áp CDA dao động | Log áp cấp syringe; điều áp riêng cho van |
| Nước trong cốc lọc, van kẹt, gỉ trong xi lanh | Máy sấy không đạt, bẫy xả nước ngưng hỏng, ống đi qua chỗ lạnh | Điểm sương tại đầu vào; đường đi của ống |
| Đốm dầu trên sản phẩm sau dao gió | Dầu trong khí nén | Lõi lọc có dầu không; loại máy nén |
| Spindle ổ khí báo lỗi áp | Áp cấp tụt, lọc tắc | Áp tại đầu vào spindle; không chạy khi chưa xử lý |
| O2 trong lò không xuống sau khi đổi nguồn hoặc đổi chai | Nguồn sai cấp, giàn chuyển chai lỗi | O2 của nguồn (đo trước lò) |
| O2 trong lò cao lúc nhiều lò cùng tải | Máy tạo N2 thiếu lưu lượng ở độ tinh khiết đặt; bình đệm cạn | Áp bình đệm; độ tinh khiết ra của máy tạo theo giờ |
| O2 đọc đẹp nhưng lỗi oxy hóa vẫn có | Cảm biến zirconia đọc thấp vì hydrocarbon; cảm biến chỉ lấy một điểm | So với máy đo khác; đo dọc lò |
| O2 xuống rất chậm sau khi đóng nắp | Cảm biến điện hóa chậm hoặc sắp hết tuổi | Tuổi cảm biến; lịch hiệu chuẩn |
| Tủ N2 không về độ ẩm đặt | N2 ẩm, lưu lượng thấp, gioăng cửa hở | Điểm sương nguồn; lưu lượng cấp tủ |
| Tiêu thụ N2 hoặc CDA tăng dần | Rò | So lưu lượng với mốc; dò siêu âm |

Nguyên tắc tách lỗi giống [troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/): lỗi **xuất hiện cùng lúc ở nhiều máy trên cùng đường khí** là facility; lỗi **chỉ ở một máy** là đoạn từ van tay của máy trở vào (lọc, điều áp, ống trong máy) hoặc chính máy.

## 7. Áp dụng cho FSE ở hiện trường

**Trước khi lắp máy:**

1. Lấy bảng yêu cầu utility của hãng máy: áp min/max, lưu lượng (trung bình và đỉnh), cấp chất lượng CDA, độ tinh khiết N2 (hỏi ra ppm O2), cỡ ống, kiểu đầu nối.
2. Gửi cho facility của khách sớm, và hỏi ngược lại: nguồn N2 là gì, CDA qua máy sấy loại gì, điểm cấp cách máy bao xa.
3. Đường ống mới: yêu cầu thổi sạch trước khi nối vào máy, theo tài liệu lắp đặt của hãng. Bụi và mạt từ thi công ống đi thẳng vào van.

**Khi lắp và buyoff:**

- Đo tại đầu vào máy: áp lúc máy chạy chu kỳ nặng nhất, điểm sương (nếu có máy đo), O2 của N2 trước lò, lưu lượng N2. Ghi vào báo cáo buyoff làm mốc.
- Dán nhãn đường khí trong phạm vi máy nếu đầu nối giống nhau.
- Số [Cpk](/chat-luong/cpk-buyoff-may/) đo khi khí chưa ổn định thì không phải năng lực của máy.

**Khi xử lý lỗi:**

1. Lỗi có đi theo giờ trong ngày, theo số máy đang chạy, theo lần đổi chai không?
2. Máy khác trên cùng đường khí có lỗi tương tự không?
3. Áp tại đầu vào lúc lỗi là bao nhiêu? Lõi lọc trông thế nào?
4. Facility có thay đổi gì gần đây: máy nén, máy sấy, nguồn N2, độ tinh khiết đặt của máy tạo?
5. Với O2 lò: đo O2 ở nguồn trước khi đụng vào lò.

!!! warning "Không bù khí kém bằng máy"
    Hạ ngưỡng công tắc áp, tăng áp điều áp vượt spec để bù sụt áp, tăng lưu lượng N2 để che chỗ rò, hay nới ngưỡng O2 của lò để chạy cho xong lô, đều đẩy lỗi sang chỗ khác và có thể làm mất bảo vệ của máy. Khí không đạt thì báo facility của khách, kèm số đo. Mọi thay đổi ngưỡng, recipe phải qua quy trình [quản lý thay đổi](/chat-luong/quan-ly-thay-doi/).

## 8. Checklist nhanh

- Bảng utility của hãng máy đã gửi facility; N2 ghi ra ppm O2, không chỉ phần trăm
- CDA: biết cấp theo ISO 8573-1 (hạt.nước.dầu) mà máy cần; biết máy sấy là loại lạnh hay hấp phụ
- Điểm sương: biết máy đo đọc PDP hay ADP; đầu đo không ở nhánh cụt
- Áp đo tại đầu vào lúc line chạy; có mốc trong báo cáo buyoff
- Lọc điểm dùng: chênh áp, lõi lọc khô và sạch; có trong checklist PM
- N2: nguồn là chai, bồn lỏng hay máy tạo; nếu máy tạo thì độ tinh khiết đặt và lưu lượng còn dư
- O2 lò: biết kiểu cảm biến, tuổi và lịch hiệu chuẩn; có cách đo đối chứng
- An toàn: không chui vào buồng lò đang cấp N2; phòng khí thoáng; đầu nối N2 và CDA không lắp lẫn được
- LOTO: đóng van, xả khí trước khi tháo cơ cấu khí nén
- Lỗi: tách nhiều máy cùng đường khí (facility) với một máy (đoạn trong máy)

!!! note "Đọc thêm"
    - [Bản đồ vật tư và facility theo từng công đoạn back-end](/material/ban-do-vat-tu/)
    - [Reflow Oven – lò hàn và profile nhiệt cho flip chip](/back-end/reflow-oven/)
    - [Xử lý lỗi lò reflow: profile trôi, O₂ cao, flux nhỏ giọt và non-wet](/ghi-chep/xu-ly-loi-reflow-oven/)
    - [Underfill Dispenser – bơm keo lấp khe dưới die flip chip](/back-end/underfill-dispenser/)
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/)
    - [5S và TPM cho người làm máy](/chat-luong/5s-tpm/)

## Tài liệu tham khảo

- ISO / ANSI Webstore, [ISO 8573-1:2010 – Compressed air, Part 1: Contaminants and purity classes (trang xem trước)](https://webstore.ansi.org/preview-pages/ISO/preview_ISO+8573-1-2010.pdf) (danh sách các phần 2–9 của bộ tiêu chuẩn)
- Atlas Copco, [Understanding ISO classes for compressed air quality](https://www.atlascopco.com/en-uk/compressors/air-compressor-blog/understanding-iso-classes-for-compressed-air-quality) (ba loại tạp chất, cấp 0, dầu cấp 1)
- Atlas Copco, [Pressure dew point](https://www.atlascopco.com/en-ph/compressors/wiki/compressed-air-articles/pressure-dew-point) (PDP và ADP, các cấp nước, ví dụ +8 °C)
- Atlas Copco, [Choosing a dryer](https://www.atlascopco.com/en-us/compressors/wiki/compressed-air-articles/choosing-a-dryer) (PDP theo kiểu máy sấy, lượng purge)
- Atlas Copco, [Build a CDA (clean dry air) system for semiconductor](https://www.atlascopco.com/en-us/compressors/air-compressor-blog/build-cda-clean-dry-air-system-semiconductor) (cấp 0, PDP dưới −70 °C, lọc 0,01 µm)
- Atlas Copco, [Different ways of getting nitrogen](https://www.atlascopco.com/en-ca/compressors/wiki/compressed-air-articles/different-ways-of-getting-nitrogen) (chai, bồn lỏng, PSA, màng)
- BOGE, [Nitrogen generators – data sheet](https://www.boge.com/f/287325279136465/x/8cd3fb3caa/boge-us-data-sheet-nitrogen-generators.pdf) (độ tinh khiết = 100% − O2 còn lại, công suất theo độ tinh khiết, yêu cầu khí vào)
- Parker, [DB series PSA nitrogen generators (product information)](https://parker.com/content/dam/Parker-com/Literature/IGFG/PDF-Files/PKR_PIS_DB-5-20_122021.pdf) (điểm sương N2 ra −50 °C)
- Linde, [Nitrogen – product datasheet](https://static.prd.echannel.linde.com/wcsstore/EE_REN_Industrial_Gas_Store/pdf/Downloadable%20files/Linde_Nitrogen_product_datasheet_EN_tcm607-579347.pdf) (cấp 4.6, 5.0, 5.5, 6.0 và giới hạn tạp chất)
- Air Liquide, [Conversion factor – dew point](https://za.airliquide.com/sites/al_za/files/2022-08/conversion_factor_dew_point.pdf) (điểm sương sang ppm)
- Process Sensing Technologies, [Converting dew point to other measuring units](https://www.processsensing.com/en-us/blog/converting-dew-point-other-measuring-units.htm) (công thức Sonntag, ppmV)
- Vaisala, [What is dew point and how to measure it?](https://www.vaisala.com/en/blog/2019-09/what-dew-point-and-how-measure-it) (đo ở áp quá trình hay sau xả, không lắp ở nhánh cụt, dải đo)
- Process Sensing Technologies, [Oxygen measurements in solder reflow ovens](https://www.processsensing.com/en-us/industries/o2-solder-reflow.htm) (zirconia và điện hóa)
- Yokogawa, [In-situ zirconium oxide measurement vs. other methods](https://www.yokogawa.com/us/library/documents-downloads/technical-information/the-difference-of-an-in-situ-zirconium-oxide-measurement/) (zirconia đốt chất cháy được, đo O2 "net")
- Novanta (Westwind), [Air bearing spindle installation](https://novanta.com/robotics-automation/?p=3329) (yêu cầu khí cho spindle ổ khí, không chạy khi mất khí)
- Compressed Air Challenge, [Fact Sheet 7: Compressed air system leaks](https://www.compressedairchallenge.org/data/sites/1/media/library/factsheets2026/fact-sheet-7-compressed-air-system-leaks_updated2026.pdf) (tỷ lệ rò, chỗ rò, dò siêu âm)
- U.S. Chemical Safety Board, [Hazards of Nitrogen Asphyxiation (Safety Bulletin)](https://www.csb.gov/assets/1/20/sb-nitrogen-6-11-03.pdf?13883) (số vụ, bảng mức O2, khuyến nghị)
- University of Washington EH&S, [Liquid nitrogen – oxygen deficiency hazard](https://www.ehs.washington.edu/system/files/resources/liquidnitrogen.pdf) (−196 °C, tỷ lệ giãn nở, tuổi thọ cảm biến O2)
