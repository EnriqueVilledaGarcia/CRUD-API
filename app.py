import os
from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

# Configuración de la base de datos PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo de Contacto
class Estudiantes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)

# Crear las tablas si no existen
with app.app_context():
    db.create_all()
    db.session.commit()


#Ruta principal home
@app.route('/')
def index():
    return "Hola, bienvenido a la aplicación de gestión de estudiantes."

@app.route('/estudiantes' , methods=['POST'])
def crear_estudiante():
    json_data = request.get_json()
    nuevo_estudiante = Estudiantes(
        nombre=json_data['nombre'],
        apellido=json_data['apellido'],
        email=json_data['email'],
        telefono=json_data['telefono']
    )
    db.session.add(nuevo_estudiante)
    db.session.commit()
    return {"message": "Estudiante creado exitosamente"}

@app.route('/informacion', methods=['GET'])
def obtener_estudiantes():
    estudiantes = Estudiantes.query.all()
    lista_estudiantes = []
    for estudiante in estudiantes:
        lista_estudiantes.append({
            'id': estudiante.id,
            'nombre': estudiante.nombre,
            'apellido': estudiante.apellido,
            'email': estudiante.email,
            'telefono': estudiante.telefono
        })
    return {'estudiantes': lista_estudiantes}

@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar_estudiante(id):
    json_data = request.get_json()
    estudiante = Estudiantes.query.get(id)
    if not estudiante:
        return {"error": "Estudiante no encontrado"}, 404
    estudiante.nombre = json_data.get('nombre', estudiante.nombre)
    estudiante.apellido = json_data.get('apellido', estudiante.apellido)
    estudiante.email = json_data.get('email', estudiante.email)
    estudiante.telefono = json_data.get('telefono', estudiante.telefono)
    db.session.commit()
    return {"message": "Estudiante actualizado exitosamente"}


@app.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    estudiante = Estudiantes.query.get(id)
    if not estudiante:
        return {"error": "Estudiante no encontrado"}, 404
    db.session.delete(estudiante)
    db.session.commit()
    return {"message": "Estudiante eliminado exitosamente"} 