import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from driver import driver
from driver import driver

def login(email: str, password: str, username: str):

    try:
        wait = WebDriverWait(driver, 100)
        button_login = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Zaloguj')]"))
        )
        button_login = driver.find_element(By.XPATH, "//button[text()='Zaloguj']")
        button_login.click()
        time.sleep(3)
        email_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='email']"))
        )

        password_input = driver.find_element(By.XPATH, "//input[@type='password']")

        email_input.send_keys(email)
        password_input.send_keys(password)

        login_button = driver.find_element(By.XPATH, "//button[contains(., 'Zaloguj się')]")
        login_button.click()
        time.sleep(3)
        wait.until(EC.url_contains("user-page"))
        user_button = driver.find_element(By.XPATH, "//div[contains(@class,'navigationBar')]//*[name()='svg']")
        user_button.click()
        xpath_username = f"//h3[contains(@class,'userName') and normalize-space(text())='{username}']"
        xpath_email = f"//p[contains(@class,'email') and normalize-space(.)='{email}']"
        element_username = driver.find_elements(By.XPATH, xpath_username)
        element_email = driver.find_elements(By.XPATH, xpath_email)
        if element_username and element_email:
            print("Username i email są poprawne na stronie")
        else:
            print("Brakuje elementu:")
            if not element_username:
                print("- username")
            if not element_email:
                print("- email")
        print("Logowanie udane")
        return True

    except Exception as e:
        print(f"Błąd logowania: {e}")
        return False


if __name__ == "__main__":
    login(
        email="123@gmail.com",
        password="123" ,
        username="123"
    )
    driver.quit()