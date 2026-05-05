from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query = "laptop"
driver.get("https://www.ryans.com/category/laptop-all-laptop")

elem = driver.find_element(By.CLASS_NAME, "card-text")
print(elem.text)   

time.sleep(3)