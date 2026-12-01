import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture
def browser():
    """Инициализация браузера Google Chrome перед каждым тестом."""
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    # Закрытие браузера после прохождения теста
    driver.quit()


def login_as(browser, username: str, password: str) -> None:
    """Вспомогательная функция заполнения и отправки формы авторизации."""
    browser.get(BASE_URL)
    browser.find_element(By.ID, "user-name").send_keys(username)
    browser.find_element(By.ID, "password").send_keys(password)
    browser.find_element(By.ID, "login-button").click()


def test_successful_login(browser):
    """Проверка успешной авторизации под валидной учетной записью."""
    login_as(browser, "standard_user", "secret_sauce")

    wait = WebDriverWait(browser, 5)
    title_element = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )
    assert title_element.text == "Products"


def test_locked_out_user(browser):
    """Негативный сценарий: попытка входа заблокированного пользователя."""
    login_as(browser, "locked_out_user", "secret_sauce")

    wait = WebDriverWait(browser, 5)
    error_element = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
    )
    assert "Epic sadface: Sorry, this user has been locked out." in error_element.text


def test_invalid_password(browser):
    """Негативный сценарий: вход с верным логином и неверным паролем."""
    login_as(browser, "standard_user", "WrongPassword")

    wait = WebDriverWait(browser, 5)
    error_element = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
    )
    assert (
        "Epic sadface: Username and password do not match any user in this service"
        in error_element.text
    )


def test_empty_credentials(browser):
    """Негативный сценарий: отправка формы авторизации с пустыми полями."""
    browser.get(BASE_URL)
    browser.find_element(By.ID, "login-button").click()

    wait = WebDriverWait(browser, 5)
    error_element = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
    )
    assert "Epic sadface: Username is required" in error_element.text


def test_catalog_elements_and_sorting(browser):
    """Проверка отображения 6 карточек каталога и сортировки по возрастанию цены."""
    login_as(browser, "standard_user", "secret_sauce")

    wait = WebDriverWait(browser, 5)
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))

    items = browser.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(items) == 6

    sort_select = Select(browser.find_element(By.CLASS_NAME, "product_sort_container"))
    sort_select.select_by_value("lohi")

    price_elements = browser.find_elements(By.CLASS_NAME, "inventory_item_price")
    prices = [float(el.text.replace("$", "")) for el in price_elements]
    assert prices == sorted(prices)


def test_add_and_remove_cart_item(browser):
    """Проверка добавления товара в корзину, счетчика бейджа и удаления."""
    login_as(browser, "standard_user", "secret_sauce")

    wait = WebDriverWait(browser, 5)
    add_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
    )
    add_btn.click()

    badge = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge.text == "1"

    remove_btn = browser.find_element(By.ID, "remove-sauce-labs-backpack")
    assert remove_btn.is_displayed()
    remove_btn.click()

    badges_after = browser.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    assert len(badges_after) == 0
