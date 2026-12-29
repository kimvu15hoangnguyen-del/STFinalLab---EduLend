import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings


def login(driver, username, password):
    driver.get(settings.BASE_URL + "/login")
    wait = WebDriverWait(driver, settings.TIMEOUT)
    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login").click()
    return wait


@pytest.mark.smoke
@pytest.mark.req("REQ-01")
def test_positive_login_selenium(fresh, driver):
    wait = login(driver, "sv01", settings.PASSWORD)
    user = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid=user]")))
    assert user.text == "Nguyễn An"


@pytest.mark.req("REQ-01")
def test_negative_login_selenium(fresh, driver):
    wait = login(driver, "sv01", "sai")
    wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, "[role=alert]"), "Sai tên đăng nhập"))
    assert driver.current_url.endswith("/login")
