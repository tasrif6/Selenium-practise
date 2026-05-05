from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
query = "laptop"
file = 0
for i in range(1,20):
    driver.get("https://www.ryans.com/category/laptop-all-laptop")
    elems = driver.find_elements(By.CLASS_NAME, "card-text")
    print(f"{len(elems)} items found")
for i in elems:
    print(i.text)
    d = i.get_attribute("outerHTML")
    with open(f"data/{query}_{file}.html", "w", encoding= "utf-8") as f:
        f.write(d)
        file+=1

time.sleep(3)
driver.close()