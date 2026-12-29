# EduLend – Test Report

**Đề xuất phát hành: NO-GO: REQ-02 không đạt (rủi ro thấp); REQ-04 không đạt (rủi ro cao); REQ-05 không đạt (rủi ro cao); REQ-06 không đạt (rủi ro cao); REQ-07 không đạt (rủi ro vừa); REQ-09 không đạt (rủi ro cao); REQ-10 không đạt (rủi ro vừa); REQ-12 không đạt (rủi ro cao)**

## Kết quả theo tầng

| Tầng | Số test | Đạt | Không đạt | Thời gian |
|---|---|---|---|---|
| unit | 94 | 86 | 8 | 0.1 s |
| api | 72 | 59 | 13 | 0.8 s |
| ui | 12 | 10 | 2 | 14.7 s |
| selenium | 2 | 2 | 0 | 6.0 s |

## Requirement Traceability Matrix

| Mã | Requirement | Rủi ro | Unit | API | UI | Selenium | Không đạt | Kết luận |
|---|---|---|---|---|---|---|---|---|
| REQ-01 | Đăng nhập và đăng xuất | cao | 0 | 9 | 1 | 2 | 0 | ĐẠT |
| REQ-02 | Tìm và lọc thiết bị | thấp | 6 | 6 | 5 | 0 | 7 | KHÔNG ĐẠT |
| REQ-03 | Chi tiết và số lượng còn | vừa | 2 | 2 | 0 | 0 | 0 | ĐẠT |
| REQ-04 | Kiểm tra dữ liệu phiếu mượn | cao | 20 | 13 | 1 | 0 | 1 | KHÔNG ĐẠT |
| REQ-05 | Đặt cọc và phí trả trễ | cao | 17 | 1 | 0 | 0 | 2 | KHÔNG ĐẠT |
| REQ-06 | Không mượn quá số lượng còn | cao | 3 | 3 | 0 | 0 | 2 | KHÔNG ĐẠT |
| REQ-07 | Giới hạn 3 thiết bị đang giữ | vừa | 2 | 2 | 0 | 0 | 3 | KHÔNG ĐẠT |
| REQ-08 | Vòng đời phiếu mượn | cao | 30 | 3 | 3 | 0 | 0 | ĐẠT |
| REQ-09 | Phân quyền | cao | 1 | 10 | 1 | 0 | 1 | KHÔNG ĐẠT |
| REQ-10 | Email thông báo | vừa | 5 | 0 | 0 | 0 | 1 | KHÔNG ĐẠT |
| REQ-11 | Ảnh thẻ sinh viên | vừa | 8 | 7 | 1 | 0 | 0 | ĐẠT |
| REQ-12 | Hợp đồng chung của API | cao | 0 | 16 | 0 | 0 | 6 | KHÔNG ĐẠT |

## Test không đạt

| Requirement | Tầng | Test | Thông báo |
|---|---|---|---|
| REQ-05 | unit | test_edge_late_fee_decision_table[HIGH-3-10-False-500000] | AssertionError: assert 900000 == 500000 |
| REQ-05 | unit | test_edge_late_fee_decision_table[NORMAL-3-20-False-500000] | AssertionError: assert 600000 == 500000 |
| REQ-02 | unit | test_positive_match_name_ignores_case_and_spaces[laptop] | AssertionError: assert False |
| REQ-02 | unit | test_positive_match_name_ignores_case_and_spaces[  LAPTOP  ] | AssertionError: assert False |
| REQ-02 | unit | test_positive_match_name_ignores_case_and_spaces[dell] | AssertionError: assert False |
| REQ-06 | unit | test_positive_closed_loan_releases_items[reject-None] | assert 0 == 1 |
| REQ-07 | unit | test_edge_exactly_3_items_allowed | app.service.AppError: Mỗi sinh viên giữ tối đa 3 thiết bị |
| REQ-10 | unit | test_negative_rejected_action_sends_nothing | AssertionError: Expected 'send' to not have been called. Called 1 times. |
| REQ-02 | api | test_positive_search_ignores_case_and_spaces[laptop] | AssertionError: assert [] == ['Laptop Dell'] |
| REQ-02 | api | test_positive_search_ignores_case_and_spaces[  LAPTOP ] | AssertionError: assert [] == ['Laptop Dell'] |
| REQ-12 | api | test_negative_bad_available_param_is_4xx[abc] | AssertionError: status 500 != 422: {"error": "Lỗi máy chủ"} |
| REQ-12 | api | test_negative_bad_available_param_is_4xx[true] | AssertionError: status 500 != 422: {"error": "Lỗi máy chủ"} |
| REQ-12 | api | test_negative_bad_available_param_is_4xx[1.5] | AssertionError: status 500 != 422: {"error": "Lỗi máy chủ"} |
| REQ-12 | api | test_negative_very_long_id_is_4xx | AssertionError: status 500 != 404: {"error": "Lỗi máy chủ"} |
| REQ-12 | api | test_negative_options_method_is_json_4xx | AssertionError: status 501 != 405: <!DOCTYPE HTML> |
| REQ-04 | api | test_loan_validation_data_driven[edge_quantity_3] | AssertionError: status 409 != 201: {"error": "Mỗi sinh viên giữ tối đa 3 thiết bị"} |
| REQ-06 | api | test_positive_rejected_loan_releases_item | assert 0 == 1 |
| REQ-07 | api | test_edge_hold_exactly_3 | AssertionError: status 409 != 201: {"error": "Mỗi sinh viên giữ tối đa 3 thiết bị"} |
| REQ-07 | api | test_negative_fourth_item_across_loans_409 | AssertionError: status 409 != 201: {"error": "Mỗi sinh viên giữ tối đa 3 thiết bị"} |
| REQ-09 | api | test_negative_auth_other_student_cannot_view | AssertionError: status 200 != 403: {"item_id": 5, "item": "Micro không dây", "user": "sv01", "club": false, "quantity": 1, "date": "2026-12-29", "due" |
| REQ-12 | api | test_negative_bad_body_400[long-qua-sau] | AssertionError: status 500 != 400: {"error": "Lỗi máy chủ"} |
| REQ-02 | ui | test_positive_search_lowercase[chromium] | AssertionError: Locator expected to have count '1' |
| REQ-02 | ui | test_negative_no_borrow_link[chromium-het] | AssertionError: Locator expected to have count '0' |
