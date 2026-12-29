---
title: "Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS"
date: 2026-12-26
tags: [failure analysis, cơ chế hỏng, popcorn, MSL, IMC, Kirkendall, ăn mòn, dây đồng, mỏi mối hàn, nứt die, EOS, ESD]
summary: Mỗi cơ chế hỏng có dấu hiệu riêng, có phép thử độ tin cậy làm nó lộ ra, và có công đoạn trong line là nơi nó bắt đầu. Bài này đi qua bảy cơ chế hay gặp ở package bán dẫn, cách nhận ra từng cơ chế trong báo cáo FA, và từ đó lần ngược về máy nào, thông số nào cần xem lại.
draft: false
---
Báo cáo FA kết luận "ball bond bị ăn mòn" hay "tách lớp ở die pad". Với phòng thí nghiệm, đó là kết thúc của ca phân tích. Với người làm ở line, đó mới là điểm bắt đầu: ăn mòn do đâu, tách lớp từ công đoạn nào, máy nào cần xem lại.

Bài này nối hai đầu đó. Mỗi cơ chế dưới đây gồm: nó xảy ra thế nào, phép thử độ tin cậy nào hay làm nó lộ ra, FA thấy nó ra sao, và nó liên quan tới công đoạn nào trong line. Cách làm một ca FA từ đầu đến cuối có trong bài [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/).

![Những chỗ hỏng hay gặp trong một package dây bond](c0-vi-tri-hong.svg)

## 1. Hút ẩm, tách lớp và popcorn

Keo đúc epoxy (EMC) **hút ẩm** từ không khí. Khi package đã hút ẩm đi qua lò hàn reflow ở khoảng 210–260 °C, hơi ẩm bên trong hóa hơi nhanh hơn tốc độ nó kịp thoát ra. Áp suất hơi tăng đột ngột làm mặt tiếp xúc yếu nhất bong ra (keo với die pad, keo với die). Nặng hơn, vết nứt chạy ra tới bề mặt package. Hiện tượng này gọi là **popcorn**.

![Bốn giai đoạn của popcorn](c2-popcorn.svg)

Nghiên cứu về cơ chế này chỉ ra rằng không chỉ áp suất hơi, mà cả **độ bám dính của mặt tiếp xúc giảm đi khi có ẩm ở nhiệt độ cao** mới là yếu tố quyết định tách lớp. Vì vậy hai package hút cùng lượng ẩm vẫn có thể cho kết quả khác nhau nếu bề mặt die pad khác nhau (bị oxy hóa, bị nhiễm bẩn, hoặc khác lớp mạ).

Tách lớp nhẹ có thể chưa làm hỏng điện ngay. Nhưng khe tách là đường cho ẩm và ion đi vào, và mỗi chu kỳ nhiệt sau đó làm keo cọ vào die, kéo dây bond. Lỗi điện có thể xuất hiện rất lâu sau đó.

- **Phép thử làm lộ ra**: phân loại độ nhạy ẩm (MSL) theo IPC/JEDEC J-STD-020, và bước tiền xử lý (preconditioning) gồm hút ẩm rồi cho qua reflow trước các phép thử độ tin cậy khác.
- **FA thấy gì**: CSAM cho thấy vùng tách lớp sáng lên ở mặt die pad hoặc mặt die; [cắt lớp](/chat-luong/fa-pha-huy/) thấy khe hở và vết nứt.
- **Liên quan tới line**: điều kiện đúc và sấy sau đúc ([Molding](/back-end/molding/)), bảo quản EMC ([EMC](/material/emc/)), đóng gói khô và thời gian để ngoài túi theo J-STD-033, độ sạch bề mặt khung trước khi đúc.

## 2. Liên kim Au–Al và rỗ Kirkendall ở ball bond

Dây vàng hàn lên pad nhôm tạo ra các hợp chất liên kim (IMC) Au–Al. Một lớp IMC mỏng, phủ đều là dấu hiệu mối bond tốt. Vấn đề là IMC **tiếp tục lớn lên** khi package nằm ở nhiệt độ cao. Vàng khuếch tán vào nhôm nhanh hơn nhôm khuếch tán vào vàng, nên ở một phía để lại các lỗ trống li ti gọi là **rỗ Kirkendall**. Các lỗ này gom lại thành vết nứt, điện trở mối bond tăng dần rồi hở hẳn.

Một nghiên cứu của NASA ghi nhận ở 175 °C, nhôm dưới mối bond đã bắt đầu chuyển thành pha Au–Al chỉ sau khoảng 2 giờ, và sau khoảng 10 giờ toàn bộ lớp nhôm dưới bond trong mẫu thử đã bị tiêu thụ hết. Tốc độ phụ thuộc mạnh vào nhiệt độ, nên lỗi này hay lộ ra ở phép thử lưu trữ nhiệt độ cao. Pha AuAl₂ có màu tím đặc trưng, ngành gọi là "purple plague". Pha thêm palladium vào dây vàng là một cách để làm chậm khuếch tán và giảm rỗ.

- **Phép thử làm lộ ra**: lưu trữ nhiệt độ cao (HTSL), chu kỳ nhiệt.
- **FA thấy gì**: điện trở chân tăng; kéo dây thì ball nâng khỏi pad; cắt lớp và SEM thấy lớp IMC dày, dải rỗ dọc mặt tiếp xúc.
- **Liên quan tới line**: chất lượng mối bond ban đầu (lực, năng lượng siêu âm, nhiệt độ bàn, độ sạch pad). IMC phủ kém ngay từ đầu thì mối bond yếu đi nhanh hơn khi già hóa.

## 3. Ăn mòn mối bond dây đồng

Dây đồng rẻ hơn dây vàng nhiều nên được dùng rất rộng, nhưng nhạy với **ăn mòn**. Ion clo và các ion halogen khác trong keo đúc, gặp hơi ẩm, tấn công lớp IMC Cu–Al giữa ball bond và pad. Điện trở tăng rồi hở mạch. Các tài liệu sáng chế về keo đúc mô tả cơ chế này khá rõ: ion clo bị hút về các pad mang điện áp dương, nên ăn mòn nặng hơn hẳn khi có điện áp; một mẫu qua được phép thử ẩm không điện áp vẫn có thể hỏng khi thử có điện áp, và điện áp càng cao càng dễ hỏng.

Nguồn halogen có thể là tạp chất ion trong keo, hoặc sản phẩm phân hủy của chất chống cháy gốc brom khi keo bị nung lâu. Các hướng xử lý thường thấy là chọn keo đúc có hàm lượng clo thấp và pH phù hợp, hoặc dùng dây đồng phủ palladium.

- **Phép thử làm lộ ra**: thử ẩm nhiệt độ cao có điện áp (bHAST), thử nhiệt ẩm có điện áp (THB).
- **FA thấy gì**: ball bond ở các chân nguồn dương hỏng nhiều hơn chân khác; EDX tại chỗ ăn mòn thấy clo.
- **Liên quan tới line**: chọn và bảo quản keo đúc, nhiễm bẩn ion trong quá trình (tay người, nước rửa, khí), chất lượng bond ban đầu.

## 4. Mỏi mối hàn do chu kỳ nhiệt

Package, mối hàn và bo mạch giãn nở theo nhiệt khác nhau (khác hệ số giãn nở nhiệt, CTE). Mỗi lần thiết bị nóng lên rồi nguội đi, mối hàn bị kéo cắt một chút. Sau hàng nghìn chu kỳ, vết nứt mỏi hình thành, thường ở sát pad hoặc sát lớp IMC, rồi lan dần qua mối hàn.

Kiểu package ảnh hưởng rất lớn tới tuổi thọ. Theo một bài trình bày của IEEE về độ tin cậy mối hàn, ở chu kỳ −40 đến 125 °C, QFP chân cong có thể chịu trên 10.000 chu kỳ, BGA khoảng 3.000–8.000, QFN khoảng 1.000–3.000, còn CSP và flip chip không underfill dưới 1.000. Đó là lý do flip chip gần như luôn cần underfill: lớp keo chia tải ra toàn bộ mặt die thay vì dồn vào từng bump.

- **Phép thử làm lộ ra**: chu kỳ nhiệt (TC), va đập nhiệt, chu kỳ công suất.
- **FA thấy gì**: điện trở chuỗi mối hàn tăng dần rồi hở ngắt quãng; cắt lớp thấy vết nứt chạy ngang mối hàn, thường ở các bóng hàn góc ngoài cùng, nơi biến dạng lớn nhất.
- **Liên quan tới line**: profile [lò reflow](/back-end/reflow-oven/), lượng kem hàn và rỗ trong mối hàn, chất lượng [underfill](/back-end/underfill-dispenser/) (rỗ, tách lớp keo làm mất tác dụng chia tải).

## 5. Nứt die và mẻ cạnh

Die silicon giòn, càng mỏng càng dễ nứt. Vết nứt thường bắt đầu từ một khuyết tật nhỏ có sẵn: vết mẻ ở cạnh do cắt, vết xước mặt sau do mài, hoặc điểm chịu lực của kim đẩy khi gắp die khỏi tape. Lúc đầu vết nứt có thể quá nhỏ để ảnh hưởng điện. Ứng suất từ keo đúc và chu kỳ nhiệt làm nó lan dần cho tới khi cắt qua mạch.

Một nghiên cứu về gắp die siêu mỏng (20–30 µm) chỉ ra hai kiểu nứt do kim đẩy: nứt chính die đang gắp và nứt die bên cạnh. Cả hai xảy ra khi kim đẩy lên quá cao hoặc thời gian gắp quá ngắn; ngược lại, đẩy không đủ cao thì die không bong khỏi tape.

- **Phép thử làm lộ ra**: chu kỳ nhiệt, va đập nhiệt; đôi khi lộ ra ngay ở test cuối.
- **FA thấy gì**: vết nứt bắt đầu từ cạnh (nghi do cắt) hay từ một điểm ở mặt sau trùng vị trí kim (nghi do gắp).
- **Liên quan tới line**: [Back Grinding](/back-end/back-grinding/), cắt wafer, [Die Bonder](/back-end/die-bonder/) (chiều cao, tốc độ kim đẩy, độ mòn kim, chân không giữ tape).

## 6. Wire sweep và chạm dây

Khi bơm keo đúc vào khuôn, dòng keo chảy qua kéo dây bond lệch khỏi vị trí ban đầu (wire sweep). Dây lệch quá nhiều thì chạm dây bên cạnh hoặc chạm mép die, gây ngắn mạch. Dây dài, mảnh và vòng dây cao thì dễ bị kéo hơn.

- **Phép thử làm lộ ra**: X-ray sau đúc, test điện (ngắn mạch giữa hai chân kề nhau).
- **FA thấy gì**: X-ray thấy hướng lệch của dây trùng với hướng keo chảy trong khuôn.
- **Liên quan tới line**: tốc độ và áp suất bơm keo, độ nhớt và thời gian gel của EMC ([Molding](/back-end/molding/), [EMC](/material/emc/)), hình dạng vòng dây khi bond.

## 7. EOS và ESD

**EOS** (quá áp, quá dòng) là khi linh kiện nhận điện áp hoặc dòng vượt định mức trong thời gian tương đối dài; **ESD** là phóng tĩnh điện, rất nhanh với năng lượng nhỏ hơn. Cả hai đều phá hủy bằng nhiệt hoặc điện trường: chảy kim loại, thủng lớp oxit, cháy tiếp giáp p-n.

Dấu hiệu thường khác nhau. EOS thường để lại **vùng hư hại rộng**: kim loại chảy trên diện rộng, dây bond chảy, keo đúc cháy thành than, đôi khi phồng hay thủng package nhìn thấy từ ngoài. ESD thường gây **hư hại rất nhỏ, cục bộ**, ví dụ một lỗ thủng li ti ở lớp oxit, phải dùng kính hiển vi phát xạ hoặc ảnh nhiệt mới định vị được. Tuy vậy không có cách tuyệt đối để phân biệt hai loại chỉ bằng hình dạng vết cháy; một số kiểu ESD mạnh trông giống hệt EOS. Trong ngành có ước tính khoảng 25–35% số lỗi được quy về EOS/ESD, và đây cũng là nhóm lỗi hay bị "đổ lỗi qua lại" nhất.

- **Phép thử làm lộ ra**: test điện (rò ở chân I/O, ngắn nguồn), sự cố ở ứng dụng.
- **FA thấy gì**: curve trace thấy rò hoặc ngắn ở một chân; [ảnh nhiệt hoặc phát xạ](/chat-luong/fa-khoanh-vung/) thấy điểm nóng; sau decap thấy kim loại chảy.
- **Liên quan tới line**: nối đất của máy và bàn làm việc, ion hóa khí ở các trạm tách tape hay bóc màng, socket và quy trình bật tắt nguồn ở máy test. Kỹ sư máy kiểm tra được những điểm này bằng đồng hồ đo điện trở nối đất và máy đo tĩnh điện.

## 8. Bảng lần ngược: từ cơ chế về công đoạn

![Cơ chế, phép thử làm lộ ra và công đoạn liên quan](c1-co-che-phep-thu.svg)

Khi cầm một báo cáo FA, cách dùng bảng trên:

1. Xác định cơ chế mà FA kết luận.
2. Xem phép thử nào làm lỗi lộ ra. Nếu lỗi xuất hiện ở phép thử không liên quan tới cơ chế đó (ví dụ "Kirkendall" mà lỗi chỉ xuất hiện sau thử ẩm), nên hỏi lại.
3. Đi về công đoạn liên quan và đối chiếu với dữ liệu thật của lô hỏng: máy nào, đầu nào, thông số lúc đó, vật liệu lô nào, vừa thay đổi gì.

Một cơ chế thường có nhiều công đoạn góp phần. Tách lớp có thể do đúc, do bảo quản, cũng có thể do bề mặt khung bị nhiễm bẩn ở công đoạn trước đó. Vì vậy kết luận cuối cùng nên dựa trên **so sánh với mẫu tốt** và, nếu được, **tái tạo lỗi**.

## Đọc thêm

- [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
- [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
- [Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL](/chat-luong/fa-do-tin-cay/)
- [CSAM](/back-end/csam/) · [X-ray](/back-end/x-ray/) · [Molding](/back-end/molding/) · [Die Bonder](/back-end/die-bonder/)
- [Tư duy 8D](/ghi-chep/tu-duy-8d/)

## Tài liệu tham khảo

- CALCE, University of Maryland, [Failure Analysis – Popcorn Assessment](https://calce.umd.edu/node/1444)
- CALCE, University of Maryland, [Popcorning in PEMs](https://web.calce.umd.edu/TSFA/popcorn.htm)
- X. Fan và cộng sự, IEEE Transactions on Components and Packaging Technologies, 2008, [Interfacial Delamination Mechanisms During Soldering Reflow With Moisture Preconditioning](https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_01%20IEEE%20CPT_1.pdf)
- X. Fan, ECTC 2008 PDC, [Moisture-Related Reliability](https://www.lamar.edu/engineering/_files/documents/mechanical/dr.-fan-publications/2008/Fan%202008_05%20ECTC%20PDC.pdf)
- Assembly Magazine, [Moisture Sensitive Devices](https://assemblymag.com/articles/85082-moisture-sensitive-devices)
- A. Teverovsky, NASA NEPP, [Effect of Vacuum on High-Temperature Degradation of Gold/Aluminum Wire Bonds in PEMs](https://nepp.nasa.gov/DocUploads/E894E6FE-9D6A-4F91-8D14D2B7A0B3D88F/WB%20degradation%20Teverovsky.pdf)
- C. D. Breach, F. W. Wulff, Gold Bulletin 2009, [Intermetallic growth in gold ball bonds aged at 175 °C](https://link.springer.com/doi/10.1007/BF03214919)
- US Patent 9824948, [Integrated circuit with printed bond connections](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9824948) (phần tổng quan về liên kim Au–Al và rỗ Kirkendall)
- US Patent 9331050, [Localized alloying for improved bond reliability](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9331050)
- US Patent 9093383, [Encapsulant for a semiconductor device](https://patentimages.storage.googleapis.com/c8/22/ab/5627e07f602f0d/US9093383.pdf)
- Gold Bulletin 2014, [Microstructure evolution of Cu and Au ball bonds after reliability stresses](https://link.springer.com/article/10.1007/s13404-014-0135-z)
- NASA NEPP, [Effect of Environments on Degradation of Molding Compounds and Wire Bonds](https://nepp.nasa.gov/docuploads/D0179CAD-10F4-4225-AA0EFB2D48E03C33/Effect%20of%20Environments%20on%20Degradation%20of%20MC%20and%20WB.%20NEPP.pdf)
- R. Ghaffarian, NASA JPL, [Accelerated Thermal Cycling and Failure Mechanisms for BGA and CSP Assemblies](https://ntrs.nasa.gov/api/citations/20000060832/downloads/20000060832.pdf)
- IEEE Reliability Society, [Solder Joint Reliability (bài trình bày)](https://events.vtools.ieee.org/event_media/download/22291)
- EPTC 2019, [Ultrathin Die Pick-Up for 3D Chip Stacking](https://cir.nii.ac.jp/crid/1870302167634222208?lang=en)
- Electronic Design, [Identifying EOS and ESD Failures in Semiconductor Devices](https://www.electronicdesign.com/technologies/power/article/21799782/identifying-eos-and-esd-failures-in-semiconductor-devices)
- Siemens EDA blog, [Electrical overstress detection and debugging](https://blogs.sw.siemens.com/calibre/2015/09/29/electrical-overstress-detection-and-debugging/)
- IEEE Boston Reliability Society, [EOS/ESD (bài trình bày, 2013)](https://ewh.ieee.org/r1/boston/rl/files/boston_rs_meeting_mar13.pdf)
