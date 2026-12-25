---
title: "Underfill Dispenser – bơm keo lấp khe dưới die flip chip"
date: 2026-12-16
tags: [underfill, dispenser, epoxy, flip chip, mao dẫn, jetting, recipe, CSAM]
summary: Máy bơm underfill làm gì, cấu tạo, nguyên lý chảy mao dẫn, các kiểu van bơm, đường bơm và wet-out, recipe chi tiết, quản lý vật liệu và các lỗi rỗ, thiếu keo, tràn keo.
draft: false
---
Sau khi rửa flux, die đã được hàn lên substrate nhưng mối hàn còn "trần". Die silicon và substrate hữu cơ giãn nở nhiệt rất khác nhau, nên mỗi lần nóng lên nguội đi, các bump phải gánh toàn bộ ứng suất. **Underfill** là lớp epoxy có hạt độn lấp kín khe giữa die và substrate, chia ứng suất đó ra cả diện tích die. Máy **Epoxy Dispenser** bơm lớp keo này.

![Vị trí máy bơm underfill trong line](h0-vi-tri-line.svg)

Với underfill mao dẫn (capillary underfill), máy không "ép" keo vào khe. Máy chỉ đặt một đường keo dọc mép die trên substrate đang được gia nhiệt. Lực mao dẫn tự kéo keo chảy vào khe hẹp, luồn qua hàng nghìn bump rồi lộ ra ở mép đối diện thành **fillet** (gờ keo quanh die). Việc của máy là đặt đúng lượng, đúng chỗ, đúng lúc và giữ nhiệt độ ổn định để keo chảy đều.

Bài này viết theo nguyên lý chung của **máy bơm keo tự động dùng cho đóng gói bán dẫn** (không theo một hãng cụ thể). Phần sấy đóng rắn underfill diễn ra ở lò Epoxy Cure Oven phía sau, xem bài [Epoxy Cure Oven](/back-end/epoxy-cure-oven/).

## 1. Máy bơm underfill làm gì trong một chu kỳ?

![Chu kỳ bơm underfill](h1-chu-ky.svg)

1. **Nạp strip và gia nhiệt:** strip vào băng tải, dừng trên bàn gia nhiệt (preheat). Substrate phải đạt nhiệt độ cài trước khi bơm, vì độ nhớt của keo phụ thuộc mạnh vào nhiệt độ.
2. **Nhận dạng:** camera tìm fiducial của strip, xác định vị trí từng unit. Unit bị đánh dấu hỏng từ trạm trước (bad mark) được bỏ qua.
3. **Đo chiều cao:** cảm biến (thường là laser) đo bề mặt để giữ khoảng cách kim hoặc vòi phun tới substrate đúng recipe, bù cho strip cong.
4. **Bơm lượt thứ nhất:** đặt một đường keo dọc một cạnh (kiểu I) hoặc hai cạnh (kiểu L) của die, cách mép die một khoảng nhỏ.
5. **Chờ chảy và bơm các lượt tiếp theo:** keo chảy vào khe; khi phần lớn đã vào, máy bơm lượt tiếp để đủ tổng lượng. Chia nhiều lượt giúp keo không tràn rộng ra ngoài.
6. **Chờ chảy hết (flow-out):** strip nằm trên bàn nóng (hoặc trạm post-heat) cho tới khi keo lộ ra ở các cạnh đối diện và tạo fillet.
7. **Ra máy:** strip sang unloader rồi vào lò cure. Một số máy có camera kiểm tra fillet và vùng keo lan trước khi ra.

!!! note "Thời gian là một phần của recipe"
    Ở máy này, *thời gian chờ* giữa các lượt và thời gian chờ chảy hết quan trọng không kém lượng keo. Bơm lượt sau quá sớm thì keo dồn lại ở mép và tràn rộng. Bơm quá muộn thì dòng chảy đã dừng, hai mặt keo gặp nhau dễ nhốt khí.

## 2. Cấu tạo máy

![Cấu tạo máy bơm underfill](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Van bơm (kim, vít xoắn, piston hoặc vòi phun jet) | Định lượng và đặt keo | Kim cong, tắc, mòn; vòi phun bám keo; lượng bơm trôi |
| Ống chứa keo (syringe) và bộ gia nhiệt | Chứa keo, giữ nhiệt độ keo ổn định | Hết keo giữa chừng, bọt khí khi lắp ống mới, nhiệt độ ống trôi |
| Gantry X/Y/Z | Đưa van tới từng unit theo đường bơm | Rơ, mòn ray làm đường keo lệch; tốc độ không đều làm keo dày mỏng |
| Camera | Tìm fiducial, căn vị trí unit, kiểm tra sau bơm | Đèn yếu, lấy nét sai, offset camera–kim lệch |
| Cảm biến chiều cao | Giữ khoảng cách kim/vòi tới bề mặt | Đọc sai trên bề mặt bóng hoặc tối; bẩn kính cảm biến |
| Bàn gia nhiệt (preheat, dispense, post-heat) | Giữ substrate ở nhiệt độ cài | Nhiệt độ không đều trên bàn, hút chân không yếu, strip không áp sát bàn |
| Cân hiệu chuẩn | Cân lượng keo bơm thử để tự chỉnh | Cân bẩn, đặt máy rung, hiệu chuẩn cân quá hạn |
| Trạm lau, xả keo (purge) | Làm sạch đầu kim/vòi, đẩy keo cũ ra | Giấy lau hết, xả không đủ trước khi chạy |
| Trạm hiệu chuẩn vị trí kim | Đo lệch giữa kim và camera sau khi thay kim | Bỏ qua bước này sau khi thay kim là lỗi hay gặp |
| Băng tải | Đưa strip vào, ra các trạm | Độ rộng ray, cảm biến strip, kẹp giữ |

**Các dòng máy khác nhau ở đâu?**

- **Kiểu van bơm:** kim tiếp xúc (time-pressure, vít xoắn, piston) hay vòi phun không tiếp xúc (jetting). Mục 3.2 so sánh.
- **Số đầu bơm:** một đầu hay hai đầu chạy song song để tăng năng suất; hai đầu thì phải hiệu chuẩn riêng từng đầu.
- **Số trạm gia nhiệt:** máy có trạm preheat và post-heat riêng cho phép bơm unit này trong khi unit kia đang gia nhiệt hoặc đang chảy, nên năng suất cao hơn.
- **Kiểm soát lượng keo:** có cân và tự bù lượng theo kết quả cân hay không.
- **Kiểm tra sau bơm:** có camera đo fillet và vùng keo lan ngay trên máy hay không.

## 3. Nguyên lý

### 3.1 Keo chảy vào khe nhờ mao dẫn

![Keo chảy mao dẫn vào khe dưới die](h3-mao-dan.svg)

Khe giữa die và substrate rất hẹp, nên keo được kéo vào bởi sức căng bề mặt, giống nước thấm vào khe giữa hai tấm kính. Mô hình mao dẫn đơn giản nhất cho dòng chảy giữa hai tấm phẳng (dạng mô hình Washburn) cho thấy thời gian để keo chảy hết một quãng đường L:

- **tỉ lệ thuận với độ nhớt** của keo,
- **tỉ lệ với bình phương quãng đường chảy** (die lớn gấp đôi thì thời gian chảy gấp khoảng bốn lần),
- **tỉ lệ nghịch với chiều cao khe**, với sức căng bề mặt và với mức độ keo thấm ướt bề mặt.

Thực tế phức tạp hơn mô hình. Một nghiên cứu cho thấy góc tiếp xúc và độ nhớt biểu kiến của keo có hạt độn thay đổi theo thời gian trong lúc chảy, và dùng một mô hình Washburn mở rộng để mô tả. Một nghiên cứu khác cho thấy mật độ bump càng dày thì cản dòng chảy càng lớn và thời gian lấp đầy càng dài. Nhưng mô hình đơn giản giải thích được những điều FSE gặp hằng ngày:

- **Gia nhiệt substrate** làm keo loãng ra nên chảy nhanh hơn. Đây là lý do bàn nóng là bộ phận quan trọng nhất của máy.
- **Die lớn hơn hoặc khe thấp hơn** thì thời gian chảy tăng rất nhanh; recipe cho sản phẩm mới không thể chép thời gian chờ từ sản phẩm cũ.
- **Bề mặt bẩn** (cặn flux, ẩm) làm keo thấm ướt kém: keo chảy chậm, chảy lệch, dễ nhốt khí. Máy bơm underfill là nơi hậu quả của khâu [rửa flux](/back-end/deflux/) lộ ra.

### 3.2 Các kiểu van bơm

![Các kiểu van bơm](h4-kieu-van.svg)

| Kiểu | Cách định lượng | Điểm mạnh | Điểm yếu |
|---|---|---|---|
| Time-pressure (thời gian – áp suất) | Đẩy khí nén vào syringe trong một khoảng thời gian | Đơn giản, rẻ | Lượng thay đổi theo mức keo còn trong syringe và theo độ nhớt |
| Vít xoắn (auger) | Vít quay đẩy keo qua kim | Ít phụ thuộc mức keo hơn time-pressure | Hạt độn mài mòn vít; cần vệ sinh kỹ |
| Piston (positive displacement) | Piston đẩy một thể tích cố định | Lượng ổn định | Cơ cấu phức tạp hơn, phải xả bọt kỹ |
| Vòi phun (jetting) | Bắn từng giọt nhỏ từ trên cao, không chạm bề mặt | Nhanh, không cần dò chiều cao chính xác như kim, đặt keo sát mép die được | Giọt bắn văng (satellite) nếu thông số sai; vòi phun cần bảo dưỡng định kỳ |

Kiểu nào thì lượng keo thật vẫn trôi theo độ nhớt, mà độ nhớt lại trôi theo nhiệt độ và tuổi của keo. Vì vậy máy hiện đại thường **cân lượng keo bơm thử** định kỳ và tự bù thời gian hoặc tốc độ để giữ đúng khối lượng.

### 3.3 Đường bơm, fillet và vùng keo lan

![Đường bơm và vùng keo lan](h5-duong-bom.svg)

- **Kiểu I (một cạnh):** keo đi một chiều qua die, mặt keo phẳng, ít nguy cơ hai dòng gặp nhau nhốt khí. Thời gian chảy dài nhất.
- **Kiểu L (hai cạnh):** quãng đường chảy ngắn hơn, nhanh hơn, nhưng hai dòng keo gặp nhau ở góc đối diện; nếu không đều, khí có thể bị nhốt lại ở đó.
- **Kiểu U hoặc bao quanh:** chỉ dùng khi có lý do riêng. Bơm kín bốn cạnh ngay từ đầu sẽ nhốt khí ở giữa die vì khí không còn đường thoát.

Phía cạnh bơm, keo luôn lan ra substrate rộng hơn nhiều so với fillet ở các cạnh còn lại. Vùng lan này (wet-out) phải nằm trong **vùng cấm** (keep-out zone) của thiết kế: không chạm tụ, pad hay linh kiện bên cạnh, không leo lên mặt die. Chia lượng keo thành nhiều lượt nhỏ là cách thường dùng để thu hẹp vùng lan, đổi lại mất thêm thời gian.

### 3.4 Vật liệu: rã đông, thời gian sống và bọt khí

Underfill một thành phần thường được bảo quản đông lạnh. Ví dụ, tài liệu kỹ thuật của một loại underfill flip chip (Henkel) ghi: bảo quản tối ưu ở **-40 °C**, thời hạn **274 ngày** ở nhiệt độ đó, work life **24 giờ ở 25 °C**. Tài liệu cũng yêu cầu để syringe đạt nhiệt độ phòng trước khi dùng, **dựng đứng** syringe khi rã đông, và **không đông lạnh lại** sau khi đã rã đông.

Những điểm cần nắm ở hiện trường:

- **Chưa rã đông xong:** keo lạnh đặc hơn, hơi ẩm có thể ngưng tụ trên syringe; lượng bơm sai và có nguy cơ lẫn ẩm.
- **Quá thời gian sống:** keo đặc dần do đã bắt đầu phản ứng; chảy chậm, rỗ nhiều hơn dù mọi thông số máy vẫn đúng.
- **Bọt khí trong syringe hoặc trong van:** bơm ra đường keo đứt đoạn, lượng thiếu, hoặc bọt đi thẳng vào khe dưới die.

Chuỗi lạnh từ lúc nhận hàng, nhãn theo dõi và lỗi bắt nguồn từ vật liệu: [Underfill epoxy: từ tủ đông -40 °C tới lò cure](/material/underfill-epoxy/).

## 4. Recipe máy bơm underfill

Recipe lưu cài đặt cho **một tổ hợp sản phẩm (die, substrate) + loại underfill + kiểu van**. Recipe được xác nhận bằng kết quả CSAM sau cure (không rỗ, lấp đầy), fillet đạt và vùng keo lan nằm trong vùng cấm.

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

### 4.1 Strip và nhận dạng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước strip, độ rộng ray | Theo bản vẽ strip | Ray hẹp làm strip cong, không áp sát bàn nóng |
| Fiducial strip, vị trí unit | Từ dữ liệu thiết kế | Dùng fiducial trên substrate, không dùng mép die |
| Bỏ qua unit hỏng | Bật, đọc theo bad mark hoặc dữ liệu từ trạm trước | Bơm vào unit đã hỏng là lãng phí keo và thời gian chờ |

### 4.2 Gia nhiệt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ substrate khi bơm | Theo tài liệu của vật liệu và xác nhận với nhà cung cấp keo (xem ghi chú dưới bảng TDS ở cuối mục 4) | Đo nhiệt độ trên bề mặt strip, không tin số cài của bàn |
| Thời gian preheat | Đủ để strip đạt nhiệt độ đều | Strip dày hoặc có carrier cần lâu hơn |
| Nhiệt độ ống keo, van | Theo hướng dẫn vật liệu và hãng máy | Van quá nóng làm keo bắt đầu đóng rắn ngay trong van |
| Hút chân không bàn | Bật | Strip không áp sát bàn thì nóng không đều, keo chảy lệch |

### 4.3 Lượng keo và hiệu chuẩn

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Khối lượng keo mỗi unit | Tính từ thể tích khe trừ thể tích bump, cộng phần fillet, rồi chỉnh theo kết quả thực | Thiếu keo: lấp không hết, fillet thấp. Thừa keo: tràn, leo lên mặt die |
| Chia lượt | Theo kích thước die và vùng cấm | Nhiều lượt hơn: vùng lan hẹp hơn, chậm hơn |
| Tần suất cân hiệu chuẩn | Đầu ca, sau khi thay syringe, thay kim, và định kỳ trong ca | Ghi kết quả cân để thấy lượng keo trôi theo tuổi vật liệu |
| Giới hạn tự bù | Theo quy trình | Máy phải bù quá nhiều là dấu hiệu keo đã đặc hoặc van có vấn đề, không phải để máy tự xử lý mãi |

### 4.4 Đường bơm và chuyển động

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu đường (I, L…) và cạnh bắt đầu | Theo thiết kế vùng cấm, ưu tiên kiểu đơn giản | Đổi cạnh bơm là đổi hướng dòng chảy, phải xác nhận lại bằng CSAM |
| Khoảng cách từ mép die | Đủ gần để keo chạm mép die, không chạm mặt die | Quá xa: keo lan ra substrate thay vì vào khe. Quá gần: kim chạm die |
| Chiều dài đường so với cạnh die | Ngắn hơn cạnh die một chút | Kéo quá góc die làm keo bò lên cạnh bên |
| Chiều cao kim / vòi phun | Theo loại van | Kim quá thấp chạm substrate, quá cao làm đường keo đứt |
| Tốc độ di chuyển khi bơm | Phối hợp với lưu lượng để đường keo đều | Tốc độ không đều ở đầu và cuối đường gây đọng keo |
| Kéo kim lên cuối đường (retract) | Có độ trễ ngắn | Thiếu độ trễ làm keo kéo sợi (tailing) |

### 4.5 Thời gian chờ

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Chờ giữa các lượt | Khi phần lớn keo lượt trước đã vào khe | Quan sát thực tế trên mẫu, rồi cố định trong recipe |
| Chờ chảy hết (flow-out) | Đến khi fillet lộ đủ ở các cạnh đối diện | Thiếu thời gian: lấp chưa hết khi strip đã nguội |
| Thời gian tối đa từ rửa flux tới bơm | Theo quy trình | Strip để lâu ngoài môi trường hút ẩm, bẩn thêm |

### 4.6 Vật liệu

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Thời gian rã đông | Theo tài liệu vật liệu | Ghi giờ lấy ra khỏi tủ và giờ lắp lên máy |
| Thời gian sống trên máy | Theo tài liệu vật liệu; ví dụ đã công bố 24 giờ ở 25 °C | Đặt cảnh báo trên máy; keo trên van nóng có thể hết hạn sớm hơn |
| Xả keo khi lắp syringe mới | Đến khi keo ra liên tục, không bọt | Bỏ qua là nguồn bọt khí hay gặp |
| Xả keo khi máy chờ lâu | Theo thời gian chờ | Keo đứng yên trong kim nóng đặc dần |

### Ví dụ thông số vật liệu đã công bố

Bảng dưới lấy từ tài liệu kỹ thuật (TDS) của một loại underfill flip chip có bán trên thị trường. Đây là **điều kiện của vật liệu**, không phải recipe máy, nhưng recipe máy phải nằm trong các giới hạn này.

| Hạng mục | Giá trị trong TDS |
|---|---|
| Loại | Epoxy một thành phần, đóng rắn bằng nhiệt, cho flip chip |
| Độ nhớt ở 25 °C | 3500 mPa·s |
| Hàm lượng hạt độn | 60% khối lượng |
| Nhiệt độ substrate (ghi dưới điều kiện snap cure) | 60–80 °C |
| Đóng rắn nhanh (tham khảo) | 7 phút ở 160 °C |
| Tg (TMA) | 127 °C |
| CTE dưới / trên Tg | 28 / 105 ppm/°C |
| Bảo quản | -40 °C, 274 ngày |
| Work life ở 25 °C | 24 giờ |

Lưu ý: nhà sản xuất ghi rõ điều kiện đóng rắn chỉ là hướng dẫn; điều kiện thật phụ thuộc thiết bị, cách xếp tải trong lò và nhiệt độ thật của lò. Dòng nhiệt độ substrate 60–80 °C nằm ngay dưới điều kiện snap cure trong mục đóng rắn, TDS không ghi rõ đó là nhiệt độ lúc bơm; trước khi dùng làm nhiệt độ bàn bơm, hỏi lại nhà cung cấp keo. TDS cũng không nói 24 giờ work life tính từ lúc rã đông xong hay từ lúc mở hộp.

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – loại underfill – kiểu van*.
    - Mỗi recipe gắn với kết quả xác nhận: CSAM sau cure, đo fillet, đo vùng keo lan, số mẫu và ngày.
    - Khối lượng keo, nhiệt độ substrate và thời gian chờ là một bộ: đổi một thứ thì phải xác nhận lại.
    - Lưu kết quả cân hiệu chuẩn theo ca và theo lô keo để thấy keo trôi theo tuổi.
    - Đổi lô keo, đổi nhà cung cấp keo hoặc đổi kiểu van là thay đổi quy trình.

## 5. Kiểm tra sau bơm

| Hạng mục | Cách kiểm | Ghi chú |
|---|---|---|
| Fillet | Camera trên máy hoặc kính hiển vi: có đủ ở các cạnh, chiều cao, liên tục | Tiêu chuẩn fillet theo spec sản phẩm |
| Vùng keo lan | Đo chiều rộng phía cạnh bơm | Không chạm linh kiện, pad trong vùng cấm |
| Keo trên mặt die | Soi bề mặt | Keo leo lên mặt die gây vấn đề cho bước sau (mold, tản nhiệt) |
| Lấp đầy và rỗ | [CSAM](/back-end/csam/) sau cure; cắt mặt cắt khi cần | Phương pháp chính để xác nhận recipe |

Theo mục lục công khai, tiêu chuẩn IPC J-STD-030A (cho underfill cấp bo mạch) có các mục về đóng gói và bảo quản vật liệu, mẫu bơm, dòng chảy, rỗ, đóng rắn và xử lý sự cố (chảy không đủ, đóng rắn không đủ); dùng làm khung tham khảo khi viết quy trình đánh giá vật liệu và quy trình bơm.

## 6. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Kim, vòi phun | Đường keo đứt, lệch, kết quả cân dao động | Thay kim, vệ sinh vòi phun theo lịch; hiệu chuẩn vị trí sau khi thay |
| Van, vít xoắn, piston | Lượng keo trôi dần, máy phải bù nhiều | Tháo vệ sinh, thay chi tiết mòn do hạt độn |
| Cân | Kết quả cân nhảy | Vệ sinh, kiểm tra rung, hiệu chuẩn bằng quả cân chuẩn |
| Bàn gia nhiệt | Keo chảy lệch về một phía, chảy chậm ở một vùng | Đo phân bố nhiệt độ trên bàn, kiểm tra hút chân không |
| Cảm biến chiều cao | Kim chạm substrate hoặc đường keo đứt ở vùng strip cong | Vệ sinh, kiểm tra với mẫu chuẩn |
| Camera | Căn vị trí chập chờn | Vệ sinh ống kính, kiểm tra đèn, hiệu chuẩn camera–kim |
| Trạm lau | Đầu kim dính keo khô | Thay giấy lau, kiểm tra hành trình lau |

!!! warning "An toàn khi bảo dưỡng máy bơm underfill"
    Bàn gia nhiệt, ống keo và van đều nóng: chờ nguội hoặc đeo găng chịu nhiệt trước khi chạm. Trước khi đưa tay vào vùng gantry hay tháo van: dừng máy, khóa năng lượng (LOTO) theo quy trình của khách và hãng, không bypass công tắc cửa. Xả áp khí nén cấp cho syringe trước khi tháo syringe hay kim để keo không phun ra. Epoxy chưa đóng rắn có thể gây kích ứng da: đeo găng và kính theo SDS của vật liệu, lau keo dính bằng dung môi được phép, bỏ giấy lau và syringe cũ theo quy định chất thải của nhà máy.

## 7. Lỗi thường gặp và nguyên nhân

![Lỗi underfill hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Rỗ (void) | Đốm trên CSAM, thường ở góc xa cạnh bơm hoặc chỗ hai dòng gặp nhau | Cặn flux, ẩm, bọt trong keo, lượt sau bơm sai thời điểm, kiểu L không đều | Kiểm tra khâu rửa, bake, xả bọt, thời gian chờ giữa lượt |
| Lấp không hết | Vùng trống lớn trên CSAM, fillet thiếu ở cạnh đối diện | Thiếu keo, substrate nguội, keo hết thời gian sống, thời gian chờ ngắn | Cân lại, đo nhiệt độ strip, kiểm tra tuổi keo |
| Tràn keo, vùng lan rộng | Keo chạm linh kiện hoặc pad bên cạnh | Thừa keo, bơm một lượt quá nhiều, bơm xa mép die, substrate quá nóng | Chia lượt, chỉnh khoảng cách, kiểm tra cân |
| Keo leo lên mặt die | Vệt keo trên mặt die | Kim quá gần, đường keo quá dày, kéo quá góc die | Chỉnh khoảng cách và chiều dài đường |
| Fillet không đều | Fillet cao một bên, thấp một bên | Bàn nóng không đều, strip cong, die nghiêng | Đo phân bố nhiệt độ, kiểm tra Post-AOI về độ nghiêng |
| Kéo sợi, giọt văng | Sợi keo hoặc chấm keo ngoài ý muốn | Retract sai, thông số jet sai, vòi phun bẩn | Chỉnh độ trễ, vệ sinh vòi phun |
| Lượng keo trôi | Kết quả cân lệch dần trong ca | Keo đặc dần theo thời gian, mức keo trong syringe giảm (time-pressure), van mòn | Theo dõi xu hướng cân, thay keo đúng hạn |

!!! warning "Trước khi tăng lượng keo hay tăng nhiệt độ"
    Rỗ và lấp không hết thấy trên CSAM thường có gốc ở **trước** máy bơm: cặn flux, ẩm, die nghiêng. Tăng keo để "lấp cho đủ" dễ làm tràn sang vùng cấm, còn tăng nhiệt độ bàn quá mức có thể làm keo bắt đầu đóng rắn trong lúc đang chảy. Hãy xem vị trí rỗ trên ảnh CSAM: rỗ ở chỗ hai dòng keo gặp nhau gợi ý vấn đề đường bơm và thời gian chờ; rỗ rải rác quanh bump gợi ý cặn flux hoặc ẩm.

## Tài liệu tham khảo

- Henkel, [LOCTITE ECCOBOND UF 3912 – Technical Data Sheet](https://www.mouser.com/datasheet/2/773/ECCOBOND_UF_3912_EN-2328217.pdf) (ví dụ thông số vật liệu, bảo quản, rã đông, nhiệt độ substrate)
- IPC, [IPC J-STD-030A: Selection and Application of Board Level Underfill Materials (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+J-STD-030A-2014.pdf)
- MRS Online Proceedings, [Underflow Process for Direct-Chip-Attachment Packaging](https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/underflow-process-for-directchipattachment-packaging/C996EB9AB9F1030BA53A3629B01963B1) (mô hình Washburn mở rộng)
- Materials Transactions (2011), [Dynamic Filling Characteristics of a Capillary Driven Underfill Process in Flip-Chip Packaging](https://www.jstage.jst.go.jp/article/matertrans/52/10/52_M2011151/_article) (ảnh hưởng của độ nhớt và mật độ bump)
- Georgia Institute of Technology, [Evaluation, Optimization, and Reliability of No-Flow Underfill Process (luận văn thạc sĩ)](https://core.ac.uk/download/4675267.pdf) (bảo quản -40 °C, rã đông trước khi bơm)
- ASEAN Engineering Journal (2022), [Package-on-Package (PoP) Underfill Process Using a Material Dam Method](https://journals.utm.my/aej/article/download/17372/7910/61832) (bơm kiểu L, keo đóng rắn khi chảy chậm gây rỗ)
- IEEE Transactions on Components, Packaging and Manufacturing Technology (2022), [Effects of commercial no-clean flux on reliability of fine pitch flip-chip package with solder bumps and copper pillars](https://cora.ucc.ie/items/fba1ec64-e134-40dc-9e07-8136e708528b/full) (cặn flux và tách lớp underfill)
