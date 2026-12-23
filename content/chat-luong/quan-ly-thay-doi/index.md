---
title: "Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai"
date: 2026-12-24
tags: [change control, PCN, 4M, IATF 16949, ISO 9001, recipe, FSE]
summary: Thay một linh kiện cùng mã là sửa chữa; thay bằng linh kiện "tương đương" khác mã là một thay đổi. Bài này giải thích ranh giới đó, ba tầng mà một thay đổi trên máy có thể phải đi qua (nhà máy, khách hàng của nhà máy, hãng thiết bị), bảy bước của một thay đổi có kiểm soát, PCN là gì và vì sao nó làm một việc nhỏ trên máy kéo dài hàng tháng, và một checklist cho FSE.
draft: false
---
Trong một chuyến sửa máy, FSE có thể làm hàng chục việc: thay cảm biến, chỉnh lại ray, cập nhật phần mềm, sửa một thông số cho máy chạy ổn hơn. Phần lớn là sửa chữa bình thường. Một số việc trông giống sửa chữa nhưng thật ra là **thay đổi**: sau khi làm xong, máy không còn giống hệt cái máy mà nhà máy đã đánh giá và khách hàng của họ đã chấp nhận.

Ranh giới này quan trọng vì một lý do đơn giản. Một bài viết của Lean Enterprise Institute nhận xét rằng các lỗi lọt tới khách hàng thường truy ngược được về **một thay đổi không được kiểm soát, không ai biết**. Khi điều tra một vụ lỗi, câu hỏi "gần đây có gì thay đổi?" là câu có giá trị nhất (xem [Quy trình xử lý sự cố](/ghi-chep/quy-trinh-xu-ly-su-co/)). Nếu chính FSE là người đã đổi mà không ghi lại, câu hỏi đó sẽ không có câu trả lời.

Bài này tóm ý từ các tiêu chuẩn và hướng dẫn công khai, không chép nội dung tiêu chuẩn. Quy định cụ thể của từng nhà máy và hợp đồng dịch vụ mới là căn cứ cuối cùng.

## 1. Ba tầng mà một thay đổi có thể phải đi qua

![Ba tầng: nhà máy, khách hàng của nhà máy, hãng thiết bị](c0-ba-tang.svg)

| Tầng | Ai quản | Công cụ thường gặp | FSE gặp ở đâu |
|---|---|---|---|
| **Nhà máy đang dùng máy** | Kỹ sư thiết bị, kỹ sư quy trình, quality của nhà máy | Change request, 4M change, PFMEA, Control Plan | Mọi việc làm trên máy ngoài sửa chữa thường |
| **Khách hàng của nhà máy** | Người mua chip, nhất là khách ô tô | PCN (thông báo thay đổi sản phẩm/quy trình), qualify lại | Khi thay đổi trên máy có thể ảnh hưởng tới sản phẩm |
| **Hãng thiết bị** | Kỹ thuật của hãng | Bản phát hành phần mềm, retrofit, FCO, danh mục phụ tùng | Khi việc cần làm vượt quá thiết kế gốc của máy |

FSE đứng giữa cả ba. Với nhà máy, FSE là người chạm tay vào máy. Với hãng, FSE là người mang bản cập nhật và kit nâng cấp tới. Còn khách hàng của nhà máy thì FSE thường không gặp, nhưng quyết định của họ có thể làm một việc nhỏ trên máy phải chờ nhiều tuần.

### Tầng nhà máy: ISO 9001 và IATF 16949

- **ISO 9001** có hai chỗ nói về thay đổi: điều 6.3 về **hoạch định thay đổi** trong hệ thống quản lý chất lượng, và điều 8.5.6 về **kiểm soát thay đổi trong sản xuất**: xem xét và kiểm soát thay đổi ở mức cần thiết để sản phẩm tiếp tục đạt yêu cầu. Tài liệu hướng dẫn của ISO về quản lý thay đổi gợi ý ưu tiên theo rủi ro, nghĩ trước về hậu quả ngoài ý muốn, và theo dõi hiệu quả sau khi đổi.
- **IATF 16949** (cho chuỗi cung ứng ô tô) thêm điều 8.5.6.1: phải có **quy trình bằng văn bản** để kiểm soát thay đổi ảnh hưởng tới việc tạo ra sản phẩm, kể cả thay đổi đến từ nhà cung cấp; đánh giá ảnh hưởng; xác định việc kiểm tra xác nhận; **xác nhận trước khi áp dụng**; chạy thử sản xuất khi khách yêu cầu. Ghi chú kèm theo nói thay đổi ảnh hưởng tới yêu cầu của khách thì cần báo và được khách đồng ý.

### Tầng hãng thiết bị: field change

Với hãng, một thay đổi áp dụng cho máy đã giao tới khách gọi là **field change**, đi kèm một lệnh thay đổi (FCO, field change order), kit phụ tùng và hướng dẫn lắp. Một sách về quản lý cấu hình nhận xét rằng không phải thay đổi thiết kế nào cũng nên retrofit cho máy đã giao: hãng phải cân nhắc chi phí và lợi ích. Với FSE, điều đó có nghĩa là bản vá hay kit nâng cấp đi theo kênh chính thức của hãng; FSE không tự chế một "bản sửa" cho máy của khách.

Cũng cần nhớ: hãng thiết bị là nhà cung cấp của nhà máy. Nghĩa là một thay đổi do FSE đề xuất, ví dụ thay một module bằng phiên bản mới, cũng rơi vào phạm vi "thay đổi từ nhà cung cấp" mà nhà máy phải kiểm soát.

## 2. 4M: thay đổi nằm ở đâu

Cách phân loại phổ biến trên line là **4M**: Man (người), Machine (máy), Material (vật liệu), Method (phương pháp), thường mở rộng thêm Measurement (đo lường) và Mother Nature (môi trường) thành 6M. Trong hệ thống sản xuất Toyota, những điểm thay đổi này gọi là **henkaten** (change point). Ý tưởng: sau một thay đổi, an toàn, chất lượng, tốc độ hay chi phí đều có thể xấu đi, nên chỗ vừa thay đổi cần được **đánh dấu cho mọi người thấy** và theo dõi kỹ hơn. Một cách làm phổ biến là bảng henkaten: mỗi máy một ô, gắn nam châm màu khi có thay đổi theo từng M.

Ví dụ những thay đổi FSE có thể gây ra, theo từng M:

| M | Ví dụ từ phía máy | Vì sao cần để ý |
|---|---|---|
| Man | FSE mới lần đầu làm PM máy này; kỹ thuật viên của khách vừa được đào tạo xong | Người mới làm đúng quy trình vẫn dễ sót bước |
| Machine | Thay module bằng phiên bản mới; cập nhật phần mềm; lắp kit nâng cấp; di chuyển máy | Máy sau khi đổi khác máy đã được đánh giá |
| Material | Đổi vật tư tiêu hao sang loại khác (nozzle, lưỡi cắt, tape, keo) | Vật tư chạm trực tiếp vào sản phẩm |
| Method | Sửa recipe, đổi thứ tự bước trong WI, bỏ một bước kiểm | Thường không ai nhìn thấy từ bên ngoài |
| Measurement | Thay camera, đổi thuật toán đo, hiệu chuẩn lại | Con số đo đổi có thể do máy đo, không do sản phẩm |
| Môi trường | Đổi nguồn khí, nước; tăng nhiệt phòng sau khi chuyển máy | Ảnh hưởng chậm, khó nhận ra |

## 3. Sửa chữa hay thay đổi?

![Ba câu hỏi để phân biệt thay thế tương đương với thay đổi](c1-sua-hay-doi.svg)

Khái niệm hữu ích nhất ở đây là **thay thế tương đương** (replacement in kind). Quy định quản lý an toàn quy trình của OSHA (Mỹ, 29 CFR 1910.119) định nghĩa đó là thay thế **đáp ứng đúng đặc tả thiết kế**, và loại nó khỏi phạm vi quản lý thay đổi. Quy định này viết cho nhà máy hóa chất nguy hiểm, nhưng định nghĩa đó dùng tốt cho line back-end: thay một linh kiện hỏng bằng linh kiện **cùng mã, cùng phiên bản** là sửa chữa; thay bằng thứ "cũng được, chạy tương tự" là thay đổi.

Hỏi ba câu:

1. **Linh kiện, vật tư, phần mềm mới có cùng mã, cùng phiên bản với cái cũ không?** Không thì là thay đổi, dù FSE tin là tương đương.
2. **Thông số, recipe, cơ cấu có giữ nguyên như trước không?** Đổi một giá trị offset sản xuất cũng là thay đổi.
3. **Thủ tục có đúng theo PM, WI đã duyệt và có bước kiểm sau không?** Làm theo cách mới, dù kết quả giống, cũng là thay đổi về phương pháp.

Ba câu đều "có" thì là sửa chữa thường: làm, kiểm, ghi vào service report. Một câu "không" thì mở change request. Không chắc thì coi là thay đổi và hỏi trước.

Một số trường hợp hay nhầm:

| Tình huống | Sửa hay đổi | Ghi chú |
|---|---|---|
| Thay đai hỏng bằng đai cùng mã từ kho phụ tùng | Sửa | Ghi mã, lot của đai mới |
| Thay đai hỏng bằng đai hãng khác "cùng kích thước" vì hết hàng | Đổi | Độ giãn, độ bền có thể khác; cần khách đồng ý, nên hỏi hãng |
| Hiệu chuẩn lại camera sau khi thay, theo đúng quy trình của hãng | Sửa | Giá trị hiệu chuẩn mới là kết quả của quy trình, không phải tự chọn |
| Tăng nhiệt một vùng vài độ cho mối hàn đẹp hơn | Đổi | Recipe thuộc về nhà máy; FSE chỉ đề xuất |
| Phụ tùng cũ ngừng sản xuất, hãng cấp phiên bản mới | Đổi | Dù hãng nói tương thích, nhà máy vẫn cần biết và quyết định |
| Tạm tắt một cảm biến để máy chạy được trong lúc chờ phụ tùng | Đổi (tạm thời) | Xem mục 6 |
| Đưa máy về giá trị chuẩn sau khi ai đó đã sửa lệch | Sửa | Nhưng phải báo: có người đã đổi mà không ai biết |

## 4. Bảy bước của một thay đổi có kiểm soát

![Đề xuất, đánh giá, duyệt, thực hiện, xác nhận, tài liệu, theo dõi](c2-vong-thay-doi.svg)

Mỗi nhà máy có biểu mẫu riêng, nhưng nội dung gần giống nhau. Quy định của OSHA nói trên liệt kê những điều phải xem xét trước khi đổi: cơ sở kỹ thuật, ảnh hưởng tới an toàn và sức khỏe, sửa đổi quy trình vận hành, thời gian cần, và yêu cầu phê duyệt. Người vận hành, bảo trì và **nhân viên nhà thầu** liên quan phải được thông báo và đào tạo trước khi chạy lại. FSE của hãng thường thuộc nhóm nhà thầu này.

1. **Đề xuất.** Đổi cái gì, từ đâu sang đâu, vì sao. Ghi giá trị cũ và mới, mã cũ và mới, phiên bản phần mềm cũ và mới.
2. **Đánh giá.** Ảnh hưởng tới đặc tính sản phẩm nào? Có nằm trong PFMEA, Control Plan không? Có ảnh hưởng an toàn, interlock không? Có cần báo khách hàng của nhà máy không (mục 5)?
3. **Duyệt.** Đúng người duyệt theo quy định của nhà máy. Một số nhà sản xuất linh kiện công bố cách phân loại thay đổi của họ. Ví dụ, một hãng chia ba cấp: cấp cao nhất cần khách hàng chấp nhận qua PCN, cấp giữa trao đổi rồi mới quyết định có PCN hay không, cấp thấp nhất xử lý trong nội bộ.
4. **Thực hiện.** Sao lưu recipe, thông số, phần mềm trước khi đổi. Làm trong thời gian đã thống nhất. Chụp ảnh trước và sau.
5. **Xác nhận.** Chạy thử, đo, so với tiêu chí đã thống nhất trước. Đây có thể là kiểm sản phẩm đầu tiên, so dữ liệu trước và sau, hay một bài [đo năng lực máy](/chat-luong/cpk-buyoff-may/). Không đạt thì **trả về bản cũ** đã sao lưu, không thử tiếp trên máy sản xuất.
6. **Tài liệu.** Cập nhật WI, checklist PM, danh mục phụ tùng, Control Plan nếu cần. Đào tạo người liên quan.
7. **Theo dõi.** Đánh dấu máy là "vừa thay đổi" và kiểm dày hơn trong một khoảng thời gian, như ý tưởng henkaten.

!!! tip "Ví dụ minh họa: camera hết hàng"
    Camera nhận dạng trên một máy hỏng. Model cũ đã ngừng sản xuất, hãng cấp model mới cùng độ phân giải, khác cảm biến và khác giá đỡ.

    - Bước 1: FSE ghi rõ model cũ, model mới, phiên bản phần mềm cần để chạy model mới.
    - Bước 2: camera dùng để căn vị trí, ảnh hưởng trực tiếp tới độ chính xác đặt. Phần mềm cũng phải cập nhật, nên đây là thay đổi cả Machine lẫn Measurement.
    - Bước 3: kỹ sư thiết bị và quality của nhà máy duyệt; họ quyết định có cần báo khách hàng của mình không.
    - Bước 4–5: lắp, cập nhật phần mềm, hiệu chuẩn, rồi chạy lại bài đo độ chính xác với cùng tiêu chí lúc nghiệm thu.
    - Bước 6–7: cập nhật danh mục phụ tùng và WI hiệu chuẩn; máy được theo dõi kỹ hơn trong các lot đầu.

    Nếu nhà máy cần chạy hàng gấp trước khi duyệt xong, đó là quyết định của nhà máy, có ghi lại và có giới hạn, không phải của FSE.

## 5. PCN: vì sao khách hàng của khách cũng quan tâm

Nhà máy back-end bán chip cho người khác. Khi quy trình làm ra chip thay đổi, người mua có quyền được biết trước và đánh giá lại. Văn bản dùng cho việc này là **PCN** (product/process change notification).

- **JEDEC JESD46** quy định cách nhà cung cấp linh kiện bán dẫn thông báo thay đổi sản phẩm/quy trình cho khách hàng: phân loại, thông báo, phản hồi của khách, nội dung thông báo, lưu hồ sơ. Theo trang của JEDEC, bản JESD46D (12/2011) đã được thay bằng **J-STD-046** (7/2016).
- **ZVEI** (hiệp hội ngành điện, điện tử Đức) công bố miễn phí hướng dẫn PCN cho linh kiện dùng trong ô tô, kèm một ma trận liệt kê từng loại thay đổi cần PCN, chỉ cần thông báo, hay không cần gì.

### Thay đổi thiết bị có cần PCN không?

Hướng dẫn ZVEI (bản 5.1, 2024) có một ma trận riêng cho từng nhóm linh kiện. Bảng dành cho linh kiện bán dẫn không có dòng riêng về thiết bị (chỉ có dòng chuyển sản xuất sang fab khác: cần PCN); các dòng về thiết bị dưới đây lấy từ bảng của **linh kiện thụ động**. Hướng dẫn cũng ghi rõ ma trận chỉ là ví dụ, không liệt kê hết; nguyên tắc chung là cần PCN khi đánh giá thấy có ảnh hưởng tiềm năng. Các dòng này vẫn cho thấy cách nghĩ:

| Thay đổi thiết bị (bảng linh kiện thụ động) | Cần PCN? |
|---|---|
| Đưa vào thiết bị dùng **công nghệ khác** | Có, bất kể ảnh hưởng |
| Thay thế hoặc thêm thiết bị **cùng công nghệ cơ bản** | Chỉ khi có ảnh hưởng tiềm năng, đánh giá dựa trên FMEA |
| Đổi thiết bị final test sang công nghệ khác | Có |
| Chuyển sản xuất sang địa điểm khác | Có |

Theo cách nghĩ đó, thêm một máy cùng loại vào line thường không cần PCN, **nếu** đánh giá rủi ro cho thấy không ảnh hưởng. Nhưng đánh giá đó phải có, và chất lượng của nó phụ thuộc vào thông tin FSE cung cấp: máy mới khác máy cũ ở đâu.

### Một PCN đi mất bao lâu

![Các mốc thời gian của PCN theo nguồn công khai](c3-pcn-thoi-gian.svg)

Các mốc công bố:

- Tài liệu của ECIA (hiệp hội ngành linh kiện điện tử Mỹ) nêu khách hàng được báo **tối thiểu 90 ngày** trước ngày giao hàng đầu tiên theo thay đổi; giao sớm hơn cần khách đồng ý hoặc hợp đồng cho phép.
- Một nhà sản xuất linh kiện công bố họ gửi PCN 90 ngày trước khi áp dụng, và dẫn J-STD-046: khách không xác nhận đã nhận PCN trong **30 ngày** thì coi như chấp nhận thay đổi.
- Hướng dẫn ZVEI đặt mốc: khách xác nhận đã nhận trong **2 tuần**, quá 3 tuần chưa có phản hồi thì nhà cung cấp leo thang; tổng hai lần phản hồi không quá 6 tuần kể từ khi nhận PCN; đồng ý được thì khách duyệt trong 2 tuần; tổng thời gian dự kiến khoảng **10 tới 20 tuần** tùy mức đánh giá, mức cao nhất thì tùy ứng dụng.

Đây là chính sách của từng tổ chức, không phải một con số chung cho mọi nhà máy. Nhưng nó giải thích một chuyện FSE hay gặp: hãng có bản nâng cấp sẵn sàng, FSE có thể lắp trong một ngày, mà nhà máy hẹn **vài tháng** sau. Họ đang chờ khách hàng của họ đánh giá. Đừng hứa ngày lắp với ai trước khi nhà máy xác nhận.

Ngược lại, PCN chỉ bắt buộc với thay đổi có thể ảnh hưởng tới form, fit, function (hình dạng, lắp lẫn, chức năng), chất lượng hoặc độ tin cậy; đó là phạm vi mà một nhà sản xuất linh kiện mô tả khi dẫn chuẩn JEDEC. Có chính sách PCN công khai chỉ ghi gọn: được đổi mà không thông báo khi form, fit, function không bị ảnh hưởng. Phần "không ảnh hưởng" phải được chứng minh, không phải giả định.

## 6. Thay đổi tạm thời: chỗ dễ sai nhất

Trong lúc sửa, FSE đôi khi cần tắt một cảm biến, bỏ qua một bước kiểm, chạy máy ở chế độ bảo trì. Việc đó hợp lệ **trong lúc sửa**, khi máy không chạy hàng, theo đúng quy trình khóa nguồn và an toàn của nhà máy (xem [Quy trình xử lý sự cố](/ghi-chep/quy-trinh-xu-ly-su-co/)).

Vấn đề là khi máy **trả lại sản xuất** mà điều kiện tạm thời đó còn nguyên. IATF 16949 có hẳn một điều (8.5.6.1.1) cho chuyện này. Tóm ý:

- Nhà máy phải có danh sách các kiểm soát quy trình, kèm cách kiểm thay thế đã được duyệt.
- Dùng cách thay thế phải dựa trên đánh giá rủi ro và được duyệt nội bộ; khách yêu cầu thì phải được khách duyệt trước khi giao hàng.
- Cách thay thế được xem xét lại ít nhất hằng ngày, mục tiêu là sớm quay về cách chuẩn.
- Khi bật lại thiết bị chống sai lỗi (error-proofing), phải kiểm xác nhận trong một khoảng thời gian.
- Hàng làm trong lúc dùng cách thay thế phải truy được, ví dụ kiểm sản phẩm đầu và cuối mỗi ca.

Với FSE, quy tắc rút ra rất gọn:

- **Không bao giờ** trả máy cho sản xuất khi còn cảm biến, interlock hay bước kiểm đang bị bỏ qua, trừ khi nhà máy đã duyệt bằng văn bản theo quy trình của họ.
- Mọi thứ đã tắt thì ghi lại ngay lúc tắt, và đánh dấu trên máy. Trước khi trả máy, đi lại danh sách đó, bật lại từng cái, kiểm từng cái.
- Interlock an toàn thuộc thiết kế của hãng; đổi giới hạn hay vô hiệu hóa lâu dài là việc của hãng, không phải quyết định tại hiện trường.

## 7. Recipe và phần mềm: thay đổi không ai nhìn thấy

Thay một linh kiện thì để lại dấu vết: linh kiện cũ, phiếu xuất kho. Sửa một con số trong recipe thì không, trừ khi hệ thống ghi lại.

- Với máy kết nối host theo chuẩn **SEMI GEM**, máy phải báo cho host khi recipe được tạo, xóa hay sửa tại máy (sự kiện thay đổi process program, kèm tên recipe và trạng thái). Recipe tải xuống phải được kiểm tra; kiểm tra không đạt thì không được dùng.
- **SEMI E170** mô tả hệ thống quản lý recipe tập trung: bản gốc nằm ở máy chủ của nhà máy, recipe trên máy được bảo vệ khỏi truy cập không có quyền, và có thể kiểm tra trước khi chạy để bảo đảm recipe trên máy khớp với bản gốc.

Ở nhà máy dùng hệ thống như vậy, sửa recipe sản xuất tại máy sẽ bị phát hiện, hoặc bị ghi đè ở lần tải tiếp theo. Ở nhà máy chưa dùng, không có gì ngăn lại, nên kỷ luật càng quan trọng:

- Không sửa recipe sản xuất. Cần thử thì sao chép thành một recipe kỹ thuật có tên riêng, thử trên đó, rồi đề xuất thay đổi kèm dữ liệu.
- Trước khi cập nhật phần mềm: sao lưu toàn bộ, ghi phiên bản cũ, đọc ghi chú phát hành của hãng xem bản mới thay đổi gì có ảnh hưởng tới quy trình.
- Sau khi cập nhật: so thông số máy và recipe với bản sao lưu, chạy kiểm tra như sau PM.

## 8. Dành cho FSE: làm ngay, hỏi khách, hay qua hãng

![Ba nhóm việc: làm ngay, hỏi khách trước, qua hãng rồi khách duyệt](c4-ba-cot.svg)

Phân loại trong hình là ví dụ thường gặp. Hợp đồng dịch vụ và quy định của từng nhà máy có thể chặt hơn: có nơi yêu cầu báo trước cả khi thay phụ tùng cùng mã.

### Checklist trước khi chạm vào máy

1. Việc sắp làm là sửa chữa (cùng mã, cùng thông số, đúng WI) hay thay đổi? Không chắc thì hỏi.
2. Nếu là thay đổi: đã có change request được duyệt chưa? Ai duyệt?
3. Đã sao lưu recipe, thông số máy, phần mềm chưa? Đã ghi phiên bản hiện tại chưa?
4. Đã thống nhất tiêu chí xác nhận sau khi làm chưa (chạy bao nhiêu, đo gì, đạt là bao nhiêu)?
5. Cần tắt cảm biến hay interlock nào trong lúc làm? Đã ghi lại và đánh dấu trên máy chưa?

### Checklist trước khi trả máy

1. Mọi thứ đã tắt tạm thời đã bật lại và kiểm từng cái.
2. Recipe và thông số khớp với bản đã duyệt (hoặc với bản mới đã được duyệt).
3. Kết quả chạy thử đạt tiêu chí đã thống nhất, có số liệu.
4. Người phụ trách của nhà máy đã biết máy vừa có thay đổi gì, để đánh dấu và theo dõi.

### Ghi gì vào service report

| Mục | Ví dụ cách ghi |
|---|---|
| Loại việc | Sửa chữa / thay đổi (số change request nếu có) |
| Linh kiện | Mã cũ → mã mới, số lượng; cùng mã thì ghi "thay thế tương đương" |
| Phần mềm | Phiên bản trước → phiên bản sau |
| Thông số | Tên thông số, giá trị cũ → giá trị mới, lý do |
| Tạm thời | Đã tắt gì, lúc nào, đã bật lại lúc nào |
| Xác nhận | Đã chạy gì, kết quả, ai chứng kiến |
| Người duyệt | Chức danh bên nhà máy đã đồng ý (không cần ghi tên trong tài liệu chia sẻ rộng) |

Service report làm đúng như vậy là thứ giúp lần điều tra sự cố sau trả lời được câu "gần đây có gì thay đổi", và giúp [8D](/ghi-chep/tu-duy-8d/) có bằng chứng thay vì phỏng đoán.

!!! note "Đọc thêm"
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)
    - [Tư duy 8D cho Service Engineer](/ghi-chep/tu-duy-8d/)
    - [Cp, Cpk khi buyoff máy](/chat-luong/cpk-buyoff-may/)
    - [SEMI E10: sáu trạng thái của máy và cách tính uptime](/chat-luong/semi-e10/)

## Tài liệu tham khảo

- JEDEC, [JESD46D – Customer Notification of Product/Process Changes by Solid-State Suppliers (trang tra cứu, ghi chú thay bằng J-STD-046)](https://secondrise.jedec.org/document_search/field_keywords/productprocess-changes-2534)
- ZVEI, [Guideline for Customer Notifications (PCN), Rev. 5.1, 2024](https://www.zvei.org/fileadmin/user_upload/Guideline_for_Customer_Notifications_PCN_V5_1_2024-07-24.pdf)
- ECIA, [Position Paper on Product Change Notifications (2015)](https://www.ecianow.org/assets/docs/GIPC/ECIA-Position-Paper-on-Product-Change-Notifications-4-17-2015-.pdf)
- NXP, [Change Management and Customer Communication](https://www.nxp.com/products/nxp-product-information/quality/change-management-and-customer-communication:QUALITY_CHGMGMT)
- Infineon, [Change management](https://www.infineon.com/assets/row/public/documents/corporate-quality/change-management.pdf)
- Microchip, [chính sách PCN/EOL (PDF)](https://www.microchip.com/content/dam/mchp/documents/quality---reliability/PCN_EOL_Policy_MCHP.pdf)
- DNV, [IATF 2009 to 2016 comparison matrix (PDF)](https://www.dnv.com/siteassets/images/pdf-documents/iatf-2009-to-2016-comparison-matrix.pdf)
- ISO (bản lưu trên trang IAQG), [tài liệu hướng dẫn quản lý thay đổi theo ISO 9001:2015 (DOCX)](https://ma.iaqg.org/wp-content/uploads/2019/11/ISO9001_2015_Managing_Change.docx)
- OSHA, [29 CFR 1910.119 – Process safety management of highly hazardous chemicals](https://www.osha.gov/index%2Ephp/laws-regs/regulations/standardnumber/1910/1910.119)
- AllAboutLean, [Toyota Change Point Management: Henkaten](https://www.allaboutlean.com/henkaten/)
- Lean Enterprise Institute, [Getting a Jump on Unplanned Changes](https://www.lean.org/the-lean-post/articles/getting-a-jump-on-unplanned-changes/)
- PDF Solutions (Cimetrix), [SECS/GEM Series: Recipe Management](https://www.pdf.com/secs-gem-series-recipe-management/)
- SEMI, [SEMI E170 – Specification for Secured Foundation of Recipe Management System (SFORMS)](https://store-us.semi.org/products/e17000-semi-e170-specification-for-secured-foundation-of-recipe-management-system-sforms)
- O'Reilly, [Configuration Management for Senior Managers – chương Field Change Process (trang tóm tắt)](https://www.oreilly.com/library/view/configuration-management-for/9780128023822/XHTML/B9780128023822000131/B9780128023822000131.xhtml)
