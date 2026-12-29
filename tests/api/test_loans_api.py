from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest

from api.schemas import LOAN, check
from utils.data_loader import load_cases
from utils.factory import JPG, day, loan, photo


def lend(api, **changes):
    """Arrange: tạo phiếu thành công và trả về body."""
    return check(api.lend(loan(**changes)), 201, LOAN)


def available(api, item_id):
    return api.item(item_id).json()["available"]


@pytest.mark.smoke
@pytest.mark.req("REQ-04")
def test_positive_create_loan_five_layers(an):
    body = loan(quantity=2)                                       # Arrange
    res = an.lend(body)                                           # Act
    saved = check(res, 201, LOAN)                                 # Assert: status, header, thời gian, schema
    assert res.headers["Location"] == f"/api/loans/{saved['id']}"
    assert (saved["deposit"], saved["due"], saved["status"]) == (200_000, day(3), "REQUESTED")
    assert an.loan(saved["id"]).json() == saved                   # đọc lại
    assert available(an, 5) == 2


@pytest.mark.req("REQ-04")
@pytest.mark.parametrize("case", load_cases("loan_cases.json"))
def test_loan_validation_data_driven(an, case):
    changes = dict(case["changes"])
    if "offset" in case:
        changes["date"] = day(case["offset"])
    body = check(an.lend(loan(**changes)), case["status"])
    if case["status"] == 422:
        assert sorted(body["fields"]) == case["fields"]
        assert an.loans().json()["total"] == 0


@pytest.mark.req("REQ-05")
def test_positive_club_deposit_half(binh):
    assert lend(binh, item_id=1, photo=photo())["deposit"] == 250_000


@pytest.mark.req("REQ-11")
@pytest.mark.parametrize("picture", [photo(), photo("the.jpg", JPG)], ids=["png", "jpg"])
def test_positive_high_value_with_photo(an, picture):
    lend(an, item_id=1, photo=picture)


@pytest.mark.req("REQ-11")
@pytest.mark.parametrize("picture", [None, photo("a.gif", b"GIF89a"), photo("a.png", b"text"),
                                     {"name": "a.png", "content": "!!!"}, photo(content=b"\x89PNG" + b"0" * 2_000_000)],
                         ids=["thieu", "gif", "gia", "base64-hong", "qua-2MB"])
def test_negative_bad_photo_422(an, picture):
    body = check(an.lend(loan(item_id=1, photo=picture)), 422, max_ms=2000)
    assert list(body["fields"]) == ["photo"]


@pytest.mark.req("REQ-06")
def test_negative_out_of_stock_409(an):
    check(an.lend(loan(item_id=4, photo=photo())), 409)


@pytest.mark.req("REQ-06")
def test_positive_rejected_loan_releases_item(an, staff):
    saved = lend(an, item_id=6)
    check(staff.act(saved["id"], "reject"), 200, LOAN)
    assert available(an, 6) == 1


@pytest.mark.req("REQ-06")
def test_edge_two_students_last_speaker(an, binh):
    gate = Barrier(2)

    def send(api):
        gate.wait()
        return api.lend(loan(item_id=6)).status_code

    with ThreadPoolExecutor(2) as pool:
        codes = sorted(pool.map(send, [an, binh]))
    assert codes == [201, 409]
    assert available(an, 6) == 0


@pytest.mark.req("REQ-07")
def test_edge_hold_exactly_3(an):
    lend(an, quantity=3)


@pytest.mark.req("REQ-07")
def test_negative_fourth_item_across_loans_409(an):
    lend(an, quantity=2)
    check(an.lend(loan(item_id=6, quantity=1)), 201)
    check(an.lend(loan(quantity=1)), 409)


@pytest.mark.req("REQ-08")
def test_positive_full_lifecycle(an, staff):
    saved = lend(an)
    for action, status in [("approve", "APPROVED"), ("handover", "BORROWED"), ("return", "RETURNED")]:
        assert check(staff.act(saved["id"], action), 200, LOAN)["status"] == status
    assert an.loan(saved["id"]).json()["late_fee"] == 0
    assert available(an, 5) == 4


@pytest.mark.req("REQ-08")
@pytest.mark.parametrize("action", ["handover", "return"])
def test_negative_wrong_transition_409(an, staff, action):
    saved = lend(an)
    check(staff.act(saved["id"], action), 409)
    assert an.loan(saved["id"]).json()["status"] == "REQUESTED"


@pytest.mark.req("REQ-09")
@pytest.mark.parametrize("method,path", [("POST", "/api/loans"), ("GET", "/api/loans"), ("GET", "/api/loans/1"),
                                         ("POST", "/api/loans/1/cancel"), ("POST", "/api/loans/1/approve")])
def test_negative_auth_guest_401(guest, method, path):
    check(guest.call(method, path), 401)


@pytest.mark.req("REQ-09")
def test_negative_auth_student_cannot_approve(an):
    saved = lend(an)
    check(an.act(saved["id"], "approve"), 403)
    assert an.loan(saved["id"]).json()["status"] == "REQUESTED"


@pytest.mark.req("REQ-09")
def test_negative_auth_staff_cannot_lend(staff):
    check(staff.lend(loan()), 403)


@pytest.mark.req("REQ-09")
def test_negative_auth_other_student_cannot_view(an, binh):
    saved = lend(an)
    check(binh.loan(saved["id"]), 403)


@pytest.mark.req("REQ-09")
def test_negative_auth_other_student_cannot_cancel(an, binh):
    saved = lend(an)
    check(binh.act(saved["id"], "cancel"), 403)
    assert an.loan(saved["id"]).json()["status"] == "REQUESTED"


@pytest.mark.req("REQ-09")
def test_positive_auth_list_shows_only_own(an, binh, staff):
    lend(an)
    lend(binh)
    assert [x["user"] for x in an.loans().json()["items"]] == ["sv01"]
    assert staff.loans().json()["total"] == 2


@pytest.mark.req("REQ-12")
@pytest.mark.parametrize("raw", ["{", "[1]", '"a"', "\xff", "[" * 100_000],
                         ids=["json-hong", "mang", "chuoi", "khong-utf8", "long-qua-sau"])
def test_negative_bad_body_400(an, raw):
    res = an.call("POST", "/api/loans", data=raw.encode("latin-1"))
    check(res, 400)
    assert "Traceback" not in res.text


@pytest.mark.req("REQ-12")
@pytest.mark.parametrize("item_id", [None, "5", 5.0, [5], True])
def test_negative_bad_item_id_type_404(an, item_id):
    check(an.lend(loan(item_id=item_id)), 404)
