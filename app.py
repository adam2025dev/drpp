from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        try:
            cp = float(request.form["cp"])   # Costo producto
            ce = float(request.form["ce"])   # Costo envío
            ads = float(request.form["ads"]) # Publicidad
            cd = float(request.form["cd"]) / 100  # Comisión Dropi (%)
            m = float(request.form["m"]) / 100    # Margen deseado (%)
            pv = float(request.form["pv"]) if request.form["pv"] else None # Precio de venta manual

            # Precio mínimo de venta
            pmv = (cp + ce + ads) / (1 - cd)

            # Precio recomendado con margen
            pr = pmv * (1 + m)

            # Ganancia neta (si el usuario ingresó un precio manual)
            gn = None
            if pv:
                ctu = cp + ce + ads + (pv * cd)
                gn = pv - ctu

            resultado = {
                "pmv": round(pmv, 2),
                "pr": round(pr, 2),
                "gn": round(gn, 2) if gn else None
            }
        except:
            resultado = {"error": "Verifica los valores ingresados."}

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
