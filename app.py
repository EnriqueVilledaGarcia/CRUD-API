import os
from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)




#Ruta principal home
@app.route('/')
def index():
    return "Hola, bienvenido a la aplicación de gestión de estudiantes."