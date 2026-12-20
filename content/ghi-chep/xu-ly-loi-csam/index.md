---
title: "Xử lý lỗi máy CSAM: sổ tay mang theo khi đi site"
date: 2026-12-21
tags: [CSAM, troubleshooting, siêu âm, A-scan, bọt khí, FSE]
summary: Sổ tay xử lý sự cố cho chính máy CSAM - cách tách "máy quét sai" khỏi "mẫu lỗi thật" bằng mẫu chuẩn, bảng tra nhanh theo cụm (tín hiệu, nước, chuyển động, phần mềm), phân tích 4 lỗi điển hình (mất tín hiệu, đốm giả do bọt khí, vùng ảnh đen và trôi theo nhiệt độ nước, ảnh răng cưa), các nhóm alarm, PM và checklist sau khi xử lý.
draft: false
---
Bài này dành cho lúc chính **máy CSAM** có vấn đề: A-scan không có tín hiệu, ảnh lấm tấm đốm, một vùng ảnh đen, mép die răng cưa, máy không về gốc. Khi máy quét đúng mà underfill có rỗ hay tách lớp thật, nguyên nhân nằm ở các khâu trước (rửa flux, bơm underfill, sấy), xem mục 7 bài [CSAM](/back-end/csam/). Phần nguyên lý, gate, chọn tần số và recipe cũng nằm ở bài đó. Khung tư duy chung xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/) và [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).

Máy tham chiếu là một dòng kính hiển vi âm học quét kiểu ngâm nước của một hãng châu Á (giấu tên): đầu dò hội tụ gắn trên trục Z, robot X/Y quét phía trên bể nước, bộ pulser/receiver tạo xung và khuếch đại tiếng dội, card số hóa và card điều khiển chuyển động trong PC.

![Những điểm hay phát sinh lỗi trên máy CSAM](t0-diem-hay-loi.svg)

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- **Nước và điện ở cạnh nhau.** Lau khô tay và khu vực quanh bể trước khi mở tủ điện. Thấy nước rò xuống sàn hay vào máng cáp thì tắt nguồn, tìm chỗ rò trước rồi mới làm tiếp. Mọi việc bên trong tủ điện phải làm LOTO theo quy định nhà máy.
- **Pulser phát xung điện áp cao.** Tắt pulser (hoặc tắt chức năng phát xung trong phần mềm) trước khi tháo, cắm cáp đầu dò. Đặt điện áp quá giới hạn của đầu dò có thể làm hỏng phần tử áp điện.
- **Trục Z có thể đâm đầu dò vào mẫu.** Thấu kính đầu dò tần số cao rất đắt và dễ trầy. Hạ Z ở tốc độ chậm khi gần mẫu, và dùng chức năng giới hạn Z an toàn (dừng trục khi tiếng dội mặt mẫu đến quá gần) nếu máy có.
- **Giá nâng mẫu và robot dùng chung không gian.** Nhiều máy chỉ cho nâng, hạ giá mẫu khi robot đã chạy về vị trí an toàn ở cuối hành trình. Đừng tìm cách ép giá chạy khi robot đang ở giữa bể.
- **Cửa và dừng khẩn:** kiểm tra cảnh báo mở cửa và nút dừng khẩn còn hoạt động trước khi chạy tự động.

### 1.2 Thu thập thông tin

| Hỏi / lấy | Vì sao |
|---|---|
| Ảnh C-scan lỗi **kèm A-scan** tại điểm nghi ngờ | Ảnh C-scan một mình không đủ để biết đó là rỗ, bọt khí hay lỗi gate |
| Recipe nào, đầu dò nào (tần số, tiêu cự) | Đầu dò lắp trên máy khác với đầu dò trong recipe là lỗi rất hay gặp |
| Lỗi từ lúc nào: sau khi thay nước, đổi đầu dò, đổi sản phẩm, PM? | Phần lớn sự cố bắt đầu ngay sau một thay đổi |
| Mọi sản phẩm hay chỉ một lot | Mọi sản phẩm cùng lúc thường là máy; một lot thường là quy trình |
| Nhiệt độ nước, lần thay nước gần nhất | Nước ấm lên trong ca làm dời vị trí lấy nét và gate |
| Ảnh mẫu chuẩn lần gần nhất | Mốc để biết máy còn cho ảnh như lúc xác nhận không |

### 1.3 Câu hỏi đầu tiên: máy hay mẫu?

![Tách lỗi máy khỏi lỗi mẫu bằng mẫu chuẩn](t1-may-hay-mau.svg)

Trước khi kết luận underfill có vấn đề, **quét lại mẫu chuẩn** (mẫu đã biết trước vị trí rỗ, tách lớp) bằng đúng recipe đã lưu, rồi so cả ảnh lẫn A-scan với lần xác nhận.

- Mẫu chuẩn cũng xấu đi: nghi **máy** (mục 2, 3).
- Mẫu chuẩn vẫn như cũ: ảnh lỗi trên sản phẩm là thật, báo kỹ sư quy trình. Giữ lại ảnh C-scan, A-scan và vị trí unit làm bằng chứng.

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    - **Máy:** mọi sản phẩm cùng xấu đi một lúc, mẫu chuẩn cũng lệch, tín hiệu yếu ở mọi vị trí.
    - **Vật liệu / quy trình:** chỉ một lot, rỗ tập trung theo kiểu của khâu bơm keo (góc xa cạnh bơm, chỗ hai dòng keo gặp nhau).
    - **Recipe:** chỉ một sản phẩm, thường sau khi sửa gate, đổi đầu dò hoặc đổi chiều cao giá mẫu.
    - **Thao tác:** mẫu đặt nghiêng, quên đuổi bọt, nước chưa đủ mức, gain bị chỉnh "cho ảnh sáng hơn".

## 2. Bảng tra nhanh

### 2.1 Tín hiệu và ảnh

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| A-scan không có tiếng dội mặt mẫu | Bọt khí dưới thấu kính; đầu dò chưa ngập nước; pulser tắt; cáp đầu dò lỏng | Nhìn mặt thấu kính → mực nước → trạng thái pulser → cáp, đầu nối | Đuổi bọt (nhiều phần mềm có chức năng rung đầu dò đuổi bọt), thêm nước, cắm lại cáp | Đuổi bọt mỗi lần hạ đầu dò vào nước |
| Tín hiệu yếu dần theo tuần | Mặt thấu kính bẩn hoặc trầy; nước đục; đầu dò xuống cấp | Quét mẫu chuẩn, so biên độ với mốc → soi thấu kính → thay nước rồi đo lại | Vệ sinh thấu kính đúng cách, thay nước; đầu dò hỏng thì thay | Ghi biên độ tiếng dội mẫu chuẩn thành xu hướng |
| Đốm sáng ngẫu nhiên, mỗi lần quét một khác | Bọt khí bám mặt mẫu hoặc trôi trong nước | So ảnh gate mặt trên với gate underfill (mục 3.2) → quét lại | Đuổi bọt trên mẫu, quét lại vùng đó | Nước khử khí, thả mẫu xuống nước nghiêng một góc |
| Một vùng ảnh đen hoặc trống | Interface gate quá ngắn, tiếng dội mặt chạy ra ngoài; mẫu cong | Xem A-scan tại vùng đen (mục 3.3) | Kéo dài interface gate, chỉnh lại theo mẫu cong nhất | Xác nhận recipe bằng strip cong nhất của sản phẩm |
| Vị trí nét và gate trôi trong ca | Nhiệt độ nước thay đổi | Ghi nhiệt độ nước đầu ca và lúc lỗi | Ổn định nhiệt độ nước, chờ nước ổn định sau khi thay | Thay nước theo lịch, có thời gian chờ |
| Nhiễu hạt hoặc sọc đều trên ảnh | Nhiễu điện: tiếp đất kém, cáp đầu dò hỏng, nguồn gần máy gây nhiễu | Xem A-scan nền khi không có mẫu → kiểm tra dây tiếp đất → thay cáp thử | Sửa tiếp đất, thay cáp; dùng bộ lọc thông thấp phù hợp tần số đầu dò | Kiểm tra tiếp đất, cáp trong PM |
| Vùng tốt cũng sáng như vùng lỗi | Gain hoặc điện áp quá cao, tín hiệu bão hòa | Xem đỉnh A-scan có bị cắt phẳng không | Hạ gain về mức của recipe | Khóa quyền sửa gain trong recipe sản xuất |
| Ảnh mờ, viền lỗi nhòe | Mất nét: chiều cao mẫu khác, water path khác recipe | Dò Z tìm đỉnh tiếng dội lớn nhất | Lấy nét lại, lưu lại water path | Kiểm tra độ dày giá mẫu khi đổi sản phẩm |

### 2.2 Chuyển động và cơ khí

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Mép die răng cưa, hàng lệch nhau | Thước encoder bẩn; rơ cơ khí; tốc độ quét quá cao; trễ trigger | Quét chậm lại thử → soi thước encoder → kiểm tra rơ (mục 3.4) | Lau thước, siết lại, chỉnh bù trễ | Lau encoder, kiểm tra rơ trong PM |
| Không về gốc, báo giới hạn | Công tắc giới hạn hỏng, đứt cáp; vật cản trên hành trình | Xem trạng thái công tắc trên phần mềm → nhìn hành trình → cáp kéo | Thay công tắc, nối lại cáp, dọn vật cản | Kiểm tra cáp kéo, công tắc theo lịch |
| Trục chạy giật, báo lỗi driver | Driver hoặc motor hỏng, cáp motor hỏng | Đọc lỗi trên driver → đo cáp | Thay theo hướng dẫn hãng | Không để cáp bị gập, kéo căng |
| Giá mẫu không nâng/hạ | Robot chưa về vị trí an toàn; công tắc giới hạn không báo | Đưa robot về cuối hành trình → xem công tắc | Sửa công tắc, cảm biến | - |
| Không lưu được thông số quét, tải lại không về đúng vị trí | Máy chưa về gốc nên không biết tọa độ tuyệt đối | Kiểm tra đã home chưa | Về gốc rồi lưu lại | Bật tùy chọn tự về gốc khi mở phần mềm |

### 2.3 PC, phần mềm và nước

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Phần mềm không nhận card số hóa, motion hay I/O | Card lỏng, driver hỏng, cập nhật hệ điều hành | Device Manager → cắm lại card → cài lại driver theo hãng | Phục hồi driver đúng phiên bản | Tắt tự cập nhật trên PC máy |
| Máy chậm, treo khi lưu | Ổ cứng đầy; phần mềm bảo mật quét file ảnh | Dung lượng ổ → tiến trình chạy nền | Dọn ảnh theo chính sách lưu trữ | Lịch sao lưu và dọn ảnh |
| Báo lỗi giao tiếp với pulser/receiver | Cáp giao tiếp, cầu chì, mạch phát xung hỏng | Nguồn và đèn báo của pulser → cáp → cầu chì | Thay theo hướng dẫn hãng | - |
| Nước đục, có rêu, cặn | Lâu chưa thay; lọc tắc | Nhìn nước, kiểm tra lọc | Thay nước, vệ sinh bể, thay lõi lọc | Thay nước, lọc theo lịch |

## 3. Bốn lỗi điển hình, phân tích kỹ

### 3.1 Không có tín hiệu, hoặc tín hiệu yếu

![A-scan: bình thường, mất tín hiệu, bão hòa](t2-a-scan.svg)

Gần như mọi buổi xử lý CSAM đều bắt đầu ở A-scan. Tài liệu đào tạo của hãng tham chiếu xếp **bọt khí dưới đầu dò** vào nhóm lỗi do thao tác, cùng với đặt gate sai; hư hỏng thật nằm ở cáp, đầu dò, mạch phát xung hay nhiễu từ tiếp đất. Thứ tự kiểm tra:

1. Nhìn mặt thấu kính dưới nước, đuổi bọt. Vẫn không có tiếng dội thì mở rộng dải hiển thị A-scan để chắc tiếng dội không nằm ngoài khung.
2. Kiểm tra đầu dò đang lắp đúng loại trong recipe, cáp cắm chặt, pulser đang phát.
3. Dò trục Z lên xuống chậm: tiếng dội phải lớn dần rồi nhỏ dần quanh điểm hội tụ. Không thấy đổi gì thì nghi cáp hoặc đầu dò.
4. Thay cáp dự phòng nếu có. Vẫn không có tín hiệu thì kiểm tra mạch phát xung và cầu chì của pulser/receiver theo hướng dẫn hãng.
5. Tín hiệu có nhưng yếu dần qua nhiều tuần: so với biên độ mẫu chuẩn, vệ sinh thấu kính, thay nước rồi đo lại. Đừng bù bằng cách tăng gain mãi, vì nhiễu cũng tăng theo.

Một tài liệu sáng chế về kiểm tra siêu âm ngâm nước mô tả hai dạng bọt khí: bọt **bám trên mặt đầu dò** làm tín hiệu tụt kéo dài, còn bọt **trôi trong cột nước** làm tín hiệu chập chờn từng đoạn, thường do khí lẫn trong nguồn cấp nước. Cách phân biệt này dùng tốt ở hiện trường.

!!! warning "Sai lầm hay gặp"
    Tăng gain để "có tín hiệu" khi thực ra đầu dò đang có bọt. Ảnh ra sáng hơn nhưng không còn đúng, và lần sau quét với gain chuẩn thì mọi thứ lại tối.

### 3.2 Đốm sáng ngẫu nhiên: bọt khí hay rỗ thật?

![So ảnh hai gate để tách bọt khí khỏi rỗ](t3-bot-hay-ro.svg)

Bọt khí và rỗ đều phản xạ mạnh nên trông giống nhau trên ảnh C-scan. Cách tách:

1. **So ảnh gate mặt trên với gate underfill.** Bọt nằm trên mặt mẫu thì xuất hiện ở cả gate mặt trên. Rỗ trong underfill chỉ xuất hiện ở gate underfill.
2. **Quét lại.** Bọt khí đổi vị trí hoặc biến mất sau khi đuổi bọt. Rỗ thì đứng yên đúng chỗ. Nhiều phần mềm cho phép chọn riêng vùng nghi ngờ để quét lại thay vì quét cả strip.
3. **Xem A-scan tại điểm đó.** Tiếng dội nằm ở độ sâu của lớp underfill và có đảo pha thì mới là khe khí thật trong mẫu.

Phòng ngừa: nước khử khí, nhúng mẫu xuống nước nghiêng một góc để không giữ bọt bên dưới, chờ vài giây rồi mới quét. Bể có bọt nhiều liên tục thì xem lại nguồn cấp nước và bộ khử khí.

### 3.3 Vùng ảnh đen, hoặc kết quả trôi trong ca

![Interface gate và ảnh hưởng của nhiệt độ nước](t4-gate-nhiet-do.svg)

**Vùng ảnh đen.** Data gate thường được đặt bám theo tiếng dội mặt mẫu thông qua interface gate: mặt mẫu cao lên hay thấp xuống thì data gate dời theo. Tài liệu đào tạo của hãng tham chiếu lưu ý hai điều:

- Interface gate nhạy với tình trạng bề mặt. Khi không bắt được tiếng dội mặt, điểm đó bị coi là **không phát hiện**, và hiện lên ảnh như cường độ bằng không, tức là một vùng đen.
- Interface gate quá ngắn thì khi quét qua vùng cong, tiếng dội mặt chạy ra ngoài gate và ảnh đen. Gate quá dài thì máy tính toán nhiều hơn và quét chậm lại.

Cách xử lý: mở A-scan tại vùng đen. Tiếng dội mặt nằm ngoài interface gate thì kéo dài gate, rồi kiểm tra lại trên strip cong nhất của sản phẩm. Mặt mẫu có bọt, có màng nước hay vết bẩn cũng làm interface gate bắt sai.

**Trôi trong ca.** Vận tốc âm trong nước đổi theo nhiệt độ: theo bảng tra công khai, khoảng 1.481 m/s ở 20°C và khoảng 1.507 m/s ở 30°C. Nước ấm lên vài độ trong ca làm thời gian truyền âm đổi theo, nên vị trí lấy nét và vị trí tiếng dội trên A-scan dời dần. Biểu hiện là ảnh buổi sáng nét, buổi chiều mờ dần mà không ai đổi gì.

- Ghi nhiệt độ nước khi xác nhận recipe và kiểm tra lại khi có hiện tượng trôi.
- Sau khi thay nước, chờ nước ổn định nhiệt độ rồi mới chạy sản phẩm.
- Bài [CSAM](/back-end/csam/) mục 6 có bảng bảo dưỡng hệ thống nước.

### 3.4 Ảnh răng cưa, hàng lệch nhau

![Răng cưa do quét hai chiều không khớp](t5-rang-cua.svg)

Máy thường quét hai chiều: đi một hàng, về một hàng. Mỗi hàng được ghi theo vị trí đọc từ encoder. Khi vị trí chiều đi và chiều về không khớp, mép die và mép bump hiện thành răng cưa.

1. Quét lại ở tốc độ chậm hơn. Răng cưa giảm rõ thì nghi trễ trigger hoặc rung ở tốc độ cao; chỉnh bù trễ theo hướng dẫn hãng.
2. Soi thước encoder của trục quét: dầu, bụi, nước bắn lên đều làm đọc vị trí sai. Tài liệu bảo dưỡng của hãng tham chiếu nêu **bẩn thước encoder** là một nguyên nhân mất theo dõi vị trí trục X.
3. Lắc tay nhẹ đầu dò và cụm trục Z khi đã tắt motor để kiểm tra rơ.
4. Răng cưa xuất hiện sau khi thay motor, driver hay cáp: kiểm tra lại thông số driver và dây tín hiệu encoder.

## 4. Các nhóm alarm theo cụm máy

Mã alarm và tên màn hình khác nhau giữa các hãng. Dưới đây là cách nhóm theo chức năng để biết bắt đầu từ đâu.

| Nhóm | Thường báo khi | Hướng xử lý |
|---|---|---|
| An toàn | Dừng khẩn, cửa mở khi đang quét | Tìm nguyên nhân, đóng cửa, reset theo thứ tự hãng quy định |
| Chuyển động | Chạm giới hạn hành trình, chưa về gốc, lỗi driver | Đưa trục ra khỏi giới hạn bằng chế độ tay, về gốc lại; đọc lỗi trên driver |
| Trục Z | Chạm giới hạn an toàn khi hạ đầu dò | Nâng đầu dò, kiểm tra chiều cao mẫu và giá; không tắt giới hạn để hạ tiếp |
| Tín hiệu | Lỗi giao tiếp pulser/receiver, không có tín hiệu | Mục 3.1; kiểm tra nguồn, cáp, cầu chì |
| PC và card | Không nhận card số hóa, motion, I/O | Bảng 2.3 |
| Nước | Mực nước thấp, nhiệt độ ngoài khoảng (nếu máy có cảm biến) | Thêm nước, kiểm tra bộ gia nhiệt hoặc làm mát, tìm chỗ rò |
| Điện | Aptomat chống dòng rò nhảy, nguồn tổ ong hỏng, rơ le | Tìm chỗ ẩm hoặc rò nước trước khi đóng lại aptomat |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Chu kỳ dưới đây là tham khảo; lịch chính thức theo tài liệu của hãng và quy định của nhà máy.

| Việc | Chu kỳ gợi ý | Liên quan lỗi | Dấu hiệu nên làm sớm hơn |
|---|---|---|---|
| Quét mẫu chuẩn, ghi biên độ tiếng dội và ảnh | Mỗi ca hoặc mỗi ngày | Tín hiệu yếu, trôi | Tỉ lệ báo lỗi đổi mà quy trình không đổi |
| Kiểm tra mực nước, nhiệt độ nước | Mỗi ca | Trôi nét, trôi gate | Ảnh mờ dần trong ca |
| Thay nước, vệ sinh bể, kiểm tra lọc | Hằng tuần đến hằng tháng | Đốm giả, tín hiệu yếu | Nước đục, nhiều bọt |
| Kiểm tra mặt thấu kính đầu dò | Mỗi lần thay đầu dò, hằng tuần | Tín hiệu yếu | Mẫu chuẩn yếu đi |
| Lau thước encoder, kiểm tra rơ trục | Hằng tháng | Răng cưa | Ảnh lệch hàng |
| Kiểm tra cáp đầu dò, đầu nối, dây tiếp đất | Hằng tháng | Nhiễu, mất tín hiệu chập chờn | Nhiễu khi chạm vào cáp |
| Kiểm tra dừng khẩn, cảnh báo cửa, công tắc giới hạn | Hằng tháng | An toàn, không về gốc | Sau khi thay công tắc, cửa |
| Dọn ổ cứng, sao lưu recipe và ảnh | Hằng tháng | Treo máy, mất dữ liệu | Ổ cứng gần đầy |
| Xác nhận lại recipe bằng bộ mẫu chuẩn | Sau khi thay đầu dò, sửa lớn, chuyển máy | Độ tin cậy | Kết quả mẫu chuẩn lệch mốc |

## 6. Checklist sau khi xử lý

1. Quét mẫu chuẩn, so ảnh và biên độ A-scan với mốc xác nhận.
2. Quét lại đúng strip đã báo lỗi; vị trí rỗ thật phải lặp lại, đốm giả phải biến mất.
3. Kiểm tra cả hai chiều quét không còn răng cưa ở mép die.
4. Nếu đã chỉnh gate, gain hay lấy nét lại: lưu bản recipe mới, ghi lý do và người duyệt.
5. Theo dõi các lot đầu sau xử lý cùng kỹ sư quy trình của khách.
6. Ghi service report: triệu chứng, ảnh và A-scan trước/sau, nguyên nhân, việc đã làm.

!!! note "Đọc thêm"
    - [CSAM: nguyên lý, gate, recipe và đọc ảnh](/back-end/csam/)
    - [Epoxy Cure Oven: sấy underfill](/back-end/epoxy-cure-oven/)
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)

## Tài liệu tham khảo

- IPC/JEDEC, [J-STD-035: Acoustic Microscopy for Nonhermetic Encapsulated Electronic Components](https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/Test%20Methods/jstd035.pdf)
- Sandia National Laboratories, [Transducer and System Dependency of Scanning Acoustic Microscope Images for Plastic Encapsulated Microelectronics](https://www.osti.gov/servlets/purl/1115026)
- Engineering ToolBox, [Water - Speed of Sound vs. Temperature](https://www.engineeringtoolbox.com/sound-speed-water-d_598.html)
- NIST (Greenspan, Tschiegg), [Speed of Sound in Water by a Direct Method](https://nvlpubs.nist.gov/nistpubs/jres/59/jresv59n4p249_A1b.pdf)
- US Patent 10466208, [US 10466208 B2](https://patents.google.com/patent/US10466208B2/en) (bọt khí trên mặt đầu dò và trong cột nước)
- Wikipedia, [Scanning acoustic microscope](https://en.wikipedia.org/wiki/Scanning_acoustic_microscope)
