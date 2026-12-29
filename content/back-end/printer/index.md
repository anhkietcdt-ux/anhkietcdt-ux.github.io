---
title: "Printer – in kem hàn: công đoạn quyết định phần lớn lỗi hàn"
date: 2026-12-15
tags: [SMT, printer, stencil, kem hàn, recipe, SPI]
summary: Printer làm gì, cấu tạo, recipe chi tiết từng nhóm thông số, stencil và area ratio, bảo quản kem hàn, đọc SPI và xử lý lỗi in.
draft: false
---
Trong một line SMT, printer là máy đứng đầu và nhìn có vẻ đơn giản nhất: phết kem hàn qua một tấm thép đục lỗ. Nhưng nhiều tài liệu trong ngành ước tính khoảng **50–70% lỗi hàn** (có nguồn nói tới khoảng 70%) sau reflow bắt nguồn từ bước in kem. In sai thì máy gắp đặt (pick & place) và lò reflow chạy chuẩn đến đâu cũng không cứu được.

![Vị trí printer trong line](h0-vi-tri-line.svg)

Ở các line SiP/module trong back-end bán dẫn, substrate cũng đi qua printer trước khi gắn linh kiện thụ động. Vì vậy hiểu printer là kiến thức nền cho cả hai mảng.

Bài này lấy một dòng **printer tự động của một hãng Đức** làm tham chiếu (giấu tên). Nguyên lý thì áp dụng chung cho hầu hết các hãng.

## 1. Printer làm gì trong một chu kỳ?

![Chu kỳ in](h1-quy-trinh.svg)

1. **Nạp board:** băng tải đưa board vào, chặn lại đúng vị trí. Bàn nâng có pin đỡ hoặc block hút chân không giữ board phẳng.
2. **Căn chỉnh:** camera kép chui vào giữa stencil và board, chụp fiducial trên cả hai. Máy tính độ lệch X, Y, θ rồi chỉnh lại.
3. **Gạt in:** board được nâng lên áp sát mặt dưới stencil (in tiếp xúc, snap-off = 0). Lưỡi gạt ép xuống và quét kem qua các lỗ.
4. **Tách stencil:** board hạ xuống thật chậm để kem ở lại trên pad.
5. **Lau stencil:** theo chu kỳ cài đặt, bộ lau chạy dưới stencil với giấy lau, dung môi và hút chân không.
6. **Xuất board:** board đi sang [máy SPI](/back-end/spi/) để đo thể tích, chiều cao và diện tích từng khối kem.

Bước quan trọng nhất mà người mới hay bỏ qua là **độ kín giữa board và stencil** (gasketing). Board phải áp sát mặt dưới stencil trên toàn bộ diện tích. Chỗ nào hở, dù khe rất nhỏ, kem sẽ bị ép lem ra ngoài pad ở chỗ đó. Rất nhiều lỗi bắc cầu bắt đầu từ đây.

## 2. Cấu tạo máy

![Cấu tạo printer](h3-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Đầu in (squeegee head) | Hai lưỡi gạt trước/sau, ép bằng khí nén hoặc motor | Lưỡi mẻ, cong; lực ép thực tế lệch so với cài đặt |
| Khung kẹp stencil | Giữ stencil cố định | Stencil chùng, móp; kẹp không đều |
| Camera căn chỉnh | Đọc fiducial board và stencil, chạy trên trục XY | Calib camera, độ sáng, fiducial bẩn hoặc bị oxy hóa |
| Băng tải + bàn nâng Z | Đưa board vào, nâng board áp vào stencil | Pin đỡ sai vị trí, board võng, lỗ hút chân không bị tắc |
| Bộ lau dưới stencil | Lau khô, lau ướt, hút chân không | Hết giấy hoặc dung môi, vòi phun tắc, giấy bị nhăn |

Một vài điểm khác nhau giữa các dòng máy:

- **Cách giữ board:** kẹp hai cạnh, kẹp từ phía trên, hoặc hút chân không từ bên dưới. Board mỏng và dễ cong thường cần hút chân không.
- **Điều khiển áp lực vòng kín:** máy cao cấp đo áp lực thực tế ở từng lưỡi và tự bù, thay vì chỉ đặt áp suất khí. Máy không có tính năng này thì áp lực thực tế phải được kiểm định kỳ bằng cảm biến lực.
- **Độ chính xác:** với dòng máy tham chiếu, hãng công bố độ lặp lại căn chỉnh cỡ **±12,5 µm @ 6σ**. Đây cũng là mức chung của các printer tự động cao cấp hiện nay.

## 3. Bên trong lỗ stencil lúc đang in

![Mặt cắt khi in](h2-mat-cat-in.svg)

Hai dấu hiệu nhìn bằng mắt cho biết in đã đúng chưa:

- **Kem phải lăn tròn** thành một cuộn (rolling bead) phía trước lưỡi gạt, không trượt đi như một khối. Kem có lăn thì mới bị ép xuống điền đầy lỗ. Mặt stencil quá bóng đôi khi làm kem trượt thay vì lăn.
- **Sau mỗi lượt gạt, mặt stencil chỉ còn một lớp flux mỏng.** Còn sót hạt kem nghĩa là áp lực quá thấp. Mặt stencil sạch bóng và lỗ lớn bị lõm kem nghĩa là áp lực quá cao, lưỡi gạt đang "múc" kem ra khỏi lỗ.

![Lưỡi gạt: góc và vật liệu](h9-luoi-gat.svg)

**Góc lưỡi gạt** là thứ ít ai để ý nhưng ảnh hưởng rõ. Góc 45° ép kem xuống mạnh hơn nên điền lỗ tốt, nhưng gạt không sạch và dễ để lại lớp kem dày. Góc 60° gạt sạch hơn, biên khối kem sắc hơn. Các nghiên cứu cho thấy góc tấn (góc thực tế khi lưỡi đã bị ép cong) khoảng 50–60° cho kết quả lặp lại tốt hơn góc 30–45°. Lưu ý: góc tấn thực tế do độ võng của lưỡi dưới áp lực quyết định; lưỡi thép mỏng bị uốn nên góc thực tế thường nhỏ hơn góc lắp vài độ.

**Vật liệu lưỡi:** lưỡi thép giữ áp lực đều trên toàn chiều dài, là lựa chọn chính cho board mật độ cao và fine pitch. Lưỡi polyurethane mềm, ôm được theo bậc của step stencil, nhưng ấn mạnh dễ "múc" kem ở lỗ lớn.

## 4. Recipe: chương trình in

Recipe là file lưu toàn bộ cài đặt cho **một tổ hợp board + stencil + kem**. Đổi một trong ba thứ đó, về nguyên tắc phải xem lại recipe. Một recipe đầy đủ gồm 7 nhóm thông số:

![Các nhóm thông số trong recipe](h8-man-hinh-recipe.svg)

### 4.1 Board và băng tải

| Thông số | Ý nghĩa | Lưu ý thực tế |
|---|---|---|
| Kích thước board (dài × rộng) | Chỉnh độ rộng ray, vị trí chặn | Đo board thật, không chỉ lấy theo bản vẽ |
| Độ dày board | Quyết định độ cao nâng board lên chạm stencil | Sai độ dày thì hoặc hở khe (lem kem), hoặc ép cong board |
| Hướng và tốc độ băng tải | Trái→phải, phải→trái… | Khớp với máy trước và sau trong line |
| Cách giữ board | Kẹp cạnh, kẹp trên, hút chân không | Board mỏng, dễ cong thì ưu tiên hút chân không |
| Đỡ board | Vị trí pin, block chuyên dụng, vùng hút | In mặt thứ hai: pin phải né linh kiện đã gắn ở mặt dưới |

### 4.2 Căn chỉnh

| Thông số | Ý nghĩa | Lưu ý thực tế |
|---|---|---|
| Fiducial board và stencil | Tọa độ, hình dạng (tròn, vuông, chữ thập), kích thước | Chọn 2–3 điểm cách xa nhau, nằm chéo board |
| Ngưỡng nhận dạng | Điểm khớp tối thiểu để máy chấp nhận | Đặt quá thấp thì máy nhận nhầm, quá cao thì dừng máy liên tục |
| Đèn chiếu sáng | Cường độ, kiểu chiếu | Fiducial bị oxy hóa thường phải chỉnh lại đèn |
| Offset X, Y, θ | Bù lệch giữa vị trí in và pad | Chỉnh tay theo SPI, hoặc để SPI tự gửi về nếu line có closed-loop |
| Bù giãn stencil | Bù khi stencil giãn theo thời gian sử dụng | Có ở một số dòng máy |

### 4.3 In

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Loại lưỡi | Thép cho fine pitch; PU cho step stencil | Xem mục 3 |
| Chiều dài lưỡi | Dài hơn vùng có lỗ khoảng 25 mm | Dùng tấm chắn hai đầu để kem không tràn ra ngoài |
| Góc lưỡi | 60° (khoảng 45–60°) | Máy có đầu in chỉnh góc bằng servo thì góc là một thông số trong recipe |
| Áp lực | Khoảng 0,18–0,3 kg cho mỗi cm chiều dài lưỡi (lưỡi thép, tương đương 2–3 N/cm) | Tính theo chiều dài: lưỡi 30 cm × 0,18 kg/cm = 5,4 kg. Datasheet kem có thể cho dải rộng hơn, ví dụ 70–250 g/cm |
| Tốc độ gạt | Khoảng 20–100 mm/s (một datasheet kem ghi 25–100 mm/s) | Lỗ nhỏ, fine pitch thì chạy chậm hơn để kem kịp điền |
| Chế độ in | Gạt 2 chiều, mỗi board 1 lượt | Lưỡi trước và lưỡi sau luân phiên, nên cả hai phải cùng tình trạng |
| Hành trình gạt | Vượt quá vùng có lỗ ít nhất 20 mm mỗi phía | Hành trình ngắn quá thì lỗ ở mép không được gạt đủ |
| Khe in (print gap) | 0 mm, in tiếp xúc | Chỉ dùng khe hở với lưới in (screen), không dùng với stencil thép |
| Gạt trộn kem (kneading) | Vài lượt gạt không in | Chạy khi bắt đầu ca hoặc sau dừng máy lâu, để kem về độ nhớt làm việc |

**Cách tìm áp lực đúng:** bắt đầu thấp, tăng dần từng bước nhỏ cho tới khi mặt stencil gạt sạch, chỉ còn lớp flux mỏng. Dừng ở mức thấp nhất đạt được điều đó. Áp lực cao hơn không làm in tốt hơn, chỉ làm mòn stencil và lưỡi nhanh hơn.

### 4.4 Tách stencil

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ tách | Khoảng 1–3 mm/s | Fine pitch, area ratio thấp thì tách chậm hơn |
| Khoảng tách chậm | Khoảng 2 mm đầu tiên | Sau khoảng này máy tăng tốc để rút ngắn cycle time |
| Tách nhiều cấp | 2 cấp tốc độ (có ở một số máy) | Cấp đầu rất chậm để kem rời thành lỗ, cấp sau nhanh |
| Thứ tự | Nâng lưỡi rồi tách, hoặc tách rồi nâng lưỡi | Tùy máy cho chọn; thử với board có fine pitch |

![Tốc độ tách stencil](h4-tach-stencil.svg)

### 4.5 Lau stencil

![Các kiểu lau stencil](h13-lau-stencil.svg)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Chu kỳ lau | Lau khô mỗi 6–10 board là điểm xuất phát phổ biến; một datasheet kem ghi mỗi 10–25 lần in | Không có chuẩn chung; chốt theo kết quả SPI |
| Chuỗi lau | W → V → D, hoặc V → V → D | Sau lau ướt luôn có hút hoặc lau khô |
| Tốc độ lau | Khoảng 50 mm/s khi lau ướt/khô, 25 mm/s khi hút | Hút chậm thì kéo được kem trong lỗ tốt hơn |
| Lượng dung môi | Vừa đủ thấm giấy | Nhiều quá thì cả chuỗi biến thành lau ướt, dung môi pha loãng kem |
| Loại dung môi | IPA phổ biến; nên dùng loại hãng kem khuyến nghị | |
| Bước tiến giấy | Đủ để mỗi lần lau dùng giấy mới | Giấy cũ quẹt kem ngược lên stencil |

!!! warning "Dấu hiệu cần dừng lại kiểm tra"
    Phải lau ngày càng dày, hoặc phải dùng lau ướt liên tục mới giữ được SPI ổn định, thường là dấu hiệu board không áp kín stencil. Sửa pin đỡ, độ phẳng và độ dày board trong recipe trước khi tăng tần suất lau.

### 4.6 Kem hàn và kiểm tra

| Thông số | Ý nghĩa |
|---|---|
| Loại kem | Hợp kim, cỡ hạt (Type), mã sản phẩm; dùng để truy xuất khi có lỗi |
| Châm kem tự động | Số board giữa các lần châm, lượng mỗi lần (nếu máy có bộ châm) |
| Thời gian chờ tối đa | Dừng quá thời gian này thì máy chạy kneading trước khi in tiếp |
| Kiểm tra 2D trên máy | Vùng kiểm và tần suất (nếu máy có camera kiểm tra sau in) |
| Liên kết SPI | Nhận offset từ SPI để tự chỉnh vị trí in |

### Recipe mẫu từ một thí nghiệm đã công bố

Bảng dưới là thông số FCT dùng trong một thí nghiệm in trên step stencil, kem SAC305 no-clean Type 4, board dày 1,57 mm. Đây là số liệu công khai, dùng để hình dung một recipe thật trông như thế nào, không phải recipe của khách hàng nào.

| Thông số | Giá trị |
|---|---|
| Chiều dài lưỡi gạt | 300 mm |
| Áp lực | 0,18 kg/cm (tổng 5,4 kg) |
| Tốc độ gạt | 30 mm/s |
| Góc lưỡi | 60° |
| Tốc độ tách | 1,0 mm/s |
| Lau stencil | W/V/D sau mỗi lần in |
| Dung môi | IPA |
| Kem | SAC305 no-clean, Type 4 |

Lau sau mỗi lần in là cách làm của thí nghiệm, để mọi lần in bắt đầu từ cùng một điều kiện. Trong sản xuất, chu kỳ lau thường thưa hơn.

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo quy tắc cố định, ví dụ *sản phẩm – mặt in – stencil – loại kem*.
    - Sao lưu recipe trước khi sửa.
    - Mỗi lần chỉ đổi **một** thông số, rồi đọc lại kết quả trên SPI.
    - Ghi nhật ký thay đổi: ngày, người sửa, giá trị cũ → mới, lý do, kết quả SPI.
    - Điểm xuất phát luôn lấy từ **datasheet của kem hàn** đang dùng. Các con số trong bài chỉ để định hướng.

## 5. Stencil: kem có "chịu" rời khỏi lỗ không?

![Area ratio](h5-area-ratio.svg)

Khi tách stencil, đáy lỗ (nơi kem bám vào pad) kéo kem xuống, còn thành lỗ níu kem lại. **Area ratio** là tỷ lệ giữa hai diện tích đó. Theo hướng dẫn thiết kế stencil IPC-7525:

- Area ratio **≥ 0,66** và aspect ratio **≥ 1,5**. Dưới 0,66, lượng kem in ra thường thấp và dao động mạnh.
- **Quy tắc 5 hạt:** cạnh nhỏ nhất của lỗ nên rộng ít nhất bằng 5 lần đường kính hạt kem lớn nhất.

![Cỡ hạt kem](h10-hat-kem.svg)

| Loại kem | Kích thước hạt | Dùng cho |
|---|---|---|
| Type 3 | 25–45 µm | Pitch thường, linh kiện lớn |
| Type 4 | 20–38 µm | Đa số board hiện nay, fine pitch |
| Type 5 | 15–25 µm | Linh kiện rất nhỏ, pitch rất hẹp |

**Các loại stencil hay gặp:**

- **Thép không gỉ cắt laser:** phổ biến nhất. Chất lượng thành lỗ (độ nhám, có đánh bóng hay không) ảnh hưởng trực tiếp tới việc nhả kem.
- **Stencil mạ điện (electroformed, thường bằng nickel):** thành lỗ rất mịn, dùng cho pitch rất nhỏ, giá cao hơn.
- **Step stencil:** một tấm có vùng dày, vùng mỏng khác nhau, để vừa in đủ kem cho linh kiện lớn vừa in được fine pitch. Lỗ nên cách mép bậc khoảng 1,5–2 mm. Lưỡi thép dùng với step stencil sẽ mòn nhanh hơn ở chỗ va vào mép bậc.
- **Phủ nano:** lớp phủ chống bám ở mặt dưới và thành lỗ, giúp kem nhả tốt hơn và giảm lem.

Bị thiếu kem kéo dài ở một vị trí cố định thì kiểm tra area ratio trước khi chỉnh máy. Nhiều khi lỗi nằm ở thiết kế stencil, không phải ở thông số in.

## 6. Kem hàn: hỏng từ tủ lạnh

![Vòng đời kem hàn](h11-kem-han.svg)

- **Bảo quản lạnh** dưới 10 °C, dải cụ thể theo datasheet (ví dụ một datasheet ghi 3–8 °C). Có loại kem cho phép trữ đông, có loại không. Hũ để đứng, ống (cartridge) để đầu xuống dưới.
- **Rã đông tự nhiên** ở nhiệt độ phòng, để nguyên nắp: thường ít nhất 2 giờ, hũ lớn hoặc kem trữ đông cần 4 giờ trở lên (có datasheet ghi 4–8 giờ). Mở khi kem còn lạnh thì hơi nước sẽ ngưng tụ vào kem.
- **Không làm ấm bằng máy sấy hay để gần máy nóng**, không đưa kem lên quá khoảng 25 °C. Hũ kem khuấy nhẹ bằng spatula sau khi đã về nhiệt độ phòng, không khuấy quá mạnh hay quá lâu; kem dạng ống thường không cần khuấy.
- **Lượng kem trên stencil:** cuộn kem đường kính cỡ 1–1,5 cm, chạy hết chiều dài vùng in. Châm thêm ít một và thường xuyên, đừng đổ một lần thật nhiều.
- **Độ ẩm quan trọng ở Việt Nam:** một datasheet ghi thời gian sống trên stencil hơn 8 giờ ở độ ẩm 30–45%, nhưng chỉ khoảng 4 giờ ở độ ẩm 45–75%. Xưởng không kiểm soát ẩm tốt thì phải thay kem sớm hơn.

Thành phần kem, cỡ hạt, mã flux và cách bảo quản chi tiết hơn: [Kem hàn và flux trên line flip chip](/material/kem-han-flux/).

## 7. Đọc SPI và xử lý lỗi in

![SPI đo gì](h12-spi.svg)

SPI 3D đo từng khối kem: chiều cao, diện tích, thể tích và độ lệch so với pad. Chỉ số quan trọng nhất để đánh giá printer là **transfer efficiency** (TE): thể tích kem đo được chia cho thể tích lỗ stencil. Area ratio cho biết *khả năng* in tốt, còn TE cho biết thực tế in có tốt hay không.

![Các kiểu lỗi in](h6-loi-in.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Thiếu kem, sót lỗ | Lỗ tắc; area ratio thấp; áp lực quá cao; kem khô; cuộn kem quá nhỏ | Lau hoặc hút lỗ; kiểm AR; giảm áp lực; châm kem; kiểm thời gian sống của kem |
| Bắc cầu (bridging) | Kem lem dưới stencil do board không phẳng hoặc không áp sát; chu kỳ lau quá dài | Kiểm pin đỡ và chân không; rút ngắn chu kỳ lau; xem lại kích thước lỗ |
| Lệch | Nhận fiducial sai; board hoặc stencil giãn nở; camera lệch calib | Lau và kiểm fiducial; chỉnh offset; calib camera |
| Lem ngoài pad | Kem bám mặt dưới stencil; khe hở giữa board và stencil | Lau ướt và khô; kiểm độ phẳng, độ song song của bàn nâng |
| Đuôi nhọn (dog-ear) | Tách nhanh; thành lỗ stencil nhám | Giảm tốc độ tách; dùng stencil có thành lỗ được đánh bóng |
| Kem thấp một vùng | Pin đỡ thiếu ở vùng đó; lưỡi mòn hoặc cong cục bộ | Thêm pin đỡ; kiểm lưỡi bằng thước thẳng |

!!! warning "Trước khi chỉnh thông số"
    Kiểm vật tư trước: kem, stencil, lưỡi gạt, giấy lau. Vật tư thay đổi theo từng ca, còn thông số máy thì không tự thay đổi. Line đang chạy ổn mà đột nhiên lỗi thì nguyên nhân thường nằm ở thứ vừa thay đổi.

!!! note "Xử lý sự cố"
    Sổ tay xử lý lỗi khi đứng trước máy (bảng tra nhanh, alarm, PM, checklist): [Xử lý lỗi máy in kem](/ghi-chep/xu-ly-loi-printer/).

## Tài liệu tham khảo

- IPC-7525C, [Stencil Design Guidelines](https://www.ipc.org/TOC/IPC-7525C_TOC.pdf) (mục lục)
- Indium Corporation, [Solder Paste Printer Process Parameters](https://documents.indium.com/qdynamo/download.php?docid=3586)
- Indium Corporation, [Printer Process Set-up](https://www.indium.com/blog/printer-process-set-up/)
- Indium Corporation, [Stencil Printing for SMT Assembly Success, Part 2: Print Metrics](https://www.indium.com/blog/stencil-printing-for-smt-assembly-success-part-2-print-metrics)
- Indium Corporation, [Solder Paste Storage and Handling Guidelines](https://documents.indium.com/qdynamo/download.php?docid=2703)
- Amtech, [TDS 4300](https://cdn.shopify.com/s/files/1/0623/1369/3434/files/TDS_4300_Rev_81816_inv_3.pdf) (thông số in, phân loại hạt, thời gian sống trên stencil)
- Circuits Assembly, [What's in a Squeegee Blade](https://circuitsassembly.com/ca/editorial/menu-features/373-magazine-articles/2009-articles/17042-whats-in-a-squeegee-blade.html)
- Kurtz Ersa, [Squeegee pressure](https://kurtzersa.com/services/solder-wiki/squeegee-pressure)
- FCT Assembly, [Step Stencil Technology](https://www.slideshare.net/slideshow/step-stencil-ppt/97222493) (recipe mẫu)
- SMTnet, [Understanding the Cleaning Process for Automatic Stencil Printers](https://smtnet.com/library/files/upload/Understanding_%20the_Cleaning_Process_for_Automatic_Stencil_Printers.pdf)
- Circuitnet, [Expert panel: tần suất lau stencil](https://www.circuitnet.com/experts/87507.html)
- JLCPCB, [Solder Paste Printing Machine Guide](https://jlcpcb.com/blog/solder-paste-printing-machine-guide-selection-settings-stencil-optimization)
- JLCPCB, [Solder Paste Printing Defects](https://jlcpcb.com/blog/solder-paste-printing-defects-causes-prevention-guide)
- JLCPCB, [Stencil Aperture Design: Geometry, Area Ratio & Tips](https://jlcpcb.com/blog/stencil-aperture-design-geometry-area-ratio-tips-2025)
- BME, [Troubleshooting stencil printing failures](https://www.ett.bme.hu/meca/Courses/AIT/3_3.html)
