from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()
    original_url = "https://httpbin.qa-territory.online"

    driver.get(original_url)
    driver.find_element(By.LINK_TEXT, "HTML Form").click()
    assert driver.current_url.endswith("/forms/post")
    driver.back()
    assert driver.current_url.rstrip("/") == original_url.rstrip("/")

    driver.quit()
