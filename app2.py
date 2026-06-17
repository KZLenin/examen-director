import os

from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "mysql_master1")
NODE_NAME = os.environ.get("HOSTNAME", "Nodo_Desconocido")

conexion = mysql.connector.connect(
    host=DB_HOST,
    user="root",
    password="root",
    database="cine"
)

@app.route("/")
def index():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM peliculas")
    peliculas = cursor.fetchall()
    return render_template("index.html", peliculas=peliculas, nodo=NODE_NAME)

@app.route("/agregar", methods=["POST"])
def agregar():
    titulo = request.form["titulo"]
    director = request.form["director"]
    genero = request.form["genero"]
    anio = request.form["anio"]

    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO peliculas (titulo, director, genero, anio) VALUES (%s, %s, %s, %s)",
        (titulo, director, genero, anio)
    )
    conexion.commit() # Guarda permanentemente los cambios realizados en la base de datos.

    return redirect("/") #envía al navegador nuevamente a la ruta principal

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)