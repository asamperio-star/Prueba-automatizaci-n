import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Configuración del Driver ---
# Asegúrate de que tu chromedriver.exe esté en el PATH del sistema o
# proporciona la ruta como en los ejemplos anteriores.
# Para este ejemplo, se asume que Selenium Manager lo manejará automáticamente.
driver = webdriver.Chrome()

try:
    print("Accediendo a https://www.saucedemo.com/...")
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    
    # Creamos el objeto de espera con un máximo de 10 segundos
    wait = WebDriverWait(driver, 10) 

    # --- PASO 1: Ingresar credenciales ---
    print("Esperando el campo de usuario...")
    # Esperamos a que el campo 'user-name' sea visible
    user_field = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
    print("Ingresando usuario: standard_user")
    user_field.send_keys("standard_use")

    # Ingresamos la contraseña (no es necesario esperar por este campo, ya que carga junto al de usuario)
    print("Ingresando contraseña...")
    password_field = driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")

    # --- PASO 2: Hacer clic en el botón de login ---
    print("Haciendo clic en el botón de Login...")
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    # --- PASO 3: Verificar que el login fue exitoso ---
    print("Verificando que el inicio de sesión fue exitoso...")
    # Esperamos a que el título "Products" de la siguiente página sea visible
    products_title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
    
    # Verificamos que el texto sea el esperado
    if products_title.text == "Products":
        print("✅ Verificación exitosa: Se ha iniciado sesión correctamente.")
    else:
        print("❌ Verificación fallida: No se encontró el título 'Products'.")

    print("Prueba finalizada. Observando el resultado por 5 segundos...")
    time.sleep(5)

finally:
    print("Cerrando el navegador.")
    driver.quit()