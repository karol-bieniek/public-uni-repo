import sys
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from driver import driver

def login_and_post_to_forum(email: str, password: str, post_content: str):
    try:
        wait = WebDriverWait(driver, 15)
        
        print("Rozpoczynam logowanie...")
        
        button_login = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Zaloguj')]"))
        )
        button_login.click()
        time.sleep(1)

        email_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='email']"))
        )
        password_input = driver.find_element(By.XPATH, "//input[@type='password']")

        email_input.send_keys(email)
        password_input.send_keys(password)

        submit_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Zaloguj się')]")
        submit_button.click()
        
        wait.until(EC.url_contains("user-page"))
        print("Logowanie udane!")

        print("Przechodzę na stronę forum...")
        driver.get("http://localhost:5173/user-page/forum")
        
        wait.until(
            EC.presence_of_element_located((By.XPATH, "//h1[contains(@class, 'forum-title')]"))
        )

        print(f"Próbuję dodać post o treści: '{post_content}'")
        
        post_input = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'create-post-area')]/input"))
        )
        post_input.send_keys(post_content)

        add_post_button = driver.find_element(
            By.XPATH, "//div[contains(@class, 'create-post-area')]/button[contains(text(), 'Dodaj post')]"
        )
        add_post_button.click()
        
        time.sleep(2)

        xpath_new_post = f"//*[contains(@class, 'posts-list')]//*[contains(text(), '{post_content}')]"
        
        new_post_elements = driver.find_elements(By.XPATH, xpath_new_post)
        
        if len(new_post_elements) > 0:
            print("Sukces! Nowy post został poprawnie dodany i wyświetla się na forum.")
            return True
        else:
            print("Błąd: Post został wysłany, ale nie znaleziono go na liście postów.")
            return False

    except Exception as e:
        print(f"Wystąpił błąd podczas testu forum: {e}")
        return False

if __name__ == "__main__":
    driver.get("http://localhost:5173") 
    driver.maximize_window()
    
    unique_message = f"Automatyczny test Selenium - {int(time.time())}"
    
    test_result = login_and_post_to_forum(
        email="x@gmail.com",
        password="x",
        post_content=unique_message
    )
    
    print("Zamykanie przeglądarki...")
    driver.quit()