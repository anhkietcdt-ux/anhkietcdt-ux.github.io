---
title: "Thuật ngữ"
summary: "Giải thích ngắn các thuật ngữ hay gặp trong các bài về line back-end, vật tư, chất lượng và failure analysis, kèm link tới bài viết chi tiết."
---
Giải thích ngắn các thuật ngữ hay gặp trong các bài trên site. Mỗi mục có link tới bài viết đi sâu hơn. Thuật ngữ giữ nguyên tiếng Anh vì đó là cách dùng hằng ngày ở nhà máy.

## C

**Cpk** (process capability index): chỉ số năng lực quá trình, đo khoảng cách từ giá trị trung bình tới giới hạn spec gần hơn, tính theo đơn vị 3σ. Cpk càng lớn thì quá trình càng nằm gọn trong spec; Cpk thấp hơn Cp nhiều nghĩa là quá trình đang lệch tâm. Khách thường đặt ngưỡng Cpk khi buyoff máy. Đọc: [Cp, Cpk khi buyoff máy](/chat-luong/cpk-buyoff-may/).

**CSAM** (C-mode scanning acoustic microscopy): kính hiển vi siêu âm quét, cho ảnh theo mặt phẳng ở một độ sâu chọn trước. Siêu âm phản xạ mạnh ở khe khí nên CSAM rất nhạy với tách lớp, rỗ khí trong underfill và vết nứt bên trong package. Đọc: [CSAM](/back-end/csam/).

## D

**Deflux**: rửa sạch cặn flux sau reflow, nhất là cặn nằm trong khe hẹp dưới die flip chip, trước khi bơm underfill. Cặn còn sót cản keo chảy và có thể gây rỗ hoặc tách lớp. Đọc: [Deflux](/back-end/deflux/).

**Delamination** (tách lớp): hai lớp vật liệu bong khỏi nhau ở mặt tiếp giáp, ví dụ giữa keo đúc và die, hoặc giữa underfill và substrate. Thường không thấy từ bên ngoài, phải soi bằng CSAM. Đọc: [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/).

## E

**EMC** (epoxy mold compound): vật liệu đúc bọc package, gồm nhựa epoxy, chất đóng rắn và phần lớn là chất độn silica. EMC phản ứng chậm ngay cả ở nhiệt độ phòng, nên phải bảo quản lạnh, rã đông đúng cách và dùng trong thời hạn cho phép. Đọc: [EMC](/material/emc/).

## F

**Failure analysis** (FA): quy trình đi từ một mẫu hỏng tới cơ chế và nguyên nhân gốc: xác nhận lỗi bằng điện, soi không phá hủy, khoanh vùng trên die, rồi mới mở mẫu. Đọc: [Failure analysis](/chat-luong/fa-quy-trinh/).

**Floor life**: thời gian tối đa một vật liệu hoặc linh kiện được để ở môi trường xưởng sau khi lấy ra khỏi điều kiện bảo quản (tủ lạnh, túi chống ẩm). Với linh kiện nhạy ẩm, floor life phụ thuộc cấp MSL; với vật liệu như EMC, floor life tính từ lúc rã đông xong. Quá hạn thì phải xử lý theo hướng dẫn của nhà cung cấp, không dùng tiếp. Đọc: [EMC](/material/emc/).

## I

**IMC** (intermetallic compound): lớp hợp chất liên kim hình thành ở mặt tiếp xúc giữa hai kim loại khi hàn hoặc bond, ví dụ giữa hàn thiếc và pad đồng. Cần một lớp mỏng để có liên kết; lớp quá dày thì giòn và dễ nứt khi chịu nhiệt lâu. Đọc: [Cơ chế hỏng của package](/chat-luong/fa-co-che-hong/).

## M

**MSL** (moisture sensitivity level): cấp nhạy ẩm của package, quyết định package được để ngoài túi chống ẩm bao lâu trước khi qua reflow. Hơi ẩm hút vào nở ra khi nung có thể gây tách lớp hoặc nứt "popcorn". Đọc: [Phép thử độ tin cậy](/chat-luong/fa-do-tin-cay/).

## O

**OEE** (overall equipment effectiveness): hiệu suất tổng thể của máy, bằng tích ba hệ số: thời gian máy sẵn sàng chạy, tốc độ so với tốc độ chuẩn, và tỉ lệ hàng đạt. Đọc: [Một giờ dừng máy tốn bao nhiêu?](/kinh-te/gio-dung-may/).

## S

**SMEMA**: chuẩn tín hiệu bắt tay giữa hai máy liền nhau trong line: máy sau báo sẵn sàng nhận, máy trước báo có board/strip để giao. Khi strip kẹt giữa hai máy, cặp tín hiệu này là chỗ nên kiểm tra sớm. Đọc: [Conveyor](/back-end/conveyor/), [Xử lý lỗi vận chuyển](/ghi-chep/xu-ly-loi-van-chuyen/).

## T

**TAL** (time above liquidus): thời gian mối hàn nằm trên nhiệt độ nóng chảy trong profile reflow. Đây là khoảng thời gian hàn thấm ướt pad và tạo IMC; quá ngắn dễ non-wet, quá dài thì IMC dày và linh kiện chịu nhiệt nhiều. Đọc: [Reflow Oven](/back-end/reflow-oven/).

## U

**Underfill**: keo lấp khe giữa die flip chip và substrate, chảy vào khe nhờ mao dẫn rồi được sấy đóng rắn. Keo chia sẻ ứng suất do die và substrate giãn nở nhiệt khác nhau, giúp mối hàn bền hơn. Đọc: [Underfill Dispenser](/back-end/underfill-dispenser/), [Underfill epoxy](/material/underfill-epoxy/).

## V

**Void** (rỗ khí): khoảng trống chứa khí bên trong mối hàn hoặc lớp keo. Rỗ trong mối hàn thường soi bằng X-ray; rỗ trong underfill soi bằng CSAM. Đọc: [X-ray](/back-end/x-ray/).

## W

**Wafer map**: file ghi kết quả từng die theo tọa độ trên wafer (die đạt, die hỏng theo bin). Máy gắn die đọc wafer map để chỉ lấy die đạt. Đọc: [Wafer map](/back-end/wafer-map/).
