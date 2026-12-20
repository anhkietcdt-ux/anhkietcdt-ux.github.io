---
title: "UVA – kiểm tra quang học có đèn UV sau máy bơm keo"
date: 2026-12-16
tags: [AOI, UV, huỳnh quang, 2DID, SECS/GEM, dispenser, recipe, radiometer]
summary: Máy UVA trong line phụ 6-DUV làm gì, cấu tạo hai lane, vì sao đèn UV làm keo hiện rõ, ảnh hưởng của rail băng tải tới vị trí chụp và việc đọc mã 2D, recipe chi tiết, kiểm tra đèn UV bằng radiometer và các lỗi hay gặp.
draft: false
---
Trong line phụ 6-DUV, hai máy dispenser ([Advance Dispenser](/back-end/advance-dispenser/)) bơm keo lên từng unit. Ngay sau đó, máy **UVA** (UV AOI) chụp lại từng carrier hoặc tray, đọc mã 2D của từng unit, kiểm tra theo các bước trong recipe rồi gửi kết quả và ảnh về hệ thống của nhà máy.

![Vị trí UVA trong line 6-DUV](h0-vi-tri-line.svg)

Điểm khác của UVA so với AOI thường là **đèn UV**. Keo và epoxy thường trong suốt hoặc cùng màu với nền, nhìn dưới đèn trắng rất khó phân biệt. Nhiều loại keo được pha chất phát huỳnh quang: dưới đèn UV, keo tự phát sáng trên nền tối, nên camera thấy rõ chỗ có keo và chỗ không có.

Bài này viết theo nguyên lý chung của **máy AOI hai lane có đèn UV đặt sau máy bơm keo** (giấu tên hãng). Máy gồm băng tải hai lane có stopper, PLC, mỗi lane một PC xử lý ảnh, và kết nối với hệ thống nhà máy qua SECS/GEM.

## 1. UVA làm gì trong một chu kỳ?

![Chu kỳ kiểm tra của một lane](h1-chu-ky.svg)

Hai lane chạy song song và độc lập. Với mỗi lane:

1. **Nhận carrier:** băng tải đưa carrier (hoặc tray) từ dispenser vào. Cảm biến báo có hàng, **stopper** nâng lên chặn carrier ở vị trí chụp. PLC báo cho PC của lane rằng hàng đã vào vị trí.
2. **Căn theo fiducial:** camera chụp các fiducial trên carrier, tính độ lệch X/Y và góc xoay. Từ đó vị trí của mọi unit và mọi vùng kiểm tra được dời theo carrier thật.
3. **Đọc mã 2D (2DID) từng unit:** mỗi unit có mã riêng. Máy đọc mã để biết kết quả kiểm tra thuộc về unit nào.
4. **Kiểm tra theo các bước của recipe:** chụp dưới đèn UV và/hoặc đèn thường, rồi chạy lần lượt các bước, ví dụ: có keo hay không, keo phủ đủ chưa, keo có tràn ra ngoài vùng cho phép không, đo góc và cạnh của unit.
5. **Phán định:** mỗi unit được gán OK hoặc NG, kèm mã lỗi.
6. **Gửi dữ liệu:** kết quả theo từng 2DID và ảnh được gửi về hệ thống của nhà máy qua SECS/GEM.
7. **Nhả carrier:** stopper hạ xuống, carrier đi sang unloader.

!!! note "Mã 2D là sợi dây nối dữ liệu"
    Kết quả kiểm tra chỉ có giá trị khi gắn đúng vào unit. Unit không đọc được mã (no-read) thì kết quả của nó "mồ côi": hệ thống nhà máy không biết unit đó đạt hay không. Vì vậy no-read thường bị xử lý như một lỗi riêng, không được cho qua.

## 2. Cấu tạo máy

![Cấu tạo UVA hai lane](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Băng tải hai lane | Đưa carrier vào vị trí chụp và ra unloader | Độ song song của rail, độ rộng lane, dây đai mòn, carrier kẹt |
| Stopper và cảm biến có hàng | Chặn carrier đúng vị trí, báo PLC | Stopper mòn hoặc lỏng làm vị trí dừng thay đổi; cảm biến bẩn báo sai |
| Đèn UV | Kích thích keo phát huỳnh quang | Cường độ giảm dần theo giờ chạy, không đều giữa các vùng |
| Đèn thường (trắng, vòng, đồng trục…) | Chụp fiducial, đọc mã 2D, đo cạnh và góc unit | Đèn yếu hoặc lóa làm đọc mã kém |
| Camera, ống kính, kính lọc | Chụp ảnh; kính lọc chặn tia UV phản xạ, chỉ cho ánh sáng huỳnh quang đi qua | Ống kính, kính lọc bẩn; lấy nét sai khi chiều cao carrier thay đổi |
| PC xử lý ảnh (mỗi lane một PC) | Chạy recipe, phán định, lưu ảnh | Ổ cứng đầy, phần mềm treo, đồng hồ hệ thống lệch giờ |
| PLC | Điều khiển băng tải, stopper, đèn, trao đổi tín hiệu với PC và máy trước/sau | Tín hiệu bắt tay (handshake) với dispenser và unloader |
| Kết nối SECS/GEM | Gửi kết quả, ảnh, sự kiện, báo động lên hệ thống nhà máy | Mất kết nối, dữ liệu dồn trong hàng đợi, sai cấu hình |
| Vỏ che sáng, khóa liên động | Che ánh sáng ngoài, ngăn người nhìn trực tiếp vào đèn UV | Nắp hở làm ảnh UV lẫn ánh sáng ngoài; khóa liên động bị vô hiệu |

**Các dòng máy khác nhau ở đâu?**

- **Số lane:** một lane hay hai lane. Hai lane cho năng suất gấp đôi nhưng mỗi lane có thể lệch nhau về đèn, camera và căn chỉnh, nên phải đánh giá riêng từng lane.
- **Cách chụp:** camera cố định chụp cả carrier một lần, hoặc camera chạy trên gantry chụp từng vùng. Chụp một lần thì nhanh, chụp từng vùng thì độ phân giải cao hơn.
- **Loại đèn UV:** đèn LED UV phổ biến hơn đèn ống vì bật tắt tức thì và ít nóng. Bước sóng phổ biến là 365 nm hoặc 395 nm.
- **Đọc mã:** dùng chính camera kiểm tra, hay dùng đầu đọc mã riêng.
- **Kiểm tra 2D hay có thêm 3D:** máy có đo chiều cao thì kiểm được cả độ cao của keo.

## 3. Nguyên lý

### 3.1 Vì sao keo phát sáng dưới đèn UV

![Huỳnh quang dưới đèn UV](h3-huynh-quang.svg)

Nhiều loại keo được pha chất làm sáng quang học (optical brightener) hoặc thuốc nhuộm huỳnh quang. Theo một bài viết chuyên đề về keo, chất làm sáng quang học thường được pha khoảng **0,01–0,2% khối lượng**. Chúng hấp thụ UV sóng dài khoảng **365–375 nm** (vùng "đèn đen") rồi phát ra ánh sáng xanh khoảng **400–450 nm**.

Máy tận dụng hiện tượng này:

- Đèn UV chiếu lên carrier. Keo phát sáng xanh, nền không có chất huỳnh quang thì tối.
- Trước camera có **kính lọc** chặn tia UV phản xạ, chỉ cho ánh sáng huỳnh quang đi qua. Ảnh thu được gần như chỉ có keo, độ tương phản cao.
- Phần mềm tìm vùng sáng trong ảnh để biết keo có mặt ở đâu, phủ bao nhiêu, có tràn không.

Hai giới hạn cần biết:

- **Nền cũng có thể phát huỳnh quang.** Nhiều loại nhựa phát sáng xanh dưới UV, làm giảm tương phản với keo phát sáng xanh. Một số loại keo dùng chất phát huỳnh quang màu đỏ để tách khỏi nền.
- **Ánh sáng ngoài làm bẩn ảnh UV.** Tín hiệu huỳnh quang yếu hơn nhiều so với ánh sáng thường, nên vùng chụp phải được che kín.

Muốn biết keo đang dùng có phát huỳnh quang không và phát màu gì, xem tài liệu kỹ thuật của keo hoặc thử dưới đèn UV.

### 3.2 Cường độ UV quyết định độ tương phản

Ảnh huỳnh quang sáng hay tối tỉ lệ với cường độ UV chiếu vào. Đèn UV yếu dần theo giờ chạy. Một bài viết về thị giác máy nêu tuổi thọ điển hình của đèn UV khoảng **50.000 giờ**, so với khoảng **100.000 giờ** của đèn ánh sáng nhìn thấy, và cảm biến dùng cho UV cũng xuống cấp nhanh hơn.

Hậu quả ở hiện trường: ngưỡng sáng trong recipe được đặt khi đèn còn mới. Đèn yếu đi thì keo trông "mờ" hơn, máy bắt đầu báo **thiếu keo** trên unit thực ra vẫn đạt. Người vận hành thấy máy báo nhầm nhiều thì nới ngưỡng, và đến lúc keo thiếu thật thì máy không bắt được nữa. Đo cường độ UV định kỳ bằng radiometer (mục 5) là cách chặn vòng lặp này.

### 3.3 Rail băng tải và vị trí chụp

![Ảnh hưởng của rail không song song](h4-rail-song-song.svg)

Máy chụp ở một vị trí cố định. Carrier dừng ở đâu, xoay bao nhiêu là do **rail băng tải và stopper** quyết định. Hai rail không song song hoặc độ rộng lane sai thì:

- **Carrier bị xoay hoặc lệch:** fiducial ra xa vị trí kỳ vọng. Máy vẫn bù được nếu fiducial còn nằm trong vùng tìm kiếm, nhưng lệch quá thì báo lỗi fiducial và dừng.
- **Mã 2D lệch khỏi vùng đọc:** vùng đọc mã thường được đặt hẹp để đọc nhanh. Carrier lệch làm mã nằm sát mép hoặc ra ngoài vùng đọc, gây no-read lác đác, thường ở các unit xa fiducial nhất.
- **Carrier nghiêng hoặc kênh lên:** một mép cao hơn mép kia làm ảnh mất nét ở một phía, các phép đo cạnh và góc bị sai.
- **Lỗi khác nhau giữa hai lane:** hai lane có rail riêng; cùng một recipe mà một lane báo lỗi nhiều hơn hẳn là dấu hiệu nên kiểm tra cơ khí lane đó trước khi sửa recipe.

### 3.4 Đọc mã 2D trên unit

Mã 2D khắc hoặc in trực tiếp lên unit (direct part mark, DPM) khó đọc hơn mã in trên nhãn: độ tương phản thấp, bề mặt phản xạ, vết khắc nông. Tiêu chuẩn ISO/IEC 29158 là hướng dẫn đánh giá chất lượng mã DPM, có quy định riêng về điều kiện chiếu sáng và cách chấm điểm so với ISO/IEC 15415 cho mã in.

Những nguyên nhân no-read hay gặp ở hiện trường:

- Ánh sáng không hợp với kiểu mã (mã khắc thường cần chiếu sáng góc thấp hoặc đồng trục, khác với mã in).
- Ảnh mất nét do carrier nghiêng hoặc chiều cao thay đổi.
- Keo hoặc bụi phủ lên mã.
- Mã nằm ngoài vùng đọc do carrier lệch (mục 3.3).
- Chất lượng mã kém từ trạm khắc; nếu vậy, sửa ở UVA chỉ là chữa cháy.

## 4. Recipe: chương trình kiểm tra

Recipe UVA lưu cài đặt cho **một tổ hợp sản phẩm + carrier/tray + loại keo**. Recipe được xác nhận bằng bộ mẫu đã biết trước kết quả (mẫu đạt và mẫu lỗi), chạy trên **cả hai lane**.

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Carrier và lane

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước carrier, độ rộng lane | Theo bản vẽ carrier | Lane chật làm carrier kẹt hoặc kênh; lane rộng làm carrier xoay |
| Ma trận unit (hàng × cột, bước) | Theo bản vẽ carrier | Sai bước làm vùng kiểm tra lệch dần về phía cuối carrier |
| Hướng carrier khi vào máy | Cố định một hướng | Carrier vào ngược hướng phải bị phát hiện, không được kiểm tra nhầm |
| Thời gian chờ ổn định sau khi stopper chặn | Đủ để carrier hết rung | Chụp khi carrier còn rung làm ảnh nhòe |

### 4.2 Fiducial và căn chỉnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Fiducial dùng để căn | Ít nhất hai điểm, càng xa nhau càng tốt | Hai điểm gần nhau làm sai số góc lớn |
| Vùng tìm kiếm fiducial | Đủ rộng cho sai lệch bình thường của rail và stopper | Nới vùng tìm kiếm để "hết báo lỗi" sẽ che đi vấn đề cơ khí |
| Điểm khớp tối thiểu | Theo hãng máy | Fiducial mòn, bẩn trên carrier cũ làm điểm khớp giảm dần |
| Giới hạn lệch cho phép | Theo kích thước vùng kiểm tra | Lệch vượt giới hạn thì dừng, không bù |

### 4.3 Đèn và camera

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Cường độ đèn UV | Theo mức đã dùng khi xác nhận recipe | Ghi lại kết quả radiometer lúc xác nhận để có mốc so sánh |
| Thời gian phơi sáng, gain cho ảnh UV | Đủ để keo sáng rõ mà không bão hòa | Tăng gain để bù đèn yếu làm tăng nhiễu; nên thay hoặc chỉnh đèn |
| Đèn cho fiducial và mã 2D | Theo kiểu mã: in hay khắc | Một kiểu đèn khó tối ưu cho cả fiducial, mã và cạnh unit cùng lúc; có thể cần nhiều lần chụp |
| Lấy nét | Theo chiều cao bề mặt unit trên carrier | Đổi carrier hoặc tray có độ dày khác phải kiểm tra lại |

### 4.4 Đọc mã 2D

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại mã, kích thước ô | Theo thiết kế mã của sản phẩm | Khai báo đúng giúp đọc nhanh và ít đọc nhầm |
| Vùng đọc mỗi unit | Bao quanh mã có dư biên | Biên quá hẹp gây no-read khi carrier lệch nhẹ |
| Số lần thử lại, đổi đèn khi thử lại | Theo năng suất cho phép | Thử lại nhiều làm chậm cycle time |
| Xử lý no-read | Gán NG riêng (mã lỗi no-read) | Không gán OK mặc định |
| Kiểm tra trùng mã | Bật | Hai unit cùng mã là dấu hiệu đọc nhầm hoặc lỗi ở trạm khắc |

### 4.5 Các bước kiểm tra

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Vùng kiểm tra keo | Theo bản vẽ vị trí bơm keo | Vẽ vùng "phải có keo" và vùng "không được có keo" riêng |
| Ngưỡng sáng để tách keo khỏi nền | Đặt từ ảnh mẫu đạt, dưới cường độ UV đã ghi | Đèn trôi làm ngưỡng không còn đúng |
| Tỉ lệ phủ keo cho phép | Theo yêu cầu sản phẩm; xem ví dụ dưới | Kiểm tra cả mẫu thiếu keo và mẫu thừa keo |
| Đo góc, cạnh unit | Theo bản vẽ unit | Phép đo cạnh dùng đèn thường, không dùng ảnh UV |
| Thứ tự các bước | Bước nào phụ thuộc kết quả bước trước thì đặt sau | Ví dụ: căn vị trí unit trước rồi mới kiểm keo |

**Ví dụ đã công bố.** Một bằng sáng chế về kiểm tra keo bằng huỳnh quang mô tả cách chia vùng: vẽ vùng biên trong và vùng biên ngoài quanh vị trí bơm keo, rồi đếm tỉ lệ pixel phát sáng trong mỗi vùng. Ví dụ trong bằng sáng chế: vùng trong kỳ vọng phủ 100% nhưng đo được 92% thì là thiếu keo; vùng ngoài kỳ vọng phủ khoảng 50% với ngưỡng chấp nhận 40–60%. Đây là ví dụ minh họa cách đặt ngưỡng, không phải ngưỡng dùng chung cho mọi sản phẩm.

### 4.6 Phán định và dữ liệu

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Mã lỗi | Mỗi bước kiểm tra một mã lỗi riêng | Gộp chung một mã "NG" làm mất thông tin khi phân tích |
| Ảnh lưu và gửi | Ảnh unit NG, và ảnh mẫu unit OK theo tần suất | Gửi mọi ảnh làm nặng mạng và ổ cứng |
| Dữ liệu gửi lên host | Kết quả theo 2DID, mã lỗi, lane, thời gian | Đồng hồ PC hai lane phải khớp giờ hệ thống nhà máy |
| Hành vi khi mất kết nối host | Theo quy định của nhà máy: dừng, hoặc lưu đệm rồi gửi lại | Lưu đệm quá lâu dễ mất dữ liệu khi PC khởi động lại |

**SECS/GEM là gì, ở mức FSE cần biết.** SECS/GEM là bộ tiêu chuẩn SEMI cho giao tiếp giữa máy và hệ thống của nhà máy (host). SEMI E5 (SECS-II) định nghĩa nội dung tin nhắn, SEMI E30 (GEM) định nghĩa mô hình hành vi chung của máy, SEMI E37 (HSMS) truyền các tin nhắn đó qua TCP/IP. Các loại tin nhắn hay gặp:

| Tin nhắn | Hướng | Dùng để |
|---|---|---|
| S6F11 | Máy → host | Báo sự kiện, ví dụ đã kiểm xong một carrier, kèm dữ liệu |
| S5F1 | Máy → host | Báo động |
| S2F41 | Host → máy | Lệnh từ xa, ví dụ bắt đầu, dừng |
| S7F3 | Host → máy | Tải recipe xuống máy |

Danh sách sự kiện, dữ liệu kèm theo và lệnh cụ thể do tài liệu giao tiếp (GEM manual) của máy và yêu cầu của nhà máy quy định. Khi mất dữ liệu, cần biết lỗi nằm ở máy (không phát sự kiện), ở mạng, hay ở host (không trả lời).

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – carrier/tray – loại keo*.
    - Xác nhận recipe trên **cả hai lane** bằng cùng bộ mẫu chuẩn, có mẫu đạt và mẫu lỗi của từng bước kiểm tra.
    - Ghi kèm recipe: cường độ UV đo bằng radiometer lúc xác nhận, phiên bản phần mềm, ngày.
    - Không nới ngưỡng keo để giảm báo nhầm trước khi đo lại đèn UV.
    - Nếu host tải recipe xuống máy (S7F3), phiên bản trên máy phải khớp phiên bản đã duyệt.

## 5. Bảo dưỡng: kiểm tra đèn UV bằng radiometer

![Đo cường độ UV bằng radiometer](h6-radiometer.svg)

Cách kiểm tra đèn UV đáng tin nhất là đo cường độ chiếu xạ (irradiance, thường tính bằng mW/cm²) bằng **radiometer**, thay vì nhìn ảnh rồi đoán. Một số điểm để phép đo lặp lại được:

- **Radiometer phải đúng dải bước sóng.** Đầu đo được chế tạo cho một dải bước sóng nhất định. Tài liệu thử nghiệm của một hãng radiometer cho thấy máy đo dải 395 nm đọc ra rất ít khi đo đèn 365 nm. Dùng sai đầu đo thì số đọc thấp mà đèn vẫn tốt, hoặc ngược lại.
- **Cùng vị trí, cùng khoảng cách, cùng đầu đo.** Cường độ thay đổi theo khoảng cách tới đèn. Trong cùng tài liệu đó, một nguồn LED UV đo được khoảng 9 W/cm² ở 5 mm nhưng chỉ còn khoảng 5 W/cm² ở 25 mm. Nên làm một đồ gá đặt đầu đo tại đúng mặt phẳng của unit, ở vài điểm cố định (giữa và các góc vùng chụp).
- **Đo cả hai lane** và so với nhau.
- **Lấy mốc khi đèn mới** hoặc lúc xác nhận recipe, rồi ghi xu hướng. Đặt ngưỡng cảnh báo và ngưỡng thay đèn theo kết quả kiểm tra mẫu chuẩn, không đặt theo cảm tính.
- **Hiệu chuẩn radiometer** theo chu kỳ của nhà sản xuất máy đo. Radiometer trôi thì mọi số đo sau đó đều sai.

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Đèn UV | Cường độ đo được giảm so với mốc; báo thiếu keo tăng | Vệ sinh, chỉnh hoặc thay đèn; đo lại; chạy lại mẫu chuẩn |
| Ống kính, kính lọc | Ảnh mờ, tương phản giảm ở cả ảnh UV lẫn ảnh thường | Vệ sinh theo hướng dẫn; kiểm tra kính lọc không nứt, không bị lắp nhầm |
| Rail, độ rộng lane | Carrier xoay, lỗi fiducial, no-read tăng ở một lane | Đo độ song song và độ rộng lane theo chiều dài, chỉnh lại |
| Stopper | Vị trí dừng thay đổi giữa các carrier | Kiểm tra mòn, độ rơ, áp khí hoặc lực lò xo |
| Cảm biến có hàng | Chụp khi carrier chưa tới, hoặc không chụp | Vệ sinh, chỉnh vị trí |
| PC mỗi lane | Ổ cứng đầy, chạy chậm, đồng hồ lệch | Dọn ảnh theo chính sách lưu trữ, đồng bộ thời gian |
| Kết nối host | Báo động mất kết nối, dữ liệu dồn | Kiểm tra mạng, cấu hình HSMS (địa chỉ, cổng, chế độ chủ động/bị động) |

!!! warning "An toàn khi làm việc với đèn UV"
    Không nhìn trực tiếp vào đèn UV, không vô hiệu hóa khóa liên động của nắp máy khi đèn đang bật. Khi phải mở nắp để đo hoặc chỉnh đèn, dùng kính bảo hộ chống UV và che phần da hở theo quy định an toàn của nhà máy. Ở EU, giới hạn phơi nhiễm bức xạ quang học không kết hợp (gồm UV) được quy định trong Chỉ thị 2006/25/EC.

## 6. Lỗi thường gặp và nguyên nhân

![Lỗi UVA hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Báo thiếu keo nhầm | Unit báo thiếu nhưng soi tay thấy đủ keo | Đèn UV yếu, kính lọc bẩn, ngưỡng đặt khi đèn mới | Đo radiometer, vệ sinh, chạy lại mẫu chuẩn |
| Lọt thiếu keo | Unit thiếu keo nhưng máy cho qua | Ngưỡng bị nới, nền phát huỳnh quang lẫn với keo | Kiểm tra lại ngưỡng bằng mẫu lỗi chuẩn |
| Báo tràn keo nhầm | Vùng ngoài sáng dù không có keo | Nền hoặc carrier phát huỳnh quang, ánh sáng ngoài lọt vào | Kiểm tra vỏ che, đổi vùng kiểm tra, xem nền dưới UV |
| No-read mã 2D | Một số unit không đọc được mã | Carrier lệch, mất nét, keo phủ mã, chất lượng mã kém | Kiểm tra rail và stopper, vùng đọc, chất lượng mã |
| Lỗi fiducial | Máy dừng, báo không tìm thấy fiducial | Carrier xoay, fiducial bẩn hoặc mòn, đèn sai | Kiểm tra rail, carrier, đèn |
| Một lane lỗi nhiều hơn lane kia | Tỉ lệ NG khác hẳn giữa hai lane | Đèn, camera hoặc cơ khí của lane đó lệch | So radiometer và mẫu chuẩn giữa hai lane |
| Mất dữ liệu trên host | Unit có trong máy nhưng không có trên hệ thống | Mất kết nối, sự kiện không được gửi, lệch giờ | Kiểm tra log SECS/GEM hai phía |
| Carrier kẹt, chồng | Máy dừng, báo quá thời gian | Rail chật, stopper kẹt, bắt tay với máy sau lỗi | Kiểm tra cơ khí và tín hiệu PLC |

!!! warning "Trước khi sửa recipe"
    Báo nhầm tăng dần theo tuần thường là do **đèn hoặc cơ khí trôi**, không phải recipe sai. Hãy đo radiometer, chạy bộ mẫu chuẩn trên cả hai lane và kiểm tra rail trước. Nới ngưỡng để giảm báo nhầm khi chưa tìm ra nguyên nhân là cách nhanh nhất để máy bắt đầu cho lọt lỗi thật.

## Tài liệu tham khảo

- Adhesives Magazine, [What Technologies Are Involved in Making Adhesives That Fluoresce Under Ultraviolet (UV) Light?](https://www.adhesivesmag.com/articles/95863-what-technologies-are-involved-in-making-adhesives-that-fluoresce-under-ultraviolet-uv-light) (chất làm sáng quang học, bước sóng hấp thụ và phát xạ)
- Intertronics, [Fluorescence in adhesives and coatings](https://intertronics.co.uk/2023/10/fluorescence-in-adhesives-and-coatings/) (đèn 365 nm, nhựa phát huỳnh quang xanh, keo phát huỳnh quang đỏ)
- Association for Advancing Automation, [UV Inspection Detects the Ultra-Small Details](https://www.automate.org/vision/industry-insights/uv-inspection-detects-the-ultra-small-details) (365/395 nm, kính lọc, tuổi thọ đèn UV)
- Google Patents, [US9626754B2: System, apparatus and method for dispensed adhesive material inspection](https://patents.google.com/patent/US9626754) (chia vùng và ngưỡng tỉ lệ phủ keo)
- EIT, [LEDCure L395 Performance](https://cdn.shopify.com/s/files/1/1343/9763/files/LEDCure_Feedback.pdf) (đáp ứng phổ của radiometer, cường độ theo khoảng cách)
- ISO, [ISO/IEC 29158: Direct Part Mark (DPM) Quality Guideline](https://committee.iso.org/standard/69411.html)
- SEMI, [Intro to SEMI Communication Standards](https://semi.org/en/standards-watch-2022-Sept/intro-to-semi-communication-standards) (SECS-II, GEM, HSMS)
- PDF Solutions, [High-Level Overview of Equipment Communication during Semiconductor Fabrication](https://www.pdf.com/high-level-overview-of-equipment-communication-during-semiconductor-fabrication/) (S6F11, S5F1, S2F41, S7F3)
- EUR-Lex, [Directive 2006/25/EC về bức xạ quang học nhân tạo](https://eur-lex.europa.eu/eli/dir/2006/25/)
