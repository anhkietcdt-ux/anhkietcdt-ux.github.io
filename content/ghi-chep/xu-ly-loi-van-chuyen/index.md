---
title: "Xử lý lỗi vận chuyển cả line: Loader, Conveyor, Buffer, Unloader làm việc cùng nhau"
date: 2026-12-17
tags: [loader, unloader, conveyor, buffer, SMEMA, troubleshooting]
summary: Sổ tay xử lý các lỗi cấp line của hệ vận chuyển - line đứng không rõ máy nào giữ, kẹt ở chỗ giao giữa hai máy, đổi model cả line, dữ liệu OK/NG lệch dọc line, cảm biến chập chờn - kèm bảng tra nhanh, PM liên quan và checklist.
draft: false
---
Bốn bài [Loader](/back-end/loader/), [Unloader](/back-end/unloader/), [Conveyor](/back-end/conveyor/) và [Buffer](/back-end/buffer/) đã có bảng lỗi riêng của từng máy. Bài này không lặp lại các bảng đó. Nó xử lý những lỗi **chỉ xuất hiện khi các máy chạy cùng nhau thành một line**: line đứng mà không máy nào báo lỗi, strip kẹt ở chỗ nối, đổi model xong strip đầu tiên kẹt, số OK/NG ở unloader không khớp với AOI.

Phần phương pháp chung (an toàn, Is/Is-Not, đổi từng biến một, xác nhận bằng dữ liệu) xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/). Kiến thức về máy lấy từ tài liệu vận hành và bảo dưỡng của một bộ máy vận chuyển do một nhà sản xuất trong nước chế tạo (giấu tên, đã viết lại), cộng với chuẩn SMEMA công khai.

![Những chỗ hay lỗi trong hệ vận chuyển](t0-tong-quan.svg)

## 1. Trước khi đụng vào máy

**An toàn.** Máy vận chuyển trông vô hại nhưng có trục Z nâng hạ magazine nặng, xy lanh khí nén, vít me chỉnh độ rộng và đai chạy tự động. Một số băng tải trung chuyển **không có cảm biến cửa**: nó có thể chạy bất cứ lúc nào máy trước đưa strip sang. Bấm dừng và làm LOTO khi cần đưa tay vào vùng có cơ cấu chuyển động.

**Hỏi và thu thập:**

| Câu hỏi | Để làm gì |
|---|---|
| Máy nào đang báo lỗi, máy nào đứng mà không báo gì? | Tìm máy giữ line |
| Lỗi xảy ra ở đâu: trong máy hay ở chỗ nối hai máy? | Lỗi ở chỗ nối thường do hai máy lệch nhau |
| Vừa đổi model, đổi lot, thay magazine, di chuyển máy chưa? | Phần lớn lỗi cấp line bắt đầu sau một thay đổi |
| Có ai lấy strip ra bằng tay giữa line không? | Nghi lệch dữ liệu OK/NG |
| Chỉ một model bị, hay mọi model? | Model riêng: độ rộng, độ cong strip, recipe |

**Tách lỗi:** máy (cảm biến, đai, cơ khí), vật liệu (strip cong, magazine méo), recipe (độ rộng, tốc độ, chưa Apply), thao tác (lấy strip ra không xác nhận, chọn sai chế độ).

## 2. Bảng tra nhanh

### 2.1 Line đứng, dòng strip bị nghẽn

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Cả line đứng, không máy nào báo lỗi rõ | Một máy giữ Machine Ready tắt (đầy hộp, chờ thao tác) | Đi từ cuối line lên, xem đèn SMEMA từng máy | Xử lý ở máy đầu tiên tắt MR không có lý do | Không tắt còi báo đầy hộp; tháp đèn nhìn thấy được từ xa |
| Buffer báo đầy dù đầu ra chạy bình thường | Unloader vừa dừng lâu, buffer chưa xả hết | Xem lỗi ở unloader; xem số tầng còn trống | Chờ buffer xả, thông báo tự hết | Đặt ngưỡng gần đầy hợp lý |
| Strip đứng lâu ở cuối conveyor | Máy sau chưa sẵn sàng; cáp SMEMA lỏng | Đèn MR của máy sau; lắc nhẹ đầu cáp xem đèn | Siết, thay cáp; xử lý máy sau | Cố định cáp, có nhãn hai đầu |
| Hai máy cùng chờ nhau, không ai chạy | Đấu sai chân SMEMA; một máy không gửi BA | Đo tín hiệu ở đầu cáp, so với bảng chân | Đấu lại theo tài liệu của cả hai máy | Kiểm SMEMA từng cặp khi nghiệm thu |

### 2.2 Kẹt strip

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Kẹt ở chỗ nối hai máy | Chiều cao mặt băng tải lệch; độ rộng hai máy khác nhau; khe nối rộng | Thước thẳng đặt qua hai máy; đo độ rộng hai đầu | Chỉnh chân máy; đặt cùng độ rộng | Đo lại sau khi di chuyển máy |
| Kẹt ngay sau khi đổi model | Một máy chưa Apply model; độ rộng chưa về gốc | Đi kiểm model và độ rộng từng máy | Apply lại, về gốc độ rộng | Checklist đổi model cả line |
| Kẹt chỉ với một model | Strip model đó cong hơn hoặc dày hơn | So độ cong strip; thử tăng độ rộng nhẹ | Chỉnh recipe model đó | Ghi độ rộng đo thực tế cho từng model |
| Kẹt khi đi vào hoặc ra khỏi magazine | Vị trí tầng lệch; magazine méo; tay kéo/đẩy lệch tâm | Chạy tay qua từng tầng; kiểm magazine | Dạy lại vị trí; loại magazine méo; căn lại tay | Kiểm magazine khi nhận về |

### 2.3 Cảm biến và dữ liệu

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Báo "không thấy dữ liệu strip" từng đợt | Cảm biến chập chờn; strip bị lấy ra không xác nhận | Hỏi vận hành; xem đèn cảm biến khi strip đi qua | Lau, chỉnh cảm biến; đào tạo xác nhận trên HMI | Lau cảm biến trong PM |
| Bộ đếm hai máy lệch nhau | Strip lấy ra hoặc thêm vào giữa line | So bộ đếm từng máy với số strip thực | Đếm lại, sửa dữ liệu theo quy định | Quy định rõ ai được lấy strip ra |
| Số OK/NG ở unloader không khớp AOI | Hàng đợi dữ liệu lệch một hay nhiều vị trí | So log AOI với bộ đếm buffer và unloader | Cách ly hộp nghi ngờ, kiểm lại | Không lấy strip ra giữa line khi không cần |
| Strip NG nằm trong hộp OK | Unloader chạy chế độ OK+NG mà người vận hành tưởng là chỉ OK; dữ liệu lệch | Kiểm chế độ unloader; kiểm dữ liệu | Cách ly; báo quality | Ghi chế độ vào recipe, kiểm đầu ca |

## 3. Phân tích chi tiết

### 3.1 Line đứng, không rõ máy nào giữ

![Lần theo SMEMA từ cuối line](t1-lan-theo-smema.svg)

Mỗi cặp máy kề nhau bắt tay bằng hai tín hiệu SMEMA: máy trước báo **Board Available** (có board), máy sau báo **Machine Ready** (sẵn sàng nhận). Một máy tắt Machine Ready thì máy trước nó phải giữ strip lại, và tình trạng nghẽn lan dần lên đầu line.

Cách tìm nhanh nhất:

1. Bắt đầu từ **unloader**. Nó có đang bật Machine Ready không? Nếu tắt, vì sao: đầy hộp, chưa xóa dữ liệu hộp vừa thay, đang báo lỗi?
2. Đi ngược lên từng máy. Máy nào tắt Machine Ready **trong khi máy sau nó vẫn đang sẵn sàng**, đó là máy đang giữ line.
3. Ở máy đó, xem lỗi trên HMI, trạng thái dữ liệu, cảm biến đầu vào.

!!! warning "Đừng bắt đầu từ máy đang có strip đứng"
    Strip đứng ở một máy thường chỉ là triệu chứng: máy đó đang chờ máy sau. Sửa ở máy có strip đứng (xóa dữ liệu, ép chạy tay) có thể làm lệch dữ liệu mà không giải quyết gì.

### 3.2 Kẹt ở chỗ giao giữa hai máy

![Chỗ giao giữa hai máy](t2-cho-giao.svg)

Mỗi máy có thể đã được chỉnh đúng khi đứng một mình, nhưng hai máy đặt cạnh nhau vẫn có thể lệch:

- **Chiều cao:** mặt băng tải máy sau cao hơn máy trước vài mm là mép strip vấp vào. Đặt thước thẳng qua hai máy, đo khe bằng căn lá. Chỉnh bằng chân máy, rồi kiểm lại cân bằng.
- **Độ rộng:** hai máy cùng model recipe nhưng độ rộng thực tế khác nhau (một máy mất gốc, một máy ray xiên). Đo bằng thước ở đầu ra máy trước và đầu vào máy sau.
- **Khe nối và tốc độ:** khe rộng thì strip ngắn bị hụt; hai máy chênh tốc độ nhiều thì strip bị giật hoặc trượt.

Các thông số này hay thay đổi sau khi **di chuyển máy**, sau khi lau chùi sàn có xê dịch, hoặc sau khi một máy được bảo dưỡng.

### 3.3 Đổi model cả line

![Đổi model cả line](t3-doi-model.svg)

Mỗi máy lưu model riêng, và nhiều máy chỉ thực sự dời ray khi bấm **Apply**. Một line có thể có năm, sáu máy vận chuyển. Chỉ cần sót một máy là strip đầu tiên của model mới bị kẹt ở đó.

Checklist đổi model (gợi ý):

1. Cho line xả hết strip model cũ, hoặc theo quy định của nhà máy.
2. Đi lần lượt từ loader tới unloader: chọn model, **Apply**, về gốc độ rộng nếu máy yêu cầu.
3. Đo độ rộng thực tế ở vài máy bằng thước, đặc biệt ở các chỗ nối.
4. Kiểm chế độ buffer (FIFO/LIFO) và chế độ unloader (OK hay OK+NG) theo yêu cầu của model mới.
5. Chạy strip đầu tiên và đi theo nó dọc line.

### 3.4 Dữ liệu OK/NG lệch dọc line

![Dữ liệu OK/NG bị lệch](t4-du-lieu.svg)

Kết quả kiểm tra của từng strip không đi cùng strip như một con tem. Nó nằm trong một **hàng đợi dữ liệu**, được chuyển từ máy này sang máy kia theo đúng thứ tự strip đi qua. Nếu một strip bị lấy ra giữa đường mà không xác nhận trên HMI, mọi strip phía sau nhận nhầm kết quả của strip phía trước. Ví dụ minh họa trong hình: strip OK đầu tiên bị lấy ra, strip NG đến sau nhận nhãn OK.

Khi nghi lệch dữ liệu:

1. Dừng line, không xóa dữ liệu vội.
2. So dữ liệu từng tầng của buffer (màn hình dữ liệu) với thực tế và với log của máy kiểm tra.
3. Tìm vị trí bắt đầu lệch, xác định các strip và hộp bị ảnh hưởng.
4. Cách ly các hộp đó, báo quality để kiểm lại.
5. Chỉ xóa hoặc gán lại dữ liệu sau khi đã đối chiếu xong.

!!! warning "Gán OK cho xong là sai lầm đắt nhất"
    Khi máy hỏi gán OK, gán NG hay yêu cầu đẩy ra, bấm đại một nút cho line chạy tiếp có thể đưa strip lỗi vào hộp hàng tốt. Luôn kiểm strip thật trước khi chọn.

### 3.5 Cảm biến chập chờn

![Cảm biến chập chờn](t5-cam-bien.svg)

Nhiều lỗi ma (kẹt mà không thấy kẹt, mất dữ liệu, đếm sai) bắt nguồn từ một cảm biến đầu hoặc cuối băng tải tắt thoáng qua khi strip đi qua. Máy tưởng strip đã qua hết, hoặc tưởng có thêm một strip.

Kiểm theo thứ tự: lau mặt cảm biến; xem đèn tín hiệu trên màn hình I/O khi cho strip đi qua chậm bằng tay; kiểm góc và khoảng cách cảm biến; thử với strip model khác (strip có lỗ hay mép bóng có thể làm cảm biến quang đọc sai); kiểm ánh sáng ngoài chiếu vào; lắc nhẹ cáp và đầu nối.

## 4. Các nhóm alarm theo cụm (mô tả chung)

| Nhóm | Ví dụ biểu hiện | Hướng xử lý |
|---|---|---|
| An toàn | Dừng khẩn cấp, cửa mở | Nhả hết nút dừng khẩn, đóng cửa, xóa lỗi, về gốc ở màn hình chính |
| Khí nén | Xy lanh không tới vị trí | Áp khí, van tổng, cảm biến xy lanh |
| Trục chuyển động | Chạm giới hạn, chưa về gốc, không về gốc được | Đưa trục ra khỏi giới hạn bằng chạy tay, về gốc; kiểm đai trục Z và công tắc giới hạn |
| Băng tải | Hết thời gian chờ, strip không tới cảm biến | Kẹt, cảm biến bẩn, máy sau chưa sẵn sàng |
| Magazine | Đầy, trống, không có hộp | Thay hộp, xóa dữ liệu đúng hộp |
| Dữ liệu | Không thấy dữ liệu strip, dữ liệu không khớp | Kiểm thực tế rồi mới gán |
| Giao tiếp | Mất tín hiệu máy trước hoặc máy sau | Cáp SMEMA, đầu nối, trạng thái máy bên cạnh |

## 5. PM và hiệu chỉnh liên quan

| Việc | Liên quan lỗi | Gợi ý chu kỳ (tham khảo) | Dấu hiệu cần làm sớm |
|---|---|---|---|
| Lau cảm biến đầu, cuối băng tải | Mất dữ liệu, timeout | Hằng tuần hoặc theo bụi | Lỗi ma lặp lại |
| Kiểm, căng đai băng tải và đai trục Z | Kẹt, lệch tầng | Hằng tháng | Tầng lệch dần, đai trượt |
| Kiểm đai đồng bộ hai vít me độ rộng | Kẹt ở một đầu băng tải | Hằng tuần đến hằng tháng | Ray xiên |
| Đo chiều cao và độ rộng ở các chỗ nối | Kẹt ở chỗ nối | Sau khi di chuyển máy, định kỳ | Kẹt ở cùng một chỗ nối |
| Kiểm cáp và đầu nối SMEMA | Line đứng không rõ lý do | Định kỳ | Lỗi khi có rung |
| Kiểm magazine (cong, mòn rãnh) | Kẹt vào/ra hộp | Khi nhận hộp, định kỳ | Kẹt theo từng hộp cụ thể |

## 6. Checklist sau khi xử lý

1. Đã trả mọi thông số tạm đổi về như cũ, chỉ giữ thay đổi đã chứng minh có tác dụng?
2. Đã về gốc bằng nút ở màn hình chính của mọi máy có liên quan?
3. Dữ liệu buffer và unloader đã khớp với thực tế chưa? Hộp nghi ngờ đã cách ly chưa?
4. Đã chạy strip thật đi hết line và đứng theo dõi ở chỗ từng lỗi chưa?
5. Theo dõi đủ số strip so với tần suất lỗi ban đầu (lỗi 1/50 strip thì 20 strip chưa nói lên gì).
6. Ghi service report: triệu chứng, máy giữ line, nguyên nhân, việc đã làm, số liệu trước và sau, đề xuất PM.

## Tài liệu tham khảo

- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007)
- Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA)
- PCBSync, [IPC-9851 Explained: SMEMA Machine Interface for SMT Lines](https://pcbsync.com/ipc-9851/)
- IPC, [IPC-HERMES-9852 (chuẩn kế thừa SMEMA, truyền thêm dữ liệu board)](https://webstore.ansi.org/standards/ipc/ipchermes98522019)
