import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from test_login import login, driver

def edit_username_email_passwd(new_email: str, new_passwd: str, new_username: str):
    try:
        wait = WebDriverWait(driver, 100)

        edit_profile_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Edytuj profil']"))
        )
        edit_profile_button.click()

        print("Otworzono panel edycji")
        time.sleep(1)

        # Pola input
        username_input = wait.until(
            EC.presence_of_element_located((By.ID, "userName"))
        )

        email_input = driver.find_element(By.ID, "userEmail")

        old_password_input = driver.find_element(By.ID, "oldPassword")
        new_password_input = driver.find_element(By.ID, "newPassword")

        # Wpisywanie
        username_input.send_keys(new_username)
        email_input.send_keys(new_email)

        old_password_input.send_keys(new_passwd)
        new_password_input.send_keys(new_passwd)

        time.sleep(1)


        save_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space(text())='Zapisz zmiany']"))
        )
        save_button.click()

        time.sleep(3)

        cancel_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space(text())='Anuluj']"))
        )
        cancel_button.click()

        user_button = driver.find_element(By.XPATH, "//div[contains(@class,'navigationBar')]//*[name()='svg']")
        user_button.click()

        logout_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[normalize-space(text())='Wyloguj się']"))
        )
        logout_button.click()

        login(
            email=new_email,
            password=new_passwd ,
            username=new_username
        )
        print('Udało się zalogować na nowych danych')

        return True

    except Exception as e:
        print(f"Błąd logowania: {e}")
        return False


    finally:
        driver.quit()



if __name__ == "__main__":

    login(
        email="edit_profile@test",
        password="123" ,
        username="edit_profile@test"
    )

    edit_username_email_passwd(new_email='new_test@mail', new_passwd='new_test_passwd', new_username='new_test_name')

    time.sleep(1)

    login(
        email="new_test@mail",
        password="new_test_passwd" ,
        username="new_test_name"
    )

    edit_username_email_passwd(new_email='edit_profile@test', new_passwd='123', new_username='edit_profile@test')
    driver.quit()