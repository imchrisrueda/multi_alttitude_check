# Multi Altitude Check

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Herramientas profesionales para el procesamiento y análisis de imágenes multiespectrales con validación de altitud GPS.

## 📋 Descripción

Este proyecto proporciona dos herramientas principales para trabajar con imágenes multiespectrales:

1. **Altitude Checker**: Valida y analiza datos de altitud GPS en imágenes
2. **Multispectral Organizer**: Organiza archivos multiespectrales en una estructura limpia

## ✨ Características

- ✅ Extracción robusta de metadatos GPS (GPSAltitude y AbsoluteAltitude)
- ✅ Validación automática de cambios de altitud entre imágenes
- ✅ Organización inteligente de imágenes (regulares vs calibración)
- ✅ Gestión de archivos .dat
- ✅ Logging detallado de operaciones
- ✅ Reportes tabulares con pandas
- ✅ Compatible con múltiples formatos de imagen (JPG, TIFF, TIF)

## 🚀 Instalación

### Requisitos previos

- Python 3.8 o superior
- ExifTool instalado en el sistema

#### Instalación de ExifTool

**Ubuntu/Debian:**
```bash
sudo apt-get install libimage-exiftool-perl
```

**macOS:**
```bash
brew install exiftool
```

**Windows:**
Descarga desde [exiftool.org](https://exiftool.org/)

### Instalación del proyecto

1. Clona el repositorio:
```bash
git clone https://github.com/christianrueda/multi_alttitude_check.git
cd multi_alttitude_check
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## 📖 Uso

### Altitude Checker

Analiza la altitud GPS de imágenes en un directorio:

```bash
python -m src.altitude_checker /ruta/a/tus/imagenes
```

**Ejemplo de salida:**
```
Procesando 50 imágenes...
            Archivo  Altitud (m)           Estado
   IMG_0012_1.jpg       245.30               OK
   IMG_0013_1.jpg       246.80               OK
   IMG_0014_1.jpg       258.90    Cambio >10m
```

### Multispectral Organizer

Organiza archivos desde carpetas RED y BLUE:

```bash
python -m src.multispectral_organizer /ruta/al/directorio/base
```

**Estructura resultante:**
```
base_directory/
├── photos/          # Imágenes regulares
├── calibration/     # Imágenes de calibración (IMG_0000_1 a IMG_0000_11)
└── dat_files/       # Archivos .dat
```

## 🏗️ Estructura del Proyecto

```
multi_alttitude_check/
├── src/                          # Código fuente
│   ├── __init__.py
│   ├── altitude_checker.py       # Módulo de validación de altitud
│   ├── multispectral_organizer.py # Módulo de organización
│   └── utils/                    # Utilidades compartidas
│       ├── __init__.py
│       └── metadata.py           # Funciones de extracción de metadatos
├── tests/                        # Tests unitarios
│   ├── __init__.py
│   ├── test_altitude_checker.py
│   └── test_organizer.py
├── docs/                         # Documentación adicional
│   ├── usage_examples.md
│   └── api_reference.md
├── examples/                     # Ejemplos de uso
│   └── sample_workflow.py
├── .gitignore
├── requirements.txt
├── setup.py
├── README.md
├── LICENSE
└── CHANGELOG.md
```

## 🔧 Configuración Avanzada

### Parámetros de Altitude Checker

El módulo soporta configuración personalizada:

```python
from src.altitude_checker import AltitudeChecker

checker = AltitudeChecker(
    threshold=10.0,  # Umbral de cambio en metros
    output_format='csv'  # 'table', 'csv', 'json'
)
```

### Parámetros de Multispectral Organizer

```python
from src.multispectral_organizer import MultispectralOrganizer

organizer = MultispectralOrganizer(
    base_directory="/path/to/dir",
    calibration_range=(1, 11),  # Rango de imágenes de calibración
    preserve_source=True  # Copiar en lugar de mover
)
```

## 🧪 Tests

Ejecuta los tests unitarios:

```bash
# Todos los tests
pytest tests/

# Tests específicos
pytest tests/test_altitude_checker.py -v

# Con cobertura
pytest --cov=src tests/
```

## 📊 Ejemplos de Uso

### Workflow completo

```python
from src.altitude_checker import AltitudeChecker
from src.multispectral_organizer import MultispectralOrganizer

# 1. Organizar archivos
organizer = MultispectralOrganizer("/path/to/data")
organizer.run()

# 2. Validar altitudes
checker = AltitudeChecker()
results = checker.process_directory("/path/to/data/photos")
results.to_csv("altitude_report.csv", index=False)
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Distribuido bajo la licencia MIT. Ver `LICENSE` para más información.

## 👤 Autor

**Christian Rueda-Ayala**

- GitHub: [@christianrueda](https://github.com/christianrueda)

## 📅 Changelog

Ver [CHANGELOG.md](CHANGELOG.md) para detalles de versiones.

## 🙏 Agradecimientos

- ExifTool por la extracción robusta de metadatos
- Pandas por el procesamiento de datos
- Comunidad de Python por las herramientas

## 📞 Soporte

Si tienes problemas o preguntas:

1. Revisa la [documentación](docs/)
2. Busca en [Issues](https://github.com/christianrueda/multi_alttitude_check/issues)
3. Crea un nuevo Issue con detalles

---

⭐ Si este proyecto te resulta útil, considera darle una estrella!
