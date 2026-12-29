from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()

    original_url = "https://httpbin.qa-territory.online/forms/post"

    driver.get(original_url)
    driver.find_element(By.NAME, "custname").send_keys("Максим")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    assert driver.current_url.rstrip("/") != original_url.rstrip("/")

    driver.quit()
