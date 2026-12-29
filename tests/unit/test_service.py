"""LoanService với test double: fake (kho bộ nhớ), stub (đồng hồ, mail server hỏng), mock (mailer)."""
from datetime import datetime
from unittest.mock import Mock

import pytest

from app.service import AppError, LoanService, Mailer, MemoryRepo

NOW = datetime(2026, 12, 28, 9, 0)
AN = {"username": "sv01", "club": False}
BINH = {"username": "sv02", "club": True}
EMAIL = "an@edu.test"


class Clock:
    """Stub đồng hồ: test tự quyết định hôm nay là ngày nào."""
    def __init__(self, now):
        self.now = now

    def __call__(self):
        return self.now


@pytest.fixture
def repo():
    """Fake: kho thật trong bộ nhớ, dữ liệu nhỏ của riêng test."""
    rows = [(5, "Micro", "NORMAL", 10, True), (6, "Loa", "NORMAL", 1, True),
            (7, "Micro cài áo", "NORMAL", 6, False), (8, "Laptop", "NORMAL", 5, True)]
    return MemoryRepo([dict(zip(("id", "name", "level", "stock", "active"), r)) for r in rows])


@pytest.fixture
def mailer():
    return Mock(spec=Mailer)


@pytest.fixture
def clock():
    return Clock(NOW)


@pytest.fixture
def service(repo, mailer, clock):
    return LoanService(repo, mailer, now=clock)


def body(**changes):
    data = {"item_id": 5, "quantity": 1, "date": "2026-12-28", "days": 3, "purpose": "Thực hành Kiểm thử"}
    data.update(changes)
    return data


def status_of(call):
    with pytest.raises(AppError) as error:
        call()
    return error.value.status


@pytest.mark.req("REQ-04")
def test_positive_create_sets_due_and_status(service):
    loan = service.create(AN, body(days=3))
    assert (loan["due"], loan["status"], loan["user"]) == ("2026-12-31", "REQUESTED", "sv01")


@pytest.mark.req("REQ-04")
def test_negative_inactive_item_409(service):
    assert status_of(lambda: service.create(AN, body(item_id=7))) == 409


@pytest.mark.req("REQ-03")
def test_positive_available_minus_holding(service):
    service.create(AN, body(quantity=2))
    assert service.item(5)["available"] == 8


@pytest.mark.req("REQ-06")
@pytest.mark.parametrize("action,user", [("reject", None), ("cancel", AN)])
def test_positive_closed_loan_releases_items(service, action, user):
    loan = service.create(AN, body(item_id=6))
    if user:
        service.cancel(user, loan["id"])
    else:
        service.review(loan["id"], action, EMAIL)
    assert service.item(6)["available"] == 1


@pytest.mark.req("REQ-06")
def test_negative_over_available_409(service):
    service.create(AN, body(item_id=6))
    assert status_of(lambda: service.create(BINH, body(item_id=6))) == 409


@pytest.mark.req("REQ-07")
def test_edge_exactly_3_items_allowed(service):
    service.create(AN, body(quantity=2))
    service.create(AN, body(item_id=8, quantity=1))
    assert len(service.repo.holding()) == 2


@pytest.mark.req("REQ-07")
def test_negative_fourth_item_409(service):
    service.create(AN, body(quantity=2))
    assert status_of(lambda: service.create(AN, body(item_id=8, quantity=2))) == 409


@pytest.mark.req("REQ-09")
def test_negative_cancel_other_students_loan_403(service):
    loan = service.create(AN, body())
    assert status_of(lambda: service.cancel(BINH, loan["id"])) == 403
    assert loan["status"] == "REQUESTED"


@pytest.mark.req("REQ-10")
@pytest.mark.parametrize("action", ["approve", "reject"])
def test_positive_review_sends_one_email(service, mailer, action):
    loan = service.create(AN, body())
    service.review(loan["id"], action, EMAIL)
    mailer.send.assert_called_once_with(EMAIL, f"EduLend: {action}", "Micro x1")


@pytest.mark.req("REQ-10")
def test_negative_rejected_action_sends_nothing(service, mailer):
    loan = service.create(AN, body())
    service.cancel(AN, loan["id"])
    assert status_of(lambda: service.review(loan["id"], "approve", EMAIL)) == 409
    mailer.send.assert_not_called()


@pytest.mark.req("REQ-10")
def test_positive_handover_and_return_send_nothing(service, mailer):
    loan = service.create(AN, body())
    service.review(loan["id"], "approve", EMAIL)
    mailer.send.reset_mock()
    service.review(loan["id"], "handover", EMAIL)
    service.review(loan["id"], "return", EMAIL)
    mailer.send.assert_not_called()


@pytest.mark.req("REQ-10")
def test_edge_mail_server_down_still_approves(service, mailer):
    mailer.send.side_effect = OSError("mail server hỏng")      # stub
    loan = service.create(AN, body())
    assert service.review(loan["id"], "approve", EMAIL)["status"] == "APPROVED"


@pytest.mark.req("REQ-05")
@pytest.mark.parametrize("user,fee", [(AN, 40_000), (BINH, 20_000)], ids=["thuong", "clb"])
def test_edge_late_fee_across_new_year(service, clock, user, fee):
    loan = service.create(user, body(quantity=2, days=3))        # hạn 31/12/2026
    service.review(loan["id"], "approve", EMAIL)
    service.review(loan["id"], "handover", EMAIL)
    clock.now = datetime(2027, 1, 2, 8, 0)                       # trễ 2 ngày
    assert service.review(loan["id"], "return", EMAIL)["late_fee"] == fee


@pytest.mark.req("REQ-03")
def test_negative_unknown_item_404(service):
    assert status_of(lambda: service.item(999)) == 404
