import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from ui.pages.users_page import UsersPage
from api.users_api import create_user_api

UI_URL = "http://localhost:5000/users"

@pytest.fixture
def created_user():
    user = create_user_api(name="Test User", email="user_local@mail.com")
    return user

def test_user_created_via_api_is_visible_in_ui(created_user):
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    try:
        driver.get(UI_URL)
        users_page = UsersPage(driver)
        assert users_page.is_user_present(created_user["email"])
    finally:
        driver.quit()