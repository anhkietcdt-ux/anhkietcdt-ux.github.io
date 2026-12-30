---
title: "Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc"
date: 2026-12-26
tags: [failure analysis, root cause, X-ray, CSAM, decap, cross-section, SEM, 8D, FSE]
summary: Phân tích hỏng hóc (FA) trả lời câu hỏi con chip hỏng ở đâu và hỏng vật lý thế nào, trước khi ai đó đi tìm vì sao. Bài này đi qua bảy bước của một ca FA, nguyên tắc làm từ ít phá hủy tới phá hủy, mỗi kỹ thuật cho biết gì, phần việc của kỹ sư hiện trường khi có hàng hỏng, cách đọc kết luận FA và nối nó sang 8D.
draft: false
---
Một lô hàng bị khách trả về vì vài phần trăm unit hở mạch. Line nói do vật liệu, nhà cung cấp vật liệu nói do máy, kỹ sư máy nói do khách hàn sai. Cuộc tranh luận chỉ dừng lại khi có người cầm con chip hỏng, mở nó ra và chỉ đúng chỗ hỏng: dây bond đứt ở chân stitch, ball bond bong khỏi pad, hay keo đúc tách khỏi die. Việc đó gọi là **phân tích hỏng hóc** (failure analysis, FA).

FA và phân tích nguyên nhân gốc (RCA, 8D) hay bị dùng lẫn nhưng trả lời hai câu hỏi khác nhau:

- **FA**: hỏng *ở đâu* và hỏng *vật lý gì* (đứt, bong, nứt, cháy, ăn mòn). Đây là bằng chứng.
- **RCA / 8D**: *vì sao* chỗ đó hỏng và phải sửa hệ thống thế nào để không lặp lại. Đây là suy luận dựa trên bằng chứng.

Không có FA, 8D dễ thành đoán. Có FA mà không nối về quy trình, báo cáo FA chỉ là một tập ảnh đẹp. Bài này là bài mở đầu của chuyên đề Failure Analysis trên trang; bài tiếp theo đi vào [các cơ chế hỏng hay gặp trong package](/chat-luong/fa-co-che-hong/).

## 1. Bảy bước của một ca FA

![Luồng phân tích hỏng hóc](f0-luong-fa.svg)

Các phòng FA của hãng bán dẫn mô tả quy trình gần giống nhau: xem lại thông tin, xác nhận lỗi, kiểm tra không phá hủy, mở mẫu, khoanh vùng lỗi, phân tích chỗ hỏng và viết báo cáo nguyên nhân. Trang FAQ về FA của một hãng bán dẫn lớn liệt kê đúng trình tự đó.

**1. Thu thập thông tin.** Lỗi gì, xảy ra ở đâu (test cuối, lắp ráp ở khách, ngoài thị trường), tỉ lệ bao nhiêu, mẫu đã trải qua những gì (hàn mấy lần, điều kiện sử dụng), lô và ngày sản xuất. Thiếu bước này, phòng FA không biết nên tìm gì và dễ chọn sai kỹ thuật.

**2. Xác nhận lỗi.** Đo lại để chắc chắn mẫu thật sự hỏng và hỏng đúng kiểu được báo: hở, ngắn, rò, hay chỉ sai chức năng. Công cụ thường dùng là curve tracer (vẽ đường I–V từng chân), bàn đo theo ứng dụng hoặc máy test sản xuất. Nếu không tái hiện được lỗi, ca đó có thể thành "không tìm thấy lỗi" (no fault found); khi đó cần hỏi lại điều kiện lúc hỏng (nhiệt độ, điện áp, rung) chứ không đóng hồ sơ ngay.

**3. Kiểm tra không phá hủy.** Soi bên ngoài, chụp X-ray, soi siêu âm (CSAM), đo TDR. Mẫu vẫn còn nguyên, có thể đo lại và gửi đi chỗ khác.

**4. Khoanh vùng lỗi (fault isolation).** Tìm vị trí hỏng trên die hoặc trong package: chụp ảnh nhiệt hồng ngoại (lock-in thermography) để tìm điểm nóng, kính hiển vi phát xạ photon để tìm chỗ rò, TDR để biết chỗ hở nằm cách chân bao xa. Một số kỹ thuật làm được qua lớp keo đúc, một số phải mở mẫu trước.

**5. Mở mẫu.** Gỡ keo đúc để lộ die và dây (decap), hoặc cắt ngang qua đúng vị trí nghi ngờ rồi mài bóng (cross-section). Từ bước này mẫu không quay lại trạng thái cũ được. Sau khi decap nên đo lại một lần: nếu kiểu lỗi thay đổi, có thể chính việc mở mẫu đã tác động tới chỗ hỏng, hoặc lỗi nằm ở lớp keo vừa bị gỡ.

**6. Phân tích vật lý.** Soi chỗ hỏng bằng kính hiển vi quang học và kính hiển vi điện tử quét (SEM), phân tích thành phần nguyên tố bằng EDX, cắt chính xác tới vài trăm nanomet bằng chùm ion hội tụ (FIB). Đây là bước cho ra "bức ảnh bằng chứng".

**7. Kết luận và báo cáo.** Báo cáo phải nối được ba thứ: kiểu lỗi điện (ví dụ hở chân 12), chỗ hỏng vật lý (ball bond chân 12 bong khỏi pad) và cơ chế (lớp IMC dưới ball bị ăn mòn). Sau đó phòng FA làm việc với kỹ sư quy trình, lắp ráp và test để đưa ra hành động sửa.

## 2. Nguyên tắc vàng: không phá hủy trước, phá hủy sau

Mỗi bước phá hủy xóa đi một phần bằng chứng. Decap bằng axit gỡ luôn lớp keo đúc, nên không còn thấy keo có tách khỏi die hay không. Cắt lớp chỉ cho thấy một mặt phẳng; nếu cắt sai chỗ, vết nứt ở chỗ khác mất luôn. Vì vậy các phòng FA đều làm các bước không phá hủy trước, chụp ảnh và lưu dữ liệu đầy đủ, rồi mới quyết định cắt hay mở ở đâu.

![Kỹ thuật FA: cho biết gì, có phá mẫu không](f1-ky-thuat.svg)

Vài điểm thực tế với từng nhóm kỹ thuật:

- **X-ray** thấy rõ dây vàng trên khung đồng vì vàng cản tia X mạnh hơn hẳn. Với dây đồng trên khung đồng, tương phản kém hơn nhiều vì hai vật liệu hấp thụ tia X gần như nhau. Bài [X-ray](/back-end/x-ray/) trên trang nói về máy X-ray trong line; trong phòng FA còn có X-ray CT dựng ảnh 3D.
- **CSAM** là cách chính để thấy tách lớp và nứt bên trong, vì siêu âm phản xạ rất mạnh ở khe khí. Cách đọc ảnh và chọn tần số có trong bài [CSAM](/back-end/csam/).
- **TDR** (đo phản xạ trong miền thời gian) gửi xung vào chân và đo tín hiệu dội lại, từ đó ước lượng chỗ hở hay ngắn nằm ở đoạn nào: trong substrate, ở mối hàn hay sát die.
- **Decap**: cách truyền thống là nhỏ axit nitric bốc khói hoặc axit sulfuric nóng lên mặt package để ăn keo đúc. Cách này hợp với dây vàng. Dây đồng dễ bị axit ăn theo, nên các phòng FA chuyển sang dùng laser để bóc phần lớn lớp keo trước rồi mới nhỏ hỗn hợp axit trong thời gian ngắn, hoặc dùng plasma.
- **Cắt lớp + SEM/EDX** cho thấy độ dày lớp liên kim (IMC), vết nứt trong mối hàn, rỗ dưới die, và cho biết chỗ ăn mòn có clo, lưu huỳnh hay không.

## 3. Phần việc của kỹ sư hiện trường khi có hàng hỏng

FA thường làm trong phòng thí nghiệm của khách hoặc của hãng chip, không phải việc của FSE. Nhưng chất lượng của ca FA phụ thuộc rất nhiều vào những gì người ở line gom được trong vài giờ đầu. Đây là lúc FSE giúp được nhiều nhất.

![Những thứ cần gom ngay khi phát hiện hàng hỏng](f2-gom-du-lieu.svg)

**Giữ mẫu nguyên trạng.** Không lau, không chỉnh chân, không đem đi đo đi đo lại "cho chắc". Mỗi lần cắm vào socket, kẹp que đo hay hàn lại là thêm một lần mẫu có thể bị tác động cơ học hoặc phóng tĩnh điện. Cho mẫu vào túi chống tĩnh điện, ghi nhãn rõ ràng, giữ đúng chiều trên strip nếu còn strip.

**Lấy kèm mẫu tốt.** Một unit tốt cùng lô, cùng strip là thứ so sánh quý nhất: cùng vật liệu, cùng máy, chỉ khác ở chỗ hỏng.

**Truy xuất tới từng vị trí.** Unit hỏng nằm ở hàng nào, cột nào trên strip, đi qua đầu gắn nào, nozzle nào, buồng nào của lò. Lỗi dồn vào một vị trí cố định thường chỉ về máy; lỗi rải đều thường chỉ về vật liệu hoặc thiết kế.

**Ghi lại "cái gì vừa thay đổi".** Máy vừa PM, vừa thay nozzle, vừa đổi lô keo, vừa sửa recipe, vừa đổi người vận hành? Những sự kiện này là ứng viên số một cho nguyên nhân và thường chỉ người ở line mới biết.

**Chụp log trước khi bị ghi đè.** Alarm, nhiệt độ, lực, áp suất quanh thời điểm sản xuất lô hỏng. Nhiều máy chỉ lưu log vài ngày đến vài tuần.

Nếu chính FSE là người sửa máy sau sự cố, nên ghi lại tình trạng máy *trước khi* sửa (ảnh nozzle mòn, kim đẩy cong, cảm biến lệch). Đó là bằng chứng mà báo cáo FA sau này cần để khép vòng.

## 4. Đọc kết luận FA thế nào

Báo cáo FA hay kết thúc bằng một cụm từ ngắn. Mỗi cụm từ nên dẫn tới vài câu hỏi tiếp theo, không phải dấu chấm hết.

| Kết luận trong báo cáo | Câu hỏi nên hỏi tiếp |
|---|---|
| "Tách lớp giữa keo đúc và die pad" | Tách trước hay sau khi hàn? Mẫu có hút ẩm quá thời gian cho phép không? Các unit tốt cùng lô có tách lớp không? |
| "Ball bond nâng (ball lift)" | Bề mặt pad sau khi nâng trông thế nào: còn nhôm, có IMC, có vết bẩn? Lực kéo dây và lực cắt ball của lô đó ra sao? |
| "EOS" (quá áp, quá dòng) | Năng lượng đến từ đâu: nguồn của bo, socket test, máy không nối đất? Có nhiều unit hỏng cùng một chân không? |
| "Nứt die" | Vết nứt bắt đầu từ cạnh (khả năng do cắt) hay từ mặt sau (khả năng do mài hoặc kim đẩy)? |
| "Không tìm thấy lỗi" | Đo trong điều kiện nào? Lỗi có phụ thuộc nhiệt độ hay xảy ra ngắt quãng không? |

Một báo cáo FA tốt luôn có **chuỗi bằng chứng**: ảnh ở từng bước, vị trí cắt, mẫu đối chứng. Nếu báo cáo chỉ có một bức ảnh SEM đẹp kèm kết luận chắc nịch mà không có mẫu tốt để so, nên hỏi thêm.

## 5. Nối FA với 8D

Trong [8D](/ghi-chep/tu-duy-8d/), FA nằm ở bước D4 (nguyên nhân gốc). FA cho *nguyên nhân phát sinh* về mặt vật lý: chỗ nào hỏng và hỏng thế nào. Nhóm 8D còn phải trả lời hai câu nữa mà FA không trả lời thay được:

- **Vì sao quy trình tạo ra chỗ hỏng đó?** Ví dụ ball bond bong do bề mặt pad bị nhiễm bẩn, nhiễm bẩn do plasma clean bị bỏ qua sau PM.
- **Vì sao không phát hiện?** Ví dụ kiểm tra kéo dây chỉ lấy mẫu đầu ca, trong khi lỗi xuất hiện giữa ca.

Cách kiểm tra lại một kết luận nguyên nhân gốc hiệu quả nhất vẫn là **tái tạo lỗi**: chạy lại đúng điều kiện nghi ngờ trên mẫu tốt và xem có ra đúng kiểu hỏng không. Nếu ra, FA và 8D khớp nhau.

## Đọc thêm

- [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
- [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
- [Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL](/chat-luong/fa-do-tin-cay/)
- [Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB](/chat-luong/fa-pha-huy/)
- [Khoanh vùng lỗi trên die: ảnh nhiệt lock-in, phát xạ photon, OBIRCH](/chat-luong/fa-khoanh-vung/)
- [Đọc và viết báo cáo FA: chuỗi bằng chứng, mẫu đối chứng, nối sang 8D](/chat-luong/fa-bao-cao/)
- [Tư duy 8D](/ghi-chep/tu-duy-8d/)
- [CSAM – soi rỗ và tách lớp bằng siêu âm](/back-end/csam/) · [X-ray](/back-end/x-ray/)

## Tài liệu tham khảo

- Texas Instruments, [Failure analysis (Quality & reliability FAQ)](https://www.ti.com/quality-reliability/faqs/failure-analysis.html)
- Thermo Fisher Scientific, [Non-Destructive Semiconductor Defect Detection in Advanced Packaging Technology](https://www.thermofisher.com/blog/semiconductors/non-destructive-semiconductor-defect-detection-advanced-packaging-technology/)
- Thermo Fisher Scientific, [Innovative failure analysis solutions for advanced packaging (white paper)](https://documents.thermofisher.com/TFS-Assets/MSD/Reference-Materials/innovative-failure-analysis-solutions-for-advanced-packaging-wp.pdf)
- CERN Indico, [2D and 3D Non Destructive Analysis for electronic components and modules (2018)](https://indico.cern.ch/event/678226/contributions/2965633/)
- ASM International, EDFA Magazine 11/2016, [EOTPR, 3-D x-ray và plasma FIB trong luồng FA](https://static.asminternational.org/EDFA/201611/files/assets/basic-html/page-38.html)
- AnySilicon, [Package Failure Analysis](https://anysilicon.com/package-failure-analysis/)
- CALCE, University of Maryland, [Failure Analysis – Decapsulation](https://web.calce.umd.edu/TSFA/decap.htm)
- J. E. Klein, L. A. Copeland, ISTFA 2010, [Decapsulation of Copper Bonded Plastic Encapsulated ICs Utilizing Laser Ablation and Mixed Acid Chemistry](https://asm.confex.com/asm/istfa10/techprogram/paper_26971.htm)
- NASA NEPP Workshop 2016, [Experiences with Decapsulation of Copper Bond Wire Devices using Laser Ablation](https://nepp.nasa.gov/workshops/etw2016/talks/13MON/20160613-1430-Devaney-TrevsNEPP2016.pdf)
- US Patent 11295968, [System and method for decapsulation of plastic integrated circuit packages](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11295968)
- Electronic Design, [Identifying EOS and ESD Failures in Semiconductor Devices](https://www.electronicdesign.com/technologies/power/article/21799782/identifying-eos-and-esd-failures-in-semiconductor-devices)
