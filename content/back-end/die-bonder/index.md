---
title: "Die Bonder – tách die khỏi tape, gắp, căn chỉnh và ép xuống keo"
date: 2026-12-21
tags: [back-end, SiP, die attach, die bonder, ejector, collet, wafer map, bond line thickness]
summary: Máy gắn die trong line SiP lắp bằng keo lấy die từ wafer đã cắt, tách die khỏi dicing tape, gắp bằng collet, căn chỉnh bằng camera và ép xuống lớp keo. Bài đi qua chu kỳ, cấu tạo, các cách tách die (kim đẩy, nhiều tầng, không kim), vì sao die mỏng dễ nứt, các thông số ép, lỗi thường gặp và bảo dưỡng.
draft: false
---
**Die bonder** là máy gắn chip (die) lên substrate. Trong [line SiP lắp bằng keo](/back-end/sip-die-attach/), máy này đứng sau trạm [Pre-bond Inspection](/back-end/pre-bond-inspection/): keo gắn die đã được bơm, linh kiện thụ động đã nằm trên keo, giờ tới lượt die. Đây thường là bước đắt nhất line, vì die là thứ đắt nhất trong package.

Khác với [Flip Chip Mounter](/back-end/flip-chip-mounter/) (lật die, nhúng flux, hàn bằng reflow), máy ở đây **đặt die ngửa mặt lên keo** rồi để lò sấy đóng rắn keo. Bài viết theo nguyên lý chung, **không theo một hãng máy cụ thể**.

## 1. Chu kỳ máy

![Chu kỳ gắn một die](d0-chu-ky.svg)

Một sáng chế về dụng cụ gắp die mô tả bối cảnh: die được cấp trên **băng mang**, thường chính là [dicing tape](/material/vat-tu-cat-tach/) đã giữ wafer khi cắt. Máy gắn die lấy từng die khỏi băng rồi gắn lên substrate hoặc lên một die khác. Trong máy, **bộ đẩy die (ejector)** đẩy die từ dưới băng lên về phía đầu gắp, rồi đầu gắp lấy die đi.

Chu kỳ đầy đủ:

1. **Chọn die** theo **[wafer map](/back-end/wafer-map/)**: chỉ lấy die đạt ở bước test wafer.
2. **Tách die:** ejector đẩy die lên trong khi băng bên dưới bị hút chân không giữ lại, để băng bóc dần khỏi mặt sau die.
3. **Gắp:** collet (đầu gắp) hút die.
4. **Căn chỉnh:** camera đo vị trí và góc của die, camera khác đo vị trí gắn trên strip; máy bù lệch.
5. **Ép xuống keo** với lực và thời gian theo recipe.

## 2. Cấu tạo

| Bộ phận | Làm gì | Hay hỏng gì |
|---|---|---|
| Bàn wafer | Giữ khung wafer, có thể căng băng để die tách nhau | Băng căng không đều, khung kẹt |
| Ejector | Đẩy die từ dưới lên, hút băng xuống | Kim mòn, cong, gãy; nắp ejector bẩn |
| Collet | Hút giữ die khi gắp và khi ép | Mặt collet mòn, không phẳng, dính keo |
| Đầu gắn (bond head) | Đưa die tới vị trí, ép với lực đặt trước | Lực lệch hiệu chuẩn, độ phẳng đầu gắn |
| Camera | Đọc wafer, đo die, đọc fiducial strip | Bẩn, lệch hiệu chuẩn |
| Băng tải, bàn giữ strip | Giữ strip phẳng khi gắn | Strip cong, chân không yếu |

## 3. Tách die khỏi tape

![Các cách tách die khỏi tape](d1-tach-die.svg)

Đây là bước dễ làm hỏng die nhất. Theo một sáng chế về bộ tách die:

- Cách truyền thống dùng **kim đẩy** (needle ejector): kim đẩy die lên, phần băng xung quanh bị hút chân không kéo xuống. Băng bị kéo căng tạo hiệu ứng bóc ở mặt tiếp xúc giữa băng và die.
- **Khi die mỏng đi, năng lượng bóc giảm**, và các kim tạo ứng suất, hiệu ứng bóc không đều trên die mỏng. Vì vậy dùng kim đẩy với die ngày càng mỏng làm khó tách die hơn và tăng rủi ro hỏng.

Một sáng chế khác về máy gắn die nói rõ: **khi die được [mài mỏng](/back-end/back-grinding/), độ cứng của die giảm mạnh so với lực bám của dicing tape**. Nếu giữa die và băng có lớp keo dán die (die attach film), lực bám giữa băng và lớp keo đó có thể còn lớn hơn, vì lớp keo cũng bị cắt khi dicing và bám chặt vào băng.

Vì thế có nhiều kiểu ejector:

| Kiểu | Nguyên lý | Hợp với |
|---|---|---|
| Kim đẩy | Một hoặc nhiều kim đẩy die lên | Die nhỏ, dày vừa |
| Đẩy nhiều tầng | Các khối đẩy lần lượt từ ngoài vào trong, bóc băng từ mép | Die mỏng, lớn |
| Không kim | Hút giữ băng và die trên nắp ejector, collet giữ die, tách bằng khí hoặc chân không | Die rất mỏng |

Khi đổi loại wafer (đổi độ dày die, đổi loại tape), các thông số tách die phải được đánh giá lại: chiều cao đẩy, tốc độ đẩy, thời gian chờ, chân không.

## 4. Ép die xuống keo

Thông số ép quyết định **bond line thickness** (BLT, độ dày lớp keo dưới die), **fillet** (gờ keo quanh die) và **độ nghiêng** của die:

- **Lực và thời gian ép:** lực lớn làm lớp keo mỏng và fillet to; lực nhỏ làm lớp keo dày, có thể chưa lan kín.
- **Độ phẳng của collet và đầu gắn:** collet mòn hoặc nghiêng làm die nghiêng, lớp keo dày một bên mỏng một bên.
- **Lượng và mẫu keo:** đến từ máy bơm phía trước (xem [Advance Dispenser](/back-end/advance-dispenser/)).

Theo một sáng chế về collet, nếu lớp keo quá dày thì keo có thể đóng rắn chậm hoặc không hết, mối nối yếu dần theo thời gian và tản nhiệt kém. Lớp keo không đều cũng gây ra các vấn đề tương tự. Một trong những vấn đề nguy hiểm nhất của keo phân bố không đều là tạo ra **void** giữa die và đế.

## 5. Lỗi thường gặp

| Lỗi | Nguyên nhân thường gặp | Kiểm tra |
|---|---|---|
| Die nứt, mẻ khi gắp | Đẩy quá cao hoặc quá nhanh; kim mòn, cong; die mỏng mà dùng kiểu ejector không hợp | Kim và nắp ejector; thông số đẩy; soi mặt sau die |
| Không gắp được die | Chân không collet yếu, băng bám quá chặt, tách chưa hết | Chân không, mặt collet, thời gian chờ |
| Gắn die xấu theo wafer map | Wafer map sai hoặc lệch gốc toạ độ | Đối chiếu die đầu tiên với map, điểm tham chiếu trên wafer |
| Gắn die vào unit đã bị đánh dấu lỗi | Không nhận dữ liệu bad mark từ trạm trước | Giao tiếp dữ liệu giữa các máy |
| Die lệch, xoay | Hiệu chuẩn camera và đầu gắn lệch, fiducial mờ | Chạy hiệu chuẩn, đo mẫu kiểm |
| Die nghiêng | Collet mòn hoặc không phẳng, keo lệch tâm | Độ phẳng collet, ảnh keo ở trạm pre-bond |
| Keo dính lên collet, mặt die | Ép quá sâu, keo quá nhiều | Lực, chiều cao ép; lượng keo |

## 6. Bảo dưỡng

- **Collet:** thay theo số lần gắp hoặc khi mặt collet mòn; collet là chi tiết tiêu hao.
- **Kim và nắp ejector:** kiểm tra đầu kim, thay khi mòn, vệ sinh nắp; kim lệch tâm làm die nứt.
- **Hiệu chuẩn:** lực ép, độ phẳng đầu gắn, camera, theo lịch của hãng.
- **Vệ sinh bàn wafer** và đường đi của khung wafer.

!!! warning "An toàn"
    Khi thay kim ejector hoặc collet, đưa máy về chế độ bảo dưỡng và khóa nguồn động lực theo quy trình LOTO của máy. Kim ejector rất nhọn và mảnh, cầm bằng nhíp.

!!! note "Đọc thêm"
    - [SiP Assembly bằng keo](/back-end/sip-die-attach/) – tổng quan line
    - [Pre-bond Inspection](/back-end/pre-bond-inspection/) · [Post-cure Inspection](/back-end/post-cure-inspection/)
    - [Flip Chip Mounter](/back-end/flip-chip-mounter/) – gắn die theo cách lật và hàn
    - [Wafer Bumping](/back-end/bumping/) – wafer map và die đạt/loại

## Tài liệu tham khảo

- USPTO, [Tool for picking a planar object from a supply station (US 9373530)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9373530) (die trên băng mang, ejector, đầu gắp)
- USPTO, [Heat-assisted die ejection system (US 12500111)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12500111) (kim đẩy và die mỏng)
- USPTO, [Die bonder, pickup method, and pickup device (US 8561664)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8561664) (độ cứng die mỏng so với lực bám của tape)
- USPTO, [Device for thin die detachment and pick-up (US 8141612)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8141612)
- USPTO, [Detaching a die from an adhesive tape by air ejection (US 11764098)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11764098) (ejector không kim)
- USPTO, [Die bonder and bonding method (US 8727202)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8727202) (đẩy nhiều tầng, điểm bắt đầu bóc)
- USPTO, [Semiconductor die collet and method (US 7790507)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7790507) (bond line, void)
- Archives of Metallurgy and Materials / BazTech, [Thin and Rectangular Die Bond Pick-Up Mechanism to Reduce Cracking](https://yadda.icm.edu.pl/baztech/element/bwmeta1.element.baztech-a5b7484a-4f23-43ac-bad9-973dd7b86022/c/Thin_and_Rectangular_Die.pdf)
