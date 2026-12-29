---
title: "Troubleshooting cơ bản: máy nào cũng giống nhau, nếu nhìn theo đúng lớp"
date: 2026-12-18
tags: [troubleshooting, FSE, PLC, I/O, cảm biến, truyền thông, SMEMA, RS-485, Ethernet, SECS/GEM]
summary: Mọi máy trên line đều có cùng bộ khung - cơ khí, cảm biến và cơ cấu, I/O, PLC, PC, module đặc thù và giao tiếp. Bài đưa ra lưu đồ troubleshooting chung theo từng lớp, kiến thức nền về I/O, PLC, và các chuẩn truyền thông hay gặp, để thành viên mới có hướng đi đúng với bất kỳ máy nào.
draft: false
---
Bài này bắt nguồn từ một buổi trao đổi với sếp về **troubleshooting cơ bản**. Ý chính rất đơn giản: máy in kem, máy gắn chip, lò, AOI, loader hay máy kiểm tra khay trông rất khác nhau, nhưng bên trong đều được xây theo cùng một bộ khung. Một hệ cơ khí và khí nén, được điều khiển bởi **PLC**. PLC thường nói chuyện với một **PC**. Chức năng đặc thù (camera, chuyển động chính xác, nhiệt, laser) nằm trong **module riêng**. Và máy nói chuyện với máy bên cạnh và với nhà máy qua một vài **kiểu kết nối** quen thuộc.

Nắm được bộ khung đó, khi gặp một máy lạ, người mới vẫn có một lưu đồ để đi theo, thay vì đoán. Bài này viết cho thành viên mới. Phần phương pháp chung (an toàn, Is/Is-Not, đổi từng biến một, xác nhận bằng dữ liệu) xem thêm bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

## 1. Bộ khung chung của mọi máy

![Các lớp của một máy](t0-cac-lop.svg)

| Lớp | Gồm những gì | Lỗi hay gặp |
|---|---|---|
| Cơ khí + nguồn | Khung, ray, đai, vít me, ổ bi; điện AC, 24 VDC; khí nén, chân không, nước | Kẹt, lỏng, mòn, lệch; mất nguồn, tụt áp |
| Cảm biến + cơ cấu chấp hành | Cảm biến quang, tiệm cận, áp suất; van điện từ, xy lanh, motor | Bẩn, lệch, hỏng; van kẹt; xy lanh xì |
| I/O + driver | Card input, output, relay; driver motor bước, servo | Đèn I/O không đúng; driver báo lỗi |
| PLC | Chương trình trình tự, timer, bộ đếm, alarm | Thông số bị sửa; chương trình chờ một điều kiện không bao giờ tới |
| Module đặc thù | Bộ điều khiển chuyển động, camera, bộ điều nhiệt, nguồn laser, đầu đọc mã | Module có đèn lỗi và alarm riêng |
| PC + phần mềm | Màn hình vận hành, recipe, log, xử lý ảnh | Mất kết nối, phần mềm treo, ổ đĩa đầy |
| Giao tiếp ra ngoài | SMEMA với máy bên cạnh; SECS/GEM, MES với nhà máy | Cáp, cấu hình, chế độ online/offline |

Có hai nguyên tắc rút ra từ bảng này:

- **Mỗi lớp chỉ biết lớp ngay bên cạnh.** PC không "thấy" xy lanh; nó chỉ biết PLC báo lỗi. PLC không "thấy" xy lanh; nó chỉ biết cảm biến chưa lên. Vì vậy thông báo lỗi trên màn hình là **triệu chứng ở lớp trên**, còn nguyên nhân thường nằm ở lớp dưới.
- **Sửa từ dưới lên.** Nguồn, khí, cơ khí là nhanh nhất để kiểm và là chỗ hay hỏng nhất. Đổi thông số PLC hay cài lại phần mềm khi nguyên nhân thật là ống khí bị gập chỉ làm tình hình rối thêm.

## 2. Một chuyển động là một vòng khép kín

![Vòng điều khiển một chuyển động](t1-vong-dieu-khien.svg)

Lấy một chuyển động đơn giản nhất: PLC đẩy một xy lanh ra. Chuỗi sự kiện là:

1. PLC bật một **output**.
2. Output cấp điện cho **cuộn van điện từ** (trực tiếp hoặc qua relay).
3. Van mở, **khí nén** đẩy xy lanh ra.
4. Xy lanh tới cuối hành trình, **cảm biến** cuối hành trình bật.
5. Tín hiệu đi theo dây về **chân input** của PLC.
6. PLC thấy **input** lên và chuyển sang bước kế tiếp.

Nếu bất kỳ mắt xích nào hỏng, PLC chỉ thấy một điều: input không lên. Sau một khoảng thời gian cài sẵn, nó báo một alarm kiểu "xy lanh X không tới vị trí". **Cách xử lý là lần theo vòng**, kiểm từng điểm, và điểm đầu tiên không đúng là chỗ cần sửa:

| Điểm | Kiểm gì | Dụng cụ |
|---|---|---|
| 1. Output | Đèn output trên card hoặc màn hình I/O có sáng khi PLC ra lệnh | Màn hình I/O |
| 2. Van | Đèn trên đầu van; có 24 V tới cuộn không; ấn nút thử tay trên van (nếu có) xy lanh có chạy không | Đồng hồ VOM |
| 3. Khí và xy lanh | Áp khí; ống gập, tuột; tiết lưu đóng quá chặt; xy lanh xì, kẹt | Đồng hồ áp, nghe tiếng xì |
| 4. Cảm biến | Đèn trên cảm biến có sáng khi xy lanh tới; vị trí, khoảng cách cảm biến | Mắt, tua vít |
| 5. Dây | Có tín hiệu tới chân input không | Đồng hồ VOM |
| 6. Input | Đèn input trên card hoặc màn hình I/O | Màn hình I/O |

!!! note "Hai ví dụ đọc vòng (minh họa)"
    - Đèn cảm biến sáng nhưng input trên PLC không lên → lỗi ở dây, đầu nối, hoặc sai loại cảm biến (mục 4.2).
    - Output đã bật, đèn van sáng nhưng xy lanh không chạy → lỗi ở khí nén hoặc cơ khí, không phải ở PLC.

## 3. Lưu đồ troubleshooting cơ bản

![Lưu đồ](t2-luu-do.svg)

**Bước 0. An toàn.** Dừng máy, làm LOTO theo quy định nhà máy khi cần đưa tay vào máy. Nhớ rằng năng lượng còn tích trong khí nén, lò xo, trục nâng và tụ điện.

**Bước 1. Đọc và hỏi.** Chụp màn hình alarm và đọc lịch sử alarm, không chỉ alarm cuối cùng: alarm đầu tiên trong một chuỗi thường là nguyên nhân, các alarm sau là hậu quả. Hỏi người vận hành: lỗi gì, lúc nào, liên tục hay thỉnh thoảng, gần đây có ai đổi gì.

**Bước 2. Tái hiện.** Dùng chế độ chạy tay hoặc jog để làm lại đúng bước bị lỗi. Lỗi lặp lại được thì dễ tìm. Lỗi không lặp lại được thì cần ghi nhận thêm (log, quay video, theo dõi đèn I/O) trước khi đụng vào máy.

**Bước 3. Nguồn.** Đèn nguồn, CB, cầu chì, điện áp 24 VDC tại nguồn và tại tải. Áp khí nén ở đầu vào máy và tại cụm bị lỗi. Chân không, nước làm mát nếu máy có.

**Bước 4. Cơ khí.** Nhìn, nghe, sờ. Khi đã an toàn, thử đẩy cơ cấu bằng tay: có kẹt, có lỏng, có điểm nặng không. Đai, ray, ốc, vật lạ rơi vào.

**Bước 5. I/O.** Lần theo vòng ở mục 2. Màn hình I/O của máy là công cụ mạnh nhất ở bước này.

**Bước 6. PLC, thông số, recipe.** So thông số hiện tại với bản sao lưu. Hỏi ai đã đổi gì. Kiểm recipe đang chạy có đúng sản phẩm không.

**Bước 7. PC, phần mềm, module.** Đọc log của phần mềm và của module. Mỗi module đặc thù (driver servo, camera, bộ điều nhiệt) có đèn và mã lỗi riêng; tra tài liệu của chính module đó. Khởi động lại chỉ khi đã lưu log và biết mình đang khởi động lại cái gì.

**Bước 8. Giao tiếp.** Theo thứ tự ở mục 5.

!!! warning "Những việc không nên làm"
    - **Ép output (force) khi không chắc an toàn.** Ép một output bỏ qua toàn bộ điều kiện an toàn trong chương trình: xy lanh có thể đẩy vào tay người hoặc va vào cơ cấu khác.
    - **Reset alarm liên tục** cho máy chạy. Alarm lặp lại là máy đang báo một nguyên nhân chưa được xử lý.
    - **Tăng thời gian timeout** để hết báo lỗi. Thời gian chờ dài hơn chỉ giấu triệu chứng: xy lanh chậm vẫn chậm.
    - **Sửa chương trình PLC** khi không có bản sao lưu và không được phép của chủ máy.

## 4. Kiến thức nền cho từng lớp

### 4.1 Nguồn

| Thứ cần kiểm | Gợi ý |
|---|---|
| 24 VDC | Đo tại nguồn và tại thiết bị ở cuối dây. Sụt áp ở đầu xa là dấu hiệu dây dài, đầu nối lỏng hoặc quá tải |
| Cầu chì, CB | Cầu chì đứt lặp lại là có chạm chập, không phải cầu chì yếu |
| Nối đất (PE) | Kiểm trước lần bật nguồn đầu tiên; đất kém gây nhiễu, lỗi giao tiếp [chập chờn](/ghi-chep/loi-chap-chon/) |
| Khí nén | Áp tại đầu vào máy và tại cụm; lọc khí có nước đọng; tiết lưu |
| Chân không | Mức chân không khi có và không có tải; lọc, ống, núm hút |

### 4.2 Cảm biến: NPN và PNP

![NPN và PNP](t3-npn-pnp.svg)

Cảm biến ba dây (nâu +24 V, xanh 0 V, đen tín hiệu) có hai kiểu đầu ra. Cảm biến PNP đóng vai trò nguồn: khi tác động, nó cấp +24 V vào chân input. Cảm biến NPN thì ngược lại, kéo chân input xuống 0 V. Card input của PLC phải là loại **ngược** với cảm biến: PNP đi với input kiểu sinking, NPN đi với input kiểu sourcing. Nhiều card cho cấu hình được, nhưng thường cả nhóm input trên card phải cùng một kiểu.

Hệ quả cho troubleshooting:

- **Đèn cảm biến sáng mà input không lên:** kiểm sai loại cảm biến (vừa thay cảm biến NPN cho chỗ cần PNP), dây COM của nhóm input, đầu nối.
- **Khi thay cảm biến:** thay đúng kiểu đầu ra, đúng kiểu thường đóng/thường mở, đúng khoảng cách phát hiện.
- **Cảm biến hai dây** có dòng rò nhỏ khi tắt; với một số card input, dòng này đủ làm input "lơ lửng". Đây là lý do nhiều máy chỉ dùng cảm biến ba dây.

Cảm biến quang còn hay bị: bẩn mặt kính, lệch góc, ánh sáng ngoài chiếu vào, vật có bề mặt bóng hoặc có lỗ làm đọc sai.

### 4.3 Cơ cấu chấp hành và driver

| Thiết bị | Hay hỏng | Kiểm |
|---|---|---|
| Van điện từ | Cuộn cháy, van kẹt vì bụi, dầu | Đo điện trở cuộn; thử nút tay trên van |
| Xy lanh | Xì gioăng, cảm biến từ trượt vị trí | Nghe xì; chạy tay quan sát |
| Relay | Tiếp điểm mòn, dính | Nghe tiếng đóng; đo tiếp điểm |
| Motor bước | Mất bước khi quá tải hoặc tốc độ cao | Vị trí lệch dần mà không báo lỗi |
| Servo + driver | Báo quá dòng, quá tải, lệch vị trí, lỗi encoder | Đọc mã lỗi trên driver, tra tài liệu driver |

Motor bước thường chạy **vòng hở**: nó không biết mình mất bước. Lỗi vị trí lệch dần mà không có alarm hay là dấu hiệu của motor bước mất bước, đai trượt hoặc cơ khí nặng. Servo thì chạy **vòng kín** có encoder, nên khi lệch nhiều nó sẽ báo lỗi.

### 4.4 PLC: chu kỳ quét và logic timeout

![Logic timeout](t4-timeout.svg)

PLC chạy lặp đi lặp lại một chu kỳ quét: đọc toàn bộ input vào bộ nhớ, chạy chương trình trên bản sao đó, rồi mới cập nhật output. Hiểu điều này giúp đọc đúng màn hình I/O: **một input chớp tắt quá nhanh có thể không được PLC nhìn thấy**, và output chỉ đổi khi chương trình chạy xong một vòng.

Phần lớn alarm của máy tự động được viết theo cùng một mẫu: *ra lệnh → chờ một tín hiệu xác nhận → quá thời gian thì báo lỗi*. Alarm chỉ nói "không thấy tín hiệu trong thời gian cho phép", không nói vì sao. Vì vậy với mọi alarm loại timeout, hãy hỏi: **tín hiệu nào đang được chờ, và mắt xích nào trong vòng của nó đang hỏng** (mục 2).

Nhóm alarm thứ hai là **điều kiện khóa (interlock)**: máy không cho chạy vì một điều kiện an toàn chưa thỏa (cửa mở, chưa về gốc, áp khí thấp, máy bên cạnh chưa sẵn sàng). Với loại này, đọc kỹ nội dung alarm và xử lý đúng điều kiện đó.

### 4.5 PC và PLC

PC thường giữ recipe, log, giao diện và xử lý ảnh; PLC giữ trình tự thời gian thực. Hai bên trao đổi qua Ethernet, USB hoặc cổng nối tiếp. Khi PC báo mất kết nối với PLC:

- PLC có đang chạy không (đèn RUN, đèn lỗi trên CPU)?
- Đèn link của cổng mạng ở cả hai đầu và ở switch.
- Có ai đổi IP của PC (cập nhật Windows, đổi card mạng, cắm thêm dây host nhà máy) không?
- Phần mềm điều khiển có được khởi động đúng thứ tự hãng yêu cầu không (nhiều máy yêu cầu bật handler trước, phần mềm sau)?

### 4.6 Module đặc thù

Mỗi module có bộ não riêng và thường có:

- **Đèn trạng thái** (nguồn, chạy, lỗi, link).
- **Mã lỗi riêng**, hiển thị trên chính module hoặc trong phần mềm của nó.
- **Thông số riêng**, đôi khi lưu trong chính module chứ không phải trong recipe của máy.

Khi lỗi nằm trong module (camera không chụp, driver servo báo lỗi, bộ điều nhiệt không lên nhiệt), hãy tra tài liệu của **module đó**, không phải tài liệu tổng của máy. Ghi lại mã lỗi trước khi reset.

## 5. Truyền thông cơ bản

![Các tầng kiểm tra giao tiếp](t5-tang-truyen-thong.svg)

Dù là SMEMA, RS-485 hay Ethernet, thứ tự kiểm luôn đi **từ vật lý tới dữ liệu**: đèn, rồi cáp và đầu nối, rồi cấu hình, rồi kiểm thông đường, rồi giao thức, cuối cùng mới tới nội dung dữ liệu. Ba bước đầu nhanh và hay gặp nhất.

### 5.1 Tín hiệu số đơn giản: SMEMA và handshake

Giao tiếp giữa các máy trên line thường chỉ là vài tín hiệu số qua một cáp: máy trước báo "có board", máy sau báo "sẵn sàng nhận" (chuẩn IPC-SMEMA-9851). Xử lý như I/O bình thường: xem đèn tín hiệu trên màn hình, đo điện áp từng chân, kiểm cáp và đầu nối. Chi tiết và cách lần theo SMEMA khi cả line đứng xem bài [Xử lý lỗi vận chuyển cả line](/ghi-chep/xu-ly-loi-van-chuyen/) và bài [Loader](/back-end/loader/).

### 5.2 Nối tiếp: RS-232 và RS-485

![RS-232 và RS-485](t6-rs232-rs485.svg)

| | RS-232 | RS-485 |
|---|---|---|
| Kiểu nối | Một thiết bị với một thiết bị | Nhiều thiết bị trên một đôi dây |
| Dây | TX, RX, GND; TX bên này nối RX bên kia | Đôi dây xoắn A, B (thường có chống nhiễu) |
| Khoảng cách | Ngắn | Dài (tới khoảng 1.200 m ở tốc độ thấp) |
| Hay gặp ở | Đầu đọc mã, cân, bộ điều nhiệt, cổng service của module | Bộ điều nhiệt, driver, mạng Modbus RTU |

Cấu hình hai đầu phải **giống hệt nhau**: tốc độ (baud), số bit dữ liệu, parity, bit stop. Với RS-485, mỗi thiết bị có **địa chỉ** riêng, không được trùng.

Riêng RS-485: đường trục cần **điện trở đầu cuối 120 Ω ở hai đầu vật lý của cáp**, không phải ở thiết bị có địa chỉ cao nhất hay thấp nhất. Khi đã có điện trở ở hai đầu và tháo hết thiết bị ra, đo giữa A và B sẽ được khoảng 60 Ω (hai điện trở 120 Ω song song). Đấu dây kiểu hình sao, nhánh rẽ dài, hoặc thiếu điện trở đầu cuối gây lỗi chập chờn rất khó tìm.

| Triệu chứng | Nghi ngờ đầu tiên |
|---|---|
| Không thiết bị nào trả lời | Cấu hình baud/parity; A và B bị đảo; sai cổng COM trên PC |
| Một thiết bị không trả lời | Trùng hoặc sai địa chỉ; dây tới thiết bị đó |
| Chập chờn, lúc được lúc không | Điện trở đầu cuối; chống nhiễu; nối đất; cáp đi gần dây động lực |

### 5.3 Ethernet và TCP/IP

![Ví dụ mạng bên trong một máy](t7-mang-ethernet.svg)

Bên trong nhiều máy có một mạng Ethernet nhỏ: PC, PLC, camera, driver servo cắm vào một switch. Nếu máy còn nối với hệ thống nhà máy, PC thường có **card mạng thứ hai** cho mạng đó.

Những điều cơ bản:

- Các thiết bị muốn nói chuyện trực tiếp phải **cùng mạng con**: ví dụ cùng dạng 192.168.1.x với mặt nạ 255.255.255.0, và **không trùng địa chỉ**.
- Mạng bên trong máy và mạng nhà máy nên **tách riêng**. Cắm nhầm dây nhà máy vào switch trong máy có thể gây trùng IP và làm cả máy mất kết nối.

Trình tự kiểm (trên PC Windows):

1. **Đèn link** ở card mạng, switch và thiết bị. Không có đèn: cáp, cổng, nguồn thiết bị.
2. `ipconfig` để xem IP, mặt nạ của PC; kiểm có đúng như tài liệu máy không.
3. `ping <IP thiết bị>` để kiểm thông đường. Ping được mà phần mềm vẫn báo mất kết nối: lỗi ở tầng giao thức hoặc cổng (port), firewall, hay phần mềm chưa chạy.
4. `arp -a` khi nghi trùng IP: một địa chỉ IP gắn với địa chỉ MAC lạ.
5. Kiểm firewall, chương trình diệt virus mới cài, cập nhật Windows vừa chạy.

!!! warning "Không đổi IP khi chưa ghi lại"
    Trước khi đổi bất cứ cấu hình mạng nào, chụp lại cấu hình cũ. Trên máy của khách, đổi IP hay cài thêm phần mềm có thể vi phạm quy định IT của nhà máy; hỏi trước.

### 5.4 Fieldbus

Nhiều máy nối driver, I/O phân tán và module với PLC qua một **fieldbus** (EtherCAT, CC-Link, PROFINET, DeviceNet…). Không cần thuộc từng chuẩn; chỉ cần nhớ:

- Mỗi node có **đèn trạng thái** riêng (chạy, lỗi, link vào, link ra). Lỗi ở một node thường làm các node phía sau nó mất theo khi mạng nối tiếp.
- **Địa chỉ node**, thứ tự node và cấu hình mạng phải khớp với cấu hình lưu trong PLC. Thay một module mới thường phải đặt lại địa chỉ hoặc nạp lại cấu hình.
- Một số chuẩn cần **điện trở đầu cuối** giống RS-485.

### 5.5 Kết nối với nhà máy: SECS/GEM

Ở ngành bán dẫn, máy thường nói chuyện với hệ thống của nhà máy (host, MES) bằng **SECS/GEM**. GEM (SEMI E30) định nghĩa cách máy hành xử khi được điều khiển từ xa, SECS-II (SEMI E5) định nghĩa nội dung bản tin, và HSMS (SEMI E37) chở các bản tin đó qua TCP/IP; bản cũ hơn dùng SECS-I qua RS-232.

Khi máy "không online được":

- Mạng: ping được host không (theo mục 5.3).
- Cấu hình HSMS: IP, cổng, **chế độ active/passive** (một bên chủ động kết nối, bên kia lắng nghe), device ID phải khớp giữa hai bên.
- Trạng thái trên máy: đang ở **offline**, **online local** hay **online remote**. Nhiều thao tác bị khóa khi máy đang ở online remote.
- Log SECS của máy: kết nối được nhưng host không trả lời, hay host từ chối bản tin.

Phần dữ liệu (máy gửi gì, host cần gì) thường do bộ phận IT hoặc tự động hóa của nhà máy quản lý. Vai trò của FSE là chứng minh máy đã nối mạng đúng, cấu hình đúng, và gửi đúng bản tin theo tài liệu của hãng.

## 6. Bốn tình huống minh họa

Các tình huống dưới đây là **ví dụ minh họa** để luyện cách đi theo lưu đồ, không phải ca thật của một máy cụ thể.

**Tình huống 1. "Xy lanh kẹp không tới vị trí" sau khi bảo dưỡng.**
Đi theo vòng: output sáng → đèn van sáng → xy lanh không chạy. Dừng ở lớp khí nén: kiểm áp, thấy van khóa cụm bị đóng sau khi bảo dưỡng. Mở van, chạy thử, xác nhận.

**Tình huống 2. Máy không nhận board từ máy trước.**
Xem đèn SMEMA trên cả hai máy: máy trước báo "có board", máy này không thấy. Đo tại đầu cáp phía máy này: không có tín hiệu. Lắc nhẹ đầu nối, tín hiệu chập chờn → đầu cáp lỏng. Siết lại, cố định cáp.

**Tình huống 3. PC báo mất kết nối với camera sau khi IT cắm dây mạng nhà máy.**
Đèn link vẫn sáng, ping camera lúc được lúc không. `arp -a` cho thấy địa chỉ của camera đổi MAC liên tục → trùng IP với một thiết bị trong mạng nhà máy vì dây đã bị cắm vào switch trong máy. Chuyển dây sang card mạng thứ hai, xác nhận.

**Tình huống 4. Trục chuyển động lệch dần, không có alarm.**
Trục dùng motor bước vòng hở. Chạy tay ở tốc độ thấp: đúng. Tốc độ cao: lệch. Kiểm cơ khí thấy ray khô, đai chùng. Vệ sinh, bôi trơn, căng đai, chạy lại cả hai tốc độ, đo vị trí.

## 7. Mang theo gì khi đi xử lý

| Dụng cụ | Dùng để |
|---|---|
| Đồng hồ VOM | Điện áp 24 VDC, AC; thông mạch; điện trở cuộn van, điện trở đầu cuối |
| Bộ tua vít, lục giác, cờ lê nhỏ | Chỉnh cảm biến, tháo nắp |
| Đèn pin, gương nhỏ | Nhìn vào chỗ khuất |
| Laptop + cáp LAN + bộ chuyển USB-RS232/RS485 | Ping, kết nối cổng service, đọc log |
| Đồng hồ áp khí cầm tay | Đo áp tại cụm |
| Điện thoại | Chụp alarm, quay video chuyển động lỗi |
| Sổ hoặc file ghi chép | Ghi lại cái gì đã đổi, giá trị cũ, giá trị mới |

## 8. Checklist bỏ túi

1. Đã an toàn chưa: LOTO, đứng ngoài vùng chuyển động?
2. Alarm **đầu tiên** trong chuỗi là gì? Đã chụp lại chưa?
3. Lỗi có tái hiện được bằng chạy tay không?
4. Nguồn điện, khí, chân không có đủ không?
5. Cơ khí có kẹt, lỏng, mòn không?
6. Lần theo vòng I/O: điểm đầu tiên không đúng ở đâu?
7. Thông số, recipe có khác bản sao lưu không?
8. Module có đèn lỗi, mã lỗi riêng không?
9. Giao tiếp: đèn, cáp, cấu hình, ping, giao thức, theo đúng thứ tự?
10. Sửa xong: đã chạy thử, xác nhận bằng dữ liệu, ghi lại vào service report?

## Tài liệu tham khảo

- AutomationDirect, [PLC Scan Fundamentals](https://library.automationdirect.com/plc-scan-fundamentals/)
- Crouzet, [PLC scan cycle explained](https://blog.crouzet.com/industry/plc-scan-cycle-explained-how-plcs-process-data/)
- Control.com, [Understanding NPN vs. PNP for 3-Wire Sensors](https://control.com/technical-articles/understanding-pnp-vs-npn-for-sensors-and-devices/)
- RS Online, [Sensor Connections: PNP versus NPN and Sourcing versus Sinking](https://us.rs-online.com/expert/sensor-connections-pnp-versus-npn)
- Texas Instruments, [RS-485 Basics: When Termination Is Necessary, and How to Do It Properly](https://ti.com/lit/pdf/ssztb23)
- Forest Rock, [RS485 Troubleshooting Guide](https://docs.forestrock.co.uk/rs485-troubleshooting-guide)
- Schneider Electric, [RS-485 termination and wiring FAQ](https://www.se.com/us/en/faqs/FA221785/)
- IPC, [IPC-SMEMA-9851 Mechanical Equipment Interface Standard](https://webstore.ansi.org/standards/ipc/ipcsmema98512007); Wikipedia, [SMEMA](https://en.wikipedia.org/wiki/SMEMA)
- Wikipedia, [High-Speed SECS Message Services](https://en.wikipedia.org/wiki/High-Speed_SECS_Message_Services)
- Inductive Automation, [SECS/GEM Equipment Connections (HSMS active/passive)](https://docs.inductiveautomation.com/docs/8.1/ignition-modules/secs-gem/secs-gem-equipment-connections)
