---
title: "Passive Placement – gắn linh kiện thụ động từ tape and reel lên keo"
date: 2026-12-21
tags: [back-end, SiP, pick-and-place, tape and reel, feeder, nozzle, linh kiện thụ động, keo dẫn điện]
summary: Máy pick-and-place trong line SiP lắp bằng keo gắn tụ, điện trở, cuộn cảm SMD từ tape and reel lên các chấm keo dẫn điện. Bài đi qua chu kỳ máy, cấu tạo, băng tape and reel, vì sao đặt lên keo khó hơn đặt lên kem hàn, các lỗi gắp và đặt, bảo dưỡng nozzle và feeder.
draft: false
---
Trong [line SiP lắp bằng keo](/back-end/sip-die-attach/), máy **pick-and-place** đứng ngay sau các máy bơm keo dẫn điện. Việc của nó là lấy từng linh kiện thụ động (tụ, điện trở, cuộn cảm SMD) từ cuộn băng và đặt chính xác lên các chấm keo còn ướt. Một SiP có thể chứa rất nhiều linh kiện thụ động, nên đây thường là máy có số lần đặt nhiều nhất line.

Bài viết theo nguyên lý chung của máy gắn linh kiện, **không theo một hãng cụ thể**.

## 1. Chu kỳ máy

![Chu kỳ gắn một linh kiện](p0-chu-ky.svg)

Một sáng chế về máy pick-and-place mô tả chu kỳ cơ bản:

1. Đầu gắp di chuyển tới điểm gắp. Nozzle hạ xuống sát linh kiện rồi bật chân không, hút linh kiện dính vào đầu nozzle.
2. Bộ cấp (feeder) phải đưa linh kiện kế tiếp vào đúng điểm gắp ngay sau đó.
3. Máy đo vị trí linh kiện trên nozzle, bù lệch, rồi đặt linh kiện xuống strip. Phần mô tả chi tiết của cùng sáng chế dùng ảnh chụp sau khi gắp để tìm độ lệch của linh kiện so với tâm nozzle.

Máy không chỉ phải chạy rất nhanh mà còn phải đặt rất chính xác. Theo một bài kỹ thuật về bảo dưỡng nozzle, nozzle của máy pick-and-place có thể chuyển hàng chục nghìn linh kiện mỗi giờ.

## 2. Cấu tạo

| Bộ phận | Làm gì | Hay hỏng gì |
|---|---|---|
| Feeder (bộ cấp băng) | Kéo băng từng bước, bóc băng nắp, đưa ô linh kiện tới điểm gắp | Bước kéo lệch, lò xo yếu, nắp băng kẹt |
| Đầu gắp và nozzle | Hút linh kiện bằng chân không, đặt xuống | Nozzle mòn, mẻ, tắc; rò chân không |
| Camera dưới (nhìn lên) | Chụp linh kiện trên nozzle để đo lệch, góc, kích thước | Bẩn kính, đèn yếu, lệch hiệu chuẩn |
| Camera trên (nhìn xuống) | Đọc fiducial của strip để biết vị trí từng unit | Fiducial mờ, strip cong |
| Băng tải, kẹp strip | Giữ strip phẳng và cố định khi đặt | Kẹp yếu, strip cong làm sai chiều cao đặt |
| Hệ chân không, CDA | Cấp chân không cho nozzle, khí nén cho cơ cấu | Áp tụt, lọc bẩn |

## 3. Tape and reel: linh kiện đến máy thế nào

![Băng tape and reel](p1-bang-tape.svg)

Linh kiện thụ động được đóng gói trong **băng** (carrier tape) có các ô chứa, phủ **băng nắp** (cover tape), cuộn trên reel. Kích thước băng theo các chuẩn EIA-481 và IEC 60286-3: chuẩn quy định bề rộng băng, lỗ kéo, khoảng cách ô và cỡ reel.

- **Bề rộng và khoảng cách ô:** ký hiệu kiểu W8P2 nghĩa là băng rộng 8 mm, ô cách nhau 2 mm. Theo một tài liệu của hiệp hội ECIA, W8P2 là dạng đang dùng phổ biến trên thị trường cho linh kiện chip cỡ nhỏ; dạng W8P1 (ô cách 1 mm) hiện có cho cỡ 0402 và 0201 inch, chứa gấp đôi số linh kiện mỗi cuộn.
- **Linh kiện rất nhỏ:** một nhà sản xuất tụ gốm ghi cỡ 0201 inch là 0,6 × 0,3 mm. Với linh kiện siêu nhỏ có băng nhựa dập nổi rộng 4 mm theo chuẩn EIA-971.
- **Băng giấy và băng nhựa:** băng giấy có ô đục lỗ (rộng 8 và 12 mm) dùng cho linh kiện thụ động nhỏ, dẹt; băng nhựa có ô dập nổi giữ được linh kiện cao hơn, dùng cho IC và linh kiện lớn. Linh kiện cần chống tĩnh điện thường đi băng nhựa đen.

Mỗi kiểu băng cần đúng loại feeder và đúng cài đặt bước kéo. Lắp sai feeder hoặc sai bước là lỗi gắp hàng loạt ngay từ đầu cuộn.

## 4. Đặt lên keo khác đặt lên kem hàn

![Lực đặt linh kiện lên keo](p2-luc-dat.svg)

Với kem hàn, linh kiện lệch một chút vẫn được hàn chảy kéo về giữa pad khi reflow. **Với keo thì không:** keo đóng rắn giữ linh kiện đúng chỗ nó được đặt. Vì vậy ở line keo:

- **Độ chính xác đặt quan trọng hơn.** Lệch bao nhiêu khi đặt thì lệch bấy nhiêu sau khi sấy.
- **Lực và chiều cao đặt phải đúng.** Ép mạnh làm keo bị đẩy tràn sang hai bên; vì keo dẫn điện có hạt bạc, keo tràn nối hai đầu linh kiện là ngắn mạch. Ép nhẹ thì đầu linh kiện không chạm đủ keo.
- **Strip phải phẳng.** Strip cong làm chiều cao đặt thật khác chiều cao trong recipe, nên lực đặt thay đổi theo vị trí trên strip.
- **Linh kiện có thể trôi trên keo ướt** nếu strip bị rung, va trước khi vào lò sấy.

## 5. Lỗi thường gặp

| Lỗi | Nguyên nhân thường gặp | Kiểm tra |
|---|---|---|
| Không gắp được (no pick) | Feeder kéo sai bước, nắp băng chưa bóc, nozzle tắc, rò chân không | Đèn feeder, vị trí ô so với điểm gắp, đo chân không ở nozzle |
| Rơi linh kiện trên đường đi | Chân không yếu, nozzle mòn hoặc sai cỡ, điểm gắp trên linh kiện không đúng | Đổi nozzle, kiểm tra lọc và ống chân không, điểm gắp trong dữ liệu linh kiện |
| Nozzle kẹt, không về vị trí | Chiều cao linh kiện trong chương trình sai, nozzle mòn quá dung sai, sai dung sai chiều dài | Dữ liệu chiều cao linh kiện, đo chiều dài nozzle |
| Camera loại nhiều | Linh kiện không tới nozzle ở một tư thế ổn định, mặt nozzle hoặc đĩa phản quang bẩn hay xuống cấp, chiều cao nozzle sai, đèn camera yếu | Ảnh camera dưới, độ sạch nozzle, chiều cao nozzle |
| Linh kiện xoay, lệch sau đặt | Linh kiện xoay trên nozzle, hiệu chuẩn lệch, strip cong | Hiệu chuẩn đầu gắp, độ phẳng strip |
| Keo tràn nối hai đầu | Ép quá mạnh, chấm keo to | Lực, chiều cao đặt; lượng keo ở máy bơm |
| Sai linh kiện, sai cực tính | Lắp nhầm cuộn, lắp feeder sai vị trí | Quét mã cuộn khi lắp, đối chiếu với chương trình |

Theo một bài về bảo dưỡng nozzle, **mất chân không** có thể làm nozzle không gắp được linh kiện từ feeder, hoặc làm linh kiện xê dịch trên nozzle khi di chuyển. Một nguyên nhân chính là chất lượng nozzle không được duy trì. Bài đó cũng liệt kê một nguyên nhân làm tăng tỉ lệ loại ở trạm kiểm tra: **linh kiện không được đưa tới nozzle ở một tư thế ổn định**, tức là vấn đề có thể nằm ở feeder chứ không ở đầu gắp.

## 6. Bảo dưỡng

- **Nozzle:** vệ sinh định kỳ, kiểm tra đầu nozzle dưới kính phóng đại, thay khi mòn hoặc mẻ. Giữ đúng cỡ nozzle cho từng cỡ linh kiện.
- **Feeder:** vệ sinh đường băng, kiểm tra bước kéo và vị trí điểm gắp bằng dụng cụ hiệu chuẩn feeder của hãng.
- **Chân không:** thay lọc, kiểm tra rò.
- **Camera:** lau kính, kiểm tra đèn, chạy lại hiệu chuẩn theo lịch của hãng.

!!! note "Theo dõi lượng bù, không chỉ lỗi"
    Máy tự bù lệch khi gắp nên nozzle hoặc feeder bắt đầu có vấn đề vẫn có thể chạy "bình thường". Một sáng chế về máy gắn linh kiện chỉ ra chính điều này: vì vị trí nozzle đã được bù, hệ thống có thể kết luận không có trục trặc dù nozzle hoặc feeder thực ra đã cần bảo dưỡng. Nếu máy cho xem **lượng bù theo từng nozzle và từng feeder**, theo dõi xu hướng của nó để bảo dưỡng trước khi lỗi xuất hiện.

!!! note "Đọc thêm"
    - [SiP Assembly bằng keo](/back-end/sip-die-attach/) – tổng quan line
    - [Advance Dispenser](/back-end/advance-dispenser/) – máy bơm keo phía trước
    - [Pre-bond Inspection](/back-end/pre-bond-inspection/) – trạm soi ngay sau
    - [Lỗi chập chờn](/ghi-chep/loi-chap-chon/) – khi lỗi gắp xuất hiện rồi tự hết

## Tài liệu tham khảo

- USPTO, [Pick and place machine with improved component pick image processing (US 7545514)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7545514) (chu kỳ gắp, đặt, feeder)
- USPTO, [Component mounting device, method, and system that controls head based on degree of malfunction (US 11307567)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11307567) (lượng bù che trục trặc của nozzle, feeder)
- I-Connect007, [SMT Preventive Maintenance: Stop 5 Major Problems with Pick-and-Place Nozzles](https://iconnect007.com/article/52613/smt-preventive-maintenance-stop-5-major-problems-with-pickandplace-nozzles/52616/smt)
- ECIA, [Environmentally Friendly Narrow Pitch Tape](https://www.ecianow.org/assets/docs/EIAStandards/V1%20No7_%20Environmentally%20Friendly%20Narrow%20Pitch%20Tape_R2023.pdf) (W8P2, W8P1)
- ECIA, [danh mục chuẩn xử lý linh kiện tự động (EIA-481, EIA-971)](https://ecia.memberclicks.net/assets/docs/EIAStandards/1.2.1_Automated%20Component%20Handling%20Standards_2020-05-20.pdf)
- IEC, [IEC 60286-3 (trang xem trước)](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec60286-3{ed6.0.RLV}en.pdf)
- Murata, [Pocket taping / narrow-pitch paper tape](https://www.murata.com/en-global/products/capacitor/ceramiccapacitor/library/packaging/pockettaping) (kích thước 0201, 0402)
- Averroes, [Tape and Reel Packaging: Carrier Tape, Cover Tape, Reels and EIA-481](https://averroes.ai/blog/tape-and-reel-packaging) (băng giấy và băng nhựa dập nổi)
