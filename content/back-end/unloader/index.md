---
title: "Unloader – máy nhận strip cuối line: nơi dữ liệu OK/NG phải khớp với thực tế"
date: 2026-12-17
tags: [back-end, unloader, magazine, SMEMA, handling]
summary: Unloader nhận strip từ máy trước và xếp vào magazine. Bài đi qua chu kỳ, cấu tạo, chế độ OK và OK/NG, tự đổi magazine, giao tiếp SMEMA, bảo dưỡng và xử lý lỗi.
draft: false
---
Unloader đứng cuối line, làm ngược việc của [loader](/back-end/loader/): nhận strip từ máy trước và đẩy từng strip vào một tầng trống của magazine. Magazine đầy được mang sang công đoạn kế tiếp hoặc vào kho chờ.

![Vị trí unloader trong line](h0-vi-tri-line.svg)

Unloader ít khi hỏng nặng, nhưng hai thứ ở đây ảnh hưởng thẳng tới chất lượng lô hàng: **strip có vào hộp trơn tru không** (trầy, cấn mép là lỗi ngoại quan), và **số OK/NG trong hộp có khớp với kết quả kiểm tra không**. Bài này lấy cùng dòng máy tham chiếu với bài loader (giấu tên). Hai máy chung khung, chung phần lớn cơ khí, nên bài này tập trung vào những gì khác.

## 1. Unloader làm gì trong một chu kỳ?

![Chu kỳ unloader](h1-chu-ky.svg)

1. **Nạp magazine trống** vào vị trí, máy kiểm có hộp.
2. **Về gốc** trục Z, độ rộng và tay đẩy.
3. **Bật Machine Ready** để báo máy trước là sẵn sàng nhận.
4. **Nhận strip:** strip chạy qua cảm biến đầu rồi dừng ở cảm biến cuối. Máy tắt Machine Ready để máy trước không đưa strip tiếp.
5. **Đưa tầng trống về ngang băng tải:** trục Z chạy tới vị trí tầng cần xếp.
6. **Đẩy strip vào magazine,** tay đẩy rút về, bộ đếm tăng 1.
7. **Magazine đầy:** tự chuyển sang magazine thứ hai; cả hai đầy thì báo lỗi và ngừng nhận.

Ở dòng tham chiếu, một chu kỳ nhận, căn và xếp mất khoảng 5–15 giây tùy tầng. Để so sánh, một máy magazine loader/unloader bán sẵn công bố chu kỳ 7–23 giây (bản tốc độ cao 4–16 giây) và khoảng 30 giây cho một lần đổi magazine.

## 2. Cấu tạo máy

![Cấu tạo unloader](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Băng tải vào | Hai đai dẹt nhận strip từ máy trước | Chiều cao mặt băng tải lệch với máy trước làm strip vấp ở chỗ giao |
| Cụm căn strip (pre-aligner) | Dùng vít me ép nhẹ cho strip thẳng trước khi đẩy | Strip chưa thẳng mà đã đẩy thì cấn mép rãnh magazine |
| Tay đẩy (pusher) | Đẩy strip từ băng tải vào rãnh magazine | Tay lệch tâm, đẩy quá sâu hoặc quá nông; phải rút hẳn về mới được di chuyển cụm trượt |
| Cụm nâng hạ (trục Z) | Hai trục dẫn hướng mỗi bên + vít me, nâng hạ magazine | Đai trục Z trượt làm tầng lệch, tay đẩy đâm vào thanh ngăn tầng |
| Hai vị trí magazine | Một hộp đang nhận, một hộp chờ | Thay hộp xong phải xóa dữ liệu đúng hộp đó |
| Cụm chỉnh độ rộng | Motor bước + vít me, có gốc và giới hạn | Về gốc trước khi chỉnh độ rộng |
| Cảm biến, xy lanh, HMI, SMEMA | Giống loader | Xem [bài loader](/back-end/loader/) |

## 3. Nguyên lý

### 3.1 Giao tiếp với máy trước

![Bắt tay SMEMA](h-smema.svg)

Với unloader thì chiều ngược lại so với loader: unloader chỉ nói chuyện với **máy trước**. Nó bật Machine Ready khi có chỗ trống và tay đẩy đã sẵn sàng, rồi chờ máy trước bật Board Available. Chuẩn SMEMA còn có tín hiệu tùy chọn **Failed Board Available** để máy trước báo tấm sắp chuyển sang là tấm lỗi; line nào dùng tín hiệu này hay chỉ truyền kết quả OK/NG bằng dữ liệu thì cần hỏi rõ khi bàn giao. Khi cả hai magazine đều đầy, unloader giữ Machine Ready tắt. Máy trước (thường là buffer) sẽ giữ strip lại hoặc cất vào bộ đệm, và nếu không ai thay hộp thì cả line dừng dần từ cuối lên đầu.

!!! note "Line đứng mà không máy nào báo lỗi"
    Đi từ cuối line lên và nhìn đèn SMEMA của từng máy. Máy đầu tiên đang tắt Machine Ready là máy đang giữ cả line. Rất hay gặp trường hợp unloader đầy hộp nhưng còi bị tắt, người vận hành không để ý.

### 3.2 Chế độ OK và OK/NG

![Chế độ nhận OK và OK/NG](h4-che-do.svg)

Kết quả kiểm tra (thường từ máy AOI phía trước) đi theo từng strip qua buffer tới unloader. Dòng tham chiếu có hai chế độ:

- **Chỉ nhận OK:** strip NG không được xếp vào hộp hàng tốt. Strip NG được lấy ra ở đâu (giữ lại ở máy trước hay đưa ra khay riêng) tùy cách cấu hình line, cần hỏi rõ khi bàn giao.
- **OK + NG:** nhận cả hai loại. Bộ đếm OK và NG tách riêng, và trên màn hình chính có đèn báo strip đang nhận là OK hay NG.

Khi máy mất dấu dữ liệu một strip, HMI hỏi gán OK, gán NG hoặc yêu cầu đẩy ra. Ở unloader, câu trả lời này quyết định strip đó nằm trong hộp nào, nên **luôn kiểm thực tế** (tem, kết quả AOI trên máy trước) trước khi chọn.

### 3.3 Tự đổi magazine

![Tự đổi magazine](h3-doi-magazine.svg)

Khi magazine thứ nhất đầy, máy tự chuyển sang magazine thứ hai và tiếp tục nhận. Người vận hành có cả thời gian xếp đầy một hộp để thay hộp thứ nhất mà line không phải dừng. Sau khi thay hộp, nhớ **xóa dữ liệu của đúng hộp vừa thay** trên HMI. Nếu không, máy vẫn tưởng hộp đó đầy và sẽ báo đầy dù hộp đã trống.

## 4. Recipe và thông số

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ rộng băng tải | Bề rộng strip + 0,5–1 mm, bằng với máy trước | Khác độ rộng với máy trước là kẹt ở chỗ giao |
| Tốc độ băng tải | ~100 mm/s | Nhanh quá thì strip lố cảm biến cuối, tay đẩy đẩy hụt |
| Chế độ chạy | OK hoặc OK + NG | Phải đúng với quy định của khách cho từng sản phẩm |
| Vị trí 1, bước nhảy | Dạy theo magazine thật | Tay đẩy phải vào giữa rãnh, không chạm thanh ngăn tầng trên hoặc dưới |
| Hành trình tay đẩy | Strip vào hết rãnh, mép không lòi ra | Lòi ra thì khi trục Z chạy sẽ cấn và gãy strip |
| Thời gian chờ | Vài giây đến vài chục giây | Báo lỗi khi đã nhận strip mà mãi chưa đẩy được vào hộp |

!!! note "Quản lý recipe (gợi ý)"
    Recipe của unloader nên khớp tên và độ rộng với loader cùng line. Khi khách đổi model, kiểm cả hai đầu line cùng lúc. Ghi rõ chế độ OK hay OK/NG trong bảng recipe, vì đây là thứ người vận hành hay đổi tay mà không ghi lại.

## 5. Vận hành và bảo dưỡng

Thứ tự vận hành giống loader: dừng, kiểm model, kiểm và xóa dữ liệu hộp nếu chạy lại từ đầu, xóa lỗi, về gốc ở màn hình chính, chạy. Riêng unloader có thêm bước **chọn chế độ OK hoặc OK/NG** trước khi chạy.

![Bảo dưỡng unloader](h5-bao-duong.svg)

Bảo dưỡng giống hệt loader vì cơ khí giống nhau: dầu cho trục dẫn hướng, mỡ cho vít me nâng hạ, căng đai băng tải, đai cụm độ rộng và tay đẩy, đai cụm đưa strip vào magazine, hằng tháng. Sau khi căng đai tay đẩy, căn tay đẩy lại vào chính giữa hai băng tải rồi mới siết ốc.

!!! warning "An toàn khi bảo dưỡng"
    Tắt máy, khóa và treo thẻ (LOTO) nguồn điện, đóng van và xả khí nén trước khi căng đai hay bôi trơn. Trước khi nới đai trục Z, hạ cụm nâng xuống thấp nhất hoặc kê chặn: phanh thường nằm ở motor, nới đai thì phanh không còn giữ được cụm nâng và magazine. Không bypass công tắc cửa để chạy thử khi cửa mở.

## 6. Xử lý lỗi thường gặp

![Cây xử lý lỗi](h6-xu-ly-loi.svg)

| Lỗi | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Đã nhận strip nhưng không đẩy vào hộp được (timeout) | Tầng magazine chưa ngang băng tải; tay đẩy kẹt; magazine sai loại | Kiểm vị trí tầng và tay đẩy ở chế độ thủ công; kiểm đai trục Z |
| Tay đẩy chưa rút về mà cụm trượt muốn chạy | Cảm biến tay đẩy lệch; tay bị vướng strip | Rút tay đẩy về bằng tay ở màn hình thủ công, kiểm cảm biến |
| Lỗi xy lanh | Thiếu khí, van tổng chưa mở, cảm biến xy lanh | Như loader |
| Kẹt strip ở chỗ giao với máy trước | Chiều cao hoặc độ rộng hai máy lệch nhau; strip cong | Đo chiều cao mặt băng tải hai máy (SMEMA quy định băng tải chỉnh được trong 940–965 mm tính từ sàn tới mặt dưới tấm, ray trước cố định); đặt cùng độ rộng |
| Chạm giới hạn trục Z hoặc độ rộng | Như loader | Jog tay đưa trục ra khỏi giới hạn, về gốc lại; kiểm công tắc |
| Magazine đầy | Cả hai hộp đã đầy | Thay hộp, xóa dữ liệu hộp vừa thay |
| Báo đầy dù hộp trống | Chưa xóa dữ liệu sau khi thay hộp | Xóa dữ liệu hộp tương ứng trên HMI |
| Không thấy dữ liệu strip | Strip bị lấy tay ra; cảm biến chập chờn | Kiểm thực tế, gán OK, NG hoặc yêu cầu đẩy ra |
| Số đếm OK/NG không khớp với AOI | Gán dữ liệu tay sai; strip bị lấy ra giữa đường | Đối chiếu log AOI và bộ đếm unloader; tìm chỗ strip bị lấy ra |

!!! warning "Strip trầy hoặc cấn mép trong magazine"
    Đây là lỗi chất lượng, không chỉ là lỗi máy. Khi khách báo strip trầy, kiểm lần lượt: cụm căn strip có làm việc không, tay đẩy có vào giữa rãnh không, mép strip có lòi ra khỏi rãnh khi trục Z chạy không, vật liệu rãnh magazine có còn tốt không.

!!! warning "Lấy strip kẹt"
    Bấm dừng (hoặc EMG) trước khi thò tay vào vùng tay đẩy và cụm nâng; trục Z và tay đẩy có thể chạy tiếp khi cảm biến thấy strip được lấy ra. Không bypass công tắc cửa. Strip lấy tay ra phải được ghi lại để bộ đếm OK/NG còn khớp.


!!! note "Xử lý sự cố"
    Các lỗi cấp line khi các máy vận chuyển chạy cùng nhau (line đứng không rõ máy nào giữ, kẹt ở chỗ nối, đổi model, dữ liệu OK/NG lệch): [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/).

## Tài liệu tham khảo

- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007)
- Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA)
- PCBSync, [IPC-9851 Explained: SMEMA Machine Interface for SMT Lines](https://pcbsync.com/ipc-9851/)
- FlexLink, [Smart PCB handling system – loader/unloader catalog](https://pdf.directindustry.com/pdf/flexlink/smart-pcb-handling-system/14951-645263.html)
- Conveyor Technologies, [MMAG-ALL buffer/loader/unloader – thông số tham khảo](https://www.manualsdir.com/manuals/334459/conveyor-technologies-mmag-all.html) (chu kỳ 7–23 s, đổi magazine 30 s, cửa có khóa liên động)
