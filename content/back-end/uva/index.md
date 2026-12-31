---
title: "UVA – đọc mã 2D và sấy UV sau máy bơm keo"
date: 2026-12-16
tags: [UV curing, UV LED, 2DID, SECS/GEM, dispenser, radiometer, conveyor]
summary: Máy UVA trong line phụ 6-DUV làm gì - hai lane, mỗi lane đọc mã 2D từng unit rồi chiếu UV LED để keo vừa bơm đóng rắn. Cấu tạo, nguyên lý cường độ và liều UV, đầu LED nóng và kính bẩn, rail và việc đọc mã, recipe, đo radiometer và các lỗi hay gặp.
draft: false
---
Trong line phụ 6-DUV, hai máy dispenser ([Advance Dispenser](/back-end/advance-dispenser/)) bơm keo lên từng unit. Ngay sau đó, máy **UVA** làm hai việc trên mỗi carrier: **đọc mã 2D** của từng unit để ghi nhận dữ liệu, và **chiếu tia UV** để keo vừa bơm đóng rắn trước khi carrier đi tiếp.

![Vị trí UVA trong line 6-DUV](h0-vi-tri-line.svg)

Bài này viết theo nguyên lý chung của **máy hai lane đọc mã và sấy UV** (giấu tên hãng). Mỗi lane có băng tải đai phẳng chia vùng vào, vùng làm việc và vùng ra; một trạm camera đọc mã với đèn đỏ hoặc trắng; một buồng sấy có các đầu UV LED 365 nm và cửa chắn sáng ở hai đầu; cảm biến cường độ UV, nhiệt độ đầu đèn, độ ẩm, nhiệt độ môi trường và tĩnh điện. Mỗi lane có PLC và PC riêng, máy có UPS và kết nối SECS/GEM với hệ thống nhà máy.

!!! note "Bài đã được sửa"
    Bản trước của bài này mô tả UVA như một máy AOI soi keo bằng huỳnh quang. Máy thật trong line là máy **đọc mã 2D và sấy UV**, nên các mục cấu tạo, nguyên lý, recipe, bảo dưỡng và lỗi đã được viết lại.

## 1. UVA làm gì trong một chu kỳ?

![Chu kỳ của một lane](h1-chu-ky.svg)

Hai lane chạy song song và độc lập. Với mỗi lane:

1. **Vào máy:** máy trước báo có hàng, cửa vào mở, băng tải đưa carrier vào. Cảm biến quang ở từng vùng cho PLC biết carrier đang ở đâu.
2. **Đọc mã 2D:** các camera chụp mã của từng unit dưới đèn đỏ hoặc trắng, tùy bề mặt mã. Kết quả đọc gắn với vị trí unit trên carrier.
3. **Vào vùng sấy:** carrier dừng dưới các đầu UV, cửa chắn sáng đóng lại để tia UV không lọt ra ngoài.
4. **Chiếu UV:** các đầu LED bật theo công suất và thời gian đặt trong recipe. Cảm biến cường độ ở đầu vào và đầu ra vùng sấy, cảm biến nhiệt độ đầu đèn theo dõi trong lúc chiếu.
5. **Ghi nhận:** máy lưu theo từng 2DID: lane, thời điểm, các giá trị cường độ, nhiệt độ, độ ẩm, tĩnh điện đọc được. Giá trị nằm ngoài dung sai thì báo động.
6. **Ra máy:** cửa ra mở, carrier sang unloader khi máy sau sẵn sàng; dữ liệu gửi lên host qua SECS/GEM.

Thứ tự đọc mã và chiếu UV có thể khác nhau giữa các cấu hình máy. Điều không đổi là mỗi unit phải có mã đọc được thì dữ liệu sấy của nó mới có chỗ gắn vào.

!!! note "Mã 2D là sợi dây nối dữ liệu"
    Dữ liệu chỉ có giá trị khi gắn đúng vào unit. Unit không đọc được mã (no-read) thì hệ thống nhà máy không biết unit đó đã được sấy ra sao, đi qua lane nào. Vì vậy no-read thường bị xử lý như một lỗi riêng, không được cho qua.

## 2. Cấu tạo máy

![Cấu tạo một lane của UVA](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Băng tải đai phẳng, chia vùng IN / WORK / OUT | Đưa carrier qua trạm đọc mã, vùng sấy và ra máy | Độ căng và độ thẳng của đai, puli, độ song song của rail, độ rộng lane |
| Cảm biến quang từng vùng | Báo PLC carrier đã tới hay đã rời vùng | Bẩn, lệch vị trí gây báo quá thời gian vận chuyển |
| Camera đọc mã | Chụp mã 2D từng unit | Mất kết nối, lấy nét sai, ống kính bẩn |
| Đèn đọc mã (đỏ, trắng) và bộ chỉnh độ sáng | Chiếu sáng mã theo kiểu bề mặt | Đèn không sáng do dimmer, cầu chì, dây LED |
| Đầu UV LED 365 nm và bộ điều khiển đèn | Chiếu UV làm keo đóng rắn | Cường độ giảm theo giờ chạy, kính cửa sổ bẩn, quá nhiệt |
| Quạt, lọc, khe gió của đầu đèn | Giải nhiệt cho LED | Bụi bám làm nhiệt độ tăng, công suất giảm |
| Cảm biến cường độ UV (đầu vào, đầu ra vùng sấy) | Theo dõi đèn trong sản xuất | Mặt cảm biến bẩn đọc thấp dù đèn vẫn tốt |
| Cửa chắn sáng hai đầu buồng sấy, xi lanh | Giữ tia UV trong buồng khi chiếu | Kẹt, chậm, vật cản; lò xo khí, bản lề nắp mòn |
| Cảm biến độ ẩm, nhiệt độ, tĩnh điện | Ghi điều kiện môi trường của carrier | Cảm biến trôi, dung sai đặt sai |
| PLC và PC mỗi lane | Điều khiển, lưu dữ liệu | Ổ cứng, phần mềm giao tiếp giữa PC và PLC phải đang chạy |
| UPS | Giữ nguồn khi mất điện, tắt PC an toàn | Phần mềm điều khiển UPS phải còn hoạt động |
| Kết nối SECS/GEM | Gửi sự kiện, dữ liệu, báo động lên host | Mất kết nối, dữ liệu dồn |
| Nắp, khóa liên động, nút dừng khẩn | Bảo vệ người khỏi tia UV và bộ phận chuyển động | Không được vô hiệu hóa |

**Các dòng máy khác nhau ở đâu?**

- **Số lane:** một hay hai lane. Hai lane cho năng suất gấp đôi, nhưng mỗi lane có đèn, cảm biến và cơ khí riêng nên phải đánh giá riêng.
- **Nguồn UV:** đầu LED hay đèn thủy ngân. LED bật tắt tức thì, ít nóng hơn và bước sóng hẹp (đỉnh thường gặp 365, 385, 395, 405 nm, dung sai bước sóng tâm hay ghi ±5 nm), còn đèn thủy ngân phát phổ rộng.
- **Chiếu khi đứng yên hay khi chạy:** carrier dừng dưới đèn thì liều UV do thời gian chiếu quyết định; carrier chạy qua đèn thì liều phụ thuộc tốc độ băng tải.
- **Làm mát:** quạt gió hay nước. Làm mát gió đơn giản, không cần chiller, nhưng quạt thổi khí phòng qua tản nhiệt nên phòng nóng hơn thì công suất phát giảm (có thể làm keo đóng rắn thiếu), và bụi bám lọc làm giảm giải nhiệt.
- **Đọc mã:** camera ma trận hay đầu đọc mã riêng, số camera, có chụp nhiều màu đèn không.

## 3. Nguyên lý

### 3.1 Keo đóng rắn bằng UV: cường độ và liều

![Cường độ, thời gian và liều UV](h3-say-uv.svg)

Keo đóng rắn bằng UV có chất khơi mào quang (photoinitiator). Chất này hấp thụ tia UV ở dải bước sóng nhất định rồi khởi động phản ứng polyme hóa, keo chuyển từ lỏng sang rắn. Hai đại lượng quyết định kết quả:

- **Cường độ chiếu xạ** (irradiance, W/cm² hoặc mW/cm²): công suất UV tới bề mặt keo. Cường độ ảnh hưởng tới độ bám dính, độ xuyên sâu và chiều sâu đóng rắn.
- **Liều** (energy density, dose, J/cm²): cường độ nhân thời gian. Giống công thức nướng bánh cần cả nhiệt độ lò và thời gian, keo UV thường đòi một cường độ tối thiểu và một liều tối thiểu.

Liều một mình không đủ để mô tả quá trình: cùng một liều có thể là đèn mạnh trong thời gian ngắn, hoặc đèn yếu trong thời gian dài. Đèn yếu quá thì có thể dưới mức cường độ tối thiểu keo cần, keo đóng rắn kém dù tổng liều trông vẫn đủ.

Ba thứ làm cường độ tại bề mặt keo thay đổi mà không ai đụng vào recipe: **mức công suất đặt**, **khoảng cách** từ đầu đèn tới bề mặt, và **độ sạch của kính cửa sổ** đầu đèn. Thêm vào đó, bước sóng của đèn phải khớp với dải hấp thụ của chất khơi mào trong keo; đổi keo thì phải kiểm tra lại điều này với nhà cung cấp keo.

Một giới hạn cần biết: tia UV chỉ đóng rắn chỗ nó chiếu tới. Keo nằm khuất dưới linh kiện hoặc lớp keo quá dày có thể còn ướt bên dưới dù mặt ngoài đã cứng. Đó là việc của thiết kế quy trình và loại keo, không phải lỗi máy.

### 3.2 Đầu UV LED: nhiệt, tuổi thọ và kính cửa sổ

- **Nhiệt:** LED nóng lên thì công suất phát giảm, và chạy nóng kéo dài làm LED xuống cấp vĩnh viễn. Vì vậy đầu đèn có quạt, khe gió, lọc bụi và cảm biến nhiệt độ; quá nhiệt thì máy báo động hoặc tự cắt đèn.
- **Tuổi thọ:** LED UV yếu dần theo giờ bật. Tài liệu của một hãng nguồn LED nêu thời gian làm việc điển hình từ khoảng 20.000 đến 60.000 giờ bật UV, và công suất phát không giữ nguyên suốt thời gian đó. Một bài trên Adhesives Magazine gợi ý chọn đèn dư công suất một chút để chạy ở mức thấp hơn (ví dụ 75% thay vì 100%), giúp kéo dài tuổi thọ dùng được.
- **Kính cửa sổ:** hơi từ keo và bụi bám lên kính làm giảm lượng UV đi qua. Một sáng chế về buồng chiếu UV cho wafer đặt cảm biến ở hai phía kính, so hai số đo để biết độ truyền qua của kính, từ đó quyết định lau kính, thay kính, thay đèn hay tăng công suất đèn.

Hậu quả ở hiện trường: cường độ tại bề mặt keo giảm dần qua nhiều tuần. Máy có cảm biến cường độ trong buồng thì sẽ báo khi xuống dưới ngưỡng; nếu ngưỡng đặt quá thấp hoặc mặt cảm biến cũng bẩn thì việc giảm này không ai thấy cho tới khi keo bắt đầu đóng rắn kém. Đo radiometer định kỳ (mục 5) là cách chặn chuyện này.

### 3.3 Rail băng tải, vị trí carrier và đọc mã

![Ảnh hưởng của rail không song song](h4-rail-song-song.svg)

Camera đọc mã và đầu UV đều ở vị trí cố định. Carrier nằm ở đâu, xoay bao nhiêu là do **rail và băng tải** quyết định. Hai rail không song song hoặc độ rộng lane sai thì:

- **Mã 2D lệch khỏi vùng đọc:** vùng đọc thường đặt hẹp để đọc nhanh. Carrier lệch làm mã sát mép hoặc ra ngoài vùng đọc, gây no-read lác đác, thường ở các unit ở góc carrier.
- **Carrier nghiêng hoặc kênh lên:** ảnh mất nét ở một phía; khoảng cách từ đầu UV tới các unit không đều nhau.
- **Kẹt carrier:** lane chật làm carrier cạ vào rail, báo quá thời gian vận chuyển.
- **Lỗi khác nhau giữa hai lane:** cùng một recipe mà một lane báo lỗi nhiều hơn hẳn là dấu hiệu nên kiểm tra cơ khí lane đó trước khi sửa recipe.

Một cách kiểm tra độ song song đơn giản: đẩy một carrier chuẩn chạy dọc từng lane và đo khoảng cách từ carrier tới hai rail ở nhiều điểm; hai bên phải bằng nhau suốt chiều dài.

### 3.4 Đọc mã 2D trên unit

Mã 2D khắc hoặc in trực tiếp lên unit (direct part mark, DPM) khó đọc hơn mã in trên nhãn: độ tương phản thấp, bề mặt phản xạ, vết khắc nông. Tiêu chuẩn ISO/IEC 29158 (bản 2025 thay bản 2020) là đặc tả thử chất lượng mã DPM: nó lấy phương pháp của ISO/IEC 15415 cho mã in, thêm các điều kiện chiếu sáng thay thế và sửa cách đo, chấm điểm một số thông số cho mã khắc trực tiếp.

Những nguyên nhân no-read hay gặp ở hiện trường:

- Màu đèn hoặc độ sáng không hợp với bề mặt mã; máy có cả đèn đỏ và đèn trắng chính là để chọn theo bề mặt.
- Ảnh mất nét do carrier nghiêng hoặc chiều cao thay đổi.
- Keo hoặc bụi phủ lên mã.
- Mã nằm ngoài vùng đọc do carrier lệch (mục 3.3).
- Chất lượng mã kém từ trạm khắc; nếu vậy, sửa ở UVA chỉ là chữa cháy.

### 3.5 Cửa chắn sáng và cảm biến môi trường

Buồng sấy có cửa ở hai đầu, đóng lại khi đèn chiếu để tia UV không lọt ra ngoài. Cửa dùng xi lanh khí và có cảm biến vị trí. Cửa không đóng kín thì máy không được bật đèn; cửa không mở thì carrier không vào hoặc không ra được. Vì vậy lỗi cửa là một trong những báo động hay gặp nhất.

Các cảm biến độ ẩm, nhiệt độ và tĩnh điện ghi lại điều kiện của carrier lúc đi qua máy. Khi chúng báo ngoài dung sai, có ba khả năng: cảm biến hỏng hoặc trôi, điều kiện thật ở thượng nguồn đang có vấn đề, hoặc dung sai trong recipe đặt sai. Đừng mặc định là cảm biến hỏng.

## 4. Recipe: chương trình của máy

Recipe UVA lưu cài đặt cho **một tổ hợp sản phẩm + carrier + loại keo**. Recipe được xác nhận bằng carrier mẫu chạy trên **cả hai lane**: tất cả mã đọc được, keo đạt yêu cầu đóng rắn theo cách kiểm tra mà khách hàng quy định, và cường độ đo bằng radiometer được ghi lại làm mốc.

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Carrier và lane

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước carrier, độ rộng lane | Theo bản vẽ carrier | Lane chật làm carrier kẹt hoặc kênh; lane rộng làm carrier xoay |
| Ma trận unit (hàng × cột, bước) | Theo bản vẽ carrier | Sai bước làm vùng đọc mã lệch dần về phía cuối carrier |
| Hướng carrier khi vào máy | Cố định một hướng | Carrier vào ngược hướng phải bị phát hiện, không được ghi nhầm dữ liệu |
| Thời gian chờ ổn định sau khi dừng | Đủ để carrier hết rung | Chụp khi carrier còn rung làm ảnh nhòe |

### 4.2 Đọc mã 2D

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại mã, kích thước ô | Theo thiết kế mã của sản phẩm | Khai báo đúng giúp đọc nhanh và ít đọc nhầm |
| Vùng đọc mỗi unit | Bao quanh mã có dư biên | Biên quá hẹp gây no-read khi carrier lệch nhẹ |
| Màu đèn, độ sáng, thời gian phơi sáng | Chọn theo bề mặt mã trên mẫu thật | Thử cả đèn đỏ và trắng khi đổi sản phẩm hoặc đổi trạm khắc |
| Số lần thử lại, đổi đèn khi thử lại | Theo năng suất cho phép | Thử lại nhiều làm chậm cycle time |
| Xử lý no-read | Gán lỗi riêng | Không gán OK mặc định |
| Kiểm tra trùng mã | Bật | Hai unit cùng mã là dấu hiệu đọc nhầm hoặc lỗi ở trạm khắc |

### 4.3 Sấy UV

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Công suất từng đầu đèn | Theo yêu cầu của keo, xác nhận bằng radiometer | Ghi lại số đo radiometer lúc xác nhận để làm mốc |
| Thời gian chiếu, hoặc tốc độ băng tải | Đủ liều keo yêu cầu, có dư | Rút thời gian để tăng năng suất phải xác nhận lại độ đóng rắn |
| Khoảng cách đầu đèn tới bề mặt unit | Theo thiết kế máy và carrier | Đổi carrier dày hơn làm khoảng cách đổi theo |
| Số đầu đèn dùng | Theo vùng phủ của carrier | Một đầu tắt mà máy không báo là lỗi nguy hiểm |
| Ngưỡng cảnh báo cường độ trong máy | Đặt từ mốc lúc xác nhận | Ngưỡng quá thấp thì đèn yếu không ai thấy |
| Ngưỡng nhiệt độ đầu đèn | Theo hãng máy | Không nâng ngưỡng để "hết báo"; tìm nguyên nhân giải nhiệt |

### 4.4 Môi trường

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Dung sai độ ẩm, nhiệt độ | Theo quy định của nhà máy cho công đoạn | Đặt quá chặt sinh báo động giả; đặt quá rộng thì cảm biến vô nghĩa |
| Ngưỡng tĩnh điện | Theo chương trình ESD của nhà máy | Báo tĩnh điện lặp lại nên kiểm tra nối đất và thiết bị khử tĩnh điện thượng nguồn |

### 4.5 Dữ liệu và SECS/GEM

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Dữ liệu gửi lên host | Theo 2DID: lane, thời điểm, cường độ, nhiệt độ, môi trường, kết quả | Đồng hồ PC hai lane phải khớp giờ hệ thống nhà máy |
| Ảnh lưu | Ảnh mã đọc lỗi | Lưu mọi ảnh làm đầy ổ cứng |
| Mã báo động | Mỗi loại lỗi một mã | Gộp chung làm mất thông tin khi phân tích |
| Hành vi khi mất kết nối host | Theo quy định của nhà máy: dừng, hoặc lưu đệm rồi gửi lại | Lưu đệm quá lâu dễ mất dữ liệu khi PC khởi động lại |

**SECS/GEM là gì, ở mức FSE cần biết.** SECS/GEM là bộ tiêu chuẩn SEMI cho giao tiếp giữa máy và hệ thống của nhà máy (host). SEMI E5 (SECS-II) định nghĩa nội dung tin nhắn, SEMI E30 (GEM) định nghĩa mô hình hành vi chung của máy, SEMI E37 (HSMS) truyền các tin nhắn đó qua TCP/IP. Các loại tin nhắn hay gặp:

| Tin nhắn | Hướng | Dùng để |
|---|---|---|
| S6F11 | Máy → host | Báo sự kiện, ví dụ đã xử lý xong một carrier, kèm dữ liệu |
| S5F1 | Máy → host | Báo động |
| S2F41 | Host → máy | Lệnh từ xa, ví dụ bắt đầu, dừng |
| S7F3 | Thường host → máy (bên nào gửi cũng được) | Gửi recipe, ví dụ host tải recipe xuống máy |

Danh sách sự kiện, dữ liệu kèm theo và lệnh cụ thể do tài liệu giao tiếp (GEM manual) của máy và yêu cầu của nhà máy quy định. Khi mất dữ liệu, cần biết lỗi nằm ở máy (không phát sự kiện), ở mạng, hay ở host (không trả lời).

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – carrier – loại keo*.
    - Xác nhận recipe trên **cả hai lane**, ghi kèm số đo radiometer, phiên bản phần mềm, ngày.
    - Đổi keo, đổi carrier hoặc thay đầu đèn thì xác nhận lại.
    - Không hạ ngưỡng cảnh báo cường độ hay nâng ngưỡng nhiệt độ để "hết báo" khi chưa đo lại đèn.
    - Nếu host tải recipe xuống máy (S7F3), phiên bản trên máy phải khớp phiên bản đã duyệt.

## 5. Bảo dưỡng: đo cường độ UV bằng radiometer

![Đo cường độ UV bằng radiometer](h6-radiometer.svg)

Cảm biến trong máy cho biết xu hướng, còn **radiometer** cầm tay đặt tại mặt phẳng của unit cho biết cường độ thật mà keo nhận được. Một số điểm để phép đo lặp lại được:

- **Radiometer phải đúng dải bước sóng.** Đầu đo được chế tạo cho một dải bước sóng nhất định. Tài liệu thử nghiệm của một hãng radiometer cho thấy máy đo dải 395 nm đọc ra rất ít khi đo đèn 365 nm. Một bài hội nghị RadTech cũng ghi nhận các radiometer khác nhau (khác dải bước sóng, khác độ nhạy theo góc) cho số khác nhau trên cùng một nguồn, nhiều người dùng chỉ so số liệu giữa các máy đo cùng loại. Vì vậy so xu hướng bằng cùng một máy đo.
- **Cùng vị trí, cùng khoảng cách.** Cường độ thay đổi mạnh theo khoảng cách tới đèn. Trong cùng tài liệu thử nghiệm nói trên, một nguồn LED UV 395 nm đo được khoảng 9 W/cm² ở 5 mm nhưng chỉ còn khoảng 5 W/cm² ở 25 mm. Nên dùng đồ gá đặt đầu đo đúng chiều cao bề mặt unit, ở vài điểm cố định trong vùng chiếu.
- **Đo cả hai lane, mọi đầu đèn**, và so với mốc lúc xác nhận recipe.
- **Dùng cùng chế độ đo.** Khi carrier chạy qua đèn nhanh hoặc số đọc không lặp lại, dùng chế độ tích phân thời gian cố định của máy đo nếu có.
- **Giữ radiometer sạch và còn hạn hiệu chuẩn.** Lau cửa sổ đầu đo bằng cồn IPA, đeo găng, không dùng dung môi mạnh; hiệu chuẩn lại theo chu kỳ của nhà sản xuất máy đo (ví dụ một bảng lịch hiệu chuẩn công khai ghi 6 hoặc 12 tháng tùy model).

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Đầu UV LED | Cường độ đo được giảm so với mốc; báo cường độ thấp | Lau kính cửa sổ, kiểm tra công suất đặt và khoảng cách; đo lại; thay đầu đèn nếu vẫn thấp |
| Quạt, lọc, khe gió đầu đèn | Báo nhiệt độ cao, quạt kêu | Vệ sinh lọc và khe gió, kiểm tra quạt |
| Cảm biến cường độ trong máy | Báo thấp nhưng radiometer đo vẫn đạt | Lau mặt cảm biến, so lại với radiometer |
| Camera, đèn đọc mã | No-read tăng | Lau ống kính, kiểm tra đèn, kiểm tra lấy nét |
| Đai, puli, rail | Đai lệch, nhảy, carrier kẹt | Chỉnh độ căng và độ thẳng đai; đo độ song song rail |
| Cửa chắn sáng | Cửa chậm, kẹt, báo lỗi đóng mở | Kiểm tra xi lanh, áp khí, cảm biến vị trí, vật cản |
| Nắp, lò xo khí, bản lề | Nắp không giữ được, tự sập | Thay lò xo khí, siết bản lề |
| PC, UPS | Ổ cứng đầy, UPS không tắt PC khi mất điện | Dọn dữ liệu theo chính sách, kiểm tra phần mềm UPS |
| Kết nối host | Báo động mất kết nối, dữ liệu dồn | Kiểm tra mạng, cấu hình HSMS (địa chỉ, cổng, chế độ chủ động/bị động) |

!!! warning "An toàn khi làm việc với đèn UV"
    Tổn thương do UV không thấy ngay: theo tài liệu an toàn của LBNL, triệu chứng thường xuất hiện 4–24 giờ sau khi phơi nhiễm, ở mắt khoảng 6–12 giờ. Không nhìn vào đầu đèn, không vô hiệu hóa khóa liên động của nắp hay cửa chắn sáng khi đèn có thể bật. Khi phải mở nắp để đo hoặc chỉnh đèn, dùng kính bảo hộ có lọc UV (kính đạt ANSI Z87.1 có ký hiệu U kèm số), có thể thêm tấm che mặt hấp thụ UV, găng nitrile hoặc latex, áo kín cổ tay và cổ theo quy định an toàn của nhà máy (tài liệu trên lưu ý đồ Tyvek có thể để lọt nhiều UV), và kiểm tra khóa liên động còn hoạt động sau khi đóng nắp. Ở EU, giới hạn phơi nhiễm bức xạ quang học nhân tạo (gồm UV) được quy định trong Chỉ thị 2006/25/EC.

## 6. Lỗi thường gặp và nguyên nhân

![Lỗi UVA hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Keo chưa cứng hết | Keo còn dính, mềm khi kiểm tra sau máy | Cường độ thấp (đèn già, kính bẩn), thời gian chiếu bị rút, một đầu đèn tắt, hoặc vấn đề ở keo | Đo radiometer, so với mốc; nếu máy đạt thì báo quy trình kiểm tra keo |
| Báo cường độ UV thấp | Báo động từ cảm biến trong buồng | Đèn yếu, kính cửa sổ bẩn, mặt cảm biến bẩn | Lau kính và cảm biến, đo radiometer |
| Đèn quá nhiệt | Báo nhiệt độ đầu đèn cao, đèn tự cắt | Quạt hỏng, lọc bụi tắc, khe gió bị chắn, phòng nóng | Vệ sinh, thay quạt, kiểm tra lưu thông gió |
| Đèn không sáng | Không có UV dù đang chạy | Đang có báo động khác, không có lệnh bật, công suất đặt bằng 0, dây điều khiển lỏng, bộ điều khiển đèn mất nguồn hoặc giao tiếp | Đi theo thứ tự trong sổ tay xử lý lỗi |
| No-read mã 2D | Một số unit không đọc được mã | Carrier lệch, đèn sai, mất nét, keo phủ mã, mã kém | Kiểm tra rail, đèn, vùng đọc, chất lượng mã |
| Camera mất kết nối | Một camera không có ảnh | Cáp USB lỏng, cổng hỏng | Cắm lại, kiểm tra thiết bị trên PC |
| Cửa chắn sáng lỗi | Báo cửa không đóng hoặc không mở | Vật cản, xi lanh, áp khí, cảm biến vị trí, cáp | Kiểm tra từng thứ theo thứ tự đó |
| Quá thời gian vận chuyển | Carrier không tới cảm biến kế tiếp đúng hạn | Đai trượt hoặc nhảy, cảm biến bẩn, carrier kẹt, máy sau chưa nhận | Xem carrier đang dừng ở đâu, rồi kiểm tra cảm biến vùng đó |
| Báo ẩm, nhiệt, tĩnh điện | Giá trị ngoài dung sai | Cảm biến, điều kiện thật ở thượng nguồn, dung sai sai | Đo đối chứng bằng thiết bị cầm tay trước khi kết luận |
| Mất dữ liệu trên host | Unit có trong máy nhưng không có trên hệ thống | Mất kết nối, phần mềm giao tiếp không chạy, lệch giờ | Kiểm tra log hai phía |

!!! warning "Trước khi sửa recipe"
    Keo đóng rắn kém dần theo tuần thường là do **đèn, kính hoặc cơ khí trôi**, không phải recipe sai. Đo radiometer trên cả hai lane và so với mốc trước. Tăng công suất đèn để bù kính bẩn chỉ làm đèn nóng hơn và già nhanh hơn.

!!! note "Xử lý sự cố"
    Khi chính máy có vấn đề (đèn không sáng, quá nhiệt, cửa, băng tải, no-read, báo động môi trường), xem sổ tay [Xử lý lỗi máy UVA](/ghi-chep/xu-ly-loi-uva/).

## Tài liệu tham khảo

- Adhesives Magazine (EIT), [Understanding and Measuring UV LEDs](https://www.adhesivesmag.com/articles/98890-understanding-and-measuring-uv-leds) (cường độ, liều, khoảng cách, độ sạch kính, chạy dưới 100% công suất, bước sóng đỉnh và dung sai)
- RadTech (Stowe), [UV Measurements of MP Lamps and LEDs for Process Design and Control](https://radtech.org/proceedings/2014/papers/Equipment/Stowe%20-%20UV%20Measurements%20of%20MP%20Lamps%20and%20LEDs%20for%20Process%20Design%20and%20Control.pdf) (liều không cho biết cường độ hay thời gian; radiometer khác loại cho số khác nhau)
- Excelitas (Phoseon), [tài liệu kỹ thuật TargetCure](https://www.excelitas.com/sites/default/files/assets/product/document/297506.pdf) (làm mát gió và nước, khí phòng nóng làm giảm công suất, thời gian làm việc 20.000–60.000 giờ, công suất trôi theo tuổi)
- US Patent 8330377, [Monitoring voltage to track temperature in solid state light modules](https://patents.google.com/patent/US8330377) (nhiệt độ mối nối và tuổi thọ LED UV)
- US Patent 7501292, [Method for managing UV irradiation for curing semiconductor substrate](https://patents.google.com/patent/US7501292) (kính cửa sổ bị bám, đo trước và sau kính)
- EIT, [LEDCure L395 Performance](https://cdn.shopify.com/s/files/1/1343/9763/files/LEDCure_Feedback.pdf) (đáp ứng phổ của radiometer, cường độ theo khoảng cách)
- ISO, [ISO/IEC 29158:2025 Bar code symbol quality test specification — Direct part mark (DPM)](https://www.iso.org/standard/87123.html) (chiếu sáng thay thế, sửa phương pháp của ISO/IEC 15415)
- Dymax, [Radiometer Calibration Schedule (TB089)](https://de.dymax.com/content/download/7584/87347?version=1) (chu kỳ hiệu chuẩn 6 hoặc 12 tháng tùy model)
- SEMI, [Intro to SEMI Communication Standards](https://semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards) (SECS-II, GEM, HSMS)
- PDF Solutions, [High-Level Overview of Equipment Communication during Semiconductor Fabrication](https://www.pdf.com/high-level-overview-of-equipment-communication-during-semiconductor-fabrication/) (S6F11, S5F1, S2F41, S7F3)
- Lawrence Berkeley National Laboratory EHS, [Ultraviolet Radiation](https://ehs.lbl.gov/resource/documents/radiation-protection/non-ionizing-radiation/ultraviolet-radiation/) (triệu chứng 4–24 giờ, mắt 6–12 giờ; hệ thống sấy UV; đồ bảo hộ)
- EUR-Lex, [Directive 2006/25/EC về bức xạ quang học nhân tạo](https://eur-lex.europa.eu/eli/dir/2006/25/)
