# API RESTful de Gestión de Productos (Django REST Framework)

Proyecto backend desarrollado en Python con Django y Django REST Framework para la administración de inventario de productos (operaciones CRUD completas y validación de datos), apoyado con Google Gemini como herramienta de asistencia en el desarrollo.

## 1. Instalación de dependencias

1. Abrir una terminal en la carpeta raíz del proyecto (donde se encuentra `manage.py`).
2. Crear y activar el entorno virtual:
   - **Windows:**
     ```bash
     python -m venv env
     env\Scripts\activate
     ```
   - **Linux / Mac:**
     ```bash
     python3 -m venv env
     source env/bin/activate
     ```
3. Instalar Django y Django REST Framework:
   ```bash
   pip install django djangorestframework