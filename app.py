from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "clave_secreta"

usuarios = {
    "operador1": "1234",
    "operador2": "1234",
    "director": "admin"
}

registros = []

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["usuario"]
        password = request.form["password"]

        if user in usuarios and usuarios[user] == password:
            session["usuario"] = user
            return redirect("/menu")

    return render_template("login.html")

@app.route("/menu")
def menu():
    if "usuario" not in session:
        return redirect("/")
    return render_template("menu.html", usuario=session["usuario"])

@app.route("/checklist", methods=["GET", "POST"])
def checklist():
    if "usuario" not in session:
        return redirect("/")

    if request.method == "POST":
        data = {
            "usuario": session["usuario"],

            "temperatura": request.form.get("temperatura"),
            "temp_ok": "✔" if request.form.get("temp_ok") else "✘",

            "presion": request.form.get("presion"),
            "pres_ok": "✔" if request.form.get("pres_ok") else "✘",

            "flujo": request.form.get("flujo"),
            "flujo_ok": "✔" if request.form.get("flujo_ok") else "✘",

            "nivel": request.form.get("nivel"),
            "nivel_ok": "✔" if request.form.get("nivel_ok") else "✘",

            "ph": request.form.get("ph"),
            "ph_ok": "✔" if request.form.get("ph_ok") else "✘"
        }

        registros.append(data)
        return redirect("/menu")

    return render_template("checklist.html")

@app.route("/reportes")
def reportes():
    if "usuario" not in session:
        return redirect("/")
    return render_template("reportes.html", registros=registros)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)