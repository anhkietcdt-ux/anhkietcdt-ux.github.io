---
title: "Kiến thức vision để chỉnh recipe: ánh sáng, ống kính, calib, model và ngưỡng"
date: 2026-12-27
tags: [vision, recipe, chiếu sáng, dark field, coaxial, telecentric, hiệu chuẩn, pattern matching, ngưỡng, repeatability, FSE]
summary: "Hầu hết máy back-end đều có camera: máy gắn die, gắn flip chip, AOI, SPI, máy bond dây. Chỉnh recipe vision cho đúng nghĩa là hiểu cả chuỗi tạo ảnh chứ không chỉ kéo thanh ngưỡng. Bài này đi qua năm kiểu chiếu sáng và khi nào dùng, chọn màu và hồng ngoại, độ phân giải và ống kính, exposure và nhòe chuyển động, calib pixel và camera với trục máy, cách teach model, đặt ngưỡng theo phân bố điểm khớp, kiểm độ lặp lại và một quy trình chỉnh recipe bảy bước kèm bảng xử lý lỗi."
draft: false
---
Gần như mọi máy trên line back-end đều có ít nhất một camera. [Die Bonder](/back-end/die-bonder/) dùng camera để tìm die trên băng và tìm vị trí gắn trên substrate. [Flip Chip Mounter](/back-end/flip-chip-mounter/) chụp bump từ dưới lên để căn die. [Pre-AOI](/back-end/pre-aoi/) và [SPI](/back-end/spi/) thì bản thân là máy vision. Khi máy báo "không tìm thấy mẫu", báo nhầm tăng, hay die gắn lệch dần, phần lớn thời gian FSE sẽ ngồi trước màn hình recipe vision.

Phản xạ tự nhiên là hạ ngưỡng điểm khớp cho máy chạy tiếp. Việc đó thường chỉ giấu vấn đề đi. Hướng dẫn xử lý lỗi của các hãng làm vision đều khuyên **kiểm tra ảnh và ánh sáng trước khi đổi thông số kiểm tra**. Bài này giải thích vì sao, và đi qua những kiến thức tối thiểu để chỉnh recipe vision có cơ sở.

## 1. Chuỗi tạo ảnh

![Chuỗi tạo ảnh của một hệ vision](v0-chuoi-tao-anh.svg)

Camera không nhìn thấy vật. Nó chỉ ghi lại **ánh sáng phản xạ hoặc đi xuyên qua vật**. Một hệ vision gồm sáu khâu nối tiếp: ánh sáng, vật, ống kính, camera, thuật toán, quyết định. Bốn khâu đầu tạo ra ảnh; hai khâu sau đọc ảnh. Thuật toán giỏi đến đâu cũng không thấy được một cạnh mà ánh sáng không làm nổi lên, hay một vết xước bị chói lấp mất.

Vì vậy thứ tự sửa luôn là **từ trái sang phải**: ảnh có nét không, có chói không, có đủ tương phản không, rồi mới tới model và ngưỡng.

## 2. Ánh sáng

### 2.1 Bright field và dark field

Hai thuật ngữ này hay gặp trong menu chiếu sáng của máy. "Field" là phần nền, tức các mặt phẳng của vật.

- **Bright field** (trường sáng): đèn đặt sao cho ánh sáng từ mặt phẳng phản xạ thẳng vào camera, nên nền sáng. Chỗ lồi, lõm, xước làm ánh sáng đi lệch nên hiện ra tối.
- **Dark field** (trường tối): đèn chiếu từ bên, gần song song với mặt vật, nên ánh sáng từ mặt phẳng phản xạ đi ra ngoài. Nền tối; chỉ mép, vết xước, bụi tán xạ ánh sáng ngược về camera nên sáng lên.

### 2.2 Năm kiểu đèn hay gặp

![Năm kiểu chiếu sáng](v1-chieu-sang.svg)

| Kiểu đèn | Hợp với | Ví dụ trên line |
|---|---|---|
| Đồng trục (coaxial) | Mặt phẳng bóng như gương; tìm vết lõm, xước trên mặt bóng | Mặt die, pad, dấu căn trên substrate |
| Vòng góc cao | Chiếu chung, đọc chữ, kiểm có/không | Đọc mã, kiểm linh kiện |
| Góc thấp (dark field) | Mép, vết mẻ, nứt, dị vật trên mặt phẳng | Soi mẻ cạnh die, dị vật trên strip |
| Vòm khuếch tán (dome) | Vật cong, bóng, nhiều mặt phản xạ | Bóng hàn, bump, mặt kim loại cong |
| Chiếu sau (backlight) | Đo biên dạng, lỗ, khe; vật cho ánh sáng đi qua được | Đo kích thước, kiểm lỗ khuôn |

Nhiều máy có nhiều vòng đèn bật được riêng từng vòng, với độ sáng chỉnh từng kênh. Chỉnh recipe ánh sáng là chọn **tổ hợp** các vòng đó cho mỗi điểm cần nhìn, không phải tăng độ sáng chung cho tới khi "thấy rõ".

### 2.3 Màu ánh sáng và hồng ngoại

Màu ánh sáng là một công cụ tạo tương phản, bên cạnh góc chiếu. Nguyên tắc chung: vật cùng màu với đèn phản xạ nhiều nên sáng lên, vật có màu bù với màu đèn hấp thụ nên tối đi. Vì vậy khi chi tiết và nền chỉ khác nhau về màu (keo trên substrate, chữ trên nền), đổi màu đèn thường hiệu quả hơn tăng độ sáng.

Với bán dẫn có một trường hợp đặc biệt: **silicon trở nên trong suốt với ánh sáng hồng ngoại**. Silicon chuyển từ chắn sáng sang trong suốt trong khoảng bước sóng 1000–1100 nm; trên 1100 nm nó gần như trong như kính. Nhờ đó camera hồng ngoại nhìn được dấu căn hoặc mạch ở mặt bên kia của die, kiểm tra căn chỉnh của die đã bond úp xuống, hay soi vết nứt bên trong. Một hãng kính hiển vi công bố khả năng chụp xuyên lớp silicon dày tới khoảng 650 µm bằng hồng ngoại gần. Nếu máy của anh có kênh IR, đó thường là để nhìn xuyên die, và nó cần recipe riêng vì độ tương phản khác hẳn ánh sáng thường.

## 3. Ống kính và camera

### 3.1 Độ phân giải: bao nhiêu pixel cho một chi tiết

Mỗi pixel trên ảnh ứng với một kích thước thật trên vật, gọi là **độ phân giải không gian**: bằng bề rộng vùng nhìn (FOV) chia cho số pixel theo chiều đó. Ví dụ FOV 100 mm trên cảm biến 2000 pixel thì mỗi pixel là 0,05 mm.

Quy tắc cơ bản: **chi tiết nhỏ nhất cần thấy phải phủ ít nhất 2 pixel**. Giới hạn này đến từ tần số Nyquist: cảm biến chỉ phân biệt được một cặp vạch đen trắng nếu mỗi vạch chiếm ít nhất một pixel. Ví dụ FOV rộng 8 mm, cần thấy vết mẻ 20 µm, thì cần tối thiểu 2 × 8000 / 20 = 800 pixel theo chiều ngang.

Hệ quả khi chỉnh recipe: **phóng to vùng tìm không làm tăng độ phân giải**. Nếu lỗi cần bắt chỉ to bằng một pixel, không chỉnh ngưỡng nào bắt được ổn định; phải đổi độ phóng đại hoặc camera.

### 3.2 Ống kính telecentric

Ống kính thường có góc nhìn mở rộng: vật càng xa thì trông càng nhỏ. Nếu chiều cao vật thay đổi (strip cong vênh, die dày mỏng khác nhau), kích thước đo được trên ảnh thay đổi theo. **Ống kính telecentric** có độ phóng đại không đổi theo khoảng cách trong vùng làm việc, nên được dùng ở các camera đo kích thước và căn vị trí chính xác. Lưu ý: telecentric không tự động có độ sâu trường ảnh lớn hơn. Nó chỉ mờ đối xứng khi lệch nét, nên vị trí đo ít bị lệch hơn.

### 3.3 Khẩu độ, độ sâu trường ảnh và nhiễu xạ

Số f (f/#) trên ống kính quyết định ba thứ cùng lúc:

- **Lượng sáng**: tăng f/# lên một nấc (nhân √2) làm diện tích khẩu độ giảm một nửa, ánh sáng vào giảm một nửa.
- **Độ sâu trường ảnh**: f/# càng lớn thì vùng nét theo chiều cao càng sâu.
- **Nhiễu xạ**: f/# càng lớn thì điểm sáng nhỏ nhất ống kính tạo ra càng to, khoảng 2,44 × bước sóng × f/#. Với ánh sáng 0,5 µm ở f/8, đốm nhiễu xạ khoảng 9,8 µm; ở f/4 chỉ khoảng 4,9 µm.

Nghĩa là khép khẩu để "nét sâu hơn" có cái giá: ảnh tối hơn, và nếu đốm nhiễu xạ to hơn chi tiết cần nhìn thì ảnh mất tương phản ở đúng chỗ cần. Trên máy sản xuất, vòng khẩu độ thường đã được khóa; nếu thấy nó bị xoay, đó là một nghi vấn lớn khi ảnh thay đổi.

### 3.4 Exposure, gain và nhòe chuyển động

- **Exposure (thời gian phơi)** dài cho ảnh sáng và ít nhiễu hơn, nhưng nếu vật hoặc camera đang chuyển động thì ảnh bị nhòe.
- **Gain** làm ảnh sáng hơn nhưng khuếch đại cả nhiễu.

Độ nhòe chuyển động ước lượng bằng: **số pixel nhòe ≈ tốc độ (pixel/giây) × thời gian phơi**. Ví dụ trục chạy 100 mm/s, mỗi pixel 5 µm, tức 20.000 pixel/giây. Phơi 100 µs thì nhòe khoảng 2 pixel; phơi 20 µs chỉ còn 0,4 pixel. Đây là lý do nhiều máy dùng đèn chớp rất ngắn để chụp "lướt" khi đầu gắn đang bay qua camera.

Nên ưu tiên tăng ánh sáng trước, rồi tới exposure (nếu không có chuyển động), gain là lựa chọn cuối.

### 3.5 Đọc histogram

Histogram là biểu đồ đếm số pixel theo mức xám. Hai dấu hiệu cần tránh:

- **Dồn cục ở mức 255 (trắng kịch)**: vùng đó bị chói bão hòa, mọi chi tiết bên trong mất hết. Cạnh nằm trong vùng bão hòa sẽ đo sai.
- **Dồn cục ở mức 0 hoặc dải hẹp**: ảnh tối hoặc thiếu tương phản, nhiễu sẽ chiếm phần lớn tín hiệu.

Khi lưu ảnh mẫu cho một recipe, nên lưu cả histogram hoặc giá trị mức xám trung bình của vùng tìm. Lần sau ảnh "trông vẫn thế" nhưng máy báo lỗi, so histogram sẽ thấy đèn yếu đi hay vật liệu đã đổi màu.

## 4. Calib: nối pixel với micromet và với trục máy

Một tọa độ trên ảnh chỉ có ích khi đổi được ra vị trí thật của trục máy. Có ba lớp calib:

1. **Calib pixel**: mỗi pixel bằng bao nhiêu µm theo X và Y. Một sáng chế về máy gắn die mô tả cách làm đơn giản: so khoảng cách đã biết giữa hai góc die với khoảng cách giữa hai góc đó trên ảnh. Phần mềm vision cao cấp hơn dùng tấm lưới chuẩn chụp ở nhiều vị trí để sửa cả méo ống kính.
2. **Calib camera với trục máy** (hand-eye): xác định trục X của ảnh lệch bao nhiêu độ so với trục X của bàn máy, và 1 pixel ứng với bao nhiêu bước trục. Cách hay dùng là di chuyển một dấu căn tới nhiều vị trí trong khung hình rồi giải ra quan hệ. Bàn máy có X và Y không vuông góc tuyệt đối cũng là một sai số cần calib.
3. **Calib tâm xoay và camera với đầu gắn**: tâm xoay của đầu gắn nằm ở đâu trong hệ tọa độ camera, và camera nhìn lên lệch bao nhiêu so với camera nhìn xuống. Sai lớp này cho ra lỗi lệch cố định, hoặc lệch tăng theo góc xoay của die.

**Khi nào phải calib lại**: theo cùng sáng chế trên, calib chỉ cần làm lại khi camera hoặc vị trí của đầu gắn bị xáo trộn. Trên thực tế đó là sau khi tháo lắp camera hay ống kính, đụng đầu gắn, thay đầu gắn hay nozzle loại khác, hoặc sau một va chạm. Calib lại khi không có lý do chỉ thêm một nguồn thay đổi.

## 5. Thuật toán: model, vùng tìm, cạnh

### 5.1 Hai họ thuật toán tìm mẫu

- **Tương quan chuẩn hóa (normalized correlation)**: so trực tiếp mức xám của model với từng vùng ảnh. Ưu điểm là không bị ảnh hưởng khi độ sáng thay đổi tuyến tính (cả ảnh sáng lên hoặc tối đi đều nhau). Nhược điểm là chậm, và điểm khớp tụt mạnh khi mẫu xoay vài độ hoặc đổi kích thước vài phần trăm.
- **Khớp theo hình học / theo cạnh**: trích các cạnh và hướng cạnh của model rồi tìm hình dạng đó trong ảnh. Các nghiên cứu so sánh cho thấy họ này chịu tốt hơn khi mẫu bị che một phần, có nhiều chi tiết nhiễu xung quanh, hoặc độ sáng thay đổi không đều.

Máy thường không cho chọn thuật toán, nhưng biết máy dùng họ nào giúp hiểu vì sao điểm khớp tụt: với tương quan, ảnh đổi độ sáng không đều (chói một góc) là đủ làm tụt điểm; với khớp theo cạnh, mất tương phản ở cạnh mới là thủ phạm.

### 5.2 Teach model cho tốt

- **Chọn chi tiết riêng biệt, không lặp lại.** Trên một die, các ô nhớ hoặc dãy pad giống hệt nhau là cái bẫy: máy có thể khớp vào ô bên cạnh với điểm rất cao. Chọn góc die, dấu căn, hay một cụm chi tiết không đối xứng.
- **Tránh chi tiết hay thay đổi theo lô**: vết kim trên pad, màu keo, chữ in.
- **Model vừa đủ lớn.** Model quá nhỏ dễ khớp nhầm; model quá lớn chứa cả phần nền hay thay đổi.
- **Vùng tìm vừa đủ.** Vùng tìm bao được sai lệch vị trí thực tế cộng một khoảng dư. Vùng tìm quá rộng vừa chậm vừa tăng cơ hội khớp nhầm vào chi tiết giống.
- **Teach trên mẫu điển hình**, không phải mẫu đẹp nhất. Sau đó thử trên vài mẫu xấu nhất còn đạt.

### 5.3 Công cụ tìm cạnh

![Một cạnh trên ảnh dưới dạng đường cường độ](v2-canh.svg)

Công cụ đo cạnh đọc đường cường độ sáng cắt ngang qua cạnh và tìm điểm đổi từ tối sang sáng. Các thông số thường gặp là **chiều** (tối sang sáng hay ngược lại), **ngưỡng tương phản** tối thiểu để coi là một cạnh, và **độ rộng lọc**. Nhờ nội suy giữa các pixel, vị trí cạnh có thể chính xác dưới một pixel, nhưng chỉ khi cạnh dốc và ổn định. Ảnh lệch nét làm cạnh thoải ra trên nhiều pixel, vị trí đo dễ bị nhiễu kéo lệch. Đó là lý do lệch nét thường hiện ra thành **độ lặp kém** trước khi thành lỗi.

## 6. Đặt ngưỡng theo dữ liệu

![Phân bố điểm khớp và ngưỡng](v3-nguong.svg)

Một ngưỡng điểm khớp (ví dụ 0,7) không có ý nghĩa nếu không biết điểm khớp của ảnh thật phân bố thế nào. Cách làm:

1. Chạy model trên **nhiều ảnh đúng**: các lô, các strip, đầu và cuối ca. Ghi lại điểm khớp.
2. Ghi lại điểm khớp của **các chỗ giống nhưng sai**: die bên cạnh, chi tiết lặp, vị trí không có vật.
3. Đặt ngưỡng vào **khoảng trống** giữa hai nhóm, gần nhóm sai hơn một chút nếu bỏ sót nguy hiểm hơn báo nhầm, và ngược lại.

Nếu hai nhóm **chồng lên nhau**, không có ngưỡng nào đúng cả: hạ ngưỡng thì khớp nhầm, nâng ngưỡng thì dừng máy. Lúc đó phải quay lại chuỗi tạo ảnh (ánh sáng, nét) hoặc teach lại model, để nhóm đúng có điểm cao hơn và nhóm sai có điểm thấp hơn.

Cùng logic đó áp dụng cho ngưỡng phát hiện lỗi của AOI: ngưỡng tốt phải tách được **lỗi thật** khỏi **biến động bình thường** của vật liệu. Bài [Pre-AOI](/back-end/pre-aoi/) có ví dụ báo nhầm tăng khi đổi lô vật liệu.

## 7. Kiểm độ lặp lại trước khi trả máy

Chỉnh xong một recipe vision đo vị trí hay kích thước, nên kiểm tra nó như kiểm tra một thiết bị đo:

- **Lặp tĩnh**: để nguyên một mẫu, chụp và đo lại nhiều lần liên tiếp. Phép thử này cho biết độ phân giải hiệu dụng của chính hệ tạo ảnh và thuật toán, là mức tốt nhất mà hệ đạt được. Nếu dao động lớn ngay ở đây, vấn đề nằm ở ảnh (nhiễu, nét, chói) hoặc thuật toán, chưa liên quan tới cơ khí.
- **Lặp có nạp lại**: lấy mẫu ra rồi nạp lại nhiều lần. Phần dao động tăng thêm đến từ cách đặt mẫu, kẹp, vị trí trục.
- **Gage R&R** khi recipe dùng để quyết định đạt/hỏng theo kích thước: hệ đo phải được calib bằng mẫu chuẩn có truy xuất trước, rồi chạy nghiên cứu lặp lại và tái lập. Với hệ quang học tự động, biến động không biến mất mà chuyển từ người đo sang cách đặt mẫu, độ sạch đồ gá và việc chọn đúng chương trình.

Đơn giản nhất cho FSE: lưu kết quả lặp tĩnh của recipe lúc máy tốt. Lần sau máy có vấn đề, chạy lại đúng phép thử đó. Nếu lặp tĩnh vẫn như cũ thì vision ổn, nên tìm nguyên nhân ở chỗ khác.

## 8. Quy trình chỉnh recipe bảy bước

![Quy trình chỉnh recipe vision](v4-quy-trinh.svg)

1. **Lưu bản cũ**: sao lưu recipe, lưu vài ảnh hiện tại (cả ảnh lỗi), ghi lại điểm khớp và kết quả đo. Không có bản cũ thì không quay lại được.
2. **Xem ảnh**: nét chưa, có chói, có bóng, histogram ra sao. Đây là bước tìm ra phần lớn nguyên nhân.
3. **Ánh sáng**: chỉnh tổ hợp vòng đèn và độ sáng cho chi tiết cần tìm nổi rõ nhất. Mỗi lần chỉ đổi một thông số.
4. **Calib**: chỉ khi có lý do (đã tháo lắp, va chạm, lệch cố định).
5. **Model và vùng tìm**: teach lại trên chi tiết riêng biệt, vùng tìm vừa đủ.
6. **Ngưỡng**: đặt theo phân bố điểm khớp của ảnh đúng và ảnh sai.
7. **Kiểm lặp và ảnh biên**: lặp tĩnh, nạp lại, chạy thử trên mẫu xấu nhất còn đạt. Ghi lại thay đổi vào nhật ký máy.

### Bảng xử lý lỗi vision hay gặp

| Hiện tượng | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Điểm khớp tụt sau khi đổi lô vật liệu | Màu, độ bóng, độ nhám bề mặt khác | Chỉnh ánh sáng cho lô mới; teach model trên chi tiết ít đổi theo lô |
| Khớp nhầm sang die hoặc ô bên cạnh | Model là chi tiết lặp lại, vùng tìm quá rộng | Chọn chi tiết không lặp, thu hẹp vùng tìm |
| Lệch cố định một hướng ở mọi vị trí | Offset camera với đầu gắn sai, calib lệch sau va chạm | Kiểm calib camera–đầu gắn bằng mẫu chuẩn |
| Lệch tăng dần theo góc xoay của die | Tâm xoay của đầu gắn calib sai | Calib lại tâm xoay |
| Lệch lớn hơn ở mép khung hình | Méo ống kính, calib chỉ làm ở tâm | Calib bằng lưới phủ cả khung hình, đưa chi tiết về giữa khung |
| Kết quả dao động khi máy chạy nhanh, ổn khi chạy chậm | Nhòe chuyển động, rung lúc chụp | Giảm exposure, tăng ánh sáng, thêm thời gian chờ ổn định |
| Ảnh tối dần qua nhiều tuần | Đèn LED suy giảm, kính bảo vệ hoặc ống kính bẩn | Vệ sinh kính, so histogram với ảnh mẫu, kiểm độ sáng đèn |
| Không tìm thấy mẫu ở một vài vị trí trên strip | Strip cong vênh làm lệch nét, chói cục bộ | Kiểm độ phẳng, độ sâu trường ảnh, đổi sang đèn khuếch tán |

## Đọc thêm

- [Pre-AOI](/back-end/pre-aoi/) · [SPI](/back-end/spi/) · [Kính hiển vi](/back-end/microscope/)
- [Die Bonder](/back-end/die-bonder/) · [Flip Chip Mounter](/back-end/flip-chip-mounter/) · [Wafer map](/back-end/wafer-map/) (die tham chiếu)
- [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/)

## Tài liệu tham khảo

- Quality Magazine, [Lighting Basics for Machine Vision](https://qualitymag.com/articles/96289-lighting-basics-for-machine-vision)
- National Instruments, D. Martin, [A Practical Guide to Machine Vision Lighting](https://www.ni.com/white-paper/6901/en/)
- Automate.org, [Eight Tips for Optimal Machine Vision Lighting](https://www.automate.org/vision/tech-papers/eight-tips-for-optimal-machine-vision-lighting)
- Roboflow, [Machine Vision Lighting Types](https://blog.roboflow.com/machine-vision-lighting-types/)
- National Instruments, [Calculating Camera Sensor Resolution and Lens Focal Length](https://digital.ni.com/public.nsf/allkb/C8054543D9AA22C849256E07001C41FF) · [Setting Up Your Imaging System](https://www.ni.com/docs/en-US/bundle/ni-vision/page/setting-up-your-imaging-system.html)
- Edmund Optics, [Resolution](https://www.edmundoptics.com/resources/application-notes/imaging/resolution/) · [The Advantages of Telecentricity](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/advantages-of-telecentricity/) · [System Throughput, f/#, and Numerical Aperture](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/lens-iris-aperture-setting/)
- The Imaging Source, [Image Resolution in Machine Vision](https://www.theimagingsource.com/en-us/resource/glossary/image-resolution-in-machine-vision/)
- Quality Magazine, [Optics in Machine Vision](https://qualitymag.com/articles/print/93156-optics-in-machine-vision)
- Vision Systems Design, G. Hollows, [Depth of field is crucial to maximizing performance in camera systems](https://www.vision-systems.com/home/article/16737724/integration-insights-into-the-depths)
- US Patent 7791641, [Utilizing activity detection information in relation to image processing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7791641) (đánh đổi gain và nhòe chuyển động)
- US Patent 8224176, [Combined ambient and flash exposure for improved image quality](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8224176) (exposure, gain và nhiễu)
- arXiv 2303.07406, [Infra-Red, In-Situ (IRIS) Inspection of Silicon](https://arxiv.org/pdf/2303.07406)
- Evident Scientific, [Capabilities of Near-Infrared Imaging for Electronics and Semiconductor Inspection](https://evidentscientific.com/en/insights/capabilities-of-near-infrared-imaging-for-electronics-and-semiconductor-inspection)
- US Patent 5547537, [Ceramic carrier transport for die attach equipment](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5547537) (calib camera máy gắn die)
- US Patent 5978080, [Machine vision methods using feedback to determine an orientation, pixel width and pixel height of a field of view](https://patents.google.com/patent/US5978080)
- US Patent 9247684, [Rotational center position specification device](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9247684)
- US Patent 7062091, [Coordinate calibration for scanning systems](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7062091) (bàn máy không vuông góc)
- National Instruments, [NI Vision calibration concepts](https://www.ni.com/docs/en-US/bundle/ni-vision/page/concepts.html)
- M. Ulrich, C. Steger, [Empirical performance evaluation of object recognition methods (2001)](https://mv.in.tum.de/_media/members/steger/publications/2001/eemcv-2001-ulrich-steger.pdf)
- US Patent 7142718, [Fast pattern searching](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7142718) (tương quan chuẩn hóa và giới hạn khi xoay)
- Automate.org, [Pattern Matching Speeds Object Location](https://www.automate.org/vision/industry-insights/pattern-matching-speeds-object-location-reduces-image-processing-overhead/anc)
- Control Design, [7 keys to integrating machine vision for in-line metrology](https://www.controldesign.com/sensing/vision-systems/article/55289083/7-keys-to-integrating-machine-vision-for-in-line-metrology)
- Vision Systems Design, [Gage R&R Studies in Machine Vision](https://www.vision-systems.com/home/article/14280442/gage-r-r-studies-in-machine-vision)
