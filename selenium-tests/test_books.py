import os
import time
import urllib.request
import urllib.error
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = os.getenv("BASE_URL", "http://web:5000")
SELENIUM_URL = os.getenv("SELENIUM_URL", "http://selenium:4444")


def wait_for_selenium():
    status_url = f"{SELENIUM_URL}/status"

    for attempt in range(30):
        try:
            with urllib.request.urlopen(status_url, timeout=3) as response:
                if response.status == 200:
                    return
        except (urllib.error.URLError, TimeoutError, OSError):
            pass

        print(f"Waiting for Selenium server... {attempt + 1}/30")
        time.sleep(2)

    raise RuntimeError("Selenium server did not become ready within 60 seconds")


@pytest.fixture
def driver():
    wait_for_selenium()

    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Remote(
        command_executor=SELENIUM_URL,
        options=options
    )

    yield browser
    browser.quit()


def test_home_page_displays_books(driver):
    driver.get(BASE_URL)

    assert "Book Management System" in driver.page_source
    assert "Clean Code" in driver.page_source
    assert "The Pragmatic Programmer" in driver.page_source


def test_add_new_book(driver):
    driver.get(BASE_URL)

    title = f"Automation Book {int(time.time())}"
    author = "Selenium Tester"

    driver.find_element(By.NAME, "title").send_keys(title)
    driver.find_element(By.NAME, "author").send_keys(author)
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"),
            title
        )
    )

    assert title in driver.page_source
    assert author in driver.page_source
