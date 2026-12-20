---
title: "Lỗi chập chờn: cách săn một lỗi không chịu lặp lại"
date: 2026-12-21
tags: [troubleshooting, FSE, lỗi chập chờn, No Fault Found, PLC, đầu nối, cáp]
summary: Khi lỗi xuất hiện rồi biến mất, kỹ sư tới thì máy chạy bình thường - cách nghĩ và cách làm để săn lỗi chập chờn - ghi nhật ký cho lộ quy luật, kích lỗi có kiểm soát, đặt bẫy bắt đúng lúc lỗi xảy ra, hoán đổi chéo để khoanh vùng, và chạy theo dõi bao lâu thì mới được nói "đã hết".
draft: false
---
Loại cuộc gọi khó chịu nhất với FSE: "máy thỉnh thoảng báo lỗi, reset là chạy lại". Tới nơi, máy chạy bình thường cả buổi. Người ta dễ ghi "không tìm thấy lỗi" rồi về, và vài hôm sau cuộc gọi lặp lại.

Trong ngành bảo trì, hiện tượng này có tên là **No Fault Found** (không tìm thấy lỗi). Các nghiên cứu về nó xếp lỗi chập chờn vào loại khó chẩn đoán nhất và coi đây là một trong những nguyên nhân chính dẫn tới kết quả "không tìm thấy lỗi". Một bài hội nghị còn đề nghị gọi đúng tên là **"Fault NOT Found"** (chưa tìm thấy lỗi): lỗi đã thật sự xảy ra, chỉ là chưa được chẩn đoán ra.

Bài này nối tiếp hai bài nền: [Quy trình xử lý sự cố](/ghi-chep/quy-trinh-xu-ly-su-co/) (khung 7 bước) và [Troubleshooting cơ bản](/ghi-chep/troubleshooting-co-ban/) (nhìn máy theo từng lớp). Phần ở đây dành cho lúc bước "thử giả thuyết" bế tắc vì lỗi không chịu hiện ra.

## 1. Cách nghĩ: lỗi chập chờn là lỗi có điều kiện

Lỗi chập chờn hiếm khi thật sự ngẫu nhiên. Nó chỉ xuất hiện khi đủ một **tổ hợp điều kiện**: máy đã nóng, trục chạy tới một vị trí nhất định, máy bên cạnh vừa khởi động, ca đêm với độ ẩm cao. Việc của FSE là **tìm ra tổ hợp đó**, chứ không phải đứng chờ lỗi.

Có ba hướng làm, thường đi song song:

1. **Ghi lại** mỗi lần lỗi xảy ra để quy luật tự lộ ra (mục 2).
2. **Kích** cho lỗi xuất hiện bằng cách tạo điều kiện nghi ngờ một cách có kiểm soát (mục 3).
3. **Đặt bẫy** để thiết bị ghi lại đúng lúc lỗi xảy ra, khi mình không đứng đó (mục 4).

Khi đã có nghi vấn thì **hoán đổi chéo** để khoanh vùng (mục 5), rồi **theo dõi đủ lâu** mới kết luận (mục 6).

![Sáu nhóm nguyên nhân hay gây lỗi chập chờn](c0-cay-nguyen-nhan.svg)

| Nhóm | Dấu hiệu gợi ý | Kiểm tra trước |
|---|---|---|
| Tiếp xúc | Lỗi khi máy rung, khi có người chạm vào tủ, sau khi tháo lắp | Đầu nối, cầu đấu, đầu cos; dấu ăn mòn, lỏng |
| Cáp chuyển động | Lỗi ở một vị trí trục, một hướng chạy, hoặc ở tốc độ cao | Cáp trong xích kéo: vùng uốn, điểm kẹp, đầu nối phía trục chạy |
| Nhiệt | Lỗi sau vài giờ chạy, vào giờ nóng trong ngày, khi cửa tủ đóng lâu | Quạt và lọc tủ điện, nhiệt độ trong tủ, linh kiện gần nguồn nhiệt |
| Điện, nhiễu | Lỗi trùng lúc thiết bị công suất lớn bật, nhiều van cùng bật | Tiếp đất, điện áp nguồn 24 V khi tải đỉnh, lớp chống nhiễu của cáp |
| Thời gian, phần mềm | Lỗi sau N giờ chạy liên tục, chỉ ở tốc độ cao, báo quá thời gian | Thời gian chờ đặt sát giới hạn, xung tín hiệu quá ngắn, ổ cứng, bộ nhớ |
| Môi trường, con người | Lỗi theo ca, sau vệ sinh máy, sau PM, sau đổi model | Thao tác khác nhau giữa các ca, vật tư, việc vừa làm trên máy |

## 2. Ghi lại: biến "chập chờn" thành "có quy luật"

Một lần lỗi gần như không nói lên gì. Năm đến mười lần lỗi được ghi đầy đủ thường đủ để thấy quy luật. Đưa cho người vận hành một mẫu ghi nhanh, hoặc xuất lịch sử alarm của máy:

| Cột | Vì sao cần |
|---|---|
| Thời điểm (ngày, giờ), ca | Thấy lỗi dồn theo giờ trong ngày hay theo ca |
| Alarm, máy đang ở bước nào của chu kỳ | Khoanh lỗi vào một cơ cấu hoặc một bước |
| Model, recipe, lot vật tư | Tách lỗi máy khỏi lỗi vật tư, recipe |
| Vị trí trục, lane, đầu, trạm | Lỗi ở một vị trí thường là cáp hoặc cơ khí |
| Nhiệt độ, độ ẩm (nếu có) | Lỗi nhiệt, lỗi do ẩm |
| Máy xung quanh đang làm gì | Nhiễu từ thiết bị khác, sụt áp chung |
| Đã làm gì thì hết lỗi | "Reset là hết" khác "phải tắt nguồn mới hết", khác "lắc cáp là hết" |

![Ghi mỗi lần lỗi lên trục thời gian](c1-nhat-ky-su-kien.svg)

Đặt các lần lỗi lên cùng một trục với biến nghi ngờ: giờ trong ngày, nhiệt độ, vị trí trục, số chu kỳ từ lúc khởi động. Khi các điểm dồn vào một vùng, giả thuyết gần như tự hiện ra.

!!! warning "Đừng xóa bằng chứng"
    Chụp màn hình alarm, xuất log, ghi lại tình trạng đầu nối **trước khi** reset, tắt nguồn hay rút cắm lại. Rút ra cắm lại một đầu nối có thể làm lỗi tiếp xúc biến mất vài tuần: máy chạy lại, nhưng nguyên nhân vẫn còn và mình mất luôn dấu vết.

## 3. Kích lỗi xuất hiện, có kiểm soát

Khi đã có nghi vấn, tạo đúng điều kiện đó trong lúc theo dõi tín hiệu: màn hình I/O của máy, đèn đầu vào, đồng hồ đo.

| Nghi | Cách kích | Lưu ý an toàn |
|---|---|---|
| Tiếp xúc, cáp | Lắc nhẹ từng đoạn cáp, gõ nhẹ vào đầu nối trong khi nhìn tín hiệu. Lỗi hiện ra khi gõ vào vùng nào thì nghi mối hàn nứt, đường mạch gãy hoặc đầu nối chập chờn ở vùng đó | Chỉ làm ở mạch tín hiệu điện áp thấp; trục đứng yên, cơ cấu đã khóa theo quy trình LOTO của nhà máy; không đưa tay vào vùng chuyển động |
| Nhiệt | Làm ấm nhẹ một vùng bằng máy thổi khí nóng ở mức thấp, hoặc xịt lạnh từng linh kiện. Lỗi xuất hiện hay biến mất khi làm lạnh một linh kiện thì linh kiện đó nhạy nhiệt | Ở site thường chỉ dùng để khoanh tới mức bo hoặc module rồi thay theo hướng dẫn hãng; cẩn thận đọng sương và tĩnh điện; tuân theo quy định hóa chất của nhà máy |
| Tải, sụt áp | Chạy chu kỳ khô liên tục ở tốc độ tối đa, bật nhiều cơ cấu cùng lúc, đo điện áp nguồn 24 V ngay tại thiết bị cuối | Chỉ dùng chế độ chạy khô mà máy cho phép, không có sản phẩm thật |
| Thời gian | Chạy dài, đếm số chu kỳ tới lúc lỗi | Ghi lại số chu kỳ, thời gian từ lúc khởi động |

!!! warning "Không vô hiệu hóa khóa liên động để chạy thử"
    Muốn quan sát bên trong khi máy chạy thì dùng chế độ bảo trì của máy (tốc độ thấp, có người giữ nút cho phép) theo quy định của hãng và nhà máy. Một lỗi chập chờn không đáng để đánh đổi an toàn.

## 4. Đặt bẫy: để thiết bị đứng chờ thay mình

Không ai đứng nhìn tám tiếng được. Hãy để thiết bị ghi lại đúng lúc lỗi xảy ra:

- **Oscilloscope ở chế độ bắt một lần** (single trigger) trên tín hiệu nghi ngờ, rồi để đó. Một số lỗi chỉ xuất hiện khi máy để yên và đã ổn định nhiệt, người cầm que đo đứng cạnh có khi làm thay đổi điều kiện.
- **Đồng hồ đo có chức năng ghi min/max** đặt ở nguồn 24 V hoặc tín hiệu analog để bắt sụt áp ngắn.
- **Bộ đếm và bit chốt trong PLC**: đếm số lần cảm biến lên xuống, chốt lại khi có cạnh. Việc sửa chương trình PLC của máy khách phải được hãng và khách cho phép; nếu không, dùng chức năng giám sát, trace có sẵn, hoặc đề nghị hãng thêm.
- **Quay video dài bằng điện thoại** vùng cơ khí nghi ngờ, đối chiếu với thời điểm alarm.

![PLC bỏ sót xung ngắn hơn chu kỳ quét](c2-plc-bo-sot-xung.svg)

Một bẫy hay bị bỏ qua: **xung tín hiệu ngắn hơn chu kỳ quét của PLC**. PLC đọc đầu vào theo từng vòng quét. Một xung bật lên rồi tắt đi giữa hai lần đọc thì chương trình không bao giờ thấy, dù đèn đầu vào có nháy. Tài liệu hướng dẫn PLC thường nêu tín hiệu cần giữ ít nhất bằng thời gian trễ của đầu vào cộng một chu kỳ quét. Các đầu vào kiểu chốt hay bắt xung (latch, pulse catch) giữ lại xung nhanh trong một vòng quét để chương trình kịp đọc.

Ở hiện trường, dấu hiệu là: cảm biến tốt, đèn đầu vào có nháy, nhưng máy thỉnh thoảng báo "không thấy vật", nhất là khi tăng tốc độ. Đừng thay cảm biến ngay; xem tốc độ vật đi qua, thời gian đáp ứng của cảm biến và cách đầu vào được cấu hình.

## 5. Khoanh vùng bằng hoán đổi chéo

![Hoán đổi chéo hai linh kiện giống nhau](c3-hoan-doi-cheo.svg)

Khi có hai thứ giống hệt nhau (hai lane, hai đầu, hai cảm biến cùng mã, hai bo cùng loại), đổi chéo chúng cho nhau:

- **Lỗi đi theo linh kiện** sang vị trí mới: linh kiện hỏng.
- **Lỗi ở lại vị trí cũ**: nghi dây, đầu nối, kênh I/O hoặc cơ khí của vị trí đó.

Với một đường tín hiệu dài (cảm biến, cáp, cầu đấu trung gian, đầu nối, bo I/O), **chia đôi**: đo hoặc cắm tạm ở điểm giữa, xem lỗi nằm ở nửa nào, rồi chia tiếp.

Nguyên tắc:

- Đổi **một thứ** mỗi lần, ghi lại đã đổi gì, lúc nào.
- Linh kiện cùng mã nhưng cấu hình khác (địa chỉ, thông số, firmware) thì phải đặt lại cho đúng sau khi đổi.
- Dán nhãn "nghi lỗi chập chờn" lên linh kiện tháo ra. Đừng để nó lẫn lại vào kho phụ tùng tốt.

!!! warning "Sai lầm hay gặp: thay hàng loạt"
    Thay cùng lúc cảm biến, cáp và bo cho "chắc ăn". Lỗi có thể hết, nhưng không ai biết vì sao. Lần sau lỗi quay lại thì không còn manh mối nào, còn kho phụ tùng thì lẫn hàng tốt hàng xấu.

## 6. Bao lâu thì được nói "đã hết"?

Đây là câu hỏi hay bị trả lời theo cảm giác: "chạy hai tiếng không thấy lỗi nữa". Với lỗi vốn chỉ xuất hiện vài giờ một lần, hai tiếng không lỗi chưa nói lên gì.

Thống kê có một quy tắc đơn giản gọi là **quy tắc 3**: nếu một sự kiện không xảy ra lần nào trong n lần thử, thì với độ tin cậy 95%, tần suất thật của nó nhỏ hơn 3/n. Áp vào chuyện theo dõi máy, cách hiểu gần đúng là: muốn khá chắc tần suất lỗi đã thấp hơn trước, phải chạy **khoảng gấp ba lần khoảng cách trung bình giữa hai lần lỗi** mà không lỗi lại.

![Thời gian theo dõi theo quy tắc 3](c4-quy-tac-3.svg)

| Trước khi sửa, lỗi khoảng | Theo dõi tối thiểu, không lỗi |
|---|---|
| 2 giờ một lần | khoảng 6 giờ |
| 8 giờ một lần | khoảng 1 ngày |
| 1 ngày một lần | khoảng 3 ngày |
| 3 ngày một lần | khoảng 9 ngày |

Hai lưu ý:

- Đây là ước lượng thô, giả định lỗi xảy ra ngẫu nhiên đều theo thời gian. Nếu lỗi gắn với một điều kiện (giờ nóng, một model, một ca), thời gian theo dõi phải **bao gồm điều kiện đó**, nếu không thì có chạy lâu cũng không chứng minh được gì.
- Với lỗi vài ngày một lần, thống nhất trước với khách: để ticket ở trạng thái theo dõi, ai ghi nhận, báo lại khi nào. Đừng đóng ticket sau một buổi.

## 7. Cáp và đầu nối: nơi lỗi chập chờn hay ẩn nhất

![Những điểm hay gãy của cáp trong xích kéo](c5-cap-xich-keo.svg)

**Cáp chuyển động.** Cáp đi trong xích kéo bị uốn đi uốn lại hàng triệu lần. Theo tài liệu về cáp chịu uốn, cáp thường chỉ chịu được khoảng 50.000 chu kỳ, còn cáp chuyên dùng cho chuyển động có thể chịu từ một đến ba triệu chu kỳ. Một hãng cáp nêu dạng hỏng phổ biến nhất là dây dẫn hoặc lớp chống nhiễu gãy ở vùng uốn, ngoài ra còn mỏi ở chỗ đầu cáp được kẹp cố định. Lõi đồng gãy ngầm bên trong vỏ cáp nên nhìn bên ngoài không thấy gì: tín hiệu chỉ mất khi cáp cong tới một góc nhất định, tức là khi trục chạy tới một vị trí nhất định.

Cách kiểm tra:

- Đối chiếu nhật ký lỗi với vị trí trục.
- Cho trục đứng yên an toàn, đo thông mạch hoặc theo dõi tín hiệu trong khi uốn nhẹ từng đoạn cáp, nhất là vùng uốn và hai đầu.
- Xem cáp có đúng loại chịu uốn không, bán kính uốn có quá nhỏ không, dây buộc có siết quá chặt trong xích không.
- Lớp chống nhiễu bị gãy thì lỗi không còn là mất tín hiệu mà là nhiễu: encoder đếm sai, truyền thông lỗi lác đác.

**Đầu nối.** Rung động hoặc nhiệt độ thay đổi tạo ra những dịch chuyển rất nhỏ giữa hai mặt tiếp xúc. Lâu dần, lớp oxit hình thành và điện trở tiếp xúc trở nên không ổn định; hiện tượng này gọi là **ăn mòn do vi chuyển động** (fretting corrosion). Theo các nghiên cứu về đầu nối, tiếp điểm mạ thiếc đặc biệt dễ bị, và mỡ tiếp điểm chuyên dụng thường giúp ngăn lỗi này. Ở hiện trường: tìm đầu nối ở gần nguồn rung (motor, bơm, cơ cấu va đập), xem chân tiếp xúc có vết xỉn, mòn không. Thay đầu nối hoặc dùng đúng vật tư hãng chỉ định thay vì chỉ cắm lại.

## 8. Báo cáo và đóng ticket

- Không viết "No fault found". Viết rõ: **chưa tìm ra nguyên nhân**, điều kiện đã thử, dữ liệu đã thu, giả thuyết còn lại, kế hoạch theo dõi.
- Nếu đã thay linh kiện: ghi là **linh kiện nghi ngờ**, kèm thời gian theo dõi theo mục 6. Chỉ ghi "đã khắc phục" khi qua được thời gian đó.
- Giữ lại linh kiện tháo ra để gửi hãng phân tích nếu cần, kèm nhật ký lỗi.
- Ghi những gì đã loại trừ. Lần sau lỗi quay lại, người đến sau không phải làm lại từ đầu.

## 9. Checklist bỏ túi

1. Chụp alarm, xuất log, ghi tình trạng đầu nối trước khi reset hay đụng vào gì.
2. Lập nhật ký: thời điểm, ca, bước chu kỳ, model, vị trí trục, nhiệt độ, máy xung quanh, cách hết lỗi.
3. Đặt các lần lỗi lên cùng trục với biến nghi ngờ, tìm chỗ chúng dồn lại.
4. Kích lỗi có kiểm soát: lắc cáp, gõ đầu nối, làm ấm hoặc làm lạnh, chạy tải đỉnh. Luôn an toàn trước.
5. Đặt bẫy: oscilloscope bắt một lần, đồng hồ ghi min/max, bộ đếm và bit chốt, video.
6. Nhớ khả năng xung ngắn hơn chu kỳ quét của PLC.
7. Hoán đổi chéo, chia đôi; mỗi lần một thay đổi; dán nhãn linh kiện nghi ngờ.
8. Theo dõi khoảng gấp ba khoảng cách trung bình giữa hai lần lỗi, có bao gồm điều kiện gây lỗi.
9. Báo cáo "chưa tìm ra", không báo "không có lỗi".

!!! note "Đọc thêm"
    - [Quy trình xử lý sự cố cho FSE](/ghi-chep/quy-trinh-xu-ly-su-co/)
    - [Troubleshooting cơ bản: nhìn máy theo từng lớp](/ghi-chep/troubleshooting-co-ban/)
    - [Xử lý lỗi hệ vận chuyển](/ghi-chep/xu-ly-loi-van-chuyen/)

## Tài liệu tham khảo

- S. Khan và cộng sự (Coventry University), [Bài báo về lỗi chập chờn và No Fault Found (PDF)](https://pure.coventry.ac.uk/ws/files/4037892/khan2013comb.pdf) (lỗi chập chờn là nguyên nhân chính của No Fault Found)
- S. Khan, P. Phillips, C. Hockley, I. Jennions, [No Fault Found events in maintenance engineering Part 2: Root causes, technical developments and future research](https://core.ac.uk/download/228146155.pdf), Reliability Engineering and System Safety
- Wikipedia, [No fault found](https://en.wikipedia.org/wiki/No_fault_found)
- J.W.C. Baker, G.M. Huby (HUMS 2019), [No Fault Found or More Correctly, Fault NOT Found; its Causes, its Cost and its Correction (PDF)](https://humsconference.com.au/Papers2019/Peer_Reviewed/HUMS2019_Baker.pdf)
- PLC Tutor (Đại học Coimbra lưu trữ), [PLC Tutor: thời gian trễ đầu vào và chu kỳ quét](https://home.isr.uc.pt/~lino/AIR/Arquivo/PLC_Tutor/whatmeans.htm)
- Rockwell Automation, [Configure a latch input](https://www.rockwellautomation.com/en-gb/docs/factorytalk-design-workbench/1-01-00/ftdw-help-ditamap/i-o-condifurations/embedded-i-o/turn-on-latch-inputs.html)
- Applied EE Notebook, [Thermal & Intermittent Faults](https://applied-ee.github.io/ee-notebook/docs/retro-legacy/testing-and-troubleshooting/thermal-and-intermittent-faults/)
- MicroCare, [How does freeze spray work for identifying faults?](https://www.microcare.com/Resources/Resource-Center/FAQs/How-does-freeze-spray-work-for-identifying-faults)
- Wikipedia, [Rule of three (statistics)](https://en.wikipedia.org/wiki/Rule_of_three_(statistics))
- Wikipedia, [Flexible cable](https://en.wikipedia.org/wiki/Flexible_cable) (cáp thường và cáp chịu uốn)
- W. L. Gore & Associates, [Ghi chú kỹ thuật về nguyên nhân hỏng của cáp chịu uốn](https://www.gore.com/node/4396/)
- IEICE Transactions, [Tóm tắt các bài của M. Antler về fretting ở tiếp điểm đầu nối](https://global.ieice.org/en_transactions/Author/a_name=Morton%20ANTLER)
- Sandia National Laboratories, [MIL-L-87177 and CLT:X-10 lubricants improve electrical connector fretting corrosion behavior (PDF)](https://www.osti.gov/servlets/purl/13968)
