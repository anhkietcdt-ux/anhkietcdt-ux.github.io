---
title: "Wafer Sort – kiểm từng die trên wafer trước khi đóng gói"
date: 2026-12-23
tags: [wafer sort, prober, probe card, wafer map, bin, KGD, back-end]
summary: Wafer sort (probe test) kiểm điện từng die khi còn nằm trên wafer, ghi kết quả thành wafer map để line đóng gói chỉ lấy die tốt. Bài này đi qua chu kỳ của prober, ba họ probe card, overdrive và vết kim, cách đọc wafer map và bin, các lỗi hay gặp và những gì FSE ở line chip attach cần kiểm khi nhận wafer.
draft: false
---
Khi wafer tới [Flip Chip Mounter](/back-end/flip-chip-mounter/), máy không nhặt mọi die. Nó đọc **wafer map** và chỉ lấy những die đã được đánh dấu là tốt. Bản đồ đó được tạo ra ở chặng **wafer sort** (còn gọi là probe test, wafer probe, chip probing): mỗi die trên wafer được kim chạm vào pad hoặc bump, tester chạy bài test điện rồi xếp die vào một **bin**.

![Vị trí của wafer sort trong chuỗi](w0-vi-tri.svg)

Lý do làm ở mức wafer rất đơn giản: die hỏng bị loại càng sớm thì càng ít tốn tiền đóng gói nó. Một bài viết về sản phẩm die trần trên Semiconductor Digest nói thẳng rằng, lý tưởng nhất, các bài test cuối và bài sàng lọc được áp dụng ngay ở mức wafer. Với linh kiện công suất cần sàng lọc đầy đủ, một bài tổng quan năm 2026 ước tính test ở mức wafer chiếm khoảng một phần ba tổng chi phí test.

FSE ở line chip attach ít khi đứng máy prober, nhưng dùng kết quả của nó mỗi ngày: wafer map trong mounter, và vết kim trên pad hay bump. Bài này giúp đọc đúng hai thứ đó, và hiểu khi nào một lỗi ở line mình thật ra bắt đầu từ wafer sort.

## 1. Wafer sort làm gì trong một chu kỳ

Một hệ wafer sort gồm ba khối: **tester** (phát tín hiệu, đo, phán định), **probe card** (tấm kim chạm vào die) và **prober** (máy cơ khí nạp wafer, căn chỉnh và đưa die lên chạm kim). Một vòng làm việc của prober, mô tả ở mức nguyên lý chung:

1. **Nạp wafer.** Loader lấy wafer từ cassette, xoay để tìm notch (pre-align) và thường đọc mã wafer.
2. **Đặt lên chuck.** Wafer được hút chân không trên chuck. Nếu test nóng hoặc lạnh, chuck được đưa về nhiệt độ cài đặt.
3. **Căn wafer.** Camera nhìn xuống tìm các mẫu nhận dạng trên wafer, bàn xoay góc θ cho hàng die song song trục X, rồi xác định gốc tọa độ (die tham chiếu).
4. **Căn kim với pad.** Camera nhìn lên, gắn theo chuck, tìm vị trí đầu kim. Máy tính độ lệch giữa đầu kim và pad, theo X, Y, θ và chiều cao Z.
5. **Chạm và overdrive.** Bàn nâng die lên tới điểm chạm đầu tiên, rồi nâng thêm một đoạn gọi là overdrive (overtravel) để kim có đủ lực tiếp xúc.
6. **Test.** Tester chạy chương trình trên một hoặc nhiều die cùng lúc (multi-site), trả kết quả bin cho từng die.
7. **Bước sang die kế tiếp.** Bàn hạ xuống, dịch một bước die (index), lặp lại. Sau một số lần chạm hoặc một khoảng thời gian, máy đưa kim xuống tấm làm sạch và có thể căn lại kim.
8. **Trả wafer.** Wafer về cassette, prober và tester ghi file wafer map.

Một tài liệu giới thiệu probe card của SW Test Workshop mô tả đúng các trục căn chỉnh này (X/Y, θ và Z), việc dùng camera nhìn lên và nhìn xuống, và việc máy có thể tự căn lại trong lúc probe. Tài liệu đó cũng nêu yêu cầu đầu kim rơi trong khoảng **±10 µm** theo X và Y quanh vị trí pad (tài liệu năm 1998, pad lúc đó lớn hơn hiện nay; với pad và bump nhỏ, dung sai còn chặt hơn).

## 2. Cấu tạo

![Ba khối của hệ wafer sort](w1-cau-tao.svg)

| Khối | Bộ phận | Việc nó làm | Hay hỏng hoặc lệch ở đâu |
|---|---|---|---|
| Tester | Test head | Chứa mạch đo, đặt sát probe card để đường tín hiệu ngắn | Kênh đo hỏng làm lỗi chỉ ở một site |
| Giao tiếp | Pogo tower / interface | Nối các kênh của test head xuống PCB của probe card | Pin pogo mòn, bẩn, tiếp xúc chập chờn |
| Probe card | PCB, stiffener | Đi dây từ tester tới kim, giữ card phẳng | Cong vênh, nhất là khi test nóng |
| | Space transformer | Thu nhỏ khoảng cách từ PCB xuống bước của pad trên die | Đường nối hở |
| | Kim (probe) | Chạm pad hoặc bump | Mòn, bẩn, cong, lệch độ phẳng |
| Prober | Loader | Lấy wafer từ cassette, pre-align, đọc mã | Lấy hụt, sai hướng notch |
| | Chuck | Hút chân không giữ wafer, tạo nhiệt độ test | Hút yếu, bề mặt bẩn, nhiệt độ không đều |
| | Bàn X-Y-Z-θ | Đưa từng die tới dưới kim, nâng lên chạm | Sai bước, sai chiều cao |
| | Camera nhìn xuống / nhìn lên | Tìm pad trên wafer và tìm đầu kim | Bẩn, mất hiệu chuẩn, sai ánh sáng |
| | Cleaning unit | Tấm mài hoặc tấm làm sạch để kim chạm định kỳ | Tấm mòn quá hạn, sai loại |

Theo tài liệu năm 1998 nói trên, giao tiếp tester – probe card không có chuẩn chung; kiểu docking trực tiếp (test head đặt ngay lên interface) cho tốc độ cao nhất, còn kiểu nối cáp qua pogo thì chậm hơn. Vì vậy mỗi tổ hợp tester – prober – probe card thường được dựng và bảo trì như một bộ.

## 3. Ba họ probe card

![Ba họ probe card](w2-ba-ho-kim.svg)

**Cantilever.** Kim kim loại (vonfram, hợp kim vonfram – rheni, BeCu...) gắn nghiêng trên một vòng epoxy, đầu kim cong xuống chạm pad. Đây là kiểu lâu đời nhất, rẻ và đặt làm nhanh. Theo một bài tổng quan năm 2026, card epoxy kiểu này thường làm việc ở pitch trên 100 µm, lực trên 10 g mỗi kim và số kim dưới vài trăm. Một chương sách mở về probe MEMS cho biết kim cantilever gặp giới hạn khi pitch xuống khoảng 50 µm hoặc nhỏ hơn. Kim nghiêng nên chủ yếu hợp với pad xếp một, hai hàng ở mép die.

**Vertical.** Kim thẳng đứng xuyên qua hai tấm dẫn hướng, khi bị nén thì cong nhẹ như lò xo (buckling beam). Kim đứng nên xếp được nhiều hàng pad và cả mảng bump trên toàn mặt die. Theo chương sách nói trên, kim vertical thường được dập từ hợp kim Paliney 7 hoặc BeCu, và bố trí ba hàng pad trở lên là phải dùng kim vertical. Trong bảng so sánh của bài tổng quan năm 2026 (bối cảnh linh kiện công suất), card vertical đạt mật độ tới khoảng 20.000 kim, còn cantilever dưới 500.

**MEMS.** Lò xo kim được chế tạo bằng [quang khắc](/back-end/quang-khac/) và mạ, giống cách làm vi cơ. Vị trí kim rất chính xác (một nhà sản xuất probe card nêu độ chính xác đặt kim dưới micron), lực nhỏ, nên dùng cho pitch mịn: bài tổng quan nêu pitch dưới 50 µm và lực dưới 5 g. Chương sách mở cho biết probe copper pillar hay microbump ở pitch mảng 40 µm cần tới kim kiểu MEMS, và card MEMS cho bộ nhớ có thể mang tới khoảng 60.000 kim để test cả wafer 300 mm chỉ trong 1–4 lần chạm. Đổi lại, chi phí ban đầu cao.

| | Cantilever | Vertical | MEMS |
|---|---|---|---|
| Bố trí pad | Mép die | Nhiều hàng, mảng bump | Mép die hoặc mảng, pitch mịn |
| Pitch tham khảo | Thường trên ~100 µm | Theo thiết kế | Dưới ~50 µm |
| Lực mỗi kim (theo một bài tổng quan) | Trên 10 g | Theo thiết kế | Dưới 5 g |
| Ưu điểm | Rẻ, làm nhanh | Mật độ cao, nhiều site | Chính xác, pitch mịn, nhiều kim |
| Hạn chế | Kim dài, cảm kháng lớn, ít site | Đắt hơn cantilever | Đắt, đặt làm lâu hơn |

Các con số trong bảng là mức tham khảo từ nguồn công khai, không phải giới hạn của một loại card cụ thể.

## 4. Nguyên lý tiếp xúc: overdrive, scrub, điện trở tiếp xúc

![Overdrive và vết kim](w3-overdrive-vet-kim.svg)

### 4.1 Overdrive và scrub

Bề mặt pad nhôm luôn có lớp oxit mỏng, bump hàn cũng vậy. Kim chỉ chạm nhẹ thì dòng điện phải đi qua lớp oxit, điện trở cao và không ổn định. Vì vậy sau điểm chạm đầu tiên, chuck được nâng thêm một đoạn **overdrive**. Kim bị nén, đầu kim trượt một đoạn ngắn trên pad (**scrub**), cào thủng lớp oxit và để lại **vết kim** (probe mark).

Tài liệu năm 1998 nêu khi căn tay, overdrive thường đặt 1–4 mil (khoảng 25–100 µm) tùy loại kim, và liệt kê bốn cách xác định mốc Z: điểm chạm đầu tiên, cảm biến mép, profiler và quan sát bằng mắt. Với bump, chương sách mở về probe MEMS ghi nhận điện trở tiếp xúc ổn định trên bump eutectic ở overdrive 25 µm (khoảng 3 gf), và trên copper pillar với đầu kim 9 µm ở overdrive 50 µm (5–6 gf). Đây là kết quả thí nghiệm đã công bố, không phải giá trị cài đặt chung.

### 4.2 Điện trở tiếp xúc và làm sạch kim

Đầu kim dần bám oxit nhôm, mạt kim loại và cặn hữu cơ. Điện trở tiếp xúc tăng, die tốt bắt đầu rớt bin open hoặc rớt các bài test đo dòng, áp. Theo tài liệu năm 1998, điện trở tiếp xúc điển hình là 300–500 mΩ với kim vonfram và 100–300 mΩ với BeCu. Bài tổng quan năm 2026 cho rằng dưới 1 Ω là mong muốn, ghi nhận điện trở có thể tăng 2–5 lần sau 10⁵–10⁶ lần chạm, và nêu một ví dụ làm sạch kim sau khoảng 30.000 lần chạm để giữ điện trở dưới 1 Ω. Vật liệu kim cũng ảnh hưởng: một bài trên Electronic Design giới thiệu hợp kim kim ít bị oxy hóa khi probe nóng, nhờ đó phải làm sạch thưa hơn so với kim vonfram thường.

Cách làm phổ biến là **làm sạch trực tuyến**: prober đưa kim chạm xuống một tấm mài hoặc tấm đàn hồi có hạt mài theo chu kỳ. Một nhà sản xuất probe card khuyến cáo đây là cách hiệu quả nhất để giữ điện trở tiếp xúc, nhưng cũng cảnh báo vật liệu làm sạch sai loại (tấm gốm cứng, phim có đế mềm, phim có hạt gốm lớn) có thể mài mòn đầu kim không đều, làm mất độ phẳng của kim, thậm chí hỏng kim. Bài học chung: **tấm làm sạch, chu kỳ làm sạch và overdrive khi làm sạch phải theo khuyến cáo của nhà sản xuất card**, không tự thay bằng loại khác.

### 4.3 Nhiệt độ làm kim dịch vị trí

Khi test nóng hoặc lạnh, probe card nhận nhiệt từ chuck và giãn nở, nên vị trí đầu kim trôi dần. Một nghiên cứu tại SW Test 2019 về độ ổn định vết kim ở 150 °C ghi nhận vết kim bắt đầu dịch ngay khi probe, lệch tới khoảng 7 µm sau khoảng 380 lần chạm, và chỉ về lại gần 0 sau mỗi lần căn lại. Căn lại cố định 20 phút một lần giữ độ lệch tối đa 9 µm; sau khoảng 30 phút đầu, lượng bù ở mỗi lần căn nhỏ dần. Nếu không căn lại đúng lúc, vết kim chạm mép pad. Đây là lý do khi đổi sang test nóng, máy thường cần thời gian ổn định nhiệt và chu kỳ căn kim dày hơn.

## 5. Vết kim và chuyện của các chặng sau

Vết kim không vô hại. Nó là chỗ chặng sau phải hàn dây hoặc gắn bump lên.

**Với pad nhôm (wire bond).** Một tài liệu tổng hợp tại SW Test 2016 kết luận overdrive là yếu tố ảnh hưởng mạnh nhất tới diện tích vết kim và độ biến dạng nhôm. Vết nứt lớp dưới pad tăng khi overdrive lớn và chạm nhiều lần, giảm khi lớp nhôm dày hơn. Mối bond đặt trên vết kim to, sâu, gờ cao bị bong và có lực shear yếu nhất. Một nghiên cứu khác tại SW Test 2007 dùng chính các thông số vận hành của prober (overtravel, undertravel, tốc độ chuck) làm biến để kiểm soát hư hại pad.

**Với bump (flip chip).** Kim có thể làm móp đỉnh bump. Theo một nhà sản xuất vật liệu hàn, khi đó bump có thể cần reflow lại để trở về dạng bán cầu, tránh void trong mối hàn flip chip sau này. Chương sách mở về probe MEMS cũng ghi nhận vết scrub khoảng 9 µm trên copper pillar ở pitch 50 µm. Bài [Wafer Bumping](/back-end/bumping/) đã nói về bước reflow này.

| Dấu hiệu ở line sau | Có thể bắt nguồn từ wafer sort khi | Cách kiểm |
|---|---|---|
| Void trong mối hàn bump, lặp ở cùng vị trí bump | Vị trí đó trùng chỗ kim chạm, đỉnh bump bị móp | So vị trí void trên [X-ray](/back-end/x-ray/) với sơ đồ kim của card |
| Non-wet ở một số bump, chỉ một số lot | Vết kim sâu, bề mặt bump bẩn sau probe | Soi đỉnh bump trên die mẫu; so lot đã probe lại và chưa probe lại |
| Bong bond, shear thấp trên pad nhôm | Vết kim to, sâu, gần mép pad | Xem ảnh vết kim của lot; so với lot bình thường |
| Die tốt ở sort nhưng hỏng ở test cuối, tập trung theo vùng wafer | Nứt lớp dưới pad do overdrive | Phân tích lỗi, không chỉnh máy ở line mình trước khi có kết quả |

## 6. Wafer map và bin

![Wafer map và bin](w4-wafer-map.svg)

### 6.1 Bin là gì

Mỗi die sau test được gán một **bin**. Ví dụ trên Wikipedia: bin 1 là đạt, bin 10 là hở mạch, bin 11 là ngắn mạch. Trong thực tế có hai lớp:

- **Soft bin**: mã chi tiết theo bài test hỏng (hở tiếp xúc, ngắn tiếp xúc, chức năng, timing...) hoặc theo cấp chất lượng của die đạt.
- **Hard bin**: số ngăn phân loại mà tester dùng; nhiều soft bin được gom về một hard bin.

Một bản nháp của nhóm IEEE 1450.4 về ngôn ngữ test mô tả cách gom này, và việc tester đếm số lần mỗi bin xuất hiện **theo từng site**, dùng để báo động yield hoặc kích hoạt probe lại. Bảng mã bin là của chương trình test của khách, nên trước khi đọc map phải biết **bin nào là đạt**.

### 6.2 Ink hay map điện tử

Cách cũ là **chấm mực** lên die hỏng; máy gắn die nhìn thấy chấm mực và bỏ qua. Cách hiện nay là **map điện tử**: máy gắn đọc file kết quả theo tọa độ, không cần mực. Wikipedia ghi rằng bước chấm mực có thể bỏ nếu máy đóng gói đọc được map do thiết bị test tạo ra.

Chuẩn **SEMI E142** (Substrate Mapping) định nghĩa dữ liệu map cho wafer, frame, strip và tray, truyền qua giao tiếp SECS/GEM. Theo SEMI, năm 2026 đang có đề xuất bổ sung cách quy đổi hệ tọa độ XY của prober sang hệ tọa độ của E142, vì máy đóng gói chỉ hiểu hệ tọa độ E142, và việc khớp hai hệ là điều kiện để theo dõi từng die từ wafer qua đóng gói tới test cuối. Điều này cho thấy việc **lệch hệ tọa độ giữa máy test và máy đóng gói** là vấn đề có thật, đủ để cần chuẩn.

### 6.3 Cái gì phải khớp giữa map và wafer

| Yếu tố | Vì sao quan trọng | Hậu quả khi sai |
|---|---|---|
| Mã wafer | Map gắn với một wafer cụ thể | Lấy die theo map của wafer khác |
| Hướng notch | Map được ghi theo một hướng wafer | Map bị xoay, lấy nhầm die xấu |
| Gốc tọa độ, die tham chiếu | Điểm bắt đầu đếm hàng, cột | Lệch cả bản đồ một hàng hoặc một cột |
| Bước die | Khoảng cách giữa hai die | Càng đi xa càng lệch |
| Bin đạt | Bảng mã bin của chương trình test | Bỏ sót die tốt hoặc nhặt die hỏng |
| Mặt nhìn | Map được ghi khi nhìn từ một mặt nhất định của wafer | Nhìn từ mặt ngược lại thì map bị đối xứng gương |

## 7. Lỗi thường gặp và cách khoanh vùng

Wafer sort có lợi thế lớn khi khoanh vùng: dữ liệu đã có sẵn theo **die, site, vị trí trên wafer, thời gian và số lần chạm**. Cách đọc nhanh:

- Lỗi tập trung **ở một site** trong nhóm multi-site, trên mọi wafer: nghi kim, kênh tester hoặc đường nối của site đó.
- Lỗi tập trung **theo vùng wafer** (mép, tâm, vòng, một góc) và giống nhau giữa các wafer: nghi quy trình fab, hoặc độ phẳng chuck và độ phẳng kim.
- Lỗi **tăng dần theo số lần chạm**, hết sau khi làm sạch kim: nghi kim bẩn, chu kỳ làm sạch quá thưa.
- Lỗi **tăng sau khi đổi nhiệt độ** hoặc sau một khoảng thời gian chạy: nghi trôi vị trí kim do nhiệt, xem vết kim.
- Lỗi **mất đi khi probe lại** (retest): nghi tiếp xúc, không phải die hỏng. Tỷ lệ phục hồi khi retest cao là tín hiệu cần xem kim, không phải tín hiệu tốt.

| Hiện tượng | Nguyên nhân có thể | Kiểm gì trước | Xử lý |
|---|---|---|---|
| Yield một site thấp hơn các site khác | Kim của site đó mòn, cong; kênh tester lỗi | Xem yield theo site; soi kim; đổi site trong chương trình nếu được | Báo bên test, sửa hoặc thay card |
| Nhiều die rớt bin open rải rác | Kim bẩn, overdrive thiếu, độ phẳng kim kém | Điện trở tiếp xúc trên die mẫu; lịch sử làm sạch | Làm sạch theo quy trình; kiểm độ phẳng card ngoài máy |
| Vết kim lệch về một phía | Căn kim sai, trôi nhiệt, camera mất hiệu chuẩn | Ảnh vết kim theo thời gian chạy | Căn lại; hiệu chuẩn camera; tăng chu kỳ căn khi test nóng |
| Vết kim quá to, sâu | Overdrive lớn, chạm nhiều lần trên cùng pad | Số lần probe lại của die; cài đặt overdrive | Giới hạn số lần probe lại; xem lại overdrive với bên test |
| Lỗi theo vòng mép wafer | Chuck không phẳng, wafer cong, hút chân không yếu ở mép | Chân không chuck, độ phẳng chuck | Vệ sinh chuck, kiểm đường chân không |
| Mounter lấy nhầm die xấu | Map sai hướng, sai gốc, sai bin đạt | So vài die bin hỏng trên map với die thật (nếu có ink hoặc vết lạ) | Dừng, nạp lại map đúng; xem mục 8 |

Cách tách nguyên nhân theo vị trí, thời gian và máy được nói kỹ hơn ở bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

## 8. Áp dụng cho FSE ở line chip attach

Phần lớn FSE line back-end không sửa prober, nhưng là người **nhận wafer map** và thấy hậu quả đầu tiên khi map sai. Checklist khi nạp wafer mới vào mounter, nhất là với sản phẩm mới hoặc khi đổi nguồn wafer:

- Mã wafer trên wafer (hoặc trên frame) khớp với tên file map.
- Hướng notch khi nạp đúng với hướng map đã thống nhất.
- Die tham chiếu và gốc tọa độ khớp; kiểm vài die ở bốn góc và ở mép.
- Biết rõ mã bin nào là đạt; nếu có nhiều cấp đạt, biết cấp nào được dùng cho sản phẩm này.
- Số die đạt mounter đếm được khớp với số trong map.
- Biết map được ghi khi nhìn từ mặt nào của wafer; ở lần chạy đầu của sản phẩm mới, kiểm map có bị đối xứng gương không.
- Nếu wafer có ink, chế độ nhận ink trên mounter bật hay tắt đúng với cách khách quản lý.

Khi gặp lỗi lặp ở line mình, ba câu hỏi nên đặt cho bên test hoặc khách trước khi chỉnh máy:

1. Lot này đã probe bao nhiêu lần? Có probe lại toàn wafer hay một phần không?
2. Test ở nhiệt độ nào, có ảnh vết kim của lot không?
3. Die lỗi ở line mình có trùng vùng nào trên wafer map (mép, tâm, một site) không?

!!! warning "An toàn khi làm việc gần prober"
    Prober có bàn chuyển động nhanh, chuck có thể rất nóng hoặc rất lạnh, test head nặng và được treo trên tay đỡ. Chỉ thao tác theo quy trình của khách và của hãng: khóa năng lượng (LOTO) trước khi đưa tay vào vùng chuck hay dưới test head, chờ chuck về nhiệt độ an toàn, không bypass interlock cửa. Probe card là linh kiện nhạy tĩnh điện và rất đắt: cầm bằng mép, đeo dây ESD, không chạm vào kim, cất trong hộp chuyên dụng.

## 9. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Việc định kỳ | Vì sao |
|---|---|---|
| Tấm làm sạch kim | Thay theo số lần chạm hoặc khi mòn | Tấm mòn không còn làm sạch, điện trở tiếp xúc tăng |
| Chuck | Vệ sinh bề mặt, kiểm chân không, kiểm nhiệt độ bề mặt | Bụi làm wafer kênh, sai chiều cao chạm; nhiệt độ lệch làm sai kết quả test |
| Camera | Lau ống kính, hiệu chuẩn tương quan giữa camera nhìn lên và nhìn xuống | Sai tương quan là sai vị trí kim trên pad |
| Probe card | Kiểm độ phẳng, vị trí và chiều dài kim trên máy kiểm card ngoài line; ghi số lần chạm | Phát hiện kim cong, mòn trước khi yield rớt |
| Pogo tower, interface | Kiểm pin, vệ sinh tiếp điểm | Tiếp xúc chập chờn tạo lỗi ngẫu nhiên khó lần |
| Loader | Kiểm cảm biến wafer, đệm hút, căn chỉnh tay robot | Wafer trầy, vỡ, sai hướng notch |

Chu kỳ cụ thể theo khuyến cáo của hãng máy, hãng card và quy định của khách.

## 10. Liên hệ với các công đoạn khác

- **Wafer Bumping.** Sort thường làm sau bumping, nên kim chạm thẳng lên bump. Đỉnh bump bị móp có thể cần reflow lại.
- **Back Grinding và Wafer Dicing.** Sau sort, wafer được [mài mỏng](/back-end/back-grinding/) và cắt. Map phải đi theo wafer qua các bước này mà không đổi hướng hay gốc tọa độ. Lưu ý: bài [Dicing](/back-end/dicing/) trên site này là cắt strip sau đóng gói, khác với cắt wafer.
- **Flip Chip Mounter.** Đọc map để chỉ lấy die đạt. Sai hướng map là lỗi nghiêm trọng vì gắn die xấu vào substrate tốt.
- **Test cuối.** Die đạt ở sort vẫn có thể hỏng sau đóng gói. Khi khách cần die trần chắc chắn tốt (**KGD**, known good die), yêu cầu test và sàng lọc ở mức die sẽ cao hơn; JEDEC có tài liệu hướng dẫn mua die trần (JESD49) từ năm 1996.

!!! note "Đọc thêm"
    - [Wafer Bumping – tạo bump cho die flip chip](/back-end/bumping/) – chặng ngay trước wafer sort
    - [Back Grinding – mài mỏng wafer](/back-end/back-grinding/) – chặng ngay sau wafer sort
    - [Wafer map – đọc bản đồ die, từ file đến hình mẫu lỗi](/back-end/wafer-map/) – hệ tọa độ, E142, hình mẫu lỗi
    - [Flip Chip Mounter](/back-end/flip-chip-mounter/) – nơi wafer map được dùng
    - [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) – khi không đọc được map hoặc lấy nhầm die
    - [Vòng đời một con chip](/vong-doi/)

## Tài liệu tham khảo

- SW Test Workshop 1998 (Integrated Technology Corp.), [Introduction to Probe Cards: How They are Built & Tested](https://www.swtest.org/swtw_library/1998proc/PDF/T2_itc1.pdf)
- Chips (MDPI), E. Venuti, [Probe Card Technologies in Advanced Semiconductor Testing for Wide Band Gap Devices](https://mdpi-res.com/d_attachment/chips/chips-05-00018/article_deploy/chips-05-00018.pdf)
- IntechOpen, B. Tunaboylu, A. M. Soydan, [MEMS Technologies Enabling the Future Wafer Test Systems](https://library.oapen.org/bitstream/id/46efffb6-b197-4ad9-b4c3-935c4bef4e4b/58798.pdf)
- FormFactor blog, [MEMS vs. Traditional Probe Cards – A Detailed Comparison](https://www.formfactor.com/blog/2026/mems-vs-traditional-probe-cards-a-detailed-comparison/)
- FormFactor blog, [Four Pyramid Probe Card Cleaning Methods to Avoid](https://www.formfactor.com/blog/2019/four-pyramid-probe-card-cleaning-methods-to-avoid/)
- Evaluation Engineering / Electronic Design, [(Touched) Down, But Not Out](https://www.electronicdesign.com/home/article/21200579/touched-down-but-not-out)
- SW Test Workshop 2007, D. Miller, J. Broz, E. Robinson, [Control of Pad Damage Using Prober Operational Parameters](https://www.swtest.org/swtw_library/2007proc/PDF/S02_02_Broz_SWTW2007.pdf)
- SW Test Workshop 2016, S. Hunter, P. Brown, R. Wynder, [Effects of Probe Marks on Wirebonding](https://www.swtest.org/swtw_library/2016proc/PDF/T01_01_Hunter_SWTW2016.pdf)
- SW Test 2019, G. Tak, M. Shin, R. Kim, [Study on Thermal Stability of Probe Mark](https://www.swtest.org/library/2019proc/pdf/S09_02_Tak_SWTest_2019.pdf)
- Indium Corporation blog, [Reflow of Copper Pillar Microbumps](https://www.indium.com/blog/reflow-of-copper-pillar-microbumps/)
- Wikipedia, [Substrate mapping](https://en.wikipedia.org/wiki/Substrate_mapping)
- SEMI Standards Watch, [Major Revision Underway for SEMI E142](https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142)
- IEEE P1450.4 working group (bản nháp), [Binning](https://grouper.ieee.org/groups/1450/dot4/docs_for_wg_meetings/Binning.pdf)
- Semiconductor Digest, L. Gilg, J. Wolbert, [Die products: Standards provide key to progress](https://sst.semiconductor-digest.com/?p=36125)
