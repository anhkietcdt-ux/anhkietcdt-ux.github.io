---
title: "Đọc và viết báo cáo FA: chuỗi bằng chứng, mẫu đối chứng, nối sang 8D"
date: 2026-12-31
tags: [failure analysis, báo cáo FA, chuỗi bằng chứng, mẫu đối chứng, no fault found, 8D, FSE]
summary: Một ca FA kết thúc bằng một bản báo cáo, và kỹ sư hiện trường thường gặp nó ở hai đầu, khi điền phiếu gửi mẫu đi phân tích và khi nhận một báo cáo kết luận rằng lỗi do máy. Bài này đi qua ba tầng của một kết luận (kiểu lỗi, cơ chế, nguyên nhân gốc), khung một báo cáo FA, chuỗi bằng chứng và truy vết mẫu, vai trò của mẫu đối chứng, các dạng kết luận yếu hay gặp, cách nối báo cáo sang các bước của 8D, và những gì FSE nên viết, nên hỏi.
draft: false
---
Các bài trước trong chuyên đề nói về từng nhóm kỹ thuật: [không phá hủy](/chat-luong/fa-khong-pha-huy/), [khoanh vùng lỗi trên die](/chat-luong/fa-khoanh-vung/), [mở mẫu và phân tích vật lý](/chat-luong/fa-pha-huy/). Tất cả các kỹ thuật đó cuối cùng dồn vào một bản báo cáo. Đó cũng là thứ duy nhất đi qua bàn của khách, hãng chip, nhà cung cấp vật liệu và kỹ sư máy. Báo cáo chặt chẽ thì 8D đi đúng hướng. Báo cáo lỏng lẻo thì cuộc họp quay lại chuyện mỗi bên đổ lỗi cho bên kia, như ở [đầu bài mở chuyên đề](/chat-luong/fa-quy-trinh/).

FSE gặp báo cáo FA ở hai đầu:

- **Đầu vào:** điền phiếu gửi mẫu đi phân tích, hoặc viết phần mô tả sự cố máy đi kèm mẫu. Thông tin ở đây quyết định phòng FA tìm gì.
- **Đầu ra:** đọc một báo cáo có câu kết luận liên quan tới máy mình phụ trách, và phải trả lời trong cuộc họp 8D.

Bài này không dạy cách làm FA. Mục tiêu là đọc được một báo cáo FA theo con mắt người phản biện, và viết phần của mình sao cho người khác dùng được.

## 1. Ba tầng của một kết luận

![Ba tầng của một kết luận: kiểu lỗi, cơ chế hỏng, nguyên nhân gốc](b0-ba-tang.svg)

Tài liệu nhập môn FA của NASA Goddard (2024) tách ba khái niệm hay bị dùng lẫn:

| Tầng | Trả lời câu hỏi | Ví dụ theo tài liệu NASA | Ai trả lời được |
|---|---|---|---|
| **Kiểu lỗi** (failure mode) | Linh kiện hoạt động bất thường thế nào | Hở mạch | Đo điện: curve trace, máy test |
| **Cơ chế hỏng** (failure mechanism) | Biểu hiện vật lý của chỗ hỏng | Dây nối nhấc khỏi die | Phòng FA |
| **Nguyên nhân gốc** (root cause) | Quy trình và sự kiện nào dẫn tới chỗ hỏng | Dây không được giảm ứng suất đủ nên bị nhấc (tài liệu nêu như nguyên nhân sâu hơn của cùng ví dụ) | Nhóm 8D, dùng dữ liệu của line |

Phần lớn báo cáo FA dừng ở tầng giữa, và đó là đúng vai. Trang FAQ về FA của một hãng bán dẫn lớn viết rằng báo cáo của họ giải thích chỗ bất thường vật lý liên quan thế nào với kiểu lỗi, đủ chi tiết để người khác làm tiếp phân tích nguyên nhân gốc. Phòng FA thường không có log máy, lịch PM, lịch đổi lô vật liệu. Vì vậy khi một báo cáo FA nhảy thẳng tới câu "nguyên nhân gốc: máy X", người đọc nên tìm xem dữ liệu của line nằm ở đâu trong báo cáo. Nếu không có, câu đó mới là giả thuyết.

## 2. Khung một báo cáo FA

![Khung một báo cáo FA và câu hỏi kiểm cho từng phần](b1-khung-bao-cao.svg)

Không có một mẫu báo cáo chung cho cả ngành. JEDEC có tiêu chuẩn JESD671 về phân tích vấn đề chất lượng linh kiện và hành động khắc phục. Theo trang giới thiệu, tiêu chuẩn này đặt các nhóm vấn đề chuẩn (điện, ngoại quan hoặc cơ khí, hành chính) để theo dõi và báo cáo, và đặt kỳ vọng chung giữa khách và nhà cung cấp. Khi khách yêu cầu theo tiêu chuẩn này, cần đọc bản gốc; bài này chỉ tóm ý.

Một bài hướng dẫn của Keith Sellers (Trace Laboratories) trên tạp chí In Compliance đề xuất khung bốn phần, rất hợp để đọc báo cáo FA linh kiện:

- **Tóm tắt phân tích** đặt ở đầu, không quá một hai trang: yêu cầu, phát hiện chính, kết luận, đề xuất. Trang này phải trả lời được câu hỏi của người yêu cầu.
- **Phần mở đầu:** yêu cầu ban đầu, bối cảnh, những gì đã thử trước đó.
- **Thân báo cáo:** mỗi phép thử một mục, gồm mẫu nào, làm thế nào, kết quả ra sao. Kết quả nằm ở đây; kết luận để dành cho phần kết luận.
- **Phụ lục:** phổ, ảnh quét, dữ liệu gốc.

Với báo cáo FA linh kiện bán dẫn, nên có thêm hai phần mà khung chung chưa nêu rõ:

- **Xác nhận lỗi** đứng riêng, trước các phép thử. Đường I–V của mẫu hỏng đặt cạnh mẫu tốt, cùng chân, cùng điều kiện. Quy trình phân tích sản phẩm mà một hãng chip công bố cũng đặt bước tái hiện lỗi của khách lên đầu. Nếu lỗi không tái hiện được, mọi phần phía sau phải đọc với dấu hỏi lớn (mục 5).
- **Truy vết mẫu:** mẫu nhận ngày nào, trạng thái khi nhận, đã qua những bước nào theo thứ tự. Mục 3 giải thích vì sao phần này quan trọng.

Cách tách **kết quả** khỏi **kết luận** là chỗ dễ nhận ra một báo cáo tốt. Câu "ảnh SEM cho thấy ball bond chân 12 tách khỏi pad, mặt pad còn nhôm" là kết quả. Câu "ball bond không hình thành liên kết do pad nhiễm bẩn" là kết luận, và phải chỉ được về các kết quả cụ thể đã nêu ở trên.

## 3. Chuỗi bằng chứng và truy vết mẫu

Cụm từ "chuỗi bằng chứng" trong FA có hai nghĩa, và một báo cáo tốt cần cả hai.

### Chuỗi logic: từ triệu chứng điện tới quy trình

![Chuỗi bằng chứng từ triệu chứng điện tới nguồn gốc ở quy trình](b2-chuoi-bang-chung.svg)

Mỗi mắt xích phải có dữ liệu riêng và phải khớp với mắt xích trước nó:

1. **Triệu chứng:** kiểu lỗi điện ở chân nào, so với mẫu tốt ra sao.
2. **Vị trí:** chỗ hỏng nằm ở đoạn nào (TDR, X-ray, ảnh điểm nóng).
3. **Chỗ hỏng:** ảnh vật lý tại đúng vị trí đó, có thước đo và có tọa độ.
4. **Cơ chế:** vì sao vật liệu hỏng như vậy (thành phần, cấu trúc, so với vùng tốt).
5. **Nguồn gốc ở quy trình:** dữ liệu line cho thấy cơ chế đó sinh ra ở công đoạn nào.

Mắt xích hay đứt nhất là giữa *vị trí* và *chỗ hỏng*, ngay sau bước phá hủy. Ví dụ, nếu không đo lại điện sau decap thì không biết ball bị nhấc là lỗi gốc, hay do axit ăn khi mở mẫu. Bài [Mở mẫu và phân tích vật lý](/chat-luong/fa-pha-huy/) có bảng các ảnh giả do chuẩn bị mẫu. Mắt xích hay đứt thứ hai là giữa *cơ chế* và *nguồn gốc*: báo cáo kết luận về một máy mà không có dữ liệu nào của máy đó.

Bài của Sellers có hai nhận xét đáng nhớ khi đọc phần kết luận. Một kết quả đơn lẻ thường không nói lên được gì; nguyên nhân thường chỉ lộ ra khi gộp kết quả của nhiều phép thử. Và đừng thu hẹp hướng phân tích quá sớm, vẫn phải để ngỏ các yếu tố khác.

### Truy vết mẫu: ai đã làm gì lên mẫu

Nghĩa thứ hai gần với "chain of custody" trong điều tra kỹ thuật. Trang giới thiệu tiêu chuẩn ASTM E1188 (thu thập và bảo quản thông tin, vật chứng của người điều tra kỹ thuật) nêu hai ý: chất lượng bằng chứng giảm theo thời gian nên phải thu và bảo quản sớm, và mỗi vật chứng phải nhận dạng được và truy được về sự cố. Với mẫu FA, điều đó có nghĩa là:

- Mỗi unit có mã nhận dạng riêng, gắn với vị trí trên strip, lô, ngày sản xuất. Sellers khuyên ghi nhận dạng của từng mẫu.
- Ảnh trạng thái khi nhận, trước khi làm bất cứ gì.
- Mọi tác động lên mẫu được ghi theo thứ tự: ai tháo khỏi bo, bằng cách nào, đã cắm socket bao nhiêu lần, đã ngâm nước khi soi CSAM chưa, đã decap chưa.

Hướng dẫn thu mẫu của một phòng thí nghiệm kiểm định (Intertek) có một lời khuyên rất hợp với hiện trường: nếu quá trình tháo mẫu gây hư hại, ghi lại và báo cho phòng thí nghiệm, để hư hại đó không bị nhầm thành dấu vết của lỗi. Tài liệu của NASA thì lưu ý chiều ngược lại: đôi khi hư hại sau đó nặng tới mức chỗ hỏng ban đầu có thể đã mất.

## 4. Mẫu đối chứng

![Mẫu đối chứng cho biết dấu hiệu có phân biệt được unit hỏng và unit tốt](b3-doi-chung.svg)

Sellers nhiều lần khuyên so vùng hỏng với vùng không hỏng, và đưa mẫu không hỏng cùng date code, cùng lô vào danh sách những thứ cần thu từ đầu, dù chúng cũng khó có như mẫu hỏng. Lý do nhìn rõ nhất trên hình: một dấu hiệu chỉ có giá trị khi nó **khác nhau** giữa nhóm hỏng và nhóm tốt. Ở trường hợp B (số liệu giả định), 4 trên 5 unit tốt cũng tách lớp. Tách lớp có thể vẫn là vấn đề cần sửa, nhưng nó không giải thích được vì sao chỉ những unit kia hỏng.

Các loại đối chứng hay dùng và câu hỏi mỗi loại trả lời:

| Loại đối chứng | Trả lời câu hỏi | Thiếu thì nguy cơ |
|---|---|---|
| Unit tốt cùng lô, cùng strip | Dấu hiệu có riêng ở unit hỏng không | Nhầm một đặc điểm chung của lô thành nguyên nhân |
| Vùng không hỏng trên cùng unit (chân bên cạnh, ball bên cạnh) | Chỗ hỏng khác vùng bình thường thế nào | Không biết "bình thường" trông ra sao với package này |
| Unit tốt khác lô, khác thời điểm | Dấu hiệu có gắn với một lô hay một khoảng thời gian | Không khoanh được phạm vi cho D3 |
| Unit tốt đi qua cùng bước chuẩn bị mẫu (cùng cách decap, cùng cách cắt) | Dấu hiệu có phải do chính bước chuẩn bị gây ra | Ảnh giả bị đọc thành lỗi |
| Unit tốt được cho chịu lại điều kiện nghi ngờ | Điều kiện đó có tạo ra đúng cơ chế không | Nguyên nhân chỉ dừng ở mức tương quan |

Hàng cuối chính là **tái tạo lỗi**. Tài liệu NASA gợi ý khi có thể, cho một mẫu đại diện chịu ứng suất tương tự để tạo lại lỗi. Trong 8D, đây là bậc cao nhất của [thang bằng chứng](/ghi-chep/tu-duy-8d/): có nguyên nhân thì có lỗi, bỏ nguyên nhân thì hết lỗi.

Dịch vụ FA cho hàng hỏng ngoài hiện trường của Phòng thí nghiệm Vật lý Quốc gia Anh (NPL) cũng đề nghị khách gửi bo mạch lắp ráp, cả mẫu sản xuất lẫn mẫu hỏng, kèm bối cảnh môi trường và các phát hiện ban đầu.

Khi đọc báo cáo, đếm số mẫu là việc đầu tiên. Một unit hỏng và không có unit tốt nào để so là tình huống rất hay gặp, vì mẫu hỏng thường hiếm. Kết luận vẫn có thể đúng, nhưng phải được ghi đúng mức bằng chứng.

## 5. Những dạng kết luận yếu hay gặp

Bài [mở chuyên đề](/chat-luong/fa-quy-trinh/) đã có bảng câu hỏi tiếp theo cho từng kết luận cụ thể (tách lớp, ball lift, EOS, nứt die). Bảng dưới đây nhìn theo kiểu lập luận, áp dụng được cho bất kỳ cơ chế nào:

| Dạng kết luận yếu | Vì sao yếu | Nên hỏi lại |
|---|---|---|
| Kết luận từ một mẫu, không có đối chứng | Không biết dấu hiệu có riêng ở unit hỏng | Có unit tốt cùng lô không? Có thể làm thêm mẫu không? |
| Có tương quan, chưa có kiểm chứng | Hai thứ cùng xuất hiện chưa chắc cái này sinh ra cái kia | Đã thử tái tạo lỗi chưa? Có bật / tắt được nguyên nhân không? |
| Cơ chế không khớp kiểu lỗi điện | Ví dụ: báo hở chân 12 nhưng ảnh vết nứt nằm ở chân 30 | Chỗ hỏng vật lý có nằm trên đúng đường điện đang lỗi không? |
| Nhãn chung thay cho cơ chế ("EOS", "nhiễm bẩn", "lỗi lắp ráp") | Nhãn không chỉ ra được nguồn | Năng lượng hay chất bẩn đến từ đâu? Bằng chứng nào chỉ về nguồn đó? |
| Kết luận vượt quá dữ liệu trong báo cáo ("do máy X") | Phòng FA thường không có dữ liệu máy | Dữ liệu nào của máy X được dùng? Các unit qua máy khác có lỗi không? |
| Chỉ một giả thuyết được xét | Các hướng khác không được loại bằng dữ liệu | Những giả thuyết nào đã bị loại, bằng phép thử nào? |
| Bước phá hủy làm trước bước không phá hủy | Bằng chứng có thể đã mất | Có ảnh X-ray, CSAM trước khi decap không? |

Về cách viết kết luận, Sellers khuyên giới hạn nguyên nhân trong một hoặc hai khả năng, và tránh những chữ "có thể", "có lẽ". Lời khuyên này nên hiểu đúng: chỗ nào có bằng chứng thì viết chắc, chỗ nào chưa có thì nói rõ đang thiếu gì. Rải chữ "có thể" khắp báo cáo không làm nó thận trọng hơn; một câu chắc nịch không có dữ liệu đỡ thì còn tệ hơn. Cách ghi mức bằng chứng trong 8D có ở bài [Tư duy 8D](/ghi-chep/tu-duy-8d/).

### "Không tìm thấy lỗi" (NFF, NTF)

Đây là kết luận gây tranh cãi nhiều nhất. Một bài tại International Test Conference 2005 (Davidson) về linh kiện trả về từ hệ thống cho biết, ở bối cảnh của tác giả, tỉ lệ "không tìm thấy lỗi" thường trên 50%. Tỉ lệ đó giảm từ khoảng 50% xuống dưới 20% khi thời gian tới lúc hỏng dài hơn. Một bài tại IPFA 2013 của một hãng chip cũng ghi "không tìm thấy lỗi" là cột cao nhất trong biểu đồ hàng trả về của đa số hãng. Các con số này phụ thuộc mạnh vào loại sản phẩm và cách trả hàng, nên chỉ dùng để thấy NFF là chuyện thường gặp, không dùng làm chuẩn so sánh.

Bài của Davidson tách các khả năng: điều kiện đo lại khác điều kiện lúc hỏng (tần số, điện áp, nhiệt độ); linh kiện ở mức biên, qua được bài test nhưng hỏng trong ứng dụng; hoặc chẩn đoán sai, tháo nhầm linh kiện. Khuyến nghị đi kèm: đo lại đúng điều kiện test ban đầu, theo dõi lịch sử từng unit, và không tự động xếp NFF vào nhóm vấn đề độ tin cậy khi chưa xem xét thêm. Với FSE, NFF là lúc quay về bài [lỗi chập chờn](/ghi-chep/loi-chap-chon/): lỗi phụ thuộc điều kiện nào, xảy ra lúc nào, có trùng thời điểm với sự kiện gì trên máy.

## 6. Nối báo cáo FA sang 8D

![Báo cáo FA cấp dữ liệu cho những bước nào của 8D](b4-noi-8d.svg)

Trang giới thiệu 8D của một tập đoàn công nghiệp mô tả bước D4 có hai nhánh: vì sao lỗi xảy ra và vì sao lỗi lọt tới khách. Nguyên nhân được coi là đã kiểm chứng khi có nguyên nhân thì có lỗi, không có nguyên nhân thì không có lỗi. Hướng dẫn 8D cho nhà cung cấp của một hãng thiết bị đo cũng yêu cầu nguyên nhân gốc giải thích được cả hai câu, và dẫn báo cáo FA của nhà cung cấp làm một loại bằng chứng.

| Bước 8D | Lấy gì từ báo cáo FA | Báo cáo FA không thay được phần nào |
|---|---|---|
| D2 Mô tả vấn đề | Kiểu lỗi đã xác nhận, số mẫu hỏng thật trên số mẫu gửi | Tỉ lệ lỗi trên toàn lô, thời điểm bắt đầu |
| D3 Khoanh hàng | Đặc điểm chỗ hỏng để phân biệt unit nghi ngờ; lô, date code | Danh sách lô cần cách ly, mốc xác nhận tốt cuối |
| D4 Nhánh xảy ra | Cơ chế hỏng và bằng chứng | Công đoạn và điều kiện nào sinh ra cơ chế đó |
| D4 Nhánh lọt | Chỗ hỏng có thấy được bằng X-ray, CSAM, test điện không | Vì sao trạm kiểm tra trên line không bắt được |
| D4 Kiểm chứng | Kết quả tái tạo lỗi trên mẫu tốt, nếu có | Thử bật / tắt nguyên nhân trên line |
| D6 Xác nhận hiệu quả | FA trên mẫu của lô sau khi sửa: không còn cơ chế cũ | Số liệu yield, lỗi theo thời gian |

Hàng "nhánh lọt" thường bị bỏ qua. Nếu báo cáo FA cho thấy chỗ hỏng hiện rõ trên ảnh X-ray, câu hỏi tiếp theo là vì sao X-ray trên line không bắt được: không chụp unit đó, góc chụp không thấy, hay ngưỡng đánh giá quá rộng. Nếu chỗ hỏng chỉ thấy sau decap, thì trạm phát hiện thực tế chỉ có thể là test điện hoặc phép thử độ tin cậy. Thông tin này đến từ báo cáo FA nhưng thường không được ai hỏi.

Về thời hạn, mỗi bên có quy định riêng. Ví dụ đã công bố: hướng dẫn 8D của hãng thiết bị đo ở trên yêu cầu nhà cung cấp trả lời yêu cầu khắc phục trong 14 ngày kể từ khi nhà cung cấp nhận phần lỗi (gia hạn được nếu có lý do), và theo dõi hiệu quả ít nhất ba tháng, ít nhất ba lô. Hướng dẫn trả hàng của một nhà cung cấp linh kiện RF ghi thường có xác nhận ban đầu sau 2–5 ngày làm việc và báo cáo FA cuối sau 10–15 ngày làm việc kể từ khi nhận mẫu. Cách khoanh hàng ở D3 không chờ được báo cáo cuối, nên khoanh rộng trước theo mốc xác nhận tốt cuối, rồi thu hẹp khi có kết quả FA.

## 7. Phần dành cho FSE ở hiện trường

### Khi gửi mẫu đi FA: viết phiếu yêu cầu cho đủ

Các hãng chip công bố khá giống nhau về những gì họ cần. Tổng hợp từ application note AN-1280 của một hãng bán dẫn, trang FAQ FA của một hãng khác và hướng dẫn trả hàng của một nhà cung cấp linh kiện RF:

| Mục trong phiếu | Ghi gì | Ví dụ minh họa: câu yếu → câu dùng được |
|---|---|---|
| Mô tả lỗi | Thông số nào sai so với datasheet, đo thế nào | "Chip hỏng" → "Chân 12 hở so với GND, đo bằng curve trace, 3/3 mẫu" |
| Nơi phát hiện | Kiểm tra đầu vào, test cuối, lắp ráp, hiện trường, phép thử độ tin cậy | "Phát hiện ở line" → "Phát hiện ở test cuối sau reflow lần 2" |
| Lặp lại hay chập chờn | Lỗi có cố định không, phụ thuộc nhiệt độ không | "Lúc được lúc không" → "Hở ở 85 °C, bình thường ở nhiệt độ phòng" |
| Tỉ lệ và lịch sử | Bao nhiêu unit trên bao nhiêu, lần gần nhất, xu hướng | "Lỗi nhiều" → "Số lỗi / số đã chạy, theo ngày, từ khi nào" |
| Thay đổi gần đây | Đổi lô vật liệu, PM, đổi recipe, đổi phụ tùng | "Không có gì đặc biệt" → "Lô lỗi chạy sau PM đầu gắn và sau khi đổi lô keo" |
| Lịch sử mẫu | Trang FAQ của hãng chip đề nghị nêu cách mẫu được thao tác trước khi gửi: đã qua bước nào, tháo khỏi bo bằng cách nào | "Đã kiểm tra" → "Đã X-ray, chưa CSAM, chưa decap, tháo bằng khí nóng" |
| Nhận dạng | Mã sản phẩm, date code, lô, nguồn mua | AN-1280 liệt kê cả nguồn mua cụ thể (ví dụ tên nhà phân phối) và số đơn đặt hàng |
| Mẫu đối chứng | Có gửi unit tốt cùng lô không | Gửi kèm, ghi rõ unit nào tốt, unit nào hỏng |

AN-1280 ghi thẳng rằng mô tả chung chung kiểu "linh kiện hỏng" không giúp ích nhiều. Tài liệu này còn gợi ý thử hoán đổi A-B-A trước khi gửi: thay linh kiện nghi ngờ bằng một linh kiện tốt, nếu hệ thống vẫn lỗi thì vấn đề nằm chỗ khác. Bước này tránh được việc gửi nhầm một linh kiện tốt đi phân tích, cũng là một trong các nguồn NFF mà Davidson nêu.

Về bảo quản mẫu, AN-1280 nhắc kiểm soát ESD theo ANSI/ESD S20.20. Hướng dẫn của nhà cung cấp linh kiện RF dặn nướng bo theo J-STD-033 trước khi tháo linh kiện có cấp MSL 2 trở lên, và không dán băng keo lên hay quanh linh kiện. Lý do họ đưa ra: tháo sai cách hoặc làm hỏng thêm có thể che mất cơ chế hỏng thật. Phần giữ mẫu nguyên trạng ở hiện trường có trong bài [mở chuyên đề](/chat-luong/fa-quy-trinh/).

### Khi nhận báo cáo FA có câu kết luận về máy

Checklist đọc nhanh trước cuộc họp:

1. Kiểu lỗi đã được xác nhận lại ở phòng FA chưa, ở điều kiện nào?
2. Bao nhiêu mẫu hỏng, bao nhiêu mẫu tốt được phân tích? Mẫu tốt có đi qua cùng bước chuẩn bị không?
3. Chỗ hỏng vật lý có nằm trên đúng đường điện đang lỗi không?
4. Có đo lại điện sau bước phá hủy không?
5. Các giả thuyết khác đã được loại bằng phép thử nào?
6. Câu kết luận về máy dựa trên dữ liệu nào của máy (log, vị trí trên strip, đầu gắn, buồng lò)?
7. Unit chạy qua máy khác, đầu khác, cùng khoảng thời gian có lỗi tương tự không?
8. Có đề xuất tái tạo lỗi không? Nếu chưa, có làm được trên máy không mà không ảnh hưởng hàng?

Khi trả lời, đi theo dữ liệu, không theo cảm giác "máy mình không thể gây ra lỗi đó". Nếu kết luận đúng, nói rõ và đề xuất hành động. Nếu thiếu mắt xích, đề xuất cách bù: gửi thêm mẫu tốt, lấy log máy theo đúng khoảng thời gian, chạy thử có kiểm soát. Tài liệu NASA nhắc người làm FA ghi lại từng bước làm việc để tránh đổ lỗi qua lại về sau. Điều đó áp dụng y hệt cho phía máy.

Báo cáo FA của khách và ảnh trong đó thường thuộc diện bảo mật. Hỏi khách trước khi chuyển báo cáo hay ảnh cho bên thứ ba, kể cả nhà sản xuất máy.

### Khi FSE viết báo cáo kiểm tra máy đi kèm

Phần của FSE trong một ca FA là báo cáo tình trạng máy. Khung ở mục 2 dùng lại được gần như nguyên vẹn:

- **Tóm tắt** ở đầu: máy nào, đã kiểm tra gì, thấy gì, đề xuất gì.
- **Quan sát tách khỏi kết luận.** "Nozzle đầu 2 mòn mép, ảnh kèm thước" là quan sát. "Nozzle mòn gây lệch vị trí die" là kết luận, cần dữ liệu lệch vị trí theo đầu để đỡ.
- **Truy vết phía máy:** ghi tình trạng trước khi sửa (ảnh phụ tùng, giá trị đo, thông số đang chạy) và mọi thay đổi mình đã làm, theo thứ tự thời gian. Thay đổi trên máy cũng cần đi theo quy trình [quản lý thay đổi](/chat-luong/quan-ly-thay-doi/). Nếu sửa trước rồi mới ghi, máy cũng giống mẫu đã decap: không quay lại trạng thái lúc lỗi được nữa.
- **Đối chứng phía máy:** so đầu, buồng, làn bị nghi với đầu, buồng, làn còn lại trên cùng máy, hoặc với một máy cùng loại.
- **Mức bằng chứng:** ghi rõ đã tái tạo được lỗi chưa. Nếu chưa, ghi thiếu gì để tái tạo.

!!! tip "Một câu để tự kiểm tra"
    Trước khi gửi phiếu yêu cầu FA hay báo cáo kiểm tra máy, đọc lại và hỏi: nếu người nhận chỉ có tờ giấy này và mẫu trong túi, họ có biết phải đo chân nào, ở điều kiện nào, so với mẫu nào không?

!!! note "Đọc thêm"
    - [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
    - [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
    - [Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB](/chat-luong/fa-pha-huy/)
    - [Khoanh vùng lỗi trên die: ảnh nhiệt lock-in, phát xạ photon, OBIRCH](/chat-luong/fa-khoanh-vung/)
    - [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
    - [Tư duy 8D](/ghi-chep/tu-duy-8d/) · [Lỗi chập chờn](/ghi-chep/loi-chap-chon/)

## Tài liệu tham khảo

- L. Ochs, NASA GSFC, NASA Parts 101 (12/2024), [Basics of Failure Analysis](https://ntrs.nasa.gov/api/citations/20240016398/downloads/20241204_NASA-Parts101_FailureAnalysis_Ochs.pdf)
- Texas Instruments, [Failure analysis (Quality & reliability FAQ)](https://www.ti.com/quality-reliability/faqs/failure-analysis.html)
- NXP Semiconductors, [Product Analysis Flow](https://www.nxp.com/products/nxp-product-information/quality/product-analysis:QUALITY_PRD_ANALYSIS)
- K. Sellers, In Compliance Magazine, [Failure Analysis: A Road Map](https://incompliancemag.com/failure-analysis-a-road-map/)
- JEDEC, JESD671B, [Component Quality Problem Analysis and Corrective Action Requirements](https://secondrise.jedec.org/document_search/field_keywords/corrective-action-requirements-3294)
- ASTM International, E1188-23, [Standard Practice for Collection and Preservation of Information and Physical Items by a Technical Investigator](https://store.astm.org/e1188-23.html)
- Intertek, [10 Tips to Fail Well](https://intertek.com/blog/2018/10-23-failure-analysis)
- S. Davidson, International Test Conference 2005, [Understanding NTF Components from the Field](https://pld.ttu.ee/~artur/labs/UNDERSTANDING%20NTF%20COMPONENTS%20FROM%20THE%20FIELD.pdf)
- A. H. Olney, Analog Devices, IPFA 2013, [Eliminating the Top Causes of Customer-Attributable Integrated Circuit Failures](https://wcm-cce.cldnet.analog.com/media/en/Other/About-ADI/Quality-Reliability/Eliminating-the-Top-Causes-of-Customer-Attributable-Integrated-Circuit-Failures.pdf)
- Analog Devices, [AN-1280: Customer Collaboration with Failure Analysis Requests](https://www.analog.com/en/resources/app-notes/an-1280.html)
- Qorvo, [RFA Customer Guidelines](https://www.qorvo.com/resources/d/rfa-customer-guidelines)
- Siemens, [8D report](https://www.siemens.com/en-gb/technology/8d-report/)
- Keysight Technologies, [RCCA Guideline for suppliers](https://about.keysight.com/en/supplier/KeysightRCCA_Guideline.pdf)
- National Physical Laboratory, [In-field failure analysis](https://www.npl.co.uk/products-services/electronics-reliability/in-field-failure-analysis)
