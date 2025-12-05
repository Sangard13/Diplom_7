# tests/test_firefox_simple.py
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service


def test_firefox_simple():
    """Простой тест для проверки Firefox"""
    print("Запуск простого теста Firefox...")

    options = Options()
    options.set_preference("intl.accept_languages", "ru")

    # Указываем путь к geckodriver
    geckodriver_path = r"C:\WebDriver\WebDriver.Mozilla\geckodriver.exe"

    try:
        service = Service(executable_path=geckodriver_path)
        driver = webdriver.Firefox(service=service, options=options)

        driver.get("https://stellarburgers.education-services.ru")
        print(f"✅ Firefox работает корректно")
        print(f"   Заголовок: {driver.title}")
        print(f"   URL: {driver.current_url}")

        driver.quit()
        return True
    except Exception as e:
        print(f"❌ Ошибка Firefox: {e}")
        return False


if __name__ == "__main__":
    success = test_firefox_simple()
    exit(0 if success else 1)