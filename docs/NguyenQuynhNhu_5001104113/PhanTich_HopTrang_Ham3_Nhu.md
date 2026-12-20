# Phân tích hộp trắng – Hàm 3: `calculate_order_total` (Nguyễn Quỳnh Như)

Tệp: `app/order_pricing.py` · Unit test: `tests/unit/test_order_pricing.py`

## 1. Quy tắc nghiệp vụ (đặc tả giả định R06)
- Chỉ tính tiền khi đơn đang ở trạng thái **Xem lại đơn** (`OVERVIEW`, trang `checkout-step-two.html`).
- Giỏ hàng rỗng (`[]` hoặc `None`) không được tính/hoàn tất đơn.
- Thuế suất không được âm (mặc định **8%**).
- Mỗi giá phải là số (`int`/`float`; không nhận `bool`, chuỗi, `None`) và **không âm**.
- `Item total = Σ giá`; `Tax = Item total × thuế suất`; `Total = Item total + Tax`. Cả 3 làm tròn **2 chữ số thập phân kiểu nửa lên** (`ROUND_HALF_UP`, tính bằng `Decimal`), ví dụ `29.99 × 0.08 = 2.3992 → 2.40`.

## 2. Đồ thị luồng điều khiển (CFG)

| Nút | Nội dung |
| :-: | :-- |
| N1 | `if not prices` |
| N2 | `raise ValueError("Giỏ hàng trống")` |
| N3 | `if order_status != STATUS_OVERVIEW` |
| N4 | `raise ValueError` sai trạng thái đơn |
| N5 | `if tax_rate < 0` |
| N6 | `raise ValueError("Thuế suất không được âm")` |
| N7 | `subtotal = Decimal("0")` |
| N8 | `for price in prices` (điều kiện lặp) |
| N9 | `if not _is_number(price)` |
| N10 | `raise TypeError("Giá sản phẩm phải là số")` |
| N11 | `if price < 0` |
| N12 | `raise ValueError("Giá sản phẩm không được âm")` |
| N13 | `subtotal += Decimal(str(price))` (quay lại N8) |
| N14 | Làm tròn `item_total`, `tax`, `total` và `return` |
| N15 | Nút thoát (End) |

```mermaid
flowchart TD
    N1{N1} -- T --> N2 --> N15
    N1 -- F --> N3{N3}
    N3 -- T --> N4 --> N15
    N3 -- F --> N5{N5}
    N5 -- T --> N6 --> N15
    N5 -- F --> N7 --> N8{N8}
    N8 -- còn phần tử --> N9{N9}
    N8 -- hết phần tử --> N14 --> N15
    N9 -- T --> N10 --> N15
    N9 -- F --> N11{N11}
    N11 -- T --> N12 --> N15
    N11 -- F --> N13 --> N8
```

Danh sách 20 cạnh: 1→2, 1→3, 2→15, 3→4, 3→5, 4→15, 5→6, 5→7, 6→15, 7→8, 8→9, 8→14, 9→10, 9→11, 10→15, 11→12, 11→13, 12→15, 13→8, 14→15.

## 3. Độ phức tạp chu trình V(G) – tính bằng 2 cách
- **Cách 1 (đồ thị):** N = 15 nút, E = 20 cạnh → V(G) = E − N + 2 = 20 − 15 + 2 = **7**.
- **Cách 2 (nút quyết định):** P = 6 (N1, N3, N5, N8, N9, N11) → V(G) = P + 1 = **7**.

→ Cần tối thiểu **7 đường cơ sở độc lập** (7 ca kiểm thử) để phủ mọi cạnh.

## 4. Tập đường cơ sở và unit test tương ứng

| Đường | Dãy nút | Dữ liệu vào | Kết quả mong đợi | Unit test |
| :-: | :-- | :-- | :-- | :-- |
| P1 | 1-3-5-7-8-9-11-13-8-14-15 | `[29.99]` | `(29.99, 2.40, 32.39)` | `test_p1_single_item_backpack` |
| P2 | 1-2-15 | `[]`, `None` | ValueError "Giỏ hàng trống" | `test_p2_empty_cart_raises` |
| P3 | 1-3-4-15 | `[29.99]`, `order_status="COMPLETE"` (và `CART`, `INFORMATION`, `overview`) | ValueError sai trạng thái | `test_p3_wrong_order_status_raises` |
| P4 | 1-3-5-6-15 | `[29.99]`, `tax_rate=-0.08` | ValueError thuế âm | `test_p4_negative_tax_rate_raises` |
| P5 | 1-3-5-7-8-9-11-13-8-9-10-15 | `[9.99, "29.99"]` (và `None`, `True`) | TypeError | `test_p5_price_not_number_raises` |
| P6 | 1-3-5-7-8-9-11-13-8-9-11-12-15 | `[29.99, -0.01]` | ValueError giá âm | `test_p6_negative_price_raises` |
| P7 | 1-3-5-7-(8-9-11-13)×3-8-14-15 | `[29.99, 9.99, 15.99]` | `(55.97, 4.48, 60.45)` | `test_p7_multiple_items_loop_three_times` |

> **Ghi chú:** Cạnh 8→14 với 0 vòng lặp là **không khả thi** (vì N1 đã chặn giỏ rỗng), nên mọi đường cơ sở đi qua vòng lặp ít nhất 1 lần. P7 là đường lặp nhiều lần, giúp phát hiện lỗi cộng dồn.

**Ca biên / làm tròn bổ sung (EP/BVA):**

| Unit test | Dữ liệu | Mong đợi | Ý nghĩa |
| :-- | :-- | :-- | :-- |
| `test_rounding_down_case` | `[15.99, 7.99]` | `(23.98, 1.92, 25.90)` | Làm tròn xuống 1.9184 → 1.92 (TC-R06-12) |
| `test_highest_price_and_full_catalog` | `[49.99]`; cả 6 sản phẩm | `(49.99, 4.00, 53.99)`; `(129.94, 10.40, 140.34)` | Biên trên giá (TC-R06-04) và số lượng (TC-R06-13) |
| `test_zero_price_and_zero_tax_boundaries` | `[0]`; `tax_rate=0` | `(0.0, 0.0, 0.0)`; `(15.5, 0.0, 15.5)` | Biên dưới hợp lệ (0) |
| `test_round_half_up_not_bankers_rounding` | `[26.75]`, `tax_rate=0.10` | `(26.75, 2.68, 29.43)` | Làm tròn nửa lên 2.675 → 2.68 |

## 5. Kết quả đo độ bao phủ
Lệnh: `python -m pytest tests/unit/test_order_pricing.py --cov=app.order_pricing --cov-branch --cov-report=term-missing`

| Tệp | Câu lệnh | Nhánh | Bỏ sót | Độ bao phủ |
| :-- | :-: | :-: | :-: | :-: |
| `app/order_pricing.py` | 30 | 12 | 0 | **100%** (≥ 80%) |

11 hàm test (17 lượt chạy do tham số hóa) → **17 passed**. Ảnh minh chứng: `evidence/R06/R06_unit_test_coverage.png`.
