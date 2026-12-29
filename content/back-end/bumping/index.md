---
title: "Wafer Bumping – tạo bump cho die flip chip"
date: 2026-12-21
tags: [bumping, flip chip, copper pillar, UBM, mạ điện, back-end]
summary: Bump là các chân nối nhỏ trên mặt die, nhờ chúng mà die được lật úp và hàn thẳng xuống substrate. Bài này đi qua ba kiểu bump (solder bump, copper pillar, microbump), cách tạo một copper pillar ở mức wafer, cách kiểm tra bump và các lỗi bump thường lộ ra ở line chip attach.
draft: false
---
Ở line back-end flip chip, wafer được đưa vào Wafer Feeder của [Flip Chip Mounter](/back-end/flip-chip-mounter/) và die đến tay mình **đã có bump sẵn**. Những bump đó được tạo ở chặng trước, gọi là **wafer bumping**, làm trên cả wafer trước khi cắt rời từng die. Chặng này thường nằm cuối fab hoặc ở nhà máy đóng gói có line bumping riêng.

FSE ở line chip attach ít khi đụng vào máy bumping, nhưng gặp hậu quả của nó gần như hằng ngày: non-wet, bridging, hở mạch, void trong mối hàn. Hiểu bump được làm ra thế nào giúp phân biệt lỗi do máy của mình hay lỗi đã có sẵn từ đầu vào.

## 1. Bump là gì và nằm ở đâu

Trên mặt die có các **pad** nhôm hoặc đồng, nối vào mạch bên trong. Pad quá mỏng và quá nhỏ để hàn trực tiếp. Bump là một khối kim loại được dựng lên trên pad, đủ cao để:

- tạo **khe hở** (standoff) giữa die và substrate, chỗ sau này keo underfill chảy vào;
- mang **lượng hàn** cần thiết cho mối nối;
- chịu dòng điện và nhiệt khi chip hoạt động.

Giữa pad và bump có một lớp kim loại trung gian gọi là **UBM** (under bump metallization). UBM giúp bump bám chắc vào pad, đồng thời chặn kim loại hàn khuếch tán xuống pad.

## 2. Ba kiểu bump

![Ba kiểu bump thường gặp](b0-ba-kieu-bump.svg)

**Solder bump (C4).** Toàn bộ bump là hợp kim hàn, sau reflow thành hình cầu. Khi gắn chip, cả khối hàn chảy ra và "sập" xuống một phần, nên khoảng cách die–substrate phụ thuộc vào lượng hàn và nhiệt độ. Đây là kiểu bump flip chip lâu đời nhất.

**Copper pillar.** Một trụ đồng mạ lên trên UBM, đỉnh có mũ hàn mỏng (thường là SnAg). Khi reflow chỉ mũ hàn chảy, trụ đồng giữ nguyên chiều cao. So với solder bump truyền thống, trụ đồng cho phép kiểm soát đường kính mối nối và chiều cao standoff tốt hơn, nhờ đó làm được pitch nhỏ hơn. Giữa đồng và mũ hàn thường có thêm lớp **niken**; lớp chắn này ngăn đồng từ trụ khuếch tán vào vật liệu hàn.

**Microbump.** Cùng cấu trúc với copper pillar nhưng nhỏ hơn nhiều, mũ hàn rất mỏng. Dùng cho nối die với die hoặc die với interposer trong đóng gói 2.5D/3D.

### Pitch quyết định kiểu bump

![Khoảng pitch thường dùng cho từng kiểu bump](b2-pitch.svg)

Pitch là khoảng cách tâm giữa hai bump cạnh nhau. Pitch càng nhỏ thì càng nhiều chân trên một die, nhưng solder bump hình cầu càng dễ chạm nhau khi chảy. Một sáng chế về bump trụ ghi nhận mạ solder bump thông thường là công nghệ được chọn cho pitch trên 80 micron, còn với pitch mịn hơn và mật độ chân cao hơn thì bump dạng trụ là giải pháp được ưu tiên. Theo một white paper của Ansys, mối nối copper pillar ở pitch từ 125 xuống 40 µm đã được dùng hoặc đã được chứng minh trên mẫu thử.

Copper pillar không chỉ để thu nhỏ pitch. Theo white paper trên, khi một nhà sản xuất CPU lớn chuyển sang công nghệ này, họ ghi nhận các lợi ích như chống điện di (electromigration) tốt hơn, dẫn nhiệt tốt hơn, UBM đơn giản hơn và mật độ I/O cao hơn. Về thị phần, copper pillar chiếm khoảng 25% thị trường flip chip năm 2010, vượt 50% vào năm 2015.

## 3. Các bước tạo một copper pillar

![Sáu bước tạo copper pillar ở mức wafer](b1-cac-buoc.svg)

Bumping là một chuỗi bước kiểu fab, làm trên cả wafer cùng lúc:

1. **Wafer đầu vào.** Pad đã được mở qua lớp bảo vệ (passivation). Nhiều quy trình phủ thêm một lớp polymer (polyimide hoặc PBO) để giảm ứng suất và mở lỗ lại tại pad.
2. **Phún xạ UBM và lớp seed.** Wafer được làm sạch bề mặt pad trong chân không rồi phún xạ (sputter) một lớp bám dính, thường là titan, và một lớp đồng mỏng phủ toàn wafer. Lớp thứ hai này đóng vai trò lớp seed, làm bằng đồng hoặc hợp kim đồng, tạo bằng PVD hay phún xạ. Lớp seed dẫn điện cho bước mạ.
3. **Phủ và tạo hình resist.** Một lớp resist dày (dạng lỏng hoặc dry film) được phủ lên, phơi sáng và tráng rửa để mở lỗ đúng tại vị trí pad. Đây là [quang khắc](/back-end/quang-khac/) với resist dày, cần độ sâu trường ảnh lớn. Lớp resist đóng vai trò như khuôn cho bước mạ đồng tạo trụ.
4. **Mạ điện.** Wafer nhúng vào bể mạ, dòng điện đi qua lớp seed. Đồng mọc lên trong lỗ resist thành trụ, sau đó mạ tiếp niken và mũ SnAg. Chiều cao trụ do thời gian và mật độ dòng mạ quyết định, nên độ đồng đều dòng mạ trên toàn wafer ảnh hưởng thẳng tới độ đồng phẳng của bump.
5. **Bóc resist, khắc seed.** Resist được hòa tan. Lớp seed và UBM còn phơi ra giữa các bump bị khắc bỏ, nếu không các bump sẽ bị nối tắt với nhau. Khắc xong phần lớp seed không nằm dưới trụ thì bump copper pillar mới hoàn chỉnh.
6. **Reflow mũ hàn.** Mũ hàn mạ ra có bề mặt nhám. Theo Indium, bước bóc resist dùng hóa chất ăn mòn mạnh để lại oxit và hydroxit thiếc trên bump, cộng với cặn hữu cơ kẹt trong bề mặt nhám. Reflow làm mũ hàn tròn lại, sạch hơn. Cũng theo nguồn này, nếu kim dò khi test wafer làm móp đỉnh bump, reflow lại giúp khôi phục hình bán cầu và tránh void trong mối hàn flip chip sau này.

Sau bumping, wafer thường được test điện (wafer sort), mài mỏng mặt sau nếu cần, rồi dán lên tape để cắt thành die.

## 4. Kiểm tra bump

Một wafer có hàng chục nghìn tới hàng triệu bump, nên kiểm tra chủ yếu bằng máy quang học tự động:

| Hạng mục | Kiểm tra cái gì | Vì sao quan trọng |
|---|---|---|
| Chiều cao bump | Từng bump và độ chênh trong một die (coplanarity) | Bump thấp hơn các bump xung quanh có thể không chạm [kem hàn](/material/kem-han-flux/) |
| Đường kính, vị trí | Lệch tâm so với pad, kích thước mũ hàn | Lệch nhiều thì dễ chạm bump bên cạnh khi chảy |
| Thiếu, dính, dị vật | Soi 2D toàn wafer | Hở mạch hoặc ngắn mạch chắc chắn |
| Độ bám | Shear test trên mẫu | Phát hiện UBM bám kém, khắc lẹm |
| Bản đồ wafer | Die nào đạt, die nào loại sau test | Mounter chỉ lấy die đạt theo bản đồ |

Phần lớn kết quả này đi theo wafer dưới dạng dữ liệu. FSE ở line chip attach thường chỉ thấy **wafer map** (bản đồ die đạt/loại) trong máy mounter.

## 5. Lỗi bump và chỗ chúng lộ ra ở line back-end

![Các lỗi bump thường gặp và hậu quả](b3-loi-bump.svg)

| Lỗi bump | Lộ ra ở đâu | Dấu hiệu khi xử lý |
|---|---|---|
| Chiều cao không đều | [Post-AOI](/back-end/post-aoi/), [X-ray](/back-end/x-ray/), test điện | Non-wet lặp lại ở cùng vị trí bump trên nhiều die cùng wafer |
| Thiếu bump | Test điện cuối line | Hở mạch đúng một chân, không phụ thuộc máy hay strip |
| Bump dính nhau | Post-AOI, X-ray | Bridging ở cùng cặp bump, có thể đã thấy trên ảnh die trước khi gắn |
| Mũ hàn oxy hóa | Post-AOI | Non-wet rải rác, tăng dần theo thời gian wafer nằm chờ |
| Đỉnh bump móp | X-ray, [CSAM](/back-end/csam/) | Void trong mối hàn |
| UBM khắc lẹm | Shear test, độ tin cậy | Bump bong sau chu kỳ nhiệt |

Điểm chung của lỗi đầu vào là **chúng đi theo wafer hoặc theo vị trí bump trên die**, không đi theo máy, nozzle hay strip. Khi gặp non-wet hay bridging, tách dữ liệu theo lot wafer và theo vị trí bump trước khi chỉnh profile reflow hay lực gắn:

- Lỗi chỉ xuất hiện với một lot wafer, đổi lot là hết: nghi đầu vào.
- Lỗi xuất hiện với mọi lot nhưng chỉ trên một máy hoặc một nozzle: nghi phía mình.
- Lỗi tăng dần theo thời gian wafer nằm chờ: nghi oxy hóa mũ hàn, xem lại điều kiện bảo quản (tủ nitơ, thời hạn sau khi mở bao).

Cách tách nguyên nhân kiểu này được nói kỹ hơn ở bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

## 6. Liên hệ với các máy trên line chip attach

- **Flip Chip Mounter.** Camera của mounter nhận dạng die qua bump hoặc mark. Bump bất thường về hình dạng hay độ sáng có thể làm sai nhận dạng. Lực gắn và độ phẳng đầu gắn quan trọng hơn khi bump là copper pillar, vì trụ đồng không sập xuống để bù chênh lệch như solder bump.
- **Printer và SPI.** Với copper pillar, lượng hàn trên mũ ít, nên mối nối dựa nhiều vào kem hàn in trên pad substrate. Thể tích kem đồng đều trở nên quan trọng hơn.
- **Reflow.** Profile phải đủ để mũ hàn và kem chảy, thấm ướt tốt, nhưng không quá nóng làm đồng khuếch tán mạnh vào mối hàn.
- **Underfill.** Copper pillar giữ khe hở ổn định, keo chảy đều hơn; nhưng pitch nhỏ thì khe giữa các bump hẹp, dễ kẹt void nếu deflux chưa sạch.

!!! note "Đọc thêm"
    - [Photolithography – in hình mạch lên wafer](/back-end/quang-khac/) – nền tảng của bước tạo khuôn resist
    - [Wafer Sort – kiểm từng die trên wafer](/back-end/wafer-sort/) – chặng probe test ngay sau bumping, nơi tạo wafer map
    - [Back Grinding – mài mỏng wafer](/back-end/back-grinding/) – tape bảo vệ phải ôm được bump khi mài mặt sau
    - [Flip Chip Mounter](/back-end/flip-chip-mounter/) – nơi die có bump được gắn lên substrate
    - [Reflow Oven](/back-end/reflow-oven/) – nơi mũ hàn và kem hàn chảy thành mối nối
    - [Vòng đời một con chip](/vong-doi/)

## Tài liệu tham khảo

- Ansys (Craig Hillman), [The Benefits and Risks of Copper Pillar Bumped Flip Chips](https://www.ansys.com/resource-center/white-paper/the-benefits-and-risks-of-copper-pillar-bumped-flip-chips)
- Indium Corporation blog, [Reflow of Copper Pillar Microbumps](https://www.indium.com/blog/reflow-of-copper-pillar-microbumps/)
- US 8659155, [Mechanisms for forming copper pillar bumps](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8659155)
- US 9142521, [Integrated circuit device including a copper pillar capped by barrier layer and method of forming the same](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9142521)
- US 7919406, [Structure and method for forming pillar bump structure having sidewall protection](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7919406)
- US 7829380, [Solder pillar bumping and a method of making the same](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7829380)
