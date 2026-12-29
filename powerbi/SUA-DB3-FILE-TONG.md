# Sửa trang D3 trong file Power BI tổng

Người gửi: Lương Hồng Phúc (Người 3), 27/11/2026. 

## 1. Lỗi đang thấy trên link chung (trang D3)

| # | Lỗi | Ví dụ |
| --- | --- | --- |
| 1 | Slicer **Nhóm ngành** và **Cỡ hàng** không lọc thẻ **Ngày giao TB**, thẻ **Tỷ lệ giao trễ**, cột **Giao TB** của ma trận và trục X của biểu đồ phân tán | Chọn Cỡ hàng = XL: GMV đổi (13.4M → 1.8M) nhưng thẻ vẫn 12.5 ngày và 6.8%. Đúng phải là **15.2 ngày, 9.5%** |
| 2 | Thẻ **Tỷ lệ giao trễ** không đổi màu theo ngưỡng (đang màu cố định), trong khi thẻ Phí / giá hàng đổi màu đúng | Không lọc gì: 6.8% phải màu **vàng** (vì > 5%) |

## 2. Vì sao vẫn lỗi dù đã dùng PBIP mới

- `dim_product` chỉ nối với `fact_order_item`. Còn `Avg lead days` và `Late rate` tính trên `fact_order_fulfillment`, nên lọc theo sản phẩm không đi tới hai measure này. File DB3 mới đã sửa hai measure bằng `TREATAS` qua `order_id`.
- Hai measure này là **measure dùng chung** (nằm trong thư mục DB2 của bảng `_Measures`), nên file tổng đã có sẵn hai measure **cùng tên**. Khi chép trang D3 sang, visual chỉ gọi measure theo tên, nên vẫn chạy bản cũ của file tổng.
- Màu của thẻ là định dạng có điều kiện gắn trên từng visual. Khi gộp, phần gắn này bị mất, hoặc file tổng chưa có measure `Color Late rate`.

## 3. Cách sửa

### Bước 1. Sửa công thức 2 measure có sẵn

Trong bảng `_Measures`, chọn đúng measure đang có, **sửa thẳng công thức**. Không tạo measure mới trùng tên, không đổi tên measure.

```dax
Late rate =
IF (
    ISCROSSFILTERED ( dim_product ),
    CALCULATE (
        DIVIDE ( [Late orders], [Delivered orders] ),
        TREATAS ( VALUES ( fact_order_item[order_id] ), fact_order_fulfillment[order_id] )
    ),
    DIVIDE ( [Late orders], [Delivered orders] )
)
```

Định dạng: Percentage, 1 chữ số thập phân (`0.0%`).

```dax
Avg lead days =
IF (
    ISCROSSFILTERED ( dim_product ),
    CALCULATE (
        AVERAGE ( fact_order_fulfillment[lead_days] ),
        fact_order_fulfillment[is_delivered] = 1,
        TREATAS ( VALUES ( fact_order_item[order_id] ), fact_order_fulfillment[order_id] )
    ),
    CALCULATE (
        AVERAGE ( fact_order_fulfillment[lead_days] ),
        fact_order_fulfillment[is_delivered] = 1
    )
)
```

Định dạng: số thập phân, 1 chữ số (`0.0`).

Cách hoạt động:
- Khi có bộ lọc sản phẩm, measure chỉ tính các đơn có ít nhất một dòng hàng khớp bộ lọc.
- Khi **không** lọc theo sản phẩm, công thức chạy đúng bản cũ, nên **số của DB2 và các trang khác không đổi**.

Hai measure trên cần `Late orders` và `Delivered orders`. File tổng đã có sẵn hai measure này cho DB2; nếu thiếu thì thêm:

```dax
Delivered orders = SUM ( fact_order_fulfillment[is_delivered] )
Late orders = SUM ( fact_order_fulfillment[is_late] )
```

### Bước 2. Kiểm tra measure màu `Color Late rate`

Tìm `Color Late rate` trong bảng `_Measures/DB3`. Nếu chưa có thì thêm:

```dax
Color Late rate =
VAR r = [Late rate]
RETURN
    SWITCH ( TRUE (),
        ISBLANK ( r ),  "#8A94A6",
        r * 100 > 10,   "#D64545",
        r * 100 > 5,    "#E0A100",
        "#2E9E6B" )
```

Ngưỡng: đỏ khi trễ trên 10%, vàng khi trên 5%, xanh khi còn lại. Viết `r * 100 > 10` thay vì `r > 0.1` để máy cài định dạng số kiểu Việt Nam không đọc sai số thập phân.

### Bước 3. Gắn màu cho 3 thẻ Tỷ lệ giao trễ

Làm cho cả 3 thẻ: trang D3 chính, trang Chi tiết bang và trang Tooltip.

1. Chọn thẻ → **Format visual** → **Callout value** → **Color** → bấm nút **fx**.
2. **Format style**: Field value. **What field should we base this on?**: `Color Late rate`. Bấm OK.

## 4. Kiểm tra trước khi publish

| Thao tác trên trang D3 | Ngày giao TB | Tỷ lệ giao trễ | Màu thẻ trễ |
| --- | --- | --- | --- |
| Không lọc gì | 12.5 | 6.8% | vàng |
| Cỡ hàng = XL | 15.2 | 9.5% | vàng |
| Cỡ hàng = S | 11.9 | 6.4% | vàng |
| Nhóm ngành = Electronics & Computers | 13.1 | 6.9% | vàng |
| Nhóm ngành = Office & Stationery | 15.5 | 7.1% | vàng |
| Drill-through bang MA (trang Chi tiết bang) | 21.5 | 17.5% | đỏ |

Khi chọn XL, cột **Giao TB** trong ma trận và trục X của biểu đồ phân tán cũng phải đổi theo.

Các số trên đã được tính lại từ 45 CSV của kho, trong cửa sổ 01/2017 → 08/2018.

## 5. Publish

Lưu file, rồi **Publish** đè lên báo cáo cũ trong cùng workspace (chọn **Replace**). Link Publish to web giữ nguyên; bản công khai có thể mất vài phút mới cập nhật.

Cần đối chiếu thì xem file DB3 mẫu: `dashboard/DB3_dia-ly_v2_PBIP.zip` trong gói của Người 3 (measure ở `DB3_dia-ly_v2.SemanticModel/definition/tables/_Measures.tmdl`).
