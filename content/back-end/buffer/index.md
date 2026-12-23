---
title: "Buffer – máy đệm strip: để một máy chậm không kéo cả line dừng theo"
date: 2026-12-17
tags: [back-end, buffer, FIFO, LIFO, SMEMA, handling]
summary: Buffer cất tạm strip khi máy sau chưa nhận kịp và trả lại khi máy sau rảnh. Bài nói về cấu tạo, FIFO và LIFO, logic đầy và gần đầy, dữ liệu OK/NG, recipe, bảo dưỡng và xử lý lỗi.
draft: false
---
Các máy trong một line không chạy cùng nhịp. Máy kiểm tra có lúc dừng để người vận hành xác nhận lỗi, unloader phải dừng khi thay magazine, mounter phải dừng khi thay cuộn linh kiện. Nếu không có chỗ chứa tạm, máy chậm nhất sẽ kéo cả line dừng theo. **Buffer** là chỗ chứa tạm đó: một magazine nhiều tầng đặt giữa line, cất strip khi máy sau chưa nhận và trả strip ra khi máy sau sẵn sàng.

![Vị trí buffer trong line](h0-vi-tri-line.svg)

Bài này lấy một dòng **buffer 15 tầng do một nhà sản xuất trong nước chế tạo** làm tham chiếu (giấu tên). Ở line tham chiếu, buffer đứng ngay sau máy kiểm tra quang học và ngay trước [unloader](/back-end/unloader/), nên nó còn phải mang theo kết quả OK/NG của từng strip.

## 1. Buffer làm gì?

![Logic buffer](h4-logic.svg)

1. Máy trước báo có strip. Buffer nhận strip lên băng tải vào.
2. Nếu máy sau đang sẵn sàng, strip có thể đi thẳng qua (tùy dòng máy có hỗ trợ đi thẳng hay không).
3. Nếu máy sau chưa sẵn sàng, buffer đưa một **tầng trống** về ngang băng tải và cất strip vào, kèm thông tin OK/NG của strip đó.
4. Khi máy sau sẵn sàng lại, buffer lấy strip từ một tầng theo thứ tự đã chọn (FIFO hoặc LIFO) và đưa ra băng tải ra.
5. Khi số tầng trống còn ít, buffer **tắt Machine Ready** với máy trước để máy trước ngừng đưa strip. Khi đầy hẳn, buffer dừng nhận và báo lỗi.

Ngưỡng "gần đầy" thường chỉnh được trên HMI. Đặt ngưỡng này để máy trước còn kịp dừng mà không có strip nào kẹt giữa hai máy.

## 2. Cấu tạo máy

![Cấu tạo buffer](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Hộp buffer nhiều tầng | Mỗi tầng một cặp rãnh giữ hai mép strip; dòng tham chiếu có 15 tầng, pitch vài chục mm | Rãnh tiếp xúc strip phải chống tĩnh điện và không làm trầy; pitch đều |
| Bánh răng nối từng tầng | Truyền chuyển động từ băng tải sang rãnh của tầng đang ngang băng tải, để đưa strip vào hoặc ra | Khô mỡ thì kêu, mòn răng; quá nhiều mỡ thì văng lên strip |
| Cụm nâng hạ (trục Z) | Servo có phanh, đai, hai vít me nối bằng đai, hai trục dẫn hướng | Đai trượt làm tầng lệch so với ray băng tải; phanh servo phải giữ được hộp khi mất điện |
| Băng tải vào và ra | Đai dẹt, motor bước | Hai băng tải phải căng đều nhau |
| Cơ cấu chỉnh độ rộng | Chỉnh cả băng tải lẫn hộp buffer, có vít me và ray trượt | Phải về gốc độ rộng băng tải trước khi chỉnh độ rộng hộp buffer |
| Xy lanh khí nén | Đẩy, chặn strip; có cảm biến đầu hành trình | Thiếu khí, van tổng |
| Cảm biến | Gốc và giới hạn các trục, đầu và cuối băng tải, strip ra, có hộp, kiểm đai, cửa an toàn, EMG | Cảm biến kiểm đai báo khi đai trục Z có vấn đề |
| HMI + PLC | Màn hình chính vẽ trạng thái từng tầng, màn hình dữ liệu, thủ công, cài đặt, I/O | |
| Tín hiệu vào/ra | SMEMA với máy trước và sau, kèm tín hiệu OK/NG từ máy kiểm tra và tới unloader | |

Màn hình chính của dòng tham chiếu cho thấy ngay từng tầng đang trống hay có hàng, số ô trống còn lại, số strip OK và NG đang chứa. Màn hình dữ liệu còn cho biết **mỗi strip đã nằm trong buffer bao lâu**. Thông tin này hữu ích với sản phẩm có giới hạn thời gian chờ giữa hai công đoạn.

## 3. FIFO và LIFO

![FIFO và LIFO](h3-fifo-lifo.svg)

- **FIFO (vào trước, ra trước):** strip nào cất trước thì lấy ra trước. Thứ tự strip đi ra giống hệt thứ tự đi vào. Đây là chế độ mặc định cho sản xuất, vì giữ đúng thứ tự trong lot và không để strip nào nằm trong buffer quá lâu. Có dòng buffer FIFO còn cho đặt **thời gian lưu tối thiểu** để mọi sản phẩm nằm trong hộp ít nhất một khoảng định trước (ví dụ để nguội).
- **LIFO (vào sau, ra trước):** strip cất sau cùng lấy ra trước. Hộp chạy ít hơn nên nhanh hơn một chút, nhưng strip cất đầu tiên có thể nằm rất lâu. Chỉ dùng khi khách đồng ý và không có yêu cầu truy vết theo thứ tự.

!!! warning "Đổi FIFO/LIFO giữa lot"
    Đổi chế độ khi buffer đang chứa hàng sẽ làm thứ tự strip ra khác thứ tự đã ghi nhận. Muốn đổi, cho buffer xả hết hàng trước, hoặc làm theo hướng dẫn của khách về truy vết.

## 4. Recipe và thông số

Giống loader và conveyor, recipe của buffer chỉ gồm **tên, tốc độ và độ rộng**, lưu được 8 chương trình. Các thông số còn lại là thông số máy.

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ rộng băng tải và hộp buffer | Bề rộng strip + 0,5–1 mm, bằng máy trước và máy sau | Về gốc băng tải trước rồi mới chỉnh độ rộng hộp buffer |
| Tốc độ băng tải | ~100 mm/s (dải khoảng 10–200 mm/s) | Nhanh quá thì strip trượt khi vào tầng |
| Chế độ | FIFO cho sản xuất | LIFO chỉ dùng khi được phép |
| Ngưỡng gần đầy | Chừa vài tầng trống | Đủ để máy trước dừng kịp |
| Vị trí 1, bước nhảy trục Z | Dạy bằng jog, kiểm bằng strip thật ở tầng trên cùng và dưới cùng | Lệch vài phần mười mm là strip cấn mép rãnh |
| Thời gian chờ | Vài giây đến vài chục giây | |

!!! note "Quản lý recipe (gợi ý)"
    Ghi chế độ FIFO/LIFO và ngưỡng gần đầy vào hồ sơ bàn giao như một phần của recipe, vì đây là hai thứ ảnh hưởng tới chất lượng và truy vết chứ không chỉ tới máy. Sau khi sửa vị trí trục Z, chạy thử đủ 15 tầng với strip thật.

## 5. Vận hành đúng thứ tự

1. Bấm **Dừng**.
2. Kiểm **tên model** trên màn hình chính.
3. Vào **màn hình dữ liệu** xem các tầng đang chứa gì.
4. Nếu chạy lại từ đầu (đổi lot, đổi model): **xóa dữ liệu** toàn bộ các tầng. Trước đó phải chắc chắn đã lấy hết strip thật ra.
5. **Xóa lỗi.**
6. **Về gốc** bằng nút ở màn hình chính.
7. Chọn **FIFO** hoặc **LIFO**.
8. Bấm **Chạy**.

!!! warning "Về gốc riêng lẻ"
    Không bấm về gốc riêng của hộp buffer hoặc của băng tải trong màn hình thủ công khi đang sản xuất. Chỉ về gốc bằng nút tổng ở màn hình chính, để mọi cụm (băng tải, nâng hạ, độ rộng) cùng về đúng thứ tự. Nút riêng lẻ dành cho kỹ thuật viên xử lý tình huống đặc biệt, ví dụ hộp chạm giới hạn mà không về gốc được.

## 6. Bảo dưỡng định kỳ

![Bảo dưỡng buffer](h5-bao-duong.svg)

Theo tài liệu của dòng tham chiếu, bảo dưỡng chia hai nhịp: **bôi trơn hằng tháng** và **căng đai ba tháng một lần**.

Bôi trơn hằng tháng:

- **Bánh răng nối băng tải với từng tầng:** lau mỡ cũ, thoa mỡ bánh răng lên mặt răng, xoay nhẹ cho đều. Không để khô, cũng không để thừa mỡ vì sẽ văng lên strip.
- **Ray trượt của cụm mở rộng và hộp chứa:** nhỏ dầu đều dọc ray, tránh để dầu dính lên đai.
- **Vít me chỉnh độ rộng:** lau sạch dầu cũ và mạt kim loại rồi mới tra dầu mới, chạy hết hành trình.
- **Trục dẫn hướng và vít me nâng hạ:** mỡ cho trục, dầu cho vít me, chạy lên xuống hết hành trình. Không trộn các loại mỡ khác nhau.

Căng đai ba tháng một lần:

- **Đai servo nâng hạ:** nới ốc tấm giữ servo, dịch tấm để căng, siết lại, chạy lên xuống ít nhất 5 lần và kiểm đai không lệch khỏi puly.
- **Đai băng tải 1 và 2:** đẩy trục bi ra hai phía đều nhau. Hai băng tải phải căng như nhau.
- **Đai cụm mở rộng:** nới hai ốc, kéo trục để căng, chỉnh đều hai ốc để trục không nghiêng.
- **Đai nối hai vít me nâng hạ:** nếu chùng, hai bên hộp lên xuống không đều và hộp bị nghiêng.

Đai đạt khi ấn nhẹ giữa đai thấy võng khoảng 5–10 mm (theo tài liệu dòng tham chiếu).

!!! warning "An toàn khi bảo dưỡng"
    - Tắt nguồn, khóa và treo thẻ (LOTO) theo quy trình của nhà máy, xả khí nén; đeo găng, kính.
    - Trước khi nới đai servo nâng hạ hoặc đai nối hai vít me: hạ hộp xuống thấp nhất hoặc kê chặn hộp. Phanh nằm ở servo; đai đã nới thì phanh không còn giữ được hộp.
    - Lấy hết strip ra khỏi hộp trước khi chạy lên xuống thử.

## 7. Xử lý lỗi thường gặp

![Cây xử lý lỗi](h6-xu-ly-loi.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Lỗi xy lanh vào/ra | Chưa cấp khí; van tổng phía sau máy chưa mở; cảm biến xy lanh hỏng | Kiểm khí và van; xem tín hiệu cảm biến trên màn hình I/O; chạy thử xy lanh ở chế độ thủ công |
| Đầy magazine buffer | Máy sau (unloader) đang dừng, thường là hết hộp | Xem máy sau báo lỗi gì; thay magazine ở máy sau. Nếu máy sau đã chạy lại mà buffer vẫn báo đầy, chờ buffer xả bớt, thông báo sẽ tự hết |
| Kẹt strip trên băng tải | Strip kẹt ở cửa vào hộp hoặc đầu ra | Dừng, mở cửa (không bypass công tắc cửa, không thò tay vào vùng hộp nâng hạ) lấy strip ra, xóa lỗi, về gốc, chạy. Nếu máy báo không thấy strip mà thực tế đã lấy ra rồi, dùng nút xóa dữ liệu băng tải |
| Chạm giới hạn nâng hạ | Hộp chạy quá hành trình; đai trục Z trượt | Xóa lỗi, về gốc. Không về được thì dùng nút lên/xuống ở màn hình thủ công đưa hộp ra khỏi giới hạn. Kiểm thêm đai trục Z khi có thông báo kiểm đai |
| Chạm giới hạn độ rộng | Độ rộng vượt hành trình | Màn hình thủ công: mở hoặc đóng độ rộng ra khỏi giới hạn, về gốc lại |
| Dừng khẩn cấp (EMG) | Còn nút EMG bị nhấn | Nhả hết EMG, dừng, xóa lỗi, về gốc, chạy |
| Không thấy dữ liệu strip | Strip bị lấy ra mà không xác nhận; cảm biến chập chờn | Kiểm thực tế, chọn gán OK, gán NG hoặc yêu cầu đẩy ra |
| Strip ra sai thứ tự | Đổi FIFO/LIFO khi còn hàng; xóa dữ liệu một tầng mà strip vẫn còn | Đối chiếu màn hình dữ liệu với thực tế từng tầng |

!!! warning "Xóa dữ liệu khi strip vẫn còn trong hộp"
    Đây là lỗi nguy hiểm nhất ở buffer. Máy tưởng tầng trống và cố đẩy strip mới vào, đâm vào strip cũ. Hoặc strip cũ nằm lại trong hộp sang lot sau. Trước khi xóa dữ liệu, nhìn tận mắt từng tầng.

## 8. Nghiệm thu buffer

Ngoài các mục chung (ngoại quan, an toàn, điện, khí, ESD), buffer cần kiểm thêm:

- Hộp lên xuống êm, rãnh từng tầng thẳng hàng với ray băng tải trong dung sai của hãng (ví dụ minh họa: ±0,5 mm).
- Pitch các tầng đều theo bản vẽ.
- Chứa đầy tất cả các tầng cùng lúc, không strip nào chạm strip tầng kế bên.
- FIFO ra đúng thứ tự vào; LIFO ra ngược thứ tự vào.
- Tín hiệu đầy làm buffer dừng nhận; tín hiệu gần đầy tắt Machine Ready với máy trước.
- Chạy liên tục vài giờ ở FIFO rồi chuyển sang LIFO, không mất strip, bộ đếm không sai.


!!! note "Xử lý sự cố"
    Các lỗi cấp line khi các máy vận chuyển chạy cùng nhau (line đứng không rõ máy nào giữ, kẹt ở chỗ nối, đổi model, dữ liệu OK/NG lệch): [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/).

## Tài liệu tham khảo

- IPTE, [PCB buffer system MBU – mô tả nguyên lý buffer nhiều tầng](https://www.directindustry.com/prod/ipte-factory-automation-nv/product-4595839-2645782.html)
- ASYS, [PCB Buffering Systems – các chế độ FIFO, LIFO, đi thẳng, dùng làm loader/unloader](https://www.asys-group.com/en/smt-solutions/handling/pcb-handling/buffering)
- IPTE, [FBU – FIFO Buffer Unit (giữ thứ tự, thời gian lưu tối thiểu)](https://www.ipte.com/smt/conveying/detail/fbu-fifo-buffer-unit)
- Conveyor Technologies, [MAG-ALL FIFO/LIFO Buffer – thông số tham khảo](https://www.manualsdir.com/manuals/334458/conveyor-technologies-mag-all.html)
- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007)
- Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA)
