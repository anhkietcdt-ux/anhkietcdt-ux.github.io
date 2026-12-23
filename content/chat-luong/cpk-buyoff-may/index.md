---
title: "Cp, Cpk khi buyoff máy: đọc đúng con số khách yêu cầu"
date: 2026-12-21
tags: [Cpk, Cmk, thống kê, buyoff, FAT, SAT, SPC, MSA]
summary: Khi nghiệm thu máy, khách hay yêu cầu "Cpk ≥ 1,33" hay "Cmk ≥ 1,67" cho độ chính xác vị trí, lực, lượng keo. Bài này giải thích Cp, Cpk, Cm, Cmk bằng hình, liên hệ Cpk với tỉ lệ lỗi, vì sao cỡ mẫu nhỏ làm con số kém tin cậy, các bước chạy một bài đo năng lực máy đúng cách, và cần làm gì khi Cpk không đạt.
draft: false
---
Trong FAT, SAT hay buyoff máy, gần như luôn có một dòng kiểu: *"Độ chính xác vị trí X, Y: Cpk ≥ 1,33"*, hoặc *"Cmk ≥ 1,67 trên 50 lần đo liên tục"*. FSE là người chạy máy, lấy dữ liệu và thường cũng là người phải giải thích con số đó trước mặt kỹ sư chất lượng của khách. Bài này đi qua những gì cần hiểu để làm việc đó cho đúng.

## 1. Hai thứ cần biết trước: trung bình và độ lệch chuẩn

Đo cùng một đặc tính nhiều lần, ví dụ độ lệch vị trí khi gắn chip, ta luôn được một đám giá trị dao động quanh một giá trị trung bình. Hai con số mô tả đám này:

- **Trung bình** (μ, ký hiệu X̄ khi tính từ mẫu): đám giá trị nằm ở đâu.
- **Độ lệch chuẩn** (σ, ký hiệu s khi tính từ mẫu): đám giá trị rộng hay hẹp.

Với phân phối chuẩn, khoảng **±3σ** quanh trung bình chứa khoảng 99,73% giá trị. Đó là lý do các chỉ số năng lực đều so **6σ** (hai phía, mỗi phía 3σ) với khoảng dung sai.

## 2. Cp và Cpk bằng hình

![Ba trường hợp: hẹp ở giữa, hẹp nhưng lệch, rộng](q0-ba-phan-phoi.svg)

Với giới hạn dưới LSL và giới hạn trên USL:

- **Cp = (USL − LSL) / 6σ**: dung sai rộng gấp bao nhiêu lần độ rộng tự nhiên của quá trình. Cp **không quan tâm** trung bình nằm ở đâu.
- **Cpk = min[(USL − μ) / 3σ, (μ − LSL) / 3σ]**: khoảng cách từ trung bình tới **giới hạn gần nhất**, tính bằng đơn vị 3σ. Cpk nhìn cả độ rộng lẫn vị trí.

Cách đọc nhanh:

- **Cp = Cpk**: quá trình nằm giữa dung sai.
- **Cp lớn hơn Cpk nhiều**: quá trình hẹp nhưng lệch tâm. Thường dễ sửa (chỉnh offset, hiệu chuẩn).
- **Cp nhỏ**: bản thân độ rộng đã quá lớn so với dung sai. Có dời tâm cũng không đủ.

Chỉ báo Cp mà không báo Cpk là che mất chuyện lệch tâm: một quá trình có thể có Cp đẹp mà vẫn làm ra hàng ngoài giới hạn.

**Giới hạn một phía.** Nhiều đặc tính chỉ có một giới hạn: lực cắt tối thiểu (chỉ có LSL), tỉ lệ void tối đa (chỉ có USL). Khi đó Cp không có nghĩa, chỉ tính phía có giới hạn: Cpu = (USL − μ)/3σ hoặc Cpl = (μ − LSL)/3σ.

## 3. Cpk nói gì về tỉ lệ lỗi

Với dữ liệu tuân theo phân phối chuẩn và quá trình nằm giữa dung sai, mỗi mức chỉ số ứng với một tỉ lệ nằm ngoài giới hạn:

| Cpk | Khoảng cách tới giới hạn | Tỉ lệ ngoài giới hạn (hai phía, ở giữa) |
|---|---|---|
| 1,00 | 3σ | khoảng 2.700 ppm |
| 1,33 | 4σ | khoảng 63 ppm |
| 1,67 | 5σ | khoảng 0,6 ppm |
| 2,00 | 6σ | khoảng 0,002 ppm |

Hai lưu ý:

- Bảng này giả định phân phối chuẩn. Dữ liệu lệch một phía, có đuôi dài hay có hai đỉnh thì tỉ lệ lỗi thật có thể khác xa.
- Con số "3,4 ppm của Six Sigma" là bảng khác: nó giả định trung bình trôi 1,5σ theo thời gian.

Vì sao 1,33 hay được dùng làm mức tối thiểu: ở mức đó còn dư một σ so với độ rộng tự nhiên, nên khi quá trình xê dịch nhẹ giữa các lần cài đặt thì chưa sinh hàng lỗi ngay. Các mức yêu cầu cụ thể do khách và hợp đồng quy định.

## 4. Cm, Cmk khác Cp, Cpk ở đâu

Công thức giống hệt nhau. Khác nhau ở **cách lấy dữ liệu**, tức là đang đo biến động của cái gì:

| Chỉ số | Đo cái gì | Cách lấy dữ liệu thường gặp |
|---|---|---|
| **Cm, Cmk** (năng lực máy) | Biến động của riêng chiếc máy | Một lần chạy liên tục, cùng vật tư, cùng người, cùng điều kiện; thường từ 50 mẫu liên tiếp trở lên |
| **Cp, Cpk** (năng lực quá trình) | Biến động ngắn hạn của cả quá trình, khi quá trình ổn định | Nhiều nhóm mẫu nhỏ theo thời gian (ví dụ 25 nhóm × 5), tính σ trong nhóm |
| **Pp, Ppk** (hiệu năng quá trình) | Toàn bộ biến động trong thời gian dài: vật tư khác lô, ca khác, nhiệt độ khác | Độ lệch chuẩn tổng của tất cả dữ liệu |

Khi buyoff máy, thứ thật sự được đo hầu như luôn là **năng lực máy**, kể cả khi văn bản ghi "Cpk". Một số tài liệu yêu cầu với nhà cung cấp ở châu Âu đặt Cm và Cmk ≥ 1,67 trên tối thiểu 50 chi tiết liên tiếp, khuyến nghị 100. Mức này cao hơn mức 1,33 thường dùng cho quá trình, vì máy chỉ là một trong nhiều nguồn biến động. Nếu riêng máy đã chiếm gần hết dung sai thì khi cộng thêm vật tư, môi trường và con người, quá trình sẽ không còn đủ năng lực.

Với máy gắn linh kiện, tiêu chuẩn IPC-9850 quy định cách đo và báo cáo độ chính xác vị trí theo X, Y, θ bằng tấm kính chuẩn và linh kiện mô phỏng, và dùng chỉ số kiểu Cpk. Nhiều bài buyoff máy gắn chip đo theo tinh thần này.

## 5. Cỡ mẫu: con số Cpk có thể sai nhiều hơn bạn nghĩ

![Khoảng tin cậy của Cpk theo cỡ mẫu](q1-tin-cay-co-mau.svg)

Cpk tính từ mẫu chỉ là **ước lượng**. Mẫu càng nhỏ, con số càng dao động. Một bài trên Quality Digest đưa ví dụ: Cpk 1,15 tính từ 45 mẫu thì khoảng tin cậy 95% là 0,89 tới 1,41, rộng tới mức gần như không nói được gì; cùng Cpk đó với 400 mẫu thì khoảng thu lại còn 1,06 tới 1,24. Sổ tay thống kê của NIST cũng nêu các ước lượng chỉ số năng lực thường chỉ đáng tin khi có khoảng 50 giá trị độc lập trở lên.

Ý nghĩa thực tế khi buyoff:

- **Thống nhất cỡ mẫu trước khi chạy**, ghi vào biên bản. Đừng để tới lúc ra kết quả mới tranh luận.
- Kết quả sát ngưỡng (ví dụ Cpk 1,35 với 30 mẫu) thì cả hai bên nên hiểu đó là "chưa chắc đạt". Chạy thêm mẫu thường rẻ hơn tranh cãi.
- Một số khách đánh giá trên **cận dưới** của khoảng tin cậy thay vì giá trị tính được. Hỏi trước.

## 6. Chạy một bài đo năng lực máy cho đúng

![Năm bước của một bài đo năng lực khi buyoff](q4-cac-buoc.svg)

**Bước 1: Thống nhất trước khi chạy.**

| Thống nhất | Ví dụ câu hỏi |
|---|---|
| Đặc tính | Độ lệch X, Y, θ? Lực ép? Khối lượng keo? Mỗi đặc tính tính riêng |
| Giới hạn | Lấy từ đâu: thông số hãng, yêu cầu sản phẩm, hợp đồng? |
| Cỡ mẫu, cách lấy | Bao nhiêu lần, liên tiếp hay theo nhóm, mỗi đầu bao nhiêu |
| Công thức, phần mềm tính | Cmk hay Cpk, σ tính kiểu gì, dùng file nào |
| Mức đạt | 1,33? 1,67? Theo giá trị tính hay cận dưới? |
| Dụng cụ đo | Máy đo nào, đã kiểm tra Gauge R&R chưa, độ phân giải bao nhiêu |

**Bước 2: Chuẩn bị.** Cho máy chạy ấm tới ổn định nhiệt theo hướng dẫn hãng. Hiệu chuẩn theo quy trình. Chuẩn bị mẫu chuẩn hoặc tấm kính chuẩn sạch, không trầy. Độ phân giải dụng cụ đo phải đủ nhỏ so với dung sai; quy tắc kinh nghiệm hay dùng là khoảng một phần mười dung sai hoặc nhỏ hơn.

**Bước 3: Chạy liên tục, không chỉnh giữa chừng.** Chỉnh máy giữa bài đo là làm sai bản chất phép đo năng lực máy. Ghi lại điều kiện: nhiệt độ, tốc độ, vật tư, thời gian.

**Bước 4: Nhìn dữ liệu trước khi tính.** Vẽ histogram và biểu đồ theo thứ tự đo. Tách theo đầu, lane, nozzle. Tìm xu hướng trôi theo thời gian (dấu hiệu máy chưa ổn nhiệt). **Không xóa điểm bất thường** chỉ vì nó làm xấu kết quả; tìm nguyên nhân của nó, và nếu loại thì ghi lý do vào báo cáo.

**Bước 5: Tính và báo cáo.** Ghi rõ: chỉ số nào (Cmk hay Cpk), cỡ mẫu, trung bình, độ lệch chuẩn, giới hạn, kết quả từng đặc tính, từng đầu. Nếu có thể, ghi kèm khoảng tin cậy hoặc cận dưới.

!!! warning "Sai lầm hay gặp"
    - Dùng **giới hạn kiểm soát** của biểu đồ SPC thay cho **giới hạn kỹ thuật**. Hai thứ hoàn toàn khác nhau: giới hạn kiểm soát tính từ dữ liệu, giới hạn kỹ thuật lấy từ yêu cầu.
    - Tính năng lực trên dữ liệu đang trôi (máy chưa ổn nhiệt). Con số khi đó không đại diện cho cái gì cả.
    - Gộp dữ liệu nhiều đầu, nhiều lane rồi tính một Cpk chung (mục 7).
    - Dụng cụ đo thô quá: mọi giá trị đọc ra giống nhau, độ lệch chuẩn gần bằng 0, Cpk "rất đẹp" nhưng vô nghĩa.

## 7. Khi Cpk không đạt

![Thứ tự kiểm tra khi Cpk không đạt](q3-khi-khong-dat.svg)

Đừng vội chỉnh máy. Đi theo thứ tự:

**1. Hệ thống đo có tin được không?** Biến động đo được là tổng của biến động máy và biến động của phép đo. Nếu Gauge R&R lớn, một phần đáng kể "độ rộng" trên dữ liệu là của dụng cụ đo, và Cpk thật của máy đang bị đánh giá thấp. Kiểm tra cách gá mẫu, cách lấy điểm đo, ánh sáng của máy đo quang.

**2. Dữ liệu có lẫn nhiều nguồn không?**

![Gộp hai đầu so với tách theo đầu](q2-tron-hai-dau.svg)

Đây là nguyên nhân rất hay gặp ở máy nhiều đầu. Mỗi đầu riêng thì hẹp, nhưng tâm của các đầu lệch nhau một chút. Gộp lại, dữ liệu có hai đỉnh, độ lệch chuẩn phình ra, và Cpk chung tụt thấp. Tách theo đầu sẽ chỉ ra ngay đầu nào lệch, và việc cần làm là chỉnh offset hay hiệu chuẩn đúng đầu đó.

**3. Cp đạt mà Cpk không đạt: lệch tâm.** Thường sửa được bằng hiệu chuẩn, chỉnh offset, kiểm tra tâm dụng cụ, kiểm tra điểm tham chiếu (fiducial, camera). Sau khi chỉnh, **chạy lại toàn bộ bài đo**, không ghép dữ liệu cũ và mới.

**4. Cp cũng không đạt: biến động quá lớn.** Khó hơn. Nghi rơ cơ khí, rung, thay đổi nhiệt, vật tư không đồng đều, tốc độ đặt quá cao so với khả năng máy. Thử giảm tốc độ để xem biến động có giảm không, từ đó khoanh vùng. Cách tách nguồn biến động theo từng lớp xem bài [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).

## 8. Checklist khi được giao làm bài đo năng lực

1. Đặc tính, giới hạn, cỡ mẫu, công thức, mức đạt đã thống nhất bằng văn bản chưa?
2. Dụng cụ đo đã kiểm tra Gauge R&R, độ phân giải đủ nhỏ chưa?
3. Máy đã ổn nhiệt, đã hiệu chuẩn, mẫu chuẩn sạch chưa?
4. Chạy liên tục, không chỉnh giữa chừng?
5. Đã xem histogram, biểu đồ theo thứ tự đo, tách theo đầu, lane chưa?
6. Điểm bất thường: đã tìm nguyên nhân, có ghi lý do nếu loại?
7. Báo cáo ghi đủ chỉ số nào, n, trung bình, độ lệch chuẩn, kết quả từng đầu?
8. Kết quả sát ngưỡng: đã cân nhắc chạy thêm mẫu?

!!! note "Đọc thêm"
    - [Máy gắn chip (Flip Chip Mounter)](/back-end/flip-chip-mounter/)
    - [Một giờ dừng máy tốn bao nhiêu? OEE và cái giá của downtime](/kinh-te/gio-dung-may/)
    - [Tư duy 8D cho Service Engineer](/ghi-chep/tu-duy-8d/)
    - [Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai](/chat-luong/quan-ly-thay-doi/)

## Tài liệu tham khảo

- Wikipedia, [Process capability index](https://en.wikipedia.org/wiki/Process_capability_index)
- NIST/SEMATECH e-Handbook of Statistical Methods, [Process Capability Indices](https://itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)
- Minitab, [What are Cm and Cmk?](https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/capability-analysis/supporting-topics/capability-metrics/what-are-cm-and-cmk/)
- SupplyOn (mẫu yêu cầu lấy mẫu cho nhà cung cấp), [Sampling Requirements Form (PDF)](https://www.supplyon.com/wp-content/uploads/2017/09/Sampling_Requirements_Form_EN_DE.pdf)
- Quality Digest (Mark L. Crossley), [Size Matters: How good is your Cpk, really?](https://www.qualitydigest.com/may00/html/lastword.html)
- Quality Magazine, [Adding Confidence to Your Capability Estimates](https://www.qualitymag.com/articles/98521-adding-confidence-to-your-capability-estimates)
- IPC, [IPC-9850A Surface Mount Placement Equipment Characterization (mục lục)](https://www.ipc.org/TOC/IPC-9850A.pdf)
- SPC for Excel, [An Interactive Look at Process Capability](https://www.spcforexcel.com/knowledge/process-capability/interactive-look-process-capability)
