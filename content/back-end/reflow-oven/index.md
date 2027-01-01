---
title: "Reflow Oven – lò hàn và profile nhiệt cho flip chip"
date: 2026-12-15
tags: [reflow, profile nhiệt, TAL, N2, flip chip, recipe, cong vênh]
summary: Lò reflow làm gì, cấu tạo lò đối lưu nhiều vùng, bốn vùng của profile, cách đo profile, recipe chi tiết, cong vênh substrate và các lỗi hàn hay gặp.
draft: false
---
Sau [Pre-AOI](/back-end/pre-aoi/), die vẫn chỉ được flux giữ tạm trên substrate. **Lò reflow** nung nóng cả strip theo một đường nhiệt độ – thời gian đã tính trước (*profile*). Bump chảy lỏng, ướt pad, kéo die về giữa rồi đông lại thành mối hàn. Mọi die trên strip được hàn cùng một lúc, nên cách làm này gọi là *mass reflow*.

![Vị trí lò reflow trong line](h0-vi-tri-line.svg)

Lò reflow trông đơn giản: một đường hầm nóng có băng tải chạy qua. Thực tế, chất lượng mối hàn phụ thuộc vào việc nhiệt độ **trên sản phẩm** có đi đúng profile không. Mà nhiệt độ trên sản phẩm lại khác xa số cài trên màn hình lò.

Bài này lấy một dòng **lò reflow đối lưu nhiều vùng, có nitơ, dùng cho đóng gói bán dẫn** làm tham chiếu (giấu tên). Nguyên lý chung giống lò trên line SMT.

## 1. Profile nhiệt: lò làm gì trong một chu kỳ?

![Profile nhiệt](h1-profile.svg)

Strip đi qua lò trên băng tải, lần lượt qua các vùng có nhiệt độ cài khác nhau. Nhiệt độ của strip theo thời gian chia thành bốn vùng:

1. **Preheat (gia nhiệt):** đưa strip từ nhiệt độ phòng lên khoảng 150 °C với tốc độ tăng nhiệt vừa phải. Tăng quá nhanh gây sốc nhiệt cho die và substrate, làm dung môi trong flux sôi bắn.
2. **Soak (ngâm nhiệt):** giữ trong khoảng 150–200 °C để nhiệt độ cân bằng giữa các vùng của strip và để flux hoạt hóa, tẩy lớp oxit trên bump và pad.
3. **Reflow:** vượt nhiệt độ nóng chảy của hàn (liquidus), lên tới đỉnh rồi hạ xuống. Thời gian nằm trên liquidus gọi là **TAL**. Đây là lúc hàn ướt pad, die tự căn chỉnh và lớp liên kim (IMC) hình thành.
4. **Cooling (làm nguội):** hạ nhiệt có kiểm soát để mối hàn đông đặc với cấu trúc tốt mà không gây ứng suất quá lớn.

Hàn không chì SAC305 nóng chảy trong khoảng 217–220 °C; các bảng profile theo J-STD-020 lấy mốc liquidus 217 °C. Một nguồn tham khảo SMT đưa ra đỉnh khoảng 235–250 °C và TAL khoảng 45–90 giây cho SAC305 (cùng nguồn gọi 60–90 giây là khoảng đẹp). Profile thật cho flip chip phải lấy theo khuyến cáo của nhà sản xuất [vật liệu hàn, flux](/material/kem-han-flux/) và giới hạn chịu nhiệt của die, substrate.

!!! note "Thông số profile ảnh hưởng thẳng tới mối hàn flip chip"
    Một nghiên cứu về die bump trụ đồng phủ SAC305 trên FCCSP đã thay đổi tốc độ tăng nhiệt, thời gian soak và TAL, rồi xem ảnh hưởng tới rỗ khí bằng mặt cắt và [X-ray](/back-end/x-ray/). Mục tiêu là tìm khoảng khuyến nghị cho từng thông số với đúng loại bump đó. Bài học cho hiện trường: profile cho flip chip cần được xác nhận riêng, không chép nguyên từ line SMT.

## 2. Cấu tạo lò

![Cấu tạo lò reflow](h2-cau-tao.svg)

| Cụm | Vai trò | FSE cần để ý |
|---|---|---|
| Vùng gia nhiệt trên/dưới | Thổi khí nóng lên strip, mỗi vùng một nhiệt độ cài | Điện trở yếu, cảm biến nhiệt trôi, vùng không đạt nhiệt cài |
| Quạt đối lưu | Quyết định tốc độ truyền nhiệt | Quạt mòn, rung, tốc độ thay đổi làm profile đổi theo |
| Vùng làm nguội | Hạ nhiệt có kiểm soát | Flux ngưng tụ, nhỏ giọt xuống sản phẩm |
| Băng tải | Đưa strip qua lò với tốc độ cố định | Tốc độ trôi, xích cạnh lệch song song, đỡ giữa võng |
| Hệ thống nitơ | Giữ nồng độ O₂ thấp | Rò khí ở cửa vào/ra, cảm biến O₂ trôi |
| Thu hồi flux | Lọc hơi flux ra khỏi buồng | Đầy cặn, tắc, làm bẩn buồng và sản phẩm |
| Bộ điều khiển | Giữ nhiệt độ vùng, ghi dữ liệu, báo động | Ngưỡng báo động đặt quá rộng |

**Các dòng lò khác nhau ở đâu?**

- **Số vùng và chiều dài lò:** nhiều vùng hơn cho phép tạo profile chính xác hơn và chạy băng tải nhanh hơn.
- **Không khí hay nitơ:** đóng gói bán dẫn hay dùng nitơ, nhất là với bump trụ đồng và pitch nhỏ, vì đồng rất dễ oxy hóa.
- **Cách giữ strip phẳng:** một số lò cho đóng gói có thêm cơ cấu hút hoặc đỡ để chống cong vênh substrate mỏng.
- **Lò có buồng chân không:** thêm một bước hút chân không khi hàn đang lỏng để giảm rỗ khí, dùng cho sản phẩm yêu cầu cao.

## 3. Những điều làm nên một profile tốt

### 3.1 Nhiệt độ cài không phải nhiệt độ sản phẩm

Profile trên strip được quyết định bởi ba thứ: **nhiệt độ cài từng vùng, tốc độ băng tải và tốc độ đối lưu**. Băng tải chậm thì strip ở lâu trong mỗi vùng, nhiệt độ strip tiến sát nhiệt độ cài hơn. Băng tải nhanh thì ngược lại.

Strip nặng nhiệt (substrate dày, nhiều lớp đồng, carrier kim loại) nóng chậm hơn strip nhẹ. Vì vậy cùng một recipe lò cho ra profile khác nhau trên hai sản phẩm khác nhau. Đổi sản phẩm, đổi carrier hay đổi mật độ strip trên băng tải đều phải đo lại profile.

### 3.2 Đo profile

![Đo profile](h3-do-profile.svg)

Profile được đo bằng một **strip mẫu** gắn thermocouple ở những điểm quan trọng, chạy qua lò cùng một bộ ghi nhiệt đặt trong hộp cách nhiệt. Một số điểm cần lưu ý:

- **Vị trí đặt đầu đo:** tốt nhất là chỗ mối hàn thật hình thành, giữa pad và chân linh kiện. Với flip chip là dưới die, sát bump. Nên có điểm ở giữa strip, ở mép, ở góc, và ở vùng nặng nhiệt nhất và nhẹ nhiệt nhất.
- **Cách gắn:** keo nhiệt độ cao, băng dính chịu nhiệt, hàn nhiệt độ cao hoặc gắn cơ khí. Đầu đo bong ra là profile sai mà không ai biết.
- **Đọc kết quả:** so tốc độ tăng nhiệt, thời gian soak, TAL, đỉnh, tốc độ hạ nhiệt với cửa sổ quy trình. Chênh lệch nhiệt độ (ΔT) giữa các điểm đo cho biết strip có được nung đều không.

Một cách tóm tắt profile thành một con số là **PWI** (Process Window Index). Mỗi thông số (đỉnh, TAL, tốc độ tăng nhiệt…) được quy đổi theo phần trăm của cửa sổ quy trình, với tâm cửa sổ là 0 và hai mép là ±99%; PWI là giá trị xấu nhất trong các thông số đó. PWI từ 100% trở lên nghĩa là profile đã ra ngoài giới hạn. PWI càng thấp thì profile càng có dư địa.

IPC có hai tài liệu chuyên cho việc này. IPC-7530 hướng dẫn đo profile trên sản phẩm. IPC-7801 thì kiểm tra chính cái lò: đo ban đầu và định kỳ bằng một board chuẩn (golden board), có mục về thiết kế board chuẩn, cách gắn thermocouple và tính độ lặp lại của lò; tiêu chuẩn này nói rõ không dùng để lập profile cho sản phẩm.

### 3.3 Nitơ và nồng độ oxy

Oxy làm bump và pad bị oxy hóa khi nóng, cản trở hàn ướt. Lò cho đóng gói thường chạy nitơ và theo dõi nồng độ O₂ bằng ppm. Một số con số đã công bố:

- Một bằng sáng chế về hệ thống phủ flux, reflow và rửa cho đóng gói nêu nồng độ oxy thấp, **dưới 50 ppm**, là điều kiện quan trọng để reflow thành công, vì oxy hóa làm giảm độ tin cậy mối hàn.
- Một bằng sáng chế khác về quy trình reflow nêu ví dụ ngưỡng **40 ppm** trước khi bắt đầu hàn.
- Một công bố kỹ thuật năm 2026 đề xuất thổi thêm nitơ vào **vùng làm nguội** để giữ O₂ thấp (không nêu con số), nhằm giảm lỗi head-in-pillow ở linh kiện bị cong.

Ngưỡng O₂ cụ thể cho sản phẩm do quy trình và vật liệu quyết định.

### 3.4 Cong vênh substrate

![Cong vênh substrate](h4-cong-venh.svg)

Substrate mỏng cong theo nhiệt độ. Khi hàn đang lỏng, nếu substrate cong, bump ở mép die có thể không chạm pad, gây hở mối hàn, hoặc chạm muộn khi flux đã cạn, gây lỗi head-in-pillow (hai khối hàn chạm nhau nhưng không hòa vào nhau). Die cũng có thể đông lại ở tư thế nghiêng.

Cách giảm: giữ strip phẳng bằng carrier hoặc cơ cấu hút, giảm tốc độ tăng nhiệt và ΔT, bảo quản substrate theo đúng yêu cầu độ ẩm (substrate ngậm ẩm dễ phồng, tách lớp khi gặp nhiệt độ reflow).

## 4. Recipe lò

Recipe lò lưu cài đặt cho **một tổ hợp sản phẩm + carrier + vật liệu hàn/flux**. Recipe được xác nhận bằng profile đo trên strip mẫu, không phải bằng số cài.

![Các nhóm thông số trong recipe](h5-man-hinh-recipe.svg)

### 4.1 Nhiệt độ vùng và tốc độ băng tải

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nhiệt độ cài từng vùng (trên/dưới) | Bắt đầu từ recipe của sản phẩm tương tự, chỉnh theo profile đo được | Vùng trên và dưới có thể khác nhau để bù vật nặng nhiệt ở một mặt |
| Tốc độ băng tải | Theo năng suất cần và chiều dài lò | Đổi tốc độ băng tải làm đổi toàn bộ profile |
| Thời gian ổn định khi đổi recipe | Chờ đến khi tất cả vùng ổn định | Chạy hàng khi lò chưa ổn định là lỗi hay gặp sau khi đổi model |

### 4.2 Đối lưu

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ quạt / áp đối lưu | Theo khuyến cáo của hãng lò | Đối lưu quá mạnh có thể làm die nhỏ, nhẹ bị xê dịch khi flux chưa giữ chắc |
| Cân bằng trên/dưới | Cân bằng | Lệch nhiều làm strip cong |

### 4.3 Khí quyển

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Nitơ | Bật cho flip chip | Kiểm tra lưu lượng và áp nguồn nitơ |
| Giới hạn O₂ | Theo quy trình; ví dụ trong sáng chế: dưới 50 ppm, hoặc chờ dưới 40 ppm mới bắt đầu hàn | Báo động khi vượt ngưỡng; ghi lại theo strip |
| Rèm khí cửa vào/ra | Bật | Mở cửa bảo dưỡng xong phải chờ O₂ về ngưỡng |

### 4.4 Băng tải và cách đặt sản phẩm

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Độ rộng ray | Theo strip hoặc carrier | Hẹp quá làm strip cong, rộng quá làm strip rơi |
| Đỡ giữa | Bật cho strip mỏng, dài | Chỗ đỡ là chỗ tiếp xúc nhiệt, có thể làm lệch nhiệt cục bộ |
| Khoảng cách giữa các strip | Đều nhau | Strip dồn sát nhau làm tải nhiệt thay đổi, profile thay đổi |

### 4.5 Cửa sổ profile

| Thông số | Điểm khởi đầu tham khảo | Lưu ý thực tế |
|---|---|---|
| Tốc độ tăng nhiệt | Theo bảng dưới hoặc khuyến cáo vật liệu | Quá nhanh gây sốc nhiệt, flux bắn |
| Thời gian soak | Theo khuyến cáo flux | Soak quá dài làm flux cạn trước khi hàn chảy |
| TAL | Theo khuyến cáo vật liệu hàn | Ngắn quá: ướt kém. Dài quá: IMC dày, substrate chịu nhiệt lâu |
| Nhiệt độ đỉnh | Dưới giới hạn chịu nhiệt của die và substrate | Đo ở điểm nóng nhất và lạnh nhất trên strip |
| Tốc độ hạ nhiệt | Có kiểm soát | Quá nhanh gây ứng suất, cong, nứt |
| ΔT trên strip | Càng nhỏ càng tốt | ΔT lớn nghĩa là có chỗ thiếu nhiệt hoặc quá nhiệt |

### Giới hạn mẫu từ tiêu chuẩn đã công bố

Bảng dưới là profile **phân loại** không chì theo IPC/JEDEC J-STD-020, được trích lại trong tài liệu của nhiều nhà sản xuất linh kiện. Đây là giới hạn dùng để kiểm tra linh kiện chịu được reflow, tức **ranh giới không được vượt**, không phải profile mục tiêu cho sản xuất. Tài liệu của một nhà sản xuất linh kiện khuyến nghị người dùng giữ nhiệt độ đỉnh thấp hơn nhiệt độ phân loại.

| Hạng mục | Không chì (Pb-free) |
|---|---|
| Preheat: nhiệt độ thấp nhất – cao nhất | 150 °C – 200 °C |
| Thời gian preheat | 60–120 giây |
| Tốc độ tăng nhiệt trung bình (từ Tsmax tới đỉnh) | tối đa 3 °C/giây |
| Nhiệt độ liquidus (TL) | 217 °C |
| Thời gian trên TL | 60–150 giây |
| Tốc độ hạ nhiệt (từ đỉnh tới TL) | tối đa 6 °C/giây |
| Thời gian từ 25 °C tới đỉnh | tối đa 8 phút |

!!! note "Quản lý recipe (gợi ý)"
    - Đặt tên recipe theo *sản phẩm – carrier – vật liệu hàn/flux*.
    - Mỗi recipe gắn với một profile đo được, có ngày đo và strip mẫu đã dùng.
    - Đo lại profile định kỳ và sau mỗi lần bảo dưỡng lớn, thay quạt, thay điện trở, đổi tốc độ băng tải.
    - Không sửa nhiệt độ cài vì "thấy lỗi hàn" mà không đo lại profile.
    - Lưu số liệu theo dõi hằng ngày (nhiệt độ vùng, tốc độ băng tải, O₂) để thấy lò trôi dần.

## 5. Bảo dưỡng những chỗ hay gây lỗi

!!! warning "An toàn khi mở lò"
    Hạ nhiệt và chờ lò nguội theo hướng dẫn của hãng, ngắt nguồn và khóa thẻ (LOTO) trước khi mở buồng, vệ sinh quạt hay thay lọc. Cặn flux và bề mặt buồng có thể còn nóng; không bypass công tắc cửa để quan sát lúc lò đang chạy.

| Bộ phận | Dấu hiệu cần xử lý | Hướng xử lý |
|---|---|---|
| Hệ thống thu hồi flux | Cặn flux đọng trong buồng, nhỏ giọt ở vùng nguội | Vệ sinh, thay lọc theo lịch; tăng tần suất khi đổi sang flux nhiều chất rắn |
| Quạt đối lưu | Profile thay đổi dù nhiệt độ cài không đổi, tiếng ồn lạ | Kiểm tra vòng bi, cánh quạt, tốc độ quạt |
| Băng tải | Tốc độ trôi, strip kẹt hoặc lệch | Hiệu chuẩn tốc độ, kiểm tra độ song song của ray |
| Cảm biến O₂ | Số đọc nhảy hoặc không đổi bất thường | Hiệu chuẩn theo lịch của hãng |
| Strip mẫu, thermocouple | Kết quả profile dao động lớn giữa các lần đo | Kiểm tra đầu đo bong, dây hỏng, thay strip mẫu đã qua nhiều chu kỳ |

## 6. Lỗi thường gặp và nguyên nhân

![Lỗi sau reflow](h6-loi.svg)

| Lỗi | Dấu hiệu | Nguyên nhân hay gặp | Hướng xử lý |
|---|---|---|---|
| Hở, không ướt (non-wet) | Bump không bám pad, phát hiện bằng X-ray hoặc test điện | TAL hoặc đỉnh thấp, O₂ cao, flux thiếu, pad bẩn, substrate cong | Đo lại profile, kiểm tra O₂, kiểm tra flux ở máy gắn |
| Head-in-pillow | Bump và hàn trên pad chạm nhưng không hòa | Cong vênh, flux cạn do soak dài, oxy hóa | Giảm soak, giữ strip phẳng, giảm O₂ |
| Bắc cầu | Hai bump dính nhau | Lệch vị trí lớn, die bị ép xuống, hàn quá nhiều | Kiểm tra Pre-AOI, lực đặt, lượng hàn |
| Rỗ khí (void) | Lỗ trong mối hàn trên X-ray | Flux bay hơi không thoát hết, profile tăng nhiệt quá nhanh | Chỉnh soak, cân nhắc lò chân không |
| Die nghiêng, lệch sau lò | [Post-AOI](/back-end/post-aoi/) báo nghiêng hoặc lệch | Cong vênh, đối lưu quá mạnh, lệch lớn từ trước lò | So dữ liệu Pre-AOI và Post-AOI |
| Cặn flux | Cặn quanh die, ảnh hưởng underfill | Lượng flux lớn, profile không đủ để flux bay hơi; theo một sáng chế, hơi ẩm trong khí lò làm polymer của flux no-clean liên kết ngang, khó phân hủy khi nung nên để lại cặn | Kiểm tra lượng flux, profile, khâu deflux |

!!! warning "Trước khi sửa profile"
    Lỗi hàn thấy sau lò chưa chắc do lò. Hãy loại trừ ba thứ trước: profile đo được có còn trong cửa sổ không, nồng độ O₂ lúc chạy lô đó bao nhiêu, và dữ liệu Pre-AOI của lô đó có bất thường không. Sửa nhiệt độ lò để bù cho lỗi ở máy gắn sẽ làm hỏng cửa sổ quy trình cho các lô sau.

!!! note "Xử lý sự cố"
    Khoanh vùng lỗi do lò hay công đoạn trước, kiểm thermocouple trước khi sửa profile, tìm vùng thiếu nitơ, cặn flux ở vùng nguội: [Xử lý lỗi lò reflow](/ghi-chep/xu-ly-loi-reflow-oven/).

    Nguồn nitơ: độ tinh khiết quy ra ppm O₂, khí chai và máy tạo N2, cảm biến O₂ đọc sai: [Facility: nitơ và khí nén sạch khô (CDA) cho line back-end](/material/n2-cda/).

## Tài liệu tham khảo

- IPC, [IPC-7530B: Guidelines for Temperature Profiling for Mass Soldering Processes (mục lục)](https://www.ipc.org/TOC/IPC-7530B-TOC.pdf)
- IPC, [IPC-7801: Reflow Oven Process Control Standard (trang xem trước)](https://webstore.ansi.org/preview-pages/IPC/preview_IPC+7801-2015.pdf)
- Infineon, [Recommended Reflow (theo J-STD-020D.1)](https://community.infineon.com:443/t5/Knowledge-Base-Articles/Recommended-Reflow-for-Cypress-Parts-Information/ta-p/248767)
- Nexperia, [Reflow soldering và nhiệt độ phân loại theo J-STD-020F](https://assets.nexperia.com/documents/other-type/REFLOW_BG-BD-1.pdf)
- JLCPCB, [Reflow Soldering: Everything You Need to Know](https://jlcpcb.com/blog/reflow-soldering) (vùng profile, đỉnh và TAL cho SAC305)
- Journal of Materials Science: Materials in Electronics 34(3), 2023 (Universiti Malaya), [Optimization of reflow profile for copper pillar with SAC305 solder cap FCCSP](https://eprints.um.edu.my/39145/)
- I-Connect007, [How to Profile a PCB](https://iconnect007.com//article/52182/how-to-profile-a-pcb/52185/smt) (tốc độ băng tải, vị trí đặt thermocouple)
- Wikipedia, [Thermal profiling](https://en.wikipedia.org/wiki/Thermal_profiling) (Process Window Index)
- USPTO, [System and method for flux coat, reflow and clean (US 9694436)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9694436) (O₂ dưới 50 ppm)
- USPTO, [Reflow process and tool (US 9373603)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9373603) (ví dụ ngưỡng 40 ppm)
- USPTO, [Minimizing flux residue by controlling amount of moisture during reflow (US 6409070)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6409070) (hơi ẩm làm flux no-clean liên kết ngang, để lại cặn)
- Technical Disclosure Commons (07/2026), [Reducing HIP Joints by Limiting O2 ppm in Cooling Zones of SMT Reflow Oven by Adding N2 Flow and Control](https://www.tdcommons.org/dpubs_series/10886)
- IPC Workshop on Head-in-Pillow Defects (2010), [Introduction to Head-in-Pillow Defects](https://www.electronics.org/system/files/technical_resource/E6%26S05_01.pdf) (cong vênh, flux cạn, oxy hóa, vai trò của nitơ)
