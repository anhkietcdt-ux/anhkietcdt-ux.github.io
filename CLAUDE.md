# Chris — Bán dẫn & Cơ điện tử (website tĩnh công khai)

Trả lời người dùng bằng tiếng Việt.

## Cách dự án hoạt động
- `content/<nhóm>/*.md`: bài viết. `site.yaml`: tên site và các nhóm. `assets/`: CSS, JS tìm kiếm.
- `build.py` dựng ra `site/`, gồm cả `search-index.json` và `sitemap.xml`. Bài có `draft: true` bị bỏ qua.
- Push lên `main` → GitHub Actions (`.github/workflows/deploy.yml`) dựng và đăng lên GitHub Pages.

## Lệnh
- Xem thử: `python build.py --serve` → http://localhost:8000

## Quy tắc
1. Không commit thư mục `site/`.
2. Giữ tương thích front matter: `title, date, tags, summary, order, draft`.
3. Sau mỗi thay đổi: chạy `python build.py`, mở trang để kiểm tra trước khi báo xong.
4. Bài mới trong `content/ghi-chep/`, `content/material/`, `content/chat-luong/`, `content/kinh-te/`: thêm slug vào đúng nhánh trong `paths.yaml` (luồng đọc). Bài back-end tự xếp theo `process.yaml`.
5. Khi giúp viết nội dung: không đưa thông tin thuộc NDA của khách hàng hay hãng thiết bị (thông số và recipe riêng, layout nhà máy, ảnh trong fab, trích manual).
6. Lượt chạy đêm: quy tắc chung ở `night/QUY-TAC-DEM.md`; hàng đợi bài viết đêm ở `night/bai-cho-viet.yaml`. Bài viết ban ngày trùng chủ đề trong hàng đợi thì đổi mục đó sang `status: bo-qua`.
