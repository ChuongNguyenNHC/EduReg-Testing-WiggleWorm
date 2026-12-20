# KỊCH BẢN QUAY VIDEO DEMO – R06 (Xem lại đơn & Hoàn tất Checkout)
- **Người thực hiện:** Nguyễn Quỳnh Như (MSSV: 50.01.104.113)
- **Thời lượng dự kiến:** khoảng 2 phút

## 1. Mở đầu (10 giây)
"Xin chào thầy/cô và các bạn. Em là Nguyễn Quỳnh Như, MSSV 50.01.104.113. Trong nhóm WiggleWorm em phụ trách **R06 – Xem lại đơn và Hoàn tất Checkout**, kỹ thuật **Chuyển trạng thái**, và kiểm thử hộp trắng **Hàm 3** `app/order_pricing.py`."

## 2. Chuyển trạng thái & ca kiểm thử (25 giây)
- *(Thao tác: mở `docs/NguyenQuynhNhu_5001104113/ChuyenTrangThai_R06_Nhu.md`, phần sơ đồ)*
- "Em mô hình hóa 5 trạng thái: Giỏ hàng, Nhập thông tin, Xem lại, Hoàn tất và Products, với 9 chuyển hợp lệ T1 đến T9 và 5 chuyển không hợp lệ X1 đến X5. Từ đó em viết **21 ca kiểm thử** TC-R06-01 đến 21, kết hợp EP, BVA làm tròn thuế 8% và so sánh tài khoản."

## 3. Demo lỗi thật trên saucedemo.com (40 giây)
- *(Thao tác: đăng nhập standard_user, thêm Fleece Jacket + Onesie → Checkout → Continue)*
- "Ở đây Item total hiện **$57.980000000000004** thay vì $57.98 – đây là BUG-R06-01."
- *(Thao tác: giỏ rỗng → Checkout → Continue → Finish)*
- "Giỏ hàng rỗng mà vẫn đặt được đơn 0 đô – BUG-R06-03, vi phạm chuyển không hợp lệ X4."
- "Tổng cộng **21/21 ca đã chạy: 13 Pass, 8 Fail**, ghi nhận **7 lỗi** BUG-R06-01 đến 07 có ảnh minh chứng trong `evidence/R06/`."

## 4. Hộp trắng Hàm 3 (30 giây)
- *(Thao tác: VS Code mở `app/order_pricing.py`, rồi Terminal chạy lệnh)*
- `python -m pytest tests/unit/test_order_pricing.py -v --cov=app.order_pricing --cov-branch --cov-report=term-missing`
- "Hàm có 6 nút quyết định, CFG 15 nút 20 cạnh, nên V(G) = 20 − 15 + 2 = 7 = 6 + 1. Em viết 11 hàm test, 17 lượt chạy, **17/17 passed**, độ bao phủ nhánh **100%**."

## 5. Tự động UI & kết thúc (15 giây)
- *(Thao tác: chạy `python -m pytest tests/ui/test_r06_review_finish.py -v --headed --browser chromium`)*
- "Hai kịch bản Playwright kiểm tra Item total/Tax/Total và luồng Finish → Back Home đều PASS. Cảm ơn thầy/cô và các bạn đã lắng nghe!"
