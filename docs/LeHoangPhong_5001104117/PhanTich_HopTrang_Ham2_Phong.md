# Phân tích hộp trắng – Hàm 2: `validate_checkout_info` (Lê Hoàng Phong)

Tệp: `app/checkout_validation.py` · Unit test: `tests/unit/test_checkout_validation.py`

## 1. Quy tắc nghiệp vụ (đặc tả giả định R05)
- First Name, Last Name: bắt buộc; sau khi cắt khoảng trắng đầu/cuối dài **1–50 ký tự**.
- Postal Code: bắt buộc; sau khi cắt khoảng trắng đầu/cuối gồm **đúng 6 chữ số 0–9**.
- Kiểm tra lần lượt First Name → Last Name → Postal Code, gặp lỗi đầu tiên thì dừng.

## 2. Đồ thị luồng điều khiển (CFG)

| Nút | Nội dung |
| :-: | :-- |
| N1 | Chuẩn hóa 3 đầu vào (`None` → `""`, `strip()`) |
| N2 | `if not first` |
| N3 | return `(False, "First Name is required")` |
| N4 | `if len(first) > 50` |
| N5 | return `(False, "First Name must be 1-50 characters")` |
| N6 | `if not last` |
| N7 | return `(False, "Last Name is required")` |
| N8 | `if len(last) > 50` |
| N9 | return `(False, "Last Name must be 1-50 characters")` |
| N10 | `if not postal` |
| N11 | return `(False, "Postal Code is required")` |
| N12 | `if not POSTAL_PATTERN.fullmatch(postal)` |
| N13 | return `(False, "Postal Code must be exactly 6 digits")` |
| N14 | return `(True, "OK")` |
| N15 | Nút thoát (End) |

```mermaid
flowchart TD
    N1 --> N2{N2}
    N2 -- T --> N3 --> N15
    N2 -- F --> N4{N4}
    N4 -- T --> N5 --> N15
    N4 -- F --> N6{N6}
    N6 -- T --> N7 --> N15
    N6 -- F --> N8{N8}
    N8 -- T --> N9 --> N15
    N8 -- F --> N10{N10}
    N10 -- T --> N11 --> N15
    N10 -- F --> N12{N12}
    N12 -- T --> N13 --> N15
    N12 -- F --> N14 --> N15
```

## 3. Độ phức tạp chu trình V(G) – tính bằng 2 cách
- Cách 1 (đồ thị): N = 15 nút, E = 20 cạnh → V(G) = E − N + 2 = 20 − 15 + 2 = **7**.
- Cách 2 (nút quyết định): P = 6 (N2, N4, N6, N8, N10, N12) → V(G) = P + 1 = **7**.

## 4. Tập đường cơ sở và unit test tương ứng

| Đường | Dãy nút | Dữ liệu vào | Kết quả mong đợi | Unit test |
| :-: | :-- | :-- | :-- | :-- |
| P1 | 1-2-4-6-8-10-12-14 | `"Phong","Le","700000"` | `(True,"OK")` | `test_p1_valid_input_returns_ok` |
| P2 | 1-2-3 | `"","Le","700000"` | First Name is required | `test_p2_empty_first_name` |
| P3 | 1-2-4-5 | `"a"*51,"Le","700000"` | First Name must be 1-50 characters | `test_p3_first_name_over_50_chars` |
| P4 | 1-2-4-6-7 | `"Phong","   ","700000"` | Last Name is required | `test_p4_whitespace_only_last_name` |
| P5 | 1-2-4-6-8-9 | `"Phong","b"*51,"700000"` | Last Name must be 1-50 characters | `test_p5_last_name_over_50_chars` |
| P6 | 1-2-4-6-8-10-11 | `"Phong","Le",None` | Postal Code is required | `test_p6_missing_postal_code` |
| P7 | 1-2-4-6-8-10-12-13 | `"Phong","Le","abcdef"` (và `70000`, `7000000`) | Postal Code must be exactly 6 digits | `test_p7_postal_code_wrong_format` |
| Biên | – | tên 1 và 50 ký tự, `"000000"`, `" 700000 "` | `(True,"OK")` | `test_boundary_values_and_trimming_are_accepted` |

## 5. Kết quả đo độ bao phủ
Lệnh: `python -m pytest tests/unit/test_checkout_validation.py --cov=app.checkout_validation --cov-branch --cov-report=term-missing`

| Tệp | Câu lệnh | Nhánh | Bỏ sót | Độ bao phủ |
| :-- | :-: | :-: | :-: | :-: |
| `app/checkout_validation.py` | 26 | 12 | 0 | **100%** (≥ 80%) |
