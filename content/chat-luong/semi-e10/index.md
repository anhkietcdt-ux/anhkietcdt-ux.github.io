---
title: "SEMI E10: sáu trạng thái của máy và cách tính uptime"
date: 2026-12-21
tags: [SEMI E10, uptime, utilization, MTBF, MTTR, tiêu chuẩn, FSE]
summary: Khách nói máy uptime 87%, báo cáo của mình ghi 70%, và cả hai đều đúng. SEMI E10 chia thời gian của máy thành sáu trạng thái để mọi người tính cùng một cách. Bài này đi qua sáu trạng thái, cách xếp một khoảng thời gian vào đúng trạng thái, các chỉ số uptime, utilization, MTBF, MTTR tính từ đó, và chỗ FSE dùng chúng.
draft: false
---
Hai người nói "uptime của máy tuần này" có thể ra hai con số rất khác nhau mà không ai tính sai. Người thì chia cho cả tuần, người thì bỏ ngày Chủ nhật nghỉ; người tính thời gian chạy thử recipe là uptime, người tính là dừng máy. Khi con số đó nằm trong hợp đồng bảo hành hay báo cáo gửi khách, sự khác nhau thành chuyện lớn.

**SEMI E10** sinh ra để giải quyết đúng chuyện này. Chuẩn được ban hành lần đầu năm 1986 và đến nay vẫn được dùng rộng rãi để theo dõi hiệu năng thiết bị bán dẫn. Bài này tóm tắt ý chính. Bản đầy đủ của chuẩn là tài liệu có bản quyền, mua tại SEMI; ở đây chỉ trình bày lại ý và minh họa bằng số giả định.

## 1. Sáu trạng thái cơ bản

![Cách sáu trạng thái gộp thành các nhóm thời gian](e0-cay-trang-thai.svg)

E10 chia toàn bộ thời gian của máy trong một kỳ quan sát thành **sáu trạng thái loại trừ nhau**: tại mỗi thời điểm máy ở đúng một trạng thái. Trạng thái được xác định theo **chức năng**, không theo ai đang làm gì: một lần sửa máy là dừng máy dù người sửa là kỹ sư khách hay FSE của hãng.

| Trạng thái | Nghĩa | Ví dụ ở line back-end |
|---|---|---|
| **PRD** – Productive | Máy đang làm đúng chức năng của nó, gồm cả chạy hàng rework | Mounter đang gắn chip lên strip |
| **SBY** – Standby | Máy làm được nhưng không chạy hàng | Hết strip, chờ người vận hành, chờ lệnh sản xuất |
| **ENG** – Engineering | Máy làm được, đang dùng cho kỹ thuật | Chạy thử recipe sản phẩm mới, đánh giá quy trình |
| **SDT** – Scheduled downtime | Máy không làm được, dừng có kế hoạch | PM, đổi sản phẩm (setup), thay vật tư theo lịch, test sau PM |
| **UDT** – Unscheduled downtime | Máy không làm được, dừng ngoài kế hoạch | Hỏng, sửa, chờ phụ tùng, mất khí nén |
| **NST** – Non-scheduled | Máy không được lên lịch chạy | Ca nghỉ, đang lắp đặt hoặc nâng cấp, đào tạo không chạy hàng |

Các nhóm lớn là tổng của các trạng thái:

- **Manufacturing time** = PRD + SBY: thời gian máy sẵn cho sản xuất.
- **Equipment uptime** = PRD + SBY + ENG: thời gian máy ở tình trạng làm được việc.
- **Equipment downtime** = SDT + UDT.
- **Operations time** = Total time − NST.

Theo một sáng chế có mô tả lại cấu trúc của E10, dừng ngoài kế hoạch gồm các phần như chờ bảo trì, sửa chữa, thay vật tư hay hóa chất, vật tư đầu vào không đạt spec, và dừng do hệ thống phụ trợ của nhà máy. Dừng có kế hoạch gồm chờ bảo trì, test sản xuất, PM, thay vật tư, setup và dừng do phụ trợ. Nghĩa là **chờ kỹ sư, chờ phụ tùng vẫn tính là downtime**, không phải standby.

Người dùng có thể chia nhỏ thêm trạng thái con cho chi tiết hơn, miễn là mỗi trạng thái con vẫn thuộc về đúng một trong sáu trạng thái chính.

## 2. Xếp một khoảng thời gian vào trạng thái nào

![Hỏi lần lượt bốn câu để xếp trạng thái](e2-xep-trang-thai.svg)

Hỏi lần lượt từ trên xuống:

1. **Máy có được lên lịch chạy không?** Không thì là NST.
2. **Máy có làm được chức năng của nó không?** Không thì là downtime. Có kế hoạch từ trước là SDT, không thì là UDT.
3. **Đang chạy thử nghiệm kỹ thuật?** Có thì là ENG.
4. **Đang xử lý sản phẩm?** Có là PRD, không là SBY.

Một số trường hợp hay cãi nhau:

| Tình huống | Trạng thái | Lý do |
|---|---|---|
| Máy báo lỗi, chờ FSE tới | UDT | Máy không làm được việc; thời gian chờ vẫn là downtime |
| Đang PM thì phát hiện hỏng thêm, phải sửa | Phần PM là SDT, phần sửa thêm là UDT | Phần vượt kế hoạch là ngoài kế hoạch |
| Máy chạy bình thường nhưng line trước dừng, không có strip | SBY | Máy vẫn làm được việc |
| Máy dừng vì khí nén của nhà máy tụt | UDT | Máy không làm được việc, dù nguyên nhân không ở máy |
| Chạy thử recipe sản phẩm mới | ENG | Máy làm được việc nhưng dùng cho kỹ thuật |
| Chạy thử recipe vì máy chưa ổn định sau sửa | Downtime | Máy chưa ở tình trạng chạy hàng được |
| Máy đang được lắp đặt, chưa buyoff | NST | Chưa được lên lịch sản xuất |

Dòng thứ sáu cần để ý. INFICON (FabTime) khuyên chỉ tính thời gian engineering là uptime khi máy thật sự ở tình trạng làm được việc. Nếu sản xuất không thể dùng máy trong lúc đó, nên tính là downtime, ví dụ tạo một trạng thái con "down-engineering".

## 3. Ví dụ một tuần

![Một tuần của một máy, số giả định](e1-mot-tuan.svg)

Một máy trong một tuần 168 giờ (số giả định):

| Trạng thái | Giờ | Ghi chú |
|---|---|---|
| PRD | 100 | |
| SBY | 20 | Chờ hàng từ công đoạn trước |
| ENG | 6 | Chạy thử recipe sản phẩm mới |
| SDT | 8 | PM 6 h, đổi sản phẩm 2 h |
| UDT | 10 | Ba lần hỏng: 5 h, 3 h, 2 h (lần 2 h do khí nén nhà máy) |
| NST | 24 | Chủ nhật nghỉ |

Từ đó:

- **Operations time** = 168 − 24 = 144 h
- **Equipment uptime** = 100 + 20 + 6 = 126 h
- **Manufacturing time** = 100 + 20 = 120 h

### Cùng một tuần, nhiều con số

![Năm cách tính cho cùng một tuần](e3-nhieu-con-so.svg)

| Chỉ số | Công thức | Kết quả |
|---|---|---|
| Total utilization | PRD ÷ Total | 100/168 = 59,5% |
| Operational utilization | PRD ÷ Operations | 100/144 = 69,4% |
| Manufacturing utilization | PRD ÷ (PRD + SBY) | 100/120 = 83,3% |
| Availability theo Total time | (PRD + SBY + ENG) ÷ Total | 126/168 = 75,0% |
| Uptime theo Operations time | (PRD + SBY + ENG) ÷ Operations | 126/144 = 87,5% |

Từ 59,5% tới 87,5%, tất cả đều đúng theo định nghĩa của nó. INFICON phân tích bốn biến thể của availability theo đúng kiểu này: tử số có hay không có ENG, mẫu số là Total time hay Operations time. Khi có cả thời gian engineering lẫn non-scheduled, biến thể theo Operations time có ENG cho số lớn nhất.

**Utilization** đo máy có được dùng hay không, phụ thuộc nhiều vào kế hoạch sản xuất. **Uptime / availability** đo máy có sẵn sàng hay không, phản ánh chất lượng thiết bị và bảo trì. FSE chịu trách nhiệm chủ yếu ở phần thứ hai.

### Uptime phụ thuộc thiết bị

Trong 10 giờ UDT ở ví dụ có 2 giờ do khí nén nhà máy, không phải lỗi của máy. E10 có các chỉ số riêng như **equipment-dependent uptime** và **supplier-dependent uptime** để tách phần dừng do máy hay do nhà cung cấp gây ra khỏi phần do nguyên nhân bên ngoài. Định nghĩa chính xác nằm trong bản chuẩn. Ý tưởng: bỏ 2 giờ khí nén khỏi phần downtime tính cho máy thì uptime theo cách nhìn của thiết bị là khoảng 126 ÷ (144 − 2) ≈ 88,7%.

Đây thường là con số dùng trong **hợp đồng bảo đảm uptime** giữa hãng thiết bị và khách. Nên đọc kỹ hợp đồng: phần nào được loại trừ, ai ghi nhận trạng thái, và chờ phụ tùng tính cho bên nào.

## 4. MTBF, MTTR và các chỉ số độ tin cậy

Ngoài thời gian, E10 còn định nghĩa các chỉ số:

- **Độ tin cậy:** MTBF (thời gian trung bình giữa hai lần hỏng), MCBF (số chu kỳ trung bình giữa hai lần hỏng), MWBF (lượng công việc trung bình giữa hai lần hỏng).
- **Khả năng bảo trì:** MTTR (thời gian sửa trung bình), thời gian PM trung bình, thời gian offline trung bình.

Trong E10, MTBF thường được tính theo **thời gian productive**, không theo lịch. Với ví dụ trên:

- **MTBF (productive)** = 100 h ÷ 3 lần hỏng ≈ 33 h
- **MTTR** = 10 h ÷ 3 lần ≈ 3,3 h

Tính theo giờ productive thì công bằng hơn: máy ít hàng chạy ít, không hỏng vì không chạy, MTBF theo lịch sẽ đẹp giả tạo.

Với máy đếm theo chu kỳ, MCBF thường có ý nghĩa hơn MTBF: số strip giữa hai lần hỏng, số lần in giữa hai lần kẹt.

### MTBF cao chưa chắc tốt

INFICON (FabTime) cho rằng MTBF gần như không có ý nghĩa với việc cải thiện cycle time. MTBF chỉ có ích khi nó làm tăng availability, và có thể phản tác dụng: kéo dài thời gian không bảo trì để MTBF đẹp dễ dẫn tới một lần dừng dài. Họ đề xuất theo dõi thêm:

- **Green-to-green time:** tổng thời gian từ lúc máy rời trạng thái tốt (SBY hoặc PRD) tới lúc trở lại, gộp cả dừng có kế hoạch, ngoài kế hoạch và thời gian qualify.
- **Độ biến động của thời gian sửa:** lần sửa nào cũng mất 3 giờ thì dễ lập kế hoạch; đa số 1 giờ nhưng thỉnh thoảng 3 ngày vì chờ phụ tùng thì gây hại cho line nhiều hơn hẳn.

Điều này khớp với bài [Chi phí trọn đời của máy](/kinh-te/tco-bao-tri/): giữ phụ tùng dự phòng cho máy quan trọng chủ yếu là để cắt những lần sửa rất dài.

## 5. E10 và OEE

E10 trả lời câu hỏi **máy ở trạng thái nào, bao lâu**. [OEE](/kinh-te/gio-dung-may/) trả lời **máy làm ra bao nhiêu phần trăm những gì nó có thể làm**, gồm cả tốc độ và chất lượng. Hai cách nhìn bổ sung cho nhau:

- Phần "sẵn sàng" của OEE gần với uptime của E10, nhưng thời gian kế hoạch trong OEE do từng nhà máy định nghĩa.
- Chuẩn **SEMI E79** về năng suất thiết bị bổ sung các chỉ số như hiệu suất sẵn sàng, hiệu suất vận hành, hiệu suất tốc độ và hiệu suất chất lượng.

## 6. Dùng trong công việc của FSE

**Ghi mốc thời gian theo trạng thái.** Trong service report, ghi rõ: lúc máy dừng, lúc FSE nhận báo, lúc tới máy, lúc chẩn đoán xong, lúc có phụ tùng, lúc sửa xong, lúc qualify xong, lúc trả máy cho sản xuất. Từ đó tách được thời gian chờ, thời gian sửa, thời gian qualify, và biết phần nào thuộc về mình.

**Hỏi lại công thức trước khi so.** Khi khách nói "uptime tháng này 85%", hỏi: chia cho total time hay operations time? Có tính ENG không? Chờ phụ tùng tính vào đâu? Hai con số chỉ so được khi cùng công thức.

**Đừng để downtime trốn vào standby.** Máy đang chờ kỹ sư mà ghi là "idle" thì uptime đẹp, nhưng sẽ không ai thấy vấn đề thời gian phản hồi.

**Sau sửa, tách phần qualify.** Thời gian chạy thử để chứng minh máy đã ổn vẫn là downtime cho tới khi máy được trả lại sản xuất. Ghi riêng phần này giúp thấy quy trình qualify có đang quá dài hay không.

## 7. Công thức bỏ túi

| Đại lượng | Công thức |
|---|---|
| Operations time | Total − NST |
| Equipment uptime | PRD + SBY + ENG |
| Equipment downtime | SDT + UDT |
| Manufacturing time | PRD + SBY |
| Total utilization | PRD ÷ Total |
| Operational utilization | PRD ÷ Operations |
| Uptime (theo Operations) | Equipment uptime ÷ Operations |
| MTBF (productive) | PRD ÷ số lần hỏng |
| MTTR | Tổng thời gian sửa ÷ số lần hỏng |
| MCBF | Số chu kỳ ÷ số lần hỏng |

!!! note "Đọc thêm"
    - [Một giờ dừng máy tốn bao nhiêu? OEE và cái giá của downtime](/kinh-te/gio-dung-may/)
    - [Chi phí trọn đời của máy: sửa khi hỏng, PM hay bảo trì theo tình trạng](/kinh-te/tco-bao-tri/)
    - [Cp, Cpk khi buyoff máy](/chat-luong/cpk-buyoff-may/)
    - [5S và TPM cho người làm máy](/chat-luong/5s-tpm/)
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)

## Tài liệu tham khảo

- SEMI, [SEMI E10 – Specification for Definition and Measurement of Equipment Reliability, Availability, and Maintainability (RAM) and Utilization](https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization)
- SEMI, [Update on SEMI E10 and Future SEMI Equipment Performance and Productivity Standards](https://www.semi.org/en/update-semi-e10-and-future-semi-equipment-performance-and-productivity-standards)
- INFICON (FabTime), [What Do We Mean When We Refer to Tool Availability?](https://www.inficon.com/en/news/what-do-we-mean-when-we-refer-to-tool-availability)
- INFICON (FabTime), [Improve Fab Cycle Time by Tracking the Right Equipment Reliability Metrics](https://www.inficon.com/ko/소식/tracking-the-right-equipment-reliability-metrics)
- INFICON (FabTime), [A New Metric for the Functional Utilization that Drives Cycle Time](https://inficon.com/en/news/a-new-metric-for-functional-utilization)
- OPC Foundation, [OPC 40100-1 Machine Vision, mục 11.6 – trạng thái hệ thống theo SEMI E10](https://reference.opcfoundation.org/specs/OPC-40100-1/11.6.1)
- US 6556949, [Semiconductor processing techniques](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6556949)
