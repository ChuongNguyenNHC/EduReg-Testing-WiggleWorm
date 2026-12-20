"""Hàm 3 – Tính thuế 8% & tổng đơn hàng (Phụ trách: Nguyễn Quỳnh Như).

TODO (Như): Bổ sung quy tắc kiểm tra giỏ hàng rỗng, làm tròn 2 chữ số thập phân
và duyệt trạng thái đơn hàng để phân tích CFG, V(G), đường cơ sở,
đạt >= 80% branch coverage và viết >= 8 unit test trong tests/unit/.
"""

"""Quy tắc nghiệp vụ (đặc tả giả định R06, thống nhất với các ca TC-R06-xx):
  - Chỉ tính tiền khi đơn đang ở trạng thái Xem lại đơn (S3 "OVERVIEW", trang checkout-step-two).
  - Giỏ hàng rỗng (None hoặc danh sách trống) không được tính/hoàn tất đơn.
  - Thuế suất không được âm (mặc định 8%).
  - Mỗi giá phải là số (int/float, không nhận bool, chuỗi, None) và không âm.
  - Item total = tổng giá; Tax = Item total × thuế suất; Total = Item total + Tax.
    Cả 3 giá trị làm tròn 2 chữ số thập phân theo kiểu "nửa lên" (ROUND_HALF_UP),
    tính bằng Decimal để tránh sai số dấu phẩy động (ví dụ 29.99 × 0.08 = 2.3992 → 2.40).

Đồ thị luồng điều khiển (CFG) – đánh số nút theo mã nguồn:
  N1 : if not prices                         (quyết định 1)
  N2 : raise ValueError giỏ hàng trống
  N3 : if order_status != STATUS_OVERVIEW     (quyết định 2)
  N4 : raise ValueError sai trạng thái đơn
  N5 : if tax_rate < 0                        (quyết định 3)
  N6 : raise ValueError thuế suất âm
  N7 : subtotal = Decimal("0")
  N8 : for price in prices                    (quyết định 4 – vòng lặp)
  N9 : if not _is_number(price)               (quyết định 5)
  N10: raise TypeError giá không phải số
  N11: if price < 0                           (quyết định 6)
  N12: raise ValueError giá âm
  N13: subtotal += Decimal(str(price))
  N14: làm tròn item_total, tax, total và return
  N15: nút thoát (End)
V(G) = 6 nút quyết định + 1 = 7 (xem docs/NguyenQuynhNhu_5001104113/PhanTich_HopTrang_Ham3_Nhu.md).
"""

from decimal import ROUND_HALF_UP, Decimal

TAX_RATE = 0.08
STATUS_OVERVIEW = "OVERVIEW"
CENT = Decimal("0.01")

ERR_EMPTY_CART = "Giỏ hàng trống"
ERR_INVALID_STATUS = "Chỉ tính tiền ở trạng thái Xem lại đơn (OVERVIEW)"
ERR_NEGATIVE_TAX = "Thuế suất không được âm"
ERR_PRICE_NOT_NUMBER = "Giá sản phẩm phải là số"
ERR_NEGATIVE_PRICE = "Giá sản phẩm không được âm"


def _is_number(value: object) -> bool:
    """True nếu value là int/float thật sự (bool bị loại vì bool là lớp con của int)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _round_money(value: Decimal) -> float:
    """Làm tròn 2 chữ số thập phân kiểu nửa lên, trả về float."""
    return float(value.quantize(CENT, rounding=ROUND_HALF_UP))


def calculate_order_total(
    prices: list[float] | None,
    tax_rate: float = TAX_RATE,
    order_status: str = STATUS_OVERVIEW,
) -> tuple[float, float, float]:
    """Tính (Item total, Tax, Total) cho trang Checkout: Overview (R06)."""
    if not prices:
        raise ValueError(ERR_EMPTY_CART)
    if order_status != STATUS_OVERVIEW:
        raise ValueError(ERR_INVALID_STATUS)
    if tax_rate < 0:
        raise ValueError(ERR_NEGATIVE_TAX)

    subtotal = Decimal("0")
    for price in prices:
        if not _is_number(price):
            raise TypeError(ERR_PRICE_NOT_NUMBER)
        if price < 0:
            raise ValueError(ERR_NEGATIVE_PRICE)
        subtotal += Decimal(str(price))

    item_total = Decimal(str(_round_money(subtotal)))
    tax = Decimal(str(_round_money(item_total * Decimal(str(tax_rate)))))
    return _round_money(item_total), _round_money(tax), _round_money(item_total + tax)
