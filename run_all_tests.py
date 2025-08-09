import unittest
import os
from HTMLTestRunner import HTMLTestRunner

# Define la ruta a la carpeta principal de tu proyecto
dir_path = os.path.dirname(os.path.realpath(__file__))
test_dir = os.path.join(dir_path, 'tests')

# Descubre y carga todas las pruebas
loader = unittest.TestLoader()
suite = loader.discover(start_dir=test_dir, pattern="test_*.py")

# Crea un directorio para los reportes si no existe
# Se recomienda tener una carpeta dedicada para los reportes
report_dir = os.path.join(dir_path, 'reportes')
if not os.path.exists(report_dir):
    os.makedirs(report_dir)

# El output ahora es la carpeta, no el nombre del archivo
runner = HTMLTestRunner(
    output=report_dir,
    report_name='Reporte de Pruebas de Automatización',
    description='Reporte detallado de los casos de prueba de Selenium.'
)

# Ejecuta las pruebas y genera el reporte
runner.run(suite)

print(f"Reporte de pruebas generado exitosamente en: {report_dir}")