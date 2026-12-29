"""Tạo body phiếu mượn hợp lệ; test chỉ ghi phần cần thay đổi."""
import base64
from datetime import date, timedelta

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 32
JPG = b"\xff\xd8\xff" + b"0" * 32


def day(offset=0):
    return (date.today() + timedelta(days=offset)).isoformat()


def photo(name="the.png", content=PNG):
    return {"name": name, "content": base64.b64encode(content).decode()}


def loan(**changes):
    """Mặc định: 1 Micro không dây (NORMAL), nhận hôm nay, mượn 3 ngày."""
    body = {"item_id": 5, "quantity": 1, "date": day(), "days": 3, "purpose": "Thực hành môn Kiểm thử"}
    body.update(changes)
    return body
