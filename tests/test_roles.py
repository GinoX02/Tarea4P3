import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time
import os

class RolesTests(unittest.TestCase):
    
    # Datos del usuario a modificar
    # Reemplaza con un correo electrónico válido de tu base de datos
    email_usuario = "Jua@gmail.com"
    
    # Directorio para guardar las capturas
    screenshots_dir = "screenshots"

    def setUp(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        
        # Crear la carpeta de capturas si no existe
        os.makedirs(self.screenshots_dir, exist_ok=True)
        self.login()

    def login(self):
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/login.php")
        driver.find_element(By.NAME, "email").send_keys("killua3730@gmail.com")
        driver.find_element(By.NAME, "password").send_keys("killua", Keys.RETURN)
        time.sleep(2)
        self.tomar_captura("login_exitoso")

    def tomar_captura(self, nombre):
        """Guarda una captura de pantalla con un nombre dinámico."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.driver.save_screenshot(os.path.join(self.screenshots_dir, f"{nombre}_{timestamp}.png"))

    def test_cambiar_rol_usuario(self):
        """Prueba la funcionalidad de cambiar el rol de un usuario específico a Administrador."""
        driver = self.driver
        
        # --- Paso 1: Encontrar el enlace de edición y hacer clic ---
        driver.get("http://localhost/crud-usuarios/read.php")
        time.sleep(2)
        self.tomar_captura("listado_usuarios_rol")
        
        try:
            fila_usuario = driver.find_element(By.XPATH, f"//td[text()='{self.email_usuario}']/parent::tr")
            editar_link = fila_usuario.find_element(By.LINK_TEXT, "✏️ Editar")
            editar_link.click()
        except Exception as e:
            self.fail(f"No se encontró la fila o el enlace de editar para el usuario: {self.email_usuario}. Error: {e}")

        time.sleep(2)
        self.tomar_captura("pagina_edicion_rol")

        # --- Paso 2: Cambiar el rol y guardar ---
        select_rol = Select(driver.find_element(By.NAME, "rol"))
        select_rol.select_by_value("admin")

        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(3)
        self.tomar_captura("rol_cambiado")
        
        # --- Paso 3: Volver a la página de edición y verificar el cambio ---
        # Recargar el objeto select para reflejar los cambios
        select_rol_actualizado = Select(driver.find_element(By.NAME, "rol"))
        
        # Obtener la opción actualmente seleccionada
        opcion_seleccionada = select_rol_actualizado.first_selected_option
        
        # Verificar que el valor del rol seleccionado es 'admin'
        self.assertEqual(opcion_seleccionada.get_attribute("value"), "admin", "El rol no se actualizó a 'admin'.")
        self.assertEqual(opcion_seleccionada.text, "Administrador", "El texto de la opción seleccionada no es 'Administrador'.")
        
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()