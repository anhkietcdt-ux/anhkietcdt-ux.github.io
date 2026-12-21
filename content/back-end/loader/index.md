---
title: "Loader – máy cấp strip đầu line: nhỏ nhưng dừng là cả line đứng"
date: 2026-12-17
tags: [back-end, loader, magazine, SMEMA, vận chuyển, handling]
summary: Loader làm gì trong một chu kỳ, cấu tạo cụm nâng hạ magazine, tay kéo, băng tải và chỉnh độ rộng, giao tiếp SMEMA, cài đặt vị trí tầng, bảo dưỡng và xử lý các lỗi hay gặp.
draft: false
---
Loader là máy đứng đầu mỗi line. Việc của nó nghe rất đơn giản: lấy từng strip (substrate hoặc lead frame) ra khỏi magazine rồi đưa lên băng tải cho máy sau. Nhưng nếu loader kẹt thì printer, mounter, reflow phía sau đều ngồi chờ. Trên line mới lắp, loader cũng là máy hay bị gọi FSE nhất trong tuần đầu, vì phần lớn lỗi nằm ở chỗ "máy và magazine chưa quen nhau": vị trí tầng lệch, độ rộng chưa đúng, cảm biến chưa chỉnh.

![Vị trí loader trong line](h0-vi-tri-line.svg)

Bài này lấy một dòng **loader 2 magazine do một nhà sản xuất trong nước chế tạo** làm tham chiếu (giấu tên). Loader của các hãng lớn có thêm đọc mã vạch, đổi magazine tự động bằng băng tải, nhưng nguyên lý giống nhau.

## 1. Loader làm gì trong một chu kỳ?

![Chu kỳ loader](h1-chu-ky.svg)

1. **Nạp magazine:** người vận hành đặt magazine đầy strip lên bàn, máy kẹp và kiểm có hộp hay không.
2. **Về gốc:** trục nâng hạ (Z), cụm chỉnh độ rộng và tay kéo cùng chạy về điểm gốc để máy biết mình đang ở đâu.
3. **Đưa tầng cần lấy về ngang băng tải:** trục Z chạy tới "vị trí 1" (tầng đầu tiên) cộng thêm số tầng nhân với bước nhảy.
4. **Kéo strip ra:** tay kéo thò vào magazine, kéo strip ra và đặt lên băng tải.
5. **Chờ máy sau sẵn sàng:** loader bật tín hiệu "có board" (Board Available), chờ máy sau trả lời "sẵn sàng nhận" (Machine Ready).
6. **Chuyển strip đi:** băng tải chạy, strip qua cảm biến cuối, bộ đếm tăng 1, trục Z chuyển sang tầng kế tiếp.
7. **Hết magazine:** chuyển sang magazine thứ hai hoặc báo cho người vận hành thay hộp.

Ở dòng tham chiếu, một chu kỳ mất khoảng 5–15 giây tùy tầng đang lấy (tầng xa thì trục Z chạy lâu hơn); một loader magazine thương mại công bố chu kỳ 6–21 giây. Con số này thường vẫn nhanh hơn nhịp của printer hay mounter, nên loader hiếm khi là nút cổ chai về tốc độ. Loader chỉ làm line chậm khi nó **dừng**.

## 2. Cấu tạo máy

![Cấu tạo loader](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Cụm nâng hạ (trục Z) | Hai trục dẫn hướng mỗi bên và vít me, chạy bằng motor qua đai, nâng hạ cả magazine | Đai trục Z trượt hoặc đứt làm vị trí tầng lệch dần; vít me khô dầu làm motor nặng, kêu |
| Magazine | Hộp nhiều tầng chứa strip, mỗi tầng một rãnh | Magazine cong, rãnh mòn, đặt ngược chiều; mỗi loại magazine cần vị trí tầng riêng |
| Tay kéo (pull arm) | Thò vào magazine kéo strip ra băng tải | Tay lệch tâm so với hai băng tải sẽ kéo strip xiên và kẹt |
| Băng tải ra | Hai đai dẹt chạy song song, motor bước | Đai trùng, tuột; hai bên đai không cùng tốc độ làm strip quay |
| Cụm chỉnh độ rộng | Motor bước + vít me dời ray di động, có cảm biến gốc và hai giới hạn | Chạy độ rộng khi chưa về gốc có thể đâm ray vào cơ cấu khác |
| Xy lanh khí nén | Kẹp, chặn hoặc đẩy tùy thiết kế, có cảm biến đầu hành trình | Thiếu khí, van tổng chưa mở, cảm biến xy lanh lệch |
| Cảm biến | Gốc và giới hạn từng trục, cảm biến đầu và cuối băng tải, cảm biến có hộp, cửa an toàn | Cảm biến bẩn hoặc lỏng là nguồn "lỗi ma" phổ biến nhất |
| HMI + PLC | Màn hình cảm ứng, PLC điều khiển xung cho các motor | Sai thông số quy đổi xung/mm làm mọi vị trí đều lệch |
| Cổng SMEMA | Trao đổi tín hiệu với máy sau | Cáp lỏng, đấu sai chân là lỗi hay gặp khi ghép line |

Loader và unloader thường dùng **chung khung và gần như chung cơ khí**. Điểm khác nằm ở tay: loader *kéo* strip ra, unloader *đẩy* strip vào. Nắm một máy là gần như nắm luôn máy kia.

## 3. Nguyên lý: ba thứ phải khớp nhau

### 3.1 Vị trí tầng magazine

![Dạy vị trí tầng](h3-day-vi-tri.svg)

Máy không "nhìn" thấy tầng. Nó chỉ biết đếm xung motor từ điểm gốc. Vì vậy có ba con số quyết định:

- **Vị trí 1:** số xung từ gốc đến tầng đầu tiên. Dạy bằng cách jog trục Z cho rãnh tầng 1 nằm ngang mặt băng tải rồi bấm ghi.
- **Bước nhảy (pitch):** khoảng cách giữa hai tầng liền nhau, lấy theo bản vẽ magazine.
- **Quy đổi xung ↔ mm:** số xung mỗi vòng motor và số mm mỗi vòng (bước vít me hoặc puly). Hai số này đặt một lần lúc lắp máy.

Tầng thứ *n* nằm ở *Vị trí 1 + (n − 1) × bước nhảy*. Nếu strip ra trơn ở tầng đầu mà càng xuống dưới càng chạm mép, lỗi nằm ở bước nhảy hoặc quy đổi, không phải ở vị trí 1. Nếu tất cả các tầng cùng lệch một khoảng như nhau, chỉ cần dạy lại vị trí 1. Nếu tầng lệch lung tung và thay đổi theo thời gian, nghi đai trục Z trượt.

### 3.2 Giao tiếp SMEMA với máy sau

![Bắt tay SMEMA](h-smema.svg)

SMEMA (chuẩn IPC-SMEMA-9851) là cách các máy trong line "bắt tay" bằng tín hiệu điện đơn giản. Hai tín hiệu chính: máy trước báo **Board Available** khi có board sẵn sàng giao, máy sau báo **Machine Ready** khi sẵn sàng nhận. Board chỉ đi khi cả hai cùng bật. Chuẩn còn có tín hiệu tùy chọn **Failed Board Available** để máy trước báo board đang giao là board lỗi; không phải máy nào cũng đấu tín hiệu này.

Với loader, phía trước không có máy nào, nên loader chỉ cần nói chuyện với máy sau. Trên HMI thường có đèn hiển thị trạng thái từng tín hiệu. Khi line đứng mà không máy nào báo lỗi, nhìn đèn SMEMA ở hai đầu là cách nhanh nhất để biết máy nào đang chờ máy nào.

### 3.3 Dữ liệu sản phẩm

Loader đếm từng strip đã cấp và lưu trạng thái magazine. Một số line còn gắn kết quả OK/NG theo từng strip đi dọc line. Khi máy mất dấu một strip (người vận hành lấy tay ra, cảm biến chập chờn), HMI sẽ hỏi phải xử lý strip đó thế nào: gán OK, gán NG, hoặc yêu cầu đẩy ra để kiểm lại. Đừng bấm đại cho máy chạy tiếp. Gán sai là đưa strip lỗi đi tiếp hoặc vứt strip tốt.

## 4. Recipe và thông số

Recipe của loader rất ngắn. Dòng tham chiếu lưu được 8 chương trình, mỗi chương trình chỉ gồm **tên, tốc độ băng tải và độ rộng**. Phần còn lại là thông số máy, đặt một lần lúc lắp và không đổi theo model.

### 4.1 Recipe theo model

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ rộng băng tải | Bề rộng strip + 0,5–1 mm | Hẹp quá thì strip cong bị kẹt; rộng quá thì strip đi xiên, lệch tâm tay kéo |
| Tốc độ băng tải | ~100 mm/s (dải máy khoảng 10–200 mm/s) | Nhanh quá thì strip trượt trên đai và dừng lố cảm biến; ở dòng tham chiếu chạy ổn nhất quanh 100 mm/s |
| Tên chương trình | Đặt theo mã sản phẩm của khách | Bước kiểm tên model trên màn hình chính trước khi chạy là bước hay bị bỏ qua nhất |

### 4.2 Thông số máy (chỉ kỹ thuật viên chỉnh)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Xung/vòng, mm/vòng từng trục | Theo driver và bản vẽ cơ khí | Đổi sai là mọi vị trí đã dạy đều lệch. Sao lưu ra USB ngay sau khi chỉnh |
| Vị trí sẵn sàng, vị trí 1 | Dạy bằng jog với magazine thật | Mỗi loại magazine có thể cần chỉnh tinh lại |
| Bước nhảy | Theo bản vẽ magazine | Đo lại nếu khách dùng magazine của nhà cung cấp khác |
| Tốc độ chỉnh độ rộng, tốc độ jog | Thấp khi dạy, vừa phải khi chạy | Jog nhanh gần giới hạn dễ chạm limit |
| Thời gian chờ (timeout) | Vài giây đến vài chục giây | Ngắn quá thì báo lỗi oan khi máy sau chậm; dài quá thì strip kẹt lâu mới biết |

!!! note "Quản lý recipe (gợi ý)"
    Ghi bảng recipe (tên, tốc độ, độ rộng) và bảng thông số máy vào hồ sơ bàn giao, kèm ảnh chụp màn hình. Khi khách thêm model mới, chỉ thêm recipe, không đụng thông số máy. Sau mỗi lần sửa thông số máy, chạy thử magazine rỗng qua đủ các tầng trước khi chạy strip thật.

## 5. Vận hành đúng thứ tự

Quy trình chuẩn khi đầu ca hoặc khi đổi lot, đổi model:

1. Bấm **Dừng**.
2. Kiểm **tên model** đang chạy trên màn hình chính, so với lot cần chạy.
3. Kiểm dữ liệu magazine. Nếu chạy lại từ đầu thì **xóa dữ liệu** cũ.
4. **Xóa lỗi** còn tồn.
5. **Về gốc** bằng nút ở màn hình chính.
6. Bấm **Chạy**.

!!! warning "Về gốc ở đâu"
    Chỉ về gốc bằng nút tổng ở màn hình chính. Nút về gốc riêng từng cụm trong màn hình thủ công là để kỹ thuật viên xử lý lỗi đặc biệt. Cụm chỉnh độ rộng phải về gốc trước khi chỉnh độ rộng, nếu không ray có thể đâm vào cơ cấu khác.

## 6. Bảo dưỡng định kỳ

![Bảo dưỡng loader](h5-bao-duong.svg)

Phần bảo dưỡng của loader gần như chỉ có hai việc: **bôi trơn** và **căng đai**.

- **Trục dẫn hướng và vít me nâng hạ:** tháo nắp che, tra dầu vào trục dẫn hướng, tra mỡ vào vít me, chạy lên xuống vài lần cho đều rồi lau phần dư. Dầu mỡ thừa bám bụi lại làm kẹt.
- **Đai băng tải 1 và 2:** chỉnh con lăn căng đai. Hai bên phải căng như nhau, không thì strip quay khi chạy.
- **Đai cụm chỉnh độ rộng và tay kéo:** nới ốc, dịch cụm để căng đai. Sau khi căng, **căn tay kéo lại vào chính giữa hai băng tải** rồi mới siết ốc. Bỏ bước này là strip bị kéo xiên.
- **Đai cụm đưa strip ra/vào magazine:** căng bằng ốc chỉnh. Hết hành trình ốc mà đai vẫn chùng thì đai đã giãn: tháo bệ, cắt bớt đai rồi lắp lại, hoặc thay đai.
- **Đại tu toàn máy:** hằng năm.

Theo tài liệu của dòng tham chiếu, các mục bôi trơn và căng đai làm hằng tháng. Trước mọi thao tác bảo dưỡng: tắt nguồn, khóa cầu dao, treo biển (LOTO).

!!! note "Mẹo kiểm nhanh khi PM"
    Ấn nhẹ giữa đai: võng ít và đều hai bên là được. Đai quá chùng thì trượt, gây lệch vị trí. Đai quá căng thì mòn nhanh, ổ bi và motor nóng.

## 7. Xử lý lỗi thường gặp

![Cây xử lý lỗi](h6-xu-ly-loi.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Lỗi xy lanh | Chưa cấp khí; van khóa tổng phía sau máy chưa mở; cảm biến xy lanh lệch hoặc hỏng | Kiểm áp khí và van tổng; xem tín hiệu cảm biến trên màn hình I/O; chạy thử xy lanh ở chế độ thủ công |
| Kẹt strip trên băng tải | Độ rộng sai; strip cong; tay kéo lệch tâm; magazine đặt ngược | Dừng, mở cửa, lấy strip ra; kiểm độ rộng và tay kéo; xóa lỗi, về gốc, chạy |
| Chạm giới hạn trục Z | Jog quá hành trình; vị trí dạy sai; đai trục Z trượt | Xóa lỗi, về gốc. Không về được thì dùng nút lên/xuống ở màn hình thủ công đưa trục ra khỏi vùng giới hạn rồi về gốc lại. Vẫn lỗi thì kiểm công tắc giới hạn và đai trục Z |
| Chạm giới hạn độ rộng | Độ rộng nhập vượt hành trình; chưa về gốc độ rộng | Dùng nút mở/đóng ở màn hình thủ công đưa ray ra khỏi giới hạn, về gốc rồi chạy lại |
| Dừng khẩn cấp (EMG) | Một nút EMG còn bị nhấn | Nhả hết các nút EMG, xóa lỗi, về gốc, chạy. Theo yêu cầu an toàn máy (Chỉ thị Máy EU, ISO 13850), reset EMG chỉ chuẩn bị cho máy khởi động lại, không được tự chạy lại; máy tự chạy sau khi nhả EMG là lỗi an toàn cần báo |
| Không thấy dữ liệu strip | Người vận hành lấy strip ra mà không xác nhận; cảm biến chập chờn | Kiểm thực tế trên băng tải, chọn gán OK, gán NG hoặc yêu cầu đẩy ra |
| Hết magazine | Cả hai magazine đã lấy hết | Thay magazine đầy, xóa dữ liệu hộp tương ứng |
| Strip không rời được băng tải (timeout) | Máy sau chưa sẵn sàng; cáp SMEMA lỏng; cảm biến cuối bẩn | Nhìn đèn SMEMA; kiểm máy sau có đang báo lỗi; lau cảm biến cuối |
| Máy báo chưa về gốc | Vừa bật nguồn, vừa nhả EMG hoặc vừa sửa lỗi | Về gốc bằng nút ở màn hình chính |

!!! warning "Trước khi đổ lỗi cho máy"
    Rất nhiều lỗi kẹt ở loader đến từ magazine và strip chứ không phải từ máy: magazine cong, đặt ngược chiều, strip cong vênh sau reflow hoặc nhét lệch rãnh. Kiểm magazine trước, rồi mới kiểm máy.

## 8. Lắp đặt và nghiệm thu

Khi lắp loader tại nhà máy khách, trình tự hợp lý là:

1. Nhận máy, kiểm ngoại quan, chụp ảnh trước khi tháo kiện.
2. Đặt máy đúng vị trí layout, chỉnh chiều cao mặt băng tải khớp máy sau, cân bằng máy. SMEMA khuyến nghị băng tải chỉnh được trong khoảng 940–965 mm (từ sàn tới mặt dưới board) và lấy ray trước làm ray cố định; line thực tế có thể khác, nên đo theo máy sau chứ không theo con số mặc định.
3. **Tháo các bracket cố định vận chuyển** ở trục Z và cụm trượt. Giữ lại để dùng khi chuyển máy sau này.
4. Đấu điện, khí; đo điện áp, áp khí, điện trở nối đất và điện trở bề mặt đai (ESD).
5. Kiểm an toàn: từng nút EMG, khóa cửa, đèn tháp.
6. Kiểm I/O, đặt thông số, về gốc từng cụm, dạy vị trí tầng.
7. Kiểm lại độ căng đai (dễ chùng sau vận chuyển), bôi trơn.
8. Chạy khô, chạy magazine rỗng qua đủ các tầng, rồi nối SMEMA với máy sau.
9. Chạy strip thật nhiều chu kỳ liên tiếp không lỗi, chạy liên tục vài giờ, kiểm bộ đếm không sai số.
10. Đào tạo người vận hành, bàn giao tài liệu và bản sao lưu thông số.

!!! note "Xử lý sự cố"
    Các lỗi cấp line khi các máy vận chuyển chạy cùng nhau (line đứng không rõ máy nào giữ, kẹt ở chỗ nối, đổi model, dữ liệu OK/NG lệch): [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/).

## Tài liệu tham khảo

- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007)
- Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA) (tín hiệu bắt buộc và tùy chọn, chiều cao băng tải, ray cố định)
- Pilz, [When the emergency stop is operated on a machine, does it have to be acknowledged on each individual machine?](https://www.pilz.com/en-INT/support/faq/standards/articles/180045) (reset EMG không được tự khởi động lại máy)
- PCBSync, [IPC-9851 Explained: SMEMA Machine Interface for SMT Lines](https://pcbsync.com/ipc-9851/)
- Conveyor Technologies, [MAG-ALL FIFO/LIFO Buffer, Loader, Unloader – thông số tham khảo](https://www.manualsdir.com/manuals/334458/conveyor-technologies-mag-all.html) (chu kỳ 6–21 giây)
- FlexLink, [Smart PCB handling system – loader/unloader catalog](https://pdf.directindustry.com/pdf/flexlink/smart-pcb-handling-system/14951-645263.html)
