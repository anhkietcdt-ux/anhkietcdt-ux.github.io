---
title: "5S và TPM cho người làm máy"
date: 2027-01-01
tags: [5S, TPM, bảo trì tự quản, lean, bảo trì, OEE, FSE]
summary: Với người vận hành, 5S thường là lịch dọn dẹp và một buổi audit. Với người làm máy, 5S và TPM là cách nhà máy phát hiện bất thường trước khi nó thành một lần hỏng. Bài này đi qua 5S theo góc nhìn quanh máy, vì sao lau máy cũng là kiểm máy, bảy loại bất thường cần gắn thẻ, tám trụ của TPM, bảy bước bảo trì tự quản, ranh giới việc giữa người vận hành, bảo trì nhà máy và FSE, hai nghiên cứu công khai ở nhà máy bán dẫn, và checklist cho FSE.
draft: false
---
FSE thường gặp máy vào lúc tệ nhất: máy đã dừng, alarm đã báo, line đang chờ. Nhiều lần hỏng như vậy đã để lại dấu hiệu từ trước: một vệt dầu mỗi ca một rộng ra, một bulông lỏng dần, một cảm biến bám bụi làm máy dừng ngắn vài lần mỗi ngày. Người đứng cạnh máy tám tiếng mỗi ca có cơ hội thấy những dấu hiệu đó sớm hơn bất kỳ ai, nếu họ biết nhìn vào đâu và biết báo cho ai.

**5S** và **TPM** (Total Productive Maintenance, bảo trì năng suất toàn diện) là hai công cụ nhà máy dùng để biến cơ hội đó thành việc có hệ thống. FSE không chạy chương trình TPM của khách, nhưng gặp nó ở nhiều chỗ: lúc làm PM, lúc đào tạo người vận hành, lúc nhận một tờ thẻ bất thường dán trên máy, lúc khách hỏi "việc này người vận hành tự làm được không".

Bài này tóm ý từ các nguồn công khai. Cách tính OEE và sáu loại thất thoát đã có ở bài [Một giờ dừng máy tốn bao nhiêu?](/kinh-te/gio-dung-may/), ở đây không nhắc lại. Các ví dụ trên máy là **ví dụ minh họa**; quy trình an toàn và phân quyền của từng nhà máy mới là căn cứ cuối cùng.

## 1. 5S nhìn từ phía máy

![Năm bậc của 5S](t0-5s-bac.svg)

Lean Enterprise Institute mô tả 5S là năm việc liên quan tới nhau và gắn nó với **quản lý trực quan**: nơi làm việc mà nhìn vào là biết cái gì bình thường, cái gì không. Tên tiếng Việt dưới đây là cách gọi hay gặp ở các nhà máy trong nước.

| Bước | Nghĩa | Quanh một máy ở line back-end (minh họa) |
|---|---|---|
| **Seiri** – Sàng lọc | Tách thứ cần với thứ không cần, bỏ thứ không cần | Nozzle, lưỡi cắt, stencil đã hết dùng, linh kiện tháo ra từ lần sửa trước còn để trên nóc máy |
| **Seiton** – Sắp xếp | Mỗi thứ một chỗ, đúng chỗ, dễ lấy | Kệ phụ tùng có nhãn; bảng bóng dụng cụ (shadow board) cạnh máy; vật tư hay dùng để gần, ít dùng để xa |
| **Seiso** – Sạch sẽ | Lau chùi, và giữ sạch hằng ngày | Lau ray, cửa kính, khay hứng; quan trọng hơn: nhìn trong lúc lau (mục 2) |
| **Seiketsu** – Săn sóc | Biến ba bước đầu thành chuẩn | Checklist theo ca, ảnh "máy ở trạng thái đúng", người phụ trách từng khu |
| **Shitsuke** – Sẵn sàng | Giữ thành thói quen | Audit định kỳ, người quản lý đi xem tại máy |

Vài điều đáng biết:

- **Sàng lọc phải làm trước.** EPA (Cơ quan Bảo vệ Môi trường Mỹ) nhấn mạnh thứ tự này: chưa bỏ được thứ thừa thì sắp xếp chỉ là xếp gọn đống đồ thừa. Kỹ thuật phổ biến là **thẻ đỏ**: mọi vật không chắc cần thì gắn thẻ đỏ, đưa về một khu chờ, sau một thời gian ai không đòi thì xử lý.
- **Bước khó nhất là bước cuối.** EPA gọi Shitsuke là trụ khó nhất; không có nó, kết quả của bốn bước trước không giữ được lâu. Một giáo trình mở về Lean Six Sigma của Đại học Cleveland State nêu ba khó khăn hay làm 5S chững lại: người làm không muốn thay đổi, khó giữ đà sau đợt phát động, và hạn chế nguồn lực (thời gian, ngân sách, người).
- **Có nơi thêm S thứ sáu là an toàn**, có nơi bớt đi một S. Theo Lean Enterprise Institute, Toyota truyền thống dùng bốn S, vì các buổi audit định kỳ công việc chuẩn đã làm thay phần "duy trì".
- **5S cũng có mặt trái.** EPA lưu ý: lau rửa và sơn kẻ thường xuyên có thể làm tăng lượng dung môi, hóa chất và chất thải; đợt dọn đầu tiên tạo ra một lượng rác lớn, có thể có rác nguy hại. Ở phòng sạch còn thêm một điều: chính việc lau có thể sinh hạt và để lại cặn, nên chỉ dùng khăn, dung môi và cách lau mà nhà máy đã cho phép cho khu đó.

## 2. Lau máy là kiểm máy

Bước **Seiso** là chỗ 5S nối với bảo trì. EPA mô tả mục đích của lau chùi kỹ là để người làm **thấy được rò rỉ, rung và lệch**. Một máy được lau sạch thì một giọt dầu mới, một vết mài mới, một mẩu nhựa vỡ sẽ hiện ra ngay. Trên một máy phủ bụi, chúng lẫn vào nền.

![Bảy loại bất thường cần gắn thẻ khi lau máy](t1-bay-loai-bat-thuong.svg)

Một hướng dẫn về bảo trì tự quản đăng trên tạp chí Reliable liệt kê **bảy loại bất thường** người vận hành nên ghi nhận khi lau và kiểm:

| Loại | Ví dụ quanh máy (minh họa) | Thường ai xử lý |
|---|---|---|
| Lỗi nhỏ | Bulông lỏng, đai có vết nứt, tiếng kêu lạ ở trục | Bảo trì nhà máy; vượt khả năng thì FSE |
| Điều kiện cơ bản chưa đủ | Thiếu chất bôi trơn, cảm biến bẩn, bộ lọc chưa thay | Người vận hành nếu nằm trong chuẩn, không thì bảo trì |
| Chỗ khó tiếp cận | Đồng hồ áp suất phải với qua phần chuyển động mới đọc được | Bảo trì, kỹ thuật; có khi cần hãng |
| Nguồn gây bẩn | Vệt dầu hay bụi xuất hiện lại sau mỗi ca dù đã lau | Bảo trì tìm nguồn; nguồn ở thiết kế thì phản hồi hãng |
| Nguồn gây lỗi chất lượng | Ray dẫn mòn làm strip lệch, nozzle mẻ | Bảo trì, kỹ sư quy trình |
| Vật không cần | Dụng cụ, ốc vít, linh kiện cũ để quên trong máy | Người vận hành |
| Chỗ không an toàn | Ống khí rò, nắp che không đóng được, dây điện trầy vỏ | Dừng và báo ngay theo quy trình an toàn |

Mỗi phát hiện được **gắn thẻ tại chỗ và ghi vào sổ**, và để mở cho tới khi người chịu trách nhiệm đóng nó. Hướng dẫn trên còn khuyên tách rõ thẻ "đã nhận, đang theo dõi" với thẻ "đã sửa và đã xác nhận". Các nhà máy gọi loại thẻ này bằng nhiều tên (thẻ bất thường, F-tag, thẻ đỏ/trắng theo người xử lý); ý chính giống nhau.

Riêng hai loại **nguồn gây bẩn** và **chỗ khó tiếp cận** đáng để FSE để ý nhất. Chúng là lý do khiến việc lau và kiểm tốn thời gian và không giữ được lâu. Cùng hướng dẫn đó gợi ý: khi một vệt bẩn quay lại mỗi ca, hỏi nó bắt đầu từ đâu và nối bản ghi lau chùi với một yêu cầu sửa, thay vì cứ lau mãi.

## 3. TPM: bảo trì không chỉ là việc của bảo trì

Theo Lean Enterprise Institute, TPM bắt nguồn từ Denso trong tập đoàn Toyota ở Nhật. Chữ "total" có ba nghĩa:

1. **Mọi người cùng tham gia**, không chỉ đội bảo trì. Người vận hành làm các việc thường ngày như bôi trơn, lau, siết, kiểm tra.
2. **Năng suất toàn phần của thiết bị**, nhắm vào sáu loại thất thoát lớn (dừng hỏng, đổi model, dừng ngắn, chạy chậm, phế phẩm, làm lại).
3. **Cả vòng đời của máy**: cách bảo trì thay đổi theo chặng đời mà máy đang ở (mới lắp, chạy ổn định, đã cũ).

EPA mô tả đích cuối của TPM là **không hỏng máy và không lỗi sản phẩm**, và nêu kỳ vọng hiệu suất thiết bị tăng khoảng 15–25% trong ba năm đầu áp dụng. Đó là mức kỳ vọng EPA dẫn ra, không phải kết quả đảm bảo; số đo được ở từng nhà máy khác nhau nhiều (mục 6).

Danh sách thất thoát cũng khác nhau theo nguồn: EPA gộp phế phẩm và làm lại thành một mục lỗi chất lượng và thêm thất thoát do máy hao mòn nhanh, tuổi thọ ngắn lại nên phải đầu tư thay sớm, còn một tài liệu giới thiệu TPM được Trường Sau đại học Hải quân Mỹ (NPS) dùng trong môn học liệt kê tới 16 loại thất thoát, gồm cả thất thoát về quản lý, năng lượng và yield. Với FSE, sáu loại là đủ dùng.

### Tám trụ

![Ngôi nhà TPM: mái là đích, tám trụ, nền 5S](t2-nha-tpm.svg)

TPM thường được vẽ như một ngôi nhà, với 5S làm nền. Tên và số trụ khác nhau giữa các nguồn. Bảng dưới theo danh sách tám trụ của AllAboutLean; tài liệu của NPS dùng một danh sách gần giống, nhưng đưa 5S thành một trụ và không có trụ quản lý máy từ đầu.

| Trụ | Nội dung | FSE gặp ở đâu |
|---|---|---|
| Cải tiến tập trung (Kobetsu Kaizen) | Nhóm nhỏ xử lý một thất thoát cụ thể | Được mời vào nhóm khi thất thoát nằm ở máy |
| **Bảo trì tự quản** (Jishu Hozen) | Người vận hành lau, bôi trơn, siết, kiểm, phát hiện bất thường | Đào tạo người vận hành, giúp viết chuẩn điểm kiểm |
| **Bảo trì kế hoạch** | PM theo lịch hoặc theo tình trạng, quản lý phụ tùng | Phần việc chính của FSE: PM, đề xuất chu kỳ |
| **Quản lý máy từ đầu** (Early Equipment Management) | Thiết kế để dễ bảo trì, ít hỏng, khởi động nhanh | Phản hồi từ hiện trường về hãng; lắp đặt và buyoff |
| **Bảo trì chất lượng** | Giữ điều kiện máy để không làm ra hàng lỗi | Hiệu chuẩn, giữ thông số trong giới hạn |
| **Đào tạo** | Kỹ năng cho người vận hành và bảo trì | Training material, OPL |
| TPM văn phòng | Áp dụng cho bộ phận hỗ trợ | Ít gặp |
| An toàn, sức khỏe, môi trường | Phòng ngừa tai nạn, sự cố môi trường | Mọi lúc làm việc trên máy |

Trụ **quản lý máy từ đầu** là trụ AllAboutLean mô tả là "thiết kế để bảo trì": làm cho việc bảo trì nhanh hơn, rẻ hơn, thưa hơn, máy ít hỏng hơn và chạy lại nhanh hơn sau khi bảo trì. Thông tin để làm điều đó phần lớn đến từ hiện trường, và FSE là một trong số ít người đứng ở cả hai phía: thấy máy chạy ở nhà máy, và có kênh báo về hãng.

## 4. Bảy bước bảo trì tự quản

![Bảy bước bảo trì tự quản, chia thành ba giai đoạn](t3-bay-buoc.svg)

Bảo trì tự quản không bắt đầu bằng việc đưa cho người vận hành một checklist. Hướng dẫn của Reliable, dựa trên trình tự bảy bước của JIPM (Viện Bảo trì Nhà máy Nhật Bản), đi như sau:

| Bước | Làm gì | Đầu ra | FSE góp gì |
|---|---|---|---|
| 1. Lau và kiểm lần đầu | Đưa máy về trạng thái đã biết, tìm và gắn thẻ bất thường | Danh sách thẻ | Chỉ chỗ cần mở, chỗ không được chạm; sửa phần thuộc hãng |
| 2. Trị nguồn bẩn và chỗ khó tới | Tìm vì sao bẩn quay lại, chỗ nào tuyến kiểm không với tới | Mỗi việc sửa có người phụ trách | Đề xuất che chắn, đổi hướng ống, cửa kiểm; báo hãng nếu cần sửa thiết kế |
| 3. Chuẩn tạm thời | Viết cách làm cho từng điểm: trạng thái máy, cách làm, mốc bình thường, làm gì khi lệch | Một người ca khác làm theo được | Cung cấp mốc bình thường, chu kỳ, vật tư đúng |
| 4. Học kiểm tổng quát | Người vận hành hiểu chức năng của từng điểm, dấu hiệu bất thường | Người vận hành làm mẫu và giải thích được | Dạy theo cụm: khí nén, truyền động, cảm biến, điện |
| 5. Tự kiểm theo tuyến | Chạy tuyến kiểm đã thống nhất, báo phát hiện cho người phụ trách | Một phát hiện truy được tới lúc xử lý xong | Nhận và xử lý các thẻ thuộc phần hãng |
| 6. Chuẩn hóa | Thống nhất tên điểm, hướng dẫn, ký hiệu, cách bàn giao ca | Hai ca đọc cùng một tình trạng như nhau | Rà lại với tài liệu của máy |
| 7. Tự quản lý | Xem lại lỗi lặp lại, sửa chuẩn | Có người giữ bản hướng dẫn hiện hành | Góp dữ liệu từ service report |

Một số nguồn tính thêm một bước số 0 là đào tạo trước khi bắt đầu, nên có tài liệu ghi tám bước. Ba bước đầu thường tốn công nhất, vì phải đưa máy về đúng tình trạng gốc trước đã. AllAboutLean nói thẳng: hãy bắt đầu từ một máy sạch và chạy tốt, đừng giao bảo trì tự quản cho một cái máy đang chạy lay lắt. Với một máy cũ, bước 1 nhiều khi cần một đợt PM lớn hoặc đại tu, và đó là việc của bảo trì hay của FSE, không phải của người vận hành.

### Chuẩn tạm thời trông như thế nào

Hướng dẫn của Reliable liệt kê các mục một chuẩn điểm kiểm nên có: mã thiết bị, điểm kiểm, trạng thái máy được phép, cách làm đã duyệt, mốc bình thường, việc cần làm khi lệch và người phụ trách. Ví dụ minh họa cho một điểm trên ray vận chuyển (dòng tần suất là thêm vào cho đủ dùng):

| Mục | Ví dụ |
|---|---|
| Điểm kiểm | Cảm biến quang phát hiện strip ở đầu vào ray |
| Trạng thái máy khi làm | Máy dừng, theo quy trình khóa năng lượng của nhà máy cho khu đó |
| Cách làm | Lau mặt cảm biến bằng vật tư nhà máy cho phép; không chỉnh núm độ nhạy |
| Mốc bình thường | Đèn báo đổi trạng thái khi đặt và lấy một strip mẫu |
| Tần suất | Theo chuẩn của nhà máy (ví dụ: mỗi ca) |
| Khi lệch | Gắn thẻ, báo bảo trì; không tự chỉnh, không che cảm biến |
| Người phụ trách | Người vận hành ca; bảo trì xử lý thẻ |

Kèm theo là một ảnh chụp đúng điểm đó. Hướng dẫn trên khuyên cho một người ca sau làm thử bản nháp trước khi giao chính thức: họ làm được mà không cần hỏi thì chuẩn đủ rõ.

Dòng "không chỉnh núm độ nhạy" không phải thừa. Chỉnh độ nhạy là đổi một thông số của máy, tức là một **thay đổi**, không phải bảo trì tự quản (xem [Quản lý thay đổi](/chat-luong/quan-ly-thay-doi/)). Mỗi chuẩn điểm kiểm nên nói rõ người vận hành **được** làm gì và **không được** làm gì.

Một dạng tài liệu đi kèm là **OPL** (one-point lesson): một trang, một ý, thường là một ảnh có chú thích. Ví dụ hai đầu nối trông giống nhau, chỉ đúng điểm cần đọc. OPL có số phiên bản, người duyệt, và trỏ về quy trình đầy đủ.

## 5. Ai làm gì

![Vòng đời của một thẻ bất thường](t4-vong-the.svg)

TPM không có nghĩa là người vận hành làm thay bảo trì. Theo bài viết của Reliable Plant, người vận hành lau, bôi trơn, kiểm tra, siết bulông và làm vài chỉnh nhỏ (độ căng, cảm biến); kỹ thuật viên được giải phóng khỏi việc đơn giản để lo việc chuyên sâu, kỹ sư bảo trì viết chuẩn cho máy quan trọng, và kỹ thuật viên kiểm tra lại việc của người vận hành. Mức "chỉnh nhỏ" được phép khác nhau giữa các chương trình, nên chuẩn của từng nhà máy phải ghi rõ. AllAboutLean nói thẳng: phải phân định rõ người vận hành được làm gì và không được làm gì; việc sửa liên quan tới an toàn, như đường ống gas hay điện cao áp, thì để người bảo trì đã được đào tạo.

| Việc | Người vận hành | Bảo trì nhà máy | FSE / hãng |
|---|---|---|---|
| Lau, bôi trơn, siết theo chuẩn | Làm | Viết chuẩn, kiểm tra lại | Cung cấp điểm, chu kỳ, vật tư đúng |
| Phát hiện bất thường | Gắn thẻ, báo | Phân loại, xử lý | Xử lý phần vượt khả năng tại chỗ |
| Chỉnh thông số, recipe | Không | Theo quy trình thay đổi | Đề xuất, làm khi được duyệt |
| Thay linh kiện | Chỉ vật tư tiêu hao đã có trong chuẩn | Có | Linh kiện chính, module, phần mềm |
| Mở nắp, làm trong vùng nguy hiểm | Không, trừ khi chuẩn cho phép và có biện pháp an toàn | Theo quy trình khóa năng lượng | Theo quy trình khóa năng lượng |
| Sửa nguồn bẩn từ thiết kế | Báo | Sửa tạm, theo dõi | Phản hồi hãng, lắp bản sửa chính thức |

### Lau máy và khóa năng lượng

Bảo trì tự quản đặt người vận hành vào gần phần chuyển động hơn trước, nên đây là chỗ cần cẩn thận. Quy định về khóa năng lượng của OSHA (Mỹ, 29 CFR 1910.147) có một ngoại lệ hẹp cho việc phục vụ nhỏ trong lúc sản xuất: chỉ khi việc đó **thường xuyên, lặp lại và gắn liền với sản xuất**, và có biện pháp thay thế bảo vệ hiệu quả như dụng cụ chuyên dùng, thiết bị điều khiển từ xa, che chắn có khóa liên động. Thiếu một điều kiện thì phải ngắt và khóa năng lượng như mọi việc bảo trì khác.

Việt Nam có quy định riêng, và mỗi nhà máy có quy trình riêng. Nhưng ý từ quy định trên dùng được ở mọi nơi: một bước lau hay kiểm chỉ được giao cho người vận hành làm khi máy chạy nếu thiết kế máy cho phép làm việc đó an toàn từ bên ngoài vùng nguy hiểm. Khi FSE giúp viết chuẩn điểm kiểm, mỗi điểm phải ghi rõ trạng thái máy khi làm. Không có cách an toàn để kiểm một điểm khi máy đang chạy thì đó là một **chỗ khó tiếp cận**, cần sửa máy, không phải để người vận hành tự xoay xở.

## 6. Ở nhà máy bán dẫn, số đo được trông thế nào

Ba nghiên cứu công khai, mỗi cái một góc nhìn:

- **Thiết bị test ở một nhà máy chip tại Malaysia** (Ng, Chong và Goh, IEEM 2013). Nhà máy áp dụng năm trong tám trụ (5S, bảo trì tự quản, bảo trì kế hoạch, cải tiến thiết bị, đào tạo) cho cụm 28 máy test của một dòng package. Sau ba tháng, theo bài báo: OEE từ 67% lên 74%; thời gian trung bình giữa hai lần phải can thiệp tay từ 25 lên 80 phút; dừng có kế hoạch từ 12% xuống 8,2%. Đây là một nghiên cứu tình huống, thời gian ngắn, không có kiểm định thống kê, và chính bài báo ghi hai con số OEE ban đầu khác nhau (65% và 67%).
- **Máy die attach ở một nhà máy linh kiện điện tử** (Fam và cộng sự, MATEC Web of Conferences 2018). Công đoạn die attach là nút cổ chai của line. Dữ liệu 31 tuần (09/2016–03/2017) cho mỗi dòng máy, hai dòng máy từ hai nhà sản xuất: OEE trung bình 72,5% và 81,9%. Trong mô hình hồi quy của bài, **bảo trì kế hoạch** ảnh hưởng mạnh nhất tới OEE (hệ số chưa chuẩn hóa 0,501), bảo trì tự quản nhỏ hơn nhưng có ý nghĩa (0,218), cải tiến tập trung không có ý nghĩa thống kê. Mẫu chỉ có 62 tuần-máy từ hai dòng máy, và bài ghi kiểm định hệ số là t(61) trong khi bậc tự do phần dư là 58, nên nên đọc như một chỉ dấu, không phải kết luận chắc chắn.
- **Bảo trì tự quản ở một công ty bán dẫn** (Advanced Materials Research, 2012). Nghiên cứu chọn máy có tần suất hỏng và thời gian dừng cao nhất, rồi đề xuất chương trình bảo trì tự quản. Nhận xét đáng chú ý: máy hỏng nhiều đi cùng với việc kỹ thuật viên quá tải, không có thời gian kiểm tra kỹ. Bảo trì tự quản được dùng để giải phóng thời gian cho họ.

Điểm chung cho FSE: bảo trì tự quản không thay thế được bảo trì kế hoạch, mà giải phóng thời gian để bảo trì kế hoạch làm tốt hơn. Người vận hành bắt dấu hiệu sớm; kỹ thuật viên và FSE xử lý phần cần chuyên môn. Một chương trình TPM mà phần PM yếu thì khó có số đẹp.

## 7. Dành cho FSE

### Khi tới làm PM ở nhà máy có TPM

1. Hỏi trước bảng thẻ bất thường đang mở của máy. Gom những thẻ thuộc phần của hãng (module chính, phần mềm, linh kiện chỉ hãng cấp) để xử lý trong chuyến này.
2. Đóng thẻ đúng cách: ghi trong service report thẻ nào đã xử lý, làm gì, kết quả kiểm sau sửa. Thẻ không xử lý được thì ghi lý do và bước tiếp theo, đừng để thẻ treo không ai biết.
3. So checklist bảo trì tự quản của khách với lịch PM của máy. Việc trùng thì bàn bỏ bớt một bên; việc hở (không ai làm) thì đề xuất người phụ trách. Bài viết của Reliable Plant nêu đúng chuyện việc bị làm trùng giữa người vận hành và bảo trì.
4. Ghi lại nguồn bẩn và chỗ khó tiếp cận lặp lại ở nhiều máy cùng loại. Đây là phản hồi có giá trị cho hãng theo đúng tinh thần trụ quản lý máy từ đầu.
5. Hỏi người vận hành: "Máy hay phải gỡ tay chỗ nào? Chỗ nào lau xong ca sau lại bẩn?" Câu trả lời thường chỉ thẳng tới nguyên nhân của dừng ngắn (xem [Lỗi chập chờn](/ghi-chep/loi-chap-chon/)).

### Khi khách nhờ chuyển việc cho người vận hành

- Chỉ chuyển việc có tiêu chí bình thường rõ, làm được ở trạng thái máy an toàn, và không đổi thông số.
- Việc liên quan tới căn chỉnh, hiệu chuẩn, phần mềm, điện bên trong tủ: giữ ở bảo trì hoặc FSE.
- Mỗi việc chuyển đi cần một chuẩn điểm kiểm và một buổi làm mẫu. Người vận hành làm lại được trước mặt mình mới tính là đã đào tạo.
- Ghi lại trong training record: ai được đào tạo việc gì, ngày nào, theo bản chuẩn nào.

### 5S cho chính túi đồ nghề

5S áp dụng được ngay cho phần FSE quản lý trực tiếp: hộp dụng cụ, bộ phụ tùng mang theo, PPE.

- **Sàng lọc:** bỏ dụng cụ hỏng, vật tư hết hạn, linh kiện tháo ra từ chuyến trước chưa trả kho.
- **Sắp xếp:** khay xốp cắt theo hình dụng cụ để nhìn là biết thiếu cái nào trước khi rời máy. Một dụng cụ bỏ quên trong máy là đúng loại "vật không cần" ở bảng mục 2, và có thể gây hỏng nặng.
- **Săn sóc:** danh sách dụng cụ chuẩn cho từng loại chuyến (PM, lắp đặt, sửa gấp); dụng cụ đo có hạn hiệu chuẩn dán ngoài.
- **Sẵn sàng:** kiểm lại túi sau mỗi chuyến, không đợi tới chuyến sau mới phát hiện thiếu.

### Bẫy hay gặp

| Dấu hiệu | Vấn đề | Cách xử lý |
|---|---|---|
| Máy sạch bóng vào ngày audit, bình thường thì không | 5S làm để chấm điểm, không phải để thấy bất thường | Hỏi xem lần lau gần nhất phát hiện được gì; không có thẻ nào thì lau chưa phải là kiểm |
| Thẻ bất thường treo nhiều tuần | Không ai chịu trách nhiệm đóng thẻ; người vận hành sẽ thôi gắn thẻ | Gom thẻ thuộc phần hãng, đóng trong chuyến PM, báo lại cho người quản lý |
| Vệt bẩn ở cùng một chỗ mỗi ca | Đang lau triệu chứng, không trị nguồn | Tìm nguồn (rò, mài mòn, thiết kế che chắn), mở yêu cầu sửa |
| Người vận hành tự chỉnh cảm biến, thông số "cho máy chạy" | Bảo trì tự quản lấn sang thay đổi | Ghi rõ trong chuẩn điều không được làm; báo người phụ trách |
| Lau bằng dung môi hay khăn tùy ý | Cặn, hạt, hỏng vật liệu nhựa hoặc lớp phủ | Ghi vật tư lau đúng vào chuẩn điểm kiểm |
| Checklist người vận hành và lịch PM trùng nhau | Lãng phí, hoặc mỗi bên nghĩ bên kia làm | Đối chiếu hai danh sách, chốt một người cho mỗi việc |

!!! note "Đọc thêm"
    - [Một giờ dừng máy tốn bao nhiêu? OEE và cái giá của downtime](/kinh-te/gio-dung-may/)
    - [Chi phí trọn đời của máy: sửa khi hỏng, PM định kỳ hay bảo trì theo tình trạng](/kinh-te/tco-bao-tri/)
    - [SEMI E10: sáu trạng thái của máy và cách tính uptime](/chat-luong/semi-e10/)
    - [Quản lý thay đổi: FSE được đổi gì trên máy và phải báo ai](/chat-luong/quan-ly-thay-doi/)
    - [Lỗi chập chờn](/ghi-chep/loi-chap-chon/)

## Tài liệu tham khảo

- Lean Enterprise Institute, [Five S (lexicon)](https://www.lean.org/lexicon-terms/five-s/)
- Lean Enterprise Institute, [Total Productive Maintenance (lexicon)](https://www.lean.org/lexicon-terms/total-productive-maintenance/)
- U.S. EPA, [Lean Thinking and Methods – 5S](https://19january2025snapshot.epa.gov/sustainability/lean-thinking-and-methods-5s)
- U.S. EPA, [Lean Thinking and Methods – TPM](https://www.epa.gov/lean/lean-thinking-and-methods-tpm)
- ASQ, [What are the Five S's (5S) of Lean](https://asq.org/quality-resources/lean/five-s-tutorial)
- M. D. Okrent, Cleveland State University, [Applying Lean Six Sigma for Operational Excellence – Chapter 4: 5S for Workplace Organization](https://pressbooks.ulib.csuohio.edu/applyingleansixsigmaoe/chapter/chapter-4-5s-for-workplace-organization/)
- Venkatesh J., tài liệu môn SE3302, Naval Postgraduate School, [An Introduction to Total Productive Maintenance (PDF)](https://faculty.nps.edu/dl/SysEngineering/SE3302/pdf/AnIntroductionToTotalProductiveMaintenance.pdf)
- Reliable (M. Ramsey), [Autonomous Maintenance: Complete Guide](https://reliamag.com/articles/autonomous-maintenance/)
- Reliable Plant (J. Trout), [Autonomous Maintenance: What It Is and Why It Matters](https://www.reliableplant.com/Articles/Print/31712)
- AllAboutLean (C. Roser), [The Pillars of TPM – Autonomous Maintenance](https://www.allaboutlean.com/tpm-pillar-autonomous-maintenance/)
- AllAboutLean (C. Roser), [The Pillars of TPM – Early Equipment Management](https://www.allaboutlean.com/tpm-pillar-early-equipment-management/)
- OSHA, [Lockout/Tagout eTool – Minor Servicing Exception](https://www.osha.gov/etools/lockout-tagout/hot-topics/relationship-subpart-o/minor-servicing-exception)
- K. C. Ng, K. E. Chong, G. G. G. Goh, IEEM 2013, [Total Productive Maintenance Strategy in a Semiconductor Manufacturer: A Case Study (PDF, CORE)](https://core.ac.uk/download/235647507.pdf)
- S.-F. Fam và cộng sự, MATEC Web of Conferences 150, 05037 (2018), [Overall Equipment Efficiency (OEE) Enhancement in Manufacture of Electronic Components & Boards Industry through Total Productive Maintenance Practices (PDF)](https://www.matec-conferences.org/articles/matecconf/pdf/2018/09/matecconf_mucet2018_05037.pdf)
- Advanced Materials Research 591-593 (2012), [Implementation of Autonomous Maintenance in Semiconductor Industry: A Case Study](https://www.scientific.net/AMR.591-593.708)
