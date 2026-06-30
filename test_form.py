import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# 1. Запуск браузера Chrome
driver = webdriver.Chrome()

try:
    # 2. Открытие страницы
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    driver.maximize_window()
    time.sleep(5)  # Пауза, чтобы визуально заметить открытие

    # 3. Поиск элементов и заполнение полей
    # Находим поле Full Name по его ID и вводим текст
    full_name_field = driver.find_element(By.ID, "userName")
    full_name_field.send_keys("Sergei Лут")

    # Находим поле Email по его ID и вводим текст
    email_field = driver.find_element(By.ID, "userEmail")
    email_field.send_keys("lut_sergei@test.test")

    current_address_field = driver.find_element(By.ID, "currentAddress")
    current_address_field.send_keys("Москва, ул.Кантемировская, д.35")

    current_address_field = driver.find_element(By.ID, "permanentAddress")
    current_address_field.send_keys("Москва, ул.Каширская, д.12")

    # Находим кнопку Submit по ее ID и кликаем
    submit_button = driver.find_element(By.ID, "submit")
    submit_button.click()

    # 4. Проверка результата
    time.sleep(5)  # Пауза, чтобы увидеть результат отправки

    # Находим блок с отправленными данными
    result_box = driver.find_element(By.ID, "output")

    # Проверяем, что в блоке результата появился введенный текст
    assert "Sergei Лут" in result_box.text
    assert "lut_sergei@test.test" in result_box.text
    assert "Кантемировская" in result_box.text
    assert "Москва, ул.Каширская, д.12" in result_box.text
    print("Тест успешно пройден!")

finally:
    # 5. Закрытие браузера в любом случае
    driver.quit()
