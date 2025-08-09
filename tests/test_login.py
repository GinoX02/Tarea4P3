import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime
import time
import os

class LoginTests(unittest.TestCase):
    
    # Directorio para guardar las capturas
    screenshots_dir = "screenshots"
    
    def setUp(self):
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        
        # Crear la carpeta de capturas si no existe
        os.makedirs(self.screenshots_dir, exist_ok=True)

    def tomar_captura(self, nombre):
        """Guarda una captura de pantalla con un nombre dinámico."""
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.driver.save_screenshot(os.path.join(self.screenshots_dir, f"{nombre}_{timestamp}.png"))

    def test_login_correcto(self):
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/login.php")
        driver.find_element(By.NAME, "email").send_keys("killua3730@gmail.com")
        driver.find_element(By.NAME, "password").send_keys("killua", Keys.RETURN)
        time.sleep(3)
        self.tomar_captura("login_exitoso")
        self.assertIn("index.php", driver.current_url)

    def test_login_incorrecto(self):
        driver = self.driver
        driver.get("http://localhost/crud-usuarios/login.php")
        driver.find_element(By.NAME, "email").send_keys("usuario@falso.com")
        driver.find_element(By.NAME, "password").send_keys("incorrecto", Keys.RETURN)
        time.sleep(3)
        self.tomar_captura("login_fallido")
        self.assertIn("error", driver.page_source.lower())

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()