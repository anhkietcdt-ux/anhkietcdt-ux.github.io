# Quy tắc chung cho các lượt chạy đêm (0h–8h)

File này là nguồn quy tắc chung cho 3 lượt chạy đêm. Prompt của mỗi lượt chỉ nói lượt đó làm phần nào. Người dùng (Chris) có thể sửa file này; khi prompt và file này khác nhau thì làm theo prompt.

| Lượt | Giờ (VN) | Làm gì |
|---|---|---|
| Đêm 1 | 00:17 | (A) Viết 1 bài mới theo hàng đợi `night/bai-cho-viet.yaml` |
| Đêm 2 | 02:47 | (B1) Review bài mới nhất chưa review → (D) một cải tiến giao diện → (B2) review một bài cũ |
| Đêm 3 | 05:17 | (C) Việc quản trị theo thứ → (B2) thêm nếu còn hạn mức → (R) báo cáo sáng gửi Chris |

Mỗi lượt chạy trên cloud, KHÔNG có quyền vào máy tính hay thư mục manual của người dùng; chỉ dùng repo và nguồn công khai. Viết và trả lời bằng tiếng Việt.

## 1. Repo và cách làm việc

- Repo `anhkietcdt-ux/anhkietcdt-ux.github.io` (GitHub Pages, https://anhkietcdt-ux.github.io). Nếu chưa có trong phiên: add_repo (access "push"), clone vào `/home/claude/anhkietcdt-ux.github.io` theo hướng dẫn tool trả về, `git fetch --depth=50 origin main`. Đọc `CLAUDE.md` và làm theo.
- `git pull --rebase origin main` trước khi bắt đầu và trước mỗi lần push.
- Cài: `pip install --break-system-packages -r requirements.txt`; Playwright để chụp màn hình.
- Cấu trúc: bài ở `content/<nhóm>/<slug>/index.md`, hình SVG cùng thư mục. Nhóm và tên hiển thị:
  - `back-end` = Back-end Process (nhánh tự sinh theo module trong `process.yaml`)
  - `material` = Material (vật tư tiêu hao và facility theo công đoạn)
  - `ghi-chep` = Kỹ năng thực chiến
  - `chat-luong` = Chất lượng & Sản xuất
  - `kinh-te` = Kinh tế & MBA
- `paths.yaml`: luồng đọc (nhánh và thứ tự bài) của material, ghi-chep, chat-luong, kinh-te; khối "Bắt đầu từ đâu?" ở trang chủ. Nhánh chưa có bài thì tự ẩn.
- `assets/style.css` CSS chung; `assets/fx.js` animation; `illus.py` bộ vẽ minh họa; `lifecycle.yaml` trang /vong-doi/; `books.yaml` trang /tu-sach/.
- Quy ước tên: tên máy, công đoạn, module, chặng vòng đời viết tiếng Anh; mô tả tiếng Việt. Menu: Back-end Process, Material, Kỹ năng thực chiến, Chất lượng & Sản xuất, Kinh tế & MBA, Vòng đời chip, Hành trình khám phá, Tủ sách, Đôi nét về bản thân; "Chủ đề" ở footer. Không đổi tên menu, tên mục đã chốt.
- Trước mỗi lần build: `rm -f content/back-end/buffer/h-smema.svg` nếu có.
- KHÔNG sửa: `travel.yaml`, `food.yaml`, `content/du-lich/`, `assets/travel*.js`, trang /bao-cao-ngay/ (`assets/bao-cao/`, hàm report_page), trang CV, dữ liệu sách trong `books.yaml`. CSS chung sửa được nhưng phải kiểm tra /du-lich/, một trang hành trình (có mục Ẩm thực) và /tu-sach/.
- KHÔNG xóa bài. Không đổi `date`, `draft` của bài đã có.
- Nếu log của lượt (xem từng phần) đã có dòng hôm nay cho cùng bài hoặc cùng việc thì không làm lại, chọn mục kế tiếp. "Hôm nay" là ngày giờ Việt Nam: `TZ=Asia/Ho_Chi_Minh date +%F`.

## 2. Phần (A): viết bài mới (lượt Đêm 1)

- Hàng đợi: `night/bai-cho-viet.yaml`. Lấy mục đầu tiên có `status: cho`. Nếu ban ngày đã có bài cùng chủ đề (kiểm tra `content/` và `git log --since=yesterday`), đổi mục đó sang `status: bo-qua` với ghi chú và lấy mục kế tiếp. Hàng đợi hết thì không viết, ghi vào `night/write-log.txt` "hàng đợi trống" và đề xuất 3 chủ đề trong báo cáo.
- Mỗi lượt viết đúng 1 bài.
- Trước khi viết: đọc 1–2 bài đã có trong cùng mục để theo đúng giọng văn, cấu trúc, cách trình bày (bảng, `!!! note`, "Đọc thêm", "Tài liệu tham khảo"). Đọc các bài liên quan để không mâu thuẫn và để link qua lại.
- Nghiên cứu bằng WebSearch/WebFetch, ít nhất 8 nguồn công khai đáng tin (IPC, JEDEC, SEMI, NIST, ISO/tổ chức chuẩn: chỉ mục lục/trang xem trước; application note, datasheet công khai, bài báo, sách giáo trình mở, sáng chế). Mọi con số phải có nguồn hoặc ghi rõ "ví dụ minh họa/giả định". KHÔNG bịa số, nguồn, tiêu đề, trải nghiệm cá nhân của tác giả.
- Bài: front matter `title, date (hôm nay), tags, summary, draft: false` (thêm `order` nếu mục đó dùng). Có 3–5 hình SVG tự vẽ theo mục 5. Có phần dành cho FSE (áp dụng ở hiện trường, checklist hoặc bảng lỗi). Viết rõ ràng, cụ thể, không chung chung.
- Thêm slug vào đúng nhánh (`branch`) trong `paths.yaml`; thêm link "Đọc thêm" từ 1–3 bài liên quan đã có trỏ sang bài mới.
- Đổi mục trong hàng đợi thành `status: xong` và `ngay: YYYY-MM-DD`. Ghi `night/write-log.txt`: `YYYY-MM-DD <nhóm>/<slug> <tóm tắt 1 dòng>`.
- Commit: "Bai moi: <slug>".

### 2.1 Bài process (back-end/...: wafer, test)

- Trọng tâm bài mới: Material, Chất lượng & Sản xuất, và process wafer / test.
- Bài process phải đáng tin hơn mức thường:
  - Ít nhất 10 nguồn đã mở được, ưu tiên: mục lục/trang xem trước của SEMI, JEDEC, IPC; giáo trình và tài liệu môn học của đại học; bài báo có phản biện (IEEE, ECTC, IMAPS, Chip Scale Review); white paper và application note kỹ thuật của nhà sản xuất thiết bị/vật liệu; sáng chế (cho mô tả cấu tạo). Không dùng blog bán hàng chung chung, diễn đàn, AI-generated content làm nguồn chính.
  - Mỗi khẳng định kỹ thuật quan trọng phải có ít nhất một nguồn ở trên; con số chỉ có một nguồn thì ghi "theo một nguồn" hoặc "ví dụ đã công bố".
  - Mô tả nguyên lý chung của loại máy, không theo một hãng; không bịa thông số máy cụ thể.
  - Cấu trúc như các bài máy đã có trong content/back-end (ví dụ printer, dicing, csam): vị trí trong chuỗi, chu kỳ máy, cấu tạo, nguyên lý, thông số quan trọng, lỗi thường gặp và cách khoanh vùng, bảo dưỡng, liên hệ với các công đoạn khác.
- Bài process mới KHÔNG thêm vào `process.yaml` (file đó là bản đồ line thực tế). Đặt bài vào nhánh `wafer-prep`, `test` hoặc `nen-tang` của `sections.back-end` trong `paths.yaml`.

## 3. Phần (B): review và chỉnh sửa bài (lượt Đêm 2, thêm ở Đêm 3)

- Theo dõi bằng `review-log.txt`, mỗi dòng: `YYYY-MM-DD <slug> <tóm tắt thay đổi>`.
- (B1) Bài có `date` mới nhất trong content/back-end, material, ghi-chep, chat-luong, kinh-te mà chưa có trong review-log (thường là bài lượt Đêm 1 vừa viết hoặc bài ban ngày). Không còn thì bỏ B1.
- (B2) Ưu tiên review các bài process: bài back-end chưa có trong review-log theo thứ tự station trong `process.yaml` (module 1-CAM → 6-DUV, bài trùng chỉ tính một lần), rồi các bài back-end ngoài bản đồ (nhánh wafer-prep, test, nen-tang). Hết bài process mới tới các mục khác theo ngày cũ nhất. Khi tất cả đã review một lần, quay lại bài process có ngày review cũ nhất. Với bài process: soát kỹ cấu tạo, nguyên lý, thông số và cách xử lý lỗi với nguồn đáng tin theo mục 2.1.
- Cách review (vai trò người phản biện kỹ thuật):
  1. Đọc toàn bài và các hình SVG (render PNG bằng Playwright rồi Read để xem).
  2. Kiểm tra từng con số và khẳng định kỹ thuật bằng nguồn công khai. Sai thì sửa và thêm nguồn. Không kiểm chứng được thì viết mềm lại hoặc ghi "ví dụ minh họa". Bài thống kê, kinh tế: tự tính lại bằng Python.
  3. Nội dung có thể đến từ manual nội bộ mà người dùng cho đọc ban ngày: hợp lý về kỹ thuật và không vi phạm mục 6 thì GIỮ, không xóa chỉ vì không tìm thấy trên web. Máy UVA trong line là máy ĐỌC MÃ 2D + SẤY UV LED, không phải AOI.
  4. Cách xử lý sự cố phải an toàn (LOTO, không bypass interlock, không ép output khi không an toàn).
  5. Sửa trình bày: chính tả, câu tối nghĩa, bảng lệch cột, danh sách thiếu dòng trống phía trước, link nội bộ hỏng, link ngoài chết (thay nguồn tương đương, không bịa).
  6. Hình: chữ chồng, tràn khung, nhãn sai.
  7. Đoạn trùng lớn với bài khác: giữ ở bài phù hợp nhất, bài kia rút gọn + link.
  8. Rà mục 6 toàn bài.
  9. Bài ở material, ghi-chep, chat-luong, kinh-te chưa có trong `paths.yaml` thì thêm vào nhánh phù hợp; bài xu-ly-loi-<máy> thì thêm vào dải máy đúng thứ tự line.
- Ghi review-log (không sửa gì vẫn ghi "đã review, không đổi"). Commit: "Review: <slug>".

## 4. Phần (D): giao diện, mỗi đêm một việc (lượt Đêm 2)

- Hướng người dùng muốn: animation và trực quan hóa, dạng cây / phân luồng, điều hướng dễ vào luồng đọc, bài gọn và dễ đọc, tên gọi chuyên nghiệp.
- Theo dõi bằng `ui-log.txt`: `YYYY-MM-DD <việc> <tóm tắt>`. Lấy việc đầu tiên trong danh sách chưa có trong ui-log. Hết danh sách thì tự chụp trang chủ, các trang mục, /tu-sach/, /du-lich/, 2 bài ngẫu nhiên ở 390 và 1366 px, chọn điểm xấu nhất và sửa một chỗ.
- Danh sách:
  1. Menu gọn hơn: trên mobile 390 px menu đang chiếm nhiều dòng; ở 1280 px menu 9 mục đang xuống 2 dòng (1366 px vừa 1 dòng). Ví dụ một hàng cuộn ngang hoặc nút mở menu trên mobile, thu khoảng cách trên desktop; header không che nội dung.
  2. Nhịp chữ của bài: khoảng cách heading/đoạn/danh sách/hình đồng nhất.
  3. Hộp `!!! note` / `!!! warning` / `!!! tip`: icon và màu đồng bộ.
  4. Cây luồng đọc ở trang mục: khoảng cách, màu nhánh, hiển thị mobile.
  5. Mục lục bên phải: trên mobile thành khối thu gọn đầu bài.
  6. Nút dark mode (localStorage bọc try/catch); SVG và cây luồng đọc vẫn đọc được trên nền tối.
  7. Thanh tiến độ đọc + nút về đầu trang.
  8. Nút copy link cho heading.
  9. Bấm vào hình để phóng to.
  10. Hàng chip nhảy nhanh tới từng mục lỗi ở đầu các bài xử lý lỗi.
  11. Trang chủ: phần dưới khối "Bắt đầu từ đâu?" cân đối, gọn trên mobile.
  12. Footer, trang 404, focus-visible, stylesheet khi in bài.
- Quy tắc: thay đổi nhỏ, giữ nhận diện (font Be Vietnam Pro, bo tròn, cam #e8731a / xanh #0b6e99); không đổi URL, cấu trúc nội dung, front matter; tôn trọng prefers-reduced-motion; không thêm thư viện ngoài nặng; class CSS mới không trùng class đã có (`.br`, `.sn` đã dùng ở trang du lịch; `nav a.on` áp cho mọi thẻ a trong nav). Chụp TRƯỚC và SAU ở 390 và 1366 px (cuộn chậm để animation hiện hết), tự xem; xấu hơn hoặc hỏng trang khác thì bỏ.
- Commit: "Giao dien: <việc>".

## 5. Phần (C): quản trị theo thứ trong tuần (lượt Đêm 3)

- Thứ: `TZ=Asia/Ho_Chi_Minh date +%u` (1 = Thứ 2 … 7 = Chủ nhật). Ghi `admin-log.txt`: `YYYY-MM-DD <việc> <tóm tắt>`. Commit: "Quan tri: <việc>".
- 1 (Thứ 2) Quét link + rà NDA: href nội bộ trong `site/` sau build phải trỏ tới file có thật; kiểm tra tối đa 20 link ngoài mỗi tuần (ghi `link-check.txt`, ưu tiên link chưa kiểm tra), link chết thì thay nguồn tương đương. Rà chữ hiển thị của content/, process.yaml, lifecycle.yaml, paths.yaml theo danh sách tên cần giấu ở mục 6.
- 2 (Thứ 3) Vẽ lại hình cho 1 bài cũ theo phong cách mục 7, theo dõi bằng `redraw-log.txt`.
- 3 (Thứ 4) Liên kết chéo và tag: link nội bộ khi bài nhắc tới máy/khái niệm đã có bài riêng (tối đa 5 link mới mỗi bài); bài máy và bài xử lý lỗi tương ứng link qua lại; bài Material link với bài máy của công đoạn tương ứng; chuẩn hóa tag trùng nghĩa; duy trì `content/thuat-ngu.md` (tối đa 15 thuật ngữ mới mỗi tuần); không còn bài rơi vào "Bài khác".
- 4 (Thứ 5) Rà hiển thị toàn site ở 390 px: tràn ngang, chữ chồng, hình vỡ, bảng tràn; sửa lỗi tìm được.
- 5 (Thứ 6) SEO + chia sẻ: meta description, Open Graph/Twitter, ảnh xem trước 1200x630 tạo khi build (Pillow); đã có thì kiểm tra thiếu sót.
- 6 (Thứ 7) Cập nhật trang Vòng đời chip bằng tin công khai mới; chỉ đổi khi có nguồn mới đáng tin, ghi nguồn `{t: "Tên báo, MM/YYYY", u: url}`, cập nhật `updated`; không ghi tên doanh nghiệp. Không có tin mới thì ghi "không đổi".
- 7 (Chủ nhật) Báo cáo tuần: tổng hợp git log 7 ngày, số bài theo nhóm, lỗi còn tồn, tình trạng hàng đợi `night/bai-cho-viet.yaml`, 3 đề xuất chủ đề mới (thêm vào cuối hàng đợi với `status: de-xuat`, chỉ thành `cho` khi Chris đồng ý).

## 6. Quy tắc nội dung (BẮT BUỘC)

- GIẤU TÊN hãng và model máy tham chiếu, và tên khách hàng. Không nhắc tên phần mềm riêng của hãng, tên file manual, mã tài liệu, mã PM, mã alarm riêng.
- Danh sách cụ thể các tên cần giấu nằm trong prompt của lượt chạy, KHÔNG ghi vào repo (repo công khai). Gặp tên trong danh sách thì viết lại dạng giấu tên.
- Không đưa lên: giá trị cài đặt riêng của hãng/khách, mật khẩu, đường dẫn hệ thống, tên process phần mềm, layout nhà máy, số serial, số PO, tên người.
- Không bịa trải nghiệm cá nhân của tác giả. Thuật ngữ khó dịch giữ tiếng Anh. Không chép nội dung tiêu chuẩn có bản quyền (SEMI, JEDEC, IPC, ISO), chỉ tóm ý và dẫn link. Trích dẫn nguyên văn dưới 15 từ.
- "## Tài liệu tham khảo": chỉ nguồn công khai đã mở được, dạng `- Tên nguồn, [tiêu đề](url)`, không bịa tiêu đề.

## 7. Phong cách hình

- SVG tự vẽ, viewBox rộng 760, theo `illus.py`: `_defs` (gradient, đổ bóng), `_callout` (nhãn có đường dẫn, chữ viền trắng). Chữ trắng trên nền màu thì KHÔNG dùng `_txt`, viết thẳng thẻ text. Ký tự & phải viết `&amp;` (kiểm tra mỗi SVG parse được bằng xml.dom.minidom). Font "Be Vietnam Pro,Segoe UI,Roboto,Arial,sans-serif". Màu: cam #e8731a, xanh #0b6e99, xanh lá #2f7d4f, đỏ #d9534f; chữ #1c2530 / #66727f. Không chồng chữ, không tràn khung; render PNG và tự xem trước khi dùng.

## 8. Kiểm tra kỹ rồi đẩy lên

- Mỗi việc: rà diff theo mục 6; `python build.py` không lỗi; Playwright chụp trang bị ảnh hưởng ở 390 và 1366 px: ảnh tải được (ảnh lazy thì cuộn tới trước khi đo), không tràn ngang ở 390 px, không pageerror. Việc (C) và (D): chụp thêm trang chủ, /back-end/, /material/, /ghi-chep/, /chat-luong/, /vong-doi/, /du-lich/, một trang hành trình, /tu-sach/, 1 bài.
- Commit riêng từng việc, chỉ commit file liên quan: `git -c user.name=Claude -c user.email=noreply@anthropic.com commit`. Push: `git -c push.negotiate=true push origin main`; bị từ chối thì `git pull --rebase origin main`, build lại, push lại một lần. Sau đó `git diff origin/main HEAD` phải rỗng.
- Khoảng 2 phút sau lần push cuối, WebFetch trang thật đã sửa (thêm `?v=<số>`) để xác nhận.
- Push vẫn bị từ chối sau khi rebase, hoặc lỗi không tự xử lý được: dừng, không đẩy thêm, ghi rõ vào log của lượt.

## 9. Báo cáo

- Lượt Đêm 1 và Đêm 2: câu trả lời cuối chỉ 2–3 dòng (đã làm gì, link). Không gửi SendUserMessage trừ khi có lỗi cần Chris xử lý.
- Lượt Đêm 3 (R): gửi MỘT báo cáo sáng bằng SendUserMessage, tổng hợp cả đêm từ `git log --since="<hôm nay> 00:00"` và các dòng hôm nay trong `night/write-log.txt`, `review-log.txt`, `ui-log.txt`, `admin-log.txt`:
  - Bài mới: link, tóm tắt 2–3 gạch đầu dòng, chỗ nào là ví dụ minh họa.
  - Bài đã review: link, sai gì sửa thành gì, nguồn kiểm chứng.
  - Giao diện đã đổi gì, ở trang nào.
  - Việc quản trị và kết quả (Chủ nhật kèm báo cáo tuần).
  - Chỗ chưa kiểm chứng được, cần Chris đối chiếu manual ban ngày.
  - Lượt nào không chạy hoặc lỗi (không thấy commit/log của lượt đó).
