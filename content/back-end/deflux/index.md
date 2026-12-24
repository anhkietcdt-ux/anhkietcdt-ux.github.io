---
title: "Deflux – rửa flux dưới die trước khi bơm underfill"
date: 2026-12-16
tags: [deflux, flip chip, underfill, DI water, recipe, độ sạch]
summary: Máy deflux làm gì sau lò reflow, cấu tạo máy rửa inline dạng phun, vì sao rửa dưới die khó, recipe chi tiết từng vùng, cách kiểm tra độ sạch và các lỗi hay gặp.
draft: false
---
Sau lò reflow, mối hàn đã hình thành nhưng **flux vẫn còn lại**: quanh bump, trên pad và nhất là trong khe hẹp giữa die và substrate. Máy **deflux** rửa sạch phần cặn này trước khi strip sang máy bơm underfill.

![Vị trí máy deflux trong line](h0-vi-tri-line.svg)

Cặn flux dưới die là thứ không ai nhìn thấy cho tới khi quá muộn. Underfill phải chảy kín khe dưới die và bám chặt vào cả die lẫn substrate. Cặn flux cản đường chảy, tạo rỗ, làm underfill bám kém rồi tách lớp khi gặp ẩm và chu kỳ nhiệt. Cặn có ion còn gây ăn mòn và rò điện giữa các bump.

Một nghiên cứu trên flip chip pitch nhỏ, bump hàn và bump trụ đồng, cho thấy mẫu dùng hai loại flux no-clean thương mại bị tách lớp nặng giữa underfill và solder mask sau thử nghiệm độ nhạy ẩm, và nứt bump sớm trong chu kỳ nhiệt (dưới 500 và dưới 1500 chu kỳ). Mẫu đối chứng dùng flux tan trong nước chạy tới 2000 chu kỳ chưa hỏng. Vì vậy nhiều line flip chip chọn flux tan trong nước kèm một bước rửa bắt buộc. So sánh flux no-clean và flux rửa nước, cách đọc mã flux: [Kem hàn và flux](/material/kem-han-flux/).

Bài này viết theo nguyên lý chung của **máy rửa inline dạng phun trong không khí (spray-in-air)** dùng cho strip trong đóng gói bán dẫn (không theo một hãng cụ thể). Máy rửa bo mạch SMT cũng có cấu trúc tương tự, nhưng khe dưới die flip chip hẹp hơn và dày đặc bump hơn nhiều.

## 1. Máy deflux làm gì trong một chu kỳ?

![Các vùng mà strip đi qua](h1-chu-ky.svg)

Strip nằm trên băng tải và đi liên tục qua các vùng. Không có "chu kỳ" dừng lại như máy gắn hay AOI: thời gian strip ở trong mỗi vùng do **tốc độ băng tải** quyết định.

1. **Nạp strip:** strip từ loader vào băng tải. Strip mỏng, nhẹ cần được giữ để không bị tia phun thổi lật hoặc trôi lệch.
2. **Pre-wash (rửa sơ bộ):** phun nhẹ để làm ướt bề mặt, bắt đầu làm mềm cặn và rửa trôi phần dễ.
3. **Wash (rửa chính):** phun dung dịch rửa đã gia nhiệt, áp lực cao, từ trên và dưới. Đây là vùng hòa tan và đẩy cặn ra khỏi khe dưới die.
4. **Chemical isolation (cách ly hóa chất):** dao gió (air knife) thổi dung dịch bám trên strip và băng tải ra, hạn chế mang hóa chất sang vùng rinse.
5. **Rinse (tráng):** phun nước khử ion (DI) tuần hoàn để rửa phần dung dịch còn lại.
6. **Final rinse (tráng cuối):** phun DI sạch nhất, theo dõi điện trở suất để biết còn ion hay không.
7. **Dry (sấy):** dao gió và khí nóng thổi khô bề mặt và cố gắng đẩy nước ra khỏi khe dưới die.

Nước trong máy thường chảy **ngược chiều** với strip: nước sạch nhất vào ở final rinse, tràn dần về phía rinse rồi pre-wash và xả. Nhờ vậy, strip càng đi về cuối càng gặp nước sạch hơn.

!!! note "Thời gian chờ giữa reflow và deflux"
    Thời gian strip nằm chờ sau lò trước khi rửa là một biến số của quy trình. Nghiên cứu về rửa flip chip bump trụ đồng nêu trong phần tham khảo cho mẫu chờ 24 giờ, coi đó là trường hợp xấu nhất, và khuyên rửa trong vòng một giờ sau reflow. Line sản xuất nên quy định thời gian chờ tối đa và ghi lại theo lô, vì kết quả rửa được xác nhận ở một thời gian chờ nhất định.

## 2. Cấu tạo máy

![Cấu tạo máy rửa inline](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Băng tải và cơ cấu giữ strip | Đưa strip qua các vùng với tốc độ cố định, giữ strip không bị thổi bay | Tốc độ trôi, lưới mòn hoặc rách, strip kẹt ở mép, tấm giữ cong |
| Thanh phun (manifold) và béc | Tạo tia phun trên và dưới strip | Béc tắc, lệch góc, thanh phun lắp sai vị trí sau bảo dưỡng |
| Bơm và đồng hồ áp | Cấp dung dịch tới thanh phun | Áp tụt do lọc nghẹt, bơm hút khí, phớt mòn |
| Bể chứa và điện trở gia nhiệt | Giữ dung dịch ở nhiệt độ cài | Cảm biến nhiệt trôi, cặn bám điện trở, mức nước thấp |
| Dao gió cách ly | Hạn chế mang hóa chất sang vùng sau | Khe dao gió bẩn hoặc lệch, nước rinse bị nhiễm hóa chất |
| Hệ thống DI và cảm biến điện trở suất | Cấp nước tráng sạch ion | Hạt nhựa trao đổi ion cạn, cảm biến bẩn đọc sai |
| Theo dõi nồng độ | Đo nồng độ dung dịch rửa | Phương pháp đo bị cặn flux làm sai số |
| Vùng sấy | Dao gió và khí nóng làm khô strip | Quạt yếu, lọc khí bẩn, nhiệt độ thấp, nước đọng dưới die |
| Hút khí thải và tách sương | Hút hơi nước, hơi hóa chất | Hút yếu làm hơi ngưng lại trên strip và trong máy |
| Lọc tuần hoàn | Giữ dung dịch và nước sạch hạt | Lọc nghẹt làm tụt áp phun |

**Các dòng máy khác nhau ở đâu?**

- **Inline hay batch:** máy inline chạy liên tục theo băng tải, phun áp cao, có hướng, ở khoảng cách ngắn, hợp với line tự động nhưng đắt và chiếm chỗ. Máy batch (kiểu "máy rửa bát", sản phẩm xếp đứng yên trên giá, cánh phun quay ngược chiều) gọn hơn nhưng tia phun năng lượng thấp, thiên về làm ngập, khó đẩy dung dịch vào khe hẹp; phải nạp tay và làm gián đoạn dòng line.
- **Chỉ dùng nước DI hay dùng dung dịch rửa:** flux tan trong nước có thể rửa bằng DI nóng. Dung dịch rửa gốc nước có chất hoạt động bề mặt và chất hòa tan giúp làm mềm cặn và đi vào khe hẹp tốt hơn, đổi lại phải quản lý nồng độ và tráng kỹ hơn.
- **Thiết kế thanh phun:** có máy tăng dần năng lượng tia phun ở các thanh phía sau, có máy dùng tia hội tụ, tia dao động hoặc kết hợp phun dưới mặt chất lỏng. Mục đích đều là tạo dòng chảy đi xuyên qua khe dưới die.
- **Vật liệu bể và đường ống:** quyết định nhiệt độ tối đa của dung dịch. Một nghiên cứu nêu giới hạn thường gặp của bể nhựa polypropylene khoảng 71 °C, trong khi máy dùng polymer chịu nhiệt hơn có thể chạy khoảng 82 °C.
- **Nước tuần hoàn khép kín:** máy có hệ thống lọc than và hạt nhựa trao đổi ion để tái dùng nước, tiết kiệm nước nhưng thêm việc bảo dưỡng.

## 3. Vì sao rửa dưới die khó?

### 3.1 Khe hẹp và dòng chảy

![Dòng dung dịch trong khe dưới die](h3-khe-duoi-die.svg)

Rửa bề mặt trên die thì dễ. Phần khó nằm ở khe giữa die và substrate: rất thấp, rộng bằng cả die, và chi chít bump cản đường. Cặn flux trong khe phải trải qua ba bước:

1. **Làm mềm, hòa tan:** dung dịch thấm vào lớp vỏ ngoài của cặn, làm cặn mềm ra. Bước này cần thời gian, từ vài giây tới vài phút, và nhanh hơn khi dung dịch nóng hơn.
2. **Mở đường chảy:** tia phun có đủ năng lượng thì tạo ra các kênh chảy, đưa dung dịch mới vào sâu trong khe và kéo cặn ra.
3. **Tráng và sấy:** nước DI phải đi vào chính khe đó để kéo hết dung dịch và ion ra, rồi vùng sấy phải đẩy được nước ra.

Một bài báo kỹ thuật về rửa linh kiện có khe thấp nêu rằng với khe khoảng 25 µm (1 mil) trở xuống, khi đã đầy dung dịch và thấm ướt được, cần chênh áp hơn khoảng 0,07 bar (1 psi) để bắt đầu có dòng chảy. Khe hẹp hơn hoặc bề mặt khó thấm ướt có thể cần 0,7 bar (10 psi) trở lên. Bài báo cũng nêu áp ở ống góp của bơm thường được thiết kế khoảng 2,8–6,9 bar (40–100 psi) tùy loại béc; các thử nghiệm trong bài chạy khoảng 3,4–3,8 bar (49–55 psi).

### 3.2 Bốn yếu tố: hóa chất, nhiệt độ, thời gian, năng lượng tia phun

Bốn yếu tố này bù trừ cho nhau. Nhiệt độ cao hơn cho phép chạy băng tải nhanh hơn. Dung dịch mạnh hơn cho phép giảm nhiệt độ. Nhưng mỗi yếu tố đều có trần: nhiệt độ bị giới hạn bởi vật liệu máy và sản phẩm, áp phun bị giới hạn bởi việc strip bị thổi lệch, còn tốc độ băng tải bị giới hạn bởi năng suất.

![Ảnh hưởng của tốc độ băng tải và nhiệt độ](h4-thoi-gian-nhiet-do.svg)

Một nghiên cứu trên linh kiện chip khe thấp (bo SMT, không phải flip chip) cho thấy rõ điều này:

- **Thời gian là yếu tố mạnh nhất:** độ sạch dưới linh kiện đạt khoảng 95% ở 0,15 m/phút (0,5 fpm) nhưng chỉ khoảng 72% ở 0,46 m/phút (1,5 fpm).
- **Nhiệt độ giúp bù thời gian:** độ sạch đạt khoảng 93% ở 82 °C so với khoảng 74% ở 62 °C.

Con số cụ thể chỉ đúng cho bo, flux và dung dịch trong thử nghiệm đó. Xu hướng thì áp dụng chung: muốn tăng tốc băng tải phải có thứ khác bù vào, và phải xác nhận lại bằng kiểm tra độ sạch.

### 3.3 Tráng và nước DI

Dung dịch rửa có tính ion cao. Nếu tráng không hết, chính dung dịch rửa trở thành cặn. Final rinse dùng nước DI, và **điện trở suất** của nước là chỉ số theo dõi dễ nhất: nước càng ít ion thì điện trở suất càng cao.

Không có một tiêu chuẩn chung về điện trở suất nước tráng cho rửa flux. Các ý kiến chuyên gia trên một diễn đàn ngành (đăng 2009–2017) khác nhau khá xa: một người coi khoảng 1 MΩ·cm là mức tối thiểu cho rửa chính xác, một người khác cho rằng 0,1–1 MΩ·cm vẫn dùng được cho rửa flux và không nên xuống dưới 0,1 MΩ·cm; hệ thống mới cho nước khoảng 18 MΩ·cm (gần nước tinh khiết lý thuyết). Có người đổi hạt nhựa trao đổi ion khi điện trở suất tuần hoàn tụt về khoảng 10 MΩ·cm, có người ở 1–2 MΩ·cm. Ngưỡng cụ thể cho line do quy trình và kết quả kiểm tra độ sạch quyết định.

### 3.4 Sấy

Nước còn kẹt trong khe dưới die là rủi ro cho bước underfill: underfill có thể không thấm ướt được chỗ còn ẩm, và hơi nước thoát ra khi sấy underfill có thể tạo rỗ. Vùng sấy của máy rửa chủ yếu làm khô bề mặt. Nhiều quy trình thêm bước sấy (bake) riêng trước khi bơm underfill. Có cần bake hay không và ở nhiệt độ, thời gian nào là quyết định của quy trình, cần kiểm chứng bằng kết quả underfill (CSAM).

## 4. Recipe máy rửa

Recipe máy deflux lưu cài đặt cho **một tổ hợp sản phẩm + flux + dung dịch rửa**. Recipe được xác nhận bằng kiểm tra độ sạch dưới die và chất lượng underfill sau đó, không phải bằng việc strip trông sạch.

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Băng tải và tải sản phẩm

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ băng tải | Theo kết quả xác nhận độ sạch; xem ví dụ ở cuối mục | Tốc độ quyết định thời gian ở mọi vùng. Tăng tốc độ để kịp năng suất là thay đổi recipe, phải xác nhận lại |
| Cách đặt strip | Theo hướng đã xác nhận | Đổi hướng strip (die đi trước hay sau) có thể đổi dòng chảy dưới die |
| Cơ cấu giữ strip | Bật cho strip mỏng, nhẹ | Tấm giữ che bớt tia phun; kiểm tra chỗ bị che có sạch không |
| Khoảng cách giữa strip | Đều nhau | Strip dồn sát nhau che tia phun của nhau |

### 4.2 Vùng rửa (pre-wash và wash)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ dung dịch | Theo khuyến cáo của nhà sản xuất dung dịch rửa và giới hạn của máy | Cao hơn thì rửa tốt hơn, nhưng bay hơi nhiều hơn, nồng độ đổi nhanh hơn |
| Nồng độ dung dịch | Theo nhà sản xuất dung dịch; ví dụ đã công bố từ 5% tới 15% | Đo bằng phương pháp không bị cặn flux làm sai (xem 4.5) |
| Áp phun trên / dưới | Theo hãng máy; ví dụ đã công bố ở cuối mục | Trong ví dụ đã công bố, áp phía dưới thấp hơn phía trên; áp dưới quá cao có thể nâng strip lên |
| Thanh phun nào bật | Bật đủ theo recipe đã xác nhận | Tắt bớt thanh phun để giảm tạo bọt là thay đổi recipe |

### 4.3 Cách ly và tráng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Áp dao gió cách ly | Đủ để gạt dung dịch, không thổi lệch strip | Dao gió yếu làm hóa chất tràn sang rinse, điện trở suất nước tụt |
| Áp phun rinse trên / dưới | Trong ví dụ đã công bố ở cuối mục, bằng vùng wash | Nước tráng cũng phải đi vào khe dưới die |
| Nhiệt độ nước rinse | Theo quy trình | Nước ấm tráng nhanh hơn, nhưng tốn năng lượng |
| Điện trở suất final rinse | Ngưỡng theo quy trình; xem mục 3.3 | Đặt báo động thấp. Điện trở suất tụt dần là dấu hiệu hạt nhựa sắp cạn hoặc hóa chất tràn sang |

### 4.4 Sấy

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Áp / lưu lượng dao gió | Theo hãng máy | Quá mạnh có thể thổi lệch strip nhẹ |
| Nhiệt độ khí sấy | Dưới giới hạn của sản phẩm và carrier | Sấy bề mặt khô không có nghĩa khe dưới die đã khô |
| Bake sau rửa (nếu có) | Theo quy trình underfill | Ghi thời gian từ lúc rửa tới lúc bơm underfill |

### 4.5 Quản lý dung dịch

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Cách đo nồng độ | Phương pháp khuyến cáo của nhà sản xuất dung dịch | Khúc xạ kế rẻ và nhanh nhưng bị cặn flux làm sai rất nhiều (xem ví dụ dưới) |
| Tần suất đo | Ít nhất mỗi ca, hoặc theo dõi liên tục | Nồng độ trôi do bay hơi, do strip mang dung dịch ra, do cặn flux tích tụ |
| Bổ sung hóa chất / nước DI | Theo kết quả đo | Ghi lại mỗi lần bổ sung |
| Thay bể | Theo lượng cặn flux tích tụ hoặc theo lịch | Bể cũ đầy cặn rửa kém dù nồng độ đo được vẫn "đạt" |

Một bài báo về theo dõi nồng độ cho thấy: với dung dịch thật 15% nhiễm 1,8% nhựa thông (rosin), khúc xạ kế đọc ra từ 14% tới 28%. Trong một ví dụ thực tế, khúc xạ kế đọc gần 38% với cửa sổ quy trình 12,5–20%. Bài báo cũng nêu lượng flux tích tụ trung bình thường khoảng 1,5% (nhất là máy inline), trường hợp xấu khoảng 3%. Bài học: số đo khúc xạ kế tăng dần không có nghĩa dung dịch đặc hơn, có thể là bể đã bẩn.

### Recipe mẫu từ các nghiên cứu đã công bố

Hai ví dụ dưới đây lấy từ bài báo kỹ thuật, để thấy các thông số được ghi lại thế nào. **Không dùng thẳng làm recipe sản xuất.**

| Hạng mục | Rửa flip chip bump trụ đồng | Rửa linh kiện khe thấp trên bo SMT |
|---|---|---|
| Sản phẩm | Die 10 × 10 mm, 3721 bump, pitch 150 µm, bump trụ đồng 30 µm + SnAg 15 µm, substrate hữu cơ | 104 linh kiện khe thấp: chip cỡ 0402 tới 6032, SOT-23 và một MLF-68 |
| Flux | Flux dính tan trong nước, không chì | Flux trong kem hàn |
| Reflow trước khi rửa | Đỉnh 250 °C, trong nitơ (O2 dưới 200 ppm), chờ 24 giờ trước khi rửa | — |
| Máy rửa | Inline phun trong không khí | Inline |
| Dung dịch | Nước DI (10 MΩ) so với dung dịch gốc nước 5% | Dung dịch gốc nước 15% trong DI |
| Nhiệt độ rửa | (trong bảng ảnh của bài báo) | 62 °C, 72 °C, 82 °C |
| Áp phun trên / dưới | (trong bảng ảnh của bài báo) | Pre-wash 3,4 / 2,1 bar; wash 5,5 / 4,1 bar; cách ly 1,7 / 1,7 bar; rinse 5,5 / 4,1 bar |
| Tốc độ băng tải | 0,61 và 0,91 m/phút (2 và 3 fpm) | 0,15; 0,30 và 0,46 m/phút (0,5; 1 và 1,5 fpm) |
| Kết quả chính | Nước DI để lại cặn hữu cơ ở cả hai tốc độ; ở 0,91 m/phút mẫu rửa bằng DI không đạt sắc ký ion (acetate, formate, chloride) và hỏng chu kỳ nhiệt, HTSL, MSL-3. Dung dịch 5% đạt sắc ký ion và độ tin cậy ở cả hai tốc độ (ở 0,91 m/phút còn vết cặn rất nhỏ trên pad Au) | Độ sạch dưới linh kiện giảm mạnh khi tăng tốc độ; tăng nhiệt độ bù được một phần |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – flux – dung dịch rửa*.
    - Mỗi recipe gắn với một lần xác nhận độ sạch (phương pháp, số mẫu, ngày) và kết quả CSAM của underfill sau đó.
    - Tốc độ băng tải, nhiệt độ, nồng độ, áp phun là bộ bốn đi cùng nhau: đổi một thứ thì phải xác nhận lại.
    - Ghi nhật ký mỗi ca: nhiệt độ thực, áp thực từng vùng, nồng độ, điện trở suất final rinse, lượng hóa chất bổ sung.
    - Đổi flux hoặc đổi nhà cung cấp dung dịch rửa là thay đổi quy trình, không chỉ thay đổi vật tư.

## 5. Kiểm tra độ sạch

![Các cách kiểm tra độ sạch](h6-kiem-tra-do-sach.svg)

Strip ra khỏi máy trông sạch không có nghĩa là khe dưới die sạch. Các phương pháp kiểm tra thường dùng:

| Phương pháp | Thấy gì | Hạn chế |
|---|---|---|
| Soi kính hiển vi bề mặt | Cặn trắng, vệt nước, cặn quanh mép die | Không thấy dưới die |
| Nhấc die ra để soi mặt dưới (phá hủy) | Cặn còn lại trên bump, pad, mặt dưới die | Mất mẫu; cách nhấc die có thể làm bẩn hoặc làm sạch thêm |
| SEM/EDS | Cặn hữu cơ (nhiều carbon) trên bump và pad, rất rõ | Chậm, cần phòng lab |
| FTIR | Nhận dạng cặn hữu cơ của flux theo dải hấp thụ đặc trưng | Cần mẫu và người đọc phổ có kinh nghiệm |
| Sắc ký ion (IC), IPC-TM-650 2.3.28 | Định lượng từng loại ion: chloride, formate, acetate… | Phá mẫu để chiết, cần lab |
| ROSE, IPC-TM-650 2.3.25 | Tổng lượng ion quy đổi NaCl, nhanh | Không phân biệt loại ion, kém nhạy với nhiều loại flux mới |
| CSAM sau underfill | Rỗ và tách lớp của underfill, hệ quả của rửa kém | Phát hiện muộn, sau khi đã bơm underfill |

Trong nhiều năm, ngành SMT dùng giới hạn **1,56 µg/cm² NaCl tương đương** đo bằng ROSE, phương pháp được đánh giá là không còn phù hợp với phần lớn flux mới. Bản sửa đổi J-STD-001G Amendment 1 đưa ra yêu cầu độ sạch mới: nhà sản xuất phải có **bằng chứng khách quan** rằng quy trình rửa đủ sạch, tức dữ liệu thử nghiệm cho thấy sản phẩm không bị ảnh hưởng xấu khi sử dụng, ví dụ thử nghiệm điện trở cách điện bề mặt (SIR), có thể kết hợp sắc ký ion. Tài liệu IPC-WP-019 giải thích cách áp dụng. Với flip chip, bằng chứng mạnh nhất vẫn là kết hợp phân tích dưới die và kết quả độ tin cậy của package đã có underfill.

## 6. Bảo dưỡng những chỗ hay gây lỗi

!!! warning "An toàn trước khi mở máy"
    - Dừng máy, ngắt và khóa nguồn điện (LOTO) trước khi tháo béc, thay lọc hay thò tay vào vùng băng tải, dao gió, quạt. Không bypass công tắc nắp để quan sát tia phun khi máy đang chạy.
    - Dung dịch rửa có thể nóng tới khoảng 80 °C (nghiên cứu ở mục 3.2 chạy 62–82 °C): chờ nguội hoặc xả bể theo quy trình trước khi chạm vào bể, ống, điện trở gia nhiệt.
    - Đeo PPE (kính, găng chịu hóa chất) theo SDS của dung dịch rửa khi đo nồng độ, bổ sung hóa chất hoặc vệ sinh bể. Xả áp bơm trước khi tháo đường ống.

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Béc phun | Áp đồng hồ cao nhưng tia phun yếu hoặc lệch; có vệt cặn theo đường thẳng trên strip | Tháo vệ sinh béc, kiểm tra góc, thay béc mòn |
| Lọc tuần hoàn | Áp phun tụt dần | Thay lọc theo lịch; tăng tần suất khi lượng flux tăng |
| Bơm | Tiếng ồn, áp dao động, bọt khí | Kiểm tra mức chất lỏng, đường hút, phớt |
| Điện trở và cảm biến nhiệt | Nhiệt độ thực khác cài đặt, gia nhiệt chậm | So với nhiệt kế chuẩn, vệ sinh cặn trên điện trở |
| Hạt nhựa trao đổi ion | Điện trở suất final rinse tụt dần | Thay hoặc tái sinh theo ngưỡng; kiểm tra có hóa chất tràn sang không |
| Dao gió cách ly và sấy | Strip ra còn ướt, rinse bị nhiễm hóa chất | Vệ sinh khe dao gió, chỉnh góc và khoảng cách |
| Băng tải | Strip lệch, kẹt, tốc độ trôi | Hiệu chuẩn tốc độ, thay lưới hoặc xích mòn |
| Hút khí thải | Hơi nước đọng trong máy, nhỏ giọt lên strip | Kiểm tra quạt hút, ống, bộ tách sương |

## 7. Lỗi thường gặp và nguyên nhân

![Lỗi sau deflux](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Còn cặn dưới die | Cặn ở giữa khe khi nhấc die; rỗ hoặc tách lớp underfill trên CSAM | Băng tải nhanh, nhiệt độ hoặc nồng độ thấp, béc tắc, bể bẩn, thời gian chờ sau reflow dài | Kiểm tra lại bộ bốn thông số, áp thực từng thanh phun, tuổi bể |
| Cặn trắng | Lớp trắng quanh bump hoặc mép die | Flux bị nung quá trong lò, dung dịch không hợp flux, tráng không hết | Xem lại profile lò, độ tương thích flux–dung dịch, vùng rinse |
| Vệt nước, đốm | Vệt khô trên die hoặc substrate | Nước tráng bẩn, sấy yếu, nước nhỏ giọt từ nắp máy | Kiểm tra điện trở suất, dao gió sấy, hút khí thải |
| Strip lệch, lật, kẹt | Strip ra không đúng vị trí, cong | Áp phun dưới cao, cơ cấu giữ hỏng, băng tải mòn | Cân bằng áp trên/dưới, kiểm tra cơ cấu giữ |
| Bọt dày trong bể | Bọt tràn, bơm hút khí, áp dao động | Nồng độ sai, nhiệt độ thấp với dung dịch dễ tạo bọt, khí lọt vào đường hút | Kiểm tra nồng độ, nhiệt độ, đường hút; dùng chất chống bọt theo khuyến cáo của nhà sản xuất dung dịch |
| Pad đổi màu, ăn mòn | Pad xỉn sau rửa | Dung dịch không tương thích kim loại, tráng không hết, strip ướt lâu | Kiểm tra độ tương thích vật liệu, vùng rinse và sấy |
| Ion cao khi kiểm tra | Sắc ký ion vượt ngưỡng | Rinse kém, nước DI kém, hóa chất tràn sang rinse | Kiểm tra dao gió cách ly, hạt nhựa, áp rinse |

!!! warning "Trước khi chỉnh máy rửa"
    Rỗ underfill thấy trên CSAM chưa chắc do máy rửa. Hãy kiểm ba thứ trước: lô đó chờ sau lò bao lâu, nhật ký nồng độ và điện trở suất ca đó có bình thường không, và áp thực của từng thanh phun có đúng không. Giảm tốc độ băng tải để "chắc ăn" mà không tìm nguyên nhân sẽ che lỗi đi một thời gian rồi lỗi quay lại khi line cần tăng năng suất.

!!! note "Phối hợp với hai máy trước và sau"
    Máy rửa nhận đầu vào từ [máy gắn flip chip](/back-end/flip-chip-mounter/) (lượng flux nhúng) và [lò reflow](/back-end/reflow-oven/) (flux bị nung thế nào), và giao đầu ra cho [máy bơm underfill](/back-end/underfill-dispenser/); rửa kém thường lộ ra ở [CSAM](/back-end/csam/). Lượng flux tăng ở máy gắn hoặc profile lò nóng hơn đều làm cặn khó rửa hơn. Khi điều tra lỗi rửa, nên xem cả dữ liệu của hai máy này.

## Tài liệu tham khảo

- IEEE Transactions on Components, Packaging and Manufacturing Technology (2022), [Effects of commercial no-clean flux on reliability of fine pitch flip-chip package with solder bumps and copper pillars](https://cora.ucc.ie/items/fba1ec64-e134-40dc-9e07-8136e708528b/full)
- Circuits Assembly, [Defluxing of Copper Pillar Bumped Flip-Chips](https://circuitsassembly.com/ca/editorial/menu-features/37547-defluxing-of-copper-pillar-bumped-flip-chips-2.html) (IPC APEX 2022)
- SMTnet, [Higher Defluxing Temperature and Low Standoff Component Cleaning – A Connection?](https://smtnet.com/library/files/upload/Higher%20Defluxing%20Temperature%20and%20Low%20Standoff%20Component%20Cleaning%20-%20A%20Connection%202019.pdf) (IPC APEX 2019)
- SMTnet, [Fluid Flow Mechanics: Key to Low Standoff Cleaning](https://www.smtnet.com/library/files/upload/Fluid-Flow-Mechanics-Key-To-Low-Standoff-Cleaning.pdf)
- Circuits Assembly, [Advances in Concentration Monitoring and Closed-Loop Control](https://circuitsassembly.com/ca/magazine/23769-advances-in-concentration-monitoring-and-closed-loop-control.html)
- Indium Corporation, [Introduction to Aqueous Cleaning Equipment](https://documents.indium.com/qdynamo/download.php?docid=3380)
- Circuitnet Experts Panel, [What is the Proper DI Water Resistivity?](https://www.circuitnet.com/experts/59891.html)
- I-Connect007, [IPC-WP-019: The How-To Behind the Cleanliness Requirements in IPC J-STD-001G](https://iconnect007.com/article/128162/ipcwp019-the-howto-behind-the-cleanliness-requirements-in-ipc-jstd001g/128165/smt)
- ZESTRON, [Advanced Package Cleaning](https://zestron.com/usa/en/applications/semiconductor/advanced-package-cleaning) (vì sao phải rửa flux trước underfill)
- I-Connect007, [Process Considerations for Defluxing Ultra-Fine Pitch Die on CoWs](https://iconnect007.com/article/134533/zestron-to-present-on-defluxing-ultrafine-pitch-die-on-cows-at-ipc-apex-2023/134536/smt) (giới thiệu nghiên cứu, pitch dưới 25 µm)
