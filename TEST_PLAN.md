# KẾ HOẠCH KIỂM THỬ – SWAG LABS (PHIÊN BẢN 1.0)

**COMP130702 – Nhóm 6 (WiggleWorm)** · Tiểu luận cuối kỳ A.2.6 · Cập nhật: **07/12/2026**

- **Đề tài chính:** Số 1 – Kiểm thử ứng dụng thương mại điện tử mẫu **Swag Labs**, Hướng A (`https://www.saucedemo.com/`)
- **Đề tài dự phòng:** Số 3 – Kiểm thử biểu mẫu và thành phần web trên DemoQA (`https://demoqa.com/`)
- **Nhóm trưởng:** Nguyễn Minh Đại (`49.01.104.027`)
- **Kho GitHub:** https://github.com/ChuongNguyenNHC/EduReg-Testing-WiggleWorm

> **Ghi chú:** Phiên bản 1.0 cập nhật từ bản nháp v0.1 (03/11/2026) nhằm đồng bộ 100% mã yêu cầu (`R01–R06`), quy ước mã ca kiểm thử (`TC-R0x-xx`), bảng rủi ro (`RR01–RR08`), ước lượng PERT (`62,67 ± 4,45 giờ`), bảng phân công 5 thành viên và bộ công cụ thống nhất (`Python 3.11 + pytest + coverage.py + Playwright + GitHub Actions`).

---

## 1. Mục tiêu

Kiểm thử toàn diện luồng mua sắm khép kín trên Swag Labs: đăng nhập/đăng xuất (`R01`) → danh mục & sắp xếp (`R02`) → chi tiết sản phẩm (`R03`) → giỏ hàng (`R04`) → biểu mẫu checkout (`R05`) → tổng kết & hoàn tất đơn hàng (`R06`).

**Mục tiêu định lượng cuối kỳ (nhóm 5 sinh viên):**
- Kiểm thử đủ **6 chức năng (`R01–R06`)**, đạt **100% bao phủ yêu cầu** trên Ma trận truy vết (RTM).
- Thiết kế và thực thi đầy đủ **≥ 104 ca kiểm thử thủ công mức thấp** (mỗi ca có tiền điều kiện, dữ liệu cụ thể, các bước và kết quả mong đợi xác định từ đặc tả trước khi chạy).
- Áp dụng **EP + BVA** cho **≥ 4 trường dữ liệu**, kèm **Bảng quyết định** (`R01`) và **Sơ đồ/Bảng chuyển trạng thái** (`R06`), cùng **≥ 2 phiên kiểm thử thăm dò có điều lệ**.
- Xây dựng và phân tích hộp trắng **3 hàm nghiệp vụ mô phỏng** (CFG đánh số nút, tính `V(G)` bằng 2 cách, tập đường cơ sở, **≥ 25 unit test** với độ bao phủ nhánh **≥ 80%**).
- Xây dựng **≥ 12 kịch bản kiểm thử tự động giao diện (Playwright, Page Object)** và tích hợp chạy CI xanh trên GitHub Actions, kèm mô tả kiểm thử hồi quy trước/sau thay đổi.
- Ghi nhận **≥ 10 báo cáo lỗi có minh chứng** trên GitHub Issues (nếu ứng dụng không đủ lỗi thật, nhóm ghi nhận trung thực và trình bày bằng chứng kiểm thử kỹ – không bịa lỗi).

---

## 2. Phạm vi

### 2.1. Trong phạm vi (In-scope)

| Mã YC | Chức năng trong phạm vi | Phụ trách | Chỉ tiêu ca thủ công | Trọng tâm kiểm thử |
| :---: | :--- | :--- | :---: | :--- |
| **R01** | Đăng nhập & Đăng xuất | Nguyễn Minh Đại | 21 (11 B7) | Tài khoản mẫu (`standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user`), trim khoảng trắng, phân biệt hoa/thường, bảo mật URL sau Logout |
| **R02** | Danh sách sản phẩm & Sắp xếp | Nguyễn Hoàng Chương | 20 (10 B7) | Hiển thị 6 sản phẩm, 4 chế độ sắp xếp tên/giá, giữ/đặt lại bộ lọc, đối chiếu `problem_user` |
| **R03** | Chi tiết sản phẩm | Nguyễn Thị Mỹ Ngân | 10 (5 B7) | Mở trang chi tiết từ ảnh/tên, đồng bộ giá & thông tin, `Add to cart` / `Remove`, `Back to products` |
| **R04** | Giỏ hàng | Nguyễn Thị Mỹ Ngân | 11 (6 B7) | Huy hiệu số lượng giỏ, danh sách `/cart.html`, `Remove`, `Continue Shopping`, `Checkout` |
| **R05** | Biểu mẫu Checkout | Lê Hoàng Phong | 21 (11 B7) | Trường bắt buộc `First Name`, `Last Name`, `Zip/Postal Code`, EP/BVA độ dài & định dạng, `Cancel` / `Continue` |
| **R06** | Xem lại đơn & Hoàn tất Checkout | Nguyễn Quỳnh Như | 21 (11 B7) | `Item total`, thuế 8% (`Tax`) làm tròn 2 chữ số, `Total`, `Finish`, `Back Home`, chuyển trạng thái |

### 2.2. Ngoài phạm vi (Out-of-scope)
- Ứng dụng di động độc lập.
- Kiểm thử tải, kiểm thử áp lực (`JMeter`, `k6`) hoặc quét lỗ hổng bảo mật (`OWASP ZAP`, `Burp`) lên máy chủ công khai `saucedemo.com` (tuân thủ đạo đức kiểm thử học phần).
- Cổng thanh toán ngân hàng thật, quản lý tồn kho và mã giảm giá thực tế.

---

## 3. Cơ sở kiểm thử, môi trường và công cụ

- **Đối tượng kiểm thử:** `https://www.saucedemo.com/` (đặc tả giả định `R01–R06` và các câu hỏi làm rõ chuẩn hóa trong Tiểu luận Mục 2).
- **Môi trường kiểm thử:** Windows 11, trình duyệt Google Chrome và Microsoft Edge phiên bản mới nhất; ghi rõ ngày chạy, người chạy, tài khoản và minh chứng cho từng ca.
- **Bộ công cụ thống nhất:**
  - **Quản lý ca kiểm thử & RTM:** Google Sheets / Excel (`docs/4_HoSoKiemThu_COMP1307_Nhom.xlsx`).
  - **Quản lý lỗi:** GitHub Issues (`.github/ISSUE_TEMPLATE/bug_report.md` và bộ nhãn `severity:*`, `priority:*`, `status:*`).
  - **Kiểm thử đơn vị & bao phủ hộp trắng:** `Python 3.11`, `pytest`, `coverage.py` (`pytest-cov`).
  - **Kiểm thử tự động giao diện:** `Playwright` (Python, mô hình Page Object Model).
  - **Tích hợp liên tục (CI):** `GitHub Actions` (`.github/workflows/ci.yml`).

---

## 4. Cách tiếp cận kiểm thử

1. **Kiểm thử tĩnh & thủ công:** Rà soát đặc tả và lập bảng câu hỏi làm rõ; áp dụng EP & BVA (bước `δ = 1 ký tự` cho trường chuỗi), Bảng quyết định rút gọn 5 luật (`R01`), Chuyển trạng thái (`R06`), và ≥ 2 phiên thăm dò có điều lệ.
2. **Hộp trắng & Kiểm thử đơn vị:** Tự hiện thực 3 hàm nghiệp vụ mô phỏng trong `app/` (Hàm 1: xử lý giỏ hàng – Ngân; Hàm 2: kiểm tra checkout – Phong; Hàm 3: tính thuế & duyệt đơn – Như). Vẽ CFG đánh số nút, tính `V(G)` bằng 2 cách, liệt kê đường cơ sở, viết ≥ 25 unit test đạt độ bao phủ nhánh ≥ 80%.
3. **Tự động hóa UI & Hồi quy:** Thiết kế ≥ 12 kịch bản Playwright theo Page Object Model (`tests/ui/`), dùng locator ổn định (`[data-test="..."]`), tích hợp CI chạy sau mỗi push/PR và minh họa ít nhất 1 lần kiểm thử hồi quy trước/sau thay đổi.

---

## 5. Tiêu chí đầu vào và tiêu chí đầu ra

- **Tiêu chí đầu vào (Entry Criteria):**
  1. Đặc tả `R01–R06` và các giả định nghiệp vụ được toàn nhóm thống nhất.
  2. Trang `https://www.saucedemo.com/` truy cập ổn định; tài khoản mẫu hoạt động bình thường.
  3. Toàn bộ ca kiểm thử trong đợt thực thi đã có mã yêu cầu, dữ liệu cụ thể và kết quả mong đợi trước khi chạy.
  4. Kho GitHub, template lỗi, bộ nhãn và thư mục minh chứng sẵn sàng.
- **Tiêu chí đầu ra (Exit Criteria):**
  1. 100% ca kiểm thử trong kế hoạch (≥ 104 ca) đã thực thi và ghi kết quả thực tế (không còn `Not run`).
  2. 100% yêu cầu `R01–R06` có ca kiểm thử liên kết trong RTM.
  3. Mọi lỗi phát hiện (đặc biệt mức Trung bình đến Nghiêm trọng) được lập GitHub Issue kèm ảnh/video minh chứng.
  4. Cả 3 hàm hộp trắng đạt ≥ 80% độ bao phủ nhánh; ≥ 25 unit test và ≥ 12 kịch bản UI chạy được; CI trên GitHub Actions có lần chạy xanh gần nhất.
  5. Báo cáo hoàn tất đánh giá trung thực các lỗi tồn tại của ứng dụng mẫu công khai (không tự đổi `Fail` thành `Pass`).

---

## 6. Phân tích rủi ro và ưu tiên (Đồng bộ Sheet `RuiRo`)

Thang điểm: `Điểm = Khả năng (K: 1–5) × Ảnh hưởng (A: 1–5)` — **Cao: 15–25**, **Trung bình: 8–14**, **Thấp: 1–7**.

| Mã | Loại | Mô tả rủi ro | K | A | Điểm | Mức độ | Biện pháp kiểm thử / Giảm thiểu |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **RR01** | SP | Lỗi tính toán Item total, thuế 8% và Total ở trang Xem lại đơn (`R06`) gây sai lệch tiền thanh toán | 3 | 5 | 15 | Cao | Rà soát kỹ với EP/BVA làm tròn 2 chữ số và viết hàm hộp trắng kiểm tra tính thuế |
| **RR02** | SP | Lỗi xác thực hoặc kiểm soát phiên cho phép bỏ qua bước đăng nhập/nhập thông tin để đặt đơn (`R01, R05, R06`) | 2 | 5 | 10 | Trung bình | Thiết kế ca kiểm thử truy cập thẳng URL (`/inventory.html`, `checkout-step-two.html`) và sơ đồ chuyển trạng thái |
| **RR03** | SP | Xung đột trạng thái giỏ hàng khi thêm/xóa nhiều lần hoặc dùng tài khoản `problem_user`, `error_user` (`R03, R04`) | 4 | 4 | 16 | Cao | Chạy đối chiếu giữa `standard_user` với `problem_user`/`error_user` và kiểm thử hộp trắng hàm giỏ hàng |
| **RR04** | SP | Biểu mẫu Checkout thiếu kiểm tra biên hoặc chấp nhận dữ liệu rỗng/khoảng trắng/ký tự đặc biệt (`R05`) | 4 | 3 | 12 | Trung bình | Áp dụng đầy đủ EP và BVA cho First Name, Last Name, Postal Code kết hợp kiểm thử hộp trắng |
| **RR05** | SP | Lỗi hiển thị ảnh sản phẩm và sai thứ tự sắp xếp theo tên/giá ở danh sách sản phẩm (`R02`) | 4 | 3 | 12 | Trung bình | Kiểm thử trên cả 4 tùy chọn sắp xếp và đối chiếu ảnh với từng tài khoản |
| **RR06** | SP | Giao diện không nhất quán giữa trang danh sách, chi tiết và giỏ hàng dẫn đến sai tên/giá sản phẩm | 2 | 4 | 8 | Trung bình | Đối chiếu dữ liệu xuyên suốt từ trang Products → Detail → Cart → Overview |
| **RR07** | DA | Thành viên thiếu đồng bộ tiến độ hoặc dồn việc vào tuần cuối làm trễ mốc nộp và thiếu lịch sử commit GitHub | 3 | 4 | 12 | Trung bình | Chia 5 GitHub Issues theo tuần, chốt mốc kiểm tra giữa chặng và phân công rõ từng phần |
| **RR08** | DA | Phụ thuộc vào đầu ra do AI gợi ý mà không kiểm chứng lại với hành vi thực tế trên Swag Labs | 3 | 4 | 12 | Trung bình | Bắt buộc chạy thực tế toàn bộ ca kiểm thử trên trình duyệt và ghi lại ví dụ AI sai vào Phụ lục B.6 |

*(Hình ma trận nhiệt 5×5 lưu tại `docs/heatmap_ruiro.png`)*

---

## 7. Phân công và chỉ tiêu theo thành viên

| Thành viên | MSSV | Chức năng & Phần phụ trách | B7 (ca) | Bản cuối (ca) | UI Auto | Unit Test | Bug Issues |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Nguyễn Minh Đại** *(Trưởng nhóm)* | 49.01.104.027 | `R01` (Đăng nhập/xuất), Bảng quyết định, EP/BVA Username/Password, Test Plan, Đặc tả `R01–R06`, Biên tập tiểu luận | 11 | 21 | ≥ 2 (đã viết 3) | 0 | ≥ 2 (đã có 3) |
| **Nguyễn Hoàng Chương** | 49.01.104.015 | `R02` (Sản phẩm & Sắp xếp), Quản trị GitHub, CI, Thăm dò P1, Hồi quy, Ghép video | 10 | 20 | 3 | 0 | ≥ 2 |
| **Nguyễn Thị Mỹ Ngân** | 50.01.104.098 | `R03` & `R04` (Chi tiết & Giỏ hàng), Hộp trắng Hàm 1, Thăm dò P2, Tổng hợp RTM | 11 | 21 | 2 | 9 | ≥ 2 |
| **Lê Hoàng Phong** | 50.01.104.117 | `R05` (Checkout form), EP/BVA chính (≥ 4 trường), Hộp trắng Hàm 2, Phụ lục AI | 11 | 21 | 3 | 8 | ≥ 2 |
| **Nguyễn Quỳnh Như** | 50.01.104.113 | `R06` (Xem lại & Hoàn tất), Chuyển trạng thái, Hộp trắng Hàm 3, Tổng hợp kết quả/lỗi & Slide | 11 | 21 | 2 | 8 | ≥ 2 |
| **Tổng cộng** | **5 SV** | **6 chức năng · 3 hàm hộp trắng · 2 kỹ thuật HĐ** | **54** | **104** | **12** | **25** | **≥ 10** |

---

## 8. Lịch trình và Ước lượng nỗ lực (PERT – Đồng bộ Sheet `UocLuong`)

| STT | Công việc chính | Phụ trách | a (giờ) | m (giờ) | b (giờ) | E = (a+4m+b)/6 | SD = (b−a)/6 |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Phân tích đặc tả, lập kế hoạch kiểm thử và thiết kế bộ 104 ca kiểm thử | Cả nhóm (Đại chủ trì kế hoạch) | 6 | 10 | 18 | 10,67 | 2,00 |
| 2 | Thực thi kiểm thử thủ công (104 ca), kiểm thử thăm dò và ghi nhận lỗi GitHub | Cả nhóm | 8 | 12 | 20 | 12,67 | 2,00 |
| 3 | Kiểm thử hộp trắng (3 hàm mô phỏng, CFG, độ bao phủ ≥ 80%) và 25 Unit Test | Ngân, Phong, Như | 6 | 9 | 16 | 9,67 | 1,67 |
| 4 | Viết 12 kịch bản tự động UI/API, cấu hình GitHub Actions CI và chạy hồi quy | Chương & Cả nhóm | 6 | 10 | 18 | 10,67 | 2,00 |
| 5 | Tổng hợp báo cáo kết quả, biên tập tiểu luận (25–40 trang) và chuẩn hóa Slide | Đại, Như & Cả nhóm | 8 | 12 | 20 | 12,67 | 2,00 |
| 6 | Quay, ghép video demo (8–12 phút), hoàn thiện phụ lục AI và đóng gói nộp LMS | Chương, Phong & Cả nhóm | 4 | 6 | 10 | 6,33 | 1,00 |
| **Tổng** | **Tổng hợp toàn dự án (`SD_tổng = √(Σ SD_i²)`)** | **Toàn đội** | **38** | **59** | **102** | **62,67** | **4,45** |

Tổng nỗ lực ước lượng của nhóm là **khoảng 62,7 ± 4,5 giờ-người** (với giả định các công việc độc lập).
