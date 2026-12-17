# Kịch bản Quay Video Demo – Phần của Nguyễn Hoàng Chương (R02, CI & Hồi quy)

- **Người trình bày:** Nguyễn Hoàng Chương (`49.01.104.015`) – Nhóm 6 (WiggleWorm)
- **Thời lượng mục tiêu:** ~2 phút 15 giây *(trong tổng 8–12 phút của cả nhóm 5 thành viên, nối tiếp ngay sau phần trình bày R01 của Nguyễn Minh Đại)*
- **Slide sử dụng:** `docs/NguyenHoangChuong_4901104015/Slide_PhanCuaChuong_R02_va_CI_HoiQuy.pptx` (Slide 1 → Slide 5)
- **Chuẩn bị mở sẵn 3 cửa sổ trước khi bấm quay (OBS / PowerPoint Recording / Loom):**
  1. PowerPoint mở sẵn `Slide_PhanCuaChuong_R02_va_CI_HoiQuy.pptx` ở chế độ trình chiếu.
  2. Trình duyệt mở sẵn 3 tab:
     - **Tab 1:** `https://www.saucedemo.com/` (để tái hiện trực tiếp lỗi `BUG-R02-03` trên `error_user`)
     - **Tab 2:** `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/issues` (hiện các GitHub Issues lỗi R02 đã ghi nhận)
     - **Tab 3:** `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/pull/23` (PR `#23` minh chứng kiểm thử hồi quy Đỏ → Xanh trên GitHub Actions)
  3. Terminal (PowerShell) đã `cd` vào thư mục repo `EduReg-Testing-WiggleWorm`, sẵn sàng chạy lệnh Playwright có giao diện (`--headed`).

---

## Lời thoại chi tiết & Thao tác màn hình

### Phân đoạn 1 (0:00 – 0:45) | Slide 1 → Slide 2 (Giới thiệu phần phụ trách & Thiết kế 20 ca kiểm thử R02)
> *(Mở Slide 1 — nối tiếp sau lời chuyển của Đại)*
> “Cảm ơn bạn Đại. Xin chào thầy Lê Thanh Thoại, em là **Nguyễn Hoàng Chương**, MSSV **49.01.104.015**. Trong dự án Nhóm 6 – WiggleWorm, em phụ trách kiểm thử chức năng **R02 – Danh sách sản phẩm & Sắp xếp**, xây dựng **3 kịch bản tự động UI (Playwright)**, quản trị kho GitHub, cấu hình **GitHub Actions CI**, thực hiện **kiểm thử hồi quy** và phụ trách **ghép video demo** cho cả nhóm.
>
> *(Chuyển Slide 2)*
> Với chức năng R02, em thiết kế đầy đủ **20 ca kiểm thử thủ công (`TC-R02-01` đến `TC-R02-20`)** kết hợp các kỹ thuật hộp đen: **Phân lớp tương đương (EP)** cho 4 chế độ sắp xếp tên/giá, **Giá trị biên (BVA)** cho trường hợp 2 sản phẩm đồng giá `$15.99` và khung hình mobile `375×812 px`, **Chuyển trạng thái (State Transition)** khi giữ trạng thái nút `Add to cart`/`Remove`, tải lại trang `F5` hay quay về từ trang chi tiết, cùng kỹ thuật **Đoán lỗi & đối chiếu tài khoản** trên 4 tài khoản đặc thù của Swag Labs.”

### Phân đoạn 2 (0:45 – 1:30) | Slide 3 + Tái hiện trực tiếp lỗi `BUG-R02-03` (`error_user`)
> *(Chuyển Slide 3)*
> “Khi thực thi thực tế **20/20 ca** trên `saucedemo.com`, em thu được **16 ca Pass (80%)** và **4 ca Fail (20%)**, tương ứng ghi nhận **4 báo cáo lỗi (`BUG-R02-01` đến `BUG-R02-04`)** kèm ảnh minh chứng trên GitHub Issues:
> - `BUG-R02-01` trên `problem_user`: trùng 6 ảnh và không sắp xếp được;
> - `BUG-R02-02` trên `visual_user`: lệch icon giỏ hàng, lệch nút `Add to cart` và sai giá cả 6 sản phẩm;
> - `BUG-R02-03` trên `error_user`: hỏng hoàn toàn chức năng sắp xếp;
> - `BUG-R02-04` trên `performance_glitch_user`: thao tác sắp xếp trễ hơn 3 giây.
>
> *(Chuyển sang Tab `saucedemo.com`, đăng nhập `error_user` / `secret_sauce` → bấm dropdown sắp xếp chọn `Price (low to high)`)*
> Như thầy thấy trực tiếp trên màn hình, với tài khoản `error_user`, ngay khi chọn sắp xếp hệ thống bật hộp thoại cảnh báo **`Sorting is broken! This error has been reported to Backtrace.`** và danh sách không thay đổi thứ tự. Lỗi này em đánh giá **Severity High / Priority P2** và đã lập GitHub Issue kèm ảnh minh chứng.”

### Phân đoạn 3 (1:30 – 2:20) | Slide 4 → Slide 5 + Demo chạy Playwright R02 & Minh chứng Hồi quy CI
> *(Chuyển Slide 4)*
> “Để tự động hóa hồi quy R02, em xây dựng lớp `InventoryPage` trong `tests/ui/pages/inventory_page.py` theo mô hình **Page Object Model**, kết hợp **3 kịch bản tự động** trong `tests/ui/test_r02_inventory_sort.py` (tương đương **6 ca thực thi** nhờ `@pytest.mark.parametrize` cho cả 4 chế độ sắp xếp).
>
> *(Chuyển sang cửa sổ Terminal và chạy lệnh dưới đây để trình duyệt Chromium tự chạy trực tiếp 6 ca R02)*”

```powershell
python -m pytest tests/ui/test_r02_inventory_sort.py -v --headed --browser chromium
```

> *(Chờ 6/6 ca R02 hiện `PASSED` màu xanh, sau đó chuyển sang Slide 5 và mở nhanh Tab GitHub PR `#23`)*
> “Toàn bộ 6 ca tự động R02 đều chạy **PASSED**. Cuối cùng, về **kiểm thử hồi quy trên GitHub Actions CI**, em đã thực hiện một vòng hồi quy thực tế trên nhánh `demo/regression-test` (Pull Request `#23`):
> - Ở commit đầu tiên (`4fef008`), khi giả lập sai tỷ lệ thuế ở `app/order_pricing.py` từ `8%` sang `10%`, đường ống CI lập tức phát hiện lỗi và báo **FAIL đỏ** ở job `unit-tests`;
> - Sau khi sửa lại thuế `8%` ở commit `645536d`, CI tự động chạy lại toàn bộ `unit-tests` và `ui-tests` và chuyển sang **PASS xanh toàn bộ**.
>
> Em đã lưu đủ ảnh minh chứng trước/sau sửa lỗi trong thư mục `evidence/Regression_test/`. Tiếp theo, xin mời bạn **Ngân** trình bày phần kiểm thử R03–R04 và hộp trắng Hàm 1 ạ.”

---

## Checklist ghép Video Demo chung của Nhóm 6 (8–12 phút)

| Thứ tự | Thành viên | Nội dung trình bày | Thời lượng dự kiến |
| :---: | :--- | :--- | :---: |
| 1 | **Nguyễn Minh Đại** | Giới thiệu đề tài, Kế hoạch/Rủi ro/PERT, R01 (21 ca, 3 lỗi, 7 UI test) | ~2 phút 15 giây |
| 2 | **Nguyễn Hoàng Chương** | R02 (20 ca, 4 lỗi, 3 kịch bản/6 ca UI Playwright), CI & Hồi quy PR `#23` | ~2 phút 15 giây |
| 3 | **Nguyễn Thị Mỹ Ngân** | R03–R04 (Chi tiết & Giỏ hàng), Hộp trắng Hàm 1 (`cart_logic.py`), RTM | ~2 phút 00 giây |
| 4 | **Lê Hoàng Phong** | R05 (Checkout Form EP/BVA), Hộp trắng Hàm 2 (`checkout_validation.py`), Phụ lục AI | ~2 phút 00 giây |
| 5 | **Nguyễn Quỳnh Như** | R06 (Xem lại & Hoàn tất, Chuyển trạng thái), Hộp trắng Hàm 3 (`order_pricing.py`), Tổng kết | ~2 phút 00 giây |
| **Tổng** | **5 thành viên** | **Full HD 1080p, âm thanh rõ, chuyển cảnh mượt có tiêu đề từng phần** | **~10 phút 30 giây** |
