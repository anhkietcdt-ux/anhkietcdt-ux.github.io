---
title: "Xử lý lỗi máy in kem (printer): sổ tay mang theo khi đi site"
date: 2026-12-17
tags: [printer, troubleshooting, stencil, kem hàn, SPI, PM]
summary: Sổ tay xử lý sự cố cho máy in kem hàn - việc cần làm trước khi đụng vào máy, bảng tra nhanh triệu chứng → nguyên nhân → cách xử lý, phân tích 4 lỗi điển hình, các nhóm alarm theo cụm máy, PM liên quan và checklist sau khi xử lý.
draft: false
---
Bài này là phần "đi hiện trường" của bài [Printer – in kem hàn](/back-end/printer/). Bài kia giải thích máy làm gì và recipe ra sao; bài này trả lời câu hỏi khi đứng trước máy: **lỗi này do đâu, kiểm cái gì trước, sửa thế nào và làm sao để nó không quay lại**. Phần phương pháp chung (an toàn, Is/Is-Not, thử từng biến, xác nhận bằng dữ liệu) nằm ở bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

Nội dung ghép từ hai nguồn: manual của một dòng printer châu Âu (giấu tên, đã viết lại bằng lời của mình) và các tài liệu xử lý lỗi in công khai ở cuối bài. Các con số chỉ để định hướng; giá trị thật luôn lấy theo spec máy và datasheet kem đang dùng.

![Các cụm hay phát sinh lỗi trên printer](t0-diem-hay-loi.svg)

| # | Cụm | Lỗi hay gặp |
|---|---|---|
| 1 | Đầu gạt, lưỡi gạt | Lưỡi mẻ, mòn, cong; áp lực hai chiều lệch nhau; dẫn hướng khô dầu |
| 2 | Kẹp stencil | Stencil kẹp lệch, chùng, khung cong |
| 3 | Camera | Không nhận fiducial, lệch calib, đèn LED yếu |
| 4 | Bộ lau stencil | Hết hoặc kẹt giấy, không ra dung môi, chân không yếu |
| 5 | Pin đỡ, bàn nâng | Thiếu pin, board võng, bàn không song song |
| 6 | Băng tải | Kẹt board, sensor bẩn, sai bề rộng ray |
| 7 | Khí nén | Áp thấp, nước trong khí, xi lanh không tác động |
| 8 | Tủ điện | Driver servo/stepper báo lỗi, quạt hỏng, dây I/O lỏng |

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- **Lưỡi gạt thép rất bén.** Đeo găng tay khi tháo lắp lưỡi. Tháo lưỡi trước ra trước, lắp lưỡi sau vào trước để tay không phải đi ngang qua cạnh lưỡi.
- **Trục di chuyển khi setup.** Nhiều thao tác như chỉnh độ sâu lưỡi gạt hay đổi lưỡi sẽ làm đầu gạt và bàn nâng chạy. Không thò tay vào khi máy đang chạy, kể cả ở chế độ tay.
- **Kiểm nút E-stop và khóa cửa (interlock) trước khi làm.** Đây cũng là lý do số một khiến máy "có điện mà không chạy".
- **Tủ điện:** mở tủ thì phải cắt nguồn và khóa LOTO theo quy định của site. Chỉ kỹ thuật viên đã được đào tạo mới đo kiểm I/O.
- **Dung môi lau stencil** dễ cháy và bay hơi. Phải có thông gió, đóng nắp bình, và lau sạch chỗ đổ ra.
- **Kem hàn:** đeo găng, không ăn uống ở khu in, rửa tay sau khi làm.

### 1.2 Thu thập thông tin (5 phút này tiết kiệm cả giờ)

| Hỏi / lấy gì | Vì sao |
|---|---|
| Nội dung alarm trên màn hình (chụp lại) | Biết cụm nào báo lỗi |
| Lỗi từ lúc nào: khi khởi động, đang chạy, hay sau khi đổi model | Thu hẹp nguyên nhân ngay |
| Gần đây đổi gì: lot kem, stencil, lưỡi, recipe, vừa làm PM chưa | Line đang ổn mà đột nhiên lỗi thì thường do thứ vừa đổi |
| Dữ liệu SPI: vị trí lỗi, thể tích, chiều cao, độ lệch, xu hướng theo thời gian | Bản đồ lỗi chỉ ra nguyên nhân (mục 1.3) |
| Ảnh board lỗi và ảnh mặt dưới stencil | Để so sánh trước và sau khi xử lý |
| Nhiệt độ, độ ẩm khu in | Kem rất nhạy với độ ẩm |

### 1.3 Đọc bản đồ lỗi để tách nguyên nhân

![Đọc bản đồ lỗi SPI](t1-doc-ban-do-loi.svg)

- **Lỗi cố định ở một vị trí qua nhiều board:** nghĩ tới stencil (lỗ tắc, lỗ hỏng, area ratio thấp) hoặc thiết kế pad trước, chưa vội chỉnh thông số máy.
- **Lỗi dồn về một vùng:** nghĩ tới cơ khí: pin đỡ, board cong, lưỡi mòn cục bộ, khung stencil cong.
- **Lỗi chỉ xảy ra theo một hướng in** (board in chiều tới đạt, chiều lùi lỗi): so áp lực và tốc độ của hai chiều, so lưỡi trước với lưỡi sau. Máy cho cài riêng áp lực từng chiều, nên hai chiều có thể bị lệch nhau mà không ai để ý.
- **Lỗi tăng dần theo số board từ lần lau gần nhất:** chu kỳ lau quá dài, kem khô, cuộn kem quá nhỏ, hoặc kem đã nằm trên stencil quá lâu.

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    Đổi **vật liệu** (lot kem mới, stencil khác) mà lỗi đi theo vật liệu thì không phải lỗi máy. Lỗi chỉ ở **một model** thì nghi recipe hoặc stencil của model đó. Lỗi chỉ ở **một ca** thì xem thao tác: cách châm kem, lắp pin đỡ, rã đông kem. Lỗi trên **mọi model** sau khi máy vừa sửa hoặc vừa PM thì nghi máy.

## 2. Bảng tra nhanh

Thứ tự kiểm tra trong bảng đi từ việc nhanh, rẻ tới việc lâu, tốn công.

### 2.1 Lỗi chất lượng in (thấy trên SPI)

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Thiếu kem, sót lỗ | Lỗ tắc; area ratio thấp; kem khô hoặc cuộn kem nhỏ; áp lực quá cao làm lưỡi múc kem khỏi lỗ | Soi mặt dưới stencil → cuộn kem trên stencil → tuổi kem trên stencil → tính AR lỗ lỗi → áp lực | Lau ướt + hút chân không; châm kem; thay kem; giảm áp lực tới mức vừa gạt sạch; AR thấp thì báo làm lại stencil | Chu kỳ lau hợp lý; châm kem ít và thường xuyên; kiểm AR khi nhận stencil mới |
| Bắc cầu, lem giữa các pad | Hở khe giữa stencil và board (thiếu pin, board cong, chân không yếu); mặt dưới stencil bẩn; áp lực cao | Mặt dưới stencil → pin đỡ, chân không giữ board → độ phẳng board → áp lực | Lau mặt dưới; thêm hoặc chỉnh pin đỡ; giảm áp lực; rút ngắn chu kỳ lau | Bản vẽ vị trí pin cho từng model; kiểm board cong khi nhận lot |
| Lệch đều theo X/Y | Offset in sai; camera lệch calib; nhận nhầm fiducial | Fiducial trên board và stencil có sạch không → offset trong recipe → board mẫu | Lau fiducial; chỉnh offset; calib camera | Calib camera theo lịch; không sửa offset nếu chưa rõ lý do |
| Lệch xoay (θ) | Stencil kẹp lệch; nhận fiducial sai | Cách lắp stencil → điểm fiducial đang dùng | Lắp lại stencil; dạy lại fiducial | Đánh dấu vị trí lắp stencil |
| Lệch tăng dần ra mép | Board hoặc stencil giãn nở (sai tỉ lệ); stencil chùng | So kích thước board với stencil → độ căng stencil | Báo vấn đề vật liệu; thay stencil | Kiểm độ căng stencil định kỳ |
| Kem thấp hoặc dày ở một vùng | Thiếu pin đỡ; lưỡi mòn cục bộ; khung stencil cong | Pin đỡ ở vùng đó → soi lưỡi bằng thước thẳng → khung | Thêm pin; thay lưỡi | Thay lưỡi theo số lần in hoặc khi thấy mẻ |
| Chỉ lỗi theo một chiều in | Áp lực/tốc độ hai chiều khác nhau; một lưỡi mòn hơn lưỡi kia | So thông số hai chiều → đổi chỗ hoặc thay lưỡi | Cân lại thông số; thay cả cặp lưỡi | Kiểm cả hai lưỡi khi PM |
| Đuôi nhọn (dog-ear), mép kem xù | Tách stencil nhanh; thành lỗ nhám; kem quá dính | Tốc độ và quãng tách → chất lượng thành lỗ | Giảm tốc độ tách; dùng stencil thành lỗ mịn hơn | Chốt tốc độ tách theo datasheet kem |
| Kem lõm giữa ở pad lớn (scooping) | Lưỡi mềm hoặc áp lực cao, lưỡi "múc" kem khỏi lỗ lớn | Loại lưỡi → áp lực | Dùng lưỡi thép; giảm áp lực | Dùng lưỡi đúng loại cho stencil |
| Kem không lăn, dính lên lưỡi | Kem quá đặc hoặc đã bị nóng; lượng kem quá ít | Tuổi và nhiệt độ kem → lượng kem | Thay kem mới; châm đủ kem | Tuân thủ quy trình rã đông, không để kem gần nguồn nhiệt |
| Còn cặn kem trên mặt stencil sau khi gạt | Áp lực quá thấp, lưỡi bị nổi lên | Áp lực → độ sâu và độ song song của lưỡi | Tăng áp lực từng chút tới khi gạt sạch | Nguyên tắc: áp lực *thấp nhất* mà vẫn gạt sạch |

### 2.2 Alarm cơ khí, chuyển động, khí nén

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Máy không có điện | Dây nguồn lỏng; aptomat nhảy; nguồn xưởng mất | Công tắc chính → aptomat trong tủ (đã LOTO) → nguồn xưởng | Cắm lại; đóng aptomat; tìm nguyên nhân nhảy trước khi đóng lại | Kiểm dây nguồn khi di dời máy |
| Có điện nhưng máy không khởi động | Nút E-stop đang nhấn; cửa chưa đóng kín | Các nút E-stop → công tắc cửa | Nhả E-stop, đóng cửa, reset | Hướng dẫn operator reset đúng cách |
| Báo áp khí thấp | Áp khí xưởng thấp; van điều áp sai; cảm biến áp lỗi | Đồng hồ áp ở bộ lọc → van điều áp → cảm biến áp | Khôi phục áp theo spec máy; chỉnh van; thay cảm biến | Xả nước bộ lọc khí theo lịch |
| Không về gốc (reference) được | Áp khí thấp; vướng cơ khí; một trục không chạy | Áp khí → vật cản trong máy → chạy thử từng trục | Gỡ vật cản; xử lý trục lỗi | Không để dụng cụ, giấy trong máy |
| Một trục không chạy (bàn, camera, đầu gạt, băng tải) | Driver báo lỗi; motor hoặc dây motor; vướng cơ khí | Đèn báo lỗi trên driver → đẩy tay trục (đã tắt servo) xem có kẹt không → dây và connector | Reset driver; gỡ kẹt; thay dây hoặc motor | Bôi trơn dẫn hướng theo lịch |
| Xi lanh không tác động | Áp khí; van điện từ; xi lanh mòn | Áp khí → kích van bằng tay → tháo xi lanh kiểm tra | Thay van hoặc xi lanh | Kiểm rò khí khi PM |
| Nhiều sensor cùng báo lỗi | Đứt dây chung, lỏng connector, nguồn I/O | Xem trạng thái I/O trên màn hình → connector → dây | Sửa dây, cắm lại connector | Cố định dây ở các điểm chuyển động |

### 2.3 Vision và hệ lau stencil

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Không nhận fiducial board | Board sai độ cao (pin đỡ, độ dày board khai sai); fiducial bẩn hoặc bị oxy hóa; đèn yếu | Độ dày board trong recipe → chiều cao pin đỡ → fiducial → độ sáng đèn | Sửa recipe; chỉnh pin; lau fiducial; tăng sáng hoặc dạy lại | Khai đúng độ dày board cho từng model |
| Không nhận fiducial stencil | Stencil lắp lệch; fiducial stencil bị kem lấp; đèn yếu | Vị trí stencil → lau fiducial stencil → độ sáng | Lắp lại; lau; dạy lại | Lau fiducial stencil khi đổi stencil |
| Không ra dung môi khi lau | Bình hết; cảm biến mức lỗi; đầu phun tắc | Mức dung môi → cảm biến mức → đầu phun | Châm dung môi; vệ sinh đầu phun | Kiểm mức dung môi đầu ca |
| Thanh hút không nâng lên | Van khí; vướng cơ khí | Áp khí → van → cơ cấu nâng | Sửa van; gỡ vướng | Vệ sinh thanh hút mỗi lần thay giấy |
| Chân không lau yếu | Lọc tắc; ống hút hở hoặc gãy; nguồn hút yếu | Lọc → ống → nguồn hút | Thay lọc; thay ống | Thay lọc và kiểm ống theo lịch |
| Giấy lau không cuộn, báo hết giấy | Cuộn giấy lắp sai; trục kẹt; motor cuộn | Cách lắp giấy → trục → motor | Lắp lại; gỡ kẹt; thay motor | Lắp giấy đúng chiều theo hướng dẫn |

## 3. Bốn lỗi điển hình, phân tích kỹ

![Cây quyết định nhanh khi SPI báo lỗi in](t6-cay-quyet-dinh.svg)

### 3.1 Thiếu kem, sót lỗ

![Ba trường hợp lỗ stencil](t2-thieu-kem.svg)

1. **Soi mặt dưới stencil ở đúng vị trí lỗi.** Lỗ bị kem khô bám thì lau ướt + hút chân không rồi in lại. Hết lỗi tức là nguyên nhân nằm ở chu kỳ lau hoặc kem khô.
2. **Xem cuộn kem.** Cuộn kem phải lăn đều và chạy hết chiều dài vùng in. Kem nhỏ, khô hoặc không lăn thì châm hay thay kem.
3. **Lỗi luôn ở cùng một lỗ:** tính area ratio. AR dưới khoảng 0,66 (theo IPC-7525) thì kem khó nhả. Đây là vấn đề thiết kế stencil, chỉnh máy chỉ đỡ được phần nào.
4. **Pad lớn bị lõm giữa:** lưỡi đang múc kem. Giảm áp lực hoặc dùng lưỡi thép.

!!! warning "Sai lầm hay gặp"
    Tăng áp lực để "ép kem xuống cho đủ". Áp lực cao làm lưỡi múc kem khỏi lỗ lớn và đẩy kem lem xuống dưới stencil. Nguyên tắc chung của các hãng kem: dùng áp lực **thấp nhất** mà vẫn gạt sạch mặt stencil.

### 3.2 Bắc cầu và lem

![Bắc cầu do hở khe giữa stencil và board](t3-bac-cau.svg)

Kem chỉ lem ra ngoài khi có **khe hở** giữa stencil và board (gasket kém) hoặc khi mặt dưới stencil đã bẩn sẵn.

1. Lau mặt dưới stencil rồi in lại một board. Hết lỗi thì vấn đề là chu kỳ lau.
2. Vẫn lỗi thì kiểm **pin đỡ** dưới vùng lỗi và chân không giữ board.
3. Kiểm **độ phẳng của board**: board cong, hoặc board hai mặt có linh kiện mặt dưới cấn vào pin.
4. Cuối cùng mới giảm áp lực.

!!! warning "Sai lầm hay gặp"
    Chỉ tăng tần suất lau để "chữa cháy". Lỗi giảm nhưng nguyên nhân gốc (hở khe) vẫn còn, và tốn giấy, dung môi, thời gian chu kỳ.

### 3.3 Lệch in

![Ba kiểu lệch](t4-kieu-lech.svg)

- **Dịch đều:** lau fiducial, kiểm offset trong recipe. Offset bị ai đó sửa gần đây mà không ghi lại là chuyện rất hay gặp. Vẫn lệch sau khi sửa offset thì calib lại camera.
- **Xoay:** stencil kẹp lệch hoặc máy nhận nhầm fiducial. Tháo ra lắp lại stencil, xem lại fiducial đang dùng.
- **Lệch tăng dần ra mép:** board hoặc stencil sai tỉ lệ (giãn nở). Chỉnh offset không sửa được kiểu lỗi này. Phải báo vấn đề vật liệu (board, stencil).

!!! warning "Sai lầm hay gặp"
    Chỉnh offset để bù cho lệch kiểu "tăng ra mép". Giữa board đúng thì mép sai, và ngược lại.

### 3.4 Kem không đều theo vùng hoặc theo hướng in

![Thiếu pin đỡ làm board võng](t5-pin-do.svg)

1. Kiểm **pin đỡ** đúng bản vẽ của model, nhất là sau khi đổi model.
2. Soi **lưỡi gạt** bằng thước thẳng dưới đèn: mẻ, cong, mòn không đều.
3. Lỗi chỉ ở một chiều in: so áp lực, tốc độ hai chiều trong recipe; đổi chỗ hai lưỡi xem lỗi có đổi chiều theo không.
4. Kiểm khung stencil có cong và stencil có chùng không.

!!! warning "Sai lầm hay gặp"
    Thay một lưỡi, để nguyên lưỡi còn lại. Hai chiều in sẽ khác nhau. Nên thay **cả cặp**.

## 4. Các nhóm alarm theo cụm máy

Tên và mã alarm khác nhau theo từng hãng. Dưới đây gom theo chức năng để biết nhìn vào đâu trước.

| Cụm | Alarm thường có dạng | Hướng xử lý đầu tiên | Khi nào gọi hỗ trợ hãng |
|---|---|---|---|
| Nguồn và an toàn | Mất nguồn, E-stop, cửa mở | Kiểm nguồn, E-stop, công tắc cửa | Aptomat nhảy lặp lại |
| Khí nén | Áp thấp, xi lanh không về vị trí | Đồng hồ áp, bộ lọc, van | Rò khí bên trong cụm van |
| Chuyển động | Không về gốc, lỗi driver, quá hành trình | Vật cản, dây, reset driver | Driver báo lỗi phần cứng lặp lại |
| Vision | Không nhận fiducial, ảnh tối | Fiducial, độ dày board, độ sáng | Camera mất tín hiệu, đèn hỏng |
| Lau stencil | Hết giấy, không ra dung môi, chân không yếu | Giấy, dung môi, lọc, ống hút | Motor cuộn hoặc nguồn hút hỏng |
| Kiểm tra sau in (2D/2,5D trong máy) | Lỗi kiểm board hoặc kiểm stencil | Xem ảnh lỗi, lau stencil | Báo lỗi giả liên tục sau khi đã dạy lại |
| I/O, sensor | Sensor không đổi trạng thái | Lau sensor, xem I/O trên màn hình | Nhiều I/O lỗi cùng lúc |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Lịch dưới đây gom theo cách nhiều hãng hay chia: hằng ngày, định kỳ (vài tháng hoặc vài nghìn giờ chạy), hằng năm. Chu kỳ thật theo manual máy và mức độ bẩn ở site.

| Việc | Chu kỳ tham khảo | Phòng lỗi gì | Dấu hiệu nên làm sớm |
|---|---|---|---|
| Lau vùng in, vỏ máy; tháo lau lưỡi gạt | Hằng ngày | Kem khô rơi xuống board, lưỡi bám kem | Thấy kem khô quanh đầu gạt |
| Lau sensor băng tải | Định kỳ | Kẹt board, báo board sai | Báo lỗi sensor lúc có lúc không |
| Lau và bôi trơn dẫn hướng lưỡi gạt, trục camera, trục nâng bàn | Định kỳ | Trục chạy nặng, lệch, không về gốc | Có tiếng kêu, trục chạy giật |
| Xả nước bộ lọc khí, kiểm áp | Định kỳ | Xi lanh chậm, báo áp thấp | Thấy nước trong cốc lọc |
| Thay lọc hút, kiểm ống hút của bộ lau | Định kỳ / hằng năm | Lau yếu, lỗ tắc, bắc cầu | Chân không giảm, mặt dưới stencil vẫn bẩn sau khi lau |
| Kiểm độ căng dây đai trục camera | Định kỳ; thay theo khuyến nghị hãng | Lệch vị trí camera | Fiducial nhận chậm, lệch ngẫu nhiên |
| Kiểm quạt máy tính và tủ điện | Định kỳ | Máy tính treo, driver quá nhiệt | Máy chạy lâu rồi treo |
| Sao lưu dữ liệu, recipe | Hằng tháng | Mất recipe khi hỏng ổ | Trước mọi lần cập nhật phần mềm |
| Calib camera, kiểm độ song song bàn nâng | Theo lịch, hoặc sau va chạm, sau khi di dời máy | Lệch in, hở khe | Lệch đều không rõ lý do |

## 6. Checklist sau khi xử lý

- ☐ Đóng cửa, nhả E-stop, tháo LOTO (nếu có) đúng quy trình.
- ☐ Về gốc máy, chạy thử khô (không kem) nếu đã đụng tới cơ khí.
- ☐ In 3–5 board, đọc SPI: thể tích, chiều cao, độ lệch, transfer efficiency so với trước khi lỗi.
- ☐ So bản đồ lỗi trước và sau: vị trí lỗi cũ đã hết, không phát sinh vị trí mới.
- ☐ Theo dõi lot đầu tiên sau khi xử lý (hoặc vài chục board đầu).
- ☐ Ghi nhật ký: hiện tượng, nguyên nhân, đã làm gì, thay linh kiện gì, thông số cũ → mới.
- ☐ Viết service report và bàn giao lại cho ca sản xuất.

!!! note "Đọc thêm"
    Máy làm gì, cấu tạo và recipe chi tiết: [Printer – in kem hàn](/back-end/printer/). Máy đứng ngay sau printer để đo kem: [SPI](/back-end/spi/).

## Tài liệu tham khảo

- IPC-7525C, [Stencil Design Guidelines](https://www.ipc.org/TOC/IPC-7525C_TOC.pdf) (mục lục)
- W.C. Heraeus (đăng trên SMTnet), [Troubleshooting SMT Solder Paste Problems](https://www.smtnet.com/library/files/upload/troubleshooting-smt-paste.pdf)
- BME, [Troubleshooting stencil printing failures](https://www.ett.bme.hu/meca/Courses/AIT/3_3.html)
- SMT007 Magazine, [Inconsistent paste transfer, board support](https://iconnect007.uberflip.com/i/373246/70)
- SMTnet, [Understanding the Cleaning Process for Automatic Stencil Printers](https://smtnet.com/library/files/upload/Understanding_%20the_Cleaning_Process_for_Automatic_Stencil_Printers.pdf)
- JLCPCB, [Solder Paste Printing Defects](https://jlcpcb.com/blog/solder-paste-printing-defects-causes-prevention-guide)
- Kurtz Ersa, [Squeegee pressure](https://kurtzersa.com/services/solder-wiki/squeegee-pressure)
