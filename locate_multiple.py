from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query = "laptop"
driver.get("https://www.ryans.com/category/laptop-all-laptop")

elem = driver.find_elements(By.CLASS_NAME, "card-text")
# print(elem.text)   
for i in elem:
    print(i.text)
time.sleep(3)