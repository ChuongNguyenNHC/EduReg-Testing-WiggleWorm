# Kịch bản Quay Video Demo – Phần của Lê Hoàng Phong (R05, Hộp trắng Hàm 2 & Phụ lục AI)

- **Người trình bày:** Lê Hoàng Phong (`50.01.104.117`) – Nhóm 6 (WiggleWorm)
- **Thời lượng mục tiêu:** ~2 phút 00 giây *(trong tổng 8–12 phút của cả nhóm 5 thành viên, nối tiếp ngay sau phần R03–R04 của Nguyễn Thị Mỹ Ngân và trước phần R06 của Nguyễn Quỳnh Như)*
- **Slide sử dụng:** `docs/LeHoangPhong_5001104117/Slide_R05_LeHoangPhong.pptx` (Slide 1 → Slide 5)
- **Chuẩn bị mở sẵn trước khi bấm quay (OBS / PowerPoint Recording / Loom):**
  1. PowerPoint mở sẵn `Slide_R05_LeHoangPhong.pptx` ở chế độ trình chiếu.
  2. Trình duyệt mở sẵn 3 tab:
     - **Tab 1:** `https://www.saucedemo.com/` (đã đăng nhập `standard_user` / `secret_sauce`, giỏ có Sauce Labs Backpack, đang ở trang Checkout: Your Information để tái hiện lỗi `BUG-R05-01`)
     - **Tab 2:** `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/issues/24` (Issue `#24` – `BUG-R05-01`)
     - **Tab 3:** `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/actions` (lần chạy CI xanh gần nhất)
  3. Terminal (PowerShell) đã `cd` vào thư mục repo `EduReg-Testing-WiggleWorm`, sẵn sàng chạy Playwright có giao diện (`--headed`) và lệnh đo độ bao phủ.

---

## Lời thoại chi tiết & Thao tác màn hình

### Phân đoạn 1 (0:00 – 0:35) | Slide 1 → Slide 2 (Giới thiệu & Thiết kế 21 ca R05)
> *(Mở Slide 1 – nối tiếp sau lời chuyển của Ngân)*
> “Cảm ơn bạn Ngân. Xin chào thầy Lê Thanh Thoại, em là **Lê Hoàng Phong**, MSSV **50.01.104.117**. Trong dự án Nhóm 6 – WiggleWorm, em phụ trách kiểm thử chức năng **R05 – Biểu mẫu Checkout**, kiểm thử hộp trắng **Hàm 2** kiểm tra dữ liệu checkout, **3 kịch bản tự động UI** và tổng hợp **Phụ lục AI**.
>
> *(Chuyển Slide 2)*
> Với R05, em thiết kế **21 ca kiểm thử thủ công (`TC-R05-01` đến `TC-R05-21`)** bằng **Phân lớp tương đương** cho dữ liệu hợp lệ và không hợp lệ, **Phân tích giá trị biên** cho độ dài tên 1/50/51 ký tự và mã bưu chính 5/6/7 chữ số, cùng **Chuyển trạng thái** khi bấm Cancel.”

### Phân đoạn 2 (0:35 – 1:05) | Slide 3 + Tái hiện trực tiếp lỗi `BUG-R05-01`
> *(Chuyển Slide 3)*
> “Khi chạy thực tế **21/21 ca** trên `saucedemo.com`, em thu được **13 ca Pass** và **8 ca Fail**, ghi nhận thành **3 báo cáo lỗi** `BUG-R05-01` đến `BUG-R05-03`, tương ứng GitHub Issues `#24`, `#25`, `#26`.
>
> *(Chuyển sang Tab `saucedemo.com`, ở trang Checkout: Your Information, nhập First Name = `Phong`, Last Name = `Le`, Postal Code = `70-000` → bấm Continue)*
> Như thầy thấy trực tiếp trên màn hình, ô Postal Code chứa dấu gạch ngang nhưng hệ thống **không báo lỗi** và vẫn chuyển sang trang Overview. Đây là `BUG-R05-01`, mức **Medium / P2**, cùng nguyên nhân với 4 ca Fail khác về mã bưu chính. Hai lỗi còn lại là tên dài 51 ký tự và First Name toàn dấu cách, mức **Low / P3**.”
>
> *(Chuyển nhanh sang Tab Issue `#24` khoảng 3 giây rồi quay lại slide)*

### Phân đoạn 3 (1:05 – 1:35) | Slide 4 + Demo chạy Playwright R05
> *(Chuyển Slide 4)*
> “Để tự động hóa, em viết lớp `CheckoutPage` theo mô hình **Page Object Model** và **3 kịch bản** trong `test_r05_checkout.py`, tương đương **6 ca thực thi** nhờ tham số hóa.
>
> *(Chuyển sang Terminal, chạy lệnh dưới đây để Chromium tự mở và chạy 6 ca)*”

```powershell
python -m pytest tests/ui/test_r05_checkout.py -v --headed --browser chromium
```

> *(Chờ 6/6 ca hiện `PASSED` màu xanh)*
> “Cả 6 ca đều **PASSED**, và CI trên GitHub Actions cũng xanh ở lần commit này.”

### Phân đoạn 4 (1:35 – 2:00) | Slide 5 + Hộp trắng Hàm 2 & Phụ lục AI
> *(Chuyển Slide 5)*
> “Về hộp trắng, Hàm 2 `validate_checkout_info` có đồ thị luồng điều khiển **15 nút, 20 cạnh**, nên **V(G) = 7**, tương ứng **7 đường cơ sở**. Em viết **8 unit test**, đạt **100% độ bao phủ nhánh**, vượt yêu cầu 80%.
>
> *(Chạy nhanh lệnh dưới đây trong Terminal hoặc chiếu ảnh `evidence/R05/R05_unit_test_coverage.png`)*”

```powershell
python -m pytest tests/unit --cov=app.checkout_validation --cov-branch --cov-report=term-missing
```

> “Cuối cùng, về **Phụ lục AI**: AI giúp nhóm gợi ý ca kiểm thử, khung code và nháp báo cáo lỗi, nhưng mọi kết quả đều phải chạy thực tế để kiểm chứng, và có những chỗ AI ghi sai so với thực tế đã được nhóm sửa lại. Tiếp theo, xin mời bạn **Như** trình bày phần R06 và hộp trắng Hàm 3 ạ.”

---

## Ghi chú trước khi quay
- Đảm bảo số liệu trên video khớp với hồ sơ cuối cùng: nếu sau này có thay đổi số ca Pass/Fail của R05 (ví dụ chạy lại `TC-R05-03`), sửa lại cả Slide 1–3 và câu thoại ở Phân đoạn 2.
- Nếu mạng chậm khiến Playwright báo timeout, chạy thử trước một lần để chắc chắn 6/6 `PASSED`, hoặc quay phần này riêng rồi ghép.
- Nhắc đúng thứ tự cả nhóm: Đại → Chương → Ngân → **Phong** → Như.
