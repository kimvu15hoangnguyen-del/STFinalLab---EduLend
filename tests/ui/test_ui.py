import pytest
from playwright.sync_api import expect

from config import settings
from pages.home_page import HomePage
from pages.item_page import ItemPage
from pages.loans_page import LoansPage
from pages.login_page import LoginPage
from pages.staff_page import StaffPage
from utils.factory import PNG, loan


@pytest.mark.smoke
@pytest.mark.req("REQ-01")
def test_positive_login_and_logout(fresh, page):
    LoginPage(page).open().login("sv01", settings.PASSWORD)
    expect(page.get_by_test_id("user")).to_have_text("Nguyễn An")
    page.get_by_role("button", name="Đăng xuất").click()
    expect(page).to_have_url(settings.BASE_URL + "/login")


@pytest.mark.req("REQ-02")
def test_positive_dropdown_filter(fresh, page):
    home = HomePage(page).open()
    home.search(category="AUDIO")
    expect(home.cards).to_have_count(3)


@pytest.mark.req("REQ-02")
def test_positive_search_lowercase(fresh, page):
    home = HomePage(page).open()
    home.search(keyword="laptop")
    expect(home.cards).to_have_count(1)


@pytest.mark.req("REQ-02")
@pytest.mark.parametrize("name", ["Máy ảnh", "Micro cài áo"], ids=["het", "ngung"])
def test_negative_no_borrow_link(fresh, page, name):
    home = HomePage(page).open()
    expect(home.card(name)).to_be_visible()
    expect(home.card(name).get_by_role("link")).to_have_count(0)


@pytest.mark.req("REQ-02")
def test_positive_rules_open_new_tab(fresh, page):
    tab = HomePage(page).open().open_rules()
    expect(tab.get_by_role("heading", name="Quy định mượn thiết bị")).to_be_visible()


@pytest.mark.req("REQ-11")
def test_positive_upload_student_card(an, open_as):
    form = ItemPage(open_as(an)).open(1)
    form.borrow(photo={"name": "the.png", "mimeType": "image/png", "buffer": PNG})
    expect(form.status).to_contain_text("Đã gửi phiếu #1")
    expect(form.status).to_contain_text("500.000 đ")


@pytest.mark.req("REQ-04")
def test_negative_form_shows_both_errors(an, open_as):
    form = ItemPage(open_as(an)).open(5)
    form.borrow(quantity=4, days=15)
    expect(form.alert).to_contain_text("Số lượng từ 1 đến 3")
    expect(form.alert).to_contain_text("Số ngày mượn từ 1 đến 14")


@pytest.mark.req("REQ-08")
@pytest.mark.parametrize("accept,state", [(True, "Đã hủy"), (False, "Chờ duyệt")], ids=["dong-y", "khong"])
def test_edge_cancel_asks_first(an, open_as, accept, state):
    loan_id = an.lend(loan()).json()["id"]
    loans = LoansPage(open_as(an)).open()
    loans.cancel(loan_id, accept)
    expect(loans.state(loan_id)).to_have_text(state)


@pytest.mark.req("REQ-09")
def test_negative_auth_student_redirected_from_staff(an, open_as):
    page = open_as(an)
    page.goto("/staff")
    expect(page).to_have_url(settings.BASE_URL + "/")


@pytest.mark.smoke
@pytest.mark.req("REQ-08")
def test_positive_end_to_end_two_users(an, staff, open_as):
    student_page, staff_page = open_as(an), open_as(staff)
    form = ItemPage(student_page).open(5)
    form.borrow()
    expect(form.status).to_contain_text("Đã gửi phiếu #1")

    desk = StaffPage(staff_page).open()
    for button, state in [("Duyệt", "Đã duyệt"), ("Giao thiết bị", "Đang mượn"), ("Nhận lại", "Đã trả")]:
        desk.press(1, button)
        expect(desk.state(1)).to_have_text(state)

    mine = LoansPage(student_page).open()
    expect(mine.state(1)).to_have_text("Đã trả")
