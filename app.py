from flask import Flask, render_template, request, redirect
from database import get_connection
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/registrar", methods=["GET","POST"])
def registrar():
    if request.method == "POST":
        nombre = request.form["nombre"]
        cedula = request.form["cedula"]
        telefono = request.form["telefono"]

        conexion = get_connection()
        cursor = conexion.cursor()

        sql = "INSERT INTO pacientes(nombre,cedula,telefono) VALUES(%s,%s,%s)"
        valores = (nombre,cedula,telefono)

        cursor.execute(sql,valores)
        conexion.commit()

        cursor.close()
        conexion.close()

        return redirect("/citas")

    return render_template("registrar.html")


@app.route("/citas")
def citas():

    conexion = get_connection()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM pacientes")

    pacientes = cursor.fetchall()

    cursor.close()
    conexion.close()

    return render_template("citas.html", pacientes=pacientes)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))