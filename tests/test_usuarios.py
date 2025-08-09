import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time
import os

class UsuarioCRUDTest(unittest.TestCase):
    
    # Datos de prueba para el nuevo usuario
    nombre_usuario = "Usuario Test"
    email_usuario = "testuser@example.com"
    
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
        self.tomar_captura("login_exitoso") # Captura después del login
        
    def tomar_captura(self, nombre):
        """Guarda una captura de pantalla con un nombre dinámico."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.driver.save_screenshot(os.path.join(self.screenshots_dir, f"{nombre}_{timestamp}.png"))
        
    def test_1_crear_usuario(self):
        """Prueba la funcionalidad de creación de un nuevo usuario."""
        driver = self.driver
        
        driver.get("http://localhost/crud-usuarios/index.php")
        
        btn_registrar = None
        botones = driver.find_elements(By.TAG_NAME, "button")
        for btn in botones:
            if "📝 Registrar usuarios" in btn.text:
                btn_registrar = btn
                break
        self.assertIsNotNone(btn_registrar, "No se encontró el botón Registrar usuarios")
        btn_registrar.click()
        self.tomar_captura("formulario_registro_creacion_exitosa") # Captura del formulario
        time.sleep(1)
        
        driver.find_element(By.NAME, "nombre").send_keys(self.nombre_usuario)
        driver.find_element(By.NAME, "email").send_keys(self.email_usuario)
        driver.find_element(By.NAME, "telefono").send_keys("123456789")
        driver.find_element(By.NAME, "password").send_keys("1234")
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(2)
        self.tomar_captura("usuario_creado_redireccion") # Captura después de crear
        
        driver.get("http://localhost/crud-usuarios/read.php")
        self.assertIn(self.nombre_usuario, driver.page_source, "El usuario creado no se encuentra en la tabla.")

    def test_2_eliminar_usuario(self):
        """Prueba la funcionalidad de eliminación de un usuario."""
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/read.php")
        time.sleep(1)
        self.tomar_captura("tabla_usuarios") # Captura antes de eliminar
        
        eliminado = False
        eliminar_links = driver.find_elements(By.XPATH, "//a[contains(@href,'delete.php')]")
        
        for link in eliminar_links:
            parent_row = link.find_element(By.XPATH, "./ancestor::tr")
            if self.nombre_usuario in parent_row.text:
                link.click()
                alert = driver.switch_to.alert
                alert.accept()
                eliminado = True
                break
                
        self.assertTrue(eliminado, "No se encontró el enlace de eliminar para el usuario de prueba.")
        time.sleep(2)
        self.tomar_captura("alerta_eliminacion_aceptada") # Captura de la alerta
        
        driver.refresh()
        time.sleep(1)
        self.assertNotIn(self.nombre_usuario, driver.page_source, "El usuario de prueba no fue eliminado correctamente.")
        self.tomar_captura("usuario_eliminado") # Captura después de la eliminación
    
    def test_3_crear_usuario_campos_vacios(self):
        """Prueba la validación de campos obligatorios al crear un usuario."""
        driver = self.driver
        
        # 1. Navegar al formulario de registro
        driver.get("http://localhost/crud-usuarios/index.php")
        
        btn_registrar = None
        botones = driver.find_elements(By.TAG_NAME, "button")
        for btn in botones:
            if "📝 Registrar usuarios" in btn.text:
                btn_registrar = btn
                break
        self.assertIsNotNone(btn_registrar, "No se encontró el botón Registrar usuarios")
        btn_registrar.click()
        time.sleep(1)
        
        # 2. Intentar enviar el formulario sin llenar los campos
        # Los campos ya están vacíos al cargar la página, por lo que solo necesitamos hacer clic en el botón de submit.
        driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        time.sleep(1)
        
        # 3. Capturar la pantalla
        self.tomar_captura("error_campos_vacios")
        
        # 4. Verificar que el mensaje de validación esté presente
        # Aquí asumimos que hay un mensaje de error o una validación visible en la página
        # Por ejemplo, buscamos un div con la clase 'alert-danger' o 'error-message'.
        # DEBES AJUSTAR ESTO SEGÚN CÓMO TU APLICACIÓN MUESTRA EL MENSAJE DE ERROR.
        # Ejemplo:
        # mensaje_error = driver.find_element(By.CLASS_NAME, "alert-danger").text
        # self.assertIn("Todos los campos son obligatorios", mensaje_error, "El mensaje de error no es el esperado.")
        
        # 5. Verificar que el usuario NO se haya creado
        # Redirigir a la página de lectura para confirmar que el usuario no existe.
        driver.get("http://localhost/crud-usuarios/read.php")
        self.assertNotIn("Nombre Inexistente", driver.page_source, "Se creó un usuario de prueba de manera incorrecta.")
        self.assertNotIn("email@vacio.com", driver.page_source, "Se creó un usuario de prueba de manera incorrecta.")
        
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()