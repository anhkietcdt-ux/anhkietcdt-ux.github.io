---
title: "Khoanh vùng lỗi trên die: ảnh nhiệt lock-in, phát xạ photon, OBIRCH"
date: 2026-12-30
tags: [failure analysis, khoanh vùng lỗi, LIT, EMMI, OBIRCH, TIVA, mặt lưng, FSE]
summary: Curve trace cho biết chân nào rò, chân nào ngắn, nhưng không cho biết chỗ hỏng nằm ở đâu trên một die rộng vài milimet. Bài này giải thích ở mức tổng quan ba họ kỹ thuật khoanh vùng mà phòng FA hay dùng (ảnh nhiệt lock-in, kính hiển vi phát xạ photon, kích thích nhiệt bằng laser như OBIRCH), mỗi kỹ thuật tìm loại lỗi gì, có cần mở mẫu không, vì sao hay phải nhìn qua mặt lưng silicon, và cách đọc một ảnh điểm nóng mà không kết luận vội.
draft: false
---
Sau các bước [không phá hủy](/chat-luong/fa-khong-pha-huy/), phòng FA thường đã biết mẫu hỏng kiểu gì: chân nguồn rò so với đất, hai chân ngắn nhau, hoặc một chân hở. Nhưng nếu chỗ hỏng nằm trên die thì [X-ray](/back-end/x-ray/) và [CSAM](/back-end/csam/) thường không thấy được. Một die vài milimet vuông có hàng triệu transistor và nhiều lớp dây kim loại, còn chỗ hỏng có khi chỉ cỡ micromet. Nếu cắt [FIB](/chat-luong/fa-pha-huy/) lệch vài micromet là mất luôn bằng chứng.

Khoanh vùng lỗi (fault isolation) là bước 4 trong [bảy bước của một ca FA](/chat-luong/fa-quy-trinh/): tìm tọa độ chỗ hỏng trước khi phá mẫu. Bài này viết cho kỹ sư không làm FA. Mục tiêu là hiểu mỗi kỹ thuật dựa vào hiện tượng vật lý gì, tìm được loại lỗi nào, và đọc ảnh điểm nóng trong báo cáo thế nào. Phần vận hành máy, chọn thông số đo là việc của phòng FA.

## 1. Ba họ kỹ thuật: lỗi nóng lên, lỗi phát sáng, lỗi phản ứng khi bị đốt nóng

![Ba nguyên lý khoanh vùng lỗi trên die](k0-ba-nguyen-ly.svg)

Cả ba họ đều cần **cấp điện cho mẫu** để chỗ hỏng "hoạt động". Khác nhau ở chỗ đo cái gì:

| Họ kỹ thuật | Hiện tượng được đo | Thường tìm ra | Qua keo đúc được không | Ghi chú |
|---|---|---|---|---|
| **Ảnh nhiệt lock-in** (LIT) | Nhiệt tỏa ra ở chỗ hỏng, đo bằng camera hồng ngoại, đồng bộ với xung điện cấp vào | Ngắn mạch, rò, hư oxide, ESD, latch-up, cầu nối giữa bump | Được, nhưng ảnh nhòe; vị trí chính xác cần decap | Dùng được ở cả mức package và mức die |
| **Phát xạ photon** (PEM, EMMI) | Ánh sáng rất yếu phát ra khi hạt tải tái hợp hoặc bị điện trường tăng tốc trong bán dẫn | Tiếp giáp rò, thủng oxide cổng, transistor kẹt dẫn, latch-up | Không; phải lộ mặt die hoặc mặt lưng silicon | Cần cấp điện ổn định để lỗi phát sáng liên tục |
| **Kích thích nhiệt bằng laser** (OBIRCH, TIVA, SEI) | Laser đốt nóng từng điểm; đo dòng hoặc áp nguồn thay đổi theo vị trí laser | Ngắn kim loại, via điện trở cao, đường dây có rỗ hoặc hở, dây dẫn lơ lửng | Không; laser phải tới được die | Laser hồng ngoại đi xuyên được silicon nên hay làm từ mặt lưng |

Các trang giới thiệu về khoanh vùng lỗi quang học của một nhà sản xuất thiết bị FA chia các kỹ thuật thành hai nhóm. Nhóm **tĩnh** (cấp điện một chiều) gồm OBIRCH, OBIC, LIVA, TIVA và phát xạ photon tĩnh. Nhóm **động** (chạy chức năng, có xung nhịp) gồm các kỹ thuật đo áp bằng laser (LVP, LVI, LVT), LADA, SDL và phát xạ photon động. Bài này chỉ nói nhóm tĩnh, vì đó là nhóm gặp nhiều nhất với lỗi package và lỗi do EOS, ESD.

## 2. Điều kiện trước tiên: lỗi phải tái hiện được bằng điện

Cả ba họ đều chỉ thấy lỗi khi lỗi đang "chạy". Vì vậy trước khi khoanh vùng, phòng FA cần biết:

- **Cấp điện vào cặp chân nào, ở mức áp và dòng bao nhiêu thì lỗi hiện ra.** Đây chính là kết quả [curve trace](/chat-luong/fa-khong-pha-huy/) so với mẫu tốt. Ví dụ minh họa: "chân VDD so với GND rò khoảng vài chục microampe ở điện áp danh định, mẫu tốt gần như bằng 0" là một điểm xuất phát rõ ràng.
- **Giới hạn dòng an toàn.** Khoanh vùng cần dòng đủ lớn để chỗ hỏng tỏa nhiệt hoặc phát sáng, nhưng dòng quá lớn có thể làm chỗ rò thành chỗ cháy. Khi đó điểm nóng trên ảnh là vết cháy mới, không còn là chỗ hỏng ban đầu.
- **Lỗi có phụ thuộc nhiệt độ hay chế độ chạy không.** Lỗi chỉ xuất hiện khi chip chạy chức năng, hoặc chỉ khi nóng, cần dựng lại đúng điều kiện đó. Nếu không, ảnh khoanh vùng sẽ không có gì.

## 3. Ảnh nhiệt lock-in (LIT)

### Nguyên lý

Mẫu được cấp một điện áp dạng xung vuông ở một tần số chọn trước. Theo trang giới thiệu của Fraunhofer IISB, tần số điển hình từ 1 đến 25 Hz. Chỗ hỏng tỏa nhiệt theo từng xung, làm bề mặt nóng lên và nguội đi theo cùng nhịp. Camera hồng ngoại chụp liên tục, phần mềm chỉ giữ lại thành phần nhiệt dao động đúng tần số đó và bỏ đi phần còn lại. Kết quả là hai ảnh:

- **Ảnh biên độ:** chỗ nào dao động nhiệt mạnh. Đây là ảnh "điểm nóng" thường thấy trong báo cáo.
- **Ảnh pha:** nhiệt ở mỗi điểm trễ bao nhiêu so với xung điện.

Vì chỉ lấy phần đồng bộ với xung, lock-in tách được tín hiệu rất nhỏ ra khỏi nhiễu. Fraunhofer IISB ghi độ nhạy tới mức công suất tỏa nhiệt cỡ microwatt, và phép đo dạng vi sai nên ít bị ảnh hưởng bởi nhiệt độ môi trường, phản xạ hay độ phát xạ khác nhau của bề mặt. Trang giới thiệu của một nhà sản xuất thiết bị FA cũng ghi lock-in cho tỷ lệ tín hiệu trên nhiễu, độ nhạy và độ phân giải tốt hơn nhiều so với chụp nhiệt tĩnh.

### Pha cho biết độ sâu

![Lock-in: độ trễ pha và độ nhòe theo độ sâu của điểm nóng](k1-lock-in.svg)

Nhiệt từ chỗ hỏng cần thời gian để đi lên bề mặt. Chỗ hỏng càng sâu (dưới lớp keo đúc dày, ở die dưới trong chồng die) thì nhiệt ở bề mặt càng trễ pha và càng nhòe ra. Một sáng chế về khoanh vùng điểm nóng ba chiều mô tả cách làm: đo pha ở nhiều tần số rồi so với mô hình truyền nhiệt để suy ra độ sâu. Theo sáng chế này:

- Tần số càng thấp thì sóng nhiệt đi càng sâu. Ở tần số thấp, có thể "nhìn" qua vài trăm micromet vật liệu không trong suốt như keo đúc.
- Keo đúc có chiều dài khuếch tán nhiệt ngắn hơn silicon nhiều, nên lớp keo phía trên làm pha trễ đáng kể.
- Ví dụ đã công bố: một điểm nóng nằm sâu khoảng 950 µm dưới keo đúc, tỏa khoảng 14 mW, quét tần số 0,1–7 Hz. Pha đo được khớp với mô hình từ 0,1 đến 3 Hz. Ở 5 và 7 Hz thì lệch, được giải thích là do tín hiệu quá yếu so với nhiễu.
- Ví dụ khác trong cùng sáng chế: chồng die, mỗi die silicon dày 185 µm cùng lớp tape dán 15 µm làm pha tăng thêm khoảng 40–60°.

Có thể hình dung cỡ chiều dài khuếch tán nhiệt μ bằng công thức của lý thuyết sóng nhiệt, μ = √(a / (π·f)), với a là hệ số khuếch tán nhiệt và f là tần số lock-in. **Ví dụ minh họa, với các giá trị giả định:** lấy a của silicon khoảng 0,88 cm²/s và a của keo đúc khoảng 0,0044 cm²/s (keo đúc dẫn nhiệt kém hơn silicon hàng trăm lần). Ở 1 Hz, μ của silicon khoảng 5 mm, còn μ của keo đúc chỉ khoảng 0,37 mm. Với die dày vài trăm micromet, silicon gần như "trong suốt" về nhiệt, còn lớp keo đúc mới là thứ làm trễ pha và làm nhòe điểm nóng. Đây chỉ là phép tính để thấy cỡ độ lớn; phòng FA dùng tính chất vật liệu thật của từng package.

### Mức package và mức die

LIT là kỹ thuật hiếm hoi dùng được khi package **còn nguyên keo đúc**. Vì vậy nó hay được làm sớm, ngay sau curve trace, để biết chỗ hỏng nằm ở die, ở dây bond hay ở substrate. Brochure của một nhà sản xuất thiết bị FA liệt kê các lỗi LIT khoanh vùng được: thủng điện môi, cầu nối giữa các đường dẫn, dendrite, lỗi mối hàn và micro bump, lỗi do nhiễm bẩn. Trang giới thiệu của cùng hãng ghi thêm ngắn đường dây, ESD, hư oxide, transistor và diode hỏng, latch-up, và khả năng định vị nguồn nhiệt theo ba chiều, hợp với chồng die. Fraunhofer IISB liệt kê thêm ngắn mạch, hư do ESD, hư oxide, đánh thủng thác lũ (avalanche), whisker và nhiễm bẩn dẫn điện.

Điểm yếu là độ nhòe: nhiệt lan ra trong keo đúc nên điểm nóng nhìn qua keo rộng hơn chỗ hỏng thật nhiều lần. Quy trình hay gặp là LIT qua keo để biết vùng, decap rồi LIT lại (hoặc chuyển sang OBIRCH, phát xạ photon) để có tọa độ chính xác trên die. Fraunhofer IISB mô tả trình tự tương tự: keo đúc và gel silicone có thể bóc đi, lớp kim loại mặt trên và dây bond có thể gỡ bằng hóa chất. Với module công suất, ví dụ của họ là gỡ dây bond của linh kiện bị nghi rồi chạy LIT lần hai để tìm vị trí lỗi cỡ micromet, sau đó mới tới FIB và SEM.

## 4. Kính hiển vi phát xạ photon (PEM, EMMI)

### Cái gì phát sáng

Silicon phát ra ánh sáng rất yếu ở một số trạng thái điện. Báo cáo của Sandia National Laboratories về phát xạ hồng ngoại từ linh kiện bán dẫn tóm tắt các nguồn chính:

- **Tiếp giáp p-n phân cực thuận:** hạt tải tái hợp, ánh sáng tập trung quanh bước sóng ứng với vùng cấm của silicon (hồng ngoại gần).
- **Tiếp giáp phân cực ngược, nhất là khi đánh thủng thác lũ:** hạt tải bị điện trường tăng tốc rồi phát sáng. Đỉnh vẫn ở hồng ngoại gần nhưng có đuôi sang vùng nhìn thấy; khi thác lũ, phần nhìn thấy tăng mạnh.
- **MOSFET bão hòa:** transistor kênh n phát mạnh nhất ở hồng ngoại gần, kênh p yếu hơn nhiều.
- **Latch-up:** phổ có dạng giống tiếp giáp phân cực thuận.
- **Ngắn oxide cổng:** phổ đo được có thành phần nhìn thấy mạnh, giảm dần về phía hồng ngoại gần. Báo cáo ghi cơ chế phát sáng của lỗi oxide cổng chưa được hiểu rõ.

Các nguồn sáng trên đều gắn với hạt tải trong bán dẫn hoặc dòng qua oxide. Một cầu kim loại nối hai đường dây thì dẫn điện như điện trở, không thuộc các cơ chế này. Vì vậy, theo suy luận từ danh sách trên, ngắn mạch kim loại thuần thường không cho điểm sáng rõ, và phòng FA sẽ chuyển sang LIT hoặc OBIRCH. Một bài tổng quan của Sandia về vật lý FA dùng laser cũng ghi rằng nhiệt truyền được qua lớp kim loại để lộ ra chỗ ngắn mà photon không tới được.

### Camera và mặt lưng

Theo báo cáo Sandia ở trên, camera CCD silicon làm lạnh nhạy từ 400 đến 1100 nm, nhưng hiệu suất lượng tử chỉ còn 17% ở 1 µm và vài phần trăm ở bước sóng dài hơn, đúng vùng mà silicon phát sáng mạnh. Theo ước tính của báo cáo, camera hồng ngoại gần (dải 1100–1400 nm) cần thời gian tích lũy ngắn hơn tới 1000 lần. Brochure của một nhà sản xuất kính hiển vi phát xạ ghi rằng muốn bắt phát xạ yếu cần đầu dò nhạy với hồng ngoại gần từ 900 nm trở lên, và camera InGaAs hiệu quả cho IC điện áp thấp và phân tích từ mặt lưng.

![Mặt trước bị lớp kim loại che, mặt lưng silicon cho hồng ngoại đi qua](k2-mat-lung.svg)

Với IC hiện đại, nhiều lớp dây kim loại phía trên che gần hết transistor. Vì vậy phát xạ photon và kích thích laser hay làm **từ mặt lưng**: silicon cho ánh sáng có bước sóng dài hơn khoảng 1,1 µm đi qua. Báo cáo Sandia lưu ý silicon pha tạp nặng hấp thụ hồng ngoại gần. Một bài khác của Sandia ghi mặt lưng phải được đánh bóng tới độ nhám rms dưới 5 nm (nhám hơn thì ánh sáng tán xạ, ảnh mất độ phân giải), khoảng 30% ánh sáng bị phản xạ ở mặt silicon, và có một ví dụ chụp qua die dày 220 µm. Package flip chip có lợi thế vì mặt lưng die vốn đã quay lên trên.

Độ phân giải bị giới hạn bởi bước sóng. Công thức gần đúng là 0,61·λ/NA (NA là khẩu độ số của vật kính). Bước sóng hồng ngoại dài nên cần **thấu kính nhúng rắn** (SIL) đặt sát mặt silicon để tăng NA. Một bài trên tạp chí EDFA (2014) của nhóm Đại học Boston nêu ví dụ NA 2,6 và 3,4 với SIL. **Ví dụ tính minh họa:** với λ = 1,3 µm, vật kính khô NA 0,85 cho khoảng 0,93 µm, SIL NA 3,4 cho khoảng 0,23 µm. Bài của Sandia cũng ghi một ví dụ SIL đạt 0,25 µm so với 0,7 µm khi không có SIL. Đổi lại, SIL nhạy với sai số độ dày silicon: bài EDFA ghi dung sai đánh bóng của die và SIL thường khoảng ±5 µm, và với loại SIL cho NA cao nhất (aplanatic), sai lệch vài micromet đã gây quang sai cầu đáng kể; loại SIL trung tâm (NA thấp hơn) chịu sai số tốt hơn.

### Bẫy khi đọc ảnh phát xạ

- **Không phải điểm sáng nào cũng là lỗi.** Transistor đang dẫn bình thường cũng phát sáng (MOSFET bão hòa ở trên). Ảnh mẫu hỏng phải đặt cạnh ảnh mẫu tốt, cùng chân cấp điện, cùng điện áp. Chỉ điểm sáng có ở mẫu hỏng mà không có ở mẫu tốt mới đáng nghi.
- **Điểm sáng có thể là hệ quả.** Một chỗ ngắn kim loại có thể kéo một transistor vào trạng thái bất thường làm nó phát sáng. Transistor đó sáng nhưng không phải chỗ hỏng gốc.
- **Không sáng chưa chắc là không có lỗi.** Lỗi có thể nằm dưới lớp kim loại dày (khi soi mặt trước), là ngắn kim loại thuần, hoặc chỉ hiện khi chạy chức năng.

## 5. Kích thích nhiệt bằng laser: OBIRCH, TIVA, SEI

### Nguyên lý

![OBIRCH: laser đốt nóng từng điểm, đo dòng nguồn thay đổi](k3-obirch.svg)

Mẫu được cấp điện một chiều. Một chùm laser hồng ngoại quét từng điểm trên die và đốt nóng điểm đó một chút. Điện trở ở điểm bị đốt nóng thay đổi, làm dòng hoặc áp nguồn đổi theo. Ghép lượng thay đổi theo vị trí laser sẽ được một ảnh. Theo bài tổng quan "Physics of Laser-Based Failure Analysis" (Beaudoin và Cole, Sandia):

- **Bước sóng:** OBIRCH, TIVA, SEI dùng laser 1300 hoặc 1340 nm, dài hơn bước sóng ứng với vùng cấm silicon (khoảng 1,1 µm). Ở bước sóng này laser chỉ làm nóng, gần như không tạo ra cặp điện tử – lỗ trống, nên không có dòng quang điện che mất hiệu ứng nhiệt. Các kỹ thuật dựa trên dòng quang điện (OBIC, LIVA) dùng 532 hoặc 1064 nm.
- **Hướng thay đổi:** điện trở kim loại tăng khi nóng, còn chỗ ngắn đi qua bán dẫn thì điện trở giảm.
- **Cách cấp điện:** OBIRCH dùng nguồn áp cố định và đo dòng; TIVA và CC-OBIRCH dùng nguồn dòng cố định và đo áp. Nguồn áp hợp với mẫu hỏng có điện trở cao; nguồn dòng hợp với đường rò điện trở thấp.
- **SEI** (ảnh hiệu ứng Seebeck) dùng để tìm dây dẫn bị hở và lơ lửng. Tín hiệu rất nhỏ, độ tăng nhiệt điển hình 10 °C trở xuống, nên cần nguồn dòng cố định.

Trang Wikipedia về kích thích nhiệt bằng laser thêm một chi tiết hữu ích: chỗ đường dây có rỗ cản đường thoát nhiệt, nên khi laser đốt vào, điện trở ở đó đổi mạnh hơn và hiện thành điểm sáng. Vì vậy OBIRCH dùng được để tìm đường dây hở do điện di (electromigration), ngoài các chỗ ngắn kim loại. Bài gốc về hệ OBIRCH độ nhạy cao (Nikawa và Inoue, IEICE 1998) còn nêu ví dụ phát hiện via có điện trở cao do lớp mỏng vô định hình ở đáy via.

### Khác gì LIT

| | LIT | OBIRCH / TIVA |
|---|---|---|
| Cái gì tạo nhiệt | Chính dòng qua chỗ hỏng | Laser đốt từ ngoài vào |
| Thấy qua keo đúc | Được, ảnh nhòe | Không |
| Độ phân giải | Bị nhiệt lan rộng giới hạn | Theo kích thước điểm laser, cỡ micromet |
| Hợp nhất với | Biết sớm lỗi nằm ở đâu trong package | Tọa độ chính xác trên die trước FIB |

## 6. Ngoài die: khi chỗ ngắn nằm trong package

Không phải lỗi nào cũng nằm trên die. Dây bond chạm nhau, cầu nối thiếc giữa hai bump, đường dẫn trong substrate ngắn sang lớp bên cạnh: những lỗi này nằm trong package. Ngoài X-ray và [TDR](/chat-luong/fa-khong-pha-huy/), có hai cách hay dùng:

- **LIT qua keo đúc** (mục 3): cầu nối có điện trở sẽ tỏa nhiệt. Một nhà sản xuất thiết bị FA liệt kê lỗi mối hàn, micro bump và cầu nối giữa các đường dẫn trong số lỗi LIT khoanh vùng được.
- **Ảnh dòng điện bằng từ trường** (magnetic current imaging, MCI): đo từ trường quanh đường dòng chạy bằng cảm biến SQUID, rồi dựng lại đường đi của dòng để tìm chỗ ngắn. Chỗ hở thì không có dòng một chiều chạy qua, nên dùng kỹ thuật đi kèm là phản xạ miền không gian (space-domain reflectometry, SDR). Một bài trên arXiv (2023) mô tả cách ghép hai kỹ thuật này để tìm chỗ ngắn và chỗ hở trong linh kiện flip chip, ở cả mức die và mức package, không phá hủy.

## 7. Chọn kỹ thuật theo triệu chứng

![Từ đường I–V tới kỹ thuật khoanh vùng](k4-chon-ky-thuat.svg)

| Curve trace cho thấy | Thường làm trước | Làm tiếp | Lưu ý |
|---|---|---|---|
| Ngắn hoặc rò điện trở thấp giữa nguồn và đất | LIT qua keo đúc | Decap, LIT hoặc OBIRCH/TIVA trên die | Ngắn kim loại thuần thường không phát sáng |
| Rò nhẹ, phi tuyến, gối diode mềm | Phát xạ photon (camera hồng ngoại gần) | LIT nếu không thấy điểm sáng | So với mẫu tốt cùng điện áp |
| Dòng nguồn tăng khi chạy chức năng | Phát xạ photon hoặc LIT ở đúng trạng thái lỗi | Nhóm kỹ thuật động (nếu phòng FA có) | Cần chương trình test dựng lại trạng thái lỗi |
| Hở một chân | TDR, X-ray | SEI hoặc OBIRCH nếu chỗ hở nằm trên die | Hở ở dây bond thì không cần khoanh vùng trên die |
| Ngắn giữa hai chân tín hiệu, nghi ở package | X-ray, LIT qua keo | Ảnh dòng điện bằng từ trường nếu có | Flip chip: nghi cầu nối bump |
| Hỏng sau EOS hoặc ESD | Ngoại quan, curve trace | Phát xạ photon hoặc LIT ở dòng thấp | Vùng cháy lớn thì thấy luôn sau decap, không cần khoanh vùng |

## 8. Đọc ảnh điểm nóng trong báo cáo FA

Ảnh khoanh vùng trong báo cáo thường là ảnh quang học của die hoặc package, chồng lên một vài đốm màu. Một số điểm cần kiểm tra trước khi tin vào đốm đó:

- **Điều kiện cấp điện có ghi không:** chân nào, áp bao nhiêu, dòng giới hạn bao nhiêu, tần số lock-in bao nhiêu. Không có điều kiện thì không lặp lại được và không so được với mẫu tốt.
- **Có ảnh mẫu tốt cùng điều kiện không.** Như ở mục 4, nhiều điểm sáng là bình thường.
- **Có bao nhiêu điểm nóng.** Một điểm rõ dễ kết luận hơn. Nhiều điểm cùng lúc có thể là một lỗi gốc kéo theo các hệ quả, hoặc nhiều lỗi do EOS diện rộng.
- **Điểm nóng nhìn qua keo hay đã decap.** Nhìn qua keo thì vị trí có sai số lớn, chỉ đủ để nói "góc trên bên trái die", chưa đủ để cắt FIB.
- **Với LIT nhiều tần số, ảnh pha có được dùng để ước lượng độ sâu không.** Với chồng die, câu hỏi "lỗi ở die trên hay die dưới" quyết định cách mở mẫu.
- **Điểm nóng có khớp với cặp chân đang hỏng không.** Ví dụ điểm nóng ở mạch bảo vệ ESD của chính chân đang rò là hợp lý. Điểm nóng ở chỗ không liên quan tới cặp chân đó cần được giải thích.
- **Sau khoanh vùng có bước phân tích vật lý xác nhận không.** Điểm nóng chỉ là tọa độ. Kết luận về cơ chế hỏng phải dựa trên ảnh [SEM, cắt lớp hoặc FIB](/chat-luong/fa-pha-huy/) tại đúng tọa độ đó.

!!! warning "Điểm nóng không phải là nguyên nhân gốc"
    Ảnh LIT hay ảnh phát xạ chỉ trả lời câu hỏi "ở đâu". Câu hỏi "vì sao" cần phân tích vật lý, và câu hỏi "từ công đoạn nào" cần đối chiếu với dữ liệu sản xuất. Một báo cáo đi thẳng từ ảnh điểm nóng sang kết luận "lỗi do máy X" là thiếu ít nhất hai bước.

## 9. Phần dành cho FSE ở hiện trường

FSE không vận hành máy khoanh vùng. Những máy này thường ở phòng FA của hãng chip hoặc phòng thí nghiệm bên ngoài. Phần việc của FSE nằm ở hai đầu: chuẩn bị mẫu và thông tin để khoanh vùng làm được, và đọc kết quả để biết có nối được về máy trong line hay không.

**Trước khi gửi mẫu đi khoanh vùng:**

- Giữ mẫu đúng trạng thái hỏng: không cấp nguồn thử "xem còn chạy không", không đo lại nhiều lần bằng đồng hồ. Mỗi lần cấp điện sai có thể biến chỗ rò thành chỗ cháy, và lúc đó ảnh điểm nóng chỉ cho thấy vết cháy mới.
- Gửi kèm kết quả curve trace có ghi chân tham chiếu, và nếu biết thì ghi điều kiện lúc mẫu hỏng (nhiệt độ, chế độ chạy, sau phép thử nào).
- Gửi mẫu tốt cùng lô để làm ảnh đối chứng ở cùng điều kiện cấp điện.
- Cung cấp cấu trúc package (dây bond hay flip chip, chồng die hay một die, có tản nhiệt hay lớp kim loại mặt lưng không). Thông tin này quyết định làm từ mặt trước hay mặt lưng, có phải mài mặt lưng không.
- Ghi rõ mẫu đã qua những bước nào: X-ray, CSAM (đã ngâm nước), đã decap chưa.

**Nối vị trí điểm nóng về máy trong line (hướng nghi ngờ, cần xác nhận bằng phân tích vật lý):**

| Điểm nóng nằm ở | Hướng nghi ngờ | Máy và dữ liệu nên xem |
|---|---|---|
| Mép die, góc die | Nứt, mẻ cạnh lan vào vùng mạch | [Dicing](/back-end/dicing/), [Back Grinding](/back-end/back-grinding/): chipping, độ dày, lưỡi cắt |
| Ngay dưới pad bond | Nứt lớp dưới pad do lực hoặc năng lượng bond | Thông số bond, lịch sử cảnh báo của máy bond dây |
| Vùng mạch bảo vệ ESD ở chân I/O | ESD hoặc EOS khi thao tác, khi test | Nối đất, ion hóa không khí ở máy test, handler, khay; xem mục EOS/ESD trong bài [cơ chế hỏng](/chat-luong/fa-co-che-hong/) |
| Giữa hai bump (flip chip) | Cầu nối thiếc | [Flip Chip Mounter](/back-end/flip-chip-mounter/), [Reflow Oven](/back-end/reflow-oven/), [Printer](/back-end/printer/) |
| Giữa hai đường dẫn, có cặn | Nhiễm bẩn ion, dendrite | [Deflux](/back-end/deflux/), [Kem hàn và flux](/material/kem-han-flux/) |
| Giữa die, không gần pad hay mép | Thường là lỗi trong chế tạo wafer, không phải lỗi đóng gói | Chuyển cho hãng chip; dữ liệu [Wafer Sort](/back-end/wafer-sort/) của die đó nếu truy được |

Hàng cuối đáng chú ý: một điểm nóng ở giữa die, xa pad, xa mép, không có dấu hiệu cơ học hay nhiễm bẩn thường không phải lỗi do line đóng gói gây ra. Đây là lúc FSE hỏi lại [wafer map](/back-end/wafer-map/) và kết quả wafer sort của die đó, thay vì đi tìm lỗi ở máy trong line.

!!! note "Đọc thêm"
    - [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)
    - [FA không phá hủy: ngoại quan, curve trace, X-ray/CT, CSAM, TDR](/chat-luong/fa-khong-pha-huy/)
    - [Mở mẫu và phân tích vật lý: decap, cắt lớp, SEM/EDX, FIB](/chat-luong/fa-pha-huy/)
    - [Cơ chế hỏng của package: popcorn, IMC, ăn mòn, mỏi mối hàn, EOS](/chat-luong/fa-co-che-hong/)
    - [Phép thử độ tin cậy tạo ra mẫu hỏng: preconditioning, TC, HAST, THB, HTSL](/chat-luong/fa-do-tin-cay/)
    - [Đọc và viết báo cáo FA: chuỗi bằng chứng, mẫu đối chứng, nối sang 8D](/chat-luong/fa-bao-cao/)
    - [Wafer Sort](/back-end/wafer-sort/) · [Tư duy 8D](/ghi-chep/tu-duy-8d/)

## Tài liệu tham khảo

- Fraunhofer IISB, [Lock-in Thermography](https://www.iisb.fraunhofer.de/en/research_areas/packaging_reliability/lock-in_thermography.html)
- Fraunhofer IISB, [Lock-In Thermography (fact sheet)](https://www.iisb.fraunhofer.de/content/dam/iisb2014/en/Documents/Research-Areas/Packaging_and_Reliability/Lock-In-Thermography_FraunhoferIISB_1V4_WWW.pdf)
- Google Patents, US9322715B2, [Three-dimensional hot spot localization](https://patents.google.com/patent/US9322715)
- Thermo Fisher Scientific, [Thermal fault isolation](https://www.thermofisher.com/mx/en/home/semiconductors/thermal-fault-isolation.html)
- Thermo Fisher Scientific, [Find hidden failures (brochure)](https://documents.thermofisher.com/TFS-Assets/MSD/brochures/find-hidden-failures-elite-system-brochure.pdf)
- Thermo Fisher Scientific, [Optical fault isolation](https://www.thermofisher.com/ca/en/home/semiconductors/optical-fault-isolation.html)
- D. L. Barton và cộng sự, Sandia National Laboratories, [Infrared Light Emission from Semiconductor Devices](https://core.ac.uk/download/71166305.pdf)
- E. I. Cole Jr., Sandia National Laboratories (2008), [Defect Localization Developments: Science and Impact](https://www.osti.gov/servlets/purl/1146225)
- F. Beaudoin, E. I. Cole Jr., Sandia National Laboratories, [Physics of Laser-Based Failure Analysis](https://www.osti.gov/servlets/purl/1670864)
- Wikipedia, [Thermal laser stimulation](https://en.wikipedia.org/wiki/Thermal_laser_stimulation)
- K. Nikawa, S. Inoue, IEICE Transactions on Information and Systems E81-D(7) (1998), [Highly Sensitive OBIRCH System for Fault Localization and Defect Detection](https://global.ieice.org/en_transactions/information/10.1587/e81-d_7_743/_p)
- Hamamatsu Photonics, [PHEMOS-X (brochure)](https://www.hamamatsu.com/resources/pdf/sys/SSMS0062E_PHEMOS-X.pdf)
- K. Vigil và cộng sự, EDFA Vol. 16 No. 2 (2014), [Integrated Circuit Super-Resolution Failure Analysis with Solid Immersion Lenses](https://sites.bu.edu/bifano/files/2018/03/vigil_2014.pdf)
- D. Noel, arXiv (2023), [Defect Localization in Flip-Chip Devices Using Space-Domain Reflectometry and Magnetic Current Imaging](https://arxiv.org/abs/2306.11209)
