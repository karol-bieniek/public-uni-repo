from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import time
options = Options()
driver = webdriver.Chrome()
driver.get("http://localhost:5173/")
time.sleep(3)