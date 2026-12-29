---
title: "Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL"
date: 2026-12-28
tags: [failure analysis, độ tin cậy, qualification, preconditioning, MSL, temperature cycling, HAST, THB, HTSL, JEDEC, FSE]
summary: Phần lớn mẫu hỏng gửi tới phòng FA đến từ các phép thử độ tin cậy, không phải từ hiện trường. Mỗi phép thử ép một kiểu lão hóa riêng, nên biết unit hỏng ở phép thử nào, ở lần đọc nào là đã khoanh được một nửa nguyên nhân. Bài này đi qua preconditioning, chu kỳ nhiệt, nhóm thử ẩm (THB, HAST, autoclave) và lưu trữ nhiệt độ cao, cách đọc mẫu hỏng của từng phép thử, những lỗi do chính phép thử gây ra, và việc FSE cần làm khi line của khách đang chạy lô qualification.
draft: false
---
Một lô qualification sau khi đổi vật liệu hay đổi máy thường chạy vài tuần trong buồng thử. Nếu có unit hỏng, nó về phòng FA kèm một dòng ngắn: "fail sau TC 500 chu kỳ" hay "fail bHAST 96 h". Dòng đó nói được rất nhiều. Phép thử nào cũng ép package lão hóa theo một hướng nhất định: chu kỳ nhiệt làm mỏi, thử ẩm làm ăn mòn, lưu trữ nhiệt độ cao làm phản ứng kim loại chạy nhanh. Đọc đúng dòng đó thì người làm FA biết nên tìm gì trước, và người làm line biết nên xem lại công đoạn nào.

Bài này là phần nối giữa hai bài trước trong chuyên đề Failure Analysis. Bài [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/) đi từ cơ chế sang phép thử làm lộ ra nó. Bài này đi theo chiều ngược lại: cầm một unit hỏng ở phép thử X, nên nghi cơ chế nào, kiểm tra gì để loại trừ. Các kỹ thuật soi mẫu không phá hủy (curve trace, X-ray, CSAM) có trong bài [FA không phá hủy](/chat-luong/fa-khong-pha-huy/).

Bài chỉ tóm ý các tiêu chuẩn JEDEC qua trang mô tả công khai và tài liệu của các hãng. Điều kiện chính xác cho một sản phẩm luôn lấy theo bản tiêu chuẩn hiện hành và kế hoạch qualification đã thống nhất với khách.

## 1. Mẫu hỏng đến từ đâu: kế hoạch qualification

Với IC thương mại, khung phổ biến là JESD47 (Stress-Test-Driven Qualification of Integrated Circuits). Theo trang mô tả, bản hiện hành là bản L, phát hành 12/2022. JESD47 đặt ra bộ phép thử tối thiểu để qualify một sản phẩm mới, một sản phẩm trong cùng họ, hoặc một **thay đổi quy trình**. Nó không nhắm tới ứng dụng khắc nghiệt như quân sự hay ô tô dưới nắp capo; ô tô có bộ AEC-Q100 riêng.

![Luồng mẫu qua một kế hoạch qualification](d0-luong-qual.svg)

Một kế hoạch điển hình chia mẫu thành nhiều nhóm, mỗi nhóm chịu một phép thử, có đo điện trước và sau. Bảng tóm tắt qualification công khai của một hãng chip cho thấy cách làm này khá rõ:

| Phép thử | Điều kiện trong ví dụ đã công bố | Mẫu | Kết quả |
|---|---|---|---|
| Preconditioning | MSL 3, reflow 3 lần | 231 unit × 3 lô | 0 hỏng / 693 |
| Biased HAST | 130 °C / 85 %RH, 96 h | 77 × 3 lô | 0 / 231 |
| Temperature cycling | −55 đến 125 °C, 1000 chu kỳ | 77 × 3 lô | 0 / 231 |
| HTSL | 150 °C, 500 h | 77 × 3 lô | 0 / 231 |
| HTOL | Tj = 125 °C, 1000 h | 77 × 3 lô | 0 / 231 |

Con số "77 unit mỗi lô, 3 lô, không hỏng" xuất hiện ở nhiều tài liệu. Một bài trình bày của NASA tại hội thảo NEPP 2023 tóm yêu cầu HTOL theo JESD47 (bản I) đúng như vậy: 3 lô × 77 unit, 1000 giờ, không hỏng, và cũng lưu ý rằng qua được thời lượng đó **không có nghĩa là đã chứng minh tuổi thọ** ở một điều kiện dùng cụ thể. Qualification là phép thử "đạt hay không đạt" trên một mẫu nhỏ. Vì chấp nhận 0 hỏng, chỉ một unit hỏng cũng đủ chặn cả kế hoạch, và unit đó sẽ được phân tích rất kỹ.

Ba điểm từ hình trên cần nhớ khi đọc mẫu hỏng:

- **Phần lớn phép thử package bắt đầu bằng preconditioning.** Một báo cáo dữ liệu độ tin cậy công khai ghi rõ HAST, chu kỳ nhiệt và va đập nhiệt đều đi qua preconditioning theo J-STD-020 trước. Unit hỏng ở TC thực ra đã chịu cả hai.
- **Có đo điện ở T0 và sau preconditioning.** Unit hỏng ngay sau preconditioning thì vấn đề nằm ở hút ẩm và reflow, chưa liên quan tới phép thử sau.
- **Có lần đọc giữa chừng.** Hỏng ở 200 chu kỳ khác hẳn hỏng ở 1000 chu kỳ (mục 3).

HTOL (chạy có điện ở nhiệt độ cao) và ELFR là phép thử nhắm vào die và mạch nhiều hơn package. Hai phép thử này dự kiến được nói trong bài về burn-in.

## 2. Preconditioning: tái hiện cú sốc khi hàn lên bo

Preconditioning (JESD22-A113) mô phỏng những gì package gặp từ lúc rời nhà máy tới lúc nằm trên bo: vận chuyển, để ngoài túi chống ẩm một thời gian, rồi qua [lò reflow](/back-end/reflow-oven/). Nó không phải phép thử để "đạt" riêng. Nó là bước chuẩn bị để các phép thử sau được làm trên một package đã chịu đúng những gì khách hàng sẽ làm với nó.

![Các bước preconditioning và lượng ẩm trong package (định tính)](d1-preconditioning.svg)

Trình tự hay gặp trong tài liệu công khai:

1. **(Tùy chọn) vài chu kỳ nhiệt** mô phỏng vận chuyển. Ví dụ đã công bố của một nhà sản xuất bộ nhớ: 5 chu kỳ −65/150 °C.
2. **Bake** cho package khô hoàn toàn, ví dụ 125 °C trong 24 giờ.
3. **Soak** trong buồng ẩm theo cấp MSL của sản phẩm.
4. **Reflow ba lần** ở profile nhiệt theo J-STD-020.
5. Đo điện, ngoại quan, CSAM để so với T0.

Mức soak theo cấp MSL, tóm từ một application note công khai về độ nhạy ẩm:

| Cấp MSL | Floor life (≤ 30 °C / 60 %RH; MSL 1: ≤ 30 °C / 85 %RH) | Soak trong preconditioning |
|---|---|---|
| 1 | Không giới hạn | 168 h ở 85 °C / 85 %RH |
| 2 | 1 năm | 168 h ở 85 °C / 60 %RH |
| 2a | 4 tuần | 696 h ở 30 °C / 60 %RH |
| 3 | 168 h | 192 h ở 30 °C / 60 %RH |
| 4 | 72 h | 96 h ở 30 °C / 60 %RH |
| 5 | 48 h | 72 h ở 30 °C / 60 %RH |
| 5a | 24 h | 48 h ở 30 °C / 60 %RH (theo bảng của J-STD-020E; app note nói trên ghi 72 h) |

Thời gian soak của MSL 3 (192 h) dài hơn floor life (168 h). Phần chênh 24 h là thời gian phơi ẩm mặc định ở phía nhà sản xuất (Manufacturer's Exposure Time, MET), một thuật ngữ có định nghĩa riêng trong J-STD-020; theo ghi chú bảng MSL của tiêu chuẩn, thời gian soak chuẩn đã gồm 24 h này. Các trường hợp khác (MET dài hơn, soak tăng tốc) xem bản tiêu chuẩn. Cách hiểu đúng các con số này, cách bảo quản và nướng lại linh kiện nhạy ẩm sẽ nằm trong một bài riêng về MSL và dry pack.

**Hỏng ở preconditioning thường là gì:** hơi ẩm trong keo đúc hóa hơi khi reflow, làm bong mặt tiếp xúc yếu nhất, nặng thì nứt ra ngoài (popcorn). CSAM so với ảnh T0 là cách xem nhanh nhất. Hướng điều tra về line là keo đúc, sấy sau đúc, độ sạch và lớp mạ của khung hay substrate, và cách bảo quản EMC (xem [EMC](/material/emc/), [Molding](/back-end/molding/)). Chi tiết cơ chế ở mục 1 bài [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/).

Một hệ quả quan trọng: tách lớp nhẹ sau preconditioning có thể chưa gây lỗi điện, nhưng nó mở đường cho ẩm và ion ở thử ẩm phía sau, và làm dây bond bị kéo nhiều hơn ở chu kỳ nhiệt. Vì vậy ảnh CSAM sau preconditioning là bằng chứng nền cho mọi ca FA của lô đó.

## 3. Temperature cycling (TC): mỏi do giãn nở không đều

Chu kỳ nhiệt (JESD22-A104) cho package đi qua lại giữa hai mức nhiệt trong buồng khí, có thời gian giữ (dwell) ở mỗi đầu để các lớp kịp cân bằng nhiệt và nhả ứng suất. Silicon, đồng, keo đúc và substrate giãn nở khác nhau, nên mỗi chu kỳ là một lần kéo cắt các mặt tiếp xúc. Cơ chế chủ đạo là **mỏi**.

![Profile chu kỳ nhiệt và những chỗ hay hỏng](d2-chu-ky-nhiet.svg)

Theo bảng tóm tắt công khai của EESemi về JESD22-A104, các điều kiện hay gặp:

| Ký hiệu | Khoảng nhiệt |
|---|---|
| G | −40 đến 125 °C |
| B | −55 đến 125 °C |
| C | −65 đến 150 °C |
| H | −55 đến 150 °C |

Cùng nguồn đó ghi thời gian chuyển từ 1 phút trở xuống, thời gian dwell tổng từ 10 phút trở lên, khuyến nghị 1000 chu kỳ cho qualification; cách làm thường gặp là đọc kết quả giữa chừng ở 200 và 500 chu kỳ. Cần phân biệt với **va đập nhiệt** (thermal shock, JESD22-A106): theo trang tổng hợp phép thử của EESemi, mẫu được chuyển giữa hai mức nhiệt trong dưới 10 giây và chỉ cần giữ trên 2 phút, nên nhiệt độ đổi đột ngột hơn nhiều so với chu kỳ nhiệt.

Bản hướng dẫn dùng vi mạch đóng gói nhựa trong ứng dụng khắc nghiệt (EIA SSB-1, lưu trên trang NASA NEPP) liệt kê những gì chu kỳ nhiệt làm lộ ra: nứt die, nứt passivation, ngắn và hở trên die, rỗ trong keo dán die, nứt package, nứt nền dưới pad bond (cratering), IMC quá dày ở mối bond và mối hàn kém.

**Đọc kết quả theo lần đọc.** Mỏi tích lũy theo số chu kỳ, nên thời điểm hỏng cũng là manh mối:

- **Hỏng sớm (ví dụ ở lần đọc 200 chu kỳ):** thường có khuyết tật sẵn từ trước: vết mẻ cạnh die, vết nứt nhỏ do kim đẩy, tách lớp từ preconditioning, mối bond yếu. Chu kỳ nhiệt chỉ làm nó lan nhanh.
- **Hỏng muộn, nhiều unit cùng kiểu:** nghi vấn đề thiết kế hoặc vật liệu (keo đúc có CTE không hợp, keo dán die quá cứng), ít khi do một máy lệch thông số.
- **Hỏng ngắt quãng:** vết nứt có thể khép lại ở nhiệt độ phòng và chỉ hở khi nóng hoặc lạnh. Phòng FA thường đo lại ở nhiệt độ cao, thấp trước khi kết luận "không tái hiện được".

**Hệ số gia tốc chỉ là ước lượng.** Mô hình Coffin–Manson ước lượng hệ số gia tốc AF = (ΔT thử / ΔT dùng)^m. Tài liệu EIA SSB-1 nói trên cho m khoảng 1–3 với mỏi kim loại dẻo, 3–5 với hợp kim kim loại trong IC, 6–8 với nứt giòn. Ví dụ minh họa: thử điều kiện G (ΔT = 165 °C), giả định ngoài thực tế ΔT = 50 °C mỗi chu kỳ và m = 3, thì AF ≈ (165/50)³ ≈ 36. Với m = 5, AF ≈ 390. Chỉ đổi số mũ mà kết quả lệch hơn mười lần, nên không ai dùng 1000 chu kỳ để "tính ra" tuổi thọ chính xác. Nó chỉ dùng để so sánh và để đạt chuẩn.

Lưu ý: TC ở mức linh kiện (package nằm rời) khác TC ở mức bo (package đã hàn lên bo, đo chuỗi daisy chain). Mỏi mối hàn BGA, QFN chủ yếu lộ ra ở TC mức bo. Đó là phạm vi riêng, JESD47 không bao gồm (độ tin cậy mức hai thuộc JEP150).

## 4. Nhóm thử ẩm: THB, bHAST, uHAST, autoclave

Keo đúc epoxy không kín tuyệt đối. Thử ẩm đẩy hơi nước thấm qua keo và dọc theo mặt tiếp xúc giữa keo với chân kim loại, tới bề mặt die và mối bond. Khi có điện áp, hơi ẩm và ion tạo thành một "pin điện hóa" nhỏ, và kim loại bị ăn mòn. Các phép thử khác nhau ở ba núm vặn: nhiệt độ, độ ẩm, có điện áp hay không.

![Vị trí của các phép thử trên bản đồ nhiệt độ – độ ẩm](d3-ban-do-dieu-kien.svg)

| Phép thử | Tiêu chuẩn | Điều kiện trong nguồn công khai | Điện áp |
|---|---|---|---|
| THB (85/85) | JESD22-A101 | 85 °C / 85 %RH, 1000 h | Có |
| Biased HAST | JESD22-A110 | 130 °C / 85 %RH, 96 h; hoặc 110 °C / 85 %RH, 264 h | Có |
| Unbiased HAST | JESD22-A118 | Ví dụ đã công bố: 130 °C / 85 %RH, 96 h | Không |
| Autoclave (PCT) | JESD22-A102 | 121 °C / 100 %RH, khoảng 2 atm; EESemi ghi 168 h, thời lượng thực tế theo kế hoạch qualification | Không |

HAST là bản "nén thời gian" của THB: trang mô tả JESD22-A110 nói nó thường kích hoạt cùng cơ chế hỏng như thử 85/85, nhờ nhiệt độ và áp suất cao hơn. Hai mức 130 °C / 96 h và 110 °C / 264 h là hai điều kiện trong bảng của JESD22-A110 (bản B), cùng độ ẩm 85 ± 5 %RH. Một báo cáo dữ liệu độ tin cậy công khai giả định HAST ở 130 °C nhanh khoảng 20 lần so với 85 °C; đó là giả định của báo cáo đó, không phải hằng số.

**Có điện áp hay không thì nghi khác nhau:**

- **Chỉ hỏng ở bHAST hoặc THB, uHAST đạt:** điện áp là yếu tố quyết định. Nghi ăn mòn điện hóa: ion halogen bị kéo về pad mang điện áp dương, ăn mòn IMC ở ball bond dây đồng, hoặc di trú kim loại giữa hai đường dẫn gần nhau. Kiểm tra xem các unit hỏng có cùng rơi vào chân nguồn dương không (mục 3 bài [cơ chế hỏng](/chat-luong/fa-co-che-hong/)).
- **Hỏng ở uHAST hoặc autoclave:** cơ chế không cần điện áp, như ăn mòn kiểu galvanic giữa hai kim loại khác nhau, phồng hoặc tách lớp do ẩm. Trang mô tả JESD22-A118 nói rõ việc bỏ điện áp là để lộ ra những cơ chế mà điện áp có thể che mất.
- **Hỏng ở cả hai:** nghi đường thấm ẩm: tách lớp có sẵn từ preconditioning, keo đúc lô đó hút ẩm nhiều hơn, khe giữa keo và chân.

**Vì sao điện áp lại "nhẹ tay".** Tài liệu EIA SSB-1 lưu ý: khi chip tự tỏa nhiệt, bề mặt die nóng hơn buồng thử, độ ẩm tương đối tại die giảm, và gia tốc giảm theo. Suy ra: bias trong thử ẩm nên bố trí sao cho chip tự tỏa nhiệt ít. Mục đích là có điện trường giữa các đường dẫn, không phải cho chip chạy hết tải.

**Không phải package nào cũng hợp autoclave.** Một trang hỏi đáp về qualification của một hãng chip ghi rằng autoclave không được khuyến nghị cho BGA và WCSP, và THB được khuyến nghị cho BGA có substrate. Trang đó không nêu lý do chi tiết. Điều cần nhớ là kiểu package quyết định chọn phép thử ẩm nào, nên khi đọc kế hoạch qualification của BGA mà thấy autoclave thì nên hỏi lại.

**Thời gian từ lúc lấy ra tới lúc đo.** Ẩm thoát ra dần sau khi unit rời buồng thử, và một số lỗi rò liên quan tới ẩm có thể biến mất. Bản JESD22-A110B lưu công khai yêu cầu đo điện không muộn hơn 48 giờ sau khi kết thúc hạ nhiệt (cho phép giữ mẫu trong túi chống ẩm không có gói hút ẩm để làm chậm đồng hồ này), và một báo cáo qualification dây đồng đã công bố cũng ghi hạn 48 giờ sau bHAST. Unit nằm chờ quá hạn rồi mới đo "đạt" chưa chắc là đạt.

## 5. HTSL: nung khô cho các phản ứng chạy nhanh

Lưu trữ nhiệt độ cao (High Temperature Storage Life, JESD22-A103) đơn giản nhất: để package trong lò ở nhiệt độ cao, không điện áp, không ẩm. Theo các nguồn công khai, điều kiện hay gặp là 150 °C trong 1000 h; có kế hoạch dùng 150 °C 500 h hoặc nhiệt độ cao hơn (một báo cáo dữ liệu độ tin cậy liệt kê lô nung ở 125, 150 và 175 °C).

Điều HTSL làm lộ ra là những phản ứng chạy theo nhiệt độ:

- **Liên kim ở mối bond lớn lên.** Với dây vàng trên pad nhôm, IMC Au–Al phát triển và để lại rỗ Kirkendall, điện trở tăng rồi hở. Một white paper về dây đồng so sánh: sau 2016 giờ ở 150 °C, IMC Cu–Al có lớn lên nhưng lớp nhôm chưa bị tiêu thụ hết, mối nối vẫn chắc, ít rỗ; còn ở mối bond vàng–nhôm nung cũng ở 150 °C (chú thích hình ghi 2016 và 554 giờ, không nói rõ mẫu vàng nung bao lâu), IMC đã tiêu thụ hết bề dày pad nhôm và để lại rỗ lớn.
- **Keo đúc già hóa.** Nhựa và chất chống cháy bị phân hủy dần, có thể giải phóng halogen, rồi gây ăn mòn khi gặp ẩm ở phép thử khác.
- **Lưu giữ dữ liệu** của bộ nhớ không bay hơi (phần này thuộc die).

Mô hình gia tốc thường dùng là Arrhenius. Tài liệu EIA SSB-1 cảnh báo chỉ cần năng lượng kích hoạt lệch 0,05 eV là thời gian tới hỏng ước lượng đã thay đổi đáng kể. Con số "tương đương bao nhiêu năm" từ HTSL vì vậy cũng chỉ là ước lượng.

**Đọc mẫu hỏng HTSL:** hỏng hở mạch hoặc điện trở tăng ở nhiều chân, hướng FA thường là cắt lớp mối bond, xem IMC và rỗ. Khi đó câu hỏi cho line là chất lượng mối bond ban đầu: IMC phủ có đều không, pad có sạch không, thông số bond có lệch không. Mối bond ban đầu phủ IMC kém thì già hóa nhanh hơn hẳn.

## 6. Mẫu hỏng ở phép thử nào thì nghi gì

| Hỏng ở | Dấu hiệu hay gặp | Nghi trước | FA thường làm tiếp | Xem lại ở line |
|---|---|---|---|---|
| Sau preconditioning | Rò, hở; CSAM thấy vùng tách lớp mới so với T0 | Hút ẩm + reflow, popcorn | CSAM hai mặt, cắt lớp tại vùng tách | Molding, sấy sau đúc, bảo quản EMC, bề mặt khung/substrate |
| TC, lần đọc sớm | Hở một vài chân, đôi khi ngắt quãng | Khuyết tật có sẵn lan ra: nứt die, mối bond yếu | Đo nóng/lạnh, X-ray dây, CSAM, cắt lớp | Back grinding, cắt, die bonder (kim đẩy), wire bond |
| TC, lần đọc muộn, nhiều unit | Hở, điện trở tăng | Mỏi do CTE: heel dây, tách lớp lan rộng, cratering | Cắt lớp tại góc die và chân ngoài cùng | Vật liệu (EMC, keo dán die), thiết kế package |
| bHAST / THB (uHAST đạt) | Rò hoặc hở ở chân mang điện áp dương | Ăn mòn điện hóa, ion halogen, di trú kim loại | Decap, SEM/EDX tìm Cl, Br | EMC (độ sạch ion), nhiễm bẩn ion trong quá trình |
| uHAST / autoclave | Hở, rò, phồng | Ăn mòn không cần điện áp, tách lớp do ẩm | CSAM, decap, EDX | Lớp mạ, EMC, độ bám dính |
| HTSL | Điện trở tăng, hở nhiều chân | IMC lớn, rỗ Kirkendall | Kéo dây/cắt ball, cắt lớp mối bond | Thông số wire bond, độ sạch pad |

Bảng trên chỉ là điểm xuất phát. Kết luận cuối luôn cần đối chiếu với mẫu tốt cùng lô, và nếu được, tái tạo lỗi.

## 7. Khi chính phép thử tạo ra lỗi

Trước khi đổ lỗi cho sản phẩm, người làm FA giỏi luôn hỏi: phép thử có chạy đúng không? Những trường hợp hay gặp:

- **Ẩm và nhiệt quá cao so với vật liệu.** Hơi ẩm làm giảm nhiệt độ chuyển thủy tinh (Tg) hiệu dụng của keo đúc. Trang mô tả JESD22-A118 cảnh báo thử trên Tg có thể tạo hỏng vật liệu không thực tế. Tài liệu EIA SSB-1 khuyên thận trọng khi thử ẩm trên 130 °C vì có thể kích hoạt cơ chế khác.
- **Ngưng tụ trong buồng HAST.** Trang mô tả JESD22-A118 giải thích việc giữ buồng không ngưng tụ là để tránh các lỗi bên ngoài không liên quan, như rò giữa chân hay ăn mòn chân. Một nhà sản xuất buồng thử cũng lưu ý ngưng tụ làm kết quả dao động giữa các lần chạy. Unit hỏng có cặn hoặc gỉ ở chân sau thử ẩm thì nên hỏi lại nhật ký buồng.
- **Board và socket của phép thử.** Board bias dùng nhiều lần cũng bị ăn mòn, socket bị lỏng tiếp xúc. Một "hỏng hở" chỉ xuất hiện ở một vị trí board nhất định là dấu hiệu nên kiểm tra phần cứng thử trước.
- **Đo trễ hoặc đo sai.** Như mục 4: đo quá hạn sau thử ẩm, hoặc đo bằng chương trình khác T0, khiến kết quả không so được.
- **Unit bị tác động sau khi lấy ra.** Rơi, cầm tay không chống tĩnh điện, đo thông mạch thử ở line. Mỗi tác động phải được ghi lại, như nguyên tắc ở bài [FA không phá hủy](/chat-luong/fa-khong-pha-huy/).

## 8. Phần dành cho FSE ở hiện trường

FSE không chạy buồng thử, nhưng thường đứng ngay ở hai đầu của một lô qualification. Đầu vào: lô qual được chạy trên máy của mình sau khi lắp máy mới, nâng cấp, đổi vật liệu hoặc đổi thông số (đó là lý do phải có qualification, xem [Quản lý thay đổi](/chat-luong/quan-ly-thay-doi/)). Đầu ra: khi có unit hỏng, khách hỏi "máy có vấn đề gì không".

**Khi line chuẩn bị chạy lô qualification:**

- Hỏi rõ lô nào là lô qual, chạy trên máy nào, đầu nào, recipe nào, vào ngày nào. Ghi lại cùng phiên bản phần mềm và lịch sử bảo dưỡng gần nhất.
- Lô qual phải chạy ở **điều kiện sản xuất thật**: đúng recipe đã duyệt, không chỉnh tay giữa chừng để "chạy đẹp". Qualification trên một lô được chăm chút quá mức không chứng minh được gì cho hàng loạt.
- Nếu cần chỉnh máy trong lúc chạy lô qual, báo người phụ trách qualification trước và ghi lại. Một thay đổi không ghi lại có thể làm mất giá trị cả lô.
- Lưu dữ liệu máy của lô qual (log thông số, alarm, dữ liệu kiểm tra trong line như SPI, AOI, X-ray, CSAM) lâu hơn mức lưu thông thường. Nếu có hỏng sau sáu tuần, đây là bằng chứng duy nhất.

**Khi nhận tin có unit hỏng:**

1. Hỏi đủ ba thông tin: hỏng ở phép thử nào, ở lần đọc nào, bao nhiêu unit trên tổng số và thuộc lô nào.
2. Tra bảng ở mục 6 để biết công đoạn nào cần xem, và công đoạn nào gần như không liên quan.
3. Đối chiếu unit hỏng với dữ liệu máy: cùng máy, cùng đầu, cùng khoảng thời gian, cùng lô vật liệu? Hỏng tập trung theo một yếu tố máy mới là manh mối, hỏng rải đều thì nghiêng về vật liệu hoặc thiết kế.
4. Lấy ảnh CSAM, X-ray của chính các unit đó từ T0 và sau preconditioning nếu line đã chụp.
5. Không đưa kết luận về máy trước khi có kết quả FA. Chuẩn bị dữ liệu để FA hoặc 8D dùng được (xem [Tư duy 8D](/ghi-chep/tu-duy-8d/)).

**Câu hỏi nên đặt khi đọc báo cáo kết quả qualification:**

| Câu hỏi | Vì sao |
|---|---|
| Unit hỏng đã qua preconditioning chưa, ảnh CSAM sau preconditioning thế nào? | Tách lớp từ preconditioning là gốc của nhiều lỗi ở TC và thử ẩm |
| Hỏng ở lần đọc nào? | Hỏng sớm nghiêng về khuyết tật có sẵn, hỏng muộn nghiêng về vật liệu, thiết kế |
| bHAST hỏng thì uHAST có hỏng không? | Tách cơ chế cần điện áp với cơ chế chỉ cần ẩm |
| Đo điện sau bao lâu kể từ khi lấy ra? | Lỗi liên quan tới ẩm có thể hồi phục khi mẫu khô |
| Board, socket, buồng thử có bất thường không? | Loại trừ lỗi do chính phép thử |
| Mẫu đối chứng (lô cũ, vật liệu cũ) có cùng chạy không? | Chỉ so sánh mới cho biết thay đổi có làm xấu đi không |

!!! note "Đọc thêm"
    - [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
    - [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
    - [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
    - [Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB](/chat-luong/fa-pha-huy/)
    - [Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai](/chat-luong/quan-ly-thay-doi/)
    - [EMC: bảo quản lạnh, rã đông, floor life](/material/emc/) · [CSAM](/back-end/csam/)

## Tài liệu tham khảo

- Document Center, [JESD-47 Stress-Test-Driven Qualification of Integrated Circuits (trang mô tả)](https://www.document-center.com/standards/show/JESD-47)
- JEDEC qua GlobalSpec, [JESD22-A110E.01 Highly Accelerated Temperature and Humidity Stress Test (HAST) (trang mô tả)](https://standards.globalspec.com/std/14626070/jesd22-a110e-01)
- NSWC Crane (SD-18), [JESD22-A110B Highly-Accelerated Temperature and Humidity Stress Test (HAST)](https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/Test%20Methods/JESD22A110B.pdf) (bản cũ; bảng điều kiện, hạn đo điện 48 giờ)
- JEDEC qua GlobalSpec, [JESD22-A118 Accelerated Moisture Resistance – Unbiased HAST (trang mô tả)](https://standards.globalspec.com/std/1307774/jedec-jesd-22-a118)
- Texas Instruments, [Reliability testing](https://www.ti.com/quality-reliability/reliability/testing.html)
- Texas Instruments, [Qualification summary FAQs](https://www.ti.com/support-quality/faqs/qualification-summary-faqs.html)
- Qualcomm, [Part reliability (bảng tóm tắt qualification)](https://docs.qualcomm.com/bundle/publicresource/80-73475-1/topics/part-reliability.md)
- Y. Chen, NASA NEPP ETW 2023, [Statistical Interpretation of Life Test: Comparison between MIL and JEDEC requirements](https://nepp.nasa.gov/workshops/etw2023/talks/15-JUN-THU/1000_Chen_20230009005.pdf)
- GEIA/EIA, lưu tại NASA NEPP, [SSB-1: Guidelines for Using Plastic Encapsulated Microcircuits and Semiconductors in Military, Aerospace and Other Rugged Applications](https://nepp.nasa.gov/docuploads/77082CF9-CD35-4B5F-9CAE5004DE386E64/Guidelines%20for%20using%20PEMs.pdf)
- EESemi, [Industry-Standard Reliability Tests](https://eesemi.com/reltests.htm)
- EESemi, [Temperature Cycle Test (TCT)](https://eesemi.com/TCT.htm)
- Microchip (Microsemi), [Moisture Sensitivity, Application Note 51700045](https://www.microchip.com/content/dam/mchp/documents/FPGA/ApplicationNotes/ApplicationNotes/Microsemi_Moisture_Sensitivity_Application_Note_V5.pdf)
- Analog Devices, [Reliability Data Report R598](https://wcm-cce.cldnet.analog.com/media/en/technical-documentation/reliability-data/r598.pdf)
- Winbond, [Quality and Reliability Report – Package Related Reliability Test Data](https://www.winbond.com/export/sites/winbond/about-winbond/quality-policy/file/Package-Related-Reliability-Test-Data.pdf)
- S. Lee, T. Uehling, L. Higgins, Freescale 2011, [Copper Wire – Analysis, Results and Implementation](https://nxp.com/docs/en/white-paper/MCCUWIREWP.pdf)
- ESPEC, [HAST Compliance Standards: What Engineers Need to Know Before They Test](https://espec.com/na/about/detail/hast-compliance-standards)
- CALCE, University of Maryland, [Explanation of the Stress Tests](https://calce.umd.edu/node/1323)
- IPC/JEDEC qua ANSI Webstore, [J-STD-020E (trang xem trước, mục lục)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+JEDEC+J-STD-020E-2015.pdf)
