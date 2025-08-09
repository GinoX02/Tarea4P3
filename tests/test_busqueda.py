import unittest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time
import os

class BusquedaTests(unittest.TestCase):
    
    # Directorio para guardar las capturas
    screenshots_dir = "screenshots"
    
    def setUp(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.driver.implicitly_wait(5)
        
        # Crear la carpeta de capturas si no existe
        os.makedirs(self.screenshots_dir, exist_ok=True)
        self.login()
    
    def tearDown(self):
        self.driver.quit()

    def login(self):
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/login.php")
        driver.find_element(By.NAME, "email").send_keys("killua3730@gmail.com")
        driver.find_element(By.NAME, "password").send_keys("killua")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)
        self.tomar_captura("login_exitoso_busqueda")

    def tomar_captura(self, nombre):
        """Guarda una captura de pantalla con un nombre dinámico."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.driver.save_screenshot(os.path.join(self.screenshots_dir, f"{nombre}_{timestamp}.png"))

    def test_buscar_usuario_existente(self):
        """Prueba la búsqueda de un usuario existente en la tabla."""
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/read.php")
        self.tomar_captura("pagina_listado_usuarios")
        
        search_input = driver.find_element(By.ID, "searchInput")
        search_input.clear()
        search_input.send_keys("killua")
        time.sleep(1)
        self.tomar_captura("busqueda_existente")

        filas_visibles = [row for row in driver.find_elements(By.CSS_SELECTOR, "#usuariosTable tbody tr") if row.is_displayed()]
        self.assertTrue(any("killua3730@gmail.com" in fila.text for fila in filas_visibles), "Usuario existente no encontrado en la búsqueda.")

    def test_buscar_usuario_inexistente(self):
        """Prueba la búsqueda de un usuario que no existe."""
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/read.php")
        
        search_input = driver.find_element(By.ID, "searchInput")
        search_input.clear()
        search_input.send_keys("kelyn")
        time.sleep(1)
        self.tomar_captura("busqueda_inexistente")

        filas_visibles = [row for row in driver.find_elements(By.CSS_SELECTOR, "#usuariosTable tbody tr") if row.is_displayed()]
        self.assertEqual(len(filas_visibles), 0, "Se encontraron usuarios visibles cuando no debería haber ninguno.")
        self.tomar_captura("sin_resultados")

if __name__ == "__main__":
    unittest.main()