from playwright.sync_api import expect

from pages.base_page import BasePage


class ItemPage(BasePage):
    def open(self, item_id):
        super().open(f"/items/{item_id}")
        expect(self.page.get_by_test_id("available")).not_to_have_text("Đang tải...")
        return self

    def borrow(self, quantity=1, days=3, purpose="Thực hành môn Kiểm thử", date=None, photo=None):
        self.page.get_by_label("Số lượng").fill(str(quantity))
        self.page.get_by_label("Số ngày mượn").fill(str(days))
        self.page.get_by_label("Mục đích").fill(purpose)
        if date:
            self.page.get_by_label("Ngày nhận").fill(date)
        if photo:
            self.page.get_by_label("Ảnh thẻ sinh viên").set_input_files(photo)
        self.page.get_by_role("button", name="Gửi yêu cầu").click()
