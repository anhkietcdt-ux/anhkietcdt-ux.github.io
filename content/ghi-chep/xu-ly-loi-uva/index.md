---
title: "Xử lý lỗi máy UVA (đọc mã 2D + sấy UV): sổ tay mang theo khi đi site"
date: 2026-12-21
tags: [UVA, UV curing, UV LED, troubleshooting, 2DID, radiometer, FSE]
summary: Sổ tay xử lý sự cố cho máy UVA hai lane đọc mã 2D và sấy UV sau máy bơm keo - tách lỗi máy khỏi lỗi keo bằng radiometer, bảng tra nhanh theo cụm (sấy UV, đọc mã, băng tải và cửa, môi trường, PC và dữ liệu), phân tích 4 lỗi điển hình (keo chưa cứng, đèn không sáng hoặc quá nhiệt, đai nhảy và quá thời gian vận chuyển, no-read), các nhóm alarm, PM và checklist.
draft: false
---
Bài này dành cho lúc chính **máy UVA** có vấn đề: keo ra khỏi máy chưa cứng, đầu UV không sáng hoặc báo quá nhiệt, cửa chắn sáng không đóng, đai băng tải nhảy, carrier báo quá thời gian, mã 2D không đọc được, báo động độ ẩm hay tĩnh điện. Phần cấu tạo, nguyên lý cường độ và liều UV, recipe và SECS/GEM nằm ở bài [UVA](/back-end/uva/). Khung tư duy chung xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/) và [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/); lỗi băng tải và bắt tay SMEMA nói chung có ở [Xử lý lỗi hệ vận chuyển](/ghi-chep/xu-ly-loi-van-chuyen/).

Máy tham chiếu là một dòng máy hai lane của một hãng châu Á (giấu tên): mỗi lane có trạm camera đọc mã với đèn đỏ hoặc trắng, buồng sấy với các đầu UV LED 365 nm và cửa chắn sáng hai đầu, băng tải đai phẳng chia vùng vào, làm việc và ra, các cảm biến cường độ UV, nhiệt độ đầu đèn, độ ẩm, nhiệt độ và tĩnh điện; mỗi lane một PLC và một PC, máy có UPS.

![Những điểm hay phát sinh lỗi trên máy UVA](u0-diem-hay-loi.svg)

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- **Tia UV không thấy được và gây hại chậm.** Bỏng mắt và da do UV thường chỉ có triệu chứng sau vài giờ, nên lúc làm không có cảm giác gì để cảnh báo. Không nhìn vào đầu đèn, không thử bật đèn khi nắp mở; nếu phải đo hoặc chỉnh khi nắp mở, đeo kính chống UV, che da và làm theo quy định an toàn của nhà máy.
- **Không vô hiệu hóa khóa liên động** của nắp và cửa chắn sáng để "chạy thử cho nhanh". Sau khi sửa phải kiểm tra lại khóa liên động hoạt động.
- **Đầu đèn có thể còn nóng** sau khi tắt. Chờ nguội trước khi lau kính hay tháo đầu đèn.
- **Cửa chắn sáng chạy bằng xi lanh khí.** Xả khí, khóa khí trước khi đưa tay vào hành trình cửa. Nắp tủ dùng lò xo khí; lò xo yếu thì nắp có thể sập.
- **Nhiều nguồn năng lượng:** điện, khí nén, UPS. Tắt máy rồi mà UPS vẫn cấp điện cho PC và một phần mạch. Làm LOTO theo quy định nhà máy trước khi mở tủ điện.

### 1.2 Thu thập thông tin

| Hỏi / lấy | Vì sao |
|---|---|
| Lane nào, đầu đèn nào, từ lúc nào | Lỗi chỉ ở một lane hay một đầu đèn khoanh vùng rất nhanh |
| Báo động đang hiện và lịch sử báo động | Một báo động có thể chặn lệnh bật đèn hay mở cửa |
| Số đo cường độ của cảm biến trong máy theo thời gian | Giảm dần qua nhiều tuần hay rơi đột ngột là hai câu chuyện khác nhau |
| Số đo radiometer lần gần nhất và mốc lúc xác nhận recipe | Mốc để biết đèn còn như lúc xác nhận không |
| Có vừa đổi keo, đổi carrier, đổi recipe, thay đầu đèn, PM không | Phần lớn sự cố bắt đầu ngay sau một thay đổi |
| Unit lỗi (keo chưa cứng, no-read): mã 2D và vị trí trên carrier | Lỗi tập trung ở một vị trí trên carrier thường là cơ khí hoặc vùng chiếu |

### 1.3 Câu hỏi đầu tiên: máy hay keo?

![Tách lỗi máy khỏi lỗi keo bằng radiometer](u1-may-hay-keo.svg)

Khi keo sau UVA chưa cứng hết, đừng tăng công suất đèn ngay. Đặt radiometer đúng chiều cao bề mặt unit trong vùng chiếu, đo từng đầu đèn của lane bị lỗi, so với mốc lúc xác nhận recipe.

- Cường độ thấp hơn mốc rõ rệt: nghi **máy** (đèn, kính cửa sổ, công suất đặt, khoảng cách). Xem mục 3.1.
- Cường độ vẫn đạt: nghi **keo hoặc quy trình** (lô keo, keo hết hạn hoặc bảo quản sai, lượng keo quá dày, keo nằm khuất dưới linh kiện). Báo kỹ sư quy trình, giữ lại unit, mã 2D và số đo.

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    - **Máy:** cường độ giảm ở mọi carrier của một lane hay một đầu đèn; báo nhiệt độ đầu đèn; báo cường độ từ cảm biến trong buồng.
    - **Vật liệu:** chỉ một lô keo, máy đo vẫn đạt; keo cứng mặt ngoài nhưng ướt bên dưới khi lớp keo dày.
    - **Recipe:** chỉ một sản phẩm, thường sau khi rút thời gian chiếu, đổi công suất, đổi carrier dày hơn.
    - **Thao tác:** đầu đèn bị nâng lên sau PM mà không trả về vị trí cũ, kính cửa sổ lau sai cách, radiometer dùng sai dải bước sóng.

## 2. Bảng tra nhanh

### 2.1 Sấy UV

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Keo chưa cứng hết | Cường độ thấp; thời gian chiếu bị rút; một đầu đèn tắt; keo | Báo động hiện tại → công suất và thời gian trong recipe → đo radiometer từng đầu → kiểm tra keo | Theo mục 3.1 | Đo radiometer định kỳ, có mốc |
| Báo cường độ UV thấp | Kính cửa sổ bẩn; mặt cảm biến bẩn; đèn già | Lau mặt cảm biến → lau kính → đo radiometer | Nếu radiometer vẫn thấp sau khi lau: thay đầu đèn | Lau kính, cảm biến theo lịch |
| Cảm biến báo thấp, radiometer đo đạt | Mặt cảm biến bẩn hoặc cảm biến trôi | Lau cảm biến, so lại | Hiệu chỉnh hoặc thay cảm biến theo hãng | Đối chứng cảm biến với radiometer khi PM |
| Đèn không sáng | Báo động khác đang chặn; không có lệnh bật; công suất đặt bằng 0; dây điều khiển lỏng; bộ điều khiển đèn mất nguồn hoặc giao tiếp | Theo thứ tự ở mục 3.2 | Sửa đúng chỗ, thử lại khi nắp đóng | Kiểm tra đầu nối sau mỗi lần tháo đầu đèn |
| Báo nhiệt độ đầu đèn cao | Quạt yếu hoặc hỏng; lọc bụi tắc; khe gió bị chắn; phòng nóng | Nghe quạt → nhìn lọc, khe gió → nhiệt độ phòng | Vệ sinh lọc, thay quạt | Vệ sinh cửa gió hằng tháng |
| Không tải được thông số xuống bộ điều khiển đèn, quá thời gian chờ | Bộ điều khiển tắt; cáp truyền thông; lỗi giao tiếp | Nguồn bộ điều khiển → cáp → khởi động lại theo thứ tự hãng quy định | Thay cáp hoặc bộ điều khiển | - |
| Keo cứng không đều trên carrier | Một đầu đèn yếu hơn; carrier nghiêng; vùng chiếu không phủ hết | Đo radiometer ở nhiều điểm → kiểm tra rail | Thay đầu yếu, chỉnh rail | Đo nhiều điểm, không chỉ điểm giữa |

### 2.2 Đọc mã 2D

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| No-read lác đác, ở góc carrier | Carrier lệch, rail không song song; vùng đọc hẹp | Xem ảnh mã lỗi → vị trí unit → đo rail | Chỉnh rail; nới vùng đọc vừa đủ | Đo độ song song rail theo lịch |
| No-read nhiều sau khi đổi sản phẩm hoặc trạm khắc | Đèn không hợp bề mặt mã mới; mã kém | Thử đèn đỏ và trắng, đổi phơi sáng → kiểm tra chất lượng mã | Chỉnh đèn trong recipe; báo trạm khắc nếu mã kém | Xác nhận đọc mã khi đổi sản phẩm |
| Một camera không có ảnh | Cáp USB lỏng; cổng hỏng | Thiết bị trên PC → cắm lại cáp → thử cổng khác | Thay cáp, cổng | Cố định cáp chống rung |
| Đèn đọc mã không sáng | Bộ chỉnh độ sáng; cầu chì; dây LED | Đèn báo của dimmer → cầu chì → dây | Thay phần hỏng | - |
| Trùng mã | Đọc nhầm; lỗi ở trạm khắc | Xem ảnh hai unit | Báo trạm khắc; kiểm tra vùng đọc | Bật kiểm tra trùng mã |

### 2.3 Băng tải, cửa và cơ khí

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Đai phẳng nhảy khỏi puli | Độ căng sai; puli lệch; đai sờn mép | Nhìn đai chạy không tải → độ căng → độ thẳng puli (mục 3.3) | Căn lại, thay đai | Kiểm tra đai khi PM |
| Báo quá thời gian vận chuyển | Đai trượt; cảm biến quang bẩn; carrier kẹt; máy sau chưa nhận | Carrier đang dừng ở đâu → cảm biến vùng đó → đai → tín hiệu máy sau | Sửa đúng vùng | Lau cảm biến |
| Báo có hàng trong máy khi khởi động | Carrier còn sót trong lane | Mở nắp an toàn, lấy carrier ra | Khởi động lại | Lấy hết carrier trước khi tắt máy |
| Cửa chắn sáng không đóng hoặc không mở | Vật cản; xi lanh; áp khí; cảm biến vị trí; cáp | Nhìn hành trình cửa → áp khí → cảm biến → xi lanh | Dọn vật cản, thay phần hỏng | Kiểm tra cửa khi PM |
| Không chỉnh được độ rộng lane | Vướng cơ khí trên hành trình | Chạy tay chậm, tìm điểm vướng | Dọn, căn lại | - |
| Nắp tủ không giữ, tự sập | Lò xo khí yếu; bản lề, con lăn mòn | Thử mở nắp | Thay lò xo khí, siết bản lề | Kiểm tra khi PM |
| Ngăn kéo, ray trượt tủ kẹt | Ray bẩn, cong | Kéo thử | Vệ sinh, bôi trơn ray | - |

### 2.4 Môi trường, PC và dữ liệu

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Báo độ ẩm, nhiệt độ ngoài dung sai | Cảm biến trôi; điều kiện thật; dung sai đặt sai | Đo đối chứng bằng thiết bị cầm tay → so dung sai với quy định | Báo nhà máy nếu điều kiện thật sai; thay cảm biến nếu trôi | Đối chứng cảm biến khi PM |
| Báo tĩnh điện | Nối đất kém; khử tĩnh điện thượng nguồn hỏng; cảm biến | Đo đối chứng → kiểm tra nối đất | Sửa nối đất, báo ESD nhà máy | - |
| Máy báo quá thời gian trao đổi dữ liệu giữa PC và PLC | Phần mềm giao tiếp trên PC không chạy | Xem phần mềm còn chạy không | Khởi động lại phần mềm theo thứ tự hãng quy định | Không tắt các dịch vụ của máy |
| Mất điện mà PC không tự tắt | Phần mềm hoặc dịch vụ UPS không chạy | Xem dịch vụ UPS, cáp giao tiếp UPS | Cài lại, bật dịch vụ | Thử mất điện có kiểm soát khi PM |
| Máy chạy chậm, treo | Ổ cứng đầy; phần mềm diệt virus quét file | Dung lượng ổ → tiến trình chạy nền | Dọn dữ liệu theo chính sách | Lịch dọn và sao lưu |
| Unit không có dữ liệu trên host | Mất kết nối SECS/GEM; lệch giờ | Log hai phía | Sửa kết nối, đồng bộ giờ | Đồng bộ thời gian tự động |

## 3. Bốn lỗi điển hình, phân tích kỹ

### 3.1 Keo ra khỏi máy chưa cứng hết

![Những gì làm cường độ UV tại bề mặt keo giảm](u2-cuong-do-tut.svg)

Theo một bài viết kỹ thuật về đo LED UV, cường độ tại bề mặt keo phụ thuộc mức công suất đặt, khoảng cách và độ sạch của kính cửa sổ đầu đèn; keo thường đòi cả cường độ tối thiểu và liều tối thiểu. Thứ tự kiểm tra:

1. **Recipe:** công suất từng đầu và thời gian chiếu có đúng bản đã duyệt không. Rút thời gian để tăng năng suất là nguyên nhân hay gặp mà ít ai nghĩ tới.
2. **Báo động và trạng thái đèn:** có đầu nào tắt hoặc vừa tự cắt vì quá nhiệt không.
3. **Radiometer:** đo từng đầu, ở vài điểm trong vùng chiếu, đúng chiều cao bề mặt unit, so với mốc.
4. **Lau kính cửa sổ** theo hướng dẫn hãng (đèn nguội, dùng đúng dung môi), đo lại. Hơi keo và bụi bám trên kính làm giảm lượng UV đi qua; các tài liệu sáng chế về buồng sấy UV dùng chính việc so cường độ trước và sau kính để quyết định khi nào lau.
5. **Khoảng cách:** đầu đèn có bị nâng, carrier có dày hơn không. Cường độ đổi mạnh theo khoảng cách.
6. Cường độ vẫn thấp sau khi lau và đúng khoảng cách: đầu đèn đã già, lập kế hoạch thay. Theo tài liệu của một hãng nguồn LED, LED UV yếu dần, thời gian làm việc điển hình trong khoảng 20.000 đến 60.000 giờ bật.
7. Radiometer đạt mà keo vẫn chưa cứng: chuyển sang keo và quy trình (mục 1.3).

!!! warning "Sai lầm hay gặp"
    Tăng công suất đèn để bù kính bẩn. Keo có thể cứng lại, nhưng đèn chạy nóng hơn, già nhanh hơn, và kính vẫn bẩn. Lau kính và đo lại trước.

### 3.2 Đầu UV không sáng, hoặc báo quá nhiệt

![Thứ tự kiểm tra khi đầu UV không sáng](u3-den-khong-sang.svg)

Tài liệu bảo trì của hãng tham chiếu liệt kê các nguyên nhân đèn UV không sáng theo đúng kiểu "từ phần mềm xuống phần cứng": đang có báo động, thiếu tín hiệu bật từ bên ngoài, thông số công suất bị đặt bằng không, dây điều khiển lỏng. Đi theo thứ tự trên hình: mấy bước đầu chỉ mất vài phút và không phải mở nắp.

**Quá nhiệt.** LED nóng thì công suất phát giảm, chạy nóng kéo dài thì LED xuống cấp vĩnh viễn; tài liệu sáng chế về mô-đun LED UV nhấn mạnh tuổi thọ phụ thuộc mạnh vào nhiệt độ mối nối, và khi hệ làm mát hỏng thì phải cắt điện ngay. Vì thế báo quá nhiệt là báo động thật, không phải báo động phiền.

1. Nghe và nhìn quạt của đầu đèn có quay không.
2. Kiểm tra lọc bụi, khe gió có bị tắc hay bị chắn bởi vật để trên máy không.
3. Xem nhiệt độ phòng, máy có đặt sát tường hay cửa gió điều hòa thổi nóng vào không.
4. Đèn vẫn quá nhiệt khi quạt và lọc tốt: kiểm tra cảm biến nhiệt độ và tiếp xúc tản nhiệt theo hướng dẫn hãng.

### 3.3 Đai nhảy khỏi puli, carrier báo quá thời gian

![Đai phẳng lệch khi puli không song song](u4-dai-nhay.svg)

Máy dùng đai phẳng mỏng. Đai phẳng tự bò về phía puli bị lệch; chỉ cần một puli lệch nhẹ là đai dần chạy ra mép rồi nhảy khỏi puli. Tài liệu của hãng tham chiếu nêu hai nguyên nhân chính là **độ căng** và **độ thẳng** của puli.

1. Chạy băng tải không tải, nhìn đai có bò dần về một phía không.
2. Kiểm tra độ căng đai theo hướng dẫn hãng; căng quá làm mòn ổ bi, chùng quá làm trượt.
3. Kiểm tra puli song song với nhau và vuông góc với rail; ổ bi puli có rơ không.
4. Mép đai sờn, rách thì thay đai, đừng chỉnh puli để "giữ" một sợi đai hỏng.
5. Chạy thử không tải rồi có tải trên cả hai lane.

![Các vùng vận chuyển và nơi hay báo quá thời gian](u5-qua-thoi-gian.svg)

**Quá thời gian vận chuyển.** PLC biết carrier ở đâu nhờ cảm biến quang từng vùng. Carrier không tới cảm biến kế tiếp trong thời gian cho phép thì báo lỗi. Việc đầu tiên là **nhìn xem carrier đang dừng ở vùng nào**, rồi kiểm tra cảm biến, đai và cửa của đúng vùng đó. Carrier ra không được thì xem tín hiệu sẵn sàng của máy sau trước khi đụng vào UVA.

### 3.4 No-read mã 2D

1. Xem ảnh của các unit no-read: mã có nằm trong vùng đọc không, ảnh có nét không, mã có bị keo hay bụi phủ không.
2. No-read tập trung ở một vị trí trên carrier (ví dụ luôn ở một góc): carrier lệch hoặc xoay, đo độ song song rail. Một cách đơn giản là đẩy carrier chuẩn dọc lane và đo khoảng cách tới hai rail ở nhiều điểm.
3. No-read rải rác sau khi đổi sản phẩm: thử đèn đỏ và trắng, chỉnh độ sáng và phơi sáng trên mẫu thật.
4. Mã mờ, nông, thiếu ô: đánh giá chất lượng mã theo hướng dẫn DPM (ISO/IEC 29158) và báo trạm khắc.
5. Một camera mất hẳn ảnh: kiểm tra thiết bị trên PC, cắm lại cáp USB.

## 4. Các nhóm alarm theo cụm máy

Mã alarm và tên màn hình khác nhau giữa các hãng. Dưới đây là cách nhóm theo chức năng để biết bắt đầu từ đâu.

| Nhóm | Thường báo khi | Hướng xử lý |
|---|---|---|
| An toàn | Dừng khẩn, nắp mở, khóa liên động | Tìm nguyên nhân, đóng nắp, reset theo thứ tự hãng quy định |
| Khởi tạo | Còn carrier trong lane khi khởi động; cơ cấu không về vị trí ban đầu | Lấy carrier ra, kiểm tra cơ cấu, cảm biến vị trí |
| Đèn UV | Không tải được thông số, quá thời gian giao tiếp với bộ điều khiển đèn, cường độ thấp, nhiệt độ cao | Mục 3.1, 3.2 |
| Cửa chắn sáng | Cửa không đóng hoặc không mở kịp | Vật cản, xi lanh, áp khí, cảm biến, cáp |
| Vận chuyển | Quá thời gian giữa các cảm biến, bắt tay SMEMA với máy trước và sau | Mục 3.3 |
| Đọc mã và chiếu sáng | No-read, quá thời gian bật đèn đọc mã | Mục 3.4; dimmer, dây LED, cáp |
| Môi trường | Độ ẩm, nhiệt độ, tĩnh điện ngoài dung sai | Đo đối chứng; xem dung sai; báo nhà máy nếu điều kiện thật |
| Giao tiếp | Lỗi giao tiếp với các thiết bị ngoại vi, quá thời gian trao đổi dữ liệu giữa PC và PLC, mất kết nối host | Kiểm tra phần mềm giao tiếp đang chạy, cáp, cấu hình |
| Điện | Mất nguồn, UPS báo, cầu chì | Kiểm tra nguồn vào, UPS, cầu chì từng nhánh |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Chu kỳ dưới đây là tham khảo; lịch chính thức theo tài liệu của hãng và quy định của nhà máy.

| Việc | Chu kỳ gợi ý | Liên quan lỗi | Dấu hiệu nên làm sớm hơn |
|---|---|---|---|
| Lau bụi máy, nhìn tổng quát | Hằng ngày | Mọi lỗi | - |
| Đo cường độ UV bằng radiometer, từng đầu, cả hai lane | Hằng tháng | Keo chưa cứng | Cảm biến trong máy báo giảm |
| Kiểm tra kính cửa sổ đầu UV (bẩn, già hóa), lau | Hằng tháng | Cường độ thấp | Cường độ giảm, keo bắn |
| Vệ sinh cửa gió, lọc, kiểm tra quạt đầu đèn | Hằng tháng | Quá nhiệt | Báo nhiệt độ cao |
| Kiểm tra dòng, áp của đầu LED theo hướng dẫn hãng | Theo hãng | Đèn yếu, không sáng | - |
| Kiểm tra cửa chắn sáng, xi lanh, cảm biến vị trí | Hằng tháng | Lỗi cửa | Cửa chậm |
| Kiểm tra đai, puli, độ căng | Hằng tháng | Đai nhảy, quá thời gian | Đai bò mép |
| Đo độ song song rail bằng carrier chuẩn | 6 tháng | No-read, kẹt | No-read tăng ở một lane |
| Lau ống kính camera, kiểm tra đèn đọc mã | Hằng tháng | No-read | - |
| Đối chứng cảm biến ẩm, nhiệt, tĩnh điện, cường độ | Theo hãng | Báo động môi trường | Báo động lặp lại |
| Kiểm tra dừng khẩn, khóa liên động, lò xo khí nắp | Hằng tháng | An toàn | Sau khi sửa nắp, cửa |
| PC: ổ cứng, quét virus theo chính sách, vệ sinh bên trong; kiểm tra UPS | 3–6 tháng | Treo máy, mất dữ liệu | Ổ cứng gần đầy |
| Hiệu chuẩn radiometer | Theo nhà sản xuất máy đo, thường hằng năm | Mọi số đo cường độ | Số đo bất thường |

## 6. Checklist sau khi xử lý

1. Đóng nắp, kiểm tra khóa liên động và dừng khẩn hoạt động.
2. Đo radiometer từng đầu đèn của lane đã sửa, ghi lại số đo mới, so với mốc.
3. Chạy carrier mẫu trên lane đã sửa: mọi mã đọc được, cửa đóng mở bình thường, không báo quá thời gian.
4. Kiểm tra độ đóng rắn của keo trên unit mẫu theo cách kiểm tra khách hàng quy định.
5. Kiểm tra dữ liệu của carrier mẫu đã lên host đúng 2DID.
6. Nếu đã đổi recipe: lưu bản mới, ghi lý do và người duyệt.
7. Ghi service report: triệu chứng, số đo trước và sau, nguyên nhân, việc đã làm, phụ tùng đã thay.

!!! note "Đọc thêm"
    - [UVA: đọc mã 2D và sấy UV](/back-end/uva/)
    - [Advance Dispenser: máy bơm keo chính xác](/back-end/advance-dispenser/)
    - [Xử lý lỗi hệ vận chuyển](/ghi-chep/xu-ly-loi-van-chuyen/)
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)

## Tài liệu tham khảo

- Adhesives Magazine (EIT), [Understanding and Measuring UV LEDs](https://www.adhesivesmag.com/articles/98890-understanding-and-measuring-uv-leds)
- RadTech (Stowe), [UV Measurements of MP Lamps and LEDs for Process Design and Control](https://radtech.org/proceedings/2014/papers/Equipment/Stowe%20-%20UV%20Measurements%20of%20MP%20Lamps%20and%20LEDs%20for%20Process%20Design%20and%20Control.pdf)
- Excelitas, [Tài liệu kỹ thuật về nguồn UV LED làm mát bằng gió](https://www.excelitas.com/sites/default/files/assets/product/document/297506.pdf)
- US Patent 8330377, [Monitoring voltage to track temperature in solid state light modules](https://patents.google.com/patent/US8330377)
- US Patent 7501292, [Method for managing UV irradiation for curing semiconductor substrate](https://patents.google.com/patent/US7501292)
- US Patent 7935940, [Measuring in-situ UV intensity in UV cure tool](https://patents.google.com/patent/US7935940)
- ISO, [ISO/IEC 29158: Direct Part Mark (DPM) Quality Guideline](https://committee.iso.org/standard/69411.html)
- Lawrence Berkeley National Laboratory EHS, [Ultraviolet Radiation](https://ehs.lbl.gov/resource/documents/radiation-protection/non-ionizing-radiation/ultraviolet-radiation/)
- UK HSE, [COSHH Essentials in the Printing industry, P40: Wide-format printing with UV-curable inks](https://www.hse.gov.uk/PUBNS/guidance/p40.pdf) (hướng dẫn cho máy in mực UV, nguyên tắc áp dụng chung cho đầu sấy UV: che kín đầu sấy, nắp cố định hoặc có khóa liên động)
