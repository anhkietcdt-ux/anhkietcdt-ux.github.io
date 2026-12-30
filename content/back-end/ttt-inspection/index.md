---
title: "TTT Inspection – máy kiểm tra quang học tray-to-tray: soi 3D bi hàn, mark và phân loại khay"
date: 2026-12-18
tags: [back-end, TTT, tray to tray, 3D vision, coplanarity, BGA, final inspection]
summary: Máy kiểm tra cuối tray-to-tray - cấu tạo bốn làn khay và hai đầu nhặt, cách đo 3D bi hàn bằng camera stereo và vân sáng, các phép đo BGA (coplanarity, chiều cao bi, cong vênh), soi mark, phân loại khay, recipe, hiệu chuẩn, PM và cách đọc các nhóm lỗi.
draft: false
---
Sau khi strip được cắt thành từng package, các unit được xếp vào **khay JEDEC** để đi tiếp. Trước khi đóng gói, mỗi unit phải được soi một lần cuối: bi hàn có đủ, đều, phẳng không; thân có mẻ, nứt, cong không; mark đúng, rõ, đúng hướng không. **Máy TTT (tray-to-tray)** làm việc đó: lấy unit từ khay vào, soi, rồi trả unit về khay tốt hoặc khay lỗi. Tên "tray-to-tray" nói đúng điều đó: vào bằng khay, ra bằng khay, không có tape hay tube ở giữa.

![Vị trí máy TTT trong line](h0-vi-tri-line.svg)

Đây là một trong những máy khó nhất ở cuối line: vừa là một handler nhiều trục, nhiều kẹp khí nén, vừa có ba hệ camera, trong đó camera 3D đo đến micromet. Bài này lấy một dòng **máy kiểm tra tray-to-tray của một hãng châu Á (giấu tên)** làm tham chiếu, viết lại từ tài liệu vận hành, bảo dưỡng và xử lý lỗi của hãng, cộng với các chuẩn công khai của JEDEC.

## 1. Bố trí máy

![Bố trí nhìn từ trên](h1-bo-tri.svg)

Nhìn từ trên xuống, máy giống một bàn làm việc có **bốn làn khay** chạy song song theo chiều sâu máy:

| Làn | Mặc định dùng để | Ghi chú |
|---|---|---|
| Làn 1 | Khay vào, chưa kiểm | Chồng khay nạp ở đây, máy tự tách từng khay |
| Làn 2 | Khay tốt | Unit đạt nằm lại khay này |
| Làn 3 | Khay lỗi | Có thể chia vùng để gom từng nhóm lỗi |
| Làn 4 | Khay lỗi phụ | Khay đặt và lấy bằng tay |

Phía trên các làn là các dầm chuyển động theo chiều ngang máy:

- **PP1**, đầu nhặt chính có 14 hoặc 16 nozzle trên một hàng (có bản hai hàng), nhặt cả một hàng unit trong một lần.
- **Camera 3D đáy** cố định, nhìn từ dưới lên: PP1 mang unit đi qua để soi mặt có bi.
- **Camera mark trên**, chạy dọc một dầm riêng, chụp mặt trên của unit khi unit đã nằm trong khay ở các làn 2, 3, 4.
- **PP2**, đầu nhặt hai nozzle, có camera riêng: dùng để phân loại và kiểm lần cuối trong khay.
- **Bộ chuyển khay**, nhấc cả khay từ làn này sang làn khác.

Bên dưới là tủ điện, PC xử lý ảnh, van khí, bơm và bình chân không, bộ điều khiển đèn.

## 2. Máy làm gì trong một chu kỳ?

![Chu kỳ](h2-chu-ky.svg)

1. **Tách khay.** Chồng khay đặt ở làn 1. Thang nâng đưa chồng khay lên, bộ tách khay (singulator) giữ lại khay phía trên và thả khay dưới cùng xuống làn.
2. **PP1 nhặt cả hàng.** Khay chạy ra vị trí nhặt. PP1 hạ xuống, hút một hàng unit.
3. **Soi 3D đáy.** PP1 mang hàng unit đi qua camera 3D. Máy chụp và đo bi hàn, thân, cong vênh của từng unit.
4. **Trả về khay.** PP1 đặt unit trở lại đúng ô cũ rồi nhặt hàng tiếp theo, cho tới hết khay.
5. **Chuyển khay.** Bộ chuyển khay đưa khay đã soi mặt dưới sang làn 2.
6. **Soi mark.** Camera mark trên quét cả khay: mark, pin 1, mặt trên, thân. Với khay đầu tiên của mỗi lot, máy dừng để người vận hành "học" mark và pin 1.
7. **PP2 phân loại.** PP2 nhặt unit lỗi sang khay lỗi ở làn 3 hoặc 4, theo vùng đã cài cho từng nhóm lỗi. Camera của PP2 còn kiểm hướng unit, unit nghiêng, hai unit chồng nhau và ô trống.
8. **Ra khay.** Khay tốt và khay lỗi được xếp chồng ở đầu ra. Hết lot thì đặt một khay rỗng vào làn 1 để báo kết thúc.

Trước khi chạy, máy luôn **về gốc** và chạy **auto pitch** cho PP1 (mục 3.1).

## 3. Cấu tạo

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Thang nâng và bộ tách khay (làn 1) | Nâng chồng khay, tách từng khay | Chiều cao tách khay phải dạy riêng cho từng loại khay; khay cong kẹt dưới singulator |
| Băng kéo khay (4 làn) | Đưa khay ra vào vị trí nhặt, kẹp khay | Kẹp khay khí nén, cảm biến có khay; khay cong cần kẹp chống cong |
| Bộ chuyển khay | Nhấc khay giữa các làn | Kẹp và nâng khí nén có thời gian chờ riêng |
| PP1 (14–16 nozzle) | Nhặt cả hàng, mang qua camera 3D | Cơ cấu auto pitch, núm hút, chân không từng nozzle |
| PP2 (2 nozzle) + camera | Phân loại, kiểm lần cuối | Hiệu chuẩn vị trí camera và nozzle |
| Camera 3D đáy | Đo bi hàn, thân, cong vênh | Ba camera và máy chiếu vân sáng; hiệu chuẩn định kỳ |
| Camera mark trên | Soi mark, pin 1, mặt trên | Hiệu chuẩn grid và chiếu sáng |
| Cảm biến độ cao | Phát hiện hai unit chồng nhau | Ngưỡng cài theo độ dày unit |
| Ionizer, cảm biến tĩnh điện | Khử tĩnh điện ở khu vực khay | Điện cực bẩn làm báo lỗi tĩnh điện |
| Hệ khí nén, chân không | Kẹp, nâng, hút | Áp khí và chân không phải đạt trước khi chạy |
| Cửa có khóa liên động, nút dừng khẩn | An toàn | Mở cửa là máy dừng |

### 3.1 Auto pitch: một đầu nhặt cho mọi loại khay

![Auto pitch](h3-auto-pitch.svg)

Mỗi loại khay JEDEC có khoảng cách giữa các cột ô (pitch) khác nhau. Thay vì thay đầu nhặt mỗi lần đổi sản phẩm, PP1 có cơ cấu **auto pitch**: các nozzle trượt được trên một thanh, và máy dùng một cơ cấu khóa để xếp lại từng nozzle sao cho khoảng cách đúng bằng pitch cột của khay đang chạy. Trước khi chạy auto, máy quét vị trí hiện tại của các nozzle rồi xếp lại.

Vì auto pitch có nhiều chuyển động nhỏ và cảm biến giữ khoảng cách giữa các nozzle, đây là nhóm lỗi rất hay gặp: cảm biến bị che, chìa khóa không ra vào kịp, hai tay nozzle quá gần nhau.

Sau auto pitch, tùy loại package máy nhắc lắp hoặc tháo **tấm khuếch tán (diffuser)** trên PP1: package có chân cần tấm này để camera 3D thấy rõ chân; BGA và QFN thì tháo ra.

### 3.2 Khay JEDEC

Mọi khay JEDEC có cùng kích thước ngoài 12,7 × 5,35 inch (322,6 × 135,9 mm); chỉ ma trận ô là khác nhau theo loại package. Nhờ vậy băng kéo, kẹp và bộ tách khay của handler chỉ cần làm theo một khung chuẩn. Theo các trang tổng hợp công khai, khay có hai chiều cao phổ biến: loại thấp khoảng 0,25 inch (6,35 mm) cho QFP, QFN, CSP, BGA và loại cao khoảng 0,40 inch cho PGA, PLCC. Dòng máy tham chiếu nạp được 20 khay dày 12,7 mm hoặc 40 khay mỏng 6,35 mm mỗi chồng, tức giới hạn theo chiều cao chồng chứ không theo số khay. Bộ tách khay phải được **dạy lại vị trí** cho mỗi loại khay mới.

## 4. Nguyên lý đo 3D

![Nguyên lý đo 3D](h4-nguyen-ly-3d.svg)

Camera 3D đáy của dòng tham chiếu dùng **ba camera** nhìn bi hàn từ các góc khác nhau, kết hợp một **máy chiếu vân sáng**. Khi chiếu các vân sáng có pha lệch nhau lên bề mặt, vân bị uốn theo độ cao của bề mặt; từ độ lệch pha, phần mềm tính ra chiều cao từng điểm (phương pháp phase shift profilometry). Hai cách thường được kết hợp:

- **Dùng ảnh camera** để tìm đỉnh bi và tính chiều cao theo các mặt phẳng tham chiếu.
- **Dùng vân sáng** để đo trực tiếp bề mặt substrate giữa các bi, nhờ đó đo được chiều cao bi thật tính từ thân package.

Nguồn sáng có nhiều loại: đèn chiếu thẳng (dùng cho hầu hết phép đo 2D), đèn nền (tìm thân và nhiều phép đo 3D), đèn góc đỏ (khuyết tật bề mặt), và các màu đèn khác cho từng mục đích. Mỗi loại đèn phải được hiệu chuẩn bằng thẻ xám hoặc jig riêng.

### 4.1 Các phép đo bi hàn và thân BGA

![Các phép đo BGA](h5-phep-do-bga.svg)

| Nhóm | Phép đo | Ý nghĩa |
|---|---|---|
| 2D bi | Có bi | Kiểm đủ bi theo lưới trước; thiếu bi thì không đo tiếp các mục khác |
| | Đường kính bi | Đo theo phương X |
| | Pitch | Khoảng cách tới bi gần nhất; máy tính bốn khoảng cách và lấy giá trị nhỏ nhất |
| | Lệch bi | Lệch X, Y và lệch bán kính so với vị trí lý thuyết |
| | Chất lượng bi | Độ tròn và đối xứng, phát hiện bi méo |
| | Tương phản | Độ sáng trung bình của bi: phát hiện bi xỉn, oxy hóa, bị đè bẹp |
| 2D thân | Kích thước thân | Chiều dài, rộng |
| | Cạnh | Độ thẳng, song song, vuông góc của các cạnh |
| | Lưới lệch | Cả lưới bi lệch so với thân |
| | Bề mặt | Vết xước, mẻ, vật lạ trên mặt có bi |
| 3D | Chiều cao bi | Chiều cao đỉnh bi |
| | Coplanarity | Khoảng cách từ đỉnh bi tới mặt phẳng tham chiếu |
| | Chiều cao thân, tổng chiều cao | Tổng chiều cao gồm chiều cao thân, cong vênh và coplanarity |
| | Cong vênh | Cong toàn thân, theo X và theo Y |
| | Standoff | Khoảng cách từ đỉnh bi thấp nhất tới thân |
| | Bề mặt cạnh bên | Vết lõm, xước, đốm trắng ở bốn mặt bên |

Ngoài BGA, máy còn có module đo cho QFN (không chân) và QFP (có chân), cùng nguyên lý nhưng phép đo khác.

### 4.2 Coplanarity: đo so với mặt phẳng nào?

![Ba cách lập mặt phẳng tham chiếu](h6-coplanarity.svg)

Chuẩn JEDEC JESD22-B108 (bản hiện hành B, 2010) đo độ lệch coplanarity của các đầu tiếp xúc (chân hoặc bi) ở nhiệt độ phòng; muốn đo cong vênh ở nhiệt độ reflow thì dùng JESD22-B112. Độ lệch là khoảng cách từ điểm tiếp xúc dự kiến của mỗi đầu tới một mặt phẳng tham chiếu. **Mặt phẳng tựa** (seating plane) là mặt qua ba đầu tiếp xúc nhô xa thân nhất, với điều kiện tam giác của ba điểm đó bao lấy hình chiếu trọng tâm package, tức đúng cách package nằm khi đặt lên một mặt phẳng. **Mặt phẳng hồi quy** của chuẩn (theo bản A, 2003) *không* phải mặt bình phương tối thiểu thuần: nó song song với mặt bình phương tối thiểu nhưng được dời tới đầu tiếp xúc nhô xa nhất. Máy tham chiếu cho chọn ba cách:

| Cách | Mặt phẳng | Đặc điểm |
|---|---|---|
| Hồi quy (LMS) | Mặt "trung bình" đi qua các đỉnh bi | Sai lệch có cả dấu cộng và trừ; không trùng định nghĩa mặt hồi quy của JEDEC |
| Mặt tựa | Ba bi lớn nhất, tâm mặt tựa gần tâm unit | Gần với cách package nằm trên PCB |
| Global | Mặt LMS dời tới bi nhô xa nhất | Sai lệch luôn dương, ít nhất một bi bằng 0; khớp với mặt phẳng hồi quy của JEDEC |

!!! warning "Cùng một unit, ba cách cho ba con số"
    Khi khách so dữ liệu coplanarity giữa hai máy, hoặc giữa máy và phòng đo, câu hỏi đầu tiên là **hai bên dùng mặt phẳng tham chiếu nào**. Khác cách tính là khác số, dù máy đo đúng.

## 5. Soi mark và kiểm trong khay

Camera mark trên kiểm các nhóm mục sau (tùy cấu hình):

| Nhóm | Ví dụ |
|---|---|
| Mark | Thiếu, thừa, mờ, đậm, lệch, xoay, sai nội dung, lẫn mark |
| Pin 1 | Có pin 1, khoảng cách tới cạnh, hướng unit |
| Thân | Kích thước, cạnh |
| Bề mặt | Vết xước, mẻ, vật lạ mặt trên |
| Mã | Đọc mã vạch, mã 2D |
| Trong khay | Ô trống, unit không nằm đúng ô |

Mark và pin 1 được **học** trên khay đầu tiên của mỗi lot: người vận hành chọn unit mẫu, chỉnh vùng tìm và ngưỡng cho tới khi mọi ký tự hiện rõ trên nền.

### 5.1 Hai unit chồng nhau

![Phát hiện unit chồng](h7-double-unit.svg)

Một cảm biến độ cao quét qua từng hàng trong khay. Unit nằm đúng cho độ cao nằm giữa hai ngưỡng; hai unit chồng lên nhau vượt ngưỡng trên. Với unit cong, độ cao thay đổi theo ô, nên máy có tùy chọn **học động**: so với độ cao danh nghĩa của các unit đã quét trước đó, và tùy chọn **ngưỡng theo từng hàng**, để bớt báo lỗi giả.

## 6. Recipe

### 6.1 Khay và unit

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại khay, độ dày khay | Chọn đúng loại khay JEDEC | Khay mới phải dạy chiều cao tách khay trước |
| Số cột, số hàng, pitch cột, pitch hàng | Theo bản vẽ khay | Sai pitch là nozzle hạ lệch ô |
| Độ dày unit, độ sâu ô | Theo bản vẽ unit và khay | Quyết định độ cao nhặt, đặt |
| Khay trong khay | Bật khi dùng khay con | Cài thêm số cột, hàng, pitch của khay con |

### 6.2 Nhặt và đặt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ cao nhặt, độ cao đặt | Tính từ mặt khay; chỉnh bằng chế độ jog | Thấp quá là nozzle ép unit; cao quá là hút hụt hoặc thả rơi |
| Áp khí nhặt, đặt | Theo loại núm hút | |
| Thời gian chờ chân không | Đủ để núm hút bám | Hết thời gian mà chưa đạt chân không thì báo nhặt hụt |
| Thời gian ổn định chân không | Ngắn nhất mà vẫn chắc | Ngắn quá thì unit rơi khi tăng tốc |
| Thời gian thổi nhả | Đủ để unit rời núm hút | Thiếu thì unit dính theo nozzle |
| Hai nozzle cho một unit | Bật cho unit to, nặng | |
| Nhặt so le | Bật khi bóng của unit này làm nhiễu ảnh unit bên cạnh | |
| Bù vị trí nozzle tại từng làn | Mặc định 0 | Chỉ chỉnh sau khi hiệu chuẩn đã đạt |
| Thời gian chờ trước khi chụp | Theo tốc độ | Thiếu là ảnh rung, đo sai |

### 6.3 Tốc độ và phân loại

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ từng cụm | Mức trung bình khi mới chạy | Tăng tốc độ là tăng rủi ro rơi unit, rung khi chụp |
| Chia vùng khay lỗi | Mỗi khay lỗi tối đa hai vùng | Mọi loại lỗi phải được gán vào một vùng |
| Vị trí bắt đầu xếp unit tốt, lỗi | Theo yêu cầu khách | |
| Ngưỡng unit chồng | Theo độ dày unit | Bật học động nếu unit cong |

### 6.4 Recipe camera

Mỗi module camera có recipe riêng: dữ liệu package (kích thước thân, đường kính bi, số cột, hàng, pitch), dung sai từng phép đo, cách tính (chiều cao bi, coplanarity, cong vênh, tổng chiều cao), chiếu sáng, vùng tìm. Dung sai lấy theo bản vẽ package và spec khách.

!!! note "Quản lý recipe (gợi ý)"
    Tách ba phần: recipe khay và handler (theo loại khay), recipe camera (theo package), và danh sách khay JEDEC đã dạy. Khi đổi sản phẩm, chạy offline test trên vài unit tốt và vài unit lỗi đã biết trước khi chạy hàng. Ghi lại cách tính coplanarity đã chọn trong recipe, vì đây là thứ khách hay hỏi khi đối chiếu số liệu.

## 7. Vận hành: những điểm cần nhớ

- **Nạp recipe, nhập lot.** Khi lot cũ chưa kết thúc đúng cách, máy cho chọn tiếp tục, phục hồi, quét lại hoặc ghi đè. Phục hồi và quét lại đều xóa bộ đếm lỗi; chỉ unit đã ra khay tốt được giữ.
- **Làn 4 phải trống** khi bấm chạy lần đầu.
- **Ô trống:** khi PP1 hoặc PP2 hút hụt, máy báo vị trí ô để người vận hành quyết định.
- **Học mark** trên khay đầu tiên mỗi lot.
- **Chạy lại unit lỗi:** đặt lot mới với hậu tố cho lần chạy lại, để dữ liệu không trộn.
- **Chế độ jog:** khi đang chạy auto, bấm dừng rồi bật jog cho PP1 hoặc PP2; máy dừng trước mỗi bước nhặt, đặt, chụp để kiểm độ cao và vị trí. Mỗi lần chỉ bật jog cho một đầu.

## 8. Hiệu chuẩn

![Trình tự hiệu chuẩn](h8-hieu-chuan.svg)

| Bước | Làm gì | Khi nào |
|---|---|---|
| Căn camera | Chỉnh cơ khí cho camera thẳng, nét | Khi lắp máy, thay camera |
| Grid | Chụp jig lưới để quy đổi pixel sang mm và bù méo ống kính | Định kỳ, sau khi đụng vào camera |
| 3D (Z) | Chụp jig có các bậc cao đã biết; các giá trị trong máy phải khớp với chứng chỉ của jig | Định kỳ |
| Chiếu sáng | Dùng thẻ xám hoặc jig riêng cho từng loại đèn | Định kỳ, khi thay đèn |
| Máy chiếu vân sáng | Căn máy chiếu, kiểm độ đều, hiệu chuẩn chiều cao | Định kỳ |
| Vị trí | Quan hệ giữa camera, jig và nozzle của PP1 | Sau khi thay nozzle, đụng vào PP1 |
| Camera mark, camera PP2 | Grid và chiếu sáng; tìm dấu chữ thập trên khay chuẩn và jig trong suốt | Định kỳ |
| Golden check | Đo unit chuẩn có chứng chỉ, mỗi mục lặp 10 lần, phải đạt hết | Hằng tháng và sau mỗi lần hiệu chuẩn |

!!! warning "Đừng quên tháo jig hiệu chuẩn"
    Khi hiệu chuẩn camera 3D, PP1 phải được dời ra và tắt trục để đặt jig. Hiệu chuẩn xong phải **lấy jig ra**, bật lại trục và về gốc. Quên jig là PP1 đâm vào jig khi chạy.

## 9. Bảo dưỡng

![Lịch bảo dưỡng](h9-bao-duong.svg)

Một vài điểm cụ thể:

- **Lọc khí:** xả nước đọng trước khi tháo, có giẻ hứng.
- **Núm hút:** lau bằng bông thấm cồn, thổi khô; thay khi rách, cứng.
- **Ray dẫn hướng:** lau sạch mỡ cũ rồi bôi mỡ mới đúng loại hãng chỉ định. Riêng trục đỡ trong module PP **không bôi trơn**, chỉ lau sạch, vì mỡ sẽ hút bụi.
- **Đai trục Y:** kiểm độ căng bằng máy đo lực căng đai theo bảng của hãng.
- **Ionizer:** tháo cụm điện cực, rửa, để khô rồi lắp lại.

## 10. Đọc các nhóm lỗi

Tài liệu xử lý lỗi của dòng tham chiếu chia lỗi theo cụm máy, và mỗi lỗi chỉ tới một trong gần ba mươi cách xử lý chung. Hiểu các nhóm này giúp xử lý nhanh hơn là tra từng lỗi.

| Nhóm lỗi | Biểu hiện | Hướng xử lý |
|---|---|---|
| Máy và an toàn | Cửa mở, thiếu khí, ionizer hỏng, tĩnh điện bất thường ở khay, bình chân không nạp lâu | Đóng cửa; kiểm áp khí; vệ sinh ionizer; kiểm van và cảm biến chân không |
| Nạp khay | Thang nâng chưa về gốc, quá thời gian, khay kẹt dưới bộ tách, chồng khay quá cao, chưa dạy chiều cao tách | Về gốc; dạy lại chiều cao tách; lấy khay kẹt; bớt khay |
| Auto pitch | Chìa khóa ra vào quá thời gian, hai tay nozzle quá gần, cảm biến khoảng cách bị che | Lau và kiểm cảm biến; kiểm vật cản giữa các nozzle |
| Trục chuyển động | Chưa về gốc, chạm giới hạn, quá thời gian, không dừng đúng vị trí, quá mô-men, lỗi driver | Về gốc; dời trục khỏi giới hạn; kiểm vật cản, bôi trơn ray; tinh chỉnh motor; xem mã lỗi driver |
| Nhặt và đặt | Nhặt hụt, rơi unit | Kiểm núm hút đúng loại, không rách; kiểm van, cảm biến chân không; kiểm độ cao nhặt |
| Làn khay, bộ chuyển khay | Kẹp, nâng khí nén quá thời gian; có hoặc không có khay sai lúc | Chỉnh lưu lượng khí (máy có công cụ đo thời gian chạy của từng van); kiểm cảm biến có khay |
| Camera | Không tìm thấy unit, đèn lỗi, mất kết nối | Kiểm đèn; hiệu chuẩn; lưu ảnh lỗi và nhật ký để gửi hãng |
| Unit chồng | Hai unit trong một ô | Lấy ra; kiểm ngưỡng cảm biến độ cao |

!!! warning "Báo lỗi cho hãng"
    Với lỗi phần mềm hoặc chuyển động bất thường, hãng yêu cầu lưu nhật ký sự kiện, ảnh lỗi, và quay video chuyển động bất thường trước khi reset. Reset trước rồi mới nghĩ tới việc lưu bằng chứng thì thường mất dữ liệu cần thiết.

### 10.1 Các lỗi chất lượng hay gặp

| Triệu chứng | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Tỷ lệ lỗi coplanarity tăng đột ngột | Hiệu chuẩn 3D trôi; núm hút làm unit nghiêng; recipe đổi cách tính | Chạy golden check; kiểm núm hút; so cách tính với recipe đã duyệt |
| Lỗi giả nhiều ở một nozzle | Nozzle đó lệch, núm hút mòn | Hiệu chuẩn vị trí; thay núm hút |
| Lỗi mark giả hàng loạt | Học mark trên unit xấu; ngưỡng không hợp; đèn yếu | Học lại trên unit đạt; kiểm chiếu sáng |
| Báo unit chồng giả với unit cong | Ngưỡng cố định | Bật học động hoặc ngưỡng theo hàng |
| Unit rơi khi chạy nhanh | Thời gian ổn định chân không ngắn; tốc độ cao | Tăng thời gian ổn định; giảm tốc từng cụm |
| Ảnh mờ, đo dao động | Thời gian chờ trước khi chụp ngắn; rung | Tăng thời gian chờ; kiểm chân máy, ốc |

## 11. Lắp đặt và nghiệm thu

Dòng máy tham chiếu nặng gần hai tấn, nên khâu đặt máy quan trọng:

1. Hạ bốn chân cân bằng ngoài cho bánh xe nhấc khỏi sàn, cân máy bằng thước thủy hoặc laser, khóa đai ốc chân, rồi hạ hai chân giữa chạm sàn.
2. Nối khí nén và chân không (máy có thể tự tạo chân không hoặc dùng nguồn nhà máy), kiểm đồng hồ áp trên máy.
3. Nối điện một pha, bật UPS, PC, rồi mới bật handler. Tắt máy theo thứ tự ngược lại.
4. Kiểm an toàn: từng cửa, nút dừng khẩn, tháp đèn.
5. Dạy khay, hiệu chuẩn toàn bộ camera, golden check.
6. Chạy thử với unit tốt và unit lỗi đã biết, so kết quả phân loại.

## Tài liệu tham khảo

- JEDEC, [JESD22-B108 Coplanarity Test for Surface-Mount Semiconductor Devices](https://standards.globalspec.com/std/1277962/jedec-jesd-22-b108) (trang giới thiệu: phạm vi, bản B 09/2010)
- WikiChip, [JEDEC tray](https://en.wikichip.org/wiki/jedec_tray)
- Averroes, [JEDEC Trays: IC Tray Standards, Dimensions, Materials and Handling](https://averroes.ai/blog/jedec-tray)
- Google Patents, [Method for screening semiconductor devices for contact coplanarity (US6713311)](https://patents.google.com/patent/US6713311)
- Google Patents, [System and method for three-dimensional inspection using patterned light projection (US6144453)](https://patents.google.com/patent/US6144453)
- Google Patents, [Phase profilometry system with telecentric projector (US6577405)](https://patents.google.com/patent/US6577405)
- University of Wollongong, [Three-dimensional surface inspection for semiconductor components with fringe projection profilometry](https://ro.uow.edu.au/eispapers1/15)
