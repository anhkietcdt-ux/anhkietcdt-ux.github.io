---
title: "Chi phí trọn đời của máy: sửa khi hỏng, PM định kỳ hay bảo trì theo tình trạng"
date: 2026-12-21
tags: [kinh tế máy móc, TCO, bảo trì, PM, RCM, phụ tùng dự phòng, FSE]
summary: Giá mua chỉ là phần nổi của chi phí một cái máy. Bài này đi qua cách tính chi phí trên mỗi sản phẩm tốt theo tinh thần SEMI E35, vì sao máy đắt hơn có thể rẻ hơn, ba chiến lược bảo trì và cách chọn cho từng bộ phận, cùng cách tính có nên giữ phụ tùng dự phòng hay không.
draft: false
---
Khi khách mua máy, con số được bàn nhiều nhất là **giá mua**. Nhưng trong năm năm hay mười năm máy chạy, khách còn trả tiền vật tư, phụ tùng, điện, khí, nhân công, giờ dừng máy và hàng lỗi. Cộng tất cả lại mới là **chi phí trọn đời** (TCO, total cost of ownership). Trong ngành bán dẫn, cách tính này được chuẩn hóa thành **cost of ownership** (COO).

FSE không quyết định mua máy nào, nhưng là người tác động nhiều nhất tới phần chi phí sau khi máy đã lắp: PM bao lâu một lần, thay gì, giữ phụ tùng nào. Bài này tiếp nối bài [Một giờ dừng máy tốn bao nhiêu?](/kinh-te/gio-dung-may/). Các con số trong ví dụ là **số giả định để minh họa cách tính**.

## 1. Giá mua chỉ là phần nổi

![Các khoản chi phí của một cái máy](t0-tang-bang.svg)

Phần chìm gồm:

- **Lắp đặt, buyoff, đào tạo:** mặt bằng, utility, thời gian chạy thử và [buyoff](/chat-luong/cpk-buyoff-may/), đào tạo vận hành và bảo trì.
- **Vật tư tiêu hao:** stencil, lưỡi gạt, nozzle, dao cắt, đèn, lọc, hóa chất.
- **Phụ tùng, PM, sửa chữa:** phụ tùng thay theo chu kỳ, phụ tùng hỏng đột xuất, công kỹ sư, hợp đồng dịch vụ.
- **Utility:** điện, khí nén (CDA), nitơ, nước DI, hút khí thải.
- **Giờ dừng máy:** sản lượng mất khi máy dừng, nhất là ở nút cổ chai.
- **Hàng lỗi:** ở back-end, một sản phẩm hỏng mất luôn cả die đã qua fab và test, không chỉ công đoạn hiện tại.
- **Nhân công vận hành, nâng cấp, thanh lý.**

## 2. Chi phí trên mỗi sản phẩm tốt

SEMI E35 là hướng dẫn tính COO cho thiết bị sản xuất bán dẫn. Ý chính của nó là đưa mọi khoản về **chi phí trên mỗi đơn vị sản phẩm tốt**:

> Chi phí mỗi sản phẩm tốt = (Chi phí cố định + Chi phí biến đổi + Chi phí do yield) ÷ (Tuổi đời × Năng suất × Tỉ lệ sử dụng × Yield)

- **Cố định:** khấu hao giá mua và lắp đặt, nhân công, mặt bằng. Không đổi dù máy chạy nhiều hay ít.
- **Biến đổi:** vật tư, phụ tùng, utility, bảo trì. Tăng theo giờ chạy.
- **Chi phí do yield:** giá trị sản phẩm bị hỏng tại máy này.
- **Mẫu số:** tổng số sản phẩm tốt máy làm ra trong đời. Năng suất là số sản phẩm mỗi giờ (UPH), tỉ lệ sử dụng là phần thời gian máy thật sự chạy hàng.

Công thức này cho thấy hai cách hạ chi phí: giảm tử số (bớt tiền chi ra) hoặc tăng mẫu số (máy chạy nhiều hơn, nhanh hơn, ít lỗi hơn). FSE tác động trực tiếp lên mẫu số qua tỉ lệ sử dụng và yield.

### Ví dụ: máy đắt hơn lại rẻ hơn

![So sánh chi phí trên 1.000 sản phẩm tốt của hai máy](t1-coo-hai-may.svg)

| | Máy A | Máy B |
|---|---|---|
| Giá mua | 300.000 USD | 420.000 USD |
| Năng suất | 1.000 UPH | 1.200 UPH |
| Tỉ lệ sử dụng | 80% | 90% |
| Yield tại máy | 99,5% | 99,8% |
| Bảo trì + vật tư mỗi năm | 65.000 USD | 70.000 USD |
| Nhân công mỗi năm | 60.000 USD | 60.000 USD |
| Sản phẩm tốt mỗi năm | khoảng 6,97 triệu | khoảng 9,44 triệu |
| **Chi phí trên 1.000 sản phẩm tốt** | **41,6 USD** | **28,7 USD** |

Giả định đời máy 5 năm, khấu hao đều, máy chạy cả năm (8.760 giờ), mỗi sản phẩm hỏng mất 3 USD giá trị die và substrate.

Máy B đắt hơn 40% nhưng chi phí trên mỗi sản phẩm tốt thấp hơn khoảng 31%. Hai lý do chính:

- **Mẫu số lớn hơn:** chạy nhanh hơn và dừng ít hơn, nên chi phí cố định được chia cho nhiều sản phẩm hơn.
- **Tổn thất do lỗi nhỏ hơn nhiều:** ở máy A, phần này gần bằng cả chi phí cố định (khấu hao cộng nhân công). Đây là đặc điểm của back-end: yield chênh 0,3% nhân với giá trị die là một khoản lớn.

Với FSE, bài học là: **mỗi điểm phần trăm uptime và yield mình giữ được có giá trị tiền thật**, và có thể đáng hơn nhiều so với tiền phụ tùng hay công PM bỏ ra.

## 3. Ba chiến lược bảo trì

![Ba chiến lược bảo trì](t2-ba-chien-luoc.svg)

Hướng dẫn thực hành vận hành và bảo trì của Bộ Năng lượng Mỹ (FEMP) chia bảo trì thành ba kiểu cơ bản, cộng với một cách kết hợp:

- **Sửa khi hỏng** (reactive, run-to-failure): chạy tới khi hỏng rồi sửa.
- **Bảo trì định kỳ** (preventive): thay, vệ sinh, hiệu chỉnh theo lịch hoặc theo số giờ chạy.
- **Bảo trì theo tình trạng** (predictive, condition-based): theo dõi dấu hiệu của bộ phận, thay khi dấu hiệu cho thấy sắp hỏng.
- **RCM** (reliability centered maintenance): kết hợp ba kiểu trên cho từng bộ phận, dựa trên phân tích nguyên nhân và hậu quả hỏng hóc.

Theo trang tổng hợp của PNNL cho chương trình này:

- Các nghiên cứu cho thấy PM tiết kiệm trung bình khoảng **12–18%** so với chỉ sửa khi hỏng.
- Bảo trì theo tình trạng tiết kiệm thêm khoảng **8–12%** so với chỉ làm PM, và có thể hơn **30–40%** so với sửa khi hỏng.
- Điểm yếu của PM: vẫn có thể hỏng nặng, tốn công, và có những lần bảo trì không cần thiết, thậm chí làm hỏng thêm bộ phận khi tháo lắp.
- Điểm yếu của bảo trì theo tình trạng: cần đầu tư thiết bị đo và đào tạo, và lợi ích khó thấy với cấp quản lý.

Các con số trên lấy từ môi trường thiết bị tòa nhà và nhà máy nói chung, không riêng ngành bán dẫn. Nên xem chúng là **hướng**, không phải con số áp thẳng cho line của mình.

## 4. PM dày bao nhiêu là vừa

![Tổng chi phí theo số lần PM mỗi năm](t3-duong-cong-pm.svg)

PM càng dày thì tiền PM càng tăng (phụ tùng, công, giờ dừng có kế hoạch), còn số lần hỏng đột xuất giảm. Cộng hai đường lại sẽ có một điểm tổng chi phí thấp nhất. Trong mô hình giả định ở hình:

- Mỗi lần PM tốn 800 USD (phụ tùng, công, giờ dừng có kế hoạch).
- Mỗi lần hỏng đột xuất tốn 3.000 USD (sửa gấp, giờ dừng không kế hoạch, hàng lỗi).
- Dù PM dày tới đâu vẫn còn khoảng 1,5 lần hỏng ngẫu nhiên mỗi năm.

Điểm tối ưu rơi vào khoảng 12 lần mỗi năm. PM dày gấp đôi thì tổng chi phí lại tăng.

Hai điều rút ra:

- **Đường cong này khác nhau cho từng bộ phận.** Không có một tần suất PM chung đúng cho cả máy.
- **Phần hỏng ngẫu nhiên không giảm theo PM.** Với những bộ phận hỏng ngẫu nhiên, thêm PM chỉ tốn thêm tiền.

## 5. Chọn chiến lược cho từng bộ phận

![Cách chọn chiến lược bảo trì cho một bộ phận](t4-chon-chien-luoc.svg)

Thay vì hỏi "máy này PM bao lâu một lần", hãy hỏi cho **từng bộ phận**:

1. **Hỏng có gây mất an toàn hay làm hàng lỗi lan rộng không?** Nếu có, bắt buộc phòng ngừa: kiểm tra định kỳ chức năng của interlock, cảm biến bảo vệ; nếu không phòng được thì phải đổi thiết kế.
2. **Có dấu hiệu báo trước đo được không?** Ví dụ: cường độ UV LED giảm dần, áp chân không của nozzle yếu dần, dòng motor tăng, nhiệt độ ổ trục tăng, rung tăng. Nếu có, theo dõi dấu hiệu đó và thay khi chạm ngưỡng. Bài [Xử lý lỗi UVA](/ghi-chep/xu-ly-loi-uva/) có ví dụ về theo dõi cường độ UV.
3. **Hỏng có theo tuổi không?** Các bộ phận mòn như lưỡi gạt, dao cắt, belt, ống keo có tuổi thọ tương đối ổn định. Thay theo số giờ chạy, số lần in hoặc số strip, không theo ngày lịch, vì máy chạy ít thì không mòn.
4. **Không có cả ba điều trên:** bộ phận hỏng ngẫu nhiên, như bo mạch, nguồn, nhiều loại cảm biến. PM theo lịch không giúp gì. Cách hợp lý là sửa khi hỏng, nhưng **chuẩn bị để sửa nhanh**: phụ tùng dự phòng, quy trình thay sẵn, chẩn đoán nhanh.

## 6. Có nên giữ phụ tùng dự phòng không

Giữ một phụ tùng dự phòng tốn tiền: tiền mua nằm trong kho, có rủi ro hết hạn hoặc lỗi thời. Không giữ thì mỗi lần hỏng phải chờ hàng về. Phép so sánh đơn giản:

> Chi phí chờ hàng mỗi năm ≈ xác suất hỏng mỗi năm × số giờ chờ hàng × chi phí một giờ dừng

So với:

> Chi phí giữ hàng mỗi năm ≈ giá phụ tùng × tỉ lệ chi phí tồn kho

Ví dụ giả định cho một bo điều khiển giá 2.000 USD, xác suất hỏng 20% mỗi năm, nếu không có sẵn phải chờ 72 giờ:

| Vị trí máy | Chi phí một giờ dừng | Chi phí chờ hàng mỗi năm | Chi phí giữ hàng (25%/năm) | Kết luận |
|---|---|---|---|---|
| Nút cổ chai | 1.500 USD | 0,2 × 72 × 1.500 = 21.600 USD | 500 USD | Giữ sẵn |
| Máy thường, có buffer | 100 USD | 0,2 × 72 × 100 = 1.440 USD | 500 USD | Nên giữ |
| Có máy song song gánh được | 20 USD | 0,2 × 72 × 20 = 288 USD | 500 USD | Không cần giữ riêng |

Cách tính chi phí một giờ dừng theo vị trí máy có trong bài [Một giờ dừng máy tốn bao nhiêu?](/kinh-te/gio-dung-may/).

## 7. Dùng trong công việc hằng ngày

**Đề xuất bằng chi phí trên sản phẩm tốt.** Khi đề xuất nâng cấp, thay bộ phận sớm hay đổi tần suất PM, hãy quy về tác động lên uptime và yield, rồi ra tiền. Khách dễ duyệt hơn khi thấy con số đặt cạnh nhau.

**Ghi dữ liệu theo bộ phận.** Mỗi lần thay phụ tùng, ghi bộ phận, số giờ chạy hoặc số lần đã làm, lý do thay (hỏng hay theo lịch), tình trạng lúc tháo ra. Sau vài tháng sẽ biết bộ phận nào hỏng theo tuổi, bộ phận nào hỏng ngẫu nhiên.

**Đừng mặc định PM dày là tốt.** Mỗi lần tháo lắp là một lần có thể gây lỗi mới: siết thiếu, cắm lệch connector, quên hiệu chỉnh lại. PM không cần thiết vừa tốn tiền vừa thêm rủi ro.

**Giữ tỉ lệ sử dụng và yield.** Chúng nằm ở mẫu số của công thức, nên tác động mạnh hơn nhiều so với tiết kiệm vài phụ tùng.

## 8. Công thức bỏ túi

| Đại lượng | Công thức |
|---|---|
| Chi phí mỗi sản phẩm tốt | (Cố định + Biến đổi + Do yield) ÷ (Tuổi đời × Năng suất × Tỉ lệ sử dụng × Yield) |
| Sản phẩm tốt mỗi năm | Năng suất × Số giờ trong năm × Tỉ lệ sử dụng × Yield |
| Tổn thất do yield mỗi năm | Số sản phẩm hỏng × Giá trị tích lũy mỗi sản phẩm |
| Chi phí chờ phụ tùng mỗi năm | Xác suất hỏng × Giờ chờ hàng × Chi phí một giờ dừng |
| Chi phí giữ phụ tùng mỗi năm | Giá phụ tùng × Tỉ lệ chi phí tồn kho |

!!! note "Đọc thêm"
    - [SEMI E10: sáu trạng thái của máy và cách tính uptime](/chat-luong/semi-e10/)
    - [Một giờ dừng máy tốn bao nhiêu? OEE và cái giá của downtime](/kinh-te/gio-dung-may/)
    - [Cp, Cpk khi buyoff máy](/chat-luong/cpk-buyoff-may/)
    - [5S và TPM cho người làm máy](/chat-luong/5s-tpm/)
    - [Lỗi chập chờn](/ghi-chep/loi-chap-chon/) – loại hỏng ngẫu nhiên khó nhất để sửa nhanh

## Tài liệu tham khảo

- SEMI, [SEMI E35 – Guide to Calculate Cost of Ownership (COO) Metrics for Semiconductor Manufacturing Equipment](https://store-us.semi.org/products/e03500-semi-e35-guide-to-calculate-cost-of-ownership-coo-metrics-for-semiconductor-manufacturing-equipment)
- Wright Williams & Kelly, [bản tin có phần tóm tắt các biến trong công thức COO (PDF)](https://wwk.com/wp-content/uploads/2019/11/12SpringWWW.pdf)
- Pacific Northwest National Laboratory, [O&M Best Practice Issue Discussion: Maintenance Approaches](https://www.pnnl.gov/projects/om-best-practices/maintenance-approaches)
- U.S. Department of Energy, FEMP, [Operations and Maintenance Best Practices Guide, Release 3.0](https://www.energy.gov/eere/femp/articles/operations-and-maintenance-best-practices-guide-achieving-operational-efficiency)
- U.S. Department of Energy, FEMP, [Operations and Maintenance Challenges and Solutions](https://www.energy.gov/femp/operations-and-maintenance-challenges-and-solutions)
