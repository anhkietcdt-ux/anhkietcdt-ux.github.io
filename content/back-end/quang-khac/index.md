---
title: "Photolithography – in hình mạch lên wafer"
date: 2026-12-20
tags: [quang khắc, photolithography, front-end, resist, overlay, bumping]
summary: Quang khắc làm gì trong vòng lặp chế tạo wafer, trình tự một lượt phủ resist - phơi sáng - tráng rửa, độ phân giải theo công thức Rayleigh, các thế hệ nguồn sáng, stepper và scanner, các lỗi CD, lệch tiêu cự, overlay và chỗ quang khắc xuất hiện lại ở back-end (bumping, RDL).
draft: false
---
Trong [vòng đời một con chip](/vong-doi/), chặng chế tạo wafer là chuỗi các vòng lặp: tạo một lớp vật liệu, **in hình lên lớp đó**, khắc bỏ phần thừa, pha tạp, mài phẳng, rồi lại tạo lớp mới. Bước "in hình" là **quang khắc** (photolithography): dùng ánh sáng chiếu qua một tấm mask để chép hình mạch lên lớp nhựa cảm quang (photoresist, gọi tắt là resist) phủ trên wafer.

![Quang khắc trong vòng lặp chế tạo wafer](h0-vong-lap-fab.svg)

Bài này viết cho kỹ sư hiện trường ở mảng back-end. Mình không có manual nào về máy quang khắc; nội dung lấy từ giáo trình đại học, trang kỹ thuật công khai và bài báo ngành. Mục đích là hiểu đủ để đọc được tài liệu, nói chuyện được với kỹ sư fab, và nhận ra quang khắc khi nó xuất hiện lại ở back-end (bumping, RDL).

## 1. Một lượt quang khắc gồm những bước nào

![Trình tự một lượt quang khắc](h1-cac-buoc.svg)

| Bước | Làm gì | Vì sao cần |
|---|---|---|
| Làm sạch, sấy khô | Rửa và nung wafer để đuổi hơi ẩm trên bề mặt | Hơi ẩm làm resist bám kém. Một quy trình mẫu của phòng sạch đại học nung 120 °C ít nhất 10 phút |
| Phủ chất bám dính | Phủ một lớp chất tăng bám dính (thường là HMDS) | Giúp resist bám chắc vào bề mặt oxit |
| Phủ resist | Nhỏ resist rồi quay nhanh để trải thành màng đều | Tốc độ và thời gian quay quyết định độ dày. Giáo trình nêu dải tốc độ thường gặp 1.000–10.000 vòng/phút |
| Soft bake | Nung nhẹ | Đuổi phần lớn dung môi còn lại trong màng, giảm ứng suất |
| Căn chỉnh và phơi sáng | Căn wafer theo dấu căn chỉnh của lớp trước, rồi chiếu sáng qua mask | Chép hình mạch lên resist, đúng vị trí so với lớp bên dưới |
| PEB (post-exposure bake) | Nung sau phơi sáng | Với resist khuếch đại hóa học, nhiệt thúc đẩy phản ứng do axit sinh ra khi chiếu sáng; một phân tử axit xúc tác được nhiều phản ứng, nên tín hiệu được "khuếch đại" |
| Tráng rửa (develop) | Nhúng hoặc phun dung dịch developer rồi rửa nước | Hòa tan phần resist cần bỏ, để lộ hình |
| Hard bake | Nung cứng | Làm resist ổn định, chịu được bước khắc hoặc cấy ion sau đó |
| Kiểm tra | Đo CD, overlay, soi khuyết tật | Quyết định cho đi tiếp hay làm lại |

Đặc điểm quan trọng nhất của quang khắc là **làm lại được**. Nếu phát hiện lỗi trước khi khắc, chỉ cần bóc resist và làm lại từ đầu. Một bài giảng của chương trình NPTEL (Ấn Độ) nhấn mạnh: lỗi để lọt sang bước khắc thì gần như không cứu được. Vì vậy trạm kiểm tra sau tráng rửa là chốt chặn quan trọng.

## 2. Nguyên lý: resist và mask

![Resist dương và resist âm](h2-duong-am.svg)

Resist là một lớp polymer thay đổi độ tan khi bị chiếu sáng:

| Loại | Vùng bị chiếu | Kết quả sau tráng rửa |
|---|---|---|
| Resist dương (positive) | Trở nên dễ tan | Hình trên resist giống hình trong suốt trên mask |
| Resist âm (negative) | Đóng rắn, khó tan | Hình trên resist là phần ngược lại |

Mask (ở máy chiếu thu nhỏ gọi là **reticle**) là tấm thạch anh có lớp crôm chắn sáng theo hình mạch. Sau khi có hình resist, wafer đi sang khắc hoặc cấy ion: chỗ resist che thì được bảo vệ, chỗ hở thì bị tác động. Cuối cùng resist được bóc đi.

## 3. Độ phân giải: công thức Rayleigh

![Máy phơi sáng chiếu thu nhỏ](h3-quang-hoc.svg)

Kích thước nhỏ nhất in được (CD, critical dimension) được ước lượng bằng:

**CD = k1 · λ / NA**

| Đại lượng | Ý nghĩa | Ghi chú |
|---|---|---|
| λ | Bước sóng ánh sáng | Bước sóng càng ngắn, nét càng nhỏ |
| NA | Khẩu độ số của ống kính, NA = n·sin α | Ống kính "gom" được càng rộng góc thì NA càng lớn; n là chiết suất môi trường giữa ống kính và wafer |
| k1 | Hệ số phụ thuộc quy trình (resist, kiểu chiếu sáng, mask…) | Một hãng thiết bị quang khắc ghi giới hạn vật lý của k1 là 0,25 |
| DOF | Độ sâu tiêu cự, DOF = k2 · λ / NA² | Tăng NA để in nét nhỏ thì DOF hẹp lại rất nhanh (tỉ lệ với 1/NA²) |

Hệ quả thực tế: muốn in nét nhỏ thì phải chấp nhận **DOF mỏng**, nghĩa là wafer phải rất phẳng và resist phải rất đều. Đây là lý do có bước CMP mài phẳng trong vòng lặp.

## 4. Các thế hệ nguồn sáng

![Bước sóng nguồn sáng qua các thế hệ](h4-buoc-song.svg)

| Nguồn sáng | Bước sóng | Ghi chú |
|---|---|---|
| g-line (đèn thủy ngân) | 436 nm | Thế hệ cũ; còn gặp ở stepper đóng gói chạy cả dải g-h-i |
| i-line (đèn thủy ngân) | 365 nm | Dùng ở stepper và mask aligner trong đóng gói tiên tiến (mục 8.2) |
| KrF (laser excimer) | 248 nm | Thế hệ DUV đầu tiên dùng laser |
| ArF (laser excimer) | 193 nm | Ống kính khô đạt NA khoảng 0,93 |
| ArF nhúng nước (immersion) | 193 nm | Lớp nước giữa ống kính và wafer nâng NA từ 0,93 lên 1,35; là máy chủ lực ở các nút tiên tiến từ khoảng 2006 |
| EUV | 13,5 nm | Không khí hấp thụ bước sóng này nên phải chạy trong chân không; không dùng thấu kính mà dùng gương nhiều lớp. NA 0,33, thế hệ "high-NA" lên 0,55 |

Theo một bài trên IEEE Spectrum, field của máy EUV hiện tại là 26 × 33 mm, còn máy high-NA chỉ còn khoảng một nửa (26 × 16,5 mm). Field nhỏ hơn ảnh hưởng tới thiết kế chip lớn.

## 5. Stepper và scanner

![Stepper và scanner](h5-stepper-scanner.svg)

| | Stepper | Scanner (step-and-scan) |
|---|---|---|
| Cách phơi sáng | Chiếu cả field một lần, rồi bước sang field kế tiếp | Chỉ một khe sáng hẹp chiếu qua mask; reticle và wafer cùng chạy để quét hết field |
| Ống kính | Phải phủ được cả field | Chỉ cần phủ chiều dài khe, nên cùng ống kính in được field lớn hơn |
| Khó ở đâu | Ống kính lớn, khó làm hoàn hảo | Hai bàn (reticle và wafer) phải đồng bộ cực chính xác |
| Hay gặp ở | Quang khắc trong đóng gói tiên tiến (mục 8.2) | Các máy DUV nhúng nước và EUV ở fab tiên tiến |

Ngoài máy chiếu thu nhỏ còn có **mask aligner**: mask áp sát hoặc gần sát wafer, chiếu tỷ lệ 1:1. Rẻ, đơn giản, nhưng độ phân giải thấp và mask dễ bẩn do tiếp xúc. Mask aligner vẫn được dùng nhiều ở MEMS, phòng thí nghiệm và một phần ở đóng gói (mục 8).

## 6. Hai khái niệm đo: CD và overlay

- **CD:** bề rộng thật của nét sau tráng rửa (hoặc sau khắc), đo bằng CD-SEM hay thiết bị quang học. CD lệch đích nghĩa là liều sáng, tiêu cự, nhiệt độ bake hoặc developer có vấn đề.
- **Overlay:** độ lệch vị trí giữa lớp vừa in và lớp bên dưới. Đo trên các dấu overlay riêng in kèm mỗi lớp. Nét càng nhỏ thì sai số overlay cho phép càng chặt.
- **BARC (bottom anti-reflective coating):** lớp chống phản xạ phủ dưới resist. Ánh sáng phản xạ từ nền giao thoa với tia tới trong resist tạo **sóng đứng**: cường độ dao động từ 0 tới gấp đôi theo chiều sâu, làm thành resist gợn sóng và CD dao động. BARC hấp thụ tia phản xạ để giảm hiện tượng này.

![Sóng đứng và BARC](h6-song-dung.svg)

## 7. Lỗi thường gặp

![CD, lệch tiêu cự và overlay](h7-loi-do.svg)

Bảng dưới là các nhóm lỗi kinh điển, viết theo nguyên lý; nguyên nhân cụ thể phải xác định bằng dữ liệu của từng fab.

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng kiểm tra |
|---|---|---|---|
| CD lệch đều toàn wafer | CD đo được cao hoặc thấp hơn đích ở mọi điểm | Liều sáng sai (đèn yếu, hiệu chuẩn liều sai); nhiệt độ hot plate soft bake hoặc PEB lệch; developer sai nồng độ, nhiệt độ, thời gian; độ dày resist đổi | Đo cường độ nguồn sáng; kiểm nhiệt độ từng hot plate; kiểm developer; đo độ dày resist |
| Lệch tiêu cự cục bộ | Một vùng nhỏ có thành dốc, đỉnh tròn, CD lệch | Hạt bụi dưới mặt sau wafer hoặc trên bàn hút làm wafer gồ lên; wafer cong | Soi bàn hút và mặt sau wafer; vệ sinh bàn; đo độ phẳng wafer |
| Lệch tiêu cự toàn wafer | Thành dốc ở mọi nơi | Cài đặt tiêu cự hoặc cảm biến độ cao trôi | Chạy wafer thử ma trận tiêu cự – liều |
| Overlay lệch | Hình lớp mới lệch so với lớp dưới, có thể theo một hướng hoặc xoay, phóng to | Đọc sai dấu căn chỉnh; wafer giãn nở hoặc cong; nhiệt độ buồng máy dao động | Xem dữ liệu overlay theo vị trí: lệch đều, xoay hay phóng to chỉ ra nguyên nhân khác nhau |
| Resist bong | Hình resist trôi, bong ở mép | Sấy chưa đủ, thiếu chất bám dính, độ ẩm cao | Kiểm bước sấy và phủ chất bám dính, độ ẩm phòng |
| Sóng đứng | Thành resist gợn sóng dưới SEM | Phản xạ từ nền; thiếu BARC hoặc BARC sai độ dày | Kiểm BARC |
| Cặn resist ở đáy rãnh | Đáy rãnh chưa sạch | Thiếu liều, tráng rửa chưa đủ | Thử tăng liều hoặc thời gian theo quy trình đã duyệt |
| Hạt, bọt, vệt quay | Đốm, vệt hình sao chổi trên màng resist | Bụi; bọt khí trong resist từ bơm hoặc lọc; nhỏ resist không đều | Kiểm bơm, lọc, đường cấp resist; độ sạch buồng phủ |
| Gờ mép wafer dày | Resist dày ở mép wafer | Hiệu ứng quay ly tâm, bước rửa mép không đạt | Kiểm vòi rửa mép |

!!! warning "Vì sao quang khắc khó troubleshoot"
    Một lỗi CD có thể đến từ máy phủ (độ dày), hot plate (nhiệt độ), máy phơi sáng (liều, tiêu cự), developer hay chính lớp bên dưới. Phải tách từng biến: dùng wafer thử, ma trận tiêu cự – liều, và so dữ liệu theo từng hot plate, từng buồng phủ. Đổi nhiều biến cùng lúc là mất dấu nguyên nhân.

## 8. Liên hệ với thiết bị và công việc của FSE

### 8.1 Thiết bị trong vùng quang khắc

| Thiết bị | Vai trò | FSE cần để ý |
|---|---|---|
| Track (phủ – tráng rửa) | Robot chuyển wafer giữa các module: phủ chất bám dính, phủ resist, hot plate, chill plate, tráng rửa | Nhiệt độ và độ đều của từng hot plate; tốc độ quay; bơm và lọc resist; hút xả ở cốc quay |
| Máy phơi sáng (stepper, scanner, mask aligner) | Căn chỉnh và chiếu sáng | Cường độ nguồn sáng (đèn thủy ngân yếu dần theo giờ chạy); độ sạch bàn hút; buồng điều nhiệt |
| Thiết bị đo | Đo CD, overlay, độ dày, soi khuyết tật | Hiệu chuẩn định kỳ bằng mẫu chuẩn |
| Hệ phụ trợ | Điều hòa nhiệt độ, độ ẩm; chống rung; cấp hóa chất; hút xả | Nhiệt độ, độ ẩm dao động làm đổi CD và overlay; rung làm mờ hình |

Vùng quang khắc thường dùng đèn chiếu sáng đã lọc bỏ phần bước sóng ngắn (nhìn thấy màu vàng) để resist không bị phơi sáng ngoài ý muốn. Giáo trình NPTEL cũng lưu ý vùng quang khắc cần sạch hơn phần còn lại của fab, vì một hạt bụi lúc phơi sáng gần như chắc chắn làm hỏng die.

Ở máy mask aligner dùng đèn thủy ngân, thời gian phơi sáng thường được tính bằng **liều cần (mJ/cm²) chia cho cường độ đèn đo được (mW/cm²)**. Đèn yếu đi mà không đo lại cường độ thì liều thực tế thiếu, CD lệch. Đo cường độ bằng đầu đo (radiometer) theo lịch là việc bảo dưỡng cơ bản.

### 8.2 Quang khắc ở back-end: bumping, RDL, đóng gói mức wafer

Ở line back-end flip chip, die đến với mình đã có bump. Những bump đó được tạo ở chặng **bumping** cuối fab hoặc ở nhà máy đóng gói mức wafer, và bumping dùng chính quang khắc: phủ resist dày, mở lỗ tại pad, mạ đồng hoặc hàn vào lỗ, rồi bóc resist. Lớp dây phân bố lại (RDL) trong fan-out cũng in bằng quang khắc.

Theo một bài trên Semiconductor Engineering (2019), trích các hãng thiết bị và một công ty phân tích thị trường:

- Đóng gói dùng mask aligner, stepper và cả máy ghi trực tiếp bằng laser (không cần mask). Stepper chiếm khoảng 85% lượng máy quang khắc mới mua cho đóng gói.
- Mask aligner giới hạn khoảng 3 µm line/space trong sản xuất. Stepper đóng gói đạt 1 µm khi chỉ dùng i-line, trên 2 µm khi dùng dải g-h-i.
- Fan-out mật độ cao phổ biến ở 5/5 µm line/space; có dòng 2/2 µm và 3/3 µm sản lượng nhỏ.
- Bumping và resist dày cần cường độ cao, thời gian chiếu dài và DOF lớn để in được lỗ sâu (tỉ lệ cao/rộng lớn) – đây là chỗ mask aligner có lợi thế.
- Cong vênh wafer tái cấu trúc và **die shift** (die xê dịch so với vị trí thiết kế) là thách thức chính: die xê dịch ngẫu nhiên thì căn chỉnh toàn cục không bù được.

So với fab tiên tiến (nét vài chục nm), quang khắc ở đóng gói làm việc ở thang micromet nhưng gặp lại các vấn đề quen thuộc với dân back-end: wafer cong, vật liệu hữu cơ, resist dày. Hiểu nguyên lý ở bài này giúp đọc được báo cáo lỗi bump (bump thiếu, lệch, sai chiều cao) khi truy ngược về nhà cung cấp wafer.

!!! note "Đọc thêm"
    - [Vòng đời một con chip – Việt Nam đang ở đâu](/vong-doi/)
    - [Kính hiển vi trên line](/back-end/microscope/) – soi ngoại quan, cùng họ kiến thức quang học (độ phóng đại, NA, độ sâu trường ảnh)
    - [Wafer Bumping](/back-end/bumping/) – các bước tạo bump trên wafer, dùng quang khắc resist dày
    - [Flip Chip Mounter](/back-end/flip-chip-mounter/) – nơi die có bump được gắn lên substrate

## Tài liệu tham khảo

- Georgia Tech IMS, [Photolithography process (quy trình mẫu)](https://sums.gatech.edu/articles/ProPhoto)
- NPTEL, [Photolithography – các bước chuẩn bị wafer và phủ resist (PDF)](https://archive.nptel.ac.in/content/storage2/courses/103105065/M11l12.pdf)
- NPTEL, [Introduction to Microelectronic Fabrication – Lithography: Stepper vs. Scanner](https://archive.nptel.ac.in/content/storage2/courses/103106075/Courses/2_8.html)
- BYU Cleanroom, [Photoresist Photolithography Process](https://www.cleanroom.byu.edu/SOP_05PR)
- ASML, [The Rayleigh criterion for resolution](https://www.asml.com/en/technology/lithography-principles/rayleigh-criterion)
- ASML, [Lenses & mirrors](https://www.asml.com/technology/lithography-principles/lenses-and-mirrors)
- TU Wien, [Resolution and depth of focus (luận án H. Kirchauer)](https://www.iue.tuwien.ac.at/phd/kirchauer/node16.html)
- TU Wien, [Post-exposure bake của resist khuếch đại hóa học](https://www.iue.tuwien.ac.at/phd/kirchauer/node70.html)
- Uni Kiel, [Lithography: resolution and light sources](https://www.tf.uni-kiel.de/matwis/amat/elmat_en/kap_6/advanced/t6_6_2.html)
- IEEE Spectrum, [This Machine Could Keep Moore's Law on Track](https://spectrum.ieee.org/high-na-euv)
- Google Patents, [US7070911 – Structure and method for reducing standing waves in a photoresist](https://patents.google.com/patent/US7070911)
- Semiconductor Engineering, [Lithography Challenges For Fan-out](https://semiengineering.com/lithography-challenges-for-fan-out)
