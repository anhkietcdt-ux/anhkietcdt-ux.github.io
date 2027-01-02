---
title: "Back Grinding – mài mỏng wafer, dán tape bảo vệ và giảm ứng suất"
date: 2026-12-26
tags: [back grinding, wafer thinning, BG tape, TTV, stress relief, DBG, back-end]
summary: Back grinding mài mặt sau wafer từ khoảng 750 µm xuống độ dày package cần, có khi chỉ vài chục µm. Bài này đi qua chu kỳ máy mài, nguyên lý mài in-feed, mài thô và mài tinh, tape bảo vệ mặt trước, đo độ dày và TTV, giảm ứng suất, cách xử lý wafer rất mỏng (giữ vành, DBG), lỗi thường gặp và những gì FSE ở line chip attach cần kiểm khi nhận wafer đã mài.
draft: false
---
Wafer rời fab dày khoảng 750 µm. Theo Wikipedia, độ dày đó giúp wafer đủ cứng và ít cong vênh trong các bước nhiệt độ cao ở fab. Wafer 300 mm trong một nghiên cứu năm 2022 trên tạp chí Materials được mài từ 775 µm. Package thì cần mỏng hơn nhiều: một trang tổng hợp về back-end cho biết đa số kiểu package cần wafer cuối dày 8–20 mil (khoảng 200–500 µm), còn Wikipedia ghi wafer mài xuống 50–75 µm là phổ biến hiện nay. Một tài liệu kỹ thuật năm 2016 của một nhà sản xuất máy mài nêu chip nhớ dùng trong điện thoại, máy tính bảng đã mài xuống dưới 100 µm, và có trường hợp cần 30 µm hoặc mỏng hơn.

Bước làm mỏng đó là **back grinding** (còn gọi backgrind, wafer thinning): mài mặt sau wafer, mặt không có mạch, trong khi mặt trước được một lớp tape bảo vệ.

![Vị trí của back grinding trong chuỗi](g0-vi-tri.svg)

FSE ở line flip chip không đứng máy mài, nhưng nhận kết quả của nó mỗi ngày: wafer mỏng trên frame trong Wafer Feeder, die mỏng phải tách khỏi băng mà không nứt, mặt sau die có mẻ hay không. Bài này giúp hiểu những thứ đó bắt đầu từ đâu.

## 1. Một chu kỳ back grinding

Mô tả ở mức nguyên lý chung của loại máy, không theo một hãng:

1. **Dán tape bảo vệ** (máy dán riêng, đứng trước máy mài). Tape được dán lên mặt trước có mạch và bump, rồi cắt theo mép wafer.
2. **Nạp wafer.** Robot lấy wafer từ cassette, cầm ở mặt sau chưa dán tape, đưa qua bộ căn tâm.
3. **Đặt lên chuck table.** Wafer úp mặt tape xuống, mặt sau quay lên, được hút chân không trên chuck bằng gốm xốp. Máy mài tự động thường có hai trục mài (thô và tinh) và vài chuck table trên một bàn xoay; một tài liệu thử nghiệm của một nhà sản xuất chạy liên tục 25 wafer trên bốn chuck table của cùng một máy.
4. **Mài thô.** Trục mài thô với đá hạt to bóc phần lớn chiều dày.
5. **Mài tinh.** Trục mài tinh với đá hạt mịn bóc tiếp một lượng nhỏ hơn, xóa lớp hư hại do mài thô để lại.
6. **Giảm ứng suất** (nếu có): bóc thêm vài µm bằng dry polish, CMP hoặc etch.
7. **Rửa và làm khô.** Wafer được rửa bằng nước DI và quay khô.
8. **Dán lên frame và bóc tape bảo vệ.** Wafer mỏng được dán mặt sau lên dicing tape trên ring frame, rồi mới bóc tape bảo vệ ở mặt trước. Một sáng chế về bộ bóc tape mô tả đúng trình tự này cho wafer dày không quá 100 µm.

Một trang tổng hợp về back-end liệt kê các thông số chạy chính của máy mài: tốc độ trục mài, nhiệt độ và lưu lượng nước làm mát trục, nhiệt độ nước DI, độ dày đầu và độ dày cuối của wafer, tốc độ ăn xuống.

## 2. Cấu tạo

![Mài in-feed: cấu tạo và nguyên lý](g1-cau-tao.svg)

| Khối | Bộ phận | Việc nó làm | Hay hỏng hoặc lệch ở đâu |
|---|---|---|---|
| Dán tape | Con lăn dán, dao cắt tape | Dán tape lên mặt trước không bọt khí, cắt theo mép wafer | Bọt khí, tape nhăn, cắt lẹm hoặc thừa mép |
| Nạp, tháo | Cassette, robot, đệm hút | Lấy wafer ra, trả wafer về | Đệm hút mòn, bẩn làm rơi wafer, trầy wafer |
| | Bộ căn tâm | Đưa wafer vào đúng tâm chuck | Lệch tâm làm mài không đều mép |
| Chuck table | Mặt gốm xốp hút chân không | Giữ wafer phẳng theo mặt chuck | Lỗ xốp bị bít, mặt chuck bẩn hoặc mòn không đều |
| | Bàn xoay (index table) | Chuyển chuck qua các vị trí mài | Sai vị trí dừng |
| Trục mài | Trục mài thô, trục mài tinh | Quay đá và ăn xuống theo trục Z | Dòng tải trục cao, ồn bất thường |
| | Đá mài dạng cốc | Vành răng kim cương ở mép đĩa | Mòn, cần dressing sau khi thay đá |
| Đo độ dày | Đầu đo tiếp xúc | Hai đầu chạm mặt chuck và mặt wafer, đo trong lúc mài | Đầu chạm mòn, lỏng, kẹt |
| | Đầu đo không tiếp xúc (IR) | Đo riêng lớp Si | Bẩn đầu đo, kết quả lệch so với mẫu chuẩn |
| Nước | Nước mài, nước làm mát trục | Làm mát vùng mài, cuốn mạt Si; giữ nhiệt trục ổn định | Nhiệt độ, lưu lượng dao động |
| Rửa | Spinner | Rửa và quay khô wafer | Còn mạt Si, vết nước |
| Sau mài | Máy dán frame, bóc tape | Dán dicing tape, chiếu UV nếu là tape UV, bóc tape bảo vệ | Bóc làm nứt wafer mỏng, sót keo |

Một sáng chế về phương pháp mài wafer mô tả hai cách đo: đầu đo tiếp xúc trong lúc mài (cảm biến chạm dùng biến áp vi sai) đo **cả wafer lẫn tape**, còn đầu đo không tiếp xúc, có thể là cảm biến hồng ngoại, đo **riêng wafer**. Ví dụ trong sáng chế: wafer khoảng 750 µm, tape khoảng 100 µm, mài tới khoảng 30 µm.

## 3. Nguyên lý mài

### 3.1 Mài in-feed

Máy mài wafer dùng kiểu **rotary in-feed grinding**: wafer quay chậm trên chuck, đá mài dạng cốc quay nhanh, đặt lệch tâm sao cho **vành răng đi qua tâm wafer**, rồi ăn dần xuống theo trục Z. Vì cả hai cùng quay, vết mài trên mặt sau wafer là những đường **hình cung** chạy từ tâm ra mép.

Hai ví dụ điều kiện mài đã công bố, chỉ để hình dung cỡ số:

| Nguồn | Wafer | Tốc độ đá | Tốc độ wafer | Ăn xuống |
|---|---|---|---|---|
| Luận án tiến sĩ, Đại học Ibaraki, 2022 | 200 mm, đá bán kính 150 mm | 1800 vòng/phút | 100 vòng/phút | 10 µm/phút |
| Liu và cộng sự, Materials, 2022 | 300 mm | 3000 vòng/phút | 280 vòng/phút | 0,3 µm/s ở giai đoạn cuối |

Đây là điều kiện thí nghiệm, không phải giá trị cài đặt cho một máy hay một sản phẩm.

### 3.2 Mài thô và mài tinh

Mỗi hạt kim cương trên đá cào một rãnh nhỏ và để lại dưới bề mặt một **lớp hư hại** (subsurface damage): vết nứt nhỏ, lệch mạng tinh thể. Luận án nói trên dẫn một nghiên cứu của nhóm Pei: độ sâu lớp hư hại xấp xỉ **một nửa cỡ hạt mài**; số TEM ở bảng dưới cũng cho tỉ lệ gần như vậy với hạt 50 µm và 25 µm. Cùng luận án ghi nhận ăn xuống chậm hơn, wafer quay chậm hơn và đá quay nhanh hơn thì lớp hư hại nông hơn.

Một nghiên cứu soi mặt cắt bằng kính hiển vi điện tử truyền qua (TEM) năm 1996 cho số cụ thể:

| Cỡ hạt mài | Lớp biến dạng mạnh | Ghi chú |
|---|---|---|
| 50 µm | 24 µm | Dưới đó còn lệch mạng sâu thêm khoảng 16–20 µm |
| 25 µm | Khoảng 12 µm | Cùng kiểu hư hại; nguồn chỉ ghi một độ sâu chung |
| 5 µm | 0,5 µm | Vùng lệch mạng khoảng 2 µm; tổng hư hại 1–3 µm |
| 1 µm | 0,25 µm | Vùng thứ hai khoảng 1,25 µm |
| Đánh bóng khoảng 10 giờ | Không thấy | Không thấy lệch mạng hay vết nứt |

Vì vậy máy mài chia làm hai bước: **mài thô** bằng đá hạt to để bóc nhanh, rồi **mài tinh** bằng đá hạt mịn bóc đủ sâu để xóa lớp hư hại của mài thô. Theo trang ứng dụng của một nhà sản xuất đá mài, trục mài thô thường dùng đá **#320**; đá cho trục tinh có các cỡ #600, #1500, #1700, #2000; theo bảng của họ, cỡ càng mịn thì độ nhám Ra càng thấp nhưng tuổi thọ đá ước tính càng ngắn. (Số # là cỡ lưới sàng: số càng lớn, hạt càng mịn.)

![Lớp hư hại sau từng bước](g2-hu-hai.svg)

Lượng mài tinh không chỉ để xóa lớp hư hại. Một trang ứng dụng của một nhà sản xuất máy mài cho biết **mẻ mép** sinh ra ở bước mài thô; nếu lượng mài tinh quá ít, vết mẻ vẫn còn đó, và tăng lượng mài tinh tới mức tối ưu thì cả kích thước lẫn số vết mẻ đều giảm.

### 3.3 Độ phẳng (TTV) do chuck và góc nghiêng trục quyết định

**TTV** (total thickness variation) là chênh lệch giữa chỗ dày nhất và chỗ mỏng nhất trên một wafer. Mặt sau sau mài song song với mặt chuck, nên hình dạng chuck và góc giữa trục đá với chuck quyết định TTV:

- Theo luận án ở mục 3.1, mặt chuck gốm xốp được làm **hơi côn**; wafer hút xuống biến dạng đàn hồi theo hình côn đó. Nghiên cứu trên Materials ghi thực tế công nghiệp để côn cao 10–15 µm; nhóm tác giả sửa chuck với mục tiêu khoảng 12 µm và đo được 11 µm.
- Hai góc nghiêng giữa trục đá và chuck quyết định hình dạng wafer sau mài. Nghiên cứu năm 2022 trên Materials tách TTV thành hai thành phần: chênh lệch tâm – mép chỉ phụ thuộc một góc, còn độ lệch còn lại phụ thuộc cả hai góc. Wafer đầu tiên sau khi sửa chuck có TTV 3,19 µm; chỉnh góc qua năm wafer tiếp theo thì TTV xuống dưới 1 µm, kết luận ghi 0,86 µm. Nhóm tác giả coi TTV dưới 1 µm là xu hướng của quy trình 3D IC tiên tiến.
- Một tài liệu kỹ thuật năm 2025 của một nhà sản xuất máy mài cho thấy cùng một máy, TTV khoảng 1,3 µm (wafer lõm) ngay sau khi tự mài chuck, chưa tối ưu, và khoảng 0,3 µm sau khi chỉnh công thức mài và góc nghiêng chuck. Kết luận của họ: biến dạng trục do tải không phải yếu tố chi phối; **tối ưu điều kiện mài và góc chuck** thì máy mài thông dụng cũng đạt TTV từ 1 µm trở xuống. Trước đó chuck được tự mài phẳng (self-grinding) để triệt sai lệch cơ khí giữa trục đá và chuck. Các số này đo khi mài không có tape.

Một số máy tự chỉnh góc nghiêng chuck theo độ dày đo được bằng đầu đo không tiếp xúc để bù sai lệch hình dạng.

## 4. Tape bảo vệ mặt trước

Trong lúc mài, mặt trước có mạch và bump bị ép xuống chuck và ngập trong nước có mạt Si. Tape bảo vệ phải làm ba việc: ôm kín mặt không phẳng để nước không lọt vào, đỡ wafer phẳng, và bóc ra sạch sau khi mài.

| Loại | Đặc điểm | Ghi chú |
|---|---|---|
| Không UV | Lực bám thấp, bóc bằng cơ học | Không cần bước chiếu UV |
| UV | Bám chặt khi mài, chiếu UV thì lực bám giảm mạnh, dễ bóc | Phải chiếu đủ liều trước khi bóc |
| Cho wafer có bump | Có lớp giữa mềm, dày để ôm bump | Một nhà sản xuất chia dòng tape theo chiều cao bump: vàng 20–30 µm, pillar 40–100 µm, bi hàn 100–150 µm và trên 150 µm |
| Cho mài rất mỏng | Màng nền cứng để đỡ wafer, chống cong | Cùng nhà sản xuất đó công bố độ cong 2 mm so với 26 mm của tape thường (số của nhà sản xuất) |

![Tape và TTV](g3-tape-ttv.svg)

Điểm FSE hay bỏ qua: **độ dày không đều của tape in thẳng vào độ dày wafer**. Một trang ứng dụng của một nhà sản xuất máy mài giải thích: mặt trước có mạch lồi lõm nhiều thì mặt tape sau khi dán cũng lồi lõm, và chỗ lồi lõm đó chuyển sang wafer sau khi mài, làm TTV xấu đi. Một nhà sản xuất tape công bố năm 2026 một quy trình phủ nhựa UV lên vành ngoài không có bump trước khi dán tape, vì ở vành đó tape bị hụt bậc, gây chênh độ dày và có thể gây nứt khi mài.

Đầu đo tiếp xúc đo cả tape, nên tape dày mỏng khác nhau giữa các lô sẽ làm độ dày Si cuối cùng dao động theo. Theo nhà sản xuất máy mài, đầu đo không tiếp xúc chỉ đo lớp Si nên giảm được dao động này, và với wafer yếu (wafer có khoang, wafer siêu mỏng) thì chính đầu đo tiếp xúc cũng có nguy cơ làm vỡ wafer.

Bài [Vật tư cắt tách](/material/vat-tu-cat-tach/) đã nói về liều UV, thời gian chờ và cách bảo quản tape UV; nguyên tắc với tape bảo vệ khi mài cũng vậy.

## 5. Giảm ứng suất, độ bền die và gettering

Sau mài tinh, mặt sau vẫn còn lớp hư hại mỏng và vết mài hình cung. Bước **giảm ứng suất** (stress relief) bóc nốt lớp này. Các cách thường gặp: dry polish (đánh bóng khô), CMP và etch hóa chất (ví dụ etch quay).

Theo một tài liệu kỹ thuật năm 2016 của một nhà sản xuất máy mài:

- Bóc khoảng **2 µm** bằng CMP hoặc dry polish sau mài #2000 là đủ để có mặt gương; trang sản phẩm của họ cũng nêu 2 µm cho kết quả giảm ứng suất tốt nhất và dry polish làm die bớt cong vênh.
- Với mặt mài #2000, độ bền die **phụ thuộc hướng vết mài**: giá trị nhỏ nhất khi vết mài vuông góc với mũi ép lớn gấp 2,3 lần khi vết mài song song với mũi ép.
- Sau giảm ứng suất, độ bền **không còn phụ thuộc hướng vết mài**, nghĩa là các die yếu nhất được cải thiện; nhưng giá trị trung bình và lớn nhất không tăng đáng kể. CMP và dry polish cho kết quả gần như nhau.

Đổi lại, bóc hết lớp hư hại thì cũng mất một tác dụng có ích của nó: **gettering ngoài**. Một sáng chế về gettering mô tả lớp khuyết tật do mài ở mặt sau là nơi bẫy tạp chất kim loại; giảm ứng suất xóa lớp đó, kim loại và ion linh động có thể di chuyển về phía linh kiện và gây dòng rò. Sáng chế này đặt vấn đề cho die siêu mỏng, dưới 50 µm. Vì vậy có những bánh đánh bóng cố ý để lại lớp hư hại rất nông, theo một nhà sản xuất khoảng 50 nm, để giữ gettering mà vẫn giữ độ bền die. Chọn cách giảm ứng suất nào là việc của kỹ sư quy trình bên khách; FSE chỉ cần biết mặt sau die bóng gương hay còn vết mài là hai trạng thái khác nhau, không tự cho là "lỗi".

## 6. Khi wafer phải rất mỏng

![Ba cách xử lý khi wafer phải rất mỏng](g4-wafer-mong.svg)

Wafer càng mỏng càng dễ cong, vỡ khi vận chuyển, và mép càng dễ mẻ. Ba hướng xử lý thường gặp:

**Cắt bỏ mép tròn (edge trim) rồi mới mài.** Mép wafer được bo tròn từ fab. Khi mài siêu mỏng, phần mép bo tròn này mỏng dần thành cạnh sắc, dễ mẻ và có thể làm vỡ wafer. Theo một tài liệu kỹ thuật năm 2016 của một nhà sản xuất máy mài, mép được cắt bỏ bằng lưỡi cắt trước khi mài, rộng thường 0,5–3 mm; cắt sâu tới độ dày cuối cộng thêm từ 100 µm trở lên thì không còn mẻ (với giả định lượng mài tinh khoảng 40 µm).

**Giữ vành dày ở mép.** Chỉ mài vùng trong, để lại một vành ở mép gần bằng độ dày ban đầu. Một nhà sản xuất máy mài để vành khoảng 3 mm; một sáng chế mô tả vành rộng ít nhất 2 mm với vùng giữa mỏng dưới 4 mil (khoảng 100 µm). Vành giữ wafer cứng, ít cong, dễ vận chuyển, không cần dán lên tấm mang cứng, và mép không bị mẻ vì không bị mài. Vành phải được bỏ đi trước khi tách die: nhà sản xuất nói trên cắt vành theo đường tròn bằng máy cắt lưỡi, wafer được vận chuyển trên frame để giảm nguy cơ vỡ, thay cho cách mài bỏ vành trước đây.

**DBG (dicing before grinding): cắt trước, mài sau.** Theo nhà sản xuất máy, trình tự là: cắt rãnh nửa chiều sâu từ mặt trước, dán tape bảo vệ, mài mặt sau tới qua đáy rãnh để die tự tách ra, rồi đưa thẳng sang máy dán frame và bóc tape. Wafer mỏng không bao giờ phải vận chuyển nguyên tấm, và mẻ mặt sau do cắt wafer mỏng giảm hẳn. Tài liệu năm 2016 nói trên ghi nhận DBG chỉ làm die bền hơn khi mặt sau đã được dry polish; với mặt mài #2000 thì không khác. Biến thể **SDBG** thay rãnh cắt bằng lớp biến tính do laser tạo trong lòng wafer (stealth dicing).

Một nghiên cứu năm 2023 trên Micro and Nano Systems Letters so sánh ba kiểu DBG trên die Si trần 10 × 10 mm (uốn ba điểm, 15 mẫu mỗi điều kiện):

| Độ dày die | Cắt lưỡi rồi mài | Stealth rồi mài | Plasma rồi mài |
|---|---|---|---|
| 100 µm | 1023 MPa | 333 MPa | 1584 MPa |
| 200 µm | 724 MPa | 293 MPa | 1344 MPa |
| 300 µm | 502 MPa | 354 MPa | 1052 MPa |

Cắt lưỡi để lại mẻ khoảng 10 µm ở mép trên die; stealth và plasma không có mẻ mép trên, nhưng stealth để lại lỗ rỗng và vết nứt nhỏ dọc lớp biến tính, nhóm tác giả cho đó là lý do độ bền thấp. Đây là kết quả của một nghiên cứu, không phải so sánh chung cho mọi sản phẩm.

## 7. Thông số quan trọng

| Thông số | Ý nghĩa | Ảnh hưởng tới line sau |
|---|---|---|
| Độ dày cuối | Độ dày Si (hoặc Si + lớp khác) sau mài | Chiều cao nhặt, chiều cao đặt, chiều cao package |
| TTV | Chênh lệch dày mỏng trong một wafer | Die trên cùng wafer dày khác nhau; bước cắt và bond khó ổn định |
| Độ cong vênh | Wafer hoặc frame không phẳng | Camera mất nét, nhặt hụt, kẹt khi nạp |
| Độ nhám, vết mài | Mặt gương hay còn vết hình cung | Độ bền die, độ bám của lớp phủ mặt sau |
| Lớp hư hại | Độ sâu vết nứt, lệch mạng còn lại | Die yếu, nứt khi tách khỏi băng |
| Mẻ mép wafer, mẻ mặt sau die | Kích thước và số vết mẻ | Điểm bắt đầu vết nứt khi nhặt, khi reflow |
| Độ sạch | Mạt Si, cặn keo tape, vết nước | Non-wet, cặn trên bump, hạt bụi dưới die |

## 8. Lỗi thường gặp và cách khoanh vùng

Bảng dưới tổng hợp từ trang hỏi đáp xử lý sự cố công khai của một nhà sản xuất máy mài và các tài liệu ở trên, viết lại ở mức nguyên lý chung:

| Hiện tượng | Nguyên nhân có thể | Kiểm gì trước | Xử lý |
|---|---|---|---|
| Độ dày cuối dao động giữa các wafer | Máy chưa khởi động đủ thời gian; nhiệt độ nước mài dao động; lâu không tự mài chuck; đầu đo tiếp xúc mòn, lỏng, kẹt | Lịch sử nhiệt độ nước; lần tự mài chuck gần nhất; đầu đo có di chuyển trơn không | Khởi động đủ theo khuyến cáo; ổn định nước; tự mài chuck; siết hoặc thay đầu chạm |
| TTV tăng | Góc nghiêng chuck lệch; nhiệt độ phòng, nước dao động; lượng mài thô quá lớn so với mài tinh; đổi loại tape hoặc điều kiện dán tape | So TTV theo từng chuck table; có đổi lô tape không | Tự mài hoặc chỉnh góc chuck; ổn định nhiệt; chỉnh lượng mài theo công thức khuyến cáo; xác nhận tape |
| TTV tốt khi đo tiếp xúc nhưng độ dày Si vẫn lệch | Tape dày mỏng khác nhau | Đo bằng đầu đo không tiếp xúc hoặc đo mẫu ngoài máy | Đối chiếu độ dày tape theo lô |
| Bề mặt mài xấu, vết xước | Nước mài sai nhiệt độ, lưu lượng; không dressing sau khi thay đá; lượng mài thô/tinh không hợp | Lịch sử thay đá; lưu lượng nước | Dressing đá; chỉnh nước; về công thức khuyến cáo |
| Mẻ mép wafer, nứt từ mép | Lượng mài tinh quá ít; không edge trim với wafer siêu mỏng; tape hụt bậc ở vành ngoài | Soi mép dưới kính hiển vi; so với lô bình thường | Báo kỹ sư quy trình xem lượng mài tinh, edge trim, tape |
| Vết lõm, vết in hình mạch trên mặt sau | Tape lồi lõm theo mạch hoặc bump; bọt khí dưới tape | Soi tape sau khi bóc; xem máy dán tape | Kiểm con lăn và áp lực dán; xem loại tape theo chiều cao bump |
| Wafer nhiễm bẩn | Tay trần chạm wafer hoặc đệm hút; nước có tạp chất | Quy trình thao tác; chất lượng nước | Đeo găng; kiểm nước DI và bộ lọc |
| Dòng tải trục mài cao | Đá hoặc công thức không đúng khuyến cáo; lưu lượng nước sai; độ dày đầu vào không khớp công thức | Độ dày wafer đầu vào; loại đá đang lắp | Đúng đá, đúng công thức; kiểm độ dày đầu vào |
| Trục quay không bình thường, ồn | Đọng sương do khí cấp có điểm sương cao hoặc chênh nhiệt độ giữa nước mài và nước làm mát; tạp chất trong khí hoặc nước làm mát | Điểm sương khí cấp; nhiệt độ hai dòng nước | Dừng máy, báo kỹ sư hãng; không tự tháo trục |
| Rơi wafer khi vận chuyển | Đệm hút robot mòn, bẩn; khí cấp có tạp chất | Soi đệm hút; áp suất chân không | Vệ sinh hoặc thay đệm; kiểm khí cấp |
| Wafer nứt khi bóc tape | Wafer chưa dán chắc lên frame; tape UV chưa chiếu đủ liều | Liều UV; trình tự dán frame rồi mới bóc | Chiếu đủ liều; giữ đúng trình tự |

Cách tách nguyên nhân theo vị trí, thời gian và máy được nói kỹ ở bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/). Với máy mài, câu hỏi khoanh vùng nhanh nhất thường là: **lỗi đi theo chuck table, theo lô tape, hay theo thời gian chạy trong ngày** (nhiệt độ).

## 9. Áp dụng cho FSE ở line chip attach

Ở line flip chip, wafer đến Wafer Feeder của [Flip Chip Mounter](/back-end/flip-chip-mounter/) đã mài, đã dán lên frame và thường đã cắt thành die. Các lỗi ở mounter có thể bắt nguồn từ back grinding:

| Dấu hiệu ở line mình | Có thể bắt nguồn từ back grinding khi | Cách kiểm |
|---|---|---|
| Die nứt khi tách khỏi băng, tăng ở một lô | Lô đó mỏng hơn, hoặc mặt sau chưa giảm ứng suất | So độ dày và mặt sau (gương hay vết mài) với lô bình thường |
| Mẻ ở mép mặt sau die | Mẻ do cắt wafer mỏng hoặc do mài | Soi mặt sau die mẫu; hỏi lô đó chạy DBG hay cắt sau mài |
| Nhặt hụt hoặc đặt sai chiều cao | Độ dày die khác công thức đang chạy | Đối chiếu độ dày trên phiếu lô với công thức |
| Camera không bắt nét đều trên wafer | Wafer hoặc frame cong | Soi frame trên mặt phẳng; so với lô khác |
| Die trong cùng wafer cao thấp khác nhau | TTV lớn | Đo vài die ở tâm và mép |

Checklist khi nhận wafer mỏng cho sản phẩm mới hoặc khi đổi nguồn wafer:

- Độ dày die trên phiếu lô khớp với độ dày trong công thức của mounter (chiều cao nhặt, chiều cao đặt, hành trình ejector).
- Mặt sau là mặt gương hay còn vết mài; có lớp phủ mặt sau hoặc die attach film không.
- Loại dicing tape (UV hay không UV); nếu UV, đã chiếu UV chưa và chiếu lúc nào.
- Frame không cong, tape căng đều, không có vết nứt lan từ mép wafer.
- Soi vài die ở tâm và ở mép wafer: mẻ mép, nứt mặt sau.
- Chạy lại thử nghiệm tách die khi độ dày die thay đổi, như bài [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) đã nhắc.

Khi gặp nứt hoặc mẻ die lặp lại, ba câu hỏi nên đặt cho bên mài hoặc khách trước khi chỉnh ejector:

1. Lô này mài tới độ dày bao nhiêu, có giảm ứng suất không, bằng cách nào?
2. Tách die bằng cách nào: cắt sau mài, DBG hay SDBG?
3. Lô lỗi có đổi tape bảo vệ, đổi dicing tape hay đổi máy mài, chuck nào không?

!!! warning "An toàn khi làm việc gần máy mài"
    Đá mài quay rất nhanh, có nước và điện trong cùng một khoang, tay robot và bàn xoay chuyển động tự động. Chỉ thao tác theo quy trình của khách và của hãng: khóa năng lượng (LOTO) trước khi mở nắp khoang mài hay đưa tay vào vùng chuck, chờ trục dừng hẳn, không bypass interlock nắp. Khi rò nước, ngắt điện và nước cấp, khóa năng lượng, và chỉ cấp điện lại khi mọi thứ đã khô. Wafer mỏng vỡ thành mảnh sắc: đeo găng, gom mảnh bằng dụng cụ, không dùng tay trần.

## 10. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Việc định kỳ | Vì sao |
|---|---|---|
| Chuck table | Vệ sinh mặt gốm xốp; tự mài phẳng theo chu kỳ hoặc khi TTV tăng; kiểm chân không | Mặt chuck quyết định độ phẳng và TTV |
| Đá mài | Theo dõi độ mòn; dressing sau khi thay đá | Đá mới chưa dressing làm bề mặt xấu, tải trục cao |
| Đầu đo tiếp xúc | Kiểm đầu chạm mòn, lỏng; kiểm di chuyển trơn; kiểm cáp | Đầu đo sai là độ dày sai cả lô |
| Đầu đo không tiếp xúc | Lau đầu đo; kiểm đối chiếu với mẫu chuẩn | Đo sai lớp Si |
| Nước mài, nước làm mát | Kiểm nhiệt độ, lưu lượng, bộ lọc | Nhiệt độ dao động làm trôi độ dày, TTV |
| Khí cấp | Kiểm điểm sương và độ sạch | Đọng sương, tạp chất làm hỏng trục |
| Robot, đệm hút | Vệ sinh, thay đệm mòn | Rơi, trầy wafer |
| Máy dán tape | Vệ sinh con lăn, kiểm dao cắt, áp lực dán | Bọt khí và tape lồi lõm in sang wafer |
| Hệ nước thải | Vệ sinh lưới lọc đường xả | Nghẹt đường xả gây tràn nước |

Chu kỳ cụ thể theo khuyến cáo của hãng máy và quy định của khách. Nước thải chứa mạt Si từ máy mài cũng cần lọc trước khi thải hoặc dùng lại, cùng kiểu hệ tái chế nước của máy cắt; xem bài [Dicing Utilities](/back-end/tien-ich/).

## 11. Liên hệ với các công đoạn khác

- **Wafer Bumping và Wafer Sort.** Mài thường làm sau hai bước này, khi wafer còn dày và dễ probe. Bump càng cao thì tape bảo vệ càng phải dày và mềm. [Wafer map](/back-end/wafer-map/) phải đi theo wafer qua bước mài mà không đổi hướng hay gốc tọa độ.
- **Wafer Dicing.** Mài và cắt quyết định chung độ bền die: cắt sau mài, DBG hay SDBG. Lưu ý: bài [Dicing](/back-end/dicing/) trên site này là cắt strip sau đóng gói, khác với cắt wafer.
- **Flip Chip Mounter.** Độ dày, độ cong và mặt sau die quyết định thông số ejector, chiều cao nhặt, chiều cao đặt.
- **Molding và package.** Die mỏng cho phép package mỏng, nhưng die mỏng và cong cũng nhạy với ứng suất trong các bước nhiệt phía sau.

!!! note "Đọc thêm"
    - [Wafer Bumping – tạo bump cho die flip chip](/back-end/bumping/) – bump trên mặt trước mà tape bảo vệ phải ôm
    - [Wafer Sort – kiểm từng die trên wafer](/back-end/wafer-sort/) – chặng ngay trước back grinding
    - [Vật tư cắt tách: tape, ring frame, lưỡi cắt, nước cắt và CO2](/material/vat-tu-cat-tach/) – tape UV và frame dùng sau khi mài
    - [Wafer Dicing – cắt wafer thành die bằng lưỡi, laser và stealth dicing](/back-end/wafer-dicing/) – chặng ngay sau khi mài
    - [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) – khi die mỏng nứt lúc tách khỏi băng
    - [Vòng đời một con chip](/vong-doi/)

## Tài liệu tham khảo

- Wikipedia, [Wafer backgrinding](https://en.wikipedia.org/wiki/Wafer_backgrinding)
- EESemi, [Wafer Backgrind](https://eesemi.com/backgrind.htm)
- Materials (MDPI), Y. Liu, H. Tao, D. Zhao, X. Lu, [An Investigation on the Total Thickness Variation Control and Optimization in the Wafer Backside Grinding Process](https://www.mdpi.com/1996-1944/15/12/4230/html)
- Đại học Ibaraki, luận án tiến sĩ của Lu Wentong, [Study on Material Removal Mechanism in Rotary In-feed Grinding](https://rose-ibadai.repo.nii.ac.jp/record/19763/files/12101A675.pdf)
- Journal of Materials Science Letters, I. Zarudi, L. Zhang, [Subsurface damage in single-crystal silicon due to grinding and polishing](https://www.precision-manufacturing.unsw.edu.au/sites/pm/files/uploads/Publications/Grinding/subsurface_damage_in_single-crystal_silicon_due_to_grinding_and_polishing_1.pdf)
- Saint-Gobain, [Backgrinding Applications](https://electronics.saint-gobain.com/applications/standard-backgrind)
- DISCO Technical Review, [Silicon wafer thinning, the singulation process, and die strength](https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning,%20the%20singulation%20process,%20and%20die%20strength_20160610.pdf)
- DISCO Technical Review, [The effects of edge trimming](https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-09_The%20effects%20of%20edge%20trimming_20160610.pdf)
- DISCO Technical Review, [Governing Factors of Processing Quality for the Silicon Wafer Thinning Process](https://www.disco.co.jp/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf)
- DISCO, [Reducing wafer edge chipping by optimizing the fine grinding amount](https://www.disco.co.jp/eg/solution/library/grinder/ap20130213.html)
- DISCO, [Thickness control by using NCG](https://disco.co.jp/eg/solution/library/grinder/ncg.html)
- DISCO, [AutoTTV](https://disco.co.jp/eg/solution/library/grinder/autottv.html)
- DISCO, [Improving TTV by Planarization of backgrinding (BG) tape](https://www.disco.co.jp/eg/solution/library/grinder/ttv.html)
- DISCO, [Grinding](https://www.disco.co.jp/eg/solution/library/grinding.html)
- DISCO, [Dry Polishing (Stress Relief)](https://disco.co.jp/eg/solution/library/polisher/strelief.html)
- DISCO, [Introduction of the Gettering DP wheel](https://www.disco.co.jp/eg/solution/library/polisher/gettering.html)
- DISCO, [TAIKO Process](https://www.disco.co.jp/eg/solution/library/grinder/taiko_process.html)
- DISCO, [The process of ring removal for TAIKO wafer by circle cutting](https://www.disco.co.jp/eg/solution/library/dicing/circle.html)
- DISCO, [DBG (Dicing Before Grinding) Process](https://www.disco.co.jp/eg/solution/library/dbg/dbg_process.html)
- DISCO, [Troubleshooting and FAQs for Precision Processing Equipment](https://www.disco.co.jp/eg/support/machine_trouble/index.html)
- Micro and Nano Systems Letters, K. Kim và cộng sự, [Plasma dicing before grinding process for highly reliable singulation of low-profile and large die sizes in advanced packages](https://link.springer.com/article/10.1186/s40486-023-00183-w)
- Mitsui Chemicals, [ICROS™ Tape](https://us.mitsuichemicals.com/service/product/icros_tape/index.htm)
- LINTEC, [LINTEC Develops Resin Coating Process for Flatter Semiconductor Wafers during Back Grinding](https://www.lintec-global.com/topics/newsrelease/2026/260218_a.html)
- Google Patents, US8152597B2, [Wafer grinding method and wafer grinding machine](https://patents.google.com/patent/US8152597)
- Google Patents, US8151856B2, [Surface protection film peeling method and surface protection film peeling device](https://patents.google.com/patent/US8151856B2/en)
- Google Patents, US8507362B2, [Process of forming ultra thin wafers having an edge support ring](https://patents.google.com/patent/US8507362)
- Google Patents, US20120205821A1, [External gettering method and apparatus](https://patents.google.com/patent/US20120205821)
