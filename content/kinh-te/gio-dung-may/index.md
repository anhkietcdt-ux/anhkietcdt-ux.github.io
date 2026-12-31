---
title: "Một giờ dừng máy tốn bao nhiêu? OEE và cái giá của downtime"
date: 2026-12-21
tags: [kinh tế máy móc, OEE, downtime, MTBF, MTTR, nút cổ chai, FSE]
summary: FSE nói bằng alarm, khách nói bằng tiền. Bài này nối hai cách nói - OEE và sáu loại thất thoát, cách quy một giờ dừng máy ra tiền, vì sao máy nút cổ chai đắt hơn hẳn máy khác, dừng ngắn cộng dồn, MTBF, MTTR và độ sẵn sàng, phần nào của thời gian dừng nằm trong tay kỹ sư dịch vụ.
draft: false
---
Khi máy dừng, FSE nghĩ: alarm gì, hỏng ở đâu, bao lâu sửa xong. Quản lý của khách nghĩ: **mất bao nhiêu tiền**, và vì sao chưa ai tới. Hai cách nghĩ này cùng nói về một sự việc. Hiểu cách thứ hai giúp FSE biết ưu tiên máy nào trước, giải thích vì sao đề xuất PM hay tồn kho phụ tùng là đáng tiền, và nói chuyện với khách bằng ngôn ngữ của họ.

Bài này là bài đầu của nhánh **Kinh tế của máy móc**. Các con số trong ví dụ đều là **số giả định để minh họa cách tính**, không phải số liệu của khách hàng hay nhà máy nào.

## 1. OEE: máy đang làm ra bao nhiêu phần trăm những gì nó có thể làm

**OEE** (Overall Equipment Effectiveness, hiệu suất thiết bị tổng thể) là thước đo do Seiichi Nakajima đưa ra trong khuôn khổ TPM. OEE bằng tích của ba tỉ lệ:

| Thành phần | Cách tính | Trả lời câu hỏi |
|---|---|---|
| Sẵn sàng (Availability) | Thời gian chạy ÷ thời gian kế hoạch | Máy có chạy khi cần chạy không? |
| Hiệu suất (Performance) | (Chu kỳ lý tưởng × số lượng làm ra) ÷ thời gian chạy | Khi chạy, máy có chạy đủ nhanh không? |
| Chất lượng (Quality) | Số hàng tốt ÷ tổng số làm ra | Hàng làm ra có tốt không? |

OEE = Sẵn sàng × Hiệu suất × Chất lượng. OEE 100% nghĩa là máy chạy suốt thời gian kế hoạch, đúng tốc độ thiết kế, và không có một sản phẩm lỗi nào.

![Từ thời gian kế hoạch tới thời gian làm ra hàng tốt](k0-thac-oee.svg)

Ví dụ minh họa một ca 8 giờ:

- Kế hoạch 480 phút. Hỏng máy và đổi model mất 60 phút, còn chạy 420 phút: **Sẵn sàng = 420 / 480 = 87,5%**.
- Chu kỳ lý tưởng 6 giây một sản phẩm, tức 420 phút có thể làm 4.200 cái. Thực tế làm 3.780 cái vì dừng ngắn và chạy chậm: **Hiệu suất = 3.780 / 4.200 = 90%**.
- Trong 3.780 cái có 3.700 cái tốt: **Chất lượng ≈ 97,9%**.
- **OEE ≈ 0,875 × 0,90 × 0,979 ≈ 77%**. Kiểm tra lại: 3.700 cái tốt × 6 giây = 370 phút làm ra hàng tốt, trên 480 phút kế hoạch.

Ba tỉ lệ nhìn riêng đều "khá cao", nhưng nhân lại thì gần một phần tư thời gian đã mất. Con số 85% thường được nhắc tới như mức "đẳng cấp thế giới" cho sản xuất rời rạc, nhưng mỗi ngành, mỗi loại máy khác nhau. Điều có ích nhất là **xu hướng OEE của chính máy đó** và **thất thoát nào đang lớn nhất**.

### Sáu loại thất thoát lớn

| Nhóm | Thất thoát | Ví dụ ở line back-end | FSE tác động được không |
|---|---|---|---|
| Sẵn sàng | Hỏng máy | Lỗi servo, cảm biến hỏng, kẹt cơ khí | Nhiều nhất: sửa nhanh, PM, phụ tùng |
| Sẵn sàng | Cài đặt, đổi model | Đổi recipe, đổi stencil, đổi carrier | Có: hướng dẫn đổi model nhanh, chuẩn hóa |
| Hiệu suất | Dừng ngắn | Kẹt nhẹ, cảm biến báo sai, chờ tín hiệu máy sau | Có: tìm nguyên nhân lặp lại |
| Hiệu suất | Chạy chậm | Giảm tốc độ "cho chắc", recipe chưa tối ưu | Có: tư vấn recipe, sửa nguyên nhân khiến phải chạy chậm |
| Chất lượng | Lỗi trong quá trình | Lệch vị trí, thiếu kem, bọt khí | Có: hiệu chuẩn, sửa máy |
| Chất lượng | Hao hụt khi khởi động | Sản phẩm đầu ca, sau đổi model | Một phần: quy trình khởi động |

## 2. Quy một giờ dừng ra tiền

Một giờ dừng máy không có một giá duy nhất. Nó là tổng của nhiều khoản, và có khoản bằng không tùy hoàn cảnh:

![Các khoản tạo nên chi phí một giờ dừng](k2-cau-thanh-chi-phi.svg)

| Khoản | Cách nghĩ | Khi nào lớn |
|---|---|---|
| Sản lượng mất | Số sản phẩm không làm ra × **biên đóng góp** mỗi sản phẩm (giá bán trừ chi phí vật tư biến đổi) | Khi máy là nút cổ chai và khách đang thiếu hàng để giao |
| Hàng nghi ngờ | Lot chạy trong khoảng nghi ngờ phải kiểm lại, có cái phải bỏ | Khi lỗi làm ra sản phẩm hỏng (xem khoảng nghi ngờ trong bài [Tư duy 8D](/ghi-chep/tu-duy-8d/)) |
| Sửa chữa | Phụ tùng, công dịch vụ, vận chuyển gấp | Linh kiện đắt, phải nhập khẩn |
| Người và máy chờ | Công nhân, máy trước sau đứng không | Line dài, ít buffer |
| Giao trễ, tăng ca | Phạt giao hàng, tăng ca để bù | Đơn hàng gấp |

Theo khảo sát của Siemens năm 2024, ở 500 tập đoàn lớn nhất thế giới, dừng máy ngoài kế hoạch ngốn khoảng 11% doanh thu mỗi năm. Trong ngành ô tô, một giờ dừng ở nhà máy lớn tốn khoảng 2,3 triệu USD. Khảo sát này không công bố số riêng cho ngành đóng gói bán dẫn, và mỗi nhà máy mỗi khác, nên đừng dùng số đó để ước cho máy mình. Hãy tự tính theo các khoản ở trên.

## 3. Máy nút cổ chai đắt hơn hẳn

![Cùng một giờ dừng, ở hai vị trí khác nhau](k1-nut-co-chai.svg)

Lý thuyết các ràng buộc của Eliyahu Goldratt, nổi tiếng qua cuốn *The Goal*, có một câu rất đúng với FSE: **một giờ mất ở nút cổ chai là một giờ mất của cả hệ thống; một giờ tiết kiệm ở chỗ không phải nút cổ chai chỉ là ảo**. Sản lượng của cả line không thể vượt quá công suất của máy chậm nhất, nên khi máy đó dừng một giờ, cả nhà máy mất một giờ sản lượng, dù bản thân chiếc máy rẻ hay đắt.

Ngược lại, máy không phải nút cổ chai, có buffer phía trước và có công suất dư, dừng một giờ có thể chạy bù sau đó. Giá của giờ dừng đó gần như chỉ là tiền sửa và người chờ.

Với FSE, điều này có nghĩa:

- Khi nhiều máy cùng gọi, **hỏi khách máy nào đang là nút cổ chai** và ưu tiên máy đó. Đó không phải thiên vị, mà là đi đúng chỗ mất tiền nhiều nhất.
- Phụ tùng dự phòng và lịch PM nên ưu tiên cho máy nút cổ chai.
- Nút cổ chai có thể dời chỗ khi đổi sản phẩm, đổi recipe. Đừng mặc định máy nào cũng luôn là nút cổ chai.

## 4. Dừng ngắn cộng dồn

![Một lần hỏng 60 phút so với 30 lần dừng 2 phút](k5-dung-ngan.svg)

Một lần hỏng một tiếng thì ai cũng thấy, có biên bản, gọi FSE. Ba mươi lần kẹt nhẹ, mỗi lần người vận hành gỡ trong hai phút, thì không ai gọi, và nhiều nơi không ghi vào log dừng máy. Cùng một giờ sản lượng mất. Trong OEE, dừng ngắn nằm ở phần **hiệu suất**, nên một máy có độ sẵn sàng đẹp vẫn có thể có OEE thấp.

Khi đi PM hay ghé site, hỏi người vận hành: *"Máy hay phải gỡ tay chỗ nào?"* Câu trả lời thường chỉ thẳng tới một cảm biến bẩn, một thanh dẫn lệch hay một thông số đặt sát giới hạn. Sửa những chỗ này rẻ mà hiệu quả hơn nhiều so với việc đợi tới lúc máy hỏng hẳn. Cách bắt các lỗi không chịu lặp lại xem bài [Lỗi chập chờn](/ghi-chep/loi-chap-chon/).

## 5. MTBF, MTTR và phần nằm trong tay FSE

Hai con số hay dùng để nói về độ tin cậy và khả năng sửa chữa:

- **MTBF** (thời gian trung bình giữa hai lần hỏng): máy chạy được bao lâu thì hỏng một lần.
- **MTTR** (thời gian trung bình để sửa): mỗi lần hỏng thì mất bao lâu mới chạy lại.

Độ sẵn sàng theo thiết kế, chỉ tính hỏng và sửa, được tính bằng **MTBF / (MTBF + MTTR)**.

![Độ sẵn sàng giảm khi thời gian sửa tăng](k4-san-sang-mttr.svg)

Với một máy hỏng trung bình 100 giờ một lần (ví dụ minh họa):

| MTTR | Độ sẵn sàng |
|---|---|
| 2 giờ | 100 / 102 ≈ 98,0% |
| 4 giờ | 100 / 104 ≈ 96,2% |
| 8 giờ | 100 / 108 ≈ 92,6% |

MTBF phụ thuộc nhiều vào thiết kế máy, cách dùng và PM. **MTTR thì phần lớn nằm trong tay đội dịch vụ.** Nhìn kỹ một lần dừng máy, phần "sửa" thật sự thường là đoạn ngắn nhất:

![Thời gian dừng máy gồm những gì](k3-mttr.svg)

| Đoạn | Cách rút ngắn |
|---|---|
| Phát hiện | Alarm rõ ràng, người vận hành biết báo ai |
| Chờ người tới | Kênh liên lạc rõ, FSE trực, khách có người được đào tạo xử lý bước đầu |
| Chẩn đoán | Kinh nghiệm, log máy, sổ tay xử lý lỗi theo máy, hỏi đúng câu ngay từ cuộc gọi đầu |
| Chờ phụ tùng | Tồn kho dự phòng cho bộ phận hay hỏng, đặt trước theo tuổi thọ |
| Sửa | Dụng cụ đúng, quy trình thay rõ |
| Chạy thử, xác nhận | Có sẵn mẫu chuẩn, tiêu chí xác nhận thống nhất với khách |

Một cuộc gọi đầu tốt, hỏi đủ alarm, ảnh màn hình, lần thay đổi gần nhất (xem bài [Quy trình xử lý sự cố](/ghi-chep/quy-trinh-xu-ly-su-co/)), có thể giúp mang theo đúng phụ tùng ngay chuyến đầu, cắt hẳn một đoạn "chờ phụ tùng".

## 6. Dùng trong công việc hằng ngày

**Ghi phút dừng máy vào service report.** Ghi thời điểm máy dừng, lúc FSE tới, lúc chẩn đoán xong, lúc có phụ tùng, lúc chạy lại. Gộp lại theo tháng là thấy ngay đoạn nào đang dài nhất.

**Nói chuyện với khách bằng tiền.** Đề xuất thay một bộ phận trước khi hỏng, hay để sẵn một phụ tùng dự phòng, sẽ dễ được duyệt hơn khi đặt cạnh chi phí của một lần dừng máy. Ví dụ minh họa: nếu máy nút cổ chai dừng một giờ tốn vài nghìn USD, và bộ phận đó trung bình hỏng mỗi năm một lần với tám giờ chờ phụ tùng nhập khẩu, thì một phụ tùng dự phòng giá vài trăm USD rất dễ chứng minh. Số thật phải do khách tính với dữ liệu của họ; việc của FSE là đưa ra khung tính và dữ liệu kỹ thuật.

**Đừng chỉ nhìn độ sẵn sàng.** Một máy hiếm khi hỏng nhưng chạy chậm, dừng ngắn liên tục, hay làm ra nhiều hàng lỗi vẫn có OEE thấp.

## 7. Công thức bỏ túi

| Đại lượng | Công thức |
|---|---|
| OEE | Sẵn sàng × Hiệu suất × Chất lượng |
| Sẵn sàng | Thời gian chạy ÷ Thời gian kế hoạch |
| Hiệu suất | (Chu kỳ lý tưởng × Số lượng) ÷ Thời gian chạy |
| Chất lượng | Số tốt ÷ Tổng số |
| Độ sẵn sàng theo MTBF, MTTR | MTBF ÷ (MTBF + MTTR) |
| Sản lượng mất khi nút cổ chai dừng | Công suất nút cổ chai mỗi giờ × số giờ dừng × biên đóng góp mỗi sản phẩm |

!!! note "Đọc thêm"
    - [SEMI E10: sáu trạng thái của máy và cách tính uptime](/chat-luong/semi-e10/)
    - [Chi phí trọn đời của máy: sửa khi hỏng, PM hay bảo trì theo tình trạng](/kinh-te/tco-bao-tri/)
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)
    - [Tư duy 8D cho Service Engineer](/ghi-chep/tu-duy-8d/)
    - [5S và TPM cho người làm máy](/chat-luong/5s-tpm/)
    - [Bản đồ line back-end](/back-end/)

## Tài liệu tham khảo

- Wikipedia, [Overall equipment effectiveness](https://en.wikipedia.org/wiki/Overall_equipment_effectiveness)
- University of Tennessee Center for Industrial Services (TMEP), [OEE Implementation Guide](https://tmep.cis.tennessee.edu/oee-implementation-guide)
- Siemens, [The True Cost of Downtime 2024 (PDF)](https://assets.new.siemens.com/siemens/assets/api/uuid:1b43afb5-2d07-47f7-9eb7-893fe7d0bc59/TCOD-2024_original.pdf)
- MIT OpenCourseWare, [D-Lab Supply Chains, bài giảng 6 về lý thuyết các ràng buộc (PDF)](https://ocw.mit.edu/courses/15-772j-d-lab-supply-chains-fall-2014/1dd429bbbdc60f253a127439dada6ef2_MIT15_772JF14_Lec06.pdf)
- NASA Kennedy Space Center, [Formulas: Inherent Availability and Reliability with Constant Failure and Repair Rates (PDF)](https://extapps.ksc.nasa.gov/Reliability/Documents/170508_FORMULAS_Inherent_Availability_and_Reliability_with_Constant_Failure_and_Repair_Rates.pdf)
- PTC, [Availability](https://support.ptc.com/help/wrr/r12.0.3.0/en/wrr/ReferenceGuide/prediction/availability.html)
