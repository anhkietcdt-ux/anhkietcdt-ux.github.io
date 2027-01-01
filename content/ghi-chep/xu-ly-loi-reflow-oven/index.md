---
title: "Xử lý lỗi lò reflow: profile trôi, O₂ cao, flux nhỏ giọt và non-wet"
date: 2026-12-20
tags: [reflow, profile nhiệt, N2, thermocouple, cong vênh, troubleshooting]
summary: Sổ tay xử lý lỗi cho lò reflow ở line flip chip - cách tách lỗi do lò khỏi lỗi do máy gắn hay vật liệu, kiểm thermocouple trước khi sửa profile, tìm vùng thiếu nitơ, cặn flux ở vùng nguội, non-wet do mất cân bằng nhiệt, các nhóm alarm, PM liên quan và checklist sau khi xử lý.
draft: false
---
Bài này đi sau bài [Reflow Oven](/back-end/reflow-oven/). Bài máy đã có phần nền: profile bốn vùng, cấu tạo lò, cửa sổ profile theo tiêu chuẩn công khai và bảng lỗi hàn tóm tắt. Ở đây mình không nhắc lại những phần đó. Bài này tập trung vào **cách khoanh vùng**: lỗi hàn thấy sau lò có phải do lò không, nếu do lò thì do cụm nào, và kiểm theo thứ tự nào. Phần phương pháp chung (an toàn, Is/Is-Not, đổi từng biến một) xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

Thư mục tài liệu của mình chưa có manual cho lò reflow. Bài dựa trên nguồn công khai (tiêu chuẩn IPC, bài kỹ thuật của hãng vật liệu và thiết bị đo profile, bài báo hội nghị) cùng suy luận kỹ thuật có giải thích. Con số nào không ghi nguồn thì chỉ là ví dụ minh họa.

![Những điểm hay phát sinh lỗi trên lò reflow đối lưu](t0-tong-quan.svg)

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- **Nhiệt.** Buồng lò, tấm thổi khí, xích băng tải và strip vừa ra lò đều rất nóng. Lò có khối nhiệt lớn nên nguội chậm. Tắt gia nhiệt và chờ nguội theo hướng dẫn của hãng, đo lại nhiệt độ bề mặt rồi mới thò tay vào. Đeo găng chịu nhiệt khi lấy strip kẹt.
- **Nitơ.** Nitơ không màu, không mùi và chiếm chỗ oxy. Không chui đầu vào buồng lò hoặc gầm lò khi đang cấp nitơ. Khi làm việc trong buồng, khóa van nitơ cấp vào lò. Nếu khu vực có cảm biến oxy môi trường thì để ý cảnh báo của nó.
- **Năng lượng khác.** Nắp lò thường nâng bằng cơ cấu điện hoặc khí, băng tải chạy bằng xích. LOTO cả điện và khí theo [quy trình chung](/ghi-chep/quy-trinh-xu-ly-su-co/), chèn chốt an toàn nắp trước khi làm việc bên dưới.
- **Cặn flux.** Cặn trong vùng nguội và bộ thu hồi flux dính và có tính ăn mòn. Đeo găng và kính khi vệ sinh, dùng dung môi theo hướng dẫn của hãng lò và hãng flux.

### 1.2 Thu thập thông tin

- Lỗi phát hiện ở đâu: Post-AOI, [X-ray](/back-end/x-ray/), [CSAM](/back-end/csam/), test điện? Tỉ lệ bao nhiêu, bắt đầu từ strip nào, lô nào?
- Vị trí lỗi: die nào trên strip, bump nào trên die (góc, mép, giữa), lane nào. Đánh dấu lên sơ đồ strip.
- Recipe lò và tốc độ băng tải lúc chạy lô lỗi. So với recipe đã duyệt.
- **Log nhiệt độ vùng và O₂** trong khoảng thời gian chạy lô lỗi. Log nói được lò có ổn định lúc đó không.
- Lần đo profile gần nhất: khi nào, kết quả, có nằm trong cửa sổ không.
- Thay đổi gần đây: PM, vệ sinh vùng nguội, mở nắp, thay quạt hay điện trở, đổi flux, đổi substrate, đổi carrier, đổi model, lò vừa khởi động lại.

### 1.3 Câu hỏi đầu tiên: lỗi do lò hay do công đoạn trước?

![Cây quyết định khoanh vùng lỗi hàn sau lò](t1-cay-quyet-dinh.svg)

Lò reflow là nơi lỗi **lộ ra**, nhưng chưa chắc là nơi lỗi **sinh ra**. Một die lệch hay thiếu flux từ máy gắn đi qua lò vẫn ra mối hàn hở. Vì vậy hãy đi theo thứ tự trong hình:

1. Xem dữ liệu [Pre-AOI](/back-end/pre-aoi/) của chính lô đó. Nếu trước lò đã lệch, nghiêng hay thiếu flux thì sang bài [xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/).
2. Đo lại profile bằng strip mẫu (golden board) và so với profile mốc.
3. Xem log O₂ của lô đó.
4. Nhìn **vị trí** lỗi. Lỗi theo vị trí (góc die, mép strip, một lane) thường chỉ ra phân bố nhiệt hoặc cong vênh. Lỗi rải đều, ngẫu nhiên hay chỉ ra vật liệu.

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    - **Máy:** profile đo được lệch khỏi mốc dù recipe không đổi; O₂ cao; băng tải trôi tốc độ.
    - **Vật liệu:** lỗi đi theo lô substrate, lô flux hay lô wafer; đổi lô thì hết.
    - **Recipe:** chạy sai recipe hoặc recipe mới chưa được xác nhận bằng profile đo.
    - **Thao tác:** chạy hàng khi lò chưa ổn định sau đổi recipe, đặt strip sát nhau, quên bật đỡ giữa.

## 2. Bảng tra nhanh

### 2.1 Chất lượng mối hàn

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Non-wet rải trên toàn strip | Profile thiếu nhiệt (đỉnh hoặc TAL thấp); O₂ cao; flux thiếu từ máy gắn | Log nhiệt độ vùng và O₂ → Pre-AOI → đo profile | Sửa đúng nguyên nhân (mục 3.1, 3.2); không tăng nhiệt bừa | Đo profile xác nhận theo lịch; báo động O₂ |
| Non-wet, head-in-pillow ở góc die lớn | Strip hoặc package cong khi nóng; ΔT trên–dưới lớn; đỡ giữa sai | Vị trí lỗi trên die → ΔT trên–dưới trong profile → cách đỡ strip | Mục 3.4 | Theo dõi độ cong substrate theo lô |
| Lỗi chỉ ở một mép strip hoặc một lane | Phân bố nhiệt ngang không đều; ray che nhiệt; quạt một bên yếu | Gắn thermocouple ở hai mép, đo profile | Kiểm quạt, tấm thổi khí bên đó; cân lại | Profile luôn có điểm đo ở mép |
| Void tăng trên X-ray | Profile đổi (soak, tốc độ tăng nhiệt); flux đổi lô; O₂ đổi | So profile hiện tại với mốc → lô flux | Đưa profile về mốc; làm việc với kỹ sư quy trình nếu cần đổi | Không đổi profile khi chưa đánh giá void |
| Die lệch, xoay sau lò dù Pre-AOI tốt | Đối lưu quá mạnh ở vùng đầu khi flux chưa giữ chắc; rung băng tải | So Pre-AOI với Post-AOI theo từng die → tốc độ quạt vùng đầu | Đưa tốc độ quạt về giá trị đã duyệt; kiểm rung xích | Khóa thông số quạt trong recipe |
| Vết bẩn, giọt cặn trên die hoặc strip | Flux ngưng tụ ở vùng nguội nhỏ giọt | Nhìn trần vùng nguội và bộ thu hồi flux | Mục 3.3 | Vệ sinh vùng nguội theo lịch |
| Hạt hàn, flux bắn quanh die | Tăng nhiệt quá nhanh; flux nhiều | Tốc độ tăng nhiệt trên profile đo | Đưa về cửa sổ khuyến cáo của flux | Đo profile sau mỗi lần sửa vùng đầu |

### 2.2 Nhiệt và profile

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Profile đo lệch mốc, recipe không đổi | Thermocouple bong; quạt yếu; điện trở yếu; băng tải trôi | Mục 3.1: kiểm thermocouple trước, rồi tới lò | Sửa đúng cụm hỏng, đo lại | Profile mốc lưu kèm ngày, strip mẫu, vị trí đầu đo |
| Một vùng không đạt nhiệt cài, báo nhiệt thấp | Điện trở đứt hoặc yếu; rơ le bán dẫn hỏng; cảm biến vùng hỏng | Dòng điện của điện trở → tín hiệu điều khiển → cảm biến | Thay phần hỏng (đúng quy trình an toàn điện) | Ghi dòng điện điện trở trong PM |
| Vùng vượt nhiệt cài | Rơ le bán dẫn chập; cảm biến lệch; vùng kế bên quá nóng | Xem vùng có tắt được không khi giảm nhiệt cài | Thay rơ le hoặc cảm biến | Ngưỡng báo động không đặt quá rộng |
| Kết quả profile nhảy giữa các lần đo | Thermocouple gắn bằng Kapton, đầu đo bong; strip mẫu đã qua quá nhiều chu kỳ | Đo ba lần liên tiếp, cùng strip, cùng vị trí | Gắn lại đầu đo; thay strip mẫu | Quy định cách gắn và số chu kỳ tối đa của strip mẫu |
| Lò lâu ổn định sau đổi recipe | Chênh lệch nhiệt cài lớn giữa hai recipe; quạt, điện trở yếu | Thời gian từ lúc đổi tới khi tất cả vùng ổn định | Sắp lịch đổi model hợp lý; kiểm điện trở | Ghi thời gian ổn định chuẩn của từng cặp recipe |

### 2.3 Khí quyển nitơ

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| O₂ cao hơn ngưỡng | Áp hoặc lưu lượng nitơ nguồn thấp; rò ở nắp, cửa; rèm khí cửa vào/ra yếu | Áp nguồn → lưu lượng từng nhánh → gioăng nắp → rèm khí | Mục 3.2 | Kiểm gioăng nắp trong PM |
| O₂ màn hình đẹp nhưng lỗi oxy hóa vẫn có | Cảm biến chỉ lấy mẫu một điểm; vùng khác thiếu nitơ | Đo O₂ dọc đường băng tải | Mục 3.2 | Đo O₂ dọc lò sau mỗi lần sửa đường nitơ |
| Tiêu thụ nitơ tăng dần | Rò ở đường ống, khớp nối; lưu lượng bị chỉnh tay lên để bù rò | So lưu lượng hiện tại với mốc | Tìm rò, đưa lưu lượng về mốc | Ghi lưu lượng nitơ trong log ngày |
| O₂ nhảy lên mỗi khi strip vào | Rèm khí cửa vào yếu; strip kéo khí vào | Xem O₂ theo thời gian so với lúc strip vào | Chỉnh rèm khí theo hướng dẫn hãng | Không để cửa vào bị chặn hay hở thêm |

### 2.4 Băng tải và cơ khí

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Strip kẹt hoặc rơi trong lò | Ray không song song; độ rộng ray sai; strip cong; đỡ giữa vướng | Đo độ rộng ray ở đầu, giữa, cuối lò (khi nguội) | Cân lại ray, chỉnh đỡ giữa | Đo độ song song ray trong PM |
| Tốc độ băng tải lệch cài đặt | Xích giãn, bánh răng mòn; encoder bẩn; đặt sai | Đo thời gian một vật đi qua quãng đã biết | Căng xích, thay phần mòn, hiệu chuẩn | Kiểm tốc độ theo lịch |
| Strip cong hoặc có vết kẹp sau lò | Ray hẹp quá kẹp strip khi giãn nở | Đo độ rộng ray so với strip | Chỉnh độ rộng ray | Có bảng độ rộng ray theo từng sản phẩm |
| Đếm strip vào và ra không khớp | Strip kẹt bên trong; cảm biến cửa ra bẩn | Mở quan sát buồng (khi an toàn) → cảm biến | Lấy strip ra, vệ sinh cảm biến | Không reset alarm khi chưa tìm thấy strip |

### 2.5 Điều khiển và dữ liệu

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Log nhiệt độ hoặc O₂ bị trống | Ổ đĩa đầy; mất kết nối với hệ thống nhà máy | Dung lượng ổ → kết nối mạng | Giải phóng, khôi phục kết nối; báo khách khoảng dữ liệu bị mất | Kiểm log trong checklist ngày |
| Recipe trên lò khác recipe đã duyệt | Sửa tay không lưu bản; đổi model chọn nhầm | So từng thông số với bản đã duyệt | Nạp lại bản đã duyệt | Phân quyền sửa recipe, lưu lịch sử thay đổi |

## 3. Bốn lỗi điển hình, phân tích kỹ

### 3.1 Profile trôi dù recipe không đổi

![Gắn thermocouple đúng và sai](t2-gan-thermocouple.svg)

Khi profile đo được khác mốc, phản xạ hay gặp là sửa nhiệt độ cài. Trước khi làm vậy, hãy chắc rằng **phép đo** đúng.

**Bước 1: kiểm thermocouple và cách đo.**

- Theo khuyến nghị của một hãng vật liệu hàn, cách gắn tốt nhất là hàn đầu đo vào mối hàn bằng hợp kim nhiệt độ nóng chảy cao. Nếu không hàn được thì dùng keo dẫn nhiệt hoặc băng nhôm. Không dùng riêng băng Kapton vì nó cách nhiệt, chỉ dán Kapton đè lên băng nhôm để giữ thêm và không phủ lên đầu đo.
- Một bài so sánh công bố tại hội nghị (thử nghiệm nhỏ, bốn board) cho thấy: so với cách hàn, băng nhôm lệch nhiệt độ đỉnh trung bình khoảng 3 °C, còn băng Kapton thì mọi đầu đo đều bị nhấc lên trong lúc đo và kết quả không lặp lại. Keo dẫn nhiệt giòn đi sau một lần đo, phải gắn lại.
- Bộ ghi profile đặt cách strip ít nhất một chiều dài strip để khối nhiệt của nó không ảnh hưởng kết quả. Dây đầu đo dài bằng nhau và bó gọn.
- Đo lại ba lần liên tiếp trên cùng strip. Nếu ba lần khác nhau nhiều thì vấn đề nằm ở phép đo, chưa nói gì được về lò.

![Profile hôm nay so với profile mốc](t3-profile-troi.svg)

**Bước 2: đọc hình dạng phần lệch.** So sánh từng đoạn với profile mốc:

| Kiểu lệch | Hướng nghi ngờ |
|---|---|
| Cả đường lệch đều, mọi vùng cùng thấp hoặc cùng cao, thời gian giãn ra hoặc co lại | Tốc độ băng tải trôi |
| Lệch bắt đầu từ một vùng rồi kéo theo các vùng sau | Vùng đó: điện trở, rơ le, cảm biến, quạt |
| Đường dốc lên chậm hơn trên toàn lò nhưng nhiệt độ vùng hiển thị vẫn đúng | Truyền nhiệt giảm: quạt yếu, tấm thổi khí bẩn hoặc tắc |
| Chỉ một điểm đo lệch | Đầu đo đó, hoặc vật liệu tại vị trí đó |

**Bước 3: kiểm lò.** Đo tốc độ băng tải. Xem dòng điện điện trở và tốc độ quạt của vùng nghi ngờ. Nhìn tấm thổi khí có bị cặn bám không.

**Bước 4: sửa rồi đo lại.** Sửa phần cứng hỏng trước. Chỉ chỉnh nhiệt độ cài khi phần cứng đã đúng mà profile vẫn cần điều chỉnh, và việc chỉnh phải được kỹ sư quy trình của khách đồng ý.

!!! warning "Sai lầm hay gặp"
    - Tăng nhiệt độ cài để bù quạt yếu. Profile tạm đúng, nhưng lò mất ổn định và lần sau quạt yếu thêm thì lại lệch.
    - So profile đo bằng strip mẫu khác, vị trí đầu đo khác với profile mốc rồi kết luận lò trôi.
    - Không ghi lại cách gắn thermocouple, nên lần đo sau không lặp lại được điều kiện.

### 3.2 O₂ cao, hoặc O₂ đẹp mà vẫn oxy hóa

![Mức O₂ theo từng vùng so với điểm đặt cảm biến](t4-o2-theo-vung.svg)

Cảm biến O₂ của lò thường lấy mẫu tại một hoặc vài điểm. Số trên màn hình là O₂ **tại điểm đó**, không phải trên toàn đường đi của strip.

Một case study công khai của hãng thiết bị đo profile mô tả: đường ống nitơ bên trong lò bị nối sai nên không cấp đều cho các vùng. Cảm biến cố định nằm ở vùng được thổi tốt, đọc khoảng 900 ppm. Khi đo O₂ bằng thiết bị chạy dọc theo băng tải, vài vùng lên trên 10.000 ppm.

**Các bước:**

1. Kiểm nguồn: áp và lưu lượng nitơ vào lò, so với mốc. Hỏi phía nhà máy có thay đổi gì ở hệ thống cấp khí không.
2. Kiểm lưu lượng từng nhánh vào từng vùng (nếu lò có đồng hồ lưu lượng theo nhánh).
3. Kiểm rò: gioăng nắp, khớp nối ống, cửa quan sát, nắp vệ sinh vừa mở ra đóng lại.
4. Kiểm rèm khí cửa vào và ra. Đây là chỗ khí ngoài dễ lọt vào nhất.
5. Đo O₂ dọc theo băng tải nếu có thiết bị. Nếu không có, ít nhất hiệu chuẩn hoặc đối chiếu cảm biến O₂ của lò.
6. Sau khi mở nắp bảo dưỡng: chờ O₂ về ngưỡng rồi mới chạy hàng.

!!! warning "Sai lầm hay gặp"
    - Tăng lưu lượng nitơ cho tới khi số O₂ đẹp, không tìm chỗ rò. Tốn khí mà vùng thiếu nitơ vẫn thiếu.
    - Tin hoàn toàn vào một cảm biến chưa hiệu chuẩn.

### 3.3 Flux nhỏ giọt, vết bẩn trên die

![Vùng làm nguội sạch và vùng làm nguội có cặn flux](t5-flux-nho-giot.svg)

Hơi flux bay ra trong vùng nóng sẽ ngưng tụ khi gặp bề mặt lạnh hơn, nhiều nhất ở vùng làm nguội. Một bài kỹ thuật trên tạp chí ngành SMT mô tả cặn này dính, có tính ăn mòn, làm giảm hiệu quả làm nguội, và có thể nhỏ giọt xuống board và băng tải. Bài đó cũng nêu ví dụ một nhà máy phải vệ sinh vùng nguội ba tháng một lần, rồi dày lên gần mỗi tháng khi sản lượng tăng. Tần suất thực tế phụ thuộc lượng flux và sản lượng.

Ở line flip chip, giọt cặn trên die hay strip là chuyện lớn: nó có thể cản underfill chảy và bám dính, và làm khó khâu [deflux](/back-end/deflux/).

**Các bước:**

1. Nhìn vết bẩn: màu hổ phách, dạng giọt tròn rơi từ trên xuống thì gần như chắc chắn là cặn ngưng tụ từ lò. Nếu là cặn quanh chân bump thì đó là cặn flux của chính sản phẩm, hướng xử lý khác (xem bài [Reflow Oven](/back-end/reflow-oven/) mục lỗi).
2. Dừng lò, chờ nguội, LOTO. Kiểm trần vùng nguội, bộ trao đổi nhiệt, bộ thu hồi flux, đường xả.
3. Vệ sinh theo hướng dẫn của hãng lò. Thay lọc của bộ thu hồi.
4. Kiểm áp xả hoặc lưu lượng hút của bộ thu hồi. Hút yếu thì cặn quay lại nhanh.
5. Khoanh vùng sản phẩm: các strip chạy từ lúc bắt đầu thấy vết bẩn cần được kiểm lại.

!!! warning "Sai lầm hay gặp"
    - Chỉ lau phần nhìn thấy được ở cửa ra, không vệ sinh bộ trao đổi nhiệt và bộ thu hồi. Vài ngày sau lại nhỏ giọt.
    - Đổi sang flux nhiều chất rắn hơn mà không tăng tần suất vệ sinh.

### 3.4 Non-wet, head-in-pillow theo vị trí: phần liên quan tới lò

![Cân bằng nhiệt trên–dưới và độ phẳng của strip](t6-can-bang-nhiet.svg)

Bài [xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/) đã có bảng đọc vị trí bump hở và cách tách lỗi máy gắn. Ở đây chỉ nói phần lò có thể góp vào.

Một bài báo kỹ thuật đăng trên thư viện IPC đo cong vênh package bằng shadow moiré khi nung tới 250 °C. Các tác giả cho rằng chênh lệch nhiệt độ giữa mặt trên và mặt dưới có thể gây cong vênh tương tự như chênh lệch hệ số giãn nở nhiệt giữa các vật liệu. Bài cũng nhắc rằng khi bề mặt không phẳng thì dễ có head-in-pillow, mối hở, bắc cầu. Trong một thử nghiệm sơ bộ có gradient nhiệt theo chiều ngang, package nghiêng về phía nóng hơn khi phía đó tới nhiệt độ hóa lỏng trước.

Từ đó, khi lỗi tập trung ở góc die hoặc một phía strip, những thứ cần kiểm ở lò là:

1. **ΔT trên–dưới:** gắn thermocouple cả mặt trên (die) và mặt dưới (substrate), xem chênh lệch ở vùng đỉnh. So với profile mốc.
2. **ΔT ngang:** đầu đo ở hai mép và giữa strip. Chênh lệch lớn giữa hai mép thì kiểm quạt, tấm thổi khí bên đó.
3. **Cách đỡ strip:** đỡ giữa có bật không, có chạm đúng chỗ không. Chỗ đỡ là chỗ tiếp xúc nhiệt.
4. **Khoảng cách giữa các strip** có đều không. Strip dồn sát làm tải nhiệt đổi.
5. **Độ cong substrate theo lô:** nếu lỗi đi theo lô substrate thì đo cong vênh theo nhiệt độ cùng kỹ sư quy trình và nhà cung cấp. Lò chỉ giảm được một phần.

!!! warning "Sai lầm hay gặp"
    Tăng nhiệt độ đỉnh hoặc kéo dài TAL để "cho bump chảy kịp". Nếu nguyên nhân là khe hở do cong vênh, thêm nhiệt thường làm strip cong thêm và tăng thời gian chịu nhiệt của substrate, lỗi không hết.

## 4. Các nhóm alarm theo cụm máy

Mã alarm và tên màn hình khác nhau giữa các hãng lò. Dưới đây là cách nhóm theo chức năng.

| Nhóm | Thường báo khi | Hướng xử lý |
|---|---|---|
| Nhiệt vùng | Vùng vượt ngưỡng cao hoặc thấp, đứt cảm biến, vùng không lên nhiệt | Bảng 2.2; giữ hàng đang trong lò lại để đánh giá |
| Quá nhiệt độc lập | Mạch bảo vệ quá nhiệt riêng tác động | Không reset khi chưa tìm ra nguyên nhân; kiểm rơ le bán dẫn và cảm biến vùng đó |
| Quạt | Quá dòng, mất tín hiệu tốc độ, rung | Kiểm vòng bi, cánh quạt, biến tần; đo lại profile sau khi sửa |
| Băng tải | Tốc độ lệch, quá tải, strip kẹt, đếm vào và ra không khớp | Bảng 2.4; tìm thấy strip rồi mới reset |
| Khí | O₂ cao, áp nitơ thấp, lưu lượng thấp | Mục 3.2 |
| Xả và thu hồi flux | Áp xả thấp, lọc tắc | Mục 3.3 |
| An toàn | Dừng khẩn, nắp mở, interlock | Tìm nguyên nhân; reset theo thứ tự hãng quy định |
| Mất điện | Nguồn chính mất | Nếu lò có bộ lưu điện cho băng tải thì kiểm strip đã ra hết chưa; strip nằm lâu trong lò nóng phải được đánh giá riêng |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Một tiêu chuẩn IPC về kiểm soát quá trình cho lò reflow đề cập việc lập profile mốc bằng board chuẩn, đo xác nhận định kỳ, tính độ lặp lại của lò, cùng các mục bảo dưỡng và hiệu chuẩn. Chu kỳ dưới đây chỉ là gợi ý tham khảo, cần theo hướng dẫn của hãng lò và quy định của khách.

| Việc | Liên quan lỗi | Chu kỳ gợi ý (tham khảo) | Dấu hiệu cần làm sớm |
|---|---|---|---|
| Đo profile xác nhận bằng strip mẫu | Profile trôi, non-wet | Theo quy định của khách; luôn đo sau PM, sau sửa chữa, sau đổi recipe | Tỉ lệ lỗi hàn tăng |
| Kiểm tốc độ băng tải | Profile trôi đều cả đường | Hằng tháng | Profile giãn hoặc co đều |
| Đối chiếu cảm biến nhiệt vùng | Vùng lệch | Theo hãng | Nhiệt hiển thị đúng mà profile lệch ở một vùng |
| Vệ sinh vùng nguội, bộ thu hồi flux, thay lọc | Flux nhỏ giọt, làm nguội kém | Theo sản lượng và loại flux | Thấy cặn ở cửa ra; tốc độ hạ nhiệt giảm |
| Hiệu chuẩn hoặc đối chiếu cảm biến O₂ | O₂ sai | Theo hãng cảm biến | Số đọc đứng yên hoặc nhảy bất thường |
| Kiểm gioăng nắp, rèm khí | O₂ cao, tốn nitơ | Mỗi lần PM | Lưu lượng nitơ tăng dần |
| Kiểm quạt: tiếng ồn, rung, vòng bi | Profile trôi, die xê dịch | Mỗi lần PM | Tiếng lạ, rung |
| Kiểm độ song song ray, đỡ giữa, độ căng xích | Kẹt strip, cong strip | Mỗi lần PM | Kẹt lặp lại cùng vị trí |
| Kiểm thermocouple và bộ ghi profile; thay strip mẫu | Kết quả đo không lặp | Theo số chu kỳ đã qua lò | Ba lần đo liên tiếp khác nhau nhiều |

## 6. Checklist sau khi xử lý

1. Lò ổn định ở recipe sản xuất: tất cả vùng đạt nhiệt, O₂ dưới ngưỡng.
2. Đo profile bằng strip mẫu, so với mốc và cửa sổ đã duyệt. Lưu file profile.
3. Chạy vài strip, kiểm Post-AOI và X-ray (và CSAM nếu lỗi liên quan cặn hoặc underfill). So tỉ lệ lỗi với trước sự cố.
4. Nếu đã vệ sinh vùng nguội: kiểm lại tốc độ hạ nhiệt trên profile.
5. Nếu đã sửa đường nitơ: kiểm O₂ dọc lò (nếu có thiết bị) và lưu lượng so với mốc.
6. Khoanh vùng các lô đã chạy trong thời gian lò có vấn đề, báo kỹ sư quy trình của khách.
7. Theo dõi lot đầu sau xử lý.
8. Ghi service report: triệu chứng, dữ liệu trước sửa (profile, log O₂), nguyên nhân, việc đã làm, profile và tỉ lệ lỗi sau sửa.

!!! note "Đọc thêm"
    - [Reflow Oven: profile, recipe và cong vênh](/back-end/reflow-oven/)
    - [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/)
    - [Xử lý lỗi AOI](/ghi-chep/xu-ly-loi-aoi/)
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)
    - [Facility: nitơ và khí nén sạch khô (CDA) cho line back-end](/material/n2-cda/)

## Tài liệu tham khảo

- IPC, [IPC-7801: Reflow Oven Process Control Standard (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+7801-2015.pdf)
- IPC, [IPC-7530B: Guidelines for Temperature Profiling for Mass Soldering Processes (mục lục)](https://www.ipc.org/TOC/IPC-7530B-TOC.pdf)
- Indium Corporation, [Best Practices for Attaching Thermocouples to a PCB for Reflow Profiling: Part III](https://www.indium.com/blog/best-practices-for-attaching-thermocouples-to-a-pcb-for-reflow-profiling-part-iii/)
- KIC, [A Comparison of Methods for Attaching Thermocouples to Printed Circuit Boards for Thermal Profiling](https://kicthermal.com/technology-information/conference-papers/261-a-comparison-of-methods-for-attaching-thermocouples-to-printed-circuit-boards-for-thermal-profiling-3/)
- Solderstar, [Diagnosing Nitrogen Consumption and Oxygen PPM Issues](https://www.solderstar.com/case-studies/diagnosing-nitrogen-consumption-and-oxygen-ppm-issues/)
- I-Connect007, [Cleaning Up The Process](https://iconnect007.com//article/52503/cleaning-up-the-process/52506/smt) (cặn flux ở vùng làm nguội)
- IPC, [Effects of Temperature Uniformity on Package Warpage](https://www.electronics.org/system/files/technical_resource/E41%26S07_01%20-%20Neil%20Hubble.pdf)
- IPC, [Understanding and Reducing the Head-in-Pillow Defect](https://www.electronics.org/system/files/technical_resource/E6%26S10_01.pdf)
