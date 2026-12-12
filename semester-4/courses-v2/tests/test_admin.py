import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from test_login import login, driver

def admin_page():

    login(
        email="test@gmail.com",
        password="1234" ,
        username="admin"
    )

    try:
        wait = WebDriverWait(driver, 100)

        time.sleep(3)
        print("go to admin page")
        go_to = driver.find_element(
            By.XPATH,
            "//button[normalize-space()='Panel admina']"
        )
        go_to.click()
        time.sleep(5)
        wait.until(EC.url_contains("admin-page"))
        header = driver.find_element(
            By.XPATH,
            "//h1[normalize-space()='Admin Dashboard']"
        )

        assert header.is_displayed()

        return True

    except Exception as e:
        print(f"Błąd logowania: {e}")
        return False



if __name__ == "__main__":
        admin_page()
        driver.quit()
        