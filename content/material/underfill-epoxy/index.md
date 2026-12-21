---
title: "Underfill epoxy: từ tủ đông -40 °C tới lò cure"
date: 2026-12-21
tags: [material, underfill, epoxy, bảo quản, rã đông, work life, cure, flip chip, back-end]
summary: Underfill là vật liệu khó tính nhất trên line flip chip - phải đông ở -40 °C, rã đông đúng cách, dùng hết trong vài chục giờ và không được đông lại. Bài đi qua cách đọc datasheet, chuỗi lạnh từ lúc nhận hàng tới lúc bỏ, cách ghi nhãn theo dõi, yêu cầu facility và các lỗi trên line bắt nguồn từ vật liệu.
draft: false
order: 2
---
Ở công đoạn Underfill & Cure, máy bơm và lò cure chỉ làm được tốt khi keo đến tay ở đúng trạng thái. Một syringe underfill trước khi lên máy đã trải qua: vận chuyển lạnh, nằm tủ đông, rã đông, rồi chạy trên máy với một đồng hồ đếm ngược. Sai ở bất kỳ bước nào, kết quả đều là void, thiếu keo hay keo chảy chậm, những lỗi rất giống lỗi do máy.

Bài này nói về **vật liệu**. Cách máy bơm keo xem ở [Underfill Dispenser](/back-end/underfill-dispenser/), cách lò sấy đóng rắn xem ở [Epoxy Cure Oven](/back-end/epoxy-cure-oven/). Con số trong bài lấy từ datasheet và tài liệu công khai, chỉ để minh họa. Khi chạy thật, luôn lấy theo datasheet của đúng vật liệu đang dùng.

## 1. Underfill là gì và vì sao khó bảo quản

Underfill mao dẫn (capillary underfill) là **epoxy một thành phần**: nhựa, chất đóng rắn và xúc tác đã trộn sẵn, cộng thêm một lượng lớn hạt độn silica. Hạt độn kéo hệ số giãn nở nhiệt (CTE) của keo về gần mối hàn, nhờ đó underfill chia được ứng suất ra khắp diện tích die.

Vì đã trộn sẵn, **phản ứng đóng rắn chạy ngay từ lúc sản xuất**, chỉ là rất chậm khi lạnh. Nhiệt độ càng cao, phản ứng càng nhanh, keo càng đặc dần. Toàn bộ chuyện bảo quản thực chất là kìm phản ứng này lại cho tới khi keo ra khỏi van bơm.

## 2. Đọc datasheet: những dòng cần chú ý

Ví dụ từ datasheet của một underfill capillary thương mại:

| Mục | Giá trị trong datasheet | Ý nghĩa ở hiện trường |
|---|---|---|
| Bảo quản | -40 °C, bao bì chưa mở, nơi khô | Cần tủ đông sâu, không phải tủ lạnh thường |
| Shelf life | 274 ngày ở -40 °C | Đồng hồ thứ nhất, theo ngày, in trên nhãn |
| Work life | 24 giờ ở 25 °C | Đồng hồ thứ hai, theo giờ, bắt đầu sau rã đông |
| Rã đông | Để syringe về nhiệt độ phòng trước khi dùng; dựng đứng khi rã đông; không đông lại sau khi đã rã đông | Cần khu rã đông và quy định rõ |
| Độ nhớt | 3.500 mPa·s ở 25 °C | Độ nhớt đo ở 25 °C; trên máy keo được gia nhiệt nên loãng hơn nhiều |
| Nhiệt độ substrate khi bơm | 60–80 °C | Đặt nhiệt bàn và kiểm tra bằng đo bề mặt strip |
| Cure | 7 phút ở 160 °C (nhiệt độ substrate) | Datasheet ghi là hướng dẫn; thời gian thực phụ thuộc lò và lượng tải |
| Hạt độn | 60% khối lượng | Hạt độn lắng nếu để lâu, nhất là khi đã rã đông |
| Tg, CTE | Tg 127 °C; CTE 28 ppm/°C dưới Tg, 105 ppm/°C trên Tg | Thông số cho thiết kế độ tin cậy, FSE ít đụng tới |

Datasheet đó còn lưu ý: **keo đã lấy ra khỏi bao bì có thể đã bị nhiễm bẩn, không được đổ ngược vào bao bì gốc**.

## 3. Chuỗi lạnh: từ lúc nhận hàng tới lúc bỏ

![Chuỗi lạnh của underfill](u0-chuoi-lanh.svg)

### 3.1 Nhận hàng

- Underfill thường được gửi trong thùng giữ lạnh. Khi nhận, kiểm tra ngay chất làm lạnh còn hay không và nhiệt độ trong thùng, trước khi ký nhận.
- Đưa vào tủ đông **ngay**, không để thùng nằm ở khu nhận hàng chờ người kho.
- Nếu thùng đến nơi đã ấm, cách ly lô đó và hỏi nhà cung cấp. Đừng dùng thử "xem sao".

### 3.2 Tủ đông

- Tủ đông sâu đạt -40 °C, **có báo động nhiệt độ và ghi log**. Tủ đông dân dụng thường chỉ khoảng -18 °C.
- Sắp xếp theo **FIFO** (vào trước ra trước), theo hạn dùng in trên nhãn.
- Hạn chế mở cửa lâu; không để tủ quá đầy làm khí lạnh không lưu thông.
- Có phương án khi mất điện: tủ đông được cấp nguồn dự phòng, hoặc quy định rõ trong bao lâu thì phải chuyển vật tư đi và đánh giá lại.

### 3.3 Rã đông

Mục đích: keo về nhiệt độ phòng **mà không có hơi nước ngưng tụ vào keo**.

- **Không mở nắp, không tháo đầu syringe khi còn lạnh.** Bề mặt lạnh làm hơi nước trong không khí ngưng tụ. Một hướng dẫn về epoxy một thành phần cũng nhấn mạnh phải để vật liệu cân bằng với nhiệt độ phòng trước khi mở để tránh ngưng tụ.
- **Dựng đứng syringe** khi rã đông, như datasheet yêu cầu.
- **Thời gian rã đông theo datasheet và cỡ syringe.** Một luận văn về underfill ghi vật liệu được giữ ở -40 °C cho tới 1 giờ trước khi dùng; 1 giờ là thời gian nhà sản xuất khuyến cáo và đủ để vật liệu về nhiệt độ phòng trong trường hợp đó. Syringe lớn hơn cần lâu hơn.
- **Không làm nóng nhanh** bằng máy sấy, đặt lên máy nóng hay ngâm nước ấm. Làm ấm cục bộ sẽ đẩy nhanh phản ứng ở lớp ngoài.
- **Không đông lại.** Keo đã rã đông thì hoặc dùng, hoặc bỏ.

### 3.4 Trên máy: work life

- Work life là thời gian keo dùng được ở nhiệt độ phòng sau khi rã đông. Hết work life thì keo đặc hơn, chảy chậm hơn, dù vẫn bơm ra được.
- Trên máy, keo thường được gia nhiệt ở van hoặc ống. **Nhiệt độ đó làm phản ứng nhanh hơn 25 °C**, nên thời gian dùng thực tế trên máy có thể ngắn hơn work life ghi trong datasheet. Nhà máy nên xác nhận bằng thử nghiệm (đo độ nhớt hoặc thời gian chảy theo giờ) và ghi vào quy định.
- Khi dừng máy lâu (nghỉ ca, chờ hàng), xem lại quy định: có cần xả keo trong van, thay syringe hay hạ nhiệt van không.

### 3.5 Hết hạn và loại bỏ

- Syringe hết work life thì **bỏ**, kể cả còn keo. Không trộn keo cũ với keo mới.
- Underfill chưa đóng rắn là chất thải hóa chất. Phân loại và thu gom theo quy định của nhà máy, không bỏ vào rác thường.

## 4. Nhãn theo dõi

![Ví dụ nhãn theo dõi một syringe](u1-nhan.svg)

Mỗi syringe nên có một nhãn ghi giờ do người rã đông dán. Ít nhất gồm:

- Mã vật liệu và số lô; hạn dùng của nhà sản xuất.
- Giờ lấy khỏi tủ đông; giờ rã đông xong (bắt đầu dùng).
- Giờ hết work life, viết sẵn để người vận hành không phải tự tính.
- Người rã đông.

Nhiều nhà máy quản lý bằng hệ thống MES hoặc mã vạch: quét syringe khi lấy khỏi tủ và khi gắn lên máy; máy hoặc hệ thống tự chặn khi syringe quá giờ. Khi lắp máy, nên hỏi khách có cần kết nối tính năng này không.

## 5. Không chỉ keo: hơi ẩm trên substrate

Keo được bảo quản hoàn hảo vẫn có thể cho void nếu **substrate ẩm**. Một sáng chế về gắn flip chip mô tả cơ chế: hơi ẩm trên bề mặt substrate đi vào underfill chưa đóng rắn, bay hơi khi cure và tạo void mà keo xung quanh không lấp lại được.

Vì vậy, chuỗi chuẩn bị cho underfill gồm cả:

- Substrate được bảo quản khô và sấy khi cần theo [bản đồ vật tư](/material/ban-do-vat-tu/), mục Bare Substrate.
- Flux được rửa sạch ở [Deflux](/back-end/deflux/) và strip được sấy khô sau rửa.
- Thời gian từ deflux tới bơm underfill không quá dài để strip không hút ẩm trở lại.

Ví dụ trong luận văn nói ở trên: bo được sấy 125 °C trong 3 giờ để đuổi ẩm, giữ trong tủ hút ẩm và lắp ráp trong vòng 2 giờ sau đó. Con số này là của thí nghiệm đó, không phải quy định chung.

## 6. Yêu cầu facility cho công đoạn underfill

| Hạng mục | Yêu cầu | Lý do |
|---|---|---|
| Tủ đông | Đạt nhiệt độ bảo quản theo datasheet (ví dụ -40 °C), có báo động, ghi log | Shelf life chỉ đúng ở nhiệt độ đó |
| Nguồn dự phòng | UPS hoặc máy phát cho tủ đông | Mất điện vài giờ có thể mất cả lô keo |
| Khu rã đông | Giá dựng đứng syringe, đồng hồ, nhãn; tránh nguồn nhiệt và gió lạnh | Rã đông đều, có kiểm soát thời gian |
| Phòng | Nhiệt độ và độ ẩm ổn định | Work life tính ở 25 °C; phòng nóng hơn thì keo hỏng sớm hơn |
| CDA | Áp ổn định, khô, sạch | Van bơm dùng khí nén; áp dao động là lượng keo dao động |
| Gia nhiệt bàn | Nhiệt độ substrate đúng dải datasheet | Độ nhớt và tốc độ chảy phụ thuộc mạnh vào nhiệt |
| Lò cure | Đủ nhiệt, đủ thời gian, có hút khí thải; N2 nếu quy trình yêu cầu | Xem [Epoxy Cure Oven](/back-end/epoxy-cure-oven/) |
| Chất thải | Thùng chứa chất thải hóa chất riêng | Keo chưa đóng rắn, giẻ lau dính keo |

## 7. Lỗi trên line bắt nguồn từ vật liệu

![Lỗi do vật liệu và dấu hiệu trên line](u2-loi-vat-lieu.svg)

| Dấu hiệu | Nghi vật liệu khi | Kiểm tra |
|---|---|---|
| Lượng keo dao động ở các strip đầu sau khi thay syringe | Syringe chưa rã đông đủ | Giờ trên nhãn; cân lượng keo theo thời gian |
| Thời gian chảy hết tăng dần trong ca, void tăng theo giờ | Keo gần hoặc quá work life; van quá nóng | Giờ rã đông; nhiệt độ van; thử syringe mới |
| Void rải rác, không theo vị trí | Bọt khí trong syringe hoặc trong van | Xả keo, kiểm tra đường keo trên mẫu; cách lắp syringe |
| Void sau cure, bong lớp | Substrate ẩm; flux chưa sạch | Thời gian chờ sau deflux; lịch sấy substrate; [CSAM](/back-end/csam/) theo lô |
| Lỗi chỉ xuất hiện với một lô keo | Lô vật liệu, hoặc lô đó từng bị ấm khi vận chuyển | Hồ sơ nhận hàng; thử lô khác trên cùng máy |

Cách tách lỗi giống như với mọi vật tư: **lỗi đi theo lô hay theo giờ của vật liệu, hay đi theo máy**. Đổi syringe mới cùng lô, rồi đổi lô khác, trước khi đụng vào thông số máy.

## 8. Checklist nhanh

- Tủ đông đúng nhiệt độ, có báo động, có log, có nguồn dự phòng
- FIFO theo hạn dùng; không có syringe quá hạn trong tủ
- Rã đông dựng đứng, đậy kín, đủ thời gian, không làm nóng nhanh
- Nhãn ghi giờ rã đông và giờ hết work life
- Không đông lại, không đổ keo ngược vào bao bì
- Substrate khô, flux đã rửa sạch, thời gian chờ trước khi bơm trong giới hạn
- Keo hết hạn và giẻ lau bỏ vào thùng chất thải hóa chất

!!! note "Đọc thêm"
    - [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/)
    - [Underfill Dispenser](/back-end/underfill-dispenser/)
    - [Epoxy Cure Oven](/back-end/epoxy-cure-oven/)
    - [CSAM](/back-end/csam/)
    - [EMC: bảo quản lạnh, rã đông, floor life, gel time và spiral flow](/material/emc/)

## Tài liệu tham khảo

- Henkel, [LOCTITE ECCOBOND UF 3912 – Technical Data Sheet](https://www.mouser.com/datasheet/2/773/ECCOBOND_UF_3912_EN-2328217.pdf) (bảo quản, rã đông, work life, nhiệt độ substrate, cure, tính chất)
- Georgia Institute of Technology, [Evaluation, Optimization, and Reliability of No-Flow Underfill Process (luận văn thạc sĩ)](https://core.ac.uk/download/4675267.pdf) (bảo quản -40 °C, rã đông 1 giờ, sấy bo trước lắp ráp)
- Incure, [One-Part Epoxy Storage and Shelf Life – A Procurement Guide](https://incurelab.com/wp/one-part-epoxy-storage-and-shelf-life-what-every-procurement-team-should-know) (để về nhiệt độ phòng trước khi mở, tránh ngưng tụ)
- USPTO, [Flip chip mounting method which avoids void formation between a semiconductor chip and a substrate (US 6841415)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6841415) (hơi ẩm trên substrate gây void khi cure)
- USPTO, [Vacuum assisted underfill process and apparatus for semiconductor package fabrication (US 5998242)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5998242) (void do khí và ẩm bị nhốt, cặn flux)
- IPC, [J-STD-030A: Selection and Application of Board Level Underfill Materials (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+J-STD-030A-2014.pdf)
- NASA NEPP (JPL), [Underfill Optimization for FPGA Package Assembly](https://nepp.nasa.gov/files/23820/12_139_JPL_Ghaffarian_BOK%20Underfill%20Optimization%20for%20FPGA%20Package%20Assembly%20jpl%20pub%2012_13%20rec%209_29_12.pdf)
