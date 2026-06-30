from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()


def test_empty_fields():
    try:
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
        driver.maximize_window()

        submit_button = driver.find_element(By.ID, "submit")
        submit_button.click()

        result_box = driver.find_element(By.ID, "output")

        if len(result_box.text) > 0:
            print("Тест не пройден")
        else:
            print("Тест пройден")
    finally:
        driver.quit()


def test_invalid_email():
    try:
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
        driver.maximize_window()

        email_field = driver.find_element(By.ID, "userEmail")
        email_field.send_keys("сергей_лут@test.test")

        submit_button = driver.find_element(By.ID, "submit")
        submit_button.click()

        result_box = driver.find_element(By.ID, "output")

        assert "сергей_лут@test.test" not in result_box.text
        print("Тест пройден успешно!")
    finally:
        driver.quit()


def test_invalid_username():
    try:
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
        driver.maximize_window()

        full_name_field = driver.find_element(By.ID, "userName")
        full_name_field.send_keys("-1")

        submit_button = driver.find_element(By.ID, "submit")
        submit_button.click()

        result_box = driver.find_element(By.ID, "output")

        assert "-1" in result_box.text
        print("Тест не пройден")

    finally:
        driver.quit()
