# Defect Report – EduLend v1

## DEF-01 Tìm thiết bị phân biệt hoa thường

| Trường | Nội dung |
|---|---|
| Requirement | REQ-02 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | GET /api/items?q=laptop |
| Expected | Trả Laptop Dell |
| Actual | items rỗng, total 0 |
| Root cause | rules.py → match_name: `return keyword.strip() in name`. Không chuẩn hóa chữ hoa/thường. |
| Severity | Minor |
| Priority | Medium |
| Fix & Regression | keyword.strip().casefold() in name.casefold(); chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_positive_match_name_ignores_case_and_spaces; test_positive_search_ignores_case_and_spaces; test_positive_search_lowercase |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-02 Trần phí trễ 500.000 đ tính theo từng thiết bị

| Trường | Nội dung |
|---|---|
| Requirement | REQ-05 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | late_fee("HIGH", 3, 10, False) |
| Expected | 500.000 |
| Actual | 900.000 |
| Root cause | rules.py → late_fee: `min(late_days * LATE_PRICE[level], MAX_LATE_FEE) * quantity`. Nhân số lượng sau khi đã chặn trần. |
| Severity | Critical |
| Priority | High |
| Fix & Regression | min(late_days * LATE_PRICE[level] * quantity, MAX_LATE_FEE); chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_edge_late_fee_decision_table[HIGH-3-10-...], [NORMAL-3-20-...] |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-03 Phiếu bị từ chối vẫn giữ thiết bị

| Trường | Nội dung |
|---|---|
| Requirement | REQ-06 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | sv01 mượn Loa; staff reject; GET /api/items/6 |
| Expected | available = 1 |
| Actual | available = 0 |
| Root cause | service.py → MemoryRepo.holding: `x["status"] not in ("CANCELLED", "RETURNED")`. Thiếu REJECTED. |
| Severity | Major |
| Priority | High |
| Fix & Regression | Thêm "REJECTED"; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_positive_closed_loan_releases_items[reject]; test_positive_rejected_loan_releases_item |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-04 Không mượn được đúng 3 thiết bị

| Trường | Nội dung |
|---|---|
| Requirement | REQ-07 (ảnh hưởng REQ-04) |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | sv01 POST /api/loans quantity=3 |
| Expected | 201 |
| Actual | 409 “Mỗi sinh viên giữ tối đa 3 thiết bị” |
| Root cause | service.py → create: `held + data["quantity"] >= MAX_ITEMS`. Sai biên: >= thay vì >. |
| Severity | Major |
| Priority | High |
| Fix & Regression | held + data["quantity"] > MAX_ITEMS; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_edge_exactly_3_items_allowed; test_edge_hold_exactly_3; test_negative_fourth_item_across_loans_409; edge_quantity_3 |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-05 Thao tác duyệt bị 409 vẫn gửi email

| Trường | Nội dung |
|---|---|
| Requirement | REQ-10 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | sv01 tạo rồi hủy phiếu; staff approve |
| Expected | 409, không email |
| Actual | 409 nhưng mailer.send được gọi 1 lần |
| Root cause | service.py → review: `self.notify(...) đứng trước self.change(...)`. Gửi trước khi kiểm tra trạng thái. |
| Severity | Major |
| Priority | Medium |
| Fix & Regression | Đổi thứ tự: change rồi mới notify; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_rejected_action_sends_nothing |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-06 Sinh viên xem được phiếu của người khác

| Trường | Nội dung |
|---|---|
| Requirement | REQ-09 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | sv01 tạo phiếu; sv02 GET /api/loans/1 |
| Expected | 403 |
| Actual | 200 kèm toàn bộ phiếu |
| Root cause | server.py → loan_get: `return 200, SERVICE.loan(loan_id)`. Không kiểm tra chủ phiếu (BOLA). |
| Severity | Critical |
| Priority | High |
| Fix & Regression | Không phải STAFF và khác chủ → 403; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_auth_other_student_cannot_view |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-07 available không phải số làm server trả 500

| Trường | Nội dung |
|---|---|
| Requirement | REQ-12 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | GET /api/items?available=abc |
| Expected | 422 JSON |
| Actual | 500 “Lỗi máy chủ” |
| Root cause | server.py → items: `int(self.query.get("available") or "0") == 1`. int() ném ValueError. |
| Severity | Major |
| Priority | High |
| Fix & Regression | Chỉ nhận "0", "1"; khác → 422; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_bad_available_param_is_4xx[abc\|true\|1.5] |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-08 Id quá dài hoặc JSON lồng quá sâu gây 500

| Trường | Nội dung |
|---|---|
| Requirement | REQ-12 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | GET /api/items/999…(5000 số); POST /api/loans với 100.000 dấu [ |
| Expected | 404; 400 |
| Actual | 500 |
| Root cause | server.py → route, read_json: `int(g) if g.isdigit() else g ; except ValueError`. int() giới hạn 4300 chữ số; json.loads ném RecursionError. |
| Severity | Minor |
| Priority | Medium |
| Fix & Regression | Giới hạn độ dài id; bắt thêm RecursionError; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_very_long_id_is_4xx; test_negative_bad_body_400[long-qua-sau] |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-09 OPTIONS (và HEAD) trả 501 dạng HTML

| Trường | Nội dung |
|---|---|
| Requirement | REQ-12 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | OPTIONS /api/items |
| Expected | 405 JSON |
| Actual | 501 text/html |
| Root cause | server.py → Handler: `do_GET = do_POST = ... = handle_any`. Thiếu do_OPTIONS, do_HEAD nên rơi về trang lỗi mặc định. |
| Severity | Minor |
| Priority | Low |
| Fix & Regression | Thêm do_OPTIONS, do_HEAD; HEAD không ghi body; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_options_method_is_json_4xx |
| Trạng thái | Fixed, đã retest ở v2 |

## DEF-10 Thiết bị hết vẫn có link Mượn

| Trường | Nội dung |
|---|---|
| Requirement | REQ-02 |
| Môi trường | EduLend v1, Python 3.12, Chromium |
| Điều kiện trước | Dữ liệu gốc (vừa reset) |
| Các bước | Mở trang chủ, xem thẻ Máy ảnh |
| Expected | Không có link Mượn |
| Actual | Có link “Mượn Máy ảnh” |
| Root cause | web.py → HOME: `${p.active?`<a href=...`. Chỉ kiểm tra active, bỏ qua available. |
| Severity | Minor |
| Priority | Medium |
| Fix & Regression | p.active && p.available; chạy lại toàn bộ 4 tầng |
| Bằng chứng | test_negative_no_borrow_link[het] |
| Trạng thái | Fixed, đã retest ở v2 |
