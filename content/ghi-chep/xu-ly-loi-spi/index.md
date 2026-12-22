---
title: "Xử lý lỗi máy SPI: sổ tay mang theo khi đi site"
date: 2026-12-20
tags: [SPI, troubleshooting, hiệu chuẩn, false call, conveyor, FSE]
summary: Sổ tay xử lý sự cố cho chính máy SPI và phép đo của nó - cách tách "máy đo sai" khỏi "kem in sai", bảng tra nhanh theo cụm máy, phân tích 4 lỗi điển hình (số đo trôi, đo lại không lặp, fiducial, băng tải), các nhóm alarm, PM và hiệu chuẩn liên quan, checklist sau khi xử lý.
draft: false
---
Bài này dành cho lúc chính **máy SPI** có vấn đề: số đo trôi, đo lại mỗi lần một khác, không nhận fiducial, board kẹt trên băng tải, phần mềm chậm. Khi SPI đo đúng và kem in thật sự xấu, nguyên nhân nằm ở máy in, xem bài [Xử lý lỗi máy in kem](/ghi-chep/xu-ly-loi-printer/). Phần kiến thức nền về cấu tạo, nguyên lý đo 3D và recipe nằm ở bài [SPI](/back-end/spi/). Khung tư duy chung xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/) và [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).

Máy tham chiếu là một dòng SPI 3D chiếu vân của một hãng châu Á (giấu tên): một đầu đo gồm camera và nhiều máy chiếu, chạy trên gantry X/Y, băng tải có kẹp và tự chỉnh độ rộng ray, PC xử lý ảnh và lưu kết quả vào cơ sở dữ liệu.

![Những điểm hay phát sinh lỗi trên máy SPI](t0-diem-hay-loi.svg)

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- Mọi việc bên trong vùng gantry (lau thước encoder, bôi trơn, chỉnh cảm biến) phải dừng máy và làm LOTO theo quy định nhà máy. Cửa có interlock, nhưng đừng dựa vào interlock thay cho LOTO.
- Nhiều SPI dùng động cơ tuyến tính có nam châm mạnh trên trục. Người đeo máy tạo nhịp tim cần tránh, và dụng cụ thép có thể bị hút vào ray.
- Chế độ bảo trì cho phép một số motor (ví dụ motor kẹp) vẫn chạy khi cửa mở để căn chỉnh. Khi bật chế độ này, để tay ngoài vùng kẹp.
- Vỏ máy sơn tĩnh điện: đọc tài liệu hãng trước khi lau bằng dung môi. Có hãng cấm dùng cồn, IPA hay dung môi tẩy lên bề mặt sơn.

### 1.2 Thu thập thông tin

| Hỏi / lấy | Vì sao |
|---|---|
| Ảnh màn hình alarm, màu đèn tháp lúc lỗi | Đỏ thường là đang chờ review lỗi; đỏ + vàng + xanh cùng sáng thường là lỗi máy hoặc dừng khẩn |
| Lỗi từ lúc nào, liên tục hay thỉnh thoảng | Trôi dần hay đột ngột là hai hướng tìm khác nhau |
| Chương trình nào, board nào, pad nào | Lỗi chỉ ở một chương trình thường là recipe; ở mọi chương trình thường là máy |
| Gần đây ai đổi gì: stencil, Gerber, recipe, hiệu chuẩn, PM, chuyển máy | Phần lớn sự cố bắt đầu ngay sau một thay đổi |
| Biểu đồ SPC của vài pad cố định | Cho thấy trôi dần hay nhảy bậc |
| Kết quả chạy board chuẩn gần nhất | Mốc để biết máy đo còn đúng không |

### 1.3 Câu hỏi đầu tiên: máy đo sai hay kem in sai?

![Tách lỗi phép đo khỏi lỗi in](t1-may-hay-kem.svg)

Trước khi chỉnh máy in hay sửa recipe, hãy đo lại **đúng board đó** vài lần liên tiếp, không lấy ra, không đổi recipe. Nhiều SPI có chế độ chạy lặp một board để làm việc này.

- Kết quả nhảy giữa các lần đo: nghi **phép đo** (mục 3.2).
- Kết quả lặp lại: soi trực tiếp đúng pad máy báo bằng mắt hoặc kính lúp. Kem xấu thật thì sang bài máy in. Kem trông tốt thì là **false call**, xem bảng nguyên nhân false call ở mục 7 bài [SPI](/back-end/spi/).
- Cả board lệch đều về một phía hoặc mọi pad cùng thấp/cao: nghi hiệu chuẩn hoặc fiducial (mục 3.1, 3.3).

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    - **Máy:** mọi chương trình đều bị, board chuẩn cũng lệch, kết quả đo lại không lặp.
    - **Vật liệu:** chỉ một lô board (màu mask, độ bóng pad, độ cong) hoặc một lô kem.
    - **Recipe:** chỉ một chương trình, thường sau khi nhập Gerber mới hoặc sửa giới hạn.
    - **Thao tác:** sau ca giao ca, sau khi ai đó bấm học lại fiducial hoặc đổi thông số "cho chạy".

## 2. Bảng tra nhanh

### 2.1 Đo lường và kết quả

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Height, Volume cả board trôi dần qua nhiều ngày | Kính camera hoặc máy chiếu bẩn; đèn yếu dần; hiệu chuẩn 3D trôi | Chạy board chuẩn, so với lần trước → soi kính → kiểm tra ánh sáng và 3D bằng jig | Lau kính, hiệu chuẩn lại theo thứ tự của hãng | Ghi kết quả board chuẩn thành xu hướng, không chỉ đạt/không đạt |
| Cùng một pad, đo lại kết quả nhảy | Board không được kẹp chắc; rung từ máy bên cạnh; thước encoder bẩn; lấy nét sai | Đo lặp nhiều lần → xem kẹp → đứng nghe, sờ rung → soi thước encoder | Siết lại kẹp, cách rung, lau thước | Đưa kiểm tra kẹp và lau encoder vào PM |
| Mọi pad lệch Shift X hoặc Y cùng một hướng | Fiducial học sai; hiệu chuẩn camera (pixel, góc xoay) sai; Gerber bị dời | Xem ảnh fiducial → đo lệch trên board chuẩn → so tọa độ Gerber | Học lại fiducial; hiệu chuẩn lại camera; nhập lại Gerber | Khóa quyền sửa fiducial và hiệu chuẩn |
| Lỗi dồn về một vùng hoặc một góc board | Board cong; đỡ board kém; vùng zero đặt sai | Xem bản đồ lỗi → bật bù cong vênh đo lại → kiểm tra chốt đỡ | Chỉnh vùng zero, đỡ board, bù cong vênh | Có quy định chốt đỡ cho từng chương trình |
| Một nhóm pad báo bridge hoặc over height | Ngưỡng chưa tách theo nhóm; chữ in hay mép mask nằm trong vùng xét | Xem ảnh 3D của pad → đối chiếu Gerber | Tách nhóm pad, chỉnh vùng xét | Xem lại giới hạn sau mỗi lần đổi stencil |
| Máy dừng vì cùng một pad fail liên tục | Lỗ stencil tắc, hoặc false call lặp lại đúng chỗ | Soi pad và lỗ stencil tương ứng | Xử lý đúng nguyên nhân; không tắt chức năng giới hạn | Chức năng này là để bảo vệ, giữ nguyên |

### 2.2 Vision và nhận dạng

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Không tìm thấy fiducial, điểm khớp thấp | Fiducial bẩn, oxy hóa, dính kem; vùng tìm quá rộng ôm cả pad giống fiducial; ánh sáng không hợp | Xem ảnh camera tại fiducial → so điểm khớp với board tốt | Làm sạch hoặc đổi board; thu hẹp vùng tìm; học lại; dùng fiducial thay thế | Học fiducial trên vài board khác lô |
| Đọc mã vạch board không được | Mã in mờ; vùng tìm lệch; ánh sáng hoặc lấy nét không hợp | Thử nhiều board → xem ảnh vùng mã | Chỉnh vùng tìm, ánh sáng; dùng đầu đọc ngoài nếu có | Báo nhà cung cấp board khi mã in kém |
| Nhận sai bad mark (board đánh dấu bỏ) | Ngưỡng chưa tách được dấu có và không có | Thử với board có dấu và board không dấu | Học lại ngưỡng trên cả hai loại | Kiểm tra lại khi đổi nhà cung cấp board |

### 2.3 Băng tải và cơ khí

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Board không vào hoặc dừng giữa đường | Thiếu tín hiệu SMEMA; cảm biến bẩn; độ rộng ray sai | Đèn SMEMA → đèn cảm biến → đo độ rộng ray hai đầu | Xem mục 3.4 | Lau cảm biến định kỳ |
| Báo có board khi không có board, ray không chịu chỉnh | Vật lạ trên băng tải; cảm biến bị kích nhầm | Nhìn kỹ băng tải → xem đèn cảm biến khi không có board | Lấy vật lạ ra; chỉnh độ nhạy cảm biến | Kiểm tra độ nhạy cảm biến trong PM |
| Không về gốc, báo lỗi vị trí trục | Thước encoder bẩn hoặc xước; vật cản; thiếu bôi trơn; cáp | Soi thước và đầu đọc → đẩy tay trục khi đã LOTO → xem cáp kéo | Lau thước đúng cách; bôi trơn; thay cáp | Lau thước và bôi trơn theo lịch |
| Kẹp board không đều, board bị vênh khi kẹp | Cơ cấu kẹp mòn, kẹt; ray không song song | Chạy kẹp ở chế độ bảo trì, quan sát | Vệ sinh, chỉnh lại kẹp, căn song song ray | Kiểm tra kẹp trong PM |
| Băng tải trượt, board đi giật | Đai chùng, mòn; dính kem trên đai | Xem đai, độ căng | Vệ sinh, căng hoặc thay đai | Kiểm tra độ căng đai định kỳ |

### 2.4 Phần mềm, dữ liệu, giao tiếp

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Phần mềm chậm dần, treo khi lưu kết quả | Ổ đĩa đầy vì lưu cả ảnh board tốt; cơ sở dữ liệu quá lớn | Dung lượng ổ đĩa → cấu hình lưu ảnh → số ngày giữ dữ liệu | Giảm lưu ảnh tốt, đặt số ngày giữ dữ liệu theo quy định nhà máy | Theo dõi dung lượng ổ đĩa hằng tuần |
| Kết quả không lên MES / hệ thống nhà máy | Đường dẫn xuất file sai; mất mạng; định dạng đổi | Xem file có được tạo không → ping máy chủ → so định dạng | Sửa đường dẫn, mạng; báo IT nhà máy | Ghi lại cấu hình xuất dữ liệu sau khi buyoff |
| Máy in không lau stencil khi SPI yêu cầu, hoặc lau quá nhiều | Điều kiện kích hoạt lau cài chưa hợp; mất kết nối giữa hai máy | Xem điều kiện kích hoạt → xem log giao tiếp | Chỉnh điều kiện; kiểm tra kết nối | Ghi rõ cấu hình closed loop vào hồ sơ máy |

## 3. Bốn lỗi điển hình, phân tích kỹ

### 3.1 Số đo trôi dần

![Kết quả board chuẩn trôi dần trước khi lau kính và hiệu chuẩn lại](t2-troi-so-do.svg)

Đây là lỗi khó thấy nhất vì máy vẫn "chạy bình thường". Height và Volume của cả board dịch dần qua nhiều ngày, giới hạn vẫn chưa vượt, nhưng tỉ lệ báo thiếu hoặc thừa tăng dần.

Các bước:

1. Chạy **board chuẩn** (board mẫu có kết quả lưu sẵn, hoặc tấm hiệu chuẩn có các bậc chiều cao biết trước). So vài pad cố định với lần chạy trước.
2. Soi kính bảo vệ của camera và từng máy chiếu. Một lớp bụi mỏng hay hơi dầu làm ảnh tối và vân mờ đi, máy đo sai mà không báo lỗi.
3. Kiểm tra ánh sáng bằng tấm chuẩn (thường là tấm xám) theo quy trình của hãng: độ sáng có về đúng mục tiêu không.
4. Kiểm tra 3D bằng jig có các bậc chiều cao biết trước.
5. Chỉ hiệu chuẩn lại khi bước 3–4 không đạt. Làm **đúng thứ tự** hãng quy định. Thường là hiệu chuẩn điểm ảnh (kích thước pixel) trước, rồi ánh sáng, rồi 3D, vì bước sau dựa vào bước trước.
6. Chạy lại board chuẩn để xác nhận, lưu kết quả làm mốc mới.

!!! warning "Sai lầm hay gặp"
    - Nới giới hạn cho hết báo lỗi. Máy vẫn đo sai, chỉ là không còn ai thấy.
    - Hiệu chuẩn lại khi kính còn bẩn. Kết quả hiệu chuẩn "đẹp" nhưng lần lau kính sau lại lệch.
    - Chỉ ghi board chuẩn đạt/không đạt. Phải ghi con số để thấy xu hướng.

### 3.2 Đo lại không lặp

![Độ lặp tốt và kém trên cùng một pad](t3-lap-lai.svg)

Cùng một khối kem, đo mười lần liên tiếp cho kết quả lúc đạt lúc NG. Khi đó mọi quyết định dựa vào SPI đều không đáng tin, kể cả việc chỉnh máy in.

Các bước, từ nhanh tới lâu:

1. **Kẹp board:** board có nằm phẳng và chắc không. Nhấc nhẹ góc board khi kẹp đã đóng; nếu board còn nhích là kẹp lỏng.
2. **Rung:** máy bên cạnh (máy gắn chip, máy in) có làm sàn rung khi chạy không. Thử đo lúc máy bên cạnh dừng.
3. **Thước encoder và đầu đọc:** sau LOTO, soi dọc thước của từng trục. Dầu, bụi hay vết xước trên thước làm sai tín hiệu vị trí. Lau bằng khăn sạch, khô, không xơ, không đè mạnh, theo đúng hướng dẫn của hãng.
4. **Lấy nét, khoảng cách làm việc:** board quá dày hoặc quá cong so với vùng lấy nét của camera.
5. Nếu bốn bước trên ổn, chạy **GR&R** theo quy trình nhà máy (đo nhiều lần, có thể xoay board) để có con số, và báo hãng nếu vượt mức chấp nhận.

!!! warning "Sai lầm hay gặp"
    - Lau thước encoder bằng giẻ bẩn hoặc dung môi không được hãng cho phép, làm hỏng lớp vạch.
    - Thổi khí nén vào trong máy để làm sạch. Bụi bị đẩy vào trục motor và cụm quang.
    - Kết luận "máy tốt" sau một lần đo lặp với pad to. Pad nhỏ mới là chỗ độ lặp kém lộ ra.

### 3.3 Không tìm thấy fiducial, hoặc cả board lệch một hướng

![Vùng tìm fiducial đúng và sai](t4-fiducial.svg)

Fiducial là mốc để máy khớp tọa độ board với Gerber. Fiducial sai thì mọi pad đều đo sai vị trí.

Các bước:

1. Xem ảnh camera tại fiducial trên board lỗi và board tốt. Fiducial bẩn, oxy hóa, dính kem, hay mạ không đều là lỗi vật liệu.
2. Xem **vùng tìm**: vùng tìm quá rộng có thể ôm cả một pad tròn giống fiducial, máy khớp nhầm vào pad đó. Thu hẹp vùng tìm vừa đủ chứa fiducial và độ lệch cho phép.
3. Xem **mẫu**: mẫu nên lớn hơn fiducial một chút. Nếu tâm fiducial hay bị bẩn, một số phần mềm cho phép loại vùng tâm ra khỏi phép so.
4. Học lại trên vài board của các lô khác nhau, thử điểm khớp trước khi lưu.
5. Nếu fiducial ổn mà mọi pad vẫn lệch đều một hướng, kiểm tra hiệu chuẩn camera và tọa độ Gerber.

!!! warning "Sai lầm hay gặp"
    - Hạ ngưỡng điểm khớp cho "qua". Máy có thể khớp vào sai chỗ mà không báo.
    - Học lại fiducial trên một board bị lỗi rồi dùng cho cả lô.

### 3.4 Băng tải không nhận board, hoặc báo board ảo

![Ba cảm biến trên băng tải SPI](t5-cam-bien.svg)

Băng tải SPI thường có ba cảm biến: board vào, board đúng vị trí đo, board ra. Phối hợp với máy trước và máy sau qua SMEMA.

Các bước:

1. Xem đèn SMEMA trên màn hình: máy trước có báo "có board" chưa, máy này có báo "sẵn sàng nhận" chưa.
2. Đặt board mẫu lần lượt lên từng cảm biến. Đèn trên cảm biến và đèn input trong phần mềm phải cùng lên. Đèn cảm biến lên mà input không lên là lỗi dây hoặc đầu nối, xem bài [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).
3. Bỏ board ra, cho đầu đo chạy ngang qua các cảm biến (khi cửa an toàn cho phép). Nếu cảm biến bị kích, độ nhạy đang quá cao hoặc cảm biến bắt phản xạ: máy sẽ "thấy" board không có thật và từ chối chỉnh độ rộng ray.
4. Đo độ rộng ray ở hai đầu: hai đầu chênh nhau là ray không song song, board kẹt giữa đường.

Khi cả line đứng mà không rõ máy nào, xem bài [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/).

!!! warning "Sai lầm hay gặp"
    - Chuyển máy sang chế độ cho board đi thẳng không kiểm tra để "chạy tạm" mà không báo. Board đi qua mà không ai đo kem.
    - Lau cảm biến xong không kiểm tra lại độ nhạy.

## 4. Các nhóm alarm theo cụm máy

Mã alarm và tên màn hình khác nhau giữa các hãng. Dưới đây là cách nhóm theo chức năng để biết bắt đầu từ đâu.

| Nhóm | Thường báo khi | Hướng xử lý |
|---|---|---|
| An toàn | Dừng khẩn, cửa mở, interlock | Tìm nguyên nhân bấm dừng hoặc mở cửa; nhả nút, chờ vài giây, rồi reset theo thứ tự hãng quy định (thường là reset mạch an toàn trước, lỗi PLC sau) |
| Băng tải | Hết thời gian chờ board vào/ra, board kẹt, ray không chỉnh được | Mục 3.4; nhìn băng tải trước khi reset |
| Gantry | Không về gốc, vượt giới hạn, lỗi vị trí, lỗi driver | Đọc lỗi trên driver; kiểm tra vật cản, thước encoder, cáp kéo |
| Đầu đo | Không chụp được ảnh, máy chiếu hay đèn không sáng | Kiểm tra đèn báo trên bo nguồn, bo điều khiển, máy chiếu và đèn camera; kiểm tra cáp |
| Vision | Fiducial, mã vạch, bad mark | Mục 3.3 và bảng 2.2 |
| Quy trình | Cùng một pad fail liên tục, lỗi nghiêm trọng cần kỹ sư xác nhận | Xử lý đúng nguyên nhân; không đổi cấp quyền để vượt qua |
| Phần mềm, dữ liệu | Cơ sở dữ liệu, ổ đĩa, kết nối MES | Bảng 2.4 |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Chu kỳ dưới đây là tham khảo; lịch chính thức theo tài liệu của hãng và quy định của nhà máy.

| Việc | Chu kỳ gợi ý | Liên quan lỗi | Dấu hiệu nên làm sớm hơn |
|---|---|---|---|
| Chạy board chuẩn, ghi số | Mỗi ca hoặc mỗi ngày | Trôi số đo | Tỉ lệ báo lỗi tăng mà máy in không đổi gì |
| Kiểm tra dừng khẩn, interlock cửa | Hằng tuần | An toàn | Sau khi thay cửa hay công tắc |
| Lau cảm biến băng tải, kiểm tra độ nhạy | Hằng tuần đến hằng tháng | Băng tải | Board ảo, board không vào |
| Lau thước encoder (không đè mạnh, không làm xước) | Hằng tuần đến hằng tháng | Độ lặp, lỗi vị trí | Lỗi về gốc, kết quả nhảy |
| Kiểm tra kẹp board, đai và độ căng đai | Hằng tháng | Độ lặp, băng tải | Board vênh khi kẹp, đi giật |
| Lau kính camera và máy chiếu | Hằng tháng | Trôi số đo | Ảnh tối, vân mờ |
| Bôi trơn ray dẫn hướng, vít me bằng đúng loại mỡ hãng chỉ định | Hằng tháng | Lỗi vị trí, tiếng kêu | Tiếng rít khi chạy |
| Kiểm tra ánh sáng và 3D bằng tấm chuẩn | Hằng tháng | Trôi số đo | Board chuẩn lệch |
| Kiểm tra đầu nối, dây tiếp đất, cáp kéo | Hằng quý | Lỗi chập chờn | Lỗi giao tiếp lúc có lúc không |
| GR&R | Sau hiệu chuẩn lớn, sau chuyển máy, hoặc theo quy định | Độ tin cậy | Khi cần dùng SPI để ra quyết định quan trọng |

## 6. Checklist sau khi xử lý

1. Chạy board chuẩn, ghi lại số. Phải nằm trong vùng chấp nhận và gần mốc cũ.
2. Chạy lặp một board thật vài lần, kết quả phải lặp lại.
3. Chạy vài board sản xuất, so tỉ lệ báo lỗi và false call với trước sự cố.
4. Kiểm tra dữ liệu đã lên hệ thống nhà máy, closed loop với máy in hoạt động đúng.
5. Nếu đã hiệu chuẩn lại hay đổi recipe: lưu bản sao, ghi lý do và người duyệt.
6. Theo dõi lot đầu sau xử lý cùng kỹ sư quy trình của khách.
7. Ghi service report: triệu chứng, nguyên nhân, việc đã làm, số liệu trước và sau.

!!! note "Đọc thêm"
    - [SPI: kiến thức nền, recipe và false call](/back-end/spi/)
    - [Xử lý lỗi máy in kem](/ghi-chep/xu-ly-loi-printer/)
    - [Xử lý lỗi AOI](/ghi-chep/xu-ly-loi-aoi/)

## Tài liệu tham khảo

- Pcbsync, [AOI Programming and Setup: A Practical Guide to Cutting False Calls](https://pcbsync.com/?p=33486)
- IPC, [Improving AXI Process Performance (false failures, escapes)](https://www.electronics.org/system/files/technical_resource/E20%2600013.pdf)
- Siemens, [AOI False Call Reduction](https://www.siemens.com/en-gb/products/opcenter/manufacturing-intelligence/aoi-fcr/)
- Wikipedia, [Linear encoder](https://en.wikipedia.org/wiki/Linear_encoder)
- European Patent Office, [Optical encoder with contamination and defect detection](https://data.epo.org/publication-server/rest/v1.2/patents/EP2385354NWA2/document.pdf)
- Celera Motion, [Encoder Optics Cleaning](https://www.celeramotion.com/microe/support/technical-papers/cleaning-encoder-optics/)
