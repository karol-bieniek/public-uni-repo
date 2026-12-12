import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from test_login import login, driver

def editor_page():

    login(
        email="editor@gmail.com",
        password="1234" ,
        username="editor"
    )

    try:
        wait = WebDriverWait(driver, 100)

        time.sleep(5)
        print("go to editor page")
        go_to = driver.find_element(
            By.XPATH,
            "//button[normalize-space()='Panel edytora']"
        )
        go_to.click()
        time.sleep(3)
        wait.until(EC.url_contains("admin-page"))
        header = driver.find_element(
            By.XPATH,
            "//h1[normalize-space()='Editor Workspace']"
        )

        assert header.is_displayed()

        return True

    except Exception as e:
        print(f"Błąd logowania: {e}")
        return False



if __name__ == "__main__":
        editor_page()
        driver.quit()
        