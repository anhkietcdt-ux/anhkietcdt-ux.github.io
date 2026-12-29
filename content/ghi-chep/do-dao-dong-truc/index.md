---
title: "Kiểm tra độ đảo và độ đồng trục: từ đồng hồ so đến spindle máy dicing"
date: 2026-12-27
tags: [độ đảo, đồng trục, TIR, đồng hồ so, sai số cosin, spindle, flange, dicing, back grinding, FSE]
summary: "Độ đảo là thứ FSE đo nhiều nhưng hay đo sai: nhầm đảo hướng kính với đảo mặt, gá đồng hồ nghiêng, đo khi spindle còn nguội. Bài này giải thích bốn khái niệm lệch tâm, méo tròn, đảo mặt, đảo toàn phần; cách chọn và gá đồng hồ so, sai số cosin; khác biệt giữa độ đảo của bề mặt và sai số chuyển động của trục; rồi áp dụng vào cụm spindle, flange và lưỡi của máy dicing: vết cắt rộng, mẻ một bên, lưỡi rung, phép thử xoay lưỡi 180° và trình tự khoanh vùng bảy bước."
draft: false
---
Trên máy dicing, [lưỡi cắt](/material/vat-tu-cat-tach/) dày vài chục micromet quay hàng chục nghìn vòng mỗi phút. Chỉ cần mặt flange lệch vài micromet là mép lưỡi đã lắc sang hai bên, vết cắt rộng hơn lưỡi, die bị mẻ một phía. Khi gặp những lỗi này, việc đầu tiên nhiều người làm là thay lưỡi mới. Nếu nguyên nhân nằm ở flange hay côn trục thì lưỡi mới cũng hỏng như lưỡi cũ.

Bài này gom phần kiến thức dùng chung: độ đảo và độ đồng trục là gì, đo bằng gì, đo thế nào cho khỏi tự lừa mình, rồi mới áp vào máy dicing. Phần quy trình cắt, lưỡi, mòn lưỡi và dressing đã có ở bài [Dicing](/back-end/dicing/), ở đây không nhắc lại.

!!! note "Giới hạn của bài"
    Bài không đưa con số dung sai cho máy cụ thể. Giới hạn độ đảo của flange, côn trục, lực siết đai ốc là của hãng máy và nằm trong manual. Các con số trong bài là ví dụ để hiểu cách tính, không phải tiêu chuẩn nghiệm thu.

## 1. Bốn khái niệm hay bị dùng lẫn

![Bốn khái niệm: lệch tâm, méo tròn, đảo mặt, đảo toàn phần](r0-khai-niem.svg)

Khi đặt đồng hồ so vào một chi tiết đang quay, kim dao động vì một trong mấy lý do sau, hoặc cả mấy lý do cùng lúc:

| Khái niệm | Nghĩa | Đồng hồ thấy gì |
|---|---|---|
| **Lệch tâm** (đồng trục) | Tâm mặt trụ không trùng tâm quay, cách nhau một khoảng e | Kim lên xuống một lần mỗi vòng, biên độ khoảng 2e |
| **Méo tròn** | Tâm đúng nhưng mặt không tròn (ô van, ba cạnh…) | Kim lên xuống nhiều lần mỗi vòng |
| **Đảo hướng kính** (radial runout) | Tổng của lệch tâm và méo tròn ở một mặt cắt | Đầu đo vuông góc với trục, đọc max trừ min |
| **Đảo mặt** (axial, face runout) | Mặt đầu không vuông góc với trục quay, hoặc không phẳng | Đầu đo song song với trục, đặt trên mặt đầu |
| **Đảo toàn phần** (total runout) | Rà đồng hồ dọc cả mặt trụ trong khi quay | Gom cả côn, cong, lệch tâm dọc chiều dài |

Giá trị đọc được gọi là **TIR** (total indicator reading): số lớn nhất trừ số nhỏ nhất trong một vòng quay. Đảo hướng kính đo tại một mặt cắt, nên mặt cắt khác có thể cho số khác.

Hai điểm cần nhớ:

- **Độ đảo luôn đo so với một trục chuẩn.** Trong dung sai hình học, trục chuẩn là datum; trên máy thật, trục chuẩn là trục quay của spindle. Cùng một chi tiết, gá trên hai trục khác nhau sẽ cho hai số khác nhau.
- **"Đồng tâm" theo nghĩa bản vẽ cũ đã bị bỏ.** Bản ASME Y14.5-2018 bỏ ký hiệu concentricity (và symmetry), khuyên dùng runout hoặc position thay vào. Lý do là concentricity định nghĩa theo các điểm giữa, đo rất khó và tốn kém, trong khi runout đo được ngay bằng đồng hồ so. Ngoài xưởng người ta vẫn nói "kiểm đồng trục", nhưng thực chất là đang đo độ đảo hướng kính.

## 2. Dụng cụ đo

### Đồng hồ so cán thẳng và đồng hồ chân gập

- **Đồng hồ so cán thẳng** (plunger dial indicator): trục đo đi thẳng, hành trình dài, hợp với đo đảo mặt trên flange lớn hoặc đo độ di chuyển của trục. Trục đo phải vuông góc với mặt cần đo.
- **Đồng hồ chân gập** (dial test indicator, lever type): đầu đo là một cánh tay xoay, hành trình ngắn, len được vào chỗ hẹp như lòng côn hay vai trục. Đây là loại hay dùng để rà côn spindle.

Chọn độ phân giải nhỏ hơn hẳn giá trị cần phân biệt. Muốn biết flange đảo 1 µm hay 3 µm thì đồng hồ 10 µm một vạch là vô ích, cần loại 1 µm hoặc 2 µm một vạch.

### Sai số cosin

![Sai số cosin của đồng hồ chân gập và bảng hệ số hiệu chỉnh](r1-sai-so-cosin.svg)

Cánh tay của đồng hồ chân gập nên nằm song song với mặt đo, để đầu bi dịch chuyển đúng phương kim đo. Khi cánh tay nghiêng một góc A, đồng hồ báo **lớn hơn** thực tế; giá trị đúng bằng số đọc nhân cos A. Nghiêng 30° là đã sai 13%, nghiêng 60° thì số đọc gấp đôi thực tế. Giữ cánh tay trong khoảng ±15° thì sai số dưới 3,5%.

Sai số cosin chỉ quan trọng khi cần **con số tuyệt đối**, ví dụ để so với giới hạn trong manual. Khi chỉ cần chỉnh cho kim đứng yên (đưa về không), góc nghiêng không làm hỏng kết quả.

### Đế từ, lực đè và cảm biến không tiếp xúc

- Đế từ và cần nối phải cứng, càng ít khớp càng tốt. Cần dài, mảnh thì tự rung và tự uốn, kim nhảy dù chi tiết không đảo.
- Cho đầu đo đè trước một đoạn (preload) để kim không bị hẫng ở điểm thấp.
- Với chi tiết không được chạm (lưỡi cắt mỏng, mặt đã mài tinh) hoặc khi cần đo lúc trục đang chạy ở tốc độ thật, dùng **cảm biến điện dung hoặc cảm biến laser**. Đo không tiếp xúc cũng là cách đo độ dài thêm của spindle khi nóng lên.

## 3. Đo thế nào cho đúng

1. **Làm sạch** mặt đo, mặt côn, mặt flange. Một hạt bụi hay một vết bavia cho ra một đỉnh nhọn trên kim, rất dễ nhầm với đảo thật.
2. **Gá đồng hồ lên phần đứng yên của máy**, càng gần điểm đo càng tốt. Đừng gá lên nắp che hay tấm mỏng.
3. **Quay chậm bằng tay**, ít nhất hai vòng, đọc max và min. Kim phải quay về đúng số cũ sau mỗi vòng; nếu không về, có thứ đang trượt hoặc đang lỏng.
4. **Đánh dấu vị trí điểm cao** bằng bút trên chi tiết. Vị trí này dùng để so khi lắp lại hoặc khi xoay chi tiết đi một góc.
5. **Đo lặp lại** sau khi tháo gá đồng hồ ra và gá lại. Hai lần chênh nhau nhiều hơn giá trị cần phân biệt thì cách gá có vấn đề, chưa kết luận gì về chi tiết.
6. **Ghi lại điều kiện đo**: nguội hay sau warm-up, có khí ổ đỡ hay không, vị trí bán kính đặt đầu đo.

!!! warning "Spindle ổ đỡ khí"
    Spindle máy dicing và máy mài thường là loại ổ đỡ khí: trục nổi trên một màng khí rất mỏng. Không quay trục khi chưa cấp khí ổ đỡ đúng áp, kể cả quay tay, vì hai mặt ổ sẽ cọ thẳng vào nhau. Các hãng làm spindle loại này đều ghi rằng phần lớn hỏng hóc đến từ khí cấp vào không đủ hoặc không sạch. Làm theo đúng trình tự an toàn trong manual trước khi chạm vào trục.

### Độ đảo của bề mặt và sai số chuyển động của trục

Có hai thứ hay bị gộp làm một:

- **Độ đảo** là của **bề mặt**: mặt côn, mặt flange, mép lưỡi. Nó gồm cả lỗi hình dạng của bề mặt đó lẫn lỗi lắp.
- **Sai số chuyển động** (error motion) là của **trục quay**: trục không quay quanh một đường cố định mà còn dịch hướng kính, dịch dọc trục và lắc (tilt) khi quay. Các tiêu chuẩn ISO 230-7 và ASME B89.3.4 mô tả cách đo phần này bằng một quả cầu hoặc trục chuẩn và cảm biến không tiếp xúc, rồi tách bỏ lỗi tròn của chính vật chuẩn.

Đồng hồ so đặt trên côn trục cho ra tổng của cả hai. Spindle ổ đỡ khí có sai số chuyển động hướng kính rất nhỏ: một bài tổng quan của cộng đồng đo lường chính xác châu Âu xếp loại này trong khoảng 1–100 nm, so với trên 1 µm của spindle máy công cụ thông thường. Vì vậy khi đồng hồ báo vài micromet thì gần như chắc chắn nguyên nhân là bề mặt bẩn, xước, biến dạng hoặc lắp sai, chứ không phải ổ đỡ. Thay spindle vì một số đọc như vậy là quyết định đắt tiền và thường sai.

### Nhiệt

Spindle chạy tốc độ cao nóng lên và dài ra. Một nghiên cứu trên spindle phay vi mô chạy 30.000–60.000 vòng/phút, có làm mát và có bù nhiệt, vẫn đo được độ dài thêm tới khoảng 16 µm. Với máy dicing, độ dài thêm theo phương trục làm lưỡi lệch sang bên, còn phần giãn nở khác làm chiều cao lưỡi trôi. Vì vậy:

- Đo và so sánh trong cùng một điều kiện nhiệt, tốt nhất là sau thời gian warm-up mà manual quy định.
- Sau khi dừng máy lâu, đo lại chiều cao lưỡi (setup) trước khi cắt sản phẩm.

## 4. Áp dụng vào máy dicing

![Cụm spindle, flange và lưỡi của máy dicing, các điểm cần kiểm](r2-cum-spindle.svg)

Chuỗi lắp từ trong ra ngoài là: côn trục (mũi spindle), flange gắn trên côn, lưỡi kẹp giữa flange trong và flange ngoài, cuối cùng là đai ốc. Mỗi mặt tiếp xúc trong chuỗi này góp một phần vào độ đảo của mép lưỡi.

- **Lưỡi có hub** đã được gắn sẵn trên một moay-ơ nhôm, mặt chuẩn của hub tựa vào mặt flange. Tài liệu sáng chế về cụm này ghi rõ: độ vuông góc của lưỡi với trục được quyết định bởi độ phẳng của mặt flange và mặt chuẩn của lưỡi.
- **Lưỡi không hub** được kẹp trực tiếp giữa hai flange, nên độ phẳng, độ sạch của **cả hai** mặt kẹp đều quan trọng.

### Đảo mặt bị phóng to ở mép lưỡi

Đồng hồ thường chỉ đặt được trên mặt flange ở một bán kính nhỏ hơn bán kính mép lưỡi. Nếu mặt flange nghiêng, lệch ở mép lưỡi tỉ lệ thuận với bán kính:

> lệch ở mép lưỡi ≈ đảo mặt đo được × (bán kính mép lưỡi ÷ bán kính đặt đầu đo)

Ví dụ minh họa: đo được 2 µm ở bán kính 20 mm, mép lưỡi ở bán kính 28 mm, thì mép lưỡi lắc khoảng 2,8 µm. Phần lưỡi nhô ra khỏi flange (exposure) càng dài thì lưỡi càng dễ uốn và rung thêm; một sáng chế về lưỡi cắt khuyên phần nhô không quá 20–25 lần độ dày lưỡi. Đây là lý do bài Dicing khuyên giữ exposure vừa đủ.

### Hai kiểu đảo để lại hai kiểu dấu vết

![Hệ quả của đảo hướng kính và đảo mặt lên vết cắt](r3-he-qua.svg)

| Kiểu đảo | Dấu vết hay gặp |
|---|---|
| **Đảo hướng kính** (lưỡi lệch tâm) | Chỉ một phần chu vi lưỡi ăn sâu nhất, tải cắt dao động theo từng vòng, lưỡi mòn không đều, đáy rãnh gợn sóng, rung tăng |
| **Đảo mặt** (lưỡi lắc) | Vết cắt rộng hơn bề dày lưỡi, mẻ mép nhiều hơn ở một bên, rãnh không thẳng, tiếng rít |

Một tài liệu sáng chế về lưỡi có hub mô tả đúng trường hợp này: lưỡi lắc làm một lưỡi dày 0,002 inch cắt ra vết rộng 0,003 inch, tức rộng hơn 50%. Cũng tài liệu đó tính rằng ở 30.000 vòng/phút lưỡi bị uốn qua lại 500 lần mỗi giây, nên lưỡi lắc còn mau mỏi và nứt.

Mất cân bằng là nguồn rung thứ ba, không phải độ đảo hình học nhưng cho triệu chứng giống: rung và mẻ mép mặt trên. Hướng dẫn xử lý lỗi dicing của phòng sạch UCSB khuyên cân bằng động cụm flange và lưỡi khi gặp mẻ mặt trên.

### Phép thử xoay lưỡi 180°

Đây là phép thử rẻ nhất và nên làm đầu tiên khi thấy mẻ lệch về một bên:

1. Đánh dấu vị trí lưỡi so với flange.
2. Tháo lưỡi, vệ sinh mặt kẹp, lắp lại lưỡi xoay đi 180° so với vị trí cũ.
3. Cắt thử và so sánh.

Nếu phía bị mẻ đổi theo lưỡi, lỗi nằm ở lưỡi hoặc hub. Nếu phía bị mẻ vẫn ở chỗ cũ, lỗi không nằm ở lưỡi: xem tiếp vòi nước, tape, flange, côn trục và độ vuông góc của spindle với trục X.

### Những lỗi lắp hay gặp

- **Bụi, nước khô, cặn silicon trên côn trục hoặc mặt flange.** Chỉ một lớp mỏng cũng làm flange ngồi nghiêng. Vệ sinh bằng vật liệu và dung môi manual cho phép; không dùng vật cứng cạo lên mặt côn.
- **Va đập** khi tháo lắp flange để lại vết lõm hoặc bavia trên mép. Kiểm mép flange dưới kính lúp mỗi lần thay.
- **Siết đai ốc quá lực.** Đai ốc flange thường là ren ngược. Các SOP của phòng sạch đại học đều nhấn mạnh không siết quá tay, vì lực quá lớn làm biến dạng flange và chính lưỡi. Dùng đúng cờ lê và lực theo manual.
- **Đai ốc ngồi không đều với hub**: mặt đai ốc phải bằng mặt hub sau khi siết. Nếu chênh, có thứ kẹt bên trong.
- **Lẫn flange giữa các spindle** hoặc giữa các máy. Mỗi bộ flange và côn trục có sai lệch riêng, ghép chéo thì kết quả đo cũ không còn đúng. Đánh dấu flange theo spindle và đo lại sau khi đổi.

## 5. Trình tự khoanh vùng

![Trình tự bảy bước khoanh vùng lỗi rung, mẻ và vết cắt rộng](r4-khoanh-vung.svg)

1. **Xem vết cắt** dưới kính: mẻ một bên hay hai bên, mặt trên hay mặt dưới, vết rộng hơn lưỡi bao nhiêu, rãnh thẳng hay lượn.
2. **Lắp lại lưỡi xoay 180°** như mục trên.
3. **Lỗi đi theo lưỡi?** Có thì đổi lưỡi hoặc xét lô lưỡi. Không thì đi tiếp.
4. **Vệ sinh và lắp lại** côn, flange, đai ốc; kiểm mép flange có lõm hay bavia.
5. **Đo đảo mặt của flange** ở bán kính lớn nhất đặt được đầu đo, so với giới hạn trong manual.
6. **Chạy spindle không lắp flange** (nếu manual cho phép) ở vài tốc độ. Còn rung là vấn đề nằm ở spindle hoặc ở tốc độ trùng tần số cộng hưởng; hết rung là vấn đề ở cụm flange và lưỡi. Hướng dẫn của UCSB cũng khuyên thử đổi tốc độ quay để tránh vùng cộng hưởng.
7. **Kiểm độ vuông góc của spindle với trục X** của bàn. Spindle lệch góc làm lưỡi cắt chéo, vết rộng ra dù lưỡi và flange đều tốt. Việc chỉnh góc spindle thường thuộc phạm vi của hãng; FSE nên ghi lại số đo và báo lên.

| Triệu chứng | Nghi đầu tiên | Kiểm gì |
|---|---|---|
| Mẻ nhiều hơn ở một bên | Lưỡi lắc, vòi nước lệch | Phép thử 180°, hướng vòi nước, mặt flange |
| Vết cắt rộng hơn lưỡi | Đảo mặt, spindle không vuông với X | Đảo mặt flange, tốc độ và feed, góc spindle |
| Mẻ mặt trên, rung | Mất cân bằng, exposure dài | Cân bằng cụm, giảm exposure, đổi tốc độ |
| Lưỡi gãy, nứt sớm | Lưỡi lắc, flange hỏng, exposure dài | Mép flange, đai ốc, độ nhô, ray X/Y |
| Rãnh không thẳng | Exposure quá dài so với độ dày phôi, flange hỏng | Giảm exposure, kiểm mặt flange |
| Kim đồng hồ không về số cũ sau mỗi vòng | Đồng hồ gá yếu, chi tiết lỏng | Gá lại, siết lại, đo lặp lại |

## 6. Máy mài mặt sau cũng vậy

Máy [Back Grinding](/back-end/back-grinding/) có cùng câu chuyện: bánh mài gắn trên một mặt bích của spindle tốc độ cao. Bánh mài đảo mặt thì phần răng mài chạm wafer không đều, vết mài và độ dày không đều theo vòng. Cách đo, cách vệ sinh mặt tiếp xúc, chú ý về khí ổ đỡ và nhiệt ở các mục trên áp dụng y như với flange máy dicing.

## 7. Checklist mang theo

- ☐ Có đồng hồ độ phân giải phù hợp (1–2 µm một vạch), đế từ và cần nối cứng
- ☐ Khí ổ đỡ spindle đã cấp đúng áp trước khi chạm vào trục
- ☐ Mặt côn, mặt flange, mặt kẹp lưỡi đã sạch, không lõm, không bavia
- ☐ Cánh tay đồng hồ chân gập song song với mặt đo, lệch không quá 15°
- ☐ Quay tay ít nhất hai vòng, kim về số cũ, đánh dấu điểm cao
- ☐ Ghi rõ điều kiện: nguội hay sau warm-up, bán kính đặt đầu đo
- ☐ So với giới hạn trong manual, không so với "cảm giác"
- ☐ Đã làm phép thử xoay lưỡi 180° trước khi kết luận lỗi lưỡi
- ☐ Đai ốc siết đúng chiều, đúng lực; flange đúng spindle đã đánh dấu
- ☐ Sau khi lắp lại: đo lại chiều cao lưỡi và cắt thử, xem vết dưới kính

!!! note "Đọc thêm"
    - [Dicing: cưa wafer bằng lưỡi kim cương](/back-end/dicing/)
    - [Back Grinding](/back-end/back-grinding/)
    - [Kiến thức vision để chỉnh recipe](/ghi-chep/vision-chinh-recipe/)

## Tài liệu tham khảo

- GD&T Basics, [Runout](https://www.gdandtbasics.com/runout/) và [Concentricity](https://www.gdandtbasics.com/concentricity/)
- Modern Machine Shop, [How to Correct for Cosine Error](https://mmsonline.com/articles/correcting-for-cosine-error)
- CNC Cookbook, [Cosine Error and Dial Indicator Measurements](https://www.cnccookbook.com/cosine-error-indicator-measurements)
- American Machinist, [Sensors Spawn Spindle Standard](https://www.americanmachinist.com/machining-cutting/sensors-spawn-spindle-standard) (cảm biến điện dung, sai số đồng bộ và không đồng bộ, độ dài thêm do nhiệt)
- Eric Marsh, *Precision Spindle Metrology* ([trích chương mở đầu](https://www.lionprecision.com/wp-content/uploads/2019/08/psm-sample.pdf))
- euspen, [Typical ranges of spindle radial error motion](https://www.euspen.eu/knowledge-base/LAM19135.pdf)
- ISO 230-7, *Geometric accuracy of axes of rotation*; ASME B89.3.4, *Axes of Rotation: Methods for Specifying and Testing* (chỉ tham khảo tên và phạm vi)
- Saedon, Soo, Aspinwall, [Measurement of Spindle Thermal Growth on a Machine Intended for Micro/Meso Scale Milling](https://www.scientific.net/KEM.447-448.55), Key Engineering Materials 447–448
- UCSB Nanofab, [Dicing saw troubleshooting](https://wiki.nanofab.ucsb.edu/w/images/6/6b/ADT-Troubleshooting.pdf)
- Sáng chế [US5259149](https://patents.google.com/patent/US5259149A/en) (lưỡi có hub lắc làm rộng vết cắt)
- Sáng chế [US5718615](https://patents.google.com/patent/US5718615A/en) (tỉ lệ phần nhô của lưỡi so với độ dày)
- Sáng chế [US9701043](https://patents.google.com/patent/US9701043B2/en) (mặt flange quyết định độ vuông góc của lưỡi)
- Hướng dẫn lắp đặt spindle ổ đỡ khí của các hãng spindle chính xác (yêu cầu khí sạch, khô, đủ áp)
