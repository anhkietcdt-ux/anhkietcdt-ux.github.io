---
title: "SiP Assembly bằng keo: bơm keo, gắn linh kiện thụ động, gắn die và sấy trên một line"
date: 2026-12-21
tags: [back-end, SiP, die attach, keo dẫn điện, ICA, pick-and-place, tape and reel, cure, AOI]
summary: Một line SiP lắp bằng keo đi qua bơm keo, gắn linh kiện thụ động từ tape and reel, bơm keo gắn die, kiểm tra trước khi gắn, gắn die từ wafer, sấy và kiểm tra sau sấy. Bài so sánh với cách lắp bằng hàn, đi qua từng công đoạn, các thông số chính (bond line thickness, fillet, die nghiêng, void, resin bleed-out) và các lỗi điển hình.
draft: false
---
**SiP** (System-in-Package) là một package chứa nhiều linh kiện: một hoặc vài die, kèm tụ, điện trở, cuộn cảm SMD và đôi khi cả linh kiện khác. Theo một sáng chế về SiP, quy trình lắp SiP khá phức tạp, nhất là khi cần nhiều linh kiện thụ động; có trường hợp **một SiP chứa tới khoảng 200 linh kiện thụ động**.

Có hai cách nối linh kiện và die lên substrate: **bằng hàn** (kem hàn, reflow) như line flip chip ở mục [Back-end Process](/back-end/), hoặc **bằng keo** (keo dẫn điện cho linh kiện, keo gắn die cho chip, rồi sấy). Bài này nói về line lắp bằng keo, chạy nối tiếp từ đầu tới cuối.

Trên [bản đồ quy trình](/back-end/#m-7-SIP), line này là module **7-SIP**, đặt riêng với line flip chip. Bài viết theo nguyên lý chung của loại line này, **không theo một hãng máy cụ thể**.

## 1. Lắp bằng hàn và lắp bằng keo

![Hai cách lắp: bằng hàn và bằng keo](s1-han-va-keo.svg)

| | Lắp bằng hàn | Lắp bằng keo |
|---|---|---|
| Vật liệu nối | Kem hàn, flux | Keo dẫn điện (cho linh kiện), keo gắn die |
| Bước tạo mối nối | Reflow, nhiệt độ trên điểm nóng chảy của hàn | Sấy (cure), thường ở nhiệt độ thấp hơn |
| Sau mối nối | Thường phải rửa flux | Không có flux, không cần rửa |
| Tự căn chỉnh | Có: hàn chảy kéo linh kiện về giữa pad | **Không**: linh kiện nằm đâu thì keo giữ đó |
| Mối nối | Kim loại, bền cơ học | Polymer có hạt kim loại, chịu va đập kém hơn |

**Keo dẫn điện đẳng hướng** (ICA, isotropic conductive adhesive) là hỗn hợp nhựa epoxy với hạt kim loại, thường là bạc. Nó dẫn điện theo mọi hướng như hàn. Theo một chương sách về ICA, lý do ban đầu người ta quan tâm tới keo dẫn điện là độc tính của hàn chì; các ưu điểm khác là:

- nhiệt độ xử lý thấp hơn (bài giới thiệu của cùng tác giả ghi ICA điển hình sấy ở khoảng 80–150 °C);
- không có flux, không cần rửa;
- quy trình đơn giản.

Một bài giới thiệu về ICA mô tả cách dùng phổ biến: keo được in qua stencil hoặc bơm bằng syringe lên pad, linh kiện SMD được đặt lên, rồi cả cụm được sấy. Một tạp chí ngành keo cũng lưu ý ICA dùng được cho linh kiện không chịu được nhiệt độ trên 200 °C.

Đổi lại, một bài phỏng vấn chuyên gia ngành keo nói rõ: nếu hàn đang dùng tốt thì thường không cần thay bằng keo dẫn điện. Mối hàn là mối nối kim loại, còn keo dẫn điện chịu va đập kém hơn (có thể cải thiện bằng keo mềm dẻo hơn).

## 2. Luồng một line SiP lắp bằng keo

![Luồng line SiP lắp bằng keo](s0-luong-line.svg)

| Bước | Công đoạn | Làm gì |
|---|---|---|
| 1 | Loader | Cấp strip substrate từ magazine |
| 2 | Dispense (nhiều máy) | Bơm keo dẫn điện lên pad của từng linh kiện thụ động |
| 3 | Passive Placement | Gắn linh kiện thụ động từ tape and reel vào keo còn ướt |
| 4 | Dispense | Bơm keo gắn die lên vị trí die |
| 5 | Pre-bond Inspection | Soi keo và linh kiện trước khi gắn die |
| 6 | Die Bonder | Lấy die từ wafer đã cắt, đặt lên keo |
| 7 | Cure | Sấy cho cả keo linh kiện và keo die đóng rắn |
| 8 | Post-cure Inspection | Soi vị trí die, linh kiện, keo tràn |
| 9 | Unloader | Xếp strip vào magazine, tách strip lỗi theo dữ liệu |

Thứ tự **linh kiện thụ động trước, die sau** là cách thường gặp: linh kiện thụ động gắn nhanh, ít rủi ro; die đắt hơn nhiều nên được gắn sau cùng lên strip đã qua kiểm tra. Một sáng chế về SiP cũng mô tả thứ tự gắn linh kiện thụ động lên pad rồi mới gắn die.

**Vì sao nhiều máy bơm nối tiếp:** mỗi strip có rất nhiều điểm keo (mỗi linh kiện hai điểm). Bơm từng điểm chậm hơn nhiều so với tốc độ gắn của máy pick-and-place. Chia việc bơm cho nhiều máy là cách cân nhịp để máy gắn không phải chờ.

## 3. Từng công đoạn

### 3.1 Bơm keo cho linh kiện thụ động

Máy bơm: xem [Advance Dispenser](/back-end/advance-dispenser/).

- Máy bơm đặt một chấm keo dẫn điện lên mỗi pad. **Lượng keo là thông số quan trọng nhất**:
  - Thiếu keo thì mối nối hở hoặc yếu.
  - Thừa keo thì keo tràn sang pad bên cạnh. Vì keo có hạt bạc, **keo tràn nối hai đầu linh kiện là ngắn mạch**.
- Van bơm không tiếp xúc (jet) cho tốc độ cao và chấm keo nhỏ. Nguyên lý, cách hiệu chuẩn khối lượng và các lỗi của máy bơm xem ở [Advance Dispenser](/back-end/advance-dispenser/).
- Keo dẫn điện có thời hạn sử dụng sau khi lấy khỏi tủ lạnh như các loại keo một thành phần khác; quản lý theo datasheet (xem mục [Material](/material/)).

![Linh kiện thụ động trên keo dẫn điện: đạt và ba lỗi thường gặp](s5-linh-kien-tren-keo.svg)

### 3.2 Gắn linh kiện thụ động từ tape and reel

Bài chi tiết: [Passive Placement](/back-end/passive-placement/).

- Linh kiện thụ động được cấp bằng **cuộn băng** (tape and reel): băng có các ô chứa linh kiện, được bộ cấp (feeder) kéo từng bước tới vị trí gắp. Mỗi cỡ băng cần đúng loại feeder.
- Đầu gắp (nozzle) hút linh kiện bằng chân không, camera đo vị trí linh kiện trên nozzle, máy bù lệch rồi đặt xuống keo.
- **Lực đặt phải kiểm soát được.** Ép mạnh thì keo bị đẩy tràn ra hai bên; ép nhẹ thì linh kiện không chạm đủ keo.
- **Không có tự căn chỉnh.** Với hàn, khi reflow hàn chảy kéo linh kiện về giữa pad (xem [Flip Chip Mounter](/back-end/flip-chip-mounter/)). Với keo, linh kiện được đặt ở đâu thì sau khi sấy nằm ở đó. Vì vậy độ chính xác đặt của line keo đòi hỏi cao hơn line hàn.
- Vật tư theo dõi ở công đoạn này: cuộn linh kiện (đúng mã, đúng hướng), nozzle (mòn, tắc), feeder (bước kéo, lò xo, nắp băng).

### 3.3 Bơm keo gắn die

Keo gắn die (die attach epoxy) có thể là loại dẫn điện (có bạc) hoặc không dẫn điện, tùy die có cần nối đất mặt sau hay tản nhiệt không. Keo được bơm thành một mẫu hình trên vị trí die.

![Các kiểu bơm keo gắn die](s4-kieu-bom.svg)

Theo một sáng chế về đế đỡ die, keo gắn die thường được bơm thành **chấm hoặc đường theo mẫu định trước**, để die bám chắc, không có void và có **fillet** (gờ keo) vừa đủ quanh mép die. Khi die ép xuống, keo lan ra; mẫu bơm được chọn sao cho keo lan kín dưới die và đẩy khí ra ngoài mép, không nhốt lại ở giữa.

### 3.4 Kiểm tra trước khi gắn die

Bài chi tiết: [Pre-bond Inspection](/back-end/pre-bond-inspection/).

Đây là trạm kiểm tra rẻ nhất trên line, vì **lúc này chưa gắn die đắt tiền**. Những gì nên bắt ở đây:

- Linh kiện thụ động thiếu, lệch, xoay, ngược hướng.
- Keo die thiếu, thừa, sai vị trí, sai hình.
- Keo dẫn điện tràn nối hai pad.

Strip có lỗi ở trạm này có thể được đánh dấu để máy gắn die bỏ qua unit đó, tránh phí die tốt.

### 3.5 Gắn die

Bài chi tiết: [Die Bonder](/back-end/die-bonder/).

- Máy gắn die lấy die từ **wafer đã cắt dán trên tape và khung**: kim đẩy (ejector) đẩy die từ dưới tape lên, collet hút die từ trên. Máy chỉ lấy die đạt theo **wafer map** (xem [Wafer Bumping](/back-end/bumping/) về wafer map).
- Die được ép xuống lớp keo với **lực và thời gian** theo recipe. Thông số này quyết định **bond line thickness** (BLT, độ dày lớp keo dưới die) và fillet.
- Die nhỏ và mỏng dễ nứt khi tách khỏi tape hoặc khi ép. Lực ejector, chiều cao kim, lực ép là các thông số cần kiểm soát khi đổi loại wafer.

![Mặt cắt die attach: đạt và die nghiêng](s2-mat-cat-die-attach.svg)

### 3.6 Sấy (cure)

Lò sấy: xem [Epoxy Cure Oven](/back-end/epoxy-cure-oven/).

- Lò sấy làm cả keo linh kiện lẫn keo die đóng rắn cùng một lần. Có thể là **lò inline** (sấy nhanh, snap cure) hoặc **lò batch** đặt ngoài line.
- Profile sấy theo datasheet của keo. Thiếu nhiệt hoặc thiếu thời gian thì keo chưa đóng rắn hết: bám yếu, dễ bong ở các bước sau. Cách kiểm soát lò và đo nhiệt độ thật trên strip giống bài [Epoxy Cure Oven](/back-end/epoxy-cure-oven/).
- **Resin bleed-out** thường xảy ra lúc này. Một sáng chế mô tả: nhiệt và áp lực khi sấy làm nhựa trong keo chảy loang ra khỏi vùng gắn die, lan sang các vùng cần nối điện sau này.

![Void dưới die và resin bleed-out](s3-void-bleed.svg)

### 3.7 Kiểm tra sau sấy

Bài chi tiết: [Post-cure Inspection](/back-end/post-cure-inspection/).

Đo vị trí die (X, Y, góc xoay), độ nghiêng, fillet, keo tràn, linh kiện thụ động có xê dịch trong lúc sấy không. Void dưới die không thấy được bằng camera; muốn đánh giá phải dùng [X-ray](/back-end/x-ray/) hoặc [CSAM](/back-end/csam/) theo mẫu.

## 4. Các thông số và lỗi chính

| Thông số / lỗi | Vì sao quan trọng | Nguyên nhân thường gặp |
|---|---|---|
| **Bond line thickness** | Quá mỏng thì bám yếu; quá dày thì keo sấy lâu hơn, mối nối yếu dần theo thời gian, tản nhiệt kém | Lượng keo, lực ép die, mẫu bơm |
| **Die nghiêng** | Lớp keo dày mỏng không đều, ứng suất không đều, ảnh hưởng các bước phía sau | Keo bơm lệch tâm, collet không phẳng, lực ép không đều |
| **Void dưới die** | Theo một sáng chế, void làm giảm độ bám và cản truyền nhiệt từ die xuống đế | Mẫu bơm nhốt khí, keo có bọt, keo đã quá thời gian sử dụng |
| **Fillet** | Fillet liền quanh mép là dấu hiệu keo đã lan kín; quá cao thì keo leo lên mặt die | Lượng keo, lực ép |
| **Resin bleed-out** | Nhựa loang làm bẩn pad cần nối điện ở bước sau | Bề mặt substrate (ví dụ sau khi xử lý plasma), loại keo, nhiệt khi sấy |
| **Keo dẫn điện tràn** | Ngắn mạch giữa hai đầu linh kiện | Thừa keo, ép linh kiện quá mạnh |
| **Linh kiện lệch** | Không có tự căn chỉnh nên lệch là giữ nguyên | Độ chính xác đặt, nozzle mòn, linh kiện trôi trên keo trước khi sấy |

Hai ghi chú từ tài liệu công khai:

- Theo một sáng chế về xử lý bề mặt, **resin bleed còn nặng hơn khi substrate được xử lý plasma** oxy hoặc argon trước khi bơm keo. Vì vậy thay đổi ở bước làm sạch bề mặt có thể làm lỗi bleed xuất hiện ở bước die attach.
- Một tài liệu kỹ thuật về keo bạc cho biết **nguyên nhân chính xác của resin bleed chưa rõ ràng**: lỗi thay đổi theo lô và có thể liên quan tới độ xốp bề mặt substrate. Lỗi này cũng **khó nhìn thấy nếu không dùng nguồn sáng có lọc** dưới kính hiển vi.

## 5. Vật tư và facility

| Nhóm | Cần chuẩn bị |
|---|---|
| Keo | Keo dẫn điện, keo gắn die: thường bảo quản lạnh hoặc đông, rã đông và có thời gian sử dụng; cách quản lý giống [Underfill epoxy](/material/underfill-epoxy/) |
| Linh kiện thụ động | Cuộn tape and reel đúng mã, đúng hướng; quản lý cuộn dở |
| Wafer | Wafer đã cắt trên tape và khung, kèm wafer map; bảo quản khô hoặc trong tủ N2 |
| Thay theo chu kỳ | Nozzle gắp linh kiện, collet và kim đẩy của máy gắn die, kim hoặc chi tiết van bơm, feeder |
| Facility | CDA khô sạch cho van bơm và đầu gắp; chân không ổn định; lò sấy có hút khí thải, có thể dùng N2 |

Xem thêm [Bản đồ vật tư và facility theo từng công đoạn](/material/ban-do-vat-tu/).

## 6. Ghi chú cho FSE

- **Lỗi ở trạm kiểm tra sau sấy thường bắt đầu từ trạm bơm.** Khi thấy die nghiêng, void hay keo tràn tăng, xem dữ liệu khối lượng keo và ảnh của trạm kiểm tra trước khi gắn die, trước khi chỉnh máy gắn die.
- **Cân nhịp line là chuyện của cả line.** Một máy bơm chậm lại (lượng keo tăng, van bẩn) có thể làm máy gắn phía sau chờ, dù máy gắn không lỗi gì. Theo dõi thời gian chu kỳ của từng máy, không chỉ của máy chậm nhất.
- **Dữ liệu từng unit đi theo strip.** Unit bị đánh dấu lỗi ở trạm trước phải được máy sau bỏ qua. Lỗi giao tiếp dữ liệu (bad mark, map) giữa các máy là nguyên nhân gắn die vào unit hỏng.
- **Đổi lô keo hoặc đổi cách làm sạch bề mặt là thay đổi quy trình**, phải đánh giá lại fillet, bleed, BLT, không chỉ chạy thử vài strip.

!!! note "Đọc thêm"
    - [Advance Dispenser](/back-end/advance-dispenser/) – máy bơm keo jet và hiệu chuẩn khối lượng
    - [Flip Chip Mounter](/back-end/flip-chip-mounter/) – gắn die theo cách hàn, so sánh với gắn bằng keo
    - [Epoxy Cure Oven](/back-end/epoxy-cure-oven/) – sấy đóng rắn keo
    - [Underfill epoxy: từ tủ đông -40 °C tới lò cure](/material/underfill-epoxy/)

## Tài liệu tham khảo

- USPTO, [Pre-molded active IC of passive components to miniaturize system in package (US 2018/0331004)](https://patents.justia.com/patent/20180331004) (độ phức tạp của SiP, số lượng linh kiện thụ động)
- USPTO, [Molded silicon on passive package (US 12165956)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12165956) (gắn linh kiện thụ động rồi gắn die)
- J. E. Morris, Woodhead Publishing (2011), [Isotropic conductive adhesives in electronics (chương sách)](https://indico.desy.de/event/37277/contributions/134805/attachments/79140/102908/3-s2.0-B9781845695767500040-main.pdf)
- J. E. Morris, International Journal of Microelectronic Packaging (1998), [giới thiệu về keo dẫn điện đẳng hướng](https://web.cecs.pdx.edu/~jmorris/Research%20%26%20Publications/Electrically%20Conductive%20Adhesives/Int%20J%20Microelectronics%20Packaging%201%20(1998)%20159%20ICA%20Introduction.pdf) (in hoặc bơm lên pad, đặt linh kiện rồi sấy; sấy khoảng 80–150 °C)
- Adhesives & Sealants Industry, [Electrically Conductive Adhesives](https://www.adhesivesmag.com/articles/84628-electrically-conductive-adhesives-1)
- Design World (07/2008), [Are you sweating over solder](https://www.designworldonline.com/?p=2267) (khi nào không cần thay hàn, keo dẫn điện chịu va đập kém hơn)
- USPTO, [Semiconductor device having x-shaped die support member (US 5424576)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5424576) (mẫu bơm keo die, fillet)
- USPTO, [Semiconductor die collet and method (US 7790507)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7790507) (bond line quá dày, không đều, void)
- USPTO, [Die attach method and integrated circuit device (US 5904504)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5904504) (kiểm soát lượng keo, void làm giảm bám dính và truyền nhiệt)
- USPTO, [Die attach methods and semiconductor devices (US 11296015)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11296015) (ví dụ dải bond line, die nghiêng)
- USPTO, [Method of controlling the spread of an adhesive on a circuitized organic substrate (US 6524654)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6524654) (resin bleed khi sấy)
- USPTO, [Treatment solution for reducing adhesive resin bleed (US 6432182)](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6432182) (bleed nặng hơn sau xử lý plasma)
- TJ Green Associates, [Silver Epoxy Turns Black after an Oxygen Plasma Clean prior to Wire Bonding](https://files.constantcontact.com/3adc6538201/6542b5a8-f2c2-4f5b-95d3-61a143f40275.pdf) (nguyên nhân bleed, cách quan sát)
