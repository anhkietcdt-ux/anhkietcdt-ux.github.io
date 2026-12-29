---
title: "EMC (epoxy mold compound): bảo quản lạnh, rã đông, floor life, gel time và spiral flow"
date: 2026-12-22
tags: [material, EMC, molding, bảo quản, rã đông, floor life, gel time, spiral flow, back-end]
summary: EMC là vật liệu già đi từng giờ kể từ lúc rời kho lạnh. Bài giải thích EMC gồm gì và có những dạng nào, đọc datasheet ở các dòng gel time, spiral flow, shelf life, cách giữ chuỗi lạnh và rã đông không để hơi nước ngưng tụ, cách quản lý floor life bằng nhãn, và cách tách lỗi đúc do vật liệu với lỗi do máy.
draft: false
order: 4
---
Ở công đoạn Molding, máy ép và khuôn chỉ làm đúng khi viên keo đến tay còn "đủ chảy". EMC (epoxy mold compound) là nhựa nhiệt rắn đã trộn sẵn chất đóng rắn và xúc tác, nên phản ứng vẫn chạy chậm trong lúc nằm kho, nằm trên xe đẩy và nằm trong bộ cấp viên. Keo càng già thì càng chảy ngắn, gel càng sớm. Lỗi do keo già trên line trông y hệt lỗi do máy: thiếu keo ở góc xa gate, rỗ, dính khuôn.

Bài này nói về **vật liệu**. Cấu tạo máy đúc, recipe và lò PMC xem ở [Molding](/back-end/molding/). Con số trong bài lấy từ datasheet và tài liệu công khai, chỉ để minh họa. Khi chạy thật, luôn lấy theo datasheet và hướng dẫn bảo quản của đúng mã EMC đang dùng.

## 1. EMC gồm gì và có những dạng nào

![Thành phần và ba dạng giao hàng của EMC](e0-thanh-phan-dang.svg)

EMC là vật liệu composite: **nhựa epoxy, chất đóng rắn phenolic, hạt độn silica, xúc tác, bột màu và chất tách khuôn**. Hạt độn chiếm phần lớn khối lượng: hai datasheet trong bài ghi 74% và 88%, một nghiên cứu dùng EMC có 83% silica cầu. Hạt độn kéo hệ số giãn nở nhiệt về gần silicon và giảm hút ẩm, nhưng làm keo đặc hơn.

Khi sản xuất, các thành phần được trộn ở nhiệt độ cao, làm nguội rồi nghiền. Lúc này keo ở trạng thái **B-stage**: phản ứng đã chạy một phần, keo vẫn là chất rắn giòn, gặp nóng thì chảy lại. Ở khuôn 175 °C, keo chảy, rồi gel. Một bài của Polymer Innovation Blog cho biết EMC điển hình chỉ đạt khoảng 40% chuyển hóa epoxy khi được đẩy ra khỏi khuôn; phần còn lại hoàn tất ở lò PMC.

Vì xúc tác đã có sẵn trong keo, **chỉ có nhiệt độ thấp mới kìm được phản ứng**. Đó là gốc rễ của toàn bộ chuyện bảo quản.

| Dạng | Dùng cho | Bảo quản (ví dụ đã công bố) | Điểm cần chú ý |
|---|---|---|---|
| Viên (tablet, pellet) | Transfer molding | 5 °C, hạn dùng 183–365 ngày (hai datasheet trong bài) | Cỡ viên khớp pot của máy; viên vỡ, sứt làm sai lượng keo mỗi shot |
| Hạt (granule) | Compression molding, wafer và panel | Theo datasheet của mã đó | Rải hạt đều trong cavity; hạt mịn dễ bay bụi và hút ẩm |
| Lỏng (liquid mold compound, LMC) | Compression molding cấp wafer, SiP, MUF | Một datasheet LMC: -40 °C, 12 tháng; rã đông 2 giờ; pot life 12 giờ ở 25 °C | Chuỗi lạnh giống [underfill](/material/underfill-epoxy/) hơn là giống EMC viên |

Một nhà phân phối chia viên EMC theo cỡ: viên rất nhỏ 5–8,5 mm (0,2–1,2 g), viên nhỏ 11–25 mm (1,5–30 g), viên thường 35–61 mm (20–400 g). Viên phải đúng đường kính và khối lượng mà pot và recipe của máy được thiết kế cho.

## 2. Đọc datasheet EMC: những dòng cần chú ý

Ví dụ từ trang thông số của hai loại EMC viên thương mại (gọi là A và B):

| Mục | EMC A | EMC B | Ý nghĩa ở hiện trường |
|---|---|---|---|
| Spiral flow ở 175 °C | 93 cm | 75 cm | Keo chảy được bao xa trước khi gel. So với chính nó theo thời gian, không so giữa hai mã khác nhau |
| Gel time ở 175 °C | 31 giây | 26 giây | Toàn bộ transfer phải xong trước mốc này, có biên an toàn |
| Bảo quản, shelf life | 183 ngày ở 5 °C | 365 ngày ở 5 °C | Đồng hồ thứ nhất, theo ngày, chỉ đúng khi kho giữ đúng nhiệt độ |
| Hạt độn | 88% | 74% | Hạt độn cao thì CTE thấp, keo đặc hơn |
| Hút ẩm | 0,2% | 0,52% | Keo hút ẩm nhiều hơn thì nhạy hơn với độ ẩm phòng và thời gian để mở túi |
| Viên | 16 mm, 7,3 g | 35 mm, 40 g | Phải khớp pot và lượng keo mỗi shot trong recipe |

Hai điều cần để ý khi đọc:

- **Datasheet thường không ghi floor life và thời gian rã đông.** Cả hai trang thông số trên đều không có hai dòng này. Chúng nằm ở hướng dẫn bảo quản riêng của nhà cung cấp, hoặc phải hỏi trực tiếp. Khi lắp máy hay buyoff, xin tài liệu này cùng lúc với datasheet.
- **Điều kiện đo phải đi kèm con số.** Spiral flow 93 cm ở 175 °C không so được với một con số đo ở 150 °C. Datasheet đáng tin luôn ghi nhiệt độ đo bên cạnh.

## 3. Spiral flow và gel time: hai con số mô tả cửa sổ chảy

![Spiral flow, gel time và sự suy giảm theo thời gian](e2-spiral-gel.svg)

### 3.1 Spiral flow

Spiral flow đo bằng một khuôn có rãnh xoắn ốc lắp trên máy ép transfer. Keo được nạp một lượng cố định, đẩy vào từ tâm, chảy dọc rãnh cho tới khi gel và dừng lại. Chiều dài chảy đọc theo vạch khắc trên khuôn, tính bằng cm hoặc inch.

Phương pháp chuẩn ASTM D3123 đo ở 150 °C và áp transfer 6,9 MPa. Theo phần mô tả của tiêu chuẩn, con số này phản ánh cùng lúc ba thứ: keo chảy lỏng dưới áp, độ nhớt khi chảy và tốc độ gel. Tiêu chuẩn cũng nói rõ spiral flow dùng tốt cho **kiểm soát chất lượng và nghiệm thu lô**, nhưng một mình nó không đủ để so khả năng đúc giữa các loại keo khác nhau. Datasheet EMC cho đóng gói bán dẫn thường đo ở 175 °C, gần nhiệt độ khuôn thực tế.

Ở hiện trường, spiral flow có ích nhất khi **so một lô với chính nó**: con số trên CoA (giấy chứng nhận lô), con số đo lúc nhận hàng nếu nhà máy có khuôn spiral, và con số đo lại khi nghi keo đã già.

### 3.2 Gel time

Gel time thường đo bằng tấm nóng: đặt một lượng keo nhỏ lên tấm đã ổn định nhiệt, vừa khuấy vừa kéo bằng que, bấm giờ tới khi keo hết kéo sợi và rời khỏi mặt tấm. Cách làm này giống phương pháp đo gel time của nhựa prepreg trong IPC-TM-650 2.3.18 (tấm nóng 171 °C). Hai datasheet EMC trong bài ghi gel time ở 175 °C.

Kết quả gel time phụ thuộc người đo (khi nào gọi là "hết kéo sợi"). Muốn so sánh theo thời gian thì giữ cùng người, cùng tấm nóng, cùng lượng keo.

### 3.3 Cả hai giảm dần khi keo nằm ngoài kho

Một nhà phân phối EMC ghi rõ: để keo ở nhiệt độ cao hơn mức bảo quản sẽ làm **giảm spiral flow và giảm gel time**. Nói cách khác, keo chảy ngắn hơn và gel sớm hơn, cửa sổ chảy hẹp lại từ cả hai phía.

Ngay cả trong kho lạnh, keo vẫn già đi, chỉ chậm hơn nhiều. Một sáng chế về xúc tác cho EMC đưa ví dụ: sau 70 ngày ở 5 °C, mẫu dùng xúc tác thông thường giảm spiral flow từ 39,5 xuống 33 inch, tức khoảng 16%; các mẫu dùng xúc tác "ẩn" (chỉ hoạt động khi nóng) chỉ giảm 1–1,5 inch, khoảng 3–5%. Đây là lý do mỗi mã EMC có shelf life riêng, và lý do không nên kéo dài shelf life bằng cảm tính.

Ở nhiệt độ phòng, quá trình này nhanh hơn nhiều, nên floor life tính bằng **giờ**. Một nghiên cứu trình bày tại Siam Physics Congress 2016 để EMC ở nhiệt độ phòng từ 0 đến 60 giờ trước khi đúc package QFN 5 × 5 mm, theo dõi spiral flow, gel time, độ nhớt, và thấy floor life ảnh hưởng rõ tới trôi dây, thiếu keo và tách lớp. Package flip chip không có dây bond, nhưng thiếu keo và tách lớp vẫn là rủi ro như vậy.

## 4. Chuỗi lạnh: hai đồng hồ của EMC

![Chuỗi lạnh và hai đồng hồ shelf life, floor life](e1-hai-dong-ho.svg)

EMC có hai đồng hồ. **Shelf life** tính bằng ngày, chạy trong kho lạnh, in trên nhãn của nhà sản xuất. **Floor life** tính bằng giờ, chạy từ lúc keo rời kho lạnh. Toàn bộ việc quản lý EMC là giữ cho hai đồng hồ này đúng và nhìn thấy được.

### 4.1 Nhận hàng

- Kiểm tra nhiệt độ thùng và chất làm lạnh khi nhận, trước khi ký.
- Đưa vào kho lạnh ngay; không để thùng nằm ở khu nhận hàng.
- Thùng đến nơi đã ấm: cách ly lô, báo nhà cung cấp, không đem ra dùng thử.

### 4.2 Kho lạnh

- Nhiệt độ **bằng hoặc thấp hơn** mức ghi trên datasheet. Các nguồn trong bài cho thấy mức thường gặp với EMC viên là khoảng 5 °C (hai datasheet), 4–6 °C (một sáng chế mô tả mức bảo quản lạnh điển hình), và một nghiên cứu giữ ở 2 °C. EMC viên không cần tủ đông sâu như underfill, nhưng LMC thì có thể cần (ví dụ -40 °C).
- **Giữ độ ẩm thấp.** Một nhà phân phối cảnh báo hơi nước ngưng tụ hoặc độ ẩm trên 50% có thể làm keo đóng rắn chậm, gây lỗi đúc và làm giảm tính chất của keo. Nên lấy mức này làm trần cho kho và khu rã đông.
- Có báo động nhiệt độ và ghi log; sắp xếp FIFO theo hạn dùng.

### 4.3 Rã đông

Mục đích giống underfill: viên keo về nhiệt độ phòng **mà không có hơi nước ngưng tụ lên viên**.

- **Không mở túi nhựa khi keo còn lạnh.** Viên lạnh gặp không khí phòng sẽ đọng hơi nước trên bề mặt, gây lỗi khi đúc.
- **Thời gian rã đông phụ thuộc khối lượng thùng và nhiệt độ kho.** Một nhà phân phối ghi: thùng 15 kg từ 5 °C cần khoảng 4 giờ để cân bằng nhiệt, thùng lạnh hơn cần lâu hơn, và khuyến cáo lấy EMC ra khỏi kho lạnh 8–24 giờ trước khi dùng. Một nghiên cứu khác để EMC từ 2 °C về nhiệt độ phòng hơn 8 giờ trước khi đo.
- **Thời gian rã đông có thể được xác nhận lại.** Một nghiên cứu năm 2021 trên line QFN: nhà cung cấp quy định rã đông 24 giờ, nhưng đo thực tế thấy keo đạt nhiệt độ phòng yêu cầu (23 ± 3 °C) sau 16 giờ. Kết hợp với kéo floor life từ 24 lên 48 giờ, cửa sổ sử dụng tăng từ 24 lên 56 giờ và giảm lượng keo phải bỏ. Con số này là của vật liệu và điều kiện trong nghiên cứu đó; muốn áp dụng phải xác nhận lại cho vật liệu của mình, có sự đồng ý của nhà cung cấp và bộ phận chất lượng.
- **Không làm ấm nhanh** bằng cách đặt thùng lên máy nóng hay trước luồng gió nóng.

### 4.4 Trên line: floor life

- Floor life là thời gian keo được phép ở nhiệt độ phòng trước khi đúc. Một nhà phân phối ghi "dùng trong vòng 48 giờ" sau khi lấy khỏi kho lạnh; nghiên cứu năm 2021 nói ở trên bắt đầu từ mức 24 giờ.
- **Định nghĩa rõ đồng hồ bắt đầu lúc nào**: lúc ra kho, hay lúc rã đông xong. Các nguồn dùng mốc khác nhau, nên nhà máy phải ghi rõ trong quy định, và nhãn phải theo đúng quy định đó.
- Chỉ mở túi khi sắp dùng, mở lượng vừa đủ. Chọn cỡ bao hoặc cỡ thùng sao cho dùng hết trong floor life (gợi ý; hỏi nhà cung cấp các cỡ đóng gói có sẵn).
- Viên rơi xuống sàn, viên vỡ, viên dính bụi: bỏ, không nạp lại vào bộ cấp viên.

### 4.5 Không đưa trở lại kho lạnh

Keo đã rã đông thì **hoặc dùng, hoặc bỏ**. Một nhà phân phối ghi rõ: trả keo chưa dùng về kho lạnh làm mất bảo hành. Lý do thực tế là keo đã tiêu một phần floor life, đã có thể hút ẩm, và lần rã đông sau lại có nguy cơ ngưng tụ. Keo hết floor life là chất thải hóa chất, thu gom theo quy định của nhà máy.

## 5. Nhãn và dữ liệu

Mỗi thùng hoặc túi EMC đã ra khỏi kho nên có nhãn ghi giờ, ít nhất gồm:

- Mã EMC, số lô, hạn dùng của nhà sản xuất.
- Giờ lấy khỏi kho lạnh; giờ rã đông xong.
- **Giờ hết floor life, viết sẵn** để người vận hành không phải tự tính.
- Người lấy keo.

Ghi số lô EMC vào dữ liệu đúc của từng magazine hoặc từng lô sản phẩm. Khi có lỗi, đây là cách duy nhất để biết lỗi đi theo lô keo hay không. Nhiều nhà máy quét mã vạch khi lấy keo ra kho và khi nạp lên máy để hệ thống tự chặn keo quá giờ; khi lắp máy, nên hỏi khách có cần kết nối tính năng này không.

## 6. Hơi ẩm: kẻ thù thứ hai

Nhiệt độ quyết định keo già nhanh hay chậm; hơi ẩm quyết định keo có mang nước vào khuôn hay không.

- **Ngưng tụ khi mở túi lạnh** là nguồn ẩm lớn và nhanh nhất (mục 4.3).
- **Hút ẩm từ không khí** khi túi đã mở: hai datasheet trong bài ghi độ hút ẩm 0,2% và 0,52%; một trang tổng hợp về keo đúc liệt kê ba mã có độ hút nước 0,18–0,30% và coi đây là tiêu chí chọn keo cho package dán bề mặt, để tránh nứt "[popcorn](/chat-luong/fa-co-che-hong/)".
- **Hậu quả trong package:** một bài tổng quan về đúc EMC nêu hơi ẩm làm tăng void, gây phồng, tách lớp và nứt popcorn khi hàn reflow. Một nghiên cứu tại hội nghị IMAPS 2008 trên một loại EMC đo được năng lượng tách lớp giữa đồng và EMC giảm từ 58,7 J/m² khi khô xuống 26,3 J/m² khi đã ngậm ẩm tới bão hòa tạm thời. Các số đo này là trên EMC đã đóng rắn, nhưng cho thấy rõ nước làm yếu liên kết tới mức nào.

Vì vậy, quản lý EMC đi cùng quản lý ẩm của substrate (xem [bản đồ vật tư](/material/ban-do-vat-tu/), mục Bare Substrate) và thời gian chờ trước lò PMC (xem [Molding](/back-end/molding/), mục 5).

## 7. Yêu cầu facility cho EMC

| Hạng mục | Yêu cầu | Lý do |
|---|---|---|
| Kho lạnh | Bằng hoặc thấp hơn nhiệt độ trên datasheet (ví dụ 5 °C cho EMC viên), báo động, ghi log | Shelf life chỉ đúng ở nhiệt độ đó |
| Độ ẩm kho | Dưới 50% (một nhà phân phối cảnh báo ẩm trên 50% gây lỗi) | Ẩm và ngưng tụ làm keo đóng rắn chậm |
| Tủ đông sâu | Chỉ khi dùng LMC (ví dụ -40 °C) | LMC có chuỗi lạnh giống underfill |
| Nguồn dự phòng | UPS hoặc máy phát cho kho lạnh | Mất điện lâu là phải đánh giá lại cả lô |
| Khu rã đông | Kệ thoáng, đồng hồ, nhãn; tránh nguồn nhiệt và luồng gió | Rã đông đều, có kiểm soát thời gian |
| Phòng đặt máy | Nhiệt độ và độ ẩm ổn định | Floor life xác nhận ở một điều kiện phòng nhất định |
| Chất thải | Thùng riêng cho keo hết hạn, viên rơi, cull và runner | Keo chưa đóng rắn là chất thải hóa chất |

## 8. Lỗi trên line bắt nguồn từ EMC

![Khoanh vùng lỗi đúc: theo giờ, theo lô hay theo khuôn](e3-khoanh-vung.svg)

| Dấu hiệu | Nghi vật liệu khi | Kiểm tra |
|---|---|---|
| Thiếu keo ở chỗ lấp cuối, tăng dần trong ca, hết khi mở bao mới | Keo gần hoặc quá floor life | Giờ trên nhãn; đúc vài shot với bao mới cùng lô |
| Rỗ, lỗ kim ở những shot đầu sau khi mở bao | Rã đông chưa đủ, túi mở khi còn lạnh | Giờ ra kho; nhiệt độ viên; cách mở túi |
| Rỗ rải rác khắp strip, không theo vị trí cavity | Keo ẩm: túi mở lâu, phòng ẩm | Độ ẩm phòng; thời gian túi đã mở |
| Đóng rắn chậm, strip dính khuôn hoặc mềm khi đẩy ra | Keo ẩm; hoặc khuôn bẩn | Loại trừ khuôn trước (lịch làm sạch), rồi thử bao keo mới |
| Cull dày mỏng thất thường, đường cong plunger dao động | Viên vỡ, viên sai cỡ, viên dính nhau | Cân và đo vài viên; xem bộ cấp viên |
| Bavia hoặc thiếu keo chỉ xuất hiện sau khi đổi lô | Lô mới có spiral flow, gel time khác lô cũ | So CoA hai lô; đúc thử lô cũ còn hạn trên cùng khuôn |
| Lỗi chỉ ở một lô, mọi máy | Lô vật liệu hoặc lô đã bị ấm khi vận chuyển | Hồ sơ nhận hàng, log kho lạnh |

Nguyên tắc giống mọi vật tư: **lỗi đi theo giờ của bao keo, theo lô keo, hay theo vị trí trên khuôn**. Hai trường hợp đầu là vật liệu; trường hợp cuối là khuôn và máy (vent, chân không, pot, nhiệt vùng), xem [Molding](/back-end/molding/), mục 7.

## 9. Áp dụng cho FSE ở hiện trường

Khách báo lỗi đúc và hỏi "máy có vấn đề gì không" là tình huống FSE gặp thường xuyên. Trước khi mở recipe, hỏi và xem:

1. **Bao keo đang chạy ra kho lúc mấy giờ, rã đông xong lúc mấy giờ?** So với floor life trong quy định của khách.
2. **Lỗi bắt đầu từ lúc nào?** Trùng giờ thay bao, đổi lô keo, đổi ca, hay sau khi làm sạch khuôn?
3. **Lỗi ở cavity nào?** Cố định một vị trí là khuôn và máy; rải đều là vật liệu hoặc điều kiện chung.
4. **Đường cong vị trí và áp plunger** của shot lỗi so với shot tốt: khác ở đoạn nào?
5. **Cull** dày hay mỏng hơn bình thường? Cân vài viên keo trong bộ cấp.
6. **Kho lạnh và khu rã đông** có log không, có lần mất điện nào gần đây không?

Khi lắp máy và buyoff:

- Xin khách mã EMC, datasheet và **hướng dẫn bảo quản** (floor life, rã đông), không chỉ datasheet.
- Chạy xác nhận recipe bằng keo **mới rã đông, trong nửa đầu floor life**, ghi số lô vào báo cáo buyoff. Recipe chỉnh bằng keo sắp hết hạn sẽ lệch khi đổi sang keo mới.
- Ghi lại spiral flow và gel time trên CoA của lô dùng để buyoff, làm mốc so sánh sau này.

!!! warning "Không cứu keo già bằng recipe"
    Tăng nhiệt khuôn, tăng áp hay tăng tốc plunger để bù keo chảy kém chỉ đổi thiếu keo thành lỗi khác (bavia, rỗ do cuốn khí) và làm recipe lệch khỏi trạng thái đã xác nhận. Keo quá floor life thì bỏ. Mọi thay đổi recipe phải qua quy trình quản lý thay đổi của khách.

## 10. Checklist nhanh

- Kho lạnh đúng nhiệt độ datasheet, độ ẩm dưới 50%, có báo động, log, nguồn dự phòng
- FIFO theo hạn dùng; không có thùng quá shelf life trong kho
- Rã đông trong túi kín, đủ thời gian theo cỡ thùng; không làm ấm nhanh
- Nhãn có giờ ra kho, giờ rã đông, giờ hết floor life viết sẵn
- Quy định rõ floor life tính từ mốc nào
- Mở túi lượng vừa đủ; viên rơi, viên vỡ bỏ
- Không đưa keo đã rã đông trở lại kho lạnh
- Số lô EMC ghi vào dữ liệu đúc
- Lỗi đúc: tách theo giờ bao keo, theo lô, theo cavity trước khi đụng recipe

!!! note "Đọc thêm"
    - [Molding – đúc khuôn bọc flip chip và sấy sau đúc](/back-end/molding/)
    - [Underfill epoxy: từ tủ đông -40 °C tới lò cure](/material/underfill-epoxy/)
    - [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/)
    - [CSAM](/back-end/csam/)

## Tài liệu tham khảo

- CAPLINQ, [Molding Compounds](https://www.caplinq.com/molding-compounds.html) (bảo quản lạnh, độ ẩm kho, rã đông trong túi kín, thời gian cân bằng nhiệt thùng 15 kg, dùng trong 48 giờ, không trả về kho lạnh, cỡ viên)
- CAPLINQ, [Hysol GR710F – Black Epoxy Mold Compound](https://www.caplinq.com/hysol-gr710f-black-epoxy-mold-compound-gr710f.html) (EMC A: spiral flow, gel time, shelf life, hạt độn, hút ẩm, cỡ viên)
- CAPLINQ, [Hysol GR640HV – Black Epoxy Mold Compound](https://caplinq.com/hysol-gr640hv-black-epoxy-mold-compound-gr640hv.html) (EMC B: spiral flow, gel time, shelf life, hạt độn, hút ẩm)
- ASTM International, [D3123 – Standard Test Method for Spiral Flow of Low-Pressure Thermosetting Molding Compounds (trang giới thiệu)](https://store.astm.org/d3123-25.html)
- IPC, [IPC-TM-650 2.3.18 – Gel Time, Prepreg Materials](https://www.electronics.org/sites/default/files/test_methods_docs/2.3.18.pdf) (phương pháp tấm nóng để đo gel time)
- USPTO, [Latent catalysts for molding compounds (US 6822341)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6822341) (spiral flow giảm sau 70 ngày ở 5 °C, mức bảo quản lạnh điển hình)
- Siam Physics Congress 2016, [Effect of Epoxy Molding Compound Floor Life to Reliability Performance for IC Package](https://indico.cern.ch/event/478090/contributions/2137595/contribution.pdf)
- Journal of Engineering Research and Reports (2021), [Expanded Usage Window of Molding Compound to Reduce Material Wastage in Manufacturing Line](https://www.sciencegate.app/document/10.9734/jerr/2021/v20i217266) (rã đông 16 so với 24 giờ, floor life 24 lên 48 giờ)
- Franieck và cộng sự, Polymers (2021), [Cure Kinetics Modeling of a High Glass Transition Temperature Epoxy Molding Compound (EMC) Based on Inline Dielectric Analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC8197812) (EMC 83% silica, bảo quản 2 °C, để về nhiệt độ phòng hơn 8 giờ)
- Polymer Innovation Blog (J. Gotro, 2017), [Polymers in Electronic Packaging Part Two: Epoxy Mold Compounds, Thermosets in Action](https://polymerinnovationblog.com/?p=5695) (B-stage, khoảng 40% chuyển hóa khi ra khuôn)
- EESemi, [Plastic Molding](https://eesemi.com/moldcomp.htm) (thành phần keo đúc, độ hút nước, spiral flow và gel time của một số mã)
- Shirangi, Fan, Michel, IMAPS 2008, [Mechanism of Moisture Diffusion, Hygroscopic Swelling and Adhesion Degradation in Epoxy Molding Compounds](https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_10%20IMAPS.pdf)
- Othman và cộng sự, The International Journal of Advanced Manufacturing Technology (2026), [Epoxy molding compound encapsulation process in IC packaging: a review at wafer and component levels](https://link.springer.com/10.1007/s00170-025-17196-x) (dạng hạt, tấm, lỏng; ảnh hưởng của hơi ẩm)
- Eternal Materials, [EI-6042 TDS](https://www.eternal-group.com/CN/Docs/Upload/WC2023060701186/LDAIYXDIQ2_EI-6042%20TDS.pdf) (LMC: bảo quản -40 °C, rã đông, pot life)
- Panasonic (08/2018), [Panasonic Commercializes Granular Epoxy Mold Compound (EMC) Semiconductor Encapsulation Materials X851C/D series](https://news.panasonic.com/global/topics/2018/60712.html) (EMC dạng hạt cho compression molding cấp wafer và panel)
