# KỊCH BẢN QUAY VIDEO DEMO – R03 & R04 (Giỏ hàng)
- **Người thực hiện:** Nguyễn Thị Mỹ Ngân (MSSV: 50.01.104.098)
- **Thời lượng dự kiến:** 1 phút 30 giây – 2 phút

## 1. Mở đầu (10 giây)
"Xin chào thầy/cô và các bạn. Em tên là Nguyễn Thị Mỹ Ngân, MSSV 50.01.104.098. Trong đồ án nhóm WiggleWorm, em phụ trách kiểm thử chức năng Giỏ hàng gồm **R03 (Thêm/Xóa sản phẩm trên trang danh sách)** và **R04 (Xem/Cập nhật sản phẩm trong trang giỏ hàng)**, cùng với kiểm thử hộp trắng cho `app/cart_logic.py`."

## 2. Demo giao diện & Lỗi phát hiện (40 giây)
- *(Thao tác: Mở trang `saucedemo.com`, đăng nhập `standard_user`)*
- "Ở chức năng **R03**, khi em bấm **Add to cart**, nút chuyển sang **Remove** và biểu tượng giỏ hàng tăng lên 1. Khi thêm nhiều sản phẩm, badge cập nhật đúng số lượng."
- "Ở chức năng **R04**, em vào trang giỏ hàng kiểm tra danh sách sản phẩm hiển thị khớp với thao tác thêm/xóa."
- *(Mở nhanh 2 GitHub Issues)*: "Trong quá trình test 21 ca kiểm thử, em đã phát hiện và log 2 lỗi là **BUG-R03-01** và **BUG-R04-01** trên GitHub."

## 3. Demo Kiểm thử hộp trắng & Kết quả chạy test (40 giây)
- *(Thao tác: Chuyển sang VS Code, mở `app/cart_logic.py` và kết quả Terminal `pytest --cov`)*
- "Về phần hộp trắng, em đã mở rộng hàm `update_cart` trong `app/cart_logic.py` để xử lý thêm/xóa, kiểm tra trùng lặp và giới hạn tối đa 6 sản phẩm."
- "Em viết **10 unit test** trong `tests/unit/test_cart_logic.py`. Kết quả chạy `pytest --cov` đạt **10/10 passed**, độ bao phủ đạt **100% statement và 100% branch coverage**, vượt yêu cầu tối thiểu 80% của nhóm."

## 4. Kết thúc (10 giây)
"Đồng thời em cũng đã viết kịch bản UI Automation bằng Playwright trong `tests/ui/test_r03_r04_cart.py` và đồng bộ toàn bộ lên GitHub. Cảm ơn thầy/cô và các bạn đã lắng nghe!"