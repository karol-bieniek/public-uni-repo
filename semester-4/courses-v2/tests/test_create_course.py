from os import wait
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from test_editor import  editor_page, driver


def create_course():
    editor_page()
    try:
        wait = WebDriverWait(driver, 30)

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space()='+ Add Course']")
            )
        ).click()
        time.sleep(1) 

        course_name = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "(//div[contains(@class, 'modal') or contains(@class, 'dialog') or @role='dialog']//input)[1] | (//input[@type='text'])[1]")
            )
        )
        course_name.clear()
        course_name.send_keys("selenium")

        description = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//textarea")
            )
        )
        description.clear()
        description.send_keys("selenium test course")

        subject_input = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//textarea/following::input[1]")
            )
        )
        subject_input.clear()
        subject_input.send_keys("test")
        time.sleep(1)
    
        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(@class,'tag-option') and normalize-space()='test']")
            )
        ).click()


        tag = wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//span[contains(@class,'tag') and contains(@class,'active') and contains(normalize-space(),'test')]"
                )
            )
        )

        assert "test" in tag.text.lower(), f"Expected 'test' tag, got '{tag.text}'"

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[not(contains(text(), '+'))]//*[contains(text(), 'Add Course')] | //button[text()='Add Course']")
            )
        ).click()

        wait.until(EC.url_contains("create-course"))

        time.sleep(3)

        title = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h1[contains(@class,'course-title')]")
            )
        )
        assert title.text.strip().lower() == "selenium", f"Title mismatch: {title.text}"


        subject = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[contains(@class,'subject-pill')]")
            )
        )
        assert "test" in subject.text.lower(), f"Subject mismatch: {subject.text}"

        desc = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(@class,'desc-display-zone')]//p[contains(@class,'desc-text-preview')]")
            )
        )
        assert "selenium test course" in desc.text.lower(), f"Description mismatch: {desc.text}"
        time.sleep(3)

        wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(@class,'back')]")
            )
        ).click()

        wait.until(
            EC.url_contains("/admin-page")
        )

        time.sleep(3)
        print("Course created successfully, now removing it")

        wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//div[contains(@class,'item-card')][.//strong[normalize-space()='selenium']]"
                    "//button[normalize-space()='Remove']"
                )
            )
        ).click()

        # Handle alert
        alert = wait.until(EC.alert_is_present())

        time.sleep(1)

        alert.accept()

        time.sleep(3)

        return True

    except Exception as e:
        print(f"Course creation failed: {e}")
        return False

if __name__ == "__main__":
    create_course()
    driver.quit()