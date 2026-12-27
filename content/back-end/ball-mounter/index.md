---
title: "Ball Mounter – gắn bi hàn lên substrate và reflow bi"
date: 2026-12-17
tags: [ball mount, bi hàn, BGA, flux, reflow, flip chip, recipe]
summary: Máy gắn bi làm gì sau khi đúc khuôn, cấu tạo các trạm căn chỉnh, flux, cấp bi và kiểm tra, pad BGA và cách chấm flux, bi thay đổi thế nào qua lò, recipe chi tiết, kiểm tra sau gắn bi (đồng phẳng, ball shear) và các lỗi hay gặp.
draft: false
---
Sau khi đúc khuôn và sấy, die đã nằm kín trong lớp keo. Mặt dưới của substrate là một mảng **pad BGA** chưa có gì. **Ball Mounter** (máy gắn bi, ball attach) chấm flux lên từng pad, đặt một viên bi hàn lên mỗi pad, rồi strip đi qua **lò reflow** để bi chảy ra và bám vào pad. Mảng bi này chính là chân của package, sau này được hàn xuống bo mạch của khách hàng.

![Vị trí Ball Mounter trong line](h0-vi-tri-line.svg)

Gắn bi trông giống gắn chip thu nhỏ, nhưng có hai khác biệt. Thứ nhất, một strip có thể có hàng nghìn bi, và thiếu **một** bi là hỏng cả package. Thứ hai, bi hàn chỉ được flux giữ tạm cho tới khi vào lò, nên mọi rung lắc trên đường đi đều có thể làm bi lệch hay rơi.

Bài này viết theo nguyên lý chung của **máy gắn bi kiểu đầu hút chân không dùng cho strip substrate** (giấu tên hãng), có nhắc thêm kiểu thả bi qua mặt nạ. Bài gộp luôn lò reflow bi; nguyên lý lò xem thêm bài về lò reflow trên cùng website.

## 1. Máy gắn bi làm gì trong một chu kỳ?

![Chu kỳ gắn bi](h1-chu-ky.svg)

1. **Nạp strip:** loader đưa strip lên băng tải, **mặt có pad BGA hướng lên**, mặt keo đúc tựa trên bàn đỡ. Bàn đỡ hút chân không để ép strip phẳng.
2. **Căn chỉnh:** camera chụp các dấu fiducial trên strip, tính độ lệch X, Y, góc xoay và độ giãn của strip so với dữ liệu thiết kế. Mọi vị trí chấm flux và đặt bi sau đó đều được bù theo kết quả này.
3. **Chấm flux:** đầu pin (pin tool) nhúng vào khay flux rồi chạm lên pad, để lại một chấm flux trên mỗi pad. Một số máy in flux qua stencil thay cho pin. Flux gắn bi khác flux nhúng và kem hàn ở đâu: [Kem hàn và flux](/material/kem-han-flux/).
4. **Hút bi:** đầu hút bi (ball tool) có các lỗ hút đúng vị trí pad, hạ xuống bể chứa bi, hút mỗi lỗ một viên. Bể bi thường được rung hoặc thổi khí để bi rời nhau.
5. **Kiểm tra đầu hút:** camera soi đầu hút xem lỗ nào thiếu bi, lỗ nào dính hai bi. Nếu chưa đạt, máy rũ bi và hút lại.
6. **Đặt bi:** đầu hút hạ xuống, nhả chân không (thường có thổi nhẹ), bi rơi vào chấm flux và được flux giữ lại.
7. **Kiểm tra sau đặt và sửa:** camera kiểm tra từng pad: thiếu bi, thừa bi, bi lệch. Một số máy có đầu sửa: gắp bỏ bi thừa, bổ sung bi thiếu. Strip đạt thì chạy sang lò reflow.

## 2. Cấu tạo máy

![Cấu tạo máy gắn bi](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Băng tải, bàn đỡ hút chân không | Đưa strip tới từng trạm, giữ strip phẳng khi chấm flux và đặt bi | Strip cong hút không kín; bàn đỡ bẩn keo, flux làm strip kênh |
| Camera căn chỉnh | Tìm fiducial, tính bù lệch và bù giãn | Đèn yếu, ống kính bẩn, fiducial bị keo đúc che |
| Cụm flux (khay, dao gạt, pin tool hoặc stencil) | Tạo một lượng flux đều trên mỗi pad | Màng flux không đều, flux khô dần trong khay, pin cong, đầu pin bám cặn |
| Bể bi | Chứa bi, rung hoặc thổi để bi tơi | Bi hút ẩm, oxy hóa; bi lẫn cỡ khi đổi sản phẩm; tĩnh điện làm bi vón |
| Đầu hút bi (ball tool) | Hút đúng một bi ở mỗi vị trí pad | Lỗ hút tắc do flux, bụi; lỗ mòn hút hai bi; đầu cong làm đặt lệch |
| Bộ khử tĩnh điện | Chống bi bám dính nhau và bám thành bể | Ion hóa yếu: bi thừa, bi dính đầu hút sau khi nhả |
| Camera kiểm đầu hút, camera sau đặt | Phát hiện thiếu, thừa, lệch bi | Ngưỡng đặt quá rộng để lọt lỗi; quá chặt làm dừng máy liên tục |
| Đầu sửa (nếu có) | Bỏ bi thừa, thêm bi thiếu | Đầu sửa chạm làm lệch bi bên cạnh |
| Lò reflow (riêng) | Làm chảy bi, tạo mối hàn với pad | Profile, nồng độ O₂, băng tải rung |

**Các dòng máy khác nhau ở đâu?**

- **Pin transfer hay in flux:** pin nhanh, đổi sản phẩm phải đổi đầu pin. In flux qua stencil cho lượng flux đều hơn khi pitch nhỏ, cần thêm khâu lau stencil.
- **Đầu hút bi hay thả bi qua mặt nạ (ball drop):** đầu hút dùng nhiều cho strip substrate. Kiểu thả bi đặt một mặt nạ có lỗ đúng vị trí pad lên strip hoặc wafer, rồi lăn hoặc quét bi qua để mỗi lỗ rơi xuống một viên; hay dùng với bi rất nhỏ và wafer.
- **Một đầu hay nhiều đầu:** nhiều đầu hút làm song song nhiều vùng của strip để tăng năng suất.
- **Có trạm sửa trong máy hay không:** không có trạm sửa thì strip lỗi phải ra ngoài sửa tay hoặc loại bỏ.

## 3. Nguyên lý

### 3.1 Pad, bi và pitch

![Pad BGA SMD và NSMD](h3-pad-bi.svg)

Pad BGA trên substrate được mở qua lớp solder mask theo hai kiểu:

- **SMD (solder mask defined):** mask đè lên mép pad, lỗ mở mask quyết định diện tích hàn.
- **NSMD (non solder mask defined):** mask chừa khe quanh pad, kích thước pad đồng quyết định diện tích hàn.

Kiểu pad, cỡ bi và pitch do thiết kế package quyết định, máy gắn bi chỉ cần biết để chỉnh lượng flux và ngưỡng kiểm tra. Một vài con số đã công bố để hình dung:

- Mục lục và trang xem trước của IPC-7095D (hướng dẫn thiết kế, lắp ráp BGA) có các cỡ bi từ 0,30 tới 0,75 mm và pitch từ 0,5 tới 1,27 mm.
- Một tài liệu ứng dụng về PBGA của Texas Instruments nêu pitch 0,8 mm và 1,0 mm; board thử lắp ráp không chì dùng bi SAC305 (63Sn/37Pb trong tài liệu này là kem hàn cho lắp ráp có chì, không phải hợp kim bi).

### 3.2 Flux: giữ bi và làm sạch bề mặt

![Chấm flux bằng pin transfer](h4-cham-flux.svg)

Flux ở máy gắn bi làm hai việc: **dính** để giữ bi tại chỗ cho tới khi vào lò, và **tẩy oxit** trên bi và pad khi nóng để hàn ướt được.

- **Pin transfer:** pin nhúng vào một màng flux có độ dày đều trong khay (dao gạt giữ độ dày), nhấc lên mang theo một giọt, rồi chạm lên pad. Lượng flux phụ thuộc độ dày màng, đường kính đầu pin, độ nhớt flux và thời gian chạm.
- **In flux:** dao gạt đẩy flux qua stencil xuống pad, giống in kem hàn nhưng lớp in mỏng.
- **Flux tan trong nước hay no-clean:** một nhà sản xuất vật liệu mô tả flux gắn bi có hai nhóm chính, loại rửa bằng nước và loại no-clean ít cặn. Theo nguồn này, cặn flux rửa nước được rửa sau reflow bằng nước khử ion ở nhiệt độ phòng. Loại no-clean để lại cặn, cần hợp với sản phẩm và các bước sau.

Lượng flux phải vừa đủ:

- **Ít quá:** bi không được giữ chắc, rơi khi băng tải rung; khi hàn, oxit không được tẩy hết, bi không ướt pad.
- **Nhiều quá:** bi "nổi" và trượt trên lớp flux, dễ lệch, dễ bắc cầu; cặn flux nhiều sau lò; flux lan làm bẩn đầu hút ở lần đặt sau.

### 3.3 Bi thay đổi thế nào qua lò

![Bi trước và sau reflow](h5-reflow-bi.svg)

Trong lò, bi chảy lỏng, ướt pad và **lún xuống**: chiều cao bi sau lò thấp hơn đường kính bi ban đầu, phần tiếp xúc với pad rộng ra. Giữa bi và pad hình thành một lớp liên kim (IMC). Nguyên lý profile giống lò reflow ở khâu gắn chip: gia nhiệt, ngâm nhiệt, vượt liquidus, làm nguội.

Một số điểm riêng của reflow bi:

- **Strip đã có keo đúc:** khối keo và substrate cong theo nhiệt độ, làm mảng bi không đồng phẳng. Bi ở góc strip hay gặp lỗi nhất.
- **Bề mặt bi quyết định chất lượng mối hàn về sau:** một bài trình bày về lỗi head-in-pillow (do một nhà sản xuất vật liệu hàn công bố qua IPC) xếp **bề mặt bi bị oxy hóa hoặc nhiễm bẩn** và **cong vênh package** vào các nguyên nhân gốc. Theo nhóm tác giả, flux gắn bi tan trong nước có rủi ro head-in-pillow cao hơn flux no-clean (họ cho là do bề mặt bi dễ oxy hóa hơn), rửa bằng nước khử ion có thể làm rủi ro tăng so với để nguyên cặn, nhưng để nguyên cặn flux tan trong nước thì không được khuyến nghị vì rủi ro độ tin cậy. Reflow trong nitơ giúp ngăn head-in-pillow tốt hơn reflow trong không khí.
- **Package phải chịu được nhiều lần reflow về sau:** tài liệu PBGA của TI nêu package được đánh giá cho tới ba lần reflow với đỉnh 245 °C theo J-STD-020. Bước reflow bi là một trong những lần nung mà package phải chịu.

## 4. Recipe gắn bi

Recipe gắn bi lưu cài đặt cho **một tổ hợp sản phẩm (layout pad, strip) + cỡ bi, hợp kim + loại flux**. Layout bi lấy từ dữ liệu thiết kế substrate. Recipe được xác nhận bằng kiểm tra sau lò: thiếu bi, lệch bi, đường kính, chiều cao, độ đồng phẳng và ball shear.

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

### 4.1 Strip và căn chỉnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước, độ dày strip | Theo bản vẽ strip sau đúc | Độ dày sau đúc khác lúc trước đúc; cài sai làm sai chiều cao pin và đầu hút |
| Chân không bàn đỡ | Đủ để ép strip phẳng | Strip cong nhiều sau PMC thì hút không kín; xem lại ở khâu đúc trước khi tăng chân không |
| Fiducial | Chọn dấu rõ, ở các góc strip | Dùng fiducial gần vùng bi để bù giãn tốt hơn |
| Bù giãn X/Y | Bật | Substrate giãn sau đúc và sấy; không bù thì bi ở mép strip lệch dần |

### 4.2 Flux

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Phương pháp | Pin transfer hoặc in, theo máy và pitch | Đổi phương pháp là phải xác nhận lại toàn bộ |
| Độ dày màng flux trong khay (pin) | Theo khuyến cáo của hãng máy và nhà sản xuất flux | Đo định kỳ; flux khô dần làm màng dày và đặc lên |
| Độ sâu nhúng, thời gian chạm | Theo hãng máy | Chạm lâu hoặc ép sâu làm chấm flux to, lan ra mask |
| Đầu pin, stencil | Theo cỡ pad | Đầu pin to hơn pad làm flux lan; quá nhỏ làm thiếu flux |
| Thời gian sống của flux trong khay | Theo nhà sản xuất flux | Thay flux theo giờ, không chỉ châm thêm |

### 4.3 Bi và đầu hút

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Cỡ bi, hợp kim | Theo BOM | Kiểm tra nhãn khi nạp bi; bi lẫn cỡ chỉ thấy khi đo chiều cao sau lò |
| Mức chân không hút | Theo hãng máy và cỡ bi | Hút mạnh quá: bi dính hai viên ở một lỗ. Yếu quá: thiếu bi |
| Rung, thổi bể bi | Theo hãng máy | Rung mạnh làm bi va nhau, trầy, sinh bụi hàn |
| Số lần thử hút lại | Theo hãng máy | Thử lại nhiều lần mà vẫn thiếu là dấu hiệu lỗ hút tắc |

### 4.4 Đặt bi

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Chiều cao, tốc độ hạ đầu hút | Bi chạm flux mà đầu hút không ép bi | Ép bi làm flux trào, dính đầu hút |
| Thổi nhả | Nhẹ, đủ để bi rời đầu hút | Thổi mạnh làm bi bật khỏi chấm flux |
| Bù X/Y/θ | Từ kết quả căn chỉnh và hiệu chuẩn đầu | Hiệu chuẩn lại sau khi thay đầu hút |

### 4.5 Kiểm tra sau đặt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Ngưỡng lệch bi | Theo kích thước lỗ mở mask và kết quả sau lò | Bi lệch nhẹ có thể tự kéo về pad khi chảy; xác nhận bằng dữ liệu sau lò rồi mới nới ngưỡng |
| Phát hiện bi thừa | Bật, soi cả vùng giữa các pad | Bi thừa lọt vào lò sẽ thành bắc cầu |
| Sửa tự động | Giới hạn số bi sửa mỗi strip | Strip phải sửa nhiều là dấu hiệu máy có vấn đề, không nên chỉ để máy sửa mãi |

### 4.6 Reflow bi

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Profile | Theo khuyến cáo của nhà sản xuất bi, flux và giới hạn của package | Đo profile trên strip đã đúc thật, không dùng strip trần |
| Khí quyển | Nitơ nếu quy trình yêu cầu | Theo dõi O₂ như lò ở khâu gắn chip |
| Băng tải | Êm, không rung | Rung ở cửa vào lò làm bi rơi trước khi chảy |
| Rửa flux sau lò | Bắt buộc với flux tan trong nước | Cặn còn lại gây ăn mòn và làm bẩn các bước sau |

### Ví dụ thông số đã công bố

| Hạng mục | Giá trị trong nguồn |
|---|---|
| Cỡ bi trong các bảng của IPC-7095D (trang xem trước) | 0,30; 0,40; 0,50; 0,60; 0,75 mm |
| Pitch trong IPC-7095D (trang xem trước) | 0,5; 0,65; 0,8; 1,0; 1,27 mm |
| PBGA của TI | Pitch 0,8 và 1,0 mm; bi SAC305 trên board thử không chì; đánh giá tới ba lần reflow, đỉnh 245 °C (J-STD-020) |
| Bản vẽ một package CSP_BGA 196 bi (pitch 1,0 mm, theo JEDEC MO-192) | Độ đồng phẳng mảng bi tối đa 0,15 mm |
| Ball shear trên bi SAC305 (nghiên cứu 2022) | Bi sau reflow đường kính trung bình 836 µm, cao 672 µm; lực cắt đỉnh tăng từ khoảng 12 N lên 16 N khi tốc độ cắt tăng từ 10 lên 100 µm/s, rồi giữ gần 16 N |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – cỡ bi, hợp kim – loại flux*.
    - Layout bi nhập từ dữ liệu thiết kế, có người thứ hai đối chiếu với bản vẽ trước khi chạy.
    - Mỗi recipe gắn với kết quả xác nhận sau lò: tỷ lệ thiếu bi, lệch bi, chiều cao bi, độ đồng phẳng, ball shear.
    - Lưu lịch sử thay flux trong khay, lô bi, giờ mở lọ bi.
    - Không nới ngưỡng kiểm tra sau đặt để giảm dừng máy khi chưa tìm ra nguyên nhân thiếu hoặc lệch bi.

## 5. Kiểm tra sau gắn bi

| Hạng mục | Cách kiểm | Ghi chú |
|---|---|---|
| Thiếu, thừa, lệch, bắc cầu | AOI hoặc camera sau lò | Thiếu bi sau lò mà trước lò đủ: bi rơi trên đường đi hoặc không ướt pad |
| Đường kính, chiều cao bi | Đo 3D hoặc đo mẫu | Chiều cao lệch theo vùng: lẫn cỡ bi, flux không đều, cong vênh |
| Độ đồng phẳng (coplanarity) | Đo 3D toàn mảng bi | Giới hạn theo bản vẽ package; ví dụ ở trên là 0,15 mm cho một package pitch 1,0 mm |
| Ball shear | Cắt từng bi bằng dao cắt, đo lực và xem dạng gãy (JEDEC JESD22-B117) | Phép thử phá hủy, dùng để đánh giá quy trình và vật liệu; tiêu chuẩn không đặt tiêu chí đạt/không đạt |
| Cặn flux | Soi ngoại quan, kiểm tra độ sạch nếu quy trình yêu cầu | Đặc biệt quan trọng với flux tan trong nước |

**Đọc dạng gãy ball shear.** Gãy trong thân bi (bề mặt có dấu biến dạng dẻo) thường là dấu hiệu mối hàn tốt. Gãy ở mặt phân cách bi – pad (bề mặt phẳng, giòn) cần xem kỹ lớp IMC, bề mặt pad và profile lò. Nghiên cứu năm 2022 ở bảng trên ghi nhận gãy ở mặt phân cách hay gặp hơn khi cắt ở tốc độ thấp, và lực đỉnh của kiểu gãy này thấp hơn kiểu gãy trong thân bi khoảng 2–2,5 N. Vì vậy chỉ so lực shear giữa các lô khi tốc độ cắt, chiều cao dao và cỡ bi giống nhau.

## 6. Bảo dưỡng những chỗ hay gây lỗi

!!! warning "An toàn khi bảo dưỡng"
    - Dừng máy, khóa và treo thẻ (LOTO) nguồn điện, **xả khí nén và chân không** trước khi tháo đầu hút, pin tool hay với tay vào vùng trục chạy. Không bypass công tắc cửa để chạy thử; dùng chế độ bảo dưỡng của hãng.
    - Đầu hút và đầu pin di chuyển nhanh theo trục Z: chỉ jog tay với tốc độ thấp khi kiểm tra.
    - Flux và bụi bi hàn: đeo găng, kính theo SDS của flux; bi có chì xử lý và thải bỏ theo quy định chất thải của nhà máy. Lò reflow bi: chờ nguội trước khi mở, xem thêm phần an toàn ở bài [lò reflow](/back-end/reflow-oven/).

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Đầu hút bi | Thiếu bi lặp lại ở cùng vị trí | Vệ sinh lỗ hút theo lịch; kiểm tra lỗ mòn, đầu cong |
| Pin tool | Chấm flux to nhỏ không đều, cùng vị trí | Vệ sinh đầu pin, kiểm tra pin cong |
| Khay flux, dao gạt | Màng flux có vệt, chỗ dày chỗ mỏng | Vệ sinh khay, chỉnh khe dao gạt, thay flux theo giờ |
| Bể bi | Bi vón, bi xỉn màu, bụi hàn | Đậy kín khi dừng máy, dùng bi theo hạn sau khi mở lọ, vệ sinh bể |
| Bộ khử tĩnh điện | Bi thừa, bi dính đầu hút sau khi nhả | Kiểm tra thiết bị ion hóa theo lịch |
| Camera, đèn | Báo lỗi giả tăng | Vệ sinh ống kính, hiệu chuẩn bằng mẫu chuẩn |
| Bàn đỡ, băng tải | Strip kênh, bi rơi khi chuyển trạm | Vệ sinh cặn flux, keo trên bàn đỡ; kiểm tra rung băng tải |

## 7. Lỗi thường gặp và nguyên nhân

![Lỗi gắn bi hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Thiếu bi | Pad trống trước hoặc sau lò | Lỗ hút tắc, thiếu flux, rung băng tải, bi không ướt pad | Vệ sinh đầu hút, kiểm tra chấm flux, kiểm tra băng tải tới lò |
| Bi thừa | Bi lạc giữa các pad | Tĩnh điện, hút hai bi ở một lỗ, bi rơi từ đầu hút | Kiểm tra ion hóa, chân không hút, lỗ hút mòn |
| Lệch bi | Bi không ở giữa pad | Flux nhiều, căn chỉnh sai, strip cong, thổi nhả mạnh | Giảm flux, kiểm tra fiducial và bù giãn, kiểm tra chân không bàn đỡ |
| Bắc cầu | Hai bi dính nhau sau lò | Bi thừa lọt kiểm tra, bi lệch lớn, flux lan | Siết kiểm tra trước lò, giảm flux |
| Non-wet, bi không bám | Bi rời khỏi pad sau lò, bề mặt mối hàn xỉn | Pad oxy hóa, flux thiếu hoặc hết hoạt tính, bi oxy hóa, O₂ trong lò cao | Kiểm tra hạn flux, lô bi, profile, O₂, bề mặt pad |
| Chiều cao bi không đều | Đo 3D lệch theo vùng | Lẫn cỡ bi, lượng flux khác nhau, cong vênh | Kiểm tra lô bi, chấm flux, cong vênh từ khâu đúc |
| Cặn flux | Vệt loang, đổi màu quanh bi | Flux nhiều, rửa không sạch | Giảm flux, kiểm tra máy rửa |

!!! warning "Trước khi chỉnh máy gắn bi"
    Thiếu bi hay lệch bi tăng đột ngột thường bắt nguồn từ **vật tư hoặc strip**, không phải từ recipe: flux trong khay đã quá giờ, lọ bi mở quá lâu, strip sau đúc cong hơn bình thường. Kiểm tra ba thứ này và xem lỗi có lặp ở cùng vị trí đầu hút hay không. Lỗi cùng vị trí là đầu hút hoặc pin; lỗi rải rác là flux, bi hoặc strip.

## Tài liệu tham khảo

- IPC, [IPC-7095D: Design and Assembly Process Implementation for BGAs (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC-7095D.pdf) (cỡ bi, pitch, mục gắn bi và độ đồng phẳng)
- Texas Instruments, [Plastic Ball Grid Array (PBGA), Application Report SSZA002](https://ti.com/lit/pdf/ssza002) (pitch, hợp kim bi, ba lần reflow theo J-STD-020)
- Analog Devices, [Bản vẽ package CSP_BGA 196 bi, BC-196-2](https://www.analog.com/media/en/package-pcb-resources/package/53689996208570bc_196_2.pdf) (pitch 1,0 mm, độ đồng phẳng 0,15 mm, JEDEC MO-192)
- Indium Corporation, [BGA Ball Attach](https://www.indium.com/blog/ball-attach.php) (các bước gắn bi, pin transfer, rửa flux bằng nước khử ion)
- Indium Corporation, [trang sản phẩm flux gắn bi (ball-attach)](https://indium.com/products/fluxes/semiconductor-fluxes/ball-attach) (flux rửa nước và no-clean, pin transfer và in)
- IPC, [Understanding and Reducing the Head-in-Pillow Defect](https://www.electronics.org/system/files/technical_resource/E6%26S10_01.pdf) (bề mặt bi oxy hóa, cong vênh, flux gắn bi, nitơ)
- JEDEC, [JESD22-B117: Solder Ball Shear (trang mô tả)](https://standards.globalspec.com/std/1685708/jedec-jesd-22-b117) (phạm vi phép thử ball shear)
- Liang, Wang, He, Materials (2022), [Experimental and Statistical Study of the Fracture Mechanism of Sn96.5Ag3Cu0.5 Solder Joints via Ball Shear Test](https://mdpi.com/1996-1944/15/7/2455) (lực cắt theo tốc độ, dạng gãy)
