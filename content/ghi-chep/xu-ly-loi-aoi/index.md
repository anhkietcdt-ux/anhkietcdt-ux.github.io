---
title: "Xử lý lỗi máy AOI (Pre-AOI và Post-AOI): sổ tay mang theo khi đi site"
date: 2026-12-20
tags: [AOI, pre-aoi, post-aoi, troubleshooting, false call, hiệu chuẩn, FSE]
summary: Sổ tay xử lý sự cố cho máy AOI 3D kiểm tra die trước và sau lò reflow - tách lỗi của AOI khỏi lỗi sản phẩm, bảng tra nhanh theo cụm máy, phân tích 4 lỗi điển hình (false call khi đổi lô vật liệu, lệch die đồng loạt, đo cao và nghiêng sai, không reset được dừng khẩn), các nhóm alarm, PM, hiệu chuẩn và checklist sau xử lý.
draft: false
---
Trong line flip chip, cùng một kiểu máy AOI 3D thường đứng ở hai chỗ:

- **Pre-AOI** sau máy gắn chip, kiểm tra die có đủ, đúng vị trí, đúng hướng không.
- **Post-AOI** sau lò reflow, kiểm tra die sau khi hàn: lệch, nghiêng, độ cao, cặn và dị vật.

Kiến thức nền về hai máy này xem bài [Pre-AOI](/back-end/pre-aoi/) và [Post-AOI](/back-end/post-aoi/). Bài này dành cho lúc **chính máy AOI** có vấn đề, hoặc khi chưa rõ lỗi nằm ở AOI hay ở sản phẩm. Khi AOI đo đúng và die lệch thật, xem bài [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/). Khung chung xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/) và [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/).

Máy tham chiếu là một dòng AOI 3D hai lane của một hãng châu Á (giấu tên). Máy có đầu đo gồm camera, đèn nhiều góc và máy chiếu vân trên gantry X/Y. Băng tải hai lane có stopper, kẹp và tự chỉnh độ rộng ray.

![Những điểm hay phát sinh lỗi trên máy AOI](t0-diem-hay-loi.svg)

## 1. Trước khi đụng vào máy

### 1.1 An toàn

- Làm việc trong vùng gantry phải dừng máy và LOTO theo quy định nhà máy.
- Chế độ bảo trì có thể cho phép motor kẹp và stopper chạy khi cửa mở. Giữ tay ngoài vùng kẹp.
- Không thổi khí nén vào trong máy hay vào kính quang học. Bụi bị đẩy vào trục motor và cụm quang.
- Ray dẫn hướng và vít me dễ gỉ: đeo găng khi chạm vào, không để mồ hôi hay nước dính lên.

### 1.2 Thu thập thông tin

| Hỏi / lấy | Vì sao |
|---|---|
| Ảnh màn hình alarm, màu đèn tháp | Phân biệt đang chờ review lỗi hay lỗi máy |
| Lỗi ở lane nào, chương trình nào, unit nào | Chỉ một lane: nghi cơ khí lane đó. Chỉ một chương trình: nghi recipe |
| Gần đây có đổi lô die, lô substrate, nhà cung cấp không | Màu nền và độ bóng đổi là nguyên nhân hàng đầu của false call |
| Dữ liệu lệch die theo thời gian, theo vị trí unit | Cho biết lệch hệ thống hay ngẫu nhiên |
| Kết quả Pre-AOI và Post-AOI của cùng strip | Lệch có từ trước lò hay mới sinh ra trong lò |
| Lần hiệu chuẩn, PM gần nhất | Mốc để biết phép đo còn tin được không |

### 1.3 Câu hỏi đầu tiên: AOI sai hay sản phẩm sai?

![Tách lỗi của AOI khỏi lỗi sản phẩm](t1-aoi-hay-san-pham.svg)

- Cho chạy lại **đúng strip đó** vài lần ở cùng lane. Kết quả nhảy giữa các lần là lỗi phép đo.
- Kết quả lặp lại thì đo lại vài unit AOI báo bằng **kính hiển vi** hoặc thiết bị đo độc lập. Lỗi thật thì tìm ở máy gắn chip hoặc lò. Không lỗi là false call, sửa ở recipe.
- Kiểm tra AOI bằng **mẫu chuẩn** (strip mẫu có kết quả lưu sẵn) và **jig 3D** có các bậc chiều cao biết trước. Lệch so với mốc thì hiệu chuẩn lại trước khi kết luận gì khác.

!!! warning "Phân biệt lỗi máy / vật liệu / recipe / thao tác"
    - **Máy:** mọi chương trình đều bị, mẫu chuẩn cũng lệch, kết quả chạy lại không lặp.
    - **Vật liệu:** bắt đầu đúng lúc đổi lô die hoặc substrate.
    - **Recipe:** chỉ một chương trình, sau khi có người sửa ngưỡng hay học lại.
    - **Thao tác:** người review quen tay bấm "pass" cho hết báo lỗi, lỗi thật bị lọt.

## 2. Bảng tra nhanh

### 2.1 Kết quả kiểm tra

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| False call tăng vọt từ một thời điểm | Đổi lô die hoặc substrate: màu, độ bóng khác | Đối chiếu thời điểm với lô vật liệu → so ảnh lô cũ và mới | Mục 3.1 | Báo trước khi đổi lô; giữ mẫu lô mới để dạy lại |
| Lệch die báo đồng loạt một hướng | Máy gắn chip lệch thật, hoặc AOI hiệu chuẩn/fiducial sai | Đo lại bằng kính hiển vi → chạy mẫu chuẩn trên AOI | Mục 3.2 | Theo dõi xu hướng lệch, không chỉ đạt/không đạt |
| Báo nghiêng, sai độ cao ở die gần mép strip (Post-AOI) | Strip cong sau lò; mặt tham chiếu đặt sai | Xem bản đồ lỗi theo vị trí → đo cong vênh strip | Mục 3.3 | Dùng mặt tham chiếu cục bộ quanh die |
| Báo thiếu die khi die vẫn còn | Ngưỡng chiều cao đặt sai so với độ dày die; ánh sáng làm mất mép | Xem ảnh 3D tại unit → kiểm tra thông số độ dày die trong recipe | Sửa độ dày die, chỉnh ngưỡng theo dữ liệu | Cập nhật recipe khi đổi loại die |
| Báo cặn, dị vật sau lò quá nhiều | Cặn flux thật (xem lò, deflux) hoặc ngưỡng 2D quá nhạy | Soi unit bằng kính hiển vi | Cặn thật: báo quy trình; không có: chỉnh ngưỡng | Có mẫu ảnh "cặn chấp nhận được" cho người review |
| Lỗi thật lọt qua, phát hiện ở công đoạn sau | Ngưỡng nới quá rộng; người review bấm pass quen tay | Lấy lại ảnh unit lọt → xem điểm số lúc đó | Siết lại ngưỡng; đào tạo người review | Kiểm tra định kỳ bằng mẫu có lỗi biết trước |

### 2.2 Vision và nhận dạng

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Không nhận fiducial strip | Fiducial bẩn, oxy hóa; vùng tìm quá rộng ôm cả chi tiết giống fiducial; ánh sáng không hợp | Xem ảnh tại fiducial → so điểm khớp với strip tốt | Thu hẹp vùng tìm, học lại trên vài strip; dùng fiducial thay thế | Học trên nhiều lô |
| Đọc mã 2D unit hoặc strip không được | Mã khắc mờ; vùng tìm lệch; lấy nét | Xem ảnh vùng mã trên nhiều strip | Chỉnh vùng tìm, ánh sáng; báo công đoạn khắc mã | Theo dõi tỉ lệ đọc mã |
| Ảnh một vùng tối hoặc chói bất thường | Một đèn hay một máy chiếu yếu; kính bẩn | Xem ảnh tấm chuẩn → kiểm tra đèn báo của từng máy chiếu | Lau kính; kiểm tra ánh sáng, máy chiếu theo quy trình hãng | Lau kính theo lịch |

### 2.3 Băng tải hai lane và cơ khí

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Strip không vào, dừng sai chỗ ở một lane | SMEMA lane đó; cảm biến bẩn; stopper kẹt | Đèn SMEMA → đèn cảm biến → chạy stopper ở chế độ bảo trì | Lau cảm biến, chỉnh stopper | Kiểm tra từng lane trong PM |
| Báo có strip khi không có, ray không chịu chỉnh | Cảm biến đúng vị trí bị kích khi đầu đo đi qua; vật lạ | Bỏ strip ra, cho đầu đo đi ngang cảm biến, xem đèn | Chỉnh độ nhạy cảm biến | Kiểm tra độ nhạy sau mỗi lần lau, thay cảm biến |
| Độ rộng ray thực tế khác giá trị trên màn hình | Mất gốc của trục chỉnh rộng; vít me bẩn | Đo độ rộng ở cả hai đầu ray | Chạy lại hiệu chuẩn độ rộng ray theo quy trình hãng | Hiệu chuẩn định kỳ, sau khi va chạm |
| Kết quả lệch chỉ ở một lane | Kẹp lane đó không đều; ray lane đó không song song | Chạy cùng strip ở hai lane, so kết quả | Chỉnh kẹp, căn song song ray | Kiểm tra kẹp từng lane |
| Không về gốc, lỗi vị trí trục | Thước encoder bẩn hoặc xước; thiếu bôi trơn; vật cản | Soi thước và đầu đọc → đẩy tay trục khi đã LOTO | Lau thước đúng cách (không đè, không làm xước); bôi trơn | Lau thước theo lịch |

### 2.4 Phần mềm, dữ liệu, giao tiếp

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Không ghép được dữ liệu Pre-AOI với Post-AOI | Đọc mã strip lỗi ở một máy; đặt tên chương trình khác nhau | So danh sách mã strip ở hai máy | Sửa đọc mã; thống nhất quy tắc đặt tên | Ghi quy tắc vào hồ sơ line |
| Phần mềm chậm, lưu ảnh lỗi | Ổ đĩa đầy vì lưu cả ảnh unit tốt | Dung lượng ổ đĩa → cấu hình lưu ảnh | Giảm lưu ảnh tốt, dọn theo quy định | Theo dõi dung lượng hằng tuần |
| Kết quả không lên hệ thống nhà máy | Mất mạng; đường dẫn, định dạng đổi | File kết quả có được tạo không → ping máy chủ | Sửa mạng, đường dẫn; báo IT nhà máy | Ghi cấu hình xuất dữ liệu sau buyoff |

## 3. Bốn lỗi điển hình, phân tích kỹ

### 3.1 False call tăng khi đổi lô vật liệu

![Cùng recipe trên hai lô vật liệu khác nhau](t2-doi-lo.svg)

AOI tìm die dựa vào tương phản giữa die và nền. Substrate lô mới có mask sáng hơn, hoặc die mới có mặt sau bóng hơn, là đủ để máy tìm sai mép die. Kết quả là báo lệch hoặc báo thiếu die hàng loạt, dù máy gắn chip không đổi gì.

Các bước:

1. Đối chiếu thời điểm false call tăng với thời điểm đổi lô. Lấy vài strip lô cũ (nếu còn) chạy lại: lô cũ vẫn tốt là đúng hướng.
2. So ảnh lô cũ và lô mới ở cùng unit: độ sáng nền, độ sáng die, vùng chói.
3. Chỉnh lại ánh sáng cho lô mới, rồi mới chỉnh ngưỡng. Thứ tự này quan trọng: chỉnh ngưỡng trên ảnh xấu chỉ làm lọt lỗi.
4. Dạy và tinh chỉnh trên **nhiều strip tốt đã xác nhận**, không phải một strip. Một strip có thể không đại diện cho cả lô.
5. Thử recipe mới trên cả lô cũ và lô mới. Nếu hai lô cần cài đặt quá khác nhau, tách thành hai chương trình và quản lý theo lô.

!!! warning "Sai lầm hay gặp"
    - Nới ngưỡng lệch cho hết báo. Die lệch thật cũng sẽ qua.
    - Dạy lại trên đúng một strip rồi áp cho cả lô.
    - Không lưu bản cũ trước khi sửa, không quay lại được khi lô cũ chạy tiếp.

### 3.2 Lệch die báo đồng loạt: AOI hay máy gắn chip?

![Ba kiểu lệch và ý nghĩa](t3-kieu-lech.svg)

Khi AOI báo nhiều die lệch, nhìn **kiểu lệch** trên bản đồ trước:

| Kiểu lệch | Thường do |
|---|---|
| Lệch đều một hướng | Offset hệ thống: hiệu chuẩn camera ở máy gắn chip, hoặc fiducial/hiệu chuẩn của AOI |
| Xoay quanh tâm strip | Góc xoay của strip hay của fiducial bị học sai |
| Ngẫu nhiên | Rung, nozzle, vật liệu; ít khi do hiệu chuẩn |

Các bước:

1. Đo lại vài unit bằng kính hiển vi hoặc thiết bị đo độc lập. Khớp với AOI thì die lệch thật.
2. Chạy **mẫu chuẩn** trên AOI. Mẫu chuẩn cũng báo lệch thì lỗi ở AOI: kiểm tra fiducial, hiệu chuẩn camera.
3. Chạy cùng strip ở hai lane. Chỉ một lane báo lệch là cơ khí lane đó (kẹp, ray).
4. So với dữ liệu Post-AOI của cùng strip. Lệch có từ Pre-AOI và giữ nguyên sau lò là lỗi lúc gắn. Lệch xuất hiện sau lò là die trôi trong lò (xem bài [Post-AOI](/back-end/post-aoi/)).
5. AOI đúng thì chuyển sang máy gắn chip, xem bài [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/).

!!! warning "Sai lầm hay gặp"
    - Bù offset ở máy gắn chip theo số của AOI khi chưa xác nhận AOI đúng. Kết quả là die bị dời thật.
    - Chỉ nhìn tỉ lệ NG, không nhìn hướng lệch.

### 3.3 Đo cao và nghiêng sai sau lò

![Mặt tham chiếu chung và cục bộ trên strip cong](t4-tham-chieu-3d.svg)

Post-AOI dùng độ cao và độ nghiêng của die làm dấu hiệu gián tiếp của bump hở. Strip thường cong sau khi qua lò. Nếu độ cao được tính so với **một mặt phẳng chung** cho cả strip, die ở mép strip sẽ bị báo nghiêng dù thật ra nằm song song với substrate ngay dưới nó.

Các bước:

1. Xem bản đồ lỗi: báo nghiêng dồn về mép hay góc strip là dấu hiệu của cong vênh.
2. Kiểm tra recipe: độ cao có được tính so với vùng substrate **ngay quanh die** không.
3. Kiểm tra phép đo 3D bằng jig có các bậc chiều cao biết trước, và kiểm tra máy chiếu trên một mặt phẳng sạch. Kính máy chiếu bẩn làm vân mờ, số đo cao trôi.
4. Lau kính camera và máy chiếu đúng cách: thổi bụi bằng bóng thổi hoặc chổi mềm (không dùng khí nén), rồi lau bằng giấy lau kính với dung dịch lau kính, xoay tròn từ tâm ra ngoài.
5. Nếu jig không đạt sau khi lau, hiệu chuẩn 3D theo quy trình hãng, rồi kiểm tra lại bằng jig.

!!! warning "Sai lầm hay gặp"
    - Nới ngưỡng nghiêng cho hết báo ở mép strip. Die nghiêng thật ở giữa strip cũng lọt.
    - Hiệu chuẩn 3D khi kính còn bẩn.

### 3.4 Không reset được dừng khẩn

![Mạch dừng khẩn hai kênh](t5-dung-khan-hai-kenh.svg)

Mạch dừng khẩn của máy thường có **hai kênh** chạy qua tất cả nút dừng khẩn và công tắc cửa. Chỉ cần một kênh hở là máy dừng, và chỉ reset được khi **cả hai kênh cùng đóng**. Vì vậy có lúc mọi nút đều đã nhả, cửa đã đóng mà máy vẫn không reset: một tiếp điểm của một công tắc không đóng.

Các bước:

1. Nhả hết nút dừng khẩn, đóng hết cửa. Chờ vài giây rồi mới reset theo thứ tự hãng quy định (thường là reset mạch an toàn, sau đó reset lỗi PLC).
2. Nếu vẫn không reset được: xem đèn trạng thái của rơ le an toàn (nếu có) để biết kênh nào hở.
3. Lần theo từng nút và công tắc cửa: nhấn nhả lại, kiểm tra cơ cấu khớp của công tắc cửa có ăn vào đúng không. Cửa lệch bản lề là nguyên nhân hay gặp.
4. Đo thông mạch từng tiếp điểm khi đã ngắt nguồn theo đúng quy trình an toàn điện.

!!! warning "Sai lầm hay gặp"
    - Nối tắt công tắc cửa hay nút dừng khẩn để "chạy tạm". Tuyệt đối không làm.
    - Reset liên tục mà không tìm vì sao mạch hở.

## 4. Các nhóm alarm theo cụm máy

| Nhóm | Thường báo khi | Hướng xử lý |
|---|---|---|
| An toàn | Dừng khẩn, cửa mở, rơ le an toàn | Mục 3.4 |
| Băng tải | Hết thời gian chờ strip, strip kẹt, stopper, kẹp, độ rộng ray | Bảng 2.3; xác định lane nào |
| Gantry | Không về gốc, vượt giới hạn, lỗi driver | Đọc lỗi trên driver; kiểm tra vật cản, thước encoder, cáp |
| Đầu đo | Không chụp ảnh, máy chiếu hay đèn không sáng | Kiểm tra đèn báo trên bo nguồn, bo điều khiển, máy chiếu; kiểm tra cáp |
| Vision | Fiducial, mã 2D | Bảng 2.2 |
| Phần mềm, dữ liệu | Ổ đĩa, cơ sở dữ liệu, kết nối hệ thống nhà máy | Bảng 2.4 |

## 5. PM và hiệu chuẩn liên quan đến các lỗi trên

Chu kỳ dưới đây là tham khảo; lịch chính thức theo tài liệu hãng và quy định nhà máy.

| Việc | Chu kỳ gợi ý | Liên quan lỗi | Dấu hiệu nên làm sớm hơn |
|---|---|---|---|
| Chạy mẫu chuẩn, ghi số | Mỗi ca hoặc mỗi ngày | Lệch, đo cao sai | Tỉ lệ báo lỗi đổi mà quy trình không đổi |
| Kiểm tra dừng khẩn, công tắc cửa | Hằng tuần | An toàn | Sau khi sửa cửa |
| Lau thước encoder, kiểm tra đầu đọc | Hằng tuần | Lỗi vị trí, độ lặp | Lỗi về gốc |
| Kiểm tra cảm biến băng tải và độ nhạy | Hằng tuần | Băng tải | Strip ảo, strip không vào |
| Kiểm tra kẹp và stopper từng lane | Hằng tuần | Lệch theo lane | Một lane báo khác lane kia |
| Vệ sinh băng tải, hút bụi trong máy (không dùng khí nén) | Hằng tuần | Băng tải, kính bẩn | Đai dính bẩn |
| Lau kính camera và máy chiếu | Hằng tháng | Đo cao, ánh sáng | Ảnh tối, vân mờ |
| Bôi trơn ray dẫn hướng, vít me bằng loại mỡ hãng chỉ định | Hằng tháng | Lỗi vị trí, gỉ | Tiếng rít |
| Hiệu chuẩn độ rộng ray | Hằng tháng hoặc sau va chạm | Băng tải | Độ rộng thực khác màn hình |
| Kiểm tra ánh sáng, máy chiếu, độ cao 3D bằng tấm chuẩn và jig | Hằng tháng | False call, đo cao | Mẫu chuẩn lệch |
| Kiểm tra đầu nối, dây tiếp đất | Hằng quý | Lỗi chập chờn | Lỗi giao tiếp lúc có lúc không |

## 6. Checklist sau khi xử lý

1. Chạy mẫu chuẩn và jig 3D, so với mốc cũ.
2. Chạy lại vài strip ở cả hai lane, kết quả phải lặp lại và giống nhau giữa hai lane.
3. Chạy một lô ngắn, so tỉ lệ báo lỗi và false call với trước sự cố.
4. Đo đối chứng vài unit bằng kính hiển vi.
5. Kiểm tra dữ liệu Pre-AOI và Post-AOI vẫn ghép được theo mã strip, và đã lên hệ thống nhà máy.
6. Nếu đã sửa recipe hay hiệu chuẩn: lưu bản sao, ghi lý do và người duyệt.
7. Ghi service report: triệu chứng, nguyên nhân, việc đã làm, số liệu trước và sau.

!!! note "Đọc thêm"
    - [Pre-AOI](/back-end/pre-aoi/) và [Post-AOI](/back-end/post-aoi/)
    - [Xử lý lỗi máy gắn flip chip](/ghi-chep/xu-ly-loi-flip-chip-mounter/)
    - [Xử lý lỗi máy SPI](/ghi-chep/xu-ly-loi-spi/): cùng kiểu gantry, đầu đo 3D, nhiều bước kiểm tra giống nhau

## Tài liệu tham khảo

- Pcbsync, [AOI Programming and Setup: A Practical Guide to Cutting False Calls](https://pcbsync.com/?p=33486)
- arXiv 2505.03576, [nghiên cứu dùng dữ liệu để tối ưu dung sai AOI, giảm false call](https://export.arxiv.org/pdf/2505.03576)
- Siemens, [Smarter false call reduction for electronics manufacturing](https://resources.sw.siemens.com/en-US/white-paper-smarter-false-call-reduction-electronics-manufacturing)
- IPC, [Improving AXI Process Performance (false failures, escapes)](https://www.electronics.org/system/files/technical_resource/E20%2600013.pdf)
- Wikipedia, [Linear encoder](https://en.wikipedia.org/wiki/Linear_encoder)
