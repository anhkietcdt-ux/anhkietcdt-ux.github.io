---
title: "Printer – in kem hàn: công đoạn quyết định phần lớn lỗi hàn"
date: 2026-12-15
tags: [SMT, printer, stencil, kem hàn, SPI]
summary: Printer làm gì, cấu tạo, 4 thông số chính, quy tắc area ratio, bảo quản kem hàn và cách xử lý lỗi in.
draft: true
---
Trong một line SMT, printer là máy đứng đầu và nhìn có vẻ đơn giản nhất: phết kem hàn qua một tấm thép đục lỗ. Nhưng nhiều nghiên cứu ước tính khoảng **50–70% lỗi hàn** sau reflow bắt nguồn từ bước in kem. In sai thì máy gắp đặt (pick & place) và lò reflow chạy chuẩn đến đâu cũng không cứu được.

Ở các line SiP/module trong back-end bán dẫn, substrate cũng đi qua printer trước khi gắn linh kiện thụ động. Vì vậy hiểu printer là kiến thức nền cho cả hai mảng.

Bài này lấy một dòng **printer tự động của một hãng Đức** làm tham chiếu (giấu tên). Nguyên lý thì áp dụng chung cho hầu hết các hãng.

## 1. Printer làm gì trong một chu kỳ?

![Chu kỳ in](h1-quy-trinh.svg)

1. **Nạp board:** băng tải đưa board vào, chặn lại đúng vị trí. Bàn nâng có pin đỡ hoặc block hút chân không giữ board phẳng.
2. **Căn chỉnh:** camera kép chui vào giữa stencil và board, chụp fiducial trên cả hai. Máy tính độ lệch X, Y, θ rồi chỉnh lại.
3. **Gạt in:** board được nâng lên áp sát mặt dưới stencil (in tiếp xúc, snap-off = 0). Lưỡi gạt ép xuống và quét kem qua các lỗ.
4. **Tách stencil:** board hạ xuống thật chậm để kem ở lại trên pad.
5. **Lau stencil:** theo chu kỳ cài đặt, bộ lau chạy dưới stencil với giấy lau, dung môi và hút chân không.
6. **Xuất board:** board đi sang máy SPI để đo thể tích, chiều cao và diện tích từng khối kem.

## 2. Cấu tạo máy

![Cấu tạo printer](h3-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Đầu in (squeegee head) | Hai lưỡi gạt trước/sau, ép bằng khí nén hoặc motor | Lưỡi mẻ, cong; lực ép thực tế lệch so với cài đặt |
| Khung kẹp stencil | Giữ stencil cố định | Stencil chùng, móp; kẹp không đều |
| Camera căn chỉnh | Đọc fiducial board và stencil, chạy trên trục XY | Calib camera, độ sáng, fiducial bẩn hoặc bị oxy hóa |
| Băng tải + bàn nâng Z | Đưa board vào, nâng board áp vào stencil | Pin đỡ sai vị trí, board võng, lỗ hút chân không bị tắc |
| Bộ lau dưới stencil | Lau khô, lau ướt, hút chân không | Hết giấy hoặc dung môi, vòi phun tắc, giấy bị nhăn |

Với dòng máy tham chiếu, hãng công bố độ lặp lại căn chỉnh cỡ **±12,5 µm @ 6σ**. Đây cũng là mức chung của các printer tự động cao cấp hiện nay.

## 3. Bên trong lỗ stencil lúc đang in

![Mặt cắt khi in](h2-mat-cat-in.svg)

Hai dấu hiệu nhìn bằng mắt cho biết in đã đúng chưa:

- **Kem phải lăn tròn** thành một cuộn (rolling bead) phía trước lưỡi gạt, không trượt đi như một khối. Kem có lăn thì mới bị ép xuống điền đầy lỗ.
- **Sau mỗi lượt gạt, mặt stencil chỉ còn một lớp flux mỏng.** Còn sót hạt kem nghĩa là áp lực quá thấp. Mặt stencil sạch bóng và lỗ lớn bị lõm kem nghĩa là áp lực quá cao, lưỡi gạt đang "múc" kem ra khỏi lỗ.

## 4. Bốn "núm vặn" chính

| Thông số | Điểm khởi đầu tham khảo | Đặt cao quá | Đặt thấp quá |
|---|---|---|---|
| Áp lực gạt | Khoảng 70–250 g mỗi cm chiều dài lưỡi | Lưỡi "múc" kem khỏi lỗ lớn, mòn stencil và lưỡi | Kem sót trên mặt stencil, dễ lem |
| Tốc độ gạt | Khoảng 20–100 mm/s | Kem không kịp lăn và điền đầy lỗ, gây thiếu kem | Cycle time dài |
| Tốc độ tách | Khoảng 1–3 mm/s | Đuôi nhọn (dog-ear), kem dính lại thành lỗ | Cycle time dài |
| Chu kỳ lau | Mỗi 10–25 lần in, hoặc theo SPI | Tốn giấy và dung môi | Kem bám mặt dưới stencil, gây lem và bắc cầu |

!!! note "Nguyên tắc chỉnh"
    Mỗi lần chỉ đổi **một** thông số, rồi đọc lại kết quả trên SPI. Điểm xuất phát luôn lấy từ **datasheet của kem hàn** đang dùng. Các con số trong bảng chỉ để định hướng.

![Tốc độ tách stencil](h4-tach-stencil.svg)

## 5. Stencil: kem có "chịu" rời khỏi lỗ không?

![Area ratio](h5-area-ratio.svg)

Khi tách stencil, đáy lỗ (nơi kem bám vào pad) kéo kem xuống, còn thành lỗ níu kem lại. **Area ratio** là tỷ lệ giữa hai diện tích đó. Theo hướng dẫn thiết kế stencil IPC-7525:

- Area ratio **≥ 0,66** và aspect ratio **≥ 1,5**.
- **Quy tắc 5 hạt:** cạnh nhỏ nhất của lỗ nên rộng ít nhất bằng 5 lần đường kính hạt kem lớn nhất.

| Loại kem | Kích thước hạt | Dùng cho |
|---|---|---|
| Type 3 | 25–45 µm | Pitch thường, linh kiện lớn |
| Type 4 | 20–38 µm | Đa số board hiện nay, fine pitch |
| Type 5 | 15–25 µm | Linh kiện rất nhỏ, pitch rất hẹp |

Bị thiếu kem kéo dài ở một vị trí cố định thì kiểm tra area ratio trước khi chỉnh máy. Nhiều khi lỗi nằm ở thiết kế stencil, không phải ở thông số in.

## 6. Kem hàn: hỏng từ tủ lạnh

- **Bảo quản lạnh** khoảng 3–10 °C, tùy hãng kem. Hũ để đứng, ống (cartridge) để đầu xuống dưới.
- **Rã đông tự nhiên** ở nhiệt độ phòng ít nhất 2–4 giờ trước khi mở nắp. Mở khi kem còn lạnh thì hơi nước sẽ ngưng tụ vào kem.
- **Không làm ấm bằng nhiệt** (máy sấy, để gần máy nóng). Khuấy đều sau khi kem đã về nhiệt độ phòng.
- **Lượng kem trên stencil:** cuộn kem đường kính cỡ 1–1,5 cm, chạy hết chiều dài vùng in. Châm thêm ít một và thường xuyên, đừng đổ một lần thật nhiều.
- **Độ ẩm quan trọng ở Việt Nam:** một datasheet ghi thời gian sống trên stencil hơn 8 giờ ở độ ẩm 30–45%, nhưng chỉ khoảng 4 giờ ở độ ẩm 45–75%. Xưởng không kiểm soát ẩm tốt thì phải thay kem sớm hơn.

## 7. Lỗi thường gặp và cách xử lý

![Các kiểu lỗi in](h6-loi-in.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Thiếu kem, sót lỗ | Lỗ tắc; area ratio thấp; áp lực quá cao; kem khô; cuộn kem quá nhỏ | Lau hoặc hút lỗ; kiểm AR; giảm áp lực; châm kem; kiểm thời gian sống của kem |
| Bắc cầu (bridging) | Kem lem dưới stencil do board không phẳng hoặc không áp sát; chu kỳ lau quá dài | Kiểm pin đỡ và chân không; rút ngắn chu kỳ lau; xem lại kích thước lỗ |
| Lệch | Nhận fiducial sai; board hoặc stencil giãn nở; camera lệch calib | Lau và kiểm fiducial; chỉnh offset; calib camera |
| Lem ngoài pad | Kem bám mặt dưới stencil; khe hở giữa board và stencil | Lau ướt và khô; kiểm độ phẳng, độ song song của bàn nâng |
| Đuôi nhọn (dog-ear) | Tách nhanh; thành lỗ stencil nhám | Giảm tốc độ tách; dùng stencil có thành lỗ được đánh bóng |

!!! warning "Trước khi chỉnh thông số"
    Kiểm vật tư trước: kem, stencil, lưỡi gạt, giấy lau. Vật tư thay đổi theo từng ca, còn thông số máy thì không tự thay đổi. Line đang chạy ổn mà đột nhiên lỗi thì nguyên nhân thường nằm ở thứ vừa thay đổi.

## 8. Checklist gợi ý cho FSE

**Đầu ca / khi vào line:**

- Lưỡi gạt không mẻ, không cong; vệ sinh sạch kem khô ở hai mặt.
- Giấy lau và dung môi đủ; giấy cuộn thẳng, không nhăn.
- Stencil sạch cả hai mặt, không móp, lực căng đều; số stencil khớp với chương trình.
- Pin đỡ đúng vị trí, không đè lên linh kiện mặt dưới (board in mặt thứ hai).
- Kem đã rã đông đủ thời gian, còn hạn, có nhãn thời gian mở nắp.

**PM định kỳ:**

- Calib camera / vision; kiểm độ lặp lại căn chỉnh bằng board chuẩn.
- Kiểm lực ép thực tế bằng cảm biến lực, so với giá trị cài đặt.
- Kiểm độ phẳng, độ song song của bàn nâng Z; vệ sinh ray băng tải.
- Vệ sinh vòi phun dung môi, kiểm đường hút chân không và bộ lọc.

## 9. Ghi chú hiện trường

> ✍️ **Chris điền trước khi đăng:** 1–3 tình huống thật đã gặp (không ghi tên khách hàng, không ghi thông số riêng của khách). Ví dụ: hiện tượng gì → kiểm cái gì → nguyên nhân thật là gì → xử lý ra sao.

## Tài liệu tham khảo

- IPC-7525C, *Stencil Design Guidelines* (mục lục): <https://www.ipc.org/TOC/IPC-7525C_TOC.pdf>
- Indium Corporation, *Solder Paste Storage and Handling Guidelines*: <https://documents.indium.com/qdynamo/download.php?docid=2703>
- Amtech, *TDS 4300* (thông số in, phân loại hạt, thời gian sống trên stencil): <https://cdn.shopify.com/s/files/1/0623/1369/3434/files/TDS_4300_Rev_81816_inv_3.pdf>
- JLCPCB, *Solder Paste Printing Machine Guide*: <https://jlcpcb.com/blog/solder-paste-printing-machine-guide-selection-settings-stencil-optimization>
- JLCPCB, *Solder Paste Printing Defects*: <https://jlcpcb.com/blog/solder-paste-printing-defects-causes-prevention-guide>
- JLCPCB, *Stencil Aperture Design: Geometry, Area Ratio & Tips*: <https://jlcpcb.com/blog/stencil-aperture-design-geometry-area-ratio-tips-2025>
- BME, *Troubleshooting stencil printing failures*: <https://www.ett.bme.hu/meca/Courses/AIT/3_3.html>
