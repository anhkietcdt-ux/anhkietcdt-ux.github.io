---
title: "Post-AOI – kiểm tra die sau lò reflow"
date: 2026-12-15
tags: [AOI, post-reflow, flip chip, 3D, die tilt, recipe, X-ray]
summary: Post-AOI kiểm gì sau lò reflow, die thay đổi thế nào qua lò, đo độ cao và độ nghiêng làm dấu hiệu gián tiếp của bump hở, recipe chi tiết, nối dữ liệu trước và sau lò.
draft: false
---
Sau lò reflow, bump đã chảy và đông lại, die đã được hàn cố định. **Post-AOI** chụp lại từng die để kiểm tra kết quả của cả hai máy phía trước: máy gắn đặt có đúng không, và lò hàn có làm die xê dịch, nghiêng hay để lại cặn, bi hàn, vết đổi màu không.

![Vị trí Post-AOI trong line](h0-vi-tri-line.svg)

Có một giới hạn cần nói ngay: mối hàn flip chip nằm **dưới die**. Camera nhìn từ trên không thấy bump hở, bắc cầu hay rỗ khí. Post-AOI chỉ bắt được những gì lộ ra trên bề mặt, cộng với các **dấu hiệu gián tiếp** như die nghiêng hay die không hạ thấp đều. Để thấy mối hàn thật phải dùng X-ray. Hiểu đúng giới hạn này giúp đặt Post-AOI vào đúng vai trò của nó.

Bài này lấy một dòng **AOI 2D/3D dùng cho đóng gói bán dẫn** làm tham chiếu (giấu tên), cùng loại máy với Pre-AOI nhưng recipe khác.

## 1. Post-AOI làm gì trong một chu kỳ?

![Chu kỳ kiểm tra](h1-chu-ky.svg)

1. **Nạp strip:** strip ra khỏi lò, qua buffer để nguội, rồi vào máy. Strip còn nóng có thể vẫn cong và làm sai số đo.
2. **Đọc mã và fiducial:** dùng cùng mã strip và cùng fiducial với Pre-AOI để nối được dữ liệu của từng die.
3. **Chụp và đo:** ảnh 2D dưới nhiều kiểu đèn; máy có 3D đo thêm độ cao bề mặt.
4. **Đo vị trí và hình học:** lệch X/Y/θ của die, độ cao mặt die, chênh cao giữa các góc.
5. **Tìm khuyết tật bề mặt:** mẻ, nứt, cặn flux, bi hàn bắn, dị vật, đổi màu.
6. **Phán định, review, lưu dữ liệu.**

## 2. Cấu tạo máy

![Cấu tạo AOI](h2-cau-tao.svg)

Về phần cứng, Post-AOI giống Pre-AOI (xem bài [Pre-AOI](/back-end/pre-aoi/)): camera, đèn nhiều góc, có thể có đo 3D, gantry, băng tải, PC và trạm review. Khác biệt nằm ở **đối tượng sau lò** và **recipe**:

| Cụm | Vai trò ở Post-AOI | FSE cần để ý |
|---|---|---|
| Đo 3D | Đo độ cao và độ nghiêng die, quan trọng hơn ở Pre-AOI | Hiệu chuẩn chiều cao, mặt chuẩn đo trên substrate |
| Đèn | Làm nổi cặn flux, bi hàn, vết đổi màu | Cặn flux bóng dễ gây phản xạ gắt |
| Băng tải, kẹp | Giữ strip phẳng khi đo | Strip chưa nguội hẳn còn cong |
| Liên kết dữ liệu | Nối kết quả với Pre-AOI, lò, X-ray | Mã strip, vị trí unit phải thống nhất giữa các máy |

## 3. Die thay đổi gì khi qua lò

![Trước và sau lò](h3-truoc-sau.svg)

Qua [lò reflow](/back-end/reflow-oven/), die thay đổi ba thứ mà Post-AOI đo được:

- **Vị trí:** khi hàn lỏng, sức căng bề mặt kéo die về giữa các pad. Die lệch vừa phải trước lò thường về gần tâm hơn sau lò. Một bài kỹ thuật nêu bump có thể lệch tới khoảng 25% kích thước pad so với tâm pad mà vẫn tự căn chỉnh được; dung sai tuyệt đối phụ thuộc đường kính pad và bump.
- **Độ cao:** bump chảy và sụp xuống, die hạ thấp so với trước lò. Die hạ không đều giữa các góc là dấu hiệu có vùng bump không hàn được.
- **Bề mặt:** một phần flux bay hơi, phần còn lại thành cặn quanh die. Có thể có bi hàn bắn ra và vết đổi màu nếu quá nhiệt hoặc oxy hóa.

### 3.1 Độ nghiêng: dấu hiệu gián tiếp của bump hở

![Đo độ nghiêng die](h4-do-nghieng.svg)

Nếu một vùng bump không ướt pad, die ở vùng đó không hạ xuống như các vùng khác, và die nằm nghiêng. Máy 3D đo độ cao mặt die ở nhiều điểm, nên phát hiện được độ nghiêng này mà không cần X-ray từng bump. Một bằng sáng chế đã mô tả đúng cách tiếp cận này: đo không tiếp xúc độ cao mặt linh kiện ở nhiều điểm so với mặt phẳng chuẩn lấy trên substrate, lấy chênh cao lớn nhất làm độ nghiêng, và coi linh kiện vượt ngưỡng là nghi lỗi kết nối mà không phải kiểm từng bump. Lập luận trong bằng sáng chế: bump không ướt pad đứng cao hơn bump đã hàn, nên linh kiện nghiêng; ngưỡng được đặt từ dữ liệu mẫu và kết quả được xác nhận bằng X-ray.

Đây vẫn chỉ là **dấu hiệu**. Die nghiêng có thể do substrate cong, bump cao không đều từ đầu, hay cặn dưới một góc die. Unit bị nghi ngờ phải được xác nhận bằng X-ray hoặc cắt mặt cắt.

### 3.2 Post-AOI thấy gì và không thấy gì

| Loại lỗi | Post-AOI | Cần thêm |
|---|---|---|
| Die lệch, xoay sau lò | Thấy trực tiếp | – |
| Die nghiêng, hạ không đều | Thấy nếu có 3D | X-ray xác nhận nguyên nhân |
| Cặn flux, bi hàn bắn, dị vật | Thấy trực tiếp | – |
| Nứt, mẻ die | Thấy nếu lộ ra bề mặt | Siêu âm ([C-SAM](/back-end/csam/)) cho vết nứt bên trong |
| Bump hở, bắc cầu, rỗ khí | Không thấy | [X-ray](/back-end/x-ray/), nên có góc nghiêng |
| Bump chạm pad nhưng không ướt (mối hàn nguội) | Không thấy | X-ray thường cũng khó bắt chắc chắn; cần test điện, mặt cắt |

Với X-ray flip chip, một bài kỹ thuật khuyên dùng góc nghiêng khoảng **55–70°** và xoay đầu thu quanh mối hàn để thấy rõ lỗi. Bài cũng lưu ý vết nứt trong bump nhỏ hơn khoảng 1 mil (25 µm) rất khó phát hiện bằng X-ray. Một bằng sáng chế khác ghi nhận X-ray bắt dễ thiếu bump và bắc cầu, nhưng mối hàn mà solder chưa thật sự ướt pad thì X-ray thông thường không bắt chắc chắn.

## 4. Recipe: chương trình kiểm tra

Recipe Post-AOI lưu cài đặt cho **một tổ hợp die + substrate + quy trình hàn**. Nên đặt tên và gốc tọa độ khớp với recipe Pre-AOI.

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Strip và fiducial

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tọa độ unit, gốc tọa độ | Giống Pre-AOI | Khác gốc là không nối được dữ liệu |
| Fiducial | Giống Pre-AOI | Fiducial bị cặn flux phủ sau lò có thể khó đọc hơn |
| Mã strip | Bắt buộc đọc được | Mất mã là mất toàn bộ truy xuất trước – sau lò |

### 4.2 Ánh sáng và ảnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Đèn cho vị trí die | Như Pre-AOI | Cặn flux quanh mép die làm mép die kém rõ |
| Đèn cho cặn, bi hàn | Góc thấp và đèn màu | Cặn flux mỏng gần như trong suốt, cần thử trên mẫu thật |
| Đèn cho đổi màu | Ảnh màu cân bằng trắng ổn định | Đèn lệch màu theo thời gian gây báo nhầm "đổi màu" |

### 4.3 Vị trí die

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lệch X/Y sau lò | Chặt hơn Pre-AOI | Sau lò die đã tự căn chỉnh, lệch lớn là bất thường thật |
| Góc xoay θ | Chặt hơn Pre-AOI | Xoay sau lò thường do lệch lớn từ trước hoặc die bị đẩy trong lò |
| Thay đổi so với trước lò | Theo dõi, không nhất thiết là giới hạn loại | Die đi ra xa tâm qua lò là dấu hiệu cần điều tra |

### 4.4 Độ cao và nghiêng (máy 3D)

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Mặt chuẩn đo | Vùng substrate sạch sát die | Đặt mặt chuẩn lên cặn flux hoặc chữ in sẽ sai |
| Độ cao mặt die | Danh định ± dung sai, từ chiều cao bump và độ sụp khi hàn | Xác lập bằng dữ liệu của các lô tốt |
| Chênh cao giữa các góc | Giới hạn tối đa | Tương quan với X-ray trước khi dùng làm giới hạn loại |
| Độ hạ so với trước lò | Trong một khoảng | Hạ quá ít ở một vùng gợi ý bump hở |

### 4.5 Bề mặt, cặn và dị vật

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Cặn flux | Theo yêu cầu khâu deflux và underfill | Cặn đặc quanh mép die có thể cản underfill chảy vào |
| Bi hàn bắn | Kích thước và vị trí tối đa | Bi hàn gần die có thể gây chập sau này |
| Nứt, mẻ die | Không chấp nhận nứt; mẻ theo tiêu chuẩn ngoại quan | So với Pre-AOI để biết lỗi sinh ra trước hay trong lò |
| Đổi màu | So với mẫu tốt | Đổi màu cả strip thường là dấu hiệu lò hoặc O₂ bất thường |

### 4.6 Phán định và review

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Hành động khi NG | Đánh dấu unit, chờ review | Unit sau lò hầu như không sửa được; quyết định loại hay giữ phải rõ |
| Unit nghi ngờ | Gửi X-ray | Đặc biệt với lỗi nghiêng, hạ không đều |
| Báo động hàng loạt | Nhiều unit NG cùng kiểu trên một strip hoặc một lô | Dừng line kiểm tra lò, máy gắn, thay vì review từng unit |

### 4.7 Dữ liệu và liên kết

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lưu số đo từng die | Bật | Dùng để so với Pre-AOI và X-ray |
| Nối với Pre-AOI | Theo mã strip và vị trí unit | Cho biết lỗi sinh ra trước lò hay trong lò |
| Nối với dữ liệu lò | Recipe, profile, O₂ lúc strip qua lò | Khi lỗi tăng, biết ngay lò có bất thường không |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe khớp với Pre-AOI và recipe lò: *sản phẩm – loại die – loại substrate*.
    - Giới hạn độ cao và nghiêng chỉ dùng để loại sau khi đã có tương quan với X-ray.
    - Đổi flux, đổi profile lò là phải xem lại ánh sáng và giới hạn cặn.
    - Sao lưu trước khi sửa; ghi người sửa, giá trị cũ → mới, lý do.

## 5. Nối dữ liệu trước và sau lò

![Nối dữ liệu trước và sau lò](h7-vector.svg)

Giá trị lớn nhất của Post-AOI xuất hiện khi dữ liệu của nó được **nối với Pre-AOI** theo từng die. Vẽ mỗi die thành một mũi tên, gốc là độ lệch trước lò, đầu là độ lệch sau lò:

- **Mũi tên hướng về tâm:** die tự căn chỉnh bình thường. Đây là trạng thái mong đợi.
- **Mũi tên đi ra xa tâm:** die bị đẩy trong lò (đối lưu quá mạnh, rung băng tải, strip cong), hoặc một phần bump không hàn được nên không kéo die về.
- **Lệch sau lò lớn ở những die vốn đã lệch lớn trước lò:** vượt khả năng tự căn chỉnh. Vấn đề nằm ở máy gắn, không phải lò.
- **Lệch hoặc nghiêng tập trung ở một vùng của strip:** cong vênh substrate hoặc nhiệt không đều trong lò.

Nối thêm dữ liệu X-ray cho các unit nghi ngờ sẽ cho biết dấu hiệu nghiêng nào thực sự đi kèm bump hở. Đó là cơ sở để đặt giới hạn nghiêng có ý nghĩa thay vì đoán.

## 6. Lỗi bắt được và nguyên nhân

![Các lỗi Post-AOI bắt được](h6-loi.svg)

| Lỗi | Dấu hiệu trên AOI | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Lệch sau lò | Lệch X/Y/θ vượt ngưỡng | Lệch lớn từ trước lò, die bị đẩy trong lò | So với Pre-AOI để biết lỗi từ đâu |
| Nghiêng, hạ không đều | Chênh cao giữa các góc | Bump hở, substrate cong, bump cao không đều | Gửi X-ray, kiểm tra cong vênh và profile |
| Cặn flux | Vùng cặn quanh die | Lượng flux lớn, profile không đủ | Kiểm tra lớp flux ở máy gắn, profile lò |
| Bi hàn bắn | Hạt tròn nhỏ quanh die | Flux sôi bắn do tăng nhiệt nhanh, ẩm | Giảm tốc độ tăng nhiệt, kiểm tra bảo quản vật liệu |
| Nứt die | Vết nứt trên mặt die | Ứng suất nhiệt, nứt từ khâu tách die lan ra | So với Pre-AOI; kiểm tra tốc độ hạ nhiệt |
| Đổi màu | Màu substrate hoặc pad khác mẫu tốt | Quá nhiệt, O₂ cao | Kiểm tra profile, O₂ của lô đó |

!!! warning "Post-AOI đạt không có nghĩa là mối hàn đạt"
    Post-AOI không nhìn thấy mối hàn. Một unit qua Post-AOI vẫn có thể có bump hở hoặc bắc cầu. Kế hoạch kiểm tra phải có X-ray (theo mẫu hoặc toàn bộ tùy sản phẩm) và test điện ở cuối line; Post-AOI chỉ là một lớp lọc trong đó.

!!! note "Xử lý sự cố"
    Khi chính máy có vấn đề (số đo trôi, false call tăng, băng tải, alarm), xem sổ tay [Xử lý lỗi máy AOI](/ghi-chep/xu-ly-loi-aoi/).

## Tài liệu tham khảo

- Semiconductor Digest, [X-Ray Inspection Identifies Flip Chip Defects](https://sst.semiconductor-digest.com/?p=35342) (góc nghiêng X-ray, giới hạn phát hiện nứt)
- Semiconductor Digest, [The Back-end Process: Step 2 – Die Placement](https://sst.semiconductor-digest.com/?p=35636) (tự căn chỉnh khi reflow)
- USPTO, [Non-destructive tilt data measurement to detect defective bumps (US 8860456)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8860456) (đo chênh cao, ngưỡng nghiêng, xác nhận bằng X-ray)
- Averroes, [Flip Chip Bonding: How Flip Chips Are Bonded, How Bumps Fail and How They Are Inspected](https://averroes.ai/blog/flip-chip-bonding) (lỗi bump và phương pháp phát hiện)
- USPTO, [Method for connecting electronic components to a substrate, and a method for checking such a connection (US 6678948)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6678948) (X-ray phát hiện thiếu bump, bắc cầu; giới hạn với mối hàn không ướt)
- L. Sherwood, P. Lipson, [To be or not to be (before reflow): That is the question (in AOI)](https://www.electronics.org/system/files/technical_resource/E9%26S03_02.pdf), IPC APEX (vai trò AOI trước và sau lò)
- I-Connect007, [A "Closer" Look at Area-array Components](https://iconnect007.com/index.php/article/51256/articlefiles/68092-th_70476.gif) (cặn flux, lỗi bề mặt mà AOI và X-ray có thể bỏ sót)
