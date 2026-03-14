from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Función para conectar a la base de datos y crear la tabla si no existe
def init_db():
    conn = sqlite3.connect('universidad.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            carrera TEXT NOT NULL,
            semestre INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Endpoint POST: Registrar un estudiante
@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():
    datos = request.get_json()
    
    nombre = datos.get('nombre')
    carrera = datos.get('carrera')
    semestre = datos.get('semestre')

    conn = sqlite3.connect('universidad.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO estudiantes (nombre, carrera, semestre) VALUES (?, ?, ?)', 
                   (nombre, carrera, semestre))
    conn.commit()
    conn.close()

    return jsonify({"mensaje": "Estudiante registrado con éxito"}), 201

# Endpoint GET: Consultar todos los estudiantes
@app.route('/estudiantes', methods=['GET'])
def consultar_estudiantes():
    conn = sqlite3.connect('universidad.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM estudiantes')
    filas = cursor.fetchall()
    conn.close()

    # Convertir las filas en una lista de diccionarios para JSON
    estudiantes = []
    for fila in filas:
        estudiantes.append({
            "id": fila[0],
            "nombre": fila[1],
            "carrera": fila[2],
            "semestre": fila[3]
        })

    return jsonify(estudiantes), 200

if __name__ == '__main__':
    init_db()  # Crea la DB al iniciar
    app.run(debug=True)