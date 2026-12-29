from pages.base_page import BasePage


class LoansPage(BasePage):
    path = "/loans"

    def __init__(self, page):
        super().__init__(page)
        self.rows = page.get_by_test_id("loan-row")

    def row(self, loan_id):
        return self.rows.filter(has=self.page.get_by_role("cell", name=f"#{loan_id}", exact=True))

    def state(self, loan_id):
        return self.row(loan_id).get_by_test_id("state")

    def cancel(self, loan_id, accept=True):
        self.page.once("dialog", lambda d: d.accept() if accept else d.dismiss())   # đăng ký TRƯỚC khi bấm
        self.row(loan_id).get_by_role("button", name="Hủy").click()
