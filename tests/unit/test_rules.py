from datetime import date, timedelta

import pytest

from app import rules

TODAY = date(2026, 12, 28)


# Ví dụ mẫu: giữ lại, rồi viết tiếp các test của em
@pytest.mark.smoke
@pytest.mark.req("REQ-05")
def test_positive_deposit_high_value_item():
    assert rules.deposit("HIGH", 1, False) == 500_000


@pytest.mark.req("REQ-05")
@pytest.mark.parametrize("level,quantity,club,expected", [
    ("HIGH", 2, False, 1_000_000), ("HIGH", 2, True, 500_000), ("NORMAL", 3, False, 300_000), ("NORMAL", 1, True, 50_000)])
def test_positive_deposit_decision_table(level, quantity, club, expected):
    assert rules.deposit(level, quantity, club) == expected


@pytest.mark.req("REQ-05")
@pytest.mark.parametrize("level,quantity,late,club,expected", [
    ("HIGH", 1, -1, False, 0), ("HIGH", 1, 0, False, 0), ("HIGH", 1, 1, False, 30_000), ("NORMAL", 2, 3, False, 60_000),
    ("HIGH", 1, 1, True, 0), ("HIGH", 1, 2, True, 30_000), ("NORMAL", 1, 0, True, 0),
    ("HIGH", 1, 17, False, 500_000), ("HIGH", 3, 10, False, 500_000), ("NORMAL", 3, 20, False, 500_000)])
def test_edge_late_fee_decision_table(level, quantity, late, club, expected):
    assert rules.late_fee(level, quantity, late, club) == expected


def data(**changes):
    body = {"quantity": 1, "date": TODAY.isoformat(), "days": 3, "purpose": "x" * 10}
    body.update(changes)
    return body


@pytest.mark.req("REQ-04")
@pytest.mark.parametrize("field,value,valid", [
    ("quantity", 0, False), ("quantity", 1, True), ("quantity", 3, True), ("quantity", 4, False),
    ("quantity", True, False), ("days", 0, False), ("days", 1, True), ("days", 14, True), ("days", 15, False),
    ("purpose", "x" * 9, False), ("purpose", "x" * 10, True), ("purpose", "x" * 200, True),
    ("purpose", "x" * 201, False), ("purpose", "   short   ", False)])
def test_edge_loan_field_boundaries(field, value, valid):
    assert (field not in rules.loan_errors(data(**{field: value}), TODAY)) is valid


@pytest.mark.req("REQ-04")
@pytest.mark.parametrize("offset,valid", [(-1, False), (0, True), (7, True), (8, False)])
def test_edge_pickup_date_boundaries(offset, valid):
    day = (TODAY + timedelta(days=offset)).isoformat()
    assert ("date" not in rules.loan_errors(data(date=day), TODAY)) is valid


STATES = ["REQUESTED", "APPROVED", "REJECTED", "CANCELLED", "BORROWED", "RETURNED"]
ACTIONS = ["approve", "reject", "cancel", "handover", "return"]
ALLOWED = {("REQUESTED", "approve"): "APPROVED", ("REQUESTED", "reject"): "REJECTED",
           ("REQUESTED", "cancel"): "CANCELLED", ("APPROVED", "cancel"): "CANCELLED",
           ("APPROVED", "handover"): "BORROWED", ("BORROWED", "return"): "RETURNED"}


@pytest.mark.req("REQ-08")
@pytest.mark.parametrize("action", ACTIONS)
@pytest.mark.parametrize("state", STATES)
def test_edge_state_table(state, action):
    assert rules.next_status(state, action) == ALLOWED.get((state, action))


@pytest.mark.req("REQ-02")
@pytest.mark.parametrize("keyword", ["Laptop", "laptop", "  LAPTOP  ", "dell", ""])
def test_positive_match_name_ignores_case_and_spaces(keyword):
    assert rules.match_name("Laptop Dell", keyword)


@pytest.mark.req("REQ-02")
def test_negative_match_name_other_word():
    assert not rules.match_name("Laptop Dell", "máy")


@pytest.mark.req("REQ-11")
@pytest.mark.parametrize("name,content,ok", [
    ("a.jpg", b"\xff\xd8\xff0", True), ("a.JPEG", b"\xff\xd8\xff0", True), ("a.png", b"\x89PNG0", True),
    ("a.gif", b"GIF89a", False), ("a.png", b"khong phai anh", False), ("a.jpg", b"\x89PNG0", False),
    ("a.png", b"\x89PNG" + b"0" * (2_000_000 - 4), True), ("a.png", b"\x89PNG" + b"0" * (2_000_000 - 3), False)],
    ids=["jpg", "jpeg-hoa", "png", "gif", "gia-png", "sai-duoi", "dung-2MB", "qua-2MB"])
def test_edge_photo(name, content, ok):
    assert (rules.photo_error(name, content) is None) is ok
