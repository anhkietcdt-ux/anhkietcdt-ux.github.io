# Chris — Bán dẫn & Cơ điện tử

Website: https://anhkietcdt-ux.github.io

## Viết bài mới
1. Vào thư mục nhóm cần viết trong `content/`:
   - `content/back-end/`: quy trình back-end (packaging & test)
   - `content/ghi-chep/`: kỹ năng thực chiến
   - `content/chat-luong/`: chất lượng & sản xuất
   - `content/kinh-te/`: kinh tế & MBA
2. Chọn **Add file → Create new file**. Đặt tên file không dấu, ngăn cách bằng gạch nối, ví dụ `wire-bond-co-ban.md`. Tên file chính là đường link của bài.
3. Copy khung từ `mau/bai-moi.md` vào, rồi viết.
4. **Soạn nháp:** giữ `draft: true` thì bài chưa được đăng. Bấm tab **Preview** trên GitHub để xem trước.
5. **Đăng:** đổi thành `draft: false` rồi Commit. Khoảng 1 phút sau bài lên web.

**Thứ tự bài:** thêm `order: 1`, `order: 2`… để xếp theo trình tự quy trình, ví dụ wafer mount → dicing → die attach. Bài không có `order` thì xếp theo ngày, mới nhất lên trước.

**Bài có ảnh:** tạo một thư mục cho bài, ví dụ `content/back-end/wire-bond/`. Đặt `index.md` và ảnh vào thư mục đó, rồi chèn ảnh bằng `![mô tả](anh-1.jpg)`.

**Hộp ghi chú / cảnh báo:**
```
!!! note "Ghi chú"
    Nội dung ghi chú (thụt vào 4 dấu cách).

!!! warning "Lưu ý an toàn"
    Nội dung cảnh báo.
```

## Sửa thông tin chung
- Tên website, mô tả, tên các nhóm: `site.yaml`
- Đoạn giới thiệu ở trang chủ: `content/_index.md`
- Trang Giới thiệu (không bắt buộc): tạo file `content/gioi-thieu.md`
- Màu sắc, font chữ: `assets/style.css`

## Lưu ý
Website **công khai**. Không đưa vào thông tin thuộc NDA của khách hàng hay hãng thiết bị: thông số và recipe riêng, layout nhà máy, ảnh chụp trong fab, trang trích từ manual.
