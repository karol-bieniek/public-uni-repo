import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .test_login import login

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))



def register(email: str, password: str, username: str, driver):
    try:
        driver.get("http://localhost:5173/")
        time.sleep(3)
        wait = WebDriverWait(driver, 100)
        button_register = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Zarejestruj się')]"))
        )
        button_login = driver.find_element(By.XPATH, "//button[text()='Zarejestruj się']")
        button_login.click()
        time.sleep(3)
        email_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='email']"))
        )
        username_input = driver.find_element(By.XPATH, "//input[@type='text']")
        password_input = driver.find_element(By.XPATH, "//input[@type='password']")

        email_input.send_keys(email)
        password_input.send_keys(password)
        username_input.send_keys(username)
        register_button = driver.find_element(By.XPATH, "//button[contains(., 'Zarejestruj się')]")
        register_button.click()
        time.sleep(2)
        wait.until(EC.url_contains("login"))
        return True

    except Exception as e:
        print(f"Błąd rejestracji: {e}")
        return False


if __name__ == "__main__":
    driver = webdriver.Firefox()

    email = f"2@gmail.com"
    password = "2"
    username = "2"

    print("Próba logowania przed rejestracją...")
    assert login(email=email, password=password, username=username) is False

    print("Rejestracja...")
    assert register(email=email, password=password, username=username, driver=driver) is True

    print("Logowanie po rejestracji...")
    assert login(email=email, password=password, username=username) is True

    driver.quit()
