import pytest

from api.schemas import USER, check
from utils.data_loader import load_cases


# Ví dụ mẫu: giữ lại, rồi viết tiếp các test của em
@pytest.mark.smoke
@pytest.mark.req("REQ-01")
def test_positive_login(guest):
    res = guest.login("sv01")
    assert res.status_code == 200
    assert res.json()["role"] == "STUDENT"


@pytest.mark.req("REQ-01")
@pytest.mark.parametrize("case", load_cases("login_cases.json"))
def test_login_data_driven(guest, case):
    args = [case["username"]] + ([case["password"]] if "password" in case else [])
    body = check(guest.login(*args), case["status"], USER if case["status"] == 200 else None)
    if case["status"] == 200:
        assert body["username"] == case["username"]
        assert guest.http.cookies["session"]


@pytest.mark.req("REQ-01")
def test_edge_auth_locked_after_3_failures(guest):
    for _ in range(3):
        check(guest.login("sv03", "sai"), 401)
    check(guest.login("sv03"), 423)


@pytest.mark.req("REQ-01")
def test_negative_auth_old_session_after_logout(an):
    old = an.http.cookies["session"]
    check(an.logout(), 200)
    an.http.cookies.clear()
    res = an.call("GET", "/api/loans", headers={"Cookie": f"session={old}"})
    check(res, 401)
