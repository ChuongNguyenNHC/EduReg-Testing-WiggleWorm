# Nội dung GitHub Issue soạn sẵn – R06 (Nguyễn Quỳnh Như)

> Các lỗi dưới đây được tái hiện thật trên https://www.saucedemo.com/ ngày 21/12/2026 (Chrome, chạy bằng script Playwright). Như nên tự làm lại các bước bằng tay một lần trước khi tạo Issue. Mỗi Issue: dán phần nội dung, gắn nhãn `bug` + severity + priority + `status:new`, kéo thả ảnh trong `evidence/R06/`. Sau khi tạo, điền link Issue vào cột K của sheet BaoCaoLoi.

---
## BUG-R06-01

**Tiêu đề:** [Xem lại đơn] Item total hiển thị số thực chưa làm tròn "$57.980000000000004" khi mua Fleece Jacket + Onesie

**Nhãn:** `bug`, `severity:medium`, `priority:P2`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-14

**Điều kiện tiên quyết, dữ liệu:** Tài khoản standard_user / secret_sauce; giỏ trống

**Các bước tái hiện:**
1. Đăng nhập standard_user
2. Thêm Sauce Labs Fleece Jacket ($49.99) và Sauce Labs Onesie ($7.99)
3. Bấm biểu tượng giỏ → Checkout → nhập Nhu / Nguyen / 700000 → Continue
4. Đọc dòng Item total

**Kết quả mong đợi** (theo yêu cầu nào): `Item total: $57.98` – tiền hiển thị đúng 2 chữ số thập phân (R06, TC-R06-14)

**Kết quả thực tế:** `Item total: $57.980000000000004`; Tax `$4.64` và Total `$62.62` vẫn đúng

**Mức độ nghiêm trọng (severity):** severity:medium

**Mức độ ưu tiên (priority):** priority:P2

**Tần suất tái hiện:** Luôn luôn (4/4)

**Minh chứng:** evidence/R06/BUG-R06-01.png

**Tham chiếu:** R06, TC-R06-14, RR01, RR06
```

---
## BUG-R06-02

**Tiêu đề:** [Xem lại đơn] problem_user: Item total $79.96 không bằng tổng giá các dòng $39.98

**Nhãn:** `bug`, `severity:high`, `priority:P2`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-10

**Điều kiện tiên quyết, dữ liệu:** Tài khoản problem_user / secret_sauce; giỏ trống

**Các bước tái hiện:**
1. Đăng nhập problem_user
2. Thêm Sauce Labs Backpack ($29.99) và Sauce Labs Bike Light ($9.99)
3. Gõ URL https://www.saucedemo.com/checkout-step-two.html (nút Continue của tài khoản này không qua được do lỗi ô Last Name)
4. So sánh giá từng dòng với Item total, Tax, Total

**Kết quả mong đợi** (theo yêu cầu nào): Giống standard_user: `Item total: $39.98`, `Tax: $3.20`, `Total: $43.18` (R06, TC-R06-10)

**Kết quả thực tế:** `Item total: $79.96`, `Tax: $6.40`, `Total: $86.36` – gấp đôi tổng giá đang hiển thị

**Mức độ nghiêm trọng (severity):** severity:high

**Mức độ ưu tiên (priority):** priority:P2

**Tần suất tái hiện:** Luôn luôn (4/4)

**Minh chứng:** evidence/R06/BUG-R06-02.png

**Tham chiếu:** R06, TC-R06-10, RR01
```

---
## BUG-R06-03

**Tiêu đề:** [Hoàn tất] Cho phép Checkout và Finish khi giỏ hàng rỗng, tạo đơn $0.00

**Nhãn:** `bug`, `severity:medium`, `priority:P2`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-08

**Điều kiện tiên quyết, dữ liệu:** Tài khoản standard_user; giỏ trống

**Các bước tái hiện:**
1. Đăng nhập standard_user, không thêm sản phẩm
2. Bấm biểu tượng giỏ → Checkout
3. Nhập Nhu / Nguyen / 700000 → Continue
4. Bấm Finish

**Kết quả mong đợi** (theo yêu cầu nào): Hệ thống chặn Checkout/Finish hoặc báo giỏ hàng trống (R06, chuyển không hợp lệ X4, TC-R06-08)

**Kết quả thực tế:** Overview hiện `Total: $0.00`; Finish hiện "Thank you for your order!". Cũng xảy ra khi bấm Back sau khi hoàn tất rồi Finish lại (TC-R06-17, X3)

**Mức độ nghiêm trọng (severity):** severity:medium

**Mức độ ưu tiên (priority):** priority:P2

**Tần suất tái hiện:** Luôn luôn

**Minh chứng:** evidence/R06/BUG-R06-03.png

**Tham chiếu:** R06, TC-R06-08, TC-R06-17, RR02
```

---
## BUG-R06-04

**Tiêu đề:** [Xem lại đơn] Gõ thẳng URL checkout-step-two.html bỏ qua bước nhập thông tin mà vẫn đặt được đơn

**Nhãn:** `bug`, `severity:medium`, `priority:P2`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-09

**Điều kiện tiên quyết, dữ liệu:** Tài khoản standard_user; giỏ có 1 Sauce Labs Backpack

**Các bước tái hiện:**
1. Đăng nhập standard_user, thêm Backpack
2. Gõ URL https://www.saucedemo.com/checkout-step-two.html (không qua trang Your Information)
3. Bấm Finish

**Kết quả mong đợi** (theo yêu cầu nào): Bị đưa về Checkout: Your Information để nhập thông tin giao hàng (chuyển không hợp lệ X2, TC-R06-09)

**Kết quả thực tế:** Mở được Overview (Total $32.39) và Finish thành công, hiện "Thank you for your order!"

**Mức độ nghiêm trọng (severity):** severity:medium

**Mức độ ưu tiên (priority):** priority:P2

**Tần suất tái hiện:** Luôn luôn

**Minh chứng:** evidence/R06/BUG-R06-04.png

**Tham chiếu:** R06, TC-R06-09, RR02
```

---
## BUG-R06-05

**Tiêu đề:** [Hoàn tất] Gõ URL checkout-complete.html hiện "Thank you for your order!" khi chưa bấm Finish, giỏ vẫn còn hàng

**Nhãn:** `bug`, `severity:low`, `priority:P3`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-18

**Điều kiện tiên quyết, dữ liệu:** Tài khoản standard_user; giỏ có 1 Sauce Labs Backpack

**Các bước tái hiện:**
1. Đăng nhập standard_user, thêm Backpack
2. Gõ URL https://www.saucedemo.com/checkout-complete.html

**Kết quả mong đợi** (theo yêu cầu nào): Không hiện trang cảm ơn khi chưa đặt đơn (chuyển không hợp lệ X1, TC-R06-18)

**Kết quả thực tế:** Hiện "Checkout: Complete!" và "Thank you for your order!"; biểu tượng giỏ vẫn là 1

**Mức độ nghiêm trọng (severity):** severity:low

**Mức độ ưu tiên (priority):** priority:P3

**Tần suất tái hiện:** Luôn luôn

**Minh chứng:** evidence/R06/BUG-R06-05.png

**Tham chiếu:** R06, TC-R06-18, RR02
```

---
## BUG-R06-06

**Tiêu đề:** [Hoàn tất] error_user: bấm Finish ở trang Xem lại đơn không có phản hồi

**Nhãn:** `bug`, `severity:high`, `priority:P2`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-11

**Điều kiện tiên quyết, dữ liệu:** Tài khoản error_user / secret_sauce; giỏ trống

**Các bước tái hiện:**
1. Đăng nhập error_user, thêm Backpack → giỏ → Checkout
2. Nhập First Name = Nhu, Zip = 700000 (ô Last Name không nhận ký tự) → Continue
3. Bấm Finish

**Kết quả mong đợi** (theo yêu cầu nào): Chuyển sang Checkout: Complete! và xóa giỏ như standard_user (TC-R06-11)

**Kết quả thực tế:** Vẫn ở checkout-step-two.html, giỏ vẫn 1, không có thông báo lỗi

**Mức độ nghiêm trọng (severity):** severity:high

**Mức độ ưu tiên (priority):** priority:P2

**Tần suất tái hiện:** Luôn luôn (4/4)

**Minh chứng:** evidence/R06/BUG-R06-06.png

**Tham chiếu:** R06, TC-R06-11
```

---
## BUG-R06-07

**Tiêu đề:** [Xem lại đơn] visual_user: biểu tượng giỏ hàng bị lệch vị trí trên trang Overview

**Nhãn:** `bug`, `severity:low`, `priority:P4`, `status:new`

```markdown
**Ngày, người báo cáo:** 21/12/2026 – Nguyễn Quỳnh Như

**Đối tượng và môi trường:** https://www.saucedemo.com/ (Swag Labs), Google Chrome, cửa sổ 1280×900

**Ngữ cảnh:** Thực thi ca kiểm thử R06 – TC-R06-20

**Điều kiện tiên quyết, dữ liệu:** Tài khoản visual_user; giỏ trống

**Các bước tái hiện:**
1. Đăng nhập visual_user, thêm Backpack → giỏ → Checkout → nhập thông tin → Continue
2. So sánh bố cục trang Overview với standard_user

**Kết quả mong đợi** (theo yêu cầu nào): Biểu tượng giỏ nằm ở góc trên bên phải như standard_user (TC-R06-20)

**Kết quả thực tế:** Biểu tượng giỏ lệch xuống dưới và sang trái, đè lên vạch ngăn đầu trang; tiền và nút Cancel/Finish vẫn đúng

**Mức độ nghiêm trọng (severity):** severity:low

**Mức độ ưu tiên (priority):** priority:P4

**Tần suất tái hiện:** Luôn luôn

**Minh chứng:** evidence/R06/BUG-R06-07.png

**Tham chiếu:** R06, TC-R06-20, BUG-R02-02
```
