# Kịch bản Quay Video Demo – Phần của Nguyễn Minh Đại (Nhóm trưởng)

- **Thời lượng mục tiêu:** ~2 phút 15 giây *(trong tổng 8–12 phút của cả nhóm 5 thành viên)*
- **Slide sử dụng:** `docs/Slide_PhanCuaDai_R01_va_KeHoach.pptx` (Slide 1 → Slide 6)
- **Chuẩn bị mở sẵn 3 cửa sổ trước khi bấm quay (OBS / PowerPoint Recording / Loom):**
  1. PowerPoint mở sẵn `Slide_PhanCuaDai_R01_va_KeHoach.pptx` ở chế độ trình chiếu.
  2. Trình duyệt mở sẵn 2 tab:
     - Tab 1: `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/issues/16` (Issue `#16` – `BUG-R01-01`)
     - Tab 2: `https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm/actions` (hiện lần chạy CI xanh gần nhất)
     - Tab 3: `https://www.saucedemo.com/` (để tái hiện nhanh lỗi `problem_user`)
  3. Terminal (PowerShell) đã `cd "D:\source code\EduReg-Testing-WiggleWorm"` sẵn sàng gõ lệnh chạy Playwright.

---

## Lời thoại chi tiết & Thao tác màn hình

### Phân đoạn 1 (0:00 – 0:50) | Slide 1 → Slide 3 (Giới thiệu, Phạm vi, Kế hoạch & Rủi ro)
> *(Mở Slide 1)*
> “Xin chào thầy Lê Thanh Thoại. Em là **Nguyễn Minh Đại**, MSSV **49.01.104.027**, nhóm trưởng Nhóm 6 – WiggleWorm. Hôm nay nhóm em xin báo cáo tiểu luận cuối kỳ A.2.6 với đề tài Hướng A: kiểm thử ứng dụng thương mại điện tử mẫu **Swag Labs**.
>
> *(Chuyển Slide 2)*
> Nhóm xây dựng đặc tả giả định làm Test Oracle theo hành vi chuẩn của `standard_user`, kiểm thử **6 chức năng từ R01 đến R06** từ đăng nhập đến hoàn tất đơn hàng, và loại trừ kiểm thử tải hay quét bảo mật để tuân thủ đạo đức kiểm thử. Công việc được chia đều cho 5 bạn theo bảng phân công, riêng em phụ trách **R01 (Đăng nhập & Đăng xuất)**, lập **Kế hoạch kiểm thử** và cấu hình CI Python.
>
> *(Chuyển Slide 3)*
> Trong `TEST_PLAN.md`, em đã phân tích 8 rủi ro, dựng ma trận nhiệt 5×5 và ước lượng 3 điểm PERT ra tổng **62,67 ± 4,45 giờ**, đồng thời chốt tiêu chí đầu ra gồm độ bao phủ nhánh ≥ 80% và CI xanh.”

### Phân đoạn 2 (0:50 – 1:35) | Slide 4 → Slide 5 + Tái hiện lỗi Issue `#16`
> *(Chuyển Slide 4)*
> “Về thiết kế kiểm thử R01, em áp dụng **Bảng quyết định rút gọn 5 luật** kết hợp **EP và BVA** với bước nhảy δ = 1 ký tự, xây dựng **21 ca kiểm thử** phủ đủ tài khoản đặc thù, biên độ dài, bảo mật cơ bản và đăng xuất.
>
> *(Chuyển Slide 5)*
> Khi chạy thực tế 21/21 ca trên `saucedemo.com`, em thu được **18 ca Pass và 3 ca Fail**, ghi nhận thành 3 GitHub Issues `#16`, `#17`, `#18`.
>
> *(Chuyển sang Tab GitHub Issue `#16` khoảng 5 giây, rồi chuyển sang Tab `saucedemo.com`, gõ `problem_user` / `secret_sauce` → bấm Login)*
> Như thầy thấy trực tiếp trên màn hình, đây là lỗi **BUG-R01-01 (Issue #16, High/P2)**: khi đăng nhập bằng `problem_user`, toàn bộ 6 ảnh sản phẩm đều hiển thị sai thành cùng một ảnh chú chó.”

### Phân đoạn 3 (1:35 – 2:15) | Slide 6 + Demo chạy Playwright & CI xanh
> *(Chuyển Slide 6)*
> “Để tự động hóa hồi quy R01, em viết lớp `LoginPage` theo mô hình **Page Object Model** bằng Python và Playwright, cùng 7 ca tự động hóa trong `test_r01_login.py`.
>
> *(Chuyển sang cửa sổ Terminal và chạy lệnh dưới đây để trình duyệt Chromium tự bật lên chạy test)*”

```powershell
python -m pytest tests/ui/test_r01_login.py -v --headed --browser chromium
```

> *(Chờ 7/7 ca hiện `PASSED` màu xanh, rồi chuyển nhanh sang Tab GitHub Actions)*
> “Toàn bộ 7 ca tự động hóa R01 đã chạy **PASSED**, và trên GitHub Actions, cả 2 job `unit-tests` và `ui-tests` đều chạy **xanh** ở lần commit gần nhất. Tiếp theo, xin mời bạn **Chương** trình bày phần R02 và kiểm thử hồi quy ạ.”

---

## Tin nhắn mẫu cho Nhóm trưởng gửi nhóm Zalo/Messenger (đốc thúc tiến độ)

> Chào cả nhóm, mình vừa kiểm tra lại tiến độ đồ án cuối kỳ A.2.6 trên GitHub và Drive: hiện tại phần của mình (**R01 – 21/21 ca, 3 issue `#16–#18`, 7 UI test Playwright, Test Plan, CI Python xanh, Slide phần mình & Phản tư cá nhân**) đã chốt xong 100% rồi.
>
> Tuy nhiên tổng tiến độ cả nhóm mới khoảng **35–40%**, đặc biệt từ 07/12 đến nay chưa có commit mới và **Ngân, Phong, Như đang 0 commit trên GitHub** (thầy chấm hệ số điểm cá nhân `k = 0.7–1.1` trực tiếp theo lịch sử commit + bảng đóng góp + video).
>
> Nhờ 4 bạn chốt giúp các đầu việc còn thiếu để kịp ghép bài nộp:
> - **@Chương (R02):** bổ sung nốt 10 ca R02 (đủ 20 ca) + viết UI test R02 + demo hồi quy & ghép Video.
> - **@Ngân (R03–R04):** điền đủ 21 ca R03–R04 vào Excel chung + hoàn thiện Hộp trắng 1 (`app/cart_logic.py`, CFG, V(G), ≥ 8 unit test, ảnh coverage) + push commit.
> - **@Phong (R05):** bổ sung nốt 10 ca R05 (đủ 21 ca) + hoàn thiện Hộp trắng 2 (`app/checkout_validation.py`, CFG, V(G), ≥ 8 unit test) + Phụ lục AI + push commit.
> - **@Như (R06):** bổ sung nốt 10 ca R06 (đủ 21 ca) + hoàn thiện Hộp trắng 3 (`app/order_pricing.py`, CFG, V(G), ≥ 9 unit test) + tổng hợp Slide (mình đã làm sẵn 6 slide đầu trên Drive) + push commit.
> - **Tất cả:** đẩy thêm các lỗi tìm được lên GitHub Issues (cho đủ ≥ 10 lỗi cả nhóm) và nộp Phản tư cá nhân 1 trang vào thư mục `3_PhanTuCaNhan_va_DongGop` trên Drive nhé!
