from pages.loans_page import LoansPage


class StaffPage(LoansPage):
    path = "/staff"

    def press(self, loan_id, label):
        self.row(loan_id).get_by_role("button", name=label).click()
