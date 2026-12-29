---
title: "Xử lý lỗi máy gắn flip chip: lệch, nứt die, flux và non-wet"
date: 2026-12-18
tags: [flip chip, mounter, flux, non-wet, nứt die, troubleshooting]
summary: Sổ tay xử lý lỗi cho máy gắn flip chip - cách đọc kiểu lệch vị trí, khi nào nứt die là do ejector, kiểm lớp flux, tách non-wet do máy hay do substrate cong, các nhóm alarm, PM liên quan và checklist sau khi xử lý.
draft: false
---
Bài này đi sau bài [Flip Chip Mounter](/back-end/flip-chip-mounter/). Bài máy đã có bảng lỗi tóm tắt (lệch, nghiêng, nứt, thiếu và dư flux, mất die). Ở đây mình đi sâu hơn: **đọc triệu chứng thế nào để biết lỗi nằm ở cụm nào**, kiểm theo thứ tự nào, và những bẫy hay gặp khi xử lý. Phần phương pháp chung (an toàn, Is/Is-Not, đổi từng biến một) xem bài [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/).

Chưa có manual cho dòng máy này, nên bài dựa trên nguồn công khai (bài báo, bằng sáng chế, tài liệu của hãng vật liệu) và suy luận kỹ thuật. Các con số chỉ để minh họa.

![Những chỗ hay phát sinh lỗi trên máy gắn flip chip](t0-tong-quan.svg)

## 1. Trước khi đụng vào máy

**An toàn.** Đầu đặt và đầu nhặt chuyển động rất nhanh, wafer feeder có trục nâng, khay flux có dao gạt. Đầu đặt loại có gia nhiệt (thermo-compression) thì nóng. Dừng máy và làm LOTO trước khi đưa tay vào vùng chuyển động. Flux là hóa chất: đeo găng, không để dính da.

**Thu thập:**

- Lỗi phát hiện ở đâu: [Pre-AOI](/back-end/pre-aoi/) ngay sau máy gắn, hay sau reflow (Post-AOI, [X-ray](/back-end/x-ray/), test điện)? Lỗi chỉ thấy sau reflow có thể do máy gắn, cũng có thể do lò hoặc substrate.
- Lỗi ở **die nào trên substrate**, **vị trí nào trên wafer**: đánh dấu lên bản đồ. Đây là manh mối mạnh nhất.
- Wafer lot, substrate lot, lô flux, ngày mở flux.
- Gần đây có thay nozzle, kim đẩy, dao gạt, hiệu chuẩn camera, đổi recipe không?

**Tách lỗi:** máy (hiệu chuẩn, nozzle, kim, chân không), vật liệu (wafer, tape, substrate cong, flux), recipe (chiều cao đẩy, độ sâu nhúng, lực đặt), thao tác (nạp wafer sai hướng, flux để quá lâu).

## 2. Bảng tra nhanh

### 2.1 Chất lượng sản phẩm

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Lệch đều mọi die cùng hướng | Offset camera hoặc đầu đặt trôi | Đặt die thử lên tấm kính kiểm, đo | Hiệu chuẩn lại camera và offset | Kiểm bằng tấm kính theo lịch |
| Lệch ngẫu nhiên | Die trượt trên nozzle; flux trượt; rung | Xem nozzle mòn, bẩn; chân không lúc mang die | Thay, vệ sinh nozzle; kiểm chân không | Đổi nozzle theo số lần dùng |
| Lệch tăng dần theo vùng substrate | Substrate giãn; fiducial đọc sai; strip cong | So vị trí lỗi với vị trí fiducial | Dùng fiducial cục bộ; kiểm ánh sáng fiducial | Kiểm độ cong substrate khi nhận lô |
| Die nghiêng | Nozzle không phẳng; bàn không phẳng; bump không đều | Kiểm độ phẳng nozzle và bàn | Thay nozzle; cân lại bàn | Đo độ phẳng trong PM |
| Nứt, mẻ die | Kim đẩy cao hoặc nhanh quá; kim mòn; lực đặt lớn | Xem vị trí nứt: giữa die hay mép | Chỉnh đẩy, thay kim, giảm lực | Thay kim theo số lần dùng |
| Thiếu flux trên bump | Lớp flux mỏng; flux khô; dao gạt mòn | Đo độ dày lớp flux; xem tuổi flux | Đặt lại độ dày, thay flux, thay dao gạt | Ghi thời điểm mở flux |
| Non-wet sau reflow | Thiếu flux; substrate cong; die nghiêng; profile lò | Xem vị trí bump hở: góc hay ngẫu nhiên | Theo mục 3.4 | Theo dõi độ cong substrate |

### 2.2 Cơ khí, chân không, vision

| Triệu chứng | Nguyên nhân hay gặp | Kiểm tra theo thứ tự (nhanh → lâu) | Cách xử lý | Phòng ngừa |
|---|---|---|---|---|
| Nhặt không được die | Kim đẩy thấp; tape bám chặt; chân không yếu | Xem tape có bóc ra không khi đẩy | Tăng dần chiều cao đẩy; kiểm chân không | Đánh giá tape khi đổi loại |
| Die rơi khi mang | Nozzle bẩn, mòn; lọc chân không tắc | Đo chân không ở nozzle | Vệ sinh, thay nozzle và lọc | Vệ sinh nozzle hằng ca |
| Die dính lại trên nozzle sau khi đặt | Thổi nhả yếu; flux dính lên nozzle | Xem mặt nozzle | Kiểm thổi nhả; vệ sinh | Không để nozzle chạm flux |
| Camera không nhận die hoặc bump | Ánh sáng sai; ống kính bẩn; die khác loại | Xem ảnh lỗi trên màn hình | Lau ống kính; chỉnh đèn | Lưu ảnh mẫu đạt |
| Không đọc được [wafer map](/back-end/wafer-map/) | Sai định dạng, sai hướng wafer | So hướng notch và map | Nạp lại đúng hướng | Checklist khi nạp wafer |

## 3. Phân tích chi tiết

### 3.1 Đọc kiểu lệch vị trí

![Ba kiểu lệch vị trí](t1-lech-vi-tri.svg)

Đặt tất cả vị trí lỗi lên một sơ đồ substrate, rồi nhìn hình dạng:

- **Lệch đều, cùng hướng, cùng độ lớn:** gần như chắc chắn là hiệu chuẩn (offset giữa camera nhìn lên, camera nhìn xuống và đầu đặt). Kiểm bằng cách đặt die lên tấm kính chuẩn và đo.
- **Lệch ngẫu nhiên:** thứ gì đó không ổn định. Die xoay trên nozzle khi mang đi, flux làm die trượt khi đặt, rung máy, hoặc chân không chập chờn.
- **Lệch theo vùng, lớn dần ra mép:** substrate giãn hoặc co so với thiết kế, hoặc máy chỉ dùng fiducial toàn cục cho một strip dài. Dùng fiducial cục bộ cho từng unit nếu recipe cho phép.

!!! warning "Đừng chỉnh offset trong recipe để chữa lệch"
    Bù offset trong recipe làm số liệu đẹp lại cho model đang chạy nhưng giấu mất lỗi hiệu chuẩn. Model khác chạy trên cùng máy sẽ lệch tiếp. Hiệu chuẩn máy trước, recipe sau.

### 3.2 Nứt die và nhặt hụt: nhìn vào ejector

![Kim đẩy và băng](t2-ejector.svg)

Để nhặt die, kim đẩy từ dưới băng đẩy die lên, băng bóc dần khỏi mặt dưới die, rồi nozzle hút die đi. Một nghiên cứu về nhặt die rất mỏng chia lỗi thành ba kiểu: không nhặt được vì băng bóc chưa đủ, die bị nứt do kim đẩy, và die bên cạnh bị nứt do lực đẩy lan sang. Hai kiểu nứt xảy ra khi đẩy quá cao hoặc thời gian nhặt quá ngắn; nhặt hụt xảy ra khi đẩy chưa đủ cao. Ứng suất lên die phụ thuộc rất nhiều vào cách bố trí kim, và với die càng mỏng, càng lớn thì một kim đơn càng không đủ.

Cách khoanh vùng:

1. **Vị trí vết nứt.** Nứt từ tâm mặt sau die, ngay chỗ kim chạm: nghi ejector. Nứt hoặc mẻ ở mép die: nghi lúc dicing wafer hoặc va chạm khi đặt.
2. **Die bên cạnh có bị nứt không.** Có thì lực đẩy đang lan sang die lân cận.
3. **Kiểm kim.** Kim mòn, cong, đầu kim không còn tròn đều.
4. **Thử từng biến một:** hạ chiều cao đẩy từng bước nhỏ, tăng thời gian chờ băng bóc. Không đổi cùng lúc cả chiều cao, tốc độ và chân không.
5. **Băng.** Đổi lô hoặc loại băng dicing, hoặc wafer chiếu UV chưa đủ, đều làm băng bám chặt hơn.

!!! warning "Vết nứt nhỏ có thể không thấy ngay"
    Vết nứt mặt sau die có thể lọt qua AOI và chỉ lộ ra ở test điện hoặc sau reliability test. Khi nghi ejector, lấy mẫu die đã nhặt soi kính hiển vi mặt sau, đừng chỉ dựa vào AOI.

### 3.3 Lớp flux

![Thiếu, đủ và dư flux](t3-flux.svg)

Máy tạo một lớp flux có độ dày cố định trên khay bằng dao gạt, rồi nhúng bump vào lớp đó. Bump chỉ được nhúng một phần chiều cao. Lớp flux quyết định lượng flux mỗi bump mang theo.

Kiểm theo thứ tự:

1. **Tuổi flux:** flux để ngoài lâu bị khô, đặc lại. Ghi giờ mở và thay theo khuyến nghị của nhà cung cấp.
2. **Độ dày lớp flux:** đo bằng thước đo độ dày màng ướt hoặc dụng cụ máy cung cấp. Dao gạt mòn hay có vết khía tạo lớp không đều.
3. **Độ sâu và thời gian nhúng** trong recipe.
4. **Nhìn bump sau khi nhúng** (camera nhìn lên hoặc lấy die ra soi): flux có phủ đều mọi bump không, có bump nào khô không.

Dư flux cũng là lỗi: die có thể trượt khi đặt, cặn flux sau reflow nhiều, và ảnh hưởng tới việc underfill chảy vào khe.

### 3.4 Non-wet sau reflow: do máy gắn hay do substrate?

![Non-wet ở góc do substrate cong](t4-non-wet.svg)

Non-wet là bump không thấm ướt vào pad, để lại mối hở. Trước khi kết luận lỗi ở máy gắn, xem **vị trí** các bump hở:

| Vị trí bump hở | Hướng nghi ngờ |
|---|---|
| Tập trung ở góc và mép die lớn | Substrate hoặc package cong khi nóng, khe giữa bump và pad ở góc quá lớn |
| Một cạnh die | Die nghiêng: nozzle, bàn, lực đặt |
| Ngẫu nhiên, rải rác | Flux thiếu hoặc khô; pad bẩn, oxy hóa; bump không đều |
| Toàn bộ một số die | Die không được nhúng flux; profile lò |

Một bằng sáng chế về flux cho flip chip mô tả rằng khi mật độ bump và kích thước chip tăng, non-wet hay xuất hiện ở góc chip lớn vì bump nhỏ hơn và substrate cong nhiều hơn. Các bằng sáng chế về package cũng chỉ ra cong vênh trong quá trình nhiệt làm khoảng cách giữa pad của die và pad của substrate khác nhau theo vị trí. Nếu bump hở tập trung ở góc, xử lý ở máy gắn (thêm flux, tăng lực) thường không giải quyết được gốc; cần đo độ cong substrate theo nhiệt độ và làm việc với kỹ sư quy trình và nhà cung cấp substrate.

!!! warning "Tách lỗi máy gắn khỏi lỗi lò"
    Chạy một strip đã gắn qua Pre-AOI và chụp X-ray trước reflow: nếu die đúng chỗ và không nghiêng, phần lớn lỗi non-wet đến từ reflow hoặc substrate chứ không phải máy gắn.

## 4. Các nhóm alarm theo cụm (mô tả chung)

| Cụm | Biểu hiện | Hướng xử lý |
|---|---|---|
| Wafer feeder, ejector | Không tìm thấy die, nhặt hụt, đẩy quá hành trình | Kiểm wafer map, hướng wafer, kim, chiều cao đẩy |
| Đầu nhặt, lật | Chân không không đạt, die không có trên nozzle | Vệ sinh nozzle và lọc, kiểm nguồn chân không |
| Khay flux | Độ dày ngoài ngưỡng, hết flux, dao gạt lỗi | Châm hoặc thay flux, kiểm dao gạt |
| Vision | Không nhận die, bump, fiducial; lệch quá ngưỡng | Lau ống kính, kiểm đèn, xem ảnh lỗi |
| Đầu đặt | Lực đặt ngoài ngưỡng, va chạm | Kiểm cảm biến lực, chiều cao substrate |
| Băng tải, bàn | Substrate không đúng vị trí, chân không bàn yếu | Kiểm cảm biến, độ cong substrate, chân không |

## 5. Hiệu chuẩn và PM liên quan

| Việc | Liên quan lỗi | Gợi ý (tham khảo) | Dấu hiệu cần làm sớm |
|---|---|---|---|
| Hiệu chuẩn camera và offset đầu đặt bằng tấm kính chuẩn | Lệch đều | Định kỳ và sau va chạm, thay đầu | Lệch đều tăng dần |
| Kiểm độ phẳng nozzle và bàn | Nghiêng, non-wet một cạnh | Định kỳ | Die nghiêng cùng một hướng |
| Thay kim đẩy | Nứt die, nhặt hụt | Theo số lần dùng | Tỷ lệ nhặt hụt tăng |
| Vệ sinh nozzle, lọc chân không | Rơi die, lệch ngẫu nhiên | Hằng ca | Chân không đo được giảm |
| Thay dao gạt, vệ sinh khay flux | Thiếu, dư flux | Theo tình trạng | Lớp flux không đều |
| Kiểm cảm biến lực đầu đặt | Nứt, nghiêng | Định kỳ | Lực đo khác lực đặt |

## 6. Checklist sau khi xử lý

1. Đã trả mọi thông số thử về đúng bản đã duyệt, chỉ giữ thay đổi đã chứng minh?
2. Đã chạy die lên tấm kính kiểm và đo vị trí sau khi hiệu chuẩn?
3. Pre-AOI của strip đầu tiên đạt? Đã soi mặt sau vài die nếu nghi ejector?
4. Theo dõi Post-AOI, X-ray hoặc test điện của lot đầu sau reflow.
5. Ghi service report: kiểu lỗi (đều, ngẫu nhiên, theo vùng), vị trí, nguyên nhân, việc đã làm, số liệu trước và sau.

## Tài liệu tham khảo

- Hirota và cộng sự, EPTC 2019, [Ultrathin Die Pick-Up for 3D Chip Stacking](https://cir.nii.ac.jp/crid/1870302167634222208)
- USPTO, [Heat-assisted die ejection system (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12500111)
- Google Patents, [Die detachment apparatus for thin dice (US8470130)](https://patentimages.storage.googleapis.com/ee/e3/f5/fb512dd0829019/US8470130.pdf)
- USPTO, [Flux composition and techniques for use thereof (patent)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9808874)
- USPTO, [Integrated circuit package and method of producing (patent, cong vênh và lỗi hàn flip chip)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7652369)
- Chuang và Chen, Materials 2022, [Study on the Strip Warpage Issues Encountered in the Flip-Chip Process](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8745822/)
- Indium Corporation, [Understanding the Cause and Cure for NWO (Non-Wet Opens)](https://indium.com/blog/understanding-the-cause-and-cure-for-nwo-non-wet-opens.php)
