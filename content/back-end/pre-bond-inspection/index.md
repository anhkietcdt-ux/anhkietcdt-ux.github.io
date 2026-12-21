---
title: "Pre-bond Inspection – soi keo và linh kiện trước khi gắn die"
date: 2026-12-21
tags: [back-end, SiP, AOI, dispense inspection, die attach, keo dẫn điện, linh kiện thụ động]
summary: Trạm kiểm tra trước khi gắn die trong line SiP lắp bằng keo soi chấm keo gắn die, keo dẫn điện và linh kiện thụ động, rồi báo cho máy gắn die bỏ qua unit lỗi. Bài nói vì sao đây là điểm kiểm tra rẻ nhất line, soi những gì, 2D và 3D khác nhau ra sao, cách đặt ngưỡng và khoanh vùng lỗi.
draft: false
---
Trong [line SiP lắp bằng keo](/back-end/sip-die-attach/), trạm **Pre-bond Inspection** đứng giữa các máy bơm và gắp linh kiện ở phía trước, và [Die Bonder](/back-end/die-bonder/) ở phía sau. Đây là máy soi quang học tự động (AOI) chụp từng unit và so với tiêu chuẩn.

Bài viết theo nguyên lý chung, **không theo một hãng máy cụ thể**.

## 1. Vì sao đặt trạm soi ở đây

Lúc strip tới trạm này, die (thứ đắt nhất trong package) **chưa được gắn**. Lỗi bắt được ở đây có thể:

- **Đánh dấu unit lỗi** để máy gắn die bỏ qua, không phí die tốt.
- **Phản hồi ngay cho máy bơm và máy gắp linh kiện**, trước khi cả lô bị ảnh hưởng.

Sau khi sấy thì keo đã đóng rắn, gần như không sửa được nữa. Vì vậy kiểm tra ở trạm này đáng tiền hơn kiểm tra ở cuối line.

## 2. Soi những gì

![Những lỗi trạm pre-bond cần bắt](c0-soi-gi.svg)

| Đối tượng | Kiểm tra | Lỗi bắt được |
|---|---|---|
| Keo gắn die | Có hay không từng chấm, vị trí, diện tích, hình dạng mẫu; với máy 3D: chiều cao, thể tích | Thiếu chấm, chấm nhỏ, lệch, mẫu sai |
| Keo dẫn điện | Diện tích, vị trí, keo tràn giữa hai pad | Keo tràn nối hai đầu (ngắn mạch), thiếu keo |
| Linh kiện thụ động | Có hay không, vị trí, góc xoay, cực tính (nếu có) | Thiếu, lệch, xoay, sai cực tính |
| Vùng cấm | Keo hoặc dị vật nằm trong vùng không được có | Keo bắn, dị vật |

Một bài tổng quan về phát hiện lỗi die attach liệt kê các lỗi hay gặp nhất: die đặt lệch, **keo thừa hoặc thiếu**. Phần keo là thứ trạm này bắt được trước khi die che mất.

## 3. 2D hay 3D

![So sánh soi 2D và đo 3D](c1-2d-3d.svg)

Một nhà sản xuất máy đo 3D tóm tắt các biến số làm quá trình bơm keo dao động:

- Độ nhớt của vật liệu thay đổi theo nhiệt độ và tuổi của keo, nên lượng keo chảy ra khỏi vòi thay đổi.
- Tốc độ và áp suất bơm trôi dần theo thời gian, làm thay đổi thể tích và vị trí chấm keo.
- Bơm thừa là lãng phí vật liệu đắt tiền và có thể phải sửa.

Camera 2D thấy được diện tích chấm keo nhưng **không biết keo dày bao nhiêu**. Chấm keo thấp mà rộng có thể đủ diện tích nhưng thiếu thể tích. Máy đo 3D đo được chiều cao và thể tích nên bắt được loại lỗi này, đổi lại chậm và đắt hơn. Nhiều line dùng 2D cho trạm này, rồi kiểm soát thể tích keo bằng [hiệu chuẩn khối lượng ở máy bơm](/back-end/advance-dispenser/).

## 4. Đặt ngưỡng

- **Ngưỡng theo spec của sản phẩm**, không phải theo cảm giác. Ví dụ: diện tích chấm keo trong khoảng cho phép, độ lệch linh kiện so với pad không quá một tỉ lệ nhất định.
- **Ngưỡng chặt quá thì báo lỗi giả nhiều**, người vận hành quen bấm bỏ qua và bỏ sót lỗi thật. **Ngưỡng lỏng quá thì lọt lỗi** xuống máy gắn die.
- Mỗi lần đổi lô keo, đổi kim bơm hay đổi mẫu bơm, xem lại phân bố kết quả đo: ngưỡng cũ có thể không còn phù hợp.
- Lưu ảnh lỗi và kết quả đo để dùng cho [SPC](/chat-luong/cpk-buyoff-may/) và khoanh vùng sau này.

## 5. Khoanh vùng khi lỗi tăng

| Dấu hiệu | Nghi | Kiểm tra |
|---|---|---|
| Thiếu chấm keo ở cùng vị trí trên mọi unit | Chương trình bơm, kim hoặc van tắc một phần | Chương trình bơm, đường keo trên mẫu thử |
| Chấm keo nhỏ dần theo giờ | Keo gần hết thời gian sử dụng, nhiệt van thay đổi | Giờ rã đông trên nhãn syringe, nhiệt độ van |
| Keo tràn ở linh kiện | Chấm keo to hoặc máy gắp ép mạnh | Ảnh trước và sau khi gắp; lực đặt |
| Linh kiện lệch theo một feeder, một nozzle | Feeder hoặc nozzle | Dữ liệu lỗi theo feeder/nozzle ở [Passive Placement](/back-end/passive-placement/) |
| Báo lỗi tăng đột ngột ở mọi loại | Ánh sáng, camera, chương trình soi vừa đổi | Ảnh mẫu chuẩn (golden), lịch sử thay đổi chương trình |

**Đối chiếu ảnh với mẫu thật** trước khi chỉnh máy phía trước: lỗi giả do đèn yếu hay ngưỡng sai trông y hệt lỗi thật trên màn hình.

## 6. Dữ liệu đi theo strip

- Kết quả từng unit (đạt, lỗi) phải được chuyển cho máy gắn die, bằng dữ liệu theo mã strip hoặc qua hệ thống của nhà máy.
- Nếu đường dữ liệu đứt, máy gắn die sẽ gắn die tốt vào unit lỗi. Khi lắp hoặc sửa line, kiểm tra đường dữ liệu này bằng một strip có unit bị đánh dấu cố ý.

!!! note "Đọc thêm"
    - [SiP Assembly bằng keo](/back-end/sip-die-attach/) – tổng quan line
    - [Post-cure Inspection](/back-end/post-cure-inspection/) – trạm soi cuối line
    - [Pre-AOI](/back-end/pre-aoi/) – trạm soi tương tự ở line flip chip

## Tài liệu tham khảo

- arXiv, [A Survey of Detection Methods for Die Attachment and Wire Bonding Defects in Integrated Circuit Manufacturing](https://arxiv.org/pdf/2206.07481) (lỗi die attach thường gặp, AOI)
- Koh Young America, [DPI: Dispense Process Inspection for Electronics](https://kohyoungamerica.com/dpi-dispense-process-inspection-for-electronics/) (các biến số làm quá trình bơm keo dao động, đo 3D)
- Koh Young America, [Semiconductor](https://kohyoungamerica.com/sectors/semiconductor/) (đo hình dạng, chiều cao, thể tích thay vì chỉ ảnh 2D)
- USPTO, [Die attach method and integrated circuit device (US 5904504)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5904504) (khó kiểm soát lượng keo khi bơm bằng syringe)
- USPTO, [Semiconductor device having x-shaped die support member (US 5424576)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5424576) (mẫu bơm keo gắn die)
