---
title: "Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB"
date: 2026-12-29
tags: [failure analysis, FA, phá hủy, decap, cắt lớp, cross-section, SEM, EDX, FIB, dây đồng, kéo dây, ball shear, FSE]
summary: Sau các bước không phá hủy là lúc mở mẫu ra để chụp bức ảnh bằng chứng. Bài này đi qua decap bằng axit, laser và plasma (và vì sao dây đồng khó hơn dây vàng), kéo dây và cắt ball sau decap, cắt lớp và mài bóng, SEM và đọc phổ EDX cơ bản, cắt FIB tại chỗ. Mỗi kỹ thuật đều kèm các ảnh giả mà chính bước chuẩn bị mẫu tạo ra, và những câu FSE nên hỏi khi nhận báo cáo.
draft: false
---
Các bước [không phá hủy](/chat-luong/fa-khong-pha-huy/) đã cho biết chân nào hỏng, hỏng kiểu gì, và chỗ nghi ngờ nằm ở đâu trong package. Bước tiếp theo là mở mẫu ra để nhìn tận mắt. Từ đây mẫu không quay về trạng thái cũ được nữa. Mỗi lần axit ăn, mỗi lần mài, mỗi lần chùm ion cắt đều xóa đi một phần bằng chứng và có thể để lại dấu vết riêng của nó.

Bài này đi sâu vào bước 5 và 6 trong [bảy bước của một ca FA](/chat-luong/fa-quy-trinh/): mở mẫu và phân tích vật lý. Mục tiêu không phải để FSE tự làm các việc này (phần lớn cần phòng thí nghiệm, tủ hút và người được đào tạo về hóa chất), mà để đọc được báo cáo FA. Muốn đọc được thì phải biết mỗi bức ảnh được tạo ra thế nào, và chỗ nào trong ảnh có thể do chính bước chuẩn bị mẫu sinh ra.

## 1. Ba cách mở mẫu, mỗi cách xóa đi một thứ

![Ba cách mở mẫu và cái mỗi cách xóa đi](p0-ba-duong.svg)

| Cách | Cho thấy | Xóa đi | Hợp với câu hỏi |
|---|---|---|---|
| **Decap** (bóc keo đúc từ phía trên) | Mặt die, dây bond, ball bond, kim loại bị cháy | Keo đúc và mặt tiếp xúc giữa keo với die, dây | Dây đứt ở đâu? Ball có bong không? Die có vết cháy, nứt không? |
| **Cắt lớp** (cắt ngang rồi mài bóng) | IMC, vết nứt trong mối hàn, rỗ, độ dày từng lớp | Mọi thứ nằm ngoài mặt phẳng cắt | Mối hàn nứt tới đâu? IMC dày bao nhiêu? Underfill có rỗ không? |
| **FIB** (cắt cục bộ bằng chùm ion) | Lớp kim loại, via, bump ở cỡ micromet | Một vùng nhỏ, nhưng phải chọn đúng vị trí từ trước | Đúng chỗ điểm nóng trên die có gì? Via này có rỗ không? |

Thứ tự hay gặp là decap trước nếu cần nhìn mặt die và dây, rồi cắt lớp hoặc FIB tại đúng chỗ đã khoanh vùng. Nếu câu hỏi nằm ở mặt tiếp xúc keo/die (tách lớp), decap sẽ xóa luôn câu trả lời; khi đó cắt lớp qua vùng mà [CSAM](/back-end/csam/) đã chỉ ra là lựa chọn hợp lý hơn.

Với package flip chip, mặt die úp xuống substrate. Decap từ phía trên chỉ lộ ra mặt lưng die, không thấy bump. Bump, underfill và mối hàn bump vì vậy thường được xem bằng cắt lớp qua đúng hàng bump nghi ngờ.

## 2. Decap: bóc keo đúc mà không làm hỏng thứ cần xem

### Axit: cách truyền thống, hợp với dây vàng

Cách quen thuộc là nhỏ hoặc phun axit nitric bốc khói (fuming nitric) hoặc axit sulfuric nóng lên mặt package để hòa tan keo đúc. Trang giới thiệu FA của CALCE (Đại học Maryland) mô tả một máy decap tự động dùng axit nitric bốc khói hoặc axit sulfuric để lộ die. Theo trang này, decap đủ chính xác để sau đó đo được lực dây bond và quan sát die bằng quang học. Với dây vàng, cách này cho mặt die sạch và dây còn nguyên.

### Dây đồng: axit nóng ăn luôn dây

Khi line chuyển sang dây đồng, axit trở thành vấn đề. Một white paper của một nhà sản xuất chip về dây đồng ghi rằng công thức decap quen dùng cho dây vàng có thể ăn mạnh dây đồng, làm mất dây hoặc giảm đường kính dây. Công thức cải tiến (kiểm soát nhiệt độ và tỷ lệ axit) giữ pad và dây tốt hơn, nhưng vẫn ăn mất một ít đồng. Điều này ảnh hưởng tới lực kéo dây và kiểu đứt đo được sau đó (mục 3).

Một bài trình bày tại hội thảo NASA NEPP 2016 liệt kê những khó khăn cụ thể:

- Lớp bảo vệ trên bề mặt đồng bị phá và trôi theo mỗi lần rửa. Vì vậy không nên rửa mẫu giữa chừng, chỉ rửa khi decap đã xong.
- Axit ăn vùng giữa die nhanh hơn vùng mép. Muốn lộ được đầu dây bên khung chân (stitch bond) thì phải để axit lâu, và chính thời gian đó làm hỏng dây.
- Dây mảnh khó decap: theo bài, dây dưới khoảng 1,25 mil cho kết quả kém, dây khoảng 0,8 mil chỉ chịu được một lần tiếp xúc axit trước khi mỏng đi quá nhiều.

### Laser trước, axit sau

Cách các phòng FA hay dùng cho dây đồng là kết hợp. Bài NASA NEPP mô tả ba bước:

1. Dùng ảnh X-ray để biết vị trí die và dây. Laser bóc keo theo từng lớp tới cách mặt die khoảng 3–8 mil, dừng ngay trên đỉnh ball bond, để lộ phần vòng dây.
2. Làm nóng mẫu trên bếp nhiệt 130 °C khoảng 1 phút, nhỏ hỗn hợp axit nitric bốc khói và sulfuric tỷ lệ 1:1 lên vùng die, để axit ăn khoảng 30 giây rồi mới rửa. Bước này lộ mặt die và ball bond.
3. Laser tiếp phần keo ở vùng khung chân mà axit chưa tới, để lộ stitch bond.

![Decap package dây đồng theo ba bước laser, axit, laser](p1-decap-cu.svg)

Bài cũng nêu các rủi ro: công suất laser thấp để lại gò keo trên vùng rộng, công suất cao thì làm nóng dây và có thể làm dây cháy hoặc yếu đi; laser đi quá sát die làm chảy lớp kim loại trên die. Thông số phải chỉnh theo từng mẫu, kể cả giữa các mẫu cùng lô. Các con số trên là ví dụ đã công bố cho một loại mẫu, không phải công thức chung.

### Các hướng khác: điện phân, plasma

- **Axit có phân cực điện.** Một bài tại hội nghị HiTEC 2016 (IMAPS) dùng hỗn hợp nitric bốc khói và sulfuric tỷ lệ 3:1 ở 60 °C, đồng thời nối dây đồng làm anode với điện áp tối đa 16 V để bảo vệ dây. Bài ghi nhận: nitric đơn thuần ăn đồng; sulfuric đậm đặc ít ăn đồng nhưng ăn pad nhôm, có thể làm ball bị nhấc khỏi pad; đồng bị ăn mạnh khi trên 100 °C. Sau decap, diện tích dây bị rỗ khoảng 15% ở một mẫu TQFP 64 chân và khoảng 7% ở một mẫu QFN 48 chân.
- **Plasma.** Plasma oxy pha khí chứa flo bóc keo mà ít tác động tới kim loại. Một luận án tiến sĩ ở TU Delft (2014) phát triển hệ plasma vi sóng ở áp suất khí quyển với khí Ar/O2/CF4. Theo tóm tắt luận án, hệ này nhanh hơn ít nhất 20 lần so với máy plasma thông thường và giữ chi tiết bề mặt dây đồng tốt hơn axit. Điểm yếu chung của plasma là chậm với khối keo lớn. Bài HiTEC nói trên cũng ghi plasma vi sóng còn để lại cặn silica (chất độn của keo đúc).

### Sau decap: đo lại điện trước khi làm gì tiếp

Bài [quy trình FA](/chat-luong/fa-quy-trinh/) đã nêu: sau decap nên đo lại curve trace. Nếu kiểu lỗi thay đổi (chân hở thành bình thường, hoặc ngược lại), có thể chính việc decap đã tác động tới chỗ hỏng, hoặc chỗ hỏng nằm trong lớp keo vừa bị gỡ. Ví dụ: dây chạm nhau qua keo, cầu dẫn điện do nhiễm bẩn ion trên mặt keo. Báo cáo FA nên ghi rõ kết quả đo trước và sau decap.

## 3. Kéo dây và cắt ball sau decap

Decap lộ đủ dây thì có thể kéo dây (wire pull) và cắt ball (ball shear) trực tiếp trên mẫu hỏng, rồi so với mẫu tốt decap cùng cách. Hai phép thử này trả lời câu hỏi mối bond ban đầu có tốt không. Câu hỏi này quan trọng khi nghi [liên kim Au–Al hoặc ăn mòn mối bond](/chat-luong/fa-co-che-hong/), hoặc khi mẫu hỏng sau [HTSL](/chat-luong/fa-do-tin-cay/).

Đọc kết quả kéo dây và cắt ball sau decap cần nhớ:

- **Decap đã làm thay đổi dây.** White paper về dây đồng ở mục 2 ghi rằng đồng bị ăn mất trong decap làm thay đổi lực kéo và kiểu đứt. Vì vậy so mẫu hỏng với mẫu tốt decap cùng công thức, không so với giới hạn kéo dây lúc sản xuất.
- **Dây đồng đứt khác dây vàng.** Cùng white paper ghi: dây đồng có khi đứt xa cổ ball hơn dây vàng, và bị kéo dài ở chỗ móc kéo do độ giãn dài khi đứt cao hơn (7–15% so với 2–6% của vàng). Khi cắt ball đồng, vết cắt có khi đi xuyên qua pad nhôm vì lớp IMC Cu–Al mỏng mà bền, ball đồng lại cứng.
- **Ball nhấc khỏi pad chưa chắc là lỗi bond.** Nếu axit (nhất là sulfuric) đã ăn vào pad nhôm, ball có thể nhấc ra vì pad bị ăn chứ không phải vì mối bond yếu. Mẫu tốt decap cùng cách là cách duy nhất để phân biệt.
- **Lớp IMC của dây đồng khó thấy.** Theo white paper trên, ngay sau khi bond, lớp Cu–Al chưa thấy rõ ở độ phóng đại thấp, trong khi lớp Au–Al của dây vàng dày cỡ 1–2 µm thấy rõ. Muốn đánh giá IMC của dây đồng thường phải cắt lớp và soi SEM ở độ phóng đại cao.

## 4. Cắt lớp và mài bóng

Cắt lớp (cross-section) là cách chính để nhìn bên trong mối hàn, bump, lớp keo dán die và underfill. Các bước cơ bản:

1. **Cắt thô** mẫu ra khỏi bo hoặc strip, cách xa mặt cần xem một khoảng để vết cắt không chạm tới.
2. **Đúc mẫu vào nhựa.** Application note về vi điện tử của một nhà sản xuất máy mài mẫu khuyên luôn đúc nguội (đúc nóng có ép không phù hợp). Không nên dùng nhựa đóng rắn ở nhiệt độ cao vì nhiệt ảnh hưởng tới thiếc hàn và polymer, còn nhựa co ngót có thể làm nứt silicon. Khi cần lấp đầy khe và rỗ thì hút chân không cho nhựa thấm vào. Nhựa có chất nhuộm huỳnh quang giúp thấy rõ vết nứt và rỗ dưới kính hiển vi.
3. **Mài thô** bằng giấy SiC tới gần mặt cần xem, rồi **mài tinh** bằng kim cương (application note trên dùng các bước 9, 3, 1 µm).
4. **Đánh bóng cuối** bằng silica dạng keo (hạt 0,02–0,04 µm), làm ngắn để không tạo mặt lồi lõm giữa vật liệu cứng và mềm.
5. **Tùy chọn: mài bằng chùm ion argon rộng** (ion milling). Theo trang giới thiệu của C2MI, chùm ion rộng 1–2 mm gỡ được lớp kim loại mềm bị kéo lê do mài cơ học, xóa vết xước và làm hiện rõ hạt tinh thể.

Muốn dừng đúng ở hàng bi hay hàng bump cần xem, các phòng FA dùng đồ gá căn chỉnh hoặc định vị bằng X-ray. Application note trên mô tả một hệ dừng mài thô cách mục tiêu khoảng 35 µm, mài tinh tới khoảng 15 µm, rồi hai bước đánh bóng tới đúng mặt phẳng mục tiêu. Toàn bộ quy trình kể cả cắt mất khoảng 45–60 phút.

### Ảnh giả do cắt lớp

![Các bước cắt lớp và ảnh giả hay gặp](p2-cat-lop.svg)

Package là tổ hợp vật liệu rất khác nhau: silicon giòn, thiếc mềm, đồng dẻo, keo đúc chứa hạt độn silica. Mỗi loại phản ứng khác nhau với cùng một bước mài, nên dễ sinh ra ảnh giả:

| Thấy trên ảnh | Có thể do chuẩn bị mẫu | Cách kiểm tra |
|---|---|---|
| Mối hàn liền, không thấy vết nứt dù điện đo hở | Kim loại mềm bị kéo lê khi đánh bóng, lấp mất khe nứt | Đánh bóng lại ngắn, ăn mòn nhẹ, hoặc ion milling rồi soi lại |
| Vết nứt hoặc mẻ ở mép die, mép substrate | Do cắt, mài thô bằng hạt thô, hoặc nhựa đúc co ngót | Nứt thật thường có keo hoặc nhựa đúc lấp vào; so với mẫu tốt cắt cùng cách |
| Đốm lạ trong thiếc, EDX ra Si hoặc C | Hạt mài SiC hoặc kim cương kẹt trong kim loại mềm | Kéo dài bước đánh bóng kim cương cho tới khi hết hạt kẹt (application note trên) |
| Lớp IMC trông dày hoặc mỏng khác thường, mép tròn | Mặt lồi lõm do vật liệu cứng mềm mòn khác nhau, mép bị bo tròn | Đánh bóng silica ngắn; đo ở nhiều vị trí; dùng ion milling |
| Khe hở giữa die và keo, giữa bump và underfill | Nhựa đúc không lấp đầy, mép bị mài vỡ, hoặc tách lớp thật | Đối chiếu với ảnh CSAM trước khi cắt; mẫu có hút chân không không |
| Bề mặt kim loại sậm màu, ranh giới quá đậm | Ăn mòn quá tay khi đánh bóng có thêm chất oxy hóa (application note trên nhắc kiểm tra sau 30 giây rồi mới kéo dài dần) | Đánh bóng lại và ăn mòn ngắn hơn |

## 5. SEM: tín hiệu nào cho thấy cái gì

Kính hiển vi điện tử quét (SEM) quét một chùm điện tử trên mặt mẫu và ghi lại các tín hiệu phát ra. Hai tín hiệu dùng nhiều nhất trong FA:

- **Điện tử thứ cấp (SE):** phát ra từ sát bề mặt, cho ảnh địa hình. Trang giới thiệu kỹ thuật SEM của Đại học Gothenburg ghi rằng tín hiệu SE phụ thuộc địa hình, thường mạnh hơn ở mép. Dùng SE để xem vết nứt, bề mặt vỡ, vết cháy kim loại sau EOS, hình dạng ball bond.
- **Điện tử tán xạ ngược (BSE):** cho tương phản theo nguyên tử số; vùng nguyên tố nặng sáng hơn. Trên mặt cắt mối hàn, BSE tách được thiếc, đồng, các pha IMC và vùng giàu chì (nếu có) mà ảnh SE gần như phẳng màu.

Điện áp gia tốc quyết định chùm điện tử đi sâu bao nhiêu. Trang hướng dẫn về điện áp chùm điện tử SEM của một nhà sản xuất kính hiển vi có ví dụ một bi thiếc chụp BSE: ở 5 kV thấy rõ lớp nhiễm bẩn carbon trên bề mặt, ở 15 kV thấy bề mặt thiếc bên dưới. Điện áp thấp cho chi tiết bề mặt, điện áp cao nhìn xuyên sâu hơn. Polymer như keo đúc, underfill có thể bị chùm điện tử làm hỏng. Vật liệu cách điện còn bị tích điện nếu không phủ lớp dẫn điện mỏng.

## 6. EDX: đọc phổ cơ bản và những cái bẫy

EDX (cũng viết EDS) đo tia X đặc trưng phát ra khi chùm điện tử đập vào mẫu. Mỗi nguyên tố có các đỉnh ở năng lượng riêng, nên phổ cho biết vùng đó có những nguyên tố gì. Trong FA package, EDX hay dùng để tìm clo, lưu huỳnh tại chỗ ăn mòn, xác định thành phần dị vật, và nhận diện các pha IMC.

![SEM/EDX: vùng phát tín hiệu và một phổ minh họa](p3-sem-edx.svg)

Năm điều cần nhớ khi đọc kết quả EDX, theo tài liệu đào tạo EDS của MyScope (Microscopy Australia) và trang hướng dẫn điện áp ở mục 5:

1. **Vùng phát tia X lớn hơn điểm chùm rất nhiều.** Với mẫu khối trong SEM, độ phân giải không gian của EDX cỡ vài micromet. Muốn phân tích điểm, hạt nên lớn hơn khoảng 2 µm. Một hạt dị vật 0,5 µm trên nền đồng sẽ cho phổ lẫn rất nhiều đồng. Không được đọc phổ đó là "hạt chứa đồng".
2. **Điện áp phải đủ cao cho nguyên tố cần tìm.** MyScope khuyên tỷ số giữa điện áp chùm và năng lượng kích thích của vạch phổ ít nhất là 2, tối ưu khoảng 2,7. Trang hướng dẫn kia gợi ý 10–20 kV là mức cân bằng. Điện áp cao thì vùng phát tia lớn, lẫn tín hiệu giữa các lớp mỏng.
3. **Có những đỉnh trùng nhau.** MyScope nêu ví dụ đỉnh K của lưu huỳnh, đỉnh L của molypden và đỉnh M của chì đều nằm ở khoảng 2,3 keV. Trên mối hàn có chì, "thấy lưu huỳnh" có thể chỉ là chì. Phần mềm tự gán tên đỉnh cũng có thể gán sai, nên kiểm tra các vạch khác của cùng nguyên tố.
4. **Giới hạn phát hiện cỡ 0,1% khối lượng.** MyScope ghi giới hạn phát hiện điển hình khoảng 0,1% khối lượng (0,1–0,5% trong SEM). Clo ở mức vết, đủ gây ăn mòn dây đồng, có thể không hiện lên phổ. Không thấy clo không có nghĩa là không có clo. Nguyên tố nhẹ (nguyên tử số dưới 11, tức nhẹ hơn natri) không được phân tích thường quy.
5. **Có những nguyên tố do chính quá trình chuẩn bị mẫu đưa vào.** Carbon từ nhựa đúc mẫu và lớp phủ carbon (mẫu phủ carbon thì không phân tích được carbon). Si, C từ hạt mài SiC hoặc kim cương kẹt lại. Gali từ FIB (mục 7). Lưu huỳnh có thể còn sót từ axit sulfuric dùng khi decap nếu rửa không sạch. Đây là suy luận từ hóa chất được dùng, nên cần so với mẫu tốt chuẩn bị cùng cách.

Kết quả định lượng (phần trăm nguyên tố) chỉ đáng tin trên mặt phẳng, đã đánh bóng, đồng nhất. MyScope ghi rằng trên mặt nhám, tia X có thể bị hấp thụ hoặc không thoát ra được. Trên bề mặt gồ ghề sau decap, EDX chỉ nên dùng để biết có hay không có một nguyên tố.

## 7. FIB: cắt đúng chỗ ở cỡ micromet

FIB (focused ion beam, chùm ion hội tụ) dùng chùm ion để bóc vật liệu tại đúng chỗ, thay cho mài cơ học. Phần lớn máy FIB dùng nguồn ion gali từ kim loại lỏng. Theo trang giới thiệu FIB của Đại học Plymouth, điện áp 0,5–30 kV, dòng chùm tới 100 nA. Máy FIB thường đi kèm SEM trong cùng buồng (dual beam): ion cắt, điện tử chụp ảnh mặt cắt mà không cần lấy mẫu ra.

![Các bước cắt FIB tại chỗ và ảnh giả](p4-fib.svg)

Các bước cắt mặt cắt FIB:

1. **Phủ lớp bảo vệ** (thường là platin) lên vùng cần cắt bằng hệ phun khí. Theo trang FIB của Fraunhofer IISB, lớp này chống bo tròn mép mặt cắt. Trang của Đại học Plymouth ghi thêm lớp platin giúp giảm hiện tượng curtaining.
2. **Đào rãnh thô** bằng dòng ion lớn, thường dạng bậc thang để SEM nhìn được vào mặt cắt.
3. **Đánh tinh mặt cắt** bằng dòng nhỏ hơn, đúng vị trí đã khoanh vùng trước đó bằng X-ray, TDR hoặc ảnh điểm nóng.
4. **Nghiêng mẫu, chụp SEM** mặt cắt và làm EDX tại chỗ nếu cần.

Ngoài mặt cắt, FIB còn dùng để chuẩn bị lát mỏng cho kính hiển vi điện tử truyền qua (TEM). Fraunhofer IISB ghi độ dày lát dưới 90 nm.

**FIB plasma (xenon)** dùng nguồn ion xenon thay cho gali. Một bài trên tạp chí EDFA (2016) ghi tốc độ cắt nhanh hơn chùm gali khoảng 20–100 lần. Vì vậy FIB plasma cắt được các khối lớn như qua TSV, bump, nhiều lớp substrate. Fraunhofer IISB dùng nó cho các vùng sâu tới vài trăm micromet. FIB gali hợp với vùng nhỏ cần độ chính xác cao trên die.

Ảnh giả do FIB, theo một bài của một nhà sản xuất đầu dò EDX và các trang ở trên:

- **Curtaining:** các vạch dọc trên mặt cắt khi vật liệu cứng mềm xen kẽ hoặc bề mặt không phẳng. Vạch này dễ bị đọc nhầm là vết nứt hoặc khe. Lớp bảo vệ, giảm dòng chùm hoặc đổi hướng cắt giúp hạn chế.
- **Gali cấy vào mẫu và lắng lại:** gali tập trung nhiều ở đáy mặt cắt, và hiện trên bản đồ EDX ở chỗ vật liệu không hề có gali.
- **Lớp bề mặt bị vô định hình hóa** khi đánh bóng ở điện áp cao. Bước đánh bóng cuối ở điện áp thấp giúp giảm. Điều này quan trọng khi cần phân tích cấu trúc tinh thể.
- **Vật liệu bị cắt đi tại đúng chỗ cần xem.** FIB cắt nhầm vài micromet là mất luôn chi tiết. Vì vậy FIB luôn đứng sau bước khoanh vùng chứ không thay được bước đó.

## 8. Bảng tổng hợp: ảnh giả từ chuẩn bị mẫu

| Bước | Ảnh giả | Dễ bị đọc nhầm thành | Câu nên hỏi |
|---|---|---|---|
| Decap axit | Dây đồng mỏng đi, rỗ; pad nhôm bị ăn | Ăn mòn trong quá trình dùng; mối bond yếu | Decap bằng gì, nhiệt độ, thời gian? Mẫu tốt decap cùng cách trông thế nào? |
| Decap laser | Dây cháy, kim loại trên die chảy | Hỏng do EOS | Laser đi sát die tới đâu? Vết chảy có ở mẫu tốt không? |
| Decap nói chung | Lỗi điện thay đổi sau khi mở | Mất dấu lỗi; "không tìm thấy lỗi" | Có đo curve trace trước và sau decap không? |
| Cắt lớp | Kim loại bị kéo lê, hạt mài kẹt, mẻ mép | Không có nứt; dị vật; nứt do quá trình | Có đánh bóng cuối hoặc ion milling không? Nứt có nhựa đúc lấp vào không? |
| SEM | Nhiễm bẩn carbon, tích điện, polymer bị hỏng | Lớp màng lạ; vết cháy | Chụp ở mấy kV? Có phủ dẫn điện không? |
| EDX | Đỉnh trùng, tín hiệu nền, C/Si/Ga/S do chuẩn bị mẫu | Nhiễm bẩn lưu huỳnh, dị vật lạ | Hạt có lớn hơn vùng phát tia X không? Đã kiểm tra vạch khác chưa? Mẫu tốt có cùng đỉnh không? |
| FIB | Curtaining, gali, lớp vô định hình | Vết nứt, khe; nhiễm gali | Có lớp bảo vệ không? Gali ở đáy mặt cắt hay ở khắp nơi? |

Điểm chung của cả bảng: **mẫu đối chứng chuẩn bị cùng cách**. Một bức ảnh SEM đẹp về mẫu hỏng chỉ có ý nghĩa khi đặt cạnh ảnh mẫu tốt đi qua đúng các bước decap, mài, phủ, cắt như vậy.

## 9. Phần dành cho FSE ở hiện trường

FSE thường không trực tiếp decap hay cắt lớp. Axit nitric bốc khói và axit sulfuric nóng cần tủ hút, đồ bảo hộ và người được đào tạo, không làm ở line. Phần việc của FSE nằm ở hai đầu: chuẩn bị thông tin để phòng FA mở mẫu đúng chỗ, và đọc báo cáo để biết kết luận có nối được về máy hay không.

**Trước khi gửi mẫu đi phá hủy, cung cấp cho phòng FA:**

- Vật liệu dây (vàng hay đồng, có phủ palladium không) và đường kính dây, để chọn cách decap.
- Cấu trúc package: dây bond hay flip chip, có underfill không, loại keo đúc (thông tin công khai từ datasheet hoặc bảng vật tư mà khách cho phép chia sẻ).
- Ảnh X-ray và CSAM đã chụp, có đánh dấu hướng chân 1 và vị trí nghi ngờ. Đây là cơ sở để chọn mặt phẳng cắt hoặc vị trí FIB.
- Mẫu tốt cùng lô, đủ số lượng để phòng FA làm đối chứng cho từng bước phá hủy.
- Lịch sử mẫu: đã qua reflow mấy lần, đã ngâm nước khi CSAM chưa, đã được đo điện thế nào.

**Khi đọc báo cáo FA có phần phá hủy, kiểm tra:**

- Có ảnh mẫu tốt chuẩn bị cùng cách không, và có ghi phương pháp decap, mài, phủ không.
- Kết luận "ăn mòn" có dựa trên EDX thấy clo hoặc lưu huỳnh không, và có loại trừ đỉnh trùng (lưu huỳnh với chì) và nguồn từ axit decap không.
- Kết luận "nứt" có ảnh từ hai hướng hoặc hai mặt cắt không, có loại trừ curtaining và kim loại bị kéo lê không.
- Ball nhấc, dây đứt sau decap có được so với mẫu tốt decap cùng công thức không.
- Vị trí cắt có khớp với vị trí mà X-ray, CSAM, TDR đã chỉ ra không.

**Nối kết luận vật lý về máy trong line:**

| Báo cáo thấy | Kiểm tra ở máy nào trong line | Dữ liệu nên lấy |
|---|---|---|
| IMC mối hàn dày bất thường, nhiều pha | [Reflow Oven](/back-end/reflow-oven/) | Profile đo thực tế của lô đó, số lần reflow |
| Rỗ hoặc khe trong underfill | [Underfill Dispenser](/back-end/underfill-dispenser/), [Underfill và epoxy](/material/underfill-epoxy/) | Lượng keo, nhiệt độ đế, thời gian chờ, hạn dùng keo |
| Bump hàn lệch, hở một phía | [Flip Chip Mounter](/back-end/flip-chip-mounter/) | Lực đặt, độ chính xác đặt, độ phẳng substrate |
| Nứt die từ mặt lưng hoặc mép | [Back Grinding](/back-end/back-grinding/), [Dicing](/back-end/dicing/), [Die Bonder](/back-end/die-bonder/) | Độ dày, chipping, lực kim đẩy |
| Tách lớp keo đúc, keo có rỗ | [Molding](/back-end/molding/), [EMC](/material/emc/) | Thông số đúc, thời gian rã đông, floor life của EMC |
| Cặn trên bề mặt, EDX thấy halogen | [Deflux](/back-end/deflux/), [Kem hàn và flux](/material/kem-han-flux/) | Nồng độ, nhiệt độ nước rửa, chất lượng nước |

Khi kết luận chỉ về một máy, câu hỏi tiếp theo là: lỗi này có lặp lại trên mẫu khác cùng lô, cùng máy không. Một mặt cắt chỉ là một mặt phẳng trong một unit. Kết luận chắc chắn hơn khi có thêm mẫu, hoặc khi [tái tạo được lỗi](/chat-luong/fa-quy-trinh/) bằng cách chạy lại điều kiện nghi ngờ.

!!! note "Đọc thêm"
    - [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
    - [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
    - [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
    - [Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL](/chat-luong/fa-do-tin-cay/)
    - [Khoanh vùng lỗi trên die: ảnh nhiệt lock-in, phát xạ photon, OBIRCH](/chat-luong/fa-khoanh-vung/)
    - [Tư duy 8D](/ghi-chep/tu-duy-8d/) · [CSAM](/back-end/csam/) · [X-ray](/back-end/x-ray/)

## Tài liệu tham khảo

- CALCE, University of Maryland, [Failure Analysis – Decapsulation](https://web.calce.umd.edu/TSFA/decap.htm)
- NASA NEPP Electronics Technology Workshop 2016, [Experiences with Decapsulation of Copper Bond Wire Devices using Laser Ablation](https://nepp.nasa.gov/workshops/etw2016/talks/13MON/20160613-1430-Devaney-TrevsNEPP2016.pdf)
- B. Manoharan, C. Patel, P. McCluskey, HiTEC 2016 (IMAPS), [Decapsulation of Plastic Encapsulated Microelectronics with Copper Wire Bonds](https://imapsource.org/article/67714-decapsulation-of-plastic-encapsulated-microelectronics-with-copper-wire-bonds.pdf)
- J. Tang, luận án TU Delft 2014, [MIP Plasma Decapsulation of Copper-wired Semiconductor Devices for Failure Analysis](https://repository.tudelft.nl/record/uuid:1069e3a0-90bc-46e3-8727-69d96107cc61)
- S. Lee, T. Uehling, L. Higgins III, white paper 04/2011 (lưu trên trang NXP), [Freescale Copper Wire – Analysis, Results and Implementation](https://nxp.com/docs/en/white-paper/MCCUWIREWP.pdf)
- Struers, [Application Note: Microelectronics](https://www.struers.com/-/media/Library/Brochures/English/Application-Note-Microelectronics.pdf)
- Wikipedia, [Cross section (electronics)](https://en.wikipedia.org/wiki/Cross_section_(electronics))
- C2MI, [Ion Milling](https://www.c2mi.ca/wp-content/uploads/2017/02/Ion-Milling_EN_0.pdf)
- University of Gothenburg, Centre for Cellular Imaging, [SEM Imaging Techniques](https://www.gu.se/en/core-facilities/core-facilities-research-infrastructures/centre-for-cellular-imaging/our-services/electron-microscopy/sem-imaging-techniques)
- Thermo Fisher Scientific, [SEM electron beams](https://www.thermofisher.com/kr/ko/home/materials-science/learning-center/applications/sem-technology-electron-beam-voltage.html)
- Microscopy Australia, MyScope, [MyScope EDS](https://myscope.training/pdf/MyScope_EDS.pdf)
- University of Plymouth, Plymouth Electron Microscopy Centre, [Focused Ion Beam](https://plymouth.ac.uk/facilities/plymouth-electron-microscopy-centre/techniques/focused-ion-beam)
- Fraunhofer IISB, [Focused Ion Beam](https://www.iisb.fraunhofer.de/en/research_areas/semiconductor_devices/fib.html)
- Oxford Instruments, [The effects of Ga FIB milling on analysis](https://oxinst.com/blogs/the-effects-of-ga-fib-milling-on-analysis)
- S. Madala, EDFA Vol. 18 No. 1 (02/2016), [Plasma FIB Provides Vital Delayering and Site-Specific Failure Analysis Capabilities for Larger-Scale Structures](https://static.asminternational.org/EDFA/201602/files/assets/basic-html/page-30.html)
