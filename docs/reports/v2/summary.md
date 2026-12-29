# EduLend – Test Report

**Đề xuất phát hành: GO: mọi requirement đều đạt**

## Kết quả theo tầng

| Tầng | Số test | Đạt | Không đạt | Thời gian |
|---|---|---|---|---|
| unit | 94 | 94 | 0 | 0.1 s |
| api | 72 | 72 | 0 | 0.7 s |
| ui | 12 | 12 | 0 | 3.4 s |
| selenium | 2 | 2 | 0 | 2.1 s |

## Requirement Traceability Matrix

| Mã | Requirement | Rủi ro | Unit | API | UI | Selenium | Không đạt | Kết luận |
|---|---|---|---|---|---|---|---|---|
| REQ-01 | Đăng nhập và đăng xuất | cao | 0 | 9 | 1 | 2 | 0 | ĐẠT |
| REQ-02 | Tìm và lọc thiết bị | thấp | 6 | 6 | 5 | 0 | 0 | ĐẠT |
| REQ-03 | Chi tiết và số lượng còn | vừa | 2 | 2 | 0 | 0 | 0 | ĐẠT |
| REQ-04 | Kiểm tra dữ liệu phiếu mượn | cao | 20 | 13 | 1 | 0 | 0 | ĐẠT |
| REQ-05 | Đặt cọc và phí trả trễ | cao | 17 | 1 | 0 | 0 | 0 | ĐẠT |
| REQ-06 | Không mượn quá số lượng còn | cao | 3 | 3 | 0 | 0 | 0 | ĐẠT |
| REQ-07 | Giới hạn 3 thiết bị đang giữ | vừa | 2 | 2 | 0 | 0 | 0 | ĐẠT |
| REQ-08 | Vòng đời phiếu mượn | cao | 30 | 3 | 3 | 0 | 0 | ĐẠT |
| REQ-09 | Phân quyền | cao | 1 | 10 | 1 | 0 | 0 | ĐẠT |
| REQ-10 | Email thông báo | vừa | 5 | 0 | 0 | 0 | 0 | ĐẠT |
| REQ-11 | Ảnh thẻ sinh viên | vừa | 8 | 7 | 1 | 0 | 0 | ĐẠT |
| REQ-12 | Hợp đồng chung của API | cao | 0 | 16 | 0 | 0 | 0 | ĐẠT |

## Test không đạt

| Requirement | Tầng | Test | Thông báo |
|---|---|---|---|
