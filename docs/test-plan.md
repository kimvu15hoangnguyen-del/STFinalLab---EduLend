# Test Plan – EduLend v1

| Mục | Nội dung |
|---|---|
| Mục tiêu | Kiểm chứng 12 requirement của EduLend v1, tìm lỗi và đề xuất GO / NO-GO. |
| Trong phạm vi | rules.py, service.py, REST API, giao diện web trên Chromium/Chrome. |
| Ngoài phạm vi | Hiệu năng tải cao, bảo mật chuyên sâu, gửi email thật, trình duyệt khác, lưu trữ lâu dài. |
| Test level | Unit, API (tích hợp), UI (hệ thống, có end-to-end). |
| Test type | Functional, phân quyền, negative, regression, smoke. |
| Kỹ thuật | Phân vùng tương đương, giá trị biên, decision table, state transition, error guessing. |
| Môi trường | Máy cá nhân và GitHub Actions ubuntu-latest, Python 3.12, pytest, requests, Playwright, Selenium. |
| Dữ liệu | Dữ liệu gốc của app, reset trước mỗi test API/UI; data/*.json; utils/factory.py. |
| Entry criteria | App khởi động, /api/health trả 200; 2 test ví dụ PASS; requirement đã rà soát. |
| Exit criteria | 100% test đã chạy; 12/12 REQ có test; 0 test FAIL; 0 defect Critical/High còn mở; coverage app.rules >= 95%; >= 5 mutant đều bị phát hiện. |
| Sản phẩm | Test plan, test case, bộ test, report v1/v2, defect report, workflow CI. |

## Rủi ro và thứ tự ưu tiên

| Rủi ro | Requirement | Ưu tiên test |
|---|---|---|
| Sai tiền đặt cọc, phí trễ: thiệt hại tiền, tranh chấp | REQ-05 | 1 - Cao |
| Xem hoặc thao tác phiếu của người khác: lộ dữ liệu | REQ-09 | 1 - Cao |
| Cho mượn vượt số lượng, giữ sai thiết bị: hết hàng ảo | REQ-06, REQ-07 | 1 - Cao |
| Chuyển trạng thái sai: thất lạc thiết bị | REQ-08 | 1 - Cao |
| Client gửi sai gây 5xx, lộ lỗi: mất ổn định | REQ-12, REQ-04 | 1 - Cao |
| Đăng nhập, khóa tài khoản sai | REQ-01 | 1 - Cao |
| Email sai, ảnh thẻ không được kiểm: nhầm lẫn, gian lận | REQ-10, REQ-11 | 2 - Vừa |
| Tìm, lọc sai: bất tiện, có cách khác | REQ-02 | 3 - Thấp |

## Điểm chưa rõ

- REQ-01: không nói khi nào mở khóa; hiểu là khóa đến khi reset.
- REQ-02: “thiết bị còn” khi lọc được hiểu là available > 0 và đang cho mượn.
- REQ-04: không nói định dạng ngày ngoài YYYY-MM-DD có được chấp nhận không.
- REQ-05: “tổng phí trễ tối đa 500.000” áp cho cả phiếu, không phải mỗi thiết bị.
- REQ-12: ngưỡng 500 ms đo ở máy local; CI có thể chậm hơn.
