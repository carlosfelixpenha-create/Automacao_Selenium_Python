import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Gera e-mail único com timestamp
email = f"carlos{int(time.time())}@example.com"

# Inicializa o navegador com tela cheia
driver = webdriver.Chrome()
driver.maximize_window()

# Acessa a página de login
driver.get("https://front.serverest.dev/login")

# Espera o link "Cadastre-se" aparecer e clica
WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.LINK_TEXT, "Cadastre-se"))
).click()

# Espera o campo "nome" aparecer
WebDriverWait(driver, 10).until(
EC.presence_of_element_located((By.ID, "nome"))
)

# Preenche o formulário
driver.find_element(By.ID, "nome").send_keys("Carlos Teste")
driver.find_element(By.ID, "email").send_keys(email)
driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.ID, "administrador").click()
driver.find_element(By.CLASS_NAME, "btn").click()

# Aguarda mensagem de retorno
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CLASS_NAME, "alert"))
)

# Captura e exibe a mensagem
mensagem = driver.find_element(By.CLASS_NAME, "alert").text
print("Mensagem recebida:", mensagem)

# Fecha o navegador
driver.quit()
