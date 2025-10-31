import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://example.com")

print("Título da página:", driver.title)

# Aguarda 5 segundos
time.sleep(5)

driver.quit()
