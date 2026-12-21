---
title: "Conveyor – băng tải trung chuyển: máy đơn giản nhất line nhưng xuất hiện nhiều nhất"
date: 2026-12-17
tags: [back-end, conveyor, băng tải, SMEMA, vận chuyển, handling]
summary: Băng tải trung chuyển nối các máy trong line. Bài nói về cấu tạo, cơ cấu chỉnh độ rộng hai vít me, giao tiếp SMEMA, recipe độ rộng và tốc độ, căng đai, bảo dưỡng và xử lý lỗi.
draft: false
---
Đếm số máy trên một line back-end, băng tải trung chuyển thường chiếm nhiều nhất. Nó nằm giữa loader và printer, giữa các máy kiểm tra, ở chỗ người vận hành cần đứng xem strip, hoặc chỉ đơn giản là để nối hai máy cách xa nhau. Một line nhỏ có thể có năm, sáu chiếc.

![Vị trí conveyor trong line](h0-vi-tri-line.svg)

Vì đơn giản nên conveyor hay bị xem nhẹ khi lắp đặt. Nhưng strip kẹt ở conveyor cũng làm line dừng y như kẹt ở máy chính. Bài này lấy một dòng **băng tải trung chuyển dài khoảng 1 m do một nhà sản xuất trong nước chế tạo** làm tham chiếu (giấu tên).

## 1. Conveyor làm gì?

Một chu kỳ chỉ có ba bước:

1. **Nhận strip:** khi máy trước báo có board và băng tải đang trống, conveyor báo sẵn sàng nhận và chạy đai. Strip đi vào qua cảm biến đầu.
2. **Chuyển strip:** đai chạy cho tới khi strip chạm cảm biến cuối thì dừng (hoặc chạy luôn nếu máy sau đang sẵn sàng).
3. **Giao strip:** conveyor báo có board cho máy sau, chờ máy sau sẵn sàng, rồi chạy đai đẩy strip qua.

Có dòng conveyor còn làm thêm việc khác: dừng strip ở giữa cho người vận hành kiểm tra bằng mắt, lật strip, đổi hướng 90°, hoặc đệm vài strip khi máy sau chậm. Dòng tham chiếu chỉ làm việc trung chuyển.

## 2. Cấu tạo máy

![Cấu tạo conveyor](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Hai ray (một cố định, một di động) | Đỡ hai mép strip, dẫn đai | Hai ray phải song song trên toàn chiều dài; ray cố định phải thẳng hàng với ray cố định của máy kề bên (theo SMEMA, ray cố định thường là ray phía trước) |
| Đai dẹt chống tĩnh điện (ESD) | Chở strip bằng ma sát | Đai mòn, trùng, chạy lệch khỏi puly; điện trở bề mặt phải nằm trong dải ESD |
| Motor băng tải + puly | Motor bước kéo cả hai đai qua một trục chung | Motor nóng, kêu; puly lệch tâm |
| Cơ cấu chỉnh độ rộng | Hai vít me nối với nhau bằng một đai đồng bộ, một motor kéo cả hai | Đai đồng bộ trượt một răng là ray di động bị xiên |
| Cảm biến | Chỉ có bốn: cảm biến đầu (kiêm tín hiệu SMEMA vào), cảm biến cuối, giới hạn + và giới hạn − của cơ cấu độ rộng | Cảm biến đầu cuối bẩn hoặc lệch là lỗi hay gặp nhất |
| HMI | Màn hình chính, chạy tay, danh sách lỗi, cài đặt, I/O, model | |
| Cổng SMEMA | Hai cổng: một với máy trước, một với máy sau | Đèn trạng thái trên màn hình chính cho biết đang chờ ai |

!!! warning "Không có cảm biến cửa"
    Dòng tham chiếu không có nắp che liên động như loader hay buffer. Băng tải có thể tự chạy bất cứ lúc nào máy trước đưa strip sang. Khi thò tay vào lấy strip kẹt, bấm dừng trước, và tránh xa vùng vít me của cơ cấu độ rộng.

## 3. Nguyên lý

### 3.1 Giao tiếp SMEMA hai đầu

![Bắt tay SMEMA](h-smema.svg)

Conveyor là máy "nói chuyện hai phía". Phía vào, nó nhận Board Available từ máy trước và trả Machine Ready. Phía ra, nó gửi Board Available cho máy sau và chờ Machine Ready. Chuẩn SMEMA còn có tín hiệu tùy chọn *Failed Board Available* để báo board NG cho máy sau. Màn hình chính của dòng tham chiếu vẽ sẵn bốn đèn này. Khi cả line dừng cùng lúc mà không máy nào báo lỗi rõ ràng, xem bốn đèn của từng conveyor là cách nhanh nhất để tìm máy đang giữ line.

### 3.2 Chỉnh độ rộng bằng hai vít me

![Chỉnh độ rộng](h4-do-rong.svg)

Ray di động được dời bởi **hai vít me ở hai đầu băng tải**, nối với nhau bằng một đai đồng bộ và chạy chung một motor. Nhờ vậy hai đầu ray đi cùng một khoảng, ray luôn song song với ray cố định.

Khi đai đồng bộ bị trượt răng hoặc chùng, một đầu đi trước đầu kia: ray bị xiên. Hậu quả là strip đi qua đầu hẹp bị kẹt, qua đầu rộng thì lỏng và đi lệch. Màn hình vẫn hiển thị đúng độ rộng vì máy chỉ đếm xung motor. Vì vậy sau mỗi lần đổi model, đo lại độ rộng bằng thước ở ba chỗ: đầu, giữa và cuối băng tải.

Máy biết độ rộng thực tế nhờ **về gốc**: ray di động chạy về cảm biến gốc rồi máy cộng trừ xung từ đó. Nếu mất gốc (vừa bật nguồn, vừa chạm giới hạn, vừa đẩy ray bằng tay), độ rộng hiển thị không còn đúng.

## 4. Recipe

Dòng tham chiếu lưu được 8 model, mỗi model gồm **tên, độ rộng (mm) và tốc độ (mm/s)**. Chọn model rồi bấm **Apply** thì máy mới thật sự dời ray và đổi tốc độ. Lỗi phổ biến nhất ở conveyor là chọn model mà quên Apply.

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ rộng | Bề rộng strip + 0,5–1 mm, **bằng đúng** máy trước và máy sau | Các máy trong line lệch độ rộng nhau là kẹt ở chỗ giao |
| Tốc độ | Thường đặt bằng tốc độ máy kề bên, ví dụ 5–15 m/min (~80–250 mm/s, ví dụ minh họa). Băng tải bán sẵn công bố dải chỉnh như 0,5–20 m/min, có dòng chạy cố định 10 m/min | Tốc độ hai máy chênh nhiều thì strip bị giật hoặc trượt ở chỗ giao |
| Dải độ rộng của máy | Thường cỡ 50–320 mm cho dòng này | Đo lại min/max thực tế khi nghiệm thu, vì giới hạn cơ khí có thể khác một chút so với spec |
| Chiều cao mặt băng tải | Theo chuẩn line. SMEMA khuyến nghị chỉnh được trong khoảng 940–965 mm (từ sàn tới mặt dưới board); máy bán sẵn hay ghi 900 ±20 mm hoặc 950 mm | Chỉnh bằng chân máy, đo theo máy kề bên chứ không theo con số mặc định; lệch vài mm là strip vấp |

!!! note "Quản lý recipe (gợi ý)"
    Với cả line, giữ một bảng chung: mỗi model một dòng, mỗi máy một cột độ rộng và tốc độ. Khi đổi model, đi một lượt từ loader tới unloader và kiểm tất cả conveyor đã Apply đúng model chưa. Line có sáu conveyor thì chỉ cần sót một chiếc là kẹt.

## 5. Vận hành

Đổi model, hoặc chạy lại sau khi xử lý lỗi:

1. Bấm **STOP**.
2. Kiểm tên model trên màn hình chính. Sai thì vào màn hình model chọn lại và bấm **Apply**.
3. Bấm **RESET** để xóa lỗi.
4. Bấm **START**.

Màn hình chạy tay có nút chạy thuận/ngược kiểu giữ (nhả tay là dừng), nút mở/đóng độ rộng, nút về gốc độ rộng và nút xóa bộ đếm. Nếu Apply mà ray không chạy, vào màn hình chạy tay kiểm đèn giới hạn rồi **về gốc độ rộng** trước khi Apply lại.

## 6. Bảo dưỡng

![Căng đai và tracking](h5-cang-dai.svg)

Bảo dưỡng conveyor xoay quanh hai cơ cấu: đai băng tải và cơ cấu hai vít me.

| Tần suất | Đai băng tải | Cơ cấu độ rộng |
|---|---|---|
| Hằng ngày | Nghe tiếng lạ ở motor và puly; nhìn đai có tuột, chùng không; xem cáp motor | Độ rộng có đúng cài đặt không; hai đầu ray có đi đều không |
| Hằng tuần | Kiểm độ căng đai; lau puly và đai bằng vải khô; kiểm ốc giá motor | Kiểm hai vít me song song; đai đồng bộ có mòn, nứt không; bôi trơn ray trượt |
| Hằng tháng | Bôi trơn ổ bi motor; đo điện trở cuộn dây và dòng chạy, so với datasheet motor; thay đai khi mòn khoảng một phần ba độ dày | Đo độ song song hai ray; kiểm ổ bi đầu trục và khớp nối motor |

**Căng đai băng tải:** tắt nguồn và khóa nguồn theo quy trình LOTO của nhà máy, nới hai ốc ở con lăn căng (không tháo hẳn), dịch con lăn để kéo căng, ấn ngón tay vào giữa đai thấy võng vài mm là đạt, siết lại ốc, chạy thử ở tốc độ thấp. Sau khi căng, chạy nhiều vòng và nhìn **đai có nằm giữa puly không** (tracking). Đai bò dần ra mép là puly không thẳng hàng hoặc hai bên căng không đều.

**Cơ cấu độ rộng:** chỉ chỉnh khi máy dừng và không có strip trên băng tải. Không thò tay vào vùng hai vít me khi máy đang chạy.

## 7. Xử lý lỗi thường gặp

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Lỗi cảm biến đầu/cuối | Cáp tín hiệu lỏng, đứt; cảm biến bẩn hoặc lệch; strip kẹt ngay vị trí cảm biến | Bấm dừng rồi mới lấy strip kẹt ra; lau và chỉnh cảm biến; xem đèn cảm biến trên màn hình chạy tay khi đưa tay che |
| Chạm giới hạn + hoặc − | Độ rộng vượt hành trình; mất gốc | Màn hình chạy tay: mở hoặc đóng ray cho ra khỏi giới hạn, về gốc độ rộng, Apply lại model |
| Bấm START không chạy | Model sai; còn lỗi chưa RESET; chưa đủ nguồn | Xem khung lỗi trên màn hình chính; RESET; kiểm model |
| Độ rộng, tốc độ không đúng model | Chọn model nhưng chưa Apply; chọn nhầm model | Vào màn hình model, chọn đúng và Apply |
| Strip kẹt hoặc đi lệch | Độ rộng không hợp strip; ray xiên do đai đồng bộ trượt; đai băng tải lệch | Đo độ rộng ở ba vị trí; căn lại đồng bộ hai vít me |
| Tốc độ không ổn định | Motor hoặc driver làm việc không ổn định; đai trượt; tải bất thường | Theo dõi tốc độ trên màn hình; kiểm độ căng đai; đo dòng motor |
| Không mở/thu được độ rộng | Motor hỏng; ray trượt kẹt, khô dầu | Kiểm motor; tra dầu ray; kiểm cảm biến giới hạn |
| Độ rộng không chính xác | Vít me trượt; đai đồng bộ mòn; mất gốc | Về gốc lại; kiểm cơ cấu truyền động; hiệu chỉnh lại quy đổi xung/mm nếu cần |
| Cả line dừng cùng lúc | Mất tín hiệu SMEMA; cáp lỗi; một máy khác đang báo lỗi | Xem bốn đèn SMEMA của từng conveyor, tìm máy đang tắt Machine Ready |

!!! warning "Lỗi lặp lại sau khi RESET"
    Lỗi cảm biến hoặc giới hạn quay lại nhiều lần sau RESET thường là cơ khí: ray xiên, cảm biến lỏng, đai đồng bộ chùng. RESET thêm không giải quyết được. Dừng máy và kiểm cơ khí.

## 8. Nghiệm thu conveyor

Các mục đáng kiểm khi nghiệm thu một băng tải trung chuyển:

- Đai chống tĩnh điện, không rách; điện trở bề mặt đúng dải ghi trên datasheet của đai (ví dụ một nhà cung cấp đai dẹt cho linh kiện điện tử ghi 10⁶–10⁹ Ω, đo ở 23 °C, 50% RH).
- Đai chạy giữa puly sau vài trăm vòng.
- Tốc độ thực tế ở mức thấp, giữa, cao khớp với cài đặt (sai số vài phần trăm).
- Độ rộng nhỏ nhất và lớn nhất; chỉnh độ rộng ở chế độ tự động và chạy tay đều mượt.
- Hai ray song song trên toàn chiều dài (sai lệch dưới 0,5 mm).
- Chiều cao mặt băng tải khớp chuẩn line.
- Strip dừng đúng chỗ, cảm biến phát hiện đủ 100%.
- Chạy liên tục vài giờ không kẹt, không lệch đai; bộ đếm không sai.
- SMEMA với máy trước và sau, recipe lưu được sau khi tắt mở nguồn, EMG làm máy dừng và không tự chạy lại.


!!! note "Xử lý sự cố"
    Các lỗi cấp line khi các máy vận chuyển chạy cùng nhau (line đứng không rõ máy nào giữ, kẹt ở chỗ nối, đổi model, dữ liệu OK/NG lệch): [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/).

## Tài liệu tham khảo

- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007)
- Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA)
- PCBSync, [IPC-9851 Explained: SMEMA Machine Interface for SMT Lines](https://pcbsync.com/ipc-9851/)
- IPC, [IPC-HERMES-9852: chuẩn kế thừa SMEMA](https://webstore.ansi.org/standards/ipc/ipchermes98522019)
- Manncorp, [Pass-Through / Inspection Conveyor - CT Series](https://www.manncorp.com/products/pass-through-inspection-conveyor-ct-series) (ví dụ thông số: 10 m/min, cao 950 mm, đai dẹt ESD)
- Grove Sales, [IS 500mm SMT Conveyor](https://grovesales.co.uk/cdn/shop/files/IS-500mm_SMT_Conveyor.pdf) (ví dụ thông số: 0,5–20 m/min, cao 900 ±20 mm)
- MISUMI, [Flat Belt For Electronic Parts Transfer](https://my.misumi-ec.com/vona2/detail/110310398249/) (điện trở bề mặt đai 10⁶–10⁹ Ω)
