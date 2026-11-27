# Giá trị đọc tay trên màn hình (Nhi gửi, 28/11/2026)

## Dự báo DB1 (doanh thu tháng, khoảng tin cậy mặc định của Power BI)

| Tháng | Dự báo | Cận dưới | Cận trên |
|---|---|---|---|
| 09/2018 | 846.572 | 629.826 | 1.063.319 |
| 10/2018 | 844.285 | 615.745 | 1.072.824 |
| 11/2018 | 841.997 | 602.178 | 1.081.815 |

Đọc: dự báo đi ngang, giảm nhẹ khoảng 2.300/tháng, quanh 845 nghìn. Khoảng tin cậy rộng khoảng ±26% và nở dần theo tháng, nên chỉ nói "giữ mức quanh 0,85 triệu/tháng", không nói con số chính xác.

## Key Influencers DB2 (mục tiêu: Loại đánh giá = Tiêu cực)

| Thứ tự | Yếu tố | Khả năng tiêu cực tăng |
|---|---|---|
| 1 | Tình trạng giao trễ = 1 | ×5,56 |
| 2 | Số lượng sản phẩm ≤ 0 | ×5,35 |
| 3 | Giá trị đơn hàng ≤ 0 | ×5,35 |
| 4 | Có nội dung nhận xét = 1 | ×4,34 |

Lưu ý khi viết slide:
- Yếu tố 2 và 3 là cùng một nhóm: đơn có đánh giá nhưng không có dòng sản phẩm (đơn hủy hoặc không giao được). Đây là đặc điểm dữ liệu, không phải insight. Gộp thành "đơn không giao được" hoặc lọc bỏ.
- Yếu tố 4 là quan hệ ngược: khách không hài lòng thì mới viết nhận xét. Không trình bày như nguyên nhân.
- Insight chính: **giao trễ làm khả năng đánh giá tiêu cực tăng khoảng 5,6 lần**.
- Key Influencers **không hiển thị khi Publish to web** (giới hạn của Microsoft). Bản publish thay bằng biểu đồ thanh "Tỉ lệ đánh giá tiêu cực theo mức độ giao trễ" (file DB_nhom_19_to_pub_v2.pbix); slide vẫn dùng ảnh chụp Key Influencers từ Power BI Desktop.
