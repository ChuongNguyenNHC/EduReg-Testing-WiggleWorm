# Nhóm 6 – WiggleWorm | COMP1307 – Kiểm thử phần mềm cơ bản

Tiểu luận cuối kỳ (A.2.6) – Học kỳ I, năm học 2026–2027 (ĐH Sư phạm TP.HCM).

- **Đề tài chính (Hướng A):** Kiểm thử ứng dụng thương mại điện tử mẫu **Swag Labs** (`https://www.saucedemo.com/`)
- **Đề tài dự phòng:** Kiểm thử biểu mẫu và thành phần web DemoQA (`https://demoqa.com/`)
- **Kế hoạch kiểm thử:** [TEST_PLAN.md (v1.0)](TEST_PLAN.md)

## Thành viên nhóm (5 sinh viên)

| Thành viên | MSSV | Vai trò & Phần phụ trách |
| :--- | :---: | :--- |
| **Nguyễn Minh Đại** | 49.01.104.027 | Nhóm trưởng; `R01` (Đăng nhập & Đăng xuất), Bảng quyết định, EP/BVA, Test Plan, Đặc tả `R01–R06`, Biên tập tiểu luận |
| **Nguyễn Hoàng Chương** | 49.01.104.015 | `R02` (Sản phẩm & Sắp xếp), Quản trị GitHub, GitHub Actions CI, Kiểm thử thăm dò, Hồi quy, Video demo |
| **Nguyễn Thị Mỹ Ngân** | 50.01.104.098 | `R03` & `R04` (Chi tiết & Giỏ hàng), Hộp trắng Hàm 1 (`app/cart_logic.py`), Kiểm thử thăm dò, Ma trận RTM |
| **Lê Hoàng Phong** | 50.01.104.117 | `R05` (Biểu mẫu Checkout), EP/BVA chính, Hộp trắng Hàm 2 (`app/checkout_validation.py`), Phụ lục AI |
| **Nguyễn Quỳnh Như** | 50.01.104.113 | `R06` (Xem lại & Hoàn tất), Chuyển trạng thái, Hộp trắng Hàm 3 (`app/order_pricing.py`), Tổng hợp báo cáo lỗi & Slide |

## Cấu trúc thư mục kho mã nguồn

```text
EduReg-Testing-WiggleWorm/
├── README.md                  # Hướng dẫn cài đặt & chạy kiểm thử
├── TEST_PLAN.md               # Kế hoạch kiểm thử (v1.0)
├── pytest.ini                 # Cấu hình pytest
├── requirements.txt           # Danh sách thư viện Python (pytest, pytest-cov, playwright)
├── app/                       # 3 hàm nghiệp vụ mô phỏng phục vụ kiểm thử hộp trắng
│   ├── cart_logic.py          # Hàm 1: Xử lý giỏ hàng (Ngân)
│   ├── checkout_validation.py # Hàm 2: Kiểm tra dữ liệu checkout (Phong)
│   └── order_pricing.py       # Hàm 3: Tính thuế 8% & tổng đơn (Như)
├── tests/
│   ├── unit/                  # Kiểm thử đơn vị & độ bao phủ nhánh (pytest-cov)
│   └── ui/                    # Kiểm thử tự động giao diện theo Page Object Model (Playwright)
│       ├── pages/
│       │   └── login_page.py
│       └── test_r01_login.py
├── docs/                      # Hồ sơ kiểm thử Excel & Ma trận nhiệt rủi ro 5x5
├── evidence/                  # Ảnh chụp minh chứng lỗi trên saucedemo.com
└── .github/
    ├── ISSUE_TEMPLATE/        # Mẫu báo cáo lỗi bug_report.md
    ├── tao-nhan.sh            # Script tạo nhãn severity/priority/status
    └── workflows/
        └── ci.yml             # GitHub Actions chạy Unit Test + Coverage + Playwright UI Test
```

## Hướng dẫn cài đặt và chạy kiểm thử trên máy mới

**Yêu cầu:** Python `3.11+`

```bash
# 1. Cài đặt thư viện Python và trình duyệt Chromium cho Playwright
pip install -r requirements.txt
playwright install chromium

# 2. Chạy kiểm thử đơn vị và đo độ bao phủ nhánh (tạo báo cáo HTML tại htmlcov/)
python -m pytest tests/unit -v --cov=app --cov-branch --cov-report=term-missing --cov-report=html

# 3. Chạy kiểm thử tự động giao diện (Playwright)
python -m pytest tests/ui -v --browser chromium
```

## Quy ước làm việc & đạo đức kiểm thử
- Chỉ thực hiện kiểm thử chức năng thông thường trên `https://www.saucedemo.com/` bằng tài khoản mẫu và dữ liệu giả.
- Không chạy công cụ kiểm thử tải (`JMeter`, `k6`) hoặc quét bảo mật lên trang công khai.
- Không đưa mật khẩu, khóa API hay dữ liệu cá nhân thật lên kho GitHub.
