"""
Авто-тест регистрации нового пользователя.
"""
import pytest
from playwright.sync_api import sync_playwright, expect


BASE_URL = "https://nikita-filonov.github.io/qa-automation-engineer-ui-course"


@pytest.fixture(scope="function")
def browser_context():
    """Фикстура для создания браузера и контекста."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        yield context
        context.close()
        browser.close()


@pytest.fixture(scope="function")
def page(browser_context):
    """Фикстура для создания новой страницы."""
    page = browser_context.new_page()
    yield page
    page.close()


def test_registration_new_user(page):
    """
    Тест регистрации нового пользователя.
    
    Шаги:
    1. Открыть страницу регистрации
    2. Заполнить поле Email
    3. Заполнить поле Username
    4. Заполнить поле Password
    5. Нажать кнопку Registration
    6. Проверить успешный переход на Dashboard
    7. Проверить приветственное сообщение с именем пользователя
    """
    # Данные для регистрации
    test_email = "test@gmail.com"
    test_username = "test"
    test_password = "1234567890"
    
    # 1. Открыть страницу регистрации
    page.goto(f"{BASE_URL}/#/auth/registration")
    
    # 2. Заполнить поле Email
    page.get_by_role("textbox", name="Email").fill(test_email)
    
    # 3. Заполнить поле Username
    page.get_by_role("textbox", name="Username").fill(test_username)
    
    # 4. Заполнить поле Password
    page.get_by_role("textbox", name="Password").fill(test_password)
    
    # 5. Нажать кнопку Registration
    page.get_by_test_id("registration-page-registration-button").click()
    
    # 6. Проверить успешный переход на Dashboard
    expect(page).to_have_url(f"{BASE_URL}/#/dashboard")
    
    # 7. Проверить приветственное сообщение
    welcome_text = page.locator("p").filter(has_text=f"Welcome, {test_username}!")
    expect(welcome_text).to_be_visible()
    
    # Дополнительная проверка - убедиться, что отображается Dashboard heading
    dashboard_heading = page.get_by_role("heading", name="Dashboard")
    expect(dashboard_heading).to_be_visible()

    page.wait_for_timeout(5000)