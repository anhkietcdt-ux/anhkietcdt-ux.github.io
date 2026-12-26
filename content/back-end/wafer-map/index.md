---
title: "Wafer map – đọc bản đồ die, từ file đến hình mẫu lỗi"
date: 2026-12-26
tags: [wafer map, bin map, SEMI E142, hệ tọa độ, die tham chiếu, yield, GDPW, WM-811K, truy xuất, back-end]
summary: Wafer map là bảng kết quả từng die trên wafer mà máy gắn die dựa vào để chỉ lấy die tốt, và cũng là dữ liệu để đọc ra nguyên nhân hỏng. Bài này đi qua cấu trúc một file map, hệ tọa độ và các kiểu lệch hay gặp, đường đi của map qua nhà máy đóng gói theo SEMI E142, cách tính số die và yield, mười hình mẫu lỗi thường gặp và cách phân tích map bằng dữ liệu.
draft: false
---
Bài [Wafer Sort](/back-end/wafer-sort/) giải thích wafer map được tạo ra thế nào: prober đưa kim chạm từng die, tester chạy bài test rồi xếp mỗi die vào một bin. Bài này đi tiếp từ đó. Có file map trong tay thì làm gì với nó: máy gắn die đọc nó thế nào, vì sao map đúng mà máy vẫn nhặt nhầm die, và những hình mẫu trên map nói gì về quy trình.

Với kỹ sư ở line đóng gói, wafer map có hai vai trò:

- **Bản chỉ đường cho máy.** [Die Bonder](/back-end/die-bonder/) và [Flip Chip Mounter](/back-end/flip-chip-mounter/) không tự biết die nào tốt; chúng làm theo map.
- **Dữ liệu để chẩn đoán.** Die hỏng trên map hiếm khi rải hoàn toàn ngẫu nhiên. Hình dạng của vùng hỏng thường chỉ ra công đoạn gây lỗi trước cả khi có ai mở mẫu ra phân tích.

## 1. Bin map và defect map

Hai loại bản đồ trông giống nhau nhưng là hai thứ khác nhau:

- **Bin map** (wafer map theo nghĩa của line đóng gói): kết quả test điện từng die sau khi wafer đã làm xong, mỗi die một mã bin. Đây là map mà máy gắn die dùng.
- **Defect map**: vị trí các khuyết tật mà máy soi quang học trong fab tìm thấy ở từng bước, kèm kích thước và loại khuyết tật. Map này có từ khi wafer còn đang gia công.

Hai loại có thể đọc theo cùng một logic không gian, nhưng chúng đến từ hai trạm khác nhau và đo hai thứ khác nhau. Bài này nói chủ yếu về bin map.

## 2. Giải phẫu một file map

![Một wafer map và phần đầu file](m0-giai-phau.svg)

Một file map gồm hai phần.

**Phần đầu (header)** mô tả wafer: mã lô, mã wafer, sản phẩm, hướng notch hoặc flat lúc ghi, kích thước và bước die, số hàng và số cột, gốc tọa độ, vị trí die tham chiếu, bảng mã bin. Thiếu hoặc sai một trong các trường này là đủ để máy hiểu sai cả map.

**Phần thân** là một lưới hai chiều, mỗi ô ứng với một vị trí die:

- **Ô trống**: ngoài mép wafer, không có die.
- **Die mép**: die bị cắt dở bởi mép wafer hoặc nằm trong vùng loại trừ mép, không đủ hình để dùng, thường không test.
- **Ô bỏ qua**: vị trí đặt die thử nghiệm hoặc cấu trúc đo của fab, không phải sản phẩm.
- **Mã bin**: kết quả test của die. Bảng mã bin (bin nào đạt, bin nào là hở, ngắn, chức năng…) thuộc về chương trình test của khách, xem thêm mục 6 bài [Wafer Sort](/back-end/wafer-sort/).

**Die tham chiếu (reference die)** là điểm neo để máy khớp map với wafer thật. Một sáng chế về cách tìm die tham chiếu cho máy gắn die mô tả rằng dữ liệu map gồm tọa độ từng die, mã bin cho die tốt và die loại, hướng xoay của wafer và mã wafer; trong đó die tham chiếu là die quan trọng để máy bắt đầu nhặt, ví dụ die đầy đủ đầu tiên ở góc dưới bên phải hàng đầu tiên. Một số wafer đặt sẵn die có hình dạng khác biệt (die "gương") cạnh die tham chiếu để camera nhận ra dễ hơn.

## 3. Hệ tọa độ: chỗ hay sai nhất

![Cùng một wafer, bốn cách đặt hệ tọa độ](m1-he-toa-do.svg)

Một map chỉ có nghĩa khi máy đọc và máy ghi hiểu **cùng một hệ tọa độ**. Một hệ tọa độ được xác định bằng bốn thông số. Ví dụ, schema E142 mà một hệ thống MES công bố có các trường sau:

| Thông số | Các giá trị | Sai thì thế nào |
|---|---|---|
| Mặt nhìn | mặt trên, mặt dưới | Map bị đối xứng gương |
| Hướng xoay | 0°, 90°, 180°, 270° | Map bị xoay so với wafer thật |
| Vị trí gốc | dưới-trái, dưới-phải, trên-trái, trên-phải, tâm | Toàn bộ tọa độ lệch |
| Chiều trục | lên-phải, xuống-phải, lên-trái… | Một trục bị đảo ngược |

Vấn đề không chỉ là nhầm lẫn của người vận hành. SEMI ghi nhận rằng tọa độ XY trong dữ liệu test wafer phụ thuộc vào tổ hợp prober và recipe, và nhiều khả năng không trùng với hệ tọa độ chuẩn của E142. Trong khi đó máy đóng gói chỉ hiểu hệ tọa độ E142. Vì vậy việc quy đổi tọa độ là điều kiện để theo dõi được từng die từ wafer qua đóng gói tới test cuối, và năm 2026 SEMI đang sửa lớn tiêu chuẩn E142 để bổ sung đúng phần này.

Các dấu hiệu cho thấy map và wafer bị lệch hệ tọa độ:

- Số die đạt mà máy đếm được khác với số trong header.
- Máy báo không tìm thấy die ở vị trí map nói là có die (nhặt vào ô trống hoặc die mép).
- Die nhặt lên có dấu hiệu bất thường (vết mực, vết kim lạ, mẻ) dù map ghi là đạt.
- Lỗi ở test cuối tập trung ở các unit lấy từ một vài wafer đầu của sản phẩm mới.

Với sản phẩm mới hoặc khi đổi nguồn wafer, nên làm thử một wafer: chọn vài die bin hỏng có đặc điểm nhìn thấy được (vết mực, die mép, ô bỏ qua) và kiểm tra map có chỉ đúng vào chúng không.

## 4. Đường đi của map trong nhà máy đóng gói

![Đường đi của wafer map](m3-duong-di.svg)

**SEMI E142** (Specification for Substrate Mapping) định nghĩa dữ liệu cần để báo cáo, lưu và truyền map cho wafer, frame, strip và tray. Map được lưu dưới dạng XML theo schema của E142.1 và truyền giữa máy với host qua giao tiếp SECS/GEM. Tiêu chuẩn có ba dịch vụ chính:

- **MapDownload**: host gửi map của wafer xuống máy gắn die.
- **MapUpload**: máy gửi map ngược lên, cho biết die nào đã lấy, die nào bỏ qua.
- **MapGroupDownload**: gửi nhiều map cùng lúc.

Ngoài map mã bin, một hệ thống MES theo E142 còn lưu **map chuyển giao** (transfer map), ghi nơi đi và nơi đến của từng die. Lần sửa năm 2020 mở rộng E142 sang tape and reel và bo mạch, và thêm khả năng truy xuất vật liệu cùng thông số quá trình ở mức từng linh kiện.

Hệ quả thực tế: nếu hệ thống được nối đúng, một unit hỏng ở test cuối có thể được lần ngược từ vị trí trên strip về đúng wafer và đúng tọa độ (x, y) trên wafer. Khi đó câu hỏi trong bài [Failure analysis](/chat-luong/fa-quy-trinh/), "die hỏng có trùng vùng nào trên wafer không", trả lời được bằng dữ liệu thay vì phỏng đoán.

**Trong máy gắn die**, trình tự thường là:

1. Đọc mã wafer trên frame (mã vạch hoặc chữ), tải đúng map của wafer đó.
2. Tìm die tham chiếu bằng camera, khớp lưới map với lưới die thật, kiểm tra hướng.
3. Chỉ nhặt die có bin đạt theo quy định của sản phẩm, đi theo một đường đi tối ưu.
4. Ghi lại trạng thái từng die (đã lấy, bỏ, lỗi nhặt) và gửi map lên host khi xong hoặc khi tháo wafer giữa chừng.

Bước 4 quan trọng với wafer dùng dở. Khi nạp lại một wafer đã nhặt một phần, máy cần map đã cập nhật; nếu dùng lại map gốc, máy sẽ đi tìm những die đã không còn ở đó.

## 5. Đếm die và yield

**Số die trên một wafer (GDPW)** thường được ước lượng bằng công thức gần đúng:

GDPW ≈ π × (d/2)² ÷ S − π × d ÷ √(2 × S)

với d là đường kính wafer và S là diện tích một die (tính theo bước die, gồm cả đường cắt). Số hạng đầu là diện tích wafer chia diện tích die. Số hạng sau trừ đi các die bị mép wafer cắt dở. Với wafer 300 mm và die 100 mm², công thức cho khoảng 707 − 67 ≈ 640 die. Một bài báo trên IEEE Transactions on Semiconductor Manufacturing năm 2005 lưu ý rằng các công thức này dùng bán kính hiệu dụng, bằng bán kính thật trừ đi vùng loại trừ mép, thường 1–5 mm. Số die thật còn phụ thuộc cách đặt lưới die so với tâm wafer.

**Yield theo mật độ khuyết tật.** Mô hình đơn giản nhất là mô hình Poisson:

Y = e^(−D₀ × A)

với D₀ là mật độ khuyết tật gây hỏng (khuyết tật/cm²) và A là diện tích die (cm²). Ví dụ D₀ = 0,1 /cm², die 1 cm²: Y = e^(−0,1) ≈ 90,5%, tức khoảng 580 die tốt trên 640 die. Mô hình Poisson giả định khuyết tật rải đều và độc lập. Thực tế khuyết tật hay **tụ thành cụm** (quanh một hạt bụi, một sự cố quá trình, vùng mép), nên mô hình Poisson thường dự báo yield thấp hơn thật. Các mô hình Murphy và nhị thức âm tính đến việc khuyết tật tụ cụm và khớp dữ liệu thật tốt hơn.

Điểm cần nhớ khi đọc số: **die càng lớn thì yield càng nhạy với mật độ khuyết tật.** Cùng một D₀, die 4 cm² chỉ còn e^(−0,4) ≈ 67%.

## 6. Đọc hình mẫu lỗi trên map

![Mười hình mẫu lỗi hay gặp](m2-hinh-mau.svg)

Bộ dữ liệu công khai lớn nhất về wafer map là **WM-811K** (Wu và cộng sự, IEEE Transactions on Semiconductor Manufacturing, 2015): 811.457 wafer map thật từ khoảng 46.000 lô, trong đó 172.950 map được chuyên gia gán nhãn. Tám hình mẫu được định nghĩa trong bộ dữ liệu này đã thành ngôn ngữ chung của ngành: Center, Donut, Edge-Ring, Edge-Loc, Loc, Scratch, Random, Near-full.

Bảng dưới tổng hợp các nguyên nhân hay được gắn với từng hình mẫu, theo một bảng tổng hợp trong một bài báo năm 2026 và một bài hướng dẫn đọc defect map. Phần lớn nguyên nhân nằm ở fab; người ở line đóng gói không sửa được, nhưng nên biết để không đổ lỗi nhầm cho máy của mình.

| Hình mẫu | Trông thế nào | Nguyên nhân hay được ghi nhận |
|---|---|---|
| Center | Die hỏng dồn ở tâm | Bất thường của nguồn RF, dòng hóa chất ở tâm, động lực quay phủ |
| Donut | Vành giữa tâm và mép | Cặn khó rửa khi tẩy photoresist, phủ quay |
| Edge-Ring | Vòng quanh toàn bộ mép | Hiệu ứng mép khi lắng đọng và khắc, điều khiển nhiệt độ ở xử lý nhiệt nhanh (RTP) |
| Edge-Loc | Một cung ở mép | Va chạm khi vận chuyển, nhiệt độ ủ không đều, tạp từ van khóa tải |
| Loc | Một cụm bên trong | Rò van, bơm chân không kém, rung |
| Scratch | Vệt thẳng hoặc cung | Robot vận chuyển, thao tác tay (vệt thẳng), CMP (vệt cung) |
| Random | Rải đều, không cấu trúc | Mức nền của bụi và nhiễm bẩn môi trường |
| Near-full | Gần như cả wafer | Lỗi thô: sai recipe, bỏ sót bước, sự cố lớn |
| Lặp theo shot | Cùng một vị trí trong mỗi trường phơi | Lỗi trên mặt nạ (reticle) in lặp lại ở mỗi lần phơi |
| Theo site test | Die hỏng theo chu kỳ trùng bố trí site của probe card | Một kim hoặc một kênh của tester có vấn đề |

Hai hình mẫu cuối không có trong WM-811K nhưng rất đáng biết. **Lặp theo shot**: nếu khoảng cách giữa các die hỏng đúng bằng kích thước trường phơi, nên nghi mặt nạ trước khi nghi máy khác. **Theo site test**: khi test nhiều die cùng lúc (multi-site), mỗi lần kim chạm xuống bao một nhóm die theo bố trí cố định. Nếu một site có kim bẩn hay kênh tester lỗi, die hỏng sẽ xuất hiện theo đúng chu kỳ bước của probe card. Đã có sáng chế mô tả cách so sánh yield giữa các site ngay trong lúc test để phát hiện kiểu lỗi này. Những die bị đánh hỏng oan như vậy thật ra có thể tốt; ngược lại, nếu kênh lỗi theo hướng cho qua, die xấu có thể lọt qua.

Ba lưu ý khi đọc hình mẫu:

- **Một hình mẫu có thể có nhiều nguyên nhân.** Edge-Loc và Scratch đôi khi trông gần giống nhau nhưng nguyên nhân rất khác. Hình mẫu chỉ giúp khoanh vùng nghi vấn, không thay được phân tích.
- **Xếp chồng nhiều map.** Chồng map của cả lô, của cả tuần máy chạy, hay của mọi wafer đi qua cùng một buồng xử lý giúp những hình mẫu yếu hiện rõ. Ngày một hình mẫu bắt đầu xuất hiện trong chồng map thường gợi ý thời điểm sự cố bắt đầu.
- **Die tốt giữa vùng xấu.** Khuyết tật hay tụ cụm, nên một die đạt test nhưng nằm giữa nhiều die hỏng có khả năng mang khuyết tật tiềm ẩn cao hơn die ở vùng sạch. Kỹ thuật lọc **GDBN** (good die in bad neighborhood) dựa vào vị trí và die xung quanh để loại những die này dù chúng đạt test; với chip ô tô, lọc die bất thường kiểu này là thông lệ.

## 7. Phân tích wafer map bằng dữ liệu

Với người làm phân tích dữ liệu, wafer map là một ma trận số, rất tiện để xử lý. Ví dụ, trong WM-811K mỗi map là một mảng hai chiều với ba giá trị: 0 là không có die, 1 là die tốt, 2 là die hỏng. Chỉ vài dòng Python đã tính được yield theo vùng bán kính, đủ để phân biệt một wafer bị Edge-Ring với một wafer bị Center:

```python
import numpy as np

def yield_theo_vung(m, so_vung=4):
    """m: mảng 2D, 0 = không có die, 1 = tốt, 2 = hỏng"""
    h, w = m.shape
    yy, xx = np.indices(m.shape)
    r = np.hypot(xx - (w - 1) / 2, yy - (h - 1) / 2)
    r = r / r[m > 0].max()                      # 0 ở tâm, 1 ở mép
    ket_qua = []
    for k in range(so_vung):
        vung = (m > 0) & (r >= k / so_vung) & (r < (k + 1) / so_vung + 1e-9)
        tot = (m[vung] == 1).sum()
        ket_qua.append(round(tot / vung.sum(), 3) if vung.sum() else None)
    return ket_qua   # yield từ tâm ra mép
```

Yield giảm dần từ tâm ra mép gợi ý Edge-Ring; yield thấp ở vùng trong cùng gợi ý Center. Thêm vài đặc trưng nữa như tỉ lệ die hỏng theo góc, độ dài cụm hỏng dài nhất, hay chu kỳ lặp theo hàng và cột (để bắt lỗi theo site), là đã có bộ đặc trưng đủ cho một mô hình phân loại đơn giản.

Hai điều nên biết khi dùng WM-811K để tập phân tích:

- **Dữ liệu lệch rất mạnh.** Chỉ khoảng 21% map có nhãn; trong số map có nhãn, phần lớn là "không có hình mẫu". Mô hình nào cũng dễ học thói quen đoán "không có gì", nên cần đo theo từng lớp chứ không chỉ độ chính xác tổng.
- **Kết quả trên bộ dữ liệu này rất cao**, nhiều bài báo báo cáo trên 95% với mạng nơ-ron tích chập. Đưa sang dữ liệu thật của một nhà máy khác thì thường phải huấn luyện lại, vì kích thước die, số die và cách mã hóa bin khác nhau.

## 8. Lỗi hay gặp khi dùng map ở line và cách kiểm tra

Checklist cơ bản khi nạp wafer mới (mã wafer khớp tên file, hướng notch, bin đạt, số die đạt, mặt nhìn) đã có ở mục 8 bài [Wafer Sort](/back-end/wafer-sort/). Dưới đây là những lỗi bổ sung hay gặp ở khâu dùng map:

| Hiện tượng | Nguyên nhân hay gặp | Kiểm tra |
|---|---|---|
| Máy báo không tìm thấy die tham chiếu | Ảnh mẫu không hợp với wafer mới, die tham chiếu bị khuất, sai hướng nạp | Hướng notch, ảnh mẫu của sản phẩm, độ sáng camera |
| Lấy được die ở vài hàng đầu rồi lệch dần | Bước die trong máy khác bước thật, băng dính giãn không đều | Bước die trong recipe so với header map, độ căng băng |
| Nạp lại wafer dở thì máy đi tìm die không còn | Dùng lại map gốc, map đã lấy chưa được gửi lên | Trạng thái gửi map lên (upload) của lần chạy trước |
| Số die đạt ít hơn hẳn mọi khi dù yield không đổi | Map lấy bản cũ, trước lần test lại | Phiên bản map, thời điểm tạo file |
| Lỗi test cuối dồn vào một vùng wafer | Hình mẫu từ fab, die tốt nằm giữa vùng xấu | Tra ngược unit về tọa độ wafer, so với hình mẫu trên map |

Trường hợp số die ít hơn mọi khi đáng chú ý vì wafer có thể được test lại để gỡ yield; khi đó file map cuối cùng là kết quả gộp. Nếu line nhận nhầm bản map trước lần test lại, die tốt bị bỏ lại trên băng mà không ai biết.

## Đọc thêm

- [Wafer Sort – kiểm từng die trên wafer](/back-end/wafer-sort/)
- [Die Bonder](/back-end/die-bonder/) · [Flip Chip Mounter](/back-end/flip-chip-mounter/)
- [Failure analysis: đi từ con chip hỏng tới nguyên nhân gốc](/chat-luong/fa-quy-trinh/)

## Tài liệu tham khảo

- SEMI Standards Watch 2026, [Major Revision Underway for SEMI E142](https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142)
- SEMI Standards Watch 2020, [Standard for Substrate Mapping Recently Updated](https://www.semi.org/en/standards-watch-2020Sept/revision-to-semi-e142)
- SEMI Store, [SEMI E142 – Specification for Substrate Mapping](https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping)
- PDF Solutions, [Introduction to the SEMI E142 Standard](https://ja.pdf.com/standards/semi-e142) · [SEMI E142 – Specification for Substrate Mapping](https://www.pdf.com/standards/semi-e142-specification-for-substrate-mapping/)
- Critical Manufacturing, [SEMI E142 schema](https://help.criticalmanufacturing.com/userguide/business-data/substrate-map/cm_semi_e142_schema.md) · [Substrate Map](https://help.criticalmanufacturing.com/userguide/business-data/substrate-map/index.md)
- Wikipedia, [Substrate mapping](https://en.wikipedia.org/wiki/Substrate_mapping) · [Wafer testing](https://en.wikipedia.org/wiki/Wafer_testing)
- US Patent 6756796, [Method of search and identify reference die](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6756796)
- US Patent 6943573, [System and method for site-to-site yield comparison while testing integrated circuit dies](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6943573)
- D. K. de Vries, IEEE Transactions on Semiconductor Manufacturing, 2005, Investigation of gross die per wafer formulas (bản lưu trên [Scribd](https://www.scribd.com/document/465236387/devries2005))
- Averroes, [Semiconductor Yield: Line, Die and Test Yield, Defect Density](https://averroes.ai/blog/semiconductor-yield) · [Wafer Defect Map Analysis](https://averroes.ai/blog/wafer-defect-map-analysis)
- IEEE TechNav, [Integrated circuit yield](https://technav.ieee.org/topic/integrated-circuit-yield/)
- Yield models (tài liệu giảng dạy), [yield_models.pdf](https://fog.misty.com/perry/cod/references/yield_models.pdf)
- US Patent 9454149, [Extracting attribute fail rates from convoluted systems](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9454149) (mô hình Poisson, Murphy)
- arXiv 2607.00961, [Bridging Quantum Computing Paradigms toward Semiconductor Yield (Bảng 1: hình mẫu WM-811K và nguyên nhân)](https://arxiv.org/pdf/2607.00961)
- arXiv 2505.03848, [Advanced Clustering Framework for Semiconductor Image Analytics](https://arxiv.org/pdf/2505.03848) (mô tả WM-811K)
- arXiv 2611.31292, [Hidden Clues in WM-811K](https://arxiv.org/pdf/2611.31292)
- Brunel University, [Wafer bin map classification with capsule networks (phân bố nhãn WM-811K)](https://bura.brunel.ac.uk/bitstream/2438/23723/5/FullText.pdf)
- Semiconductor Engineering, [Managing Wafer Retest](https://semiengineering.com/managing-wafer-retest) · [Geo-Spatial Outlier Detection](https://semiengineering.com/geo-spatial-outlier-detection)
- US Patent 11293970, [Advanced in-line part average testing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11293970) (khái niệm GDBN)
