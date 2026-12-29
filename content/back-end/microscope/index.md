---
title: "Microscope – kiểm tra ngoại quan bằng kính hiển vi: chọn đúng phóng đại, đúng ánh sáng"
date: 2026-12-20
tags: [back-end, microscope, kiểm tra ngoại quan, stereo, JESD22-B101, ESD]
summary: Trạm kính hiển vi trong line back-end - các loại kính (stereo, kính kim tương, kính số), cấu tạo, độ phóng đại và đánh đổi với độ sâu trường và khoảng làm việc, các kiểu chiếu sáng và lỗi mỗi kiểu làm lộ ra, thông số kiểm tra như một recipe, các lỗi ngoại quan hay gặp và công đoạn gây ra, giới hạn của soi kính, bảo dưỡng, hiệu chuẩn thước đo và sự cố hay gặp.
draft: false
---
Giữa những máy tự động đắt tiền, **trạm kính hiển vi** trông đơn giản nhất line: một cái kính, một bàn, một người. Nhưng đây thường là nơi quyết định cuối cùng một lỗi là thật hay giả. AOI báo nghi vấn, người soi kính xác nhận. Khách phàn nàn, kỹ sư soi kính để tìm nguyên nhân. Mẫu đầu lô sau khi đổi dao cắt cũng được soi kính trước khi cho chạy tiếp.

![Vị trí trạm kính hiển vi trong line](h0-vi-tri-line.svg)

Trên bản đồ quy trình, kính hiển vi nằm ở module kiểm tra cuối, ngay sau cắt tách. Thực tế, kính hiển vi có mặt ở khắp line: sau in kem, sau úp chip, sau gắn bi, và ở phòng phân tích lỗi. FSE gặp kính hiển vi khi lắp đặt trạm kiểm tra, khi xác nhận lỗi máy báo, và khi hướng dẫn khách đọc lỗi.

## 1. Trạm kính hiển vi làm gì trong một chu kỳ?

![Một lần soi kính](h1-chu-ky.svg)

1. **Nhận mẫu** theo kế hoạch lấy mẫu (số unit, vị trí trên strip, tần suất).
2. **Chuẩn bị:** chọn độ phóng đại, kiểu chiếu sáng theo hướng dẫn công việc.
3. **Soi** từng mặt theo trình tự cố định, để không sót mặt nào.
4. **Đo** khi tiêu chí có kích thước (độ dài vết mẻ, độ lệch mark), bằng thước đã hiệu chuẩn.
5. **Phán định** theo tiêu chí và mẫu giới hạn (ảnh hoặc unit mẫu ở mức "vừa đạt").
6. **Ghi nhận** kết quả, chụp ảnh lỗi, gắn với mã lot để truy vết.

## 2. Cấu tạo

![Cấu tạo kính hiển vi soi nổi](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Thị kính | Phóng đại lần cuối, cho mắt nhìn | Chỉnh diopter cho từng mắt, khoảng cách hai mắt |
| Thân zoom | Đổi độ phóng đại liên tục | Khi đổi zoom mà ảnh mất nét là kính lệch chuẩn hoặc chưa chỉnh diopter |
| Vật kính (và vật kính phụ) | Quyết định độ phân giải và khoảng làm việc | Vật kính phụ đổi độ phóng đại tổng và khoảng làm việc |
| Núm lấy nét, giá đỡ | Đưa kính lên xuống | Giá lỏng làm ảnh trôi khi chạm bàn |
| Nguồn sáng | Đèn vòng, đèn xiên, đồng trục, trường tối | Độ sáng ổn định, không nhấp nháy |
| Camera | Chụp ảnh, đo trên màn hình | Hệ số đo phải hiệu chuẩn cho từng mức zoom |
| Bàn mẫu | Giữ mẫu, nối đất chống tĩnh điện | Thảm ESD, vòng tay nối đất |

**Các loại kính hay gặp:**

- **Kính soi nổi (stereo):** hai đường quang cho ảnh nổi, khoảng làm việc rộng, phóng đại thấp đến trung bình. Dùng cho đa số kiểm tra ngoại quan.
- **Kính kim tương (metallurgical):** phóng đại cao, chiếu sáng đồng trục qua vật kính, nhìn vuông góc mặt mẫu. Dùng để soi mặt die, vết nứt nhỏ.
- **Kính số:** camera thay thị kính, xem trên màn hình, đo và lưu ảnh dễ. Ảnh thường không nổi như kính stereo.

## 3. Nguyên lý

### 3.1 Độ phóng đại tổng

Với kính stereo, độ phóng đại tổng là tích của vật kính, hệ zoom và thị kính. Đổi thị kính hay gắn vật kính phụ là đổi độ phóng đại tổng, nên hướng dẫn công việc phải ghi rõ cấu hình kính, không chỉ ghi "soi ở 20×".

### 3.2 Đánh đổi: phân giải, độ sâu trường, khoảng làm việc

![Đánh đổi khi tăng độ phóng đại](h3-danh-doi.svg)

Khẩu độ số (NA) càng lớn thì độ phân giải càng cao, nhưng độ sâu trường càng mỏng và vật kính phải càng sát mẫu. Thực tế ở trạm kiểm tra:

- Soi tổng thể, tìm lỗi lớn: phóng đại thấp, vùng nhìn rộng, nét được cả mặt package.
- Xác nhận lỗi nhỏ (vết nứt, mẻ cạnh nhỏ): phóng đại cao, phải lấy nét lại liên tục vì vùng nét rất mỏng.
- Cần dùng nhíp, kim dưới kính: chọn khoảng làm việc rộng, chấp nhận phân giải thấp hơn.

### 3.3 Chiếu sáng quyết định thấy gì

![Bốn kiểu chiếu sáng](h4-chieu-sang.svg)

| Kiểu chiếu sáng | Làm lộ ra | Hay dùng cho |
|---|---|---|
| Đèn vòng | Sáng đều, ít bóng | Soi tổng thể, đọc mark |
| Đèn xiên (một phía) | Bóng đổ làm nổi bề mặt lồi lõm | Vết xước, mẻ cạnh, ba via sau cắt |
| Đồng trục (qua vật kính) | Mặt phẳng bóng phản xạ thẳng về mắt; chỗ gồ ghề hiện tối | Mặt die, vết nứt trên die, mặt pad |
| Trường tối | Mặt phẳng tối, hạt và cạnh sáng lên | Bụi, hạt, cặn nhỏ |

Cùng một vết nứt có thể không thấy dưới đèn vòng nhưng hiện rõ khi chuyển sang đèn xiên hoặc đồng trục. Đây là nguyên nhân hay gặp khi hai người soi cùng một unit cho hai kết luận khác nhau. Camera của máy AOI cũng chọn đèn theo cùng nguyên lý, xem [Kiến thức vision để chỉnh recipe](/ghi-chep/vision-chinh-recipe/).

## 4. Thông số kiểm tra (recipe của trạm kính)

Kính hiển vi không có chương trình như máy tự động, nhưng một hướng dẫn công việc tốt đóng vai trò recipe: ai soi cũng ra cùng kết quả.

### 4.1 Độ phóng đại và trình tự

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Dải phóng đại cho kiểm tra ngoại quan | Ví dụ một tiêu chuẩn kiểm tra ngoại quan của ngành vũ trụ châu Âu yêu cầu kính stereo có dải tối thiểu 8×–40× | Theo tiêu chuẩn và yêu cầu khách áp dụng |
| Trình tự soi | Mặt trên → bốn cạnh → mặt dưới (bi hàn) | Cố định trình tự để không sót mặt |
| Thứ tự tiêu chí | Tiêu chuẩn soi trong die MIL-STD-883 (TM 2010) ghi rõ thứ tự trình bày tiêu chí không phải thứ tự soi bắt buộc; nhà máy tự quy định | Ghi cố định trong hướng dẫn; giữ mẫu bằng đồ gá, thao tác nhẹ để việc soi không tạo thêm lỗi |
| Góc nhìn | Cũng theo TM 2010: soi phóng đại cao phải vuông góc mặt die; phóng đại thấp được nghiêng mẫu | Nghiêng giúp thấy cạnh và bi hàn |
| Ngoại quan package so với soi trong die | Soi ngoại quan package thường ở phóng đại thấp (một tài liệu đào tạo FA ghi 1×–30×); soi trong die theo TM 2010 dùng 30×–60× cho phóng đại thấp và 75×–200× cho phóng đại cao tùy cấp | Đừng chép dải phóng đại của tiêu chuẩn soi die sang hướng dẫn soi package thành phẩm |

### 4.2 Chiếu sáng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu đèn cho từng loại lỗi | Theo bảng mục 3.3 | Ghi vào hướng dẫn: lỗi nào soi bằng đèn nào |
| Độ sáng | Mức cố định ghi trong hướng dẫn | Đèn quá sáng làm mất vết xước mảnh |
| Góc đèn xiên | Thấp để nổi bề mặt | Đổi góc nếu lỗi có hướng |

### 4.3 Đo kích thước

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Hiệu chuẩn thước | Dùng thước chuẩn trên lam kính (stage micrometer) cho từng mức zoom | Đổi zoom hay đổi camera mà không đổi hệ số là đo sai |
| Mặt phẳng đo | Lấy nét đúng mặt cần đo | Độ sâu trường mỏng: lệch nét là lệch số |
| Cách đo vết mẻ | Theo định nghĩa trong tiêu chí (từ mép nào tới đâu) | Thống nhất định nghĩa giữa ca, giữa khách và nhà máy |

### 4.4 Lấy mẫu và tiêu chí

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tiêu chuẩn ngoại quan cho package thành phẩm | JEDEC JESD22-B101 (External Visual, bản hiện hành B101D) hoặc tiêu chuẩn khách chỉ định | Mẫu lấy phải đại diện cho hàng giao |
| Kế hoạch lấy mẫu | Theo quy định nhà máy, khách | Tăng mẫu khi đổi dao, đổi lô vật liệu |
| Mẫu giới hạn | Ảnh hoặc unit ở mức "vừa đạt" và "vừa không đạt" | Hiệu quả hơn mô tả bằng chữ |

!!! note "Quản lý hướng dẫn soi (gợi ý)"
    - Mỗi sản phẩm một hướng dẫn: cấu hình kính, độ phóng đại, kiểu đèn, trình tự, tiêu chí, ảnh mẫu giới hạn.
    - Đánh giá định kỳ người soi bằng bộ mẫu có lỗi biết trước.
    - Khi tiêu chí đổi, cập nhật ảnh mẫu giới hạn cùng lúc.

## 5. Lỗi ngoại quan hay gặp và công đoạn gây ra

![Các lỗi ngoại quan hay gặp](h5-loi-hay-thay.svg)

| Lỗi | Soi bằng | Thường bắt nguồn từ |
|---|---|---|
| Mẻ cạnh sau cắt | Đèn xiên, phóng đại trung bình | Dao mòn, tốc độ cắt, kẹp tape kém, xem bài [Dicing](/back-end/dicing/) |
| Ba via, sợi tape | Đèn xiên | Dao, tape, chiều sâu cắt |
| Nứt thân, nứt die | Đèn đồng trục hoặc xiên, phóng đại cao | Ứng suất khi cắt, kẹp, nhặt; va đập |
| Xước, lõm bề mặt | Đèn xiên | Nhặt đặt, khay, băng tải |
| Mark mờ, lệch, sai nội dung | Đèn vòng | Công suất laser, lấy nét, chương trình, xem bài [Laser Mark](/back-end/laser-mark/) |
| Dị vật, cặn | Trường tối, đèn vòng | Nước cắt, rửa, môi trường |
| Bi hàn méo, thiếu, dính | Nghiêng mẫu, đèn vòng | Gắn bi, reflow bi, xem bài [Ball Mounter](/back-end/ball-mounter/) |
| Bọt, rỗ trên nhựa đúc | Đèn xiên | Đúc khuôn, xem bài [Molding](/back-end/molding/) |

## 6. Khi nào soi kính không đủ

Kính hiển vi chỉ thấy bề mặt. Tách lớp bên trong nhựa, void trong bump, nứt bên trong die đều không thấy được. Vì vậy sau preconditioning trong [phép thử độ tin cậy](/chat-luong/fa-do-tin-cay/), mẫu được kiểm cả ngoại quan lẫn CSAM: soi ngoại quan một mình bỏ sót tách lớp bên trong.

- Nghi tách lớp, void trong underfill hay nhựa: dùng [CSAM](/back-end/csam/).
- Nghi mối hàn bump, bi hàn bên dưới: dùng [X-ray](/back-end/x-ray/).
- Cần đo 3D bi hàn cho từng unit: máy [TTT Inspection](/back-end/ttt-inspection/).

## 7. Bảo dưỡng và hiệu chuẩn

| Việc | Chu kỳ gợi ý (tham khảo) | Cách làm, lưu ý |
|---|---|---|
| Lau thị kính, vật kính | Khi thấy bụi; kiểm tra hằng ngày | Thổi bụi bằng bóng thổi hoặc chổi mềm trước, rồi lau bằng giấy lau kính với dung dịch lau kính, xoay tròn từ tâm ra ngoài; không dùng khí nén, không dùng giấy thường |
| Che bụi khi không dùng | Mỗi ca | Bụi bám thị kính là nguồn "đốm lạ" hay bị nhầm là lỗi |
| Kiểm tra đèn | Hằng tuần | Độ sáng đều, không nhấp nháy; thay đèn đúng loại |
| Hiệu chuẩn thước đo, hệ số camera | Định kỳ theo quy định đo lường của nhà máy, sau khi đổi camera hay vật kính | Dùng thước chuẩn có chứng nhận hiệu chuẩn |
| Kiểm tra nét khi đổi zoom | Hằng tháng | Lấy nét ở zoom cao, giảm zoom ảnh vẫn nét là kính còn chuẩn |
| Kiểm tra ESD trạm | Theo chương trình ESD nhà máy | Thảm, vòng tay, dây đất |
| Kiểm tra giá đỡ, núm lấy nét | Hằng tháng | Giá trôi xuống là cần chỉnh lực hãm |

## 8. Sự cố hay gặp

| Triệu chứng | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Nhìn mỏi mắt, nhức đầu, không thấy ảnh nổi | Chưa chỉnh khoảng cách hai mắt, diopter | Chỉnh khoảng cách hai mắt, lấy nét ở zoom cao rồi chỉnh diopter từng mắt ở zoom thấp |
| Đổi zoom thì ảnh mất nét | Diopter chưa đúng; kính lệch chuẩn | Chỉnh lại diopter; nếu vẫn lệch, gửi bảo trì |
| Đốm cố định trong ảnh dù đổi mẫu | Bụi trên thị kính hoặc cảm biến camera | Xoay thị kính: đốm xoay theo là bụi thị kính |
| Đo sai sau khi đổi zoom | Phần mềm chưa chọn đúng hệ số của mức zoom đó | Chọn đúng hệ số; hiệu chuẩn lại nếu cần |
| Không thấy vết nứt mà máy báo | Kiểu đèn không hợp; phóng đại thấp | Đổi sang đèn xiên hoặc đồng trục, tăng phóng đại |
| Hai người soi cho hai kết luận | Khác đèn, khác phóng đại, khác cách hiểu tiêu chí | Ghi rõ cấu hình trong hướng dẫn; dùng mẫu giới hạn |
| Ảnh trôi, rung | Bàn rung; giá đỡ lỏng | Đặt trạm xa nguồn rung; chỉnh lực hãm |

## Tài liệu tham khảo

- Leica Microsystems, [Key Factors to Consider When Selecting a Stereo Microscope](https://www.leica-microsystems.com/science-lab/applied/key-factors-to-consider-when-selecting-a-stereo-microscope/)
- AZoM, [Choosing the Right Stereo Microscope for Your Application](https://www.azom.com/article.aspx?ArticleID=24922)
- Microscope World, [How Numerical Aperture, Depth of Field, and Working Distance Interact in Advanced Stereo Microscopy](https://www.microscopeworld.com/blog/how-numerical-aperture-depth-of-field-and-working-distance-interact-in-advanced-stereo-microscopy/)
- Wikipedia, [Stereo microscope](https://en.wikipedia.org/wiki/Stereomicroscope)
- GlobalSpec, [JEDEC JESD22-B101D External Visual](https://standards.globalspec.com/std/14507208/jesd22-b101d)
- MIL-STD-883, [Test Method 2010 Internal Visual (Monolithic)](https://q-tech.com/wp-content/uploads/STD-883-2010.pdf)
- Semitracks, [External Visual](https://www.semitracks.com/reference-material/failure-and-yield-analysis/failure-analysis-package-level/external-visual.php)
- Olympus/FSU Microscopy Primer, [Cleaning Microscope Optics](https://micro.magnet.fsu.edu/primer/anatomy/cleaning.html)
- ESCC (ESA), [External Visual Inspection of Discrete Semiconductor Devices – Basic Specification 2055000](https://escies.org/download/specdraftapppub?id=2754)
- ESCC (ESA), [Internal visual inspection specification (high and low magnification)](https://escies.org/download/specdraftapppub?id=2905)
- Averroes, [IC Package Inspection: Defects, Methods and the Standards Behind Them](https://averroes.ai/blog/ic-package-inspection)
