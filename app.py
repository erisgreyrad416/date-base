from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app) # Esto permite que Netlify te envíe datos

# Tus credenciales de Railway
config = {
    'host': 'switchyard.proxy.rlwy.net',
    'port': 24663,
    'user': 'root',
    'password': 'JoImMEHPOGFjcKBBCpHTdOPVlSpjuDwq',
    'database': 'railway'
}

@app.route('/registro', methods=['POST'])
def registro():
    data = request.json
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()
    # Guardamos nombre, correo y contraseña
    cursor.execute("INSERT INTO usuarios (nombre_usuario, correo, password) VALUES (%s, %s, %s)", 
                   (data['nombre'], data['email'], data['password']))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"mensaje": "¡Guardado con éxito!"})

if __name__ == '__main__':
    app.run()