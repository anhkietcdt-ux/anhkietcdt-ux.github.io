---
title: "Post-cure Inspection – soi die, fillet và keo sau khi sấy"
date: 2026-12-21
tags: [back-end, SiP, AOI, die attach, fillet, die tilt, bond line thickness, resin bleed-out]
summary: Trạm kiểm tra cuối line SiP lắp bằng keo đo vị trí và góc xoay của die, độ nghiêng, fillet, keo leo, resin bleed-out và linh kiện thụ động sau khi keo đã đóng rắn. Bài nói đo những gì, cái gì camera không thấy được, đặt tiêu chuẩn thế nào và cách lần ngược lỗi về các trạm phía trước.
draft: false
---
**Post-cure Inspection** là trạm soi cuối của [line SiP lắp bằng keo](/back-end/sip-die-attach/), sau lò sấy. Lúc này keo đã đóng rắn, die và linh kiện đã nằm cố định. Trạm này không sửa được gì; việc của nó là **phân loại unit đạt/lỗi** và **cho dữ liệu để sửa các trạm phía trước**.

Bài viết theo nguyên lý chung, **không theo một hãng máy cụ thể**.

## 1. Đo những gì

![Các đại lượng đo sau sấy](q0-do-gi.svg)

| Đại lượng | Ý nghĩa | Cần |
|---|---|---|
| Vị trí die (ΔX, ΔY) | Lệch so với vị trí danh nghĩa | Camera 2D |
| Góc xoay (θ) | Die xoay so với hướng chuẩn | Camera 2D |
| Độ nghiêng | Hai mép die cao thấp khác nhau | Đo chiều cao 3D |
| Chiều cao die, bond line thickness | Độ dày lớp keo dưới die | Đo chiều cao 3D, so với mặt substrate |
| Fillet | Gờ keo quanh mép die: có liền không, cao bao nhiêu | Camera 2D, tốt hơn là 3D |
| Keo leo, resin bleed-out | Keo hoặc nhựa loang ra khỏi vùng cho phép | Camera 2D, đèn phù hợp |
| Die nứt, mẻ cạnh | Hư hỏng từ lúc tách hoặc ép die | Camera độ phân giải cao |
| Linh kiện thụ động | Có xê dịch trong lúc sấy không | Camera 2D |

Một nhà sản xuất thiết bị đo bề mặt nêu các chỉ tiêu then chốt của gắn die bằng keo: **bond line thickness, độ nghiêng của die và độ chính xác vị trí**, cần được theo dõi tin cậy và lặp lại được. Từ dữ liệu bond line, có thể đánh giá tiếp bề rộng, chiều cao và góc dốc của fillet.

## 2. Fillet nói lên điều gì

![Fillet nhìn từ trên xuống](q1-fillet.svg)

Một sáng chế về kiểm tra die đã gắn mô tả cách fillet hình thành: keo lỏng được bơm lên vị trí gắn, die ép xuống, một phần keo bị đẩy ra khỏi phía dưới die và **phủ lên cạnh die tới một độ cao nhất định**, tạo thành gờ keo bao quanh die.

- **Fillet liền quanh die** cho thấy keo đã lan tới mép ở mọi phía.
- **Fillet đứt hoặc thiếu một phía** gợi ý phía đó dưới die có thể thiếu keo.
- **Fillet quá cao, keo leo lên mặt die** làm bẩn mặt die hoặc pad. Một sáng chế về gắn die đưa ra ví dụ giới hạn: chiều cao fillet nhỏ hơn khoảng 95% chiều cao die.

Fillet chỉ là **dấu hiệu bên ngoài**. Bên dưới die có thể vẫn có void dù fillet đẹp. Muốn biết độ phủ keo dưới die thì dùng [X-ray](/back-end/x-ray/) hoặc [CSAM](/back-end/csam/) lấy mẫu, không dùng camera.

## 3. Tiêu chuẩn đánh giá

- Tiêu chuẩn đạt/lỗi lấy từ **spec của sản phẩm và khách hàng**: giới hạn lệch, xoay, nghiêng, chiều cao fillet, vùng cấm keo.
- Với linh kiện độ tin cậy cao, phương pháp kiểm tra bằng mắt bên trong linh kiện của **MIL-STD-883** (các method 2010 và 2017) là tài liệu tham khảo thường được dùng cho tiêu chí gắn die. Bài này không chép tiêu chí, chỉ nêu để biết tìm ở đâu.
- Ngưỡng máy phải được kiểm chứng bằng **mẫu chuẩn**: vài unit đạt và vài unit lỗi đã biết, đo lặp lại để chắc máy phân biệt được (xem [MSA và Cpk khi buyoff máy](/chat-luong/cpk-buyoff-may/)).

## 4. Lần ngược lỗi về trạm phía trước

| Lỗi ở trạm cuối | Nghi trạm nào | Kiểm tra |
|---|---|---|
| Die lệch, xoay | [Die Bonder](/back-end/die-bonder/): hiệu chuẩn, camera, fiducial | Lỗi có theo một đầu gắn, một vùng strip không |
| Die nghiêng | Die Bonder (collet mòn, đầu gắn không phẳng) hoặc keo lệch tâm | Ảnh keo ở [Pre-bond Inspection](/back-end/pre-bond-inspection/) |
| Fillet thiếu một phía | Mẫu keo lệch, thiếu chấm | Ảnh keo ở trạm pre-bond |
| Fillet cao, keo leo | Keo nhiều hoặc ép sâu | Lượng keo ở máy bơm; lực ép ở máy gắn |
| Resin bleed-out tăng | Lô keo, bề mặt substrate (ví dụ sau xử lý plasma), nhiệt khi sấy | Lô vật liệu; profile lò [Epoxy Cure Oven](/back-end/epoxy-cure-oven/) |
| Die nứt, mẻ | Tách die (ejector) hoặc gắp, ép | Kim, nắp ejector; thông số đẩy |
| Linh kiện thụ động xê dịch | Va, rung trước khi vào lò; keo ít | Đường đi strip giữa các máy; lượng keo |

**Đừng chỉnh ngay máy ở trạm cuối.** Trạm này chỉ thấy kết quả. Lỗi thật thường nằm ở bơm keo, gắp linh kiện hoặc gắn die. Dữ liệu tốt nhất để khoanh vùng là ghép ảnh của cùng một unit ở trạm pre-bond và trạm cuối.

## 5. Bảo dưỡng và kiểm tra máy

- Lau kính, kiểm tra đèn; chạy mẫu chuẩn mỗi ca hoặc mỗi khi đổi sản phẩm.
- Hiệu chuẩn đo chiều cao (nếu có 3D) theo lịch của hãng, bằng mẫu có chiều cao biết trước.
- Theo dõi tỉ lệ báo lỗi giả: tăng đột ngột thường là do máy soi, không phải do sản phẩm.

!!! note "Đọc thêm"
    - [SiP Assembly bằng keo](/back-end/sip-die-attach/) – tổng quan line
    - [Pre-bond Inspection](/back-end/pre-bond-inspection/) – trạm soi trước khi gắn die
    - [Post-AOI](/back-end/post-aoi/) – trạm soi tương tự ở line flip chip

## Tài liệu tham khảo

- Polytec, [Die bonding – surface metrology](https://www.polytec.com/us/surface-metrology/areas-of-application/electronics-semiconductors-and-solar/die-bonding) (BLT, độ nghiêng, vị trí, fillet)
- USPTO, [Apparatus and method inspecting bonded semiconductor dice (US 11011435)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11011435) (fillet hình thành khi ép die)
- USPTO, [Die attach methods and semiconductor devices (US 10832992)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10832992) (ví dụ giới hạn chiều cao fillet)
- arXiv, [A Survey of Detection Methods for Die Attachment and Wire Bonding Defects in Integrated Circuit Manufacturing](https://arxiv.org/pdf/2206.07481)
- Wikipedia, [MIL-STD-883](https://en.wikipedia.org/wiki/MIL-STD-883)
- Q-Tech, [MIL-STD-883 Method 2017 – Internal visual (hybrid)](https://q-tech.com/wp-content/uploads/STD-883-2017.pdf)
- USPTO, [Treatment solution for reducing adhesive resin bleed (US 6432182)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6432182)
