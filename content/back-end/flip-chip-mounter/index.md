---
title: "Flip Chip Mounter – lật chip, nhúng flux, đặt lên substrate"
date: 2026-12-15
tags: [flip chip, die attach, mounter, wafer feeder, flux, recipe, mass reflow]
summary: Máy gắn flip chip làm gì, cấu tạo, cách tách die khỏi băng, nhúng flux, tự căn chỉnh khi reflow, recipe chi tiết từng nhóm thông số và các lỗi hay gặp.
draft: false
---
Sau khi kem hàn được in và đo ở SPI, substrate đi vào **máy gắn flip chip**. Máy lấy từng die từ wafer, lật úp mặt có bump xuống, nhúng bump vào flux rồi đặt die lên đúng vị trí trên substrate. Ở bước này die **chưa được hàn**: flux có độ dính giữ die tại chỗ, còn mối hàn chỉ hình thành khi substrate đi qua lò reflow. Cách làm này gọi là *mass reflow*.

![Vị trí máy gắn flip chip trong line](h0-vi-tri-line.svg)

Đây là máy quyết định phần lớn chất lượng mối nối giữa die và substrate. Die lệch, nghiêng, thiếu flux hay bị nứt khi tách khỏi băng đều sinh ra ở đây. Khác với linh kiện SMT thường, die flip chip đắt và không sửa được sau khi đã hàn.

Bài này lấy một dòng **máy gắn flip chip tốc độ cao dùng cho mass reflow** làm tham chiếu (giấu tên), có wafer feeder đi kèm. Nguyên lý chung giống nhau giữa các hãng.

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ gắn một die](h1-chu-ky.svg)

1. **Chọn die:** wafer đã cắt nằm trên băng dính căng trong vòng wafer. Máy đọc [wafer map](/back-end/wafer-map/) (bản đồ die tốt / xấu từ khâu test) để chỉ lấy die tốt.
2. **Tách và nhấc die:** cụm ejector bên dưới đẩy kim lên để bóc băng khỏi mặt sau die, đầu pick hút die từ phía trên.
3. **Lật:** die được lật 180° để mặt có bump quay xuống, rồi chuyển sang bond head.
4. **Nhìn từ dưới lên:** camera nhìn lên chụp mặt bump, tính tâm và góc xoay của die, và có thể kiểm tra bump thiếu hoặc hỏng.
5. **Nhúng flux:** bond head hạ die xuống một lớp flux mỏng, đều, để mỗi bump dính một lượng flux.
6. **Đặt:** camera nhìn xuống đọc fiducial trên substrate, máy bù sai lệch rồi đặt die xuống với lực và tốc độ đã cài.

Một số máy chạy song song nhiều đầu, hoặc cho bộ nhúng flux làm việc độc lập trong lúc gantry chính làm việc khác, để không mất thời gian chờ flux. Theo một tài liệu ngành, nhúng flux ngay trên máy cộng thêm khoảng 1–2 giây cho mỗi lần đặt die, nên làm song song có ý nghĩa lớn với năng suất. Loại flux nhúng, vai trò giữ die và cách bảo quản: [Kem hàn và flux trên line flip chip](/material/kem-han-flux/).

## 2. Cấu tạo máy

![Cấu tạo máy gắn flip chip](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Wafer table, vòng wafer | Giữ wafer, dời die cần lấy về vị trí pick | Băng chùng, vòng wafer kẹp lệch, wafer map sai hướng |
| Ejector (kim, chụp) | Đẩy bóc die khỏi băng | Kim mòn, cong, đầu kim sắc; cao độ kim lệch so với mặt chụp |
| Đầu pick, bộ lật | Nhấc die, lật 180° | Nozzle mòn, bẩn, rò chân không; die dính lại trên nozzle |
| Bond head, trục Z | Đặt die với lực và vị trí đã cài | Cảm biến lực trôi, độ phẳng của nozzle so với bàn |
| Bộ nhúng flux | Tạo lớp flux dày đều để nhúng | Dao gạt mòn, flux khô dần, lớp flux không phẳng |
| Camera nhìn lên / nhìn xuống | Đo vị trí die và substrate | Ống kính bẩn, đèn yếu, hiệu chuẩn camera lệch |
| Băng tải, bàn kẹp | Giữ substrate phẳng, đúng vị trí | Hút chân không yếu, substrate cong, bàn không phẳng |

**Các dòng máy khác nhau ở đâu?**

- **Kiểu hàn:** máy mass reflow chỉ đặt die rồi để lò hàn cả loạt. Máy *thermocompression* (TCB) vừa ép vừa gia nhiệt từng die ngay trên đầu bond, dùng cho bump pitch rất nhỏ, nhưng chậm hơn nhiều.
- **Cách cấp die:** từ vòng wafer (phổ biến nhất cho sản lượng lớn), từ khay waffle hoặc từ băng tape. Khay và băng cần một bước chọn die riêng ở phía trước.
- **Cách cấp flux:** nhúng bump vào lớp flux, in flux lên substrate qua stencil, hoặc bơm flux. Máy gắn flip chip cho mass reflow thường có bộ nhúng flux tích hợp (quy trình *tacky flux*), vì in kem qua stencil khó làm ở pitch nhỏ: một bài tại IPC APEX 2002 nêu mốc khoảng 300 µm pitch.
- **Độ chính xác và tốc độ:** máy càng chính xác thì thường càng phải chạy chậm lại để trục ổn định trước khi đặt. Ví dụ đã công bố: một máy đạt khoảng 15.000 die/giờ ở độ chính xác 5 µm (3σ), và 3 µm khi giảm tốc.

## 3. Bên trong ba bước quan trọng nhất

### 3.1 Tách die khỏi băng

![Tách die hai giai đoạn](h3-tach-die.svg)

Die mỏng rất dễ nứt khi bị kim đẩy. Cách làm phổ biến là đẩy **hai giai đoạn**: kim lên một đoạn thấp, chờ một chút cho băng tự bóc dần từ các góc die, rồi mới lên hết hành trình trong lúc đầu pick nhấc die đi. Die càng lớn, thời gian chờ càng phải dài.

Kim nhọn có thể chọc thủng băng và làm mẻ mặt sau die. Vì vậy kim thường được bo tròn đầu, bố trí quanh chu vi die và luôn có một kim ở giữa. Lỗi ở bước này không phải lúc nào cũng nhìn thấy ngay: vết nứt nhỏ ở mặt sau die có thể chỉ lộ ra sau khi chạy thử độ tin cậy.

### 3.2 Nhúng flux

![Nhúng flux](h4-nhung-flux.svg)

Bộ nhúng flux là một khay quay hoặc trượt, có dao gạt để tạo lớp flux phẳng với độ dày cài trước. Bump chạm đáy lớp flux, dừng một khoảng ngắn rồi nhấc lên. Lượng flux trên mỗi bump phụ thuộc chủ yếu vào **độ dày lớp flux so với chiều cao bump**.

Một nghiên cứu trên die 88 I/O đã thử ba độ sâu nhúng 25, 45 và 65 µm. Tăng từ 25 lên 45 hoặc 65 µm làm yield tăng khoảng 15%, và 45 µm cho kết quả tốt nhất (yield chip 98%). Tính ra, độ sâu nhúng tối ưu khoảng 35–45% chiều cao bump, với thời gian nhúng khoảng 1 giây; thời gian dừng thử từ 0,3 đến 2 giây gần như không ảnh hưởng tới yield. Bài tại IPC APEX 2002 nói trên lại đặt lớp flux bằng 50% chiều cao bump. Đây là kết quả cho từng tổ hợp die, flux và quy trình cụ thể, không phải con số dùng chung.

!!! note "Flux imprint test"
    Cách kiểm tra nhanh lớp flux: cho máy nhúng một die rồi đặt lên một tấm kính hoặc tấm thử, sau đó xem dấu flux mà từng bump để lại. Dấu không đều giữa các vùng của die cho thấy lớp flux không phẳng hoặc nozzle không song song với khay.

### 3.3 Tự căn chỉnh khi reflow

![Tự căn chỉnh](h5-tu-can-chinh.svg)

Khi hàn nóng chảy, sức căng bề mặt của hàn lỏng kéo die về giữa các pad. Nhờ vậy, máy gắn không cần đặt hoàn hảo tuyệt đối.

- Một tài liệu ngành nêu bump có thể lệch tới **25% so với kích thước pad** mà vẫn tự căn chỉnh được; giá trị tuyệt đối tùy đường kính pad và bump. Phần lớn máy gắn flip chip đạt độ lặp lại khoảng ±10 µm hoặc tốt hơn.
- Một bài khác nêu hướng dẫn chung là lệch **không quá 20% so với tâm pad** (nhiều nơi nhắm 10%). Thí nghiệm của bài cho lệch tới 55% và thấy tự căn chỉnh vẫn bù được tới khoảng 40% mà yield chưa giảm.

Không nên dựa vào tự căn chỉnh để che cho máy gắn đang trôi vị trí. Die lớn, nặng, ít bump, flux thiếu hoặc pad bẩn đều làm khả năng tự kéo về kém đi.

## 4. Recipe: chương trình gắn die

Recipe của máy gắn flip chip lưu toàn bộ cài đặt cho **một tổ hợp die + substrate + flux**. Đổi một trong ba thứ đó là phải xem lại recipe. Một recipe gồm 7 nhóm:

![Các nhóm thông số trong recipe](h6-man-hinh-recipe.svg)

### 4.1 Substrate và fiducial

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước strip / panel | Theo bản vẽ substrate | Sai kích thước thì kẹp lệch, chân không không kín |
| Tọa độ từng vị trí die | Từ dữ liệu CAD | Kiểm tra gốc tọa độ và chiều xoay trước khi chạy |
| Fiducial toàn strip và cục bộ | Fiducial cục bộ gần từng vị trí die nếu có | Fiducial cục bộ bù được giãn nở và cong của substrate |
| Bad mark | Bỏ qua vị trí bị đánh dấu | Phải khớp với cách đánh dấu ở khâu trước |
| Chân không giữ substrate | Ngưỡng báo lỗi rõ ràng | Substrate cong làm hở chân không, die đặt lệch hoặc nghiêng |

### 4.2 Wafer và wafer map

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước die, bước cắt | Theo dữ liệu wafer | Sai bước cắt thì máy đi lệch dần trên wafer |
| Wafer map | Định dạng và hướng đúng với wafer | Sai hướng map là lấy nhầm die xấu |
| Điểm tham chiếu trên wafer | Die mốc hoặc góc wafer | Kiểm tra lại sau mỗi lần thay wafer |
| Thứ tự lấy die | Theo hàng, tránh để die lẻ cô lập | Die cuối cùng trên băng chùng khó lấy hơn |

### 4.3 Tách và nhấc die

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu ejector, số kim | Kim phủ ít nhất khoảng 80% chu vi die, luôn có kim giữa | Kim phải hợp với kích thước die |
| Đầu kim | Bo tròn | Kim nhọn dễ đâm thủng băng, mẻ mặt sau die |
| Độ cao kim giai đoạn 1 và thời gian chờ | Thấp, chờ đủ để băng bóc ở góc | Die lớn cần chờ lâu hơn |
| Độ cao kim cuối, tốc độ đẩy | Vừa đủ tách die | Cao quá hoặc nhanh quá dễ nứt die |
| Nozzle pick | Vật liệu chống tĩnh điện | Die bump kín mặt và lớn cần đầu mềm để giữ chân không |
| Ngưỡng chân không xác nhận có die | Đặt theo thử nghiệm | Ngưỡng sai: không phát hiện được die rơi |

### 4.4 Vision

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Ánh sáng camera nhìn lên | Đủ tương phản cho bump | Bump bóng dễ cháy sáng, cần chỉnh độ sáng và góc đèn |
| Kiểm tra bump | Bật khi die đắt hoặc bump hay lỗi | Bắt được bump thiếu, hỏng trước khi đặt |
| Ánh sáng camera nhìn xuống | Theo vật liệu fiducial | Đổi màu đèn (trắng sang đỏ chẳng hạn) có thể giúp đọc fiducial khó |
| Dung sai góc xoay và vị trí | Theo yêu cầu sản phẩm | Vượt ngưỡng thì bỏ die, không đặt bừa |

### 4.5 Flux

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ dày lớp flux | Một tỉ lệ của chiều cao bump, xác định bằng thử nghiệm | Ví dụ đã công bố: khoảng 35–45% chiều cao bump; một bài khác dùng 50% |
| Thời gian nhúng, thời gian dừng | Nhúng khoảng 1 giây trong ví dụ đã công bố | Dừng 0,3–2 giây gần như không đổi yield; dừng lâu chỉ làm chậm máy |
| Chu kỳ gạt lại flux | Theo số lần nhúng | Flux bị bump lấy đi để lại vết lõm, cần gạt lại |
| Thời gian sử dụng flux trên khay | Theo khuyến cáo của nhà sản xuất flux | Flux khô dần làm thay đổi lượng flux lấy lên |
| Loại flux | Đúng loại cho vật liệu bump và quy trình làm sạch | Flux "no-clean" vẫn có thể để lại cặn nếu dùng quá nhiều |

### 4.6 Đặt die

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lực đặt | Đủ để bump chạm flux trên pad, không ép bẹp bump | Ví dụ đã công bố thử 100–500 g cho die 88 I/O: lực ít ảnh hưởng tới yield, khoảng 500 g là tốt nhất; die nhiều I/O có thể cần lực lớn hơn |
| Tốc độ hạ cuối | Chậm khi gần chạm | Hạ nhanh dễ làm die trượt hoặc nảy |
| Thời gian giữ sau khi chạm | Ngắn | Đủ để flux giữ die trước khi nhả chân không |
| Bù vị trí X/Y/θ | Theo kết quả kiểm tra [Pre-AOI](/back-end/pre-aoi/) | Chỉ bù khi xu hướng lệch đã ổn định, không bù theo từng điểm lẻ |
| Độ phẳng nozzle so với bàn | Kiểm tra định kỳ | Lệch phẳng là nguyên nhân chính gây nghiêng die |

### 4.7 Kiểm tra và ngoại lệ

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Hành động khi pick hỏng | Thử lại một lần rồi bỏ qua die | Thử lại nhiều lần trên một die dễ làm hỏng die bên cạnh |
| Hành động khi die vượt dung sai vision | Bỏ die vào khay loại | Không đặt die có bump hỏng |
| Ghi dữ liệu | Lưu vị trí wafer của từng die đã đặt | Cần để truy ngược khi có lỗi ở cuối line |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – loại die – loại substrate – loại flux*.
    - Sao lưu trước khi sửa, ghi lại người sửa, giá trị cũ → mới, lý do.
    - Đổi lô flux, đổi loại băng dính wafer hoặc đổi độ dày die là phải chạy lại thử nghiệm tách die và flux imprint.
    - Không chỉnh offset đặt die theo một vài điểm lẻ; dựa vào xu hướng từ Pre-AOI.

## 5. Bảo dưỡng những chỗ hay gây lỗi

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Kim ejector | Tỉ lệ pick hỏng tăng, die nứt mặt sau | Kiểm tra mòn, cong; thay theo số lần dùng |
| Nozzle pick / bond | Die dính lại, chân không yếu, die đặt nghiêng | Vệ sinh, kiểm tra mòn và độ phẳng, thay định kỳ |
| Khay flux, dao gạt | Dấu flux không đều trên tấm thử | Vệ sinh, kiểm tra mòn dao gạt, đo lại độ dày lớp flux |
| Camera | Đọc fiducial chập chờn, độ lệch tăng dần | Lau kính, hiệu chuẩn lại camera theo quy trình của hãng |
| Bàn kẹp substrate | Die nghiêng hoặc lệch ở cùng một vị trí | Kiểm tra độ phẳng, lỗ hút chân không bị bít |

## 6. Lỗi thường gặp và nguyên nhân

![Các lỗi hay gặp](h7-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Lệch vị trí | Offset X/Y/θ vượt ngưỡng ở Pre-AOI | Hiệu chuẩn camera lệch, fiducial đọc sai, substrate giãn | Hiệu chuẩn lại, kiểm tra fiducial, dùng fiducial cục bộ |
| Nghiêng die | Một cạnh die cao hơn, hở mối hàn một phía | Nozzle không phẳng, substrate cong, bump cao không đều | Kiểm tra độ phẳng nozzle và bàn, đo độ cong substrate |
| Nứt, mẻ die | Vết nứt ở mép hoặc mặt sau | Thông số ejector sai, kim mòn, lực đặt quá lớn | Chỉnh hai giai đoạn đẩy, thay kim, giảm lực |
| Thiếu flux | Hở mối hàn (non-wet) sau reflow | Lớp flux mỏng, flux khô, dao gạt mòn | Đo lại lớp flux, thay flux, kiểm tra dao gạt |
| Dư flux | Flux tràn ra ngoài die, cặn sau reflow | Lớp flux dày, nhúng sâu | Giảm độ dày lớp flux, kiểm tra ảnh hưởng tới underfill |
| Mất die, die rơi | Vị trí trống trên substrate | Chân không yếu, die dính lại trên nozzle | Kiểm tra chân không, vệ sinh nozzle, chỉnh ngưỡng xác nhận |

!!! warning "Trước khi chỉnh offset"
    Pre-AOI báo lệch chưa chắc là máy gắn lệch. Hãy kiểm tra Pre-AOI đo đúng chưa (ánh sáng, điểm tham chiếu), và substrate có bị cong hoặc giãn bất thường không. Chỉnh offset máy gắn theo một phép đo sai sẽ làm cả lô lệch theo.

!!! note "Xử lý sự cố"
    Cách đọc kiểu lệch, khoanh vùng nứt die, kiểm flux và tách non-wet do máy hay do substrate: [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/).

!!! note "Đọc thêm"
    - [Wafer Sort – kiểm từng die trên wafer](/back-end/wafer-sort/) – wafer map và bin được tạo ra thế nào, cái gì phải khớp khi nạp map

## Tài liệu tham khảo

- Semiconductor Digest, [The Back-end Process: Step 2 – Die Placement](https://sst.semiconductor-digest.com/?p=35636) (cách cấp die, tách die, cấp flux, tự căn chỉnh)
- B. J. Lewis, I-Connect007, [Increased Yield and Reliability of the Flip Chip Process](https://iconnect007.com/article/52461/increased-yield-and-reliability-of-the-flip-chip-process/52464/smt) (độ sâu nhúng flux, lực đặt, độ lệch)
- IPC APEX 2002, M. Nikeschina, H. Emmen, [Chip Scale Package and Flip Chip Assembly Using Tacky Flux](https://www.electronics.org/system/files/technical_resource/E20%2600010.pdf)
- Chip Scale Review, số Jul–Aug 2020, [trang 42](https://chipscalereview.com/wp-content/uploads/flipbook/5/files/basic-html/page42.html) (máy gắn flip chip tốc độ cao, flux imprint test)
- Justia Patents, [Flip chip device assembly machine (US 2005/0045914)](https://patents.justia.com/patent/20050045914) (bộ nhúng flux độc lập, độ phẳng bàn giữ)
- Averroes, [Flip Chip Bonding: How Flip Chips Are Bonded, How Bumps Fail and How They Are Inspected](https://averroes.ai/blog/flip-chip-bonding)
