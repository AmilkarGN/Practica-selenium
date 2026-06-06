from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

print("Iniciando Ejercicio 3 con Edge...")
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
driver.maximize_window()

try:
    # 1. Navegar a la página de login
    driver.get("https://automationexercise.com/login")
    time.sleep(3)

    # 2. Localizadores: Uso exclusivo de XPATH
    driver.find_element(By.XPATH, "//input[@data-qa='login-email']").send_keys("correo_totalmente_falso123@test.com")
    driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys("clavefalsa")
    driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()
    
    # Damos tiempo para que aparezca el mensaje de error
    time.sleep(3)

    # 3. Validaciones (2 Asserts)
    mensaje_error = driver.find_element(By.XPATH, "//p[contains(text(), 'Your email or password is incorrect!')]")
    
    # Assert 1: Validar que el elemento del error apareció en pantalla
    assert mensaje_error.is_displayed(), "Fallo Assert 1: El mensaje de error no es visible."

    # Assert 2: Validar que el texto del error es exactamente el esperado
    assert mensaje_error.text == "Your email or password is incorrect!", "Fallo Assert 2: El texto del error no coincide."

    # 4. Captura de pantalla
    driver.save_screenshot("ejercicio3_login_incorrecto.png")
    print("¡Ejercicio 3 completado con éxito!")

finally:
    driver.quit()