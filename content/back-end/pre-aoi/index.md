---
title: "Pre-AOI – kiểm tra die trước lò reflow"
date: 2026-12-15
tags: [AOI, pre-reflow, flip chip, kiểm tra quang học, recipe, false call, SPC]
summary: Pre-AOI kiểm gì sau máy gắn flip chip, cấu tạo, nguyên lý chiếu sáng và đo lệch die, recipe chi tiết, cách đọc dữ liệu lệch và xử lý báo nhầm.
draft: false
---
Sau máy gắn flip chip, die chỉ đang được flux giữ tạm trên substrate. **Pre-AOI** (Automated Optical Inspection trước lò) chụp từ trên xuống để kiểm tra từng die: có mặt không, nằm đúng chỗ không, xoay bao nhiêu, có mẻ, nứt hay dị vật không. Đây là lần cuối có thể xử lý die một cách nhẹ nhàng. Qua lò reflow rồi thì die đã hàn cố định, sửa rất khó, thường phải bỏ cả unit.

![Vị trí Pre-AOI trong line](h0-vi-tri-line.svg)

Pre-AOI còn có vai trò thứ hai quan trọng không kém: nó là **thước đo của máy gắn**. Vì đo từng die ngay sau khi đặt, dữ liệu lệch X/Y/θ cho thấy máy gắn đang ổn định hay đang trôi, trước khi trôi thành lỗi.

Bài này lấy một dòng **AOI 2D/3D dùng cho đóng gói bán dẫn** làm tham chiếu (giấu tên). Nguyên lý chung giống với AOI trên line SMT, khác ở đối tượng kiểm là die trần thay vì linh kiện đóng gói.

## 1. Pre-AOI làm gì trong một chu kỳ?

![Chu kỳ kiểm tra](h1-chu-ky.svg)

1. **Nạp strip:** băng tải nhận strip từ máy gắn, kẹp cố định. Không được rung mạnh vì die chưa được hàn.
2. **Đọc mã và fiducial:** đọc mã strip để truy xuất, tìm fiducial để biết vị trí danh định của từng die.
3. **Chụp:** camera chạy qua từng vùng, mỗi vùng chụp một hay nhiều ảnh dưới các kiểu đèn khác nhau.
4. **Đo và tìm khuyết tật:** phần mềm tìm mép die, tính lệch X/Y và góc xoay, đồng thời tìm vết mẻ, nứt, dị vật, flux tràn.
5. **Phán định:** so với giới hạn trong recipe, đánh dấu từng unit OK hoặc NG.
6. **Review và lưu dữ liệu:** người vận hành xác nhận unit NG; dữ liệu lệch được lưu để vẽ xu hướng.

## 2. Cấu tạo máy

![Cấu tạo AOI](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Camera, ống kính | Độ phân giải quyết định độ nhỏ của lỗi bắt được | Ống kính bẩn, lấy nét sai, méo ảnh ở mép FOV |
| Đèn nhiều góc, nhiều màu | Làm nổi mép die, vết mẻ, dị vật, flux | Đèn yếu dần, lệch màu giữa các vòng đèn |
| Đo 3D (nếu có) | Đo độ cao, độ nghiêng die | Hiệu chuẩn chiều cao, vùng bóng |
| Gantry X/Y | Đưa camera tới từng vùng | Rơ, rung làm sai số đo lệch |
| Băng tải, kẹp | Giữ strip phẳng, không rung | Strip cong, kẹp lỏng, rung làm die xê dịch |
| PC, thuật toán | Đo, phán định, lưu dữ liệu | Ổ cứng đầy, mất kết nối tới server dữ liệu |
| Trạm review | Người vận hành xác nhận NG | Màn hình review quá nhỏ hoặc mờ làm xác nhận sai |

**Các dòng máy khác nhau ở đâu?**

- **2D hay 3D:** AOI 2D so sánh ảnh màu hoặc ảnh xám với mẫu chuẩn. AOI 3D đo thêm chiều cao bằng ánh sáng cấu trúc, nên bắt được die nghiêng hoặc nổi. Đổi lại, máy 3D đắt hơn và lập trình phức tạp hơn.
- **Cách ra quyết định:** so với một mẫu chuẩn (golden unit), so với dữ liệu thiết kế, hoặc dùng thư viện mẫu tốt / xấu. Nhiều máy mới có thêm phân loại bằng AI.
- **Độ phân giải và tốc độ:** pixel nhỏ bắt được vết mẻ nhỏ hơn nhưng phải chụp nhiều vùng hơn, chậm hơn.

## 3. Nguyên lý

### 3.1 Chiếu sáng

![Các kiểu đèn](h3-anh-sang.svg)

AOI thường dùng đèn vòng nhiều góc và nhiều màu, chụp cùng một vùng dưới nhiều kiểu đèn rồi ghép thông tin lại. Nguyên tắc là góc tới bằng góc phản xạ:

- **Đèn đồng trục** chiếu thẳng xuống theo trục camera. Mặt phẳng bóng (mặt sau die bằng silicon) phản xạ thẳng về camera nên rất sáng, còn nền substrate tối hơn. Đây là ảnh tốt để đo mép die và góc xoay.
- **Đèn góc thấp** chiếu gần như song song mặt strip. Mặt phẳng phản xạ ánh sáng đi chỗ khác nên tối, còn mép, vết mẻ, vết nứt, dị vật tán xạ ánh sáng về camera nên sáng lên.
- **Đèn góc cao và đèn màu** giúp tách các vật liệu khác nhau: flux, solder mask, pad, dị vật.

!!! note "Đổi lô vật liệu là phải xem lại ánh sáng"
    Mặt sau die có thể được mài với độ nhám khác nhau, solder mask đổi màu theo nhà cung cấp, flux đổi loại. Mỗi thay đổi như vậy làm ảnh khác đi và có thể gây báo nhầm hàng loạt. Khi gặp báo nhầm tăng đột ngột, hỏi ngay xem vật liệu có vừa đổi lô không.

### 3.2 Đo lệch die khi bump nằm khuất

![Đo lệch die](h4-do-lech.svg)

Sau khi đặt, bump nằm dưới die nên camera nhìn từ trên không thấy. Máy đo **mép die** so với vị trí danh định (tính từ fiducial của substrate), rồi suy ra vị trí bump. Kết quả là lệch X, lệch Y và góc xoay θ của từng die.

Mép die do khâu cắt (dicing) tạo ra. Vì vậy sai số cắt, tức khoảng cách từ mép die tới hàng bump thay đổi giữa các die, cộng thẳng vào số đo lệch. Khi giới hạn lệch đặt rất chặt, nên biết sai số cắt của wafer đang dùng là bao nhiêu.

Ngược lại, những gì nằm dưới die như bump thiếu, bump hỏng, thiếu flux thì Pre-AOI **không thấy**. Những lỗi đó phải được chặn bằng camera nhìn lên của máy gắn, hoặc phát hiện sau lò bằng X-ray.

## 4. Recipe: chương trình kiểm tra

Recipe Pre-AOI lưu cài đặt cho **một tổ hợp die + substrate**. Đổi loại die, đổi substrate, đổi lô vật liệu có bề mặt khác đều phải xem lại recipe. Một recipe gồm 7 nhóm:

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Strip và fiducial

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kích thước strip, tọa độ từng unit | Từ dữ liệu CAD, khớp với máy gắn | Dùng cùng gốc tọa độ với máy gắn để so dữ liệu được |
| Fiducial | Cùng fiducial mà máy gắn dùng | Dùng fiducial khác thì số lệch của AOI và máy gắn không so được |
| Bad mark | Bỏ qua unit bị đánh dấu | Phải khớp với cách đánh dấu ở khâu trước |
| Mã strip | Bắt buộc đọc được | Không đọc được mã thì mất truy xuất |

### 4.2 Ánh sáng và ảnh

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Kiểu đèn cho đo vị trí | Đồng trục hoặc góc cao, tương phản mép die rõ | Kiểm tra trên vài lô die khác nhau |
| Kiểu đèn cho khuyết tật | Góc thấp | Đèn quá mạnh làm vân mài mặt sau die thành báo nhầm |
| Độ sáng, thời gian phơi sáng | Không cháy sáng vùng die | Đèn yếu dần theo giờ chạy, kiểm tra định kỳ |
| Lấy nét | Theo độ cao mặt die | Die dày khác nhau giữa các sản phẩm |

### 4.3 Vị trí die

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Có die | Bắt buộc | Mất die phải luôn bị chặn |
| Lệch X/Y | Theo % bề rộng pad, trong khả năng tự căn chỉnh khi reflow | Một bài kỹ thuật nêu mốc thông dụng là die lệch không quá 20% so với tâm pad (có nơi siết xuống 10%); giới hạn thật do sản phẩm quyết định |
| Góc xoay θ | Theo kích thước die | Die lớn xoay một góc nhỏ đã làm bump ở góc lệch nhiều |
| Đúng loại, đúng chiều | Theo dấu nhận dạng trên mặt sau die nếu có | Quan trọng khi line chạy nhiều loại die |
| Nghiêng (máy 3D) | Chênh cao giữa các góc die | Nghiêng trước lò dễ thành hở mối hàn một phía |

### 4.4 Khuyết tật bề mặt

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Mẻ cạnh (chipping) | Kích thước tối đa theo tiêu chuẩn ngoại quan của sản phẩm | Mẻ chạm vùng mạch hoặc vùng bump thường là loại |
| Nứt (crack) | Không chấp nhận | Vết nứt mảnh dễ bị lẫn với vân mài; cần ảnh góc thấp tốt |
| Vùng kiểm | Toàn bộ mặt die và một dải quanh mép | Dải quanh mép giúp bắt mảnh vỡ rơi ra ngoài |

### 4.5 Flux và dị vật

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Vùng flux cho phép | Một dải quanh die | Flux tràn rộng có thể ảnh hưởng underfill và để lại cặn |
| Dị vật trên die / substrate | Kích thước tối đa | Mảnh silicon, sợi vải, bụi; dị vật dưới die thì không thấy |
| Dị vật trên vùng pad còn trống | Không chấp nhận | Gây chập hoặc hở ở các die gắn sau |

### 4.6 Phán định và review

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Hành động khi NG | Dừng hoặc đánh dấu, chờ review | Chế độ "chỉ cảnh báo" dễ thành "luôn cho qua" |
| Quyền review | Người được đào tạo | Mỗi lần cho qua phải ghi lại để xem lại giới hạn |
| Xử lý unit NG | Theo quy định của nhà máy | Gắp lại die trước lò hay bỏ unit phải được quy định rõ |

### 4.7 Dữ liệu và phản hồi

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Lưu lệch X/Y/θ từng die | Bật | Dữ liệu trước lò có giá trị số; sau lò chủ yếu chỉ còn đạt / không đạt |
| Biểu đồ xu hướng | Biểu đồ điểm lệch X–Y, X-bar R theo thời gian | Đặt ngưỡng cảnh báo sớm trước giới hạn loại |
| Gắn dữ liệu với đầu gắn, vị trí wafer | Nếu máy gắn có xuất dữ liệu | Giúp tìm ra đầu gắn hoặc vùng wafer gây lệch |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe khớp với recipe máy gắn: *sản phẩm – loại die – loại substrate*.
    - Sao lưu trước khi sửa giới hạn; ghi người sửa, giá trị cũ → mới, lý do.
    - Nới giới hạn phải có dữ liệu (kết quả sau lò, X-ray) chứng minh unit trong vùng mới vẫn tốt.
    - Đổi lô die, solder mask hay flux mà báo nhầm tăng thì xem lại ánh sáng trước, giới hạn sau.

## 5. Đọc dữ liệu lệch

![Đọc dữ liệu lệch](h7-xu-huong.svg)

Ưu thế lớn nhất của AOI trước lò là **dữ liệu có giá trị số**. Mỗi die có một cặp lệch X/Y và một góc θ, đủ để vẽ biểu đồ điểm và biểu đồ kiểm soát theo thời gian. Sau lò, die đã tự căn chỉnh và đã hàn, nên phần lớn dữ liệu chỉ còn là đạt / không đạt.

Một bài báo tại hội nghị IPC phân tích dữ liệu từ ba nhóm khách hàng SMT: khoảng 90% lỗi liên quan tới khâu gắn linh kiện. Trong một trường hợp, một máy gắn gây ra 71% số lỗi AOI trong một tuần, và dữ liệu đo ngay sau khi gắn giúp sửa nhanh. Bài báo cũng ước tính chi phí sửa lỗi tăng khoảng 10 lần qua mỗi khâu. Các số này lấy từ line SMT, nhưng logic áp dụng y hệt cho flip chip, nơi chi phí bỏ một unit sau lò còn cao hơn.

Cách đọc đám mây điểm:

- **Cả đám dịch đều về một phía:** hiệu chuẩn camera hoặc offset của máy gắn bị lệch. Chỉnh một lần, theo dõi lại.
- **Đám mây phân tán rộng:** nozzle mòn, rung, flux không đều, die trượt khi đặt. Không chỉnh offset được, phải tìm nguyên nhân cơ khí.
- **Lệch theo vị trí trên strip:** strip cong hoặc giãn, bàn kẹp không phẳng ở một vùng.
- **Lệch theo đầu gắn (máy nhiều đầu):** một đầu gắn có vấn đề.
- **Trôi dần theo thời gian:** nhiệt độ máy thay đổi, flux khô dần.

!!! warning "Đừng đuổi theo từng điểm"
    Chỉnh offset máy gắn sau mỗi die báo lệch sẽ làm quy trình dao động mạnh hơn. Chỉ chỉnh khi xu hướng trung bình đã rõ và ổn định, và xác nhận lại AOI đo đúng trước khi chỉnh.

## 6. Lỗi bắt được, false call và escape

![Các lỗi Pre-AOI bắt được](h6-loi.svg)

| Lỗi | Dấu hiệu trên AOI | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Mất die | Vị trí trống | Die rơi khi gắn, chân không yếu | Kiểm tra máy gắn: nozzle, chân không, ngưỡng xác nhận |
| Lệch X/Y | Lệch vượt ngưỡng | Hiệu chuẩn, fiducial, substrate giãn | Xem xu hướng, hiệu chuẩn máy gắn |
| Xoay | Góc θ vượt ngưỡng | Die xoay trên nozzle, vision máy gắn đọc sai | Kiểm tra nozzle, ánh sáng camera nhìn lên |
| Mẻ cạnh, nứt | Vùng sáng bất thường ở mép dưới đèn góc thấp | Khâu cắt, tách die, va chạm khi gắp | Truy về dicing và thông số ejector |
| Dị vật | Vật lạ trên die hoặc pad | Mảnh silicon, bụi, sợi | Vệ sinh khu vực gắn, kiểm tra đầu pick |
| Flux tràn rộng | Vùng flux vượt dải cho phép | Lớp flux dày, nhúng sâu | Kiểm tra độ dày lớp flux ở máy gắn |

AOI luôn có hai kiểu sai:

- **False call (báo nhầm):** máy báo lỗi nhưng unit tốt. Báo nhầm nhiều làm người vận hành quen tay cho qua.
- **Escape (lọt lỗi):** unit lỗi nhưng máy cho qua.

Siết giới hạn thì bớt lọt lỗi nhưng tăng báo nhầm, và ngược lại. Đặt giới hạn nên dựa trên dữ liệu: phân bố lệch của quy trình ổn định, đối chiếu với kết quả sau lò và X-ray.

| Nguyên nhân false call | Cách nhận ra | Hướng xử lý |
|---|---|---|
| Vân mài mặt sau die | Báo "nứt" ở nhiều die cùng lô, hình dạng giống nhau | Chỉnh đèn góc thấp, thêm điều kiện hình dạng |
| Đổi lô solder mask hoặc flux | Báo nhầm tăng đột ngột sau khi đổi lô | Xem lại ánh sáng, cập nhật mẫu chuẩn |
| Strip cong | Lệch hoặc mờ ở một vùng cố định | Kiểm tra kẹp, lấy nét theo vùng |
| Fiducial khó đọc | Cả strip lệch cùng chiều | Đổi kiểu đèn cho fiducial, dùng fiducial cục bộ |
| Giới hạn quá chặt so với khả năng tự căn chỉnh | Nhiều unit bị loại nhưng sau lò vẫn tốt | Nới giới hạn có dữ liệu chứng minh |

!!! note "Xử lý sự cố"
    Khi chính máy có vấn đề (số đo trôi, false call tăng, băng tải, alarm), xem sổ tay [Xử lý lỗi máy AOI](/ghi-chep/xu-ly-loi-aoi/).

## Tài liệu tham khảo

- L. Sherwood, P. Lipson, [To be or not to be (before reflow): That is the question (in AOI)](https://www.electronics.org/system/files/technical_resource/E9%26S03_02.pdf), IPC APEX (chi phí sửa theo khâu, tỉ lệ lỗi gắn, dữ liệu lệch)
- T. Eskridge, I-Connect007, [In-process Quality Control: The Route to Zero-defect Manufacture](https://iconnect007.com/article/51680/inprocess-quality-control-the-route-to-zerodefect-manufacture/51683/smt) (biểu đồ điểm lệch trước lò)
- Assembly Magazine, [Get the Most from AOI](https://www.assemblymag.com/articles/82926-get-the-most-from-aoi) (vị trí đặt AOI trong line)
- IPC, [tài liệu kỹ thuật về các loại hệ thống AOI và cách chiếu sáng](https://www.ipc.org/system/files/technical_resource/E8%26S20_03.pdf)
- JLCPCB, [AOI Detection Working Principle](https://jlcpcb.com/blog/aoi-detection-working-principle) (đèn vòng nhiều góc, nhiều màu)
- Averroes, [Automated Optical Inspection: How It Works, Where It Falls Short](https://averroes.ai/hub/aoi) (cách ra quyết định, đánh đổi false call và escape)
- Semiconductor Digest, [The Back-end Process: Step 2 – Die Placement](https://sst.semiconductor-digest.com/?p=35636) (khả năng tự căn chỉnh khi reflow)
- B. J. Lewis, I-Connect007, [Increased Yield and Reliability of the Flip Chip Process](https://iconnect007.com/article/52461/increased-yield-and-reliability-of-the-flip-chip-process/52464/smt) (mốc lệch 20% pad, khả năng tự căn chỉnh)
