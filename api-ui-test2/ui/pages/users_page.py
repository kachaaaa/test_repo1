from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UsersPage:
    def __init__(self, driver):
        self.driver = driver

    def is_user_present(self, email):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.XPATH, f"//*[text()='{email}']")
                )
            )
            return True
        except:
            return False