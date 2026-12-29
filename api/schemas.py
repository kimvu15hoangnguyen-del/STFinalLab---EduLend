"""JSON Schema và hàm kiểm tra đủ 5 lớp của một response."""
from jsonschema import validate

ITEM = {"type": "object", "additionalProperties": False,
        "required": ["id", "name", "category", "level", "stock", "active", "available"],
        "properties": {"id": {"type": "integer"}, "name": {"type": "string"},
                       "category": {"enum": ["COMPUTER", "VIDEO", "AUDIO"]}, "level": {"enum": ["HIGH", "NORMAL"]},
                       "stock": {"type": "integer", "minimum": 0}, "active": {"type": "boolean"},
                       "available": {"type": "integer", "minimum": 0}}}
ITEMS = {"type": "object", "required": ["items", "total"],
         "properties": {"items": {"type": "array", "items": ITEM}, "total": {"type": "integer"}}}
USER = {"type": "object", "additionalProperties": False, "required": ["username", "name", "role", "club"],
        "properties": {"username": {"type": "string"}, "name": {"type": "string"},
                       "role": {"enum": ["STUDENT", "STAFF"]}, "club": {"type": "boolean"}}}
LOAN = {"type": "object",
        "required": ["id", "item_id", "item", "user", "club", "quantity", "date", "due", "purpose",
                     "late_fee", "deposit", "status"],
        "properties": {"id": {"type": "integer"}, "quantity": {"type": "integer", "minimum": 1, "maximum": 3},
                       "deposit": {"type": "integer", "minimum": 0}, "late_fee": {"type": "integer", "minimum": 0},
                       "status": {"enum": ["REQUESTED", "APPROVED", "REJECTED", "CANCELLED", "BORROWED", "RETURNED"]}}}
ERROR = {"type": "object", "required": ["error"],
         "properties": {"error": {"type": "string"}, "fields": {"type": "object"}}}


def check(res, status, schema=None, max_ms=500):
    """1 status, 2 header, 3 thời gian, 4 schema; lớp 5 (giá trị) do từng test assert trên body trả về."""
    assert res.status_code == status, f"status {res.status_code} != {status}: {res.text[:200]}"
    assert res.headers["Content-Type"].startswith("application/json"), res.headers["Content-Type"]
    assert res.elapsed.total_seconds() * 1000 < max_ms, "phản hồi chậm"
    body = res.json()
    validate(body, schema or (ERROR if status >= 400 else {"type": "object"}))
    return body
