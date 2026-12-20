# Kỹ thuật Chuyển trạng thái – R06 Xem lại đơn & Hoàn tất (Nguyễn Quỳnh Như)

## 1. Các trạng thái

| Mã | Trạng thái | Trang (URL) |
| :-: | :-- | :-- |
| S0 | Giỏ hàng | `/cart.html` |
| S1 | Nhập thông tin (Your Information) | `/checkout-step-one.html` |
| S2 | Xem lại đơn (Overview) | `/checkout-step-two.html` |
| S3 | Hoàn tất (Complete) | `/checkout-complete.html` |
| S4 | Danh sách sản phẩm (Products) | `/inventory.html` |

## 2. Sơ đồ chuyển trạng thái

```mermaid
stateDiagram-v2
    [*] --> S4 : Đăng nhập
    S4 --> S0 : T8 Bấm biểu tượng giỏ
    S0 --> S4 : T9 Continue Shopping
    S0 --> S1 : T1 Checkout [giỏ ≥ 1 sản phẩm]
    S1 --> S0 : T2 Cancel
    S1 --> S1 : T3 Continue [thiếu thông tin] / báo lỗi
    S1 --> S2 : T4 Continue [đủ thông tin]
    S2 --> S4 : T5 Cancel (giữ giỏ)
    S2 --> S3 : T6 Finish / xóa giỏ
    S3 --> S4 : T7 Back Home
```

## 3. Bảng chuyển trạng thái hợp lệ

| Mã | Trạng thái nguồn | Sự kiện [điều kiện] | Hành động | Trạng thái đích | Ca kiểm thử |
| :-: | :-: | :-- | :-- | :-: | :-- |
| T1 | S0 | Checkout [giỏ ≥ 1 sản phẩm] | Mở biểu mẫu | S1 | TC-R06-01, TC-R06-15 |
| T2 | S1 | Cancel | Giữ giỏ | S0 | TC-R05-11 |
| T3 | S1 | Continue [thiếu trường bắt buộc] | Báo lỗi "... is required" | S1 | TC-R05-03…05 |
| T4 | S1 | Continue [đủ thông tin] | Hiện tóm tắt đơn | S2 | TC-R06-01…04 |
| T5 | S2 | Cancel | Giữ giỏ, không tạo đơn | S4 | TC-R06-07 |
| T6 | S2 | Finish | Tạo đơn, xóa giỏ | S3 | TC-R06-05, TC-R06-21 |
| T7 | S3 | Back Home | — | S4 | TC-R06-06 |
| T8 | S4 | Bấm biểu tượng giỏ | — | S0 | TC-R06-15 |
| T9 | S0 | Continue Shopping / Remove | Cập nhật giỏ | S4 | TC-R06-15 |

## 4. Chuyển trạng thái không hợp lệ (cần bị chặn)

| Mã | Từ → Đến | Sự kiện | Mong đợi | Ca kiểm thử |
| :-: | :-: | :-- | :-- | :-- |
| X1 | S0 → S3 | Gõ thẳng URL `checkout-complete.html` | Không hiện "Thank you…", giỏ giữ nguyên | TC-R06-18 |
| X2 | S0 → S2 | Gõ thẳng URL `checkout-step-two.html` (bỏ qua nhập thông tin) | Đưa về S1 | TC-R06-09 |
| X3 | S3 → S2 | Bấm Back trình duyệt sau khi hoàn tất | Không đặt lại được đơn cũ | TC-R06-17 |
| X4 | S0 → S1 | Checkout khi giỏ **rỗng** (vi phạm điều kiện T1) | Chặn / báo giỏ trống | TC-R06-08 |
| X5 | (chưa đăng nhập) → S2 | Gõ URL `checkout-step-two.html` | Về trang đăng nhập, báo lỗi | TC-R06-19 |

## 5. Bảng trạng thái – sự kiện (đầy đủ)

| Trạng thái \ Sự kiện | Checkout | Cancel | Continue (đủ) | Continue (thiếu) | Finish | Back Home | Biểu tượng giỏ |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| S0 Giỏ hàng | T1 → S1 (X4 nếu giỏ rỗng) | – | – | – | – | – | S0 |
| S1 Thông tin | – | T2 → S0 | T4 → S2 | T3 → S1 | – | – | S0 |
| S2 Xem lại | – | T5 → S4 | – | – | T6 → S3 | – | S0 |
| S3 Hoàn tất | – | – | – | – | – | T7 → S4 | S0 |
| S4 Products | – | – | – | – | – | – | T8 → S0 |

("–" = sự kiện không có trên trang đó.)

## 6. Độ bao phủ
- **Phủ trạng thái:** 5/5 trạng thái.
- **Phủ chuyển hợp lệ (0-switch):** 9/9 chuyển T1–T9 có ít nhất 1 ca kiểm thử.
- **Chuyển không hợp lệ:** 5 ca X1–X5.
- Đường kiểm thử dài nhất (1-switch): S4 –T8→ S0 –T1→ S1 –T4→ S2 –T6→ S3 –T7→ S4 (TC-R06-05 + TC-R06-06, kịch bản tự động `test_r06_finish_then_back_home`).
