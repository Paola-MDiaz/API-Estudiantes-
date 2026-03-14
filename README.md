# 🎓 API de Estudiantes - Flask & SQLite

Este proyecto es una **API REST** diseñada para el registro y consulta de estudiantes. Permite conectar una aplicación web con una base de datos persistente utilizando el framework **Flask**.

---

## 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3.x
* **Framework:** [Flask](https://flask.palletsprojects.com/)
* **Base de Datos:** SQLite3 (Persistencia de datos local)

---

## 📂 Estructura del Proyecto
* `app.py`: Contiene la lógica del servidor, la conexión a la base de datos y los endpoints.
* `universidad.db`: Archivo generado automáticamente donde se almacenan los registros.

---

## 🚀 Guía de Uso

### 1. Instalación
Asegúrate de tener Flask instalado en tu entorno:
```bash
pip install flask

---
2. Ejecución
Corre el servidor con el siguiente comando:

Bash
python app.py
El servidor se activará por defecto en: http://127.0.0.1:5000
---


---
📡 Endpoints Disponibles
📝 Registrar Estudiante
URL: /estudiantes

Método: POST

Cuerpo (JSON):

JSON
{
  "nombre": "Pau",
  "carrera": "Desarrollo de Software Multiplataforma",
  "semestre": 5
}

---

---
🔍 Consultar Estudiantes
URL: /estudiantes

Método: GET
---
Respuesta: Una lista JSON con todos los alumnos almacenados en la base de datos.
---
👤 Desarrollado por:
Nombre: Pau
Carrera: Desarrollo de Software Multiplataforma
---
