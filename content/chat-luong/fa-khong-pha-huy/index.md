---
title: "FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR"
date: 2026-12-27
tags: [failure analysis, kiểm tra không phá hủy, curve trace, I-V, X-ray, CT, CSAM, TDR, kiểm tra ngoại quan, FSE]
summary: Trước khi ai đó mở con chip ra, năm kỹ thuật không phá hủy đã trả lời được phần lớn câu hỏi hỏng ở đâu. Bài này đi qua từng kỹ thuật theo đúng thứ tự hay dùng trong phòng FA, nói rõ mỗi kỹ thuật thấy được gì, giới hạn ở đâu, cách đọc đường I–V hở, ngắn, rò, và những việc kỹ sư hiện trường làm được với máy X-ray, CSAM ngay trong line.
draft: false
---
Một unit hỏng về tới phòng FA. Từ lúc đó tới lúc mẫu bị decap hay cắt lớp, người phân tích có một khoảng thời gian mà mẫu vẫn còn nguyên: đo lại được, chụp lại được, gửi sang phòng thí nghiệm khác được. Mọi thứ làm trong khoảng này gọi chung là **kiểm tra không phá hủy** (non-destructive analysis). Làm tốt bước này thì bước phá hủy sau đó chỉ cần cắt đúng một chỗ. Làm ẩu thì có thể cắt nhầm chỗ, hoặc tệ hơn, chính việc đo đã làm chỗ hỏng thay đổi.

Bài này đi sâu vào bước 2 và 3 trong [bảy bước của một ca FA](/chat-luong/fa-quy-trinh/): xác nhận lỗi bằng điện và soi bên trong mà không mở mẫu. Các cơ chế hỏng mà những kỹ thuật này tìm ra có trong bài [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/). Phần máy X-ray và CSAM trong line (cấu tạo, recipe, tránh ảnh giả) đã có ở bài [X-ray](/back-end/x-ray/) và [CSAM](/back-end/csam/); bài này chỉ nói chúng được dùng thế nào trong FA.

## 1. Thứ tự: đo điện khi mẫu còn khô, chụp ảnh sau, CSAM để cuối

![Thứ tự các kỹ thuật không phá hủy](k0-thu-tu.svg)

"Không phá hủy" không có nghĩa là "không tác động". Mỗi kỹ thuật đều để lại dấu trên mẫu, chỉ là nhẹ hơn decap:

- **Curve trace và TDR** cấp điện vào chân. Quét quá tay có thể làm một chỗ rò nhỏ cháy thành ngắn mạch hẳn, và bằng chứng ban đầu mất luôn.
- **X-ray** chiếu bức xạ ion hóa lên mẫu. Phần lớn linh kiện không sao, nhưng với linh kiện nhạy bức xạ cần tính tới điều kiện chụp. Bộ nhớ flash đã nạp dữ liệu là ví dụ hay được nhắc tới (xem mục liều trong bài [X-ray](/back-end/x-ray/)).
- **CSAM** cần ngâm mẫu trong nước hoặc phun nước lên mẫu. Nước có thể chui vào khe tách lớp và làm khe đó "biến mất" trên ảnh. Một tài liệu giới thiệu và hướng dẫn vận hành kính hiển vi âm học (lưu tại một trung tâm của Hải quân Mỹ) cảnh báo đúng điều này và khuyên sấy nhẹ mẫu (ví dụ trong tài liệu: 60 °C khoảng 4 giờ) khi mẫu đã ở môi trường ẩm cao.

Vì vậy thứ tự hay gặp là: ngoại quan, rồi đo điện (curve trace, TDR) khi mẫu còn khô và chưa bị tác động gì, rồi X-ray, CSAM để cuối. Thứ tự có thể đổi theo ca. Ví dụ nếu nghi tách lớp do hút ẩm thì CSAM sớm hơn, nhưng vẫn phải biết mẫu đã bị ngâm nước để tính tới khi đọc các bước sau.

Hai nguyên tắc đi kèm suốt quá trình:

- **Luôn có mẫu tốt để so.** Đường I–V, dạng sóng TDR, ảnh X-ray hay CSAM đều chỉ có nghĩa khi đặt cạnh một unit tốt cùng lô, cùng loại. Các tài liệu về curve trace và TDR ở phần tham khảo đều làm như vậy.
- **Ghi lại mọi thứ trước khi sang bước sau.** Ảnh, điều kiện đo, chân nào đo với chân nào, recipe X-ray, tần số đầu dò CSAM. Báo cáo FA sau này cần chuỗi bằng chứng này.

## 2. Ngoại quan: nhìn kỹ trước khi chạm vào

Kiểm tra ngoại quan (external visual) là bước rẻ nhất và hay bị làm vội nhất. Phương pháp ngoại quan của JEDEC (JESD22-B101, bản D năm 2022) áp dụng cho bên ngoài của linh kiện đã đóng gói hoàn chỉnh: hình dạng, cấu tạo, mã in và tay nghề. Phương pháp tương ứng của IEC (IEC 60749-3), theo trang xem trước, dùng kính lúp có đèn vòng phóng đại khoảng 3–10 lần, tới 30 lần khi cần nhìn rõ hơn, và liệt kê các nhóm cần xem: chân và lớp mạ chân, thân keo đúc, mã in, bi hàn, substrate, mặt lưng silicon lộ ra.

Trong FA, ngoại quan tìm những dấu hiệu chỉ hướng cho các bước sau:

| Thấy gì | Gợi ý điều gì |
|---|---|
| Vết nứt trên thân, góc thân bị mẻ | Va đập cơ học, hoặc nứt do hơi ẩm khi hàn (cần CSAM để xem nứt có ăn vào trong không) |
| Thân phồng, có lỗ nhỏ, vết cháy, đổi màu cục bộ | Quá nhiệt hoặc quá điện (EOS) mạnh; nên đo điện thật nhẹ tay |
| Chân cong, chân có vết kẹp, vết đầu dò | Mẫu đã qua socket test hoặc bị đo nhiều lần; ghi lại để không nhầm với lỗi gốc |
| Chân hoặc bi hàn đổi màu, có cặn | Ăn mòn, cặn flux; có thể cần soi kỹ hơn trước khi đo |
| Dấu hàn lại, thiếc dư, bi hàn méo | Mẫu đã được tháo khỏi bo; quá trình tháo cũng là một lần chịu nhiệt |
| Mã in sai, mờ, không khớp lô khai báo | Sai lô, nhầm mẫu, hoặc linh kiện không rõ nguồn gốc |

Việc nên làm trước tiên: chụp ảnh đủ các mặt của mẫu (trên, dưới, bốn cạnh), ghi hướng chân 1, rồi mới đưa đi đo.

## 3. Curve trace: xác nhận lỗi bằng đường I–V

Curve tracer cấp một điện áp quét giữa hai điểm và vẽ dòng điện theo điện áp: trục ngang là V, trục đứng là I. Với IC, cách làm phổ biến là giữ một đầu dò ở chân tham chiếu (thường là GND hoặc chân nguồn) và lần lượt đặt đầu dò kia lên từng chân, rồi so mỗi đường với đường của mẫu tốt. Hầu hết các chân vào/ra có diode bảo vệ ESD nối về nguồn và đất, nên đường của chân tốt thường có "gối" của diode. Đó chính là thứ để so.

![Các dạng đường I–V hay gặp](k1-duong-iv.svg)

Cách đọc các dạng cơ bản:

- **Hở mạch:** dòng bằng 0 ở mọi điện áp, đường nằm ngang. Chỗ hở có thể là dây đứt, ball bond bong, mối hàn hở hoặc đứt đường dẫn trong substrate.
- **Ngắn mạch:** điện áp gần 0 ở mọi dòng, đường thẳng đứng. Hay gặp sau EOS mạnh, hoặc khi có cầu nối kim loại, dây chạm nhau.
- **Ngắn có điện trở:** đường chéo thẳng. Điện trở bằng nghịch đảo độ dốc (R = V/I).
- **Rò:** đường gần giống mẫu tốt nhưng có dòng ở vùng mà mẫu tốt gần như bằng 0. Một bài trên Electronic Design về lỗi EOS/ESD lưu ý: hư oxide nhẹ chỉ làm dòng rò cao hơn mẫu tốt một chút, có khi vẫn nằm trong giới hạn datasheet. Nếu chỉ so với datasheet, chỗ rò này dễ bị bỏ qua.
- **Gối dịch hoặc mềm:** diode bảo vệ hư một phần. Chỉ thấy được khi đặt cạnh đường mẫu tốt.

Một vài điểm thực tế khi đo:

- **Đặt giới hạn dòng (compliance) và quét từ thấp lên.** Một bài của một nhà sản xuất thiết bị đo lưu ý rằng vượt điện áp đánh thủng sẽ gây dòng lớn và thoát nhiệt. Với mẫu FA, mục tiêu là thấy hình dạng đường, không phải tìm giới hạn chịu đựng. Nếu cần đo ở dòng cao, đo dạng xung ngắn giúp mẫu ít nóng hơn so với quét liên tục.
- **Đường I–V bình thường chưa chắc mẫu tốt.** Cùng bài trên Electronic Design lưu ý: kim loại bên trong bị nhiệt làm chảy có thể không làm đường I–V giữa các chân hiện hở hay ngắn; phải decap và soi SEM mới thấy lớp kim loại bị cháy. Khi đó cần thêm phép thử chức năng hoặc đo dòng nguồn.
- **Lỗi ngắt quãng.** Nếu lỗi chỉ xuất hiện ở nhiệt độ nào đó, đo ở nhiệt phòng có thể không thấy. Báo cáo nên ghi rõ đo ở điều kiện nào, và hỏi lại điều kiện lúc mẫu hỏng (bài [quy trình FA](/chat-luong/fa-quy-trinh/) mục "không tìm thấy lỗi").
- **Ghi chân tham chiếu.** "Chân 12 hở" chưa đủ; phải ghi "chân 12 so với GND hở, so với VDD bình thường" thì người đọc mới suy ra được chỗ hở nằm ở dây hay ở diode.

## 4. TDR: chỗ hở hay ngắn nằm cách chân bao xa

Curve trace cho biết chân 12 hở. TDR (time domain reflectometry, đo phản xạ trong miền thời gian) trả lời câu tiếp theo: hở ở đoạn nào. Máy gửi một xung có sườn lên rất dốc vào chân và ghi lại tín hiệu dội về. Mỗi chỗ trở kháng thay đổi trên đường đi tạo ra một phần phản xạ. Theo application note về TDR của một nhà sản xuất máy đo:

- Hở mạch cho hệ số phản xạ +1: tín hiệu dội cùng chiều, đường trở kháng **vọt lên**.
- Ngắn mạch cho hệ số phản xạ −1: tín hiệu dội ngược chiều, đường trở kháng **tụt xuống**.
- Hai chỗ gián đoạn gần nhau hơn khoảng nửa thời gian sườn lên (rise time) của hệ đo sẽ nhập thành một trên dạng sóng.

![Dạng sóng TDR của mẫu tốt, mẫu hở và mẫu ngắn](k3-tdr.svg)

Khoảng cách tới chỗ lỗi tính từ thời gian khứ hồi: d = v·Δt/2, với v là vận tốc tín hiệu trong vật liệu, v = c/√ε_eff. Ví dụ minh họa: nếu hằng số điện môi hiệu dụng là 3,5 thì v khoảng 0,16 mm/ps, tức mỗi milimet đường dẫn tốn khoảng 12,5 ps khứ hồi. Trên thực tế ε_eff thay đổi theo từng đoạn (substrate, dây, die) nên người phân tích không tính khoảng cách tuyệt đối mà so với các mốc tham chiếu:

- **Mẫu tốt cùng loại:** chỗ đường của mẫu hỏng tách ra khỏi đường mẫu tốt là chỗ lỗi.
- **Substrate trần** (chưa gắn die) hoặc mẫu đã gỡ bớt một phần: cho biết mốc "hết substrate" nằm ở đâu trên trục thời gian. Một bài ISTFA 2023 của một hãng chip mô tả cách chia đôi như vậy: lấy substrate trần làm mốc, lỗi trước mốc là ở package, sau mốc là ở bump, lớp phân bố lại (RDL) hoặc die. Trong một ca của bài, vị trí nghi ngờ được xác nhận bằng X-ray 3D rồi cắt FIB; các ca khác xác nhận bằng CSAM, mài song song hoặc gỡ die rồi soi quang học.

Về độ phân giải: một tài liệu của một trung tâm thử nghiệm ghi khoảng 750 µm với hệ đo có rise time 12 ps. Catalog một hệ TDR xung ngắn cho đóng gói tiên tiến (nay đã ngừng bán) ghi độ phân giải dưới 5 µm trong khoảng 0–800 ps và dưới 10 µm trong khoảng 800–1.500 ps của trục thời gian. Bài ISTFA ở trên dùng EOTPR, một dạng TDR dùng xung terahertz tạo bằng kỹ thuật điện–quang. Với package dây bond thông thường, TDR thường đủ để phân biệt lỗi ở khung/substrate, ở dây hay ở phía die. Với flip chip và đóng gói 2.5D thì cần hệ đo phân giải cao hơn.

## 5. X-ray 2D và CT: thấy kim loại, khó thấy khe hở

X-ray tạo ảnh theo mức độ cản tia, phụ thuộc vào mật độ và nguyên tố của vật liệu. Vì vậy X-ray thấy rõ những gì làm bằng kim loại nặng hoặc chỗ thiếu vật liệu đặc. Trong FA, X-ray 2D hay dùng để thấy:

- Dây bond đứt, thiếu dây, dây bị xô lệch (wire sweep), dây chạm nhau.
- Rỗ trong lớp keo dán die hoặc lớp hàn dưới die, die lệch.
- Mối hàn BGA thiếu thiếc, cầu nối giữa hai bi, dị vật kim loại.

**CT** chụp nhiều góc khi xoay mẫu rồi dựng khối 3D, sau đó cắt lớp ảo ở mặt phẳng bất kỳ. Lợi ích lớn nhất trong FA là chọn được đúng mặt cắt trước khi cắt thật: nhìn thấy mối hàn nứt ở bi nào, dây đứt ở chân ball hay chân stitch, rồi mới quyết định mài tới đâu.

Giới hạn cần biết trước khi tin vào một ảnh X-ray "không thấy gì":

- **Vật liệu cản tia gần nhau thì khó tách.** Dây đồng là vật liệu tương phản thấp trên ảnh X-ray, theo một bài trên SemiEngineering về kiểm tra dây bond, nên khó đo kích thước dây. Dây đồng trên khung đồng còn khó hơn vì dây và khung cùng vật liệu. Dây vàng trên khung đồng thì rõ hơn nhiều.
- **Tách lớp mỏng thường không thấy.** Khe khí giữa keo đúc và die hầu như không làm thay đổi lượng tia đi qua. Một bài tổng quan về X-ray trong FA package nói X-ray có thể thấy một số chỗ tách nhưng siêu âm thường nhạy hơn.
- **Lỗi điện không làm đổi hình dạng thì không thấy.** Oxide bị đánh thủng, mối nối bị rò không đổi hình dạng hình học.
- **Độ phân giải CT phụ thuộc kích thước mẫu.** Phần lớn hệ CT và micro-CT thương mại dựa vào phóng đại hình học, nên mẫu phải đặt rất gần nguồn tia. Theo tài liệu giới thiệu kính hiển vi X-ray 3D của một nhà sản xuất, độ phân giải của các hệ này giảm nhanh khi mẫu lớn hơn vài milimet. Mẫu lớn như cả một bo mạch vì vậy khó đạt phân giải cao; nếu phải cắt bớt bo cho nhỏ lại thì đó đã là một bước tác động lên mẫu.
- **CT tốn thời gian và tăng liều.** Tài liệu trên có ví dụ một mẫu nứt bump C4 mất khoảng 4 giờ quét với cách dựng ảnh thông thường (1 giờ với thuật toán dựng ảnh mới của hãng). Với linh kiện nhạy bức xạ, CT là lựa chọn sau cùng chứ không phải mặc định.

## 6. CSAM: kỹ thuật chính để thấy tách lớp và nứt

Siêu âm phản xạ rất mạnh ở khe khí, nên CSAM là cách chính để thấy tách lớp giữa keo đúc và die, giữa keo đúc và die pad hoặc chân, nứt trong keo đúc, và rỗ trong lớp keo dán die. Báo cáo của NASA JPL về tách lớp ở linh kiện đúc nhựa liệt kê đúng các mặt tiếp xúc này: khung chân, mặt die, die pad, tản nhiệt. Nguyên lý đảo pha, cách chọn gate và tần số có trong bài [CSAM](/back-end/csam/).

![X-ray và CSAM thấy những lỗi khác nhau](k2-xray-csam.svg)

Hình trên cho thấy vì sao FA thường làm cả X-ray lẫn CSAM: hai kỹ thuật bổ sung cho nhau chứ không thay nhau được.

Những điều cần nhớ khi đọc ảnh CSAM trong FA:

- **Không thấy gì phía dưới một vùng tách hoàn toàn.** Âm dội lại gần hết ở khe khí, nên các lớp bên dưới bị "che". Với mẫu nhiều lớp, tài liệu hướng dẫn vận hành ở mục 1 khuyên quét từ cả hai mặt.
- **Nước làm khe biến mất.** Đã nói ở mục 1. Nếu ảnh CSAM của mẫu hỏng sạch bất thường so với kỳ vọng (ví dụ mẫu bị nứt thân mà không thấy tách lớp), cần nghĩ tới khả năng nước đã lấp khe.
- **So với mẫu tốt và với chính nó trước đó.** Ảnh CSAM có giá trị nhất khi có ảnh của cùng lô trước khi hàn hoặc trước phép thử độ tin cậy. Nếu không có, ít nhất phải quét mẫu tốt cùng lô với cùng recipe.
- **Lau khô và ghi lại** thời gian mẫu ở trong nước trước khi chuyển sang bước sau, nhất là khi bước sau có hàn lại hoặc gia nhiệt.

## 7. Chọn kỹ thuật theo triệu chứng

| Triệu chứng ban đầu | Làm trước | Thường làm tiếp | Ghi chú |
|---|---|---|---|
| Hở một hoặc vài chân | Curve trace, so với mẫu tốt | TDR để biết đoạn nào; X-ray tìm dây đứt, ball bong | Dây đồng (nhất là trên khung đồng): X-ray có thể không đủ tương phản |
| Ngắn giữa hai chân | Curve trace từng cặp chân | X-ray tìm cầu nối, dây chạm; TDR nếu là substrate nhiều lớp | Nếu chỗ ngắn nằm trên die (ví dụ sau EOS), X-ray thường không thấy |
| Rò nhẹ, vẫn gần trong giới hạn | Curve trace so với vài mẫu tốt | Đo theo nhiệt độ; chuyển sang khoanh vùng trên die | Không quét mạnh tay, dễ làm rò thành ngắn |
| Hỏng sau khi hàn lên bo | Ngoại quan, CSAM | X-ray kiểm mối hàn; curve trace | Nghi hút ẩm: xem lịch sử bảo quản, MSL |
| Hỏng sau phép thử độ tin cậy | Curve trace | CSAM so với ảnh trước phép thử; X-ray | Xem mục "phép thử làm lộ ra" của từng cơ chế trong bài [cơ chế hỏng](/chat-luong/fa-co-che-hong/) |
| Lỗi chức năng, chân bình thường | Phép thử chức năng, dòng nguồn | X-ray, CSAM để loại trừ package; khoanh vùng trên die | Curve trace bình thường không có nghĩa là mẫu tốt |

## 8. Phần dành cho FSE ở hiện trường

Phòng FA thường ở phía khách hoặc hãng chip. Nhưng line đóng gói thường có sẵn máy X-ray và CSAM để kiểm tra trong quá trình, và FSE là người hiểu rõ những máy đó nhất. Khi có hàng hỏng, những việc FSE làm được và nên làm:

**Khi được nhờ soi mẫu hỏng bằng máy trong line:**

- Hỏi rõ ai là người chịu trách nhiệm ca FA, và việc soi bằng máy trong line đã được thống nhất chưa. Mẫu FA là bằng chứng, không phải hàng sản xuất.
- Dùng recipe đang chạy cho sản phẩm đó để ảnh so được với dữ liệu line. Nếu phải đổi recipe (kV, tần số đầu dò, gate), lưu thành recipe riêng và ghi lại mọi thông số.
- Soi kèm ít nhất một mẫu tốt cùng lô, cùng recipe, cùng hướng đặt.
- Đánh dấu hướng chân 1 trên mọi ảnh. Ảnh không có hướng gần như vô dụng khi đối chiếu với curve trace.
- Với CSAM: hạn chế thời gian ngâm nước, lau khô sau khi quét, ghi thời gian ngâm vào nhãn mẫu.
- Với X-ray: hỏi trước mẫu có chứa bộ nhớ đã nạp dữ liệu không, chụp 2D trước, chỉ chụp CT khi cần.

**Khi phải đo nhanh ở line:**

- Đeo dây đeo cổ tay chống tĩnh điện, đặt mẫu trên mặt chống tĩnh điện.
- Không cấp nguồn cho mẫu chỉ để "xem còn chạy không". Một lần cấp nguồn sai có thể biến lỗi rò thành cháy.
- Nếu buộc phải đo thông mạch, ghi lại cách đo (dụng cụ, chân nào với chân nào) để phòng FA biết mẫu đã chịu tác động gì.

**Ảnh giả hay gặp khi soi mẫu FA:**

| Thấy trên ảnh | Có thể là ảnh giả do | Cách phân biệt |
|---|---|---|
| CSAM: đốm tròn đảo pha trên mặt | Bọt khí bám trên bề mặt mẫu | Lắc mẫu, quét lại; bọt đổi vị trí |
| CSAM: vùng tách lớp nhỏ hơn mong đợi | Nước đã lấp khe | Sấy nhẹ rồi quét lại, so sánh |
| X-ray: "dây đứt" ở dây đồng | Tương phản thấp, dây đè lên khung | Nghiêng mẫu, đổi góc; xác nhận bằng curve trace |
| X-ray: cầu nối giữa hai bi | Bóng chồng của linh kiện mặt kia | Nhìn nghiêng hoặc CT |
| Curve trace: đường "hở" ở nhiều chân cùng lúc | Đầu dò không tiếp xúc, chân bị oxy hóa | Kiểm tra đầu dò trên mẫu tốt; đo lại chân tham chiếu |

!!! note "Đọc thêm"
    - [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
    - [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
    - [Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL](/chat-luong/fa-do-tin-cay/)
    - [Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB](/chat-luong/fa-pha-huy/)
    - [Khoanh vùng lỗi trên die: ảnh nhiệt lock-in, phát xạ photon, OBIRCH](/chat-luong/fa-khoanh-vung/)
    - [CSAM – soi rỗ và tách lớp bằng siêu âm](/back-end/csam/) · [X-ray](/back-end/x-ray/)
    - [EMC: bảo quản lạnh, rã đông, floor life](/material/emc/)

## Tài liệu tham khảo

- JEDEC qua GlobalSpec, [JESD22-B101D External Visual (trang mô tả)](https://standards.globalspec.com/std/14507208/jesd22-b101d)
- IEC qua ANSI Webstore, [IEC 60749-3 External visual examination (trang xem trước)](https://webstore.ansi.org/preview-pages/IEC/preview_iec60749-3%7Bed2.0%7Den.pdf)
- EESemi, [Curve Tracing](https://eesemi.com/curvetrace.htm)
- UTAC, [Curve Trace Analysis](https://utacgroup.com/failure-analysis/curve-trace-analysis/)
- Keysight, [Characterize Your Devices in Depth Using Curve Tracers](https://www.keysight.com/blogs/en/tech/educ/2024/curve-tracer)
- Electronic Design, [Identifying EOS and ESD Failures in Semiconductor Devices](https://www.electronicdesign.com/technologies/power/article/21799782/identifying-eos-and-esd-failures-in-semiconductor-devices)
- Tektronix, [TDR Impedance Measurements: A Foundation for Signal Integrity](https://sites.units.it/carrato/didatt/DSE_web/modulo_carrato/doc/other_stuff/tektronix_TDR.pdf)
- J. Y. Liao và cộng sự, ISTFA 2023, [Incorporating Time-Domain Reflectometry in Chip-Level Failure Analysis Workflow: Case Studies](https://teraview.com/wp-content/uploads/2024/02/ISTFA2023_Liao_NVIDIA_paper.pdf)
- C2MI, [Time Domain Reflectometry (TDR)](https://www.c2mi.ca/wp-content/uploads/2017/02/Time-Domain-Reflectometry-TDR_en_0.pdf)
- Advantest, [TS9001 TDR System (catalog, sản phẩm đã ngừng bán)](https://www3.advantest.com/documents/11348/222433/TS9001_Catalog_EN.pdf)
- AnySilicon, [X-Ray Inspection for Semiconductor Package Failure Analysis](https://anysilicon.com/x-ray-inspection-for-semiconductor-package-failure-analysis/)
- CALCE, University of Maryland, [X-Ray Microscopy](https://calce.umd.edu/node/1429)
- K. Heyman, SemiEngineering 05/2023, [3D Structures Challenge Wire Bond Inspection](https://semiengineering.com/3d-structures-challenge-wire-bond-inspection)
- ZEISS, [Basics of ZEISS 3D X-ray Microscopy for Semiconductor Package Analysis](https://www.zeiss.com.sg/content/dam/rms/countries/singapore/apac/electronics-ebook-xrm.pdf)
- NASA JPL, NEPP 2005, [Analysis of Plastic Parts Package Delamination (JPL D-31227)](https://nepp.nasa.gov/DocUploads/A5EF85E4-08E0-47D7-92134336169C72F6/CSAM_FINAL_REPORT.pdf)
- NSWC Crane, SD-18, [Introduction to Sonoscan: Acoustic Microscopy Theory & Operating Procedure (2003)](https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/PDFs/Reports%20&%20Papers/LibraryTM2003Sonoscan.pdf)
