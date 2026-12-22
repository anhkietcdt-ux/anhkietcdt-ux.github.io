---
title: "Kem hàn và flux trên line flip chip: đọc mã, chọn loại, bảo quản"
date: 2026-12-21
tags: [material, kem hàn, flux, J-STD-004, J-STD-005, no-clean, flux rửa nước, flip chip]
summary: Line flip chip dùng ba thứ có flux - kem hàn ở printer, flux nhúng ở flip chip attach và flux gắn bi. Bài giải thích kem hàn gồm gì, cỡ hạt Type 3 tới Type 8 và quy tắc 5 hạt, cách đọc mã flux kiểu ORL0, chọn no-clean hay rửa nước, cách bảo quản từng loại và các lỗi trên line bắt nguồn từ chúng.
draft: false
order: 3
---
Trên line flip chip có **ba chỗ dùng flux**, và cả ba đều quyết định chất lượng mối hàn: kem hàn in lên pad substrate, flux nhúng lên bump khi gắn die, và flux chấm lên pad trước khi gắn bi. Ba loại này khác nhau về cách dùng, cách bảo quản và cách rửa. Nhưng chúng được đọc mã, phân loại và gây lỗi theo những quy luật giống nhau.

Bài này nói về **vật liệu**. Cách máy in, nhúng và chấm flux xem ở các bài [Printer](/back-end/printer/), [Flip Chip Mounter](/back-end/flip-chip-mounter/), [Ball Mounter](/back-end/ball-mounter/). Bài viết theo nguyên lý chung, không theo sản phẩm của một hãng cụ thể. Con số là ví dụ từ tài liệu công khai; khi chạy thật luôn lấy theo datasheet của đúng vật liệu.

## 1. Ba loại flux trên line

![Ba chỗ dùng flux trên line flip chip](k0-ba-loai-flux.svg)

| | Kem hàn | Flux nhúng (dip flux) | Flux gắn bi |
|---|---|---|---|
| Công đoạn | Solder Paste Printing | Flip Chip Attach | Ball Attach |
| Dạng | Bột hàn trộn trong flux, đặc | Flux dẻo, dính (tacky), không có bột hàn | Flux dẻo hoặc lỏng, không có bột hàn |
| Cách đưa vào | In qua stencil | Bump nhúng vào một lớp flux mỏng trên khay | Chấm bằng pin hoặc in qua stencil |
| Việc chính | Cấp thêm hàn cho mối nối, phá oxit | Giữ die đứng yên tới khi reflow, phá oxit trên bump | Giữ bi trên pad, phá oxit |
| Cặn xử lý ở đâu | Deflux trước underfill | Deflux trước underfill | Rửa sau reflow bi (nếu là flux rửa nước) |

Một bài viết trên Semiconductor Digest nói rõ vai trò thứ hai của flux khi gắn flip chip: tạo bề mặt dính để giữ chip trên pad cho tới khi reflow. Sau khi hàn xong, cặn flux không còn giá trị gì, và có thể gây hại cho cấu trúc flip chip.

## 2. Kem hàn gồm gì

![Thành phần kem hàn](k1-thanh-phan.svg)

Kem hàn là **bột hàn** (những hạt hợp kim hàn rất nhỏ, gần tròn) trộn trong **flux** dạng sệt. Với kem in, bột hàn thường chiếm khoảng 88–90% khối lượng, nhưng chỉ khoảng một nửa thể tích vì kim loại nặng hơn flux nhiều. Đó là lý do nét in sau khi reflow chỉ còn khoảng một nửa chiều cao.

Phần flux trong kem gồm:

- **Nhựa** (rosin hoặc resin tổng hợp): tạo màng, giữ hình nét in, che bề mặt khỏi oxy khi nóng.
- **Chất hoạt hóa:** phá lớp oxit trên bột hàn và trên pad để hàn thấm ướt.
- **Dung môi:** chỉnh độ nhớt, bay hơi trong giai đoạn gia nhiệt của reflow.
- **Chất tạo lưu biến** (thixotropic agent): làm kem loãng ra khi bị gạt và đặc lại khi đứng yên, giúp kem lọt vào lỗ stencil rồi giữ nguyên hình, không chảy sệ.

Hợp kim phổ biến cho hàn không chì là **SAC305** (thiếc, 3% bạc, 0,5% đồng), nóng chảy quanh 217–220 °C. Hợp kim quyết định [profile reflow](/back-end/reflow-oven/); flux quyết định hàn có thấm ướt tốt và cặn để lại ra sao.

## 3. Cỡ hạt: Type 3 tới Type 8

![Cỡ hạt và lỗ stencil nhỏ nhất](k2-co-hat.svg)

IPC J-STD-005 phân loại bột hàn theo **dải cỡ hạt**, gọi là Type. Số Type càng lớn, hạt càng mịn. Type không nói gì về hợp kim hay chất lượng, chỉ nói về cỡ hạt.

| Type | Dải hạt chính (µm) | Lỗ stencil nhỏ nhất theo quy tắc 5 hạt (µm) |
|---|---|---|
| 3 | 25–45 | khoảng 225 |
| 4 | 20–38 | khoảng 190 |
| 5 | 15–25 | khoảng 125 |
| 6 | 5–15 | khoảng 75 |
| 7 | 2–11 (bảng đơn giản hóa) | khoảng 55 |
| 8 | 2–8 (bảng đơn giản hóa) | khoảng 40 |

Hai quy tắc kinh nghiệm để chọn Type:

- **Quy tắc 5 hạt:** chiều nhỏ nhất của lỗ stencil nên lớn hơn khoảng 5 lần hạt lớn nhất trong dải chính. Một bài của SMTA tính lỗ nhỏ nhất theo cách này: khoảng 9 mil cho Type 3, 7,5 mil cho Type 4, 5 mil cho Type 5, 3 mil cho Type 6.
- **Area ratio ≥ 0,66:** tỉ lệ giữa diện tích miệng lỗ và diện tích thành lỗ. Một nghiên cứu của IPC cho biết mức 0,66 được xác nhận bằng thí nghiệm với kem Type 3; với kem mịn hơn, thực tế thường dùng Type 4 hoặc 5 khi stencil có area ratio dưới 0,66.

Hạt càng mịn thì in càng tốt cho lỗ nhỏ, nhưng **tổng diện tích bề mặt oxit càng lớn**. Một nghiên cứu khác của IPC lưu ý khi cỡ hạt giảm, oxit trên bề mặt hạt bắt đầu ảnh hưởng tới hạn dùng và khả năng hàn. Vì vậy kem hạt càng mịn càng cần chú ý tới bảo quản và môi trường reflow. Nguyên tắc chung là **chọn loại hạt thô nhất mà vẫn in ổn định** được lỗ nhỏ nhất.

## 4. Đọc mã flux: ROL0, ORL0, ORH1…

![Cách đọc mã flux J-STD-004](k3-ma-flux.svg)

IPC J-STD-004 đặt cho mỗi loại flux một mã bốn ký tự:

- **Hai chữ đầu: thành phần chính** của phần không bay hơi: RO (rosin), RE (resin tổng hợp), OR (hữu cơ), IN (vô cơ). Flux vô cơ không dùng trong lắp ráp điện tử.
- **Chữ thứ ba: mức hoạt tính:** L (thấp), M (trung bình), H (cao). Mức này dựa trên kết quả nhiều phép thử: gương đồng, ăn mòn, điện trở cách điện bề mặt (SIR), di trú điện hóa và hàm lượng halide.
- **Số cuối: halide:** 0 là không có halide, 1 là có. Ngưỡng cụ thể thay đổi theo phiên bản của chuẩn.

Một số điểm dễ hiểu sai:

- **Mã quan trọng hơn tên thương mại.** Một kem bán dưới tên "no-clean" vẫn có thể mang mã gốc rosin. Muốn biết chắc, đọc mã trên datasheet.
- **"OR" không có nghĩa là rửa nước.** Theo J-STD-004B, flux được xếp loại theo thành phần chiếm tỉ lệ lớn nhất trong phần không bay hơi. Kem no-clean ít cặn hầu như không có rosin hay resin, nên nhà sản xuất chỉ còn cách xếp nó vào OR. Vì vậy cùng là OR, có thể là no-clean (ORL0) hoặc rửa nước hoạt tính cao (ORH1).
- **L0 không có nghĩa là không cần quan tâm tới cặn.** Nó chỉ nói cặn ít ăn mòn theo các phép thử chuẩn, trên bo mạch. Dưới die flip chip, cặn còn ảnh hưởng tới underfill (mục 5).

## 5. No-clean hay rửa nước?

Đây là quyết định của process và khách hàng, không phải của FSE. Nhưng FSE cần hiểu, vì nó quyết định cả công đoạn [Deflux](/back-end/deflux/) và nhiều lỗi ở underfill.

| | Flux rửa nước | Flux no-clean |
|---|---|---|
| Hoạt tính | Cao hơn, phá oxit mạnh | Thấp hơn |
| Cặn | Có tính ion, hút ẩm, ăn mòn; **bắt buộc rửa** | Ít, lành tính trên bo mạch |
| Trên flip chip | Rửa bằng nước DI là đủ nếu khe đủ lớn | Cặn dưới die có thể cản underfill |
| Rủi ro chính | Rửa không hết dưới die, nhất là khe hẹp | Underfill bám kém, bong lớp, void |

Một bài báo của IMAPS cho biết đa số nhà lắp ráp flip chip dùng flux rửa nước và chỉ dùng nước DI để rửa. Nhưng khe dưới die ngày càng hẹp nên việc rửa sạch hết càng khó, trong khi cặn có tính ion phải được rửa hết để tránh di trú điện hóa.

Phía no-clean cũng có rủi ro riêng:

- Cặn flux trên bề mặt die và substrate, chỗ tiếp xúc trực tiếp với underfill, có thể làm underfill **bám kém và bong lớp**.
- Một tổng quan về flux no-clean cho biết cặn không tương thích có thể cản dòng chảy của underfill, và khí thoát ra từ cặn khi cure gây void và bong lớp.

Vì thế xu hướng hiện nay là flux **siêu ít cặn** (ultralow residue) cho flip chip. Một trình bày tại hội nghị IMAPS 2015 chỉ ra rằng bước rửa không chỉ tốn tiền mà còn làm substrate cong vênh thêm trước khi underfill.

## 6. Bảo quản và xử lý

### 6.1 Kem hàn

| Bước | Thực hành | Lý do |
|---|---|---|
| Bảo quản | Tủ lạnh; một nhà sản xuất khuyến cáo 4–10 °C; một datasheet khác ghi 3–8 °C | Chậm phản ứng giữa flux và bột hàn, chậm tách lớp |
| Rã đông | Để nguyên nắp ở nhiệt độ phòng, thường từ 2 giờ trở lên, hũ lớn 4 giờ hoặc hơn | Mở khi lạnh thì hơi nước ngưng vào kem, gây bắn hàn và hạt hàn |
| Trước khi in | Khuấy nhẹ hũ kem khi đã về nhiệt độ phòng; kem dạng ống thường không cần | Đồng nhất lại độ nhớt |
| Trên stencil | Châm ít một và thường xuyên; theo dõi thời gian sống trên stencil | Một datasheet ghi hơn 8 giờ ở 30–45% RH nhưng chỉ khoảng 4 giờ ở 45–75% RH |
| Kem thừa | Không đổ kem đã dùng trên stencil trở lại hũ kem mới | Kem cũ đã hút ẩm, mất dung môi, lẫn bụi |
| Ghi nhận | Nhãn ghi giờ lấy khỏi tủ lạnh, giờ mở, giờ hết hạn trên stencil | Để tách lỗi theo thời gian vật liệu |

Chi tiết từng bước với hình minh họa có ở [Printer](/back-end/printer/), mục kem hàn.

### 6.2 Flux nhúng và flux gắn bi

- **Bảo quản theo datasheet.** Nhiều flux dạng dẻo để được ở nhiệt độ phòng hoặc trong tủ lạnh. Một số loại đặc biệt cần tủ đông: ví dụ hướng dẫn của một loại flux epoxy yêu cầu trữ ở **-15 °C trở xuống** và không để ở nhiệt độ phòng quá 8 giờ.
- **Trên khay, flux khô dần.** Dung môi bay hơi làm lớp flux dày và đặc lên, bump lấy lên nhiều flux hơn. Thay flux theo giờ, không chỉ châm thêm.
- **Độ dày lớp flux là thông số quy trình.** Ví dụ đã công bố cho dip flux: khoảng 35–45% chiều cao bump (xem [Flip Chip Mounter](/back-end/flip-chip-mounter/)).
- **Không lẫn loại.** Đổi từ flux rửa nước sang no-clean là đổi cả bước rửa phía sau, phải đánh giá lại toàn bộ.

## 7. Lỗi trên line bắt nguồn từ kem hàn và flux

| Dấu hiệu | Nghi vật liệu khi | Kiểm tra |
|---|---|---|
| In thiếu ở lỗ nhỏ, tăng dần trong ca | Kem khô trên stencil; độ ẩm cao; quá thời gian sống | Giờ mở kem; độ ẩm phòng; thử kem mới |
| Chảy sệ, bridging sau in | Kem chưa rã đông đủ hoặc bị làm nóng; khuấy quá lâu | Nhiệt độ kem khi lên máy; cách rã đông |
| Hạt hàn quanh mối nối sau reflow | Hơi nước trong kem; kem oxy hóa; hạt quá mịn với profile | Thời điểm mở nắp; hạn dùng; reflow N2 |
| Non-wet ở flip chip, đi theo giờ trên khay flux | Flux trên khay khô, lấy lên không đều | Giờ thay flux; đo độ dày lớp flux |
| Non-wet đi theo lô wafer | Mũ hàn bump bị oxy hóa (không phải flux) | Xem [Wafer Bumping](/back-end/bumping/) |
| Underfill void, bong lớp, chảy chậm | Cặn flux dưới die; rửa không hết | Hiệu quả rửa ở [Deflux](/back-end/deflux/); loại flux |
| Thiếu bi, bi lệch sau reflow | Flux gắn bi khô hoặc quá ít; bi oxy hóa | Giờ thay flux; điều kiện bảo quản bi |

## 8. Checklist khi nhận vật liệu mới hoặc đổi vật liệu

- Đúng mã sản phẩm, đúng **mã flux J-STD-004**, đúng **Type** bột hàn với yêu cầu của process.
- Hạn dùng còn đủ dài; thùng hàng còn lạnh nếu là vật liệu bảo quản lạnh.
- Vào tủ đúng nhiệt độ ngay khi nhận; sắp FIFO.
- Đổi nhà cung cấp hoặc đổi loại flux là **thay đổi quy trình**: phải đánh giá lại in, reflow, rửa và underfill, không chỉ chạy thử vài strip.
- Ghi lô vật liệu vào dữ liệu sản xuất để truy được khi có lỗi.

!!! note "Đọc thêm"
    - [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/)
    - [Underfill epoxy: từ tủ đông -40 °C tới lò cure](/material/underfill-epoxy/)
    - [Printer](/back-end/printer/) · [Flip Chip Mounter](/back-end/flip-chip-mounter/) · [Deflux](/back-end/deflux/) · [Ball Mounter](/back-end/ball-mounter/)

## Tài liệu tham khảo

- IPC, [J-STD-005B Requirements for Solder Pastes (mục lục)](https://www.ipc.org/TOC/IPC-J-STD-005B-TOC.pdf)
- IPC, [J-STD-004D Requirements for Soldering Fluxes (mục lục)](https://www.ipc.org/TOC/IPC-J-STD-004D-TOC.pdf)
- SMTA / SMTnet, [Size Matters: The Effects of Solder Powder Size on Solder Paste Performance](https://www.smtnet.com/library/files/upload/Effects-of-solder-powder-size-on-paste.pdf) (dải hạt và lỗ nhỏ nhất theo quy tắc 5 hạt)
- I-Connect007, [Size Matters: The Effects of Solder Powder Size on Solder Paste Performance](https://iconnect007.com//article/118243/size-matters-the-effects-of-solder-powder-size-on-solder-paste-performance/118246/smt)
- Slideshare, [Solder Paste Powder: When to Downsize](https://www.slideshare.net/slideshow/powder-column-final/51506354) (bảng đơn giản hóa Type 1–8)
- IPC, [Determining Area Ratio Rule for Type 4 and Type 5 Solder Paste](https://www.ipc.org/system/files/technical_resource/E10%26S33_01.pdf)
- IPC, [nghiên cứu về hiệu quả in theo cỡ hạt, quy tắc 5 hạt và area ratio 0,66](https://www.ipc.org/system/files/technical_resource/E39%26S05_03%20-%20Timothy%20O%27Neil.pdf)
- IPC, [bài tổng quan về J-STD-004 và phân loại flux](https://www.ipc.org/system/files/technical_resource/E29%26S01-2.pdf)
- Indium Corporation, [What a J-STD-004 classification of "OR" means and what it doesn't mean](https://www.indium.com/blog/what-a-j-std-004-classification-of-or-means-and-what-it-doesnt-mean/)
- JLCPCB, [Solder Paste Flux Types: No-Clean, Water-Soluble, Rosin](https://jlcpcb.com/blog/solder-paste-flux-types-no-clean-water-soluble-rosin)
- Semiconductor Digest, [bài về flux no-clean và hàn flip chip](https://sst.semiconductor-digest.com/?p=34065)
- IMAPS, [bài về rửa cặn flux rửa nước dưới linh kiện flip chip](https://imapsource.org/article/56533.pdf)
- IMAPS Device Packaging 2015, [trình bày về flux flip chip siêu ít cặn](https://imapsource.org/article/66807.pdf)
- Universiti Malaya, [Constituents and performance of no-clean flux for electronic solder](https://knova.um.edu.my/research_publications_2021_2025/12756/)
- Nordson EFD, [Solder FAQs](https://www.nordson.com/en/Divisions/EFD/Resources/Solder-FAQs) (nhiệt độ bảo quản kem hàn)
- Amtech, [TDS 4300](https://cdn.shopify.com/s/files/1/0623/1369/3434/files/TDS_4300_Rev_81816_inv_3.pdf) (thời gian sống trên stencil theo độ ẩm)
- Indium Corporation, [Procedures for Handling Epoxy Flux](https://documents.indium.com/qdynamo/download.php?docid=3081)
