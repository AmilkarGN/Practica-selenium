from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print("Iniciando Ejercicio 6 con Edge (Localizadores Dinámicos)...")
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
driver.maximize_window()

try:
    # 1. Navegar a la página principal
    driver.get("https://automationexercise.com/")
    wait = WebDriverWait(driver, 15)

    # Bajar hasta el fondo de la página
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # 2. XPATH DINÁMICO: Ignora el ID exacto y busca el único campo de email
    xpath_email = "//input[@type='email']"
    xpath_boton = "//button[@id='subscribe']"

    input_email = wait.until(EC.presence_of_element_located((By.XPATH, xpath_email)))
    boton_suscribir = wait.until(EC.presence_of_element_located((By.XPATH, xpath_boton)))

    # 3. Interacción forzada usando JavaScript (Bypass de anuncios)
    driver.execute_script("arguments[0].value='usuario_suscripcion@test.com';", input_email)
    driver.execute_script("arguments[0].click();", boton_suscribir)
    time.sleep(2)

    # 4. Validaciones (2 Asserts)
    mensaje_exito = wait.until(EC.presence_of_element_located((By.ID, "success-subscribe")))
    
    # Assert 1: Validar que el objeto existe en el HTML
    assert mensaje_exito is not None, "Fallo Assert 1: El contenedor de éxito no existe en el HTML."

    # Assert 2: Extraer el texto directamente desde el código fuente y validarlo
    alerta_texto = driver.execute_script("return arguments[0].innerText;", mensaje_exito)
    assert "successfully subscribed" in alerta_texto, f"Fallo Assert 2: Texto recibido: {alerta_texto}"

    # 5. Captura de pantalla
    driver.save_screenshot("ejercicio6_suscripcion.png")
    print("¡Ahora sí! Ejercicio 6 completado con éxito.")

finally:
    driver.quit()