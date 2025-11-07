# Pega esto en backend/app.py

import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS

# 1. Configuración Inicial
app = Flask(__name__)
CORS(app)  # <-- Permite que el frontend llame a esta API

# 2. Configuración de la Base de Datos
# Lee la URL de la BD desde la variable de entorno de Docker Compose
db_url = os.environ.get('DATABASE_URL')
app.config['SQLALCHEMY_DATABASE_URI'] = db_url

db = SQLAlchemy(app)
migrate = Migrate(app, db)

# 3. Modelo de Base de Datos (Ejemplo)
# Una tabla simple para guardar un contador de visitas
class VisitCounter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    count = db.Column(db.Integer, default=0)

# 4. Creación de las tablas (solo para este test)
# Esto crea las tablas si no existen cuando se inicia la app
with app.app_context():
    db.create_all()

# 5. Ruta de API (Endpoint)
@app.route('/api/ping')
def ping_pong():
    # Intenta obtener el primer contador
    counter = db.session.get(VisitCounter, 1)

    # Si no existe, créalo
    if counter is None:
        counter = VisitCounter(id=1, count=0)
    
    # Incrementa el contador y guárdalo
    counter.count += 1
    db.session.add(counter)
    db.session.commit()

    # Devuelve una respuesta JSON
    return jsonify({
        "message": "¡Conexión exitosa con el backend de Flask!",
        "visitas_a_la_api": counter.count
    })

# Esto es solo para verificar que la app inicia
@app.route('/')
def index():
    return "Servidor Backend de Flask corriendo."