---
title: "SPI – kiểm tra kem hàn 3D: đo trước khi quá muộn"
date: 2026-12-15
tags: [SMT, SPI, kem hàn, recipe, 3D, closed loop, GR&R]
summary: SPI làm gì, cấu tạo, nguyên lý đo 3D bằng chiếu vân dịch pha, recipe chi tiết từng nhóm thông số, đọc H/A/V/offset, lỗi in và cách xử lý false call.
draft: false
---
Bài trước về [printer](/back-end/printer/) đã nói phần lớn lỗi hàn bắt nguồn từ bước in kem. SPI (Solder Paste Inspection) là máy đứng ngay sau printer để **đo từng khối kem** trước khi linh kiện được gắn lên. Board in hỏng mà bị chặn ở đây thì chỉ cần rửa sạch rồi in lại. Để lọt qua lò reflow thì phải sửa mối hàn, hoặc bỏ cả board.

![Vị trí SPI trong line](h0-vi-tri-line.svg)

SPI không chỉ là trạm "OK/NG". Máy trả về số đo của hàng nghìn khối kem trên mỗi board, nên dữ liệu SPI là thước đo sức khỏe của printer: lưỡi gạt mòn, stencil bẩn, board lệch đều lộ ra ở đây trước tiên.

Bài này lấy một dòng **SPI 3D của một hãng châu Á** làm tham chiếu (giấu tên). Máy dùng phương pháp chiếu vân dịch pha, có bù cong vênh board, và đo các hạng mục thiếu kem, lệch X/Y, chiều cao, diện tích, thể tích và bắc cầu. Nguyên lý thì dùng chung cho hầu hết các hãng.

## 1. SPI làm gì trong một chu kỳ?

![Chu kỳ kiểm tra](h1-chu-ky.svg)

1. **Nạp board:** băng tải nhận board từ printer qua tín hiệu SMEMA, chạy tới khi chạm stopper, rồi tấm kẹp hai bên ray ép giữ cạnh board. Board phải nằm yên tuyệt đối trong lúc chụp, vì phương pháp dịch pha giả định vật đứng yên giữa các lần chụp.
2. **Tìm fiducial, đọc barcode:** camera chụp ảnh 2D để tìm fiducial và đọc mã board. Từ đó máy biết board nào, đặt bản đồ pad từ Gerber lên đúng vị trí thật. Nếu có bad mark, máy bỏ qua board con bị đánh dấu.
3. **Chiếu vân và chụp:** đầu đo chạy qua từng vùng nhìn (FOV) theo đường quét đã lập trong chương trình. Ở mỗi vùng, lần lượt từng máy chiếu chiếu vân và camera chụp một loạt ảnh dịch pha.
4. **Dựng bản đồ chiều cao:** phần mềm ghép dữ liệu các hướng chiếu, lấy chiều cao vùng nền quanh từng pad làm zero và trừ phần cong vênh của board. Zero được tính ngay từ dữ liệu 3D vừa chụp, không phải một lượt đo riêng.
5. **Tính toán:** tách từng khối kem, tính chiều cao, diện tích, thể tích, độ lệch, kiểm bắc cầu, rồi so với giới hạn của nhóm pad.
6. **Phán định:** board đạt thì tự ra, đi tiếp sang mounter. Board lỗi thì đèn tháp chuyển đỏ và máy chờ review: người vận hành xem từng pad lỗi, xác nhận lỗi thật hay báo nhầm, rồi nhả board. Tùy cách nhà máy cài đặt, board NG có thể bị giữ lại trong máy cho đến khi có người xử lý.

Bước người mới hay xem nhẹ là **bước 6**. Máy báo NG không có nghĩa là board hỏng. Nếu người vận hành bấm cho qua mọi báo lỗi vì "máy hay báo nhầm", SPI coi như vô dụng. Ngược lại, nếu máy báo nhầm quá nhiều, line sẽ ách tắc và mọi người mất niềm tin vào máy. Mục 7 nói kỹ chuyện này.

## 2. Cấu tạo máy

![Cấu tạo SPI](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Camera | Chụp ảnh từ trên xuống, độ phân giải quyết định kích thước pixel | Ống kính bẩn, lấy nét sai, ảnh mờ ở mép FOV |
| Máy chiếu vân | Chiếu vân sáng nghiêng lên board, dời pha giữa các lần chụp | Độ sáng giảm theo giờ chạy, vân không đều giữa các hướng |
| Đèn 2D | Ảnh màu để đọc fiducial, barcode, xem lại lỗi | Đèn yếu hoặc lệch màu làm đọc fiducial chập chờn |
| Gantry X/Y | Đưa đầu đo tới từng FOV | Rơ, rung, mòn ray làm ghép ảnh lệch, đo offset sai |
| Băng tải, kẹp | Giữ board phẳng và đứng yên | Kẹp lỏng, board rung; ray sai độ rộng làm board cong |
| Bộ điều khiển đèn và máy chiếu | Cấp dòng cho từng kênh đèn, ra lệnh từng máy chiếu đổi vân | Đèn báo trên các bo phải sáng; mất giao tiếp thì máy không chụp được |
| Ray tự chỉnh độ rộng | Đổi độ rộng ray theo chương trình khi đổi model | Hai đầu ray phải song song; không chỉnh được khi còn board trong máy |
| Mạch an toàn | Nút dừng khẩn, công tắc cửa, khóa chế độ bảo trì | Mạch hai kênh: dừng khẩn hay mở cửa thì cắt nguồn động lực của gantry và băng tải |
| PC xử lý ảnh | Tính bản đồ chiều cao, phán định, lưu dữ liệu | Ổ cứng đầy, mạng tới server dữ liệu chập chờn |

**Các dòng máy khác nhau ở đâu?**

- **Cách đo chiều cao:** đa số máy hiện nay chiếu vân (moiré, dịch pha). Một số dòng cũ hơn quét laser tam giác lượng.
- **Số hướng chiếu:** một hướng thì rẻ và nhanh, nhưng dễ dính vùng bóng. Hai đến bốn hướng giảm bóng, đổi lại tốn thời gian chụp. Máy tham chiếu của bài dùng bốn máy chiếu đặt quanh camera.
- **Số lane:** có dòng một lane, có dòng hai lane cho line chạy song song; mỗi lane có cơ cấu kẹp riêng cần chỉnh đồng bộ.
- **Camera và FOV:** pixel nhỏ đo kem nhỏ chính xác hơn, nhưng FOV hẹp lại, phải chụp nhiều vùng hơn, cycle time dài hơn. Máy cho line SMT thường và máy cho đóng gói tiên tiến (bump, SiP) khác nhau chủ yếu ở điểm này.
- **Dải đo chiều cao:** máy đo được vật cao hơn thì đo được cả board cong nhiều, linh kiện đã gắn ở mặt dưới, hoặc bump.

## 3. Nguyên lý đo 3D

### 3.1 Chiếu vân dịch pha (PSP)

![Chiếu vân dịch pha](h3-chieu-van.svg)

Máy chiếu một dải vân sáng tối hình sin, nghiêng một góc so với camera. Trên nền phẳng, vân thẳng đều. Chỗ có khối kem nhô lên, vân bị dịch ngang. Khối kem càng cao, vân dịch càng nhiều.

Để biết vân dịch bao nhiêu tại từng pixel, máy chụp nhiều lần, mỗi lần dời vân đi một phần chu kỳ. Phổ biến là 4 lần, mỗi lần 1/4 chu kỳ. Từ 4 giá trị độ sáng của một pixel, phần mềm tính ra pha của vân tại đó. Hiệu pha giữa khối kem và nền đổi ra chiều cao. Nhờ chỉ so pha, cách đo này ít bị ảnh hưởng bởi màu sắc và độ phản xạ của bề mặt.

Từ bản đồ chiều cao, máy cộng chiều cao mọi pixel nằm trong vùng pad, nhân với diện tích một pixel, ra thể tích.

!!! note "Hai giới hạn của phương pháp"
    - **Vật phải đứng yên** trong lúc chụp đủ các ảnh. Board rung, băng tải chưa dừng hẳn sẽ làm sai số đo.
    - **Một tần số vân chỉ đo được trong một dải chiều cao.** Vượt quá một chu kỳ, pha "quay vòng" và máy không phân biệt được. Vì vậy máy dùng vân nhiều tần số để mở rộng dải đo.

### 3.2 Bóng và phản xạ

![Chiếu nhiều hướng](h4-bong-chieu.svg)

Vân chiếu nghiêng nên phía sau khối kem (hoặc sau linh kiện cao gần đó) có vùng bóng không nhận được vân. Ở vùng đó máy không tính được chiều cao. Máy nhiều hướng chiếu ghép dữ liệu: phía này khuất thì lấy từ hướng kia.

Bề mặt quá bóng (pad HASL, kem vừa in còn ướt và sáng) phản xạ gắt, làm cháy sáng vài điểm ảnh. Máy dùng nhiều mức phơi sáng và lọc các điểm này. Khi gặp board mới có bề mặt pad khác thường, đây là chỗ đáng nghi đầu tiên nếu số đo nhảy bất thường.

### 3.3 Mặt phẳng zero và cong vênh

![Mặt phẳng zero](h5-zero-cong-venh.svg)

Chiều cao kem luôn là **chiều cao so với một mặt tham chiếu**. Board thật không phẳng: nó cong, gợn sóng, và quanh pad có ba loại bề mặt (pad đồng, solder mask, nền FR-4) cao thấp khác nhau. Nếu lấy một mặt zero chung cho cả board cong, kem ở giữa board sẽ bị cộng thêm độ võng, ra kết quả cao giả.

Máy xử lý bằng cách lấy chiều cao vùng nền sát từng pad làm gốc, hoặc dựng bản đồ cong vênh cả board rồi trừ đi. Vùng nền dùng làm zero phải sạch: không trùng via, đường mạch, chữ in hay mép solder mask.

## 4. Recipe: chương trình kiểm tra

Recipe (inspection program) là file lưu toàn bộ cài đặt cho **một tổ hợp board + stencil**. Đổi stencil (kể cả cùng thiết kế nhưng khác độ dày) là phải xem lại recipe, vì thể tích lý thuyết của mọi khối kem đã thay đổi. Một recipe gồm 7 nhóm:

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

**Trình tự làm một chương trình mới** (máy tham chiếu tách làm hai phần mềm, nhiều hãng khác gộp làm một):

1. **Chuyển đổi Gerber:** nạp lớp paste, chọn vùng board, chuyển các hình vẽ thành pad, nạp file tọa độ linh kiện (CAD XY / centroid) để gán pad vào linh kiện, chia block cho từng board con, khai báo fiducial, nhân mảng cho cả panel.
2. **Biên tập chương trình:** chọn fiducial toàn cục, gán thông số cho từng nhóm pad, bỏ chọn các pad không cần kiểm (ví dụ fiducial không dùng), rồi cho phần mềm lập đường quét FOV.
3. **Chạy thử trên máy:** học lại fiducial trên board thật (vùng tìm, điểm khớp), học barcode và bad mark, chạy vài board để chỉnh giới hạn (mục 4.4).

### 4.1 Dữ liệu đầu vào và board

| Thông số | Ý nghĩa | Lưu ý thực tế |
|---|---|---|
| Lớp paste trong Gerber (RS-274X/274D) hoặc CAD/ODB++ | Cho máy biết vị trí, hình dạng từng lỗ stencil | Phải là lớp **paste**, không phải lớp solder mask hay lớp đồng |
| Revision Gerber và stencil | Khớp với stencil đang lắp trên printer | Gerber sai revision thì máy đo đúng nhưng so với bản đồ sai |
| Độ dày stencil | Dùng để tính thể tích lý thuyết | Step stencil có nhiều độ dày, phải khai báo theo vùng |
| Kích thước, độ dày board | Chỉnh ray, kẹp | Board mỏng dễ võng khi kẹp quá chặt |
| Panel, số board con | Lặp chương trình cho từng board con | Gán đúng thứ tự để truy xuất lỗi về đúng board |

### 4.2 Căn chỉnh và nhận dạng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Fiducial | 2–3 điểm, càng xa nhau càng tốt | Dùng cùng fiducial với printer để so offset cho nhất quán |
| Barcode | Đọc bằng camera hoặc đầu đọc rời | Không đọc được barcode thì dữ liệu mất khả năng truy xuất |
| Bad mark (skip mark) | Đánh dấu board con bỏ qua | Board con bị bỏ phải được printer và mounter bỏ qua giống hệt |
| Ngưỡng bad mark | Học trên board có dấu thật, thử lại trên board không có dấu | Dấu thật phải đạt, chỗ không có dấu phải trượt rõ ràng; ngưỡng sát quá là nhận nhầm |
| Vùng tìm pad (search margin) | Rộng hơn pad một chút | Rộng quá thì ôm sang kem của pad bên cạnh; hẹp quá thì kem lệch nhiều bị cắt mất |
| Đổi chương trình tự động | Theo barcode hoặc dấu trên panel | Tiện khi line chạy nhiều model, nhưng phải kiểm kỹ lần đầu để không nạp nhầm chương trình |

### 4.3 Zero và cong vênh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu zero | Cục bộ quanh pad | Zero chung cả board chỉ hợp với board dày, phẳng |
| Vùng lấy zero | Nền sạch sát pad | Tránh via, mạch, chữ in, mép solder mask |
| Bù cong vênh | Bật | Board mỏng, panel lớn, substrate dễ cong càng cần |
| Ngưỡng chiều cao (height threshold) | Một mức thấp trên zero | Pixel thấp hơn ngưỡng không tính vào kem. Đặt cao quá thì Area và Volume bị hụt |

### 4.4 Nhóm pad và giới hạn

Đây là phần quan trọng nhất của recipe. Mỗi nhóm pad có giới hạn riêng cho Volume, Height, Area và Offset. Một giới hạn chung cho cả board gần như chắc chắn sai, vì lỗ nhỏ (area ratio thấp) tự nhiên cho tỉ lệ thể tích thấp hơn lỗ lớn.

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Cách gom nhóm | Theo loại linh kiện, footprint, hoặc theo area ratio | Gom theo area ratio giúp giới hạn ít phụ thuộc sản phẩm |
| Volume | Khoảng ±50% so với thể tích lý thuyết | Mốc ±50% hay được dùng nhưng khá rộng, dễ cho qua board xấu ở fine pitch |
| Height | Khoảng ±30% độ dày stencil | Height lệch đều cả board thường do áp lực gạt hoặc gasketing |
| Area | Khoảng ±50% diện tích lỗ | Area thấp, Height bình thường: kem không điền đầy lỗ |
| Offset | Khoảng 25% bề rộng pad | Offset lệch đều về một phía là lỗi căn chỉnh printer |
| Cân bằng giữa hai pad | Tỉ lệ thể tích hai đầu chip không quá lệch | Lệch nhiều dễ gây dựng đứng (tombstone) |
| Skip pad | Chỉ khi có lý do ghi rõ | Pad bị skip là pad không ai kiểm. Ghi lý do và người duyệt |
| Độ dày stencil theo nhóm | Khai trước khi đặt giới hạn Height | Giới hạn Height theo % tính trên độ dày này; khai sai thì mọi giới hạn Height lệch theo |
| Thư viện thông số | Theo cỡ pad hoặc theo mã linh kiện | Dùng lại cho model mới để giới hạn nhất quán; có thể chép thư viện sang máy cùng dòng |

**Cách đặt giới hạn thực tế:** chạy một loạt board từ quy trình in đã ổn định, lấy phân bố số đo của từng nhóm, rồi đặt giới hạn bao ngoài phân bố đó. Sau đó đối chiếu với lỗi ở AOI sau lò: nhóm nào lọt lỗi thì siết lại, nhóm nào báo nhầm nhiều mà sau lò vẫn tốt thì nới ra. Giới hạn cuối cùng do nhà máy hoặc khách hàng quyết định.

### 4.5 Bắc cầu và hình dạng

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Bridge | Không chấp nhận | Đo kem nằm ở khe giữa hai pad, phải có độ cao và độ dài tối thiểu mới tính |
| Chiều cao xét bridge | Một mức trên zero | Thấp quá thì vết solder mask, chữ in cũng thành bridge |
| Hình dạng (đỉnh nhọn, tai chó, lõm giữa) | Theo ứng dụng | Đỉnh nhọn là dấu hiệu tách stencil không sạch |

### 4.6 Phán định, review và closed loop

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Hành động khi NG | Dừng line, chờ review | Chế độ "chỉ cảnh báo" dễ biến thành "luôn cho qua" |
| Quyền review | Người được đào tạo | Mỗi lần cho qua phải ghi lại, để sau này xem lại giới hạn |
| Closed loop offset | Gửi offset X/Y/θ trung bình về printer | Chỉ bật khi offset của SPI đã được kiểm chứng là đúng |
| Closed loop lau stencil | Gọi lau khi hiệu suất chuyển kem (thể tích đo / thể tích lỗ) giảm, hệ số biến thiên (CV) tăng, hoặc missing, bridge, tai chó lặp lại | Bổ sung, không thay thế chu kỳ lau định kỳ |
| Liên kết với printer | Hai chiều: SPI gửi kết quả cho printer, printer gửi thông tin in cho SPI | Thường trao đổi bằng file qua thư mục dùng chung hoặc giao thức chuẩn; mất mạng thì closed loop ngưng mà line vẫn chạy |
| Giữ board NG trong máy | Bật khi muốn chắc board lỗi không trôi xuống | Line dừng lâu hơn nếu không có người trực review |
| Feed-forward sang mounter | Báo vị trí kem thật cho máy gắp đặt | Có ở một số hệ thống; mounter đặt linh kiện theo kem thay vì theo pad |
| SPC | Lưu dữ liệu theo nhóm pad | Theo dõi xu hướng quan trọng hơn từng board riêng lẻ |

### Giới hạn mẫu từ một nguồn đã công bố

Bảng dưới là các mốc dung sai một nhà sản xuất PCB công bố công khai. Nó cho thấy một bộ giới hạn trông như thế nào, không phải tiêu chuẩn chung và không phải giới hạn của khách hàng nào.

| Hạng mục | Dung sai điển hình | Gợi ý nguyên nhân khi lệch |
|---|---|---|
| Volume | ±50% so với danh định | Chỉ số dự báo chất lượng mối hàn quan trọng nhất |
| Height | ±30% độ dày stencil | Áp lực gạt |
| Area | ±50% diện tích pad | Kem điền và rời khỏi lỗ |
| Offset X/Y | ±25% bề rộng pad | Nguy cơ dựng đứng linh kiện |
| Bridge | Không chấp nhận | Chập mạch trực tiếp |

Cùng nguồn đó đưa ví dụ cho BGA pitch 0,4 mm: dung sai chiều cao khoảng ±15 µm và offset dưới 50 µm. Với chip 0402–0805, tỉ lệ thể tích giữa hai pad nên dưới 1,5:1 để tránh dựng đứng.

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe khớp với recipe printer: *sản phẩm – mặt in – stencil*.
    - Sao lưu recipe trước khi sửa giới hạn.
    - Mỗi lần nới hay siết giới hạn phải có dữ liệu đi kèm (phân bố SPI, kết quả AOI sau lò), không chỉnh vì "máy báo nhiều quá".
    - Ghi nhật ký: ngày, người sửa, nhóm pad, giá trị cũ → mới, lý do.
    - Đổi stencil hoặc Gerber revision thì kiểm lại toàn bộ recipe, không chỉ sửa chỗ báo lỗi.

## 5. Đọc bốn con số của SPI

![Height, Area, Volume, Offset](h7-hav.svg)

Volume thường được báo theo **% so với thể tích lý thuyết**: diện tích lỗ stencil × độ dày stencil. Volume 100% nghĩa là kem lấp đầy đúng thể tích lỗ. Lỗ nhỏ (area ratio thấp) thường cho tỉ lệ dưới 100% vì một phần kem bám lại thành lỗ. Vì vậy tỉ lệ thể tích của nhóm 0201 thấp hơn nhóm 0805 là chuyện bình thường. Đó cũng là lý do giới hạn phải đặt theo nhóm.

Khi đọc dữ liệu, nhìn **kiểu phân bố** trước khi nhìn từng điểm:

- **Cả board lệch đều một hướng** (Height thấp toàn bộ, Offset cùng chiều): nguyên nhân chung ở printer, như áp lực, căn chỉnh, đỡ board.
- **Một vùng của board lệch**: đỡ board không đều, stencil chùng ở vùng đó, board cong.
- **Một nhóm pad lệch**: thiết kế lỗ stencil, area ratio thấp, lỗ bị tắc.
- **Một pad lẻ**: lỗ stencil tắc hoặc hư, dị vật, hoặc vùng zero của pad đó đặt sai.
- **Trôi dần theo thời gian**: stencil bẩn dần, kem khô dần trên stencil, lưỡi gạt mòn.

## 6. Lỗi SPI bắt được và nguyên nhân phía printer

![Các kiểu lỗi](h8-loi-spi.svg)

| Lỗi | Dấu hiệu trên SPI | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Thiếu kem | Volume, Area thấp | Lỗ tắc, area ratio thấp, kem khô, áp lực thấp | Lau stencil, kiểm tra lỗ dưới kính, xem tuổi kem |
| Mất kem | Volume gần 0 | Lỗ tắc hẳn, hết kem trên stencil | Kiểm tra lượng kem, lỗ stencil |
| Dư kem | Volume, Height cao | Hở khe giữa board và stencil, áp lực thấp để lại lớp kem trên mặt stencil | Kiểm tra đỡ board, gasketing, áp lực |
| Bắc cầu | Kem nằm giữa hai pad | Kem lem do hở khe, mặt dưới stencil bẩn, kem chảy sệ | Lau ướt và hút chân không, kiểm tra đỡ board, nhiệt độ phòng |
| Lệch | Offset cùng chiều trên cả board | Căn chỉnh printer, fiducial đọc sai, stencil giãn | Kiểm tra camera printer, fiducial, closed loop offset |
| Đỉnh nhọn, tai chó | Height cao cục bộ, hình dạng xấu | Tách stencil nhanh, thành lỗ nhám | Giảm tốc độ tách, vệ sinh hoặc thay stencil |
| Coplanarity | Chiều cao các khối kem trong cùng một linh kiện chênh nhau quá mức | Đỡ board không đều dưới linh kiện lớn, lỗ tắc một phần, stencil chùng | Quan trọng với BGA, QFN, connector dài: xem bản đồ chiều cao cả linh kiện, không chỉ từng pad |

!!! warning "Trước khi chỉnh printer"
    Hãy chắc chắn SPI đo đúng. Lấy một board vừa báo lỗi, nhìn tận mắt dưới kính hiển vi. Nếu kem trông bình thường mà máy báo lỗi, vấn đề nằm ở recipe SPI (zero, ngưỡng, giới hạn), không phải ở printer. Chỉnh printer theo một máy đo sai chỉ làm quy trình tệ hơn.

## 7. False call, lọt lỗi và độ tin cậy của phép đo

![Giới hạn và phân bố](h9-false-call.svg)

Có hai kiểu sai:

- **False call (báo nhầm):** máy báo NG nhưng kem thực tế tốt. Hậu quả là line dừng vô ích và người vận hành quen tay bấm cho qua.
- **Escape (lọt lỗi):** kem xấu thật nhưng máy cho qua. Hậu quả là lỗi chỉ lộ ra ở AOI sau lò hoặc ở khách hàng.

Hai loại này kéo nhau theo chiều ngược lại: siết giới hạn thì giảm lọt lỗi nhưng tăng báo nhầm, và ngược lại. Mục tiêu là giới hạn nằm ở khe giữa phân bố kem tốt và phân bố kem xấu. Một bài phân tích trong ngành chỉ ra mốc ±50% hay dùng cho Volume là rộng. Khi thiết bị đo có sai số khoảng ±20%, một khối kem thiếu thật vẫn có thể được đọc ra nằm trong giới hạn.

### Nguyên nhân false call hay gặp

| Nguyên nhân | Cách nhận ra | Hướng xử lý |
|---|---|---|
| Vùng zero sai | Lỗi tập trung ở vài pad cố định, ngày nào cũng vậy | Dời vùng zero sang nền sạch |
| Board cong, bù cong vênh tắt | Lỗi tập trung giữa board hoặc ở góc | Bật bù cong vênh, kiểm tra kẹp và đỡ board |
| Giới hạn chung cho nhiều loại pad | Một nhóm (thường là lỗ nhỏ) báo liên tục | Tách nhóm, đặt giới hạn theo dữ liệu |
| Gerber, stencil lệch revision | Pad báo thiếu hoặc lệch ở vị trí không có lỗ | Kiểm tra revision, nhập lại Gerber |
| Bề mặt phản xạ gắt | Số đo nhảy ở pad bóng | Chỉnh phơi sáng, kiểm tra loại hoàn thiện bề mặt pad |
| Ngưỡng bridge quá thấp | Báo bridge ở chỗ có chữ in hoặc mép mask | Nâng ngưỡng chiều cao, kiểm tra vùng xét bridge |

### GR&R: máy đo có đáng tin không?

Trước khi dùng số đo SPI để chỉnh quy trình, cần biết sai số của chính máy đo. Cách làm là nghiên cứu GR&R: đo đi đo lại cùng một board nhiều lần, có thể xoay board theo các hướng 0°, 90°, 180°, 270°, rồi so độ phân tán của máy với dải dung sai.

- GR&R dưới khoảng **10%** dải dung sai thường được coi là đạt. Từ 10% đến 30% thì tùy ứng dụng. Trên 30% thì máy chưa đủ để phân biệt tốt và xấu.
- GR&R đạt với một cỡ pad chưa có nghĩa là đạt với pad nhỏ hơn. Một nghiên cứu GR&R trên SPI cho thấy máy đủ cho QFP pitch 0,635 mm chưa chắc đủ cho pitch 0,4 hay 0,3 mm.
- Nên có **board chuẩn** (board mẫu hoặc tấm hiệu chuẩn có chiều cao biết trước) để kiểm tra định kỳ. Số đo trên board chuẩn trôi dần là dấu hiệu cần hiệu chuẩn lại. Việc hiệu chuẩn thật sự dùng jig riêng (mục 8).
- Máy có chế độ **chạy lặp một board** (board nằm yên, máy đo lại nhiều vòng). Chế độ này chỉ cho thấy độ lặp của phần đo; muốn tính cả sai số do kẹp và nạp board thì phải cho board ra vào băng tải giữa các lần đo.

## 8. Hiệu chuẩn

![Trình tự hiệu chuẩn](h10-hieu-chuan.svg)

Hiệu chuẩn đi theo thứ tự **từ phần cứng tới phép đo**: bước sau dựa trên kết quả bước trước, nên làm lại bước đầu thì phải làm lại các bước sau.

| Bước | Dụng cụ | Mục đích | FSE cần để ý |
|---|---|---|---|
| Kiểm camera, máy chiếu | Phần mềm cấu hình | Camera được nhận đúng loại; mỗi máy chiếu chụp đủ số ảnh vân, vân mịn và đều | Một máy chiếu thiếu ảnh hay vân mờ thì dừng ở đây, chưa hiệu chuẩn 3D được |
| Gantry, băng tải | Không cần | Về gốc, học giới hạn hành trình; ray về gốc và đo độ rộng ở hai đầu | Ray lệch hai đầu thì board kẹp vênh, mọi số đo sau đó đều nhiễu |
| Lấy nét camera | Jig lấy nét | Chỉnh độ cao camera đến khi chỉ số nét cao nhất, mở khẩu lớn để độ sâu trường ảnh nông, dễ thấy điểm nét | Siết lại giá camera sau khi chỉnh; làm sau khi thay camera hay ống kính |
| Hiệu chuẩn pixel | Tấm fiducial chuẩn | Tính kích thước một pixel, độ xoay và hệ số cân bằng X/Y của ảnh camera so với trục máy | Chỉ chạy khi điểm khớp của fiducial trên tấm đủ cao; sai ở đây làm sai Area, Volume và Offset |
| Hiệu chuẩn đèn | Thẻ xám | Chỉnh dòng từng kênh đèn để ảnh đạt mức sáng đích | Đóng hết nắp máy trước khi chạy để ánh sáng ngoài không lọt vào |
| Hiệu chuẩn 3D | Jig nhiều bậc có chiều cao biết trước | Xây quan hệ giữa hiệu pha và chiều cao cho từng máy chiếu, lấy một bậc làm mốc 0 | Vùng nền quanh mỗi bậc phải sạch; không chạm tay lên mặt jig, thổi bụi bằng bóng thổi |

Sau hiệu chuẩn 3D, kiểm lại bằng hai cách: xem **hiệu pha** của từng máy chiếu trên các bậc (các máy chiếu phải cho kết quả đều nhau) và xem **ảnh 3D ghép** của các bậc (bậc phải phẳng, đúng hình). Bậc méo, có đảo nhô hay lõm là phải làm lại.

**Khi nào hiệu chuẩn lại:**

- Kiểm tra đèn hoặc kiểm tra 3D hằng tháng không đạt.
- Định kỳ: tài liệu máy tham chiếu đặt hiệu chuẩn 3D theo quý và năm (tham khảo, theo lịch của hãng và nhà máy).
- Sau khi thay camera, ống kính, máy chiếu, bo điều khiển đèn.
- Sau khi chuyển máy hoặc cân lại máy: hiệu chuẩn rồi **làm GR&R** trước khi trả máy cho sản xuất.

## 9. Bảo dưỡng định kỳ

Lịch dưới đây tóm theo tài liệu của máy tham chiếu, viết lại theo nhóm việc. Chu kỳ là tham khảo; mỗi nhà máy và mỗi hãng có lịch riêng.

| Chu kỳ | Việc chính | Ghi chú |
|---|---|---|
| Hằng tuần | Chạy thử một board; vệ sinh vỏ, lọc gió PC; kiểm quạt; thử từng công tắc cửa và từng nút dừng khẩn; ray về gốc và đo song song; chỉnh đồng bộ hai tấm kẹp mỗi lane; kiểm cảm biến băng tải; xem cáp gantry; đẩy tay gantry kiểm tra chạy trơn (sau khi LOTO) | Thử an toàn: tháp đèn phải báo lỗi, rơ le an toàn và contactor phải nhả. Không nhả là có phần máy chưa bị cắt điện đúng cách |
| Hằng tháng | Việc hằng tuần; lau kính camera và máy chiếu; lau mỡ cũ trên thanh dẫn hướng và vít me rồi bôi lớp mỡ mỏng; bơm mỡ con trượt; kiểm tủ điện, đầu nối bo đèn, PLC; độ căng và độ xoắn đai; kiểm tra đèn bằng thẻ xám và kiểm tra 3D bằng jig | Dùng đúng loại mỡ hãng chỉ định (máy tham chiếu dùng mỡ gốc lithium); bôi cả hai đầu thanh dẫn vì gantry không chạy tới tận cùng |
| Hằng quý | Việc hằng tháng; hiệu chuẩn 3D | Ghi kết quả trước và sau để thấy xu hướng |
| Hằng năm | Việc hằng quý; đo điện trở cách điện dây pha, dây trung tính với đất; siết lại đầu cốt, ốc vít, dây tiếp đất; kiểm lại ray, cơ cấu nâng, ổ bi; kiểm tra đèn; hiệu chuẩn 3D | Đo cách điện phải cách ly máy khỏi nguồn và làm theo bản vẽ điện của máy; chỉ người có chuyên môn điện làm |

!!! warning "Những lỗi bảo dưỡng hay gặp"
    - **Lau vỏ bằng IPA, acetone hay dung môi** làm bong sơn. Vỏ máy chỉ lau bằng khăn khô hoặc chất tẩy rửa nhẹ theo khuyến cáo của hãng.
    - **Thổi khí nén vào băng tải** đẩy bụi vào trục động cơ. Dùng máy hút bụi.
    - **Chạm tay trần vào thanh dẫn hướng, vít me** để lại mồ hôi, gây gỉ. Đeo găng, giữ độ ẩm thấp, tránh đọng sương.
    - **Không LOTO cả điện và khí** trước khi làm việc ở gantry. Khóa cả công tắc nguồn chính và van khí, xả áp về 0.
    - **Lau thước encoder mạnh tay** làm xước, gây lỗi vị trí. Chỉ lau nhẹ bằng khăn mịn không xơ.

## 10. Đèn tháp và các nhóm alarm

| Đèn tháp | Ý nghĩa |
|---|---|
| Xanh | Đang kiểm tra |
| Vàng | Rảnh: chưa có board, hoặc máy sau đang bận |
| Đỏ | Có lỗi chờ review, có thể kèm còi |
| Đỏ + vàng + xanh | Lỗi máy, ví dụ dừng khẩn hoặc cửa mở |

Sau dừng khẩn: kiểm gantry không vướng gì, đóng cửa, nhả nút dừng khẩn, chờ vài giây rồi mới reset mạch an toàn, sau đó xóa lỗi trên phần mềm và PLC. Khi chỉnh độ rộng ray, máy tự chạy băng tải để kiểm tra không còn board; còn board hay vật lạ thì báo lỗi và không chỉnh. Lỗi fiducial thì học lại fiducial; lỗi barcode có thể cho nhập tay nếu nhà máy cho phép.

Bảng các nhóm alarm theo cụm máy (an toàn, băng tải, gantry, đầu đo, vision, quy trình, phần mềm) và cách lần nguyên nhân nằm trong sổ tay [Xử lý lỗi máy SPI](/ghi-chep/xu-ly-loi-spi/#4-cac-nhom-alarm-theo-cum-may), bài này không chép lại.

!!! note "Xử lý sự cố"
    Khi chính máy có vấn đề (số đo trôi, false call tăng, băng tải, alarm), xem sổ tay [Xử lý lỗi máy SPI](/ghi-chep/xu-ly-loi-spi/).

## Tài liệu tham khảo

- T.-W. Hui, G. K.-H. Pang, [3-D Measurement of Solder Paste Using Two-Step Phase Shift Profilometry](https://hub.hku.hk/bitstream/10722/58757/1/Content.pdf), IEEE Trans. Electronics Packaging Manufacturing, 2008
- I-Connect007, [Advancement of SPI Tools to Support Industry 4.0 and Package Scaling](https://iconnect007.com/article/118782/advancement-of-spi-tools-to-support-industry-40-and-package-scaling/118785/smt) (mặt phẳng tham chiếu, giới hạn ±50%)
- I-Connect007, [Detect Defects with SPI & AXI](https://iconnect007.com/article/45320/detect-defects-with-spi-amp-axi/45323/smt) (GR&R, xoay board 4 hướng)
- J. Pan et al., [Gauge Repeatability & Reproducibility Study for a 3-D Solder Paste Inspection System](https://core.ac.uk/download/19135786.pdf)
- L. Bruno, T. Johnson, [Printing of Solder Paste – A Quality Assurance Methodology](https://www.ipc.org/system/files/technical_resource/E15&S27_01.pdf), IPC APEX
- J. Ufford, R. Mohanty, [Closed Loop Printer Control](https://www.ipc.org/system/files/technical_resource/E8%26S19_03.pdf), IPC APEX
- SMT Nuremberg, [Closed control loops between SPI and printer](https://smt.mesago.com/nuremberg/en/exhibition/smt-insight-archive/electronic_manufacturing/closed_control_loops_between_spi_and_printer_do_not_only_minimize_errors.html) (giới hạn theo nhóm, false call)
- Circuits Assembly, [SPI routine for paste volume imbalance](https://circuitsassembly.com/ca/magazine/24545-inspection-1501.html)
- Atlas PCB, [AOI and SPI Inspection in PCB Assembly](https://atlaspcb.com/blog/aoi-spi-inspection-pcb-assembly-quality-control) (giới hạn mẫu)
- Averroes, [Solder Paste Inspection: How It Works](https://averroes.ai/blog/solder-paste-inspection)
- JLCPCB, [Solder Paste Inspection: A Complete Guide](https://jlcpcb.com/blog/solder-paste-inspection-guide)
