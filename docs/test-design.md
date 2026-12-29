# Thiết kế test

## EP / BVA cho REQ-04

| Trường | Lớp hợp lệ | Lớp không hợp lệ | Giá trị biên |
|---|---|---|---|
| quantity | 1–3, số nguyên | <1, >3, chuỗi, bool | 0, 1, 3, 4 |
| date | D .. D+7 | quá khứ, > D+7, sai định dạng | D-1, D, D+7, D+8 |
| days | 1–14 | <1, >14 | 0, 1, 14, 15 |
| purpose (đã bỏ trắng hai đầu) | 10–200 ký tự | <10, >200, không phải chuỗi | 9, 10, 200, 201 |

## Decision table REQ-05

| Mức | CLB | Đặt cọc (n thiết bị) | Phí trễ |
|---|---|---|---|
| HIGH | không | 500.000 x n | 30.000 x n x ngày trễ, tối đa 500.000 |
| HIGH | có | 250.000 x n | 30.000 x n x (ngày trễ - 1), tối đa 500.000 |
| NORMAL | không | 100.000 x n | 10.000 x n x ngày trễ, tối đa 500.000 |
| NORMAL | có | 50.000 x n | 10.000 x n x (ngày trễ - 1), tối đa 500.000 |

## State table REQ-08

| Trạng thái | approve | reject | cancel | handover | return |
|---|---|---|---|---|---|
| REQUESTED | APPROVED | REJECTED | CANCELLED | 409 | 409 |
| APPROVED | 409 | 409 | CANCELLED | BORROWED | 409 |
| REJECTED | 409 | 409 | 409 | 409 | 409 |
| CANCELLED | 409 | 409 | 409 | 409 | 409 |
| BORROWED | 409 | 409 | 409 | 409 | RETURNED |
| RETURNED | 409 | 409 | 409 | 409 | 409 |

## Charter khám phá

| Charter | Thời lượng, tài khoản | Điểm cần chú ý |
|---|---|---|
| Khám phá form mượn bằng giá trị biên và dữ liệu sai để tìm lỗi kiểm tra dữ liệu, giới hạn số lượng | 30 phút, sv01 và sv02 | Giữ đúng 3 thiết bị bị chặn; phiếu bị từ chối vẫn giữ thiết bị. |
| Khám phá tìm kiếm, phân quyền bằng hai tài khoản và đổi id để tìm lộ dữ liệu | 30 phút, sv01, sv02, staff | Tìm chữ thường không ra; sv02 đọc được phiếu sv01; Máy ảnh hết vẫn có link Mượn. |
