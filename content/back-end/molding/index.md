---
title: "Molding – đúc khuôn bọc flip chip và sấy sau đúc (PMC)"
date: 2026-12-17
tags: [molding, EMC, transfer molding, compression molding, PMC, cong vênh, flip chip, recipe]
summary: Máy đúc khuôn làm gì sau khi underfill đã sấy và qua CSAM, cấu tạo khu press, độ nhớt và cửa sổ chảy của keo EMC, đường đi của keo trong khuôn, cong vênh, recipe chi tiết, sấy sau đúc ở Mold Cure Oven, bảo dưỡng khuôn và các lỗi đúc hay gặp.
draft: false
---
Sau underfill, die đã được giữ chắc trên substrate, nhưng mặt lưng và cạnh die vẫn lộ ra ngoài. Máy **molding** (đúc khuôn) ép một lớp keo epoxy đúc (EMC, epoxy molding compound) phủ kín die trên cả strip. Lớp keo này che chắn die khỏi va chạm, ẩm và bụi, làm package cứng vững để các bước sau (gắn bi, khắc laser, cắt tách) xử lý được. Ngay sau máy đúc là **Mold Cure Oven**: lò sấy cả magazine strip nhiều giờ để keo đóng rắn hoàn toàn.

![Vị trí Molding và Mold Cure Oven trong line](h0-vi-tri-line.svg)

Đúc khuôn khác hẳn các máy trước trong line: không có camera hay đầu bơm chính xác, mà là một **máy ép thủy lực hoặc servo** với khuôn thép nóng, áp lực lớn. Phần lớn lỗi đúc đến từ ba thứ: keo (đã để ngoài bao lâu, có hút ẩm không), khuôn (sạch không, vent có tắc không) và cách đẩy keo (nhanh hay chậm, lúc nào).

Bài này viết theo nguyên lý chung của **máy đúc khuôn tự động kiểu transfer dùng cho đóng gói bán dẫn** (giấu tên hãng), có nhắc thêm kiểu compression. Bài gộp luôn Mold Cure Oven.

## 1. Máy đúc làm gì trong một chu kỳ?

![Chu kỳ đúc](h1-chu-ky.svg)

1. **Gia nhiệt strip và nạp vào khuôn:** loader lấy strip từ magazine, đặt lên bàn gia nhiệt cho ấm lên, rồi đưa vào khuôn dưới đã nóng sẵn. Chốt định vị trên khuôn khớp với lỗ định vị trên strip.
2. **Nạp viên EMC:** bộ cấp viên đưa các viên keo (pellet, tablet) vào từng pot. Viên keo thường được làm ấm trước để mềm đều.
3. **Đóng khuôn và kẹp:** bàn ép dưới nâng lên, kẹp strip giữa khuôn trên và khuôn dưới với lực lớn. Nhiều máy hút chân không cavity trong lúc này.
4. **Transfer:** plunger đẩy keo đã chảy lỏng từ pot qua runner, qua gate, vào cavity. Keo phủ quanh die và đẩy khí ra phía vent.
5. **Giữ áp và đóng rắn trong khuôn:** sau khi cavity đầy, plunger giữ áp để nén keo, bù co ngót và ép bọt khí nhỏ. Keo đóng rắn trong khuôn đến mức đủ cứng để lấy ra.
6. **Mở khuôn và lấy strip:** chốt đẩy (ejector pin) tách strip khỏi khuôn, tay gắp đưa strip ra.
7. **Bẻ cuống và làm sạch khuôn:** phần keo thừa trong pot (cull) và runner được bẻ tách khỏi strip. Chổi và hút chân không quét sạch mặt khuôn trước lần đúc sau. Strip vào magazine, chờ đưa sang Mold Cure Oven.

Strip ra khỏi máy đúc **chưa đóng rắn hoàn toàn**. Phần đóng rắn còn lại diễn ra ở lò PMC (mục 5).

## 2. Cấu tạo máy

![Cấu tạo máy đúc](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Press (bàn ép, cơ cấu kẹp) | Đóng khuôn, tạo lực kẹp giữ khuôn kín khi keo bị đẩy vào | Lực kẹp không đều giữa các góc, mặt bàn ép mất song song: bavia một phía |
| Khuôn trên / dưới (chase), cavity | Tạo hình khối keo; có điện trở và cảm biến nhiệt riêng | Cặn sáp, vết ố, vent tắc; mặt kẹp mòn; nhiệt độ lệch giữa khuôn trên và dưới |
| Pot, plunger, cụm transfer | Làm chảy viên keo và đẩy vào cavity theo profile tốc độ, áp | Plunger mòn, kẹt, keo lọt khe plunger; cảm biến áp, vị trí trôi |
| Hệ thống chân không | Hút khí trong cavity trước và trong lúc đẩy keo | Đường hút tắc bởi bụi keo, gioăng hở; mức chân không không đạt |
| Bộ cấp viên EMC | Đếm, kiểm tra và nạp viên vào pot | Viên vỡ, viên dính nhau, sai số viên; viên đã hút ẩm |
| Loader, bàn gia nhiệt strip | Đưa strip vào khuôn ở nhiệt độ đã định | Strip cong không vào chốt định vị; nhiệt độ bàn trôi |
| Bộ bẻ cuống (degate) | Tách cull, runner khỏi strip | Bẻ sai lực làm nứt keo ở gate hoặc nứt substrate |
| Chổi, hút làm sạch khuôn | Quét bụi keo, mảnh cull sau mỗi lần đúc | Chổi mòn, hút yếu: mảnh keo kẹt lại làm vết lõm, bavia ở lần sau |
| Bộ điều khiển | Lưu recipe, ghi nhiệt độ, áp, vị trí plunger theo từng lần đúc | Ngưỡng báo động đặt quá rộng; không lưu đường cong transfer |

**Các dòng máy khác nhau ở đâu?**

- **Transfer hay compression:** transfer đẩy keo từ pot qua runner vào cavity. Compression rải sẵn lượng keo (dạng hạt, bột hoặc lỏng) vào cavity, rồi khép khuôn ép keo bao quanh die. Compression gần như không có dòng chảy ngang dài, không có cull và runner, hợp với package mỏng, strip hoặc panel lớn và wafer.
- **Một pot hay nhiều plunger (multi-plunger):** nhiều pot nhỏ, mỗi pot nuôi vài cavity, cho đường chảy ngắn và đều hơn.
- **Có màng tách khuôn (film assisted molding) hay không:** một lớp màng được hút chân không áp sát mặt khuôn, keo không chạm thép. Màng giúp tách sản phẩm dễ, giảm làm sạch khuôn, và được dùng khi cần để lộ một phần die (exposed die, hoặc cửa sổ cho cảm biến) mà không bị keo tràn lên; một sáng chế mô tả màng tạo hình sẵn theo cavity, phủ lên die và giúp kín vùng kẹp để hạn chế keo rỉ ra.
- **Đúc phủ kín (overmold) hay để lộ die (exposed die):** kiểu lộ die cần mặt khuôn ép sát mặt lưng die, nên chiều dày die, độ phẳng và lực kẹp phải được kiểm soát chặt hơn.
- **Underfill riêng (CUF) hay underfill bằng chính keo đúc (MUF):** line trong bài này bơm underfill riêng rồi mới đúc. Với MUF, keo đúc phải chui vào khe dưới die, nên cỡ hạt độn phải nhỏ hơn nhiều so với khe và thường cần chân không. Ví dụ đã công bố: một nhà sản xuất ghi cỡ hạt độn tối đa 20 µm hoặc 10 µm cho các mã MUF của mình.

## 3. Nguyên lý

### 3.1 Keo EMC: chảy được trong một khoảng thời gian ngắn

![Độ nhớt EMC theo thời gian](h3-do-nhot.svg)

EMC là nhựa nhiệt rắn: epoxy, chất đóng rắn, chất xúc tác và một lượng lớn hạt độn silica, chiếm phần lớn khối lượng keo. Hạt độn làm giảm hệ số giãn nở nhiệt (CTE) và độ hút ẩm, nhưng làm keo đặc hơn.

Khi chạm khuôn nóng, keo chảy lỏng và độ nhớt giảm. Ngay sau đó phản ứng liên kết ngang bắt đầu, độ nhớt tăng trở lại cho tới lúc **gel**: keo không còn chảy được. Toàn bộ việc đẩy keo vào và lấp đầy cavity phải xong trong cửa sổ đó. Hai thông số trên datasheet mô tả cửa sổ này:

- **Gel time:** thời gian tới khi keo gel ở một nhiệt độ cho trước.
- **Spiral flow:** chiều dài keo chảy được trong một khuôn xoắn ốc chuẩn. Spiral flow giảm dần khi keo bị để ở nhiệt độ phòng lâu, vì phản ứng vẫn chạy chậm. Đây là lý do EMC phải bảo quản lạnh và có hạn dùng sau khi rã đông.

### 3.2 Đường đi của keo trong khuôn

![Đường đi của keo trong khuôn](h4-dong-chay.svg)

Keo đi từ pot qua runner, vào cavity ở gate, rồi lan ra và đẩy khí về phía **vent**, các khe rất nông ở phía xa gate để khí thoát mà keo không tràn ra được. Vài điểm cần nắm:

- **Chỗ lấp cuối cùng là chỗ dễ lỗi nhất:** khí bị dồn về đó. Vent tắc hay chân không yếu thì chỗ này thiếu keo hoặc rỗ.
- **Các cavity không lấp cùng lúc:** với khuôn một pot nuôi nhiều cavity, cavity gần pot thường lấp trước. Một tài liệu về đúc vi mạch mô tả kiểu lấp "cây thông" này: cavity đầu tiên chịu tốc độ chảy cao nhất, cavity cuối có tốc độ cao thứ hai, nên hai vị trí này dễ lỗi do dòng chảy nhất. Khuôn nhiều plunger rút ngắn đường chảy để giảm chênh lệch.
- **Tốc độ đẩy theo từng đoạn:** recipe thường chia hành trình plunger thành nhiều đoạn, chậm khi keo đi qua gate và phủ die, nhanh hơn ở đoạn khác, rồi chuyển sang giữ áp khi cavity gần đầy.
- **Flip chip không có dây bond:** lỗi "trôi dây" (wire sweep) của package wire bond không áp dụng. Tuy vậy, strip có thêm linh kiện thụ động hoặc die rất mỏng vẫn chịu lực đẩy của dòng keo.

### 3.3 Co ngót và cong vênh

![Cong vênh sau đúc](h5-cong-venh.svg)

Strip sau đúc là một tấm nhiều lớp: substrate có nhiều lớp đồng, die silicon và lớp EMC. Một bài tổng quan về đúc EMC nêu hai nguồn gây cong vênh:

- **Co do đóng rắn:** keo co thể tích khi liên kết ngang.
- **Co do nhiệt:** khi nguội từ nhiệt độ khuôn, mỗi lớp co một khác vì CTE khác nhau. Bài tổng quan đưa giá trị điển hình: silicon khoảng 4 ppm/°C, đồng khoảng 17 ppm/°C, EMC khoảng 7–9 ppm/°C. Trên nhiệt độ chuyển thủy tinh (Tg), CTE của EMC tăng lên nhiều lần.

Strip cong làm kẹt ở loader, hút không phẳng ở máy gắn bi, lệch tiêu cự ở máy khắc laser. Cong vênh của package ở nhiệt độ reflow được đo theo JEDEC **JESD22-B112** (bản hiện hành B112C, 11/2023). JEITA ED-7306 dựa trên JESD22-B112: bản JEDEC mà ED-7306 đối chiếu chỉ dùng **shadow moiré**, còn ED-7306 cho phép thêm phương pháp phản xạ laser, định nghĩa vùng đo và có bảng giới hạn cong cho phép với BGA, FBGA theo bước bi.

## 4. Recipe đúc

Recipe đúc lưu cài đặt cho **một tổ hợp sản phẩm (substrate, die, chiều dày keo) + khuôn + mã EMC**. Recipe được xác nhận bằng DOE và kiểm tra thực tế: ngoại quan, chiều dày, cong vênh, CSAM qua lớp keo, mặt cắt.

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

### 4.1 Nhiệt độ

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ khuôn trên / dưới | Theo dải trên datasheet EMC; nhiều datasheet lấy 175 °C làm điểm chuẩn | Nhiệt độ khuôn đổi thì gel time và mức đóng rắn đổi theo (xem ví dụ Tg ở dưới) |
| Gia nhiệt strip | Theo hãng máy và độ chịu nhiệt của substrate | Strip nguội vào khuôn làm keo sát substrate chảy chậm, dễ rỗ mặt dưới |
| Gia nhiệt viên keo | Theo datasheet EMC nếu có | Làm ấm quá lâu làm keo bắt đầu phản ứng, mất cửa sổ chảy |
| Chênh lệch nhiệt trên khuôn | Càng nhỏ càng tốt | Đo nhiệt độ bề mặt khuôn bằng đầu đo tiếp xúc ở nhiều điểm, không chỉ tin số hiển thị |

### 4.2 Transfer

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Thời gian chờ trước khi đẩy | Đủ để viên keo chảy đều | Đẩy sớm: keo còn cục, đẩy muộn: keo đã đặc |
| Tốc độ plunger từng đoạn | Bắt đầu từ recipe sản phẩm tương tự, chỉnh bằng short-shot test | Nhanh quá: rỗ do cuốn khí, bavia; chậm quá: keo gel trước khi đầy |
| Thời gian transfer | Theo datasheet EMC | Phải xong trước gel time với biên an toàn |
| Áp transfer / áp giữ | Theo datasheet EMC | Áp thấp: rỗ, thiếu keo; áp cao: bavia, ép die, ép keo vào khe |
| Điểm chuyển sang giữ áp | Theo vị trí plunger khi cavity gần đầy | Viên keo sai khối lượng làm điểm này lệch đi |

**Short-shot test** là cách hay dùng để chỉnh dòng chảy: cố ý dừng đẩy keo ở nhiều mức (ví dụ minh họa: 30%, 60%, 90% hành trình), lấy strip ra xem keo đã lan tới đâu. Cách này cho thấy chỗ lấp cuối và chỗ khí bị kẹt.

### 4.3 Kẹp khuôn và đóng rắn trong khuôn

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lực kẹp | Theo hãng máy, diện tích khuôn và áp transfer | Lực thiếu: bavia. Lực thừa: dập substrate, mòn mặt kẹp; nứt die với kiểu exposed die |
| Thời gian đóng rắn trong khuôn | Theo datasheet EMC | Ngắn quá: strip dính khuôn, mềm khi đẩy ra, cong. Dài quá: tốn năng suất |

### 4.4 Chân không và màng tách khuôn

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Mức chân không | Theo hãng máy | Kiểm tra số đọc chân không từng lần đúc, không chỉ ở đầu ca |
| Thời điểm bắt đầu hút | Sau khi khuôn kín, trước khi keo lấp phần lớn cavity | Hút khi keo đã vào gate có thể hút cả keo vào đường hút |
| Màng tách khuôn (nếu có) | Theo loại màng hãng máy cho phép | Màng nhăn, rách, hút không sát là vết lõm hoặc keo tràn lên die |

### 4.5 Keo EMC

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Mã EMC, lô | Theo BOM | Đổi lô keo cũng có thể làm đổi dòng chảy; ghi lô vào dữ liệu đúc |
| Kích thước, khối lượng viên | Theo dung tích cavity + runner + cull | Cull quá mỏng là dấu hiệu thiếu keo; quá dày là lãng phí và chậm đóng rắn |
| Thời gian rã đông, hạn dùng sau rã đông | Theo datasheet EMC | Để túi kín về nhiệt độ phòng rồi mới mở, tránh hơi ẩm ngưng trên viên keo lạnh |

### 4.6 Sấy sau đúc (PMC)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ, thời gian PMC | Theo datasheet EMC; ví dụ thường gặp là 175 °C trong 4 giờ trở lên | Thiếu giờ sấy: Tg thấp hơn thiết kế, cong vênh và độ tin cậy khác lúc xác nhận |
| Tốc độ tăng, hạ nhiệt | Có kiểm soát | Lấy magazine ra khi lò còn nóng làm strip nguội không đều, cong thêm |
| Cách xếp strip | Theo magazine hoặc giá có kẹp phẳng | Một số quy trình kẹp strip phẳng khi sấy để giảm cong |

### Ví dụ thông số đã công bố

**Datasheet một loại EMC thông dụng** (Loctite Hysol GR640HV, theo trang của nhà phân phối). Đây là keo transfer molding cho package rời cỡ nhỏ (SOT, SOD, SMA/SMB), không phải keo cho flip chip; bảng chỉ để thấy datasheet EMC ghi những gì. EMC dùng cho sản phẩm thật phải lấy theo datasheet của chính mã keo đó.

| Hạng mục | Giá trị trong nguồn |
|---|---|
| Nhiệt độ khuôn | 150–195 °C |
| Nhiệt độ gia nhiệt trước | 80–100 °C |
| Áp transfer | 40–100 kg/cm² |
| Thời gian transfer | 10–15 giây |
| Thời gian đóng rắn ở 175 °C | 50–90 giây (máy đúc tự động), 60–120 giây (khuôn thường) |
| PMC | 175 °C, 4–6 giờ |
| Gel time ở 175 °C | 26 giây |
| Spiral flow ở 175 °C | 75 cm |
| Hạn dùng | 365 ngày ở 5 °C |

**Nhiệt độ khuôn và PMC ảnh hưởng tới Tg** (một nghiên cứu đăng trên Polymers năm 2021, với một EMC Tg cao): mẫu chỉ đúc, chưa PMC, có Tg khoảng 179, 189 và 199 °C khi đúc ở 165, 175 và 185 °C. Tg tham chiếu sau PMC 4 giờ ở 175 °C là khoảng 195 °C. Bài học: keo ra khỏi khuôn chưa đạt tính chất thiết kế, và nhiệt độ khuôn thay đổi vài độ cũng làm mức đóng rắn thay đổi.

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – khuôn – mã EMC*.
    - Mỗi recipe gắn với kết quả xác nhận: short-shot, ngoại quan, chiều dày keo, cong vênh, CSAM, mặt cắt.
    - Lưu đường cong vị trí và áp plunger của từng lần đúc. So với đường cong chuẩn là cách nhanh nhất để thấy viên keo sai, plunger kẹt hay keo đã cũ.
    - Không tăng áp hay đổi tốc độ để "chữa" thiếu keo khi chưa kiểm tra vent, chân không và hạn dùng của keo.
    - Recipe lò PMC đi cùng recipe đúc; đổi mã EMC là phải xem lại cả hai.

## 5. Mold Cure Oven: sấy sau đúc

Mold Cure Oven là lò đối lưu, chứa nhiều magazine strip cùng lúc, chạy theo một profile: tăng nhiệt, giữ ở nhiệt độ PMC nhiều giờ, rồi hạ nhiệt. Mục đích là cho phản ứng liên kết ngang chạy hết, để Tg, độ bền và độ bám dính của keo đạt giá trị trên datasheet.

| Điểm cần kiểm soát | Vì sao | Cách làm |
|---|---|---|
| Nhiệt độ đều trong buồng | Strip ở góc buồng sấy thiếu là lỗi khó phát hiện | Đo phân bố nhiệt độ buồng định kỳ bằng nhiều đầu đo |
| Thời gian giữ thực tế | Mở cửa giữa chừng để thêm hàng làm thời gian giữ của mẻ đang chạy sai đi | Tính giờ từ lúc buồng về lại nhiệt độ đặt, ghi theo mẻ |
| Thời gian chờ trước khi vào lò | Strip để lâu ngoài môi trường sẽ hút ẩm | Đặt giới hạn thời gian chờ theo quy trình |
| Quạt, cửa, gioăng | Quạt yếu làm nhiệt không đều; gioăng hở làm buồng không giữ nhiệt | Kiểm tra theo lịch bảo dưỡng |
| Dữ liệu mẻ sấy | Để truy vết khi có lỗi cong vênh, tách lớp | Ghi nhiệt độ, thời gian, magazine, lô vào hệ thống |

## 6. Bảo dưỡng khuôn

Chất tách khuôn nội (thường là sáp carnauba) có sẵn trong EMC thoát ra bề mặt khi đóng rắn. Theo thời gian, lớp này bị oxy hóa thành vết ố cứng trên mặt khuôn, cùng với cặn keo làm tắc vent. Vì vậy khuôn cần **làm sạch định kỳ**:

- **Làm sạch bằng keo melamine:** đúc vài lần bằng hợp chất melamine thay cho EMC. Một hướng dẫn của nhà cung cấp vật liệu nêu cách làm với khuôn transfer: dùng điều kiện đúc bình thường, nhiệt độ khoảng 170–180 °C, mỗi lần khoảng 5 phút, lấy ra kiểm tra và lặp lại tới khi sạch. Melamine giải phóng formaldehyde khi đóng rắn; hơi này có hại cho sức khỏe, REACH xếp formaldehyde vào nhóm chất rất đáng lo ngại và ngành đang dần chuyển sang vật liệu làm sạch khác. Cần hút khí tốt tại khuôn và đồ bảo hộ theo SDS của vật liệu.
- **Phục hồi lớp tách khuôn:** sau khi làm sạch, mặt khuôn mất lớp sáp nên strip dễ dính. Nhiều nơi chạy vài lần với vật liệu "điều hòa" khuôn hoặc keo có nhiều chất tách trước khi chạy hàng; quy trình cụ thể theo nhà cung cấp vật liệu và hãng máy.
- **Không cạo khuôn bằng dụng cụ cứng:** mặt khuôn và mép vent rất dễ trầy; vent mòn là bavia vĩnh viễn.

!!! warning "An toàn khi làm việc trong vùng khuôn"
    Press có lực kẹp lớn và khuôn luôn nóng (thường quanh 175 °C, khi làm sạch melamine cũng 170–180 °C). Trước khi đưa tay hay dụng cụ vào giữa hai khuôn để làm sạch, kiểm tra vent hay gỡ strip kẹt: dừng máy theo quy trình, khóa năng lượng (LOTO) cho cả truyền động press, transfer và khí nén, xác nhận bàn ép không thể di chuyển; dùng găng và dụng cụ chịu nhiệt. Không bypass cửa an toàn hay công tắc hai tay để thao tác khi press còn cấp năng lượng.

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Mặt khuôn, vent | Bavia tăng dần, vết ố trên keo, strip dính khuôn | Làm sạch theo lịch số lần đúc; rút ngắn lịch khi đổi keo |
| Plunger, pot | Áp transfer dao động, keo lọt khe, plunger kẹt | Vệ sinh, kiểm tra mòn, thay vòng/đầu plunger theo lịch |
| Điện trở, cảm biến nhiệt khuôn | Nhiệt độ khuôn dao động, lệch giữa các vùng | Đo bằng đầu đo tiếp xúc, so với số hiển thị |
| Bàn ép, cơ cấu kẹp | Bavia chỉ ở một phía khuôn | Kiểm tra song song, lực kẹp từng góc |
| Đường chân không | Mức chân không không đạt, rỗ tăng | Vệ sinh lọc, đường hút, kiểm tra gioăng |
| Chổi, hút làm sạch | Mảnh keo còn trên mặt khuôn | Thay chổi, kiểm tra lực hút |

## 7. Lỗi thường gặp và nguyên nhân

![Lỗi đúc hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Thiếu keo (short shot) | Góc hoặc cạnh xa gate chưa đầy | Vent tắc, chân không yếu, keo cũ (spiral flow giảm), thiếu viên, đẩy quá chậm | Kiểm tra vent, chân không, hạn dùng keo, khối lượng viên; chạy short-shot test |
| Rỗ khí, lỗ kim bề mặt | Lỗ trên mặt keo, rỗ bên trong khi soi | Cuốn khí do đẩy quá nhanh, keo ẩm, chân không yếu, áp giữ thấp | Giảm tốc độ đoạn lấp cavity, kiểm tra rã đông, tăng áp giữ |
| Bavia (flash, bleed) | Lớp keo mỏng tràn ra mặt substrate hoặc lên mặt lưng die | Lực kẹp thiếu, mặt kẹp mòn hoặc dính cặn, áp transfer cao, strip dày không đều | Làm sạch mặt kẹp, kiểm tra lực kẹp, giảm áp |
| Cong vênh | Strip vồng, kẹt loader, hút không phẳng ở bước sau | Thiếu PMC, lấy khỏi lò khi còn nóng, đổi chiều dày keo hoặc substrate | Kiểm tra profile lò PMC, đo cong vênh, xem lại thiết kế với nhóm sản phẩm |
| Tách lớp | CSAM thấy tách ở mặt keo – die hoặc keo – substrate | Bề mặt bẩn, substrate ngậm ẩm, keo đóng rắn thiếu, ứng suất | Kiểm tra bake substrate, thời gian chờ, PMC, làm sạch plasma nếu quy trình có |
| Nứt die | Vết nứt trên die, thường thấy sau CSAM hoặc test điện | Lực kẹp lớn với kiểu exposed die, die mỏng, mảnh keo kẹt trên mặt khuôn | Kiểm tra chiều dày die, lực kẹp, làm sạch khuôn |
| Dính khuôn, vết ố | Strip khó tách, mặt keo có vết loang | Khuôn bẩn, lớp tách khuôn đã mất, thời gian đóng rắn trong khuôn ngắn | Làm sạch và phục hồi lớp tách khuôn, kiểm tra thời gian đóng rắn |
| Lỗi chỉ ở một cavity | Cùng một vị trí trên strip lỗi lặp lại | Vent riêng cavity đó tắc, pot đó kẹt, nhiệt vùng đó lệch | So dữ liệu theo vị trí cavity, kiểm tra đúng pot, đúng vent |

!!! warning "Trước khi sửa recipe đúc"
    Lỗi xuất hiện đột ngột trên mọi sản phẩm thường do **keo hoặc khuôn**, không phải do recipe: lô keo mới, keo rã đông quá hạn, khuôn tới hạn làm sạch, chân không yếu. Kiểm tra bốn thứ này và so đường cong plunger với đường cong chuẩn trước. Tăng áp hay đổi tốc độ để che lỗi thường đẩy sang lỗi khác (bavia, rỗ) và làm hỏng cửa sổ quy trình cho các lô sau.

!!! note "Đọc thêm"
    - [EMC: bảo quản lạnh, rã đông, floor life, gel time và spiral flow](/material/emc/) – vật liệu đúc từ kho lạnh tới pot
    - [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/)
    - [CSAM](/back-end/csam/)
    - [Ball Mounter](/back-end/ball-mounter/) – công đoạn ngay sau, nơi cong vênh strip lộ ra rõ nhất
    - [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/) – tách lớp, popcorn: khi lỗi đúc thành lỗi ở khách hàng

## Tài liệu tham khảo

- Othman và cộng sự, The International Journal of Advanced Manufacturing Technology (2026), [Epoxy molding compound encapsulation process in IC packaging: a review at wafer and component levels](https://link.springer.com/10.1007/s00170-025-17196-x) (các bước đúc transfer, nguồn gây cong vênh, CTE điển hình, các lỗi đúc)
- CAPLINQ, [Hysol GR640HV – Black Epoxy Mold Compound](https://caplinq.com/hysol-gr640hv-black-epoxy-mold-compound-gr640hv.html) (điều kiện đúc, PMC, gel time, spiral flow, hạn dùng)
- Polymers (2021), [Cure Kinetics Modeling of a High Glass Transition Temperature Epoxy Molding Compound (EMC) Based on Inline Dielectric Analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812) (Tg theo nhiệt độ khuôn và sau PMC)
- CAPLINQ, [Melamine Mold Cleaners](https://storefront.caplinq.com/categories/semiconductor-mold-maintenance/melamine-cleaning-compounds) (cách làm sạch khuôn, nguồn gốc vết ố từ chất tách khuôn nội, cảnh báo formaldehyde)
- EESemi, [Molding/Plastic Encapsulation](https://www.eesemi.com/molding.htm) (quy trình transfer, kiểu lấp "cây thông" giữa các cavity)
- Panasonic Industry, [Molded Underfill (MUF) – Semiconductor Encapsulation Materials](https://industrial.panasonic.com/sa/products/pt/adv-sc-pkg-em/ecommuf) (cỡ hạt độn tối đa của keo MUF)
- USPTO, [US 7595017: Method for using a pre-formed film in a transfer molding process for an integrated circuit](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7595017) (màng tạo hình sẵn để lộ die khi đúc transfer)
- GlobalSpec, [JEDEC JESD22-B112C](https://standards.globalspec.com/std/14647106/jesd22-b112c) (phạm vi phương pháp đo cong vênh package, bản 11/2023)
- JEITA, [ED-7306: Measurement methods of package warpage at elevated temperature and the maximum permissible warpage](https://home.jeita.or.jp/tsc/std-pdf/ED-7306_E.pdf) (đo cong vênh, so sánh với JEDEC JESD22-B112)
