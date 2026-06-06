from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

print("Iniciando Ejercicio 2 con Edge...")
# Inicializar el navegador Edge
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
driver.maximize_window()

try:
    # 1. Navegar a la página de login
    driver.get("https://automationexercise.com/login")
    time.sleep(2)

    # 2. Localizadores: Uso de NAME y CSS SELECTOR
    # IMPORTANTE: Reemplaza estos datos por tu cuenta real creada manualmente
    driver.find_element(By.NAME, "email").send_keys("guamilkar@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("123456789")
    driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']").click()
    time.sleep(5)

    # 3. Validaciones (2 Asserts)
    # Assert 1: Validar que el botón de 'Logout' ahora existe (indica que entró)
    btn_logout = driver.find_element(By.XPATH, "//a[@href='/logout']")
    assert btn_logout.is_displayed(), "Fallo Assert 1: El botón de Logout no es visible."

    # Assert 2: Validar el texto de 'Logged in as'
    usuario_logueado = driver.find_element(By.XPATH, "//ul[@class='nav navbar-nav']//li[10]/a")
    assert "Logged in as" in usuario_logueado.text, "Fallo Assert 2: No se encontró el texto 'Logged in as'."

    # 4. Captura de pantalla
    driver.save_screenshot("ejercicio2_login_correcto.png")
    print("¡Ejercicio 2 completado con éxito!")

finally:
    # Cerrar el navegador
    driver.quit()