---
title: "X-ray – soi xuyên package: thấy bump và bi hàn mà không phá mẫu"
date: 2026-12-20
tags: [back-end, X-ray, AXI, void, BGA, flip chip, kiểm tra không phá hủy, an toàn bức xạ]
summary: Máy X-ray kiểm tra mối hàn bên trong package - cấu tạo ống phát, bàn mẫu và detector nghiêng, phóng đại hình học và độ nhòe, nhìn nghiêng và CT, recipe nguồn tia và phán định void, đọc các lỗi trên ảnh, liều lên linh kiện nhạy, an toàn bức xạ, hiệu chuẩn, bảo dưỡng và sự cố hay gặp.
draft: false
---
Sau khi úp chip, đúc khuôn và gắn bi, mọi mối hàn quan trọng đều bị che: bump nằm dưới die, die nằm dưới lớp nhựa, bi hàn nằm dưới thân package. Kính hiển vi chỉ thấy bề mặt, AOI chỉ thấy vị trí và độ cao die. **X-ray** là cách nhìn xuyên qua để thấy bump và bi hàn có đủ, có dính nhau, có rỗ khí (void) hay không, mà không phải cắt mẫu.

![Vị trí máy X-ray trong line](h0-vi-tri-line.svg)

Trong line back-end, X-ray thường không soi 100%. Máy chạy theo kế hoạch lấy mẫu, khi đổi lô vật liệu, khi khởi động sản phẩm mới, hoặc khi công đoạn khác (CSAM, test điện) báo nghi vấn. Có hai nhóm máy:

- **Máy offline:** một tủ kín, người vận hành nạp mẫu bằng tay, nghiêng và xoay detector để soi kỹ.
- **Máy inline (AXI):** nối vào line, tự nạp strip hoặc khay, chạy chương trình và tự phán định.

Bài này viết theo nguyên lý chung của cả hai, dựa trên tài liệu công khai (IPC, bài báo kỹ thuật của các hãng thiết bị, quy định an toàn bức xạ).

## 1. Máy làm gì trong một chu kỳ?

![Chu kỳ soi X-ray](h1-chu-ky.svg)

1. **Nạp mẫu:** strip, unit hoặc khay đặt lên bàn mẫu.
2. **Đóng cửa:** interlock cửa phải đóng thì máy mới cho phát tia.
3. **Bật tia:** ống tăng điện áp và công suất tới mức của chương trình, chờ ổn định.
4. **Chụp 2D:** di chuyển tới vùng cần xem, chụp ảnh nhìn thẳng.
5. **Nghiêng hoặc CT:** với lỗi khó (khe tách, nứt, void sát mặt pad), detector nghiêng và xoay quanh mối hàn, hoặc chụp nhiều góc để dựng ảnh 3D.
6. **Đo và phán định:** phần mềm đo diện tích void, đường kính bi, khoảng cách giữa các bi, so với giới hạn.
7. **Tắt tia, lưu ảnh:** lưu ảnh và kết quả theo mã strip hoặc lot, tắt tia rồi mới cho mở cửa.

## 2. Cấu tạo

![Cấu tạo máy X-ray](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Ống phát tia X | Tạo chùm tia từ một tiêu điểm nhỏ | Giờ chạy của ống, thời gian làm nóng sau khi nghỉ, nhiệt độ và quạt làm mát |
| Bộ nguồn cao áp | Cấp điện áp (kV) và dòng (µA) cho ống | Báo lỗi quá áp, phóng điện; không mở khi chưa xả theo quy trình |
| Bàn mẫu X/Y/Z | Đưa mẫu tới vị trí và khoảng cách cần thiết | Vùng an toàn để mẫu không chạm ống; độ rơ |
| Detector (flat panel) | Biến tia X thành ảnh số | Hiệu chuẩn gain/offset, điểm ảnh chết, sọc ảnh |
| Cơ cấu nghiêng, xoay detector | Nhìn xiên quanh mối hàn | Gốc góc, va chạm khi nghiêng sâu |
| Vỏ che chắn, cửa, interlock | Giữ tia ở trong tủ | Khe hở, cửa lệch, công tắc interlock |
| PC và phần mềm | Điều khiển, xử lý ảnh, đo, lưu dữ liệu | Thư viện chương trình, tiêu chí phán định, dung lượng lưu ảnh |

**Các dòng máy khác nhau ở đâu:** cỡ tiêu điểm của ống (quyết định chi tiết nhỏ nhất thấy được), detector có nghiêng được không, có chụp CT hoặc laminography (dựng lớp cắt 3D) không, nạp mẫu bằng tay hay tự động.

## 3. Nguyên lý

### 3.1 Hấp thụ và độ tương phản

Tia X đi qua vật liệu bị hấp thụ nhiều hay ít tùy vật liệu và độ dày. Thiếc hàn hấp thụ mạnh hơn nhiều so với silicon, nhựa đúc hay substrate hữu cơ, nên bump và bi hàn nổi rõ trên ảnh. Void là chỗ thiếu thiếc nên hiện ra như một đốm có độ sáng khác trong bi. Tùy cách hiển thị, vật hấp thụ nhiều có thể là màu tối hoặc màu sáng; phải biết máy đang hiển thị theo kiểu nào trước khi đọc ảnh.

### 3.2 Phóng đại hình học và độ nhòe

![Phóng đại hình học](h3-phong-dai.svg)

Ống phát tia gần như là một điểm, ảnh trên detector là bóng của mẫu. Mẫu càng gần ống thì bóng càng to: độ phóng đại bằng khoảng cách từ ống tới detector chia cho khoảng cách từ ống tới mẫu.

Nhưng tiêu điểm không phải điểm thật, nó có kích thước. Độ nhòe hình học tỉ lệ với cỡ tiêu điểm nhân khoảng cách mẫu–detector, chia khoảng cách ống–mẫu. Hệ quả thực tế:

- Muốn soi bump nhỏ ở độ phóng đại cao thì cần **tiêu điểm nhỏ** (ống microfocus).
- Tăng công suất ống thường làm tiêu điểm to ra: ảnh sáng hơn nhưng nhòe hơn.
- Mẫu dày hoặc cong có thể không đưa sát ống được, giới hạn độ phóng đại.

### 3.3 Nhìn thẳng, nhìn nghiêng và CT

![Nhìn thẳng và nhìn nghiêng](h4-nhin-nghieng.svg)

Ảnh nhìn thẳng là tổng bóng của mọi lớp chồng lên nhau. Một khe tách hẹp giữa bi và pad (head-in-pillow) hay một vết nứt nằm ngang bị bóng của chính bi che mất. Một bài trên I-Connect007 nêu khi nhìn lệch trục, máy 2D hiện đại phát hiện được khe tách dưới 1 mil (khoảng 25 µm), sau đó xác nhận bằng SEM.

- **Nhìn nghiêng:** các bài kỹ thuật của hãng thiết bị khuyên nghiêng khoảng 55–70° và xoay detector 0–360° quanh mối hàn để thấy khe tách, nứt và void sát mặt pad.
- **CT và laminography:** chụp nhiều góc rồi dựng thành khối 3D, cắt lớp ảo ở đúng mặt tiếp xúc. Chậm hơn và mẫu nhận liều nhiều hơn, thường dùng cho phân tích lỗi.

## 4. Recipe

### 4.1 Nguồn tia

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Điện áp ống (kV) | Đủ để tia xuyên qua die, nhựa và substrate; tăng dần từ mức thấp | kV cao xuyên tốt nhưng tương phản giữa các vật liệu nhẹ giảm |
| Dòng hoặc công suất | Mức thấp nhất cho ảnh đủ sáng | Công suất cao làm tiêu điểm to, ảnh nhòe; tăng liều lên mẫu |
| Cỡ tiêu điểm | Nhỏ nhất máy cho phép ở công suất đang dùng | Bump nhỏ cần tiêu điểm nhỏ |
| Bộ lọc | Dùng lọc khi cần giảm tia năng lượng thấp | Giảm liều cho linh kiện nhạy (mục 6) |
| Thời gian chụp, số khung lấy trung bình | Đủ để ảnh hết nhiễu | Lấy trung bình nhiều khung thì ảnh sạch nhưng chậm và tăng liều |

### 4.2 Hình học

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ phóng đại | Vừa để thấy rõ chi tiết nhỏ nhất cần đo | Phóng đại cao quá thì nhòe và ít mối hàn trong một ảnh |
| Góc nghiêng | Nhìn thẳng cho đếm, đo void; 55–70° khi tìm khe tách, nứt | Kiểm tra vùng an toàn trước khi nghiêng sâu |
| Góc xoay | Xoay quanh mối hàn nghi vấn | Một số lỗi chỉ thấy ở vài góc |
| Vùng soi | Theo bản đồ unit hoặc danh sách vị trí | Ưu tiên góc package và vùng chịu ứng suất |

### 4.3 Xử lý ảnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ sáng, tương phản | Chỉnh để bi không bị "cháy" trắng hay đen | Cùng một void có thể trông to nhỏ khác nhau khi đổi tương phản |
| Lọc nhiễu, làm sắc | Nhẹ | Lọc mạnh có thể xóa void nhỏ hoặc tạo viền giả |
| Ngưỡng tách void | Đặt theo mẫu đã xác nhận | Ảnh hưởng trực tiếp tới % void đo được |

### 4.4 Đo và phán định

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| % void mỗi bi | Mốc hay được trích dẫn là khoảng 25% diện tích bi trên ảnh 2D; một số bản IPC-A-610 cũ hơn (vd. Rev G) được dẫn là khoảng 30% | Đối chiếu đúng phiên bản chuẩn đang áp dụng; tiêu chí cuối cùng theo khách hàng và loại sản phẩm. IPC-7095 hướng dẫn kỹ hơn về loại void, vị trí void và cách đo |
| Đường kính, độ tròn bi | Theo kích thước danh định ± dung sai của sản phẩm | Bi méo có thể là dấu hiệu nhiệt hoặc lệch |
| Khoảng cách giữa hai bi | Phát hiện cầu nối | Hai lớp chồng nhau có thể tạo cầu giả trên ảnh thẳng |
| Thiếu bump, thiếu bi | Đếm theo bản đồ | Cần bản đồ đúng phiên bản |
| Lệch die, lệch bi | So với vị trí danh định | Lấy fiducial hoặc cạnh package làm mốc |

!!! note "Quản lý recipe (gợi ý)"
    - Mỗi sản phẩm một chương trình, ghi rõ kV, công suất, bộ lọc, góc, ngưỡng và tiêu chí đi kèm.
    - Có bộ **mẫu chuẩn**: unit tốt và unit có lỗi đã xác nhận (bằng cắt mẫu hoặc phương pháp khác). Chạy lại khi sửa chương trình.
    - Khóa quyền sửa tiêu chí phán định; ghi lý do mỗi lần đổi.
    - Lưu ảnh lỗi theo mã strip, lot để truy vết.

## 5. Đọc lỗi trên ảnh

![Các lỗi hay gặp trên ảnh X-ray](h5-loi-tren-anh.svg)

| Lỗi | Trên ảnh trông thế nào | Thường bắt nguồn từ |
|---|---|---|
| Void | Đốm khác màu bên trong bi hoặc bump | Flux bay hơi không thoát, profile reflow, kem hoặc bi bị ẩm |
| Cầu nối | Hai bi dính nhau | Dư kem, lệch in, lệch khi úp chip, đè quá mạnh |
| Thiếu bump, thiếu bi | Chỗ trống trong mảng | Thiếu kem, máy gắn bi sót, bi rơi |
| Bi méo, lệch | Bi không tròn, lệch khỏi pad | Lệch die, cong vênh, nhiệt không đều |
| Head-in-pillow | Khe tách giữa bi và kem, thấy rõ khi nhìn nghiêng | Cong vênh khi reflow, oxy hóa, flux yếu |
| Nứt | Vạch mảnh trong mối hàn | Ứng suất cơ, nhiệt; khó thấy, cần nhìn nghiêng và đúng kV |

Khi X-ray báo lỗi, luôn lần ngược về công đoạn tạo ra lỗi: [máy in kem](/back-end/printer/), [máy gắn flip chip](/back-end/flip-chip-mounter/), [lò reflow](/back-end/reflow-oven/), [máy gắn bi](/back-end/ball-mounter/). Với lỗi tách lớp trong nhựa hay underfill, [CSAM](/back-end/csam/) thường thấy rõ hơn X-ray.

!!! warning "Một con số void, nhiều cách đo"
    Cùng một bi, % void có thể khác nhau giữa hai máy, hai người hay hai cài đặt tương phản. Một bài kỹ thuật trên I-Connect007 cũng ghi nhận độ lặp của phép đo % void trên máy AXI còn là điểm cần cải thiện. Trước khi so số giữa hai máy, chạy cùng một bộ mẫu chuẩn trên cả hai.

## 6. Liều lên linh kiện nhạy

Mẫu nằm trong chùm tia nên nhận một liều bức xạ. Phần lớn linh kiện không bị ảnh hưởng ở mức liều soi thông thường, nhưng một số loại nhạy hơn, đặc biệt **bộ nhớ flash đã lập trình sẵn**. Một nghiên cứu công khai (IMAPS) về NOR và NAND flash không thấy hỏng dữ liệu sau khi soi 2D và CT thông thường. Trong thử nghiệm phơi tia kéo dài, NAND bắt đầu lỗi ở liều thấp hơn NOR, và lỗi tăng rất nhanh theo thời gian phơi; điện áp ống ảnh hưởng mạnh hơn dòng ống. Nghiên cứu đó khuyên dùng điện áp ống thấp, dòng thấp, tiêu điểm nhỏ, thời gian chụp ngắn, bộ lọc năng lượng thấp (lá Cu, Al) và đặt mặt die quay ra xa nguồn tia nếu được.

Thực tế cho FSE:

- Hỏi khách sản phẩm có chứa bộ nhớ đã lập trình (nhất là NAND), hay có giới hạn liều không.
- Soi đúng vùng cần soi, không để tia chiếu lâu một chỗ khi đang chỉnh máy.
- CT cho liều cao hơn chụp 2D; chỉ dùng khi cần.

## 7. An toàn bức xạ

![Các lớp an toàn của máy X-ray](h6-lop-an-toan.svg)

Máy X-ray dạng tủ được thiết kế để người đứng ngoài gần như không nhận thêm liều, với điều kiện mọi lớp bảo vệ còn nguyên.

- **Giới hạn rò rỉ:** ví dụ theo quy định của Mỹ cho máy X-ray dạng tủ, bức xạ phát ra tại mọi điểm cách vỏ máy 5 cm không vượt quá 0,5 mR trong một giờ (đo khi cửa và nắp đã đóng). Mỗi cửa phải có tối thiểu hai interlock, trong đó một cái ngắt hẳn nguồn cấp cho bộ cao áp khi mở cửa; mỗi nắp thăm phải có ít nhất một interlock; hỏng một linh kiện không được làm hỏng quá một interlock.
- **Tại Việt Nam:** sử dụng thiết bị phát tia X để soi bo mạch thuộc diện phải có giấy phép tiến hành công việc bức xạ; theo danh mục thủ tục của Bộ Khoa học và Công nghệ (Quyết định 2179/QĐ-BKHCN năm 2025), thủ tục cho loại thiết bị này do UBND cấp tỉnh giải quyết. Nhà máy là bên giữ giấy phép và hồ sơ; FSE cần biết máy đang thuộc giấy phép nào và người phụ trách an toàn bức xạ của khách là ai.
- **Khi lắp đặt, di chuyển hay sửa vỏ máy:** đo rò rỉ bức xạ quanh vỏ trước khi bàn giao, theo quy trình của hãng và của nhà máy.

!!! warning "Không bao giờ"
    - Nối tắt interlock cửa, kể cả "chỉ một lúc để xem".
    - Tháo tấm che chắn khi ống còn có thể phát tia.
    - Đưa tay vào tủ khi đèn báo phát tia còn sáng.
    - Tự sửa bộ nguồn cao áp khi chưa được hãng đào tạo và chưa xả điện theo quy trình.

## 8. Hiệu chuẩn và bảo dưỡng

| Việc | Chu kỳ gợi ý (tham khảo) | Mục đích |
|---|---|---|
| Làm nóng ống sau thời gian nghỉ | Theo phần mềm và tài liệu hãng | Ống nghỉ lâu cần tăng điện áp từ từ để tránh phóng điện |
| Hiệu chuẩn detector (gain/offset, ảnh nền) | Hằng ngày đến hằng tuần, sau khi đổi kV lớn | Ảnh đều sáng, hết sọc và đốm |
| Kiểm tra độ phân giải bằng mẫu chuẩn | Hằng tuần đến hằng tháng | Biết tiêu điểm còn nhỏ, ảnh còn sắc |
| Chạy bộ mẫu chuẩn tốt / lỗi | Mỗi ca hoặc khi sửa chương trình | Xác nhận máy vẫn bắt được lỗi |
| Kiểm tra interlock cửa, đèn báo | Hằng ngày đến hằng tuần | An toàn |
| Đo rò rỉ bức xạ | Định kỳ theo quy định, và sau mọi lần sửa vỏ, cửa | An toàn |
| Vệ sinh bộ lọc gió, quạt làm mát ống | Hằng tháng | Tránh quá nhiệt |
| Theo dõi giờ chạy ống, sợi đốt | Liên tục | Lên kế hoạch thay trước khi hỏng |

## 9. Sự cố hay gặp

| Triệu chứng | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|
| Không bật được tia | Interlock cửa chưa đóng hoặc công tắc lệch; khóa chìa; ống chưa làm nóng | Kiểm tra cửa và công tắc; chạy làm nóng |
| Tia tắt giữa chừng, báo lỗi ống | Quá nhiệt; phóng điện; chân không trong ống kém (với ống hở) | Kiểm tra làm mát; làm nóng lại; báo hãng nếu lặp lại |
| Ảnh có sọc, đốm cố định | Detector chưa hiệu chuẩn; điểm ảnh chết | Hiệu chuẩn gain/offset; báo hãng nếu nhiều điểm chết |
| Ảnh nhòe ở phóng đại cao | Công suất quá cao làm to tiêu điểm; ống xuống cấp | Giảm công suất; kiểm tra bằng mẫu độ phân giải |
| Ảnh tối, nhiễu | kV hoặc công suất thấp; bộ lọc quá dày | Tăng dần kV, công suất; đổi lọc |
| % void nhảy giữa các lần đo | Tương phản, ngưỡng, vị trí mẫu không cố định | Cố định cài đặt; dùng mẫu chuẩn |
| Cầu nối giả, bóng chồng | Hai mặt có linh kiện hoặc hai lớp mảng chồng nhau | Nhìn nghiêng; dùng laminography hoặc CT nếu có |

## Tài liệu tham khảo

- Semiconductor Digest, [X-Ray Inspection Identifies Flip Chip Detects](https://sst.semiconductor-digest.com/?p=35342)
- I-Connect007, [Modern 2D X-ray Tackles BGA Defects](https://iconnect007.com/article/44225/modern-2d-xndashray-tackles-bga-defects/44228/smt)
- IPC APEX, [Head in Pillow X-ray Inspection at Flextronics](https://www.electronics.org/system/files/technical_resource/E2%26S19_01.pdf)
- ZEISS, [A Brief Comparison of Computed Laminography versus 3D X-ray Microscopy](https://asset-downloads.zeiss.com/catalogs/download/mic/fb23f48b-1a6e-4023-8df8-c0e685e38936/EN_Tech-Note_XRM-vs-2.5D-Laminography-Techniques.pdf)
- Waygate Technologies, [What is determining geometric unsharpness in radiographs?](https://www.bakerhughes.com/waygate-technologies/blog/what-determining-geometric-unsharpness-radiographs)
- PCBCart, [BGA Void Rate Acceptance Reference: IPC-7095D & IPC-A-610](https://www.pcbcart.com/article/content/bga-void-rate-acceptance)
- I-Connect007, [Inspection of BGAs After Rework](https://iconnect007.com/article/116202/inspection-of-bgas-after-rework/116205/smt)
- IMAPS, [Effects of x-ray exposure on NOR and NAND flash memories during high-resolution 2D and 3D x-ray inspection](https://imapsource.org/article/56080-effects-of-x-ray-exposure-on-nor-and-nand-flash-memories-during-high-resolution-2d-and-3d-x-ray-inspection.pdf)
- IPC, [X-ray Inspection of Radiation Sensitive Devices](https://www.electronics.org/system/files/technical_resource/E41%26S24_01%20-%20Dave%20Rohona.pdf)
- eCFR / Cornell LII, [21 CFR § 1020.40 – Cabinet x-ray systems](https://www.law.cornell.edu/cfr/text/21/1020.40)
- U.S. FDA, [Cabinet X-Ray Systems](https://www.fda.gov/radiation-emitting-products/security-systems/cabinet-x-ray-systems-closed-x-ray-systems)
- Bộ Khoa học và Công nghệ, [Quyết định 2179/QĐ-BKHCN – danh mục thủ tục an toàn bức xạ (thiết bị phát tia X soi bo mạch)](https://cdn.haiphong.gov.vn/gov-hpg/6326/tintuc/2025/8/quyet_dinh-2179-qd-bkhcn_58f9a638914479540330964.pdf)
