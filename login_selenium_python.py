import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Gera e-mail único com timestamp
email = f"carlos{int(time.time())}@example.com"

# Inicializa o navegador
driver = webdriver.Chrome()
driver.maximize_window()

# Etapa 1: Cadastro
driver.get("https://front.serverest.dev/login")
WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Cadastre-se"))
).click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "nome"))
)

driver.find_element(By.ID, "nome").send_keys("Carlos Teste")
driver.find_element(By.ID, "email").send_keys(email)
driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.ID, "administrador").click()
driver.find_element(By.CLASS_NAME, "btn").click()

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "alert"))
)

# Etapa 2: Login
driver.get("https://front.serverest.dev/login")

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "email"))
)

driver.find_element(By.ID, "email").send_keys(email)
driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.CLASS_NAME, "btn").click()

# Aguarda mensagem ou redirecionamento
time.sleep(3)

# Fecha o navegador
driver.quit()
