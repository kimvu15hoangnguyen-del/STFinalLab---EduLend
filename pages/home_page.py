from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cards = page.get_by_test_id("item-card")

    def open(self):
        super().open()
        expect(self.status).to_have_text("7 thiết bị")          # chờ danh sách đầu tiên tải xong
        return self

    def card(self, name):
        return self.cards.filter(has=self.page.get_by_role("heading", name=name, exact=True))

    def search(self, keyword="", category=""):
        self.page.get_by_label("Tên thiết bị").fill(keyword)
        self.page.get_by_label("Nhóm").select_option(category)
        self.page.get_by_role("button", name="Tìm").click()

    def open_rules(self):
        with self.page.context.expect_page() as tab:
            self.page.get_by_role("link", name="Quy định").click()
        return tab.value
